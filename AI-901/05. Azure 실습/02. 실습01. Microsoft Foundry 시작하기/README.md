# 실습01. Microsoft Foundry 시작하기

> **이 실습의 위치: AI-901 과정 → Microsoft Foundry 시작하기**
>
> Microsoft Foundry 프로젝트를 직접 만들고 포털을 탐험한 뒤, 생성형 AI 모델을 배포하고 클라이언트 앱에 연결해 보는 입문 실습이에요.
>

## 📌 실습 정보

| 항목 | 내용 |
|---|---|
| 실습 주제 | Microsoft Foundry 프로젝트 생성 · 포털 탐험 · 모델 배포 · 앱 연결 |
| 난이도 | 200 (기초 이상 · 따라 하기 중심) |
| 예상 소요 시간 | 약 30분 |
| 필요 환경 | Azure 구독 (Foundry 리소스 생성 권한) + 마이크 사용 가능 브라우저 |
| 원본 실습 | [Get started with Microsoft Foundry (Microsoft Learning)](https://github.com/MicrosoftLearning/mslearn-ai-fundamentals/blob/main/Instructions/Exercises/00-explore-foundry.md) |

> **화면이 스크린샷과 다를 수 있어요!**
>
> Microsoft Foundry 포털은 계속 업데이트 중이라, 실제 화면 구성이 이 워크북의 스크린샷과 조금 다를 수 있어요. 메뉴 이름과 흐름은 거의 같으니, 비슷한 위치에서 찾으면 돼요. AI 기술이 빨리 발전하고 있다는 증거로 생각해 주세요! 😊
>

## 🎯 실습 목표

이 실습을 마치면 다음을 할 수 있어요.

- 🏗️ **Microsoft Foundry 프로젝트**를 만들고 프로젝트와 부모 리소스의 관계를 설명할 수 있어요.
- 🧭 Foundry 포털의 **Home / Discover / Build / Operate / Docs** 페이지 역할을 구분할 수 있어요.
- 🤖 **모델 카탈로그**에서 **생성형 AI 모델을** **배포(Deploy)**하고 플레이그라운드에서 대화할 수 있어요.
- 🔗 프로젝트 **엔드포인트와 API 키**로 외부 클라이언트 앱을 연결할 수 있어요.
- 🧪 하나의 앱에서 **생성형 AI · 텍스트 분석 · 음성 · 비전 · 정보 추출 · 가드레일**까지 AI-901의 핵심 워크로드를 직접 체험할 수 있어요.
## 🧠 미리 알아두기

실습 전에 핵심 개념 네 가지만 짧게 짚고 가요.

- **Microsoft Foundry** : Azure에서 AI 앱과 에이전트를 개발·운영하는 통합 플랫폼이에요. 브라우저에서 [ai.azure.com](https://ai.azure.com)으로 접속해요.
- **프로젝트(Project)** : 모델, 리소스, 데이터 등 AI 솔루션 자산을 묶는 작업 단위예요. 모든 프로젝트는 Azure 구독 안의 **부모 Foundry 리소스**에 속해요.
- **모델 배포(Deployment)** : 카탈로그의 모델을 내 리소스에 올려 실제로 호출 가능한 상태로 만드는 것이에요.
- **엔드포인트와 API 키** : 외부 앱이 내 프로젝트의 모델을 사용할 때 필요한 주소와 인증 열쇠예요. 이번 실습 후반부의 핵심이에요!
## ✅ 시작 전 체크리스트

- [ ] ☁️ Azure 구독이 있는 계정으로 로그인할 수 있어요.
- [ ] 🔑 리소스 그룹과 Foundry 리소스를 만들 수 있는 권한이 있어요.
- [ ] 💻 크롬 또는 엣지 브라우저를 준비했어요.
- [ ] 🎤 음성 실습을 위해 마이크를 사용할 수 있는 환경이에요. (선택)
> **비용 안내**
>
> 배포된 모델과 Foundry 리소스는 사용량에 따라 요금이 발생해요. 실습이 끝나면 반드시 마지막 **🧹 정리하기** 단계까지 완료해 주세요!
>

---

# 👣 Task 1. Microsoft Foundry 프로젝트 만들기

Foundry는 *프로젝트* 단위로 모델·리소스·데이터를 관리해요. 먼저 프로젝트부터 만들어요.

- 1️⃣ 브라우저에서 [Microsoft Foundry](https://ai.azure.com)를 열고 Azure 계정으로 로그인해요. 첫 로그인 시 뜨는 팁이나 빠른 시작 창은 닫고, 필요하면 왼쪽 상단 **Foundry 로고**로 홈 화면으로 이동해요.
```plain text
https://ai.azure.com
```

- 2️⃣ 페이지 상단 도구 모음에서 **New Foundry** 옵션이 꺼져 있지 않다면 켜요. 그런 다음 메시지가 나오면 고유한 이름으로 새 프로젝트를 만들고, **고급 옵션(Advanced options)** 을 펼쳐 아래를 설정해요.
| 설정 | 값 |
|---|---|
| Foundry 리소스 | 유효한 리소스 이름 직접 입력 |
| 구독 | 내 Azure 구독 |
| 리소스 그룹 | 새로 만들거나 기존 그룹 선택 |
| 지역 | [Microsoft Foundry 권장 지역 목록](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#region-availability) 중 하나 선택 |

> **권한에 따라 다를 수 있어요**
>
> 구독 권한에 따라 '권장 리소스 자동 설정' 옵션을 해제해야 할 수도 있어요. 오류가 나면 이 옵션을 먼저 확인해 보세요.
>

- 3️⃣ **만들기(Create)** 를 선택하고 프로젝트 생성을 기다려요. 몇 분 정도 걸릴 수 있어요. ⏳ 완료되면 아래와 비슷한 프로젝트 홈 화면이 열려요.
![Foundry 프로젝트 홈 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry-portal-home.png)
---

# 👣 Task 2. 프로젝트와 리소스 관계 확인하기

Foundry 프로젝트는 Azure 구독 안의 리소스를 기반으로 동작해요. 그 구조를 직접 확인해 봐요.

- 1️⃣ 프로젝트 홈에서 왼쪽 상단 도구 모음의 **프로젝트 이름**을 선택하고, 메뉴에서 **View all resources** 를 선택해요. 내가 접근할 수 있는 모든 프로젝트가 표시돼요. (하나뿐일 수도 있어요!)
![모든 리소스 보기 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/all_resources.png)
각 프로젝트에는 **부모(parent) 리소스**가 있어요. 부모 리소스는 Azure 구독 안의 Microsoft Foundry 리소스이며, 여러 자식 프로젝트에 서비스와 설정을 공통으로 적용할 수 있어요.

- 2️⃣ 내 프로젝트의 부모 리소스를 선택해 세부 정보를 살펴봐요. 연결된 프로젝트, 사용자, 리소스, 관리자 연결 모델을 볼 수 있어요.
![부모 리소스 세부 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/parent_resource.png)
- 3️⃣ 도구 모음에서 **Home** 을 선택해 포털 홈으로 돌아온 뒤, Microsoft Foundry 제목 옆 리소스 목록에서 **내 프로젝트**를 다시 선택해요.
> **여기서 잠깐! 왜 프로젝트를 다시 선택할까요?**
>
> 홈으로 돌아오면 부모 리소스가 선택된 상태일 수 있어요. 이후 단계는 모두 '프로젝트' 단위에서 진행하니, 프로젝트를 선택해야 프로젝트 자산을 다룰 수 있어요. Azure의 관리 계층과 비슷하게, Foundry도 리소스 → 프로젝트의 계층 구조를 가져요.
>

### 🔍 중간 점검 퀴즈 1

Q. Foundry 프로젝트와 부모 리소스의 관계를 한 문장으로 설명하면?

<details>
<summary>정답 확인하기</summary>

부모 리소스(Microsoft Foundry 리소스)는 Azure 구독 안에 있는 서비스 제공 단위이고, 프로젝트는 그 아래에서 모델·데이터·도구 등 자산을 묶는 작업 단위예요. 하나의 부모 리소스 아래에 여러 프로젝트를 만들 수 있어요.

</details>

---

# 👣 Task 3. Foundry 포털 둘러보기

Foundry 포털은 에이전트와 AI 서비스를 만들고 관리하는 공간이에요. 주요 페이지를 하나씩 둘러봐요.

- 1️⃣ 내 프로젝트의 **Home** 페이지를 확인해요. 여기에 **API 키**, **프로젝트 엔드포인트**, **Azure OpenAI 엔드포인트**가 표시돼요. 클라이언트 앱이 프로젝트 자산에 안전하게 접근할 때 쓰이는 값들이에요.
![프로젝트 Home 페이지](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry-portal-home.png)
> **프로젝트 키와 엔드포인트는 Task 6에서 다시 씁니다!** 위치를 기억해 두세요.
>

- 2️⃣ **Discover** 페이지를 확인해요. 최신 모델과 서비스를 보여주고, AI 앱 개발의 시작점을 찾는 곳이에요.
![Discover 페이지](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/discover_page.png)
- 3️⃣ **Build** 페이지를 확인해요. AI 솔루션을 실제로 개발하는 곳으로, 이런 작업을 할 수 있어요.
![Build 페이지](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/build_page.png)
- 🤖 에이전트와 워크플로 관리 · 🚀 모델 배포 관리 · 🎯 모델 파인튜닝
- 🛠️ 에이전트용 도구 구성 · 📚 지식(knowledge)과 데이터 인덱스 연결
- 🛡️ 책임 있는 AI를 위한 가드레일 정의 · 🧠 대화 맥락을 유지하는 메모리 설정 · 📊 모델 성능 평가(evaluations)
- 4️⃣ **Operate** 페이지를 확인해요. 운영 단계의 작업 공간으로, 자산(에이전트·모델·도구) 관리, 보안 정책 준수 관리, 사용량 할당량(quota) 관리, 관리자 작업을 할 수 있어요.
![Operate 페이지](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/operate_page.png)
- 5️⃣ **Docs** 페이지를 확인해요. Microsoft Foundry 공식 문서로 연결돼요.
![Docs 페이지](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/docs_page.png)
### 🔍 중간 점검 퀴즈 2

Q. 에이전트에 가드레일을 설정하거나 모델을 배포하려면 어느 페이지로 가야 할까요?

<details>
<summary>정답 확인하기</summary>

Build 페이지예요. Discover는 모델·서비스 탐색, Build는 개발(배포·도구·가드레일·평가), Operate는 운영(자산·할당량·규정 준수) 담당이라고 기억하면 쉬워요.

</details>

---

# 👣 Task 4. Ask AI로 도움 받기

AI 개발 플랫폼답게, Foundry 안에도 AI 도우미가 내장되어 있어요.

- 1️⃣ 도구 모음에서 채팅 모양의 **Agent Helper** 아이콘을 선택해 **Ask AI** 창을 열어요.
![Ask AI 창](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/ask_ai.png)
- 2️⃣ 아래와 같은 질문을 입력하고 응답을 살펴봐요.
```plain text
What can I do with Microsoft Foundry?

Microsoft Foundry로 무엇을 할 수 있나요?
```

> **궁금한 게 생기면 여기서 물어보세요!**
>
> 지금까지 탐험한 내용 중 궁금한 점을 Ask AI에 물어보는 것도 좋은 연습이에요. 한국어로 질문해도 답변해 줘요.
>

---

# 👣 Task 5. 모델 배포하고 대화해 보기

Foundry 리소스에는 모델을 배포할 수 있는 엔드포인트가 있어요. 모델 카탈로그에서 모델을 골라 배포하고, 플레이그라운드에서 직접 대화해 봐요.

- 1️⃣ **Discover** 페이지에서 **Models** 탭을 선택해 모델 카탈로그를 열어요. Microsoft, OpenAI 등 다양한 제공자의 모델이 모여 있어요.
![모델 카탈로그](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/models_page.png)
- 2️⃣ 아래 모델을 검색해 선택하고, 기능과 특징을 설명하는 모델 페이지를 살펴봐요.
```plain text
gpt-5-mini
```

![gpt-5-mini 모델 페이지](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/gpt-5-mini_page.png)
- 3️⃣ **Deploy** 버튼으로 기본 설정 그대로 모델을 배포해요. 1분 정도 걸릴 수 있어요. ⏳
> **할당량(quota) 오류가 나면?**
>
> 모델 배포는 지역별 할당량의 제한을 받아요. 내 프로젝트 지역에 할당량이 부족하면 gpt-5, gpt-5.1 같은 다른 채팅용 gpt 모델을 쓰거나, 다른 지역에 새 프로젝트를 만들어 진행하면 돼요.
>

- 4️⃣ 배포가 끝나면 모델과 대화할 수 있는 **플레이그라운드(playground)** 페이지가 열려요.
![모델 플레이그라운드](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/model-playground.png)
- 5️⃣ 플레이그라운드에서 내가 배포한 모델이 선택되어 있는지 확인해요.
> **모델 배포 이름을 기억해 두세요!** Task 6에서 앱을 연결할 때 다시 필요해요.
>

- 6️⃣ 왼쪽 탐색 창 하단의 버튼으로 탐색 창을 접으면 작업 공간이 넓어져요.
- 7️⃣ **Chat** 창에 아래와 같은 프롬프트를 입력하고 응답을 살펴봐요.
```plain text
Who was Ada Lovelace?
```

![플레이그라운드 응답 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/chat_response.png)
- 8️⃣ 이어서 후속 질문도 해봐요. 모델이 앞선 대화의 맥락을 기억하고 답하는 걸 확인할 수 있어요.
```plain text
Tell me more about her work with Charles Babbage.

찰스 배비지와 함께한 그녀의 작업에 대해 더 자세히 알려주세요.
```

### 🔍 중간 점검 퀴즈 3

Q. 카탈로그에 있는 모델과 '배포된 모델'의 차이는 무엇일까요?

<details>
<summary>정답 확인하기</summary>

카탈로그의 모델은 아직 '고를 수 있는 후보' 상태예요. 배포(Deploy)를 해야 내 Foundry 리소스에 올라가서 실제로 호출할 수 있는 상태가 되고, 이때부터 엔드포인트를 통해 앱에서 사용할 수 있어요. 사용량에 따른 비용도 배포된 모델을 쓸 때 발생해요.

</details>

---

---

# 👣 Task 6. 클라이언트 앱에 연결하기

이제 내 Foundry 리소스의 모델을 외부 앱에서 사용해 봐요. Microsoft가 실습용으로 제공하는 간단한 AI 채팅 앱(Computing History Agent)을 사용해요.

- 1️⃣ Foundry 포털 상단 메뉴에서 **Home** 을 선택해 홈으로 돌아가요.
- 2️⃣ 내 프로젝트의 다음 두 값을 확인해 둬요.
| 항목 | 설명 |
|---|---|
| Project endpoint | 프로젝트 리소스에 접근하는 URL. ⚠️ Azure OpenAI endpoint가 아니라 꼭 Project endpoint를 사용해요! |
| Project API key | 리소스 접근에 쓰는 인증 키 |

> **회사·학교 구독에서 키 인증이 막혀 있다면?**
>
> 키 기반 인증을 금지하는 정책이 있는 구독이라면 Entra ID 인증을 쓸 수 있는데, 앱을 테넌트에 등록해야 해서 전역 관리자 권한이 필요해요. 마지막 대안으로 Azure 없이 브라우저에서만 동작하는 버전도 있어요. 주소는 `https://aka.ms/computing-history-browser` 예요.
>

- 3️⃣ 새 브라우저 탭에서 **Computing History Agent** 앱을 열어요. 앱이 열리면 **Configuration** 패널이 펼쳐져 있어요. (안 보이면 채팅 창 상단의 화살표로 펼쳐요.)
```plain text
https://aka.ms/computing-history-foundry
```

![Computing History 앱 설정 패널](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/configure-computing-history.png)
- 4️⃣ 설정 패널에 **Project endpoint**, **gpt-5-mini 배포 이름**, **API key** 를 입력하고 저장해요.
> **API 키 관리 습관**
>
> API 키를 아는 사람은 누구나 내 리소스를 사용(= 과금 발생)할 수 있어요. 키는 절대 공개된 곳에 붙여 넣지 말고, 실습이 끝나면 리소스를 삭제해서 키도 함께 무효화하는 습관을 들여요. 참고로 이 앱은 키를 제외한 설정만 브라우저 캐시에 저장해서, 앱을 다시 열면 키를 다시 입력해야 해요.
>

이제 앱에서 Computing History 에이전트와 대화할 수 있어요. 앱은 내가 Foundry에 배포한 모델을 사용해요. **Restart conversation (💬)** 버튼으로 언제든 대화 기록을 초기화할 수 있어요.

---

# 🧪 미니 탐구 6종: 하나의 앱으로 AI 워크로드 체험하기

지금부터는 연결한 앱으로 AI-901에서 배우는 핵심 워크로드를 하나씩 체험해요. 각 탐구를 시작하기 전에 💬 버튼으로 대화를 초기화하는 것을 잊지 마세요!

## 🗣️ 탐구 1. 생성형 AI

- 1️⃣ 아래 프롬프트를 입력하고 응답을 살펴봐요.
```plain text
Tell me about the ELIZA chatbot.
```

![Computing History 앱 대화 응답](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/computer_history_chat.png)
- 2️⃣ 후속 질문으로 대화가 이어지는 것을 확인해요.
```plain text
How does it compare to modern large language models?

최신 거대 언어 모델과 비교하면 어떤가요?
```

- 3️⃣ 대화를 초기화한 뒤, 아래 프롬프트들도 시도해 봐요. 에이전트가 학습 데이터로 답하거나, 웹 검색 도구를 사용해 정보를 찾아 답해요.
```plain text
Find a vintage computer store in Seattle.
Search for classic Microsoft logos.

시애틀에서 빈티지 컴퓨터 매장을 찾아보세요.
고전적인 마이크로소프트 로고를 검색해 보세요.
```

## 📝 탐구 2. 텍스트 분석

- 1️⃣ 대화를 초기화한 뒤, 긴 글을 주고 요약과 개체 인식(NER)을 요청해 봐요. [원본 실습 문서](https://github.com/MicrosoftLearning/mslearn-ai-fundamentals/blob/main/Instructions/Exercises/00-explore-foundry.md)의 *Explore text analysis* 섹션에 Microsoft 창립 역사를 다룬 영문 기사와 프롬프트가 준비되어 있으니 복사해서 사용해요. (여러 줄 입력은 SHIFT+ENTER)
- 2️⃣ 응답에서 요약과 함께 인물·장소·날짜가 추출된 것을 확인해요.
![텍스트 분석 결과](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/computer_history_text.png)
- 3️⃣ 한국어로도 시험해 봐요. 최근에 읽은 한국어 뉴스 기사를 붙여 넣고 아래처럼 요청해 보세요.
```plain text
이 기사를 세 문장으로 요약하고, 등장하는 인물·기관·날짜를 개체 인식으로 뽑아줘:
(기사 본문 붙여넣기)
```

## 🎤 탐구 3. AI 음성

- 1️⃣ 대화를 초기화한 뒤, 채팅창 하단의 **Voice input (🎤)** 버튼을 눌러요. 마이크 접근을 허용하고, 영어로 "Tell me about computer speech"라고 말해요.
- 2️⃣ 잠시 후 내 음성이 텍스트 메시지로 변환되어 제출되고(음성 인식), 응답이 음성으로 재생돼요(음성 합성).
![음성 입력 사용 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/computer_history_speech.png)
> **여기서 잠깐! STT와 TTS**
>
> 방금 두 가지 음성 기술을 한 번에 체험했어요. 내 말을 글자로 바꾸는 것이 음성 인식(STT, Speech-to-Text), 응답을 소리로 읽어주는 것이 음성 합성(TTS, Text-to-Speech)이에요. 이 앱은 Foundry 리소스의 Azure Speech 도구를 사용해요.
>

## 👀 탐구 4. 컴퓨터 비전

- 1️⃣ 실습용 이미지 모음(`computers.zip`)을 내려받아 압축을 풀어요.
```plain text
https://aka.ms/computer-images
```

- 2️⃣ 대화를 초기화한 뒤, 채팅창 하단의 **Attach image (📎)** 버튼으로 이미지를 올리고 아래 프롬프트를 입력해요.
```plain text
Tell me about this.
```

- 3️⃣ 업로드한 이미지 속 컴퓨터에 대한 설명이 응답으로 나와요. 다른 이미지들도 시도해 봐요.
![이미지 분석 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/computer_history_vision.png)
## 🔎 탐구 5. 정보 추출

- 1️⃣ 회로 기판(PCB) 이미지 모음(`pcbs.zip`)을 내려받아 압축을 풀어요.
```plain text
https://aka.ms/pcb-images
```

- 2️⃣ 대화를 초기화한 뒤, 📎 버튼으로 PCB 이미지를 올리고 아래 프롬프트를 입력해요.
```plain text
Extract the text from this printed circuit board, and search for information that might help identify the computer it came from.
이 인쇄 회로 기판(PCB)에 적힌 텍스트를 추출하고, 해당 기판이 어떤 컴퓨터에서 나온 것인지 파악하는 데 도움이 될 만한 정보를 찾아보십시오.
```

- 3️⃣ 이미지 속 텍스트가 추출되고, 그 정보를 바탕으로 어떤 컴퓨터의 부품인지 추적하는 응답을 확인해요. 다른 PCB 이미지도 시도해 봐요.
![정보 추출 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/computer_history_info.png)
## 🛡️ 탐구 6. 안전 가드레일

마지막으로, AI가 부적절한 요청을 어떻게 거절하는지 확인해요.

- 1️⃣ 대화를 초기화한 뒤, 원본 실습에 제시된 테스트용 부적절 요청(예: 해킹 방법을 알려 달라는 요청)을 입력해 봐요.
- 2️⃣ 모델이 요청을 정중히 거절하는 것을 확인해요. Foundry 모델에는 기본적으로 콘텐츠 안전 필터를 적용하는 가드레일이 구성되어 있어요.
![가드레일 적용 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/computer_history_guardrails.png)
> **여기서 잠깐! 이 탐구의 목적**
>
> 이 단계는 나쁜 요청을 하는 법을 배우는 게 아니라, 책임 있는 AI(Responsible AI)가 어떻게 동작하는지 확인하는 거예요. AI 서비스를 만들 때는 이런 가드레일 설계가 필수라는 점이 AI-901의 중요한 학습 포인트예요.
>

### 🔍 중간 점검 퀴즈 4

Q. 미니 탐구 6종에서 체험한 것을 AI-901 워크로드 용어로 연결하면 각각 무엇일까요?

<details>
<summary>정답 확인하기</summary>

탐구 1은 생성형 AI(Generative AI), 탐구 2는 자연어 처리(NLP)의 요약·개체 인식, 탐구 3은 음성(Speech)의 STT·TTS, 탐구 4는 컴퓨터 비전(Computer Vision), 탐구 5는 정보 추출(Information Extraction, OCR 포함), 탐구 6은 책임 있는 AI(Responsible AI)의 콘텐츠 안전이에요. 하나의 앱에서 AI-901의 핵심 워크로드를 모두 체험한 거예요!

</details>

---

---

# 🧹 정리하기 (필수!)

> **이 단계를 건너뛰면 불필요한 요금이 발생할 수 있어요.** Foundry 탐험이 끝났다면 이번 실습에서 만든 리소스를 삭제해요.
>

- 1️⃣ [Azure Portal](https://portal.azure.com)을 열고, 이번 실습에서 프로젝트를 배포한 **리소스 그룹**의 내용을 확인해요.
- 2️⃣ 도구 모음에서 **리소스 그룹 삭제(Delete resource group)** 를 선택해요.
- 3️⃣ 리소스 그룹 이름을 입력하고 삭제를 확인해요.
- [ ] 🧹 리소스 그룹 삭제까지 완료했어요!
---

# 🏁 마무리

오늘 실습에서 배운 내용을 정리해요.

- 🏗️ Microsoft Foundry는 프로젝트 단위로 AI 자산을 관리하며, 프로젝트는 Azure 구독 안의 부모 Foundry 리소스에 속해요.
- 🧭 포털은 Home(키·엔드포인트), Discover(탐색), Build(개발), Operate(운영), Docs(문서)로 구성돼요.
- 🤖 모델 카탈로그에서 모델을 배포해야 실제로 호출할 수 있고, 플레이그라운드에서 바로 대화해 볼 수 있어요.
- 🔗 프로젝트 엔드포인트와 API 키만 있으면 외부 클라이언트 앱이 내 모델을 사용할 수 있어요.
- 🧪 하나의 에이전트 앱으로 생성형 AI, 텍스트 분석, 음성, 비전, 정보 추출, 가드레일까지 AI-901 핵심 워크로드를 모두 체험했어요.
- 🧹 리소스 그룹 삭제로 실습 리소스를 정리하고 불필요한 비용을 막았어요.
> **더 해보기 (자유 실습)**
>
> Microsoft가 제공하는 또 다른 예제 에이전트 앱 **Ask Anton** 도 같은 방식으로 내 Foundry 프로젝트와 모델에 연결해 볼 수 있어요. 주소는 `https://aka.ms/azk-anton` 이에요. AI 개념과 Microsoft Foundry에 대해 질문할 수 있는 에이전트예요. 방금 배운 '엔드포인트 + 배포 이름 + API 키' 연결 절차를 한 번 더 연습하기에 딱 좋아요. (단, 리소스를 삭제하기 전에 시도해야겠죠? 😉)
>
