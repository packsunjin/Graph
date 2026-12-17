# C5-U05. Vision Transformer(ViT)

> **한눈에 보기**
>
> Vision Transformer가 이미지를 패치로 나누고 Attention을 사용해 멀리 떨어진 영역의 관계를 학습하는 방식을 살펴봅니다.
>

## 🎯 학습 목표

- 이미지 패치와 패치 임베딩을 설명할 수 있습니다.
- Self-Attention이 이미지 영역의 관계를 계산하는 방식을 이해할 수 있습니다.
- CNN과 ViT의 특징을 비교할 수 있습니다.
---

## 📘 핵심 이론

### 1. 이미지 패치

ViT는 이미지를 일정한 크기의 작은 패치로 나눕니다. 각 패치를 펼쳐 벡터로 만들고 임베딩으로 변환합니다.

### 2. 위치 정보

Transformer는 입력 순서를 자동으로 알지 못하므로 각 패치가 이미지의 어디에 있었는지 나타내는 위치 임베딩을 추가합니다.

### 3. Self-Attention

각 패치는 다른 모든 패치와의 관련성을 계산합니다. 이를 통해 이미지의 멀리 떨어진 부분 사이의 관계도 한 번에 학습할 수 있습니다.

### 4. 처리 흐름

```plain text
이미지 → 패치 분할 → 패치 임베딩 + 위치 정보 → Self-Attention → 예측
```

### 5. CNN과 ViT 비교

- **CNN:** 지역 필터를 반복 적용해 계층적 특징을 학습
- **ViT:** 전체 패치 간 관계를 Attention으로 직접 학습
ViT는 대규모 데이터와 사전 학습에서 강력한 성능을 보일 수 있으며, CNN은 비교적 적은 데이터와 지역 패턴 학습에 효율적일 수 있습니다.

### 6. 현대 멀티모달 모델

ViT 계열의 시각 인코더는 언어 모델과 결합되어 이미지 설명, 시각 질의응답과 이미지·텍스트 검색에 활용됩니다.

### 7. 원문 핵심 도식

ViT는 이미지를 작은 패치로 나누고 각 패치를 벡터로 바꿉니다. Attention은 패치 간 관계를 학습해 색, 형태, 질감과 위치 관계를 문맥적으로 표현합니다.

![이미지 패치를 벡터로 바꾸어 처리하는 Vision Transformer](https://learn.microsoft.com/en-us/training/wwl-data-ai/introduction-computer-vision/media/vision-transformer.png)
언어 Transformer와 Vision Transformer를 함께 학습하면 언어 임베딩과 시각 임베딩을 하나의 공유 공간에 연결할 수 있습니다. **Cross-modal Attention**은 텍스트 표현과 이미지 특징을 대응시켜 이미지 설명, 시각 질의응답과 멀티모달 추론을 가능하게 합니다.

![언어 임베딩과 시각 임베딩을 결합하는 멀티모달 모델](https://learn.microsoft.com/en-us/training/wwl-data-ai/introduction-computer-vision/media/multi-modal-model.png)
---

## ✅ 핵심 정리

1. ViT는 이미지를 패치의 시퀀스로 처리합니다.
2. 위치 임베딩은 패치의 원래 공간 위치를 제공합니다.
3. Self-Attention은 이미지 전체 영역의 관계를 계산합니다.
4. ViT는 멀티모달 모델의 시각 이해 구성 요소로 활용됩니다.
---

## 🧠 핵심 용어

- **Vision Transformer:** Transformer를 이미지 분석에 적용한 모델
- **Image patch:** 이미지를 나눈 작은 영역
- **Patch embedding:** 패치를 벡터로 표현한 값
- **Positional embedding:** 패치 위치를 나타내는 벡터
- **Self-Attention:** 입력 요소 사이의 관련성을 계산하는 기법
