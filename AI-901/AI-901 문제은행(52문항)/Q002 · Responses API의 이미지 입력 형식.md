# Q002 · Responses API의 이미지 입력 형식

- **번호**: 2
- **모듈**: A5-U02. 멀티모달 모델로 이미지 분석하기
- **시험 영역**: A5. 컴퓨터 비전
- **유형**: Hotspot
- **정답**: base64로 인코딩한 이미지 데이터

## 문제

문장을 완성한다.

> OpenAI Responses API와 비전 지원 모델을 사용할 때 요청에 이미지를 포함하려면 이미지를 __ 형태로 제공할 수 있다.

- base64로 인코딩한 이미지 데이터
- CSV 파일 첨부
- MP4 비디오 스트림
- 공유 액세스 서명(SAS) 토큰
<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: base64로 인코딩한 이미지 데이터**

### 풀이

이미지 바이트를 base64 데이터 URI로 인코딩해 `input_image`의 `image_url`에 넣을 수 있다. 공개 URL이나 파일 ID도 지원되지만 제시된 후보 중 정답은 base64 이미지 데이터다.

### 시험 함정

SAS 토큰 자체는 이미지 콘텐츠가 아니다.

### 한 문장 정리

로컬 이미지는 base64 데이터 URI로 전송할 수 있다.

### 공식 출처

- [Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/responses)

</details>

---

## 학습 기록

- [ ] 이미지 입력 형식을 설명할 수 있다.
