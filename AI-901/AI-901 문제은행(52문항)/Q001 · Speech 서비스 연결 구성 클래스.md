# Q001 · Speech 서비스 연결 구성 클래스

- **번호**: 1
- **모듈**: A4-U02. 음성 인식
- **시험 영역**: A4. 음성 AI
- **유형**: 객관식
- **정답**: D. SpeechConfig

## 문제

Azure Speech SDK로 실시간 음성 대화 Python 앱을 개발한다. Azure Speech 서비스 연결을 구성할 클래스는 무엇인가?

- A. `AudioOutputConfig`
- B. `SpeechSynthesizer`
- C. `AudioConfig`
- D. `SpeechConfig`
<details>
<summary>✅ 정답 및 해설 보기</summary>

**정답: D. SpeechConfig**

### 풀이

`SpeechConfig`는 Speech 리소스의 키·지역 또는 엔드포인트 등 서비스 연결 정보를 구성한다. `AudioConfig`는 오디오 입출력 경로, `SpeechSynthesizer`는 음성 합성을 담당한다.

### 시험 함정

연결 설정과 오디오 장치 설정을 혼동하지 않는다.

### 한 문장 정리

Speech 서비스 연결은 `SpeechConfig`로 구성한다.

### 공식 출처

- [Speech to text quickstart](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/get-started-speech-to-text)

</details>

---

## 학습 기록

- [ ] 각 클래스의 역할을 구분할 수 있다.
