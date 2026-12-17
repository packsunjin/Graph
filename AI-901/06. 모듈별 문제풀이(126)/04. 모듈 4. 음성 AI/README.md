# 모듈 4. 음성 AI

> **모듈 4. 음성 AI | 총 15문제**
>
> 먼저 문제를 풀고 ‘✅ 정답 및 해설 보기’를 열어 확인하세요. 두 원본의 문제·선택지·정답·해설 및 첨부 자료를 함께 수록했습니다. 유사 문항도 원본별 변형 문제로 포함했습니다.
>

## 문제 1

> **녹음된 음성을 텍스트로 변환한 후, 변환된 응답을 소리 내어 읽어 주는** 애플리케이션을 개발해야 합니다. 다음 중 어떤 서비스를 사용해야 합니까?
>
> A. Foundry Tools의 Azure Document Intelligence
>
> B. Foundry Tools의 Azure Speech
>
> C. Foundry Tools의 Azure Language
>
> D. Foundry Tools의 Azure Translator
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. Foundry Tools의 Azure Speech

**해설**

Azure Speech는 음성 인식으로 녹음된 음성을 텍스트로 변환하고, 음성 합성으로 텍스트 응답을 다시 소리 내어 읽을 수 있습니다.

**시험 포인트**

음성↔텍스트 변환이 함께 나오면 Azure Speech를 먼저 떠올리세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 2

> Azure Speech 기능에 대한 각 문장이 맞으면 예, 틀리면 아니요를 선택하십시오.
>
> 1. 일괄 대화 전사를 사용하려면 **실시간 마이크 입력이 필요**합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. Azure Speech는 오디오를 녹음하면서 **비디오 프레임의 개체를 검색**하고 레이블을 지정합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. 음성 **번역은 음성 오디오를 다른 언어의 텍스트로 번역**할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. 아니요 / B. 아니요 / A. 예

**해설**

일괄 전사는 저장된 오디오 파일을 처리하므로 실시간 마이크가 필요하지 않습니다. 비디오 개체 탐지는 Speech 기능이 아닙니다. 음성 번역은 음성 입력을 다른 언어의 텍스트 또는 음성으로 변환할 수 있습니다.

**시험 포인트**

Speech와 Vision의 기능 경계를 구분하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 3

> 작성된 **고객 알림을 자연스러운 음성 오디오로 변환**해야 합니다. 무엇을 사용해야 합니까?
>
> A. 음성 합성
>
> B. 음성 번역
>
> C. 음성 인식
>
> D. 화자 인식
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 음성 합성

**해설**

텍스트를 사람의 음성처럼 들리는 오디오로 변환하는 기능은 음성 합성(Text to Speech)입니다.

**시험 포인트**

텍스트→음성은 합성, 음성→텍스트는 인식입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 4

> Voice Live에 대한 각 문장을 평가하십시오.
>
> 1. Voice Live는 **전사된 텍스트만** 반환합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. Voice Live를 사용하려면 음성 인식과 음성 합성을 **별도로 구현**해야 합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. Voice Live는 음성 인식, 추론 및 음성 합성을 **하나의 대화형 경험으로 결합**합니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. 아니요 / B. 아니요 / A. 예

**해설**

Voice Live는 실시간 음성 대화를 위해 음성 입력 인식, 모델 추론, 음성 출력을 통합합니다. 단순 전사 API가 아니며 각 단계를 별도로 조합할 필요를 줄입니다.

**시험 포인트**

Voice Live를 단순 Speech-to-text로 오해하지 마세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 5

> Azure Speech SDK를 사용해 **합성된 음성을 output.wav 파일에 저장하려면** audio_config를 어떻게 만들어야 합니까?
>
> A. `speechsdk.audio.AudioOutputConfig(filename="output.wav")`
>
> B. `speechsdk.audio.AudioOutputConfig(stream)`
>
> C. `speechsdk.audio.AudioStreamFormat(filename="output.wav")`
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. `speechsdk.audio.AudioOutputConfig(filename="output.wav")`

**해설**

AudioOutputConfig의 filename 매개 변수에 출력 파일 경로를 지정하면 합성 오디오를 해당 WAV 파일로 기록할 수 있습니다.

**시험 포인트**

출력 대상은 AudioOutputConfig, 파일은 filename 매개 변수로 지정합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 6

> 각 Azure Speech 도구를 가장 적절한 설명과 연결하십시오.
>
> 1. **음성 인식**
> **선택지:** A. 텍스트에서 엔터티 추출 / B. 음성 출력 생성 / C. 음성 입력 기록 및 전사 / D. 음성 입력을 다른 언어로 번역
>
> 1. **음성 합성**
> **선택지:** A. 텍스트에서 엔터티 추출 / B. 음성 출력 생성 / C. 음성 입력 기록 및 전사 / D. 음성 입력을 다른 언어로 번역
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** 음성 인식 → C. 음성 입력 기록 및 전사 / 음성 합성 → B. 음성 출력 생성

**해설**

음성 인식은 말한 내용을 받아 텍스트로 전사하고, 음성 합성은 텍스트에서 음성 출력을 생성합니다. 엔터티 추출과 음성 번역은 별도 기능입니다.

**시험 포인트**

Speech-to-text=인식, Text-to-speech=합성입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 7

> [선택]은(는) **음성 인식의 예**입니다.
>
> **선택지:**
>
> A. 음성 인식 보안 키 시스템
>
> B. 비디오 녹화용 오디오 해설 생성
>
> C. 비디오 녹화용 캡션 생성
>
> D. 비디오 대본의 핵심 구 확인
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. 비디오 녹화용 캡션 생성

**해설**

비디오의 말소리를 텍스트 캡션으로 변환하는 것은 Speech-to-text, 즉 음성 인식입니다. 오디오 해설 생성은 음성 합성에 가깝습니다.

**시험 포인트**

음성→텍스트 캡션은 인식, 텍스트→오디오는 합성입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 8

> 통화 오디오를 처리하는 Azure AI 서비스에 대한 각 문장을 평가하십시오.
>
> 1. Azure Speech를 사용하여 **통화 내용을 텍스트로 기록**할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. Azure Language를 사용하여 **통화 내용 기록에서 주요 엔터티를 추출**할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. Azure Speech를 사용하여 **통화 오디오를 다른 언어로 번역**할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 예 / A. 예 / A. 예

**해설**

Speech는 통화 전사와 음성 번역을 지원합니다. 전사된 텍스트는 Azure Language의 명명된 엔터티 인식으로 사람, 조직, 위치 등의 엔터티를 추출할 수 있습니다.

**시험 포인트**

오디오는 Speech로 전사하고, 전사 텍스트는 Language로 분석할 수 있습니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 9

> Azure Speech로 **기본 마이크의 음성을 지속적으로 전사하려면** 어떤 Python 클래스를 사용해야 합니까?
>
> A. SpeechConfig
>
> B. SpeechSynthesizer
>
> C. AudioOutputConfig
>
> D. SpeechRecognizer
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** D. SpeechRecognizer

**해설**

SpeechRecognizer는 마이크 같은 오디오 입력에서 음성을 인식하고 텍스트로 변환합니다. 지속 인식 메서드와 함께 실시간 전사에 사용할 수 있습니다.

**시험 포인트**

Recognizer는 입력 음성을 텍스트로, Synthesizer는 텍스트를 음성으로 변환합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 10

> **Azure Speech SDK를 사용하여 실시간 음성 대화를 지원하는 Python 애플리케이션을 개발하고 있습니다.** **Azure Speech 서비스에 대한 연결을 구성****하려면 어떤 Azure Speech 클래스를 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. AudioOutputConfig
>
> B. SpeechSynthesizer
>
> C. AudioConfig
>
> D. SpeechConfig
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: D. SpeechConfig**

Azure Speech SDK로 음성 기능을 만들 때는 전화를 걸기 전에 "어느 서비스에, 어떤 계정으로 연결할지"부터 정해야 하는 것과 같아요. SpeechConfig가 바로 그 역할을 합니다 — Azure에서 발급받은 구독 키(비밀번호 같은 것)와 서비스가 있는 지역(또는 정확한 접속 주소)을 지정해서, 이 앱이 Azure Speech 서비스와 통신할 수 있게 만들어주는 설정 객체예요. 이 연결 정보가 준비되어야 그 다음에 실제로 ‘듣기’나 ‘말하기’ 작업을 할 수 있습니다.

**오답 노트:** AudioOutputConfig는 합성된 음성을 어디로 내보낼지(스피커·파일 등) 정하는 출력 경로 설정이라 연결과는 무관해요. SpeechSynthesizer는 이미 연결이 된 다음, 텍스트를 실제 음성으로 바꾸는 역할을 하는 도구예요. AudioConfig는 마이크나 오디오 파일처럼 소리가 들어오고 나가는 입출력 장치를 지정하는 것이라, 서비스 연결 자체를 설정하진 않아요.

**시험 포인트:** 서비스 연결 설정과 오디오 장치 설정을 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Speech to text quickstart](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/get-started-speech-to-text)

**원본 출처:** (페이지)

</details>

---

## 문제 11

> **Voice Live에 대한 다음 각 문장에 대해, 문장이 참이면 예를, 그렇지 않으면 아니오를 선택하세요.**
>
> ✓ 각 문장에 대해 A(예) 또는 B(아니오)를 선택하세요.
>
> **1.** Voice Live는 전사된 텍스트만 반환한다.
>
> **2.** Voice Live를 사용할 때는 음성 인식과 음성 합성을 별도로 구현해야 한다.
>
> **3.** Voice Live는 음성 인식, 추론, 음성 합성을 하나의 대화형 경험으로 결합한다.
>
> A. 예
>
> B. 아니오
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 B. 아니오 / 2번 B. 아니오 / 3번 A. 예**

Voice Live는 ‘실시간 음성 대화’를 위한 기능이에요. 사용자의 목소리를 듣고(음성 인식) → AI가 답을 생각하고(추론) → 그 답을 다시 목소리로 들려주는(음성 합성), 이 세 단계를 하나로 이어붙인 서비스라고 보면 됩니다. 그래서 첫 번째 문장처럼 ‘전사된 텍스트만 반환한다’는 건 절반만 맞는 얘기라 아니오예요 — 텍스트뿐 아니라 실제 음성 응답까지 나오니까요. 두 번째 문장도 마찬가지로, Voice Live를 쓰면 인식과 합성을 따로따로 구현할 필요 없이 한 번에 처리되므로 아니오입니다. 세 번째 문장 ‘하나의 대화형 경험으로 결합한다’가 Voice Live의 핵심 특징이라 예가 맞습니다.

**시험 포인트:** Voice Live를 단순 전사 API로 이해하면 안 됩니다.

**Microsoft 공식 학습 자료**

[Voice Live overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live)

**원본 출처:** (페이지)

</details>

---

## 문제 12

> **한 번의 음성 명령을 수신하여 텍스트로 변환****하려면 어떤 메서드를 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. recognizer.recognize_once()
>
> B. recognizer.speak_text_async("Ready")
>
> C. recognizer.start_continuous_recognition()
>
> D. recognizer.start_keyword_recognition()
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A. recognizer.recognize_once()**

‘한 번만’ 말하고 그 말을 인식해서 끝내고 싶을 때 쓰는 명령이 recognize_once() 예요. 무전기의 ‘한 번 눌러서 한 마디만 말하기’ 버튼 같은 거예요 — 사용자가 짧게 한 문장을 말하면 그걸 인식하고 결과를 돌려준 뒤 멈춥니다. 회의 전체를 계속 받아적어야 하는 상황이라면 다른 메서드(연속 인식)를 써야 하지만, ‘한 번의 음성 명령’이라는 조건에는 recognize_once() 가 정확히 맞습니다.

**오답 노트:** speak_text_async() 는 반대로 텍스트를 음성으로 ‘말하는’ 합성 기능이라 인식과는 관련이 없어요. start_continuous_recognition() 은 회의처럼 계속 이어지는 음성을 끊임없이 인식할 때 쓰고, start_keyword_recognition() 은 ‘헤이 시리’ 같은 특정 깨우기 단어를 기다리는 기능이라, 둘 다 ‘한 번의 명령’이라는 상황과는 맞지 않습니다.

**시험 포인트:** 단일 인식과 연속 인식의 목적을 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Speech to text quickstart](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/get-started-speech-to-text)

**원본 출처:** (페이지)

</details>

---

## 문제 13

> **합성된 음성을 WAV 파일로 저장****하려면 어떤 구성을 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. AudioOutputConfig(filename="output.wav")
>
> B. AudioOutputConfig(stream)
>
> C. AudioStreamFormat(wave_stream_format=AudioStreamWaveFormat.PCM)
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A. AudioOutputConfig(filename="output.wav")**

합성된 음성을 스피커로 바로 들려주는 대신 파일로 저장하고 싶다면, ‘어디에 저장할지’ 목적지를 지정해줘야 해요. AudioOutputConfig(filename="output.wav") 가 바로 그 역할이에요 — 괄호 안에 파일 이름을 적어주면, 합성된 음성이 스피커 대신 그 파일에 기록됩니다. 프린터로 바로 인쇄하는 대신 ‘파일로 저장’을 누르는 것과 비슷한 개념이에요.

**오답 노트:** AudioOutputConfig(stream) 은 파일이 아니라 데이터 스트림(연속된 데이터 흐름) 형태로 결과를 받고 싶을 때 쓰는 방식이라 이번처럼 ‘파일로 저장’하는 상황과는 달라요. AudioStreamFormat(...) 은 오디오의 형식(예: PCM 방식)을 지정하는 설정일 뿐, 어디에 저장할지를 정하는 것이 아니라서 답이 될 수 없습니다.

**시험 포인트:** 입력용 오디오 설정과 출력용 설정을 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Text to speech quickstart](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/get-started-text-to-speech)

**원본 출처:** (페이지)

</details>

---

## 문제 14

> **전화 시스템에서 재생할 수 있도록 작성된** **고객 알림을 자연스러운 오디오로 변환****하는 기능은 무엇입니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. 음성 인식
>
> B. 음성 합성
>
> C. 화자 인식
>
> D. 음성 번역
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: B. 음성 합성**

글로 써진 알림 문구를 사람이 들을 수 있는 자연스러운 목소리로 바꿔주는 기능이 음성 합성(Text to Speech)이에요. 전화 시스템에서 ‘안내 말씀 드리겠습니다’처럼 흘러나오는 음성이 바로 이 기술로 만들어집니다.

**오답 노트:** 음성 인식은 정반대 방향(음성→텍스트)이라 여기서는 맞지 않고, 화자 인식은 ‘누가 말했는지’ 알아내는 기능이고, 음성 번역은 다른 언어로 바꾸는 기능이라, 셋 다 ‘텍스트를 음성으로 만드는 것’과는 목적이 다릅니다.

**시험 포인트:** Speech-to-Text와 Text-to-Speech의 방향을 반대로 선택하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Text to speech quickstart](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/get-started-text-to-speech)

**원본 출처:** (페이지)

</details>

---

## 문제 15

> **Azure Storage에** **여러 언어로 된 수천 개의 고객 지원 통화 녹음이 저장****되어 있습니다. 모든 녹음에 대한 텍스트 전사본을 생성하려면 어떤 기능을 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. speech to text batch transcription
>
> B. speech to text real-time transcription
>
> C. text to speech
>
> D. speech translation
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A. speech to text batch transcription**

이미 Azure Storage에 저장되어 있는 ‘수천 개의’ 녹음 파일을 한꺼번에 텍스트로 바꿔야 하는 상황이에요. 이렇게 대량의 저장된 파일을 비동기적으로(한 번에 몰아서) 처리하는 기능이 바로 speech to text batch transcription입니다. ‘이미 저장된 대량의 파일’이라는 키워드가 나오면 batch(일괄) 처리를 먼저 떠올리면 돼요.

**오답 노트:** real-time transcription은 지금 이 순간 들어오는 음성을 즉시 처리하는 기능이라 ‘이미 저장된 파일’이라는 상황과는 맞지 않고, text to speech는 반대 방향(텍스트→음성)이고, speech translation은 언어를 바꾸는 기능이라 ‘텍스트 전사본 생성’이라는 이번 목표와는 다릅니다.

**시험 포인트:** 여러 언어라는 조건만 보고 speech translation을 선택하면 안 됩니다. 요구사항은 번역이 아니라 전사입니다.

**Microsoft 공식 학습 자료**

[Batch transcription overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/batch-transcription)

**원본 출처:** (페이지)

</details>
