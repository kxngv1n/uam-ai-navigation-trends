# tools

다른 주제의 계량서지 분석에도 쓸 수 있게 일반화한 스크립트 두 개다. Python 3만 있으면 되고 추가 설치는 없다.

## find_ai_gap.py

SciVal 토픽 표(약 5만 행)를 로컬에서 걸러 연구 후보를 찾는다. 표 전체를 AI에게 읽히면 토큰이 많이 들고 열을 잘못 읽는 일이 생긴다(Publication share를 FWCI로 읽은 적이 있다). 그래서 CSV를 로컬에서 거르고 상위 결과만 본다.

준비: SciVal에서 직접 내려받아 `data/`에 넣는다.

1. `OSTP_AI_Topics_byProminence.csv`: 기본 Research Area "US OSTP: Artificial Intelligence" › Topics › All Topics › 기간 2021–2025 › CSV
2. `Inha_AllTopics_raw.csv` (선택): Institutions › 기관 › Topics › All Topics(분야 필터 해제) › CSV. 있으면 기관 편수와 FWCI 열이 붙는다.

```bash
# 최상위 토픽인데 AI 비중이 낮고 빠르게 느는 곳
python3 find_ai_gap.py --min-prom 99 --max-share 4 --min-growth 60
# 기관이 잘하는데 AI가 비어 있는 곳
python3 find_ai_gap.py --min-inha 5 --min-inha-fwci 1.5 --max-share 8 --sort inha_fwci
# 키워드로
python3 find_ai_gap.py --include "aviation|navigation|GNSS" --min-prom 95
python3 find_ai_gap.py --help
```

`growth`는 토픽 안 AI 비중의 증감이고 논문 수 증가율이 아니다. `inha`는 기관의 토픽 전체 편수이고 AI 논문만 센 값이 아니다. 생명·의료·재난·에너지 분야를 빼는 기본 필터(`PRESET_EXCLUDE`)는 `--no-preset`으로 끈다.

## check_numbers.py

원고의 숫자를 수치 점검표와 대조한다. 본문에 쓰는 숫자는 모두 점검표에 출처와 확인 상태(✅/🔍)를 붙여 한 줄씩 등록하고, 원고를 고칠 때마다 이 스크립트를 돌린다.

```bash
python3 check_numbers.py 원고_예시.txt 수치점검표_예시.csv
# PDF로 확인할 때
pdftotext report.pdf report.txt && python3 check_numbers.py report.txt 수치점검표.csv
```

| 출력 | 뜻 | 할 일 |
|---|---|---|
| 미등록 | 원고에는 있는데 점검표에 없는 숫자 | AI가 새로 만든 숫자일 수 있다. 출처를 찾거나 뺀다 |
| 미확인 | 점검표에서 ✅가 아닌 숫자 | 원본 화면이나 파일로 다시 확인한다 |
| 사라짐 | 점검표에는 있는데 원고에 없는 숫자 | 값이 바뀌었거나 문장이 지워졌다 |

예시 파일에는 일부러 넣은 문제(점검표에 없는 69편과 1.24, 확인 안 된 38.9%, 원고에 없는 3건)가 있어서 세 종류가 모두 잡힌다. CI가 이 예시를 매번 돌린다.

이 연구에서 실제로 쓴 원본은 HTML 원고용인 [analysis/check_poster_numbers.py](../analysis/check_poster_numbers.py)이고, 이 폴더의 것은 어떤 텍스트 원고에도 쓰도록 일반화한 버전이다.
