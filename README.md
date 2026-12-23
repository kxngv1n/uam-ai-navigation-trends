<div align="center">

# 도심항공교통(UAM) 안전운항을 위한 AI 항법 기술 연구 동향 분석

**GPS 교란 대응 관점의 국가별 연구 비교와 인하대학교 연구 방향**

김강빈 · 문상혁<br>
인하대학교 산업경영공학과

2026-2 연구동향분석 포스터 경진대회 with SciVal(인하대학교 정석학술정보관) **우수상**

[포스터 PDF](poster/poster.pdf) · [연구 방법 상세](docs/methods.md) · [검증 보고서](docs/verification.md) · [공개 자료](data/README.md)

[![CI](https://github.com/kxngv1n/uam-ai-navigation-trends/actions/workflows/ci.yml/badge.svg)](https://github.com/kxngv1n/uam-ai-navigation-trends/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Data](https://img.shields.io/badge/data-SciVal%20%C2%B7%20Scopus-E9711C)

</div>

<p align="center"><img src="figures/cover.jpg" alt="Joby Aviation S4 eVTOL 시험기" width="100%"></p>
<p align="center"><sub>Joby Aviation S4 eVTOL 시험기. U.S. Air Force photo by Harlan Huntington, Public Domain</sub></p>

## 초록

도심항공교통(UAM)은 고층 건물 사이의 저고도를 비행하므로 위성항법 신호의 외부 교란과 도심 차폐에 함께 노출된다. 위치 정보를 신뢰하기 어려운 상황에서 위험을 평가하고 경로를 다시 계획하는 기술이 필요한 이유다. 이 연구는 SciVal과 Scopus를 이용해 2021–2025년 UAM AI 항법 연구의 세계 동향, 한국의 위치, 교란 대응 단계별 AI 적용 현황, 인하대학교의 연구 기반을 분석했다.

AI 항법 논문은 9편에서 69편으로 7.7배 증가했다(관련 논문만 집계하면 5.7배). 한국은 논문 수 기준 세계 3위(18편)이지만 FWCI 중앙값은 0.70으로 세계(1.24)보다 낮았다. UAM과 GNSS 교란을 함께 다룬 124편을 검토한 결과, 교란 대응에 AI를 적용한 연구 10편은 교란 탐지(5편), 대체 항법(4편), 비상 착륙(1편)에 분포했고 위험평가와 경로 재계획에 AI를 적용한 연구는 확인되지 않았다. Scopus에서 별도의 검색식으로 확인한 결과도 같았다. 인하대학교는 탐지부터 재계획까지 네 단계의 연구를 모두 보유하고 있으나 단계를 연결한 연구가 없어, 위치 신뢰도를 비상 경로 판단에 반영하는 후속 연구를 제안했다.

<details>
<summary><b>Abstract (English)</b></summary>

Urban air mobility (UAM) aircraft fly at low altitude between buildings, where satellite navigation is exposed to both deliberate interference and urban signal blockage. This study uses SciVal and Scopus to examine research on AI-based navigation for UAM published in 2021–2025: global trends, the position of Korea, the use of AI at each stage of the response to GNSS interference, and the research base at Inha University.

Publications grew 7.7-fold, from 9 to 69 (5.7-fold when only papers judged relevant are counted). Korea ranks third by output with 18 papers, but its median field-weighted citation impact is 0.70, against 1.24 worldwide. Among 124 papers on UAM and GNSS interference, ten apply AI to the response: five to detection, four to alternative navigation and one to emergency landing. None was found that applies AI to risk assessment or route replanning, and two separate Scopus queries gave the same result. Inha University has research at all four stages but none that connects them. We therefore propose a study that feeds position reliability into emergency route decisions.

</details>

### 주요 결과

| 구분 | 결과 | 비교 |
|---|---|---|
| 세계 동향 | AI 항법 논문 9편 → 69편, 7.7배 | UAM 항법 연구 전체 5.3배 |
| 한국의 논문 수 | 18편, 세계 3위 | 미국 86편, 중국 20편 |
| 한국의 인용 영향력 | FWCI 중앙값 0.70 | 세계 1.24 |
| 교란 대응 AI | 탐지 5편, 대체 항법 4편, 비상 착륙 1편 | 위험평가·재계획 **0편** |
| 인하대학교 | 네 단계의 연구를 모두 보유 | 단계를 연결한 연구 없음 |

## 1. 연구 배경

<p align="left"><img src="figures/poster/fig01-gps-jamming-reports.png" alt="국내 항공기 GPS 교란 접수 건수" width="45%"></p>
<p align="left"><sub>[그림 1] 국내 항공기 GPS 교란 접수 건수 [1]. 2024년은 1–8월 집계이며, 2020년 값은 원출처를 확인하지 못했다.</sub></p>

국내 항공기의 GPS 교란 접수는 2023년 39건에서 2024년 1–8월 578건으로 늘었다 [1]. ICAO는 2025년 제42차 총회에서 북한과 러시아발 GNSS 전파 간섭을 규탄하는 결의를 채택했다 [2]. 외부의 재밍·스푸핑과 도심 건물에 의한 신호 차폐·반사는 원인이 다르지만 모두 위치 정보의 신뢰도를 떨어뜨리며, 저고도 도심을 비행하는 UAM은 두 문제를 함께 겪을 가능성이 크다. K-UAM의 상용화 목표가 2028년이므로, 신호 이상의 탐지부터 운항 판단까지 이어지는 항법 기술은 상용화 이전에 검증되어야 한다.

| 구분 | 연구 질문 |
|:-:|---|
| Q1 | 세계의 UAM AI 항법 연구는 어떻게 성장하고 있는가 |
| Q2 | 한국의 연구 기반과 한계는 무엇인가 |
| Q3 | GNSS 교란 대응 AI는 위험평가와 비상 재계획 단계까지 적용되고 있는가 |
| Q4 | 인하대학교의 연구는 어느 단계에서 출발할 수 있는가 |

## 2. 자료와 방법

### 2.1 연구 집합

SciVal의 Research Area 기능으로 제목, 초록, 키워드를 검색해 연구 집합을 구성했다. 분석 기간은 2021–2025년이며, 본문의 값은 2026-11-18에 다시 조회해 확정했다(SciVal 데이터 갱신일 2026-11-08). 논문별 계산과 일부 그림에는 2026-11-07에 내려받은 자료를 사용했다.

| 연구 집합 | 검색 조건 | 논문 수 |
|---|---|---:|
| UAM × AI | AI 용어 6개, UAM 용어 4개 | 473 |
| 항법 AI | UAM × AI 집합에 항법 용어 7개를 추가 | 168 |
| UAM 교란 | UAM 용어 9개, 항법 용어 7개, 교란 용어 7개(AI 조건 없음) | 124 |
| UAM 교란 × AI | UAM 교란 집합에 AI 용어 6개를 추가 | 17 |
| GNSS 교란 | UAM 조건을 제외한 비교 집합(AI 조건 없음) | 4,480 |
| GNSS 교란 × AI | GNSS 교란 집합에 AI 용어 6개를 추가 | 781 |

검색식 전문과 집합 간 포함 관계는 [연구 방법 상세](docs/methods.md)에 있다.

### 2.2 관련성 판정

항법 AI 168편은 제목을 모두 판정하고, 제목만으로 판단하기 어려운 68편은 Scopus 초록의 핵심 용어를 확인해 다시 판정했다. 학회 논문집의 표지 항목 7건을 제외한 161편 중 관련 논문은 91편(56.5%)이고, 부분 관련 논문을 포함하면 125편(77.6%)이다.

UAM 교란 124편은 제목을 모두 분류하고 전체 초록을 AI 기법명과 위험평가·재계획 용어로 선별한 뒤, 해당하는 논문의 초록을 읽어 대응 단계를 정했다. 판정은 정해진 기준에 따라 AI 도구가 수행했으며, 168편의 논문별 결과는 [판정표](data/nav-ai-168-relevance-labels.csv)로 공개했다.

### 2.3 지표와 강건성

주 지표는 분야, 출판 연도, 문헌 유형을 보정한 피인용 영향력인 FWCI(세계 평균 1.0)다. 고인용 논문 한 편이 평균을 크게 끌어올리는 경우가 있어 중앙값을 사용했다. 표본과 검색식에 따라 결론이 달라지는지 여덟 가지 방법으로 확인했으며, 주요 결과는 다음과 같다.

| 확인한 내용 | 결과 | 결론 |
|---|---|---|
| 관련 논문 91편만 사용 | 성장 5.7배, 한국 3위, FWCI 중앙값 한국 1.06, 세계 1.38 | 유지 |
| AI 검색 조건의 재현율 | 70%(7/10). 누락된 3편을 찾아 분석에 추가 | 보완 |
| Scopus의 별도 검색식 2개 | 위험평가·재계획에 해당하는 AI 연구 0편 | 유지 |
| 큰 표본(781편, 4,480편) | AI 활용 연구의 인용 격차가 2.9배에서 1.4배로 축소 | 방향 유지 |

전체 내용은 [검증 보고서](docs/verification.md)에 있다.

## 3. 결과

### 3.1 세계 동향(Q1): 7.7배 성장과 검증 단계로의 이동

<p align="center">
<img src="figures/poster/fig02-papers-by-year.jpg" alt="AI 항법, 교란 연구, 교란 × AI의 연도별 논문 수" width="49%">
<img src="figures/poster/fig03-ai-share.jpg" alt="UAM 항법 연구 중 AI 비중" width="49%">
</p>
<p align="center"><sub>[그림 2] AI 항법, 교란 연구, 교란 × AI의 연도별 논문 수(SciVal Benchmarking) · [그림 3] UAM 항법 연구 중 AI 비중(SciVal 논문 수로 계산)</sub></p>

2021–2025년 UAM 항법 연구 1,068편 가운데 AI를 사용한 논문은 168편이다. AI 항법 논문은 9편에서 69편으로 7.7배 늘어 UAM 항법 연구 전체(5.3배)보다 빠르게 증가했으며, 122편(72.6%)이 최근 2년에 발표되었다.

키워드는 항공교통관제(1편 → 21편), 교통관리(1편 → 15편), 공역(1편 → 13편)에서 크게 늘었다. 연구 대상이 개별 기체의 항법에서 여러 기체가 공역을 함께 사용하는 판단 문제로 넓어진 것으로 해석된다. 학술지 게재 비중은 11%(1/9)에서 45%(31/69)로 높아졌고, 분위가 확인된 2025년 논문 43편의 49%가 Q1 학술지에 실렸다. 반면 AI 비중의 증가 폭은 2023년 4.4%p에서 2025년 0.2%p로 줄었다. 새로운 적용을 제안하는 단계에서 결과를 검증하는 단계로 옮겨 가는 신호로 볼 수 있다.

<p align="center">
<img src="figures/poster/fig04-topics-fwci-prominence.jpg" alt="항법 AI 168편의 72개 토픽별 FWCI와 Prominence" width="49%">
<img src="figures/poster/fig05-journal-quartiles.jpg" alt="연도별 학술지 사분위 비중" width="49%">
</p>
<p align="center"><sub>[그림 4] 항법 AI 168편의 72개 토픽별 FWCI와 Prominence(SciVal Topics) · [그림 5] 연도별 학술지 사분위 비중(SciVal Journal quartiles)</sub></p>

항법 AI와 교란 연구는 사용하는 용어가 다르다. 항법 AI 168편의 상위 키워드는 강화학습, 딥러닝 등 기법에 관한 용어이고, UAM 교란 124편의 상위 키워드는 GPS, 스푸핑, 전파방해 등 신호에 관한 용어다. 상위 50개 중 공통 키워드 24개는 UAM, 버티포트 등 운항 맥락을 나타냈다. 항법 AI의 상위 키워드에는 GNSS와 스푸핑이, 교란 연구의 상위 키워드에는 AI 기법이 포함되지 않았다.

<p align="center"><img src="figures/poster/fig06-keyphrases.jpg" alt="항법 AI 168편과 교란 124편의 상위 50개 키워드 비교" width="72%"></p>
<p align="center"><sub>[그림 6] 항법 AI 168편과 UAM 교란 124편의 상위 50개 키워드 비교(SciVal Keyphrases)</sub></p>

### 3.2 한국의 위치(Q2): 논문 수 3위, 낮은 인용 영향력

<p align="center">
<img src="figures/poster/fig07-country-map.png" alt="항법 AI 168편의 국가별 분포" width="49%">
<img src="figures/poster/fig08-country-output-fwci.jpg" alt="국가별 논문 수와 FWCI 중앙값" width="49%">
</p>
<p align="center"><sub>[그림 7] 항법 AI 168편의 국가별 분포(SciVal Countries) · [그림 8] 국가별 논문 수와 FWCI 중앙값(SciVal Benchmarking)</sub></p>

항법 AI 168편에서 한국은 18편으로 미국(86편), 중국(20편)에 이어 3위다. 관련 논문만 집계해도 순위는 같다. 연구는 여러 기관에 분산되어 있다. UAM × AI 473편을 기준으로 국내 1위인 건국대(11편)는 세계 1위 Cranfield 대학(21편)의 절반 수준이며, 인하대는 1편으로 국내 공동 18위였다.

<p align="center">
<img src="figures/poster/table01-institutions-world.png" alt="세계 기관 순위" width="49%">
<img src="figures/poster/table01-institutions-korea.png" alt="국내 기관 순위" width="49%">
</p>
<p align="center"><sub>[표 1] UAM × AI 473편의 기관별 논문 수와 FWCI. 왼쪽은 세계, 오른쪽은 국내(SciVal Institutions)</sub></p>

한국 논문의 FWCI 중앙값은 0.70으로 세계(1.24)보다 낮고, 관련 논문만 비교해도 1.06 대 1.38로 차이가 유지된다. 상위 10% 학술지 게재 비중은 33.3%로 세계(34.1%)와 비슷하지만, 상위 10% 피인용 논문의 비중은 11.1%로 세계(24.4%)의 절반에 미치지 못한다. 비슷한 수준의 학술지에 게재되어도 인용으로 이어지는 비율이 낮은 것이다.

<p align="center">
<img src="figures/poster/fig09-fwci-by-year.jpg" alt="세계와 한국의 연도별 FWCI 중앙값" width="49%">
<img src="figures/poster/fig10-six-metrics.jpg" alt="항법 AI 168편의 국가별 6개 지표" width="49%">
</p>
<p align="center"><sub>[그림 9] 세계와 한국의 연도별 FWCI 중앙값(SciVal Benchmarking) · [그림 10] 항법 AI 168편의 국가별 6개 지표(SciVal Benchmarking)</sub></p>

<p align="center">
<img src="figures/poster/fig12-collaboration.png" alt="협력 유형별 평균 FWCI" width="49%">
<img src="figures/poster/fig11-gnss-ai-countries.png" alt="GNSS 교란 AI 781편의 국가 순위" width="49%">
</p>
<p align="center"><sub>[그림 12] 협력 유형별 평균 FWCI, 세계 168편과 한국 18편(SciVal Collaboration) · [그림 11] GNSS 교란 × AI 781편의 국가 순위(SciVal Countries)</sub></p>

한국의 국제 공동연구 비율은 38.9%로 세계(19.3%)의 두 배이지만, 산학 공동출판 비율은 5.6%로 세계(13.1%)보다 낮다. 국제 협력 논문의 평균 FWCI는 한국 3.18, 세계 2.62로 한국이 높으나, 고인용 논문 한 편(16.91)을 제외하면 0.89와 2.14로 역전된다. 국내 협력과 기관 내 협력에서도 한국은 세계의 절반 이하이므로, 협력 형태만으로는 인용 격차를 설명하기 어렵다.

범위를 GNSS 교란 × AI 781편으로 넓히면 한국은 29편으로 세계 5위이고, 평균 FWCI(1.34)는 중국(1.14)보다 높다. 다만 이 가운데 UAM에 적용한 연구는 확인되지 않았다.

### 3.3 교란 대응 AI의 적용 단계(Q3): 위험평가와 재계획의 공백

UAM 교란 124편에 AI 검색어를 적용해 17편을 찾고, 초록을 검토해 교란 대응 연구 7편을 선별했다. 나머지 107편에서도 기법명을 확인해 GRU, Transformer-LSTM, ResNet을 사용한 3편을 추가했다. 이에 따라 교란 대응 AI 연구를 10편으로 확정했으며, 이 가운데 한국 논문은 없었다.

<p align="center"><img src="figures/poster/fig13-jamming-ai-17.jpg" alt="UAM 교란 × AI 17편 중 관련 7편" width="55%"></p>
<p align="center"><sub>[그림 13] UAM 교란 × AI 17편 중 관련 7편(SciVal Publications)</sub></p>

| 기법 | ① 교란 탐지 | ② 대체 항법 | ③ 비상 착륙 | ④ 위험평가·재계획 |
|---|---|---|---|:-:|
| 딥러닝 비전 | 스푸핑 탐지·자율 측위(2025) | eVTOL 비전 착륙(2023)<br>연합 메타러닝 시각 항법(2023) | 통합 비상 자가착륙(2021) | – |
| 머신러닝 이상 탐지 | TADAD(2024)<br>RODAD(2023) | – | – | – |
| 시계열 신경망 | – | GRU 융합 항법(2023)<br>Transformer-LSTM(2025) | – | – |
| 강화학습 | RLDM-UAV(2025) [3] | – | – | – |
| 기법 미확인 | AttDet(2024) | – | – | – |
| **AI 적용 소계** | **5편** | **4편** | **1편** | **0편** |
| AI 미적용 | | | | 4편 |

<sub>[표 2] UAM 교란 124편에서 확인한 교란 대응 연구의 기법과 단계. Evidence and Gap Map [4]의 형식을 따랐다([포스터 원본 표](figures/poster/table02-evidence-gap-map.png)). "0편"은 UAM 대상, GNSS 교란 조건, 학습 기반 AI, 위험평가 또는 재계획이라는 네 조건을 모두 충족하는 연구가 확인되지 않았음을 뜻한다. AttDet은 초록이 제공되지 않아 기법을 확인하지 못했다. AI 미적용 4편은 NASA의 UTM 위험평가 도구(2편), GPS 고장에 대비한 사전 경로계획, 베이지안 네트워크 위험평가다.</sub>

기법으로 보면 10편 중 8편이 딥러닝 비전, 이상 탐지, 시계열 신경망처럼 인식과 추정에 사용되는 방법이다. 판단에 사용되는 강화학습은 1편이며, 이 연구도 스푸핑 탐지와 항법 전환을 다룬다. 가장 가까운 연구로는 도심 환경별 GNSS 보호 수준을 추정한 연구 [5]가 있으나 운항 판단은 다루지 않는다. 드론(UAV)으로 범위를 넓히면 교란 상황에서 AI로 경로를 조정한 연구가 2편 있다.

Scopus에서 재계획, 위험평가, 의사결정 용어를 포함한 검색식(S1)은 4편, GNSS 신뢰도까지 넓힌 검색식(S2)은 3편을 반환했으며 ④에 해당하는 논문은 없었다. 2026-11-18에 다시 실행한 결과도 같았다.

<p align="center">
<img src="figures/poster/fig15-scopus-s1.jpg" alt="Scopus 교차 검색 S1의 결과" width="49%">
<img src="figures/poster/fig16-keyword-trends.jpg" alt="항법 AI 168편의 키워드 추이" width="49%">
</p>
<p align="center"><sub>[그림 15] Scopus 교차 검색 S1의 결과(2021–2025) · [그림 16] 항법 AI 168편의 키워드 추이(SciVal Keyphrases)</sub></p>

SciVal의 토픽에서도 두 분야의 분리가 나타났다. GNSS 스푸핑·간섭 대응 토픽에는 교란 연구가 13편, 항법 AI 연구가 1편 있다. 반대로 강화학습과 충돌회피 토픽에는 항법 AI 연구가 21편 있으나 교란 연구는 없다(교란 연구의 상위 50개 토픽 기준).

<p align="center"><img src="figures/poster/fig14-ai-premium.png" alt="AI 활용 집합과 교란 전체 집합의 FWCI 중앙값 비교" width="100%"></p>
<p align="center"><sub>[그림 14] AI 활용 집합과 교란 전체 집합의 FWCI 중앙값(SciVal Benchmarking). 17편은 124편의, 781편은 4,480편의 부분집합이다.</sub></p>

AI를 활용한 교란 연구는 더 많이 인용되었다. UAM 교란 × AI 17편의 FWCI 중앙값은 1.35로 UAM 교란 전체(0.47)의 2.9배다. GNSS 교란 연구 전체로 표본을 넓히면 0.78 대 0.56으로 차이가 1.4배로 줄지만 다섯 해 모두 방향이 같았다. 관찰된 차이이며 인과관계를 의미하지 않는다.

공백의 원인은 두 가지로 추정된다. 첫째, 탐지와 위치 추정은 수집된 신호 데이터로 학습할 수 있으나 재계획은 교란, 공역, 기체를 함께 모사한 시뮬레이션 환경을 필요로 한다. 둘째, 운항 결정에 직접 개입하는 AI일수록 안전 인증의 부담이 크다. 한편 같은 기간 강화학습 키워드는 1편에서 13편으로 늘어, 판단형 기법의 연구 기반은 확대되고 있다.

### 3.4 인하대학교의 연구 기반(Q4)과 후속 연구

| 단계 | 인하대학교의 연구 | 근거 |
|---|---|---|
| ① 교란 탐지 | 국내 GNSS L5 대역의 재밍 환경 모니터링, 재밍 감시망 | 학술지, 한국연구재단 과제 |
| 교란 모사 | 재밍 신호 데이터 생성기, 전파간섭 분석 시뮬레이터 | 학술지, 국방과학연구소 등 과제 |
| ② 위치 신뢰도 | 재밍에 강건한 GNSS-VTL/INS 통합항법 [6], GNSS 차단 환경의 UAV 위치추정 [7], 저궤도 위성항법(LEO PNT) [8] | Scopus, SciVal |
| ③ 비상 착륙 | 로터 고장 시 비상 연착륙 궤적, 도심 바람 조건의 비전 기반 자동착륙 | Scopus |
| ④ 위험평가·재계획 | UAM 경로의 안전 이격 평가 [9], DDPG 기반 비상 경로 재계획 [10], UAM 충돌회피 | Scopus, SciVal |

<sub>[표 3] 대응 단계별 인하대학교의 연구. Scopus 소속 검색, SciVal, 연구실 공개 목록에서 2026-11-18에 확인했다. 단계를 연결한 연구는 확인되지 않았다([포스터 원본 표](figures/poster/table03-inha-research-stages.png)).</sub>

UAM × AI 집합에 포함된 인하대 논문은 1편이지만, 정밀 항법·신호처리 토픽 클러스터(TC.736)에 27편이 있으며 소속 기준으로 검색하면 네 단계 모두에서 연구가 확인된다. 진행 중인 2026년에는 UAM × AI 논문 4편으로 국내 1위, 세계 공동 6위였다. 다만 교란 연구는 대부분 차량, 위성, 일반 GNSS를 대상으로 하며 UAM의 교란을 다룬 연구는 확인되지 않았다. 세계 문헌에서 나타난 탐지와 판단의 단절이 교내 연구에서도 나타난 것이다.

<p align="center"><img src="figures/poster/fig17-inha-2026.jpg" alt="2026년 인하대 UAM × AI 논문" width="75%"></p>
<p align="center"><sub>[그림 17] 2026년 인하대 UAM × AI 논문(SciVal Institutions)</sub></p>

후속 연구로는 DDPG 기반 비상 경로 재계획 모델 [10]에 GNSS 위치 신뢰도를 관측값이자 위험 항으로 추가하는 방향을 제안했다. 이 모델은 배터리와 바람을 관측해 위험 가중치를 선택하는 구조이므로, 위치 신뢰도를 운항 판단으로 연결하는 과정을 직접 검증할 수 있다. 위치 신뢰도는 전기컴퓨터공학과, 위험평가는 항공우주공학과가 담당하는 학과 간 과제로 구성할 수 있다.

<p align="center"><img src="figures/poster/fig5-3-follow-up-research.png" alt="후속 연구의 네 단계: 교란 탐지, 위치 신뢰도, 비상 선택지, 위험평가·재계획" width="100%"></p>
<p align="center"><sub>[그림] 후속 연구의 네 단계</sub></p>

검증은 재밍과 스푸핑 오차를 주입한 UAM 노선에서 규칙 기반 회항과 비교하는 방식으로 설계했다. 평가 지표는 안전 이격 위반율, 재계획 시간, 안전 착륙지 도달률이다.

<p align="center"><img src="figures/poster/fig5-4-rnd-roadmap.png" alt="한국과 인하대학교의 연구개발 로드맵" width="100%"></p>
<p align="center"><sub>[그림] 한국과 인하대학교의 연구개발 로드맵</sub></p>

## 4. 결론

UAM AI 항법 연구는 5년 동안 7.7배 성장했으나 교란 대응 AI는 탐지와 대체 항법에 집중되어 있다. 이 연구에서 정의한 네 조건을 기준으로, 위치 신뢰도를 위험평가와 재계획에 반영하는 UAM 연구는 확인되지 않았다. AI를 활용한 교란 연구가 더 많이 인용되는 경향을 고려하면 후속 연구의 기대 효과가 큰 영역으로 판단된다.

한국은 교란 AI의 논문 수에서 세계 5위이지만 항법 AI의 인용 영향력(FWCI 중앙값 0.70, 세계 1.24)과 산학 공동출판 비율(5.6%, 세계 13.1%)이 낮다. 인하대는 네 단계의 연구와 재밍 신호 데이터 생성기, 인천시, 대한항공 등과 체결한 UAM 안전기술 개발·실증 업무협약(2022)을 갖추고 있으므로, 단계를 연결하는 연구에서 출발할 수 있다.

## 5. 한계

- **표본 크기**: 일부 핵심 비교는 17편과 18편의 소표본에 근거한다. 큰 표본에서 방향은 같았으나 차이는 2.9배에서 1.4배로 줄었다.
- **검색 범위**: "확인되지 않았다"는 결론은 사용한 검색식의 범위에서 성립한다. 다른 용어를 사용한 연구가 있을 수 있으며, 124편 밖의 논문에 대한 재현율은 측정하지 않았다.
- **판정의 신뢰도**: 관련성은 하나의 AI 도구가 판정했으며 판정자 간 일치도를 측정하지 않았다. 부분 관련 논문의 경계에서 ±10편 정도의 차이가 생길 수 있다.
- **인용 기간**: 2025년 논문은 인용이 누적되는 중이므로 2025년의 FWCI(한국 0.98, 세계 0.99)는 참고값으로만 사용했다.

## 6. 재현과 자료 공개

| 범위 | 확인 방법 |
|---|---|
| 검색 정확도, 증가 배수, 학술지 비중 등 24개 수치 | `python3 analysis/reproduce.py --check` |
| 원고의 숫자와 수치 점검표의 대조 | `python3 tools/check_numbers.py tools/examples/manuscript.txt tools/examples/ledger.csv` |
| FWCI, 국가·기관별 논문 수 등 SciVal 화면값 | [검색식](docs/methods.md#2-검색식)으로 SciVal에서 다시 조회(계정 필요). 값은 주기적인 재계산에 따라 달라질 수 있다. |

Python 3.9 이상에서 추가 패키지 없이 실행된다. 포스터에 사용한 수치는 [수치 점검표](data/number-ledger.csv)에 출처 화면, 확인 상태, 재조회 결과와 함께 기록했다. SciVal에서 내려받은 원본 자료는 Elsevier의 이용 조건에 따라 공개하지 않는다. CI는 변경이 있을 때마다 위의 두 명령과 자료의 행 수를 확인한다.

## 7. AI 도구의 사용

분석, 기록, 스크립트 작성, SciVal 화면 조작에는 Claude Code를, 공동 저자의 교차 검토에는 GPT를 사용했다. 주제 선정, 해석, 최종 판단, 디자인은 저자가 수행했다. AI가 지표를 잘못 읽은 경우(Publication share를 FWCI로 판독한 사례 등)는 원본 자료로 다시 계산해 정정했다. 분석 절차와 오류 통제 방법은 [생성형 AI를 활용한 계량서지 분석 방법](guide/ai-assisted-bibliometrics.md)에 정리했다.

## 8. 저장소 구성

```text
├─ poster/      제출한 A2 포스터(PDF, PNG)
├─ figures/     포스터의 그림과 표
├─ data/        논문별 판정표, 수치 점검표
├─ analysis/    공개 자료로 수치를 재계산하는 스크립트
├─ tools/       다른 주제에도 사용할 수 있는 분석 도구와 예시
├─ docs/        연구 방법 상세, 검증 보고서, 연구 진행 기록
└─ guide/       생성형 AI를 활용한 분석 방법, 프로젝트 규칙 템플릿
```

## 저자와 역할

- 김강빈: 주제 탐색, SciVal 분석, 검증, 원고 작성, 포스터 디자인
- 문상혁: 교차 검토, 포스터 디자인

연구는 2026-10-27부터 11-19까지 수행했으며 단계별 내용은 [연구 진행 기록](docs/HISTORY.md)에 있다.

## 참고문헌

1. 국가안보전략연구원, "주요 원격도발의 발생 사례와 우리의 대응방안," 전략보고 제296호, 2024.
2. ICAO, "ICAO Assembly condemns GNSS Radio Frequency Interference originating from the DPRK and the Russian Federation," 2025-10-03. [링크](https://www.icao.int/news/icao-assembly-condemns-gnss-radio-frequency-interference-originating-dprk-and-russian)
3. J. Hu, M. Ammar, B. Zahid Hussain, et al., "Reinforcement-Learning-Driven Integrated Detection and Mitigation of UAV GPS Spoofing Attacks," *IEEE Internet of Things Journal*, vol. 12, no. 18, pp. 36926–36941, 2025. [doi:10.1109/JIOT.2025.3579307](https://doi.org/10.1109/JIOT.2025.3579307)
4. B. Snilstveit, M. Vojtkova, A. Bhavsar, J. Stevenson, and M. Gaarder, "Evidence & Gap Maps: A tool for promoting evidence informed policy and strategic research agendas," *Journal of Clinical Epidemiology*, vol. 79, pp. 120–129, 2016.
5. O. K. Isik, I. Petrunin, and A. Tsourdos, "Machine Learning-Based Environment-Aware GNSS Integrity Monitoring for Urban Air Mobility," *Drones*, vol. 8, no. 11, art. 690, 2024. [doi:10.3390/drones8110690](https://doi.org/10.3390/drones8110690)
6. S.-G. Yang, J.-U. Lee, and J.-H. Won, "Performance Analysis of Integrated Navigation Algorithm Based on GNSS-VTL and INS for Jamming Robustness Under Dynamic Condition," *IEEE Access*, vol. 14, 2026.
7. E. C. Choi, S. W. Jung, and Y. G. Cho, "Robust Global Localization for UAVs in GNSS denied Environments Using a Vision Foundation Model," *Journal of Institute of Control, Robotics and Systems*, vol. 31, no. 9, 2025.
8. H.-J. Lee, Y.-J. Song, S. Lee, and J.-H. Won, "Performance Analysis of LEO PNT Constellations," in *Proc. IEEE/ION PLANS*, 2025.
9. J. Cho and S. Choi, "Toward Safe Integration of UAM in Terminal Airspace: UAM Route Feasibility Assessment Using Probabilistic Aircraft Trajectory Prediction," *IEEE Transactions on Intelligent Transportation Systems*, 2026. [doi:10.1109/TITS.2026.3651399](https://doi.org/10.1109/TITS.2026.3651399)
10. J. Yu and K. Choi, "AI-Based Pilot Assistance System for Emergency Trajectory Replanning in Urban Air Mobility," *International Journal of Aeronautical and Space Sciences*, 2026. [doi:10.1007/s42405-026-01258-9](https://doi.org/10.1007/s42405-026-01258-9)

## 인용

```bibtex
@misc{kim2026uamainav,
  title  = {도심항공교통(UAM) 안전운항을 위한 AI 항법 기술 연구 동향 분석: GPS 교란 대응 관점의 국가별 연구 비교와 인하대학교 연구 방향},
  author = {Kim, Kangbin and Moon, Sanghyuk},
  year   = {2026},
  note   = {Research trend analysis poster, Inha University Jungseok Memorial Library},
  url    = {https://github.com/kxngv1n/uam-ai-navigation-trends}
}
```

## 라이선스

`analysis/`와 `tools/`의 코드는 [MIT License](LICENSE)를 따른다. 포스터와 문서의 저작권은 저자에게 있다. SciVal·Scopus 화면을 사용한 그림과 표는 Elsevier의 자료를 포함하므로 재사용할 때 Elsevier의 이용 조건을 확인해야 한다. 표지 사진은 퍼블릭 도메인이며 원본의 위아래를 잘라 사용했다(U.S. Air Force photo by Harlan Huntington, Wikimedia Commons).

---

<sub>코드: MIT License · © 2026 김강빈, 문상혁 · 인하대학교 산업경영공학과</sub>
