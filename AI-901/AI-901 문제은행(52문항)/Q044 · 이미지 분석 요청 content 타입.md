# Q044 · 이미지 분석 요청 content 타입

- **번호**: 44
- **모듈**: A5-U02. 멀티모달 모델로 이미지 분석하기
- **시험 영역**: A5. 컴퓨터 비전
- **유형**: 객관식
- **정답**: C. input_image

## 문제

Responses API로 비전 지원 모델에 분석할 이미지를 제공할 때 포함해야 하는 content item은 무엇인가?

- A. image_generation
- B. output_image
- C. input_image
- D. image_base64
<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: C. input_image**

### 풀이

이미지 입력 항목 타입은 `input_image`다. base64는 `image_url` 값에 데이터 URI로 넣는 인코딩 방식이다.

### 시험 함정

전송 인코딩과 content type 이름을 혼동하지 않는다.

### 한 문장 정리

이미지 분석 입력은 input_image로 보낸다.

### 공식 출처

- [Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

</details>

---

## 학습 기록

- [ ] input_image의 역할을 설명할 수 있다.
