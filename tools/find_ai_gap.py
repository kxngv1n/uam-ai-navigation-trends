#!/usr/bin/env python3
"""SciVal 토픽 표를 조건에 따라 선별한다.

Research Area의 토픽 표(약 5만 2천 행)를 로컬에서 처리하고 상위 결과만 출력한다.

입력(기본 경로: tools/data/)
  OSTP_AI_Topics_byProminence.csv   US OSTP: Artificial Intelligence의 토픽 표(2021-2025)
      ai      토픽에 속한 AI 논문 수(Scholarly Output)
      share   토픽에서 AI 논문이 차지하는 비중, %(Publication share)
      growth  AI 비중의 증감, %(Publication Share growth). 논문 수 증가율이 아니다.
      fwci    AI 논문의 FWCI
      prom    Prominence 백분위
  Inha_AllTopics_raw.csv            기관의 전체 토픽 표(선택)
      inha, inha_fwci  기관의 토픽 전체 논문 수와 FWCI. AI 논문만 집계한 값이 아니다.

사용 예
  # 주목도가 높고 AI 비중이 낮으며 빠르게 증가하는 토픽
  python3 tools/find_ai_gap.py --min-prom 99.3 --max-share 4 --min-growth 60

  # 기관의 실적은 있으나 AI 비중이 낮은 토픽
  python3 tools/find_ai_gap.py --min-inha 5 --min-inha-fwci 1.5 --max-share 8 --sort inha_fwci

  # 키워드 검색(정규식, 대소문자 구분 없음)
  python3 tools/find_ai_gap.py --include "ship|maritime|port" --min-prom 95

  # 지정한 토픽만 출력
  python3 tools/find_ai_gap.py --ids T.8329 T.2841 T.1131

  # 결과를 CSV로 저장
  python3 tools/find_ai_gap.py --max-share 5 --out /tmp/result.csv
"""
import argparse
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DIR = os.path.join(HERE, "data")

# 기본 제외 분야: 생명·의료, 재난·환경, 에너지, 반도체, 교육. --no-preset으로 해제한다.
PRESET_EXCLUDE = (
    r"bio|gene|genom|protein|cell|cancer|tumor|disease|patient|clinic|medic|health|hospital|surg|"
    r"drug|pharma|therap|diagnos|cardi|heart|stroke|brain|neur|alzheimer|parkinson|diabet|obes|"
    r"nutri|food|crop|plant|agri|soil|animal|livestock|virus|bacteri|microb|antibiot|vaccine|immun|"
    r"tissue|bone|dental|skin|enzyme|DNA|RNA|peptide|COVID|spine|fibrosis|pulmonary|lung|kidney|liver|"
    r"forest|wildfire|fire|flood|drought|earthquake|seismic|landslide|heat wave|air pollut|aerosol|PM2|"
    r"energy|power system|grid|solar|photovolt|wind|battery|lithium|hydrogen|electroly|water splitting|"
    r"semiconductor|transistor|wafer|digital twin|education|student|learning analytics|mental|depress|"
    r"microplastic|plastic|PFAS|perfluoro|biosensor|blood-brain|heat island|"
    r"catalys|carbon dioxide|CO2|oxygen reduction|oxygen evolution"  # 촉매
)


def num(s, cast=float):
    try:
        return cast(str(s).replace(",", "").strip())
    except (ValueError, TypeError):
        return None


def load_scival_table(path):
    """SciVal 내려받기 파일을 읽는다. 머리글은 메타데이터 행 다음의 'Topic,Topic Number,...' 행이다."""
    with open(path, encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    start = next(i for i, r in enumerate(rows) if r and r[0] == "Topic" and len(r) > 1 and r[1] == "Topic Number")
    out = {}
    for r in rows[start + 1:]:
        if len(r) < 6 or not r[1].startswith("T."):
            continue
        out[r[1]] = {
            "id": r[1],
            "name": r[0],
            "so": num(r[2], int),
            "share": num(r[3]),
            "growth": num(r[4]),
            "fwci": num(r[5]),
            "prom": num(r[-1]),
        }
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", default=DEFAULT_DIR)
    ap.add_argument("--ids", nargs="+", help="지정한 토픽 ID만 출력(다른 조건은 무시)")
    ap.add_argument("--min-ai", type=int, default=30, help="AI 논문 수의 최솟값(기본 30)")
    ap.add_argument("--max-ai", type=int)
    ap.add_argument("--min-share", type=float, help="AI 비중(%%)의 최솟값")
    ap.add_argument("--max-share", type=float, help="AI 비중(%%)의 최댓값")
    ap.add_argument("--min-growth", type=float, help="AI 비중 증감(%%)의 최솟값")
    ap.add_argument("--max-growth", type=float, help="AI 비중 증감(%%)의 최댓값(음수이면 AI 비중이 줄어드는 토픽)")
    ap.add_argument("--min-id", type=int, help="토픽 번호의 최솟값(번호가 클수록 최근에 생성된 토픽)")
    ap.add_argument("--min-fwci", type=float, help="AI 논문 FWCI의 최솟값")
    ap.add_argument("--min-prom", type=float, default=95, help="Prominence의 최솟값(기본 95)")
    ap.add_argument("--min-inha", type=int, help="기관의 토픽 논문 수 최솟값")
    ap.add_argument("--min-inha-fwci", type=float, help="기관의 토픽 FWCI 최솟값")
    ap.add_argument("--include", help="토픽 이름에 포함할 정규식")
    ap.add_argument("--exclude", help="토픽 이름에서 제외할 정규식(기본 제외 분야에 추가)")
    ap.add_argument("--no-preset", action="store_true", help="기본 제외 분야를 적용하지 않음")
    ap.add_argument("--sort", default="growth",
                    choices=["growth", "growth_asc", "share", "ai", "fwci", "prom", "inha", "inha_fwci"],
                    help="정렬 기준(share는 오름차순, 나머지는 내림차순)")
    ap.add_argument("--limit", type=int, default=40)
    ap.add_argument("--out", help="결과 CSV 저장 경로")
    a = ap.parse_args()

    ai_path = os.path.join(a.data_dir, "OSTP_AI_Topics_byProminence.csv")
    inha_path = os.path.join(a.data_dir, "Inha_AllTopics_raw.csv")
    ai = load_scival_table(ai_path)
    inha = load_scival_table(inha_path) if os.path.exists(inha_path) else {}

    rows = []
    for tid, d in ai.items():
        i = inha.get(tid)
        d = dict(d, inha=(i["so"] if i else 0), inha_fwci=(i["fwci"] if i else None))
        rows.append(d)

    if a.ids:
        want = set(a.ids)
        rows = [d for d in rows if d["id"] in want]
        missing = want - {d["id"] for d in rows}
        if missing:
            print("토픽 표에 없는 ID:", ", ".join(sorted(missing)), file=sys.stderr)
    else:
        inc = re.compile(a.include, re.I) if a.include else None
        excl_parts = ([] if a.no_preset else [PRESET_EXCLUDE]) + ([a.exclude] if a.exclude else [])
        exc = re.compile("|".join(excl_parts), re.I) if excl_parts else None

        def ok(d):
            checks = [
                (a.min_ai, d["so"], lambda v, t: v >= t),
                (a.max_ai, d["so"], lambda v, t: v <= t),
                (a.min_share, d["share"], lambda v, t: v >= t),
                (a.max_share, d["share"], lambda v, t: v <= t),
                (a.min_growth, d["growth"], lambda v, t: v >= t),
                (a.max_growth, d["growth"], lambda v, t: v <= t),
                (a.min_id, int(d["id"][2:]), lambda v, t: v >= t),
                (a.min_fwci, d["fwci"], lambda v, t: v >= t),
                (a.min_prom, d["prom"], lambda v, t: v >= t),
                (a.min_inha, d["inha"], lambda v, t: v >= t),
                (a.min_inha_fwci, d["inha_fwci"], lambda v, t: v >= t),
            ]
            for thr, val, cmp in checks:
                if thr is None:
                    continue
                if val is None or not cmp(val, thr):
                    return False
            if inc and not inc.search(d["name"]):
                return False
            if exc and exc.search(d["name"]):
                return False
            return True

        rows = [d for d in rows if ok(d)]

    key = a.sort
    if key == "growth_asc":
        rows.sort(key=lambda d: (d["growth"] is None, d["growth"] or 0))
    else:
        rows.sort(key=lambda d: (d[key] is None, d[key] if key == "share" else -(d[key] or 0)))
    total = len(rows)
    rows = rows[: a.limit] if not a.ids else rows

    def fmt(v, spec):
        return format(v, spec) if v is not None else "-"

    print(f"조건에 맞는 토픽 {total}개 (상위 {len(rows)}개 표시, 정렬: {key})")
    print("  growth: 토픽 내 AI 비중의 증감(논문 수 증가율이 아님), inha: 기관의 토픽 전체 논문 수(AI 논문만 집계한 값이 아님)")
    print(f"{'ID':8} {'AI편':>5} {'AI비중%':>7} {'비중증감%':>8} {'FWCI':>5} {'Prom':>6} {'인하':>4} {'인하F':>5}  토픽")
    for d in rows:
        print(f"{d['id']:8} {fmt(d['so'],'5d')} {fmt(d['share'],'7.1f')} {fmt(d['growth'],'8.0f')} "
              f"{fmt(d['fwci'],'5.2f')} {fmt(d['prom'],'6.2f')} {d['inha']:>4} {fmt(d['inha_fwci'],'5.2f')}  {d['name'][:70]}")

    if a.out:
        with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=["id", "name", "so", "share", "growth", "fwci", "prom", "inha", "inha_fwci"])
            w.writeheader()
            w.writerows(rows)
        print(f"저장: {a.out}")


if __name__ == "__main__":
    main()
