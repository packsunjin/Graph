# 11. Azure에서 컴퓨터 비전 시작하기 | AI-901 | 11화

> **11. Azure에서 컴퓨터 비전 시작하기 | AI-901 | 제11화**
>
> 이번 영상에서는 앞에서 배운 Computer Vision 개념을 **Microsoft Foundry에서 실제로 사용하는 방법**을 배웁니다.
>
> 핵심은 세 가지입니다. **① 이미지와 질문을 함께 보내 분석하기 ② 작업에 맞는 이미지·비디오 생성 모델 고르기 ③ Playground와 코드에서 실제로 사용하기**입니다.
>

## 🤔 영상을 보기 전에 생각해 보기

냉장고에 있는 재료 사진을 AI에게 보여 주고 이렇게 묻는다고 생각해 보세요.

> “이 재료로 무엇을 요리할 수 있어?”

AI가 제대로 답하려면 **사진 속 재료**와 **내 질문**을 동시에 이해해야 합니다.

그리고 이번에는 반대로 이렇게 요청할 수도 있습니다.

> “요리사가 주방에서 음식을 준비하는 이미지를 만들어 줘.”

첫 번째는 **기존 이미지를 이해하는 일**, 두 번째는 **새 이미지를 만드는 일**입니다.

> **이번 영상의 핵심 질문**
>
> “Microsoft Foundry에서는 이미지 분석, 이미지 생성, 비디오 생성을 어떻게 시작하고 실제 애플리케이션으로 연결할까요?”
>

---

## 🎯 이번 시간의 목표

영상을 다 보고 나면 아래 내용을 내 말로 설명할 수 있게 됩니다.

- **Multimodal Model**이 텍스트와 이미지처럼 여러 종류의 입력을 함께 처리할 수 있다는 것을 설명할 수 있다.
- 이미지를 모델에 전달할 때 **URL 또는 Base64**를 사용할 수 있다는 것을 이해한다.
- 하나의 요청 안에 **텍스트 지시와 이미지**를 함께 넣는 이유를 설명할 수 있다.
- 이미지 분석과 이미지 생성·비디오 생성을 구분할 수 있다.
- Foundry Model Catalog에서 모델 이름보다 먼저 **Task**를 기준으로 찾는 이유를 이해한다.
- 모델 선택 시 **작업(Task) · 품질(Quality) · 비용과 지연 시간(Cost/Latency)**을 비교할 수 있다.
- Foundry에서 이미지 분석 → 이미지 생성 → 비디오 생성으로 이어지는 실습 흐름을 설명할 수 있다.
- 코드 예제에서 Endpoint, Deployment Name, Authentication이 왜 필요한지 대략 이해한다.
### 🔗 선행 학습과 실습

- 선행 학습: [10. 컴퓨터 비전 개념 소개 | AI-901 | 10화](../11.%2010.%20%EC%BB%B4%ED%93%A8%ED%84%B0%20%EB%B9%84%EC%A0%84%20%EA%B0%9C%EB%85%90%20%EC%86%8C%EA%B0%9C%20AI-901%2010%ED%99%94/README.md)
- 연계 실습: 실습05. Microsoft Foundry 컴퓨터 비전 시작하기
---

## 🕒 영상과 함께 따라가기

| 영상 구간 | 영상에서 배우는 내용 | 내가 이해할 포인트 |
|---|---|---|
| 0:08 ~ 1:47 | 사진을 보고 질문에 답하는 AI 사례 | Computer Vision을 Azure에서 실제 애플리케이션으로 구현하는 것이 이번 영상의 목표다. |
| 1:48 ~ 5:27 | Multimodal Model을 이용한 이미지 분석 | 이미지와 텍스트를 함께 입력하고 모델이 두 정보를 결합해 답한다. |
| 5:28 ~ 8:38 | Image / Video Generation Model과 Model Catalog | 모델 이름보다 Task를 먼저 정하고 Quality·Cost·Latency를 비교한다. |
| 8:39 ~ 10:25 | Microsoft Foundry에서 모델 찾기 | Project → Build / Discover → Models에서 필요한 모델을 선택한다. |
| 10:26 ~ 15:55 | 이미지 분석 데모와 코드 확인 | 이미지를 첨부해 질문하고, SDK·REST·인증 방식으로 앱에 연결할 수 있다. |
| 15:56 ~ 21:24 | Text-to-Image 모델 실습 | Inference Task에서 Text to Image를 선택하고 Prompt로 새 이미지를 생성한다. |
| 21:25 ~ 24:37 | Video Generation 모델 실습 | Video Generation 모델을 선택하고 길이·화면비를 설정해 짧은 영상을 생성한다. |
| 24:38 ~ 끝 | 세션 정리 | Multimodal 분석과 시각 콘텐츠 생성의 전체 흐름을 복습한다. |

---

## 👀 1. Multimodal Model이란

**Multimodal**은 말 그대로 **한 가지가 아니라 여러 종류의 입력을 함께 다룬다**는 뜻입니다.

이번 영상에서 가장 중요한 조합은 다음과 같습니다.

**이미지 + 텍스트 질문 → 모델이 둘을 함께 이해 → 텍스트 답변**

예를 들어 고객이 오류 화면 Screenshot을 보내면 사용자가 오류를 장황하게 설명하지 않아도 AI가 이미지와 질문을 함께 보고 문제를 설명할 수 있습니다.

> **초보자라면 이렇게 기억하세요.**
>
> Multimodal AI = **“사진도 보고, 내가 하는 말도 함께 이해하는 AI”**
>

### 쓸 수 있는 곳

- 고객지원 — Screenshot을 보고 오류 내용 설명
- E-commerce — 제품 사진을 보고 제품 특징 설명
- 물류 — Package 사진을 보고 문제 여부 확인
- 문서 처리 — Chart, Diagram, Scanned Content를 보고 설명
---

## 🧩 2. 이미지와 질문을 모델에 전달하는 방법

코드를 외우지 마세요. **전체 흐름**만 보면 됩니다.

### ① 이미지를 준비합니다

모델이 이미지를 받을 수 있도록 다음 두 방식 중 하나를 사용할 수 있습니다.

- **Image URL** — 모델이 접근할 수 있는 이미지 주소
- **Base64** — 이미지 데이터를 텍스트 형태로 인코딩해서 요청 안에 포함
> **Base64를 어렵게 생각하지 마세요.**
>
> 이미지 파일 자체를 API 요청 안에서 전달할 수 있도록 **텍스트 형태로 바꾸는 방법**이라고 이해하면 됩니다.
>

### ② 하나의 Prompt 안에 Text와 Image를 함께 넣습니다

예를 들어:

> **Text:** “이 사진에 있는 재료로 어떤 디저트를 만들 수 있어?”

> **Image:** 사과 사진

이 요청에서 모델은 사진만 보는 것도 아니고 질문만 읽는 것도 아닙니다. **사진 속 대상과 질문의 목적을 함께 결합해서** 답을 만듭니다.

### ③ 모델이 두 입력을 함께 처리합니다

**Image + Text Instruction → Multimodal Model → Meaningful Text Response**

이것이 이번 영상에서 설명하는 Multimodal Image Analysis의 기본 구조입니다.

### 📝 문제은행으로 바로 확인하기

- [Q040 · 비전 모델 이미지 제공 형식](https://app.notion.com/p/804a6598e25a83558da581616def8b28)
  - 핵심: 이미지 자체는 **공개 URL 또는 Base64 데이터**로 제공할 수 있다.
- [Q002 · Responses API의 이미지 입력 형식](https://app.notion.com/p/ab8a6598e25a834d92478114a989d669)
  - 핵심: 로컬 이미지 데이터를 **Base64로 인코딩**해 전달할 수 있다.
- [Q035 · 텍스트와 이미지의 단일 요청 구조](https://app.notion.com/p/ffaa6598e25a82b98839014e30d1aa9e)
  - 핵심: 같은 사용자 메시지(User Message) 안에 **텍스트와 이미지를 함께 포함**한다.
- [Q044 · 이미지 분석 요청 content 타입](https://app.notion.com/p/ddca6598e25a824d8949014ec9689259)
  - 핵심: 이미지 입력 Content Item은 **`input_image`**이다.
---

## 🔀 3. 이미지 분석과 이미지 생성은 완전히 다른 작업입니다

| 구분 | 입력 | 출력 | 쉽게 말하면 |
|---|---|---|---|
| **Image Analysis** | 이미지 + 질문 | 텍스트 답변 | 이미 있는 사진을 **이해** |
| **Image Generation** | 텍스트 Prompt | 새 이미지 | 없던 그림을 **생성** |
| **Video Generation** | 텍스트 Prompt | 새 비디오 | 시간 흐름이 있는 장면을 **생성** |

> 시험 문제에서 가장 먼저 **입력과 출력**을 보세요.
>
> 기존 이미지를 보고 답한다면 **Analysis**, 텍스트 설명으로 새 이미지를 만든다면 **Image Generation**입니다.
>

### 📝 문제은행으로 바로 확인하기

- [Q016 · 텍스트 설명 기반 제품 이미지 생성](https://app.notion.com/p/df1a6598e25a8346a2cd01fa20a032cc)
  - 핵심: 텍스트 설명에서 **새 제품 이미지**를 만드는 작업 → **Image Generation**
---

## 🛍️ 4. Foundry Model Catalog 쓰기

Foundry Model Catalog는 여러 제공자의 AI 모델을 한곳에서 찾고 비교하는 중앙 카탈로그입니다.

모델 이름을 외울 필요는 없습니다.

### 모델 이름보다 먼저 물어볼 것

> **“내가 무엇을 하려고 하는가?”**

- 새 이미지 만들기 → **Text to Image**
- 새 비디오 만들기 → **Video Generation**
- 이미지와 질문을 함께 이해하기 → **Multimodal / Vision-capable Model**
> **초보자용 비유**
>
> Model Catalog에서 모델을 고르는 것은 카메라를 고르는 것과 비슷합니다.
>
> 빠르게 찍을 사진이면 휴대폰 카메라가 충분할 수 있고, 중요한 촬영이면 더 높은 품질의 장비를 선택할 수 있습니다.
>

---

## ⚖️ 5. 모델을 고를 때 비교할 기준

영상에서 강조하는 기준은 세 가지입니다.

| 기준 | 확인할 것 | 예시 |
|---|---|---|
| **Task** | 무엇을 만들거나 분석할 것인가? | Image / Video / Edit |
| **Quality** | 빠른 Draft인가, 높은 품질의 결과인가? | Prototype vs Marketing Visual |
| **Cost & Latency** | 비용과 처리 시간을 어느 정도 허용할 수 있는가? | 빠른 실험 vs 고품질 Production |

> **가장 중요한 순서**
>
> 먼저 **Task**를 정하고 → 필요한 **Quality**를 정하고 → **Cost와 Latency**를 비교합니다.
>

---

## 🧪 6. Foundry에서 이미지 분석하기

영상 데모에서는 기존 Foundry Project에 이미 배포된 **GPT-4.1-mini**를 그대로 씁니다.

> **주의:** GPT-4.1-mini는 데모에 나온 예시 모델일 뿐입니다. 모델 이름을 외우지 말고 **이미지와 질문을 함께 보내는 Multimodal 흐름**을 보세요.
>

### 데모 순서

1. Foundry Project를 엽니다.
2. 사용할 Model을 선택합니다.
3. Agent Instructions에 **“AI Cooking Assistant”** 역할을 줍니다.
4. Banana 이미지를 첨부합니다.
5. “이것으로 무엇을 요리할 수 있나요?”라고 질문합니다.
6. AI가 Banana를 이해하고 Smoothie, Bread, Pancake 등의 아이디어를 답합니다.
7. Apple 이미지로 다시 질문해 같은 흐름을 확인합니다.
### 여기서 봐야 할 것

**이미지 파일을 첨부했다 → AI가 이미지를 이해했다 → 자연어 질문의 의도와 결합했다 → 상황에 맞는 답을 만들었다.**

---

## 💻 7. 코드 화면에서 봐야 할 것

영상에 Chat Completions API와 Responses API 예시가 나오지만 **문법을 외우라는 게 아닙니다.**

다음 역할만 구분하면 충분합니다.

| 항목 | 역할 | 쉽게 기억하기 |
|---|---|---|
| **Endpoint** | Foundry 서비스에 연결할 주소 | AI 서비스의 주소 |
| **Deployment Name** | 어떤 배포 모델을 사용할지 지정 | 사용할 AI 선택 |
| **Authentication** | 서비스 사용 권한 확인 | 출입증 확인 |
| **Prompt / Input** | 모델에게 전달할 질문과 데이터 | AI에게 부탁할 내용 |

인증 방식으로는 **Entra ID**와 **API Key** 두 가지를 보여 줍니다.

> **SDK, REST API, Python, Java, C#, JavaScript** 등 여러 선택지가 나오지만 모두 외울 필요는 없습니다.
>
> **Foundry에서 시험한 AI 기능을 내 애플리케이션에서도 그대로 호출할 수 있다**는 것만 기억하세요.
>

---

## 🎨 8. Foundry에서 새 이미지 만들기

영상에서는 `Discover → Models → Inference Task → Text to Image` 흐름으로 이미지 생성 모델을 찾습니다.

데모에서는 여러 모델을 비교한 뒤 다음과 같은 Prompt를 사용합니다.

> “A chef preparing a meal.”

그리고 모델이 Prompt에 맞는 **새 이미지**를 생성하는 것을 확인합니다.

### 여기서 확인한 것

- Text-to-Image Task로 모델을 필터링할 수 있다.
- 모델의 사용 가능 Region을 확인할 수 있다.
- Prompt를 넣어 바로 결과를 시험할 수 있다.
- Image Size 같은 Parameter를 설정할 수 있다.
- 생성 결과를 코드나 REST 방식으로 애플리케이션에 연결할 수 있다.
> 영상에 나온 `FLUX.2-pro`, `FLUX.1-Kontext-pro`는 **데모용 예시 모델**입니다.
>
> 이름을 외우지 말고 **Text-to-Image라는 Task를 고르고 모델을 찾아 쓰는 과정**을 보세요.
>

---

## 🎬 9. Foundry에서 비디오 만들기

영상 후반에는 Model Catalog에서 **Video Generation** Task를 선택해 비디오 생성 모델을 찾습니다.

데모에서는 **Sora-2**를 예시로 사용해:

> “A chef busy in a kitchen.”

이라는 Prompt에서 짧은 비디오를 생성합니다.

### 비디오 생성에서 조정한 값

- **Duration** — 영상 길이
- **Aspect Ratio** — 예: 16:9 / 9:16
- **Prompt** — 어떤 장면을 만들지 설명
영상은 Image Generation보다 생성에 시간이 더 걸리는 모습을 보여 주며, 결과를 다운로드하고 REST API 호출 예시도 확인합니다.

> `Sora-2` 역시 **영상 데모의 예시 모델**입니다. 강의에서도 시점에 따라 다른 Video Generation 모델이 추가될 수 있다고 안내합니다.
>

---

## 🔗 10. 이번 강의 전체 흐름

### 이미지 분석

**Image 준비(URL / Base64) → Text Instruction + Image → Multimodal Model → Text Response**

### 이미지 생성

**Task 선택(Text to Image) → Model 선택 → Prompt → Parameter → New Image**

### 비디오 생성

**Task 선택(Video Generation) → Model 선택 → Prompt → Duration / Aspect Ratio → New Video**

> **AI-901에서 가장 먼저 확인할 것**
>
> 1. 입력이 무엇인가?
> 2. 원하는 출력이 무엇인가?
> 3. 기존 콘텐츠를 이해하는가, 새로운 콘텐츠를 만드는가?
> 이 세 가지를 보면 어떤 Computer Vision 작업이 필요한지 훨씬 쉽게 판단할 수 있습니다.
>

---

## 📚 11. AI-901 문제은행 연결

이번 영상에서 직접 학습한 내용과 연결되는 실제 문항입니다.

| 문항 | 이번 영상과 연결되는 핵심 |
|---|---|
| [Q002 · Responses API의 이미지 입력 형식](https://app.notion.com/p/ab8a6598e25a834d92478114a989d669) | Base64 이미지 데이터 |
| [Q035 · 텍스트와 이미지의 단일 요청 구조](https://app.notion.com/p/ffaa6598e25a82b98839014e30d1aa9e) | Text + Image를 같은 User Message에 포함 |
| [Q040 · 비전 모델 이미지 제공 형식](https://app.notion.com/p/804a6598e25a83558da581616def8b28) | Image URL 또는 Base64 |
| [Q044 · 이미지 분석 요청 content 타입](https://app.notion.com/p/ddca6598e25a824d8949014ec9689259) | `input_image` |
| [Q016 · 텍스트 설명 기반 제품 이미지 생성](https://app.notion.com/p/df1a6598e25a8346a2cd01fa20a032cc) | Text Prompt → 새 이미지 = Image Generation |

> **문제 풀이 순서**
>
> 먼저 문제에서 **입력과 출력**을 찾고 → Analysis인지 Generation인지 구분한 뒤 → API 문제라면 `input_text`, `input_image`, URL/Base64 같은 입력 형식을 확인하세요.
>

---

## ✅ 12. 1분 핵심 정리

- Multimodal Model은 **Text와 Image를 함께 처리**할 수 있습니다.
- 이미지는 **URL 또는 Base64** 형태로 모델에 전달할 수 있습니다.
- 하나의 요청 안에 **Text Instruction + Image**를 함께 넣으면 모델이 둘의 관계를 이해해 답합니다.
- Image Analysis는 기존 이미지를 이해하고, Image Generation은 **새 이미지를 생성**합니다.
- Foundry Model Catalog에서는 모델 이름보다 먼저 **Task**를 정하는 것이 중요합니다.
- 모델 선택 기준은 **Task · Quality · Cost/Latency**입니다.
- Foundry에서 **분석 → 이미지 생성 → 비디오 생성**까지 시험하고 코드로 연결할 수 있습니다.
---

## ☑️ 학습을 마치기 전에 스스로 확인해 보기

- [ ] Multimodal의 의미를 내 말로 설명할 수 있다.
- [ ] Image URL과 Base64가 왜 필요한지 설명할 수 있다.
- [ ] Text와 Image를 한 요청 안에 함께 넣는 이유를 설명할 수 있다.
- [ ] Image Analysis와 Image Generation을 구분할 수 있다.
- [ ] Text-to-Image와 Video Generation Task를 구분할 수 있다.
- [ ] 모델 선택 시 Task·Quality·Cost/Latency를 비교할 수 있다.
- [ ] Endpoint·Deployment Name·Authentication의 역할을 대략 설명할 수 있다.
- [ ] Q002·Q035·Q040·Q044·Q016의 핵심 포인트를 구분할 수 있다.
> 이번 강의에서 기억해야 할 한 문장은 이것입니다.
>
> **“이미지와 질문을 함께 이해하려면 Multimodal Model, 새로운 시각 콘텐츠를 만들려면 Generation Model을 사용한다.”**
>
