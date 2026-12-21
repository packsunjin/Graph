# Q029 · Content Understanding 처리 방식

- **번호**: 29
- **모듈**: A6-U04. Content Understanding과 애플리케이션 연결
- **시험 영역**: A6. AI 기반 정보 추출
- **유형**: Hotspot
- **정답**: asynchronous

## 문제

문장을 완성한다.

> 콘텐츠가 Azure Content Understanding에 제출되면 분석은 __ 방식으로 수행된다.

- synchronous
- asynchronous
- 구조화되지 않은 텍스트로만 반환
- OCR 전용 처리로 제한
<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: asynchronous**

### 풀이

Content Understanding은 `begin_analyze()`로 작업을 제출하고 poller로 완료를 기다리는 장기 실행 작업 패턴을 사용한다.

### 시험 함정

결과 형식과 처리 실행 방식을 혼동하지 않는다.

### 한 문장 정리

Content Understanding 분석은 비동기 작업이다.

### 공식 출처

- [Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

</details>

---

## 학습 기록

- [ ] 비동기 분석 흐름을 설명할 수 있다.
