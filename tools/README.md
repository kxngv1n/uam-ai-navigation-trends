# 분석 도구

다른 주제의 계량서지 분석에도 사용할 수 있도록 일반화한 스크립트다. Python 3.9 이상에서 실행하며 추가 패키지는 필요하지 않다. 아래 명령은 저장소의 루트에서 실행한다.

## check_numbers.py

원고에 사용한 숫자를 수치 점검표와 대조한다. 본문의 숫자를 모두 점검표에 출처, 확인 상태와 함께 등록하고, 원고를 수정할 때마다 실행한다.

```bash
python3 tools/check_numbers.py tools/examples/manuscript.txt tools/examples/ledger.csv

# PDF 원고
pdftotext report.pdf report.txt
python3 tools/check_numbers.py report.txt ledger.csv
```

| 출력 | 의미 | 조치 |
|---|---|---|
| 미등록 | 원고에는 있으나 점검표에 없는 숫자 | 출처를 확인해 등록하거나 원고에서 제외한다. AI가 근거 없이 생성한 숫자일 수 있다. |
| 미확인 | 점검표의 상태가 ✅가 아닌 숫자 | 원본 화면이나 파일에서 다시 확인한다. |
| 사라짐 | 점검표에는 있으나 원고에 없는 숫자 | 값이 바뀌었는지, 문장이 삭제되었는지 확인한다. |

예시 파일에는 세 유형의 문제를 의도적으로 넣었다. 점검표에 없는 69편과 1.24, 확인되지 않은 38.9%, 원고에 없는 3건이 각각 보고되어야 하며, CI에서 이 결과를 확인한다.

## find_ai_gap.py

SciVal의 토픽 표(약 5만 2천 행)를 조건에 따라 선별해 연구 주제의 후보를 찾는다. 표 전체를 언어 모델에 입력하면 비용이 크고 열을 잘못 읽을 수 있으므로, 로컬에서 선별한 결과만 검토하도록 설계했다.

```bash
# 주목도가 높고 AI 비중이 낮으며 빠르게 증가하는 토픽
python3 tools/find_ai_gap.py --min-prom 99 --max-share 4 --min-growth 60

# 기관의 실적은 있으나 AI 비중이 낮은 토픽
python3 tools/find_ai_gap.py --min-inha 5 --min-inha-fwci 1.5 --max-share 8 --sort inha_fwci

# 키워드 검색
python3 tools/find_ai_gap.py --include "aviation|navigation|GNSS" --min-prom 95
```

입력 자료는 [`tools/data/`](data/README.md)의 안내에 따라 SciVal에서 직접 내려받는다. 결과를 해석할 때는 다음 두 가지에 유의한다.

- `growth`는 토픽 내 AI 비중의 증감이며 논문 수의 증가율이 아니다.
- `inha`는 기관의 토픽 전체 논문 수이며 AI 논문만 집계한 값이 아니다.

생명·의료, 재난·환경, 에너지, 반도체, 교육 분야는 기본값으로 제외한다. `--no-preset`을 지정하면 모든 분야를 포함한다.
