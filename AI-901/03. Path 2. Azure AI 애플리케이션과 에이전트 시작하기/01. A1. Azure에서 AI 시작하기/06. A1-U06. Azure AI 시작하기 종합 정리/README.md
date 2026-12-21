# A1-U06. Azure AI 시작하기 종합 정리

> **한눈에 보기**
>
> AI 애플리케이션, Azure 클라우드 구조, 애플리케이션 인프라, Microsoft Foundry와 엔드포인트의 관계를 하나의 흐름으로 정리합니다.
>

## 🎯 학습 목표

- Azure 기반 AI 애플리케이션의 전체 구성을 설명할 수 있습니다.
- Azure 관리 계층과 Foundry 자산 구조를 구분할 수 있습니다.
- 보안·호스팅·데이터·AI 기능의 관계를 설명할 수 있습니다.
- 클라이언트가 엔드포인트를 통해 모델을 사용하는 흐름을 설명할 수 있습니다.
---

## 📘 핵심 이론

### 1. 전체 구조

```plain text
Azure tenant
  └─ Subscription
      └─ Resource group
          ├─ Foundry resource
          │    └─ Foundry project
          │         ├─ Model deployments
          │         ├─ Agents · Tools · Knowledge
          │         └─ Evaluations · Files · Connections
          ├─ Application hosting
          ├─ Data storage
          ├─ Key Vault · Identity
          └─ Monitoring · Networking
```

### 2. 애플리케이션 요청 흐름

```plain text
사용자
  ↓
클라이언트 UI·CLI
  ↓ 인증된 API 요청
Foundry 프로젝트 또는 모델 엔드포인트
  ↓
배포 모델의 추론·에이전트 실행
  ↓ JSON 응답
클라이언트의 표시·저장·후속 처리
```

### 3. 설계 시 함께 고려할 요소

| 영역 | 핵심 질문 |
|---|---|
| 보안 | 누가 어떤 모델과 데이터에 접근할 수 있는가? |
| 네트워크 | 서비스와 데이터가 안전하고 안정적으로 연결되는가? |
| 호스팅 | 앱을 어디에서 실행하며 부하에 따라 확장할 수 있는가? |
| 데이터 | 입력, 결과, 상태와 로그를 어디에 저장할 것인가? |
| AI | 어떤 모델, 에이전트, 도구와 지식이 필요한가? |
| 운영 | 비용, 품질, 오류와 보안 이벤트를 어떻게 모니터링할 것인가? |

### 4. 계층별 역할

- Azure 관리 계층은 조직, 비용, 정책과 리소스를 관리합니다.
- Foundry 리소스는 AI 플랫폼 기능과 보안 경계를 제공합니다.
- Foundry 프로젝트는 개별 AI 사용 사례의 자산을 구성합니다.
- 모델 배포와 에이전트는 엔드포인트를 통해 클라이언트에 기능을 제공합니다.
---

## ✅ 핵심 정리

1. Azure AI 애플리케이션은 모델과 함께 보안, 네트워크, 호스팅, 데이터와 운영 기능으로 구성됩니다.
2. Azure는 테넌트, 구독, 리소스 그룹과 리소스의 계층으로 관리됩니다.
3. Foundry는 모델, 에이전트, 도구, 지식과 평가를 통합하며 리소스 안에 프로젝트를 구성합니다.
4. 클라이언트는 인증된 엔드포인트 요청으로 AI 기능을 사용하고 JSON 결과를 처리합니다.
---

## 🧠 핵심 용어

- **Azure tenant:** 조직의 ID와 정책이 속한 최상위 공간
- **Azure subscription:** 비용과 할당량 경계
- **Foundry resource:** AI 플랫폼 기능과 모델 호스팅을 제공하는 리소스
- **Foundry project:** 특정 AI 솔루션을 구성하는 작업 공간
- **Model deployment:** 모델을 호출 가능한 서비스로 만든 구성
- **Client–server interaction:** 클라이언트가 요청하고 서버가 처리해 결과를 반환하는 방식
- **Governance:** 비용, 권한, 보안, 품질과 규정 준수를 관리하는 체계
