# 실습03. 자연어 처리(NLP) 개념 소개 — 텍스트 분석 체험

> **이 실습의 위치: AI-901 과정 → 자연어 처리(NLP) 개념 소개**
>
> 브라우저에서 동작하는 두 가지 앱으로 **생성형 AI의 텍스트 요약**과 **전용 언어 분석 도구**(언어 감지 · 개인정보 추출)를 비교 체험해요. 같은 NLP 작업이라도 **어떤 도구를 쓰느냐에 따라 결과의 성격이 달라진다**는 것이 핵심이에요. 이번에도 **Azure 구독은 필요 없어요!**
>

## 📌 실습 정보

| 항목 | 내용 |
|---|---|
| 실습 주제 | 텍스트 요약 · 언어 감지(Language detection) · 개인정보(PII) 추출 |
| 난이도 | 100 (입문 · 클릭하며 따라 하기) |
| 예상 소요 시간 | 약 15분 |
| 필요 환경 | **Azure 구독 불필요!** 최신 브라우저 + 일정 사양 이상의 PC (아래 표 참고) |
| 실습 앱 | [Chat Playground](https://aka.ms/chat-playground) · [Language Playground](https://aka.ms/language-app) |
| 원본 실습 | [Explore AI text analysis (Microsoft Learning)](https://microsoftlearning.github.io/mslearn-ai-concepts/Instructions/exercises/03-language.html) |

> **화면이 스크린샷과 다를 수 있어요!**
>
> 실습 앱은 계속 업데이트되고 있어서 실제 화면 구성이 이 워크북의 이미지와 조금 다를 수 있어요. 버튼 이름과 흐름은 거의 같으니 비슷한 위치에서 찾으면 돼요. 😊
>

> **프롬프트와 분석 대상 텍스트는 영문이에요!**
>
> 이 실습의 모델은 브라우저에서 돌아가는 작은 모델(SLM)이라 한국어 처리 품질이 좋지 않아요. 아래 코드 블록에는 **영문 원문**과 그 아래에 **한글 번역**을 함께 적어 두었어요. 앱에는 반드시 **영문 부분만 복사해서** 입력하세요.
>

## 🎯 실습 목표

이 실습을 마치면 다음을 할 수 있어요.

- 📄 생성형 AI 모델에 지시문을 주어 **긴 글을 요약**할 수 있어요.
- ⚖️ **범용 생성형 AI 모델**과 **전용 언어 분석 도구**의 차이를 설명할 수 있어요.
- 🌍 여러 언어가 섞인 상황에서 **언어 감지(Language detection)** 가 왜 첫 단계인지 말할 수 있어요.
- 🔒 텍스트에서 **개인정보(PII)** 를 찾아내고 왜 이 작업이 필요한지 설명할 수 있어요.
- ⚠️ 작은 모델과 패턴 매칭 방식의 **한계(오탐·미탐)** 를 인식할 수 있어요.
## 🧠 미리 알아두기

실습 전에 핵심 용어를 짧게 짚고 가요.

- **NLP(자연어 처리)** : 사람의 말과 글을 컴퓨터가 이해하고 처리하도록 하는 AI 분야예요. 요약, 번역, 감정 분석, 개체 인식 등이 모두 여기에 속해요.
- **요약(Summarization)** : 긴 글의 핵심만 추려 짧게 만드는 작업이에요. 생성형 AI가 특히 잘하는 일이에요.
- **언어 감지(Language detection)** : 이 글이 어떤 언어로 쓰였는지 판별하는 작업이에요. 여러 언어가 섞인 서비스에서 **가장 먼저** 수행돼요.
- **PII(개인 식별 정보)** : 이름, 주소, 전화번호, 이메일처럼 개인을 특정할 수 있는 정보예요. 개인정보보호 규정 준수를 위해 찾아내고 가리는(redaction) 작업이 필요해요.
- **전용 도구 vs 범용 모델** : 범용 LLM은 유연하지만 결과가 매번 조금씩 달라요. 전용 분석 도구는 **예측 가능하고 일관된 결과**를 내는 장점이 있어요.
## 💻 내 PC 사양 확인하기

이 실습의 두 앱 모두 **모델을 내 컴퓨터에 내려받아 브라우저에서 직접 실행**해요.

| 항목 | 최소 요구 사양 |
|---|---|
| CPU | 64비트 · 8코어 |
| GPU | 있으면 권장 (WebGPU 지원 시 훨씬 빠름) |
| 메모리 | 8GB 이상 (16GB 권장) |
| 저장 공간 | 모델 캐시용 약 300MB ~ 800MB |
| 브라우저 | 최신 Chrome / Edge / Firefox (WASM SIMD 지원) |

> **사양이 부족해도 괜찮아요**
>
> WebGPU를 지원하면 **Phi-3.5 Mini** 모델이 GPU에서, 지원하지 않으면 CPU에서 실행돼요(품질 저하). 그것도 안 되면 **Basic 모드**로 동작해요. Chat Playground의 Basic 모드는 Wikipedia 내용을 반환하고, Language Playground의 Basic 모드는 **통계적 분석과 정규식 패턴 매칭**으로 언어 감지와 PII 추출을 수행해요.
>

## ✅ 시작 전 체크리스트

- [ ] 💻 최신 Chrome 또는 Edge 브라우저를 준비했어요.
- [ ] 🌐 모델(약 300~800MB)을 내려받을 수 있는 네트워크 환경이에요.
- [ ] ⏳ 첫 모델 다운로드에 몇 분 걸릴 수 있다는 점을 알고 있어요.
---

# 👣 Task 1. 생성형 AI 모델로 텍스트 요약하기

먼저 채팅 인터페이스로, 대표적인 텍스트 분석 작업인 **요약**을 시켜 봐요.

- 1️⃣ 웹 브라우저에서 아래 주소로 **Chat Playground**를 열고 모델이 준비될 때까지 기다려요.
```plain text
https://aka.ms/chat-playground
```

> **로딩이 너무 오래 걸린다면**
>
> 취소하고 **Basic** 모드로 시작해도 괜찮아요. 다만 요약은 생성 작업이라 Basic 모드에서는 제대로 동작하지 않으니, 가능하면 Phi 모델로 진행해 보세요.
>

- 2️⃣ 왼쪽 패널의 **Instructions**를 아래 지시문으로 바꿔요.
```plain text
You are an AI assistant that analyzes and summarizes text.

당신은 텍스트를 분석하고 요약하는 AI 비서입니다.
```

이제 1980년대에 출시된 가정용 컴퓨터를 리뷰한, 오래된 컴퓨터 전문지 기사를 찾았다고 가정해 봐요.

- 3️⃣ 아래 프롬프트를 입력해요. 줄바꿈은 **CTRL+ENTER**로 할 수 있어요.
```plain text
Summarize this review as a single short paragraph:

Commodore 64: A Strong Contender in the Home Computer Market

Commodore's long-awaited Commodore 64 has finally arrived on dealers' shelves, and first impressions suggest that the company may have another substantial success on its hands. Priced aggressively and boasting a full 64K of RAM, the machine offers specifications that would have seemed remarkable in a home computer only a short time ago. Its colourful graphics and impressive sound capabilities place it among the most capable entertainment-oriented systems currently available.

Particularly noteworthy is the SID sound generator, which produces effects and musical output far beyond what users have come to expect from machines in this price bracket. Software houses are already expressing strong interest in the platform, and the combination of advanced graphics and sound should make the Commodore 64 an attractive proposition for both game developers and serious hobbyists alike.

The machine is not without its shortcomings, however. The keyboard, while serviceable, lacks the solid feel of some competing systems, and Commodore's documentation will do little to reassure newcomers to computing. Furthermore, prospective purchasers may wish to consider the total cost of ownership, as disk drives and other peripherals remain relatively expensive. Nevertheless, the Commodore 64 enters the market as one of the most compelling home computers currently available and is likely to be a significant force in the months ahead.

이 리뷰를 한 단락으로 요약하세요:

코모도어 64: 가정용 컴퓨터 시장의 강력한 경쟁자

코모도어에서 오랫동안 기다려온 코모도어 64가 드디어 출시되었고, 첫인상으로는 회사가 또 한 번 상당한 성공을 거둘 것으로 예상됩니다. 공격적인 가격과 64KB의 대용량 RAM을 자랑하는 이 제품은 불과 얼마 전까지만 해도 가정용 컴퓨터에서는 보기 드문 사양을 제공합니다. 화려한 그래픽과 뛰어난 사운드 성능은 현재 시판되는 가장 강력한 엔터테인먼트 시스템 중 하나로 자리매김하게 합니다.

특히 주목할 만한 것은 SID 사운드 생성기로, 이 가격대의 컴퓨터에서 기대치를 훨씬 뛰어넘는 효과음과 음악 출력을 제공합니다. 소프트웨어 개발사들은 이미 이 플랫폼에 큰 관심을 보이고 있으며, 고급 그래픽과 사운드의 조합은 게임 개발자와 진지한 취미 사용자 모두에게 코모도어 64를 매력적인 제품으로 만들 것입니다.

하지만 이 제품에도 단점이 없는 것은 아닙니다. 키보드는 쓸만하긴 하지만, 경쟁 제품들에 비해 견고한 느낌이 부족하고, 코모도어의 설명서는 컴퓨터 초보자들에게는 그다지 도움이 되지 않을 것입니다. 게다가 디스크 드라이브와 기타 주변기기 가격이 여전히 상대적으로 비싸기 때문에 구매를 고려하는 사람들은 총 소유 비용을 고려해야 할 수도 있습니다. 그럼에도 불구하고 코모도어 64는 현재 시판되는 가정용 컴퓨터 중 가장 매력적인 제품 중 하나로 시장에 등장했으며, 앞으로 몇 달 동안 상당한 영향력을 행사할 것으로 예상됩니다.
```

> **위 지시문의 한글 뜻**
>
> "이 리뷰를 한 개의 짧은 문단으로 요약해 주세요." 이어지는 본문은 1982년 코모도어 64 출시 당시의 컴퓨터 잡지 리뷰 형식이에요. 64K RAM과 SID 사운드 칩을 호평하고, 키보드 감촉·설명서·주변기기 가격을 단점으로 지적하는 내용이에요.
>

- 4️⃣ 모델이 기사를 한 문단으로 요약해 주는 것을 확인해요.
![텍스트 요약 결과 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-concepts/main/Instructions/exercises/media/text-03.png)
### 📝 관찰 기록

- 요약문에 포함된 **장점**:
- 요약문에 포함된 **단점**:
- 원문에는 있지만 요약에서 빠진 내용:
> **여기서 잠깐! 요약은 '고르기'가 아니라 '다시 쓰기'예요**
>
> 생성형 AI의 요약은 원문에서 문장을 오려 붙이는 것이 아니라, 내용을 이해하고 **새 문장으로 다시 씁니다**. 그래서 자연스럽지만, 원문에 없는 내용을 슬쩍 끼워 넣을 위험도 있어요. 요약 결과는 항상 원문과 대조해 확인하세요.
>

### 🔍 중간 점검 퀴즈 1

Q. 같은 기사를 두 번 요약하면 결과가 똑같이 나올까요?

<details>
<summary>정답 확인하기</summary>

대부분 **조금씩 달라져요**. 생성형 AI는 매번 새로 문장을 만들어내기 때문이에요. 이런 유연함은 장점이지만, 매번 동일한 형식의 결과가 필요한 업무(예: 자동 분류, 데이터 추출)에서는 오히려 단점이 될 수 있어요. 그래서 다음 Task에서는 **전용 분석 도구**를 사용해 봐요.

</details>

---

# 👣 Task 2. 전용 언어 분석 도구 사용하기

범용 LLM도 텍스트 분석을 잘하지만, 때로는 **더 예측 가능한 결과**를 내는 전용 도구가 필요해요.

- 1️⃣ Chat Playground를 닫고 아래 주소로 **Language Playground**를 열어요.
```plain text
https://aka.ms/language-app
```

- 2️⃣ 모델이 준비될 때까지 기다려요. ⏳
> **Language Playground의 동작 방식**
>
> Chat Playground와 같은 Phi-3.5 Mini 모델을 사용하고, 대체 수단으로 **Basic 모드**를 제공해요. Basic 모드에서는 모델 대신 **통계적 텍스트 분석 기법**으로 언어 감지와 PII 가리기(redaction)를 수행해요. 오른쪽 위 ☼ / ☾ 토글로 라이트/다크 테마를 바꿀 수 있어요.
>

## 🌍 2-1. 언어 감지하기

텍스트가 여러 언어 중 하나일 수 있는 상황에서는, **가장 먼저 주 언어를 판별**해야 적절한 모델이나 에이전트로 보낼 수 있어요.

- 1️⃣ **Language detection** 분석기가 선택되어 있는지 확인해요.
- 2️⃣ **Input text** 목록에서 제공된 샘플 문서 중 하나를 선택하고, **Detect** 버튼으로 언어를 감지해요.
![언어 감지 결과 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-concepts/main/Instructions/exercises/media/text-04.png)
- 3️⃣ 결과를 확인한 뒤 **Edit** 버튼으로 입력 텍스트를 다시 편집 가능하게 만들어요. 이제 다른 샘플을 고르거나, 직접 입력하거나, 텍스트 파일을 업로드할 수 있어요.
- 4️⃣ 빈티지 컴퓨터를 발견했는데 본체에 아래와 같은 라벨이 붙어 있다고 상상해 봐요. 이 텍스트를 입력하고 어떤 언어인지 감지해요.
```plain text
CPC 464
Art.-Nr.: 31020
Serien-Nr.: 464-87-041256
220–240 V ~ 50 Hz
40 W
Hergestellt in Korea
SCHNEIDER RUNDFUNKWERKE AG
Türkheim/Unterallgäu
Bundesrepublik Deutschland
```

> **위 라벨의 한글 뜻**
>
> "CPC 464 / 품번 31020 / 일련번호 464-87-041256 / 220~240V ~ 50Hz / 40W / **한국에서 제조** / 슈나이더 룬트풍크베르케 주식회사 / 튀르크하임(운터알고이) / **독일 연방 공화국**" — 즉 독일어 라벨이에요. 재미있게도 "Hergestellt in Korea(한국에서 제조)"라는 문구가 들어 있지만, 그렇다고 언어가 한국어가 되는 것은 아니죠!
>

- 5️⃣ 직접 만든 문장으로도 실험해 봐요. 이 앱은 아래 언어들의 감지를 지원해요.
| 지원 언어 |
|---|
| 영어 · 프랑스어 · 스페인어 · 포르투갈어 · 독일어 · 이탈리아어 · 중국어(간체) · 일본어 · 힌디어 · 아랍어 · 러시아어 |

> **모르는 언어로 문장을 만들고 싶다면**
>
> [Bing Translator](https://www.bing.com/translator)(`https://www.bing.com/translator`)로 한국어 문장을 번역해 붙여 넣어 보세요. 목록에 **한국어가 없다**는 점도 확인해 보세요. 한국어를 입력하면 어떤 결과가 나오나요? 🤔
>

### 🔍 중간 점검 퀴즈 2

Q. 여러 나라의 고객 문의를 처리하는 AI 시스템에서, 왜 언어 감지를 가장 먼저 수행할까요?

<details>
<summary>정답 확인하기</summary>

감지한 언어에 따라 **가장 적합한 모델이나 에이전트, 담당 부서로 텍스트를 보내야(라우팅) 하기 때문**이에요. 언어를 모른 채 분석을 시작하면 엉뚱한 모델이 처리해 정확도가 크게 떨어져요. 언어 감지는 NLP 워크플로의 '교통정리' 역할을 해요.

</details>

## 🔒 2-2. 텍스트에서 개인정보(PII) 찾기

개인정보보호 정책과 법규를 지키려면, 이름·주소·전화번호·이메일 같은 **개인 식별 정보(PII)** 를 찾아내고 가려야 해요.

- 1️⃣ Language Playground에서 **Text PII extraction** 분석기를 선택해요.
- 2️⃣ **Input text** 목록에서 샘플 문서 중 하나를 선택하고, **Detect** 버튼으로 PII를 감지해요.
![PII 감지 결과 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-concepts/main/Instructions/exercises/media/text-05.png)
- 3️⃣ 결과를 확인한 뒤 **Edit** 버튼으로 다시 편집 가능하게 만들어요.
- 4️⃣ 구매한 빈티지 컴퓨터 상자에서 아래 영수증을 발견했다고 상상해 봐요. 이 텍스트를 입력하고 어떤 개인정보가 들어 있는지 확인해요.
```plain text
Tailspin Toys Ltd
Invoice
14 September 1984

Customer:
  Margaret Ellis
  128 High Street, Reading, Berkshire RG1 2AB
  Telephone: 021 685 4215

Item: ZX Spectrum 48K home computer (includes power supply, RF lead, and user manual)
Price: £79.00
Payment received:  £79.00
```

> **위 영수증의 한글 뜻**
>
> "테일스핀 토이즈 주식회사 / 청구서 / 1984년 9월 14일 / 고객: 마거릿 엘리스, 버크셔주 레딩 하이스트리트 128번지 RG1 2AB, 전화: 021 685 4215 / 품목: ZX 스펙트럼 48K 가정용 컴퓨터(전원 어댑터·RF 케이블·사용 설명서 포함) / 가격: 79파운드 / 수령 금액: 79파운드"
>

- 5️⃣ 직접 만든 문장으로도 실험해 봐요. 이 앱은 아래 유형의 PII 감지를 지원해요.
| PII 유형 | 예시 |
|---|---|
| 사람 이름 | Margaret Ellis |
| 이메일 주소 | [someone@example.com](mailto:someone@example.com) |
| 전화번호 | 021 685 4215 |
| 도로명 주소 | 128 High Street, Reading |

> **이 앱은 프로덕션용이 아니에요**
>
> Language Playground는 생성형 AI, 통계 분석, 정규식 패턴 매칭을 섞어 PII 후보를 찾아요. 실제 서비스용 도구가 아니라서 **오탐(개인정보가 아닌데 잡아냄)** 과 **미탐(개인정보인데 놓침)** 이 발생할 수 있어요. 특히 패턴 매칭 모드에서 더 그래요. 직접 확인해 보세요!
>

### 🔍 중간 점검 퀴즈 3

Q. 위 영수증에서 PII로 볼 수 있는 항목은 무엇이고, PII가 아닌 항목은 무엇일까요?

<details>
<summary>정답 확인하기</summary>

**PII:** 고객 이름(Margaret Ellis), 도로명 주소(128 High Street, Reading, Berkshire RG1 2AB), 전화번호(021 685 4215). **PII가 아닌 것:** 회사명(Tailspin Toys Ltd), 날짜, 품목명(ZX Spectrum 48K), 금액(£79.00). 개인을 **특정할 수 있는지**가 기준이에요.

</details>

---

# 🧩 미니 챌린지

기본 실습을 마쳤다면 아래 중 하나를 골라 도전해 보세요.

- 📏 지시문에 "세 개의 불릿으로 요약하라"를 추가하고, 문단 요약과 결과를 비교해요.
- 🔁 같은 기사를 **세 번** 요약해 결과가 얼마나 달라지는지 기록해요.
- 🌏 Bing Translator로 만든 여러 언어 문장을 넣어 **어떤 언어에서 잘 틀리는지** 찾아봐요.
- 🧪 지원 목록에 없는 언어(예: 한국어, 태국어)를 입력하면 어떤 결과가 나오는지 확인해요.
- 🕵️ PII 감지에서 **일부러 헷갈리게** 만들어 봐요. (예: 이름처럼 보이는 제품명, 전화번호처럼 보이는 일련번호)
- 🔐 감지된 PII를 실제로 가린다면 어떤 형태가 좋을지(`***`, `[NAME]`, 해시 등) 생각해 봐요.
# ✅ 완료 체크리스트

- [ ] Chat Playground에서 지시문을 설정하고 기사를 요약했어요.
- [ ] 요약 결과를 원문과 대조해 확인했어요.
- [ ] Language Playground를 열고 샘플로 언어 감지를 실행했어요.
- [ ] 독일어 라벨 텍스트의 언어를 감지했어요.
- [ ] 샘플로 PII 추출을 실행했어요.
- [ ] 영수증 텍스트에서 개인정보를 찾아냈어요.
- [ ] 오탐과 미탐 사례를 하나 이상 관찰했어요.
# 💬 학습 회고

1. 요약을 생성형 AI에게 맡길 때 가장 주의해야 할 점은 무엇인가요?
2. 범용 LLM 대신 전용 언어 분석 도구를 써야 하는 상황은 어떤 경우일까요?
3. 언어 감지가 틀리면 그 뒤 단계에는 어떤 문제가 생길까요?
4. 내 업무에서 PII를 자동으로 가려야 하는 문서에는 어떤 것이 있을까요?
5. PII 감지의 오탐과 미탐 중, 어느 쪽이 더 위험할까요? 상황에 따라 답이 달라지나요?
# 🏁 마무리

오늘 실습에서 배운 내용을 정리해요.

- 📄 생성형 AI 모델은 지시문 하나로 **요약** 같은 텍스트 분석 작업을 유연하게 수행해요.
- ⚖️ 하지만 매번 결과가 조금씩 달라지므로, **일관성이 중요한 작업**에는 전용 분석 도구가 더 적합해요.
- 🌍 **언어 감지**는 다국어 NLP 워크플로의 첫 단계로, 이후 처리를 어디로 보낼지 정해줘요.
- 🔒 **PII 추출**은 개인정보보호 규정 준수를 위해 이름·주소·전화번호·이메일 등을 찾아내는 작업이에요.
- ⚠️ 이번에 쓴 작은 모델과 패턴 매칭 방식은 **오탐과 미탐**이 있어요. 실제 서비스에는 부적합해요.
> **다음 단계**
>
> 대규모로 고품질 언어 분석을 하려면 클라우드 AI 플랫폼인 **Microsoft Foundry**가 필요해요. Foundry에는 언어 처리에 뛰어난 다양한 생성형 AI 모델은 물론, 일반적인 텍스트 분석 작업을 위한 전용 API를 제공하는 **Azure Language** 서비스도 있어요. 다음 실습 **실습03-2. Microsoft Foundry 텍스트 분석 시작하기**에서 직접 사용해 봐요! 🚀
>
