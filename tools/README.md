# 도구 2개

파이썬 3만 있으면 돼요(추가 설치 없음). Claude Code에게 "도구/README.md 읽고 이걸로 해 줘"라고 해도 돼요.

## 1. `find_ai_gap.py` — AI 토픽 5만 개를 로컬에서 걸러 주제 후보 찾기
SciVal 토픽 표를 AI에게 통째로 읽히면 토큰이 많이 들고 열을 잘못 읽어요(우리는 Publication share를 FWCI로 읽은 적이 있어요). 그래서 CSV를 로컬에서 걸러 상위 결과만 보게 만든 스크립트예요.

**준비 (SciVal에서 직접 export, `data/` 폴더에 넣기)**
1. `OSTP_AI_Topics_byProminence.csv`: SciVal 기본 Research Area **"US OSTP: Artificial Intelligence"** › Topics › All Topics › 기간 2021–2025 › CSV export → 파일 이름을 이렇게 바꿔요.
2. `Inha_AllTopics_raw.csv` (선택): Institutions › 인하대학교 › Topics › All Topics(분야 필터 끄기) › CSV export. 있으면 인하대 편수·FWCI 열이 붙어요.

**예시**
```bash
# AI 공백: 최상위 토픽인데 AI 비중이 낮고 빠르게 느는 곳
python3 find_ai_gap.py --min-prom 99 --max-share 4 --min-growth 60
# 우리 학교가 잘하는데 AI가 비어 있는 곳
python3 find_ai_gap.py --min-inha 5 --min-inha-fwci 1.5 --max-share 8 --sort inha_fwci
# 키워드로
python3 find_ai_gap.py --include "aviation|navigation|GNSS" --min-prom 95
# 옵션 전체
python3 find_ai_gap.py --help
```
- `growth`는 **토픽 안 AI 비중의 증감**이에요. 논문 수 증가율이 아니에요.
- `inha`는 인하대의 토픽 전체 편수예요. AI 논문만 센 값이 아니에요.
- 기본으로 생명·의료·재난·에너지 등을 빼는 필터(`PRESET_EXCLUDE`)가 켜져 있어요. 우리 팀 취향이니 스크립트 위쪽에서 고치거나 `--no-preset`으로 끄세요.

## 2. `check_numbers.py` — 원고 숫자를 수치점검표와 자동 대조
포스터에 들어가는 숫자는 전부 `수치점검표.csv`에 한 줄씩 등록하고(출처 + ✅/🔍), 원고를 고칠 때마다 이 스크립트를 돌려요.
```bash
python3 check_numbers.py 원고_예시.txt 수치점검표_예시.csv
# 최종 PDF로 확인할 때
pdftotext 포스터.pdf 원고.txt && python3 check_numbers.py 원고.txt 수치점검표.csv
```
출력
- **미등록**: 원고에는 있는데 점검표에 없는 숫자 → AI가 새로 만들어 낸 숫자일 수 있어요. 출처를 찾거나 빼요.
- **미확인**: 점검표에서 ✅가 아닌 숫자 → SciVal 화면으로 다시 확인해요.
- **사라짐**: 점검표에는 있는데 원고에 없는 숫자 → 값이 바뀌었거나 문장이 지워졌어요.

예시 파일을 돌리면 일부러 넣은 문제(점검표에 없는 69편·1.24, ⚠️ 상태 38.9%, 원고에 없는 3건)가 잡히는 걸 볼 수 있어요.

> 우리 팀이 실제로 쓴 원본(아티팩트 HTML 전용)은 `analysis/check_poster_numbers.py`예요. 이 폴더의 것은 아무 텍스트 원고에나 쓰도록 일반화한 버전이에요.
