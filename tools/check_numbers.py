#!/usr/bin/env python3
"""원고에 사용한 숫자를 수치 점검표(CSV)와 대조한다.

사용
  python3 tools/check_numbers.py <원고 파일> <수치 점검표.csv>

입력
  원고 파일    .txt, .md, .html을 지원한다. HTML 태그는 제거한다.
               PDF는 `pdftotext report.pdf report.txt`로 변환한 뒤 사용한다.
  수치 점검표  value, keyword, source, status 열을 사용한다.
      value    원고에 표기한 값(예: 7.7배, 168편, 0.70, 38.9%)
      keyword  같은 값이 여러 번 나올 때 구분하는 인접 단어. 없으면 비워 둔다.
      source   SciVal 화면 위치 또는 원본 파일과 시트
      status   ✅ 원본에서 확인, 🔍 미확인, ⚠️ 표현 주의

출력
  미등록  원고에는 있으나 점검표에 없는 숫자
  미확인  점검표에서 ✅ 상태가 아닌 숫자
  사라짐  점검표에는 있으나 원고에서 찾지 못한 숫자

검사 대상은 소수, 단위(%, %p, 배, 위)가 붙은 숫자, 두 자리 이상의 정수, "0편"이다.
연도(20xx)와 그림, 표, 절의 번호는 제외한다.
"""
import csv, html, re, sys

def load_text(path):
    t = open(path, encoding='utf-8-sig').read()
    if path.lower().endswith(('.html', '.htm')):
        t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S | re.I)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'\s+', ' ', t)

def targets(t):
    for m in re.finditer(r'(?<![\w.\-])(\d[\d,]*(?:\.\d+)?)(%p|%|배|편|건|위)?', t):
        v, unit = m.group(1).rstrip(','), m.group(2) or ''
        pre = t[max(0, m.start() - 4):m.start()]
        if re.search(r'(그림 |표 |▶ |\[)$', pre) or re.match(r'\d-\d', t[m.start():m.start() + 3]):
            continue
        if re.fullmatch(r'20[0-3]\d', v) or re.match(r'-\d\d', t[m.end():m.end() + 3]):
            continue
        if not ('.' in v or unit in ('%', '%p', '배', '위') or len(v.replace(',', '')) >= 2 or (v == '0' and unit == '편')):
            continue
        yield v + unit, v, t[max(0, m.start() - 40):m.end() + 40]

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    t = load_text(sys.argv[1])
    rows = list(csv.DictReader(open(sys.argv[2], encoding='utf-8-sig')))
    found = [False] * len(rows)
    unlisted, flagged = [], {}
    for raw, bare, ctx in targets(t):
        hits = [i for i, r in enumerate(rows)
                if r['value'].strip() in (raw, bare, raw.rstrip('편건위배'))
                and (not r.get('keyword') or r['keyword'] in ctx)]
        if not hits:
            unlisted.append((raw, ctx)); continue
        for i in hits:
            found[i] = True
            st = rows[i].get('status', '')
            if '✅' not in st:
                flagged[(raw, rows[i].get('source', ''))] = st
    print(f'== 미등록 {len(unlisted)}건 ==')
    for raw, ctx in unlisted:
        print(f'  {raw:>8} | …{ctx}…')
    print(f'\n== 미확인 {len(flagged)}건 ==')
    for (raw, src), st in flagged.items():
        print(f'  {raw:>8} | {src} | {st}')
    miss = [r for r, f in zip(rows, found) if not f]
    print(f'\n== 사라짐 {len(miss)}건 ==')
    for r in miss:
        print(f"  {r['value']:>8} | {r.get('keyword') or '-'} | {r.get('source', '')}")

if __name__ == '__main__':
    main()
