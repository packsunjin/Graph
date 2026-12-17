# A1-U02. Azure 이해하기

> **한눈에 보기**
>
> 클라우드 플랫폼인 Azure의 주요 서비스와 테넌트·구독·리소스 그룹·리소스로 이어지는 관리 계층을 학습합니다.
>

## 🎯 학습 목표

- 클라우드 플랫폼의 의미를 설명할 수 있습니다.
- Azure의 컴퓨팅·스토리지·네트워킹·앱 서비스 범주를 설명할 수 있습니다.
- 테넌트, 구독, 리소스 그룹과 리소스의 관계를 설명할 수 있습니다.
- Azure Portal과 프로그래밍 방식의 리소스 관리 차이를 설명할 수 있습니다.
---

## 📘 핵심 이론

### 1. Azure와 클라우드 플랫폼

Microsoft Azure는 인터넷을 통해 컴퓨팅, 저장소, 네트워크와 애플리케이션 실행 환경을 제공하는 클라우드 플랫폼입니다. 조직은 물리 서버를 직접 구매하고 관리하는 대신 필요한 서비스를 사용량과 요구 규모에 맞게 이용할 수 있습니다.

### 2. Azure의 핵심 서비스 범주

| 범주 | 역할 |
|---|---|
| Compute | 애플리케이션과 작업을 실행하는 처리 능력 제공 |
| Storage | 파일, 데이터베이스, 이미지와 백업 저장 |
| Networking | Azure 리소스, 인터넷과 조직 네트워크를 안전하게 연결 |
| App Services | 서버를 직접 관리하지 않고 웹 앱과 API를 호스팅 |

### 3. Azure 관리 계층

![Azure 조직 구조](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/azure-tenant-structure.png)
```plain text
Tenant
  └─ Subscription
       └─ Resource group
            └─ Resource
```

- **테넌트(Tenant):** 조직의 사용자, 그룹, ID와 정책이 속한 독립된 Microsoft Cloud 공간
- **구독(Subscription):** 비용 청구, 할당량과 접근 제어의 경계
- **리소스 그룹(Resource group):** 관련 리소스를 함께 관리하는 논리적 컨테이너
- **리소스(Resource):** 스토리지 계정, 데이터베이스, Foundry 리소스처럼 실제로 생성한 서비스
### 4. 리소스 구성

Azure 리소스를 만들 때 일반적으로 다음을 결정합니다.

- 배포 지역
- 성능과 가격 계층
- 리소스 이름과 유형
- 권한과 보안 설정
- 네트워크와 접근 범위
관리 계층을 이용하면 부서와 프로젝트별로 비용, 정책과 권한을 분리할 수 있습니다.

### 5. Azure Portal

![Azure Portal](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/azure-portal-example.png)
Azure Portal은 다음 작업을 수행하는 웹 기반 관리 화면입니다.

- 클라우드 리소스 생성과 관리
- 서비스 배포와 설정
- 사용량, 성능과 상태 모니터링
- 사용자, 역할과 접근 정책 관리
- 비용과 지출 추세 확인
- Microsoft Foundry와 같은 전문 서비스 접근
![Azure 리소스 예시](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/example-foundry-resource.png)
### 6. 프로그래밍 방식의 관리

반복 가능한 환경은 Azure CLI, 스크립트와 인프라 템플릿을 사용해 생성할 수 있습니다. 자동화 방식은 동일한 설정을 여러 환경에 재현하고 수동 오류를 줄이는 데 유리합니다.

---

## ✅ 핵심 정리

1. Azure는 컴퓨팅, 스토리지, 네트워크와 앱 실행 환경을 인터넷으로 제공합니다.
2. Azure 리소스는 테넌트 → 구독 → 리소스 그룹 → 리소스 계층으로 구성됩니다.
3. 구독은 비용과 할당량의 경계이고, 리소스 그룹은 관련 자원을 함께 관리합니다.
4. Azure Portal과 스크립트·CLI를 모두 사용해 리소스를 관리할 수 있습니다.
---

## 🧠 핵심 용어

- **Cloud platform:** 인터넷을 통해 인프라와 애플리케이션 서비스를 제공하는 플랫폼
- **Tenant:** 조직의 ID와 정책이 속한 독립된 클라우드 공간
- **Subscription:** 비용, 할당량과 접근 제어의 경계
- **Resource group:** 관련 Azure 리소스를 묶는 논리적 컨테이너
- **Azure resource:** Azure에서 생성한 개별 서비스나 객체
- **Azure Portal:** Azure 서비스를 관리하는 웹 기반 사용자 인터페이스
