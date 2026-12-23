<div align="center">

# 도심항공교통(UAM) 안전운항을 위한 AI 항법 기술 연구 동향 분석

GPS 교란 대응 관점의 국가별 연구 비교와 인하대학교 연구 방향

김강빈 · 문상혁 (인하대학교 산업경영공학과)

[포스터 PDF](poster/poster.pdf) · [수치 점검표](data/number-ledger.csv) · [논문 판정표](data/nav-ai-168-relevance-labels.csv) · [조사 기록](notes) · [분석 방법](guide/ai-assisted-bibliometrics.md)

[![CI](https://github.com/kxngv1n/uam-ai-navigation-trends/actions/workflows/ci.yml/badge.svg)](https://github.com/kxngv1n/uam-ai-navigation-trends/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![SciVal](https://img.shields.io/badge/data-SciVal%20%C2%B7%20Scopus-E9711C)

</div>

<p align="center"><img src="figures/evtol-joby-s4.jpg" alt="Joby Aviation S4 eVTOL" width="100%"></p>
<p align="center"><sub>Joby Aviation S4 eVTOL 시험기 (U.S. Air Force photo by Harlan Huntington, Public Domain)</sub></p>

## 요약

국내 항공기의 GPS 교란 보고는 2023년 39건에서 2024년 1–8월에만 578건으로 늘었다. 고층 건물 사이 저고도를 나는 UAM은 외부 교란과 도심 신호 차폐가 겹치기 때문에, 위치 정보를 믿기 어려워졌을 때 남은 정보로 위험을 판단하고 경로를 바꿔야 한다.

이 연구는 SciVal과 Scopus로 2021–2025년 UAM AI 항법 연구를 분석했다. 해당 논문은 9편에서 69편으로 7.7배 늘었고, 한국은 논문 수 세계 3위(18편)였지만 FWCI 중앙값은 0.70으로 세계(1.24)보다 낮았다. GNSS 교란 대응 연구 124편을 모두 분류한 결과, AI는 교란 탐지와 대체 항법에만 쓰였고 위치 신뢰도를 위험평가와 경로 재계획으로 넘기는 UAM 연구는 찾지 못했다. Scopus 검색식 두 개로 다시 확인해도 같았다. 인하대학교에는 탐지부터 재계획까지 각 단계의 연구가 있지만 서로 연결되어 있지 않아, 이를 잇는 후속 연구를 제안했다.

## 1. 연구 배경

<p align="left"><img src="figures/poster/fig01-gps-jamming-reports.png" alt="[그림 1] 국내 항공기 GPS 교란 접수 건수 (국가안보전략연구원, 2024 재인용)" width="45%"></p>
<p align="left"><sub>[그림 1] 국내 항공기 GPS 교란 접수 건수 (국가안보전략연구원, 2024 재인용)</sub></p>

외부의 재밍·스푸핑과 도심 건물에 의한 신호 차폐·반사는 원인은 다르지만 모두 위치 정보의 신뢰도를 낮춘다. ICAO 제42차 총회(2025)는 북한·러시아발 GNSS 간섭을 규탄했다. K-UAM 상용화 목표가 2028년이므로, 신호 이상을 알아차리는 단계부터 안전운항 판단까지 이어지는 항법 기술은 상용화 전에 검증이 필요하다.

네 가지 질문을 세웠다.

| | 질문 |
|---|---|
| Q1 | 세계의 UAM AI 항법 연구는 어떻게 성장하고 있는가 |
| Q2 | 한국의 연구 기반과 한계는 무엇인가 |
| Q3 | GNSS 교란 대응 AI는 운항 위험평가와 비상 재계획까지 적용되고 있는가 |
| Q4 | 인하대학교는 어디서 출발할 수 있는가 |

## 2. 데이터와 방법

SciVal Research Area에서 TITLE-ABS-KEY 검색식으로 연구 집합을 만들었다. 기간은 2021–2025년, 조회일은 2026-11-18이다.

| 집합 | 정의 | 논문 수 |
|---|---|---:|
| UAM × AI | AI 용어 6개* × (urban/advanced air mobility OR eVTOL OR vertiport) | 473 |
| 항법 AI | 위 집합 × (navigation OR GNSS OR GPS …) | 168 |
| UAM 교란 | UAM × 항법 × (jamm\* OR spoof\* OR interference), AI 조건 없음 | 124 |
| 교란 × AI | 위 집합 × AI 용어 | 17 |
| GNSS 교란 전체 / × AI | UAM 조건 없이 넓힌 비교 집합 | 4,480 / 781 |

<sub>* artificial intelligence, machine learning, deep learning, neural network\*, reinforcement learning, large language model\*</sub>

검색 결과의 정확도를 따로 확인했다. 항법 AI 168편을 제목과 초록으로 하나씩 판정해 관련 91편(57%), 부분 관련까지 포함하면 78%였다. 관련 91편만으로 다시 계산해도 결론은 같았다. 고인용 논문 한 편이 평균을 끌어올리는 경우가 있어서 FWCI는 중앙값을 주로 썼고, 부트스트랩 신뢰구간과 민감도 분석으로 결론이 바뀌는지 확인했다.

교란 대응 연구는 대상(UAM·UAV), 교란 유형(재밍·스푸핑), 학습 기반 AI 여부, 대응 단계, 운항 판단과의 연계를 기준으로 124편 초록을 모두 판정했다.

## 3. 결과

### 3.1 세계 동향 (Q1): 7.7배 성장, 무게는 검증으로

<p align="center">
<img src="figures/poster/fig02-papers-by-year.jpg" alt="[그림 2] AI 항법·교란 연구·교란×AI 연도별 논문 수 (SciVal Benchmarking)" width="49%">
<img src="figures/poster/fig03-ai-share.jpg" alt="[그림 3] UAM 항법 연구 중 AI 비중 (SciVal 편수로 계산)" width="49%">
</p>
<p align="center"><sub>[그림 2] AI 항법·교란 연구·교란×AI 연도별 논문 수 (SciVal Benchmarking) · [그림 3] UAM 항법 연구 중 AI 비중 (SciVal 편수로 계산)</sub></p>

세계 UAM 항법 연구 1,068편 중 AI 관련은 168편이다. AI 항법 논문은 7.7배 늘어 전체 UAM 항법 연구의 증가(5.3배)보다 빨랐고, 최근 2년 발표분 122편이 전체의 72.6%다.

성장한 키워드는 항공교통관제(1→21편), 교통관리(1→15편), 공역(1→13편)이다. 연구의 초점이 여러 기체가 공역을 나눠 쓰는 판단 문제로 옮겨 갔다. 학술지 게재 비중은 11%(1/9)에서 45%(31/69)로 늘었고, 2025년 분위가 있는 43편 중 Q1이 49%다. AI 비중의 증가 폭은 2023년 +4.4%p에서 2025년 +0.2%p로 줄었다. 제안 단계의 논문보다 검증된 학술지 논문이 늘고 있다.

<p align="center">
<img src="figures/poster/fig04-topics-fwci-prominence.jpg" alt="[그림 4] 168편 72개 토픽의 FWCI × Prominence (SciVal Topics)" width="49%">
<img src="figures/poster/fig05-journal-quartiles.jpg" alt="[그림 5] 연도별 학술지 사분위 비중 (SciVal Journal quartiles)" width="49%">
</p>
<p align="center"><sub>[그림 4] 168편 72개 토픽의 FWCI × Prominence (SciVal Topics) · [그림 5] 연도별 학술지 사분위 비중 (SciVal Journal quartiles)</sub></p>

키워드를 보면 두 연구가 갈라져 있다. AI 항법 168편의 상위 키워드는 강화학습·딥러닝 같은 기법어이고, 교란 연구 124편은 GPS·스푸핑·전파방해 같은 신호어다. 상위 50개 중 공통 24개는 UAM·버티포트 같은 운항 맥락어였고, AI 항법 상위어에는 GNSS·스푸핑이, 교란 연구 상위어에는 AI 기법이 없었다.

<p align="center"><img src="figures/poster/fig06-keyphrases.jpg" alt="[그림 6] SciVal Keyphrase 상위 50개: 항법 AI 168편 vs 교란 124편" width="72%"></p>
<p align="center"><sub>[그림 6] SciVal Keyphrase 상위 50개: 항법 AI 168편 vs 교란 124편</sub></p>

### 3.2 한국 (Q2): 세계 3위, 인용은 낮다

<p align="center">
<img src="figures/poster/fig07-country-map.png" alt="[그림 7] 항법 AI 168편 국가별 분포 (SciVal Countries)" width="49%">
<img src="figures/poster/fig08-country-output-fwci.jpg" alt="[그림 8] 국가별 논문 수 × FWCI 중앙값 (SciVal Benchmarking)" width="49%">
</p>
<p align="center"><sub>[그림 7] 항법 AI 168편 국가별 분포 (SciVal Countries) · [그림 8] 국가별 논문 수 × FWCI 중앙값 (SciVal Benchmarking)</sub></p>

항법 AI 168편에서 한국은 미국(86편), 중국(20편)에 이어 18편으로 세계 3위다. 연구는 여러 기관에 나뉘어 있다.

<p align="center">
<img src="figures/poster/table01-institutions-world.png" alt="[표 1] 기관 순위: 세계 (UAM × AI 473편)" width="49%">
<img src="figures/poster/table01-institutions-korea.png" alt="[표 1] 기관 순위: 국내 (SciVal Institutions)" width="49%">
</p>
<p align="center"><sub>[표 1] 기관 순위: 세계 (UAM × AI 473편) · [표 1] 기관 순위: 국내 (SciVal Institutions)</sub></p>

국내 1위 건국대(11편)도 세계 1위 Cranfield(21편)의 절반이고, 인하대는 2021–2025년 1편으로 국내 공동 18위였다.

한국 18편의 FWCI 중앙값은 0.70으로 세계(1.24)보다 낮고, 관련 논문만 다시 계산해도 1.06 대 1.38이다. 상위 10% 저널 게재 비중은 33.3%로 세계(34.1%)와 비슷한데, 상위 10% 피인용 비중은 11.1%로 세계(24.4%)의 절반 이하다. 비슷한 수준의 학술지에 실려도 덜 인용된다.

<p align="center">
<img src="figures/poster/fig09-fwci-by-year.jpg" alt="[그림 9] FWCI 중앙값 연도별, 세계 vs 한국 (SciVal Benchmarking)" width="49%">
<img src="figures/poster/fig10-six-metrics.jpg" alt="[그림 10] 168편 국가별 6개 지표 (SciVal Benchmarking)" width="49%">
</p>
<p align="center"><sub>[그림 9] FWCI 중앙값 연도별, 세계 vs 한국 (SciVal Benchmarking) · [그림 10] 168편 국가별 6개 지표 (SciVal Benchmarking)</sub></p>

<p align="center">
<img src="figures/poster/fig12-collaboration.png" alt="[그림 12] 협력 유형별 FWCI 평균: 세계 168편 vs 한국 18편 (SciVal Collaboration)" width="49%">
<img src="figures/poster/fig11-gnss-ai-countries.png" alt="[그림 11] GNSS 교란 AI 781편 국가 순위 (SciVal Countries)" width="49%">
</p>
<p align="center"><sub>[그림 12] 협력 유형별 FWCI 평균: 세계 168편 vs 한국 18편 (SciVal Collaboration) · [그림 11] GNSS 교란 AI 781편 국가 순위 (SciVal Countries)</sub></p>

한국은 국제 공동연구 비율이 38.9%로 세계(19.3%)의 두 배지만, 산학 공동출판은 5.6%로 세계(13.1%)보다 낮다. 협력 유형을 나눠 봐도 국내·기관 내 협력 모두 세계의 절반 이하여서, 협력 형태만으로는 인용 격차가 설명되지 않는다(표본이 작아 해석에 주의). 범위를 GNSS 교란 AI 781편으로 넓히면 한국은 29편으로 세계 5위이고 FWCI 평균은 1.34로 중국(1.14)보다 높지만, 그중 UAM에 적용한 연구는 없었다.

### 3.3 교란 대응 AI의 공백 (Q3)

124편에 AI 용어를 더해 17편을 얻고, 초록을 판정해 7편을 남겼다. 나머지 107편에서 GRU, Transformer-LSTM, ResNet을 쓴 3편을 더해 교란 대응 AI 연구 10편을 확정했다. 한국 논문은 없었다.

<p align="center"><img src="figures/poster/fig13-jamming-ai-17.jpg" alt="[그림 13] 교란×AI 17편 중 관련 7편 (SciVal Publications)" width="55%"></p>
<p align="center"><sub>[그림 13] 교란×AI 17편 중 관련 7편 (SciVal Publications)</sub></p>

| 기법 \ 대응 단계 | ① 교란 탐지 | ② 대체 항법 | ③ 비상 착륙 | ④ 위험평가·재계획 |
|---|---|---|---|---|
| 딥러닝 비전 | 스푸핑 탐지·자율측위 | eVTOL 비전 착륙 | | |
| 연합 메타러닝 | | 시각 항법 | 통합 비상 자가착륙 | |
| ML 이상탐지 | TADAD · RODAD · AttDet | | | |
| 시계열 신경망 | | GRU 융합 항법 · Transformer-LSTM | | |
| 강화학습 | RLDM-UAV | | | |
| **AI 적용 소계** | 5편 | 4편 | 1편 | **0편** |
| AI 없음 (규칙·모델) | | | | NASA UTM 위험평가 도구 등 4편 |

<sub>[표 2] 124편 초록 전수 판정, Evidence and Gap Map 방식 ([포스터 원본 표](figures/poster/table02-evidence-gap-map.png)). "0편"은 UAM 대상, GNSS 교란 조건, 학습 기반 AI, 위험평가·재계획 출력을 모두 갖춘 연구가 없다는 뜻이다(드론 분야에는 2편 있으며 저자는 모두 해외).</sub>

관련 AI 10편 중 8편은 신호를 알아차리고 위치를 추정하는 유형이고, 판단형인 강화학습은 탐지에 쓰인 1편뿐이다. Scopus에서 재계획·위험평가·의사결정 용어를 넣은 검색식(S1)은 4편, GNSS 신뢰도로 넓힌 검색식(S2)은 3편을 찾았고 ④에 해당하는 논문은 없었다. 2026-11-18 재실행 결과도 같았다.

<p align="center">
<img src="figures/poster/fig15-scopus-s1.jpg" alt="[그림 15] Scopus 교차 검색 S1 (2021–2025)" width="49%">
<img src="figures/poster/fig16-keyword-trends.jpg" alt="[그림 16] 168편 키워드 추이 (SciVal Keyphrases)" width="49%">
</p>
<p align="center"><sub>[그림 15] Scopus 교차 검색 S1 (2021–2025) · [그림 16] 168편 키워드 추이 (SciVal Keyphrases)</sub></p>

<p align="center"><img src="figures/poster/fig14-ai-premium.png" alt="[그림 14] AI 활용 집합 vs 교란 전체 집합 FWCI 중앙값 (SciVal Benchmarking) · 17편⊂124편, 781편⊂4,480편" width="100%"></p>
<p align="center"><sub>[그림 14] AI 활용 집합 vs 교란 전체 집합 FWCI 중앙값 (SciVal Benchmarking) · 17편⊂124편, 781편⊂4,480편</sub></p>

AI를 쓴 교란 연구는 더 많이 인용됐다. UAM 교란 집합에서 AI를 쓴 17편의 FWCI 중앙값은 1.35로 전체 124편(0.47)의 2.9배였고, GNSS 교란 전체로 넓혀도 0.78 대 0.56(1.4배)으로 다섯 해 모두 같은 방향이었다. 관찰값이며 인과를 뜻하지 않는다.

공백이 생긴 이유는 두 가지로 해석했다. 탐지와 추정은 신호 데이터로 학습할 수 있지만, 재계획은 교란·공역·기체를 함께 모사한 시뮬레이션에서 정책을 학습해야 한다. 또 운항 결정에 개입하는 AI일수록 안전 인증 부담이 크다. SciVal 토픽으로 봐도 교란 대응 토픽에 AI 항법 논문은 1편, 강화학습·충돌회피 토픽에 교란 연구는 0편으로 두 연구 공동체가 분리되어 있다. 같은 기간 강화학습 키워드는 1→13편으로 늘었다.

### 3.4 인하대학교의 출발점 (Q4)

| 단계 | 인하대 연구 | 근거 |
|---|---|---|
| ① 교란 탐지 | 국내 GNSS L5 재밍 환경 모니터링, 재밍 감시망 | 학술지, NRF 과제 |
| 교란 모사 | 재밍 신호 데이터 생성기, 전파간섭 분석 시뮬레이터 | 학술지, 국방과학연구소 등 과제 |
| ② 위치 신뢰도 | 재밍 강건 GNSS-VTL/INS 통합항법, GNSS 차단 환경 UAV AI 위치추정, LEO PNT (FWCI 5.55) | Scopus, SciVal |
| ③ 비상 착륙 | 로터 고장 시 비상 연착륙 궤적, 도심 바람 속 비전 자동착륙 | Scopus |
| ④ 위험평가·재계획 | T-ITS 안전 이격 평가, IJASS DDPG 비상 재계획, UAM 충돌회피 | Scopus, SciVal |

<sub>[표 3] Scopus 소속 검색, SciVal, 연구실 공개 목록 (확인 2026-11-18). 단계를 잇는 연구는 확인되지 않았다. ([포스터 원본 표](figures/poster/table03-inha-research-stages.png))</sub>

분석 집합에 들어간 인하대 논문은 1편이지만, 인하대는 SciVal의 정밀 항법·신호처리 클러스터(TC.736)에 27편이 있고 소속 검색으로 보면 ①–④ 단계마다 연구가 있다. 2026년(진행 중)에는 UAM × AI 논문 4편으로 국내 1위, 세계 공동 6위가 됐다. 다만 교란 연구는 대부분 차량·위성·일반 GNSS 대상이고 UAM 교란 연구는 없다.

<p align="center"><img src="figures/poster/fig17-inha-2026.jpg" alt="[그림 17] 인하대 2026 UAM × AI 논문 (SciVal Institutions)" width="75%"></p>
<p align="center"><sub>[그림 17] 인하대 2026 UAM × AI 논문 (SciVal Institutions)</sub></p>

 세계 문헌에서 보인 탐지와 판단의 단절이 교내에서도 그대로 나타난다.

후속 연구로는 IJASS의 DDPG 재계획 모델에 GNSS 위치 신뢰도를 관측값이자 위험 항으로 더하는 방향을 제안했다. 이 모델은 이미 배터리와 바람을 관측해 위험 가중치를 고르는 구조라 "위치 신뢰도에서 운항 판단으로" 이어지는 부분을 직접 다룰 수 있다. 위치 신뢰도는 전기컴퓨터공학과, 위험평가는 항공우주공학과가 맡는 학과 간 과제가 된다.

<p align="center"><img src="figures/poster/fig5-3-follow-up-research.png" alt="[그림] 후속 연구 4단계: ① 교란 탐지, ② 위치 신뢰도, ③ 비상 선택지, ④ 위험평가·재계획" width="100%"></p>
<p align="center"><sub>[그림] 후속 연구 4단계: ① 교란 탐지, ② 위치 신뢰도, ③ 비상 선택지, ④ 위험평가·재계획</sub></p>

검증은 재밍·스푸핑 오차를 넣은 UAM 노선에서 규칙 기반 회항과 비교하는 방식으로 설계했다. 지표는 안전 이격 위반율, 재계획 시간, 안전 착륙지 도달률이다.

<p align="center"><img src="figures/poster/fig5-4-rnd-roadmap.png" alt="[그림] R&amp;D 로드맵 (한국 · 인하대)" width="100%"></p>
<p align="center"><sub>[그림] R&amp;D 로드맵 (한국 · 인하대)</sub></p>

## 4. 결론

UAM 항법 AI는 5년 동안 7.7배 성장했지만, 교란 대응 AI는 탐지와 대체 항법에 머물러 위치 신뢰도를 위험평가와 재계획으로 넘기는 UAM 연구는 없다(정의한 네 조건 기준). AI를 쓴 교란 연구가 더 인용되는 경향을 고려하면 기대 효과가 큰 빈칸이다. 한국은 교란 AI에서 세계 5위지만 항법 AI의 인용 영향력(중앙값 0.70 대 1.24)과 산학 공동연구(5.6% 대 13.1%)가 약하다. 인하대는 ①–④ 단계 연구와 재밍 신호 생성기, 인천 UAM 실증 협약을 갖췄지만 단계 사이가 끊겨 있어, 이를 잇는 연구에서 출발할 수 있다.

## 한계

- 핵심 비교 일부는 표본이 작다(17편, 18편). 큰 표본(781편 대 4,480편)으로 다시 확인했을 때 방향은 같았지만 차이는 2.9배에서 1.4배로 줄었다.
- "연구가 없다"는 결론은 검색식이 잡은 범위 안에서의 결론이다. 검색식 두 개와 초록 전수 판정으로 확인했지만, 다른 용어를 쓴 연구가 있을 수 있다.
- 2025년 논문은 아직 인용이 쌓이는 중이어서, 2025년 FWCI(한국 0.98, 세계 0.99)는 신호로만 봤다.

## 재현과 검증

포스터에 들어간 숫자 123개는 모두 [수치 점검표](data/number-ledger.csv)에 출처 화면, 조회 날짜, 재확인 결과와 함께 등록했다. 원고에서 뺀 숫자는 [별도 기록](data/number-ledger-removed-rows.csv)에 남겼다. 원고를 고칠 때마다 스크립트가 원고의 숫자와 점검표를 대조해, 점검표에 없는 숫자(AI가 만들어 냈을 수 있는 값), 확인 표시가 없는 숫자, 원고에서 사라진 숫자를 찾아냈다.

```bash
cd tools && python3 check_numbers.py 원고_예시.txt 수치점검표_예시.csv   # 숫자 대조 예시
```

CI는 스크립트 컴파일, 숫자 대조 예시, 점검표 행 수를 매번 확인한다. 그림은 포스터에 실은 SciVal·Scopus 출력이고, 그 바탕이 된 SciVal 원본 다운로드(CSV·엑셀)는 Elsevier 이용 조건상 공개하지 않았다. 그래서 `analysis/`의 스크립트 중 원본 파일을 읽는 것은 이 저장소만으로는 실행되지 않는다.

## AI 도구 활용

분석, 기록, 스크립트, SciVal 브라우저 조작에는 Claude Code를, 팀원의 교차 검토에는 GPT를 썼다. 주제 결정, 해석, 최종 판단, 디자인은 사람이 했다. AI가 지표를 잘못 읽은 경우(Publication share를 FWCI로 읽는 등)는 원본 CSV로 다시 계산해 바로잡았고, 그 기록이 [notes/](notes)에 있다. 분석 절차와 AI 오류 관리 방법은 [생성형 AI를 활용한 계량서지 분석 방법](guide/ai-assisted-bibliometrics.md)으로 정리했다.

## 저장소 구성

```
├─ poster/      제출한 A2 포스터 (PDF, PNG)
├─ figures/     포스터 그림과 표 23개 (SciVal·Scopus 출력, 직접 만든 그림)
├─ data/        수치 점검표, 항법 AI 168편 판정표
├─ analysis/    분석 스크립트 (토픽 필터, 숫자 대조, 그래프, 근거자료 빌드)
├─ tools/       다른 주제에도 쓸 수 있게 일반화한 도구와 예시
├─ notes/       조사·검증 기록 58개
├─ guide/       AI를 활용한 분석 방법, 프로젝트 규칙 템플릿
└─ docs/        개발 기록 (작업 저장소의 커밋 57개)
```

## 배경

이 분석은 2026년 2학기 인하대학교 정석학술정보관 연구동향분석 포스터 경진대회(with SciVal)에 A2 포스터로 제출했고 우수상을 받았다. 주제 탐색, SciVal 분석, 검증, 원고는 김강빈, 포스터 디자인은 두 사람이 함께 했다. 2026-10-27부터 11-19까지 진행했고 작업 기록은 [docs/HISTORY.md](docs/HISTORY.md)에 있다.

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

---

<sub>표지 사진: U.S. Air Force photo by Harlan Huntington, Public Domain (Wikimedia Commons) · 그림 1 출처: 국가안보전략연구원(2024) · 그림 2–17, 표 1: SciVal·Scopus (Elsevier) 출력, 조회 2026-11-18</sub>
