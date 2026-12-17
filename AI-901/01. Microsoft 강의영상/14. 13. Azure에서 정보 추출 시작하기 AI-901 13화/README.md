# 13. Azure에서 정보 추출 시작하기 | AI-901 | 13화

> **13. Azure에서 정보 추출 시작하기 | AI-901 | 제13화**
>
> 이번 영상에서는 12화에서 배운 **OCR과 Field Extraction을 Azure에서 실제로 구현하는 방법**을 배웁니다.
>
> 핵심은 **Azure Content Understanding에서 Analyzer를 선택하거나 만들고 → 콘텐츠를 분석하고 → Structured JSON을 받아 → 애플리케이션에 연결하는 흐름**입니다.
>

## 🤔 영상을 보기 전에 생각해 보기

여러 문서를 업로드했더니 AI가 이름, 날짜, 금액 같은 값을 자동으로 정리해서 바로 애플리케이션에서 사용할 수 있는 데이터로 돌려준다고 생각해 보세요.

그렇다면 다음 질문이 생깁니다.

- 송장·영수증처럼 흔한 문서는 매번 새로 설정해야 할까요?
- 회사만 사용하는 특수 양식이라면 어떻게 원하는 필드만 추출할까요?
- 문서뿐 아니라 오디오와 비디오도 같은 방식으로 처리할 수 있을까요?
- 분석 결과를 앱이나 데이터베이스에서 바로 쓰려면 어떤 형태가 좋을까요?
> **이번 영상의 핵심 질문**
>
> “Azure Content Understanding은 비정형 콘텐츠를 어떻게 Analyzer로 처리하고, 애플리케이션이 바로 사용할 수 있는 Structured JSON으로 바꿀까요?”
>

---

## 🎯 이번 시간의 목표

영상을 다 보고 나면 아래 내용을 내 말로 설명할 수 있게 됩니다.

- **Azure Content Understanding**이 OCR, Field Extraction, Structured Output을 하나의 흐름으로 제공한다는 것을 설명할 수 있다.
- **Prebuilt Analyzer**와 **Custom Analyzer**의 차이를 구분할 수 있다.
- Custom Analyzer에서는 **Schema**로 추출할 필드를 정의한다는 것을 이해한다.
- 문서·오디오·비디오는 입력 형식이 다르지만 **Analyzer → Structured JSON**이라는 같은 개념으로 처리된다는 것을 설명할 수 있다.
- JSON 결과가 Database, Workflow, API, Business Application에 연결하기 좋은 형식이라는 것을 이해한다.
- Foundry Playground에서 **Content Understanding / Read / Layout**을 시험하고 결과를 확인하는 흐름을 설명할 수 있다.
- 코드 예제에서 Endpoint, Key, Analyzer ID 같은 값이 서비스 연결에 사용된다는 것을 이해한다.
### 🔗 선행 학습과 실습

- 선행 학습: [12. 정보 추출 개념 소개 | AI-901 | 12화](../13.%2012.%20%EC%A0%95%EB%B3%B4%20%EC%B6%94%EC%B6%9C%20%EA%B0%9C%EB%85%90%20%EC%86%8C%EA%B0%9C%20AI-901%2012%ED%99%94/README.md)
- 연계 실습: [실습06. Microsoft Foundry 콘텐츠 이해와 정보 추출 시작하기](../../05.%20Azure%20%EC%8B%A4%EC%8A%B5/07.%20%EC%8B%A4%EC%8A%B506.%20Microsoft%20Foundry%20%EC%BD%98%ED%85%90%EC%B8%A0%20%EC%9D%B4%ED%95%B4%EC%99%80%20%EC%A0%95%EB%B3%B4%20%EC%B6%94%EC%B6%9C%20%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0/README.md)
---

## 🕒 영상과 함께 따라가기

| 영상 구간 | 영상에서 배우는 내용 | 내가 이해할 포인트 |
|---|---|---|
| 0:07 ~ 1:36 | 문서 업로드 → Structured Data 사례 | 이번 영상은 정보 추출을 Azure에서 실제로 구현하는 방법을 다룬다. |
| 1:37 ~ 4:43 | 문서 Information Extraction | Prebuilt Analyzer와 Custom Analyzer를 구분하고 JSON 결과를 앱에 연결한다. |
| 4:44 ~ 7:05 | 오디오·비디오 Information Extraction | 입력 Modality는 달라도 Analyzer 개념과 Structured Output은 같다. |
| 7:06 ~ 10:25 | Foundry Content Understanding / Read 데모 | Resume를 분석하고 JSON 결과를 확인·다운로드한다. |
| 10:26 ~ 12:53 | Code와 Layout 데모 | Endpoint·Key·Analyzer ID를 이용해 앱에서 호출하고 표·문단·체크 항목을 읽는다. |
| 12:54 ~ 15:33 | 다른 분석 유형·Audio·사용자 파일 테스트 | 문서뿐 아니라 Audio 등 다양한 입력을 같은 Foundry 환경에서 처리한다. |
| 15:34 ~ 끝 | 세션 정리 | Prebuilt/Custom Analyzer로 문서·오디오·비디오를 Structured JSON으로 만든다. |

---

## 🧩 1. Azure Content Understanding이란

12화에서는 **정보 추출의 원리**를 배웠습니다.

이번에는 그 원리를 Azure에서 구현하는 도구, **Azure Content Understanding**을 다롬니다.

여기에는 세 가지가 한꺼번에 모여 있습니다.

**OCR → Field Extraction → Structured Output**

> **초보자용 한 문장**
>
> Azure Content Understanding = **“문서·오디오·비디오를 넣으면 필요한 정보를 찾아 정리된 데이터로 돌려주는 Azure의 정보 추출 도구”**
>

---

## 🏗️ 2. Prebuilt Analyzer와 Custom Analyzer

Content Understanding을 시작하는 방법은 두 가지입니다.

| 구분 | 쓰는 상황 | 동작 방식 |
|---|---|---|
| **Prebuilt Analyzer** | Invoice, Receipt, Form처럼 흔한 문서 | 별도 학습 없이 문서를 올리고 Analyze하면 일반적인 필드를 바로 추출 |
| **Custom Analyzer** | 회사 고유 Form, Custom Contract, Specialized Report | Schema를 정의하고 Sample Document를 제공해 원하는 업무 필드 중심으로 구성 |

### Prebuilt Analyzer

예를 들어 Invoice를 올리면 다음과 같은 값을 자동으로 추출할 수 있습니다.

- Customer Name
- Invoice Date
- Total Amount
> **빠르게 시작해야 하고 문서 유형이 일반적이면 → Prebuilt Analyzer**
>

### Custom Analyzer

회사만 사용하는 문서라면 필요한 필드를 직접 정할 수 있습니다.

예를 들어:

- Project Name
- Approval Status
- Budget
이때 **“무엇을 추출할지 정의하는 구조”가 Schema**입니다.

### 📝 문제은행으로 바로 확인하기

- [Q034 · 추출 필드 정의 요소](https://app.notion.com/p/16fa6598e25a82e0970001250ad806d7)
  - 핵심: 어떤 필드를 추출할지 정의 → **Schema**
> **시험에서 구분하기**
>
> OCR은 글자를 읽는 단계이고, **Schema는 어떤 업무 필드를 결과로 만들지 정의하는 것**입니다.
>

---

## 📦 3. 결과가 Structured JSON인 이유

Prebuilt를 쓰든 Custom을 쓰든 최종 결과물은 같습니다.

> **Structured JSON Data**

JSON이어야 하는 이유는 간단합니다.

- 저장하기 쉽다.
- API로 전달하기 쉽다.
- Database에 넣기 쉽다.
- Workflow에 연결하기 쉽다.
- Business Application에서 바로 사용하기 쉽다.
### 전체 흐름

**Document → Analyzer → Azure가 분석 → Structured JSON → Application / Database / Workflow**

Analyzer가 준비되면 REST API로 호출해 애플리케이션에서 바로 쓸 수 있습니다.

> **중요한 것은 JSON 문법을 외우는 것이 아닙니다.**
>
> 정보 추출의 결과가 사람이 다시 입력해야 하는 텍스트가 아니라 **프로그램이 바로 사용할 수 있는 구조화 데이터**라는 점을 이해하면 됩니다.
>

---

## 🎧 4. 문서만 분석하는 서비스가 아닙니다

Information Extraction은 **Multimodal**입니다.

같은 Content Understanding 개념을 다음 입력에 그대로 적용할 수 있습니다.

- Document
- Audio
- Video
- 데모에서는 Image도 함께 언급
핵심은 입력 형식이 달라도 개념은 같습니다.

> **Raw Content → Analyzer → Structured, Usable Data**

### 📝 문제은행으로 바로 확인하기

- [Q031 · Content Understanding 기능 판단](https://app.notion.com/p/dd7a6598e25a82ce9a3201e78991f8d1)
  - 핵심: PDF만 처리하는 도구가 아니며 여러 콘텐츠 형식에서 **Structured JSON**을 만들 수 있다.
---

## 🎙️ 5. Audio에서 추출할 수 있는 것

Audio Recording을 분석하면 다음과 같은 결과를 얻을 수 있습니다.

- Transcript
- Key Topics
- Summary
- 특정 Business Field
- Compliance Issue 언급 여부 같은 사용자 정의 정보
일반적인 시나리오라면 Prebuilt로 빠르게, 업무 목적이 구체적이라면 Custom으로 가면 됩니다.

### 📝 문제은행으로 바로 확인하기

- [Q039 · 음성 메일용 Analyzer 유형](https://app.notion.com/p/aa2a6598e25a82198e6a01e2c99025bd)
  - 핵심: WAV 같은 오디오에서 전사와 구조화 정보를 추출 → **Audio Analyzer**
---

## 🎬 6. Video에서 추출할 수 있는 것

영상에 나오는 Warehouse Security Video 예를 보겠습니다.

관리자는 다음을 알고 싶을 수 있습니다.

- 배송이 언제 도착했는가?
- 누가 Package를 처리했는가?
- 지연이나 문제가 있었는가?
Video Analyzer로 추출할 수 있는 것은 다음과 같습니다.

- Key Moment
- Spoken Content
- Activity Segment
- 특정 Event
- 사용자 정의 Field
> **문서·오디오·비디오를 따로 외우지 마세요.**
>
> 입력은 달라도 **“Analyzer를 이용해 필요한 정보를 구조화한다”**는 원리는 같습니다.
>

---

## 🔀 7. 콘텐츠에 맞는 Analyzer를 선택하세요

| 입력 | 생각할 Analyzer | 대표 결과 |
|---|---|---|
| PDF Invoice | Document Analyzer | OCR, 문서 구조, 업무 Field |
| WAV Voice Mail | Audio Analyzer | Transcript, Audio Field |
| Video | Video Analyzer | Spoken Content, Key Moment, Activity |

### 📝 문제은행으로 바로 확인하기

- [Q045 · 콘텐츠 형식별 Analyzer 매핑](https://app.notion.com/p/05da6598e25a8280982101865d92484c)
  - 핵심: **PDF 송장 → Document Analyzer / WAV 음성 → Audio Analyzer**
> **시험에서는 결과가 텍스트라는 이유로 Analyzer를 고르지 마세요.**
>
> 먼저 **원본 콘텐츠 형식이 무엇인지** 확인하세요.
>

---

## 🧪 8. Foundry 데모에서 확인한 것

영상 후반은 Microsoft Foundry에서 Content Understanding을 직접 써 보는 실습입니다.

### ① Foundry에서 Content Understanding 열기

기존 Project에서 다음 경로로 들어갑니다.

**Build → Models / AI Services → Content Understanding**

화면에서 다음 항목을 확인합니다.

- Content Understanding
- Content Understanding - Read
- Content Understanding - Layout
- Playground
- Code
- Modality 선택
### ② Read로 Resume 분석하기

Resume Sample을 Analyze하자 다음과 같은 정보가 추출됩니다.

- Name
- Profile Information
- Experience
- Email Address
- Skills
그리고 결과를 **JSON 형식**으로 볼 수 있고 다운로드해 애플리케이션에 사용할 수 있습니다.

### ③ Layout으로 문서 구조 보기

Layout에서는 단순 문자열뿐 아니라 다음 구조를 확인합니다.

- Paragraph
- Table
- 체크 여부가 있는 항목
> **Read와 Layout 메뉴를 외우는 것이 목적은 아닙니다.**
>
> Read는 문서의 내용을 읽고, Layout은 문서 안에서 **문단·표·선택 항목 같은 구조**까지 볼 수 있다는 정도로 이해하면 됩니다.
>

---

## 💻 9. Code 탭에서 볼 것

Playground에서 끝내지 않고, 같은 기능을 실제 애플리케이션에서 호출하는 Code 예제까지 보여 줍니다.

코드에 나오는 주요 값은 다음과 같습니다.

- Endpoint
- Key / Credential
- File URL
- Analyzer ID
- API Version
- Client
지원 언어 예제로 Python과 C#을 확인합니다.

### 흐름만 기억하세요

**내 앱 → Content Understanding Endpoint → Analyzer 실행 → Analyze Result → Structured JSON**

> 코드를 한 줄씩 외우는 것이 아니라 **“어디에 연결할지 + 어떤 Analyzer를 쓸지 + 어떤 파일을 분석할지”**가 필요하다는 흐름을 이해하세요.
>

---

## 🧭 10. 영상 후반의 분석 예시들

Foundry 안에서 여러 종류의 분석을 둘러봅니다.

### Document

- Resume
- Finance Document
- Invoice
- Contract
- Identity 관련 문서
- OCR / Read
- Layout
### Audio

Call Center Audio를 선택하면:

- Audio를 듣고
- Transcript를 만들고
- 필요한 정보를 추출하는 결과를 확인합니다.
### 내 파일 직접 업로드

직접 Invoice를 올려 OCR / Read Analyze를 실행하고:

- 문서 Text
- Paragraph
- Hyperlink 등
- JSON 결과
을 확인합니다.

> **이번 데모의 학습 포인트**
>
> Foundry Playground에서 먼저 기능을 시험하고 → JSON 결과를 확인하고 → Code 탭을 이용해 동일 기능을 애플리케이션에 연결할 수 있습니다.
>

---

## ⚠️ 영상 밖 내용은 구분해 두세요

문제은행에는 Content Understanding의 **비동기 처리 방식**, 세부 SDK 호출 순서, Provisioning 등 더 깊은 문제도 있습니다.

이번 영상에서 다루지 않는 내용이라 이 워크북에서도 다루지 않습니다.

> **이번 영상에서 바로 학습할 시험 포인트**
>
> 1. Prebuilt Analyzer vs Custom Analyzer
> 2. Schema의 역할
> 3. 문서·오디오·비디오를 처리할 수 있음
> 4. Structured JSON Output
> 5. 원본 콘텐츠에 맞는 Analyzer 선택

---

## ✅ 1분 핵심 정리

1. **Azure Content Understanding**은 OCR, Field Extraction, Structured Output을 하나의 경험으로 제공합니다.
2. **Prebuilt Analyzer**는 Invoice·Receipt·Form 같은 일반적인 콘텐츠에 빠르게 사용할 수 있습니다.
3. **Custom Analyzer**는 회사 고유 문서나 업무에 맞춰 **Schema와 Sample**을 이용합니다.
4. 결과는 **Structured JSON**으로 반환되어 Database·Workflow·Application에 연결하기 쉽습니다.
5. Content Understanding은 Document뿐 아니라 **Audio와 Video**에도 사용할 수 있습니다.
6. 입력 형식이 달라도 핵심은 **Analyzer → Structured Data**입니다.
7. Foundry에서는 Playground에서 시험하고 Code 예제를 이용해 실제 앱으로 연결할 수 있습니다.
---

## ☑️ 학습을 마치기 전에 스스로 확인해 보기

- [ ] Azure Content Understanding을 한 문장으로 설명할 수 있다.
- [ ] Prebuilt Analyzer와 Custom Analyzer의 차이를 설명할 수 있다.
- [ ] Schema가 어떤 역할을 하는지 설명할 수 있다.
- [ ] JSON 결과가 왜 애플리케이션에 유용한지 설명할 수 있다.
- [ ] PDF와 WAV에 적합한 Analyzer를 각각 고를 수 있다.
- [ ] Audio와 Video도 Information Extraction 대상이라는 것을 설명할 수 있다.
- [ ] Foundry에서 Playground → JSON → Code로 이어지는 학습 흐름을 설명할 수 있다.
> **이번 화의 한 문장**
>
> **비정형 콘텐츠를 Analyzer에 넣고 → 필요한 정보를 Structured JSON으로 받아 → 애플리케이션에 연결한다.**
>
