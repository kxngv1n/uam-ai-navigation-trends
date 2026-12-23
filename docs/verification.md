# 검증 보고서

[README](../README.md)의 주요 결과가 검색식, 표본, 조회 시점에 따라 달라지는지 확인한 기록이다. 검색식과 판정 기준은 [연구 방법 상세](methods.md)를 따른다. V2와 V6은 2026-11-07에 내려받은 논문별 자료로 계산했으므로, 2026-11-18 화면값과 소수점 차이가 있다.

| 번호 | 확인한 내용 | 결과 | 본문 반영 |
|:-:|---|---|---|
| V1 | 항법 AI 168편의 검색 정확도 | 관련 56.5%, 부분 관련 포함 77.6% | 정확도를 본문에 공개 |
| V2 | 관련 논문만 사용할 때 결론의 유지 여부 | 성장, 순위, 인용 격차의 방향 유지 | "7.7배"에 관련 논문 기준 5.7배를 병기 |
| V3 | AI 검색 조건의 재현율 | 70%(7/10) | 누락된 3편을 분석에 추가 |
| V4 | "위험평가·재계획 0편"의 민감도 | AI를 적용하지 않은 연구는 4편 존재 | "AI 적용이 없다"로 표현 수정 |
| V5 | 별도 검색식을 사용한 Scopus 교차 검색 | 해당 연구 0편 | 결론 유지 |
| V6 | 한국 18편 소표본의 강건성 | 모든 기준에서 한국이 낮음 | 중앙값을 주 지표로 사용 |
| V7 | AI 활용 연구의 인용 격차를 큰 표본에서 확인 | 2.9배에서 1.4배로 축소, 방향 유지 | 두 값을 함께 제시 |
| V8 | 조회 시점에 따른 변동 | 일부 값 변경 | 2026-11-18 값으로 통일 |

## V1. 검색 정확도

표본 30편으로 판정한 정확도는 79–86%(논문집 표지 항목 2건을 제외한 28편 기준)였으나, 168편 전체를 판정한 결과는 이보다 낮았다.

| 구분 | 논문 수 | 비율(표지 항목을 제외한 161편 기준) |
|---|---:|---:|
| 관련 | 91 | 56.5% |
| 부분 관련 | 34 | 21.1% |
| 비해당 | 36 | 22.4% |
| 학회 논문집 표지 항목 | 7 | 제외 |

연도별 관련 비율은 2021년 6/9, 2022년 6/13, 2023년 13/22, 2024년 32/53, 2025년 34/64다. UAM 교란 집합(124편)은 통신 간섭 연구를 다수 포함해 관련 비율이 약 20%이므로 추세와 키워드 비교에만 사용하고, 대응 단계에 관한 결론은 개별 판정한 논문으로만 도출했다.

## V2. 관련 논문 한정 분석

| 항목 | 검색 집합 168편 | 표지 제외 161편 | 부분 관련 포함 125편 | 관련 91편 |
|---|---:|---:|---:|---:|
| 2021–2025년 증가 배수 | 7.7 | 7.1 | 5.8 | 5.7 |
| 한국의 논문 수 순위 | 3위 | 3위 | 3위 | 3위 |
| FWCI 중앙값(한국 / 세계) | 0.71 / 1.29 | 0.71 / 1.37 | 0.80 / 1.38 | 1.06 / 1.38 |

증가 추세, 한국의 순위, 한국의 인용 영향력이 세계보다 낮다는 결론은 네 기준에서 모두 유지되었다. "비교한 여섯 집합 중 한국만 기대값(1.0)에 미치지 못한다"는 초안의 문장은 관련 논문 기준에서 성립하지 않아 삭제했다.

## V3. AI 검색 조건의 재현율

UAM 교란 124편 중 AI 검색 조건에 포함되지 않은 107편의 제목과 초록에서 CNN, LSTM, GRU, Transformer 등의 기법명을 찾고, 해당 논문의 초록을 읽어 판정했다. 교란 대응에 학습 기반 모델을 적용했으나 검색에서 누락된 논문은 3편이었다.

| 논문 | 단계 | 적용 기법 |
|---|---|---|
| GNSS 차단 환경의 GNSS/INS/VO 융합(2023) | ② 대체 항법 | GRU |
| GNSS 단절 구간의 위치 증분 예측(2025) | ② 대체 항법 | Transformer-LSTM |
| 드론의 GNSS 스푸핑 탐지와 자율 측위(2025) | ① 교란 탐지 | ResNet 기반 신경망 |

검색으로 찾은 7편과 합해 교란 대응 AI 연구를 10편으로 확정했다. AI 검색 조건의 재현율은 7/10(70%)이다. 124편 밖의 논문에 대한 재현율은 측정하지 않았다.

## V4. "위험평가·재계획 0편"의 민감도

124편 전체에서 AI 조건을 제외하고 위험평가, 재계획, 비상, 경로계획, 의사결정 관련 용어로 다시 선별한 결과 24편이 해당했다. 교란 조건을 다룬 논문의 초록을 읽어 판정했을 때, 교란 상황의 위험평가 또는 재계획을 다룬 연구는 4편이었고 모두 학습 기반 모델을 사용하지 않았다(NASA의 UTM 위험평가 도구 등). 이에 따라 결론을 "해당 연구가 없다"에서 "해당 단계에 AI를 적용한 연구가 확인되지 않는다"로 수정했다.

## V5. Scopus 교차 검색

SciVal 집합과 다른 검색식 두 개를 사용했다. 기간은 2021–2025년이다.

```text
S1  TITLE-ABS-KEY(("urban air mobility" OR "advanced air mobility" OR evtol OR "air taxi" OR vertiport
      OR "low-altitude" OR "urban airspace" OR "unmanned traffic management")
    AND (jamming OR jammer OR spoofing OR "GNSS denied" OR "GPS denied" OR "GNSS-denied" OR "GPS-denied"
      OR "GNSS interference" OR "GNSS outage" OR "GPS outage" OR "GNSS degradation")
    AND ("reinforcement learning" OR "machine learning" OR "deep learning" OR "neural network*"
      OR "artificial intelligence" OR "learning-based" OR "large language model*")
    AND (replan* OR "path planning" OR "trajectory planning" OR "route planning" OR reroute OR rerouting
      OR "risk assessment" OR contingency OR "decision making" OR "decision-making"))
    AND PUBYEAR > 2020 AND PUBYEAR < 2026

S2  TITLE-ABS-KEY(("urban air mobility" OR "advanced air mobility" OR evtol OR "air taxi" OR vertiport)
    AND (GNSS OR GPS OR "satellite navigation" OR "navigation integrity" OR "navigation uncertainty"
      OR "positioning error")
    AND ("reinforcement learning" OR "machine learning" OR "deep learning" OR "neural network*"
      OR "artificial intelligence" OR "learning-based")
    AND (replan* OR "path planning" OR "trajectory planning" OR "route planning" OR reroute OR rerouting
      OR "risk assessment" OR contingency OR diversion OR "emergency landing" OR "decision making"))
    AND PUBYEAR > 2020 AND PUBYEAR < 2026
```

| 검색식 | 결과 | 위험평가·재계획 해당 | 내용 |
|:-:|---:|---:|---|
| S1 | 4편 | 0편 | 스푸핑 탐지 후 항법 전환(강화학습), 이상 탐지, 통신 링크 재밍, 재밍 수행 연구 |
| S2 | 3편 | 0편 | S1과 중복 2편, 머신러닝 기반 GNSS 무결성 감시 1편 |

2026-11-12에 처음 검색하고 11-18에 다시 실행해 같은 목록을 얻었다. 가장 가까운 연구는 도심 환경별 GNSS 보호 수준을 추정한 연구(*Drones*, 2024)이나, 다중경로와 신호 차폐를 대상으로 하며 운항 판단은 다루지 않는다. 드론(UAV)으로 범위를 넓히면 교란 상황에서 AI로 경로를 조정한 연구가 2편 있다.

## V6. 한국 18편의 강건성

| 확인 방법 | 한국 | 세계 |
|---|---:|---:|
| FWCI 중앙값의 부트스트랩 95% 구간(1만 회) | 0.40–1.39 | 0.99–1.53 |
| FWCI 1 이상인 논문의 비율 | 39%(7/18) | 58%(97/168) |
| 2021–2024년만 사용한 중앙값 | 0.63 | 1.51 |
| AIAA 학회 논문을 제외한 중앙값 | 0.63 | 1.08 |

중앙값 차이에 대한 순열검정의 단측 유의확률은 약 0.04였다. 한국의 평균 FWCI는 고인용 논문 한 편(16.61)의 영향이 크며, 이를 제외하면 평균 0.90, 중앙값 0.69다. 신뢰구간이 일부 겹치므로 본문에서는 통계적 유의성을 강조하지 않고 여러 기준에서 일관되게 낮다고 서술했다.

## V7. 큰 표본에서의 재확인

| 지표 | GNSS 교란 × AI(781편) | GNSS 교란 전체(4,480편) | 배수 |
|---|---:|---:|---:|
| FWCI 중앙값 | 0.78 | 0.56 | 1.4 |
| FWCI 평균 | 1.57 | 1.09 | 1.4 |
| 상위 10% 피인용 비중 | 20.0% | 12.5% | 1.6 |
| FWVI | 1.07 | 0.83 | 1.3 |

UAM 교란 집합의 2.9배(17편 대 124편)는 소표본의 값이다. 큰 표본에서는 1.4배로 줄었으나 2021–2025년 다섯 해 모두 AI를 사용한 집합의 중앙값이 높았다. 관찰된 차이이며 인과관계를 의미하지 않는다.

## V8. 조회일 고정과 재조회

SciVal은 값을 주기적으로 다시 계산한다. 2026-11-18을 기준일로 정하고 본문에 사용한 값을 다시 조회했다.

| 항목 | 이전 값 | 2026-11-18 |
|---|---:|---:|
| GNSS 교란 × AI 논문 수 | 780 | 781 |
| 같은 집합의 중국 FWCI | 1.13 | 1.14 |
| 2025년 FWCI 중앙값(한국 / 세계) | 1.01 / 1.08 | 0.98 / 0.99 |
| 인하대 LEO PNT 논문의 FWCI | 5.69 | 5.55 |

포스터에 사용한 수치는 [수치 점검표](../data/number-ledger.csv)의 123개 항목에 출처 화면, 확인 상태, 재조회 결과와 함께 기록했다. 원고를 수정할 때마다 [`check_numbers.py`](../tools/check_numbers.py)로 원고와 점검표를 대조했다.
