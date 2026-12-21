# 실습07. Microsoft Foundry IQ로 지식 연결하기

> **이 실습의 위치: AI-901 과정 → Microsoft Foundry IQ로 지식 연결하기**
>
> 비용 처리 정책 문서를 Foundry IQ 지식 베이스로 만들고, 접근 권한(IAM)까지 구성해서 `expenses-agent`가 실제 회사 규정에 근거해 답변하도록 만드는 실습이에요.
>

## 📌 실습 정보

| 항목 | 내용 |
|---|---|
| 실습 주제 | 에이전트 생성 · Foundry IQ 지식 베이스 구성 · 파일 업로드형 지식 소스 · IAM 접근 권한 설정 |
| 난이도 | 200 (기초 이상 · 따라 하기 중심) |
| 예상 소요 시간 | 약 20분 |
| 필요 환경 | Azure 구독 · Microsoft Foundry 리소스 생성 권한 · Azure Portal에서 역할 할당(IAM) 권한 · 웹 브라우저 |
| 실습 데이터 | [expenses_policy.docx 다운로드](https://microsoftlearning.github.io/mslearn-ai-fundamentals/data/expenses_policy.docx) |
| 원본 실습 | [Get started with Foundry IQ in Microsoft Foundry](https://github.com/MicrosoftLearning/mslearn-ai-fundamentals/blob/main/Instructions/Exercises/07-foundry-iq.md) |

> **화면이 스크린샷과 다를 수 있어요!**
>
> Microsoft Foundry와 Foundry IQ는 계속 업데이트되므로 메뉴 위치와 화면 구성이 이미지와 조금 다를 수 있어요. 같은 기능의 메뉴를 찾아 진행하면 됩니다. 😊
>

## 🎯 실습 목표

이 실습을 마치면 다음을 할 수 있어요.

- 🤖 특정 역할과 답변 범위를 가진 에이전트(`expenses-agent`)를 만들 수 있어요.
- 🧠 **Foundry IQ**에서 새 리소스와 지식 베이스를 처음부터 만들 수 있어요.
- 📄 문서를 업로드해 지식 소스로 등록하고, 응답 모드(추출 데이터/응답 합성)를 설명할 수 있어요.
- 🔐 Azure Portal의 **IAM(액세스 제어)**에서 Foundry 프로젝트의 관리 ID에 검색 리소스 접근 역할을 할당할 수 있어요.
- ✅ 에이전트가 지식 베이스를 실제로 사용했는지 인용(citation)으로 확인할 수 있어요.
## 🧠 미리 알아두기

- **Foundry IQ** : 에이전트가 사용할 수 있는 데이터 소스를 한곳에서 연결·관리하는 지식 계층이에요. 여러 에이전트가 하나의 지식 베이스를 재사용할 수 있어요.
- **지식 베이스(Knowledge base)** : 하나 이상의 지식 소스를 묶어 에이전트가 검색할 수 있게 만든 컬렉션이에요.
- **지식 소스(Knowledge source)** : 업로드한 파일, Azure AI Search 인덱스, Blob Storage 등 실제 데이터가 들어 있는 연결 지점이에요.
- **관리 ID(Managed identity)** : Foundry 프로젝트 같은 Azure 리소스가 사람 대신 자기 자신의 자격 증명으로 다른 리소스에 접근할 때 사용하는 자동 계정이에요.
- **RBAC 역할 할당** : "누가 어떤 리소스에 어떤 권한으로 접근할 수 있는지"를 Azure IAM에서 역할(Role) 단위로 부여하는 방식이에요.
- **응답 모드** : *추출 데이터(Extracted data)*는 원문 그대로를 반환하고, *응답 합성(Answer synthesis)*은 생성형 AI 모델이 다듬어서 답변을 만들어요.
- **그라운딩과 인용(Citation)** : 에이전트 응답 하단에 표시되는 지식 소스 이름으로, 어떤 지식 소스를 근거로 답했는지 확인할 수 있어요.
## ✅ 시작 전 체크리스트

- [ ] ☁️ Azure 구독이 있는 계정으로 로그인할 수 있어요.
- [ ] 🔑 리소스 그룹과 Foundry 리소스를 만들 권한이 있어요.
- [ ] 🔐 Azure Portal에서 역할 할당(IAM)을 수행할 권한이 있어요.
- [ ] 🌐 크롬 또는 엣지 브라우저를 준비했어요.
> **비용 안내**
>
> Foundry IQ(Azure AI Search)와 Foundry 리소스는 사용량에 따라 요금이 발생해요. 실습이 끝나면 반드시 마지막 **🧹 정리하기** 단계까지 완료해 주세요.
>

---

# 👣 Task 1. Microsoft Foundry 프로젝트 만들기

Foundry는 프로젝트 단위로 모델, 데이터, 도구와 에이전트를 관리해요.

- 1️⃣ 브라우저에서 [Microsoft Foundry](https://ai.azure.com)를 열고 Azure 계정으로 로그인해요.
```plain text
https://ai.azure.com
```

- 2️⃣ **New Foundry** 옵션이 꺼져 있으면 켜요. 기존 프로젝트가 없다면 새 프로젝트를 만들라는 메시지가 나와요. **Advanced options**를 펼쳐 아래를 설정해요.
| 설정 | 입력값 |
|---|---|
| Foundry resource | 사용 가능한 고유한 리소스 이름 |
| Subscription | 내 Azure 구독 |
| Resource group | 새로 만들거나 기존 그룹 선택 |
| Region | [Microsoft Foundry 권장 지역](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#supported-regions) 중 하나 |

> **권한 오류가 발생한다면**
>
> 구독 정책에 따라 권장 리소스 자동 설정 옵션을 해제해야 할 수 있어요. 리소스 생성 권한이 없다면 관리자에게 역할을 확인해 주세요.
>

- 3️⃣ 프로젝트 생성이 완료될 때까지 기다려요. 완료되면 아래와 비슷한 홈 화면이 열려요.
![Foundry 프로젝트 홈 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry-portal-home.png)
### 🔍 중간 점검 퀴즈 1

Q. Foundry IQ를 쓰기 위해 별도의 Azure AI Search 리소스가 필요한 이유는 무엇일까요?

<details>
<summary>정답 확인하기</summary>

Foundry IQ는 데이터가 파일이든 다른 저장소든 상관없이, 지식 베이스의 검색·벡터 인덱스를 Azure AI Search 기반으로 만들어 검색을 수행하기 때문이에요.

</details>

---

# 👣 Task 2. 비용 처리 에이전트 만들기

직원의 비용 청구 문의에 답하는 에이전트를 만들어요.

- 1️⃣ **Home** 페이지의 **Build an agent** 타일에서 **Start building**을 선택해요. 또는 **Build** 페이지에서 **Agents** 탭을 선택해요.
- 2️⃣ 새 에이전트 이름을 다음과 같이 입력해요.
```plain text
expenses-agent
```

- 3️⃣ 에이전트가 만들어지면 Agent playground가 열려요.
![expenses-agent 플레이그라운드](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/expenses-agent.png)
- 4️⃣ 모델 드롭다운에서 배포된 모델이 선택되어 있는지 확인해요.
- 5️⃣ 에이전트에 다음 **Instructions**를 입력해요.
```plain text
You are an AI agent that advises employees on expenses policies and expense claim processes.

당신은 직원들에게 경비 규정 및 경비 청구 절차에 대해 조언하는 AI 에이전트입니다.
```

- 6️⃣ **Save**를 선택해 저장해요.
- 7️⃣ **Chat** 창에서 아래 질문으로 에이전트를 테스트해요.
```plain text
What can you help me with?

무엇을 도와주실 수 있나요?
```

- 8️⃣ 이번에는 실제 비용 청구 관련 질문을 해봐요.
```plain text
How much can I claim for a taxi?

택시비는 얼마나 보상받을 수 있나요?
```

에이전트가 그럴듯해 보이는 답변을 내놓을 수 있지만, 아직 회사의 실제 비용 정책 지식이 없어서 정확한 근거가 없는 답변이에요. 다음 Task에서 이 문제를 해결해요.

### 📝 관찰 기록

- 첫 번째 질문에 대한 에이전트의 응답 요약:
- 근거 없이 답한 비용 질문과 그 이유:
### 🔍 중간 점검 퀴즈 2

Q. 에이전트가 `Instructions`만으로는 회사의 실제 비용 정책을 정확히 답하지 못하는 이유는 무엇일까요?

<details>
<summary>정답 확인하기</summary>

Instructions는 역할과 답변 범위·태도를 지정할 뿐, 회사 내부 문서의 실제 내용을 모델에 주입하지는 않아요. 정확한 답변을 위해서는 실제 문서를 검색할 수 있는 지식 소스가 필요해요.

</details>

---

> **연관 기출문제**
>
> `expenses-agent`의 Instructions에 역할과 답변 범위를 설정한 이번 단계는 **Q003 · 에이전트 역할과 행동 설정**, **Q004 · 시스템 프롬프트의 역할 판단**, **Q008 · 생성형 AI 지침의 두 가지 목적**, **Q010 · 에이전트 역할 정의용 프롬프트**와 연결됩니다. 상세 해설은 실습02에서 확인합니다.
>

---

# 👣 Task 3. Foundry IQ 지식 베이스 추가하기

Foundry IQ는 에이전트가 지식 베이스로 사용할 데이터 소스를 한곳에서 연결하는 지점이에요. 여러 에이전트가 재사용할 수 있는 지식 컬렉션을 만들고 관리할 수 있어요.

## 📄 3-1. 비용 정책 문서 다운로드하기

- 1️⃣ 새 브라우저 탭에서 [expenses_policy.docx](https://microsoftlearning.github.io/mslearn-ai-fundamentals/data/expenses_policy.docx)를 열어요.
- 2️⃣ 파일을 내 컴퓨터에 다운로드해요. 이 문서는 실습용으로 아주 작게 만든 예시이고, 실제 기업의 지식 베이스는 훨씬 방대한 데이터로 구성돼요.
## 🔗 3-2. Foundry IQ 리소스 새로 만들기

- 1️⃣ 플레이그라운드 왼쪽 탐색 창에서 **Knowledge**를 선택해 Foundry IQ 페이지를 열어요.
![Foundry IQ 페이지](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry_iq.png)
- 2️⃣ 페이지 아래쪽의 **Create a new resource** 링크를 선택해 새 Foundry IQ(Azure AI Search) 리소스를 만들어요.
![Foundry IQ 리소스 생성 대화상자](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry_iq_resource.png)
- 3️⃣ 아래 값을 입력하고 비용 안내에 동의한 뒤 리소스를 만들어요.
| 항목 | 값 |
|---|---|
| Resource name | 사용 가능한 고유한 이름 |
| Subscription | 내 Azure 구독 |
| Resource group | Foundry 리소스와 같은 리소스 그룹 |
| Region | 사용 가능한 지역 |
| Pricing tier | Basic |

- 4️⃣ 리소스가 만들어지고 보안 접근 설정이 완료될 때까지 기다려요. 준비되면 지식 베이스 목록 화면이 열려요(아직 목록은 비어 있어요).
![Foundry IQ 지식 베이스 목록 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry_iq_knowledge_bases.png)
## 📚 3-3. 지식 베이스 만들기

- 1️⃣ **Create a knowledge base**를 선택하고 아래 값으로 기본 구성을 완료해요.
| 항목 | 값 |
|---|---|
| 이름 | `expenses-documentation` |
| 설명 | `Expense guidelines for employees<br><br>직원 경비 지침` |
| 채팅 완성 모델 | 기존에 배포된 모델 선택 |
| 검색 추론 노력 | 낮음(Low) |
| 출력 모드 | 응답 합성(Answer synthesis) |
| 응답 지시문(Answer instructions) | `Answer concisely, based on the available context<br><br>주어진 맥락을 바탕으로 간결하게 답변하십시오.` |
| 검색 지시문(Retrieval instructions) | `Use the expenses-documentation source for all questions related to expense claim policies and procedures<br><br>경비 청구 정책 및 절차와 관련된 모든 질문은 expenses-documentation 소스를 이용하십시오.` |

> **출력 모드 이해하기**
>
> *추출 데이터*는 지식 소스의 원문을 그대로 반환하고, *응답 합성*은 생성형 AI 모델로 다듬어진 답변을 만들어요. *응답 지시문*은 답변의 형식을 정하는 시스템 프롬프트 역할을 하고, *검색 지시문*은 Foundry IQ가 여러 지식 베이스 중 무엇을 어떻게 검색할지 안내해요.
>

## 📤 3-4. 파일을 업로드해 지식 소스 추가하기

- 1️⃣ **Add knowledge sources** 영역에서 **Upload files**를 선택해요.
- 2️⃣ 앞서 다운로드한 **expenses_policy.docx** 파일을 업로드해요.
- 3️⃣ 지식 소스 이름과 임베딩 모델을 아래처럼 지정해요.
| 항목 | 값 |
|---|---|
| 이름 | `expenses-policy` |
| 임베딩 모델 | 기본값 사용 |

![지식 소스 파일 업로드 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry_iq_file.png)
- 4️⃣ 파일 업로드와 처리가 끝날 때까지 기다린 뒤 지식 베이스를 저장해요.
### 🔍 중간 점검 퀴즈 3

Q. '응답 지시문(Answer instructions)'과 '검색 지시문(Retrieval instructions)'은 각각 무엇을 제어할까요?

<details>
<summary>정답 확인하기</summary>

응답 지시문은 최종 답변의 형식과 말투를 제어하고, 검색 지시문은 Foundry IQ가 여러 지식 소스 중 어떤 것을 언제 검색할지를 제어해요.

</details>

## 🔐 3-5. 접근 권한 구성하기 (IAM)

Foundry 프로젝트가 새로 만든 검색 리소스를 실제로 조회하려면, Azure의 역할 기반 접근 제어(RBAC)로 권한을 부여해야 해요.

- 1️⃣ 새 브라우저 탭에서 [Azure Portal](https://portal.azure.com)을 열고 Azure 계정으로 로그인해요.
- 2️⃣ Foundry IQ 리소스를 만든 리소스 그룹으로 이동해요. Foundry 리소스·프로젝트와 함께 방금 만든 검색 리소스가 보이는지 확인해요.
![리소스 그룹 안의 Foundry IQ 검색 리소스](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/azure_resource_group_with_search.png)
- 3️⃣ Foundry IQ 검색 리소스를 선택해 열고, **Access control (IAM)** 페이지로 이동해요.
![Azure AI Search 액세스 제어 페이지](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/ai_search_iam.png)
- 4️⃣ **Add** 드롭다운에서 **Add role assignment**를 선택해요. **Role** 탭에서 다음 역할을 검색해 선택하고 **Next**를 눌러요.
```plain text
Search Data Index Reader(검색 인덱스 데이터 읽기 권한자)
```

![역할 할당 - Role 탭](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/add_role_assignment_role.png)
- 5️⃣ **Members(구성원)** 탭에서 **Managed identity(관리 ID)**를 선택하고, **+Select members(구성원 선택)**로 내 **Foundry 프로젝트**의 관리 ID를 검색해 선택해요.
![역할 할당 - Members 탭](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/add_role_assignment_member.png)
- 6️⃣ **Review + assign(검토 + 할당)**으로 역할 할당을 완료해요.
- 7️⃣ Azure Portal 탭을 닫고 Foundry 포털로 돌아와요. 지식 베이스 화면이 그대로 열려 있을 거예요.
> **왜 이 단계가 필요할까요?**
>
> Foundry 프로젝트는 사람이 아니라 '관리 ID(Managed identity)'라는 자체 계정으로 다른 Azure 리소스에 접근해요. 검색 리소스를 새로 만들었어도, 이 관리 ID에게 **Search Data Index Reader** 역할을 명시적으로 부여해야 프로젝트가 인덱스 데이터를 읽을 수 있어요.
>

### 🔍 중간 점검 퀴즈 4

Q. Foundry 프로젝트가 새로 만든 Azure AI Search 리소스의 데이터를 읽으려면 왜 IAM 역할 할당이 필요할까요?

<details>
<summary>정답 확인하기</summary>

Foundry 프로젝트는 사람 계정이 아니라 관리 ID로 다른 Azure 리소스에 접근해요. 기본적으로는 접근 권한이 없기 때문에, Search Data Index Reader 같은 역할을 관리 ID에 명시적으로 할당해야 검색 리소스의 데이터를 읽을 수 있어요.

</details>

---

# 👣 Task 4. 비용 처리 에이전트에서 지식 베이스 사용하기

이제 새로 만든 지식 베이스를 비용 처리 에이전트에 연결해서 사용해요.

- 1️⃣ 저장된 지식 베이스 화면에서 **Use in an agent** 드롭다운을 열고 `expenses-agent`를 선택해요.
  에이전트 플레이그라운드가 열리고 지식 베이스가 연결된 상태로 표시돼요.

- 2️⃣ **Chat** 창에 아래 질문을 입력해요.
```plain text
How much can I claim for a taxi?

택시비는 얼마나 보상받을 수 있나요?
```

- 3️⃣ 에이전트 응답을 확인해요. 응답 하단에 비용 정책 문서에 대한 인용(citation)이 표시되는지 확인해요.
![지식 베이스가 연결된 에이전트 응답](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/expenses_agent_with_knowledge.png)
이제 에이전트는 필요할 때 Foundry IQ를 통해 비용 정책 지식 베이스에 접근해 답변을 만들어요.

### 📝 관찰 기록

- 지식 베이스 연결 전·후 답변의 차이:
- 응답 하단에 표시된 인용(citation) 이름:
### 🔍 중간 점검 퀴즈 5

Q. 에이전트 응답 하단의 인용(citation)은 무엇을 증명해 줄까요?

<details>
<summary>정답 확인하기</summary>

에이전트가 모델의 일반 지식이 아니라, 실제로 Foundry IQ 지식 베이스(비용 정책 문서)를 근거로 답했다는 것을 증명해요. 이 그라운딩 덕분에 답변의 출처를 추적할 수 있어요.

</details>

### 📸 실습 인증

- [ ] 지식 베이스 인용이 보이는 응답 화면을 캡처했어요.
- [ ] 화면에 API 키나 민감 정보가 노출되지 않았는지 확인했어요.
---

## ⚖️ Foundry IQ와 직접 파일 검색(File search) 비교

실습02에서는 에이전트에 파일을 직접 업로드해 파일 검색 인덱스를 만들었어요. 이번 실습에서도 파일을 업로드했지만, Foundry IQ는 그 지식 베이스를 **에이전트와 분리된 재사용 가능한 자산**으로 관리한다는 점이 달라요.

| 비교 항목 | 파일 검색(File search) | Foundry IQ 지식 베이스 |
|---|---|---|
| 데이터 연결 단위 | 에이전트 하나당 개별 업로드·인덱스 | 여러 에이전트가 공유하는 중앙 지식 베이스 |
| 재사용성 | 낮음(에이전트마다 반복 구성) | 높음(한 번 만들어 여러 에이전트에서 재사용) |
| 접근 권한 관리 | 에이전트 설정에 종속 | Azure IAM(RBAC)으로 독립적으로 관리 |
| 검색 방식 | 단순 벡터 검색 | 에이전틱 검색(질문 의도 기반 검색) |

### 🔍 최종 점검 퀴즈

Q. 여러 부서의 여러 에이전트가 같은 비용 정책 문서를 공통으로 참고해야 한다면, 파일 검색과 Foundry IQ 중 어느 쪽이 더 적합할까요?

<details>
<summary>정답 확인하기</summary>

Foundry IQ가 더 적합해요. 지식 베이스를 한 번만 만들어 여러 에이전트가 재사용할 수 있고, 접근 권한도 IAM으로 한곳에서 관리할 수 있어서 에이전트마다 데이터를 다시 업로드하거나 권한을 따로 설정할 필요가 없어요.

</details>

---

# ✅ 실습 완료 체크리스트

- [ ] `expenses-agent`를 만들고 Instructions를 설정했어요.
- [ ] 지식 베이스 연결 전 답변의 한계를 확인했어요.
- [ ] Foundry IQ 리소스를 새로 만들었어요.
- [ ] `expenses-documentation` 지식 베이스를 만들었어요.
- [ ] `expenses_policy.docx` 파일을 업로드해 지식 소스로 등록했어요.
- [ ] Azure Portal IAM에서 Search Data Index Reader 역할을 관리 ID에 할당했어요.
- [ ] 지식 베이스를 `expenses-agent`에 연결하고 인용을 확인했어요.
- [ ] 파일 검색과 Foundry IQ의 차이를 설명할 수 있어요.
- [ ] 불필요한 Azure 리소스를 정리했어요.
## 💬 학습 회고

1. Foundry IQ를 쓰기 전과 후, 에이전트 답변의 신뢰도는 어떻게 달라졌나요?
2. IAM 역할 할당 단계가 없었다면 어떤 문제가 생겼을까요?
3. 우리 학과·동아리에도 적용한다면 어떤 문서를 지식 베이스로 만들고 싶나요?
4. 여러 에이전트가 지식 베이스를 공유할 때 IAM으로 관리해야 할 권한은 무엇일까요?
---

# 🧹 정리하기

> **이 단계를 건너뛰면 불필요한 요금이 발생할 수 있어요.** Foundry IQ 실습이 끝났다면 이번 실습에서 만든 리소스를 삭제해요.
>

- 1️⃣ [Azure Portal](https://portal.azure.com)을 열고, 이번 실습에서 프로젝트를 배포한 **리소스 그룹**의 내용을 확인해요.
- 2️⃣ 도구 모음에서 **리소스 그룹 삭제(Delete resource group)**를 선택해요.
- 3️⃣ 리소스 그룹 이름을 입력하고 삭제를 확인해요.
- [ ] 🧹 리소스 그룹 삭제까지 완료했어요!
