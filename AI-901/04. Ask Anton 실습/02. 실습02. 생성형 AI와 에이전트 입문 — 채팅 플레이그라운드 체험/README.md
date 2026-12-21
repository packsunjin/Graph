# 실습02. 생성형 AI와 에이전트 입문 — 채팅 플레이그라운드 체험

> **이 실습의 위치: AI-901 과정 → 생성형 AI와 에이전트 입문**
>
> 브라우저에서 바로 동작하는 **Chat Playground**로 생성형 AI 모델과 대화하고, **지시문 → 도구 → 지식**을 하나씩 더해가며 응답이 어떻게 달라지는지 확인해요. 마지막에는 **Model Coder**에서 실제 Python 코드로 모델을 호출해 봐요. 이번에도 **Azure 구독은 필요 없어요!**
>

## 📌 실습 정보

| 항목 | 내용 |
|---|---|
| 실습 주제 | 모델과 대화 · 지시문(시스템 프롬프트) · 웹 검색 도구 · 파일 검색(지식) · 클라이언트 코드 |
| 난이도 | 100 (입문 · 클릭하며 따라 하기) |
| 예상 소요 시간 | 약 15분 |
| 필요 환경 | **Azure 구독 불필요!** 최신 브라우저 + 일정 사양 이상의 PC (아래 표 참고) |
| 실습 앱 | [Chat Playground](https://aka.ms/chat-playground) · [Model Coder](https://aka.ms/model-coder) |
| 실습 데이터 | [pcb_info.txt 다운로드](https://aka.ms/pcb_info) · `https://aka.ms/pcb_info` |
| 원본 실습 | [Explore generative AI and agents (Microsoft Learning)](https://microsoftlearning.github.io/mslearn-ai-concepts/Instructions/exercises/02-generative-ai.html) |

> **화면이 스크린샷과 다를 수 있어요!**
>
> 실습 앱은 계속 업데이트되고 있어서 실제 화면 구성이 이 워크북의 이미지와 조금 다를 수 있어요. 버튼 이름과 흐름은 거의 같으니 비슷한 위치에서 찾으면 돼요. 😊
>

> **프롬프트는 영어로 입력해요!**
>
> 이 실습의 모델은 브라우저에서 돌아가는 작은 모델(SLM)이라 한국어 응답 품질이 좋지 않아요. 아래 코드 블록에는 **영문 프롬프트**와 그 아래에 **한글 번역**을 함께 적어 두었어요. 앱에는 반드시 **영문 부분만 복사해서** 입력하세요.
>

## 🎯 실습 목표

이 실습을 마치면 다음을 할 수 있어요.

- 💬 채팅 플레이그라운드에서 모델과 대화하고 **대화 기록이 문맥으로 쓰이는 방식**을 설명할 수 있어요.
- 🔍 프롬프트를 구체적으로 바꾸면 응답이 어떻게 달라지는지 비교할 수 있어요.
- 📝 **지시문(Instructions · 시스템 프롬프트)** 로 모델의 역할과 말투를 제어할 수 있어요.
- 🌐 **웹 검색 도구**를 추가해 학습 데이터에 없는 최신 정보를 찾게 할 수 있어요.
- 📄 **파일 검색 도구**로 내 문서를 연결해 답변을 그라운딩할 수 있어요.
- 🐍 **OpenAI Responses API** 기반 Python 코드를 직접 수정하고 실행해 볼 수 있어요.
## 🧠 미리 알아두기

실습 전에 핵심 용어를 짧게 짚고 가요.

- **생성형 AI 모델** : 학습한 패턴을 바탕으로 새로운 문장을 만들어내는 모델이에요. 검색처럼 '있는 글을 찾는' 것이 아니라 '새로 쓰는' 것이 핵심이에요.
- **지시문(Instructions)** : 모델의 역할, 답변 범위, 형식, 금지사항을 지정하는 상위 수준의 지시문이에요. *시스템 프롬프트*라고도 불려요.
- **도구(Tool)** : 모델만으로는 하기 어려운 일(웹 검색, 문서 조회 등)을 대신해 주는 기능이에요.
- **지식(Knowledge) · 그라운딩** : 회사 문서처럼 신뢰할 수 있는 자료를 연결해 답변의 근거로 삼게 하는 방식이에요.
- **RAG(검색 증강 생성)** : 문맥을 검색(Retrieve) → 프롬프트를 보강(Augment) → 답변을 생성(Generate)하는 대표적인 생성형 AI 패턴이에요.
## 💻 내 PC 사양 확인하기

이 실습의 두 앱 모두 **모델을 내 컴퓨터에 내려받아 브라우저에서 직접 실행**해요.

| 항목 | 최소 요구 사양 |
|---|---|
| CPU | 64비트 · 8코어 |
| GPU | 있으면 권장 (WebGPU 지원 시 훨씬 빠름) |
| 메모리 | 8GB 이상 (16GB 권장) |
| 저장 공간 | 모델 캐시용 약 300MB ~ 800MB |
| 브라우저 | 최신 Chrome / Edge / Firefox (WASM SIMD 지원) |
| 오디오 | 음성 기능 사용 시 마이크와 스피커 필요 |

> **사양이 부족해도 괜찮아요**
>
> 브라우저가 WebGPU를 지원하면 **Phi-3.5 Mini** 모델이 GPU에서 실행되고, 지원하지 않으면 CPU에서 실행돼요(품질 저하). 그것도 안 되면 모델 없이 **Wikipedia에서 가져온 내용을 반환하는 Basic 모드**로 동작해요. 모델은 **Model** 목록에서 언제든 바꿀 수 있어요.
>

> **앱 안에도 안내가 있어요**
>
> 채팅 영역의 **?** (*About this app*) 아이콘을 누르면 이 앱이 어떻게 동작하는지 더 자세히 볼 수 있어요. 오른쪽 위 ☼ / ☾ 토글로 라이트/다크 테마도 바꿀 수 있어요.
>

## ✅ 시작 전 체크리스트

- [ ] 💻 최신 Chrome 또는 Edge 브라우저를 준비했어요.
- [ ] 🌐 모델(약 300~800MB)을 내려받을 수 있는 네트워크 환경이에요.
- [ ] 📄 `pcb_info.txt` 파일을 내 컴퓨터에 저장할 수 있어요.
- [ ] ⏳ 첫 모델 다운로드에 몇 분 걸릴 수 있다는 점을 알고 있어요.
---

# 👣 Task 1. 모델과 대화하기

먼저 채팅 인터페이스로 생성형 AI 모델에 프롬프트를 보내 봐요.

- 1️⃣ 웹 브라우저에서 아래 주소로 **Chat Playground**를 열어요.
```plain text
https://aka.ms/chat-playground
```

- 2️⃣ 모델이 다운로드되고 초기화될 때까지 기다려요. 준비가 끝나면 아래와 비슷한 화면이 보여요. ⏳
![Chat Playground 초기 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-concepts/main/Instructions/exercises/media/gen-ai-01.png)
> **로딩이 너무 오래 걸린다면**
>
> 취소하고 **Basic** 모드로 시작해도 괜찮아요. 사양이 낮은 PC에서는 오히려 Basic 모드가 더 쾌적할 수 있어요.
>

- 3️⃣ 모델이 준비되면 아래 프롬프트를 입력하고 응답을 살펴봐요. (응답 생성에 시간이 걸릴 수 있어요.)
```plain text
Who was Ada Lovelace?

에이다 러블레이스는 누구였나요?
```

![프롬프트와 응답 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-concepts/main/Instructions/exercises/media/gen-ai-02.png)
- 4️⃣ 이어서 후속 질문을 입력하고 응답을 확인해요.
```plain text
Tell me more about her work with Charles Babbage.

찰스 배비지와 함께한 그녀의 작업에 대해 더 자세히 알려주세요.
```

생성형 AI 채팅 앱은 보통 **이전 대화 기록을 프롬프트에 함께 포함**해요. 그래서 모델은 후속 질문의 "her"가 에이다 러블레이스를 가리킨다고 해석할 수 있어요.

> **Basic 모드에서는 달라요**
>
> 모델이 *None*인 Basic 모드에서는 대화 기록이 유지되지 않아요. 그래서 후속 질문은 "Charles Babbage"라는 키워드로 Wikipedia를 새로 검색한 결과를 보여줘요.
>

- 5️⃣ 채팅 창 오른쪽 위의 **New chat (💬)** 버튼으로 대화를 초기화해요.
- 6️⃣ 같은 주제를 좀 더 **구체적인 프롬프트**로 물어보고 응답을 비교해요.
```plain text
List three facts about Ada Lovelace.

에이다 러블레이스에 대한 세 가지 사실을 나열해 주세요.
```

> **여기서 잠깐! 검색과 생성의 결정적인 차이**
>
> Basic 모드에서는 프롬프트를 바꿔도 응답이 거의 같아요. 키워드로 고정된 문서를 찾아오는 방식이기 때문이죠. 하지만 Phi 모델을 쓰면 **프롬프트가 응답의 형식과 스타일을 바꿔놓아요**. 이것이 LLM의 유연함이에요. 다만 유연한 만큼 *근거 없는 답*을 만들어 낼 수도 있어요. 그래서 뒤에서 도구와 지식을 더해 *그라운딩*해요.
>

### 📝 관찰 기록

- `Who was Ada Lovelace?` 의 응답 형식:
- `List three facts about Ada Lovelace.` 의 응답 형식:
- 두 응답이 달라진 이유는?
### 🔍 중간 점검 퀴즈 1

Q. 후속 질문의 "her"를 모델이 에이다 러블레이스로 이해할 수 있었던 이유는 무엇일까요?

<details>
<summary>정답 확인하기</summary>

채팅 앱이 **이전 대화 기록을 다음 요청에 함께 포함해서 보내기 때문**이에요. 모델 자체가 기억을 가지고 있는 것이 아니라, 매번 대화 전체를 다시 전달받아 문맥을 파악해요. 그래서 대화가 길어지면 컨텍스트 윈도우 한계에 부딪혀요.

</details>

---

# 👣 Task 2. 지시문(Instructions) 지정하기

특정 용도에 맞춰 모델을 쓰려면 **지시문(시스템 프롬프트)** 으로 역할과 형식, 제약을 알려줘야 해요.

- 1️⃣ 채팅 창 오른쪽 위의 **New chat (💬)** 버튼으로 대화를 초기화해요.
- 2️⃣ 왼쪽 패널의 **Instructions** 텍스트 영역에 아래 지시문을 입력해요.
```plain text
You are an expert in the history of computing and AI. You provide succinct and concise responses.

당신은 컴퓨팅과 AI의 역사에 대한 전문가입니다. 간결하고 압축된 답변을 제공합니다.
```

- 3️⃣ 컴퓨팅 역사와 관련된 새 프롬프트를 입력하고 응답을 확인해요.
```plain text
What can you tell me about ELIZA?

ELIZA에 대해 무엇을 알려줄 수 있나요?
```

- 4️⃣ 이어서 후속 질문도 해봐요.
```plain text
How did it compare to modern LLMs?

최신 거대 언어 모델과 비교하면 어떤가요?
```

### 📊 비교 기록

| 구분 | 답변의 길이 · 말투 · 범위 |
|---|---|
| 지시문 입력 전 (Task 1) |  |
| 지시문 입력 후 (Task 2) |  |

### 🔍 중간 점검 퀴즈 2

Q. 지시문(시스템 프롬프트)과 사용자가 입력하는 일반 프롬프트는 어떤 차이가 있을까요?

<details>
<summary>정답 확인하기</summary>

지시문은 대화 전체에 계속 적용되는 **역할과 행동 규칙**을 정해요. 사용자 프롬프트는 매번 달라지는 **구체적인 질문이나 작업**이에요. 같은 질문이라도 지시문이 바뀌면 답변의 범위와 형식이 크게 달라져요.

</details>

---

# 👣 Task 3. 웹 검색 도구 추가하기

지금까지 모델은 **학습한 데이터만으로** 답했어요. 도구를 추가하면 웹의 최신 정보까지 활용할 수 있어요.

- 1️⃣ 왼쪽 패널의 지시문 아래에서 **Tools** 섹션을 펼쳐요.
- 2️⃣ **Add** 드롭다운 목록에서 **Web search**를 선택해요. (*File search*가 아니에요!)
- 3️⃣ 도구를 추가한 뒤 아래 프롬프트를 입력하고 응답을 확인해요. (도시 이름을 내 지역으로 바꿔도 좋아요!)
```plain text
Find a vintage computer store near Seattle

시애틀 근처의 빈티지 컴퓨터 매장을 찾아주세요.
```

![웹 검색 결과 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-concepts/main/Instructions/exercises/media/gen-ai-03.png)
모델이 직접 답하는 대신, **웹을 검색해서** 해당 도시의 매장을 찾아오는 것을 확인할 수 있어요.

---

# 👣 Task 4. 지식(Knowledge) 연결하기

모델의 학습 데이터와 웹 검색만으로도 범용 채팅 에이전트는 충분해요. 하지만 **특정 업무나 회사의 고유 정보**가 필요하다면 지식을 따로 연결해야 해요. 이번에는 빈티지 컴퓨터의 기판(PCB)에 적힌 일련번호 정보를 연결해 봐요.

- 1️⃣ 새 브라우저 탭에서 **PCB Info** 파일을 열어요.
```plain text
https://aka.ms/pcb_info
```

- 2️⃣ **pcb_info.txt** 파일을 내 컴퓨터에 저장해요.
- 3️⃣ Chat Playground 탭으로 돌아와 왼쪽 **Tools** 섹션에서 **File search** 도구를 추가해요. (또는 **Upload files** 선택)
- 4️⃣ **pcb_info.txt** 파일을 업로드해요. 파일을 올리면 대화가 자동으로 초기화돼요.
- 5️⃣ 아래 프롬프트를 입력하고 응답을 확인해요.
```plain text
I have a printed circuit board with the "ASSY 250425" on it. What can you tell me about it?

"ASSY 250425"라고 적힌 인쇄 회로 기판을 가지고 있습니다. 이것에 대해 무엇을 알려줄 수 있나요?
```

![파일 검색 도구 사용 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-concepts/main/Instructions/exercises/media/gen-ai-04.png)
이번에는 응답이 **업로드한 파일의 내용을 근거로** 만들어진 것을 확인할 수 있어요.

- 6️⃣ 프롬프트를 몇 개 더 시도해 봐요.
```plain text
What kind of computer does a PCB with "820-001A" come from?

"820-001A"가 적힌 PCB는 어떤 종류의 컴퓨터에서 나온 것인가요?
```

```plain text
What about "i386"?

"i386"은 어떤가요?
```

파일에 관련 정보가 있으면 모델은 그것을 사용해 답하고, 없으면 자신의 학습 지식을 사용해요.

> **이것이 바로 RAG 패턴이에요**
>
> 이번 실습의 데이터는 아주 작고 모델도 작아서 답변이 부정확할 수 있어요. 하지만 문맥 정보를 **검색(Retrieve)** 하고, 그것으로 프롬프트를 **보강(Augment)** 한 뒤, 답변을 **생성(Generate)** 하는 이 원리 자체는 생성형 AI 앱과 에이전트에서 널리 쓰이는 **검색 증강 생성(RAG)** 패턴이에요.
>

> **실제 현장에서는?**
>
> 이번에는 아주 작은 문서 하나를 썼지만, 실제 AI 에이전트는 대용량 데이터를 보통 **벡터 인덱스(vector index)** 형태로 다뤄요. 기업용 솔루션에서는 Azure AI Search 기반의 **Foundry IQ**로 여러 지식 소스를 한데 모아 관리할 수 있어요. (→ 실습07에서 다뤄요)
>

### 🔍 중간 점검 퀴즈 3

Q. 웹 검색과 파일 검색은 각각 어떤 질문에 더 적합할까요?

<details>
<summary>정답 확인하기</summary>

**웹 검색**은 공개 인터넷의 최신 정보(가게 위치, 오늘의 뉴스, 제품 가격)에 적합해요. **파일 검색**은 회사 규정이나 제품 사양서처럼 외부에 공개되지 않은, 지정한 문서 안에서 근거를 찾는 데 적합해요. 둘을 함께 쓰면 범용성과 정확성을 모두 높일 수 있어요.

</details>

---

# 👣 Task 5. 클라이언트 코드 살펴보기

개발자는 어떻게 모델에 프롬프트를 보내고 응답을 처리할까요? 가장 널리 쓰이는 것이 **OpenAI API의 Python SDK**예요.

- 1️⃣ Chat Playground를 닫고 **Model Coder** 앱을 열어, Python 환경과 모델이 로드될 때까지 기다려요.
```plain text
https://aka.ms/model-coder
```

![Model Coder 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-concepts/main/Instructions/exercises/media/model-coder.png)
이 앱은 OpenAI SDK의 주요 클래스를 담은 Python 라이브러리를 브라우저 안 샌드박스로 제공해요. 즉, **진짜 Python 코드를 작성하고 실행해서** 브라우저의 LLM에 프롬프트를 보낼 수 있어요.

- 2️⃣ 모델이 로드되면 **Simple chat (Responses API)** 템플릿을 선택하고 **Editor** 패널의 코드를 살펴봐요.
- 3️⃣ 코드의 **instructions** 값을 Task 2에서 사용했던 컴퓨팅 역사 지시문으로 바꿔요.
```python
# import namespace
from openai import OpenAI

def main():

    try:
        # Configuration settings 
        endpoint = "https://local/openai"
        key = "key123"
        model_name = "phi"

        # Initialize the OpenAI client
        openai_client = OpenAI(
            base_url=endpoint,
            api_key=key
        )
        
        # Loop until the user wants to quit
        while True:
            input_text = input('\nEnter a prompt (or type "quit" to exit): ')
            if input_text.lower() == "quit":
                print("Goodbye!")
                break
            if len(input_text) == 0:
                print("Please enter a prompt.")
                continue

            # Get a response
            response = openai_client.responses.create(
                        model=model_name,
                        instructions="You are an expert in the history of computing and AI. You provide succinct and concise responses.",
                        input=input_text
            )
            print(response.output_text)
            

    except Exception as ex:
        print(ex)

if __name__ == '__main__':
    main()
```

이 코드는 다음 순서로 동작해요.

1. 엔드포인트와 API 키로 OpenAI 클라이언트를 만들어요.
2. 사용자의 입력을 받아 `responses.create`로 모델에 전달해요. 이때 `instructions`가 지시문이에요.
3. 생성된 답변을 `response.output_text`로 출력해요.
- 4️⃣ 도구 모음의 **▶ (Run code)** 버튼으로 코드를 실행해요. 화면 아래 **Terminal** 패널에서 실행돼요.
- 5️⃣ 프롬프트를 입력하라는 메시지가 나오면 컴퓨팅 역사에 대해 질문해 봐요.
```plain text
Tell me about the Commodore 64

코모도어 64에 대해 알려주세요.
```

```plain text
What can you tell me about the ZX Spectrum?

ZX 스펙트럼에 대해 무엇을 알려줄 수 있나요?
```

```plain text
Who was Grace Hopper?

그레이스 호퍼는 누구였나요?
```

```plain text
What was Alan Turing's contribution to AI?

앨런 튜링이 AI에 기여한 것은 무엇인가요?
```

![Model Coder 코드 실행 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-concepts/main/Instructions/exercises/media/model-coder-response.png)
- 6️⃣ 다 해보았다면 `quit`을 입력해 종료해요.
> **응답이 느릴 수 있어요**
>
> 브라우저에서 Python 코드를 해석하면서 언어 모델까지 돌리기 때문에 응답 생성에 시간이 걸려요. 사양이 낮은 PC에서는 오류가 날 수도 있어요.
>

> **시간이 남는다면**
>
> Model Coder의 다른 코드 예제도 살펴보세요. 예전부터 널리 쓰이는 **ChatCompletions API** 예제는 물론, 대화 기록 관리, **스트리밍(streaming)**, **비동기 처리** 등 체감 속도를 높이는 기법도 들어 있어요.
>

### 🔍 중간 점검 퀴즈 4

Q. 코드에서 플레이그라운드의 **Instructions** 입력란에 해당하는 부분은 어디일까요?

<details>
<summary>정답 확인하기</summary>

`responses.create()`의 `instructions` **매개변수**예요. 즉 플레이그라운드에서 마우스로 설정했던 것을, 코드에서는 매개변수로 전달해요. 사용자의 질문은 `input` 매개변수로 들어가요.

</details>

---

# 🧩 미니 챌린지

기본 실습을 마쳤다면 아래 중 하나를 골라 도전해 보세요.

- 🎭 지시문을 `친절한 박물관 도슨트`로 바꾸고 답변의 말투 변화를 비교해요.
- 📏 "반드시 세 문장 이내로 답하라"는 규칙을 지시문에 추가해 보세요.
- 🔍 웹 검색 도구를 끌 때와 켰을 때 같은 질문을 해보고 답변을 비교해요.
- 📄 `pcb_info.txt`를 메모장으로 열어 내용을 확인하고, **파일에 없는 일련번호**를 물었을 때 모델이 어떻게 반응하는지 관찰해요.
- 🐍 Model Coder에서 `instructions`를 빈 문자열로 두고 실행해 답변이 어떻게 달라지는지 확인해요.
# ✅ 완료 체크리스트

- [ ] Chat Playground를 열고 모델과 대화했어요.
- [ ] 후속 질문으로 대화 문맥이 유지되는 것을 확인했어요.
- [ ] 구체적인 프롬프트로 응답 형식이 달라지는 것을 비교했어요.
- [ ] 지시문(시스템 프롬프트)을 설정했어요.
- [ ] 웹 검색 도구를 추가해 최신 정보를 받았어요.
- [ ] `pcb_info.txt`를 업로드해 파일 검색 도구를 연결했어요.
- [ ] Model Coder에서 Python 코드를 수정하고 실행했어요.
# 💬 학습 회고

1. 지시문을 넣기 전과 후의 답변은 구체적으로 어떻게 달랐나요?
2. 도구(웹 검색)와 지식(파일 검색)은 각각 어떤 문제를 해결해 줬나요?
3. 그라운딩을 해도 답변이 틀릴 수 있는 이유는 무엇일까요?
4. 내 업무나 학과 공부에 이 방식을 적용한다면, 어떤 문서를 지식으로 연결하고 싶나요?
5. 플레이그라운드에서 마우스로 하던 설정이 코드에서는 어떻게 표현되었나요?
# 🏁 마무리

오늘 실습에서 배운 내용을 정리해요.

- 💬 생성형 AI 채팅 앱은 이전 대화 기록을 프롬프트에 함께 보내 **문맥을 유지**해요.
- 🔍 검색은 고정된 문서를 찾아오지만, 생성형 AI는 프롬프트에 따라 **매번 다른 답을 만들어** 내요.
- 📝 **지시문(시스템 프롬프트)** 은 모델의 역할·범위·형식을 정해 답변을 크게 바꿔요.
- 🌐 **도구**는 모델이 못 하는 일(웹 검색 등)을 대신해 주고, 📄 **지식(파일)** 은 답변을 근거 있게 만들어줘요.
- 🔁 '검색 → 보강 → 생성'의 흐름이 바로 **RAG 패턴**이에요.
- 🐍 개발자는 **OpenAI Responses API**로 같은 일을 코드에서 수행해요. `instructions`는 지시문, `input`은 사용자 프롬프트예요.
> **다음 단계**
>
> 이번에 사용한 인터페이스와 기법은 **Microsoft Foundry 포털**과 거의 동일해요. 다음 실습 **실습02-2. 생성형 AI와 에이전트 시작하기**에서는 같은 작업을 Azure 클라우드의 진짜 Foundry 프로젝트에서 해봐요. 대규모 모델의 응답 품질 차이도 직접 느낄 수 있어요! 🚀
>
