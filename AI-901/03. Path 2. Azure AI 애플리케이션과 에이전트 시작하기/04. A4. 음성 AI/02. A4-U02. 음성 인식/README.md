# A4-U02. 음성 인식

> **한눈에 보기**
>
> 음성 인식이 소리의 특징을 분석해 단어와 문장으로 변환하는 과정과 실시간·일괄 전사의 차이를 학습합니다.
>

## 🎯 학습 목표

- 음성 인식의 처리 흐름을 설명할 수 있습니다.
- 음향 모델과 언어 모델의 역할을 구분할 수 있습니다.
- 실시간 전사와 일괄 전사의 차이를 설명할 수 있습니다.
- 음성 인식 정확도에 영향을 미치는 요인을 설명할 수 있습니다.
- 단일 음성 인식과 연속·키워드 인식의 사용 목적을 구분할 수 있습니다.
---

## 📘 핵심 이론

### 1. 음성 인식의 기본 과정

음성 인식은 마이크나 오디오 파일에서 입력된 소리를 분석해 텍스트로 변환합니다.

```plain text
오디오 신호 → 소리 특징 분석 → 음소 추정 → 단어·문장 결정 → 텍스트
```

Microsoft Foundry의 새 포털에서도 이 흐름을 동일하게 체험할 수 있습니다. **Build → Models → AI services** 탭에서 **Azure Speech - Speech to Text**를 선택하면, 오디오 파일을 업로드하거나 직접 녹음해 실시간으로 전사 결과를 확인할 수 있습니다.

![Foundry 플레이그라운드의 음성 인식(Speech to Text) 화면](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-speech-azure/media/speech-to-text-playground.png)
### 2. 음향 모델과 언어 모델

- **음향 모델(Acoustic model):** 음성 신호를 음소와 같은 소리 단위로 해석합니다.
- **언어 모델(Language model):** 앞뒤 문맥을 고려해 가능한 단어와 문장을 결정합니다.
같은 소리처럼 들리는 단어도 문맥에 따라 다른 결과가 될 수 있으므로 두 모델의 결합이 중요합니다.

### 3. 입력 방식

- **마이크 입력:** 사용자가 말하는 내용을 실시간으로 인식
- **오디오 파일:** 저장된 회의, 통화와 인터뷰를 분석
- **오디오 스트림:** 전화나 방송처럼 계속 전달되는 음성을 처리
### 4. 실시간 전사와 일괄 전사

| 구분 | 특징 | 대표 사례 |
|---|---|---|
| 실시간 전사 | 말하는 동안 텍스트를 연속 반환 | 자막, 음성 비서, 상담 지원 |
| 일괄 전사 | 저장된 여러 오디오 파일을 비동기로 처리 | 회의 기록, 콜센터 녹취 분석 |

#### 대량 저장 오디오는 Batch transcription

일괄 전사는 Azure Storage 등에 이미 저장된 많은 오디오 파일을 작업 단위로 제출하고, 서비스가 비동기적으로 처리한 뒤 전사 결과를 가져오는 방식입니다.

```plain text
Azure Storage의 수천 개 녹음 파일
          ↓
Batch transcription 작업 제출
          ↓
여러 파일을 비동기·병렬 처리
          ↓
작업 상태 확인
          ↓
텍스트 전사 결과 수집
```

| 요구사항 | 적합한 기능 | 이유 |
|---|---|---|
| 이미 저장된 수천 개의 통화 녹음 | Batch transcription | 대량 파일을 비동기적으로 처리 |
| 현재 진행 중인 상담의 실시간 자막 | Real-time transcription | 오디오가 들어오는 동안 결과를 즉시 반환 |
| 작성된 문장을 음성으로 재생 | Text to speech | 텍스트를 오디오로 변환 |
| 영어 음성을 한국어로 변환 | Speech translation | 언어 간 변환이 요구사항 |

여러 언어로 녹음되어 있다는 조건만으로 Speech translation을 선택하지 않습니다. 요구사항이 **각 녹음의 텍스트 전사본 생성**이라면 언어를 식별하거나 지정해 Speech-to-Text를 수행하는 것이며, 번역은 별도 요구사항입니다.

> **시험 포인트**
>
> “Azure Storage”, “저장된 파일”, “수천 개”, “일괄 처리”, “비동기”가 함께 나오면 Batch transcription을 먼저 확인합니다. “여러 언어”보다 최종 목표가 전사인지 번역인지가 더 중요합니다.
>

### 5. 클라이언트와 인증 구조

음성 인식 애플리케이션은 Speech SDK 또는 REST API를 사용해 오디오와 설정을 서비스에 전달합니다.

- **Speech SDK:** 마이크·파일·스트림 입력, 연속 인식과 이벤트 처리를 단순화
- **서비스 엔드포인트:** 음성 요청을 보내는 주소
- **API 키 또는 Microsoft Entra ID:** 요청 권한을 확인하는 인증 방식
- **SAS URI:** 일괄 전사 서비스가 Azure Storage의 오디오 파일에 제한된 기간 동안 접근하도록 제공하는 주소
실시간 연속 인식에서는 중간 결과와 최종 결과가 이벤트로 전달되고, 일괄 전사에서는 작업을 제출한 뒤 완료 상태를 확인합니다.

#### Speech SDK 핵심 객체의 역할

Speech SDK에서는 서비스 연결, 오디오 경로, 음성 인식과 음성 합성을 서로 다른 객체가 담당합니다.

| 객체 | 역할 | 쉬운 비유 |
|---|---|---|
| `SpeechConfig` | 키·지역·엔드포인트 등 Speech 서비스 연결 정보 구성 | 서비스에 접속하기 위한 주소와 출입증 |
| `AudioConfig` | 마이크·오디오 파일 등 인식에 사용할 입력 경로 구성 | 소리가 들어오는 입구 |
| `SpeechRecognizer` | 음성을 텍스트로 변환 | 말을 받아 적는 기록자 |
| `SpeechSynthesizer` | 텍스트를 음성으로 변환 | 문장을 소리 내어 읽는 안내원 |

```python
speech_config = speechsdk.SpeechConfig(
    subscription=speech_key,
    region=service_region
)

recognizer = speechsdk.SpeechRecognizer(
    speech_config=speech_config
)
```

1. `SpeechConfig(...)`는 Speech 서비스에 연결할 키와 지역을 설정합니다.
2. `SpeechRecognizer(...)`는 해당 연결 설정을 사용해 음성 인식 객체를 만듭니다.
3. 오디오 입력 위치를 별도로 지정해야 하면 `AudioConfig`를 함께 전달합니다.
> **시험 포인트**
>
> 키·지역·엔드포인트처럼 서비스 연결을 묻는 문제는 `SpeechConfig`입니다. 마이크와 파일은 `AudioConfig`, 음성→텍스트는 `SpeechRecognizer`, 텍스트→음성은 `SpeechSynthesizer`입니다.
>

실시간 연속 인식에서는 중간 결과와 최종 결과가 이벤트로 전달되고, 일괄 전사에서는 작업을 제출한 뒤 완료 상태를 확인합니다.

예를 들어 음성 메일을 자동으로 전사하는 가벼운 앱을 만든다면, 코드 편집기에는 오디오 파일 1개와 Python 파일 1개가 있습니다.

![VS Code에서 열린 음성 파일](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-speech-azure/media/audio-file-in-vs-code.png)
엔드포인트와 키, 전사할 오디오 소스를 지정한 뒤 `SpeechRecognizer` 객체로 전사를 수행하고 결과를 출력합니다.

![VS Code의 음성 인식 Python 코드](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-speech-azure/media/speech-to-text-python.png)
코드를 실행하면 터미널에서 전사 결과 텍스트를 확인할 수 있습니다.

![VS Code 터미널에 출력된 음성 인식 결과](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-speech-azure/media/language-client-1.png)
### 6. 단일·연속·키워드 음성 인식 메서드

`SpeechRecognizer`는 사용 상황에 따라 한 번만 듣거나, 계속 듣거나, 특정 깨우기 단어를 기다리도록 실행할 수 있습니다.

| 메서드 | 사용 목적 | 쉬운 비유 |
|---|---|---|
| `recognize_once()` | 한 번의 짧은 발화나 명령을 듣고 결과 반환 | 버튼을 누른 뒤 한 문장만 받아쓰기 |
| `recognize_once_async().get()` | 한 번의 발화를 비동기 방식으로 인식하고 결과 대기 | 주문 번호를 받은 뒤 한 건의 결과 기다리기 |
| `start_continuous_recognition()` | 회의·자막처럼 긴 음성을 계속 인식 | 녹음이 끝날 때까지 계속 받아쓰기 |
| `start_keyword_recognition()` | 지정된 깨우기 단어를 기다린 뒤 인식 시작 | “헤이, 도우미”를 들을 때까지 대기 |

#### 최소 코드로 흐름 이해하기

```python
recognizer = speechsdk.SpeechRecognizer(
    speech_config=speech_config
)

result = recognizer.recognize_once()
print(result.text)
```

1. `SpeechRecognizer(...)`는 음성을 텍스트로 바꾸는 인식 객체를 만듭니다.
2. `recognize_once()`는 한 번의 짧은 음성 입력을 기다립니다.
3. 사용자가 말하기를 마치거나 잠시 침묵하면 인식을 끝내고 결과를 반환합니다.
> **시험 포인트**
>
> 한 번의 명령은 `recognize_once()`, 긴 회의·연속 자막은 `start_continuous_recognition()`으로 구분합니다. `speak_text_async()`는 음성 인식이 아니라 `SpeechSynthesizer`가 텍스트를 읽을 때 사용하는 메서드입니다.
>

---

## ✅ 핵심 정리

1. 음성 인식은 오디오를 분석해 텍스트로 변환합니다.
2. 음향 모델은 소리를 해석하고 언어 모델은 문맥에 맞는 단어를 결정합니다.
3. 실시간 전사는 즉각적인 상호작용에, 일괄 전사는 저장된 대량 오디오 처리에 적합합니다. **[시험출제]**
4. 소음, 발음, 전문 용어와 녹음 품질은 정확도에 영향을 줍니다.
5. `SpeechConfig`는 서비스 연결, `AudioConfig`는 오디오 경로, `SpeechRecognizer`는 음성 인식을 담당합니다. **[시험출제]**
6. 한 번의 짧은 음성 명령은 `recognize_once()`로 인식하며, 긴 음성은 연속 인식을 사용합니다. **[시험출제]**
---

## 🧠 핵심 용어

- **Acoustic model:** 음성 신호를 음소와 소리 특징으로 해석하는 모델
- **Language model:** 문맥을 바탕으로 단어와 문장을 결정하는 모델
- **Transcription:** 음성이나 녹음을 텍스트로 변환한 결과
- **Real-time transcription:** 음성이 입력되는 동안 결과를 연속 반환하는 방식
- **Batch transcription:** Azure Storage 등에 저장된 대량 오디오 파일을 비동기 작업으로 전사하는 방식 **[시험출제]**
- **Speech SDK:** 음성 입력, 인증과 결과 이벤트를 처리하는 클라이언트 라이브러리
- **Continuous recognition:** 음성 스트림을 계속 수신하며 중간·최종 결과를 반환하는 방식 **[시험출제]**
- **recognize_once():** 한 번의 짧은 발화를 인식하고 결과를 반환하는 SpeechRecognizer 메서드 **[시험출제]**
- **Keyword recognition:** 지정된 깨우기 단어를 감지한 뒤 음성 인식을 시작하는 방식
- **SAS URI:** 제한된 기간과 권한으로 Storage 데이터 접근을 허용하는 주소
- **SpeechConfig:** Speech 리소스의 키·지역·엔드포인트 등 서비스 연결 정보를 구성하는 객체 **[시험출제]**
- **AudioConfig:** 마이크·파일·스피커 등 오디오 입력·출력 경로를 구성하는 객체 **[시험출제]**
- **SpeechRecognizer:** 음성을 텍스트로 변환하는 SDK 객체 **[시험출제]**
- **SpeechSynthesizer:** 텍스트를 음성으로 변환하는 SDK 객체 **[시험출제]**
