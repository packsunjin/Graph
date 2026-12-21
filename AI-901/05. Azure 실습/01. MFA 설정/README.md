# MFA 설정

> **Microsoft MFA를 직접 설정하고 로그인까지 확인해요.**
>
> PC와 스마트폰을 번갈아 사용하므로 두 기기를 모두 준비해 주세요.
>

> **MFA 실습에서 알아둘 점**
>
> - Microsoft/Azure에 로그인할 때 MFA 인증이 요구될 수 있어요.
> - Microsoft Authenticator에서는 PC에 표시된 숫자를 앱에 입력하는 **숫자 일치(Number Matching)** 방식으로 승인해요.
> - 로그인 환경에 따라 화면 모양이나 승인 방식이 조금 다르게 보일 수 있어요.

## 📌 실습 정보

| 항목 | 내용 |
|---|---|
| 실습 주제 | Microsoft Authenticator 설치 · 학교 계정 등록 · QR 코드 연결 · 숫자 일치 승인 · MFA 로그인 확인 |
| 난이도 | 100 (입문 · 따라 하기 중심) |
| 예상 소요 시간 | 약 15~20분 |
| 필요 환경 | 💻 PC 브라우저 + 📱 스마트폰을 동시에 사용 |
| 사전 조건 | Microsoft 계정과 비밀번호를 알고 있어야 해요 |
| 권장 앱 | 최신 버전의 **Microsoft Authenticator** |

> **화면이 예시와 조금 달라도 괜찮아요.**
>
> 현재 화면에서는 로고·버튼 위치·문구가 다르게 보일 수 있지만 **Authenticator 등록 → QR 코드 스캔 → 숫자 일치 → 완료** 순서대로 진행하면 돼요.
>

## 🎯 실습 목표

- 🔐 MFA가 무엇인지 설명할 수 있어요.
- 📱 Microsoft Authenticator 앱을 학교 계정에 연결할 수 있어요.
- 📷 PC에 표시된 QR 코드를 스마트폰으로 스캔할 수 있어요.
- 🔢 PC에 표시된 숫자를 Authenticator에 입력하여 로그인 요청을 승인할 수 있어요.
- ✅ 실제 Azure/Microsoft 로그인에서 MFA가 정상 동작하는지 확인할 수 있어요.
- 🚨 내가 시작하지 않은 MFA 요청을 승인하지 않아야 한다는 원칙을 이해할 수 있어요.
## 🧠 미리 알아두기

> **MFA(Multi-Factor Authentication, 다단계 인증)**
>
> 비밀번호 하나만 확인하는 대신 서로 다른 종류의 인증 요소를 두 가지 이상 확인하는 방식이에요. 예를 들어 **비밀번호(내가 아는 것)** + **스마트폰(내가 가진 것)** 을 함께 확인해요.
>

### 🔎 이번 실습에서 사용하는 흐름

```mermaid
flowchart LR
A["💻 PC에서 로그인"] --> B["📱 Authenticator 등록"]
B --> C["📷 QR 코드 스캔"]
C --> D["🔢 숫자 일치"]
D --> E["✅ MFA 등록 완료"]
E --> F["🔐 실제 로그인 테스트"]
```

## ✅ 시작 전 체크리스트

- [ ] 💻 PC에서 Chrome 또는 Edge 브라우저를 사용할 수 있어요.
- [ ] 📱 스마트폰이 인터넷에 연결되어 있어요.
- [ ] 🔋 스마트폰 배터리가 충분해요.
- [ ] 🔑 학교 Microsoft 계정의 비밀번호를 알고 있어요.
- [ ] 📲 App Store 또는 Google Play에서 앱을 설치할 수 있어요.
---

# 👣 Task 1. PC에서 MFA 등록 시작하기

![수업에서 안내받은 Microsoft 계정으로 로그인해요. (예: `jnuai01@aiakor.onmicrosoft.com`)](../../_assets/images/3dba6598e25a806d807dc69de8c4938f_MFA_PC_%EC%8B%9C%EC%9E%91_QR.svg)
1. **필요한 동작 / 추가 보안 확인이 필요합니다**와 비슷한 화면이 나타나면 **다음**을 선택해요.
2. **Microsoft Authenticator** 설정 화면에서도 **다음**을 선택해요.
3. **계정 설정** 화면에서 다시 **다음**을 선택해요.
> 화면 문구가 **"추가 정보가 필요합니다"**, **"계정을 안전하게 유지"**, **"보안 정보를 설정하세요"**처럼 다르게 보일 수 있어요. 모두 MFA 등록을 시작하는 같은 목적의 화면이에요.
>

![Microsoft 공식 문서의 보안 정보 등록 예시](https://learn.microsoft.com/entra/identity/authentication/media/howto-registration-mfa-sspr-combined/combined-security-info-more-required.png)
---

# 👣 Task 2. PC에 QR 코드 화면 띄워 두기

![image](../../_assets/images/3dba6598e25a8059a111de27e91c93fc_MFA_Task2_QR%EC%BD%94%EB%93%9C_%ED%99%94%EB%A9%B4.svg)
1. PC에서 **QR 코드 스캔** 화면이 나타날 때까지 진행해요.
2. QR 코드가 보이면 **PC 화면을 그대로 유지**해요.
3. 아직 PC에서 **다음**을 누르지 마세요.
4. 이제 스마트폰으로 이동해요.
> **QR 코드는 PC에서 보이고, 스마트폰으로 찍어요.**
>
> PC에 표시된 QR 코드는 **스마트폰의 Microsoft Authenticator 앱으로 스캔**해요.
>

---

# 👣 Task 3. 스마트폰에 Microsoft Authenticator 설치하기

![image](../../_assets/images/3dba6598e25a802ca514e972559af8a2_MFA_Task3_Authenticator_%EC%84%A4%EC%B9%98.svg)
1. 스마트폰에서 **App Store(iPhone)** 또는 **Google Play(Android)** 를 열어요.
2. `Microsoft Authenticator`를 검색해요.
3. 개발자가 **Microsoft Corporation**인지 확인하고 설치해요.
4. 설치가 끝나면 앱을 실행해요.
> **비슷한 이름의 Authenticator 앱을 주의하세요.**
>
> 이번 실습에서는 Microsoft의 푸시 알림과 숫자 일치를 사용하므로 반드시 **Microsoft Authenticator**를 설치하는 것이 좋아요.
>

[Microsoft Authenticator 공식 안내](https://www.microsoft.com/security/mobile-authenticator-app)

---

# 👣 Task 4. 회사 또는 학교 계정 추가하기

![스마트폰 앱 설치·회사 또는 학교 계정 추가·QR 코드 스캔 흐름](../../_assets/images/3dba6598e25a8037a93fdb510c2c2b3f_MFA_%EC%8A%A4%EB%A7%88%ED%8A%B8%ED%8F%B0_%EC%95%B1%EC%84%A4%EC%B9%98_QR.svg)
1. Authenticator 앱을 처음 실행했다면 개인정보 안내를 확인하고 계속 진행해요.
2. **계정 추가(Add account)** 를 선택해요.
3. **회사 또는 학교 계정(Work or school account)** 을 선택해요.
4. **QR 코드 스캔(Scan QR code)** 을 선택해요.
5. 카메라 권한을 요청하면 허용해요.
6. PC 화면에 띄워 둔 QR 코드를 스마트폰으로 스캔해요.
> 앱 버전에 따라 첫 화면이 다를 수 있어요. **회사 또는 학교 계정 → QR 코드 스캔** 순서로 진행해요.
>

---

# 👣 Task 5. QR 코드 등록 완료하고 PC에서 다음 누르기

![image](../../_assets/images/3dba6598e25a807fb967f86e2176d129_MFA_Task5_QR%EB%93%B1%EB%A1%9D%EC%99%84%EB%A3%8C.svg)
1. QR 코드를 정상적으로 읽으면 Authenticator에 학교 계정이 추가돼요.
2. 스마트폰에서 계정이 보이는지 확인해요.
3. 다시 PC로 돌아와 **다음**을 눌러요.
4. Authenticator 연결을 확인하기 위한 **테스트 알림**이 표시돼요.
> **진행 순서를 다시 확인해요.**
>
> **PC에서 QR 코드 표시 → 스마트폰으로 스캔 → PC로 돌아와 다음** 순서로 진행해요.
>

> QR 코드가 만료되거나 인식되지 않으면 PC에서 이전 단계로 돌아가 **새 QR 코드를 다시 표시**한 뒤 재시도하면 돼요.
>

---

# 👣 Task 6. 숫자 일치(Number Matching)로 승인하기

![PC의 숫자를 Authenticator에 입력해 승인하는 숫자 일치 흐름](../../_assets/images/3dba6598e25a8054887ed575444afae6_MFA_%EC%88%AB%EC%9E%90%EC%9D%BC%EC%B9%98_%EC%99%84%EB%A3%8C.svg)
1. PC 로그인 화면에 **2자리 숫자**가 표시돼요.
2. 스마트폰에 Microsoft Authenticator 알림이 오면 열어요.
3. PC에 표시된 숫자를 Authenticator 앱에 그대로 입력해요.
4. 앱에 표시되는 **애플리케이션 이름**과 **로그인 위치**도 함께 확인해요. 조직 설정에 따라 이 추가 정보가 표시될 수 있어요.
5. 내가 시작한 로그인 요청이 맞으면 **예/승인**을 선택해요.
![Microsoft 공식 문서의 최신 숫자 일치(Number Matching) 예시](https://learn.microsoft.com/en-us/entra/identity/authentication/media/howto-authentication-passwordless-phone/phone-sign-in-microsoft-authenticator-app.png)
> **PC에 표시된 숫자를 Authenticator 앱에 그대로 입력해요.**
>
> Authenticator 앱에는 계정·애플리케이션·위치 정보가 함께 표시될 수 있으니, 내가 시작한 로그인 요청이 맞는지 확인한 뒤 승인해요.
>

> **내가 로그인을 시작하지 않았다면 승인하지 마세요.**
>
> 숫자가 맞더라도 내가 시작한 로그인인지 먼저 확인해야 해요. 낯선 애플리케이션 이름이나 위치가 보이면 요청을 거절하고 비밀번호 변경 또는 관리자 문의를 고려하세요.
>

> **화면이 다르게 보일 수 있어요.**
>
> Authenticator에서는 조직 설정이나 로그인 환경에 따라 **앱 이름·위치 정보**가 함께 표시되거나 승인 화면이 조금 다르게 나타날 수 있어요.
>

---

# 👣 Task 7. MFA 등록 완료 확인하기

![image](../../_assets/images/3dba6598e25a8028b1a2f183c1635d87_MFA_Task7_%EB%93%B1%EB%A1%9D%EC%99%84%EB%A3%8C.svg)
1. PC에서 **성공(Success)** 또는 등록 완료 메시지를 확인해요.
2. **완료(Done)** 를 선택해요.
3. Authenticator 앱의 계정 목록에 학교 계정이 표시되는지 확인해요.
> 여기까지 완료했다면 **학교 계정 + Microsoft Authenticator** 연결이 끝난 거예요.
>

---

# 👣 Task 8. 실제 MFA 로그인 테스트하기

![MFA 로그인 절차를 한눈에 보는 안내 이미지](../../_assets/images/3dba6598e25a80818c04f80aa0e3c8da_MFA_%EB%A1%9C%EA%B7%B8%EC%9D%B8_%EC%A0%88%EC%B0%A8.svg)
이제 실제 로그인을 한 번 진행해서 MFA가 정상적으로 동작하는지 확인해요.

1. 브라우저에서 Azure Portal 또는 Microsoft 로그인 페이지를 열어요.
2. 학교 계정을 입력하고 **다음**을 선택해요.
3. 비밀번호를 입력하고 로그인해요.
4. PC에 숫자가 표시되면 스마트폰의 Authenticator 알림을 열어요.
5. 숫자를 입력하고 승인을 완료해요.
6. **로그인 상태를 유지하시겠습니까?**가 나오면 공용 PC에서는 **아니요**, 개인 PC에서는 수업 환경에 따라 선택해요.
> **공용 강의실 PC에서는 로그인 상태를 유지하지 않는 것을 권장해요.**
>
> 실습이 끝난 뒤 반드시 로그아웃하고 브라우저 창도 닫아 주세요.
>

---

## 🆘 문제 해결

![image](../../_assets/images/3dba6598e25a80f4ae1de03a5ae7f3cb_MFA_%EB%AC%B8%EC%A0%9C%ED%95%B4%EA%B2%B0_%EA%B0%80%EC%9D%B4%EB%93%9C.svg)
> **문제가 생기면 순서대로 확인해요.**
>
> ① PC 화면을 그대로 유지했는지 → ② 스마트폰 인터넷·알림 권한 → ③ Authenticator에서 회사 또는 학교 계정을 선택했는지 → ④ 필요하면 QR 코드를 새로 표시했는지 확인해요.
>

| 증상 | 확인할 내용 |
|---|---|
| QR 코드가 인식되지 않아요 | Authenticator 앱의 **QR 코드 스캔** 기능으로 찍고 있는지, 카메라 권한이 허용되어 있는지 확인해요. 오래 열린 QR 코드는 새로 표시해서 다시 시도해요. |
| Authenticator 알림이 안 와요 | 스마트폰 인터넷 연결과 알림 권한을 확인한 뒤 앱을 직접 열어 보세요. |
| 숫자 입력 창이 안 보여요 | 다른 인증 방법이 기본값으로 설정되어 있을 수 있어요. 화면의 **다른 방법으로 로그인** 또는 **다른 방법 설정**을 확인해요. |
| 이미 계정이 등록되어 있어요 | 기존 등록이 정상 동작하면 다시 추가할 필요가 없어요. `https://aka.ms/mysecurityinfo`에서 등록된 인증 방법을 확인할 수 있어요. |
| 휴대폰을 바꿨어요 | 기존 기기에서 새 기기를 등록하거나, 학교 관리자에게 인증 방법 초기화를 요청해야 할 수 있어요. |
| 계속 추가 보안 정보 등록이 떠요 | 학교의 SSPR/MFA 정책에서 추가 인증 방법을 요구할 수 있어요. 화면에서 요구하는 최소 인증 방법을 모두 등록해 주세요. |

## 🔍 중간 점검 퀴즈

<details>
<summary>Q1. PC에 QR 코드가 나타났습니다. 어느 기기로 스캔해야 할까요?</summary>

**스마트폰의 Microsoft Authenticator 앱**으로 스캔해요.

</details>

<details>
<summary>Q2. PC에 숫자 42가 표시되었습니다. 무엇을 해야 할까요?</summary>

스마트폰의 Authenticator 알림을 열고 **42를 입력한 뒤**, 내가 시작한 로그인인지 확인하고 승인해요.

</details>

<details>
<summary>Q3. 내가 로그인하지 않았는데 Authenticator 승인 요청이 왔습니다. 어떻게 해야 할까요?</summary>

**승인하지 않습니다.** 요청을 거절하고 반복되면 비밀번호 변경과 관리자 문의를 고려해요.

</details>

## ✅ 완료 체크

![image](../../_assets/images/3dba6598e25a80fe975fea85e33a0035_MFA_%EC%99%84%EB%A3%8C%EC%B2%B4%ED%81%AC.svg)
> **아래 항목이 모두 체크되면 MFA 실습 완료예요.**
>
> 마지막으로 실제 Microsoft 또는 Azure 로그인에서 숫자 일치 인증이 정상 동작하는지 한 번 확인해 주세요.
>

- [ ] Microsoft Authenticator가 설치되어 있어요.
- [ ] Authenticator에 학교 계정이 보여요.
- [ ] QR 코드 등록을 완료했어요.
- [ ] 숫자 일치 방식으로 인증을 한 번 성공했어요.
- [ ] 실제 Microsoft/Azure 로그인까지 성공했어요.
- [ ] 내가 시작하지 않은 MFA 요청은 승인하지 않아야 한다는 것을 이해했어요.
> **MFA 실습 완료!**
>
> 이제 Azure Portal뿐 아니라 Azure CLI·PowerShell 등 관리 작업에서도 요구될 수 있는 MFA 인증을 처리할 준비가 되었어요.
>

---

## 📚 최신 내용 확인용 Microsoft 공식 문서

- [Azure 및 관리 포털의 필수 MFA](https://learn.microsoft.com/entra/identity/authentication/concept-mandatory-multifactor-authentication)
- [Microsoft Authenticator 숫자 일치(Number Matching)](https://learn.microsoft.com/entra/identity/authentication/how-to-mfa-number-match)
- [Authenticator 알림의 앱 이름·위치 정보](https://learn.microsoft.com/entra/identity/authentication/how-to-mfa-additional-context)
- [보안 정보에서 인증 방법 관리](https://aka.ms/mysecurityinfo)
> **실습을 마무리해요.**
>
> 마지막으로 **PC 화면 → 스마트폰 → 다시 PC** 순서로 인증이 정상적으로 완료되는지 확인해요.
>
