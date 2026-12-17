# 실습04. Microsoft Foundry 음성 AI 시작하기

> **이 실습의 위치: AI-901 과정 → Microsoft Foundry 음성 AI 시작하기**
>
> Microsoft Foundry에서 음성 대화가 가능한 `speech-agent`를 만들고, Azure Speech Voice Live를 연결해 실시간으로 질문하고 음성 답변을 받아보는 실습이에요.
>

## 📌 실습 정보

| 항목 | 내용 |
|---|---|
| 실습 주제 | 음성 에이전트 생성 · Voice mode 설정 · 실시간 음성 대화 · 클라이언트 코드 확인 |
| 난이도 | 200 (기초 이상 · 따라 하기 중심) |
| 예상 소요 시간 | 약 25분 |
| 필요 환경 | Azure 구독 · Microsoft Foundry 리소스 생성 권한 · 마이크와 스피커 또는 헤드셋 · 크롬/엣지 브라우저 |
| 원본 실습 | [Get started with speech in Microsoft Foundry](https://github.com/MicrosoftLearning/mslearn-ai-fundamentals/blob/main/Instructions/Exercises/04a-speech.md) |

> **조용한 환경에서 진행해 주세요**
>
> 음성 인식은 주변 소음이 적고 마이크가 가까울수록 정확해요. 가능하면 헤드셋을 사용하고, 브라우저가 마이크를 사용하도록 허용해 주세요.
>

> **화면이 스크린샷과 다를 수 있어요!**
>
> Microsoft Foundry는 지속적으로 업데이트되므로 메뉴 위치, 버튼 이름, 음성 설정 화면이 이미지와 조금 다를 수 있어요. 같은 기능의 메뉴를 찾아 진행하면 됩니다. 😊
>

## 🎯 실습 목표

이 실습을 마치면 다음을 할 수 있어요.

- 🏗️ Microsoft Foundry 프로젝트를 만들 수 있어요.
- 🤖 `speech-agent`를 생성하고 역할을 지시하는 Instructions를 설정할 수 있어요.
- 🎙️ Azure Speech **Voice Live**를 연결해 에이전트의 음성 모드를 활성화할 수 있어요.
- 👂 음성 입력이 **Listening → Processing → Speaking** 단계로 처리되는 흐름을 설명할 수 있어요.
- 📝 자막과 대화 기록을 이용해 음성 인식 결과를 확인할 수 있어요.
- 🧑‍💻 Voice Live SDK 기반 클라이언트 코드가 처리해야 하는 요소를 설명할 수 있어요.
## 🧠 미리 알아두기

- **음성 인식(Speech to Text)** : 사용자의 음성을 텍스트로 변환하는 기술이에요.
- **음성 합성(Text to Speech)** : 모델이 생성한 텍스트 답변을 자연스러운 음성으로 읽어주는 기술이에요.
- **Voice Live** : 실시간 오디오 입력과 출력을 처리해 자연스러운 음성 에이전트를 만드는 Azure Speech 기능이에요.
- **에이전트(Agent)** : 모델, Instructions, 도구와 설정을 하나의 실행 가능한 AI 구성으로 묶은 개체예요.
- **스트리밍 오디오** : 음성 파일 전체가 끝날 때까지 기다리지 않고, 들어오는 오디오를 실시간으로 나누어 처리하는 방식이에요.
- **대화 중 끼어들기(Interruption)** : 에이전트가 말하는 도중 사용자가 다시 말해 응답을 중단하고 대화 방향을 바꾸는 기능이에요.
## ✅ 시작 전 체크리스트

- [ ] ☁️ Azure 구독이 있는 계정으로 Microsoft Foundry에 로그인할 수 있어요.
- [ ] 🔑 리소스 그룹과 Foundry 리소스를 만들 권한이 있어요.
- [ ] 📦 에이전트에 사용할 모델을 배포할 수 있는 할당량이 있어요.
- [ ] 🎤 마이크가 정상적으로 작동해요.
- [ ] 🔊 스피커 또는 헤드셋으로 소리를 들을 수 있어요.
- [ ] 🌐 브라우저의 마이크 권한을 허용할 수 있어요.
> **비용과 개인정보 안내**
>
> 모델 호출과 Azure Speech 사용에는 사용량에 따른 요금이 발생할 수 있어요. 실습 중 실제 개인정보나 민감한 내용을 말하지 말고, 실습이 끝나면 마지막 **🧹 정리하기** 단계까지 완료해 주세요.
>

---

# 👣 Task 1. Microsoft Foundry 프로젝트 만들기

Foundry는 프로젝트 단위로 모델, 에이전트, 데이터와 도구를 관리해요.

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

- 3️⃣ **Create**를 선택하고 프로젝트 생성이 완료될 때까지 기다려요. 완료되면 아래와 비슷한 홈 화면이 열려요.
![Microsoft Foundry 프로젝트 홈 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry-portal-home.png)
### ✍️ 내 프로젝트 정보

| 항목 | 내 설정 |
|---|---|
| 프로젝트 이름 |  |
| 리소스 그룹 |  |
| 지역 |  |

---

# 👣 Task 2. 음성 에이전트 만들기

이제 AI와 음성으로 대화할 수 있도록 기본 에이전트를 만들어요.

- 1️⃣ 프로젝트 **Home** 페이지의 **Build an agent** 타일에서 **Start building**을 선택해요. 또는 **Build → Agents**로 이동해요.
- 2️⃣ 새 에이전트 이름을 다음과 같이 입력해요.
```plain text
speech-agent
```

- 3️⃣ 에이전트가 만들어지면 Agent playground가 열려요.
![speech-agent 플레이그라운드](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/speech-agent.png)
- 4️⃣ 모델 드롭다운에서 배포된 모델이 선택되어 있는지 확인해요. 모델이 없다면 사용 가능한 채팅 모델을 먼저 배포해요.
- 5️⃣ **Instructions**에 다음 내용을 입력해요.
```plain text
You are an AI agent that provides information about AI and related topics. You answer questions concisely and precisely.
당신은 인공지능 및 관련 주제에 대한 정보를 제공하는 AI 에이전트입니다. 질문에 간결하고 정확하게 답변합니다.
```

- 6️⃣ **Save**를 선택해 에이전트 설정을 저장해요.
- 7️⃣ Chat 창에 다음 질문을 입력해 에이전트의 역할이 적용되었는지 확인해요.
```plain text
What can you help me with?
무엇을 도와주실 수 있나요?
```

### 🔍 중간 점검 퀴즈 1

Q. Instructions는 에이전트에게 어떤 영향을 줄까요?

<details>
<summary>정답 확인하기</summary>

Instructions는 에이전트의 역할, 답변 범위, 말투와 응답 방식을 지정해요. 이번 실습에서는 AI 관련 질문에 간결하고 정확하게 답하도록 설정했어요.

</details>

### 📝 관찰 기록

- 에이전트가 설명한 자신의 역할:
- 답변이 간결했다고 판단한 근거:
- Instructions에서 추가하고 싶은 규칙:
---

> **연관 기출문제**
>
> `speech-agent`의 Instructions에 역할·답변 범위·응답 방식을 설정한 이번 단계는 **Q003 · 에이전트 역할과 행동 설정**, **Q004 · 시스템 프롬프트의 역할 판단**, **Q008 · 생성형 AI 지침의 두 가지 목적**, **Q010 · 에이전트 역할 정의용 프롬프트**와 연결됩니다. 상세 해설은 실습02에서 확인합니다.
>

---

# 👣 Task 3. Azure Speech Voice Live 설정하기

Voice mode를 활성화하면 에이전트가 음성을 듣고 말할 수 있어요.

- 1️⃣ 왼쪽 설정 영역에서 모델 선택 목록 아래의 **Voice mode**를 활성화해요.
- 2️⃣ Configuration 창이 자동으로 열리지 않으면 채팅 화면 위의 **톱니바퀴 아이콘**을 선택해요.
- 3️⃣ **Voice mode** 설정에서 기본 음성 입력과 출력 구성을 확인해요.
- 4️⃣ 여러 음성을 미리 듣고 실습에 사용할 음성을 선택해요.
- 5️⃣ Configuration 창을 닫고 **Save**를 눌러 에이전트를 저장해요.
### 🎛️ 음성 선택 기록

| 비교 항목 | 선택한 결과 |
|---|---|
| 사용한 음성 이름 |  |
| 말하기 속도 | 느림 / 보통 / 빠름 |
| 발음의 자연스러움 | 1 · 2 · 3 · 4 · 5 |
| 교육용 안내에 적합한 이유 |  |

> **음성 선택 팁**
>
> 빠르고 감정적인 음성보다 발음이 또렷하고 일정한 음성이 학습 안내용 에이전트에 더 적합할 수 있어요. 사용 대상과 상황에 맞게 선택해 보세요.
>

### 🔍 중간 점검 퀴즈 2

Q. Voice mode는 언어 모델 자체를 음성 모델로 바꾸는 기능일까요?

<details>
<summary>정답 확인하기</summary>

아니에요. 언어 모델은 답변 내용을 생성하고, Azure Speech Voice Live가 음성을 텍스트로 변환하고 생성된 답변을 다시 음성으로 합성해요. 여러 기능이 연결되어 하나의 음성 에이전트처럼 동작합니다.

</details>

---

# 👣 Task 4. 음성으로 에이전트와 대화하기

이제 마이크를 사용해 실시간 음성 대화를 시작해요.

- 1️⃣ Chat 창에서 **Start session**을 선택해요.
- 2️⃣ 브라우저가 마이크 사용 권한을 요청하면 **허용**을 선택해요.
- 3️⃣ 상태가 **Listening…**으로 바뀌면 다음 질문을 말해요.
```plain text
How does speech recognition work?
음성 인식은 어떻게 작동하나요?
```

![음성 대화 세션](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/speech-session.png)
- 4️⃣ 상태가 다음 순서로 바뀌는지 관찰해요.
| 상태 | 의미 |
|---|---|
| Listening… | 마이크의 음성을 입력받는 중 |
| Processing… | 음성을 텍스트로 변환하고 모델이 답변을 생성하는 중 |
| Speaking… | 생성된 텍스트 답변을 음성으로 재생하는 중 |

> **Processing 상태가 보이지 않을 수도 있어요**
>
> 처리 속도가 매우 빠르면 화면에서 Processing 상태를 확인하기 전에 바로 Speaking 상태로 넘어갈 수 있어요.
>

- 5️⃣ 화면 아래의 **cc** 버튼을 눌러 내가 말한 문장과 에이전트의 답변을 텍스트로 확인해요.
- 6️⃣ 이어서 다음 질문을 말해요.
```plain text
How does speech synthesis work?
음성 합성은 어떻게 작동하나요?
```

- 7️⃣ 에이전트가 길게 답변할 때 중간에 새로운 질문을 말해 대화 중 끼어들기가 가능한지 확인해요.
- 8️⃣ 필요하면 **Stop generation**을 사용해 응답을 중단해요. 이 버튼은 현재 대화를 종료할 수 있으므로 다시 사용하려면 새 세션을 시작해야 해요.
- 9️⃣ 실습이 끝나면 **X** 아이콘을 눌러 세션을 종료하고 표시되는 대화 기록을 확인해요.
### 🎧 음성 인식 결과 기록

| 확인 항목 | 관찰 결과 |
|---|---|
| 내 질문이 정확하게 자막으로 표시되었나요? |  |
| 잘못 인식된 단어나 문장이 있었나요? |  |
| 첫 음성 응답까지 체감 시간 |  |
| 끼어들기가 자연스럽게 작동했나요? |  |
| 음성 답변의 자연스러움 | 1 · 2 · 3 · 4 · 5 |

### 🧩 미니 챌린지

아래 질문 중 두 개를 음성으로 질문하고, 에이전트가 Instructions에 맞게 간결하게 답하는지 확인해 보세요.

```plain text
What is natural language processing?
자연어 처리란 무엇인가요?
```

```plain text
What is the difference between speech recognition and speech synthesis?
음성 인식과 음성 합성의 차이점은 무엇인가요?
```

```plain text
Give me three examples of AI used in everyday life.
일상생활에서 인공지능이 활용되는 사례 세 가지를 알려주세요.
```

> **음성 AI 사용 시 고려할 점**
>
> 주변 소음, 억양, 발음, 네트워크 상태에 따라 인식 결과가 달라질 수 있어요. 중요한 업무에서는 자막이나 대화 기록을 제공하고, 사용자가 결과를 수정하거나 확인할 수 있도록 설계하는 것이 좋아요.
>

---

## 🧠 Voice Live 처리 흐름 정리

Voice Live에서는 여러 음성 AI 기능이 하나의 실시간 대화 흐름으로 연결됩니다.

```plain text
사용자 음성
→ Listening: Speech to Text로 음성을 텍스트로 변환
→ Processing: 생성형 AI 모델이 입력을 이해하고 답변 생성
→ Speaking: Text to Speech로 답변 텍스트를 음성으로 변환
```

| 기능 | 변환 방향 | Voice Live에서의 역할 |
|---|---|---|
| Speech recognition | 음성 → 텍스트 | 사용자의 말을 인식 |
| Generative AI inference | 텍스트 입력 → 답변 텍스트 | 질문을 이해하고 응답 생성 |
| Speech synthesis | 텍스트 → 음성 | 생성된 답변을 자연스러운 음성으로 재생 |

> **일반 Speech API와 Voice Live 구분**
>
> 일반 Speech-to-Text는 주로 음성을 텍스트로 변환하고, Text-to-Speech는 텍스트를 음성으로 변환합니다. Voice Live는 음성 인식·모델 추론·음성 합성을 실시간 대화 경험으로 통합합니다.
>

---

# 👣 Task 5. 음성 에이전트 클라이언트 코드 확인하기

직접 만든 앱에서 음성 에이전트를 사용하려면 Voice Live SDK로 오디오 스트리밍을 처리해야 해요.

- 1️⃣ 채팅 화면 상단에서 **Call agent**를 선택해 샘플 코드를 열어요.
- 2️⃣ 코드가 다음 기능을 처리하는지 찾아봐요.
| 코드 기능 | 역할 |
|---|---|
| 프로젝트 연결 | Foundry 프로젝트와 `speech-agent`에 접근 |
| 오디오 입력 스트리밍 | 마이크에서 들어오는 음성을 실시간으로 전송 |
| 오디오 출력 스트리밍 | 에이전트의 음성 응답을 실시간으로 재생 |
| 오디오 장치 제어 | 마이크와 스피커 장치를 선택하고 사용 |
| 세션 관리 | 대화 시작, 유지, 중단과 종료를 처리 |

### 🔍 중간 점검 퀴즈 3

Q. 일반적인 텍스트 채팅 앱보다 음성 에이전트 앱에서 추가로 처리해야 하는 것은 무엇일까요?

<details>
<summary>정답 확인하기</summary>

마이크와 스피커 장치, 실시간 오디오 스트리밍, 음성 인식과 합성, 사용자의 끼어들기, 세션 상태와 네트워크 지연 등을 추가로 처리해야 해요.

</details>

---

# 🧩 최종 미션. 대학 생활 음성 에이전트 기획하기

아래 표를 작성해 대학생에게 필요한 음성 에이전트를 간단히 설계해 보세요.

| 설계 항목 | 내 아이디어 |
|---|---|
| 에이전트 이름 |  |
| 대상 사용자 |  |
| 해결할 문제 |  |
| 주요 음성 질문 예시 |  |
| 에이전트 Instructions |  |
| 오인식 시 확인 방법 |  |
| 개인정보 보호 방법 |  |

---

# ✅ 실습 완료 체크리스트

- [ ] Microsoft Foundry 프로젝트를 만들었어요.
- [ ] `speech-agent`를 생성했어요.
- [ ] 에이전트 Instructions를 설정하고 저장했어요.
- [ ] Voice mode를 활성화하고 음성을 선택했어요.
- [ ] 마이크로 첫 번째 질문을 말했어요.
- [ ] Listening, Processing, Speaking 상태를 확인했어요.
- [ ] cc 버튼으로 자막을 확인했어요.
- [ ] 후속 질문과 대화 중 끼어들기를 시험했어요.
- [ ] 세션 종료 후 대화 기록을 확인했어요.
- [ ] Call agent 샘플 코드의 주요 역할을 확인했어요.
- [ ] 화면 캡처에 개인정보나 민감한 정보가 포함되지 않았는지 확인했어요.
## 💬 학습 회고

1. 음성 인식과 음성 합성의 차이를 한 문장으로 설명해 보세요.
2. Voice Live가 자연스러운 대화에 도움이 된 기능은 무엇인가요?
3. 음성 인식이 잘못되었을 때 사용자에게 어떤 확인 방법을 제공해야 할까요?
4. 대학 생활에서 음성 에이전트를 활용할 수 있는 사례를 한 가지 적어 보세요.
5. 텍스트 챗봇과 비교했을 때 음성 에이전트의 장점과 단점은 무엇인가요?
---

> **연관 기출문제**
>
> Voice Live 클라이언트가 Microsoft Foundry와 Azure Speech에 연결하려면 서비스 엔드포인트와 인증 자격 증명이 필요합니다. 이 단계는 **Q030 · 배포 모델 호출에 필요한 정보**와 연결되며, 상세 해설은 실습01에서 확인합니다.
>

---

# 🧹 정리하기

실습을 마쳤고 리소스를 더 이상 사용하지 않는다면 불필요한 비용을 방지하기 위해 삭제해요.

- 1️⃣ [Azure portal](https://portal.azure.com)을 열어요.
- 2️⃣ 실습에서 사용한 리소스 그룹을 선택해요.
- 3️⃣ **Delete resource group**을 선택해요.
- 4️⃣ 리소스 그룹 이름을 입력하고 삭제를 확인해요.
