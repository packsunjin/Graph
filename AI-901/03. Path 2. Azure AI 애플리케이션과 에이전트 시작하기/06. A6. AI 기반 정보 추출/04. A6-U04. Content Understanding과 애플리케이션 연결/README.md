# A6-U04. Content Understanding과 애플리케이션 연결

> **한눈에 보기**
>
> Content Understanding이 문서와 멀티모달 콘텐츠를 분석해 구조화 결과를 생성하는 방식과 애플리케이션에서 결과를 사용하는 구조를 학습합니다.
>

## 🎯 학습 목표

- Content Understanding의 역할을 설명할 수 있습니다.
- Microsoft Foundry 리소스와 Foundry 프로젝트의 역할을 구분할 수 있습니다.
- 오디오 콘텐츠의 Audio analyzer와 Transcription 역할을 설명할 수 있습니다.
- 분석기, 입력 콘텐츠와 구조화 결과의 관계를 설명할 수 있습니다.
- 동기 처리와 비동기 처리의 차이를 이해할 수 있습니다.
- 애플리케이션에서 추출 결과를 검증하고 활용하는 흐름을 설명할 수 있습니다.
- SDK의 장기 실행 작업과 Poller를 이용해 분석 결과를 가져오는 순서를 설명할 수 있습니다.
---

## 📘 핵심 이론

### 1. Content Understanding

Content Understanding은 문서, 이미지, 음성과 영상에 포함된 내용을 인식하고 의미 있는 필드와 구조로 변환하는 AI 기능입니다.

```plain text
멀티모달 콘텐츠
      ↓
분석기(Analyzer)
      ↓
텍스트·구조·필드·신뢰도·원본 근거
      ↓
JSON 결과
```

#### Microsoft Foundry 리소스와 프로젝트

Content Understanding은 Foundry Tools에 포함된 서비스이며, 사용하려면 Azure에서 **Microsoft Foundry 리소스**를 만들어야 합니다. 프로젝트는 개발 작업을 구성하고 자산을 관리하는 작업 공간이지만, 서비스 기능을 실제로 제공하는 Azure 리소스 자체와는 다릅니다.

| 구분 | 역할 | 쉬운 비유 |
|---|---|---|
| Microsoft Foundry resource | Content Understanding 등 Foundry 서비스를 사용할 수 있게 프로비저닝하는 Azure 리소스 | 전기와 장비가 설치된 실제 작업 시설 |
| Microsoft Foundry project | 모델·연결·프롬프트·에이전트와 개발 자산을 구성하는 작업 공간 | 시설 안에서 업무를 정리하는 프로젝트 방 |
| Azure OpenAI resource | Azure OpenAI 모델 배포와 API 호출에 사용하는 리소스 | 특정 모델 서비스를 위한 별도 설비 |
| Azure AI Search | 문서와 데이터를 색인하고 검색하는 서비스 | 정보를 찾기 위한 검색 창고 |

> **시험 포인트**
>
> “Content Understanding을 사용하기 위해 무엇을 프로비저닝하는가?”라고 물으면 Microsoft Foundry resource입니다. Project는 작업 공간이며 서비스 리소스와 동일하지 않습니다.
>

### 2. 분석기

분석기는 입력 콘텐츠에서 어떤 정보를 추출하고 어떤 구조로 반환할지 정의합니다.

- OCR과 기본 읽기
- 문서 레이아웃
- 영수증과 청구서
- 사용자 지정 업무 필드
- 이미지·음성·영상의 의미 정보
### 3. 구조화 결과

일반적인 분석 결과에는 다음 정보가 포함될 수 있습니다.

- 분석된 텍스트와 Markdown
- 문단, 표, 페이지와 영역
- 추출된 필드의 이름과 값
- 값의 데이터 형식
- 신뢰도 점수
- 원본 콘텐츠의 위치 또는 시간 구간
### 4. 사전 구축 분석기

일반적인 콘텐츠 유형에는 미리 준비된 분석기를 사용할 수 있습니다.

- `prebuilt-invoice`: 청구서의 공급자, 날짜, 품목과 금액 추출
- `prebuilt-imageSearch`: 이미지에서 검색 가능한 설명과 정보 추출
- `prebuilt-audioSearch`: 오디오의 전사와 핵심 정보 추출
- `prebuilt-videoSearch`: 영상의 음성·장면과 검색 가능한 정보 추출
조직 고유 문서나 미디어에는 필요한 필드로 사용자 지정 분석기와 스키마를 구성합니다.

#### 오디오 콘텐츠 분석과 전사

음성 메일, 통화 녹음과 회의 오디오를 분석할 때는 콘텐츠 형식에 맞는 **Audio analyzer**를 사용합니다. 오디오 속 음성을 글자로 바꾸는 과정은 **Transcription(전사)**입니다.

```plain text
음성 메일·통화 녹음
        ↓
Audio analyzer
        ↓
Transcription: 음성을 텍스트로 변환
        ↓
요약·감정·화자·업무 필드 추출
        ↓
구조화된 결과
```

| 기능·구성 | 하는 일 | 혼동하기 쉬운 항목 |
|---|---|---|
| Audio analyzer | 오디오 파일에 적합한 전사·내용 이해·필드 추출 구성 | 결과가 텍스트여도 Document analyzer를 선택하지 않음 |
| Transcription | 오디오의 음성을 텍스트로 변환 | 핵심 구 추출은 전사된 텍스트를 분석하는 후속 작업 |
| OCR | 이미지·스캔 문서의 문자를 텍스트로 변환 | 오디오에 사용하는 기능이 아님 |
| Voice Live | 실시간 양방향 음성 대화 경험 제공 | 저장된 음성 메일의 일괄 분석과는 목적이 다름 |

> **시험 포인트**
>
> 오디오 파일은 Audio analyzer로 처리하고, 오디오 속 말을 문자로 바꾸는 단계는 Transcription입니다. OCR은 이미지 문자 인식이고 Voice Live는 실시간 음성 대화입니다.
>

#### 콘텐츠 형식에 맞는 Analyzer 선택

Analyzer는 원하는 최종 출력이 아니라 **원본 콘텐츠 형식과 분석 목적**에 맞춰 선택합니다.

| 원본 콘텐츠 | 적합한 Analyzer | 대표 처리 |
|---|---|---|
| PDF·스캔 송장·계약서 | Document analyzer | OCR, 레이아웃, 표와 문서 필드 추출 |
| WAV·MP3·음성 메일 | Audio analyzer | 전사, 화자·감정·오디오 기반 필드 추출 |
| 사진·정지 이미지 | Image analyzer | 시각적 설명과 이미지 기반 필드 추출 |
| 영상 파일 | Video analyzer | 장면·음성·시간 구간 기반 분석 |

스캔 송장은 이미지 픽셀로 구성되어 있어도 문서 구조·표·필드가 핵심이므로 Document analyzer를 사용합니다. 반대로 WAV 음성 메일은 결과가 텍스트로 반환되어도 원본이 오디오이므로 Audio analyzer를 사용합니다.

> **시험 포인트**
>
> PDF 스캔 문서 → Document analyzer, WAV 녹음 → Audio analyzer로 연결합니다. 결과가 텍스트인지보다 원본 콘텐츠의 형식과 필요한 분석을 먼저 봅니다.
>

### 5. 비동기 장기 실행 작업

Content Understanding API의 분석은 일반적으로 비동기 방식으로 실행됩니다.

```plain text
분석 요청
   ↓
작업 위치 또는 작업 ID 수신
   ↓
상태 확인(Polling)
   ↓
Succeeded 후 구조화 결과 수신
```

REST API를 직접 사용할 때는 `Operation-Location`과 같은 작업 위치를 확인합니다. SDK에서는 장기 실행 작업 객체가 상태 확인을 처리하고 완료된 결과를 반환합니다.

#### SDK의 Poller 패턴

분석에 시간이 걸리는 PDF·문서 작업은 요청 한 번으로 결과가 즉시 돌아오지 않을 수 있습니다. 이때 SDK는 먼저 작업을 추적하는 **Poller 객체**를 반환합니다.

```python
poller = client.begin_analyze(
    analyzer_id="invoice",
    input_url=url
)

result = poller.result()
```

```plain text
begin_analyze()로 분석 시작
        ↓
Poller 객체 반환
        ↓
서비스에서 문서 분석 진행
        ↓
poller.result()가 완료를 기다림
        ↓
최종 구조화 결과 반환
```

| 코드 | 역할 | 쉬운 비유 |
|---|---|---|
| `begin_analyze(...)` | 분석 작업을 시작하고 Poller 반환 | 음식을 주문하고 주문 번호표 받기 |
| `poller.status()` | 작업의 현재 상태 확인 | 주문이 조리 중인지 확인하기 |
| `poller.result()` | 완료될 때까지 기다린 뒤 최종 결과 반환 | 완성된 음식을 실제로 받기 |

1. `begin_analyze()`의 `begin_`은 장기 실행 작업을 시작한다는 신호입니다.
2. 반환된 `poller`는 분석 진행 상태와 최종 결과를 관리합니다.
3. `result()`는 필요하면 완료될 때까지 기다린 후 실제 분석 결과를 반환합니다.
> **시험 포인트**
>
> `status()`는 진행 상태를 확인하고, `result()`는 완료된 분석 결과를 가져옵니다. 문제에서 “분석이 끝난 뒤 결과를 가져온다”라고 하면 `poller.result()`를 먼저 확인합니다.
>

### 6. 애플리케이션 처리 흐름

```plain text
파일 수신
   ↓
콘텐츠 형식과 문서 유형 확인
   ↓
적합한 분석기 선택
   ↓
분석 요청과 결과 수신
   ↓
스키마·신뢰도·업무 규칙 검증
   ↓
데이터베이스 저장 또는 사람 검토
```

### 7. 보안과 운영

- 업로드 파일과 결과에 최소 권한 적용
- 저장 중·전송 중 암호화
- 개인정보와 기밀 문서의 보존 기간 관리
- 분석 실패와 낮은 신뢰도 결과 기록
- 모델·분석기 버전 변경 시 재평가
- 중요한 필드는 사람이 원본과 비교
---

## ✅ 핵심 정리

1. Content Understanding은 다양한 콘텐츠를 구조화된 정보로 변환합니다.
2. 분석기는 추출할 정보와 결과 스키마를 정의합니다.
3. 결과에는 텍스트, 구조, 필드, 신뢰도와 원본 근거가 포함될 수 있습니다.
4. 애플리케이션은 결과를 업무 규칙으로 검증한 뒤 저장하거나 사람에게 전달해야 합니다.
5. 비동기 분석은 `begin_analyze()`로 시작하고 최종 결과는 `poller.result()`로 가져옵니다. **[시험출제]**
6. Content Understanding을 사용하려면 Microsoft Foundry resource가 필요하며, 프로젝트는 개발 작업 공간입니다. **[시험출제]**
7. PDF 문서는 Document analyzer, WAV 오디오는 Audio analyzer로 연결합니다. **[시험출제]**
8. 오디오 파일은 Audio analyzer로 처리하며 음성을 텍스트로 바꾸는 기능은 Transcription입니다. **[시험출제]**
---

## 🧠 핵심 용어

- **Content Understanding:** 멀티모달 콘텐츠를 분석해 구조화된 정보를 생성하는 AI 기능
- **Microsoft Foundry resource:** Content Understanding을 포함한 Foundry 서비스를 프로비저닝하는 Azure 리소스 **[시험출제]**
- **Foundry project:** 모델·연결·에이전트와 개발 자산을 구성하는 작업 공간
- **Document analyzer:** PDF·문서의 OCR, 레이아웃과 구조화 필드 추출에 사용하는 Analyzer **[시험출제]**
- **Audio analyzer:** 오디오의 전사와 의미·업무 필드 추출을 구성하는 분석기 **[시험출제]**
- **Transcription:** 오디오 음성을 텍스트로 변환하는 과정 **[시험출제]**
- **Analyzer:** 콘텐츠 분석 방식과 추출 스키마를 정의한 구성
- **JSON:** 속성과 값을 계층 구조로 표현하는 데이터 형식
- **Asynchronous processing:** 긴 작업을 시작한 뒤 상태와 결과를 별도로 확인하는 처리 방식 **[시험출제]**
- **Human review:** AI 결과를 사람이 원본과 비교하고 승인하거나 수정하는 절차
- **Poller:** 장기 실행 작업의 상태와 완료 결과를 관리하는 SDK 객체 **[시험출제]**
- **begin_analyze():** Content Understanding 분석 작업을 시작하고 Poller를 반환하는 메서드 **[시험출제]**
- **result():** 장기 실행 작업이 끝난 뒤 최종 결과를 반환하는 Poller 메서드 **[시험출제]**
