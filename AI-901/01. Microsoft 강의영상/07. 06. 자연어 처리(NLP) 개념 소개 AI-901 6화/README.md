# 06. 자연어 처리(NLP) 개념 소개 | AI-901 | 6화

> **06. 자연어 처리(NLP) 개념 소개 | AI-901 | 제6화**
>
> 이번 영상에서는 **컴퓨터가 사람이 쓴 글에서 의미를 찾는 방법**을 배웁니다.
>
> Key Term, NER, Sentiment, TF-IDF 같은 용어가 많아 보이지만 공식을 외우려 하지 마세요. **“같은 글도 무엇을 알고 싶은지에 따라 다른 NLP 작업을 쓴다”** 이 흐름만 잡으면 됩니다.
>

## 🤔 영상을 보기 전에 생각해 보기

상품을 사려고 리뷰를 열었는데 리뷰가 1,000개가 넘는다고 생각해 보세요.

우리가 정말 알고 싶은 것은 모든 문장을 읽는 것이 아니라 다음과 같은 내용일 수 있습니다.

- 사람들이 전반적으로 만족했을까요?
- 반복해서 언급되는 핵심 내용은 무엇일까요?
- 특정 사람·회사·장소·날짜가 등장하나요?
- 이 글은 어떤 종류의 내용인가요?
- 긴 내용을 짧게 요약하면 무엇인가요?
> **이번 영상의 핵심 질문**
>
> “AI는 많은 텍스트를 어떻게 읽고, 핵심 내용·사람·장소·감정·분류·요약 같은 정보를 찾아낼까요?”
>

---

## 🎯 이번 시간의 목표

영상을 다 보고 나면 아래 내용을 내 말로 설명할 수 있게 됩니다.

- **NLP(Natural Language Processing)**가 무엇인지 쉽게 설명할 수 있다.
- Key Term Extraction, NER, Sentiment Analysis, Text Classification, Summarization의 차이를 구분할 수 있다.
- 텍스트 분석 전에 Tokenization, Normalization, Stop Word Removal, Stemming/Lemmatization, POS Tagging이 왜 필요한지 이해한다.
- TF, TF-IDF, Bag of Words, TextRank가 **단어나 문장의 빈도·관계**를 이용하는 전통적인 분석 방법이라는 것을 이해한다.
- 현대 언어 모델이 Vector와 Embedding을 이용해 **단어의 의미와 문맥 관계**를 표현한다는 것을 설명할 수 있다.
- 데모에서 Sentiment, NER, Summarization, Language Detection, PII Detection이 어떻게 사용되는지 설명할 수 있다.
---

## 🕒 영상과 함께 따라가기

| 영상 구간 | 영상에서 배우는 내용 | 내가 이해할 포인트 |
|---|---|---|
| 0:07 ~ 1:33 | 수많은 리뷰를 AI가 분석하는 이유 | 많은 글을 사람이 모두 읽지 않아도 AI가 핵심과 감정을 분석할 수 있다. |
| 1:34 ~ 6:40 | NLP와 대표적인 텍스트 분석 작업 | 같은 문장도 Key Term·NER·Sentiment·Classification·Summarization처럼 목적에 따라 다르게 분석한다. |
| 6:41 ~ 10:46 | Text Pre-processing | 컴퓨터가 분석하기 쉽도록 텍스트를 나누고 정리한다. |
| 10:47 ~ 16:38 | 통계적 텍스트 분석과 의미 기반 모델 | 전통적 방법은 단어 빈도를 중심으로 보고, 현대 모델은 의미와 문맥 관계를 함께 본다. |
| 16:39 ~ 22:36 | Text Analytics 데모 | 감성 분석·NER·요약을 실제 텍스트에 적용한다. |
| 22:37 ~ 25:28 | Language Detection과 PII Detection | 언어를 식별하고 이름·이메일·전화번호·주소 같은 개인정보를 찾아낼 수 있다. |
| 25:31 ~ 끝 | 세션 정리 | NLP는 전처리·분석 작업·현대 언어 모델을 함께 활용해 사람의 텍스트를 이해한다. |

---

## 🗣️ 1. NLP가 하는 일

**Natural Language Processing(NLP, 자연어 처리)**는 컴퓨터가 **사람이 사용하는 언어, 특히 텍스트의 의미와 구조를 분석하고 필요한 정보를 추출하도록 하는 기술**입니다.

사람은 글을 보면 자연스럽게 의미를 이해하지만, 컴퓨터에게는 그 과정이 자동으로 일어나지 않습니다. NLP는 컴퓨터가 글을 분석할 수 있도록 도와줍니다.

> **초보자라면 이렇게 기억하세요.**
>
> NLP = “사람이 쓰는 글을 컴퓨터가 이해하고 분석하도록 만드는 기술”
>

### 영상 속 예문으로 이해하기

영상에서는 문장 하나를 여러 방법으로 분석해 봅니다.

> Alex와 나는 Microsoft AI conference에 참석했고, 장소는 Las Vegas, 날짜는 September 21st였으며 AI 기술이 매우 흥미로웠다.

이 문장 하나에서도 서로 다른 정보를 얻을 수 있습니다.

---

## 🧩 2. 같은 글도 목적에 따라 분석 방법이 달라집니다

| NLP 작업 | 알고 싶은 것 | 영상 속 예시 |
|---|---|---|
| **Key Term Extraction** | 가장 중요한 단어나 표현은 무엇인가? | Microsoft AI conference, AI technology, latest technology |
| **Named Entity Recognition (NER)** | 사람·조직·행사·장소·날짜는 무엇인가? | Alex, Microsoft, AI conference, Las Vegas, September 21st |
| **Sentiment Analysis** | 글의 감정이나 태도는 어떤가? | amazing, very exciting → Positive |
| **Text Classification** | 이 글은 어떤 범주에 속하는가? | Technology, AI, Innovation, Conference |
| **Summarization** | 핵심 메시지만 짧게 정리하면? | AI conference 참석과 새로운 AI 기술에 대한 긍정적 경험 요약 |

> **구분하는 법**
>
> - 중요한 표현 → **Key Term Extraction**
> - 사람·조직·장소·날짜 → **NER**
> - 긍정·중립·부정 → **Sentiment Analysis**
> - 어떤 종류의 글인지 → **Text Classification**
> - 긴 글의 핵심만 짧게 → **Summarization**

### 실제 업무에서 쓰이는 곳

- 검색을 위한 문서 색인
- 개인정보 탐지와 보호
- 고객 리뷰와 SNS 반응 분석
- 스팸 메일 필터링
- 고객 문의 자동 분류와 담당 팀 연결
- 긴 보고서·회의록·문서 요약
- 사용자의 질문과 의도를 이해하는 Chatbot
이런 작업은 **Azure Language Services** 같은 관리형 서비스로 바로 쓸 수 있습니다. 언어학이나 데이터 과학을 직접 구현하지 않아도 준비된 API를 가져다 쓰면 됩니다.

---

## 🏷️ 3. NER은 시험에서도 꼭 구분해 두세요

**Named Entity Recognition(NER)**은 문장에서 현실 세계의 특정 대상을 찾아 종류를 구분하는 작업입니다.

예를 들어:

> “Alex가 Microsoft 행사 참석을 위해 Las Vegas에 갔다.”

NER은 다음처럼 찾을 수 있습니다.

- Alex → Person
- Microsoft → Organization
- Las Vegas → Location
> **시험에서 자주 헷갈리는 구분**
>
> NER은 **사람·조직·장소처럼 ‘무엇인지 이름이 붙은 대상’을 찾는 기능**입니다.
>
> Key Term Extraction은 글에서 중요한 표현을 찾는 것이므로 목적이 다릅니다.
>

### 📝 문제은행으로 바로 확인하기

[Q020 · 사람·조직·위치 식별](https://app.notion.com/p/717a6598e25a826b961c81933d85110a)

- 문제 상황: 고객 지원 이메일에서 사람·조직·위치를 자동으로 식별
- 기억할 답: **Named Entity Recognition (NER)**
> 현재 문제은행의 **A3-U01. 텍스트 분석과 NLP 시작하기**에는 Q020이 등록되어 있습니다.
>
> 다른 NLP 개념은 이후 문제은행에 관련 문항이 추가되면 해당 학습 위치에 연결해 복습하면 됩니다.
>

---

## 🧹 4. Text Pre-processing을 하는 이유

사람은 문장이 조금 지저분해도 읽지만, 컴퓨터는 정리된 텍스트가 있어야 분석합니다.

영상에서 설명하는 전처리 순서는 다음과 같습니다.

### ① Tokenization — 문장을 작은 조각으로 나누기

문장을 **Token**이라는 작은 단위로 나눕니다.

지금은 단어 하나를 Token 하나로 생각해도 됩니다.

> “We choose to go to the moon.”

→ We / choose / to / go / to / the / moon

### ② Normalization — 표현을 일정하게 정리하기

- 문장부호 제거
- 대문자를 소문자로 통일
즉, 같은 단어를 서로 다른 표현으로 인식하지 않도록 정리합니다.

### ③ Stop Word Removal — 의미가 적은 매우 흔한 단어 줄이기

`the`, `a`, `it`, `to`처럼 자주 등장하지만 분석 목적에 따라 중요도가 낮은 단어를 제거할 수 있습니다.

영상의 예에서는 핵심적으로 `choose`, `go`, `moon` 같은 단어가 남습니다.

### ④ Stemming / Lemmatization — 형태가 달라진 단어를 어근이나 기본형 중심으로 정리하기

`power`, `powered`, `powerful`처럼 비슷한 개념을 가진 표현을 공통된 형태로 묶어 분석합니다.

> **이름을 완벽히 외우기보다 목적을 기억하세요.**
>
> “형태가 달라진 단어들을 어근이나 기본형 중심으로 정리해 분석하기 쉽게 만드는 과정”입니다.
>

### ⑤ Part-of-Speech Tagging — 단어의 역할 표시하기

각 단어가 문장에서 어떤 역할인지 표시합니다.

- choose → Verb
- moon → Noun
이 과정을 통해 단어만 보는 것이 아니라 문장 안에서의 문법적 관계도 이해할 수 있습니다.

> **중요한 점**
>
> 실제 Azure Language 같은 관리형 서비스를 사용할 때는 이러한 전처리 과정을 사용자가 매번 직접 구현하지 않아도 됩니다. 플랫폼이 많은 처리를 뒤에서 수행하고 사용자는 분석 결과를 활용합니다.
>

---

## 📊 5. 전통적인 텍스트 분석은 ‘단어가 얼마나 자주 나오는가’를 봅니다

현대 언어 모델로 넘어가기 전에 전통적인 방법을 몇 가지 짚고 갑니다.

| 방법 | 아주 쉽게 이해하기 |
|---|---|
| **Term Frequency (TF)** | 한 문서에서 어떤 단어가 몇 번 나오는지 센다. |
| **TF-IDF** | 한 문서에서는 자주 나오지만 다른 문서에서는 흔하지 않은 단어를 더 중요하게 본다. |
| **Bag of Words** | 단어 순서나 문법보다 어떤 단어가 얼마나 등장했는지를 본다. |
| **TextRank** | 다른 문장들과 중요한 단어를 많이 공유하는 문장을 더 중요한 문장으로 평가한다. |

### TextRank와 요약

TextRank에서는 중요한 원래 문장을 골라 요약에 사용합니다.

이처럼 **원문의 문장을 골라 만드는 요약**을 영상에서는 Extractive Summarization의 예로 설명합니다.

> **한계도 기억하세요.**
>
> 이런 방법은 빠르고 유용하지만 기본적으로 단어의 등장 횟수와 관계를 중심으로 보기 때문에 **문장의 의미를 사람처럼 이해하는 데에는 한계**가 있습니다.
>

---

## 🧠 6. 현대 언어 모델은 ‘의미의 관계’를 봅니다

현대의 Semantic Language Model은 단순히 단어 수만 세지 않습니다.

단어를 **Vector라는 숫자 표현**으로 나타내고, 비슷한 의미의 단어가 서로 가까운 관계를 가지도록 학습합니다.

영상에서는 이를 **의미의 지도**처럼 설명합니다.

예를 들어:

- dog, cat, puppy, kitten → 서로 가까운 위치
- dog와 tree 또는 ball → 상대적으로 먼 위치
### “dog + young ≈ puppy”의 의미

단어를 진짜로 더하는 수학 문제가 아닙니다.

`dog`에서 `young`이 나타내는 의미 방향으로 이동하면 `puppy`와 가까워진다는 **관계의 예시**입니다.

> **초보자라면 이렇게 기억하세요.**
>
> 전통적 방법 = “어떤 단어가 얼마나 많이 나왔지?”
>
> 현대 의미 모델 = “이 단어들은 의미상 어떤 관계이지?”
>

현대 LLM은 Embedding과 Contextual Attention을 사용해 단어·문장·아이디어 사이의 관계를 이해하기 때문에 자연스러운 요약, 질문 답변, 문맥 이해가 가능해집니다.

---

## 🧪 7. 데모에서 확인한 것

영상 후반에서는 브라우저 기반 도구로 실제 NLP 기능을 돌려 봅니다.

### ① Sentiment Analysis

호텔 리뷰를 입력하고 전반적인 감정을 확인합니다.

- “기대 이상이었다”, “즐거웠다” → Positive
- “끔찍했다”, “체크인이 느렸다”, “청결하지 않았다” → Negative
> Sentiment Analysis는 단순히 긍정 단어 하나만 찾는 것이 아니라 **전체 텍스트의 감정적 방향**을 판단하는 작업으로 이해하세요.
>

### ② Named Entity Recognition

여행 안내 문장에서 장소를 찾아냅니다.

예: New York, Boston, Seattle, San Francisco

### ③ Summarization

긴 회의 Transcript를 한 문단으로 줄여 핵심 결정과 논의를 정리합니다.

### ④ Language Detection

French, Spanish, Arabic 문장을 넣고 어떤 언어인지 예측합니다.

결과에는 예측된 언어와 Confidence가 함께 표시될 수 있습니다.

### ⑤ PII Detection

고객 양식이나 계약 관련 텍스트에서 다음과 같은 개인정보를 찾아냅니다.

- Person name
- Phone number
- Email
- Address
> 실습 도구는 로컬에서 돌아가는 교육용 예제라 결과가 항상 정확하지는 않습니다. **각 NLP 기능이 어떤 종류의 결과를 내는지** 보는 게 데모의 목적입니다.
>

---

## 🔄 8. 이번 강의를 한 흐름으로

**사람이 작성한 텍스트**

→ **전처리**

→ Tokenization · Normalization · Stop Words · Stemming/Lemmatization · POS Tagging

→ **분석 방법 적용**

→ Key Term · NER · Sentiment · Classification · Summarization

→ **의미 기반 언어 모델 활용**

→ 문맥과 의미 관계까지 이해

→ **업무 결과**

→ 검색 · 고객 반응 분석 · 문서 분류 · 개인정보 탐지 · 요약

---

## ✅ 1분 핵심 정리

- NLP는 컴퓨터가 사람이 작성한 텍스트에서 의미를 이해하고 정보를 추출하도록 합니다.
- 같은 문장도 목적에 따라 Key Term, NER, Sentiment, Classification, Summarization 등 서로 다른 분석을 적용합니다.
- 전처리는 원시 텍스트를 컴퓨터가 분석하기 쉬운 형태로 준비합니다.
- TF·TF-IDF·Bag of Words·TextRank는 주로 단어 빈도와 관계를 이용하는 전통적 방법입니다.
- 현대 언어 모델은 Vector와 Embedding을 통해 단어와 문장의 **의미 관계와 문맥**을 다룹니다.
- Language Detection과 PII Detection도 실제 텍스트 분석에서 활용할 수 있습니다.
---

## ☑️ 스스로 확인해 보기

- [ ] NLP를 한 문장으로 설명할 수 있다.
- [ ] Key Term Extraction과 NER의 차이를 설명할 수 있다.
- [ ] Sentiment Analysis가 무엇인지 예를 들어 설명할 수 있다.
- [ ] Text Classification과 Summarization을 구분할 수 있다.
- [ ] Tokenization과 Normalization이 왜 필요한지 설명할 수 있다.
- [ ] TF와 TF-IDF가 단어 빈도를 활용한다는 것을 이해한다.
- [ ] 전통적 통계 분석과 의미 기반 Vector 모델의 차이를 설명할 수 있다.
- [ ] Q020에서 사람·조직·위치를 찾는 기능이 NER인 이유를 설명할 수 있다.
