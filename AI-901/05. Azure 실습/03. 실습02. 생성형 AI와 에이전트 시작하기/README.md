# 실습02. 생성형 AI와 에이전트 시작하기

> **이 실습의 위치: AI-901 과정 → 생성형 AI와 에이전트 시작하기**
>
> Microsoft Foundry에서 생성형 AI 모델을 배포하고 대화한 뒤, 비용 처리 업무를 돕는 에이전트를 만들고 웹 검색·파일 검색 도구까지 연결하는 실습이에요.
>

## 📌 실습 정보

| 항목 | 내용 |
|---|---|
| 실습 주제 | 생성형 AI 모델 배포 · 프롬프트 실험 · 에이전트 생성 · 도구 연결 · 앱 연동 |
| 난이도 | 200 (기초 이상 · 따라 하기 중심) |
| 예상 소요 시간 | 약 35분 |
| 필요 환경 | Azure 구독 · Microsoft Foundry 리소스 생성 권한 · 모델 배포 할당량 · 웹 브라우저 |
| 실습 데이터 | [expenses_policy.docx 다운로드](https://microsoftlearning.github.io/mslearn-ai-fundamentals/data/expenses_policy.docx) |
| 원본 실습 | [Get started with generative AI and agents in Microsoft Foundry](https://github.com/MicrosoftLearning/mslearn-ai-fundamentals/blob/main/Instructions/Exercises/02a-generative-ai.md) |

> **화면이 스크린샷과 다를 수 있어요!**
>
> Microsoft Foundry 포털은 계속 업데이트되고 있어 실제 메뉴 위치, 모델 목록, 버튼 이름이 이미지와 조금 다를 수 있어요. 같은 기능의 메뉴를 찾아 진행하면 됩니다. 😊
>

## 🎯 실습 목표

이 실습을 마치면 다음을 할 수 있어요.

- 🏗️ Microsoft Foundry 프로젝트를 만들고 생성형 AI 모델을 배포할 수 있어요.
- 💬 플레이그라운드에서 모델과 대화하고 **대화 기록이 문맥으로 사용되는 방식**을 설명할 수 있어요.
- 🧑‍💻 모델 호출용 Python 샘플 코드와 엔드포인트·인증 방식을 확인할 수 있어요.
- 📝 **시스템 프롬프트**로 AI의 역할, 답변 범위와 형식을 제어할 수 있어요.
- 🤖 모델 설정을 `expense-agent`라는 에이전트로 저장할 수 있어요.
- 🔎 웹 검색과 📄 파일 검색 도구를 연결해 회사 비용 정책에 근거한 답변을 만들 수 있어요.
- 🌐 에이전트를 웹 앱에서 미리보고, Azure AI Projects SDK 기반 클라이언트 코드 구조를 확인할 수 있어요.
## 🧠 미리 알아두기

- **생성형 AI 모델** : 학습한 패턴을 바탕으로 새로운 텍스트, 이미지, 코드 등을 생성하는 모델이에요.
- **LLM과 SLM** : LLM은 대규모 언어 모델, SLM은 더 작고 가벼운 언어 모델이에요. 목적, 비용, 속도에 따라 선택해요.
- **시스템 프롬프트** : 모델의 역할, 답변 범위, 말투, 금지사항을 지정하는 상위 수준의 지시문이에요.
- **에이전트** : 모델과 지시문, 도구를 하나의 실행 가능한 AI 구성으로 묶은 개체예요.
- **도구(Tool)** : 에이전트가 웹을 검색하거나 문서를 조회하는 등 모델 자체만으로 하기 어려운 작업을 수행하게 해요.
- **그라운딩(Grounding)** : 회사 문서처럼 신뢰할 수 있는 자료를 연결해 답변의 근거와 정확성을 높이는 방식이에요.
## ✅ 시작 전 체크리스트

- [ ] ☁️ Azure 구독이 있는 계정으로 Microsoft Foundry에 로그인할 수 있어요.
- [ ] 🔑 리소스 그룹과 Foundry 리소스를 만들 권한이 있어요.
- [ ] 📦 모델 배포에 사용할 수 있는 지역별 할당량(Quota)이 있어요.
- [ ] 💻 크롬 또는 엣지 브라우저를 준비했어요.
- [ ] 📄 `expenses_policy.docx` 파일을 내려받을 수 있어요.
> **비용과 보안 안내**
>
> 모델 배포와 호출에는 사용량에 따른 요금이 발생할 수 있어요. API 키는 워크북, 화면 캡처, 과제 파일에 기록하지 마세요. 실습이 끝나면 마지막 **🧹 정리하기** 단계까지 완료해 주세요.
>

---

# 👣 Task 1. Microsoft Foundry 프로젝트 만들기

Foundry는 프로젝트 단위로 모델, 데이터, 도구와 에이전트를 관리해요.

- 1️⃣ 브라우저에서 [Microsoft Foundry](https://ai.azure.com)를 열고 Azure 계정으로 로그인해요.
```plain text
https://ai.azure.com
```

- 2️⃣ 상단 도구 모음에서 **New Foundry** 옵션을 활성화해요. 새 프로젝트 생성 화면이 나오면 고유한 프로젝트 이름을 입력하고 **Advanced options**를 펼쳐요.
| 설정 | 입력값 |
|---|---|
| Foundry resource | 사용 가능한 고유한 리소스 이름 |
| Subscription | 내 Azure 구독 |
| Resource group | 새로 만들거나 기존 그룹 선택 |
| Region | [Microsoft Foundry 권장 지역](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#region-availability) 중 하나 |

> **권한 오류가 발생한다면**
>
> 구독 정책에 따라 권장 리소스 자동 설정 옵션을 해제해야 할 수 있어요. 리소스 생성 권한이 없다면 관리자에게 역할을 확인해 주세요.
>

- 3️⃣ **Create**를 선택하고 프로젝트 생성이 완료될 때까지 기다려요. 완료되면 아래와 비슷한 홈 화면이 열려요.
![Microsoft Foundry 프로젝트 홈 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry-portal-home.png)
### ✍️ 내 프로젝트 정보

| 항목 | 내 설정 |
|---|---|
| 프로젝트 이름 |  |
| 리소스 그룹 |  |
| 지역 |  |

---

# 👣 Task 2. 생성형 AI 모델 배포하기

생성형 AI 앱과 에이전트의 중심에는 언어 모델이 있어요. 이번 실습에서는 `gpt-5-mini`를 사용해요.

- 1️⃣ **Discover** 페이지에서 **Models** 탭을 선택해 모델 카탈로그를 열어요.
![Microsoft Foundry 모델 카탈로그](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/0-foundry-models.png)
- 2️⃣ `gpt-5-mini`를 검색해 모델 상세 페이지를 열고 특징과 기능을 확인해요.
![gpt-5-mini 모델 상세 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/gpt-5-mini.png)
- 3️⃣ **Deploy**를 선택하고 기본 설정으로 배포해요. 배포에는 약간의 시간이 걸릴 수 있어요.
> **할당량 부족 메시지가 나타난다면**
>
> 같은 지역에서 사용할 수 있는 `gpt-5`, `gpt-5.1` 등 다른 채팅 모델을 선택하거나, 모델 할당량이 있는 다른 지역에 새 프로젝트를 만들 수 있어요.
>

- 4️⃣ 배포가 완료되면 자동으로 열리는 모델 플레이그라운드를 확인해요.
![모델 플레이그라운드](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/0-model-playground.png)
### 🔍 중간 점검 퀴즈 1

Q. 모델 카탈로그에서 모델을 선택하는 것과 모델을 배포하는 것은 어떤 차이가 있을까요?

<details>
<summary>정답 확인하기</summary>

카탈로그에서 모델을 선택하는 것은 모델의 기능과 조건을 살펴보는 단계이고, 배포는 해당 모델을 내 Azure 리소스에서 API로 호출할 수 있는 실행 상태로 만드는 단계예요.

</details>

---

> **연관 기출문제**
>
> 모델 카탈로그에서 모델을 찾고 기본 설정으로 배포한 이번 단계는 **Q043 · Foundry 모델 배포 전제 판단**, **Q050 · 다양한 모델 비교·배포 위치**와 연결됩니다. 두 문제의 상세 해설은 실습01에서 확인합니다.
>

---

# 👣 Task 3. 모델과 대화하며 문맥 확인하기

플레이그라운드에서는 프롬프트를 입력하고 모델의 답변을 바로 비교할 수 있어요.

- 1️⃣ 왼쪽 탐색 창 아래의 접기 버튼을 사용해 작업 공간을 넓혀요.
- 2️⃣ **Chat** 창에 다음 질문을 입력하고 답변을 확인해요.
```plain text
In the context of a business, what is expense management?
비즈니스 관점에서 비용 관리란 무엇입니까?
```

![비용 관리 질문에 대한 모델 답변](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/0-chat-response.png)
- 3️⃣ 이어서 다음 질문을 순서대로 입력해요.
```plain text
Tell me about per-diem allowances.
일비(per-diem) 수당에 대해 알려주세요.
```

```plain text
How are they reimbursed?
그들은 어떻게 비용을 상환받나요?
```

- 4️⃣ 마지막 질문의 `they`가 무엇을 의미하는지 모델이 앞선 대화를 이용해 해석하는지 확인해요.
> **대화 기록과 문맥**
>
> 채팅 앱은 일반적으로 이전 대화 내용을 다음 요청에 함께 포함해요. 그래서 모델은 짧은 후속 질문도 앞선 대화의 주제와 연결해 이해할 수 있어요.
>

### 📝 관찰 기록

- 첫 번째 답변에서 새롭게 알게 된 내용:
- 후속 질문에서 문맥이 유지된 근거:
- 답변 중 사실 확인이 필요해 보이는 내용:
---

# 👣 Task 4. 모델 호출용 클라이언트 코드 확인하기

플레이그라운드에서 만족스러운 답변을 얻었다면 REST API나 SDK로 모델을 앱에 연결할 수 있어요.

- 1️⃣ **Chat** 창에서 **Call model** 탭을 열어요.
- 2️⃣ 코드 옵션을 아래처럼 선택해요.
| 옵션 | 선택값 |
|---|---|
| Language | Python |
| Authentication | Key authentication |

- 3️⃣ 표시되는 샘플 코드의 구조를 확인해요.
```python
from openai import OpenAI

endpoint = "https://<your-resource>.services.ai.azure.com/openai/v1"
deployment_name = "gpt-5-mini"
api_key = "<your-api-key>"

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

response = client.responses.create(
    model=deployment_name,
    input="What is the capital of France?",
)

print(response.output_text)
```

이 코드는 다음 순서로 동작해요.

1. Foundry 리소스의 OpenAI 엔드포인트와 API 키로 클라이언트를 생성해요.
2. `responses.create`로 배포된 모델에 프롬프트를 전송해요.
3. 생성된 답변을 콘솔에 출력해요.
> **API 키는 비밀 정보예요**
>
> 실제 프로젝트에서는 API 키를 코드에 직접 입력하거나 GitHub에 업로드하지 말고, 환경 변수나 비밀 관리 서비스를 사용하세요.
>

---

> **연관 기출문제**
>
> Task 4에서 확인한 `endpoint`, `api_key`, `deployment_name`과 `model` 값은 **Q012 · Azure OpenAI 배포 연결 값**, **Q023 · 모델 배포와 추론 설정 판단**, **Q030 · 배포 모델 호출에 필요한 정보**와 연결됩니다. 세 문제의 상세 해설은 실습01에서 확인합니다.
>

---

# 👣 Task 5. 시스템 프롬프트로 답변 범위 제어하기

이제 모델을 회사 비용 처리 전용 도우미로 설정해 봐요.

- 1️⃣ **Chat** 탭으로 돌아간 뒤 오른쪽 위의 **New chat**을 선택해 이전 대화 기록을 지워요.
- 2️⃣ 왼쪽 **Instructions** 영역에 다음 시스템 프롬프트를 입력해요.
```plain text
You are a helpful AI assistant who supports employees with expense claims. Provide concise, accurate information only on topics related to expenses. Do not provide any information about topics that are not directly related to expenses.

당신은 직원의 경비 청구 업무를 지원하는 유용한 AI 비서입니다. 경비와 관련된 주제에 대해서만 간결하고 정확한 정보를 제공합니다. 경비와 직접적인 관련이 없는 주제에 대해서는 정보를 제공하지 않습니다.
```

- 3️⃣ 업무 범위 안의 질문을 입력해요.
```plain text
What's a purchasing card?
구매 카드란 무엇인가요?
```

- 4️⃣ 업무 범위 밖의 질문을 입력하고 이전과 답변이 어떻게 달라졌는지 비교해요.
```plain text
What's the capital of Spain?
스페인의 수도는 어디인가요?
```

### 📊 비교 기록

| 질문 유형 | 모델의 반응 |
|---|---|
| 비용 처리 관련 질문 |  |
| 비용 처리와 무관한 질문 |  |

클라이언트 코드에서는 시스템 프롬프트를 `instructions` 매개변수로 전달할 수 있어요.

```python
response = client.responses.create(
    model=deployment_name,
    instructions="""
        You are a helpful AI assistant who supports employees with expense claims.
        Provide concise, accurate information only on topics related to expenses.
        Do not provide any information about topics that are not directly related to expenses.
    """,
    input="What kinds of business expense are typically reimbursed by employers?",
)
```

### 🔍 중간 점검 퀴즈 2

Q. 시스템 프롬프트와 사용자가 입력하는 일반 프롬프트는 어떤 차이가 있을까요?

<details>
<summary>정답 확인하기</summary>

시스템 프롬프트는 AI의 역할과 지속적인 행동 규칙을 설정하고, 사용자 프롬프트는 매 대화에서 처리할 구체적인 질문이나 작업을 전달해요.

</details>

---

# 👣 Task 6. 모델 설정을 에이전트로 저장하기

모델, 시스템 프롬프트와 도구를 하나의 개체로 묶으면 반복해서 사용할 수 있는 에이전트가 돼요.

- 1️⃣ 모델 플레이그라운드 오른쪽 위에서 **Save as agent**를 선택해요.
- 2️⃣ 에이전트 이름을 다음과 같이 입력해요.
```plain text
expense-agent
```

- 3️⃣ 에이전트가 생성되면 전용 Agent Playground가 열려요.
![Agent Playground 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/agent-playground.png)
- 4️⃣ 다음 질문을 입력해 에이전트가 자신의 역할을 이해하는지 확인해요.
```plain text
Who are you?
너에 대해 설명해 줘.
```

- 5️⃣ 비용 관련 질문을 입력해요.
```plain text
How much can I claim for a taxi?
택시비로 얼마까지 청구할 수 있나요?
```

현재 답변은 일반적인 학습 데이터에 기반하므로 회사의 실제 규정과 다를 수 있어요. 다음 Task에서 회사 정책 문서를 연결해 정확도를 높여요.

---

# 👣 Task 7. 에이전트에 웹 검색과 회사 문서 연결하기

에이전트는 도구를 이용해 최신 정보를 검색하거나 회사 내부 문서를 조회할 수 있어요.

## 🌐 7-1. 웹 검색 도구 확인하기

- 1️⃣ 왼쪽 패널에서 **Tools**를 펼쳐요.
- 2️⃣ **Web search**가 이미 추가되어 있는지 확인해요. 없다면 Tools 드롭다운에서 추가하고 **Save**를 선택해요.
- 3️⃣ 다음 질문을 입력해 웹 검색 사용 여부를 확인해요.
```plain text
Find me a credit card that's good for business expenses.
사업 경비용으로 좋은 신용카드를 찾아주세요.
```

웹 검색은 공개 인터넷의 최신 정보를 찾는 데 유용하지만, 회사 내부 비용 규정은 알 수 없어요.

## 📄 7-2. 비용 정책 문서 연결하기

- 1️⃣ 새 브라우저 탭에서 [expenses_policy.docx](https://microsoftlearning.github.io/mslearn-ai-fundamentals/data/expenses_policy.docx)를 내려받아요.
- 2️⃣ Agent Playground로 돌아와 **Tools** 영역에서 파일을 업로드해 새 인덱스를 만들어요.
- 3️⃣ 기본 인덱스 이름을 사용하고 생성된 인덱스를 에이전트에 연결해요.
- 4️⃣ 화면 위쪽의 **Save**를 선택해 에이전트 정의를 저장해요.
- 5️⃣ 문서를 연결하기 전과 같은 질문을 다시 입력해요.
```plain text
How much can I claim for a taxi?
택시비로 얼마까지 청구할 수 있나요?
```

- 6️⃣ 추가 질문도 시도해요.
```plain text
What about a hotel?
호텔은요?
```

```plain text
Can I claim the cost of my dinner?
저녁 식사 비용을 청구할 수 있나요?
```

### 📊 연결 전·후 비교

| 구분 | 답변 특징 |
|---|---|
| 정책 문서 연결 전 | 일반적인 비용 처리 지식에 기반한 답변 |
| 정책 문서 연결 후 | 업로드한 회사 비용 정책을 근거로 한 구체적인 답변 |

> **그라운딩의 핵심**
>
> 모델을 다시 학습시키지 않아도 파일 검색 도구를 통해 회사 문서를 조회하고, 해당 내용을 근거로 답하도록 만들 수 있어요.
>

## 🧾 7-3. YAML 정의 확인하기

오른쪽의 **YAML** 탭을 열어 에이전트 정의에 지시문과 도구가 포함되어 있는지 확인해요.

```yaml
name: expense-agent
definition:
  kind: prompt
  model: gpt-5-mini
  instructions: >
    You are a helpful AI assistant who supports employees with expense claims.
  tools:
    - type: web_search
    - type: file_search
      vector_store_ids:
        - <your-vector-store-id>
status: active
```

### 🔍 중간 점검 퀴즈 3

Q. 웹 검색과 파일 검색은 각각 어떤 질문에 더 적합할까요?

<details>
<summary>정답 확인하기</summary>

웹 검색은 공개 인터넷의 최신 정보나 외부 자료를 찾는 데 적합하고, 파일 검색은 회사 정책·수업 자료처럼 지정한 문서에서 근거를 찾는 데 적합해요.

</details>

---

# 👣 Task 8. 에이전트 웹 앱 미리보기

완성된 에이전트를 기본 웹 채팅 화면에서 시험해 봐요.

- 1️⃣ Agent Playground의 채팅 창 위쪽에서 **Publish** 드롭다운을 열어요.
- 2️⃣ **Preview web app**을 선택해 새 탭에서 미리보기 앱을 열어요.
- 3️⃣ 다음 질문을 입력하고 응답을 확인해요.
```plain text
How do I submit an expense claim?
경비 청구는 어떻게 하나요?
```

![에이전트 미리보기 웹 앱](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/agent-preview.png)
### 📸 실습 인증

- [ ] 에이전트 이름이 보이는 화면을 캡처했어요.
- [ ] 회사 비용 정책에 근거한 답변을 캡처했어요.
- [ ] 화면에 API 키나 민감 정보가 노출되지 않았는지 확인했어요.
---

# 👣 Task 9. 에이전트 클라이언트 코드 실행하기

Foundry 프로젝트 안의 에이전트는 Azure AI Projects SDK를 이용해 앱에서 호출할 수 있어요.

- 1️⃣ Agent Playground에서 **Chat** 탭을 **Call agent** 탭으로 전환해요.
- 2️⃣ 표시되는 샘플 코드의 구조를 확인해요.
```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

endpoint = "https://<your-resource>.services.ai.azure.com/api/projects/<your-project>"

project_client = AIProjectClient(
    endpoint=endpoint,
    credential=DefaultAzureCredential(),
)

my_agent = "expense-agent"
my_version = "2"

openai_client = project_client.get_openai_client()

response = openai_client.responses.create(
    input=[{"role": "user", "content": "Tell me what you can help with."}],
    extra_body={
        "agent_reference": {
            "name": my_agent,
            "version": my_version,
            "type": "agent_reference"
        }
    },
)

print(response.output_text)
```

> **에이전트 호출은 Entra ID 인증을 사용해요**
>
> 프로젝트에는 권한이 필요한 리소스가 포함될 수 있으므로 에이전트 연결에는 키 인증이 지원되지 않아요. `DefaultAzureCredential`을 통해 Microsoft Entra ID로 인증해요.
>

이 코드는 프로젝트에 접근하고, 에이전트를 호출하고, 응답을 받는 세 단계로 동작해요. 프로젝트에는 권한이 필요한 리소스가 포함될 수 있기 때문에, 이 코드를 실제 앱으로 만들 때는 `DefaultAzureCredential`을 통해 Microsoft Entra ID로 인증해야 해요.

---

# 🧩 미니 챌린지

기본 실습을 완료했다면 아래 중 하나를 선택해 도전해 보세요.

- 🎭 시스템 프롬프트의 말투를 `친절한 대학 행정 담당자`로 바꾸고 답변 변화를 비교해요.
- 📏 답변을 세 문장 이내로 제한하는 규칙을 추가해요.
- 🚫 회사 정책 문서에 없는 내용은 추측하지 말고 모른다고 답하도록 지시해요.
- 🧪 문서 연결 전·후에 동일한 질문 세 개를 실행해 정확도 차이를 기록해요.
- 🔍 웹 검색 결과와 회사 문서가 충돌할 때 회사 문서를 우선하도록 규칙을 추가해요.
# ✅ 완료 체크리스트

- [ ] Microsoft Foundry 프로젝트를 만들었어요.
- [ ] 생성형 AI 모델을 배포하고 플레이그라운드에서 대화했어요.
- [ ] Python 모델 호출 샘플 코드를 확인했어요.
- [ ] 시스템 프롬프트로 비용 처리 전용 역할을 설정했어요.
- [ ] `expense-agent`를 만들었어요.
- [ ] 웹 검색과 비용 정책 파일 검색 도구를 연결했어요.
- [ ] 에이전트 미리보기 웹 앱을 테스트했어요.
- [ ] Call agent 탭에서 에이전트 호출 샘플 코드를 확인했어요.
- [ ] API 키와 민감 정보가 화면 캡처에 포함되지 않았는지 확인했어요.
# 💬 학습 회고

1. 시스템 프롬프트가 답변에 가장 크게 영향을 준 부분은 무엇이었나요?
2. 모델의 일반 지식과 회사 문서 기반 답변은 어떻게 달랐나요?
3. 웹 검색과 파일 검색을 함께 사용하는 이유는 무엇인가요?
4. 이 에이전트를 대학 생활이나 팀 프로젝트에 적용한다면 어떤 업무를 맡기고 싶나요?
5. 에이전트의 답변을 사람이 최종 확인해야 하는 이유는 무엇인가요?
# 🧹 정리하기

실습을 마쳤다면 불필요한 요금이 발생하지 않도록 리소스를 정리해요.

- 1️⃣ [Azure Portal](https://portal.azure.com)을 열어요.
- 2️⃣ 이번 실습에서 사용한 리소스 그룹으로 이동해요.
- 3️⃣ **Delete resource group**을 선택해요.
- 4️⃣ 리소스 그룹 이름을 입력하고 삭제를 확인해요.
- [ ] 리소스 그룹 삭제를 완료했어요.
