# 모듈 2. 생성형 AI와 에이전트

> **모듈 2. 생성형 AI와 에이전트 | 총 40문제**
>
> 먼저 문제를 풀고 ‘✅ 정답 및 해설 보기’를 열어 확인하세요. 두 원본의 문제·선택지·정답·해설 및 첨부 자료를 함께 수록했습니다. 유사 문항도 원본별 변형 문제로 포함했습니다.
>

## 문제 1

> [선택]은(는) LLM(대규모 언어 모델)을 위한 **RAG(검색 증강 생성)**를 제공합니다.
>
> **선택지:**
>
> A. Azure AI Search
>
> B. Foundry Tools의 Azure Document Intelligence
>
> C. Foundry Tools의 Azure Language
>
> D. Microsoft Foundry Models의 Azure OpenAI
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. Azure AI Search

**해설**

Azure AI Search는 조직 데이터를 인덱싱하고 관련 정보를 검색해 LLM 프롬프트에 근거 컨텍스트로 제공하는 RAG 패턴을 지원합니다.

**시험 포인트**

RAG의 검색·인덱스·벡터 검색 계층은 Azure AI Search입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)

**원본 출처:** (페이지)

</details>

---

## 문제 2

> 문서의 **텍스트 설명을 바탕으로 새로운 삽화를 생성**하려고 합니다. 어떤 AI 워크로드를 사용해야 합니까?
>
> A. 자연어 처리
>
> B. 생성형 AI
>
> C. Computer Vision
>
> D. Document Intelligence
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. 생성형 AI

**해설**

텍스트 프롬프트를 기반으로 새로운 이미지를 만들어 내는 작업은 생성형 AI 워크로드입니다.

**시험 포인트**

기존 콘텐츠 분석이 아니라 새 콘텐츠 생성이면 생성형 AI입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 3

> Azure OpenAI 모델 배포의 **TPM(분당 토큰 수) 할당량을 높이면** 일반적으로 어떤 결과를 얻을 수 있습니까?
>
> A. 더 많은 Azure 지역에서 모델을 사용할 수 있습니다.
>
> B. 응답이 짧아지고 자동으로 인용이 추가됩니다.
>
> C. 입력 처리 속도와 확장 가능한 처리량이 증가합니다.
>
> D. 각 응답의 최대 길이가 자동으로 증가합니다.
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. 입력 처리 속도와 확장 가능한 처리량이 증가합니다.

**해설**

TPM 할당량은 일정 시간 동안 처리할 수 있는 토큰 처리량과 관련됩니다. 값을 높이면 더 많은 요청 또는 토큰을 처리할 여지가 커집니다.

**시험 포인트**

TPM은 처리량 한도이며 컨텍스트 길이나 지역 가용성과는 다릅니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 4

> 생성형 AI 모델의 추론에 대한 각 문장을 평가하십시오.
>
> 1. **응답 생성은 추론 단계에서 수행**됩니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. 모델은 저장된 학습 문서를 **그대로 복사하여** 모든 응답을 만듭니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. 모델은 학습한 **패턴을 사용해 다음 토큰을 예측**합니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 예 / B. 아니요 / A. 예

**해설**

학습된 모델이 입력 프롬프트를 받아 다음 토큰을 반복 예측하며 응답을 만드는 과정이 추론입니다. 일반적인 생성은 학습 문서를 단순 복사하는 방식이 아닙니다.

**시험 포인트**

학습은 가중치를 조정하고, 추론은 학습된 가중치로 출력을 생성합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 5

> Azure AI 모델의 작업 유형에 대한 각 문장을 평가하십시오.
>
> 1. **요약 모델**은 오디오를 텍스트로 전사합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. **채팅 완성 모델**은 의미 검색용 임베딩 벡터를 생성하는 전용 모델입니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. **임베딩 모델**은 텍스트의 의미를 나타내는 숫자 벡터를 생성합니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. 아니요 / B. 아니요 / A. 예

**해설**

오디오 전사는 Speech 모델의 역할이고, 채팅 완성과 임베딩은 목적이 다릅니다. 임베딩 모델은 의미 유사도와 검색에 사용할 벡터 표현을 생성합니다.

**시험 포인트**

모델 종류를 출력 형식(텍스트·전사·벡터)으로 구분하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 6

> Microsoft Foundry 포털에서 **여러 모델을 탐색하고 비교한 후 배포**하려면 [선택]을 사용합니다.
>
> **선택지:**
>
> A. 모델 카탈로그
>
> B. 모니터
>
> C. 서비스 엔드포인트
>
> D. 솔루션 템플릿
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 모델 카탈로그

**해설**

모델 카탈로그는 다양한 공급자의 모델을 검색하고 기능을 비교하며 적합한 모델을 선택·배포하는 허브입니다.

![image](../../_assets/images/f9ca6598e25a833eaa5301590824f523_image.png)
**시험 포인트**

모델 발견·비교·배포의 출발점은 모델 카탈로그입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry)

**원본 출처:** (페이지)

</details>

---

## 문제 7 (37번 문제)

> Microsoft Foundry 모델 배포 및 플레이그라운드에 대한 각 문장을 평가하십시오.
>
> 1. 지원되는 **기본 모델은 모델 카탈로그에서 배포**할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. **배포가 필요한 모델은** 플레이그라운드에서 테스트하기 전에 배포를 만들어야 합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. **배포가 완료되면** 플레이그라운드에서 프롬프트를 보내고 응답을 검토할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 예 / A. 예 / A. 예

**해설**

모델 카탈로그에서 지원 모델을 선택해 배포하고, 성공한 배포를 플레이그라운드에 연결해 대화형으로 테스트할 수 있습니다.

**시험 포인트**

카탈로그→배포→플레이그라운드 테스트의 흐름을 기억하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry)

**원본 출처:** (페이지)

</details>

---

## 문제 8

> SDK를 사용하여 **채팅 프롬프트를 전송하는 애플리케이션을 구성하려면** 어떤 정보가 필요합니까?
>
> A. 학습 데이터, 내보낸 세션 및 프로젝트 표시 이름
>
> B. 프로젝트 표시 이름, 학습 데이터 및 작업 유형
>
> C. 내보낸 세션, 엔드포인트 URL 및 작업 유형
>
> D. 자격 증명, 엔드포인트 URL 및 모델 배포 이름
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** D. 자격 증명, 엔드포인트 URL 및 모델 배포 이름

**해설**

클라이언트는 인증 자격 증명, 서비스 엔드포인트, 호출할 모델 배포 이름을 사용해 요청을 보냅니다.

**시험 포인트**

SDK 연결의 세 요소는 인증, 엔드포인트, 배포 이름입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 9

> 모델이 사용 가능한 Azure Function을 **항상 호출하도록 tool_choice**를 설정하려면 [선택]을 사용합니다.
>
> **선택지:**
>
> A. auto
>
> B. none
>
> C. required
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. required

**해설**

tool_choice를 required로 설정하면 모델이 답변만 생성하는 대신 하나 이상의 도구 호출을 수행하도록 강제합니다.

**시험 포인트**

auto는 모델이 선택하고, none은 도구를 막으며, required는 도구 호출을 강제합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 10

> Microsoft Foundry **에이전트의 역할, 행동 방식 및 응답 지침을 정의**하려면 무엇을 구성해야 합니까?
>
> A. 배포 슬롯
>
> B. 임베딩 인덱스
>
> C. 미세 조정 작업
>
> D. 시스템 프롬프트(지침)
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** D. 시스템 프롬프트(지침)

**해설**

시스템 프롬프트 또는 에이전트 지침은 에이전트의 역할, 목표, 어조, 제약 조건과 도구 사용 원칙을 정의합니다.

**시험 포인트**

에이전트가 어떻게 행동해야 하는지는 지침에 작성합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 11

> **에이전트의 지침(instructions)을 사용하는 목적 두 가지**는 무엇입니까? (두 개 선택)
>
> A. 에이전트의 역할과 행동을 정의합니다.
>
> B. 에이전트가 실행되는 Azure 지역을 선택합니다.
>
> C. 모델 배포의 TPM 할당량을 설정합니다.
>
> D. 응답에 적용할 제약 조건과 규칙을 정의합니다.
>
> E. 사용할 기본 모델을 배포합니다.
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 에이전트의 역할과 행동을 정의합니다. / D. 응답에 적용할 제약 조건과 규칙을 정의합니다.

**해설**

지침은 에이전트가 누구처럼 행동하고 무엇을 수행할지 정의하며, 답변 형식·금지 사항·안전 규칙 같은 제약을 제공합니다. 인프라와 모델 배포 설정은 별도 구성입니다.

**시험 포인트**

역할·목표·제약은 지침, 지역·할당량·배포는 리소스 설정입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 12

> 생성형 AI 모델과 프롬프트 설정에 대한 각 문장을 평가하십시오.
>
> 1. 생성형 AI 모델은 **학습한 패턴을 기반으로 시퀀스의 다음 토큰을 예측**합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. **시스템 프롬프트는 모델 응답의 동작과 어조에 영향**을 줄 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. **온도 매개 변수를 높이면 응답이 더 결정론적이고 일관성** 있게 바뀝니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 예 / A. 예 / B. 아니요

**해설**

생성형 모델은 학습된 패턴을 사용해 다음 토큰을 예측합니다. 시스템 프롬프트는 역할과 어조를 조정합니다. 온도를 높이면 일반적으로 출력의 무작위성과 다양성이 커지므로 결정론적 응답은 줄어듭니다.

**시험 포인트**

낮은 온도는 일관성, 높은 온도는 다양성과 연결됩니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)

**원본 출처:** (페이지)

</details>

---

## 문제 13

> 생성형 AI **모델을 배포한 후 애플리케이션은 해당 모델의 [선택]을(를) 호출**하여 요청을 보냅니다.
>
> **선택지:**
>
> A. API 엔드포인트
>
> B. 임베딩 벡터
>
> C. 학습 데이터 집합
>
> D. URL 매개 변수
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. API 엔드포인트

**해설**

배포된 모델은 추론 요청을 받을 수 있는 API 엔드포인트를 제공합니다. 애플리케이션은 인증 정보와 배포 이름 등을 사용해 이 엔드포인트를 호출합니다.

**시험 포인트**

배포된 서비스에 요청을 보내는 진입점은 API 엔드포인트입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview)

**원본 출처:** (페이지)

</details>

---

## 문제 14

> 사용자 문의에 상세한 **서면 설명으로 응답하는 AI 솔루션**을 구축해야 합니다. 어떤 유형의 AI 모델을 사용해야 합니까?
>
> A. 텍스트 생성 모델
>
> B. 이미지 생성 모델
>
> C. 임베딩 모델
>
> D. 음성 인식 모델
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 텍스트 생성 모델

**해설**

사용자의 질문을 이해하고 자연어로 상세한 서면 답변을 생성하려면 텍스트 생성 모델이 필요합니다.

**시험 포인트**

출력 형식이 자연어 문장이면 텍스트 생성 모델을 선택합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 15

> 생성형 AI와 AI 에이전트에 대한 각 문장을 평가하십시오.
>
> 1. 생성형 AI 모델은 각 사용자 요청을 처리하기 전에 **다시 학습**됩니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. AI 에이전트는 **데이터베이스의 답을 복사하여 붙여넣는 방식으로만** 응답합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. AI 에이전트는 생성형 AI 모델을 사용하여 **사용자 입력을 바탕으로 작업을 결정**할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** B. 아니요 / B. 아니요 / A. 예

**해설**

모델은 매 요청 전 재학습되지 않고 배포된 가중치로 추론합니다. 에이전트는 단순 복사가 아니라 모델의 추론과 도구를 이용해 사용자 목표에 필요한 작업을 선택할 수 있습니다.

**시험 포인트**

학습·추론·에이전트의 작업 계획을 구분하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 16

> Foundry Models의 Azure OpenAI를 사용하는 애플리케이션에 **특정 처리량을 미리 할당**해야 합니다. 어떤 배포 유형을 사용해야 합니까?
>
> A. 표준
>
> B. 전역 배치
>
> C. 프로비저닝된
>
> D. 데이터 영역 표준
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. 프로비저닝된

**해설**

프로비저닝된 배포는 예측 가능한 성능을 위해 처리 용량을 프로비저닝된 처리량 단위로 예약하는 방식입니다.

**시험 포인트**

특정·예약·예측 가능한 처리량은 프로비저닝된 배포의 핵심 표현입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/provisioned-throughput)

**원본 출처:** (페이지)

</details>

---

## 문제 17

> **문서 텍스트를 요약**하는 데 사용해야 하는 Azure OpenAI 모델은 무엇입니까?
>
> A. Whisper
>
> B. DALL-E
>
> C. Codex
>
> D. GPT-5
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** D. GPT-5

**해설**

GPT-5와 같은 텍스트 생성 모델은 긴 문서를 이해하고 요점을 압축한 요약을 생성할 수 있습니다. Whisper는 음성, DALL-E는 이미지 생성에 사용됩니다.

**시험 포인트**

텍스트 이해·요약에는 GPT 계열 텍스트 생성 모델을 선택합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 18

> Microsoft Foundry 에이전트의 저장, 테스트 및 게시에 대한 각 문장을 평가하십시오.
>
> 1. 포털에서 **에이전트를 저장하면 에이전트 플레이그라운드에서 테스트할 수 있는 버전이 생성**됩니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. 에이전트 플레이그라운드에서 테스트하려면 **먼저 에이전트를 게시**해야 합니다.
> **선택지:** A. 예 / B. 아니요
>
> 1. **에이전트를 게시하면** 안정적인 엔드포인트 또는 지원되는 채널을 통해 사용할 수 있습니다.
> **선택지:** A. 예 / B. 아니요
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. 예 / B. 아니요 / A. 예

**해설**

에이전트는 개발 단계에서 저장된 버전을 플레이그라운드로 시험할 수 있으므로 사전 게시가 필요하지 않습니다. 게시 단계는 검증된 에이전트를 안정적인 엔드포인트나 지원 채널에서 사용하도록 승격합니다.

**시험 포인트**

개발 중 테스트와 프로덕션 게시 단계를 구분하세요.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/development-lifecycle)

**원본 출처:** (페이지)

</details>

---

## 문제 19

> Microsoft Foundry 포털에서 **Agent1을 만들고 배포한 후** 플레이그라운드에서 테스트합니다. 테스트가 에이전트의 실제 동작을 반영하도록 플레이그라운드는 무엇을 사용합니까?
>
> A. 배포되지 않은 마지막 저장 구성 초안
>
> B. 지침과 도구가 제거된 기본 모델 동작
>
> C. Agent1의 구성
>
> D. 플레이그라운드에서 임의로 생성한 기본 구성
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. Agent1의 구성

**해설**

플레이그라운드는 선택한 에이전트의 모델, 지침, 도구 등 Agent1에 저장된 구성을 사용해 동작을 테스트합니다.

**시험 포인트**

에이전트 테스트는 기본 모델만이 아니라 에이전트 구성을 반영해야 합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/development-lifecycle)

**원본 출처:** (페이지)

</details>

---

## 문제 20

> Microsoft Foundry SDK로 에이전트를 호출할 애플리케이션을 개발하고 있습니다. **에이전트 ID를 확인하려면** 어떻게 해야 합니까?
>
> A. 도구 카탈로그에서 도구 이름을 복사합니다.
>
> B. 모델 카탈로그에서 모델 패밀리 이름을 복사합니다.
>
> C. Foundry 플레이그라운드에서 코드를 선택하고 환경 변수 값을 확인합니다.
>
> D. Foundry 포털에서 프로젝트 이름만 복사합니다.
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** C. Foundry 플레이그라운드에서 코드를 선택하고 환경 변수 값을 확인합니다.

**해설**

플레이그라운드의 코드 보기에는 현재 에이전트를 프로그래밍 방식으로 호출하는 데 필요한 식별자와 환경 변수 구성이 제공됩니다.

**시험 포인트**

프로젝트 이름·모델 이름·에이전트 ID는 서로 다른 식별자입니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview)

**원본 출처:** (페이지)

</details>

---

## 문제 21

> Microsoft Foundry SDK를 사용하는 애플리케이션에서 **프로젝트의 배포, 에이전트 및 인덱스 같은 리소스에 접근하려면** [선택] 클래스를 사용합니다.
>
> **선택지:**
>
> A. AIProjectClient
>
> B. ChatCompletionsClient
>
> C. FoundryLocalManager
>
> D. ModelCatalogClient
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** A. AIProjectClient

**해설**

AIProjectClient는 Microsoft Foundry 프로젝트 리소스에 대한 인증된 진입점을 제공하며 배포, 연결, 인덱스와 관련된 작업에 접근할 수 있습니다.

**시험 포인트**

프로젝트 수준 리소스를 다룰 때는 AIProjectClient를 선택합니다.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.aiprojectclient?view=azure-python)

**원본 출처:** (페이지)

</details>

---

## 문제 22

> **생성형 AI 모델의 두 가지 유형**은 무엇입니까? 정답은 각각 완전한 솔루션을 나타냅니다. (두 개 선택)
>
> A. 자연어 처리
>
> B. 트랜스포머
>
> C. Computer Vision
>
> D. GPT
>
> E. DALL-E
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답:** D. GPT / E. DALL-E

**해설**

GPT는 프롬프트를 바탕으로 텍스트를 생성하는 모델이고, DALL-E는 텍스트 설명으로 새로운 이미지를 생성하는 모델로, 둘 다 생성형 AI 모델입니다. 자연어 처리와 Computer Vision은 AI 워크로드(작업 영역)의 이름이며, 트랜스포머는 GPT 등이 기반으로 하는 신경망 아키텍처일 뿐 그 자체로 완성된 생성형 AI 모델이 아닙니다.

**시험 포인트**

"모델"을 묻는 문제에서 워크로드(NLP·Computer Vision)와 아키텍처(트랜스포머)를 걸러내세요. 텍스트 생성=GPT, 이미지 생성=DALL-E.

**Microsoft 공식 학습 자료**

[Microsoft Learn에서 확인하기 ↗](https://learn.microsoft.com/en-us/azure/foundry/openai/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 23

> **Microsoft Foundry에서** **특정 역할과 행동****을 따라야 하는 AI 에이전트를 만들고 있습니다. 무엇을 구성해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. system instructions
>
> B. temperature
>
> C. tokens per minute (TPM)
>
> D. max completion tokens
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A. system instructions**

AI 에이전트에게 "너는 이런 역할이고, 이렇게 행동해야 해"라고 알려주는 방법이 바로 system instructions(시스템 지침)예요. 새로 입사한 직원에게 주는 업무 매뉴얼과 비슷해요 — "고객 문의에 친절하게 답하되, 회사 정책과 관련 없는 이야기는 하지 마라"처럼 에이전트가 지켜야 할 역할·말투·행동 규칙을 미리 정해두는 것이죠. 한 번 설정해두면 대화가 이어지는 내내 에이전트가 그 규칙을 계속 따르게 됩니다.

**오답 노트:** temperature는 답변이 얼마나 창의적이고 다양하게 나올지를 조절하는 다이얼 같은 설정이지, 역할을 정하는 게 아니에요. TPM(분당 토큰 수)은 서비스가 1분 동안 처리할 수 있는 처리량 한도이고, max completion tokens는 답변의 최대 길이를 제한하는 값이에요. 셋 다 ‘얼마나’를 조절할 뿐, ‘누구처럼 행동해야 하는지’는 정하지 않습니다.

**시험 포인트:** 행동 지침과 생성·배포 매개변수를 혼동하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Foundry Agent Service overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 24

> **시스템 프롬프트에 대한 다음 각 문장에 대해, 문장이 참이면 예를, 그렇지 않으면 아니오를 선택하세요.**
>
> **1.** 시스템 프롬프트는 사용자를 인증하는 데 사용할 수 있다.
>
> **2.** 시스템 프롬프트는 분당 토큰 수(TPM)를 줄이는 데 사용된다.
>
> **3.** 시스템 프롬프트는 생성형 AI 모델의 행동을 안내한다.
>
> ✓ 각 문장에 대해 A(예) 또는 B(아니오)를 선택하세요.
>
> A. 예
>
> B. 아니오
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 B. 아니오 / 2번 B. 아니오 / 3번 A. 예**

시스템 프롬프트는 회사로 치면 ‘직원 행동 강령’과 비슷해요. AI가 어떤 역할을 맡고, 어떤 태도로, 어떤 규칙 안에서 답해야 하는지를 정해주는 것이죠. 그런데 이건 어디까지나 ‘AI에게 주는 지침’일 뿐, 실제로 로그인한 사람이 누구인지 확인하는 인증 기능은 아니에요. 그래서 첫 번째 문장(사용자 인증에 사용)은 아니오입니다. 마찬가지로 시스템 프롬프트는 서비스가 1분에 처리할 수 있는 토큰량(TPM)을 조절하는 기능도 아니라서, 두 번째 문장도 아니오예요. 반면 세 번째 문장처럼 ‘모델이 어떻게 행동할지 방향을 잡아주는 것’은 시스템 프롬프트의 핵심 역할이 맞기 때문에 예입니다.

**시험 포인트:** 프롬프트를 보안 통제나 할당량 설정으로 오해하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Foundry Agent Service overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 25

> **생성형 AI 모델에 프롬프트를 지정할 때** **지침(instructions)은 어떤 두 가지 목적****으로 사용됩니까? 정답은 각각 완전한 해결책을 나타냅니다.**
>
> ✓ 정답을 두 개 선택하세요.
>
> A. 에이전트의 역할과 행동을 정의한다
>
> B. 모델을 선택한다
>
> C. Azure 지역을 정의한다
>
> D. 분당 토큰 수(TPM) 할당량을 정의한다
>
> E. 모델 응답에 대한 제약을 정의한다
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A. 에이전트의 역할과 행동을 정의한다 E. 모델 응답에 대한 제약을 정의한다**

생성형 AI에게 주는 지침(instructions)은 크게 두 가지 역할을 해요. 첫째는 ‘너는 이런 역할이고 이렇게 행동해’라며 정체성과 행동 방식을 정해주는 것(에이전트의 역할과 행동 정의)이고, 둘째는 ‘이런 내용은 답하지 마’, ‘이 형식으로만 답해’처럼 응답에 울타리를 쳐주는 것(모델 응답에 대한 제약 정의)이에요. 이 두 가지가 합쳐지면 AI가 ‘누구처럼, 어떤 범위 안에서’ 말해야 하는지가 분명해집니다.

**오답 노트:** 모델을 선택하는 것, Azure 지역을 정하는 것, TPM 할당량을 정하는 것은 전부 ‘지침(프롬프트)’이 아니라 배포·인프라 설정 단계에서 결정하는 항목이에요. 즉 AI에게 말로 알려주는 지침이 아니라 Azure 포털이나 배포 설정 화면에서 정하는 것들이라, 지침의 목적과는 다릅니다.

**시험 포인트:** 프롬프트 설정과 인프라 설정을 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Foundry Agent Service overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 26

> **에이전트의 역할과 행동****을 정의하려면 다음 중 무엇을 구성해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. 배포 슬롯
>
> B. 임베딩 인덱스
>
> C. 미세 조정 작업
>
> D. 시스템 프롬프트
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: D. 시스템 프롬프트**

에이전트에게 ‘너는 이런 역할이고 이렇게 행동해야 해’라고 알려주는 것, 이게 바로 시스템 프롬프트의 역할이에요. 앞서 나온 system instructions와 사실상 같은 개념으로, 에이전트의 정체성과 행동 규칙을 정하는 가장 직접적인 방법입니다.

**오답 노트:** 배포 슬롯은 앱의 테스트용/운영용 버전을 나누는 배포 환경 개념이고, 임베딩 인덱스는 문서를 의미 기반으로 검색하기 위한 벡터 저장소예요. 미세 조정 작업은 모델 자체의 내부 가중치를 추가 학습으로 바꾸는 것이라, 셋 다 ‘역할과 행동을 정의’하는 것과는 성격이 다릅니다.

**시험 포인트:** 모델 학습과 실행 시점의 행동 지침을 혼동하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Foundry Agent Service overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 27

> **my-mini-gpt라는 배포 이름****을 사용하여** **Resource1이라는 Azure OpenAI 리소스****에 gpt-4.1-mini를 배포했습니다. 코드를 완성하세요.**
>
> ✓ 각 항목에 대해 아래 보기에서 정답을 하나씩 선택하세요. 같은 보기를 여러 번 선택할 수 있습니다.
>
> **1.** base_url="[https://__.openai.azure.com/openai/v1/](https://__.openai.azure.com/openai/v1/)"
>
> **2.** response = client.responses.create(model="__", ...)
>
> A. gpt-4.1-mini
>
> B. my-mini-gpt
>
> C. project1
>
> D. resource1
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 D. resource1 / 2번 B. my-mini-gpt**

Azure OpenAI를 코드로 호출할 때는 두 가지를 헷갈리기 쉬워요. 하나는 ‘어느 주소로 요청을 보낼지’(엔드포인트 URL 안의 리소스 이름)이고, 다른 하나는 ‘그 안에서 어떤 배포를 쓸지’(model 값)예요. 이 문제에서는 Resource1이라는 이름으로 Azure OpenAI 리소스를 만들었으니 URL에는 resource1이 들어가고, gpt-4.1-mini 모델을 my-mini-gpt라는 이름으로 배포했으니 실제 요청의 model 값에는 원본 모델 이름이 아니라 내가 붙인 배포 이름인 my-mini-gpt를 써야 해요. gpt-4.1-mini는 ‘자동차 차종’이고 my-mini-gpt는 그 차에 붙인 ‘내 차 번호판’ 같은 거라, 실제로 부를 때는 번호판(배포 이름)을 사용하는 것과 같습니다.

**오답 노트:** project1은 이 문제에서 언급된 적 없는 프로젝트 이름이라 관련이 없고, gpt-4.1-mini는 원본 모델 이름이라 URL이나 model 값 어디에도 그대로 쓰이지 않아요(그 이름으로 배포는 했지만, 실제 호출 시엔 배포 이름을 사용합니다).

**시험 포인트:** 기본 모델 이름과 Azure 배포 이름을 혼동하지 않아야 합니다.

**Microsoft 공식 학습 자료**

![image](../../_assets/images/dc9a6598e25a83d2891d01fbe206fb82_image.png)
[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 28

> **각 문장에 대해, 문장이 참이면 예를, 그렇지 않으면 아니오를 선택하세요.**
>
> **1.** 생성형 AI 모델은 모든 사용자 요청 이전에 다시 학습된다.
>
> **2.** AI 에이전트는 데이터베이스에서 답을 그대로 복사할 뿐이다.
>
> **3.** AI 에이전트는 생성형 AI 모델을 사용하여 입력에 따라 수행할 행동을 결정할 수 있다.
>
> ✓ 각 문장에 대해 A(예) 또는 B(아니오)를 선택하세요.
>
> A. 예
>
> B. 아니오
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 B. 아니오 / 2번 B. 아니오 / 3번 A. 예**

AI 모델은 사람이 질문할 때마다 그 자리에서 다시 공부(재학습)하지 않아요. 학습은 이미 예전에 끝났고, 지금 하는 일은 그 학습된 지식을 바탕으로 ‘추론’하는 것뿐이에요. 그래서 첫 번째 문장은 아니오입니다. 또한 에이전트가 데이터베이스에서 답을 그대로 복사해서 보여주는 단순한 기계도 아니에요 — 상황에 따라 판단하고 필요한 도구를 골라 쓸 수 있는 능력이 있으니 두 번째 문장도 아니오고요. 반대로 세 번째 문장처럼 ‘생성형 AI 모델을 이용해 입력에 따라 행동을 결정한다’는 것은 에이전트의 실제 동작 방식과 정확히 일치하므로 예입니다.

**시험 포인트:** 학습과 추론을 구분하고 에이전트를 단순 데이터 복사 시스템으로 이해하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Foundry Agent Service overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 29

> **각 문장에 대해, 문장이 참이면 예를, 그렇지 않으면 아니오를 선택하세요.**
>
> **1.** 사용자 프롬프트에 대한 응답 생성은 추론 중에 이루어진다.
>
> **2.** 생성형 AI 모델은 학습 데이터의 문서를 그대로 복사한다.
>
> **3.** 모델은 학습된 패턴을 기반으로 다음 토큰을 예측하여 출력을 만든다.
>
> ✓ 각 문장에 대해 A(예) 또는 B(아니오)를 선택하세요.
>
> A. 예
>
> B. 아니오
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 A. 예 / 2번 B. 아니오 / 3번 A. 예**

생성형 AI가 답을 만들어내는 순간은 ‘추론’ 단계예요. 사용자가 질문을 던지면 그 시점에 모델이 답을 생성하니까 첫 번째 문장은 예가 맞습니다. 그런데 이때 모델이 학습 데이터에 있던 문서를 토씨 하나 안 틀리고 그대로 복사해서 보여주는 건 아니에요 — 실제로는 학습한 ‘패턴’을 바탕으로 새로운 문장을 만들어내는 것이라 두 번째 문장은 아니오입니다. 세 번째 문장처럼 ‘학습된 패턴을 바탕으로 다음에 올 단어(토큰)를 예측해서 출력을 만든다’는 설명이 실제 생성형 AI의 작동 원리와 정확히 일치하므로 예입니다.

**시험 포인트:** 생성형 모델과 검색 데이터베이스의 동작을 혼동하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Fundamentals of generative AI](https://learn.microsoft.com/en-us/training/modules/fundamentals-generative-ai/)

**원본 출처:** (페이지)

</details>

---

## 문제 30

> **생성형 AI** **응답의 비용을 줄이고 응답을 정해진 길이 이내로 유지****하려면 어떤 매개변수를 구성해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. Top P
>
> B. Temperature
>
> C. Max Completion Tokens
>
> D. Model version settings
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: C. Max Completion Tokens**

AI의 답변이 너무 길어지면 그만큼 비용도 늘어나요. ‘답변은 최대 여기까지만 만들어라’라고 상한선을 그어주는 설정이 바로 Max Completion Tokens(최대 완료 토큰)예요. 이걸 낮게 설정하면 AI가 아무리 할 말이 많아도 정해진 길이에서 답변을 멈추게 되어, 자연스럽게 비용도 줄고 응답 길이도 예측 가능해집니다.

**오답 노트:** Top P와 Temperature는 둘 다 ‘답변이 얼마나 다양하고 창의적으로 나올지’를 조절하는 값이지, 답변의 길이나 비용 상한을 정하는 게 아니에요. Model version settings는 어떤 버전의 모델을 쓸지 고르는 것이라 길이 제한과는 관련이 없습니다.

**시험 포인트:** Temperature와 Top P는 다양성에 영향을 주지만 출력 길이를 직접 제한하지 않습니다.

**Microsoft 공식 학습 자료**

[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 313

> **제품 설명과 타겟 고객 프로필로부터 마케팅** **이메일 초안을 생성****하려면 어떤 워크로드를 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. 음성 인식
>
> B. 텍스트 분류
>
> C. 생성형 AI
>
> D. 컴퓨터 비전
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: C. 생성형 AI**

제품 설명과 고객 특성이라는 재료를 던져주면, 그걸 바탕으로 세상에 없던 새로운 이메일 문장을 만들어내는 작업이에요. 기존 데이터를 분류하거나 분석하는 게 아니라 ‘새로운 콘텐츠를 창조’하는 것이 핵심이기 때문에 생성형 AI가 정답입니다.

**오답 노트:** 음성 인식은 말을 텍스트로 바꾸는 것이고, 텍스트 분류는 기존 글을 미리 정한 카테고리에 나누는 것이고, 컴퓨터 비전은 이미지를 이해하는 기술이라, 셋 다 ‘새 이메일 문장을 만드는’ 이번 상황과는 맞지 않습니다.

**시험 포인트:** 텍스트 처리와 텍스트 생성을 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Fundamentals of generative AI](https://learn.microsoft.com/en-us/training/modules/fundamentals-generative-ai/)

**원본 출처:** (페이지)

</details>

---

## 문제 32

> **각 문장에 대해, 문장이 참이면 예를, 그렇지 않으면 아니오를 선택하세요.**
>
> **1.** Temperature는 모델을 배포하기 전에 구성된다.
>
> **2.** 추론 중 model 값은 요청을 특정 배포로 라우팅한다.
>
> **3.** 배포 후에는 코드와 테스트 도구를 모두 사용하여 모델과 상호작용할 수 있다.
>
> ✓ 각 문장에 대해 A(예) 또는 B(아니오)를 선택하세요.
>
> A. 예
>
> B. 아니오
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 B. 아니오 / 2번 A. 예 / 3번 A. 예**

Temperature 같은 값은 모델을 미리 배포할 때 고정해두는 게 아니라, **실제로 질문을 보낼 때(추론 요청) 그때그때 지정하는 값**이에요. 그래서 첫 번째 문장은 아니오입니다. <br>
반면 Azure OpenAI에 요청을 보낼 때 model 자리에 적는 값은 원본 모델 이름이 아니라 ‘**내가 배포하면서 붙인 이름(배포 이름)**’을 가리키는 것이라 두 번째 문장은 예가 맞고요. <br>
한 번 배포해둔 모델은 **Foundry의 플레이그라운드에서 테스트**해볼 수도 있고, 실제 코드로 호출할 수도 있으니 세 번째 문장도 예입니다.

**시험 포인트:** 배포 설정과 추론 요청 설정을 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 33

> **다음 문장을 완성하세요:** **사용자 입력으로부터 새로운 콘텐츠를 만드는 AI** **워크로드는 다음의 예입니다:**
>
> ✓ 정답을 선택하세요.
>
> A. 콘텐츠 이해
>
> B. 생성형 AI
>
> C. 정보 추출
>
> D. 텍스트 분석
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 생성형 AI**

사용자의 입력을 재료 삼아 이전에 없던 완전히 새로운 콘텐츠(텍스트, 이미지, 코드 등)를 만들어내는 워크로드가 생성형 AI예요. ‘만들어낸다’는 동작이 핵심 키워드입니다.

**오답 노트:** 콘텐츠 이해와 정보 추출은 이미 있는 문서나 미디어에서 의미와 정보를 뽑아내는 것이고, 텍스트 분석은 문장의 감정이나 핵심어를 파악하는 것이라, 셋 다 ‘기존 콘텐츠를 이해’하는 쪽이지 ‘새로 만드는’ 쪽이 아닙니다.

**시험 포인트:** 기존 콘텐츠 분석과 새 콘텐츠 생성을 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Fundamentals of generative AI](https://learn.microsoft.com/en-us/training/modules/fundamentals-generative-ai/)

**원본 출처:** (페이지)

</details>

---

## 문제 34

> **배포된 생성형 AI 모델을 호출하려면** **애플리케이션에 어떤 정보가 필요합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. 내보낸 플레이그라운드 세션 기록
>
> B. 모델 학습 데이터셋
>
> C. Foundry 프로젝트 표시 이름
>
> D. 모델 엔드포인트와 인증 자격 증명
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: D. 모델 엔드포인트와 인증 자격 증명**

배포해 놓은 AI 모델을 앱에서 실제로 불러 쓰려면 딱 두 가지가 꼭 필요해요. 첫째는 ‘어디로 요청을 보낼지’ 주소(엔드포인트), 둘째는 ‘내가 이걸 쓸 권한이 있다’는 걸 증명하는 열쇠(API 키나 Microsoft Entra 인증 정보)예요. 이 둘이 있어야 앱이 실제로 모델과 통신할 수 있습니다.

**오답 노트:** 플레이그라운드 세션 기록은 그저 이전에 테스트했던 내역일 뿐 호출에 필요한 정보가 아니고, 모델 학습 데이터셋은 모델을 만들 때 쓰인 자료라 호출과 무관해요. Foundry 프로젝트의 표시 이름도 그냥 사람이 알아보기 쉬운 이름표일 뿐, 실제 API 연결에 쓰이는 값이 아닙니다.

**시험 포인트:** 프로젝트 표시 이름과 실제 API 엔드포인트를 혼동하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

**원본 출처:** (페이지)

</details>

---

## 문제 35

> **tool_choice****에 대한 다음 각 문장에 대해, 문장이 참이면 예를, 그렇지 않으면 아니오를 선택하세요.**
>
> **1.** auto는 에이전트가 도구 호출 여부를 결정하도록 허용한다.
>
> **2.** none은 모델이 도구 호출 여부를 결정하도록 허용한다.
>
> **3.** required는 매 실행마다 하나 이상의 도구 호출을 강제한다.
>
> ✓ 각 문장에 대해 A(예) 또는 B(아니오)를 선택하세요.
>
> A. 예
>
> B. 아니오
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 A. 예 / 2번 B. 아니오 / 3번 A. 예**

tool_choice는 에이전트가 도구(함수, 검색 등)를 쓸지 말지를 조절하는 설정이에요. auto 로 설정하면 ‘모델이 알아서 필요할 때만 도구를 쓰도록’ 맡기는 것이니 첫 번째 문장은 예입니다. 반면 none 은 이름 그대로 도구 사용을 아예 금지하는 옵션이라, ‘모델이 판단해서 쓴다’는 두 번째 문장 설명과는 반대라서 아니오예요. required 는 ‘무조건 도구를 한 번 이상 써야 한다’고 강제하는 옵션이라 세 번째 문장은 예가 맞습니다.

**시험 포인트:** none을 자동 선택으로 해석하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Foundry Agent Service overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 36

> **에이전트가 사용자 입력에 응답할 때** **항상 Azure 함수를 호출****해야 한다면 tool_choice를 무엇으로 설정해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. required
>
> B. auto
>
> C. none
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A. required**

‘항상 Azure 함수를 호출해야 한다’는 조건은 곧 ‘선택의 여지 없이 반드시 도구를 써야 한다’는 뜻이에요. 이런 강제성을 주는 설정이 바로 required 입니다.

**오답 노트:** auto 는 모델이 상황에 따라 도구를 쓸지 말지 스스로 판단하게 두는 것이라 ‘항상’이라는 조건에 맞지 않고, none 은 도구 사용 자체를 막아버리는 정반대의 설정이라 답이 될 수 없습니다.

**시험 포인트:** 항상 호출해야 하는 요구사항에는 auto가 아니라 required를 사용합니다.

**Microsoft 공식 학습 자료**

[Foundry Agent Service overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

**원본 출처:** (페이지)

</details>

---

## 문제 37

> **Microsoft Foundry의 모델에 대한 다음 각 문장에 대해, 문장이 참이면 예를, 그렇지 않으면 아니오를 선택하세요.**
>
> **1.** 모델은 배포되기 전에 반드시 미세 조정되어야 한다.
>
> **2.** 모델 카탈로그의 모델은 배포 후에만 테스트할 수 있다.
>
> **3.** 모델은 재학습된 후에만 배포할 수 있다.
>
> ✓ 각 문장에 대해 A(예) 또는 B(아니오)를 선택하세요.
>
> A. 예
>
> B. 아니오
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 B. 아니오 / 2번 B. 아니오 / 3번 B. 아니오**

Foundry의 모델 카탈로그에 있는 모델들은 이미 대규모 데이터로 사전 학습이 끝난 상태예요. 그래서 첫 번째 문장처럼 ‘배포 전에 반드시 미세 조정해야 한다’는 건 사실이 아니라 아니오입니다. 두 번째 문장 ‘모델 카탈로그의 모델은 배포 후에만 테스트할 수 있다’도 틀렸어요 — 카탈로그 안에서 모델 카드, 벤치마크, 상세 정보를 미리 확인하고 비교할 수 있으니까요. 세 번째 문장 ‘재학습된 후에만 배포할 수 있다’도 마찬가지로 사실이 아니에요. 기본 상태 그대로도 얼마든지 배포해서 쓸 수 있고, 미세 조정은 필요할 때만 추가로 선택하는 옵션일 뿐입니다.

**시험 포인트:** 파운데이션 모델 사용에 재학습이 항상 필수라고 생각하지 않아야 합니다.

**Microsoft 공식 학습 자료**

[Microsoft Foundry Models overview](https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview)

**원본 출처:** (페이지)

</details>

---

## 문제 38

> **Microsoft Foundry evaluator에 대한 다음 각 문장에 대해, 문장이 참이면 예를, 그렇지 않으면 아니오를 선택하세요.**
>
> **1.** Evaluator는 **토큰 제한 구성을 대체**한다.
>
> **2.** Evaluator는 생성형 AI **응답의 품질과 안전성을 평가**할 수 있다.
>
> **3.** Evaluator는 품질 문제가 발견되면 배포된 모델을 **자동으로 재학습**시킨다.
>
> ✓ 각 문장에 대해 A(예) 또는 B(아니오)를 선택하세요.
>
> A. 예
>
> B. 아니오
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 1번 B. 아니오 / 2번 A. 예 / 3번 B. 아니오**

Foundry의 Evaluator는 AI 응답의 품질과 안전성을 ‘측정하고 점수 매기는’ 도구예요. 그래서 두 번째 문장(품질과 안전성 평가 가능)은 예가 맞습니다. 하지만 Evaluator가 토큰 제한을 대신 설정해주거나(첫 번째 문장), 문제를 발견했다고 해서 모델을 자동으로 다시 학습시켜주는(세 번째 문장) 것은 아니에요 — 문제를 찾아내는 것과 그 문제를 고치는 것은 별개의 일이라서, 두 문항 모두 아니오입니다.

**시험 포인트:** 평가 도구를 자동 수정 또는 자동 학습 시스템으로 과대 해석하지 않아야 합니다.

![image](../../_assets/images/2b9a6598e25a83469459813ed0af2501_image.png)
**Microsoft 공식 학습 자료**

[Generative AI evaluators](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/evaluation-evaluators/gen-ai-evaluators)

**원본 출처:** (페이지)

</details>

---

## 문제 39

> **다음 문장을 완성하세요: Microsoft Foundry에서** **여러 공급자의 모델을 비교하고 배포하는 데 사용****되는 위치는 다음과 같습니다:**
>
> ✓ 정답을 선택하세요.
>
> A. Model catalog
>
> B. Monitor page
>
> C. Service endpoints page
>
> D. Solution templates page
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: Model catalog**

여러 회사(Microsoft, OpenAI 등)가 만든 다양한 모델을 한곳에서 둘러보고, 각 모델의 특징을 확인한 뒤 배포까지 시작할 수 있는 중심 장소가 Model catalog예요. 여러 브랜드의 제품이 모여있는 쇼핑몰에서 물건을 고르는 것과 비슷합니다.

**오답 노트:** Monitor page는 이미 배포한 모델이 잘 작동하고 있는지 운영 상태를 확인하는 곳이고, Service endpoints page는 호출 주소를 확인하는 곳이고, Solution templates page는 미리 만들어진 솔루션 예제를 보는 곳이라, ‘모델을 찾고 비교하고 배포 시작’이라는 목적과는 다른 용도입니다.

**시험 포인트:** 모니터링 페이지와 모델 탐색 및 배포 페이지를 구분해야 합니다.

**Microsoft 공식 학습 자료**

[Microsoft Foundry Models overview](https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview)

**원본 출처:** (페이지)

</details>

---

## 문제 40

> **생성형 AI 솔루션을 위해 대규모 언어 모델의** **예상 비용과 성능을 비교****하고 싶습니다. Microsoft Foundry 포털에서 어떤 기능을 사용해야 합니까?**
>
> ✓ 정답을 하나 선택하세요.
>
> A. Compliance
>
> B. Evaluator catalog
>
> C. Tools
>
> D. Model leaderboard
>

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: D. Model leaderboard**

여러 대규모 언어 모델의 예상 비용과 성능을 나란히 놓고 비교하고 싶을 때 쓰는 기능이 Model leaderboard예요. 여러 모델의 벤치마크 점수, 품질, 비용 관련 정보를 한 화면에서 비교할 수 있게 해줍니다.

**오답 노트:** Compliance는 규정 준수와 관련된 정보를 보는 곳이고, Evaluator catalog는 응답의 품질을 평가할 평가 도구를 고르는 곳이지 모델 가격표가 아니에요. Tools는 에이전트가 쓸 수 있는 도구 목록을 보는 곳이라, ‘여러 모델의 비용·성능 비교’라는 목적과는 다른 기능입니다.

**시험 포인트:** Evaluator catalog는 응답 평가기 목록이며, 여러 모델의 비용·성능 벤치마크를 비교하는 Model leaderboard와 다릅니다.

![image](../../_assets/images/8aaa6598e25a82ff9343813a4e98f8b5_image.png)
**Microsoft 공식 학습 자료**

[Model benchmarks and leaderboards in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/model-benchmarks)

**원본 출처:** (페이지)

</details>
