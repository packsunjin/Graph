# Q045 · 콘텐츠 형식별 analyzer 매핑

- **번호**: 45
- **모듈**: A6-U04. Content Understanding과 애플리케이션 연결
- **시험 영역**: A6. AI 기반 정보 추출
- **유형**: Drag and Drop
- **정답**: 스캔 송장: document analyzer / 음성 메일: audio analyzer

## 문제

콘텐츠 형식별 analyzer를 연결한다.

| 콘텐츠 | analyzer |
|---|---|
| PDF 스캔 송장 | ? |
| WAV 음성 메일 | ? |

선택 후보: audio analyzer, document analyzer, image analyzer, video analyzer

<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: PDF 송장 = document analyzer / WAV 음성 = audio analyzer**

### 풀이

PDF 송장은 문서 레이아웃·OCR·필드 추출을 수행하는 document analyzer, WAV 녹음은 전사와 오디오 필드 추출을 수행하는 audio analyzer를 사용한다.

### 시험 함정

스캔 문서라고 해서 image analyzer를 선택하지 않는다.

### 한 문장 정리

PDF는 document analyzer, WAV는 audio analyzer다.

### 공식 출처

- [Content Understanding overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

</details>

---

## 학습 기록

- [ ] 콘텐츠와 analyzer를 연결할 수 있다.
