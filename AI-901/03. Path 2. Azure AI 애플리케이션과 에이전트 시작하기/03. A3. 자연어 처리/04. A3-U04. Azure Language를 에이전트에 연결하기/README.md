# A3-U04. Azure Language를 에이전트에 연결하기

> **한눈에 보기**
>
> AI 에이전트가 Azure Language MCP 서버를 도구로 연결해 생성형 모델의 추론 능력과 구조화된 텍스트 분석 기능을 함께 사용하는 원리를 학습합니다.
>

## 🎯 학습 목표

- MCP의 목적과 클라이언트–서버 구조를 설명할 수 있습니다.
- Azure Language MCP 서버의 역할을 설명할 수 있습니다.
- 에이전트가 언어 분석 도구를 선택하고 사용하는 흐름을 설명할 수 있습니다.
- 도구 연결 시 권한·개인정보·로그 관리의 필요성을 설명할 수 있습니다.
---

## 📘 핵심 이론

### 1. 에이전트와 목적별 분석 도구

생성형 모델은 문맥 이해와 추론에 강하지만, 언어 코드·신뢰도·PII 목록처럼 매번 동일한 구조가 필요한 작업에서는 목적별 분석 도구가 더 적합할 수 있습니다.

```plain text
생성형 모델: 요청 이해 · 판단 · 설명
             +
Azure Language: 언어 감지 · 감정 · 개체 · PII 분석
```

에이전트는 사용자의 요청을 이해한 뒤 필요한 분석 도구를 선택하고, 반환된 구조화 결과를 자연어 응답이나 후속 판단에 활용할 수 있습니다.

### 2. MCP란?

Model Context Protocol(MCP)은 에이전트가 외부 도구와 데이터 원천에 표준 방식으로 연결하도록 정의한 개방형 프로토콜입니다.

- **MCP 클라이언트:** 도구를 요청하는 에이전트 또는 호스트 애플리케이션
- **MCP 서버:** 사용할 수 있는 도구를 공개하고 요청받은 기능을 실행하는 서비스
```plain text
사용자 요청
    ↓
에이전트(MCP 클라이언트)
    ↓ 도구 선택과 호출
MCP 서버
    ↓ 구조화된 결과
에이전트가 결과를 해석해 응답
```

### 3. Azure Language MCP 서버

Azure Language MCP 서버는 다음과 같은 목적별 기능을 에이전트가 사용할 수 있는 도구 형태로 제공합니다.

- 언어 감지
- 감정 분석
- 핵심어 추출
- 개체 인식
- PII 탐지와 마스킹
에이전트는 도구 목록과 설명을 바탕으로 적절한 기능을 선택하고, 결과를 구조화된 형태로 전달받습니다.

### 4. Foundry 리소스와 Language 도구

Foundry 리소스에는 Azure Language in Foundry Tools를 사용할 수 있는 기능이 포함되므로, 같은 목적의 도구 연결을 위해 별도의 Azure Language 리소스를 반드시 만들 필요는 없습니다.

MCP를 사용하면 에이전트 코드가 각 Language REST API의 엔드포인트, 토큰과 요청 형식을 개별적으로 구현하지 않아도 됩니다. MCP 서버가 도구 목록과 호출 인터페이스를 제공하고 에이전트는 표준 방식으로 필요한 분석 기능을 선택합니다.

### 5. 연결 구조

![에이전트와 도구 구성](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-text-analysis-azure/media/save-agent.png)
![Azure Language 도구 연결 구조](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-text-analysis-azure/media/connect-tool.png)
![Azure Language가 연결된 에이전트](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-text-analysis-azure/media/language-agent-example.png)
```plain text
사용자 입력
   ↓
에이전트가 요청의 목적 판단
   ↓
Azure Language 도구 선택
   ↓
구조화된 분석 결과 수신
   ↓
최종 답변 또는 후속 업무 결정
```

### 6. 활용 사례

- 고객 문의의 언어를 감지해 적절한 처리 흐름 선택
- 응답 전에 개인정보를 탐지하고 마스킹
- 리뷰의 감정과 핵심어를 분석한 뒤 요약 생성
- 문서에서 주요 개체를 구조화하고 관련 정보를 설명
### 7. 책임 있는 도구 사용

- 실제 개인정보는 최소한으로 수집하고 처리합니다.
- 에이전트에게 필요한 도구와 권한만 제공합니다.
- 도구 호출 입력·결과와 오류를 기록합니다.
- 자동 차단이나 삭제처럼 중요한 행동에는 사람의 검토를 둡니다.
---

## ✅ 핵심 정리

1. MCP는 에이전트와 외부 도구를 표준 방식으로 연결합니다.
2. Azure Language MCP 서버는 목적별 텍스트 분석 기능을 에이전트에 제공합니다.
3. 에이전트는 생성형 모델의 추론과 Azure Language의 구조화된 분석 결과를 결합할 수 있습니다.
4. 도구 연결에는 최소 권한, 개인정보 보호와 호출 기록이 필요합니다.
---

## 🧠 핵심 용어

- **MCP:** 에이전트와 외부 도구·데이터를 연결하는 표준 프로토콜
- **MCP client:** 도구 목록을 확인하고 호출을 요청하는 에이전트 또는 앱
- **MCP server:** 도구를 공개하고 요청받은 기능을 실행하는 서비스
- **Tool:** 에이전트가 외부 기능을 사용할 수 있도록 제공되는 인터페이스
- **Structured result:** 정해진 필드와 형식으로 반환되는 분석 결과
- **Tool selection:** 요청 목적에 맞는 외부 기능을 선택하는 과정
- **Least privilege:** 필요한 기능에만 최소한의 권한을 부여하는 원칙
- **Audit log:** 도구 호출과 결과를 추적하기 위해 남기는 기록
