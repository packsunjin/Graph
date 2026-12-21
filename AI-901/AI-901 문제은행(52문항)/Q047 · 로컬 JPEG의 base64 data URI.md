# Q047 · 로컬 JPEG의 base64 data URI

- **번호**: 47
- **모듈**: A5-U02. 멀티모달 모델로 이미지 분석하기
- **시험 영역**: A5. 컴퓨터 비전
- **유형**: 객관식
- **정답**: A. data:image/jpeg;base64,<binary_image_data>

## 문제

로컬 JPEG 이미지를 바이너리 데이터로 요청에 포함하려면 `image_url.url`을 무엇으로 설정해야 하는가?

- A. `data:image/jpeg;base64,<binary_image_data>`
- B. `file:///C:/images/photo.jpg`
- C. `C:\images\photo.jpg`
- D. 공개 Blob URL
<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: A.** **`data:image/jpeg;base64,<binary_image_data>`**

### 풀이

로컬 파일 바이트를 직접 포함하려면 base64로 인코딩하고 MIME 형식을 포함한 data URI를 만든다. 로컬 경로는 원격 서비스가 읽을 수 없다.

### 시험 함정

공개 URL 방식과 인라인 base64 방식을 구분한다.

### 한 문장 정리

로컬 이미지 바이트는 data:image/jpeg;base64 형식으로 보낸다.

### 공식 출처

- [Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

</details>

---

## 학습 기록

- [ ] base64 data URI 형식을 설명할 수 있다.
