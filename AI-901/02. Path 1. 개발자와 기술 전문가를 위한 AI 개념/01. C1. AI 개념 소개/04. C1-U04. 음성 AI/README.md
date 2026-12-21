# C1-U04. 음성 AI

> **한눈에 보기**
>
> 음성 인식과 음성 합성을 연결하여, AI가 사람의 말을 듣고 이해한 뒤 음성으로 응답하는 전체 흐름을 학습합니다.
>

## 🎯 학습 목표

- 음성 인식과 음성 합성의 차이를 설명할 수 있습니다.
- Speech-to-text와 Text-to-speech의 입력과 출력을 구분할 수 있습니다.
- 음성 AI 애플리케이션의 전체 처리 흐름을 설명할 수 있습니다.
- 음성 AI의 품질에 영향을 주는 요소를 설명할 수 있습니다.
---

## 📘 핵심 이론

### 2-1. AI 애플리케이션의 음성 기능

음성 기능을 갖춘 AI 애플리케이션은 사용자가 말로 질문하고 음성으로 답변을 받을 수 있도록 합니다.

![Computing history speech interface](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-ai-fundamentals/media/computing-history-speech.png)
예를 들어 웹사이트에 마이크 버튼을 추가하면 사용자가 질문을 말하고, 시스템이 합성된 음성으로 응답할 수 있습니다.

### 2-2. 음성 인식

음성 인식(Speech recognition)은 사람의 말소리를 듣고 그 내용을 텍스트로 변환하는 기술입니다.

![Speech recognition](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-ai-fundamentals/media/speech-recognition.png)
일반적으로 **Speech-to-text** 방식으로 구현되며 다음과 같은 분야에 활용됩니다.

1. 통화와 회의의 자동 전사
2. 음성 명령
3. 음성 검색
4. 실시간 자막
### 2-3. 음성 합성

음성 합성(Speech synthesis)은 텍스트로 표현된 정보를 사람이 들을 수 있는 말소리로 생성하는 기술입니다.

![Speech synthesis](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-ai-fundamentals/media/speech-synthesis.png)
일반적으로 **Text-to-speech** 방식으로 구현되며 다음과 같은 분야에 활용됩니다.

1. 음성 안내
2. 접근성 기능
3. 내비게이션 안내
4. AI 애플리케이션의 음성 응답
### 2-4. 음성 AI의 처리 흐름

```plain text
사용자의 음성
  ↓ Speech-to-text
텍스트 입력
  ↓ 언어 이해와 응답 생성
텍스트 응답
  ↓ Text-to-speech
AI의 음성 응답
```

> 음성 인식은 소리를 텍스트로 변환하는 단계입니다. 변환된 텍스트의 의미와 문맥을 이해하려면 자연어 처리 또는 언어 모델이 추가로 필요합니다.
>

### 2-5. 음성 AI의 품질 요소

좋은 음성 AI는 다음 요소를 고려해야 합니다.

- 주변 소음과 불분명한 발음 처리
- 사용자의 말과 시스템 응답 사이의 지연 시간
- 시스템이 말하는 도중 사용자가 끼어드는 상황
- 자연스러운 발음, 속도와 억양
- 다양한 언어와 화자의 음성 인식
### 2-6. 활용 사례

- 음성 명령을 이해하고 작업을 수행하는 AI 비서
- 통화와 회의의 자동 전사
- 영상이나 텍스트의 음성 설명
- 서로 다른 언어 사이의 음성 번역
- 시각장애인을 위한 음성 안내
---

## ✅ 핵심 정리

1. 음성 인식은 오디오를 텍스트로 변환합니다.
2. 음성 합성은 텍스트를 오디오로 변환합니다.
3. 음성 AI는 음성 인식, 언어 이해와 음성 합성을 하나의 흐름으로 연결합니다.
4. 실제 사용자 경험에는 소음 처리, 응답 속도와 끼어들기 처리가 중요합니다.
---

## 🧠 핵심 용어

- **Speech recognition:** 사람의 말소리를 듣고 내용을 해석하는 기술
- **Speech-to-text:** 음성 오디오를 텍스트로 변환하는 기능
- **Speech synthesis:** 텍스트를 사람이 들을 수 있는 음성으로 생성하는 기술
- **Text-to-speech:** 텍스트 데이터를 음성 오디오로 변환하는 기능
- **Transcription:** 통화나 회의의 음성을 텍스트 기록으로 만드는 작업
- **Interruption:** 시스템이 말하는 도중 사용자의 새 발화를 감지하는 기능
