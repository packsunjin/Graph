# 실습05. Microsoft Foundry 컴퓨터 비전 시작하기

> **이 실습의 위치: AI-901 과정 → Microsoft Foundry 컴퓨터 비전 시작하기**
>
> Microsoft Foundry의 생성형 AI 모델을 사용해 이미지를 분석하고, 새로운 이미지를 생성하며, 구독에서 지원되는 경우 비디오 생성까지 체험하는 실습이에요.
>

## 📌 실습 정보

| 항목 | 내용 |
|---|---|
| 실습 주제 | 이미지 분석 · 멀티모달 프롬프트 · 이미지 생성 · 선택형 비디오 생성 · API 코드 확인 |
| 난이도 | 200 (기초 이상 · 따라 하기 중심) |
| 예상 소요 시간 | 약 30분 |
| 필요 환경 | Azure 구독 · Microsoft Foundry 리소스 생성 권한 · 모델 배포 할당량 · 웹 브라우저 |
| 실습 이미지 | [images.zip 다운로드](https://microsoftlearning.github.io/mslearn-ai-fundamentals/data/images.zip) |
| 추가 테스트 이미지 | [joystick.png 열기](https://microsoftlearning.github.io/mslearn-ai-fundamentals/data/joystick.png) |
| 원본 실습 | [Get started with computer vision in Microsoft Foundry](https://github.com/MicrosoftLearning/mslearn-ai-fundamentals/blob/main/Instructions/Exercises/05a-image-analysis.md) |

> **화면과 모델 목록이 다를 수 있어요!**
>
> Microsoft Foundry 포털과 모델 카탈로그는 계속 업데이트됩니다. 실제 메뉴 위치, 모델 이름, 코드 보기 기능이 이미지와 다를 수 있으며, 이미지·비디오 생성 모델은 구독과 지역에 따라 제공되지 않을 수 있어요.
>

## 🎯 실습 목표

이 실습을 마치면 다음을 할 수 있어요.

- 🏗️ Microsoft Foundry 프로젝트를 만들고 비전 입력을 지원하는 모델을 배포할 수 있어요.
- 👁️ 이미지와 텍스트를 함께 입력하는 **멀티모달 프롬프트**로 이미지 내용을 분석할 수 있어요.
- 🧑‍💻 Azure OpenAI Responses API에서 `input_text`와 `input_image`를 함께 전달하는 코드 구조를 설명할 수 있어요.
- 🎨 텍스트 설명을 기반으로 새로운 이미지를 생성할 수 있어요.
- 🎬 구독에서 지원되는 경우 텍스트 프롬프트로 비디오를 생성할 수 있어요.
- ⚖️ 이미지 분석, 이미지 생성, 비디오 생성의 입력·출력과 활용 목적을 비교할 수 있어요.
## 🧠 미리 알아두기

- **컴퓨터 비전(Computer vision)** : 사진, 영상, 문서 등 시각 데이터를 AI가 이해하고 처리하도록 하는 기술이에요.
- **멀티모달 모델** : 텍스트와 이미지처럼 서로 다른 형식의 데이터를 함께 입력받아 처리하는 모델이에요.
- **이미지 분석** : 이미지를 입력으로 받아 물체, 상황, 특징이나 의미를 텍스트로 설명하는 작업이에요.
- **텍스트-이미지 생성** : 텍스트 프롬프트를 입력해 새로운 이미지를 만드는 작업이에요.
- **텍스트-비디오 생성** : 장면과 움직임을 설명하는 프롬프트를 입력해 짧은 영상을 생성하는 작업이에요.
- **할당량(Quota)** : 지역과 모델별로 배포하거나 호출할 수 있는 사용 한도예요.
- **DALL-E** 이미지 생성 모델은 `dall-e-3` 2026년 3월 4일에 사용 중지되었으며 더 이상 새 배포에 사용할 수 없습니다. 기존 배포는 작동하지 않습니다. `gpt-image-` 대신 이미지 생성에 계열 모델을 사용합니다. 업데이트된 지침은 [**이미지 생성 방법 가이드**](https://learn.microsoft.com/ko-kr/azure/ai-foundry/openai/how-to/dall-e) 를 참조하세요.<br>
<br>

## ✅ 시작 전 체크리스트

- [ ] ☁️ Azure 구독이 있는 계정으로 Microsoft Foundry에 로그인할 수 있어요.
- [ ] 🔑 리소스 그룹과 Foundry 리소스를 만들 권한이 있어요.
- [ ] 📦 모델을 배포할 수 있는 지역별 할당량이 있어요.
- [ ] 📁 `images.zip`을 다운로드하고 압축을 해제할 수 있어요.
- [ ] 🔐 실제 개인정보나 민감한 이미지 대신 실습용 이미지만 사용할 준비가 되었어요.
> **비용·저작권·보안 안내**
>
> 모델 배포와 이미지·비디오 생성에는 사용량에 따른 요금이 발생할 수 있어요. API 키는 워크북이나 화면 캡처에 기록하지 마세요. 업로드하는 이미지의 저작권과 개인정보를 확인하고, 생성 결과는 사실 확인과 안전성 검토 후 사용해 주세요.
>

---

# 👣 Task 1. Microsoft Foundry 프로젝트 만들기

Foundry는 프로젝트 단위로 모델, 데이터와 AI 자산을 관리해요.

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

- 3️⃣ 프로젝트 생성이 완료될 때까지 기다려요. 완료되면 아래와 비슷한 홈 화면이 열려요.
![Microsoft Foundry 프로젝트 홈 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry-portal-home.png)
### ✍️ 내 프로젝트 정보

| 항목 | 내 설정 |
|---|---|
| 프로젝트 이름 |  |
| 리소스 그룹 |  |
| 지역 |  |

---

# 👣 Task 2. 실습 이미지와 비전 모델 준비하기

먼저 분석할 이미지를 준비하고, 이미지 입력을 처리할 수 있는 모델을 배포해요.

- 1️⃣ 새 브라우저 탭에서 [images.zip](https://microsoftlearning.github.io/mslearn-ai-fundamentals/data/images.zip)을 다운로드해요.
- 2️⃣ 압축 파일을 로컬 폴더에 풀고 포함된 이미지들을 확인해요.
- 3️⃣ Microsoft Foundry로 돌아가 **Discover → Models**에서 모델 카탈로그를 열어요.
- 4️⃣ `gpt-5-mini`를 검색하고 기본 설정으로 배포해요.
> **모델 또는 할당량이 없다면**
>
> 같은 지역에서 이미지 입력을 지원하는 다른 모델(예: `gpt-5.1`)을 선택하거나, 사용 가능한 지역에 새 프로젝트를 만들 수 있어요. 모델 상세 페이지에서 이미지 입력 지원 여부를 확인하세요.
>

- 5️⃣ 배포가 완료되면 자동으로 열리는 모델 플레이그라운드를 확인해요.
![모델 플레이그라운드](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/model-playground.png)
### 🔍 중간 점검 퀴즈 1

Q. 모든 언어 모델이 이미지 파일을 입력받을 수 있을까요?

<details>
<summary>정답 확인하기</summary>

아니에요. 이미지 분석을 하려면 비전 입력을 지원하는 멀티모달 모델이 필요해요. 모델 카탈로그나 상세 페이지에서 지원되는 입력 형식을 확인해야 합니다.

</details>

---

> **연관 기출문제**
>
> 이미지 입력을 지원하는 모델을 Model catalog에서 확인하고 배포한 이번 단계는 **Q043 · Foundry 모델 배포 전제 판단**, **Q050 · 다양한 모델 비교·배포 위치**와 연결됩니다. 두 문제의 상세 해설은 실습01에서 확인합니다.
>

---

# 👣 Task 3. 생성형 AI 모델로 이미지 분석하기

이미지와 질문을 하나의 프롬프트로 보내 빈티지 컴퓨터 하드웨어를 분석해 봐요.

- 1️⃣ 플레이그라운드 왼쪽 탐색 창을 접어 작업 공간을 넓혀요.
- 2️⃣ **Instructions**를 다음과 같이 설정해요.
```plain text
You are an AI assistant that helps people identify vintage computer hardware.

당신은 사람들이 빈티지 컴퓨터 하드웨어를 식별하는 데 도움을 주는 AI 비서입니다.
```

- 3️⃣ Chat 창에서 **Upload image**를 선택하고 압축을 해제한 이미지 중 하나를 업로드해요.
- 4️⃣ 아래 질문을 입력해 이미지와 함께 전송해요.
```plain text
What can you tell me about this?

이것이 무엇인지 알려주세요.
```

- 5️⃣ 모델이 이미지 속 장치의 종류, 시대, 특징과 용도를 설명하는지 확인해요.
![이미지가 포함된 멀티모달 프롬프트](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/image_prompt.png)
- 6️⃣ 나머지 이미지에도 다음 질문을 사용해 결과를 비교해요.
```plain text
What is this?
이것이 무엇인가요?
```

```plain text
Tell me about this.
이것에 대해 이야기해 주세요.
```

### 📝 이미지 분석 기록

| 이미지 | 모델이 식별한 대상 | 근거로 제시한 특징 | 확인이 필요한 내용 |
|---|---|---|---|
| 이미지 1 |  |  |  |
| 이미지 2 |  |  |  |
| 이미지 3 |  |  |  |

> **이미지를 본다고 항상 정확한 것은 아니에요**
>
> 모델은 이미지의 시각적 특징과 학습된 패턴을 바탕으로 답변해요. 흐릿한 사진, 가려진 로고, 비슷한 제품이 있으면 잘못 식별하거나 존재하지 않는 세부 정보를 만들어낼 수 있으므로 중요한 결과는 다른 자료로 검증해야 해요.
>

### 🧩 미니 챌린지

같은 이미지에 아래 프롬프트를 사용해 답변의 구조가 어떻게 달라지는지 확인해 보세요.

```plain text
Identify the device in this image. Return the result as a table with columns for probable name, approximate era, visible evidence, and confidence level.

이미지 속 장치를 식별하십시오. 결과는 예상 명칭, 대략적인 제작 연대, 육안으로 확인 가능한 증거, 그리고 식별 신뢰도를 열로 하는 표 형식으로 반환하십시오.
```

---

# 👣 Task 4. 이미지 분석용 클라이언트 코드 확인하기

앱에서 이미지를 분석하려면 Azure OpenAI Responses API 요청에 텍스트와 이미지 콘텐츠를 함께 포함해요.

- 1️⃣ Chat 창에서 **Call model** 탭을 열어요.
- 2️⃣ 아래 옵션을 선택해요.
| 옵션 | 선택값 |
|---|---|
| Language | Python |
| Authentication | Key authentication |

- 3️⃣ 기본 텍스트 예제를 아래와 같은 멀티모달 입력 구조로 변경할 수 있는지 확인해요.
```python
from openai import OpenAI

endpoint = "https://your-project-resource.openai.azure.com/openai/v1/"
deployment_name = "mygpt-5-mini"
api_key = "<your-api-key>"

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

response = client.responses.create(
    model=deployment_name,
    input=[{
        "role": "user",
        "content": [
            {"type": "input_text", "text": "what's in this image?"},
            {"type": "input_image", "image_url": "https://an-online-image.jpg"},
        ],
    }],
)

print(f"answer: {response.output[0]}")
```

> **API 키를 코드에 직접 저장하지 마세요**
>
> 예제의 `api_key`는 구조를 설명하기 위한 자리 표시자예요. 실제 앱에서는 환경 변수, Azure Key Vault 또는 Microsoft Entra ID 같은 안전한 인증 방법을 사용하세요.
>

### 🔍 중간 점검 퀴즈 2

Q. `input_text`와 `input_image`는 각각 어떤 역할을 하나요?

<details>
<summary>정답 확인하기</summary>

`input_text`는 이미지에 대해 무엇을 분석하거나 답할지 지시하고, `input_image`는 모델이 확인할 실제 시각 데이터를 전달해요. 두 입력이 하나의 사용자 메시지 안에 함께 포함됩니다.

</details>

---

## 🧭 멀티모달 요청 구조 정리

| 구분 | 시험에서 기억할 내용 |
|---|---|
| 메시지 역할 | 텍스트와 이미지는 같은 `user` 메시지의 `content` 배열에 함께 포함 |
| 텍스트 타입 | `input_text` |
| 이미지 타입 | `input_image` |
| 공개 이미지 | 인터넷에서 접근 가능한 HTTPS URL 사용 |
| 로컬 이미지 | Base64로 인코딩해 `data:image/jpeg;base64,...` 형식으로 포함 |
| 업로드 이미지 재사용 | 지원되는 API에서 Files API의 `file_id` 사용 |
| 호출 대상 | Playground가 아니라 배포된 모델의 endpoint |

---

# 👣 Task 5. 텍스트 프롬프트로 이미지 생성하기

이제 시각 데이터를 이해하는 것을 넘어 새로운 이미지를 생성해 봐요.

> **선택형 실습: 구독과 지역 지원 필요**
>
> 이 단계는 이미지 생성 모델을 사용할 수 있는 Azure 구독과 지역별 할당량이 필요해요. 지원되지 않으면 모델 카탈로그 확인까지만 진행하고 다음 단계로 넘어가도 됩니다.
>

- 1️⃣ 모델 화면에서 뒤로 이동하거나 **Models** 페이지를 열어 프로젝트의 모델 배포 목록으로 이동해요.
- 2️⃣ **Deploy a base model**을 선택해 모델 카탈로그를 열어요.
- 3️⃣ 필터를 아래처럼 설정해요.
| 필터 | 선택값 |
|---|---|
| Collections(컬렉션) | Direct from Azure |
| Inference tasks(유추 작업) | Text to image |

![이미지 생성 모델 목록](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/0-image-generation-models.png)
- 4️⃣ 사용 가능한 모델 중 `gpt-image-1-mini`, `FLUX.2-pro` 또는 다른 텍스트-이미지 모델을 선택해 배포해요.
- 5️⃣ 이미지 플레이그라운드가 열리면 다음 프롬프트를 입력해요.
```plain text
A vintage PC with a CRT monitor.

CRT 모니터가 달린 구형 PC.
```

- 6️⃣ 생성된 이미지에서 프롬프트의 핵심 요소가 반영됐는지 확인해요.
![생성된 빈티지 PC 이미지](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/generated_image.png)
### 🎨 프롬프트 개선 실험

기본 프롬프트에 아래 요소를 하나씩 추가하고 결과를 비교해 보세요.

- 시대: `1980s`
- 스타일: `retro product photography`
- 구도: `front three-quarter view`
- 조명: `soft studio lighting`
- 배경: `inside a computer museum`
```plain text
A 1980s vintage PC with a CRT monitor, retro product photography, front three-quarter view, soft studio lighting, inside a computer museum.

1980년대 빈티지 PC와 CRT 모니터를 사용한 레트로 제품 사진입니다. 컴퓨터 박물관 내부에서 3/4 각도로 촬영했으며, 부드러운 스튜디오 조명이 비추고 있습니다.
```

### 📝 생성 이미지 평가

| 평가 항목 | 평가 및 근거 |
|---|---|
| 프롬프트 반영도 |  |
| 세부 묘사의 자연스러움 |  |
| 잘못 생성된 문자·부품 |  |
| 실제 콘텐츠 사용 가능성 |  |

---

## 🧭 이미지 분석과 이미지 생성 구분

| 작업 | 입력 | 출력 |
|---|---|---|
| 이미지 분석 | 기존 이미지 + 질문 | 설명·분류·추출 결과 |
| 이미지 생성 | 텍스트 프롬프트 | 새로운 이미지 |
| OCR | 문자가 포함된 이미지 | 인식된 텍스트 |
| Object detection | 기존 이미지 | 객체 종류와 위치 |

---

# 👣 Task 6. 이미지 생성용 코드 확인하기

선택한 이미지 생성 모델이 코드 예제를 제공하는 경우 OpenAI SDK 호출 구조를 확인해요.

- 1️⃣ 이미지 플레이그라운드에서 **View code** 또는 유사한 메뉴를 선택해요.
- 2️⃣ 아래 옵션을 선택해요.
| 옵션 | 선택값 |
|---|---|
| Language | Python |
| SDK | OpenAI SDK |
| Authentication | Key authentication |

- 3️⃣ 이미지 데이터가 Base64로 반환되고 파일로 저장되는 흐름을 확인해요.
```python
import base64
from openai import OpenAI

endpoint = "https://your-project-resource.openai.azure.com/openai/v1/"
deployment_name = "your-text-to-image-model-deployment"
api_key = "<your-api-key>"

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

img = client.images.generate(
    model=deployment_name,
    prompt="A cute baby polar bear",
    n=1,
    size="1024x1024",
)

image_bytes = base64.b64decode(img.data[0].b64_json)
with open("output.png", "wb") as f:
    f.write(image_bytes)
```

> **코드 보기 메뉴가 없을 수도 있어요**
>
> 일부 이미지 모델은 플레이그라운드에서 코드 예제를 제공하지 않아요. 이 경우 이미지 생성 실습만 완료하거나 코드 예제를 제공하는 다른 모델을 사용할 수 있어요.
>

---

# 👣 Task 7. 비디오 생성 모델 살펴보기 (선택)

구독에서 지원되는 경우 텍스트 프롬프트로 짧은 비디오도 생성해 볼 수 있어요.

> **선택형 실습: 비디오 모델 접근 권한 필요**
>
> 비디오 생성 모델은 제한된 지역이나 구독에서만 제공될 수 있고 별도 접근 요청이 필요할 수 있어요. 사용할 수 없다면 카탈로그 화면과 코드 구조만 확인하세요.
>

- 1️⃣ **Models → Deploy a base model**로 이동해요.
- 2️⃣ 필터를 아래처럼 설정해요.
| 필터 | 선택값 |
|---|---|
| Collections(컬렉션) | Direct from Azure |
| Inference tasks(유추 작업) | Video generation |

![비디오 생성 모델 목록](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/0-video-generation-models.png)
- 3️⃣ 사용 가능하다면 `Sora-2` 또는 제공되는 비디오 생성 모델을 배포해요.
- 4️⃣ 비디오 플레이그라운드에서 다음 프롬프트를 입력해요.
```plain text
A retro computer game.

레트로 컴퓨터 게임.
```

- 5️⃣ 장면, 움직임, 길이와 시각적 일관성을 확인해요.
![생성된 비디오 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/generated_video.png)
### 🧩 비디오 프롬프트 미니 챌린지

```plain text
A five-second cinematic video of a 1980s computer lab, glowing CRT monitors, students typing, slow camera movement, realistic lighting.

1980년대 컴퓨터 실습실을 배경으로 한 5초짜리 영화 같은 영상. 빛나는 CRT 모니터, 타자 치는 학생들, 느린 카메라 움직임, 사실적인 조명이 어우러져 있다.
```

### 🧑‍💻 REST API 예제 확인

```bash
curl -X POST "https://your-project-resource.openai.azure.com/openai/v1/video/generations/jobs" \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $AZURE_API_KEY" \
-d '{
  "prompt": "A video of a cat",
  "height": "1080",
  "width": "1080",
  "n_seconds": "5",
  "n_variants": "1",
  "model": "sora"
}'
```

> **비디오 생성은 작업(Job) 방식으로 처리될 수 있어요**
>
> 비디오는 생성 시간이 길기 때문에 요청 즉시 파일이 반환되는 대신 작업 ID를 받고, 완료 상태를 확인한 뒤 결과를 다운로드하는 비동기 흐름을 사용하는 경우가 많아요.
>

---

# 👣 Task 8. 세 가지 비전 작업 비교하기

| 작업 | 주요 입력 | 주요 출력 | 활용 예시 |
|---|---|---|---|
| 이미지 분석 | 이미지 + 질문 | 설명·분류·추출 결과 | 제품 식별, 사진 설명, 품질 검사 |
| 이미지 생성 | 텍스트 프롬프트 | 정적 이미지 | 콘셉트 시안, 교육 자료, 마케팅 초안 |
| 비디오 생성 | 장면·동작 프롬프트 | 짧은 영상 | 스토리보드, 홍보 시안, 시뮬레이션 |

### 🔍 중간 점검 퀴즈 3

Q. 생성형 AI가 만든 이미지나 비디오를 바로 공식 홍보물로 사용해도 될까요?

<details>
<summary>정답 확인하기</summary>

바로 사용하기보다는 사실성, 안전성, 편향, 저작권과 상표, 인물의 동의, 조직의 브랜드 기준을 검토해야 해요. 특히 생성된 글자, 로고, 제품 구조와 역사적 사실은 오류가 없는지 확인해야 합니다.

</details>

### 💬 한 줄 정리

- 이미지 분석 모델이 가장 유용할 것 같은 업무:
- 이미지 생성 모델을 사용할 때 가장 중요한 검토 항목:
- 비디오 생성이 이미지 생성보다 어려운 이유:
---

# 🧹 정리하기

실습을 마쳤다면 불필요한 요금을 방지하기 위해 리소스를 삭제해요.

- 1️⃣ [Azure portal](https://portal.azure.com)을 열어요.
- 2️⃣ 실습에서 사용한 리소스 그룹을 선택해요.
- 3️⃣ **Delete resource group**을 선택해요.
- 4️⃣ 리소스 그룹 이름을 입력하고 삭제를 확인해요.
> **공용 리소스 그룹은 삭제하지 마세요**
>
> 다른 교육이나 업무에서 함께 사용하는 리소스가 포함되어 있다면 전체 리소스 그룹 대신 이번 실습에서 생성한 모델 배포와 리소스만 선별해 삭제하세요.
>

## ✅ 실습 완료 체크리스트

- [ ] Microsoft Foundry 프로젝트를 만들었어요.
- [ ] `images.zip`을 내려받아 실습 이미지를 준비했어요.
- [ ] 비전 입력을 지원하는 모델을 배포했어요.
- [ ] 이미지와 텍스트를 함께 입력해 이미지 분석을 수행했어요.
- [ ] `input_text`와 `input_image`가 포함된 API 코드 구조를 확인했어요.
- [ ] 가능한 경우 이미지 생성 모델을 배포하고 결과를 만들었어요.
- [ ] 가능한 경우 이미지 생성 코드 예제를 확인했어요.
- [ ] 가능한 경우 비디오 생성 모델과 REST API 구조를 살펴봤어요.
- [ ] 생성 결과의 오류·저작권·안전성 검토 필요성을 정리했어요.
- [ ] 불필요한 Azure 리소스를 정리했어요.
## 💬 실습 소감

- 가장 흥미로웠던 기능:
- 분석 또는 생성 결과에서 발견한 한계:
- 실제 수업이나 업무에 적용하고 싶은 아이디어:
