# 모듈 6. 정보 추출

> **모듈 6. 정보 추출 | 총 17문제**
>
> 먼저 문제를 풀고 ‘✅ 정답 및 해설 보기’를 열어 확인하세요. 두 원본의 문제·선택지·정답·해설 및 첨부 자료를 함께 수록했습니다. 유사 문항도 원본별 변형 문제로 포함했습니다.
>

## 문제 1

> Azure Content Understanding은 **오디오 또는 비디오의 음성을 텍스트로 변환하기 위해** [선택]을 사용합니다.
>
> **선택지:**
>
> A. 화자 분할
>
> B. 핵심 구 추출
>
> C. 음성 합성
>
> D. 대화 내용 기록(전사)
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** D. 대화 내용 기록(전사)

**해설**

전사는 오디오·비디오의 말소리를 텍스트 콘텐츠로 변환합니다. 화자 분할은 전사 이후 화자별 발화를 구분하는 기능입니다.

**시험 포인트**

음성→텍스트는 전사입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 2

> Azure Content Understanding에 대한 각 문장을 평가하십시오.
>
> 1. 분석 결과는 **기본적으로 HTML 문서로 반환**됩니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. 모든 REST 분석 요청은 **같은 HTTP 응답에서** 즉시 최종 결과를 반환합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. **문서, 이미지, 오디오 및 비디오에서 구조화된 출력을 추출**할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. 아니요 / B. 아니요 / A. 예

**해설**

Content Understanding은 구조화된 JSON 결과를 제공하며 일반 분석은 장기 실행 작업으로 시작한 뒤 상태를 폴링합니다. 여러 형식의 비정형 콘텐츠를 처리할 수 있습니다.

**시험 포인트**

JSON·멀티모달·비동기 분석이 핵심입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 3

> Content Understanding REST API로 **PDF 분석을 시작한 뒤 최종 결과를 얻으려면** 다음에 무엇을 해야 합니까?
>
> A. begin_analyze 요청을 같은 파일에 반복 전송합니다.
>
> B. 작업 상태가 Succeeded가 될 때까지 결과 URL을 폴링합니다.
>
> C. 분석기 스키마를 GET 요청으로 다시 만듭니다.
>
> D. OCR 결과를 수동으로 필드에 매핑합니다.
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. 작업 상태가 Succeeded가 될 때까지 결과 URL을 폴링합니다.

**해설**

일반 분석은 비동기 장기 실행 작업입니다. 시작 응답에서 받은 작업 또는 결과 URL을 폴링하고 성공 상태가 되면 결과를 읽습니다.

**시험 포인트**

비동기 REST 패턴은 시작 요청→상태 폴링→결과 조회입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 4

> Azure Content Understanding의 입력과 출력에 대한 각 문장을 평가하십시오.
>
> 1. **PDF 파일만** 분석할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. 분석 결과를 **JSON 형식**으로 반환할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. 문서와 양식에서 정의된 **구조화 필드를 추출**할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. 아니요 / A. 예 / A. 예

**해설**

Content Understanding은 문서뿐 아니라 이미지, 오디오, 비디오를 처리하고, 분석기 스키마에 따라 구조화된 JSON 필드를 반환할 수 있습니다.

**시험 포인트**

지원 형식은 멀티모달이며 출력은 구조화된 JSON입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 5

> 다음 코드에서 장기 실행 분석 작업의 **최종 결과를 가져오려면** 빈칸에 무엇을 입력해야 합니까?
>
> poller = client.begin_analyze(...)
>
> `result = ``poller``.[선택]()`
>
> **선택지:**
>
> A. get_results
>
> B. result
>
> C. status
>
> D. wait
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. result

**해설**

Azure SDK의 장기 실행 작업 poller는 result()를 호출하면 완료될 때까지 기다린 뒤 최종 분석 결과를 반환합니다.

**시험 포인트**

poller.status()는 상태만 확인하고 poller.result()가 결과를 반환합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 6

> 다음 코드에서 invoiceAnalyzer 사용자 지정 분석기를 지정하려면 빈칸에 무엇을 입력해야 합니까?
>
> poller = client.begin_analyze(
>   [선택]="**invoiceAnalyzer**",
>
>   input_url=url
>
>
> )
>
> **선택지:**
>
> A. analyzer_id
>
> B. extraction_type
>
> C. model_name
>
> D. schema_id
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. analyzer_id

**해설**

Content Understanding SDK의 begin_analyze 호출에서는 사용할 분석기 식별자를 analyzer_id 매개 변수로 지정합니다.

**시험 포인트**

사용자 지정 분석기의 이름 또는 ID를 전달하는 매개 변수는 analyzer_id입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 7

> Azure Content Understanding으로 **업로드된 비디오에서 구조화된 정보를 추출하려면** 애플리케이션이 무엇을 호출해야 합니까?
>
> A. Azure Language 감정 분석
>
> B. Content Understanding 분석 API
>
> C. Azure Vision 이미지 분석 API
>
> D. Azure OpenAI 채팅 API
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. Content Understanding 분석 API

**해설**

Content Understanding 분석 API는 비디오를 비롯한 멀티모달 콘텐츠를 분석하고 정의된 스키마에 맞는 구조화된 결과를 생성합니다.

**시험 포인트**

입력 형식이 비디오이고 구조화 추출이 목표라면 Content Understanding 분석기를 사용합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 8

> **정의된 스키마를 사용하여 청구서(인보이스)에서 중첩된 값을 포함한** **구조화된 필드를 추출****해야 합니다. 무엇을 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. OCR 전용 파이프라인
>
> B. Azure Speech 전사 워크플로
>
> C. Azure Content Understanding 분석기
>
> D. Azure AI Search
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: C. Azure Content Understanding 분석기**

청구서(인보이스)에서 공급자명, 날짜, 금액, 심지어 품목별 세부 내역처럼 항목이 여러 겹으로 중첩된 정보까지 뽑아내려면, 단순히 글자만 읽는 것으로는 부족해요. 미리 ‘이런 필드들을 이런 구조로 뽑아줘’라고 정의한 설계도(스키마)를 바탕으로 문서를 분석해주는 도구가 필요한데, 그게 바로 Azure Content Understanding analyzer예요. OCR이 ‘글자를 읽는 눈’이라면, analyzer는 그 글자들의 의미를 이해해서 원하는 형태의 데이터로 정리해주는 ‘통역사이자 정리원’ 같은 역할을 합니다.

**오답 노트:** OCR 전용 파이프라인은 글자를 텍스트로 바꾸는 것까지만 하고, 그 값들을 업무 항목(필드)으로 연결해주진 않아요. Azure Speech 전사 워크플로는 음성을 텍스트로 바꾸는 도구라서 애초에 문서와는 상관이 없고요. Azure AI Search는 이미 정리된 데이터를 빠르게 검색하는 서비스라서, 처음부터 문서에서 정보를 추출하는 역할은 아닙니다.

**시험 포인트:** OCR과 스키마 기반 업무 필드 추출은 서로 다른 기능입니다.

**Microsoft 공식 학습 자료**

[Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 9

> **Content Understanding** **분석이 완료된 후 결과를 가져오려면** **어떤 메서드를 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. get_results
>
> B. result
>
> C. status
>
> D. wait
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: B. result**

Content Understanding처럼 시간이 좀 걸리는 분석 작업은 ‘주문하고 바로 받는’ 방식이 아니라 ‘주문 후 완료될 때까지 기다렸다가 찾아가는’ 방식으로 동작해요. begin_analyze() 를 호출하면 분석이 시작되면서 poller라는 ‘진행 상황을 확인할 수 있는 영수증’을 받는데, 이 poller의 result() 메서드를 호출하면 분석이 끝날 때까지 기다렸다가 최종 결과를 가져다줍니다.

**오답 노트:** get_results 는 실제로 존재하지 않는 메서드 이름이라 오답이고, status 는 지금 진행 중인지 완료됐는지 상태만 알려줄 뿐 실제 분석 결과 내용은 주지 않아요. wait 역시 이 SDK에서 결과를 가져오는 정식 메서드가 아닙니다.

**시험 포인트:** 상태 확인 메서드와 최종 결과 반환 메서드를 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 10

> **다음 문장을 완성하세요: 콘텐츠가** **Azure Content Understanding에 제출되면 분석은** **다음과 같이 수행됩니다:**
>
> ✓ 정답을 선택하세요.
>
> A. 동기적으로
>
> B. 비동기적으로
>
> C. 비구조화된 텍스트로만
>
> D. OCR 전용 프로세스로
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 비동기적으로**

Content Understanding에 문서를 보내면 바로 그 자리에서 결과가 뚝딱 나오는 게 아니에요. 분석 작업이 시작되면 ‘작업 접수증’을 먼저 받고, 그 작업이 끝날 때까지 상태를 확인하다가 완료되면 결과를 가져오는 방식으로 동작하는데, 이런 처리 방식을 비동기적(Asynchronous)이라고 해요. 시간이 걸리는 분석 작업이다 보니, 요청한 즉시 응답을 기다리게 하지 않고 이렇게 처리하는 거예요.

**오답 노트:** 동기적으로 처리된다면 요청과 동시에 결과가 바로 와야 하는데 실제로는 그렇지 않고, ‘비구조화된 텍스트로만’ 반환한다거나 ‘OCR 전용 프로세스’라는 설명은 Content Understanding이 실제로 다양한 콘텐츠와 구조화된 결과(JSON 등)를 지원한다는 사실과 맞지 않습니다.

**시험 포인트:** 결과 형식과 처리 실행 방식을 혼동하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 11

> **Azure Content Understanding에 대한 다음 각 문장에 대해, 문장이 참이면 예를, 그렇지 않으면 아니오를 선택하세요.**
>
> ✓ 각 문장에 대해 A(예) 또는 B(아니오)를 선택하세요.
>
> **1.** Azure Content Understanding은 PDF 문서만 분석할 수 있다.
>
> **2.** Azure Content Understanding은 분석 결과를 JSON 형식으로 반환할 수 있다.
>
> **3.** Azure Content Understanding은 OCR을 사용하여 문서와 양식에서 텍스트를 읽고 구조화된 필드를 추출할 수 있다.
>
> A. 예
>
> B. 아니오
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 B. 아니오 / 2번 A. 예 / 3번 A. 예**

Content Understanding은 PDF 문서만 다루는 좁은 도구가 아니에요. 이미지, 오디오, 비디오까지 폭넓게 분석할 수 있는 서비스라서 첫 번째 문장(PDF 문서만 분석 가능)은 아니오입니다. <br>
반면 분석 결과를 JSON 형식으로 돌려받을 수 있다는 두 번째 문장은 예가 맞고, <br>
[https://learn.microsoft.com/ko-kr/azure/ai-services/content-understanding/document/elements](https://learn.microsoft.com/ko-kr/azure/ai-services/content-understanding/document/elements)<br>
문서를 다룰 때 OCR로 글자를 읽고 그 안에서 구조화된 필드를 추출할 수 있다는 세 번째 문장도 실제 기능과 일치하므로 예입니다.

**시험 포인트:** Content Understanding을 PDF 전용 OCR 도구로 축소해서 이해하면 안 됩니다.

**Microsoft 공식 학습 자료**

[Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 12

> **다음 문장을 완성하세요: Azure Content Understanding으로 콘텐츠를 분석할 때,** **추출할 필드를 정의하는 요소****는 다음과 같습니다:**
>
> ✓ 정답을 선택하세요.
>
> A. 키워드 목록
>
> B. OCR 전용 처리
>
> C. schema
>
> D. 동기식 API 호출
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: schema**

Content Understanding에게 ‘이 문서에서 이런 이름의 필드를, 이런 형식으로 뽑아줘’라고 설계도를 그려주는 것이 바로 schema(스키마)예요. 어떤 필드를 뽑을지, 그 값이 문자열인지 숫자인지 날짜인지, 목록이나 중첩 구조는 있는지까지 이 스키마 안에 미리 정의해두는 것입니다.<br>
[Azure Content Understanding in Foundry Tools - What is an analyzer? Configuration and reference - Foundry Tools](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/concepts/analyzer-reference)

![image](../../_assets/images/c0da6598e25a83599395018ed743a498_image.png)
**오답 노트:** 키워드 목록은 그냥 단어를 나열한 것뿐이라 필드의 형식이나 구조까지 정의하지 못하고, OCR 전용 처리는 글자를 읽는 단계일 뿐 무엇을 추출할지 정의하는 것이 아니에요. 동기식 API 호출은 요청·응답 방식(동기/비동기)에 관한 것이라 추출 항목 정의와는 전혀 다른 개념입니다.

**시험 포인트:** 텍스트 인식과 업무 필드 정의를 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 13

> **Azure Content Understanding으로 음성 메시지 녹음을 처리할 때** **오디오를 텍스트로 변환하는 기능****은 무엇입니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. 핵심 구 추출
>
> B. transcription
>
> C. Voice Live
>
> D. OCR
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: B. transcription**

음성 메시지 속 ‘말소리’를 ‘글자’로 바꾸는 작업을 **transcription(전사)**이라고 해요. 녹음된 목소리를 그대로 받아 적는다고 생각하면 됩니다.

**오답 노트:** 핵심 구 추출은 이미 텍스트로 바뀐 뒤에 중요한 단어를 뽑아내는 후속 작업이고, OCR은 이미지 속 글자를 읽는 것이라 오디오와는 관련이 없어요. Voice Live는 실시간으로 음성 대화를 주고받는 기능이라, 저장된 녹음 파일을 텍스트로 바꾸는 이번 상황과는 다른 목적을 가진 기능입니다.

**시험 포인트:** 오디오 전사와 Voice Live를 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 14

> **음성 메시지 녹음에서 전사문과 구조화된 정보를 추출하려면** **어떤 analyzer를 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. 문서 분석기
>
> B. 동영상 분석기
>
> C. 오디오 분석기
>
> D. 이미지 분석기
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: C. 오디오 분석기**

음성 메시지 녹음에서 ‘내용을 텍스트로 바꾸는 것(전사)’과 ‘그 안의 중요 정보(발신자, 요청 사항 등)를 구조화된 형태로 뽑아내는 것’을 모두 하려면, 오디오라는 콘텐츠 형식에 맞는 분석기를 써야 해요. 그게 바로 오디오 분석기입니다. 결과가 텍스트로 나온다고 해서 문서 분석기를 고르면 안 되고, 원본이 ‘음성 파일’이라는 점이 기준이 됩니다.

**오답 노트:** 문서 분석기는 PDF나 스캔 문서처럼 원본이 문서일 때 쓰는 것이고, 동영상 분석기는 영상, 이미지 분석기는 정지 이미지에 맞는 도구라 음성 녹음과는 원본 형식 자체가 다릅니다.

**시험 포인트:** 결과가 텍스트라는 이유로 문서 분석기를 선택하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 15

> **PDF를 분석하고 추출된 필드를 가져오려면** **Python SDK에서 어떤 순서를 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. analyze()를 호출하여 동기식 결과를 받는다.
>
> B. 응답 헤더에서 결과를 읽는다.
>
> C. Call begin_analyze(), and then call poller.result().
>
> D. OCR을 실행하고 코드에서 필드를 수동으로 매핑한다.
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: C. Call begin_analyze(), and then call** **poller****.result().**

PDF 분석처럼 시간이 걸리는 작업은 Python SDK에서 2단계로 이루어져요. 먼저 begin_analyze() 를 호출해서 ‘분석 시작해줘’라고 요청하면, 그 결과로 진행 상황을 담은 poller라는 걸 받아요. 그다음 이 poller의 result() 를 호출하면, 분석이 끝날 때까지 기다렸다가 완료된 필드 추출 결과를 가져다줍니다.

**오답 노트:** analyze() 로 동기식 결과를 바로 받는다는 설명은 실제 SDK의 동작 방식(비동기 처리)과 맞지 않고, 응답 헤더에서 결과를 읽는다는 것도 실제 흐름과 다릅니다. OCR을 실행한 뒤 코드에서 필드를 직접 수동으로 매핑한다는 것 역시, analyzer가 스키마 기반으로 자동으로 필드를 추출해주는 방식과는 다른 설명입니다.

**시험 포인트:** 자체 OCR 파이프라인과 스키마 기반 analyzer를 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 16

> **각 콘텐츠 유형에 해당하는 Azure Content Understanding analyzer를 아래 보기에서 선택하세요.**
>
> ✓ 각 항목에 대해 아래 보기에서 정답을 하나씩 선택하세요. 같은 보기를 여러 번 선택할 수 있습니다.
>
> **1.** **PDF 형식의 스캔한 송장**
>
> **2.** **WAV 형식의 음성 메시지 녹음**
>
> A. 오디오 분석기
>
> B. 문서 분석기
>
> C. 이미지 분석기
>
> D. 동영상 분석기
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 B. 문서 분석기 / 2번 A. 오디오 분석기**

PDF 형식의 스캔한 송장은 문서 레이아웃, 표, OCR로 읽어야 할 정보가 많으니 문서 분석기가 적합하고, WAV 형식의 음성 메시지 녹음은 소리를 텍스트로 바꾸고(전사) 오디오 관련 필드를 뽑아야 하니 오디오 분석기가 맞아요. 핵심은 ‘원본이 어떤 형식의 콘텐츠인가’를 먼저 보는 것입니다.

**오답 노트:** 스캔한 문서라고 해서 무조건 이미지 분석기를 고르면 안 돼요 — 실제로 필요한 건 문서 구조와 텍스트 필드 분석이라 문서 분석기가 맞습니다. 소리 파일이라고 해서 동영상 분석기를 고르는 것도 틀린 선택이에요, 영상이 아니라 순수 음성이기 때문입니다.

**시험 포인트:** 스캔 문서라는 이유만으로 이미지 분석기를 선택하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 17

> **송장에서 구조화된 데이터를 추출하기 위해** **Azure Content Understanding을 사용하려면 무엇을 프로비저닝****해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. Microsoft Foundry project
>
> B. Azure OpenAI resource
>
> C. Microsoft Foundry resource
>
> D. Azure AI Search service
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: C. Microsoft Foundry resource**

Content Understanding 같은 AI 기능을 실제로 쓰려면, 먼저 그 기능을 사용할 수 있게 해주는 ‘실제 서비스 설비’를 Azure에 만들어야 해요. 그게 바로 Microsoft Foundry resource예요. 이 리소스가 있어야 엔드포인트와 인증 정보가 생기고, 그걸로 Content Understanding을 호출할 수 있게 됩니다.

**오답 노트:** Microsoft Foundry project는 그 리소스 위에서 실제 작업(모델 배포, 에이전트 구성 등)을 정리하는 ‘작업 공간’일 뿐, 서비스 자체를 제공하는 리소스는 아니에요. Azure OpenAI resource는 OpenAI 모델 전용 리소스라 Content Understanding과는 다른 서비스고, Azure AI Search는 검색 전용 서비스라 이번 목적과는 맞지 않습니다.

**시험 포인트:** 프로젝트와 Azure 리소스를 같은 개념으로 이해하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

**원본 출처:** (페이지)

</details>
