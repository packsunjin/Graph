# 05. Azure에서 생성형 AI 및 에이전트 시작하기 | AI-901 | 5화

> **05. Azure에서 생성형 AI 및 에이전트 시작하기 | AI-901 | 제5화**
>
> 이번 영상에서는 **수많은 AI 모델 중에서 내 목적에 맞는 모델을 어떻게 고르고, 직접 시험한 뒤, 실제 일을 수행하는 Agent로 발전시키는지** 배웁니다.
>
> 모델 종류와 설정이 많아 처음엔 복잡해 보입니다. 메뉴를 외우려 하지 말고 **찾기 → 비교하기 → 시험하기 → Agent로 만들기 → 지식과 도구 연결하기** 순서에 집중하세요.
>

## 🤔 영상을 보기 전에 생각해 보기

AI 도우미를 하나 만든다고 생각해 보세요.

> “질문에 답하고, 회사 정보를 찾아보고, 필요하면 실제 작업도 해 주는 AI 도우미를 만들고 싶어요.”

그러면 가장 먼저 이런 질문이 생깁니다.

- 어떤 AI 모델을 사용해야 할까요?
- 큰 모델이 항상 더 좋은 모델일까요?
- 모델을 선택하기 전에 직접 시험해 볼 수 있을까요?
- 모델에게 역할과 행동 규칙을 어떻게 알려줄까요?
- 회사 문서를 참고하게 하려면 어떻게 해야 할까요?
- 단순히 답변하는 모델을 실제 일을 수행하는 Agent로 어떻게 바꿀까요?
> **이번 영상의 핵심 질문**
>
> “Microsoft Foundry에서 적합한 모델을 고르고, 검증하고, 실제 업무를 수행하는 Agent로 만드는 과정은 어떻게 이루어질까요?”
>

---

## 🎯 이번 시간의 목표

영상을 다 보고 나면 아래 내용을 내 말로 설명할 수 있게 됩니다.

- Microsoft Foundry의 **Model catalog**가 어떤 역할을 하는지 설명할 수 있다.
- Microsoft가 직접 제공·관리하는 모델과 Partner / Community 모델의 차이를 대략 이해한다.
- 모델을 선택할 때 **Deployment, Version, Rate Limit, Guardrail**을 왜 확인해야 하는지 설명할 수 있다.
- 코드를 작성하기 전에 **Model Playground에서 먼저 시험하는 이유**를 설명할 수 있다.
- 생성형 AI 모델을 사용할 때 **Instructions · Input · Parameters**를 구분할 수 있다.
- 모델과 Agent의 차이를 설명할 수 있다.
- Agent에 **지식(Knowledge)**과 **도구(Tools)**를 연결하면 무엇이 달라지는지 이해한다.
- API Key 또는 Microsoft Entra ID를 이용해 애플리케이션에서 모델이나 Agent에 안전하게 연결한다는 흐름을 이해한다.
---

## 🕒 영상과 함께 따라가기

| 영상 구간 | 영상에서 배우는 내용 | 내가 이해할 포인트 |
|---|---|---|
| 0:07 ~ 2:03 | 어떤 모델을 선택해야 하는가? | 모델 선택은 Agent의 동작과 품질에 직접 영향을 주므로 목적에 맞게 선택해야 한다. |
| 2:04 ~ 6:29 | Microsoft Foundry Models와 모델 선택 기준 | Model catalog에서 모델을 찾고 Deployment·Version·Rate Limit·Guardrail 등을 비교한다. |
| 6:30 ~ 11:01 | 생성형 AI 모델 사용과 Playground | 코드부터 작성하지 말고 Playground에서 Prompt와 설정을 먼저 시험한다. |
| 11:02 ~ 15:20 | Model을 Agent로 발전시키기 | 잘 동작하는 Model에 지속적인 Instructions, Knowledge, Tools를 연결해 Agent를 만든다. |
| 15:28 ~ 19:44 | GPT-4.1 Mini 모델 테스트와 Token 확인 | 대화가 길어질수록 입력에 대화 기록이 포함되어 Token 사용량도 달라질 수 있다. |
| 19:45 ~ 25:17 | Code 화면과 인증 방식 | Endpoint·모델·인증 정보가 코드에 어떻게 연결되는지 큰 구조를 확인한다. |
| 25:18 ~ 30:53 | Expense Agent 생성 | System Instructions를 설정하고 Model 설정을 Agent로 저장한다. |
| 30:54 ~ 34:24 | 회사 문서를 Knowledge로 연결 | File Search를 사용하면 일반적인 답이 아니라 회사 정책 문서를 근거로 답할 수 있다. |
| 34:25 ~ 39:44 | Agent Preview와 코드에서 호출 | 완성한 Agent를 미리 시험하고 Python/C# 등의 애플리케이션에서 호출할 수 있다. |

---

## 🧭 1. 모델을 ‘골라야’ 하는 이유

생성형 AI 모델은 모두 똑같지 않습니다.

모델마다 잘하는 일, 실행 방식, 속도, 처리량, 업데이트 방식, 안전 정책 등이 다를 수 있습니다.

예를 들어:

- 사내 HR Assistant → 안정성, 보안, 기업 지원이 중요할 수 있습니다.
- 전문 의료·법률 분야 → 특정 분야에 특화된 모델이 더 적합할 수 있습니다.
- 많은 고객이 동시에 사용하는 Chatbot → 높은 처리량이 중요할 수 있습니다.
> **초보자라면 이렇게 기억하세요.**
>
> “가장 유명한 모델”을 고르는 것이 아니라 **내가 하려는 일에 맞는 모델**을 고르는 것이 중요합니다.
>

---

## 🗂️ 2. Microsoft Foundry Model catalog

Microsoft Foundry는 여러 AI 모델을 **찾고, 비교하고, 고르고, 쓰는 공간**입니다.

Model catalog에는 크게 두 종류의 모델이 있습니다.

| 구분 | 쉽게 이해하기 | 영상 속 설명 |
|---|---|---|
| **Microsoft가 직접 제공·관리하는 모델** | Microsoft가 Azure에서 제공하고 관리하는 모델 | Azure OpenAI 모델 및 Microsoft가 직접 관리하는 일부 모델 |
| **Partner / Community 모델** | 연구기관·오픈소스 커뮤니티·전문 AI 제공자의 모델 | 특정 전문 분야나 특수한 용도에 더 적합할 수 있음 |

> **Model catalog = 모델을 고르는 진열대**
>
> 여러 모델을 한곳에서 보고, 설명과 특징을 확인한 뒤 내 목적에 맞는 후보를 선택한다고 생각하면 쉽습니다.
>

---

## 🔎 3. 모델을 고를 때 비교할 것

영상에서 특히 강조하는 네 가지입니다.

| 확인 항목 | 초보자용 설명 | 예시 |
|---|---|---|
| **Deployment Type** | 모델을 어떤 방식으로 배포하고 어떤 처리 조건을 사용할 것인가? | 서비스의 규모와 운영 요구사항에 따라 적합한 배포 방식과 처리 조건이 달라질 수 있음 |
| **Version & Update** | 모델 버전을 고정할지, 새로운 버전으로 자동 업데이트할지 | 금융·의료처럼 일관성이 중요한 업무는 고정 버전을 선호할 수 있음 |
| **Rate Limit** | 얼마나 빠르고 많이 요청을 처리할 수 있는가? | 대규모 고객지원 Bot은 작은 사내 Assistant보다 높은 처리량이 필요할 수 있음 |
| **Guardrail / Responsible AI** | 위험하거나 부적절한 결과를 줄이는 안전 장치가 있는가? | 유해하거나 부적절한 콘텐츠 생성을 제한 |

### Rate Limit에서 Token이 나오는 이유

영상에서는 예시로 **Tokens Per Minute(TPM)**를 소개합니다.

지금은 이 정도만 알면 됩니다.

> TPM = “이 모델이 1분 동안 처리할 수 있도록 허용된 Token 양과 관련된 처리 한도”

많은 사용자가 동시에 질문하는 서비스라면 작은 내부 실습보다 더 높은 처리량이 필요할 수 있습니다.

---

## 🧪 4. 코딩하기 전에 Playground에서 먼저 시험하기

영상에서 가장 강조하는 원칙입니다.

> **Before you write code, you experiment.**

Model Playground는 코드를 작성하지 않고도 모델을 직접 시험해 볼 수 있는 **연습 공간**입니다.

여기서 해 볼 수 있는 것은 다음과 같습니다.

- 여러 Prompt 입력하기
- 답변 결과 비교하기
- 지침 바꾸기
- 창의성이나 응답 길이 조절하기
- 잘 동작하는 설정을 찾기
> **왜 먼저 Playground를 사용할까요?**
>
> 코드 문제와 Prompt 문제를 동시에 해결하려 하면 무엇이 잘못되었는지 찾기 어려워집니다.
>
> 먼저 Playground에서 원하는 응답이 나오는지 확인하고, 그 다음 코드로 옮기면 훨씬 이해하기 쉽습니다.
>

---

## 🎛️ 5. 모델을 사용할 때 설정하는 세 가지

생성형 AI 모델을 쓸 때는 크게 **Instructions · Input · Parameters** 세 가지를 설정합니다.

| 요소 | 하는 일 | 예시 |
|---|---|---|
| **Instructions / System Prompt** | AI의 역할·행동 방식·제한을 정함 | “당신은 친절한 HR Assistant입니다. 법률 조언은 하지 마세요.” |
| **Input / User Prompt** | 사용자가 지금 실제로 요청하는 내용 | “내일 오전 10시 회의를 알려주는 친근한 이메일을 작성해 줘.” |
| **Parameters** | 답변이 얼마나 창의적이고 길게 나올지 등을 조절 | 정확한 요약은 낮은 창의성, 마케팅 문안은 더 높은 창의성 |

### 좋은 User Prompt의 차이

단순히

> “이메일 써줘.”

라고 하기보다

> “내일 오전 10시 회의를 다시 알려주는 친근한 이메일을 작성해 줘.”

처럼 **목적과 상황을 구체적으로 알려주면** 더 원하는 답을 얻기 쉽습니다.

---

## 🤖 6. Model과 Agent의 차이

이번 영상에서 반드시 구분해야 할 대목입니다.

| 구분 | Model | Agent |
|---|---|---|
| 중심 역할 | 질문에 답하거나 콘텐츠 생성 | 목표를 달성하기 위해 실제 작업 수행 |
| Instructions | 현재 요청에 따라 설정 | 역할과 행동 지침을 지속적으로 유지 |
| Knowledge | 입력된 문맥을 중심으로 답변 | 문서·내부 데이터·승인된 정보에 연결 가능 |
| Tools | 기본적으로 답변 생성 | 검색·이메일·업무 시스템 등과 연결해 행동 가능 |

영상은 이 차이를 한 줄로 정리합니다.

> **Model은 질문에 답하고, Agent는 일을 처리하도록 설계됩니다.**

---

## 🧩 7. Agent가 만들어지는 과정

잘 동작하는 Model 설정을 찾았다면 다음은 Agent입니다.

**잘 동작하는 Model → 지속적인 Instructions → Knowledge 연결 → Tools 연결 → Agent 테스트 → 애플리케이션 연결**

### Instructions = Agent의 직무 설명서

예를 들어 Project Assistant에게 다음과 같이 역할을 줄 수 있습니다.

> “프로젝트 진행 상황을 추적하고 명확한 상태 보고서를 작성합니다. 최종 비즈니스 결정은 하지 않습니다.”

이 지침을 Agent에 저장하면 대화할 때마다 역할을 처음부터 다시 설명할 필요가 줄어듭니다.

### Knowledge = Agent가 참고할 업무 자료

예를 들어 Expense Agent가 회사 경비 정책을 정확히 답하려면 일반 인터넷 정보만으로는 부족합니다.

회사 경비 규정 문서를 연결하면:

**일반적인 답변 → 회사 정책 문서 검색 → 문서에 근거한 답변**

으로 바뀔 수 있습니다.

### Tools = Agent가 실제 행동하는 방법

Tool을 사용하면 Agent가 단순히 말하는 것을 넘어 다음과 같은 일을 수행할 수 있습니다.

- 문서 검색
- 이메일 보내기
- 업무 시스템 정보 확인
- 필요한 작업 실행
> **한 문장으로 기억하기**
>
> Model은 **생각하고 답하는 능력**, Instructions는 **업무 규칙**, Knowledge는 **참고 자료**, Tools는 **행동 수단**입니다.
>

---

## 🧾 8. 데모에서 만든 Expense Agent

영상 실습에서는 기존 GPT-4.1 Mini 모델로 **Expense Agent**를 만듭니다.

### ① 먼저 일반 모델로 시험해 봅니다

Ada Lovelace나 ELIZA Chatbot에 대해 질문하고, 후속 질문을 통해 대화의 문맥이 유지되는지 확인합니다.

### ② Token 사용량을 확인합니다

대화가 이어지면 이전 대화 내용도 입력 문맥에 포함될 수 있기 때문에 Input Token이 달라질 수 있습니다.

> **Input Token** = 모델에게 보내는 Prompt와 대화 문맥 등에 사용되는 Token
>
> **Output Token** = 모델이 생성한 답변에 사용되는 Token
>

### ③ System Instructions를 바꿉니다

일반 AI Assistant를 다음과 같은 전문 역할로 바꿉니다.

> “직원 경비 청구를 지원하고, 이 주제에 대해서만 정확한 정보를 제공하는 AI Assistant”

그러면 경비와 무관한 질문에는 자신의 역할 범위를 벗어난다고 답하게 됩니다.

### ④ 설정을 Agent로 저장합니다

잘 동작하는 모델과 Instructions를 **Expense Agent**라는 이름으로 저장합니다.

이후 Agent 정의에는 Model, Instructions, Parameters, Tools 등의 정보가 포함됩니다.

---

## 📄 9. 회사 문서를 연결했을 때의 변화

Expense Agent에게

> “택시 비용은 얼마까지 청구할 수 있나요?”

라고 물어도 회사 규정을 모르면 정확한 회사 기준을 답할 수 없습니다.

그래서 영상에서는 회사 Expense Policy 문서를 업로드하고 **File Search** 도구를 연결합니다.

**회사 정책 문서 → Indexing → File Search Tool → Agent가 관련 내용 검색 → 정책에 근거한 답변**

그 결과 Agent는 일반적인 인터넷 정보가 아니라 업로드한 회사 문서에서 택시·호텔·식비 등의 정책을 찾아 답하게 됩니다.

> **중요한 차이**
>
> “AI에게 회사 규정을 아느냐고 묻는 것”과 **“회사 규정 문서를 실제로 연결해 그 문서를 찾아 답하게 하는 것”**은 다릅니다.
>

---

## 🔐 10. 코드에서 Model이나 Agent를 사용할 때

영상에서는 Python, JavaScript, C#, REST 등 여러 방식을 보여 줍니다.

코드를 외우지 마세요. 다음 구조만 잡으면 됩니다.

**애플리케이션 → Endpoint → 인증 → Model 또는 Agent → Response**

### 코드에서 자주 보이는 요소

| 요소 | 초보자용 설명 |
|---|---|
| **Endpoint** | 애플리케이션이 Foundry를 찾아가는 주소 |
| **Model / Agent 이름** | 어떤 AI를 사용할지 지정 |
| **API Key** | 접근 권한을 확인하는 비밀 키 |
| **Microsoft Entra ID** | 사용자나 애플리케이션의 신원을 기반으로 인증 |
| **Input** | 사용자가 AI에게 보내는 질문이나 요청 |
| **Response** | Model 또는 Agent가 돌려주는 결과 |

영상에서는 API Key 방식뿐 아니라 Microsoft Entra ID를 이용한 인증 방식도 확인합니다.

구현 코드는 넣어 두고 **“AI 서비스를 쓰려면 Endpoint와 인증이 필요하다”** 이것만 기억하세요.

---

## 🧪 11. 이번 데모에서 한 일 한눈에 보기

1. Microsoft Foundry 프로젝트에서 기존 GPT-4.1 Mini 모델을 확인합니다.
2. Model과 대화하며 결과와 Token 사용량을 확인합니다.
3. Code 화면에서 Python/JavaScript, API 방식, 인증 방식 등을 살펴봅니다.
4. System Instructions를 수정해 Expense 전용 Assistant로 만듭니다.
5. 잘 동작하는 설정을 **Expense Agent**로 저장합니다.
6. Agent의 Model·Instructions·Parameters·Tools 구성을 확인합니다.
7. 회사 Expense Policy 문서를 업로드합니다.
8. Web Search 대신 File Search를 연결합니다.
9. 택시·호텔 등 회사 정책 관련 질문으로 답변을 확인합니다.
10. Agent Preview와 Python/C# 코드에서 Agent 호출 구조를 확인합니다.
---

## 📝 시험 문제로 확인하기

이번에 배운 개념과 바로 연결되는 문제은행 문항입니다.

### ① Model catalog를 쓰는 곳

[📝 Q050 · 다양한 모델 비교·배포 위치](https://app.notion.com/p/a03a6598e25a8388bc7881edc3d5cd66)

**이번 영상과 연결:** 여러 모델을 무작정 선택하지 않고 Model catalog에서 찾아보고 비교한 뒤 사용하는 흐름을 배웠습니다.

### ② 배포 전에 꼭 재학습을 해야 하는지

[📝 Q043 · Foundry 모델 배포 전제 판단](https://app.notion.com/p/88da6598e25a83f384c281c54c8da552)

**이번 영상과 연결:** Foundry에 준비된 모델을 선택해 시험하고 사용할 수 있으며, 모든 모델을 사용 전에 반드시 재학습해야 하는 것은 아닙니다.

### ③ Agent의 역할과 행동을 정하는 것

[📝 Q003 · 에이전트 역할과 행동 설정](https://app.notion.com/p/989a6598e25a830ab20b81a875b21f38)

[📝 Q010 · 에이전트 역할 정의용 프롬프트](https://app.notion.com/p/309a6598e25a83f899b50174c15fb4b2)

**이번 영상과 연결:** Expense Agent가 어떤 질문에 답하고 무엇을 하지 말아야 하는지는 System Instructions로 정의했습니다.

### ④ Model과 Agent의 동작 차이

[📝 Q013 · 생성형 모델과 에이전트 동작 판단](https://app.notion.com/p/b71a6598e25a821db38a8169e3c86ba4)

**이번 영상과 연결:** Agent는 생성형 AI Model을 이용하면서 Knowledge와 Tools를 연결해 다음 행동을 결정하고 실제 업무를 수행할 수 있습니다.

> **문제를 풀 때 이렇게 생각해 보세요.**
>
> 문제에 `모델 탐색·비교`가 나오면 **Model catalog**, `역할·행동 규칙`이 나오면 **System Instructions**, `업무 자료 검색`이 나오면 **Knowledge/File Search**, `실제 행동 수행`이 나오면 **Agent + Tools**를 먼저 떠올려 보세요.
>

---

## ✅ 1분 핵심 정리

- **Model catalog**: 여러 AI 모델을 찾아보고 비교하는 곳
- **모델 선택**: Deployment, Version, Rate Limit, Guardrail 등을 고려
- **Playground**: 코딩하기 전에 모델과 Prompt를 시험하는 공간
- **Instructions**: AI의 역할과 행동 규칙
- **Input**: 사용자가 실제로 요청하는 내용
- **Parameters**: 응답의 창의성·길이 같은 특성 조절
- **Model**: 질문에 답하고 콘텐츠를 생성
- **Agent**: 목표를 위해 Knowledge와 Tools를 이용해 일을 수행
- **Knowledge / File Search**: 회사 문서 같은 근거 자료를 찾아 답변에 활용
- **Endpoint + 인증**: 애플리케이션이 Model이나 Agent를 안전하게 호출하기 위한 연결 요소
### 🔄 이번 영상의 전체 흐름

**Model catalog에서 후보 찾기 → 모델 비교 → Playground에서 시험 → Instructions/Input/Parameters 조정 → Agent로 저장 → Knowledge·Tools 연결 → Preview → API로 애플리케이션 연결**

---

## ☑️ 나의 학습 체크

- [ ] Model catalog가 왜 필요한지 설명할 수 있다.
- [ ] 모델 선택 시 Deployment·Version·Rate Limit·Guardrail을 확인해야 하는 이유를 말할 수 있다.
- [ ] Playground를 코드 작성 전에 사용하는 이유를 설명할 수 있다.
- [ ] Instructions와 User Input을 구분할 수 있다.
- [ ] Model과 Agent의 차이를 설명할 수 있다.
- [ ] Knowledge와 Tools가 Agent에 어떤 능력을 추가하는지 설명할 수 있다.
- [ ] File Search를 연결했을 때 답변이 왜 달라지는지 설명할 수 있다.
- [ ] Endpoint와 인증이 왜 필요한지 설명할 수 있다.
> 이번 영상의 핵심은 모델 이름을 많이 외우는 것이 아닙니다.
>
> **“목적에 맞는 모델을 찾고 → 먼저 시험하고 → 역할과 지식을 연결해 Agent로 발전시킨다”**는 과정을 이해했다면 이번 학습의 큰 흐름을 잡은 것입니다.
>
