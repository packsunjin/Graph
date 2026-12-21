# Q032 · tool_choice 설정 판단

- **번호**: 32
- **모듈**: A2-U04. 에이전트 만들기
- **시험 영역**: A2. 생성형 AI와 에이전트
- **유형**: Yes/No
- **정답**: 예 / 아니오 / 예

## 문제

`tool_choice`에 관한 문장을 판단한다.

1. `auto`는 에이전트가 도구 호출 여부를 결정하게 한다.
2. `none`은 모델이 도구 호출 여부를 결정하게 한다.
3. `required`는 실행마다 하나 이상의 도구를 반드시 호출하게 한다.
<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: 예 / 아니오 / 예**

### 풀이

`auto`는 모델 선택, `none`은 도구 호출 금지, `required`는 도구 호출 필수 설정이다.

### 시험 함정

`none`을 자동 선택으로 해석하지 않는다.

### 한 문장 정리

auto는 선택, none은 금지, required는 필수 호출이다.

### 공식 출처

- [Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

</details>

---

## 학습 기록

- [ ] 세 설정의 차이를 설명할 수 있다.
