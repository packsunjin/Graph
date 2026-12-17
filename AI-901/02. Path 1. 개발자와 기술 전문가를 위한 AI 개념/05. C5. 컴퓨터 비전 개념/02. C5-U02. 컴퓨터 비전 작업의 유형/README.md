# C5-U02. 컴퓨터 비전 작업의 유형

> **한눈에 보기**
>
> 이미지 분류, 객체 탐지, 분할, 얼굴 분석과 이미지 설명 등 주요 컴퓨터 비전 작업을 구분합니다.
>

## 🎯 학습 목표

- 이미지 분류와 객체 탐지를 구분할 수 있습니다.
- 의미론적 분할과 인스턴스 분할의 차이를 설명할 수 있습니다.
- 요구사항에 적합한 비전 작업을 선택할 수 있습니다.
---

## 📘 핵심 이론

### 1. 이미지 분류

이미지 전체에 하나 이상의 범주를 부여합니다. 예를 들어 사진이 고양이인지 개인지 판단합니다.

### 2. 객체 탐지

이미지에 있는 객체의 범주와 위치를 경계 상자로 반환합니다. 여러 객체를 동시에 찾을 수 있습니다.

### 3. 이미지 분할

- **의미론적 분할:** 같은 범주의 모든 픽셀을 동일하게 표시
- **인스턴스 분할:** 같은 범주라도 개별 객체를 서로 구분
### 4. 이미지 분석

장면 설명, 태그, 색상, 안전 콘텐츠, 이미지 속 텍스트와 같은 복합 정보를 제공합니다.

### 5. 얼굴 관련 작업

얼굴 위치, 특징과 품질을 분석할 수 있습니다. 신원 확인과 같은 고위험 용도에는 동의, 법적 요건과 오용 방지가 필요합니다.

### 6. 영상 분석

프레임별 객체를 추적하고 시간에 따른 행동, 이벤트와 장면 변화를 분석합니다.

### 7. 원문 핵심 비교 그림

컴퓨터 비전 작업은 출력 형태가 다릅니다. 분류는 이미지 전체의 레이블, 객체 탐지는 객체별 레이블과 경계 상자, 의미론적 분할은 픽셀별 범주, 상황별 이미지 분석은 객체와 행동 사이의 의미 관계를 반환합니다.

![이미지 전체를 하나의 범주로 분류하는 예시](https://learn.microsoft.com/en-us/training/wwl-data-ai/introduction-computer-vision/media/image-classification.png)
![여러 객체의 범주와 경계 상자를 찾는 객체 탐지](https://learn.microsoft.com/en-us/training/wwl-data-ai/introduction-computer-vision/media/object-detection.png)
![객체 범주에 따라 픽셀 영역을 구분한 의미론적 분할](https://learn.microsoft.com/en-us/training/wwl-data-ai/introduction-computer-vision/media/semantic-segmentation.png)
![사람·사물·행동의 관계를 설명하는 상황별 이미지 분석](https://learn.microsoft.com/en-us/training/wwl-data-ai/introduction-computer-vision/media/image-analysis.png)
---

## ✅ 핵심 정리

1. 분류는 이미지 전체의 범주를 결정합니다.
2. 객체 탐지는 범주와 위치를 함께 반환합니다.
3. 분할은 픽셀 단위로 영역을 구분합니다.
4. 작업 목적에 맞는 출력 형식을 먼저 정의해야 합니다.
---

## 🧠 핵심 용어

- **Image classification:** 이미지 전체의 범주 예측
- **Object detection:** 객체의 범주와 경계 상자 예측
- **Semantic segmentation:** 범주별 픽셀 영역 분류
- **Instance segmentation:** 개별 객체별 픽셀 영역 분리
- **Bounding box:** 객체 위치를 나타내는 사각형
