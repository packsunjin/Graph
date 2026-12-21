# 실습03. Microsoft Foundry 텍스트 분석(자연어처리) 시작하기

> **이 실습의 위치: AI-901 과정 → Microsoft Foundry 텍스트 분석 시작하기**
>
> 범용 생성형 AI 모델로 감정 분석·개체명 인식·요약을 체험하고, 목적별 Azure Language 분석기로 언어 감지·개인정보 식별까지 비교하는 실습이에요.
>

## 📌 실습 정보

| 항목 | 내용 |
|---|---|
| 실습 주제 | 감정 분석 · 개체명 인식 · 텍스트 요약 · 언어 감지 · 개인정보(PII) 식별 · Python 샘플 코드 |
| 난이도 | 200 (기초 이상 · 따라 하기 중심) |
| 예상 소요 시간 | 약 20분 |
| 필요 환경 | Azure 구독 · Microsoft Foundry 리소스 생성 권한 · 모델 배포 할당량 · 웹 브라우저 |
| 원본 실습 | [Get started with text analysis in Microsoft Foundry](https://github.com/MicrosoftLearning/mslearn-ai-fundamentals/blob/main/Instructions/Exercises/03b-text-analysis.md) |

> **화면이 스크린샷과 다를 수 있어요!**
>
> Microsoft Foundry 포털은 지속적으로 업데이트되므로 메뉴 위치, 버튼 이름, 모델 목록이 이미지와 조금 다를 수 있어요. 같은 기능의 메뉴를 찾아 진행하면 됩니다. 😊
>

## 🎯 실습 목표

이 실습을 마치면 다음을 할 수 있어요.

- 🏗️ Microsoft Foundry 프로젝트를 만들고 `gpt-4.1` 모델을 배포할 수 있어요.
- 😊 범용 AI 모델에 자연어 프롬프트를 사용해 텍스트의 **감정(긍정·중립·부정)**을 분석할 수 있어요.
- 🏷️ 자연어 프롬프트로 텍스트 속 **개체명(사람·장소·날짜 등)**을 추출할 수 있어요.
- 📝 자연어 프롬프트로 긴 텍스트를 한 문단으로 요약할 수 있어요.
- 🌍 Azure Language의 **언어 감지** 기능으로 입력 문서의 주 언어를 확인할 수 있어요.
- 🔐 Azure Language의 **PII 추출** 기능으로 이름, 전화번호, 주소 등 개인정보를 식별할 수 있어요.
- 🧑‍💻 Text Analytics SDK를 사용하는 Python 샘플 코드의 구조를 설명할 수 있어요.
- ⚖️ 범용 생성형 AI 모델과 목적별 분석 도구를 어떤 상황에서 선택할지 비교할 수 있어요.
## 🧠 미리 알아두기

- **텍스트 분석(Text analysis)** : 텍스트에서 의미, 언어, 감정, 주제, 개인정보 등의 정보를 찾아내는 작업이에요.
- **감정 분석****(Sentiment analysis)** : 텍스트가 긍정, 중립, 부정 중 어떤 정서를 담고 있는지 판단하는 작업이에요.
- **개체명 인식(Named Entity Recognition, NER)** : 사람, 장소, 날짜처럼 이름이 붙은 대상을 텍스트에서 찾아내는 작업이에요.
- **범용 AI 모델** : 자연어 프롬프트만으로 요약, 분류, 정보 추출 등 다양한 작업을 수행해요. 유연하지만 출력 형식이 매번 조금 달라질 수 있어요.
- **목적별 분석 도구** : 언어 감지나 PII 추출처럼 특정 작업에 최적화되어 구조화되고 일관된 결과를 제공해요.
- **PII(Personally Identifiable Information)** : 이름, 이메일, 전화번호, 주소처럼 개인을 식별할 수 있는 정보예요.
- **핵심구 추출(Key phrase extraction)** : 텍스트의 주요 내용이나 주제를 잘 나타내는 핵심 단어와 구문을 자동으로 찾아내는 작업이에요.(반복적으로 언급된 주요 주제와 표현)
- **신뢰도 점수(Confidence score)** : 분석 결과가 맞을 가능성을 수치로 표현한 값이에요.
- **MCP 서버**는 에이전트가 외부 서비스의 기능을 표준화된 도구로 검색하고 호출할 수 있게 합니다. **Azure Language MCP 서버를 연결하면 텍스트 분석 기능을 도구로 노출**할 수 있습니다.([Higgsfield MCP | AI Image & Video Generation for Any Agent](https://higgsfield.ai/ko/mcp?_gl=1*166n0ey*_up*MQ..*_ga*ODQwMzc0MDI0LjE3ODk0NjQyODE.*_ga_THH13P18SS*czE3ODk0NjQyODAkbzEkZzAkdDE3ODk0NjQyODAkajYwJGwwJGgw))
- 자연어 처리를 통해서 email 메시지를 업무 관련 또는 개인 메시지로 분류할 수 있습니다
## ✅ 시작 전 체크리스트

- [ ] ☁️ Azure 구독이 있는 계정으로 Microsoft Foundry에 로그인할 수 있어요.
- [ ] 🔑 리소스 그룹과 Foundry 리소스를 만들 권한이 있어요.
- [ ] 📦 모델을 배포할 수 있는 지역별 할당량이 있어요.
- [ ] 💻 크롬 또는 엣지 브라우저를 준비했어요.
- [ ] 🔐 실습 입력값에 실제 개인정보를 사용하지 않을 준비가 되었어요.
> **비용과 개인정보 안내**
>
> 모델 배포와 AI 서비스 호출에는 사용량에 따른 요금이 발생할 수 있어요. 실습에는 예시 데이터만 사용하고, 실제 학생·교직원·고객의 개인정보는 입력하지 마세요. 실습이 끝나면 마지막 **🧹 정리하기** 단계까지 완료해 주세요.
>

---

# 👣 Task 1. Microsoft Foundry 프로젝트 만들기

Foundry는 프로젝트 단위로 모델, 데이터, 도구와 AI 서비스를 관리해요.

- 1️⃣ 브라우저에서 [Microsoft Foundry](https://ai.azure.com)를 열고 Azure 계정으로 로그인해요.
```plain text
https://ai.azure.com
```

- 2️⃣ 상단 도구 모음에서 **New Foundry** 옵션을 활성화해요. 새 프로젝트 생성 화면이 나오면 고유한 프로젝트 이름을 입력하고 **Advanced options**를 펼쳐요.
| 설정 | 입력값 |
|---|---|
| Foundry resource | 사용 가능한 고유한 리소스 이름 |
| Subscription | 내 Azure 구독 |
| Resource group | 새로 만들거나 기존 그룹 선택 |
| Region | [Microsoft Foundry 권장 지역](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#region-availability) 중 하나 |

> **권한 오류가 발생한다면**
>
> 구독 정책에 따라 권장 리소스 자동 설정 옵션을 해제해야 할 수 있어요. 리소스 생성 권한이 없다면 관리자에게 역할을 확인해 주세요.
>

- 3️⃣ **Create**를 선택하고 프로젝트 생성이 완료될 때까지 기다려요. 빠른 시작 창이 열리면 닫아 프로젝트 홈 화면을 확인해요.
![Microsoft Foundry 프로젝트 홈 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/foundry-portal-home.png)
### ✍️ 내 프로젝트 정보

| 항목 | 내 설정 |
|---|---|
| 프로젝트 이름 |  |
| 리소스 그룹 |  |
| 지역 |  |

---

# 👣 Task 2. 범용 AI 모델 배포하기

먼저 범용 언어 모델을 사용해 자연어 프롬프트만으로 텍스트를 분석해 봐요.

- 1️⃣ **Discover** 페이지에서 **Models** 탭을 선택해 모델 카탈로그를 열어요.
![Microsoft Foundry 모델 카탈로그](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/models_page.png)
- 2️⃣ `gpt-4.1`을 검색해 모델 상세 페이지를 열고 특징과 기능을 확인해요.
- 3️⃣ **Deploy**를 선택하고 기본 설정으로 배포해요. 배포가 완료되면 채팅 플레이그라운드가 열려요.
> **할당량이 부족하다면**
>
> 같은 지역에서 사용할 수 있는 다른 채팅 지원 GPT 모델을 선택하거나, 모델 할당량이 있는 다른 지역에 새 프로젝트를 만들 수 있어요.
>

### 🔍 중간 점검 퀴즈 1

Q. 모델 카탈로그에서 모델을 찾아보는 것과 모델을 배포하는 것은 어떤 차이가 있을까요?

<details>
<summary>정답 확인하기</summary>

카탈로그에서는 모델의 특징과 조건을 확인하고, 배포 단계에서는 선택한 모델을 내 Azure 리소스에서 실제로 호출할 수 있는 실행 상태로 만들어요.

</details>

---

> **연관 기출문제**
>
> 모델 카탈로그에서 모델을 확인하고 배포한 이번 단계는 **Q043 · Foundry 모델 배포 전제 판단**, **Q050 · 다양한 모델 비교·배포 위치**와 연결됩니다. 두 문제의 상세 해설은 실습01에서 확인합니다.
>

---

# 👣 Task 3. 범용 AI 모델로 감정 분석하기

**감정 분석**은 대표적인 자연어 처리(NLP) 작업이에요. 리뷰나 SNS 게시글처럼 주관적인 텍스트가 긍정·중립·부정 중 어디에 가까운지 판단할 때 쓰여요.

- 1️⃣ 채팅 플레이그라운드에서 왼쪽 탐색 창을 접어 작업 공간을 넓혀요.
- 2️⃣ **Chat** 창에 아래 프롬프트를 입력해요.
```plain text
Analyze the following review, and determine whether the sentiment is positive, neutral, or negative:
---
I spent several nights at the Riverside Heights Hotel during a fall trip, and the experience was outstanding from start to finish. The welcome at arrival was warm and attentive, and the staff consistently went out of their way to be helpful. The overall atmosphere made my stay smooth and relaxing, and the location was extremely convenient for getting around the city. I left with a very positive impression and would confidently recommend this hotel to others looking for a pleasant and stress‑free stay.
---

다음 리뷰를 분석하여 그 성향이 긍정적인지, 중립적인지, 혹은 부정적인지 판단하십시오:
---
가을 여행 중 리버사이드 하이츠 호텔(Riverside Heights Hotel)에서 며칠간 머물렀는데, 시작부터 끝까지 모든 경험이 훌륭했습니다. 도착 시 따뜻하고 세심한 환대를 받았으며, 직원들은 언제나 적극적으로 도움을 주었습니다. 전반적인 분위기 덕분에 편안하고 여유롭게 지낼 수 있었고, 시내를 이동하기에도 위치가 매우 편리했습니다. 매우 긍정적인 인상을 받았기에, 즐겁고 스트레스 없는 숙박을 원하시는 분들께 이 호텔을 자신 있게 추천합니다.
---
```

- 3️⃣ 감정 분석 결과를 확인해요. 모델이 긍정·중립·부정 중 하나를 선택하고 근거를 함께 설명해요.
  ![image](../../_assets/images/3b5a6598e25a80c28550fd9f1323d1a9_image.png)
- 4️⃣ 이어서 다른 리뷰로도 시험해 봐요.
```plain text
What about this one?
---
I was disappointed with my visit to the Harbor View Inn earlier this year. The front desk process took much longer than expected, and staff responses to questions felt rushed and unhelpful. The room had ongoing maintenance issues, inconsistent internet access, and noticeable noise from the hallway throughout the night. Overall, the experience fell short of expectations, and I would not choose to stay there again.
---

이 후기는?
---
올해 초 Harbor View Inn을 방문했을 때 실망스러웠습니다. 프런트 데스크에서의 절차는 예상보다 훨씬 오래 걸렸고, 직원의 응대는 성의가 없고 별다른 도움이 되지 않는다는 느낌을 받았습니다. 객실에는 지속적인 시설 관리 문제가 있었으며, 인터넷 연결도 불안정했고 밤새 복도에서 들려오는 소음도 심했습니다. 전반적으로 기대에 미치지 못하는 경험이었기에, 다시는 이곳에 머물지 않을 것입니다.
---
```

### 📝 관찰 기록

- 첫 번째 리뷰의 감정 판단 결과와 근거:
- 두 번째 리뷰의 감정 판단 결과와 근거:
---

# 👣 Task 4. 범용 AI 모델로 개체명 인식하기

**개체명(Named entity)**은 텍스트에 등장하는 사람, 장소, 날짜처럼 중요한 항목을 말해요.

- 1️⃣ **Chat** 창 위쪽의 **New chat**(💬) 버튼으로 대화 기록을 지워요.
- 2️⃣ 아래 프롬프트를 입력하고 결과를 확인해요.
```plain text
List the named entities mentioned in this text:
---
Welcome to the Global Innovation Workshop!
We're excited to host sessions in London, Toronto, Chicago, and Austin this spring.
Visit our event page for specific dates, venues, and city details.
---

본문에 언급된 명칭들을 나열하세요:
---
글로벌 혁신 워크숍에 오신 것을 환영합니다!
올봄 런던, 토론토, 시카고, 오스틴에서 세션을 개최하게 되어 매우 기쁩니다.
자세한 날짜, 장소 및 도시 정보는 이벤트 페이지를 방문하세요.
---
```

모델이 텍스트에 언급된 구체적인 장소를 식별하는지 확인해요.

![image](../../_assets/images/3b5a6598e25a8046abbef1084fb79406_image.png)
### 📝 관찰 기록

- 모델이 찾아낸 개체명 목록:
- 개체명의 유형(사람/장소/날짜 등)을 구분해서 답했나요?
---

# 👣 Task 5. 범용 AI 모델로 텍스트 요약하기

**요약(Summarization)**은 문서의 핵심 내용을 더 짧은 텍스트로 압축하는 작업이에요.

- 1️⃣ **New chat**(💬) 버튼으로 대화 기록을 지워요.
- 2️⃣ 아래 프롬프트를 입력하고 결과를 확인해요.
```plain text
Summarize the following meeting transcript in a single paragraph
---
Jordan Lee: "We should pick a retreat location that's convenient for most people—Chicago and Nashville came to mind first."
Anika Sharma: "Chicago is central, but the venue costs there can add up quickly."
Carlos Ramirez: "I looked into a few alternatives, and Phoenix seems much easier when it comes to flights and space."
Jordan Lee: "That makes sense—Phoenix does offer more flexibility than Chicago or Portland."
Anika Sharma: "Portland would be enjoyable, but from a planning standpoint, Phoenix is simpler."
Carlos Ramirez: "Exactly. It scales better and avoids some of the pricing issues."
Jordan Lee: "So it sounds like Phoenix is our strongest option overall."
Anika Sharma: "Yes, I'm comfortable choosing Phoenix over the other cities."
Carlos Ramirez: "Agreed—let's move forward with Phoenix for the retreat."
---

다음 회의록을 한 단락으로 요약하세요.
---
조던 리: "대부분의 사람들이 편리하게 갈 수 있는 곳으로 워크숍 장소를 정해야 해요. 시카고와 내슈빌이 먼저 떠올랐어요."
아니카 샤르마: "시카고는 중심가에 있지만, 장소 대여 비용이 금방 늘어날 수 있어요."
카를로스 라미레즈: "몇 군데 다른 곳을 알아봤는데, 항공편과 장소 면에서 피닉스가 훨씬 수월해 보여요."
조던 리: "그럴듯하네요. 피닉스는 시카고나 포틀랜드보다 유연성이 더 높죠."
아니카 샤르마: "포틀랜드도 좋겠지만, 계획 측면에서 피닉스가 더 간단해요."
카를로스 라미레즈: "맞아요. 규모 확장도 용이하고 비용 문제도 피할 수 있죠."
조던 리: "그럼 피닉스가 전반적으로 가장 좋은 선택인 것 같네요."
아니카 샤르마: "네, 다른 도시들보다 피닉스를 선택하는 데 거리낌이 없어요."
카를로스 라미레즈: "동의합니다. 피닉스에서 워크숍을 진행합시다."
---
```

![텍스트 요약 결과](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/text_summary.png)
> 위 이미지는 구버전 예문(교육과정 리뷰) 기준 화면이에요. Phoenix 회의록 예문의 실제 화면은 원본 저장소에 아직 업로드되지 않았으니, 요약 결과 형식이 비슷하다는 정도로만 참고하세요.
>

### 📝 관찰 기록

- 모델이 남긴 핵심 내용 3가지:
- 원문에서 빠진 중요한 내용이 있었나요?
- 요약문이 한 문단이라는 요구를 따랐나요?
> **범용 모델의 장점과 주의점**
>
> 하나의 모델로 감정 분석·개체명 인식·요약까지 유연하게 수행할 수 있지만, 응답 형식이나 표현이 실행할 때마다 달라질 수 있어요. 자동 처리 시스템에서는 출력 검증이나 구조화 요청이 필요할 수 있어요.
>

---

# 👣 Task 6. 목적별 Azure Language 도구 열기

이제 특정 텍스트 분석 작업에 최적화된 Azure Language 분석기를 사용해 봐요.

- 1️⃣ Foundry 포털 상단 메뉴에서 **Build**를 선택해요.
- 2️⃣ 왼쪽 메뉴에서 **Deployments**를 선택하고, Deployments 페이지 상단에서 **AI Services**를 선택해요.
- 3️⃣ 음성, 번역, 언어, 콘텐츠 이해 등 다양한 AI 서비스를 확인해요.
![Foundry AI Services 화면](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/ai_services.png)
### 🔍 중간 점검 퀴즈 2

Q. 범용 AI 모델 대신 목적별 언어 분석기를 사용하는 것이 더 적합한 상황은 언제일까요?

<details>
<summary>정답 확인하기</summary>

대량 문서를 자동 처리하거나, 매번 같은 형식과 범주의 구조화된 결과가 필요하거나, 신뢰도 점수와 위치 정보처럼 정해진 필드가 필요한 경우에 목적별 분석기가 더 적합해요.

</details>

---

> **연관 기출문제**
>
> 모델과 Azure AI 서비스를 애플리케이션에서 호출할 때 사용하는 엔드포인트와 인증 정보는 **Q023 · 모델 배포와 추론 설정 판단**, **Q030 · 배포 모델 호출에 필요한 정보**와 연결됩니다. 두 문제의 상세 해설은 실습01에서 확인합니다.
>

---

# 👣 Task 7. 텍스트의 언어 감지하기

다국어 문서를 처리할 때는 먼저 주 언어를 알아낸 뒤 적절한 모델이나 번역 경로로 전달하는 경우가 많아요.

- 1️⃣ AI 서비스 목록에서 **Azure Language - Language detection** 분석기를 선택해요.
- 2️⃣ **Input text**에서 제공되는 예제 문서 하나를 선택하고 **Detect**를 눌러요.
- 3️⃣ 감지된 언어 이름, 언어 코드와 신뢰도 점수를 확인해요.
![언어 감지 결과](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/language_detection.png)
- 4️⃣ **Edit** 아이콘을 눌러 입력을 다시 편집할 수 있게 한 뒤 아래 스페인어 문장을 입력해요.
```plain text
¡Hola! Me llamo Josefina y vivo en Madrid, España. Soy doctora en un hospital, ¡lo que me mantiene muy ocupada!
```

- 5️⃣ **Detect**를 선택하고 결과를 확인해요.
### ✍️ 결과 기록

| 항목 | 결과 |
|---|---|
| 감지된 언어 |  |
| 언어 코드 |  |
| 신뢰도 점수 |  |

### 🧩 미니 챌린지

- 한국어와 영어가 섞인 문장을 입력해 주 언어가 어떻게 결정되는지 확인해 보세요.
- 아주 짧은 문장과 긴 문장의 신뢰도 점수를 비교해 보세요.
> 직접 작성하기 어려운 언어는 [Bing Translator](https://www.bing.com/translator)를 활용해 예문을 만들 수 있어요.
>

---

# 👣 Task 8. 텍스트에서 개인정보(PII) 찾기

조직은 개인정보(Personally Identifiable Information) 보호 정책과 법규를 준수하기 위해 문서 속 이름, 전화번호, 주소 등을 찾아 마스킹하거나 제거해야 해요.

- 1️⃣ 현재 분석기 화면의 **Type** 목록에서 **Text PII extraction**을 선택해요. 또는 AI 서비스 목록으로 돌아가 **Azure Language - Text PII extraction**을 선택해요.
- 2️⃣ 제공된 샘플 문서 하나를 선택하고 **Detect**를 눌러 PII 결과를 확인해요.
![PII 식별 결과](https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-fundamentals/main/Instructions/Exercises/media/pii_extraction.png)
- 3️⃣ **Edit**를 눌러 입력을 다시 편집하고 아래 예문을 입력해요.
```plain text
Maria Garcia called from 020 7946 0958 and asked to send documents to 42 Market Road, London, UK, SW1A 1AA.

마리아 가르시아는 020 7946 0958번으로 전화하여 영국 런던 마켓 로드 42번지(SW1A 1AA)로 서류를 보내달라고 요청했습니다.
```

- 4️⃣ **Detect**를 선택하고 이름, 전화번호, 주소와 우편번호가 어떤 범주로 식별되는지 확인해요.
### ✍️ PII 분석 결과

| 발견된 값 | 분류 | 신뢰도 |
|---|---|---|
|  |  |  |
|  |  |  |
|  |  |  |

> **실제 개인정보는 사용하지 마세요**
>
> 실습에는 가상 예시만 사용하세요. 실제 연락처나 주소를 입력하면 데이터 처리 정책과 조직의 보안 규정을 위반할 수 있어요.
>

Azure Language가 식별할 수 있는 전체 범주는 [PII 엔터티 범주 문서](https://learn.microsoft.com/azure/ai-services/language-service/personally-identifiable-information/concepts/entity-categories-list)에서 확인할 수 있어요.

---

## NER과 PII Recognition 비교

Task 4의 NER은 사람·조직·위치처럼 일반적인 이름이 붙은 대상을 찾는 것이 목적이고, Task 8의 PII Recognition은 개인정보 보호가 목적입니다. 시험에서는 이 둘을 구분해야 합니다.

| 기능 | 주요 식별 대상 | 대표 목적 |
|---|---|---|
| Named Entity Recognition (NER) | 사람, 조직, 위치, 날짜, 수량 등 | 문장의 주요 대상과 유형 파악 |
| PII Recognition | 전화번호, 이메일, 주소, 계좌·신분 정보 등 개인 식별 정보 | 개인정보 탐지와 마스킹·보호 |

> **시험 포인트**
>
> 사람·조직·위치의 언급을 유형별로 찾으면 NER입니다. 개인정보를 찾아 보호하거나 가릴 목적이면 PII Recognition입니다. 사람 이름은 두 기능에서 모두 감지될 수 있으므로 문제의 목적을 함께 확인합니다.
>

---

# 👣 Task 9. PII 분석용 Python 코드 확인하기

Foundry는 일부 Azure Language 기능을 애플리케이션에서 사용할 수 있도록 샘플 코드를 제공해요.

- 1️⃣ 오른쪽 영역에서 **Code** 탭을 선택해요.
- 2️⃣ API 키와 엔드포인트, `TextAnalyticsClient`, `recognize_pii_entities` 메서드의 역할을 확인해요.
```python
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

key = "<your-api-key>"
endpoint = "https://<your-resource>.cognitiveservices.azure.com/"

def authenticate_client():
    credential = AzureKeyCredential(key)
    return TextAnalyticsClient(
        endpoint=endpoint,
        credential=credential
    )

client = authenticate_client()

def pii_recognition_example(client):
    documents = ["<text-to-analyze>"]
    response = client.recognize_pii_entities(documents, language="en")

    for document in response:
        if not document.is_error:
            print("Redacted Text:", document.redacted_text)
            for entity in document.entities:
                print("Entity:", entity.text)
                print("Category:", entity.category)
                print("Confidence:", entity.confidence_score)

pii_recognition_example(client)
```

### 🔎 코드 읽기 포인트

| 코드 요소 | 역할 |
|---|---|
| `AzureKeyCredential` | Azure Language 서비스 호출에 사용할 키 인증 정보 |
| `TextAnalyticsClient` | 텍스트 분석 API와 통신하는 클라이언트 객체 |
| `recognize_pii_entities` | 문서에서 개인정보 엔터티를 탐지하는 메서드 |
| `redacted_text` | 탐지된 개인정보가 가려진 텍스트 |
| `confidence_score` | 각 엔터티 탐지 결과의 신뢰도 |

> **API 키를 코드에 직접 저장하지 마세요**
>
> 실제 애플리케이션에서는 환경 변수, Azure Key Vault 또는 Microsoft Entra ID 인증을 사용하세요. GitHub 저장소나 과제 파일에 키를 올리면 안 됩니다.
>

---

# ⚖️ 범용 AI 모델과 목적별 분석 도구 비교

| 비교 항목 | 범용 생성형 AI 모델 | Azure Language 목적별 도구 |
|---|---|---|
| 사용 방법 | 자연어 프롬프트 | 정해진 분석기와 API |
| 장점 | 유연하고 다양한 작업 수행 | 구조화되고 일관된 결과 |
| 출력 | 자연어 중심, 변동 가능 | 엔터티·범주·점수 등 정형 데이터 |
| 적합한 사례 | 감정 분석, 요약, 개체명 인식, 탐색적 분석 | 자동화 파이프라인, 대량 처리, 규칙 기반 후속 처리 |
| 주의점 | 사실 오류와 형식 변동 검증 필요 | 지원되는 분석 유형과 언어 범위 확인 필요 |

### 🔍 최종 점검 퀴즈

Q. 고객 문의 10만 건에서 전화번호와 이메일을 찾아 자동으로 가려야 한다면 어떤 방식을 우선 선택하는 것이 좋을까요?

<details>
<summary>정답 확인하기</summary>

정형화된 PII 범주와 일관된 결과가 필요한 대량 자동 처리이므로 Azure Language의 PII 추출 도구가 더 적합해요. 범용 모델은 복합적인 문맥 해석이나 후속 요약에 추가로 활용할 수 있어요.

</details>

---

# ✅ 실습 완료 체크리스트

- [ ] Microsoft Foundry 프로젝트를 만들었어요.
- [ ] `gpt-4.1` 또는 대체 채팅 모델을 배포했어요.
- [ ] 범용 모델로 리뷰의 감정을 분석했어요.
- [ ] 범용 모델로 텍스트의 개체명을 추출했어요.
- [ ] 범용 모델로 회의록을 요약했어요.
- [ ] Azure Language에서 언어 감지를 실행했어요.
- [ ] 예시 문장에서 PII를 식별했어요.
- [ ] Python 샘플 코드의 주요 구성 요소를 확인했어요.
- [ ] 범용 모델과 목적별 도구의 차이를 설명할 수 있어요.
- [ ] 불필요한 Azure 리소스를 정리했어요.
## 💬 한 줄 회고

- 가장 흥미로웠던 분석 기능:
- 범용 모델이 더 적합하다고 생각한 사례:
- 목적별 분석 도구가 더 적합하다고 생각한 사례:
- 실제 전공 수업이나 프로젝트에 적용하고 싶은 방법:
---

# 🧹 정리하기

실습을 마쳤고 리소스를 더 이상 사용하지 않는다면 불필요한 비용을 방지하기 위해 삭제해요.

- 1️⃣ [Azure Portal](https://portal.azure.com)을 열어요.
- 2️⃣ 이번 실습에서 사용한 리소스 그룹을 선택해요.
- 3️⃣ **Delete resource group**을 선택해요.
- 4️⃣ 리소스 그룹 이름을 입력하고 삭제를 확인해요.
