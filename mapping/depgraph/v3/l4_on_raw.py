"""06:557 / 06:665 (L4, theorem 3.8): f(m) = |Φ⁻¹(m)|; f = 1 if C ∈ x, otherwise f ≥ j + 1.
Computed on every record of the input built from the raw xlsx (../../decisions/input_from_raw_S.csv).
Preimages of m in D_r = {(x, C): x a 6-subset of [1..N_A], C in [1..K]} (06 §5.6; type I adds C ∉ x, 06:518):
y = sort(x ∪ {C}) is fixed by m; a preimage picks which entry of y is C."""
import csv, collections as co
R = list(csv.DictReader(open('../../decisions/input_from_raw_S.csv')))
res = co.Counter(); bad = []
for r in R:
    x = sorted(int(r[c]) for c in 'QWERTy'); C = int(r['Abc']); NA, K = int(r['N_A']), int(r['K']); typ1 = (K == NA)
    y = sorted(x + [C]); j = sum(v < C for v in x)
    pre = set()
    for i, v in enumerate(y):
        xx = tuple(y[:i] + y[i + 1:])
        if len(set(xx)) == 6 and 1 <= v <= K and (not typ1 or v not in xx): pre.add((xx, v))
    f = len(pre)
    ok = (f == 1) if C in x else (f >= j + 1)
    res[(r['segment'], 'C∈x' if C in x else 'C∉x', ok)] += 1
    if not ok: bad.append((r['date'], r['id'], x, C, f, j))
for k in sorted(res, key=lambda k: (int(k[0][1:]), k[1])): print(*k, res[k])
print('violations', len(bad), bad[:5])
