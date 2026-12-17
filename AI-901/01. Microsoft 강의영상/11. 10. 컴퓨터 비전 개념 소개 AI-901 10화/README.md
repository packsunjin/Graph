# 10. 컴퓨터 비전 개념 소개 | AI-901 | 10화

> **10. 컴퓨터 비전 개념 소개 | AI-901 | 제10화**
>
> 이번 영상에서는 AI가 이미지를 **분류하고, 객체의 위치를 찾고, 픽셀 단위로 구분하고, 장면의 의미를 이해하는 방법**을 배웁니다.
>
> 그리고 CNN과 Vision Transformer가 이미지를 바라보는 방식, Diffusion Model이 새로운 이미지와 비디오를 만드는 기본 원리까지 살펴봅니다.
>
> 모델 구조를 외우려 하지 마세요. **“이 작업은 무엇을 알고 싶은 건가?”** 이 기준으로 구분하면 훨씬 쉽습니다.
>

## 🤔 영상을 보기 전에 생각해 보기

노트북이 내 얼굴을 보고 잠금을 해제한다고 생각해 보세요.

사람에게는 자연스럽지만 컴퓨터에게는 다음과 같은 질문이 필요합니다.

- 사진 전체가 무엇인지 판단해야 하나요?
- 이미지 안에서 특정 물체가 **어디에 있는지** 찾아야 하나요?
- 물체의 정확한 영역을 **픽셀 단위**로 구분해야 하나요?
- 장면에서 **무슨 일이 벌어지고 있는지** 이해해야 하나요?
- 아니면 텍스트 설명을 바탕으로 **새 이미지를 만들어야 하나요?**
> **이번 영상의 핵심 질문**
>
> “AI는 이미지를 어떤 수준까지 이해할 수 있고, 새로운 시각 콘텐츠는 어떻게 만들어 낼까요?”
>

---

## 🎯 이번 시간의 목표

영상을 다 보고 나면 아래 내용을 내 말로 설명할 수 있게 됩니다.

- **Computer Vision**이 이미지·비디오·카메라 영상을 이해하는 AI 분야라는 것을 설명할 수 있다.
- Image Classification, Object Detection, Semantic Segmentation, Contextual Image Analysis의 차이를 구분할 수 있다.
- CNN이 Edge·Shape·Texture 같은 **국소 패턴**을 찾는 방식이라는 것을 이해한다.
- Vision Transformer가 이미지를 Patch로 나누고 Attention을 이용해 **전체 관계와 문맥**을 보는 방식이라는 것을 이해한다.
- CNN과 Vision Transformer의 핵심 차이를 **Local Pattern vs Global Context**로 설명할 수 있다.
- Diffusion Model이 Noise에서 시작해 Prompt를 따라 이미지를 점차 만들어 가는 기본 원리를 설명할 수 있다.
- 기존 이미지를 **분석하는 것**과 새로운 이미지를 **생성하는 것**을 구분할 수 있다.
- 데모에서 이미지와 질문을 함께 입력해 AI가 장면을 해석하는 방식을 이해한다.
### 🔗 연계 실습

- 실습05. Microsoft Foundry 컴퓨터 비전 시작하기
---

## 🕒 영상과 함께 따라가기

| 영상 구간 | 영상에서 배우는 내용 | 내가 이해할 포인트 |
|---|---|---|
| 0:07 ~ 1:12 | 얼굴 인식 사례와 Computer Vision 소개 | AI가 이미지와 영상의 시각 정보를 이해할 수 있다. |
| 1:13 ~ 5:40 | Computer Vision의 네 가지 주요 작업 | Classification·Detection·Segmentation·Contextual Analysis가 서로 다른 질문에 답한다. |
| 5:41 ~ 7:52 | CNN | Filter를 이용해 Edge·Shape·Texture 같은 국소 특징을 단계적으로 학습한다. |
| 7:53 ~ 9:35 | Vision Transformer | 이미지를 Patch로 나누고 Attention으로 이미지 전체의 관계를 이해한다. |
| 9:36 ~ 12:52 | Image / Video Generation과 Diffusion Model | Noise에서 시작해 Prompt를 따라 점차 의미 있는 이미지를 만든다. |
| 12:53 ~ 16:26 | Computer Vision 데모 | 이미지와 자연어 질문을 함께 제공해 AI가 이미지를 해석하고 답변한다. |
| 16:27 ~ 끝 | 세션 정리 | 비전 작업·CNN·ViT·Diffusion의 큰 그림을 다시 확인한다. |

---

## 👁️ 1. Computer Vision이 다루는 것

**Computer Vision(컴퓨터 비전)**은 AI가 이미지, 비디오, 카메라 스트림에 들어 있는 시각 정보를 이해하도록 하는 분야입니다.

사람은 사진을 보고 “사과네”, “사람이 문 앞에 택배를 두고 있네” 하고 바로 알아봅니다. 컴퓨터는 어떤 종류의 분석을 할지 명확히 정해 줘야 합니다.

> **초보자라면 이렇게 기억하세요.**
>
> Computer Vision = **“컴퓨터가 사진과 영상을 보고 의미를 찾게 하는 기술”**
>

---

## 🧩 2. 같은 이미지도 무엇을 알고 싶은지에 따라 작업이 달라집니다

영상에서 다루는 대표 작업은 네 가지입니다.

| 작업 | 핵심 질문 | 영상 속 예시 |
|---|---|---|
| **Image Classification** | “이 이미지 전체는 무엇인가?” | 사과인가 오렌지인가? / 손상된 제품인가 정상 제품인가? |
| **Object Detection** | “무엇이 있고, 어디에 있는가?” | 바나나가 어디에 있는지 경계 상자(Bounding Box)로 표시 |
| **Semantic Segmentation** | “정확히 어떤 픽셀이 그 대상에 속하는가?” | 사과 영역의 픽셀을 정확히 구분 |
| **Contextual Image Analysis** | “이 장면에서 무슨 일이 일어나고 있는가?” | 사람이 사과를 먹고 있다 / 배달원이 문 옆에 택배 상자를 두고 있다 |

### 한 줄로 구분하면

- **Classification** → 무엇인가?
- **Detection** → 무엇이 어디에 있는가?
- **Segmentation** → 정확히 어느 Pixel인가?
- **Contextual Analysis** → 무슨 일이 일어나고 있는가?
> **시험에서 작업 이름보다 질문을 먼저 보세요.**
>
> 이미지 전체에 하나의 Label을 붙이면 **Classification**,
>
> 사물의 위치까지 찾으면 **Object Detection**,
>
> Pixel 수준의 영역을 구분하면 **Segmentation**입니다.
>

### 실제 업무에서 쓰이는 곳

- Classification → 제품 정상 / 불량 구분, 문서 종류 분류
- Object Detection → 창고 Package 위치, 매장 진열 상품, 차량과 보행자 탐지
- Semantic Segmentation → 의료 영상의 장기 영역, 제조 결함 영역, 위성 영상의 도로·건물·식생 구분
- Contextual Analysis → 이미지 Caption, 자동 Tagging, 장면·활동 이해
---

## 🧠 3. CNN이 이미지를 보는 방식

**CNN(Convolutional Neural Network)**은 오랫동안 Computer Vision의 기반이었던 모델입니다.

CNN은 이미지에 여러 **Filter**를 입혀 다음 같은 시각적 특징을 찾아냅니다.

- Edge — 가장자리
- Shape — 모양
- Texture — 질감
예를 들어 제품 사진을 분석한다면 처음에는 선과 모서리를 찾고, 이후 Bottle 같은 모양을 찾고, 마지막에는 “Water Bottle일 가능성이 높다”는 식으로 판단합니다.

### Feature Map

Filter를 적용한 결과 나오는 **Feature Map**은 모델이 이미지에서 무슨 특징을 발견했는지 정리한 기록이라고 보면 됩니다.

> **쉬운 비유**
>
> CNN의 Filter = 이미지에서 특정 특징만 강조해 보는 **특수 안경**
>
> Feature Map = 그 안경으로 보았을 때 발견한 특징을 정리한 **관찰 기록**
>

### CNN 학습의 핵심

CNN은 **Label이 붙은 이미지**를 수없이 보면서 어떤 시각 특징이 어떤 Label과 연결되는지 익혀 갑니다.

예를 들어 수천 장의 상품 이미지와 상품 이름을 함께 보여 주면, 모델은 어떤 특징이 각 상품을 구분하는 데 중요한지 점차 학습합니다.

---

## 🧱 4. Vision Transformer의 차이

**Vision Transformer(ViT)**는 CNN과 전혀 다른 방식으로 이미지를 봅니다.

### 전체 흐름

**Image → 작은 Patch로 나누기 → Patch를 Vector로 표현 → Attention → 이미지 전체 관계 이해**

이미지를 작은 Tile처럼 나눈 뒤 각 조각을 숫자 형태의 Vector로 표현하고, **Attention**을 이용해 서로 떨어진 부분끼리 어떤 관계가 있는지 봅니다.

예를 들어 얼굴과 모자를 각각 따로 보는 데서 끝나는 것이 아니라,

> “모자는 머리 위에 있다.”

라는 관계까지 함께 이해할 수 있습니다.

| 비교 | CNN | Vision Transformer |
|---|---|---|
| 주로 보는 것 | 가까운 영역의 Edge·Shape·Texture | 이미지 전체 Patch 사이의 관계 |
| 영상의 표현 | **Local Pattern** | **Global Context** |
| 쉽게 말하면 | 부분을 자세히 보며 특징을 쌓아 감 | 여러 부분의 관계를 함께 보며 장면을 이해 |

> **CNN과 ViT를 너무 깊게 공부할 필요는 없습니다.**
>
> 이번 영상에서는 구조를 구현하는 것이 아니라 **CNN은 Local Pattern, Vision Transformer는 Global Context**라는 차이를 이해하면 됩니다.
>

---

## 🎨 5. 분석과 생성은 다릅니다

지금까지는 **이미 있는 이미지에서 정보를 찾는 작업**이었습니다.

하지만 Image Generation은 반대입니다.

> **텍스트 Prompt → 새로운 이미지 생성**

영상에 나오는 예는 마케팅 팀의 요청입니다.

> “디지털 Whiteboard 주변에서 사람들이 협업하고 있는 현대적인 Office”

AI는 기존 이미지를 분류하는 것이 아니라 이 설명을 바탕으로 **새로운 이미지를 생성**합니다.

### 📝 문제은행으로 바로 확인하기

[Q016 · 텍스트 설명 기반 제품 이미지 생성](https://app.notion.com/p/df1a6598e25a8346a2cd01fa20a032cc)

- 문제 상황: 사용자 설명을 바탕으로 새로운 Product Image를 생성
- 기억할 답: **Image Generation**
> **시험에서 가장 먼저 확인할 것**
>
> - 기존 이미지에서 무엇인가를 찾는다 → **Image Analysis 계열**
> - 없던 이미지를 새로 만든다 → **Image Generation**

---

## 🌫️ 6. Diffusion Model이 이미지를 만드는 방식

Image Generation의 기본 원리는 **Diffusion Model**입니다.

### 학습할 때

원래의 깨끗한 이미지에 Noise를 조금씩 추가하면서 이미지가 어떻게 흐려지고 무너지는지를 학습합니다.

쉽게 말하면:

> **깨끗한 사진 → 점점 TV Noise처럼 변함**

### 이미지를 생성할 때

반대로 **무작위 Noise에서 시작**해서 Noise를 조금씩 제거합니다.

그리고 이 과정은 사용자가 입력한 **Prompt**의 안내를 받습니다.

예를 들어:

> “공원에서 막대기를 물고 있는 Dog”

라고 입력하면 모델은 Dog, Fur, Grass, Tree처럼 Prompt와 관련된 시각 특징이 남도록 점차 이미지를 정리합니다.

> **초보자 비유**
>
> Diffusion = **“TV 잡음 속에서 Prompt에 맞는 그림을 조금씩 조각해 내는 과정”**
>

### Video Generation으로 확장하면

같은 개념이 Video에도 그대로 적용됩니다.

단일 Image 대신 여러 Frame을 생성하면서:

- 움직임이 자연스럽게 이어지고
- 객체가 갑자기 이상하게 변하지 않으며
- 장면이 시간에 따라 일관되게 유지되도록 만듭니다.
### 영상에 나오는 활용 사례

- Marketing Campaign용 이미지 제작
- E-commerce Product Image 생성
- 촬영 전 Video Prototype 제작
- Designer의 아이디어 Variation 생성
---

## 🖼️ 7. 데모에서 확인한 것

영상 후반에는 Browser 기반 Chat Playground에서 **이미지와 자연어 질문을 함께** 넣어 봅니다.

### 실습 흐름

1. Chat Playground에서 **Image Analysis**를 활성화합니다.
2. 분석할 이미지를 올립니다.
3. 이미지와 함께 자연어 질문을 입력합니다.
4. AI가 이미지의 내용을 이해하고 질문에 맞는 답변을 생성합니다.
### 영상에 나오는 세 가지 예

- Banana Image → “이것으로 무엇을 요리할 수 있을까?” → Banana Pancake 제안
- Green Apple Image → “어떤 Dessert를 만들 수 있을까?” → Apple Crumble 제안
- Lemon Image → “무엇을 요리하면 좋을까?” → Lemon Chicken 제안
> 이 데모의 핵심은 단순히 **“사진 속 물체 이름 맞히기”**가 아닙니다.
>
> AI가 **이미지를 이해한 뒤 사용자의 자연어 질문과 연결해서 답변**한다는 점을 관찰하세요.
>

> **이 영상에서는 API의** **`input_image`****, Base64, URL 형식 같은 구현 세부 사항은 설명하지 않습니다.**
>
> 그 내용은 이후 Azure에서 Computer Vision을 실제로 구현하는 학습에서 다루는 것이 적절합니다.
>

---

## 🧠 8. 이번 영상에서 꼭 구분해야 할 것

| 상황 | 떠올릴 개념 |
|---|---|
| 사진 전체를 Apple / Orange로 구분 | Image Classification |
| 사진 속 Banana의 위치를 Box로 표시 | Object Detection |
| Apple 영역의 Pixel을 정확히 표시 | Semantic Segmentation |
| 사람이 Apple을 먹고 있다는 장면의 의미 이해 | Contextual Image Analysis |
| Edge·Shape·Texture 같은 가까운 특징을 단계적으로 분석 | CNN |
| 이미지 전체 Patch 사이의 관계를 Attention으로 이해 | Vision Transformer |
| 텍스트 설명에서 새로운 이미지 생성 | Image Generation |
| Noise에서 Prompt에 맞는 이미지를 점차 생성 | Diffusion Model |

---

## ✅ 1분 핵심 정리

- Computer Vision은 AI가 Image·Video·Camera Stream을 이해하는 분야입니다.
- **Classification = 무엇인가?**
- **Detection = 무엇이 어디에 있는가?**
- **Segmentation = 정확히 어느 Pixel인가?**
- **Contextual Analysis = 장면에서 무슨 일이 일어나는가?**
- CNN은 Edge·Shape·Texture 같은 **Local Pattern**을 단계적으로 찾습니다.
- Vision Transformer는 Patch와 Attention으로 이미지 전체의 **Global Context**를 봅니다.
- Image Generation은 기존 이미지를 분석하는 것이 아니라 **새 이미지를 만드는 작업**입니다.
- Diffusion Model은 Noise에서 시작해 Prompt를 따라 이미지를 점차 만들어 갑니다.
- 데모에서는 이미지와 자연어 질문을 함께 사용해 AI가 시각 정보를 이해하고 답변하는 모습을 확인했습니다.
---

## ☑️ 학습을 마치기 전에 스스로 확인해 보기

- [ ] Image Classification과 Object Detection의 차이를 설명할 수 있다.
- [ ] Object Detection과 Semantic Segmentation의 차이를 설명할 수 있다.
- [ ] Contextual Image Analysis가 무엇인지 예를 들어 설명할 수 있다.
- [ ] CNN을 **Local Pattern**이라는 표현과 연결할 수 있다.
- [ ] Vision Transformer를 **Patch + Attention + Global Context**로 설명할 수 있다.
- [ ] Image Analysis와 Image Generation의 차이를 구분할 수 있다.
- [ ] Diffusion Model의 기본 원리를 쉬운 말로 설명할 수 있다.
- [ ] Q016을 보고 Image Generation을 선택할 수 있다.
> 이번 영상의 목표는 비전 모델을 직접 구현하는 것이 아닙니다.
>
> **“어떤 시각 문제를 풀고 싶은가 → 어떤 Computer Vision 작업이 필요한가 → 분석인지 생성인지”**를 판단할 수 있으면 충분합니다.
>
