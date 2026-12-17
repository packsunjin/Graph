# 07. Azure에서 텍스트 분석 시작하기 | AI-901 | 7화

> **07. Azure에서 텍스트 분석 시작하기 | AI-901 | 제7화**
>
> 이번 영상에서는 **텍스트를 분석하는 두 가지 방법**을 비교합니다.
>
> 하나는 GPT 같은 **범용 AI 모델에 자연어로 요청하는 방법**, 다른 하나는 **Azure Language의 목적별 도구를 사용하는 방법**입니다.
>
> 둘 중 뭐가 더 좋은지 고르려 하지 마세요. **유연한 대화가 필요한가, 아니면 구조화되고 일관된 결과가 필요한가.** 이게 기준입니다.
>

## 🤔 영상을 보기 전에 생각해 보기

하나의 고객 후기에서 다음을 모두 알고 싶다고 생각해 보세요.

- 전체적인 감정은 긍정인가요, 부정인가요?
- 중요한 내용은 무엇인가요?
- 사람·장소·날짜가 등장하나요?
- 개인정보가 포함되어 있나요?
- 핵심 내용을 짧게 요약할 수 있나요?
범용 AI 모델은 이런 작업을 **한 번의 자연어 요청으로 묶어서 처리**할 수 있습니다.

반대로 업무 시스템에서 수천 건의 문서를 반복 처리하고, 매번 같은 형식과 신뢰도 점수가 필요하다면 **Azure Language 같은 목적별 도구**가 더 적합할 수 있습니다.

> **이번 영상의 핵심 질문**
>
> “텍스트 분석에서 범용 AI 모델과 Azure Language는 무엇이 다르고, 실제 업무에서는 언제 어떤 방법을 선택해야 할까요?”
>

---

## 🎯 이번 시간의 목표

영상을 다 보고 나면 아래 내용을 내 말로 설명할 수 있게 됩니다.

- 범용 AI 모델이 Prompt 하나로 여러 텍스트 분석 작업을 수행할 수 있다는 것을 설명할 수 있다.
- Azure Language가 특정 분석 작업에 맞춘 **전용 도구**라는 것을 이해한다.
- 범용 AI 모델과 Azure Language의 가장 큰 차이를 **유연성 vs 일관성·구조화** 관점에서 설명할 수 있다.
- Language Detection, PII Detection, NER의 역할을 구분할 수 있다.
- 클라이언트 애플리케이션이 API·SDK를 통해 AI 서비스와 연결되는 전체 흐름을 이해한다.
- OpenAI 계열 라이브러리를 사용하는 흐름과 Azure Language SDK를 사용하는 흐름을 대략 구분할 수 있다.
- MCP를 이용하면 Agent가 Azure Language 같은 외부 도구를 호출하도록 연결할 수 있다는 것을 이해한다.
- Agent가 도구를 사용할 때 승인 범위를 설정할 수 있다는 점을 이해한다.
---

## 🕒 영상과 함께 따라가기

| 영상 구간 | 영상에서 배우는 내용 | 내가 이해할 포인트 |
|---|---|---|
| 0:07 ~ 1:36 | 한 모델이 여러 텍스트 분석을 수행하는 사례 | 한 번의 Prompt로 요약·감성·핵심 정보 추출을 함께 요청할 수 있다. |
| 1:37 ~ 3:44 | 범용 AI 모델을 이용한 Text Analysis | 별도 학습 없이 Prompt를 바꾸며 다양한 분석을 수행한다. |
| 3:45 ~ 6:16 | Azure Language 전용 도구 | Language Detection·PII·NER·의료 텍스트 분석처럼 목적별 기능을 제공한다. |
| 6:17 ~ 9:27 | 두 방법을 언제 선택할까? | 유연한 대화는 범용 모델, 반복 자동화와 구조화된 결과는 Azure Language가 유리하다. |
| 9:28 ~ 14:27 | 범용 모델을 사용하는 Client Application | 환경 변수 → Client 생성 → Prompt 요청 → 자연어 결과라는 흐름을 이해한다. |
| 14:28 ~ 18:34 | Azure Language SDK를 사용하는 Client Application | Endpoint·Credential·TextAnalyticsClient를 이용해 구조화된 분석 결과를 받는다. |
| 18:35 ~ 21:21 | Azure Language를 Agent 도구로 연결 | MCP를 통해 Agent가 필요한 순간 Language 도구를 호출할 수 있다. |
| 21:22 ~ 29:49 | 범용 GPT 모델 Text Analysis 데모 | Sentiment·NER·Summarization을 자연어 Prompt로 수행한다. |
| 29:50 ~ 41:44 | Azure Language 전용 도구 데모 | Language Detection과 PII Redaction의 구조화된 결과·JSON·코드 예시를 확인한다. |
| 41:45 ~ 끝 | 두 접근 방식 정리 | 상황에 맞게 둘 중 하나를 고르거나 함께 사용할 수 있다. |

---

## 🧠 1. 범용 AI 모델로 텍스트 분석하기

GPT-4.1 계열 같은 **General-purpose AI Model**을 쓰면 텍스트 분석 모델을 기능별로 따로 준비할 필요가 없습니다.

자연어로 원하는 작업을 말하면 같은 모델이 여러 작업을 수행할 수 있습니다.

예를 들어 한 Prompt에 다음과 같이 요청할 수 있습니다.

> “이 고객 리뷰를 요약하고, 감정을 긍정·중립·부정 중 하나로 판단하고, 중요한 사람·장소·날짜를 찾아줘.”

### 범용 AI 모델이 할 수 있는 대표 작업

- Key Phrase Extraction — 핵심 표현 찾기
- Named Entity Recognition — 사람·장소·조직·날짜 찾기
- Sentiment Analysis — 긍정·중립·부정 판단
- Summarization — 긴 글 요약
- Text Classification — 내용을 범주로 분류
- Translation — 다른 언어로 번역
> **초보자라면 이렇게 기억하세요.**
>
> 범용 AI 모델 = **“원하는 분석을 자연어로 설명하면 여러 작업을 유연하게 처리하는 AI”**
>

### 이 방식의 장점

- 별도의 데이터 과학 지식 없이 빠르게 시작할 수 있습니다.
- 하나의 Prompt에서 여러 분석을 조합할 수 있습니다.
- 결과를 자연스러운 문장으로 설명하게 할 수 있습니다.
- Chatbot, AI Assistant, 사람이 결과를 확인하는 업무에 잘 어울립니다.
### 하지만 결과가 항상 똑같지는 않습니다

범용 생성형 AI 모델은 확률적으로 응답을 생성하므로 같은 요청에서도 표현이 조금 달라질 수 있습니다.

따라서 **유연성과 설명 능력**이 장점인 대신, 반복 자동화에서 항상 같은 구조의 결과가 필요하다면 다른 접근 방식이 더 적합할 수 있습니다.

---

## 🧰 2. Azure Language는 어떻게 다른가

Azure Language 도구는 특정 텍스트 분석 작업을 위해 만들어진 **Purpose-built Language Tool**입니다.

범용 AI 모델처럼 자유로운 자연어 응답을 만드는 것이 목적이 아니라, **특정 분석 작업에 맞춘 일관되고 구조화된 결과**를 제공하는 데 초점을 둡니다.

| 기능 | 하는 일 | 업무 예시 |
|---|---|---|
| **Language Detection** | 텍스트가 어떤 언어인지 식별 | 영어·프랑스어·스페인어 문의를 각각 맞는 지원팀으로 전달 |
| **PII Detection / Redaction** | 이름·전화번호·이메일·주소 등 개인정보 탐지 및 가림 | 상담 기록을 저장하기 전에 개인정보를 가리거나 삭제 |
| **Named Entity Recognition (NER)** | 사람·조직·장소·날짜 등 구조화된 엔터티 식별 | 고객 이메일에서 회사명·지역·날짜 자동 추출 |
| **Text Analytics for Health** | 의료 텍스트에서 질환·치료·증상 같은 의료 정보를 분석 | 의료 문서 분석 지원 |

> **범용 모델과 Azure Language의 핵심 차이**
>
> 범용 AI 모델은 **“무엇을 원하는지 Prompt로 설명”**하고,
>
> Azure Language는 **“정해진 분석 기능을 호출해 구조화된 결과를 받는 방식”**에 가깝습니다.
>

---

## ⚖️ 3. 둘 중 무엇을 고를 것인가

정답은 기술 자체가 아니라 **업무 목적에 있습니다.**

| 비교 | 범용 AI 모델 | Azure Language |
|---|---|---|
| 핵심 강점 | 유연성 | 일관성·구조화 |
| 사용 방식 | 자연어 Prompt | 목적별 API / SDK |
| 한 번에 여러 작업 | 매우 편리함 | 기능별 메서드를 사용 |
| 출력 | 자연어 중심, 어느 정도 변동 가능 | 예측 가능한 구조화 결과 |
| 추천 상황 | Chatbot, Assistant, 탐색적 분석, Human-in-the-loop | 대량 자동화, 규제·민감 데이터, 반복 Pipeline |

### 이렇게 판단해 보세요

- “이 문서를 요약하고 감정도 설명해 줘.” → **범용 AI 모델**이 편리합니다.
- “수천 건의 문서에서 전화번호와 이메일을 찾아 자동으로 가려야 해.” → **Azure Language PII**가 적합합니다.
- “고객의 글을 분석한 뒤 사람이 최종 판단할 거야.” → **범용 AI 모델**의 설명 능력이 유용합니다.
- “결과를 데이터베이스의 정해진 필드에 바로 저장해야 해.” → **Azure Language**의 구조화된 결과가 유리합니다.
> 둘 중 하나만 영원히 선택하는 것이 아닙니다.
>
> 하나의 애플리케이션에서 **범용 모델은 사람이 이해하기 쉬운 설명과 요약을 담당하고, Azure Language는 PII 탐지처럼 안정적인 자동화를 담당**하도록 함께 사용할 수도 있습니다.
>

---

## 💻 4. Client Application이란

Client Application은 AI 분석 결과를 실제 업무에서 쓰는 프로그램입니다.

예를 들어:

- 고객 문의를 처리하는 Web App
- 문서를 자동 분석하는 Background Service
- 들어오는 이메일을 자동 분류하는 Workflow
이런 프로그램은 **API**를 통해 AI 모델이나 Language Service와 통신합니다.

> **API = 프로그램과 프로그램이 서로 요청과 결과를 주고받는 약속된 통로**
>
> **SDK = 그 API를 개발자가 더 쉽게 사용할 수 있도록 준비된 코드 도구 모음**
>

---

## 🔌 5. 범용 AI 모델을 앱에서 사용하는 흐름

코드를 외우지 마세요. 다음 흐름만 잡으면 됩니다.

**① 필요한 Library 불러오기 → ② 환경 변수에서 Endpoint·Model·Key 읽기 → ③ Client 생성 → ④ Prompt 보내기 → ⑤ 결과 받아 사용하기**

### Key를 환경 변수에서 읽는 이유

API Key 같은 비밀 정보를 소스 코드에 직접 적어 두면 그대로 노출됩니다.

영상에서는 `.env` 같은 환경 설정을 통해 다음 값을 읽는 흐름을 보여줍니다.

- Azure OpenAI Endpoint
- Model Deployment Name
- API Key
그 다음 Client를 만들고 `responses.create` 같은 호출을 이용해 분석 요청을 보냅니다.

> 여기에서 중요한 것은 Python 문법 암기가 아닙니다.
>
> **“연결 정보로 인증된 Client를 만들고 → Prompt를 보내고 → 결과를 받는다”**는 구조를 이해하면 됩니다.
>

---

## 🧱 6. Azure Language SDK를 앱에서 사용하는 흐름

Azure Language는 `TextAnalyticsClient` 같은 전용 Client를 이용합니다.

전체 흐름은 다음과 같습니다.

**① TextAnalyticsClient와 Credential 준비 → ② Endpoint와 Key로 인증 → ③ 분석할 Document 전달 → ④ 원하는 Method 호출 → ⑤ 구조화된 결과 확인**

예를 들어 NER을 실행하면 결과에는 다음과 같은 정보가 구조화되어 반환될 수 있습니다.

- Entity Text
- Category
- 위치 정보
- Confidence Score
### 같은 Client로 여러 Language 기능 사용하기

같은 Azure Language SDK로 다음 기능을 모두 호출할 수 있습니다.

- `recognize_entities` → NER
- `detect_language` → Language Detection
- PII 관련 Method → 개인정보 탐지
> 범용 AI 모델은 “문장으로 지시”하는 느낌이고,
>
> Azure Language SDK는 “원하는 분석 기능의 버튼을 정확히 눌러 실행”하는 느낌으로 이해하면 쉽습니다.
>

---

## 🤖 7. Azure Language를 Agent의 도구로 사용할 수도 있습니다

이번 영상에서 새롭게 등장하는 중요한 개념이 **MCP(Model Context Protocol)**입니다.

MCP는 Agent가 외부 도구를 **찾아내고 쓸 수 있도록 연결해 주는 표준 방식**입니다.

> **초보자 비유**
>
> MCP = Agent와 외부 기능을 연결하는 **공통 규격의 플러그**
>

Azure Language를 MCP로 Agent에 연결하면 Agent가 상황에 따라 다음 기능을 도구처럼 사용할 수 있습니다.

- Language Detection
- NER
- PII Detection
- Text Analytics for Health
### 고객지원 Agent의 동작 예시

새로운 고객 이메일이 도착했다고 해 보겠습니다.

**① Agent가 이메일 확인 → ② Azure Language로 언어 감지 → ③ PII 탐지 → ④ 안전하게 필요한 정보만 사용 → ⑤ Agent가 대화와 응답 생성**

여기서 역할이 나뉩니다.

- **Azure Language** → 구조화된 언어 분석
- **Agent** → 상황 판단, 대화, 다음 행동 결정
### Tool Approval도 중요합니다

Agent가 도구를 제한 없이 쓰는 게 아니라, **도구 사용 권한을 따로 승인**합니다.

예를 들어:

- 이번 한 번만 허용
- 이 특정 Tool은 항상 허용
- 이 Agent의 모든 Tool 허용
> Agent에게 도구를 연결하는 것과 **그 도구를 사용할 권한을 주는 것**은 같은 일이 아닙니다.
>
> 기업 환경에서는 Agent가 허용된 범위 안에서만 행동하도록 관리하는 것이 중요합니다.
>

---

## 🧪 8. 데모에서 확인한 것

이번 데모는 같은 텍스트 분석을 **두 방식으로 나란히 비교**합니다.

### A. GPT-4.1 범용 모델

Playground에서 자연어 Prompt를 이용해 다음 작업을 수행합니다.

1. 호텔 후기 → Positive / Neutral / Negative 감정 분석
2. 문장에서 장소·행사 등 Named Entity 추출
3. 긴 회의 기록을 한 문단으로 Summarization
여기서 확인할 점은 **작업마다 별도 모델을 바꾸지 않고 Prompt만 바꿔도 여러 분석을 할 수 있다는 것**입니다.

### B. Azure Language 전용 도구

Foundry의 Azure Services 영역에서 다음을 시험합니다.

1. Language Detection → English, Hindi, French, Spanish 등 언어와 Confidence 확인
2. Text PII Redaction → 이름·날짜·주소·식별번호 같은 개인정보 탐지 및 가림
3. JSON 결과 → Category·Type·Confidence Score 같은 구조화된 값 확인
4. Code 영역 → Python·JavaScript·C#·Java 등에서 Endpoint와 Credential을 이용하는 코드 확인
### PII Redaction이 유용한 이유

고객 상담 기록이나 의료 문서를 저장해야 하는데 개인정보는 남기고 싶지 않은 상황을 생각해 보세요.

PII Redaction은 분석 대상에서 이름·주소·식별번호 등을 찾아 가린 뒤, **개인을 직접 식별하기 어려운 형태로 데이터를 활용**하는 데 도움을 줍니다.

> **연계 실습**
>
> [실습03. Microsoft Foundry 텍스트 분석 시작하기](../../05.%20Azure%20%EC%8B%A4%EC%8A%B5/04.%20%EC%8B%A4%EC%8A%B503.%20Microsoft%20Foundry%20%ED%85%8D%EC%8A%A4%ED%8A%B8%20%EB%B6%84%EC%84%9D%28%EC%9E%90%EC%97%B0%EC%96%B4%EC%B2%98%EB%A6%AC%29%20%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0/README.md)
>
> 영상을 본 뒤 직접 따라 해보면 두 접근 방식의 차이가 훨씬 쉽게 느껴집니다.
>

---

## 🎯 9. 시험 문제와 연결해 보기

이번 영상의 NER 설명은 현재 문제은행의 다음 문항과 직접 연결됩니다.

### 📝 Q020 · 사람·조직·위치 식별

[문제은행에서 Q020 풀어보기](https://app.notion.com/p/717a6598e25a826b961c81933d85110a)

문제에서는 고객 지원 이메일에서 **사람·조직·위치**를 자동으로 식별하려고 합니다.

정답을 외우기보다 다음처럼 구분해 보세요.

- 중요한 표현을 찾는다 → Key Phrase Extraction
- 긍정·부정을 판단한다 → Sentiment Analysis
- 긴 글을 짧게 만든다 → Summarization
- **사람·조직·장소를 찾는다 → Named Entity Recognition (NER)**
> **시험에서 기억할 한 문장**
>
> 사람·조직·위치·날짜처럼 이름이 붙은 대상을 찾아 분류하는 기능은 **NER**입니다.
>

---

## ✅ 10. 1분 핵심 정리

- 범용 AI 모델은 **Prompt 중심**으로 여러 텍스트 분석을 유연하게 수행합니다.
- Azure Language는 특정 분석 작업에 맞춰 **구조화되고 일관된 결과**를 제공합니다.
- 대화·탐색·복합 분석 → 범용 AI 모델이 유리할 수 있습니다.
- 자동화·PII·규제·고정된 결과 형식 → Azure Language가 유리할 수 있습니다.
- Client App은 API나 SDK를 이용해 두 방식 모두 사용할 수 있습니다.
- 하나의 앱에서 범용 모델과 Azure Language를 함께 사용할 수도 있습니다.
- MCP를 사용하면 Azure Language를 Agent가 사용할 수 있는 Tool로 연결할 수 있습니다.
- Tool을 연결한 뒤에는 Agent가 사용할 수 있는 승인 범위도 관리해야 합니다.
---

## ☑️ 수강생 자기점검

- [ ] 범용 AI 모델과 Azure Language의 차이를 내 말로 설명할 수 있다.
- [ ] 유연한 자연어 분석과 구조화된 자동화 중 어느 쪽이 필요한지 판단할 수 있다.
- [ ] Language Detection, NER, PII Detection을 구분할 수 있다.
- [ ] API와 SDK가 왜 필요한지 쉽게 설명할 수 있다.
- [ ] Endpoint와 Credential을 이용해 Client가 서비스를 호출한다는 흐름을 이해한다.
- [ ] MCP가 Agent와 Azure Language 도구를 연결하는 역할임을 설명할 수 있다.
- [ ] Agent의 Tool 사용에는 승인 범위를 설정할 수 있다는 것을 기억한다.
- [ ] Q020에서 사람·조직·위치 식별 기능이 NER이라는 것을 설명할 수 있다.
