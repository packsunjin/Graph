# 12. 정보 추출 개념 소개 | AI-901 | 12화

> **12. 정보 추출 개념 소개 | AI-901 | 제12화**
>
> 이번 영상에서는 영수증, 이메일, 문서, 이미지처럼 정리되지 않은 콘텐츠에서 필요한 정보를 찾아 **업무에 사용할 수 있는 구조화 데이터**로 바꾸는 방법을 배웁니다.
>
> 가장 중요한 구분은 이것입니다. **OCR은 글자를 읽고, 정보 추출은 읽은 내용을 업무에 사용할 수 있는 의미 있는 필드로 구조화합니다.**
>

## 🤔 영상을 보기 전에 생각해 보기

제품을 환불하려고 영수증 사진을 찍었다고 생각해 보세요.

직접 입력하려면 판매처, 구매 날짜, 제품명, 총액 등을 하나씩 찾아 적어야 합니다.

하지만 AI가 영수증 사진을 보고 다음처럼 정리해 준다면 어떨까요?

- Vendor: Fourth Coffee
- Date: August 15
- Total: $6.97
> **이번 영상의 핵심 질문**
>
> “AI는 사진이나 문서 속 글자를 어떻게 읽고, 그 내용을 다시 업무에 사용할 수 있는 필드로 바꿀까요?”
>

---

## 🎯 이번 시간의 목표

영상을 다 보고 나면 아래 내용을 내 말로 설명할 수 있게 됩니다.

- **Information Extraction**이 비정형 콘텐츠를 구조화 데이터로 바꾸는 과정이라는 것을 설명할 수 있다.
- 영수증뿐 아니라 이메일, 문서, 이미지, 오디오, 비디오에서도 정보를 추출할 수 있다는 것을 이해한다.
- **OCR**이 이미지 속 글자를 디지털 텍스트로 바꾸는 기술이라는 것을 설명할 수 있다.
- OCR은 **텍스트를 읽지만 그 의미까지 자동으로 이해하는 것은 아니다**라는 한계를 설명할 수 있다.
- **Field Extraction / Mapping**이 OCR 결과를 Vendor, Date, Total 같은 업무 필드로 연결하는 과정임을 이해한다.
- 추출된 값을 날짜·통화 등 일관된 형식으로 만드는 **Normalization**의 역할을 설명할 수 있다.
- 구조화된 결과가 데이터베이스, 회계 시스템, Workflow 등에 연결되는 흐름을 이해한다.
### 🔗 선행 학습과 실습

- 선행 학습: [11. Azure에서 컴퓨터 비전 시작하기 | AI-901 | 11화](../12.%2011.%20Azure%EC%97%90%EC%84%9C%20%EC%BB%B4%ED%93%A8%ED%84%B0%20%EB%B9%84%EC%A0%84%20%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0%20AI-901%2011%ED%99%94/README.md)
- 연계 실습: [실습06. Microsoft Foundry 콘텐츠 이해와 정보 추출 시작하기](../../05.%20Azure%20%EC%8B%A4%EC%8A%B5/07.%20%EC%8B%A4%EC%8A%B506.%20Microsoft%20Foundry%20%EC%BD%98%ED%85%90%EC%B8%A0%20%EC%9D%B4%ED%95%B4%EC%99%80%20%EC%A0%95%EB%B3%B4%20%EC%B6%94%EC%B6%9C%20%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0/README.md)
---

## 🕒 영상과 함께 따라가기

| 영상 구간 | 영상에서 배우는 내용 | 내가 이해할 포인트 |
|---|---|---|
| 0:07 ~ 1:34 | 영수증 사진에서 정보를 자동 추출하는 사례 | 사람이 직접 입력하던 정보를 AI가 구조화할 수 있다. |
| 1:35 ~ 4:54 | Information Extraction이란? | Raw / Unstructured Content를 Structured / Usable Data로 바꾸는 것이 목표다. |
| 4:55 ~ 8:37 | OCR | 이미지의 글자를 디지털 텍스트로 바꾸지만 의미까지 이해하는 것은 아니다. |
| 8:38 ~ 12:37 | Field Extraction과 Mapping | OCR 결과에서 업무 의미를 찾아 필드로 연결하고 형식을 정규화한다. |
| 12:38 ~ 16:43 | 영수증 Information Extraction 데모 | OCR과 Generative AI를 이용해 Vendor·Address·Date·Total·Items 등을 추출한다. |
| 16:44 ~ 끝 | 세션 정리 | OCR + Field Mapping으로 비정형 콘텐츠를 자동화 가능한 데이터로 만든다. |

---

## 🧩 1. Information Extraction이란

**Information Extraction(정보 추출)**은 정리되지 않은 원본 콘텐츠에서 필요한 정보를 찾아 **시스템이 사용할 수 있는 구조화 데이터로 바꾸는 과정**입니다.

### 영수증으로 보는 예

사람은 영수증을 보면 이 정보를 바로 알아봅니다.

- 판매처
- 날짜
- 총액
하지만 컴퓨터에게 영수증 사진은 처음에는 단지 **이미지와 글자**일 뿐입니다.

Information Extraction을 사용하면 다음과 같은 구조로 바꿀 수 있습니다.

| Field | Value 예시 |
|---|---|
| Vendor | Fourth Coffee |
| Date | August 15 |
| Total | $6.97 |

> **초보자용 한 문장**
>
> Information Extraction = **“사람이 보고 이해하던 콘텐츠를 컴퓨터가 사용할 수 있는 정해진 필드 구조의 데이터로 정리하는 것”**
>

---

## ✉️ 2. 영수증만 가능한 것은 아닙니다

영상에는 이메일 사례도 나옵니다.

> “다음 화요일로 회의를 변경하고 싶습니다.”

이 문장에서 AI는 다음 정보를 찾아낼 수 있습니다.

- **Person** — 누가 요청했는가?
- **Date** — 언제로 변경하려는가?
- **Intent** — 무엇을 하려는가? → 회의 일정 변경
이 결과를 이용하면 캘린더를 업데이트하거나 Workflow를 실행할 수 있습니다.

### 입력이 될 수 있는 것들

- Documents
- Emails
- Business Cards
- Receipts / Invoices / Contracts / Forms
- Images
- Audio Recordings
- Videos
입력 형태는 달라도 목표는 같습니다.

> **Raw Content → Structured, Usable Data**

> 이미지는 OCR로 글자를 읽을 수 있고, 오디오는 Speech-to-Text로 전사한 뒤 핵심 정보를 추출할 수 있으며, 비디오는 객체·화면 글자·음성까지 여러 방식으로 처리할 수 있습니다.
>

---

## 👁️ 3. OCR이 하는 일

**OCR(Optical Character Recognition)**은 사진이나 스캔 문서 같은 이미지에서 **글자를 읽어 디지털 텍스트로 바꾸는 기술**입니다.

### 예를 들면

영수증 사진에 이렇게 적혀 있다고 해 봅시다.

> Total 23.50

> Date 10 April 2026

OCR은 이 글자를 읽어서 컴퓨터가 처리할 수 있는 텍스트로 만듭니다.

### OCR이 쓰이는 곳

- Receipt 사진
- Scanned Document
- Screenshot
- Video Frame
> **시험에서 매우 중요한 구분**
>
> OCR = **글자를 읽는다**
>
> Field Extraction = **그 글자가 무엇을 의미하는지 판단한다**
>

### 📝 문제은행으로 바로 확인하기

- [Q017 · 스캔 문서의 문자 인식 기반 기술](https://app.notion.com/p/1c4a6598e25a8216875781aedee32bea)
  - 핵심: 이미지에서 문자를 감지하고 읽는 OCR은 **Computer Vision**에 기반한다.
---

## 🔍 4. OCR이 글자를 읽는 과정

세부 기술을 외우지 마세요. **흐름**만 보면 됩니다.

### 전체 흐름

**Image Capture → Image Cleaning → Text Detection → Character Recognition → Output Text**

### ① Image Capture — 이미지 받기

- 스마트폰 사진
- 스캔 문서
- 비디오의 한 Frame
### ② Image Cleaning & Enhancement — 읽기 쉽게 만들기

- Noise 제거
- Contrast 개선
- Rotation / Blur 보정
### ③ Text Detection — 글자가 있는 위치 찾기

이미지·그래픽·배경과 글자 영역을 구분합니다.

### ④ Character Recognition — 실제 글자 읽기

문자, 숫자, 기호를 인식합니다.

### ⑤ Output Text — 읽을 수 있는 텍스트 만들기

인식한 문자들을 단어와 문장으로 묶어 디지털 텍스트로 제공합니다.

> **여기까지가 OCR의 역할입니다.**
>
> OCR이 `23.50`을 읽었다고 해서 이것이 **영수증의 총액인지 자동으로 아는 것은 아닙니다.**
>

---

## 🧠 5. OCR은 글자를 읽지만 의미는 모릅니다

영상에 나오는 예는 Business Card입니다.

OCR은 다음 문자열을 읽어냅니다.

- 이름
- 전화번호처럼 보이는 숫자
- 이메일 주소처럼 보이는 문자열
하지만 OCR 자체는 이것이 각각 **Name / Phone / Email** 같은 어떤 업무 필드에 해당하는지까지 판단하지는 않습니다.

### 그래서 한 단계가 더 필요합니다

**OCR Output → Field Extraction → Field Mapping → Structured Data**

> **OCR과 Information Extraction을 같은 것으로 생각하지 마세요.**
>
> OCR은 Information Extraction의 중요한 첫 단계일 수 있지만, 최종 목표는 **의미가 있는 구조화 데이터**입니다.
>

---

## 🧾 6. Field Extraction과 Mapping

**Field Extraction**은 OCR로 읽은 텍스트 중 어떤 값이 업무적으로 중요한지 찾는 과정입니다.

**Field Mapping**은 그 값을 정해진 필드 이름에 연결하는 과정입니다.

### 영수증 예시

OCR 결과:

> Contoso Coffee

> August 15

> 6.97

Field Mapping 결과:

| Field | Value |
|---|---|
| Vendor | Contoso Coffee |
| Date | August 15 |
| Total | $6.97 |

### 핵심 차이

**OCR:** “6.97이라는 글자가 있다.”  

**Field Extraction:** “6.97은 이 영수증의 Total이다.”

---

## 🗺️ 7. Field Extraction의 다섯 단계

영상에서는 다음 순서로 진행합니다.

### ① OCR Output Ingestion

OCR에서 나온:

- Text
- Text Position
- Confidence Score
등을 받아옵니다.

위치 정보도 중요합니다. 같은 숫자라도 문서의 어느 위치에 있는지에 따라 Invoice Number, Customer ID, Phone Number 등이 될 수 있기 때문입니다.

### ② Field Detection

Date, Total 같은 **후보 필드**를 찾습니다.

### ③ Field Mapping

찾은 값을 실제 업무 필드에 연결합니다.

이때 다음 정보를 함께 봅니다.

- Context
- Position
- 단어 간 Relationship(관계)
### ④ Data Normalization

데이터를 일정한 형식으로 정리합니다.

예를 들어:

- 여러 날짜 표현 → 동일한 날짜 형식
- 여러 통화 표현 → 일관된 Currency 형식
- 불필요한 문자 → 정리된 Text
### ⑤ Business System Integration

구조화된 결과를 실제 시스템에서 사용합니다.

- Database 저장
- Accounting System 전송
- Workflow 실행
- Approval Process 시작
> **한 줄로 기억하기**
>
> **읽기 → 의미 찾기 → 필드에 연결 → 형식 통일 → 업무에 사용**
>

---

## 🏢 8. Information Extraction이 업무에 주는 가치

사람이 문서를 읽고 데이터를 다시 입력하던 일을 AI가 대신합니다.

### 대표 효과

- Receipt / Invoice 자동 처리
- Expense와 Trend 분석
- 구조화 데이터 저장
- Reporting
- 다른 AI나 Application의 입력으로 활용
- Workflow / Approval 자동 실행
즉, Information Extraction의 진짜 가치는 **문서를 읽는 것 자체가 아니라 그 결과를 다음 업무에 바로 연결할 수 있다는 점**입니다.

---

## 🧪 9. 데모에서 확인한 것

영상 후반에서는 영수증을 분석하는 Information Extraction Sample을 돌려 봅니다.

### 데모 흐름

1. 영수증 이미지를 준비합니다.
2. Analyze를 실행합니다.
3. OCR로 문서의 글자를 읽습니다.
4. Field Extraction으로 의미 있는 필드를 찾습니다.
5. 결과 화면에서 구조화된 값을 확인합니다.
### 화면에 나온 필드

- Vendor
- Vendor Address
- Vendor Phone
- Receipt Date
- Receipt Time
- Total Spent
- Items / Receipt Details
여러 영수증을 넣어도 같은 종류의 정보를 구조화된 형태로 추출하는 모습을 확인합니다.

> **영상에서 직접 강조하는 포인트**
>
> 이 데모는 **OCR + Generative AI 도구**를 함께 사용해 영수증에서 정보를 추출하는 예입니다.
>

### 💻 실습 환경 안내

이 Sample Exercise를 직접 돌리려면 하드웨어 조건이 따로 있을 수 있습니다. Learning Path의 Lab Steps에서 먼저 확인하세요.

> 이 설명은 **해당 로컬 실습 예제의 실행 환경**에 대한 안내입니다. AI-901 전체 과정에서 고성능 PC가 반드시 필요하다는 의미로 이해할 필요는 없습니다.
>

---

## 📝 10. AI-901 문제은행으로 연결하기

이번 영상의 핵심은 **OCR과 구조화 정보 추출의 차이**입니다.

### 영상 내용과 직접 연결

- [Q017 · 스캔 문서의 문자 인식 기반 기술](https://app.notion.com/p/1c4a6598e25a8216875781aedee32bea)
  - OCR은 이미지 속 글자를 읽는 **Computer Vision** 기술입니다.
### 영상 개념을 시험 용어로 확장해서 복습

- [Q005 · 송장에서 중첩 필드 추출](https://app.notion.com/p/c4aa6598e25a820e9ca781fab1b58987)
  - OCR만으로 끝나지 않고 **업무 스키마에 맞춘 구조화 필드 추출**이 필요하다는 점을 확인합니다.
- [Q031 · Content Understanding 기능 판단](https://app.notion.com/p/dd7a6598e25a82ce9a3201e78991f8d1)
  - 문서뿐 아니라 이미지·오디오·비디오 등 여러 콘텐츠에서 정보를 구조화할 수 있다는 개념을 복습합니다.
> `Azure Content Understanding analyzer` 같은 제품·구현 용어는 이번 영상에서 직접 자세히 가르치지 않습니다. 위 문제는 **이번 영상에서 배운 OCR → 구조화 필드 추출 개념을 시험 문제에 연결하는 확장 복습**으로 사용하세요.
>

---

## ✅ 11. 1분 핵심 정리

- **Information Extraction** = 비정형 콘텐츠 → 구조화된 사용 가능 데이터
- **OCR** = 이미지 속 글자를 디지털 텍스트로 변환
- OCR은 **Text를 읽지만 Meaning까지 완성하지는 않음**
- **Field Extraction** = 중요한 값을 찾기
- **Field Mapping** = 값을 Vendor / Date / Total 같은 필드에 연결
- **Normalization** = 날짜·통화 등의 형식을 일관되게 정리
- 최종 결과는 Database, Accounting System, Workflow 등에 연결 가능
- 영상 데모는 OCR과 Generative AI를 이용해 영수증의 여러 필드를 자동 추출하는 사례
---

## ☑️ 학습을 마치기 전에 스스로 확인해 보기

- [ ] Information Extraction을 한 문장으로 설명할 수 있다.
- [ ] OCR과 Field Extraction의 차이를 설명할 수 있다.
- [ ] OCR의 입력과 출력 방향을 설명할 수 있다.
- [ ] OCR이 `23.50`을 읽는 것과 그것을 `Total`로 판단하는 것이 왜 다른지 설명할 수 있다.
- [ ] Field Detection → Mapping → Normalization 흐름을 설명할 수 있다.
- [ ] 영수증에서 추출할 수 있는 필드를 4개 이상 말할 수 있다.
- [ ] 구조화 결과가 실제 업무 시스템에 어떻게 사용되는지 한 가지 예를 들 수 있다.
> **이번 화에서 가장 중요한 한 문장**
>
> **OCR은 글자를 읽고, Information Extraction은 그 글자에 업무 의미를 붙여 구조화합니다.**
>
