# Q042 · PDF 분석 SDK 호출 순서

- **번호**: 42
- **모듈**: A6-U04. Content Understanding과 애플리케이션 연결
- **시험 영역**: A6. AI 기반 정보 추출
- **유형**: 객관식
- **정답**: C. begin_analyze() 후 poller.result()

## 문제

Python SDK로 PDF를 분석하고 필드 추출 결과를 가져오려면 어떻게 해야 하는가?

- A. `analyze()`로 동기 결과 반환
- B. 응답 헤더에서 결과 읽기
- C. `begin_analyze()` 후 `poller.result()` 호출
- D. OCR 후 코드에서 직접 필드 매핑
<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: C.** **`begin_analyze()`** **후** **`poller.result()`**

### 풀이

Content Understanding SDK는 비동기 장기 실행 작업 패턴을 사용한다. `begin_analyze()`가 poller를 반환하고 `result()`가 완료 결과를 제공한다.

### 시험 함정

자체 OCR 파이프라인과 스키마 기반 analyzer를 구분한다.

### 한 문장 정리

PDF 분석은 begin_analyze와 poller.result 순서로 처리한다.

### 공식 출처

- [Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

</details>

---

## 학습 기록

- [ ] SDK 분석 순서를 설명할 수 있다.
