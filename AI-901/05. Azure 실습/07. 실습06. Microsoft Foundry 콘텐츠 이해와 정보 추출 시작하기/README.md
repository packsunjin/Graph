# 실습06. Microsoft Foundry 콘텐츠 이해와 정보 추출 시작하기

> **이 실습의 위치: AI-901 과정 → Microsoft Foundry 콘텐츠 이해와 정보 추출 시작하기**
>
> Azure Content Understanding을 사용해 문서에서 텍스트와 레이아웃을 읽고, 영수증의 값을 업무 필드로 추출한 뒤 JSON 결과와 Python SDK 코드까지 확인하는 실습이에요.
>

## 📌 실습 정보

| 항목 | 내용 |
|---|---|
| 실습 주제 | OCR/Read · 문서 레이아웃 분석 · 영수증 필드 추출 · JSON 결과 · Python SDK |
| 난이도 | 200 (기초 이상 · 따라 하기 중심) |
| 예상 소요 시간 | 약 25분 |
| 필요 환경 | Azure 구독 · Microsoft Foundry 리소스 생성 권한 · Content Understanding 지원 지역 · 웹 브라우저 |
| 원본 실습 | [Get started with information extraction in Microsoft Foundry](https://github.com/MicrosoftLearning/mslearn-ai-fundamentals/blob/main/Instructions/Exercises/06a-content-understanding.md) |

> **지원 지역을 먼저 확인하세요**
>
> Content Understanding은 모든 지역에서 동일하게 제공되지 않을 수 있어요. 프로젝트 생성 시 **West US, Sweden Central, Australia East** 또는 [공식 지원 지역 목록](https://learn.microsoft.com/azure/ai-services/content-understanding/language-region-support)에 포함된 지역을 선택하세요.
>

> **화면이 스크린샷과 다를 수 있어요!**
>
> Microsoft Foundry와 Content Understanding은 계속 업데이트됩니다. 실제 메뉴 위치, 분석기 이름, 탭 구성과 예제 문서가 이미지와 조금 다를 수 있어요. 같은 기능의 메뉴를 찾아 진행하면 됩니다. 😊
>

## 🎯 실습 목표

이 실습을 마치면 다음을 할 수 있어요.

- 🏗️ Content Understanding을 사용할 수 있는 Microsoft Foundry 프로젝트를 만들 수 있어요.
- 🔤 **OCR/Read** 분석기로 문서의 텍스트를 추출할 수 있어요.
- 📐 **Layout** 분석기로 문단, 표와 문서 구조를 확인할 수 있어요.
- 🧾 **Receipt** 분석기로 영수증의 값을 의미 있는 업무 필드로 매핑하는 방식을 설명할 수 있어요.
- 🧩 Markdown, Paragraphs, Tables, Fields와 Result 탭의 차이를 구분할 수 있어요.
- 🧑‍💻 Python SDK에서 분석 요청과 비동기 결과 처리가 어떻게 이루어지는지 설명할 수 있어요.
## 🧠 미리 알아두기

- **비정형 콘텐츠(Unstructured content)** : 문서, 이미지, 음성, 영상처럼 고정된 데이터베이스 열과 행으로 바로 표현하기 어려운 콘텐츠예요.
- **Content Understanding** : 비정형·멀티모달 콘텐츠를 분석해 텍스트, 구조, 분류와 업무 필드를 JSON 같은 구조화 데이터로 변환하는 Azure AI 서비스예요.
- **OCR(Optical Character Recognition)** : 이미지나 스캔 문서 속 글자를 기계가 처리할 수 있는 텍스트로 변환하는 기술이에요.
- **레이아웃 분석** : 텍스트만 추출하는 것을 넘어 제목, 문단, 표, 셀과 위치 관계를 해석하는 작업이에요.
- **필드 추출(Field extraction)** : `MerchantName`, `Total`, `TransactionDate`처럼 문서의 값을 정해진 업무 항목에 연결하는 작업이에요.
- **신뢰도 점수(Confidence score)** : 추출하거나 해석한 결과가 맞을 가능성을 수치로 나타낸 값이에요.
- **소스 그라운딩(Source grounding)** : 추출 결과가 원본 문서의 어느 위치와 내용에서 나온 것인지 연결하는 정보예요.
- **스키마(Schema)** : 추출할 필드의 이름, 데이터 형식, 필수 여부와 구조를 정의해 Content Understanding의 분석 결과가 일관된 형태로 반환되도록 하는 설계도예요.
## ✅ 시작 전 체크리스트

- [ ] ☁️ Azure 구독이 있는 계정으로 Microsoft Foundry에 로그인할 수 있어요.
- [ ] 🔑 리소스 그룹과 Foundry 리소스를 만들 권한이 있어요.
- [ ] 🌍 Content Understanding 지원 지역을 선택할 수 있어요.
- [ ] 💻 크롬 또는 엣지 브라우저를 준비했어요.
- [ ] 🔐 실제 개인정보나 회사 기밀 문서 대신 제공된 샘플만 사용할 준비가 되었어요.
> **비용·개인정보·API 키 안내**
>
> 분석 요청에는 사용량에 따른 요금이 발생할 수 있어요. 실제 학생·고객·직원의 개인정보나 기밀 문서를 업로드하지 말고, API 키는 워크북·과제·화면 캡처에 기록하지 마세요. 실습이 끝나면 마지막 **🧹 정리하기** 단계까지 완료해 주세요.
>

---

# 👣 Task 1. Microsoft Foundry 프로젝트 만들기

Content Understanding을 지원하는 지역에 프로젝트를 만들어요.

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
| Region | West US · Sweden Central · Australia East 또는 공식 지원 지역 |

> **권한이나 리소스 설정 오류가 발생한다면**
>
> 구독 정책에 따라 권장 리소스 자동 설정 옵션을 해제해야 할 수 있어요. 프로젝트가 목록에 바로 보이지 않으면 페이지를 새로 고침해 보세요.
>

- 3️⃣ 프로젝트 생성이 완료되면 프로젝트 목록에서 새 프로젝트를 선택해 홈 화면을 열어요. 제안이나 빠른 시작 창이 표시되면 닫아요.
![Microsoft Foundry 프로젝트 홈 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry-portal-home.png)
### ✍️ 내 프로젝트 정보

| 항목 | 내 설정 |
|---|---|
| 프로젝트 이름 |  |
| 리소스 그룹 |  |
| 지역 |  |

---

# 👣 Task 2. Content Understanding 플레이그라운드 열기

- 1️⃣ Foundry 상단 메뉴에서 **Build**를 선택해요.
- 2️⃣ 왼쪽 메뉴에서 **Deployments**를 선택하고, 페이지 상단에서 **AI Services**를 선택해요.
- 3️⃣ AI Services 목록에서 **Content Understanding**을 선택해 플레이그라운드를 열어요.
![Content Understanding 플레이그라운드](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/content-understanding.png)
### 🔍 중간 점검 퀴즈 1

Q. Content Understanding이 단순한 OCR 도구와 다른 점은 무엇일까요?

<details>
<summary>정답 확인하기</summary>

OCR은 주로 글자를 텍스트로 변환하지만, Content Understanding은 텍스트뿐 아니라 문서 구조, 표, 의미 있는 업무 필드, 신뢰도와 원본 위치까지 구조화해 반환할 수 있어요.

</details>

---

# 👣 Task 3. OCR/Read로 문서의 글자 읽기

먼저 문서에서 원시 텍스트를 추출해요.

- 1️⃣ **OCR/Read**를 선택해요.
- 2️⃣ **Modality**는 **Document**, 분석기 목록은 **OCR/Read**로 설정해요.
- 3️⃣ 제공된 샘플 중 하나를 선택하고 **Run analysis**를 실행해요.
- 4️⃣ 분석이 끝나면 결과 화면을 확인해요.
![OCR/Read 분석 결과](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/new-portal-read-barcode.png)
- 5️⃣ 오른쪽 결과 창의 탭을 비교해요.
| 탭 | 확인할 내용 |
|---|---|
| Markdown | 읽기 쉬운 Markdown 형태로 정리된 문서 내용 |
| Paragraphs | 문서에서 감지된 문단 단위의 텍스트와 위치 |
| Result | 클라이언트 앱이 받을 수 있는 원시 구조화 결과 |

- 6️⃣ 새 브라우저 탭에서 [pcbs.zip](https://aka.ms/pcb-images)을 다운로드해요(`https://aka.ms/pcb-images`). 회로 기판(PCB) 사진이 들어 있어요.
- 7️⃣ 압축을 해제한 PCB 이미지 중 하나를 업로드하고 **Run analysis**를 실행해요.
- 8️⃣ 분석이 완료되면 결과를 확인해요. PCB 위에 인쇄된 문자와 기호가 텍스트로 추출되는지 보세요.
![PCB 이미지 OCR 분석 결과](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/content-understanding-pcb.png)
- 9️⃣ 다른 PCB 이미지들도 반복해서 분석해 보세요.
> **팁: 글자가 있는 이미지라면 무엇이든 OK**
>
> OCR/Read는 문서뿐만 아니라 글자가 있는 사진이라면 어떤 이미지든 시도해볼 수 있어요.
>

### 📝 OCR 관찰 기록

- 분석한 샘플의 종류:
- 정확하게 읽힌 텍스트:
- 잘못 읽히거나 누락된 텍스트:
- OCR 정확도에 영향을 준 것으로 보이는 요소:
> **OCR 결과는 원본 품질에 영향을 받아요**
>
> 낮은 해상도, 기울어진 문서, 흐릿한 글자, 복잡한 배경과 손글씨는 인식 정확도를 낮출 수 있어요. 중요한 업무에는 신뢰도 점수 확인과 사람의 검토 절차가 필요합니다.
>

---

# 👣 Task 4. Layout으로 문서 구조와 표 확인하기

텍스트뿐 아니라 문서가 어떻게 배치되어 있는지 분석해요.

- 1️⃣ 분석기 목록에서 **Layout**을 선택해요.
- 2️⃣ 제공된 샘플 중 하나를 선택하고 **Run analysis**를 실행해요.
- 3️⃣ 분석이 완료되면 표와 문서 구조 결과를 확인해요.
![Layout 표 분석 결과](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/content-understanding-layout-table.png)
- 4️⃣ 오른쪽의 **Markdown, Paragraphs, Tables, Result** 탭을 비교해요.
### 📐 OCR/Read와 Layout 비교

| 비교 항목 | OCR/Read | Layout |
|---|---|---|
| 텍스트 추출 | 가능 | 가능 |
| 문단 구조 | 기본 정보 | 더 상세하게 해석 |
| 표와 셀 | 제한적 | 행·열과 셀 구조 확인 |
| 적합한 상황 | 문서의 글자 읽기 | 양식·보고서·표 구조 보존 |

### 🔍 중간 점검 퀴즈 2

Q. 표가 포함된 문서를 데이터베이스로 옮길 때 OCR/Read보다 Layout이 유리한 이유는 무엇일까요?

<details>
<summary>정답 확인하기</summary>

OCR/Read는 글자를 읽는 데 초점을 두지만, Layout은 행·열·셀과 문서의 계층 구조를 해석하므로 원래 데이터 관계를 보존하기 더 좋아요.

</details>

---

# 👣 Task 5. Receipt 분석기로 업무 필드 확인하기

이제 문서 속 값을 `상호명`, `거래일`, `합계` 같은 의미 있는 필드로 매핑한 결과를 확인해요.

- 1️⃣ 분석기 유형에서 **Procurement(조달)**를 선택해요.
- 2️⃣ **Receipt(영수증)** 분석기를 선택해요.
> **모델 배포 창이 나오면 Cancel을 선택하세요**
>
> 필드 추출을 직접 실행하려면 사용자 지정 모델 배포가 필요할 수 있어요. 이번 단계에서는 비용과 설정 시간을 줄이기 위해 **분석을 실행하지 않고 미리 준비된 결과만 확인**합니다.
>

- 3️⃣ 준비된 영수증 분석 결과를 확인해요.
![Receipt 필드 분석 결과](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/content-understanding-receipt.png)
- 4️⃣ 오른쪽의 **Fields, Markdown, Paragraphs, Result** 탭을 비교해요.
| 탭 | 역할 |
|---|---|
| Fields | 상호명, 날짜, 품목, 세금, 합계처럼 추출된 업무 필드를 사람이 읽기 쉽게 표시 |
| Markdown | 문서 전체 내용을 Markdown 형태로 표현 |
| Paragraphs | 문단별 텍스트와 위치 정보 |
| Result | 앱이 사용하는 전체 JSON 분석 결과 |

### 🧾 필드 추출 기록

| 필드 | 추출된 값 | 신뢰도/검토 필요 여부 |
|---|---|---|
| 판매자 또는 상호명 |  |  |
| 거래일 |  |  |
| 합계 금액 |  |  |
| 세금 |  |  |
| 품목 |  |  |

### 🔍 중간 점검 퀴즈 3

Q. `Total: 42.50`이라는 글자를 읽는 것과 그 값을 `영수증 총액` 필드로 추출하는 것은 어떤 차이가 있을까요?

<details>
<summary>정답 확인하기</summary>

글자를 읽는 것은 OCR이고, 해당 값의 업무 의미를 이해해 `Total`이라는 정해진 필드에 연결하는 것은 필드 추출이에요. 필드 추출 결과는 자동 회계 처리나 데이터베이스 입력에 더 직접적으로 사용할 수 있어요.

</details>

---

### 🧠 OCR·Layout·업무 필드 추출 구분

| 기능 | 주요 결과 | 시험 키워드 |
|---|---|---|
| OCR/Read | 문서에 보이는 원시 텍스트와 위치 | 문자 인식 |
| Layout | 문단·표·셀·문서 구조 | 레이아웃 분석 |
| Content Understanding analyzer | 스키마에 정의된 업무 필드와 구조화 JSON | 필드 추출·schema |

### 🔄 콘텐츠 형식별 Analyzer 확장 비교

| 입력 콘텐츠 | 적합한 Analyzer |
|---|---|
| PDF·스캔 송장·문서 | Document analyzer |
| JPG·PNG 정지 이미지 | Image analyzer |
| WAV·MP3 음성 파일 | Audio analyzer |
| 영상 파일 | Video analyzer |

> **현재 실습의 범위**
>
> 이번 실습에서는 **Document modality**의 OCR/Read, Layout과 Receipt analyzer를 사용합니다. 아래 Q045의 Audio analyzer는 실습에서 직접 실행하지 않은 시험 확장 개념입니다.
>

---

# 👣 Task 6. Python SDK 코드 이해하기

개발자는 플레이그라운드 밖의 앱에서도 Content Understanding 분석을 실행할 수 있어요.

- 1️⃣ Receipt 결과 화면에서 **Code** 탭을 열어요.
- 2️⃣ 제공되는 Python 샘플 코드와 구조를 확인해요.
![Content Understanding Python 코드 예제](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/content-understanding-code-example.png)
- 3️⃣ 아래 핵심 흐름을 중심으로 읽어요.
```python
import json

from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.ai.contentunderstanding.models import AnalysisInput, AnalysisResult
from azure.core.credentials import AzureKeyCredential
from azure.identity import DefaultAzureCredential

endpoint = "https://<your-resource>.services.ai.azure.com/"
key = "<your-content-understanding-key>"
file_url = "<public-document-url>"
analyzer_id = "prebuilt-receipt"
api_version = "2025-11-01"

credential = AzureKeyCredential(key) if key else DefaultAzureCredential()
client = ContentUnderstandingClient(
    endpoint=endpoint,
    credential=credential,
    api_version=api_version,
)

poller = client.begin_analyze(
    analyzer_id=analyzer_id,
    inputs=[AnalysisInput(url=file_url)],
)
result: AnalysisResult = poller.result()

print(json.dumps(result.as_dict(), indent=2))
```

### 🧑‍💻 코드 구성 이해하기

| 코드 요소 | 역할 |
|---|---|
| `endpoint` | Content Understanding 리소스 주소 |
| `credential` | API 키 또는 Microsoft Entra ID로 인증 |
| `analyzer_id` | 사용할 분석기 지정 (`prebuilt-receipt`) |
| `AnalysisInput(url=...)` | 분석할 문서의 URL 전달 |
| `begin_analyze()` | 시간이 걸릴 수 있는 비동기 분석 작업 시작 |
| `poller.result()` | 분석이 완료될 때까지 기다린 후 결과 받기 |
| `result.as_dict()` | 결과를 JSON으로 변환 가능한 딕셔너리로 변경 |

> **운영 환경에서는 키를 코드에 직접 입력하지 마세요**
>
> API 키는 환경 변수나 Azure Key Vault에 보관하고, 가능하면 `DefaultAzureCredential`과 Microsoft Entra ID 기반 인증을 사용하세요.
>

### 🧩 미니 챌린지

다음 상황에 적합한 분석기를 선택하고 이유를 적어 보세요.

| 상황 | 선택 분석기 | 이유 |
|---|---|---|
| 스캔한 책의 글자를 검색 가능하게 만들기 |  |  |
| 표가 많은 연구 보고서를 원래 구조대로 변환하기 |  |  |
| 법인카드 영수증을 회계 시스템에 자동 입력하기 |  |  |

---

# 🧭 세 분석기 한눈에 비교하기

| 분석기 | 주요 출력 | 대표 활용 |
|---|---|---|
| OCR/Read | 원시 텍스트와 문단 | 문서 검색, 디지털화, 접근성 |
| Layout | 텍스트, 문단, 표, 구조와 위치 | 보고서·양식·표 데이터 변환 |
| Receipt | 구조화된 영수증 업무 필드 | 경비 처리, 회계 자동화, 데이터 입력 |

> **핵심 흐름**
>
> **글자를 읽는다(Read) → 문서 구조를 이해한다(Layout) → 업무 의미에 맞는 필드로 변환한다(Receipt)** 순서로 기능이 확장된다고 기억하세요.
>

---

### 🔄 Content Understanding SDK의 비동기 처리 흐름

```python
poller = client.begin_analyze(
    analyzer_id=analyzer_id,
    inputs=[AnalysisInput(url=file_url)],
)
result: AnalysisResult = poller.result()
```

1. `begin_analyze()`가 분석 작업을 제출합니다.
2. 즉시 최종 결과 대신 장기 실행 작업을 나타내는 **poller**를 반환합니다.
3. `poller.result()`가 작업 완료를 기다린 뒤 분석 결과를 반환합니다.(비동기)
---

# 🧹 정리하기

실습이 끝났고 만든 리소스를 더 이상 사용하지 않는다면 불필요한 비용을 막기 위해 삭제해요.

- 1️⃣ [Azure Portal](https://portal.azure.com)을 열어요.
- 2️⃣ 이번 실습에서 사용한 리소스 그룹을 선택해요.
- 3️⃣ **Delete resource group**을 선택하고 리소스 그룹 이름을 입력해 삭제를 확인해요.
> **리소스 그룹 전체가 삭제됩니다**
>
> 같은 리소스 그룹에 다른 프로젝트나 필요한 서비스가 없는지 반드시 확인한 뒤 삭제하세요.
>

---

# ✅ 실습 완료 체크리스트

- [ ] Content Understanding 지원 지역에 Foundry 프로젝트를 만들었어요.
- [ ] Content Understanding 플레이그라운드를 열었어요.
- [ ] OCR/Read 결과의 Markdown, Paragraphs와 Result 탭을 확인했어요.
- [ ] PCB(회로기판) 이미지에서 OCR로 글자를 추출해 보았어요.
- [ ] Layout 결과에서 표와 문서 구조를 확인했어요.
- [ ] Receipt 분석기의 준비된 Fields와 JSON 결과를 확인했어요.
- [ ] OCR, Layout과 필드 추출의 차이를 설명할 수 있어요.
- [ ] Python SDK 코드의 endpoint, 인증, analyzer ID와 비동기 분석 흐름을 확인했어요.
- [ ] 필요하지 않은 Azure 리소스를 정리했어요.
## 💬 한 줄 회고

> 비정형 문서를 구조화 데이터로 바꾸는 과정에서 가장 유용하다고 느낀 기능과 그 이유를 한 문장으로 적어 보세요.
