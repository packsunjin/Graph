# A1-U05. Microsoft Foundry 엔드포인트 사용하기

> **한눈에 보기**
>
> 클라이언트 애플리케이션이 API 엔드포인트를 통해 Foundry 프로젝트와 배포된 모델을 호출하는 구조를 학습합니다.
>

## 🎯 학습 목표

- API와 엔드포인트의 의미를 설명할 수 있습니다.
- 프로젝트 수준 엔드포인트와 모델 엔드포인트를 구분할 수 있습니다.
- REST 요청과 응답의 기본 구조를 설명할 수 있습니다.
- API 키와 Microsoft Entra ID 인증을 구분할 수 있습니다.
---

## 📘 핵심 이론

### 1. API와 엔드포인트

API는 한 애플리케이션이 다른 서비스와 통신할 때 사용할 수 있는 요청, 데이터 형식과 응답 규칙을 정의합니다.

엔드포인트는 API 요청을 보내는 고유한 HTTP 주소이며, 브라우저 사용자를 위한 웹페이지가 아니라 클라이언트 코드가 서비스에 접근하는 진입점입니다.

![모델 엔드포인트와 인증 정보](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-with-ai-in-azure/media/example-model-details.png)
### 2. Foundry의 엔드포인트 유형

- **프로젝트 수준 엔드포인트:** 프로젝트, 에이전트와 프로젝트 내부 자원을 사용
- **모델 엔드포인트:** 배포된 모델에 프롬프트를 보내고 추론 결과를 받음
### 3. 인증

엔드포인트는 보호되어 있으므로 요청자는 권한을 증명해야 합니다.

- **API 키:** 서비스가 발급한 비밀 문자열을 요청에 포함
- **Microsoft Entra ID 토큰:** 사용자의 계정 또는 관리 ID 자격 증명을 기반으로 발급된 토큰 사용
API 키와 토큰은 코드, 문서와 공개 저장소에 직접 기록하지 않습니다.

### 4. REST 요청 구조

REST는 HTTP를 이용해 서비스와 통신하는 인터페이스 방식입니다.

```plain text
POST <endpoint>
Headers
  Content-Type: application/json
  Authorization 또는 api-key
Body(JSON)
  model: 배포 이름
  input: 사용자의 요청
```

- **헤더:** 인증, 콘텐츠 형식과 같은 메타데이터
- **본문:** 모델 이름, 입력과 매개변수를 포함하는 JSON 데이터
### 5. REST 응답 구조

서비스는 상태 정보와 결과가 포함된 JSON을 반환합니다.

```plain text
status: completed
model: 사용된 배포
output:
  role: assistant
  content:
    type: output_text
    text: 생성된 답변
```

클라이언트는 응답 상태를 확인하고 필요한 출력 내용을 사용자 화면이나 후속 업무에 전달합니다.

### 6. REST와 SDK

- **REST 직접 호출:** HTTP 요청을 직접 구성하므로 모든 언어와 환경에서 사용 가능
- **SDK 사용:** Python, JavaScript, C# 등의 클래스와 메서드가 요청 구성, 인증과 응답 처리를 단순화
SDK도 내부적으로 REST 인터페이스를 사용합니다.

### 7. 엔드포인트의 역할

엔드포인트는 클라이언트 앱이 Azure의 보안, 확장성과 안정성을 이용해 모델과 에이전트를 호출하는 중심 연결점입니다.

---

## ✅ 핵심 정리

1. API는 소프트웨어 간 통신 규칙이고 엔드포인트는 요청을 보내는 주소입니다.
2. Foundry에는 프로젝트 자원용 엔드포인트와 배포 모델용 엔드포인트가 있습니다.
3. REST 요청은 헤더와 JSON 본문으로 구성되고 응답도 일반적으로 JSON 형식입니다.
4. API 키 또는 Entra ID 토큰으로 인증하며, SDK는 REST 호출을 개발자 친화적으로 추상화합니다.
---

## 🧠 핵심 용어

- **API:** 애플리케이션과 서비스 간 통신 규칙
- **Endpoint:** API 요청을 보내는 서비스 주소
- **REST:** HTTP를 이용하는 서비스 인터페이스 방식
- **HTTP header:** 인증과 데이터 형식 등의 메타데이터
- **JSON body:** 요청 또는 응답 데이터를 구조화한 본문
- **API key:** 요청 권한을 확인하는 비밀 인증 값
- **Access token:** Entra ID가 발급하는 제한된 수명의 인증 정보
- **SDK:** REST API를 클래스와 메서드로 쉽게 사용할 수 있게 하는 도구
