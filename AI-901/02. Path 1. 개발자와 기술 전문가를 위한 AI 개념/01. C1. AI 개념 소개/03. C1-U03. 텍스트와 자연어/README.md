# C1-U03. 텍스트와 자연어

> **한눈에 보기**
>
> 자연어 처리의 범위와 주요 텍스트 분석 기법을 살펴보고, 생성형 AI와 목적별 NLP 분석 도구의 차이를 이해합니다.
>

## 🎯 학습 목표

- 자연어 처리의 의미와 범위를 설명할 수 있습니다.
- 주요 텍스트 분석 기법을 구분할 수 있습니다.
- 생성형 AI와 목적별 NLP 분석 도구의 차이를 설명할 수 있습니다.
---

## 📘 핵심 이론

### 2-1. 자연어 처리

자연어 처리(Natural Language Processing, NLP)는 사람이 사용하는 언어를 AI가 해석하고 처리하도록 하는 모델과 기술을 포괄하는 개념입니다. 생성형 AI의 언어 모델도 NLP 기술을 기반으로 합니다.

![Computing history text analysis](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-ai-fundamentals/media/computing-history-language.png)
컴퓨팅 역사 사이트에서는 문서 요약, 인물·장소·날짜 추출과 질문 응답 등의 기능을 제공할 수 있습니다.

### 2-2. 주요 텍스트 분석 기법

![Text analysis techniques](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-ai-fundamentals/media/text-analysis.png)
1. **Language detection:** 문서의 주 언어를 판별합니다.
2. **Text classification:** 텍스트를 미리 정의한 범주로 분류합니다.
3. **Sentiment analysis:** 텍스트에 나타난 긍정·부정·중립 등의 의견을 분석합니다.
4. **Key-term extraction:** 핵심 단어나 구절을 찾습니다.
5. **Entity detection:** 사람, 장소, 조직과 날짜 등의 개체를 찾습니다.
6. **PII detection and redaction:** 개인정보를 찾아 가리거나 제거합니다.
7. **Summarization:** 핵심 의미를 유지하면서 텍스트의 길이를 줄입니다.
### 2-3. 생성형 AI와 목적별 분석 도구

생성형 AI 모델은 하나의 모델로 여러 언어 작업을 유연하게 수행할 수 있습니다. 반면 목적별 NLP 분석기는 정해진 출력 형식과 신뢰도 점수가 필요한 업무에 적합합니다.

| 구분 | 생성형 AI 모델 | 목적별 NLP 분석기 |
|---|---|---|
| 특징 | 프롬프트로 다양한 작업 수행 | 특정 분석 작업에 최적화 |
| 출력 | 표현과 형식이 달라질 수 있음 | 구조화되고 예측 가능한 결과 |
| 적합한 사례 | 요약, 설명, 자유로운 분류 | 언어 감지, PII 탐지, 업무 자동화 |

> NLP는 언어를 처리하는 넓은 기술 영역이고, 생성형 AI 언어 모델은 그 기술을 활용해 새로운 응답을 생성하는 한 가지 방식입니다.
>

### 2-4. 활용 사례

- 통화와 회의 기록에서 핵심 주제와 인물·장소·제품 찾기
- 제품 리뷰와 소셜미디어의 감정 분석
- FAQ 챗봇과 정형화된 대화 흐름
- 데이터 공유 전 개인정보 탐지와 가림
- 긴 문서의 핵심 내용 요약
---

## ✅ 핵심 정리

1. 자연어 처리는 사람이 사용하는 언어를 AI가 이해하고 처리하도록 하는 기술 영역입니다.
2. 텍스트 분석에는 언어 감지, 분류, 감정 분석, 개체 탐지, PII 탐지와 요약 등이 포함됩니다.
3. 유연한 생성 작업에는 생성형 AI가, 일정한 형식과 점수가 필요한 분석에는 목적별 도구가 적합합니다.
---

## 🧠 핵심 용어

- **Natural Language Processing:** 사람이 사용하는 언어를 AI가 이해하고 처리하는 기술
- **Text classification:** 텍스트를 정해진 범주로 분류하는 작업
- **Entity detection:** 사람, 장소와 조직 등 의미 있는 항목을 찾는 작업
- **PII:** 이름, 주소와 전화번호처럼 개인을 식별할 수 있는 정보
- **Redaction:** 민감정보를 가리거나 제거하는 처리
- **Summarization:** 핵심 의미를 유지하면서 텍스트를 줄이는 작업
