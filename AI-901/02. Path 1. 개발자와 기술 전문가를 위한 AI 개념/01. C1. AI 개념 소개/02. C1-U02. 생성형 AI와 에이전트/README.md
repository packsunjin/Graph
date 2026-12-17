# C1-U02. 생성형 AI와 에이전트

> **한눈에 보기**
>
> 생성형 AI가 콘텐츠를 만드는 방식과, 언어 모델에 지시문과 도구를 연결해 작업을 수행하는 AI 에이전트의 구조를 학습합니다.
>

## 🎯 학습 목표

- 생성형 AI가 만드는 콘텐츠의 유형을 설명할 수 있습니다.
- 프롬프트, 언어 모델과 응답의 관계를 설명할 수 있습니다.
- LLM과 SLM의 기본 차이를 구분할 수 있습니다.
- AI 에이전트의 핵심 구성요소를 설명할 수 있습니다.
---

## 📘 핵심 이론

### 2-1. 생성형 AI

생성형 AI는 사용자의 질문이나 지시에 따라 새로운 콘텐츠를 만드는 AI 분야입니다. 자연어 대화뿐 아니라 이미지, 비디오와 코드 등 다양한 형식의 결과를 생성할 수 있습니다.

![Computing history chat interface](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-ai-fundamentals/media/computing-history-chat.png)
예를 들어 컴퓨팅 역사 웹사이트에 채팅 기능을 추가하면, 사용자는 인물·기술·사건에 관해 질문하고 새로운 답변을 받을 수 있습니다.

### 2-2. 생성형 AI의 작동 방식

생성형 AI는 많은 데이터로 학습된 언어 모델을 기반으로 합니다. 사용자는 자연어 형태의 프롬프트를 입력하고, 모델은 단어와 문장 요소 사이의 관계를 이용해 적절한 응답을 생성합니다.

![Generative AI application](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-ai-fundamentals/media/generative-ai.png)
```plain text
프롬프트 → 언어 모델 → 생성된 응답
```

언어 모델은 규모와 목적에 따라 다음과 같이 구분할 수 있습니다.

- **LLM(Large Language Model):** 규모가 크고 다양한 주제에 일반화하는 능력이 뛰어나지만, 더 많은 비용과 컴퓨팅 자원이 필요할 수 있습니다.
- **SLM(Small Language Model):** 더 작고 가벼우며, 특정 분야나 로컬 실행이 필요한 상황에 적합할 수 있습니다.
> LLM은 범용성과 확장성이 강점이고, SLM은 비용·속도·로컬 실행 측면에서 유리할 수 있습니다.
>

### 2-3. AI 에이전트

AI 에이전트는 생성형 AI를 기반으로 자연어를 이해하고 추론하며, 도구를 이용해 정보를 찾거나 실제 작업을 수행하는 애플리케이션입니다.

![Agent with model, instructions, and tools](https://learn.microsoft.com/en-us/training/wwl-data-ai/get-started-ai-fundamentals/media/agent.png)
AI 에이전트는 다음 세 가지 요소로 구성됩니다.

1. **Language model:** 언어 이해와 추론을 담당합니다.
2. **Instructions:** 에이전트의 역할, 범위와 행동 방식을 정의합니다.
3. **Tools:** 정보를 찾거나 실제 작업을 수행합니다.
도구는 다음과 같이 구분할 수 있습니다.

- **Knowledge tools:** 검색, 문서와 데이터베이스처럼 정보를 제공하는 도구
- **Action tools:** 이메일 전송, 일정 변경과 시스템 제어처럼 실제 작업을 수행하는 도구
> **모델은 응답을 생성하고, 에이전트는 목표에 따라 도구를 사용합니다.** 이 차이가 생성형 AI와 AI 에이전트를 구분하는 핵심입니다.
>

### 2-4. 활용 사례

- 사용자 질문에 답하는 챗봇
- 반복 업무를 돕는 AI 비서
- 문서·코드·콘텐츠 초안 생성
- 자동 번역과 문서 요약
- 도구를 이용해 업무를 실행하는 에이전트
---

## ✅ 핵심 정리

1. 생성형 AI 모델은 프롬프트를 해석하고 새로운 콘텐츠를 생성합니다.
2. AI 에이전트는 언어 모델에 Instructions와 Tools를 결합하여 목표에 따라 행동합니다.
3. 모델은 주로 응답을 생성하고, 에이전트는 외부 정보를 조회하거나 실제 작업을 수행할 수 있습니다.
---

## 🧠 핵심 용어

- **Generative AI:** 새로운 텍스트, 이미지와 코드 등을 만드는 AI
- **Prompt:** 모델에 전달하는 자연어 지시나 질문
- **Language model:** 언어 요소의 관계를 학습해 입력을 이해하고 응답을 생성하는 모델
- **Instructions:** 에이전트의 역할과 행동 규칙
- **Tools:** 에이전트가 정보를 찾거나 행동하도록 돕는 기능
- **Grounding:** 외부 자료를 연결하여 답변의 근거를 강화하는 방식
