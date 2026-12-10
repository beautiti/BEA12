#!/usr/bin/env python3
"""Let the raw data speak on the two regime partitions found in the sources (no choice between them):
  P_R = stage1 PARAMS R1–R9 (K, N_A as written there, labelled 'הגדרת המשתמש')   P_S = structural_breaks S1–S11
From the RAW xlsx only (date, Q..y, Abc), per partition and per regime:
  M1  k <= x_k <= N_A-6+k   (x = sorted Q..y)          M3  1 <= C <= K
  M4  type I (K = N_A): C not in x ; type II (K < N_A): smallest k with C <= x_k in every record (06 §5.5 states k per regime)
  transitions whose 'inside one regime' status differs between P_R and P_S (these feed V033/V035/V037 -> E11, E17)
Also E10 (06 §14: 'x6 holes come from M4' is wrong): from raw S11 records (= R9 records): observed ranges/holes of x_k,
  and whether x=(1,2,3,4,7,12), C=1 lies inside the observed ranges (except the x6 hole 12) and satisfies M4 (C <= x4).
usage: partition_test.py <jspreadsheet.xlsx> <stage1_sec2_params.py> <structural_breaks_results.json>"""
import sys, ast, json, datetime as dt, openpyxl
xl, p1, sb = sys.argv[1:4]
ws = openpyxl.load_workbook(xl, read_only=True, data_only=True).worksheets[0]
R = []
for r in ws.iter_rows(min_row=2, values_only=True):
    d = r[1]; d = d.date() if isinstance(d, dt.datetime) else dt.datetime.strptime(str(d).strip(), '%d/%m/%Y').date()
    v = [int(str(x).strip()) for x in r[2:9]]; R.append((d, tuple(sorted(v[:6])), v[6]))
R.sort()
PAR = next(ast.literal_eval(n.value) for n in ast.parse(open(p1, encoding='utf-8').read()).body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'PARAMS')
SEG = json.load(open(sb, encoding='utf-8'))['base_segments']
PR = [(k, dt.date.fromisoformat(a), dt.date.fromisoformat(b), K, NA) for k, (a, b, K, NA, _, _) in PAR.items()]
PS = [(f'S{i}', dt.date.fromisoformat(s['start']), dt.date.fromisoformat(s['end']), s['K'], s['N_A']) for i, s in enumerate(SEG, 1)]
def lab(P, d): return next(p for p in P if p[1] <= d <= p[2])
for name, P in (('P_R (stage1 R1–R9)', PR), ('P_S (structural_breaks S1–S11)', PS)):
    print(f'== {name}')
    for p in P:
        rs = [x for x in R if p[1] <= x[0] <= p[2]]; K, NA = p[3], p[4]
        m1 = sum(all(k + 1 <= x[k] <= NA - 6 + k + 1 for k in range(6)) for _, x, _ in rs)
        m3 = sum(1 <= c <= K for _, _, c in rs)
        if K == NA: m4 = f'type I: records with C in x = {sum(c in x for _, x, c in rs)}'
        else:
            kk = next((k + 1 for k in range(6) if all(c <= x[k] for _, x, c in rs)), None)
            m4 = f'type II: smallest k with C <= x_k in all records = {kk}'
        bad3 = [(str(d), c) for d, _, c in rs if not 1 <= c <= K][:5]
        print(f'  {p[0]:4} {str(p[1])}..{str(p[2])} n={len(rs):4} K={K:2} N_A={NA:2} | M1 {m1}/{len(rs)} | M3 {m3}/{len(rs)}{" first violations "+str(bad3) if bad3 else ""} | M4 {m4}')
diff = [(str(R[n][0]), str(R[n + 1][0])) for n in range(len(R) - 1)
        if (lab(PR, R[n][0])[0] == lab(PR, R[n + 1][0])[0]) != (lab(PS, R[n][0])[0] == lab(PS, R[n + 1][0])[0])]
print(f'== transitions whose inside-regime status differs between P_R and P_S: {len(diff)} -> {diff}')
s11 = [x for x in R if dt.date(2011, 3, 5) <= x[0]]
print(f'== E10 on raw S11 records (n={len(s11)})')
lo = [min(x[k] for _, x, _ in s11) for k in range(6)]; hi = [max(x[k] for _, x, _ in s11) for k in range(6)]
hol = [sorted(set(range(lo[k], hi[k] + 1)) - {x[k] for _, x, _ in s11}) for k in range(6)]
print('  observed ranges', list(zip(lo, hi)), 'holes', hol)
xe, ce = (1, 2, 3, 4, 7, 12), 1
print('  x=(1,2,3,4,7,12),C=1: inside observed ranges', all(lo[k] <= xe[k] <= hi[k] for k in range(6)),
      '| x6=12 is a hole', 12 in hol[5], '| M4 C<=x4', ce <= xe[3], '| C range', min(c for *_, c in s11), max(c for *_, c in s11))
