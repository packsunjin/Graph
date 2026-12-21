# Q038 · Responses API 멀티모달 타입

- **번호**: 38
- **모듈**: A5-U02. 멀티모달 모델로 이미지 분석하기
- **시험 영역**: A5. 컴퓨터 비전
- **유형**: Drag and Drop
- **정답**: input_text / input_image

## 문제

코드의 두 빈칸을 완성한다.

```python
"content": [
  {"type": "________", "text": "What is in this image?"},
  {"type": "________", "image_url": image_url}
]
```

배치할 값: `input_image`, `input_text`, `input_url`, `output_image`, `output_text`

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: input_text / input_image**

### 풀이

사용자 입력 텍스트 타입은 `input_text`, 이미지 입력 타입은 `input_image`다.

### 시험 함정

`output_text`와 `output_image`는 입력 타입이 아니다.

### 한 문장 정리

텍스트는 input_text, 이미지는 input_image다.

### 공식 출처

- [Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

</details>

---

## 학습 기록

- [ ] content item 타입을 구분할 수 있다.
