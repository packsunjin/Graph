# A4-U03. 음성 합성

> **한눈에 보기**
>
> 텍스트를 발음과 억양이 포함된 자연스러운 음성으로 변환하는 음성 합성의 원리와 주요 설정을 살펴봅니다.
>

## 🎯 학습 목표

- 음성 합성의 처리 과정을 설명할 수 있습니다.
- 신경망 음성과 사용자 지정 음성의 차이를 설명할 수 있습니다.
- 속도, 높낮이와 음량이 음성 결과에 미치는 영향을 이해할 수 있습니다.
- 합성 음성을 책임 있게 사용하기 위한 기준을 설명할 수 있습니다.
- 합성 결과를 스피커·파일·스트림으로 보내는 출력 설정을 구분할 수 있습니다.
---

## 📘 핵심 이론

### 1. 음성 합성이란?

음성 합성은 텍스트를 분석해 사람이 들을 수 있는 음성으로 생성하는 기술입니다.

```plain text
텍스트 → 단어·문장 분석 → 발음·음소 결정 → 운율 생성 → 음성 파형
```

Microsoft Foundry의 **Azure Speech - Text to Speech** 플레이그라운드에서는 음성을 선택하고 속도·높낮이를 조절해 텍스트를 즉시 음성으로 들어볼 수 있습니다.

![Foundry 플레이그라운드의 음성 합성(Text to Speech) 화면](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-speech-azure/media/text-to-speech-playground.png)
#### 음성 인식과 음성 합성의 방향 구분

| 기능 | 입력 | 출력 | 대표 사례 |
|---|---|---|---|
| Speech recognition / Speech to text | 사람의 음성·오디오 | 텍스트 | 회의 전사, 음성 명령, 실시간 자막 |
| Speech synthesis / Text to speech | 작성된 텍스트 | 자연스러운 음성 오디오 | 전화 안내, 내비게이션, 화면 읽기, 가상 비서 |
| Speech translation | 한 언어의 음성 | 다른 언어의 텍스트 또는 음성 | 다국어 회의와 실시간 통역 |
| Speaker recognition | 화자의 음성 특징 | 화자 식별·검증 결과 | 누가 말했는지 구분 |

```plain text
작성된 고객 알림 텍스트
          ↓
Speech synthesis / Text to speech
          ↓
전화 시스템에서 재생할 음성
```

> **시험 포인트**
>
> 문제의 변환 방향을 먼저 화살표로 그립니다. 텍스트 → 음성은 Speech synthesis이고, 음성 → 텍스트는 Speech recognition입니다.
>

### 2. 음성 합성 처리 파이프라인

음성 합성은 텍스트를 바로 소리로 바꾸는 것이 아니라 여러 언어 처리 단계를 거칩니다.

```plain text
텍스트 정규화·토큰화
        ↓
발음과 음성 기호 변환
        ↓
문장·구·강세 등 운율 단위 분석
        ↓
음소와 억양 생성
        ↓
신경망 보코더가 오디오 파형 생성
```

숫자, 약어와 기호를 읽을 수 있는 표현으로 바꾸고 문맥에 맞는 발음과 강세를 정한 뒤 최종 오디오를 생성합니다.

### 3. 음성 합성에 필요한 정보

- 읽을 텍스트
- 사용할 언어와 지역
- 음성의 종류
- 말하는 속도
- 음높이와 음량
- 문장 사이의 멈춤과 강조
### 4. 신경망·다국어 음성

신경망 기반 음성은 대규모 음성 데이터를 학습해 억양과 문장 흐름을 자연스럽게 생성합니다. 안내 방송, 오디오북, 가상 비서와 접근성 서비스에 사용됩니다.

### 5. 기본 음성과 사용자 지정 음성

| 구분 | 특징 |
|---|---|
| 기본 제공 음성 | 여러 언어와 지역별로 준비된 음성을 즉시 사용 |
| 사용자 지정 음성 | 승인된 음성 데이터를 이용해 특정 브랜드나 화자의 특성을 반영 |

사용자 지정 음성은 실제 사람의 음성과 유사한 결과를 만들 수 있으므로 당사자의 동의, 사용 목적과 공개 범위를 명확히 관리해야 합니다.

### 6. 출력 제어와 결과 사용

합성 설정을 이용해 속도, 음높이, 음량, 강조와 멈춤을 조절할 수 있습니다. 결과 오디오는 즉시 재생하거나 파일과 스트림으로 저장해 앱, 방송, 접근성 기능과 에이전트 응답에 사용할 수 있습니다.

#### AudioOutputConfig로 출력 위치 지정하기

Speech SDK에서 합성된 음성을 어디로 보낼지는 `AudioOutputConfig`가 정합니다.

| 설정 예 | 역할 | 쉬운 비유 |
|---|---|---|
| `AudioOutputConfig(filename="output.wav")` | 합성 음성을 지정한 WAV 파일에 저장 | 읽어 준 내용을 녹음 파일로 보관 |
| `AudioOutputConfig(use_default_speaker=True)` | 기본 스피커로 즉시 재생 | 컴퓨터 스피커로 바로 읽기 |
| 오디오 출력 스트림 | 앱이 합성 바이트를 직접 처리 | 소리를 다른 시스템으로 전달하는 파이프 |

```python
audio_output = speechsdk.audio.AudioOutputConfig(
    filename="output.wav"
)

synthesizer = speechsdk.SpeechSynthesizer(
    speech_config=speech_config,
    audio_config=audio_output
)

result = synthesizer.speak_text_async(
    "Azure AI 학습을 시작합니다."
).get()
```

1. `AudioOutputConfig(filename=...)`은 합성 결과를 저장할 파일을 지정합니다.
2. `SpeechSynthesizer(...)`는 서비스 연결 설정과 출력 설정을 결합합니다.
3. `speak_text_async(...)`는 텍스트를 음성으로 변환하고, 결과 음성을 지정한 파일에 기록합니다.
예를 들어 문자 메시지를 음성으로 읽어주는 앱을 만든다면, 코드 편집기에는 텍스트 파일 1개와 Python 파일 1개가 있습니다.

![VS Code에서 열린 텍스트 파일](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-speech-azure/media/text-file-in-vs-code.png)
엔드포인트와 키를 연결한 뒤 `SpeechSynthesizer` 객체를 만들고, 텍스트 파일을 읽어 음성을 생성합니다.

![VS Code의 음성 합성 Python 코드](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-speech-azure/media/text-to-speech-python.png)
앱을 실행하면 텍스트를 음성으로 변환한 결과를 얻습니다.

![음성 합성 Python 스크립트 실행 결과](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-speech-azure/media/text-to-speech-result.png)
> **시험 포인트**
>
> `AudioConfig`는 음성 인식에 사용할 마이크·입력 파일을 정하고, `AudioOutputConfig`는 음성 합성 결과를 보낼 스피커·출력 파일을 정합니다.
>

### 7. 음성 품질과 사용자 경험

좋은 합성 음성은 정확한 발음뿐 아니라 자연스러운 속도, 강세, 감정과 문장 간 멈춤을 포함해야 합니다. 지나치게 빠르거나 기계적인 음성은 정보 전달력과 신뢰를 낮출 수 있습니다.

### 8. 책임 있는 사용

- 실제 인물의 음성을 무단 복제하지 않습니다.
- 합성 음성임을 사용자가 알 수 있도록 안내합니다.
- 금융 승인, 본인 확인과 같은 고위험 용도에는 추가 인증을 적용합니다.
- 유해하거나 기만적인 콘텐츠 생성 방지 정책을 적용합니다.
---

## ✅ 핵심 정리

1. 음성 합성은 텍스트의 발음과 운율을 분석해 음성 파형을 생성합니다. **[시험출제]**
2. 언어, 음성, 속도, 높낮이와 음량을 조정할 수 있습니다.
3. 신경망 음성은 더 자연스러운 억양과 발음을 제공합니다.
4. 사용자 지정 음성에는 명시적인 동의와 오용 방지 절차가 필요합니다.
5. 합성 음성을 파일로 저장하려면 파일명을 지정한 `AudioOutputConfig`를 사용합니다. **[시험출제]**
---

## 🧠 핵심 용어

- **Speech synthesis:** 텍스트를 사람이 들을 수 있는 자연스러운 음성으로 변환하는 기능 **[시험출제]**
- **Text to speech:** Speech synthesis와 같은 방향을 나타내는 표현 **[시험출제]**
- **Neural voice:** 신경망을 사용해 자연스러운 음성을 생성하는 합성 음성
- **Phoneme:** 언어에서 의미를 구분하는 최소 소리 단위
- **Prosody:** 말의 억양, 강세, 속도와 리듬
- **Custom voice:** 특정 화자나 브랜드의 특성을 반영해 만든 음성
- **Synthetic speech:** 컴퓨터가 생성한 음성
- **Text normalization:** 숫자와 약어를 읽을 수 있는 표현으로 변환하는 과정
- **Phonetic transcription:** 텍스트를 발음 단위와 음성 기호로 변환하는 과정
- **Vocoder:** 음향 특징을 실제 오디오 파형으로 생성하는 모델
- **AudioOutputConfig:** 합성된 음성을 스피커·파일·스트림 중 어디로 보낼지 지정하는 Speech SDK 출력 설정 **[시험출제]**
