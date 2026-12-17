# 모듈 5. 컴퓨터 비전

> **모듈 5. 컴퓨터 비전 | 총 23문제**
>
> 먼저 문제를 풀고 ‘✅ 정답 및 해설 보기’를 열어 확인하세요. 두 원본의 문제·선택지·정답·해설 및 첨부 자료를 함께 수록했습니다. 유사 문항도 원본별 변형 문제로 포함했습니다.
>

## 문제 1

> 비디오 피드를 기반으로 **특정 영역에 있는 동물의 수를 계산**하는 작업은 [선택] 워크로드입니다.
>
> **선택지:**
>
> A. 예측
>
> B. Computer Vision
>
> C. 지식 마이닝
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. Computer Vision

**해설**

비디오 프레임에서 동물을 탐지하고 개수를 세는 작업은 이미지·비디오를 분석하는 Computer Vision 워크로드입니다.

![image](../../_assets/images/418a6598e25a80bbb27adb32065b1174_image.png)
**시험 포인트**

이미지나 영상 속 개체 탐지·계수는 Computer Vision입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 2

> **이미지에 포함된 인쇄 또는 필기 텍스트를 추출**해야 합니다. 무엇을 사용해야 합니까?
>
> A. 이미지 설명
>
> B. 텍스트 분석
>
> C. 개체 감지
>
> D. OCR
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** D. OCR

**해설**

OCR(광학 문자 인식)은 이미지나 스캔 문서에서 문자를 감지하고 기계가 처리할 수 있는 텍스트로 변환합니다.

**시험 포인트**

이미지 속 글자 읽기는 OCR입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 3

> 다음 중 **Azure Vision을 사용하기에 가장 적합한 작업**은 무엇입니까?
>
> A. 교육 비디오에 사용할 썸네일 만들기
>
> B. 손으로 쓴 편지에서 구조화된 필드 추출
>
> C. 설문 조사에서 핵심 구 추출
>
> D. 라이브 스트림 음성 번역
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 교육 비디오에 사용할 썸네일 만들기

**해설**

Azure Vision은 이미지의 관심 영역을 분석해 스마트 자르기 또는 썸네일 생성 같은 시각 처리 작업을 수행할 수 있습니다.

**시험 포인트**

보기 중 이미지 자체를 처리하는 작업을 고르세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 4

> 이미지를 포함하는 프롬프트에 대한 각 문장을 평가하십시오.
>
> 1. 이미지 프롬프트를 처리하려면 비전 입력을 지원하는 **다중 모달 모델**이 필요합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. 플레이그라운드에서는 **로컬 이미지를 업로드하거나 접근 가능한 이미지 URL을 사용**할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. 지원되는 **다중 모달 모델은 하나의 프롬프트에서 여러 이미지를 해석할 수 있습니다**.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 예 / A. 예 / A. 예

**해설**

이미지 입력은 비전 기능을 지원하는 다중 모달 모델이 처리합니다. 지원되는 인터페이스는 업로드, URL 또는 여러 이미지 입력을 결합할 수 있습니다.

GPT-4o, Claude 등 최신 멀티모달 모델은 한 번의 프롬프트에 여러 장의 이미지를 첨부해 비교·분석하도록 요청할 수 있습니다 (단, 모델별로 이미지 개수·크기 제한은 있습니다).

**시험 포인트**

모델의 입력 모달리티와 API가 허용하는 이미지 입력 방식을 확인하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 5

> **하나의 요청에서 이미지와 텍스트를 함께 보내 비전 지원 GPT 모델**의 응답을 받아야 합니다. 어떤 API를 사용해야 합니까?
>
> A. Speech-to-text REST API
>
> B. Azure OpenAI 이미지 생성 API
>
> C. Azure OpenAI Responses API
>
> D. Image Analysis REST API
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. Azure OpenAI Responses API

**해설**

Responses API는 지원되는 다중 모달 모델에 텍스트와 이미지 입력을 함께 제공하고 생성된 응답을 받을 수 있습니다.

**시험 포인트**

이미지 분석 결과가 아니라 GPT의 다중 모달 생성 응답을 요구하면 Responses API를 선택하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 6

> 다중 모달 프롬프트와 Responses API에 대한 각 문장을 평가하십시오.
>
> 1. 플레이그라운드에서 **로컬 이미지와 텍스트를 같은 메시지에 포함할 수 있습니다.**
> **선택지:** A. 예 / B. 아니요
>
> 1. Responses API의 이미지 입력은 **Base64 데이터만 지원**합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. 이미지 프롬프트는 애플리케이션 계층에서 처리되므로 **텍스트 전용 모델을 배포해도 됩니다**.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 예 / B. 아니요 / B. 아니요

**해설**

지원되는 플레이그라운드에서는 이미지와 텍스트를 함께 보낼 수 있습니다. Responses API는 Base64 데이터 URL 외에도 지원되는 URL·파일 입력 방식을 사용할 수 있으며, 모델 자체가 비전 입력을 지원해야 합니다.

**시험 포인트**

입력 형식과 모델 기능은 별개의 조건입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 7

> **로컬 JPEG 이미지**를 Responses API 요청의 데이터 URL로 포함하려면 어떤 형식을 사용해야 합니까?
>
> A. data:image/jpeg;base64,<base64_encoded_data>
>
> B. C:\images\photo.jpg
>
> C. [https://app.notion.com](https://app.notion.com)
>
> D. [https://storage.example.com/photo.jpg](https://storage.example.com/photo.jpg)
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. data:image/jpeg;base64,<base64_encoded_data>

**해설**

로컬 바이너리를 직접 포함할 때는 MIME 형식과 base64 인코딩을 지정한 data URL을 사용합니다.

**시험 포인트**

데이터 URL 형식은 data:MIME;base64,데이터 순서입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 8

> 다음과 같은 **REST API 요청**이 있습니다.
>
> ```json
> body = {
>   "prompt": "A polar bear on the beach holding an icecream",
>   "size": "1024x1024",
>   "n": 1,
>   "style": "vivid"
> }
> ```
>
> 요청을 처리하는 데 사용해야 하는 **Azure OpenAI 모델**은 무엇입니까?
>
> A. DALL-E
>
> B. Codex
>
> C. GPT-4.1
>
> D. Whisper
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. DALL-E

**해설**

DALL-E 계열은 텍스트 설명으로 이미지를 생성하는 모델입니다. 요청 본문의 `prompt`(그릴 장면 설명), `size`(이미지 해상도 1024x1024), `n`(생성할 이미지 수), `style`(vivid/natural 화풍)은 모두 DALL-E 이미지 생성 API의 매개 변수입니다. Whisper는 음성, Codex는 코드, GPT-4.1은 주로 텍스트·다중 모달 추론에 사용됩니다.

**시험 포인트**

요청 본문에 `size`, `n`, `style` 같은 이미지 매개 변수가 보이면 텍스트→이미지 생성 모델인 DALL-E를 선택하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 9

> Microsoft Foundry에 배포된 다중 모달 모델이 있습니다. 모델을 구성하여 이미지를 분석하고 이미지의 서면 요약과 오디오 요약을 모두 제공해야 합니다. 해당 모델에 보내야 하는 **최소 사용자 프롬프트 수는 몇 개**입니까?
>
> A. 1
>
> B. 2
>
> C. 3
>
> D. 4
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 1

**해설**

하나의 사용자 프롬프트에서 이미지 분석과 함께 서면 요약 및 오디오 요약을 모두 요청할 수 있습니다. 각 출력 형식마다 별도의 프롬프트를 보낼 필요는 없습니다.

**시험 포인트**

하나의 프롬프트에 여러 출력 요구 사항을 명확히 포함할 수 있습니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 10

> Foundry Tools의 **이미지 분석** 기능에 대한 각 문장을 평가하십시오.
>
> 1. **OCR을 수행하여 이미지 속 텍스트를 읽을 수 있습니다.**
> **선택지:** A. 예 / B. 아니요
>
> 1. **이미지에 대한 캡션과 설명 태그를 생성**할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. 주요 목적은 텍스트 **프롬프트에서 새로운 이미지를 생성**하는 것입니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 예 / A. 예 / B. 아니요

**해설**

이미지 분석은 OCR, 캡션, 태그와 같은 기존 이미지 이해 기능을 제공합니다. 새 이미지를 만드는 작업은 이미지 생성 모델의 역할입니다.

**시험 포인트**

이미지 분석과 이미지 생성을 구분하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 11

> Microsoft Foundry에서 **비전 기반 GPT 모델을 배포한 후 애플리케이션의 요청을** [선택](%EC%9C%BC)로 보내도록 구성할 수 있습니다.
>
> **선택지:**
>
> A. 해당 모델의 엔드포인트
>
> B. 해당 모델의 평가 파이프라인
>
> C. Foundry 플레이그라운드
>
> D. 해당 모델의 학습 데이터 집합
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 해당 모델의 엔드포인트

**해설**

애플리케이션의 추론 요청은 배포된 모델이 제공하는 엔드포인트로 전송합니다. 플레이그라운드는 대화형 테스트 도구입니다.

**시험 포인트**

애플리케이션 호출 대상과 포털 테스트 화면을 구분하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview)

**원본 출처:** (페이지)

</details>

---

## 문제 12

> OpenAI Responses API와 비전 기반 모델을 사용할 때 요청에 **로컬 이미지를 포함**하기 위한 적절한 형태는 [선택]입니다.
>
> **선택지:**
>
> A. Base64 인코딩 이미지 데이터
>
> B. CSV 파일 첨부
>
> C. MP4 비디오 스트림
>
> D. SAS 토큰만 단독 제공
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. Base64 인코딩 이미지 데이터

**해설**

로컬 이미지는 MIME 형식과 Base64 데이터를 포함한 데이터 URI로 요청에 넣을 수 있습니다. Responses API는 상황에 따라 공개 URL이나 Files API의 파일 ID도 지원하지만, 보기 중 로컬 이미지 데이터에 맞는 답은 Base64입니다.

**시험 포인트**

Base64를 사용할 때는 data:image/...;base64,... 형식의 데이터 URI를 구성합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 13

> 비전 기반 모델에 **텍스트와 이미지 URL을 함께 보내면서 요청 횟수를 최소화**해야 합니다. 어떤 메시지 구조를 사용해야 합니까?
>
> A. 텍스트만 포함한 시스템 메시지와 별도 이미지 요청
>
> B. 텍스트만 포함한 사용자 메시지와 별도 이미지 요청
>
> C. 콘텐츠 배열에 텍스트 항목과 이미지 항목을 모두 포함한 사용자 메시지
>
> D. 콘텐츠 배열에 텍스트와 이미지를 포함한 시스템 메시지
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. 콘텐츠 배열에 텍스트 항목과 이미지 항목을 모두 포함한 사용자 메시지

**해설**

다중 모달 사용자 메시지의 content 배열에 input_text와 input_image 항목을 함께 넣으면 한 번의 요청으로 텍스트와 이미지를 전달할 수 있습니다.

**시험 포인트**

사용자 입력의 여러 모달리티는 하나의 사용자 메시지 content 배열에 구성합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 14

> **비전 기능을 지원하는 모델과 함께 OpenAI Responses API를 사용할 때, 요청에** **로컬 이미지를 포함****하려면 다음 중 어떤 형태로 제공해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. base64로 인코딩된 이미지 데이터
>
> B. CSV 파일 첨부
>
> C. MP4 동영상 스트림
>
> D. 공유 액세스 서명(SAS) 토큰
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A. base64로 인코딩된 이미지 데이터**

OpenAI Responses API에 내 컴퓨터에 있는 이미지를 보내고 싶다면, 그 이미지 파일 자체(그림 데이터)를 인터넷으로 전송해야 해요. 문제는 API 요청은 보통 텍스트(JSON) 형태로만 주고받는다는 점이에요. 그래서 이미지의 실제 픽셀 데이터를 텍스트로 바꾸는 방법이 필요한데, 이때 쓰는 방식이 base64 인코딩입니다 — 사진을 아주 긴 문자열로 풀어서 표현하는 방법이라고 생각하면 쉬워요. 이렇게 바꾼 문자열을 data:image/jpeg;base64,... 형태로 요청 안에 그대로 넣으면, 로컬 이미지도 API로 전달할 수 있습니다.

**오답 노트:** CSV 파일은 표 형태의 데이터이지 이미지가 아니고, MP4는 동영상이라 이미지 분석과는 다른 처리 방식이 필요해요. SAS 토큰은 Azure Storage에 있는 파일에 접근할 권한을 주는 열쇠 같은 것이지, 이미지 데이터 자체가 아니에요 — 그래서 로컬 이미지를 직접 담아 보내는 목적에는 맞지 않습니다.

**시험 포인트:** SAS 토큰은 이미지 콘텐츠 자체가 아닙니다.

**Microsoft 공식 학습 자료**

[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 15

> **사용자가 제공한** **설명으로부터 새로운 제품 이미지를 만드는 AI** **워크로드는 무엇입니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. 이미지 분석
>
> B. 이미지 생성
>
> C. 객체 감지
>
> D. OCR
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: B. 이미지 생성**

사용자가 ‘이런 느낌의 제품을 만들어줘’라고 설명하면, 그 설명을 바탕으로 세상에 없던 새로운 이미지를 그려내는 작업, 이게 바로 이미지 생성이에요. 사진첩에서 기존 사진을 찾아보거나 분석하는 게 아니라, 완전히 새로운 그림을 ‘창조’해낸다는 점이 핵심입니다.

**오답 노트:** 이미지 분석과 객체 감지는 둘 다 이미 존재하는 이미지를 보고 ‘이게 뭔지’, ‘어디에 뭐가 있는지’를 알아내는 작업이라, 새로 만드는 게 아니라 이해하는 쪽에 가까워요. OCR도 마찬가지로 이미지 속 글자를 읽어내는 것이지 새 이미지를 만드는 게 아닙니다.

**시험 포인트:** 이미지 분석, 객체 감지, OCR은 기존 이미지의 내용을 인식하거나 분석합니다.

**Microsoft 공식 학습 자료**

[Computer Vision overview](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 16

> **스캔한 문서와 이미지에서** **텍스트를 감지하고 읽는 정보 추출 솔루션****은 어떤 기술에 의존합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. 컴퓨터 비전
>
> B. 이미지 생성
>
> C. 감정 분석
>
> D. 음성 합성
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A. 컴퓨터 비전**

스캔한 문서나 사진 속 글자를 ‘읽어내는’ 기술을 OCR(광학 문자 인식)이라고 하는데, 이 OCR은 사실 이미지 속 픽셀 패턴을 분석해서 문자 모양을 알아보는 기술이에요. 그래서 그 근본 기술 분야가 바로 컴퓨터 비전(이미지를 이해하는 AI 분야)입니다. 이미지를 읽는다는 것 자체가 ‘시각 정보를 처리하는’ 일이기 때문이에요.

**오답 노트:** 이미지 생성은 새 그림을 만드는 것이고, 감정 분석은 텍스트의 긍정·부정을 판단하는 것이고, 음성 합성은 텍스트를 소리로 바꾸는 것이라 모두 ‘이미지 속 글자 읽기’와는 다른 목적을 가진 기술입니다.

**시험 포인트:** OCR을 자연어 처리 기능으로만 이해하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Computer Vision overview](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 17

> **비전 기능을 지원하는 모델에** **텍스트와 이미지 URL을 하나의 요청으로 보내려면** **어떤 구조를 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. system 메시지의 content에 텍스트와 이미지를 모두 포함한다.
>
> B. 텍스트는 system 메시지에 넣고 이미지는 별도 요청으로 보낸다.
>
> C. 텍스트는 user 메시지에 넣고 이미지는 별도 요청으로 보낸다.
>
> D. user 메시지의 content 배열에 텍스트와 이미지를 모두 포함한다.
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: D. user 메시지의 content 배열에 텍스트와 이미지를 모두 포함한다.**

텍스트 질문과 분석할 이미지를 한 번에 같이 보내고 싶다면, 이 둘을 같은 user 메시지 안의 content 배열에 나란히 넣으면 돼요. 텍스트는 input_text , 이미지는 input_image 라는 이름표를 붙여서 함께 담아 보내면, 모델이 한 번의 요청으로 텍스트와 이미지를 동시에 이해할 수 있습니다.

**오답 노트:** system 메시지는 모델의 역할이나 행동 규칙을 정하는 자리이지, 분석할 이미지 자체를 넣는 곳이 아니에요. 이미지를 별도 요청으로 나눠 보내면 두 요청이 서로의 문맥을 모르게 되니, 굳이 그렇게 나눌 필요 없이 한 요청에 함께 담는 게 정답입니다.

**시험 포인트:** 이미지를 system 메시지에 넣거나 별도 요청으로 분리하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 18

> **멀티모달 입력에 대한 다음 각 문장에 대해, 문장이 참이면 예를, 그렇지 않으면 아니오를 선택하세요.**
>
> ✓ 각 문장에 대해 A(예) 또는 B(아니오)를 선택하세요.
>
> **1.** Foundry 플레이그라운드에서는 로컬 이미지와 텍스트를 같은 메시지로 보낼 수 있다.
>
> **2.** Responses API에서 이미지는 base64 데이터로만 제공할 수 있다.
>
> **3.** 이미지 프롬프트를 사용하려면 텍스트 전용 모델을 배포해야 한다.
>
> A. 예
>
> B. 아니오
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 A. 예 / 2번 B. 아니오 / 3번 B. 아니오**

Foundry 플레이그라운드에서는 실제로 로컬 이미지와 텍스트 질문을 같은 메시지로 함께 보낼 수 있어요. 그래서 첫 번째 문장은 예입니다. 다만 이미지를 보내는 방법이 base64 하나만 있는 건 아니에요 — 인터넷에 공개된 이미지라면 URL로도 보낼 수 있으니 ‘오직 base64만 가능하다’는 두 번째 문장은 아니오예요. 그리고 이미지를 분석하려면 반드시 이미지 입력을 이해할 수 있는 모델(비전 지원 모델)을 써야지, 텍스트만 처리하는 모델로는 이미지를 볼 수 없기 때문에 세 번째 문장도 아니오입니다.

**시험 포인트:** 전송 형식과 모델 기능을 혼동하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 19

> **Responses API 요청에서 두 가지 콘텐츠 항목 유형을 완성하세요.**
>
> ✓ 각 항목에 대해 아래 보기에서 정답을 하나씩 선택하세요. 같은 보기를 여러 번 선택할 수 있습니다.
>
> **1.** {"type": " 여기에 답 선택 ", "text": "What is in this image?"}
>
> **2.** {"type": " 여기에 답 선택 ", "image_url": image_url}
>
> A. input_image
>
> B. input_text
>
> C. input_url
>
> D. output_image
>
> E. output_text
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 B. input_text / 2번 A. input_image**

Responses API에서 사용자 메시지 안에 여러 콘텐츠를 넣을 때는 각 항목에 ‘이건 텍스트예요’ 또는 ‘이건 이미지예요’라는 이름표(type)를 붙여줘요. 텍스트에는 input_text , 이미지에는 input_image 라는 이름표를 사용합니다.

**오답 노트:** input_url 은 이 문맥에서 쓰이는 정식 콘텐츠 타입 이름이 아니고, output_text · output_image 는 모델이 만들어내는 ‘출력’ 쪽에 쓰이는 개념이라 사용자가 보내는 ‘입력’ 항목 이름으로는 맞지 않습니다.

**시험 포인트:** output_text와 output_image는 입력 항목의 type이 아닙니다.

**Microsoft 공식 학습 자료**

[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 20

> **비전 기능을 지원하는 모델이 이미지를 분석할 수 있도록 제공****할 수 있는 두 가지 형식은 무엇입니까?**
>
> ✓ 정답을 두 개 선택하세요.
>
> A. base64로 인코딩된 이미지 데이터 문자열
>
> B. 이미지를 설명하는 JSON 문서
>
> C. UTF-8 텍스트 설명
>
> D. 공개적으로 액세스 가능한 이미지 URL
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A, D**

비전 모델에게 ‘진짜 이미지’를 보여주려면 두 가지 방법이 있어요. 하나는 이미지가 인터넷 어딘가에 공개되어 있다면 그 URL 주소를 알려주는 것(공개 URL)이고, 다른 하나는 로컬에 있는 이미지 파일을 base64로 인코딩해서 데이터 자체를 요청 안에 실어 보내는 것이에요. 이 두 가지 모두 ‘실제 이미지 픽셀 데이터’에 접근할 수 있는 방법이라 정답입니다.

**오답 노트:** 이미지를 설명하는 JSON 문서나 UTF-8 텍스트 설명은 사람이 이미지를 보고 글로 옮겨 적은 것에 불과해요. 모델 입장에서는 실제 그림을 보는 게 아니라 ‘그림에 대한 설명글’을 읽는 셈이라, 이미지 자체를 제공하는 방법으로는 인정되지 않습니다.

**시험 포인트:** 이미지 설명과 이미지 데이터 자체를 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 21

> **다음 문장을 완성하세요: 비전 기능을 지원하는 GPT 모델을 배포한 후,** **애플리케이션이 요청을 보내도록 구성할 수 있는 대상****은 다음과 같습니다:**
>
> ✓ 정답을 선택하세요.
>
> A. 모델의 엔드포인트
>
> B. 모델의 평가 파이프라인
>
> C. Foundry playground
>
> D. 모델의 학습 데이터셋
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 모델의 엔드포인트**

비전 기능이 있는 GPT 모델을 배포한 다음, 실제 서비스 앱이 그 모델에게 요청을 보내야 할 곳은 바로 그 모델의 엔드포인트(주소)예요. 우편물을 보낼 때 정확한 배송지 주소가 필요한 것처럼, 앱도 모델이 살고 있는 정확한 API 주소로 요청을 보내야 합니다.

**오답 노트:** 평가 파이프라인은 모델의 품질을 테스트하고 점수 매기는 곳이지 실제 서비스 요청을 받는 곳이 아니에요. Foundry playground는 개발자가 브라우저에서 미리 테스트해보는 화면이라 운영 중인 앱이 사용하는 곳은 아니고요. 학습 데이터셋은 모델을 만들 때 쓰인 자료일 뿐, 배포 후 요청을 받는 통로와는 무관합니다.

**시험 포인트:** 테스트 도구와 실제 API 호출 대상을 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 22

> **Responses API를 사용하여** **비전 기능을 지원하는 모델에 이미지를 제공할 때 포함해야 하는 콘텐츠 항목 유형****은 무엇입니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. image_generation
>
> B. output_image
>
> C. input_image
>
> D. image_base64
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: C. input_image**

Responses API로 비전 모델에 이미지를 보낼 때, 그 이미지 항목에 붙이는 이름표가 input_image 예요. ‘이건 모델이 분석해야 할 이미지 입력입니다’라고 알려주는 표시라고 생각하면 됩니다.

**오답 노트:** image_generation 은 이미지를 새로 만드는 별개의 기능 이름이고, output_image 는 모델이 만들어내는 출력 쪽 개념이라 사용자가 보내는 입력과는 방향이 반대예요. image_base64 는 이 API에서 실제로 쓰이는 정식 타입 이름이 아니라, base64는 어디까지나 image_url 값 안에 데이터를 표현하는 인코딩 방식일 뿐입니다.

**시험 포인트:** 전송 인코딩과 content item type을 혼동하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 23

> **요청에** **로컬 JPEG 이미지****를 바이너리 데이터로 포함할 때 image_url.url을 무엇으로 설정해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. data:image/jpeg;base64,&lt;binary_image_data&gt;
>
> B. [https://app.notion.com](https://app.notion.com)
>
> C. C:\images\photo.jpg
>
> D. 공개 Blob URL
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A. data:image/jpeg;base64,&lt;binary_image_data&gt;**

내 컴퓨터에 있는 JPEG 파일을 그대로 요청 안에 담아 보내려면, 그 파일의 실제 바이트 데이터를 base64로 인코딩한 다음 data:image/jpeg;base64, 라는 접두사를 붙여서 하나의 문자열(data URI)로 만들어야 해요. 이렇게 하면 이미지 데이터 자체가 요청 속에 통째로 들어가게 됩니다.

**오답 노트:** [https://app.notion.com](https://app.notion.com) 나 C:\images\photo.jpg 처럼 내 컴퓨터 안의 경로를 그대로 적으면, Azure 서비스는 그 경로에 있는 파일에 절대 접근할 수 없어요 — 그건 내 컴퓨터에서만 의미 있는 주소니까요. 공개 Blob URL은 인터넷에 공개된 이미지에는 쓸 수 있지만, 로컬 파일을 ‘바이너리 데이터로 직접 포함’하라는 이 문제의 조건과는 맞지 않습니다.

**시험 포인트:** 공개 URL 방식과 인라인 base64 방식을 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>
