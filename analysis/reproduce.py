#!/usr/bin/env python3
"""공개 자료만으로 계산할 수 있는 수치를 다시 계산한다.

사용
  python3 analysis/reproduce.py            계산 결과를 출력한다.
  python3 analysis/reproduce.py --check    README와 검증 보고서에 사용한 값과 대조한다.
                                           일치하지 않는 값이 있으면 종료 코드 1을 반환한다.

입력
  data/nav-ai-168-relevance-labels.csv     항법 AI 168편의 관련성 판정표
  SCREEN_VALUES                            수치 점검표에 기록된 SciVal 화면값(2026-11-18 기준)

논문별 FWCI와 국가 정보는 SciVal 원본 자료에만 있으므로 이 스크립트의 범위에 포함하지 않는다.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABELS = ROOT / "data" / "nav-ai-168-relevance-labels.csv"

COVER = "학회 논문집 표지 항목"
RELEVANT = "관련"
PARTIAL = "부분 관련"
IRRELEVANT = "비해당"
YEARS = ["2021", "2022", "2023", "2024", "2025"]

# 비율 계산의 입력으로 사용하는 SciVal 화면값
SCREEN_VALUES = {
    "UAM 항법 논문 수(AI 조건 없음)": {"2021": 76, "2025": 404},
    "UAM 교란 논문 수": {"2024": 25, "2025": 71},
    "FWCI 중앙값": {"UAM 교란 × AI": 1.35, "UAM 교란": 0.47, "GNSS 교란 × AI": 0.78, "GNSS 교란": 0.56},
    "국제 협력": {
        "세계 논문 수": 31, "세계 평균 FWCI": 2.62,
        "한국 논문 수": 7, "한국 평균 FWCI": 3.18,
        "고인용 논문의 FWCI": 16.91,
    },
}


def load_labels():
    with open(LABELS, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def growth(rows):
    """2021년 대비 2025년 논문 수의 배수."""
    by_year = Counter(r["연도"] for r in rows)
    return by_year["2025"] / by_year["2021"]


def compute(rows):
    papers = [r for r in rows if r["최종판정"] != COVER]
    relevant = [r for r in papers if r["최종판정"] == RELEVANT]
    with_partial = [r for r in papers if r["최종판정"] in (RELEVANT, PARTIAL)]
    count = Counter(r["최종판정"] for r in rows)
    by_year = Counter(r["연도"] for r in rows)
    journal = Counter(r["연도"] for r in rows if r["유형"] in ("Article", "Review"))

    nav = SCREEN_VALUES["UAM 항법 논문 수(AI 조건 없음)"]
    jam = SCREEN_VALUES["UAM 교란 논문 수"]
    fwci = SCREEN_VALUES["FWCI 중앙값"]
    intl = SCREEN_VALUES["국제 협력"]

    def without_top(n, mean):
        return (mean * n - intl["고인용 논문의 FWCI"]) / (n - 1)

    # (항목, 계산값, 소수 자릿수, 문서에 사용한 값)
    return [
        ("항법 AI 논문 수", len(rows), 0, 168),
        ("표지 항목을 제외한 논문 수", len(papers), 0, 161),
        ("관련 논문 수", count[RELEVANT], 0, 91),
        ("부분 관련 논문 수", count[PARTIAL], 0, 34),
        ("비해당 논문 수", count[IRRELEVANT], 0, 36),
        ("관련 비율(%)", 100 * len(relevant) / len(papers), 1, 56.5),
        ("관련과 부분 관련 비율(%)", 100 * len(with_partial) / len(papers), 1, 77.6),
        ("초록으로 다시 판정한 논문 수", sum(r["초록확인"] == "Y" for r in rows), 0, 68),
        ("증가 배수: 검색 집합 168편", growth(rows), 1, 7.7),
        ("증가 배수: 표지 제외 161편", growth(papers), 1, 7.1),
        ("증가 배수: 부분 관련 포함 125편", growth(with_partial), 1, 5.8),
        ("증가 배수: 관련 91편", growth(relevant), 1, 5.7),
        ("2024–2025년 비중(%)", 100 * (by_year["2024"] + by_year["2025"]) / len(rows), 1, 72.6),
        ("학술지 비중 2021년(%)", 100 * journal["2021"] / by_year["2021"], 0, 11),
        ("학술지 비중 2025년(%)", 100 * journal["2025"] / by_year["2025"], 0, 45),
        ("증가 배수: UAM 항법 전체", nav["2025"] / nav["2021"], 1, 5.3),
        ("AI 비중 2021년(%)", 100 * by_year["2021"] / nav["2021"], 1, 11.8),
        ("AI 비중 2025년(%)", 100 * by_year["2025"] / nav["2025"], 1, 17.1),
        ("UAM 교란 연구의 2025년 증가 배수", jam["2025"] / jam["2024"], 1, 2.8),
        ("FWCI 중앙값의 비: UAM 교란", fwci["UAM 교란 × AI"] / fwci["UAM 교란"], 1, 2.9),
        ("FWCI 중앙값의 비: GNSS 교란", fwci["GNSS 교란 × AI"] / fwci["GNSS 교란"], 1, 1.4),
        ("국제 협력 비율: 세계(%)", 100 * intl["세계 논문 수"] / len(papers), 1, 19.3),
        ("고인용 1편 제외 국제 협력 FWCI: 한국", without_top(intl["한국 논문 수"], intl["한국 평균 FWCI"]), 2, 0.89),
        ("고인용 1편 제외 국제 협력 FWCI: 세계", without_top(intl["세계 논문 수"], intl["세계 평균 FWCI"]), 2, 2.14),
    ]


def main():
    check = "--check" in sys.argv[1:]
    rows = load_labels()
    results = compute(rows)

    failed = 0
    for name, value, digits, expected in results:
        shown = f"{value:.{digits}f}"
        ok = shown == f"{expected:.{digits}f}"
        failed += not ok
        mark = "" if not check else ("  일치" if ok else f"  불일치(문서 {expected})")
        print(f"{shown:>8}  {name}{mark}")

    print("\n연도별 관련 비율(표지 항목 제외)")
    papers = [r for r in rows if r["최종판정"] != COVER]
    for y in YEARS:
        n = sum(r["연도"] == y for r in papers)
        k = sum(r["연도"] == y and r["최종판정"] == RELEVANT for r in papers)
        print(f"  {y}  {k:>2}/{n:<2}  {100 * k / n:.0f}%")

    if check:
        print(f"\n대조한 항목 {len(results)}개, 불일치 {failed}개")
        sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
