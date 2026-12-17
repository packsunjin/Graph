# 03. Azure에서 AI 시작하기 | AI-901 | 3화

> **03. Azure에서 AI 시작하기 | AI-901 | 제3화**
>
> 이번 영상에서는 **AI가 실제로 어디에서 실행되고, 어떤 도구를 이용해 애플리케이션으로 만들어지는지** 배웁니다.
>
> Azure와 Foundry는 메뉴가 많아 처음엔 복잡해 보입니다. 메뉴를 외우려 하지 말고 **Azure가 기반을 깔고, 그 위에서 Foundry가 AI 모델·에이전트·도구·데이터를 연결한다**는 큰 구조에 집중하세요.
>

## 🤔 영상을 보기 전에 생각해 보기

메이크업 아티스트가 여러 도구를 가방에 넣어 다니듯, AI 개발자도 하나의 도구만 사용하지 않습니다.

AI 애플리케이션을 만들려면 다음과 같은 요소가 함께 필요합니다.

- AI 모델
- 데이터를 저장하고 처리할 공간
- 사용자를 확인하는 인증과 권한
- 애플리케이션과 AI를 연결하는 주소
- 외부 시스템과 연결하는 도구
- 비용·보안·운영을 관리하는 기반
> **이번 영상의 핵심 질문**
>
> “AI 모델, 데이터, 도구, 보안, 애플리케이션을 실제로 어디에서 만들고 연결할까요?”
>

---

## 🎯 이번 시간의 목표

영상을 다 보고 나면 아래 내용을 내 말로 설명할 수 있게 됩니다.

- Microsoft Azure가 AI 애플리케이션의 기반이 되는 이유를 설명할 수 있다.
- `Tenant → Subscription → Resource Group → Resource`의 관계를 구분할 수 있다.
- Microsoft Foundry Resource와 Project의 관계를 설명할 수 있다.
- Foundry에서 **Model · Agent · Tool · Knowledge**가 각각 어떤 역할을 하는지 구분할 수 있다.
- Endpoint가 애플리케이션과 Foundry를 연결하는 접점이라는 것을 이해한다.
- API Key와 Microsoft Entra ID를 이용해 접근을 보호할 수 있다는 것을 이해한다.
- REST/HTTP, JSON, SDK가 왜 등장하는지 아주 기본적인 수준에서 설명할 수 있다.
- Foundry에서 프로젝트 생성 → 모델 배포 → 테스트 → 애플리케이션 연결의 전체 흐름을 설명할 수 있다.
---

## 🕒 영상과 함께 따라가기

| 영상 구간 | 영상에서 배우는 내용 | 내가 이해할 포인트 |
|---|---|---|
| 0:07 ~ 2:11 | AI 개발자에게 필요한 도구와 이번 세션 소개 | AI 앱은 모델 하나가 아니라 모델·도구·데이터·인프라가 함께 동작한다. |
| 2:12 ~ 5:20 | Microsoft Azure와 관리 구조 | Azure는 AI가 안전하게 실행되고 확장되는 기반이다. |
| 5:27 ~ 10:16 | Microsoft Foundry 구조 | Foundry Resource 안에 Project를 만들고, 그 안에서 Model·Agent·Tool·Knowledge를 사용한다. |
| 10:16 ~ 14:14 | Endpoint·인증·REST·JSON·SDK | 애플리케이션은 Endpoint를 통해 Foundry와 통신하고 인증을 거친다. |
| 14:43 ~ 21:33 | Foundry 프로젝트 생성과 Azure Portal 확인 | Subscription·Resource Group·Region을 선택해 프로젝트를 만들고 Endpoint를 확인한다. |
| 21:34 ~ 35:42 | Foundry Portal 둘러보기 | Discover·Build·Operate 등에서 모델 탐색, 구축, 평가, 안전, 운영 기능을 사용할 수 있다. |
| 35:43 ~ 39:42 | GPT-4.1 Mini 모델 배포와 테스트 | 모델 카탈로그에서 모델을 선택하고 배포한 뒤 간단한 프롬프트로 확인한다. |
| 39:43 ~ 45:48 | 애플리케이션과 Foundry 연결 | Project Endpoint와 모델 이름을 사용하고 API Key 또는 Entra ID로 인증한다. |
| 45:49 ~ 51:42 | 연결된 AI 앱 테스트와 정리 | 대화·음성·이미지·정보 추출·안전 필터를 확인하고 실습 후 리소스를 정리한다. |

---

## ☁️ 1. Microsoft Azure라는 기반

영상에서는 Azure를 **“AI가 사는 집”**에 비유합니다.

AI 모델이 아무리 똑똑해도 실제 서비스로 사용하려면 안전하게 실행할 장소, 데이터를 저장할 공간, 사용자 접근 제어, 비용 관리, 모니터링 등이 필요합니다.

Azure는 이런 기반을 클라우드에서 제공합니다.

> **초보자라면 이렇게 기억하세요.**
>
> **Azure = AI 애플리케이션이 안전하게 실행되고 관리되는 클라우드 기반**
>

### Azure를 쓰면 편해지는 것

- 직접 서버를 구매하고 관리하지 않아도 됩니다.
- 하드웨어 장애를 직접 처리하지 않아도 됩니다.
- 사용자가 많아지면 더 큰 규모로 확장할 수 있습니다.
- 비용, 접근 권한, 보안, 모니터링을 함께 관리할 수 있습니다.
---

## 🏢 2. Azure의 구조를 건물로 이해하기

영상의 비유를 그대로 따라가면 훨씬 쉽게 잡혀집니다.

| Azure 개념 | 영상의 비유 | 쉽게 이해하기 |
|---|---|---|
| **Tenant** | 회사 건물 | 우리 조직의 사용자와 신원이 속한 가장 큰 공간 |
| **Subscription** | 신용카드 / 예산 봉투 | 비용과 사용량을 구분하고 관리하는 단위 |
| **Resource Group** | 프로젝트 폴더 | 한 프로젝트에 필요한 여러 리소스를 묶어 관리 |
| **Resource** | 실제로 사용하는 물건 | AI 서비스, 데이터베이스, 웹 앱, Storage 등 실제 생성한 서비스 |

### 한 번에 기억하기

**Tenant → Subscription → Resource Group → Resource**

예를 들어 회사에서 HR AI 도우미를 만든다면:

**우리 회사 Tenant → 개발용 Subscription → HR-AI Resource Group → Foundry Resource·Storage·Web App**

> **Subscription과 Resource Group을 헷갈리지 마세요.**
>
> Subscription은 **비용과 사용 범위**, Resource Group은 **관련 리소스를 프로젝트 단위로 묶는 폴더**에 가깝습니다.
>

---

## 🏗️ 3. Microsoft Foundry라는 작업 공간

Azure가 AI를 운영하는 **건물과 기반 시설**이라면, Microsoft Foundry는 그 안에서 실제 AI 애플리케이션과 Agent를 만드는 **AI 작업 공간**이라고 생각하면 됩니다.

Foundry는 AI 개발에 필요한 **Models, Agents, Tools, Knowledge**를 한곳에서 다룰 수 있도록 도와줍니다.

### Foundry Resource와 Project

| 구성 | 영상의 비유 | 역할 |
|---|---|---|
| **Foundry Resource** | AI가 일하는 건물 | Compute·Storage·Networking·Model Delivery·Security 같은 공통 기반 제공 |
| **Project** | 건물 안의 개별 방 | 특정 팀이나 AI 앱을 위한 독립된 작업 공간 |

예를 들어 하나의 Foundry Resource 안에 다음처럼 여러 Project를 둘 수 있습니다.

- 영업 도우미 Project
- 고객지원 Project
- HR 도우미 Project
각 Project는 서로 다른 목적을 가지지만 공통 Azure 보안과 관리 기반을 사용할 수 있습니다.

---

## 🧩 4. Foundry 안에서 사용하는 네 가지 핵심 요소

영상의 HR AI Assistant 예시로 이해해 보겠습니다.

| 요소 | 무슨 역할인가요? | HR 도우미 예시 |
|---|---|---|
| **Model** | 질문을 이해하고 답변을 생성하는 AI의 두뇌 | “육아휴직 규정이 뭐야?”라는 질문을 이해하고 답변 생성 |
| **Agent** | 상황을 판단하고 여러 단계를 조율 | 정책을 찾아야 할지, 추가 질문을 해야 할지 판단 |
| **Tool** | Agent가 실제 시스템에서 행동하게 함 | 휴가 잔여일 조회, 사내 정책 검색, 이메일 전송 |
| **Knowledge** | Agent가 참고할 신뢰할 수 있는 데이터 제공 | 회사 공식 HR 문서와 내부 정책 |

> **Model은 입력을 해석해 응답을 생성하고, Agent는 작업 단계를 조율하며, Tool은 실제 행동을 가능하게 하고, Knowledge는 답변의 근거를 제공합니다.**
>

### Grounding이란?

Agent의 답변을 **우리 회사 공식 문서처럼 지정한 신뢰할 수 있는 데이터에 근거하도록 묶어 두는 것**, 이것을 Grounding이라고 합니다.

예를 들어 HR Agent는 일반 인터넷 정보가 아니라 사내 공식 휴가 정책을 참고해야 더 정확하고 신뢰할 수 있습니다.

---

## 🚪 5. Endpoint가 필요한 이유

영상에서는 Endpoint를 **Foundry로 들어가는 ‘정문’**에 비유합니다.

Endpoint는 애플리케이션이 Foundry에 있는 Model, Agent, Service를 호출할 때 사용하는 **HTTP 주소**입니다.

예를 들어 사용자가 HR 앱에서

> “내 휴가가 며칠 남았나요?”

라고 입력하면 다음과 같이 동작합니다.

**사용자 질문 → HR 애플리케이션 → Foundry Endpoint → 필요한 AI 서비스 → 결과 → 애플리케이션 → 사용자**

> **초보자 암기법**
>
> Endpoint = **AI 서비스를 찾아가는 인터넷상의 주소**
>

---

## 🔐 6. 주소를 안다고 아무나 사용할 수 있는 것은 아닙니다

Endpoint를 알아도 권한이 없으면 못 씁니다.

영상에서 소개하는 인증 방식은 두 가지입니다.

| 방식 | 쉽게 이해하면 | 영상에서의 사용 |
|---|---|---|
| **API Key** | 서비스 사용을 허용하는 비밀 열쇠 | 사용 가능하지만 데모에서는 비활성화 |
| **Microsoft Entra ID Token** | 사용자 또는 앱의 신원을 확인해 발급하는 출입증 | 강사는 이 방식을 사용 |

### Authentication과 Authorization

- **Authentication**: “누구인가?”를 확인
- **Authorization**: “무엇을 할 수 있는가?”를 결정
> **건물 비유로 기억하세요.**
>
> Authentication = 신분증 확인
>
> Authorization = 이 출입증으로 어느 방까지 들어갈 수 있는지 확인
>

---

## 🔄 7. REST, HTTP, JSON, SDK가 나오는 이유

이 대목이 가장 기술적으로 들립니다. 지금은 이름과 역할만 알면 됩니다.

| 용어 | 아주 쉽게 말하면 |
|---|---|
| **HTTP** | 웹에서 요청과 응답을 주고받는 기본 통신 방식 |
| **REST** | HTTP를 이용해 서비스 기능을 요청하는 일반적인 방식 |
| **JSON** | 프로그램끼리 데이터를 주고받을 때 많이 사용하는 정리된 텍스트 형식 |
| **SDK** | 복잡한 HTTP 요청과 JSON 처리를 개발자가 더 쉽게 하도록 도와주는 라이브러리 |

복잡한 HTTP 요청을 매번 직접 만들 필요 없이 SDK 명령을 쓰면, Endpoint 호출과 데이터 형식 처리를 SDK가 대신 해 줍니다.

> **이번 단계에서는 코드를 외우지 마세요.**
>
> “애플리케이션은 Endpoint를 통해 Foundry와 통신하고, SDK를 사용하면 개발이 쉬워진다” 정도만 이해하면 충분합니다.
>

---

## 🧪 8. 데모에서 실제로 한 일

영상 후반의 긴 데모는 메뉴를 외우라고 있는 게 아닙니다. **AI 앱을 만드는 전체 과정을 눈으로 한번 따라가 보는 데 의미가 있습니다.**

### Step 1. Foundry Project 만들기

프로젝트를 만들면서 다음 항목을 선택합니다.

- Project 이름
- Subscription
- Resource Group
- Region
- Foundry Resource
> 영상에서는 Region을 선택할 때 **사용자와 가까운 지역을 고려하고, 해당 Region에서 필요한 기능이 지원되는지 문서를 확인**하라고 안내합니다.
>

### Step 2. Endpoint와 인증 정보 확인하기

프로젝트를 만든 뒤 다음 정보를 확인합니다.

- Project Endpoint
- Azure OpenAI Endpoint
- API Key
영상의 애플리케이션 연결에서는 **Project Endpoint**를 사용합니다.

### Step 3. Foundry Portal 둘러보기

중요한 영역만 짚으면 다음과 같습니다.

| 영역 | 하는 일 |
|---|---|
| **Discover** | 모델·도구·솔루션 템플릿을 찾아봄 |
| **Build** | Agent·Workflow·Model·Tool·Knowledge 등을 구성 |
| **Evaluation / Guardrails** | 응답 품질과 안전성을 평가하고 위험한 콘텐츠를 제한 |
| **Operate** | Agent·Model·Tool 등의 운영 상태와 사용량을 관찰 |
| **Admin** | Project와 플랫폼 설정을 관리 |

### Step 4. 모델 찾고 배포하기

데모에서는 Model Catalog에서 **GPT-4.1 Mini**를 선택하고 모델 정보를 확인한 뒤 기본 설정으로 배포합니다.

모델 페이지에서는 제공자, 모델 유형, 컨텍스트, 가격, 배포 옵션 등 여러 정보를 확인할 수 있습니다.

> **중요한 점**
>
> 모델을 사용하기 위해 항상 처음부터 직접 학습시켜야 하는 것은 아닙니다. 이미 준비된 모델을 선택하고 배포해 바로 사용할 수도 있습니다.
>

### Step 5. 모델을 간단히 테스트하기

배포한 모델에 간단한 질문을 보내 정상적으로 응답하는지 확인합니다.

이번 영상에서는 먼저 기본적인 동작만 확인하고, 코드 사용은 뒤의 강의에서 더 자세히 다룹니다.

### Step 6. 실제 애플리케이션과 연결하기

데모에서는 기존의 Computing History Agent 애플리케이션에 다음 정보를 설정합니다.

- Foundry **Project Endpoint**
- 배포한 **Model 이름**
- 인증 방식: API Key 또는 Microsoft Entra ID
그리고 Entra ID 방식에서는 App Registration, 권한, Admin Consent, RBAC 등을 설정하는 흐름을 보여줍니다.

> **초보자라면 세부 설정을 모두 외울 필요는 없습니다.**
>
> 이번 단계의 핵심은 **“애플리케이션이 자기 신원을 증명하고, 필요한 권한을 받은 뒤 Foundry Endpoint를 호출한다”**는 흐름입니다.
>

### Step 7. 연결된 앱에서 기능 확인하기

연결 후 다음 기능을 확인합니다.

- 일반 질문과 답변
- 이전 대화 맥락 유지
- 웹 검색
- 음성 입력
- 이미지 이해
- 이미지에서 텍스트와 정보 추출
- 위험하거나 불법적인 요청을 거부하는 Safety Guardrail
---

## 🧯 9. 실습을 직접 했다면 마지막에 꼭 정리하세요

실습을 마쳤다면 Foundry Project의 리소스를 꼭 정리하세요.

쓰지 않는 리소스를 남겨 두면 **그대로 비용이 나갑니다.**

> **실습 완료 후 확인**
>
> 더 이상 사용하지 않는 모델 배포와 Azure 리소스가 남아 있지 않은지 확인하세요.
>

---

## 📝 시험 문제와 연결해 보기

현재 문제은행에는 이번 강의와 정확히 같은 `A1-U04. AI를 위한 Microsoft Foundry` 모듈로 분류된 문항은 아직 없습니다.

다만 이번 영상에서 배운 **모델 탐색·배포와 Evaluation** 개념은 뒤의 생성형 AI 모듈 문제와 직접 연결됩니다.

### 🔗 관련 문제 1

[Q043 · Foundry 모델 배포 전제 판단](https://app.notion.com/p/88da6598e25a83f384c281c54c8da552)

- 사전 학습 모델을 사용하기 전에 반드시 재학습이나 미세 조정이 필요한지 판단하는 문제입니다.
- 이번 영상에서 GPT-4.1 Mini를 바로 선택하고 배포한 흐름을 떠올리면 이해하기 쉽습니다.
### 🔗 관련 문제 2

[Q049 · Foundry Evaluator 기능 판단](https://app.notion.com/p/8b0a6598e25a82308c3f01411da90089)

- Foundry의 Evaluation 기능이 무엇을 하는지 확인하는 문제입니다.
- 영상의 Evaluation 메뉴에서 **생성형 AI 애플리케이션의 품질과 안전성을 평가**하는 장면과 연결됩니다.
> **문제를 외우기보다 영상의 장면과 연결해 보세요.**
>
> “모델 선택 → 배포 → 테스트 → 평가 → 애플리케이션 연결”이라는 흐름을 기억하면 이후 문제를 훨씬 쉽게 풀 수 있습니다.
>

---

## ✅ 이번 시간 1분 정리

- **Azure**는 AI 애플리케이션이 실행되는 안전하고 확장 가능한 클라우드 기반입니다.
- Azure의 기본 구조는 **Tenant → Subscription → Resource Group → Resource**입니다.
- **Microsoft Foundry**는 Azure 위에서 AI 애플리케이션과 Agent를 만드는 통합 작업 공간입니다.
- Foundry에서는 **Model · Agent · Tool · Knowledge**를 함께 사용할 수 있습니다.
- **Endpoint**는 애플리케이션이 Foundry에 접근하는 HTTP 주소입니다.
- 접근할 때는 **API Key 또는 Microsoft Entra ID** 같은 인증 방식이 필요합니다.
- **SDK**를 사용하면 복잡한 Endpoint 호출과 데이터 형식 처리를 더 쉽게 할 수 있습니다.
- 데모의 전체 흐름은 **Project 생성 → 모델 선택·배포 → 테스트 → Endpoint 확인 → 인증 → 애플리케이션 연결**입니다.
- 실습 후 사용하지 않는 Azure 리소스는 정리해 비용 발생을 막아야 합니다.
---

## ☑️ 학습 체크

- [ ] Azure를 “AI가 실행되는 클라우드 기반”이라고 설명할 수 있다.
- [ ] Tenant, Subscription, Resource Group, Resource의 관계를 구분할 수 있다.
- [ ] Foundry Resource와 Project의 차이를 설명할 수 있다.
- [ ] Model, Agent, Tool, Knowledge의 역할을 구분할 수 있다.
- [ ] Endpoint를 “애플리케이션이 AI 서비스에 접근하는 주소”라고 설명할 수 있다.
- [ ] Authentication과 Authorization의 차이를 대략 설명할 수 있다.
- [ ] API Key와 Entra ID가 왜 필요한지 이해한다.
- [ ] Project 생성부터 모델 배포와 앱 연결까지의 흐름을 설명할 수 있다.
- [ ] 실습 후 리소스 정리가 비용 관리에 중요하다는 것을 안다.
