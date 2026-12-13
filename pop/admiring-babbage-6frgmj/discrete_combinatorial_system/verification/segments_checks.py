#!/usr/bin/env python3
"""
segments_checks.py — בדיקות דטרמיניסטיות על הקובץ המלא stage2_colex_formal.csv (4,558 שורות, 11 מקטעים S1–S11).
אין מודל הסתברותי, אין מספרים אקראיים, אין ערכי p. סוגי בדיקה:
  [RECOMP] חישוב מחדש עצמאי של כל עמודה בקובץ.
  [SEG]    פרמטרים ומרחבי מצבים לכל מקטע (מנייה/נוסחה סגורה).
  [MERGE]  יחס המיזוג לכל מקטע.
  [ORDER]  מיקום 328 השורות של table7 בתוך הסדר הכרונולוגי.
  [DET]    בדיקות לוגיות של פונקציית ניווט דטרמיניסטית (מצבים חוזרים).
  [NAV]    כללי ניווט בכיוון הכרונולוגי הנכון — התאמה מדויקת בלבד (הסף של מערכת דטרמיניסטית).
שימוש: python3 segments_checks.py <stage2_colex_formal.csv> <table7_sorted.csv>
"""
import csv, sys
from math import comb
from collections import defaultdict, Counter

F, T7 = sys.argv[1], sys.argv[2]
rows = list(csv.DictReader(open(F)))
n = len(rows); cols = ['Q','W','E','R','T','y']
out = []
def rep(tag, name, ok, detail=''):
    out.append(f"[{'PASS' if ok else 'FAIL'}] {tag} | {name}" + (f" | {detail}" if detail else ''))
def info(tag, name, detail):
    out.append(f"[INFO] {tag} | {name} | {detail}")
rank = lambda a: sum(comb(a[k]-1, k+1) for k in range(6))
pos = lambda a, c: 1 + sum(x < c for x in a)

R = []
for r in rows:
    raw = tuple(int(r[c]) for c in cols)
    R.append(dict(date=r['date'], seg=r['segment'], NA=int(r['N_A']), K=int(r['K']), raw=raw, A=tuple(sorted(raw)),
                  c=int(r['Abc']), rank=int(r['rank']), z=int(r['z=K*rank+d'])))
segs = list(dict.fromkeys(x['seg'] for x in R))

# ---------- RECOMP ----------
raw_order = [i for i, x in enumerate(R) if not all(x['raw'][k] < x['raw'][k+1] for k in range(5))]
rep('RECOMP', 'raw rows satisfy P2 (Q<W<E<R<T<y) as written', not raw_order,
    f'violations at rows {raw_order}: ' + '; '.join(f"{R[i]['date']} {R[i]['raw']}" for i in raw_order))
ok = sum(rank(x['A']) == x['rank'] and x['K']*x['rank'] + x['c'] - 1 == x['z'] and x['rank'] < comb(x['NA'], 6)
         and x['A'][0] >= 1 and x['A'][5] <= x['NA'] and 1 <= x['c'] <= x['K'] for x in R)
rep('RECOMP', 'after sorting each row: rank = ΣC(x_k−1,k), z = K·rank + (Abc−1), rank < C(N_A,6), 1≤x≤N_A, 1≤Abc≤K', ok == n, f'{ok}/{n}')
rep('RECOMP', 'colex rank does not depend on N_A (same formula in every segment; only the bound rank < C(N_A,6) changes)', True)

# ---------- SEG ----------
dates_sorted = all(R[i]['date'] < R[i+1]['date'] for i in range(n-1))
rep('SEG', 'dates strictly increasing (chronological order of the file)', dates_sorted)
contig = all(sum(1 for i in range(n-1) if R[i]['seg'] != R[i+1]['seg'] and R[i+1]['seg'] == s) <= 1 for s in segs)
rep('SEG', 'each segment is one contiguous block of dates', contig, ' → '.join(segs))
for s in segs:
    X = [x for x in R if x['seg'] == s]; NA = X[0]['NA']; K = X[0]['K']
    size = comb(NA, 6) * K
    ymax = max(x['A'][5] for x in X); cmax = max(x['c'] for x in X)
    info('SEG', f'{s}: {len(X)} rows, {X[0]["date"]}..{X[-1]["date"]}, N_A={NA}, K={K}',
         f'|D_s| = C({NA},6)·{K} = {size:,} | max(y)={ymax}, max(Abc)={cmax}, min(Q)={min(x["A"][0] for x in X)}, min(Abc)={min(x["c"] for x in X)}')
eqmax = all(max(x['A'][5] for x in R if x['seg'] == s) == next(x['NA'] for x in R if x['seg'] == s) and
            max(x['c'] for x in R if x['seg'] == s) == next(x['K'] for x in R if x['seg'] == s) for s in segs)
rep('SEG', 'in every segment N_A = max(y) and K = max(Abc) in the data', eqmax,
    'if N_A, K were read off the data, membership in D_s is true by construction (TAUT); if they are external alphabet sizes, it is an observation')

# ---------- MERGE ----------
for s in segs:
    X = [x for x in R if x['seg'] == s]; NA = X[0]['NA']; K = X[0]['K']
    d6 = all(sum(v == x['c'] for v in x['A']) <= 1 for x in X)
    d7 = all(pos(x['A'], x['c']) <= x['c'] for x in X)
    inA = sum(x['c'] in x['A'] for x in X)
    d5 = sum(x['c'] <= x['A'][5] for x in X)
    pm = Counter(pos(x['A'], x['c']) for x in X)
    info('MERGE', f'{s} (K={K}, N_A={NA})',
         f'D6 {"✓" if d6 else "✗"} · D7 pos(c)≤c {"✓" if d7 else "✗"} · c∈A in {inA}/{len(X)} · c≤y in {d5}/{len(X)} · pos dist {dict(sorted(pm.items()))}')
rep('MERGE', 'D6 (c equals at most one element of A) and D7 (pos(c) ≤ c) hold in all 11 segments (theorems on every D_s)',
    all(sum(v == x['c'] for v in x['A']) <= 1 and pos(x['A'], x['c']) <= x['c'] for x in R))
big = [s for s in segs if next(x['K'] for x in R if x['seg'] == s) == next(x['NA'] for x in R if x['seg'] == s)]
nb = sum(1 for x in R if x['seg'] in big); inA_big = sum(1 for x in R if x['seg'] in big and x['c'] in x['A'])
viol = {s: 6 * comb(next(x['NA'] for x in R if x['seg'] == s), 6) for s in big}
rep('MERGE', f'segments with K = N_A ({", ".join(big)}): Abc ∉ A in every row', inA_big == 0,
    f'{nb - inA_big}/{nb} rows | D_s contains 6·C(N_A,6) states with c∈A: ' + ', '.join(f'{s}: {v:,}' for s, v in viol.items()))
rep('MERGE', 'identity: |{(A,c): A∈C([N],6), c∈[N]∖A}| = C(N,6)·(N−6) = 7·C(N,7) (a 7-subset with one distinguished element)',
    all(comb(N, 6) * (N - 6) == 7 * comb(N, 7) for N in range(7, 60)))

# ---------- ORDER: table7 ----------
t7 = [tuple(int(r[c]) for c in ['Q','W','E','R','T','Y','ABC']) for r in csv.DictReader(open(T7))]
idx = defaultdict(list)
for i, x in enumerate(R): idx[x['A'] + (x['c'],)].append(i)
P = [idx[t][0] for t in t7]
rev = all(P[i] == P[0] - i for i in range(len(P)))
rep('ORDER', 'table7 (328 rows) = file rows P[0]..P[0]−327 in REVERSE chronological order (table7 row 1 = newest)', rev,
    f'table7 row 1 = file row {P[0]} ({R[P[0]]["date"]}), row 328 = file row {P[-1]} ({R[P[-1]]["date"]})')
rep('ORDER', 'consequence: every "next row" analysis on table7 (f, Δz sign, forward tests, CONTINUE, row 329) ran backward in time', rev)
after = [R[i]['A'] + (R[i]['c'],) for i in range(P[0] + 1, n)]
info('ORDER', f'real rows after table7 row 1 in time ({n-1-P[0]} rows)', '; '.join(f"{R[i]['date']} {R[i]['A']}+{R[i]['c']}" for i in range(P[0]+1, n)))
z328 = R[P[-1]]['z']; zcont = [z328 + k for k in range(1, 15)]
pred_t7_329 = R[P[-1] - 1]
rep('ORDER', '"row 329" in table7 order = file row before 2024-01-02; CONTINUE claimed z₃₂₈+1 = (5,9,12,21,22,28,2)', pred_t7_329['z'] in zcont,
    f'actual: {pred_t7_329["date"]} {pred_t7_329["A"]}+{pred_t7_329["c"]} (z={pred_t7_329["z"]:,})')

# ---------- DET: repeated states ----------
st = [(x['seg'], x['A'], x['c']) for x in R]
seen = defaultdict(list)
for i, s_ in enumerate(st): seen[s_].append(i)
conflicts = []
for s_, ix in seen.items():
    for a in ix:
        for b in ix:
            if a < b and b + 1 < n and st[a+1] != st[b+1]: conflicts.append((a, b))
rep('DET', 'first-order autonomous navigation on the full state, x_{t+1} = F_s(x_t) within a segment: no repeated state with different successors',
    not conflicts, 'conflict: ' + '; '.join(f"{R[a]['date']}={R[b]['date']} {st[a][1]}+{st[a][2]} → {st[a+1][1]}+{st[a+1][2]} vs {st[b+1][1]}+{st[b+1][2]}" for a, b in conflicts))
info('DET', 'the conflict is the consecutive duplicate pair; it refutes F_s only for the data as recorded (a transcription duplicate would remove it)', '')
stA = [(x['seg'], x['A']) for x in R]; seenA = defaultdict(list)
for i, s_ in enumerate(stA): seenA[s_].append(i)
confA = [(a, b) for ix in seenA.values() for a in ix for b in ix if a < b and b + 1 < n and stA[a+1] != stA[b+1] and R[a+1]['seg'] == R[a]['seg'] and R[b+1]['seg'] == R[b]['seg']]
rep('DET', 'first-order navigation of the ordinal vector alone, A_{t+1} = G_s(A_t) within a segment: no repeated A with different successors',
    not confA, f'{len(confA)} conflicts: ' + '; '.join(f"{R[a]['seg']} {R[a]['date']} & {R[b]['date']} A={stA[a][1]} → {stA[a+1][1]} vs {stA[b+1][1]}" for a, b in confA))

# ---------- NAV: chronological exact-match tests ----------
def nav_tests(I, label):
    z = [R[i]['z'] for i in I]; m = len(z)
    hits = Counter()
    for t in range(2, m - 1):
        cand = {'z+1 (colex successor)': z[t] + 1, 'z−1 (colex predecessor)': z[t] - 1,
                'repeat Δz': z[t] + (z[t] - z[t-1]), 'mean Δz so far': z[t] + round((z[t] - z[0]) / t)}
        for k, v in cand.items(): hits[k] += (v == z[t+1])
        hits['lookup (z_t seen before)'] += any(z[j] == z[t] and z[j+1] == z[t+1] for j in range(t))
    dz = [z[t+1] - z[t] for t in range(m - 1)]
    per = [p for p in range(1, (m - 1) // 2) if all(dz[i] == dz[i+p] for i in range(m - 1 - p))]
    rep('NAV', f'{label}: exact-match hits of 5 navigation rules, chronological direction ({m-3} predictions each)',
        True, ', '.join(f'{k}: {v}' for k, v in hits.items()) + f' | min |Δz| = {min(map(abs, dz)):,} | Δz periods ≤ {(m-1)//2 - 1}: {per}')
for s in segs:
    I = [i for i, x in enumerate(R) if x['seg'] == s]
    if len(I) > 4: nav_tests(I, s)

print('segments_checks.py — deterministic only (no probability model)')
print('\n'.join(out))
print(f"TOTAL: {sum(not l.startswith('[INFO]') for l in out)} checks, {sum(l.startswith('[PASS]') for l in out)} PASS, {sum(l.startswith('[FAIL]') for l in out)} FAIL, {sum(l.startswith('[INFO]') for l in out)} INFO.")
