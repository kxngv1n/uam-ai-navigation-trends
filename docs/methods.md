# 연구 방법 상세

[README](../README.md) 2절의 검색식 전문, 판정 기준, 지표 정의를 정리한 문서다.

## 1. 자료

| 항목 | 내용 |
|---|---|
| 자료원 | SciVal(Elsevier, Scopus 기반), Scopus |
| 분석 기간 | 2021–2025년. 진행 중인 2026년은 통계에서 제외하고 최근 신호로만 구분해 표시 |
| 조회일 | 2026-11-18(SciVal 데이터 갱신일 2026-11-08). 논문별 계산과 일부 그림에는 2026-11-07에 내려받은 자료를 사용 |
| 검색 필드 | 제목, 초록, 키워드(TITLE-ABS-KEY) |

## 2. 검색식

아래 표기에서 `[AI]`, `[UAM-4]`, `[UAM-9]`, `[NAV]`, `[JAM]`은 다음 용어 묶음을 가리킨다.

```text
[AI]     "artificial intelligence" OR "machine learning" OR "deep learning" OR "neural network*"
         OR "reinforcement learning" OR "large language model*"

[UAM-4]  "urban air mobility" OR "advanced air mobility" OR eVTOL OR vertiport

[UAM-9]  [UAM-4] OR "air taxi" OR "passenger drone" OR "low-altitude economy" OR "U-space" OR UTM

[NAV]    navigation OR GNSS OR GPS OR localization OR localisation OR positioning OR "position estimation"

[JAM]    jamm* OR spoof* OR interference OR "GNSS-denied" OR "GPS-denied" OR "GNSS outage" OR "signal loss"
```

| 연구 집합 | 검색식 | 논문 수 |
|---|---|---:|
| UAM 항법 전체 | `([UAM-4]) AND ([NAV])` | 1,068 |
| UAM × AI | `([AI]) AND ([UAM-4])` | 473 |
| 항법 AI | `([AI]) AND ([UAM-4]) AND ([NAV])` | 168 |
| UAM 교란 | `([UAM-9]) AND ([NAV]) AND ([JAM])` | 124 |
| UAM 교란 × AI | `([AI]) AND ([UAM-9]) AND ([NAV]) AND ([JAM])` | 17 |
| GNSS 교란 전체 | `(GNSS OR GPS) AND (spoof* OR jamm* OR interference)` | 4,480 |
| GNSS 교란 × AI | `([AI]) AND (GNSS OR GPS) AND (spoof* OR jamm* OR interference)` | 781 |

집합 간 포함 관계는 다음과 같다.

- 항법 AI(168편)는 UAM × AI(473편)와 UAM 항법 전체(1,068편)의 교집합이다.
- UAM 교란 × AI(17편)는 UAM 교란(124편)의 부분집합이다. UAM 용어의 범위가 달라 항법 AI(168편)의 부분집합은 아니다.
- GNSS 교란 × AI(781편)는 GNSS 교란 전체(4,480편)의 부분집합이다.

## 3. 판정 기준

### 3.1 항법 AI 168편의 관련성

| 판정 | 기준 |
|---|---|
| 관련 | UAM, 항공기, UAV의 항법, 위치추정, 경로계획, 관제(충돌회피, 분리, 교통관리 포함), 착륙에 AI를 적용한 연구 |
| 부분 관련 | AI를 사용하지만 항법 판단이 아닌 운영, 통신, 제어, 보안, 환경을 다룬 연구 |
| 비해당 | AI 또는 항법이 연구의 중심이 아닌 경우 |
| 별도 집계 | 학회 논문집의 표지 항목 |

168편의 제목을 모두 판정하고, 제목만으로 판단하기 어려운 68편은 Scopus 초록에서 AI 용어와 항법 용어를 추출해 다시 판정했다. 논문별 결과는 [`nav-ai-168-relevance-labels.csv`](../data/nav-ai-168-relevance-labels.csv)에 있다.

### 3.2 교란 대응 연구의 단계

| 단계 | 기준 |
|---|---|
| ① 교란 탐지 | 재밍 또는 스푸핑의 발생을 탐지 |
| ② 대체 항법 | GNSS를 사용할 수 없는 조건에서 위치를 추정 |
| ③ 비상 착륙 | GNSS 상실 시 착륙 수행 |
| ④ 위험평가·재계획 | 운항 위험을 평가하거나 경로를 다시 계획 |

- 관련 연구는 GNSS의 교란, 차단, 단절 조건에서 항법 문제를 다룬 논문으로 한정했다. 통신 링크 간섭과 통신망 연구는 제외했다.
- 신경망, 강화학습 등 학습 기반 모델을 초록에 명시한 경우에만 AI를 적용한 것으로 판정했다. "data-driven"이라는 표현만 있는 경우는 포함하지 않았다.

### 3.3 판정의 한계

판정은 위 기준에 따라 AI 도구(Claude Code)가 수행했다. 독립된 복수 판정자 간 일치도는 측정하지 않았으며, "부분 관련"의 경계에서 ±10편 정도의 차이가 생길 수 있다. 탐지 연구 AttDet은 SciVal에 초록이 제공되지 않아 구체적인 AI 기법을 확인하지 못했다.

## 4. 지표

| 지표 | 정의와 사용 방식 |
|---|---|
| FWCI | 분야, 출판 연도, 문헌 유형을 보정한 피인용 영향력. 1.0이 세계 평균이다. 소수의 고인용 논문이 평균을 끌어올리므로 중앙값을 주 지표로 사용했다. |
| FWVI | 같은 방식으로 보정한 조회 영향력 |
| 상위 10% 비중 | 피인용 또는 게재 학술지가 상위 10%에 속하는 논문의 비율 |
| Prominence | 토픽의 주목도를 나타내는 백분위. 연구 집합이 아닌 토픽 단위의 값이다. |
| 국가 집계 | 공저자의 소속 국가를 모두 집계하는 방식(whole counting) |
