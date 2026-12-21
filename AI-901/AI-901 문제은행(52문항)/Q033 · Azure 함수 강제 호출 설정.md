# Q033 · Azure 함수 강제 호출 설정

- **번호**: 33
- **모듈**: A2-U04. 에이전트 만들기
- **시험 영역**: A2. 생성형 AI와 에이전트
- **유형**: 객관식
- **정답**: A. required

## 문제

에이전트가 사용자 입력에 응답할 때 항상 Azure 함수를 호출하도록 하려면 `tool_choice`를 무엇으로 설정해야 하는가?

- A. required
- B. auto
- C. none
<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A. required**

### 풀이

`required`는 하나 이상의 도구 호출을 강제한다. `auto`는 모델 판단, `none`은 도구 호출 금지다.

### 시험 함정

항상 호출 요구사항에 auto를 선택하지 않는다.

### 한 문장 정리

도구 호출 강제는 `tool_choice=required`다.

### 공식 출처

- [Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

</details>

---

## 학습 기록

- [ ] required의 효과를 설명할 수 있다.
