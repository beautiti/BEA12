#!/usr/bin/env python3
"""Independent verification FROM RAW of the step-lattice invariant factors per regime.
Input: the raw xlsx (sha256 92ef2eb4…). Regime boundaries and N_A: base_segments of structural_breaks_results.json
(a derived file — the raw xlsx has no regime column; this dependency is stated in the output).
g = (x1-1, x2-x1-1, …, x6-x5-1, N_A-x6)  (06 §6.1). Steps Δg between consecutive records inside one regime.
Invariant factors by an own Smith-normal-form routine over the integers (no external library)."""
import sys, json, datetime as dt, warnings, hashlib
warnings.filterwarnings('ignore'); import openpyxl
X, J = sys.argv[1:3]
print('sha256 raw', hashlib.sha256(open(X,'rb').read()).hexdigest())
ws = openpyxl.load_workbook(X, read_only=True, data_only=True).worksheets[0]
def pd(v):
    if isinstance(v, dt.datetime): return v.date()
    d,m,y = str(v).strip().split('/'); return dt.date(int(y),int(m),int(d))
R = sorted(({'date': pd(r[1]), 'x': sorted(int(str(v).strip()) for v in r[2:8])} for r in list(ws.iter_rows(values_only=True))[1:] if r[0] is not None), key=lambda r: r['date'])
segs = json.load(open(J, encoding='utf-8'))['base_segments']
def snf_factors(M):
    A = [row[:] for row in M]; m = len(A); n = len(A[0]) if m else 0; t = 0; out = []
    while t < min(m, n):
        piv = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, n) if A[i][j]]
        if not piv: break
        _, i, j = min(piv); A[t], A[i] = A[i], A[t]
        for row in A: row[t], row[j] = row[j], row[t]
        while True:
            changed = False
            for i in range(t+1, m):
                q = A[i][t] // A[t][t]
                if q: A[i] = [a - q*b for a, b in zip(A[i], A[t])]
                if A[i][t]: A[t], A[i] = A[i], A[t]; changed = True
            for j in range(t+1, n):
                q = A[t][j] // A[t][t]
                if q:
                    for row in A: row[j] -= q*row[t]
                if A[t][j]:
                    for row in A: row[t], row[j] = row[j], row[t]
                    changed = True
            if not changed:
                bad = [(i, j) for i in range(t+1, m) for j in range(t+1, n) if A[i][j] % A[t][t]]
                if not bad: break
                i, _ = bad[0]; A[t] = [a + b for a, b in zip(A[t], A[i])]
        out.append(abs(A[t][t])); t += 1
    return out
for k, s in enumerate(segs, 1):
    xs = [r for r in R if s['start'] <= r['date'].isoformat() <= s['end']]; NA = s['N_A']
    G = [[x[0]-1] + [x[i]-x[i-1]-1 for i in range(1,6)] + [NA-x[5]] for x in (r['x'] for r in xs)]
    D = [[b-a for a, b in zip(G[i], G[i+1])] for i in range(len(G)-1)]
    f = snf_factors(D) if D else []
    print(f"S{k}: records {len(xs)}, steps {len(D)}, rank {len(f)}, invariant factors {f}")
