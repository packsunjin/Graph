# A5-U02. 멀티모달 모델로 이미지 분석하기

> **한눈에 보기**
>
> 텍스트와 이미지를 함께 이해하는 멀티모달 모델이 장면을 설명하고 질문에 답하며 시각 정보를 구조화하는 방식을 학습합니다.
>

## 🎯 학습 목표

- 멀티모달 모델의 의미를 설명할 수 있습니다.
- 이미지 분석 프롬프트의 입력과 출력을 설명할 수 있습니다.
- 같은 사용자 메시지에 텍스트와 이미지를 포함하는 Responses API 구조를 설명할 수 있습니다.
- 이미지 입력 방식과 비전 지원 모델 요건을 구분할 수 있습니다.
- 전통적인 목적별 비전 모델과 멀티모달 모델의 차이를 구분할 수 있습니다.
- 이미지 분석 결과의 정확성을 검증해야 하는 이유를 이해할 수 있습니다.
---

## 📘 핵심 이론

### 1. 멀티모달 모델

멀티모달 모델은 텍스트, 이미지, 음성과 같은 서로 다른 형태의 데이터를 함께 처리합니다. 이미지 분석에서는 그림과 자연어 질문을 동시에 입력받아 설명이나 답을 생성할 수 있습니다.

```plain text
이미지 + 자연어 질문 → 멀티모달 모델 → 설명·분류·질의응답·추출 결과
```

### 2. 수행할 수 있는 작업

- 이미지의 전체 장면 설명
- 객체와 속성 식별
- 이미지 내용에 관한 질문 답변
- 표, 차트와 화면의 정보 요약
- 이미지에서 특정 조건에 맞는 항목 찾기
- 여러 이미지 비교
### 3. 목적별 모델과 멀티모달 모델

| 구분 | 특징 | 적합한 상황 |
|---|---|---|
| 목적별 비전 모델 | 고정된 범주나 객체를 구조적으로 판별 | 자동화된 검사, 정해진 출력 형식 |
| 멀티모달 모델 | 자연어 지시로 다양한 분석 수행 | 유연한 설명, 질의응답, 복합 판단 |

### 4. Foundry의 멀티모달 모델

Foundry 모델 카탈로그에서는 GPT-4.1과 GPT-5 계열처럼 텍스트와 이미지를 함께 처리할 수 있는 모델을 선택할 수 있습니다. 실제 사용 가능한 모델과 버전은 지역, 구독과 카탈로그 업데이트에 따라 달라질 수 있으므로 모델 상세 페이지에서 입력 형식과 배포 조건을 확인합니다.

멀티모달 모델(예: gpt-4.1-mini)을 배포하면 플레이그라운드에서 바로 이미지를 업로드하고 프롬프트를 시험해볼 수 있습니다.

![Foundry 플레이그라운드에 동물 이미지를 업로드하는 화면](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-vision-azure/media/playground-upload-image.png)
이미지를 첨부하고 모델에게 설명을 요청하면 자연어 답변이 반환됩니다.

![이미지 설명을 요청하는 프롬프트와 모델 응답](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-vision-azure/media/image-analysis-result-playground.png)
### 5. 이미지 입력 방식과 요청 구조

이미지는 인터넷에서 접근 가능한 공개 URL, Base64로 인코딩한 데이터 URI 또는 Files API에 업로드한 파일 ID로 전달할 수 있습니다. 시험에서는 **content item 타입**과 **이미지 전달 형식**을 구분해야 합니다.

```plain text
요청 입력
  ├─ 텍스트: 이미지에서 확인할 질문과 출력 형식
  └─ 이미지: URL·Base64 데이터 또는 파일 ID
              ↓
멀티모달 모델 배포 엔드포인트
              ↓
텍스트 설명·질의응답·구조화 결과
```

클라이언트는 모델 배포 이름과 엔드포인트를 사용하고 하나의 요청에 텍스트와 이미지 콘텐츠를 함께 포함합니다.

#### 같은 사용자 메시지에 텍스트와 이미지 포함하기

Responses API에서는 한 개의 사용자 입력 항목 안에 `input_text`와 `input_image`를 함께 넣어 모델이 두 정보를 같은 문맥으로 처리하게 할 수 있습니다.

```python
response = client.responses.create(
    model="vision-model-deployment",
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "이 이미지의 주요 내용을 설명해 줘."},
                {"type": "input_image", "image_url": image_url}
            ]
        }
    ]
)
```

1. `role="user"`는 실제 사용자의 질문과 분석할 이미지를 전달합니다.
2. `content` 배열에 텍스트와 이미지를 함께 넣으면 한 번의 멀티모달 요청으로 처리됩니다.
3. `input_text`는 이미지에 대해 수행할 작업을 설명합니다.
4. `input_image`는 분석 대상 이미지를 공개 URL, Base64 데이터 URI 또는 Files API로 업로드한 파일 ID 방식으로 제공할 수 있습니다.
5. 배포한 모델은 이미지 입력을 지원하는 멀티모달·비전 지원 모델이어야 합니다.
| 항목 | 올바른 사용 | 주의할 점 |
|---|---|---|
| User message | 사용자 질문과 분석할 이미지 전달 | 이미지를 System message의 역할 지침으로 넣지 않음 |
| System instructions | 모델의 역할·안전 규칙·출력 방식 안내 | 분석 대상 이미지 자체를 전달하는 주 위치가 아님 |
| Single request | 같은 content 배열에 텍스트와 이미지 포함 | 관련 문맥을 별도 요청으로 분리할 필요 없음 |

#### 이미지 전달 방식과 모델 요건

| 전달 방식 | 적합한 상황 |
|---|---|
| 공개 URL | 인터넷에서 모델 서비스가 접근할 수 있는 이미지 |
| Base64 데이터 URI | 로컬 파일을 요청 본문에 직접 포함 |
| 파일 ID | Files API에서 `purpose="vision"`으로 이미지를 업로드한 뒤 반환된 `file_id`를 여러 요청에서 재사용 |

Foundry 플레이그라운드에서도 비전 지원 모델을 선택하면 텍스트와 로컬 이미지를 같은 사용자 메시지에 포함해 시험할 수 있습니다. **텍스트 전용 모델**은 이미지 내용을 처리할 수 없으므로 이미지 프롬프트에는 멀티모달 입력을 지원하는 모델 배포가 필요합니다.

#### 로컬 이미지를 Base64 data URI로 전달하기

로컬 JPEG 파일은 원격 Azure 서비스가 `C:\images\photo.jpg` 같은 컴퓨터 내부 경로를 직접 읽을 수 없습니다. 파일 바이트를 Base64 문자열로 변환하고 MIME 형식과 함께 **data URI**로 만들어 요청에 포함합니다.

```plain text
data:image/jpeg;base64,<Base64로 인코딩한 이미지 바이트>
└──── MIME 형식 ────┘ └──────── 실제 이미지 데이터 ────────┘
```

```python
import base64

with open("photo.jpg", "rb") as image_file:
    encoded_image = base64.b64encode(image_file.read()).decode("utf-8")

data_uri = f"data:image/jpeg;base64,{encoded_image}"
```

1. `open(..., "rb")`는 JPEG 파일을 바이너리 바이트로 읽습니다.
2. `base64.b64encode(...)`는 바이너리 데이터를 전송 가능한 텍스트 형태로 변환합니다.
3. `decode("utf-8")`는 인코딩 결과를 Python 문자열로 만듭니다.
4. `data:image/jpeg;base64,` 접두사는 뒤의 문자열이 Base64로 인코딩된 JPEG 이미지임을 알립니다.
| 표현 | 사용 가능 여부 | 이유 |
|---|---|---|
| `data:image/jpeg;base64,...` | 가능 | 이미지 바이트가 요청 본문에 직접 포함됨 |
| 공개 HTTPS 이미지 URL | 가능 | 원격 모델 서비스가 주소에 접근 가능 |
| `C:\images\photo.jpg` | 불가능 | 사용자 컴퓨터의 로컬 경로이므로 원격 서비스가 접근할 수 없음 |
| `file:///C:/images/photo.jpg` | 불가능 | 로컬 파일 URI도 원격 서비스에서 접근할 수 없음 |

> **시험 포인트**
>
> 로컬 이미지 바이트를 요청에 직접 포함하려면 `data:image/jpeg;base64,...` 형식을 사용합니다. 단순한 Windows 경로나 `file://` URI는 원격 Azure 서비스가 읽을 수 없습니다.
>

#### 입력 타입·전송 형식·호출 대상을 구분하기

| 구분 | 정답 표현 | 의미 |
|---|---|---|
| 텍스트 content item 타입 | `input_text` | 모델에 전달하는 사용자 지시나 질문 |
| 이미지 content item 타입 | `input_image` | 모델에 분석 대상으로 제공하는 이미지 항목 |
| 이미지 전송 형식 | 공개 URL, Base64 데이터 URI 또는 파일 ID | URL·Base64는 `image_url`, 업로드한 이미지는 `file_id`로 제공 |
| 애플리케이션 요청 대상 | 배포된 모델의 Endpoint | 인증된 API 요청을 실제로 수신하는 주소 |
| Foundry Playground | 테스트 UI | 프롬프트와 이미지를 시험하는 환경이며 운영 앱의 API 요청 대상 자체는 아님 |

```plain text
User message
  ├─ input_text: 이미지에 대한 질문
  └─ input_image: URL·Base64 이미지 또는 file_id
               ↓
배포된 비전 지원 모델 Endpoint
               ↓
텍스트 분석 결과
```

> **시험 포인트**
>
> 텍스트와 이미지를 함께 분석하려면 같은 User message의 content 배열에 넣고, 비전 입력을 지원하는 모델을 사용합니다. 이미지는 공개 URL, Base64 데이터 URI 또는 업로드한 파일 ID로 전달할 수 있습니다.
>

### 6. 이미지 분석 프롬프트

예를 들어 Safari에서 찍힌 동물 사진을 식별하는 앱을 만든다면, 코드 편집기에는 분석할 이미지 파일과 Python 파일이 있습니다.

![이미지 분석에 사용할 사진 파일](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-vision-azure/media/image-example-vs-code.png)
OpenAI SDK로 모델 엔드포인트에 연결하는 애플리케이션 코드를 작성합니다.

![이미지 분석 애플리케이션 코드](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-vision-azure/media/vision-analysis-python.png)
코드를 실행하면 이미지와 텍스트 입력을 바탕으로 모델이 생성한 결과를 확인할 수 있습니다.

![이미지 분석 실행 결과](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-vision-azure/media/image-analysis-result-vs-code.png)
좋은 프롬프트는 분석 대상, 원하는 결과 형식과 주의할 조건을 명확히 지정합니다.

```plain text
대상: 이 제품 사진
작업: 손상된 부분을 찾아 설명
형식: 위치와 손상 유형을 표로 정리
제한: 보이지 않는 내용은 추측하지 않기
```

### 7. 한계와 검증

멀티모달 모델은 작은 글자, 가려진 객체, 복잡한 차트와 미세한 위치를 잘못 해석할 수 있습니다. 중요한 업무에서는 원본 이미지와 결과를 비교하고, 필요한 경우 목적별 비전 모델이나 사람의 검토를 함께 사용합니다.

---

## ✅ 핵심 정리

1. 멀티모달 모델은 이미지와 자연어를 함께 처리합니다.
2. 장면 설명, 시각 질의응답과 정보 추출을 하나의 모델로 수행할 수 있습니다.
3. 목적별 모델은 일관된 구조화 결과에, 멀티모달 모델은 유연한 분석에 적합합니다.
4. 보이지 않는 내용을 추측하거나 세부 정보를 잘못 해석할 수 있으므로 결과 검증이 필요합니다.
5. 로컬 이미지는 `data:image/jpeg;base64,...` 같은 Base64 data URI로 변환해 `input_image` 요청에 포함할 수 있습니다. **[시험출제]**
6. 텍스트 입력 타입은 `input_text`, 이미지 입력 타입은 `input_image`이며 애플리케이션은 배포 모델 Endpoint에 요청합니다. **[시험출제]**
7. 텍스트와 이미지는 같은 User message의 content 배열에 함께 포함할 수 있습니다. **[시험출제]**
8. 이미지는 URL·Base64·파일 ID 등으로 전달할 수 있으며 이미지 분석에는 비전 지원 모델이 필요합니다. **[시험출제]**
---

## 🧠 핵심 용어

- **Multimodal model:** 여러 데이터 형식을 함께 처리하는 AI 모델
- **Visual question answering:** 이미지에 관한 자연어 질문에 답하는 작업
- **Image captioning:** 이미지의 내용을 자연어 문장으로 설명하는 작업
- **Grounding:** 모델의 설명을 이미지 속 실제 영역이나 근거와 연결하는 개념
- **Hallucination:** 이미지에 없는 내용을 모델이 사실처럼 생성하는 현상
- **Image URL input:** 인터넷 주소로 모델에 이미지를 전달하는 방식
- **Base64 encoding:** 이미지 바이트를 텍스트 문자열로 변환해 요청에 포함하는 방식 **[시험출제]**
- **Data URI:** `data:<MIME>;base64,<data>` 형식으로 파일 데이터와 형식을 한 문자열에 포함하는 표현 **[시험출제]**
- **Multimodal request:** 같은 User message에 텍스트와 이미지 콘텐츠를 함께 포함하는 요청 방식 **[시험출제]**
- **Vision-capable model:** 텍스트뿐 아니라 이미지 입력을 이해할 수 있는 멀티모달 모델 **[시험출제]**
