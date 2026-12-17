# 모듈 3. 자연어 처리(NLP)

> **모듈 3. 자연어 처리(NLP) | 총 10문제**
>
> 먼저 문제를 풀고 ‘✅ 정답 및 해설 보기’를 열어 확인하세요. 두 원본의 문제·선택지·정답·해설 및 첨부 자료를 함께 수록했습니다. 유사 문항도 원본별 변형 문제로 포함했습니다.
>

## 문제 1

> 전자 메일에서 **사람, 조직 및 위치를 식별**해야 합니다. 어떤 Azure Language 기능을 사용해야 합니까?
>
> A. 감정 분석
>
> B. 핵심 구 추출
>
> C. 명명된 엔터티 인식
>
> D. 요약
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. 명명된 엔터티 인식

**해설**

명명된 엔터티 인식(NER)은 텍스트에서 사람, 조직, 위치와 같은 엔터티를 찾아 범주화합니다.

**시험 포인트**

사람·조직·장소 식별은 NER입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 2

> 에이전트가 Azure Language의 **텍스트 분석 기능을 도구로 호출**하게 하려면 [선택]을 연결합니다.
>
> **선택지:**
>
> A. Azure AI Search 인덱스
>
> B. Foundry 모델 배포
>
> C. Azure Language MCP 서버
>
> D. Azure Speech 리소스
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. Azure Language MCP 서버

**해설**

**MCP(Model Context Protocol)** 서버는 에이전트가 외부 서비스의 기능을 표준화된 도구로 검색하고 호출할 수 있게 합니다. Azure Language MCP 서버를 연결하면 텍스트 분석 기능을 도구로 노출할 수 있습니다.

[Higgsfield MCP | AI Image & Video Generation for Any Agent](https://higgsfield.ai/ko/mcp?_gl=1*166n0ey*_up*MQ..*_ga*ODQwMzc0MDI0LjE3ODk0NjQyODE.*_ga_THH13P18SS*czE3ODk0NjQyODAkbzEkZzAkdDE3ODk0NjQyODAkajYwJGwwJGgw)

**시험 포인트**

에이전트의 외부 기능 호출은 도구 또는 MCP 연결을 확인하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 3

> 고객 설문 조사에서 **반복적으로 언급된 주요 주제와 표현**을 찾아야 합니다. 어떤 NLP 기능을 사용해야 합니까?
>
> A. 엔터티 인식
>
> B. 언어 감지
>
> C. 번역
>
> D. 핵심 구 추출
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** D. 핵심 구 추출

**해설**

핵심 구 추출은 자유 형식 텍스트에서 중요한 개념과 대표 구를 식별해 주요 내용을 빠르게 파악하게 합니다.

**시험 포인트**

주요 주제·대표 표현은 핵심 구 추출입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 4

> 텍스트에서 **날짜, 수량 및 위치**를 추출해야 합니다. 어떤 Azure Language 기능을 사용해야 합니까?
>
> A. 핵심 구 추출
>
> B. 언어 감지
>
> C. 명명된 엔터티 인식
>
> D. 감정 분석
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. 명명된 엔터티 인식

**해설**

명명된 엔터티 인식은 위치 같은 엔터티뿐 아니라 날짜·시간, 수량 등 구조화 가능한 범주를 식별합니다.

**시험 포인트**

날짜·수량·장소를 범주화해 뽑는 작업은 NER입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 5

> 주문을 받고, **문서에서 제품을 검색하고, 주문 상태를 알려 주는 챗봇**은 어떤 NLP 기능을 중심으로 사용합니까?
>
> A. 감정 분석
>
> B. 명명된 엔터티 인식
>
> C. 번역
>
> D. 대화형 언어 이해
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** D. 대화형 언어 이해

**해설**

챗봇은 사용자의 의도와 필요한 정보를 파악해 여러 작업을 수행해야 하므로 대화형 언어 이해가 핵심입니다.

**시험 포인트**

의도·엔터티를 바탕으로 대화 흐름을 처리하면 대화형 언어 이해입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 6

> **챗봇에게 비가 올지 질문하고 일기 예보를 제공받는 상호 작용**은 [선택]입니다.
>
> **선택지:**
>
> A. Computer Vision의 예
>
> B. 자연어 처리의 예
>
> C. 예측의 예
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. 자연어 처리의 예

**해설**

사용자가 자연어로 질문하고 챗봇이 언어를 이해해 답하는 상호 작용은 자연어 처리의 예입니다. 기상 데이터로 날씨 자체를 예측하는 모델은 별도의 예측 워크로드일 수 있습니다.

**시험 포인트**

질문이 챗봇의 언어 이해를 묻는지, 예측 모델 자체를 묻는지 구분하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 7

> **자연어 처리**를 사용하여 [선택]
>
> **선택지:**
>
> A. 전자 메일 메시지를 업무 관련 또는 개인 메시지로 분류할 수 있습니다.
>
> B. 미래의 렌터카 수를 예측할 수 있습니다.
>
> C. 어떤 웹 사이트 방문자가 거래할지 예측할 수 있습니다.
>
> D. 극심한 고온이 감지되면 공장 프로세스를 중지할 수 있습니다.
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 전자 메일 메시지를 업무 관련 또는 개인 메시지로 분류할 수 있습니다.

**해설**

전자 메일의 텍스트 내용을 이해하고 범주를 지정하는 것은 자연어 분류 작업입니다. 나머지는 수치·행동 예측 또는 규칙 기반 자동화에 가깝습니다.

**시험 포인트**

텍스트의 의미를 이용한 분류는 NLP입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 8

> 고객 리뷰를 **영어로 저장하고 각 사용자의 지리적 위치에 맞는 언어로 제공**해야 합니다. 어떤 자연어 처리 워크로드를 사용해야 합니까?
>
> A. 핵심 구 추출
>
> B. 음성 인식
>
> C. 번역
>
> D. 언어 모델링
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. 번역

**해설**

저장된 영어 리뷰를 사용자가 원하는 다른 언어로 변환하는 작업은 기계 번역 워크로드입니다.

**시험 포인트**

한 언어의 텍스트를 다른 언어로 변환하면 번역입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 9

> Azure Language SDK를 사용하여 **고객 의견을 요약**하는 Python 애플리케이션을 개발해야 합니다. 어떤 패키지를 설치해야 합니까?
>
> A. azure-ai-translation-text
>
> B. azure-ai-textanalytics
>
> C. azure-search-documents
>
> D. langchain
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. azure-ai-textanalytics

**해설**

Azure Language의 텍스트 분석 기능을 Python에서 사용하려면 azure-ai-textanalytics 패키지를 설치합니다.

**시험 포인트**

서비스별 SDK 패키지 이름을 구분하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/python/api/overview/azure/ai-textanalytics-readme)

**원본 출처:** (페이지)

</details>

---

## 문제 10

> **고객 지원 이메일에서** **사람, 조직, 위치에 대한 언급을 자동으로 식별****하려면 어떤 기법을 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. 개체명 인식(NER)
>
> B. 핵심 구 추출
>
> C. 감정 분석
>
> D. 요약
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A. 개체명 인식(NER)**

이메일 속에서 ‘김민수’, ‘Contoso’, ‘서울’처럼 사람 이름, 회사 이름, 지역처럼 ‘이름이 붙은 대상’을 콕 집어서 찾아내고 그게 어떤 종류(사람/조직/장소)인지 분류하는 기술이 개체명 인식(NER)이에요. ‘누가, 어느 회사가, 어디서’ 언급됐는지 자동으로 뽑아낼 때 딱 맞는 기능입니다.

**오답 노트:** 핵심 구 추출은 ‘이 이메일의 중요한 주제가 뭐지’를 찾는 것이라 특정 대상 유형을 분류하진 않고, 감정 분석은 글의 어조가 긍정적인지 부정적인지를 보는 것이고, 요약은 긴 글을 짧게 줄이는 것이라, 셋 다 ‘사람·조직·위치 식별’이라는 목적과는 다릅니다.

**시험 포인트:** 핵심 구 추출과 명명된 엔터티 인식을 구분해야 합니다.

**Microsoft 공식 학습 자료**

[NER overview](https://learn.microsoft.com/en-us/azure/ai-services/language-service/named-entity-recognition/overview)

**원본 출처:** (페이지)

</details>
