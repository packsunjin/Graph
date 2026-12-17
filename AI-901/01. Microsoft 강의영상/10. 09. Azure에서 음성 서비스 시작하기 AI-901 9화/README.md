# 09. Azure에서 음성 서비스 시작하기 | AI-901 | 9화

> **09. Azure에서 음성 서비스 시작하기 | AI-901 | 제9화**
>
> 이번 영상에서는 앞에서 배운 **Speech-to-Text와 Text-to-Speech를 Azure에서 실제로 어떻게 사용하는지** 배웁니다.
>
> 코드를 외우는 게 아닙니다. **Playground에서 시험 → SDK로 앱에 연결 → MCP와 Voice Live로 Agent까지 확장** 이 흐름을 잡는 게 핵심입니다.
>

## 🤔 영상을 보기 전에 생각해 보기

Teams 회의가 끝난 뒤 AI가 다음 일을 해 준다고 생각해 보세요.

> “회의 음성을 글로 바꾸고, 핵심 내용을 정리해서 참석하지 못한 사람에게 전달해 줘.”

이 기능이 실제 애플리케이션에서 동작하려면 다음 질문에 답할 수 있어야 합니다.

- 음성은 어디에서 텍스트로 바뀔까요?
- Azure Speech를 먼저 시험해 보려면 어디에서 시작할까요?
- 실제 앱에서는 어떤 SDK를 사용할까요?
- Agent가 음성을 하나의 Tool처럼 사용하게 할 수 있을까요?
- 사람이 말하는 도중 끼어들거나 주변 소음이 있는 **실시간 대화**는 어떻게 처리할까요?
> **이번 영상의 핵심 질문**
>
> “Azure Speech 기능을 실험에서 실제 애플리케이션과 음성 Agent까지 어떻게 확장할 수 있을까요?”
>

---

## 🎯 이번 시간의 목표

영상을 다 보고 나면 아래 내용을 내 말로 설명할 수 있게 됩니다.

- Azure Speech의 Speech-to-Text와 Text-to-Speech를 **Playground · SDK · Agent/MCP** 방식으로 사용할 수 있다는 것을 설명할 수 있다.
- `SpeechConfig`, `AudioConfig`, `SpeechRecognizer`, `SpeechSynthesizer`의 역할을 구분할 수 있다.
- Speech-to-Text SDK 코드가 **연결 설정 → 오디오 지정 → Recognizer 생성 → 음성 인식 → 텍스트 결과** 흐름이라는 것을 이해한다.
- Text-to-Speech SDK 코드가 **연결 설정 → Voice 선택 → Synthesizer 생성 → 텍스트 전달 → 음성 결과** 흐름이라는 것을 이해한다.
- MCP를 통해 Azure Speech 기능을 Agent의 Tool로 연결한다는 개념을 설명할 수 있다.
- 단순히 STT와 TTS를 이어 붙이는 것과 **Voice Live**를 사용하는 것이 왜 다른지 설명할 수 있다.
- Voice Live가 실시간 듣기·말하기·사용자 끼어들기·발화 차례 전환(turn-taking) 같은 자연스러운 음성 대화를 위한 기능이라는 것을 이해한다.
### 🔗 선행 학습과 실습

- 선행 학습: [08. AI 음성 개념 소개 | AI-901 | 8화](../09.%2008.%20AI%20%EC%9D%8C%EC%84%B1%20%EA%B0%9C%EB%85%90%20%EC%86%8C%EA%B0%9C%20AI-901%208%ED%99%94/README.md)
- 연계 실습: [실습04. Microsoft Foundry 음성 AI 시작하기](../../05.%20Azure%20%EC%8B%A4%EC%8A%B5/05.%20%EC%8B%A4%EC%8A%B504.%20Microsoft%20Foundry%20%EC%9D%8C%EC%84%B1%20AI%20%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0/README.md)
---

## 🕒 영상과 함께 따라가기

| 영상 구간 | 영상에서 배우는 내용 | 내가 이해할 포인트 |
|---|---|---|
| 0:07 ~ 1:45 | 회의 음성을 텍스트와 유용한 정보로 바꾸는 사례 | Speech 기능은 단순 전사를 넘어 실제 애플리케이션의 입력으로 사용된다. |
| 1:46 ~ 4:40 | Speech Recognition을 사용하는 세 가지 방법 | Playground → SDK → Agent/MCP 순으로 실험에서 실제 서비스로 확장한다. |
| 4:41 ~ 6:51 | Speech-to-Text SDK 코드 흐름 | SpeechConfig·AudioConfig·SpeechRecognizer의 역할을 구분한다. |
| 6:52 ~ 11:28 | Speech Synthesis 구현 | 텍스트가 들어가고 자연스러운 음성 또는 오디오 파일이 나온다. |
| 11:29 ~ 13:56 | Text-to-Speech SDK 코드 흐름 | 같은 Speech SDK와 연결 정보를 사용하지만 입력과 출력 방향이 반대다. |
| 13:57 ~ 17:47 | Voice Live와 음성 Agent | 실시간 대화에서는 연속적인 듣기와 응답, 사용자 끼어들기, 발화 차례 전환, 소음 처리가 중요하다. |
| 17:48 ~ 23:58 | Foundry에서 Speech Agent 만들기 | Agent의 Model·Instructions를 정한 뒤 Voice Mode를 구성한다. |
| 23:59 ~ 28:41 | 실시간 음성 대화와 코드 확인 | 사용자 음성 → Agent 추론 → 자연스러운 음성 응답의 전체 흐름을 확인한다. |
| 28:42 ~ 끝 | 세션 정리 | Playground, SDK, Agent가 모두 같은 Azure Speech 기능을 서로 다른 단계에서 활용한다. |

---

## 🧭 1. Azure Speech를 사용하는 세 가지 단계

Speech-to-Text와 Text-to-Speech는 모두 다음 세 가지 방식으로 쓸 수 있습니다.

| 단계 | 하는 일 | 초보자용 설명 |
|---|---|---|
| **① Playground** | 코드 없이 Speech 기능을 시험 | “먼저 직접 써 보는 연습장” |
| **② Azure Speech SDK** | Speech 기능을 내 애플리케이션에 연결 | “내 프로그램 안에 Speech 기능 넣기” |
| **③ Agent + MCP** | Agent가 필요할 때 Speech 기능을 Tool로 사용 | “AI 도우미에게 듣기·말하기 도구 주기” |

> **이 순서로 기억하세요.**
>
> **시험해 보기 → 앱에 넣기 → Agent가 사용하게 하기**
>

둘 다 기본 기능은 같지만, 학습이 목적인지 실제 업무가 목적인지에 따라 어디로 들어가는지가 달라집니다.

---

## 🎧 2. Speech-to-Text 구현하기

**Speech Recognition = Speech-to-Text = 음성 → 텍스트**입니다.

고객 통화, Teams 회의, 인터뷰, 스마트폰 Voice Note처럼 **말로 남긴 정보는 텍스트가 되어야 비로소 검색·분석·요약에 쓸 수 있습니다.**

### 세 가지 사용 방법

1. **Playground**
   - 마이크로 말하거나 오디오 파일을 올립니다.
   - Azure가 바로 텍스트로 변환하는 결과를 확인합니다.
   - 코드를 작성하기 전에 기능을 이해하기 좋습니다.
2. **Speech SDK**
   - 마이크, 오디오 파일 또는 다른 오디오 입력을 앱에서 처리합니다.
   - 실제 고객지원 앱이나 생산성 앱에 Speech-to-Text를 넣을 수 있습니다.
3. **Agent + MCP**
   - Speech Recognition을 Agent가 사용할 수 있는 Tool로 연결합니다.
   - Agent가 음성을 텍스트로 바꾼 뒤 내용을 분석하고 다음 행동을 결정할 수 있습니다.
> **영상에서 반복하는 핵심**
>
> 코드를 외울 필요는 없습니다.
>
> **Audio goes in → Text comes out.**
>

---

## 🧰 3. Speech-to-Text SDK 코드 읽기

코드를 한 줄씩 외우지 마세요. **역할과 흐름**만 보면 됩니다.

### 전체 흐름

**Speech SDK 불러오기 → SpeechConfig → AudioConfig → SpeechRecognizer → Recognize → Text 결과**

| 구성 요소 | 역할 | 쉽게 기억하기 |
|---|---|---|
| `SpeechConfig` | Endpoint·API Key 등 Azure Speech 연결 정보 설정 | **어디로 연결하고, 내가 사용할 권한이 있는지 설정** |
| `AudioConfig` | 어떤 오디오를 들을지 지정 | **무엇을 들을지 선택** |
| `SpeechRecognizer` | 오디오를 받아 Speech Recognition 수행 | **실제로 받아쓰는 객체** |
| `recognize_once()` | 한 번의 짧은 음성을 듣고 결과 반환 | **한 번 듣고 답 받기** |

영상에서는 오디오 파일 `voice-message.wav`를 쓰지만, 마이크나 Live Audio도 그대로 입력이 됩니다.

### 📝 문제은행으로 바로 확인하기

- [Q001 · Speech 서비스 연결 구성 클래스](https://app.notion.com/p/f0da6598e25a82968ea08116ebcf78ba)
  - 핵심: Azure Speech 연결 정보를 구성 → **SpeechConfig**
- [Q007 · 단일 음성 명령 인식 메서드](https://app.notion.com/p/e42a6598e25a83f4aeb6811ff379289d)
  - 핵심: 한 번의 짧은 음성 명령 인식 → **`recognizer.recognize_once()`**
> **시험에서 헷갈리지 않기**
>
> `SpeechConfig`는 **서비스 연결**, `AudioConfig`는 **오디오 입력**, `SpeechRecognizer`는 **음성을 텍스트로 바꾸는 실행 객체**입니다.
>

---

## 🔊 4. Text-to-Speech 구현하기

**Speech Synthesis = Text-to-Speech = 텍스트 → 음성**입니다.

영상에 나오는 예는 병원 예약 알림과 여행 예약 앱입니다.

> “Your flight to Paris departs today at 4:30 PM from Terminal B.”

이런 문장을 단순한 화면 문자로 보여주는 것이 아니라 자연스러운 목소리로 읽어 줄 수 있습니다.

### 세 가지 사용 방법

1. **Playground** — 문장을 넣고 여러 Voice를 직접 들어봅니다.
2. **Speech SDK** — 앱이 자동으로 텍스트를 Azure Speech에 보내고 음성을 받습니다.
3. **Agent + MCP** — Agent가 필요할 때 Speech Synthesis Tool을 사용해 말로 응답합니다.
> **Speech-to-Text와 반대로 기억하세요.**
>
> Speech-to-Text = **듣기**
>
> Text-to-Speech = **말하기**
>

---

## 🧰 5. Text-to-Speech SDK 코드의 차이

Speech Recognition과 Speech Synthesis는 **같은 Azure Speech SDK**를 쓰고, 연결할 때도 Endpoint와 API Key를 똑같이 쓵니다.

차이는 **서비스에 무엇을 요청하는가**입니다.

### 전체 흐름

**Speech SDK → SpeechConfig → Voice 선택 → SpeechSynthesizer → Text 전달 → Audio 결과**

| Speech-to-Text | Text-to-Speech |
|---|---|
| 오디오 입력이 필요 | 텍스트 입력이 필요 |
| `SpeechRecognizer` 사용 | `SpeechSynthesizer` 사용 |
| 결과 = 텍스트 | 결과 = 음성 오디오 |
| “AI가 듣기” | “AI가 말하기” |

Speech Synthesis에서는 **Voice를 고를 수 있습니다.** 어떤 Voice를 고르느냐에 따라 사용자에게 들리는 느낌이 꽤 달라집니다.

### 📝 문제은행으로 바로 확인하기

[Q048 · 텍스트를 자연스러운 음성으로 변환](https://app.notion.com/p/494a6598e25a83d3863e81de8e080727)

- 문제 상황: 작성된 고객 알림을 전화에서 자연스러운 음성으로 재생
- 기억할 답: **Speech Synthesis / Text-to-Speech**
---

## 🤖 6. Agent에 Speech를 연결했을 때의 변화

Speech 기능을 단독으로 쓰면 딱 그 작업만 합니다.

- Speech-to-Text → 음성을 글로 바꿈
- Text-to-Speech → 글을 음성으로 바꿈
Agent에 연결하면 이 기능을 **대화와 업무 흐름의 일부**로 사용할 수 있습니다.

예를 들어 여행 Agent라면:

**사용자가 말함 → 음성을 텍스트로 변환 → Agent가 의도 이해 → 필요하면 다른 Tool 사용 → 답변 생성 → 음성으로 응답**

영상에서는 Azure Speech 기능을 **MCP(Model Context Protocol)**로 Agent의 Tool에 연결해 봅니다.

> **MCP를 쉽게 이해하기**
>
> MCP = Agent가 필요한 외부 Tool을 연결하고 사용할 수 있게 해 주는 **표준 연결 방식**이라고 생각하면 됩니다.
>

Tool은 연결했다고 마음대로 쓰는 게 아닙니다. **허용된 범위 안에서만 쓰도록 승인**한다는 점도 같이 기억해 두세요.

---

## 🗨️ 7. Voice Live가 필요한 이유

Speech-to-Text와 Text-to-Speech를 차례로 이어 붙이기만 해도 음성 기능은 만들어집니다.

문제는 실제 사람의 대화가 그보다 훨씬 복잡하다는 점입니다.

- 사용자가 중간에 말을 바꿀 수 있습니다.
- AI가 말하는 동안 사용자가 끼어들 수 있습니다.
- 공항이나 카페처럼 주변에 소음이 있을 수 있습니다.
- 듣기와 말하기가 빠르게 반복되어야 합니다.
- 긴 정적 없이 자연스럽게 대화가 이어져야 합니다.
이런 **실시간 대화 경험**을 위해 나오는 것이 **Voice Live**입니다.

### Voice Live가 하나로 묶어 주는 것

**실시간 Speech Recognition → Generative AI Reasoning → Tool 사용 → Speech Synthesis → 계속되는 대화**

Voice Live가 지원하는 것은 다음과 같습니다.

- Continuous Listening — 계속 듣기
- Natural Speaking — 자연스럽게 말하기
- Turn-taking — 누가 말할 차례인지 자연스럽게 처리
- Interruption — 사용자가 중간에 끼어드는 상황 처리
- Background Noise Reduction — 주변 소음 대응
- Generative AI Model의 Instructions와 Tools 사용
> **가장 중요한 차이**
>
> 일반 STT + TTS = 각각의 음성 기능
>
> **Voice Live = 실시간 대화를 위해 Speech + AI 추론을 하나의 경험으로 통합**
>

### 📝 문제은행으로 바로 확인하기

[Q006 · Voice Live 기능 판단](https://app.notion.com/p/053a6598e25a8355bbb581959d37dde7)

문제에서 기억해야 할 핵심은 다음입니다.

- Voice Live가 전사된 텍스트만 반환한다 → **아니오**
- STT와 TTS를 개발자가 각각 따로 구현해야만 한다 → **아니오**
- 음성 인식·추론·음성 합성을 하나의 대화형 경험으로 결합한다 → **예**
---

## 🧪 8. 데모에서 확인한 것

영상 후반에서는 Microsoft Foundry에서 직접 **Speech Agent**를 만듭니다.

### ① Agent 만들기

- Agent 이름 설정
- GPT-4.1 모델 선택
- Instructions 설정
영상에서는 AI 관련 질문에 일관되게 답하는 Agent로 잡아 둡니다.

### ② Voice Mode 켜기

Voice Mode를 켜고 음성 대화에 필요한 설정들을 둘러봅니다.

영상에 나오는 대표 설정은 다음과 같습니다.

| 설정 | 내가 이해할 포인트 |
|---|---|
| Auto Detect / 발화 종료 감지 | 사용자가 언제 말을 끝냈는지 판단 |
| Audio Enhancement | 소음을 줄이고 음성을 더 선명하게 처리 |
| Phrase List | 사람 이름·지역명·전문용어 등 알려진 표현의 인식 정확도 보조 |
| Voice 선택 | Agent가 어떤 목소리로 응답할지 선택 |
| Playback Speed | 말하는 속도 조절 |
| Custom Lexicon | 회사명·의학용어 같은 특정 단어의 발음 지정 |
| Interim Response | 답변 준비 중 짧은 음성으로 사용자가 기다리고 있음을 인지하도록 도움 |
| Proactive Engagement | 긴 침묵 등에서 Agent가 대화를 자연스럽게 이어가도록 도움 |
| Avatar | 음성과 함께 시각적 캐릭터를 표시 |

> **이 설정값을 모두 외우는 것이 이번 강의의 목표는 아닙니다.**
>
> Voice Live는 단순한 “음성 파일 변환”이 아니라 **실시간 사람 대화에 필요한 여러 요소를 함께 다루는 기능**이라는 점을 이해하면 됩니다.
>

### ③ 실제로 음성 대화하기

영상에서는 마이크로 질문하고 Agent가 음성으로 답하는 과정을 확인합니다.

**사용자 Speech → Listening → Processing → Agent 응답 생성 → Speaking**

또한 Agent 설정과 코드 화면을 통해 Voice Live 관련 라이브러리와 마이크·스피커 처리가 실제 애플리케이션 코드로 이어질 수 있다는 점을 보여 줍니다.

---

## 🧠 9. 이번 시간의 가장 중요한 구분

| 상황 | 떠올릴 개념 |
|---|---|
| 기능을 코드 없이 먼저 시험하고 싶다 | **Playground** |
| 음성을 글로 바꾸고 싶다 | **Speech-to-Text / Speech Recognition** |
| 글을 음성으로 읽고 싶다 | **Text-to-Speech / Speech Synthesis** |
| Speech 기능을 내 앱에 넣고 싶다 | **Azure Speech SDK** |
| Agent에게 Speech 기능을 Tool로 주고 싶다 | **MCP** |
| 사람처럼 실시간으로 끊김 없이 음성 대화하고 싶다 | **Voice Live** |

---

## 🎓 10. AI-901 시험과 연결하기

코드 전체를 암기하지 마세요. **구성 요소가 각각 무슨 역할인지** 구분하는 게 시험에서는 더 중요합니다.

### 이번 영상에서 바로 풀어볼 문제

- [Q001 · Speech 서비스 연결 구성 클래스](https://app.notion.com/p/f0da6598e25a82968ea08116ebcf78ba) → `SpeechConfig`
- [Q007 · 단일 음성 명령 인식 메서드](https://app.notion.com/p/e42a6598e25a83f4aeb6811ff379289d) → `recognizer.recognize_once()`
- [Q048 · 텍스트를 자연스러운 음성으로 변환](https://app.notion.com/p/494a6598e25a83d3863e81de8e080727) → Speech Synthesis
- [Q006 · Voice Live 기능 판단](https://app.notion.com/p/053a6598e25a8355bbb581959d37dde7) → STT + 추론 + TTS의 실시간 통합
<details>
<summary>💡 문제를 풀 때 이렇게 생각해 보세요</summary>

1. 먼저 **입력과 출력의 방향**을 확인합니다. 음성→텍스트인지, 텍스트→음성인지 봅니다.
2. 문제에 `키`, `Endpoint`, `서비스 연결`이 나오면 **SpeechConfig**를 떠올립니다.
3. `한 번의 짧은 음성 명령`이면 **단일 인식**을 떠올립니다.
4. `실시간 대화`, `끼어들기`, `연속 음성`, `Agent`가 함께 나오면 **Voice Live** 가능성을 확인합니다.
5. 코드 이름만 외우기보다 **각 객체가 맡은 역할**을 먼저 연결합니다.

</details>

---

## ✅ 1분 핵심 정리

- **Speech-to-Text** = 음성 → 텍스트
- **Text-to-Speech** = 텍스트 → 음성
- 처음에는 **Playground**에서 코드 없이 시험합니다.
- 실제 앱에서는 **Azure Speech SDK**를 사용합니다.
- `SpeechConfig` = 서비스 연결 정보
- `AudioConfig` = 어떤 오디오를 입력으로 사용할지 지정
- `SpeechRecognizer` = 음성을 텍스트로 변환
- `SpeechSynthesizer` = 텍스트를 음성으로 변환
- **MCP**를 통해 Speech 기능을 Agent의 Tool로 연결할 수 있습니다.
- **Voice Live**는 실시간 Speech + 생성형 AI 추론 + 음성 응답을 하나의 대화 경험으로 통합합니다.
> **이번 강의의 한 문장**
>
> Azure Speech는 **Playground에서 시험하고 → SDK로 애플리케이션에 넣고 → MCP와 Voice Live를 이용해 실시간 음성 Agent로 확장**할 수 있습니다.
>

## ✍️ 학습 확인

- [ ] Speech-to-Text와 Text-to-Speech의 방향을 설명할 수 있다.
- [ ] Playground, SDK, Agent/MCP의 차이를 설명할 수 있다.
- [ ] `SpeechConfig`와 `AudioConfig`의 역할을 구분할 수 있다.
- [ ] `SpeechRecognizer`와 `SpeechSynthesizer`의 역할을 구분할 수 있다.
- [ ] 한 번의 음성 명령에서 `recognize_once()`가 어떤 의미인지 이해한다.
- [ ] MCP가 Speech 기능을 Agent의 Tool로 연결한다는 것을 설명할 수 있다.
- [ ] Voice Live가 일반 STT/TTS 조합과 무엇이 다른지 설명할 수 있다.
- [ ] Voice Live의 실시간 대화 기능에서 소음·끼어들기·Turn-taking이 왜 중요한지 설명할 수 있다.
