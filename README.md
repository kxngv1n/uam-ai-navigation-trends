<div align="center">

# uam-ai-navigation-trends

도심항공교통(UAM) 안전운항을 위한 AI 항법 기술 연구 동향 분석

2026-2 인하대학교 정석학술정보관 연구동향분석 포스터 경진대회 with SciVal **우수상**

[![CI](https://github.com/kxngv1n/uam-ai-navigation-trends/actions/workflows/ci.yml/badge.svg)](https://github.com/kxngv1n/uam-ai-navigation-trends/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![SciVal](https://img.shields.io/badge/data-SciVal%20%C2%B7%20Scopus-E9711C)

</div>

<p align="center"><img src="figures/evtol-joby-s4.jpg" alt="Joby Aviation S4 eVTOL" width="100%"></p>
<p align="center"><sub>Joby Aviation S4 eVTOL 시험기, 에드워즈 공군기지 (U.S. Air Force photo by Harlan Huntington, Public Domain)</sub></p>

## Summary

UAM 기체는 GPS 신호로 위치를 잡는다. 국내 항공기의 GPS 교란 보고는 2020년 3건에서 2024년 578건으로 늘었고(국가안보전략연구원, 2024), 저고도 도심을 나는 UAM에서는 교란이 곧 안전 문제가 된다. 이 연구는 SciVal과 Scopus로 2021–2025년 논문을 분석해, UAM용 AI 항법 연구가 어디까지 왔고 어디가 비어 있는지 확인했다.

UAM AI 항법 논문은 5년 사이 9편에서 69편으로 7.7배 늘었다. 그런데 GPS가 교란된 상황에서 위험을 다시 평가하거나 경로를 다시 짜는 데 AI를 쓴 연구는 찾지 못했다. 교란 대응 연구 124편의 초록을 모두 분류하고 Scopus 검색식 두 개로 다시 확인한 결과다. 한국은 논문 수로 세계 3위였지만 인용 영향력(FWCI 중앙값)은 0.70으로 세계 평균 1.24보다 낮았다.

김강빈과 문상혁(인하대 산업경영공학과) 2인 팀이 A2 포스터 한 장과 근거자료를 제출했고 우수상을 받았다. 주제 탐색, SciVal 분석, 검증, 원고는 김강빈이 맡았고, 포스터 디자인은 함께 했다.

<p align="center"><img src="figures/fig01-gps-jamming-reports.png" alt="국내 항공기 GPS 교란 보고 건수" width="70%"></p>

<p align="center"><img src="poster/poster.png" alt="최종 포스터" width="80%"></p>

## 주요 결과

모든 수치는 SciVal 2021–2025 기준이고 조회일은 2026-11-18이다.

| # | 결과 | 근거 |
|---|---|---|
| 1 | 세계 UAM AI 항법 논문은 2021년 9편에서 2025년 69편(7.7배), 5년 합계 168편 | SciVal Research Area, Benchmarking |
| 2 | 한국은 168편 중 18편으로 세계 3위, FWCI 중앙값은 0.70 (세계 1.24) | Benchmarking 중앙값, 국가별 논문 집합 |
| 3 | GNSS 교란 대응 AI 연구(781편)에서 한국은 29편으로 세계 5위. UAM에 적용한 연구는 없음 | Countries 표, 29편 전수 분류 |
| 4 | 교란 대응 연구는 탐지와 대체 항법에 머물고, 위험평가·경로 재계획에 AI를 쓴 연구는 없음 | 124편 초록 전수 분류, Scopus 별도 검색식 2개 |
| 5 | 교란 연구 중 AI를 쓴 논문의 FWCI 중앙값이 더 높음: 소표본 1.35 vs 0.47, 큰 표본 0.78 vs 0.56 | Benchmarking (FWCI 중앙값, FWVI) |
| 6 | 인하대는 2026년(진행 중) UAM AI 논문 4편으로 국내 1위, 세계 공동 6위. 위험평가·비상 재계획·교란 신호 연구가 교내 여러 연구실에 나뉘어 있음 | Institutions (2026), Scopus 소속 확인 |

<p align="center">
<img src="figures/table02-evidence-gap-map.png" alt="증거 공백 지도" width="49%">
<img src="figures/fig5-4-rnd-roadmap.png" alt="R&D 로드맵" width="49%">
</p>

## 방법

SciVal에서 Research Area 검색식을 직접 설계하고, Benchmarking(FWCI 평균과 중앙값, FWVI), Keyphrases, Topics와 Prominence, Collaboration, Journal quartiles, Institutions와 Countries 기능을 썼다.

평균 대신 중앙값을 주로 썼다. 고인용 논문 한 편이 평균을 크게 끌어올리는 경우가 있어서, 중앙값과 부트스트랩 신뢰구간, 민감도 분석으로 결론이 바뀌는지 확인했다([notes/민감도분석_관련91편_1118.md](notes/민감도분석_관련91편_1118.md)).

검색 결과의 정확도도 공개했다. 항법 AI 168편을 제목과 초록으로 하나씩 판정해 관련 57%, 부분 포함 78%라는 값을 포스터에 그대로 적었다. 판정표는 [data/nav-ai-168-relevance-labels.csv](data/nav-ai-168-relevance-labels.csv)에 있다.

## 숫자 검증

포스터에 들어간 숫자는 모두 [수치 점검표](data/number-ledger.csv)에 출처, 조회 화면, 재확인 날짜와 함께 한 줄씩 등록했다(최종 123행, 원고에서 뺀 숫자는 [별도 기록](data/number-ledger-removed-rows.csv)). 원고를 고칠 때마다 스크립트로 원고의 숫자와 점검표를 대조했다.

- 점검표에 없는 숫자: AI가 새로 만들어 낸 숫자일 수 있어서 출처를 찾거나 지운다.
- 확인 표시가 없는 숫자: SciVal 화면에서 다시 확인한다.
- 원고에서 사라진 숫자: 값이 바뀌었거나 문장이 지워진 것이라 원인을 찾는다.

```bash
cd tools
python3 check_numbers.py 원고_예시.txt 수치점검표_예시.csv
```

예시 파일에는 일부러 넣은 문제(점검표에 없는 숫자, 확인 안 된 숫자, 원고에서 빠진 숫자)가 있어서 세 종류가 모두 잡히는 것을 볼 수 있다. CI가 이 예시를 매번 돌린다.

## AI 도구 활용

분석, 기록, 스크립트 작성, SciVal 브라우저 조작은 Claude Code로 했고, 팀원은 GPT로 교차 검토했으며, 제목 후보는 Gemini에게 받았다. 주제 결정과 최종 판단, 디자인은 사람이 했다. AI가 지표를 잘못 읽은 경우(Publication share를 FWCI로 읽는 등)는 원본 CSV로 다시 계산해 바로잡았고, 그 기록이 [notes/](notes)에 남아 있다.

이 과정을 다음 참가자를 위한 [AI 협업 연구동향분석 프로토콜](guide/01_AI협업_연구동향분석_프로토콜.md)로 정리했다. 구간별 프롬프트, 환각 관리 체계, 14일 실행 계획이 들어 있다. 대회 기간에 Claude Code에 준 프로젝트 규칙은 [CLAUDE.md](CLAUDE.md)다.

## 저장소 구성

```
uam-ai-navigation-trends/
├─ poster/      최종 포스터 (PDF, PNG)
├─ figures/     직접 만든 포스터 그림과 표
├─ data/        수치 점검표, 항법 AI 168편 관련성 판정표
├─ analysis/    분석 스크립트 (토픽 필터, 숫자 대조, 근거자료 빌드)
├─ tools/       다른 주제에도 쓸 수 있게 일반화한 도구 2개와 예시
├─ notes/       조사·검증 기록 58개 (주제 하나에 파일 하나)
├─ guide/       AI 협업 프로토콜, 프로젝트 규칙 템플릿, 실전 프롬프트
└─ docs/        개발 기록 (원래 저장소의 커밋 57개)
```

공개하지 않은 자료도 있다. SciVal 원본 다운로드와 화면 캡처는 Elsevier 이용 조건상 학교 밖으로 배포하지 않았고, 포스터 안에 들어간 SciVal 그래프는 포스터 이미지로만 볼 수 있다. 강연 사진과 다른 팀의 수상작 사진, 팀원 쪽 자료, 팀원과 주고받은 메시지도 뺐다. `analysis/`의 스크립트 일부는 그 원본 파일을 읽도록 작성돼 있어서 이 저장소만으로는 실행되지 않는다.

## 한계와 다음 단계

핵심 비교 중 일부는 표본이 작다(17편, 18편). 큰 표본(781편 대 4,480편)으로 다시 확인했을 때 방향은 같았지만 차이는 2.9배에서 1.4배로 줄었다.

"연구가 없다"는 결론은 검색식에 걸린 범위 안에서의 결론이다. 검색식 두 개와 초록 전수 분류로 확인했지만, 다른 용어를 쓴 연구가 있을 가능성은 남아 있다.

다음 단계로는 교란 상황에서 위험을 평가하고 경로를 다시 짜는 AI를 실제로 설계하는 것이 남아 있다. 포스터 마지막의 후속 연구 4단계([figures/fig5-3-follow-up-research.png](figures/fig5-3-follow-up-research.png))에 순서를 적었다.

## 개발 기록

2026-10-27부터 11-19 제출까지 진행했고, 11-03부터 12-03까지 로컬 git으로 기록했다. 그 커밋 57개를 [docs/HISTORY.md](docs/HISTORY.md)에 날짜와 당시 메시지 그대로 옮겼다.

---

<sub>© 2026 김강빈, 문상혁 · 인하대학교 산업경영공학과 · 표지 사진: U.S. Air Force photo by Harlan Huntington, Public Domain (Wikimedia Commons) · 분석 수치의 원천: SciVal, Scopus (Elsevier)</sub>
