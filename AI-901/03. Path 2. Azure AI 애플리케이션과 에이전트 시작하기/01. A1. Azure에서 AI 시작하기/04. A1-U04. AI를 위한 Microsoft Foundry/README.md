# A1-U04. AI를 위한 Microsoft Foundry

> **한눈에 보기**
>
> Microsoft Foundry의 모델·에이전트·도구·지식 기능과 Foundry 리소스, 프로젝트와 포털의 관계를 학습합니다.
>

## 🎯 학습 목표

- Microsoft Foundry의 역할을 설명할 수 있습니다.
- 모델, 에이전트, 도구와 지식의 차이를 설명할 수 있습니다.
- Foundry 리소스와 프로젝트를 구분할 수 있습니다.
- 클라이언트와 서버의 책임을 설명할 수 있습니다.
---

## 📘 핵심 이론

### 1. Microsoft Foundry

Microsoft Foundry는 AI 애플리케이션과 에이전트를 구축, 배포, 평가, 모니터링하고 관리하는 엔터프라이즈급 PaaS입니다. 모델 카탈로그, 에이전트 오케스트레이션, 도구, 지식, 평가와 거버넌스를 하나의 플랫폼에서 제공합니다.

![Microsoft Foundry 구성 요소](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/foundry-elements.png)
### 2. 핵심 구성 요소

#### 모델

- Microsoft, 파트너와 오픈소스 모델을 모델 카탈로그에서 탐색
- 언어, 추론, 코딩, 멀티모달과 전문 작업 모델 지원
- 평가, 배포 유형, 버전과 책임 있는 AI 설정 관리
#### 에이전트

- 모델에 지시문, 도구와 지식을 결합한 업무 수행 구성
- 도구 실행, 메시지 흐름, 안전 제어와 관찰 가능성을 관리
- 코드 중심 또는 로우코드 방식과 다중 에이전트 구성 지원
#### 도구

Speech, Vision, Language, 문서 분석과 외부 API처럼 에이전트나 앱이 사용할 수 있는 기능입니다.

#### 지식과 Foundry IQ

Foundry IQ는 Blob Storage, SharePoint, OneLake와 웹 자료처럼 여러 데이터 원천을 권한 인식형 지식 기반으로 연결합니다.

- 문서 분할, 인덱싱, 벡터 임베딩과 메타데이터 추출
- 질문을 하위 검색으로 분해하는 에이전트형 검색
- 출처가 표시된 근거 기반 응답
- 사용자 권한과 민감도 레이블 적용
### 3. Foundry 리소스와 프로젝트

| 구분 | 역할 |
|---|---|
| Foundry resource | 모델 호스팅, Agent Service, 보안 경계, 할당량, 모니터링과 운영 제어 제공 |
| Foundry project | 에이전트, 평가, 파일, 데이터셋, 벡터 인덱스, 흐름과 연결을 구성하는 작업 공간 |

한 리소스 안에 서로 다른 사용 사례를 위한 여러 프로젝트를 둘 수 있습니다.

### 4. Foundry Portal

![새 Foundry Portal](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/new-portal-1.png)
새 포털에서는 모델과 도구 탐색, 에이전트 개발, 운영과 평가를 수행합니다. 클래식 UI와 새 UI는 표시되는 리소스와 기능이 일부 다를 수 있습니다.

Ask AI 에이전트 도우미는 문서 안내, 모델 비교, 배포·할당량 문제 해결, 모니터링 해석과 평가 흐름을 지원합니다.

![Foundry 문서와 Ask AI](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/foundry-docs-page.png)
### 5. Foundry 기반 개발 흐름

1. Azure 구독으로 Foundry 프로젝트를 구성합니다.
2. 모델 카탈로그에서 모델을 선택하고 배포합니다.
3. 플레이그라운드에서 프롬프트와 매개변수를 검증합니다.
4. 검증한 모델을 클라이언트 애플리케이션에서 사용합니다.
![선택한 모델](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/example-selected-model.png)
![모델 플레이그라운드](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/example-model-playground.png)
### 6. 클라이언트–서버 구조

```plain text
클라이언트 앱 → 모델 엔드포인트(서버) → 추론 → 결과 반환
```

**클라이언트의 책임**

- UI 또는 CLI 제공
- 텍스트·음성·이미지 입력 수집
- 입력을 프롬프트나 API 요청으로 구성
- 모델 엔드포인트로 요청 전송
- 결과 표시와 후속 처리
**서버의 책임**

- 요청과 프롬프트 수신
- 배포된 모델로 추론 수행
- 시스템 지시문, 안전과 문맥 적용
- 텍스트, 이미지, 오디오 또는 JSON 결과 반환
---

## ✅ 핵심 정리

1. Foundry는 모델, 에이전트, 도구, 지식과 운영 기능을 통합합니다.
2. Foundry 리소스는 플랫폼 기능과 보안 경계를 제공하고 프로젝트는 개별 솔루션의 작업 공간입니다.
3. Foundry IQ는 여러 데이터 원천을 권한과 출처를 유지하는 지식 기반으로 연결합니다.
4. 클라이언트는 입력과 UI를 담당하고 서버의 모델 배포는 추론과 결과 생성을 담당합니다.
---

## 🧠 핵심 용어

- **PaaS:** 애플리케이션 개발과 운영 환경을 관리형 서비스로 제공하는 방식
- **Foundry resource:** Foundry의 모델 호스팅과 플랫폼 기능을 제공하는 Azure 리소스
- **Foundry project:** AI 솔루션 자산을 구성하는 리소스 내부의 작업 공간
- **Foundry IQ:** 여러 데이터 원천을 연결하는 권한 인식형 지식 계층
- **Client application:** 사용자 입력을 수집하고 서버에 요청을 보내는 앱
- **Server / Backend:** 모델을 호스팅하고 추론을 수행하는 서비스
---

![image](../../../_assets/images/3dba6598e25a8083aaf9cb7b01eb3255_image.png)
