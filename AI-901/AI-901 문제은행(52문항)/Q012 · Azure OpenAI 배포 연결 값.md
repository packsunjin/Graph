# Q012 · Azure OpenAI 배포 연결 값

- **번호**: 12
- **모듈**: A2-U03. 생성형 AI 모델 사용하기
- **시험 영역**: A2. 생성형 AI와 에이전트
- **유형**: Drag and Drop
- **정답**: resource1 / my-mini-gpt

## 문제

리소스 `Resource1`에 배포 이름 `my-mini-gpt`로 `gpt-4.1-mini`를 배포했다. 코드를 완성한다.

```python
base_url="https://________.openai.azure.com/openai/v1/"
response = client.responses.create(model="________", ...)
```

배치할 값: `gpt-4.1-mini`, `my-mini-gpt`, `project1`, `resource1`

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: resource1 / my-mini-gpt**

### 풀이

URL에는 Azure OpenAI 리소스 이름을, 요청의 `model`에는 Azure 배포 이름을 사용한다.

### 시험 함정

기본 모델명과 배포 이름을 혼동하지 않는다.

### 한 문장 정리

엔드포인트에는 리소스명, model에는 배포명을 넣는다.

### 공식 출처

- [Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

</details>

---

## 학습 기록

- [ ] 리소스명과 배포명을 구분할 수 있다.
