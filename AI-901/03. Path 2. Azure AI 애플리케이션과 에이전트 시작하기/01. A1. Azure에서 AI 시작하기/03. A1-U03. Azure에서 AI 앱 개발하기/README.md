# A1-U03. Azure에서 AI 앱 개발하기

> **한눈에 보기**
>
> Azure에서 안전하고 확장 가능한 AI 애플리케이션을 만들기 위해 필요한 보안, 네트워킹, 호스팅, 확장과 데이터 저장 요소를 학습합니다.
>

## 🎯 학습 목표

- ID, 접근 제어와 비밀 관리의 역할을 설명할 수 있습니다.
- Azure의 주요 애플리케이션 호스팅 방식을 구분할 수 있습니다.
- 수평 확장과 수직 확장의 차이를 설명할 수 있습니다.
- AI 애플리케이션에서 사용되는 데이터 유형과 저장소를 설명할 수 있습니다.
---

## 📘 핵심 이론

### 1. 보안과 네트워킹

![Azure 보안과 네트워킹](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/security-icons.png)
Azure는 ID, 접근 제어, 네트워크 격리와 위협 탐지 기능을 제공합니다.

- **Microsoft Entra ID:** 사용자와 서비스의 ID를 확인하고 인증
- **RBAC:** 역할에 따라 모델, 리소스와 데이터에 대한 권한 제한
- **방화벽과 네트워크 격리:** 허용된 네트워크에서만 접근하도록 제한
- **모니터링과 규정 준수:** 보안 이벤트와 정책 위반 확인
### 2. 비밀과 자격 증명 관리

API 키, 암호, OAuth 토큰과 데이터베이스 연결 문자열은 외부에 노출되면 안 되는 비밀입니다.

```plain text
애플리케이션 → 관리 ID로 인증 → Key Vault에서 비밀 조회
                              ↓
                     모델 엔드포인트 호출
```

- 비밀을 코드나 GitHub 저장소에 직접 기록하지 않습니다.
- Azure Key Vault에 비밀을 저장합니다.
- 관리 ID를 이용하면 애플리케이션이 별도의 암호 없이 Azure 리소스에 인증할 수 있습니다.
### 3. 호스팅

![Azure 호스팅](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/hosting-icons.png)
- **Virtual Machine:** 운영 체제와 실행 환경을 직접 관리하는 가상 컴퓨터
- **Azure App Service:** 웹 앱, API와 백그라운드 작업을 관리형 환경에서 실행
- **Azure Kubernetes Service:** 많은 컨테이너를 배포하고 조정하는 서비스
- **Container:** 코드와 실행에 필요한 종속성을 함께 패키징한 단위
### 4. 확장

- **수평 확장(Scale out):** 애플리케이션 인스턴스 수를 늘림
- **수직 확장(Scale up):** 기존 인스턴스의 CPU와 메모리를 늘림
Azure는 CPU 사용량, 요청 수 또는 사용자 정의 지표에 따라 자동으로 확장할 수 있습니다.

### 5. AI 애플리케이션의 데이터

![Azure 데이터 서비스](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/data-icons.png)
AI 애플리케이션은 여러 종류의 데이터를 사용합니다.

- 모델 학습 데이터
- 실시간 추론 입력
- 모델의 예측과 생성 결과
- 사용자별 애플리케이션 상태
- 시스템 구성 데이터
- 로그와 원격 분석
- 보안과 접근 기록
### 6. 데이터 저장 서비스

- **Azure SQL Database:** 관계형 데이터와 중요 업무 처리
- **Azure Cosmos DB:** 전 세계에 분산되는 실시간 애플리케이션 데이터
- **Azure Database for PostgreSQL:** 오픈소스 기반의 확장 가능한 관계형 데이터
저장소는 개인화, 분석, 품질 개선, 장애 조사와 운영 연속성을 지원합니다.

### 7. AI 기능

![Microsoft Foundry](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/foundry-icons.png)
Microsoft Foundry는 Azure의 보안, 호스팅과 데이터 서비스를 바탕으로 모델과 에이전트를 개발하고 운영하는 AI 플랫폼입니다.

---

## ✅ 핵심 정리

1. 안전한 AI 앱에는 Entra ID, RBAC, Key Vault와 네트워크 보호가 필요합니다.
2. App Service, VM과 AKS는 요구되는 관리 수준과 배포 방식에 따라 선택합니다.
3. 수평 확장은 인스턴스를 늘리고, 수직 확장은 기존 인스턴스의 성능을 높입니다.
4. AI 앱은 학습·추론·출력·상태·로그·보안 데이터를 목적에 맞는 저장소에 보관합니다.
---

## 🧠 핵심 용어

- **Microsoft Entra ID:** 사용자와 서비스의 ID 및 인증을 관리하는 서비스
- **RBAC:** 역할을 기준으로 권한을 부여하는 접근 제어 방식
- **Secret:** 시스템 접근 권한을 제공하므로 숨겨야 하는 민감한 값
- **Azure Key Vault:** 키, 비밀과 인증서를 안전하게 저장하는 서비스
- **Managed identity:** Azure 리소스가 암호 없이 다른 Azure 서비스에 인증하는 ID
- **Scale out / Scale up:** 인스턴스 수를 늘리는 방식과 인스턴스 성능을 높이는 방식
