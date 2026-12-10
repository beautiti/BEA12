# A1: one joint state per event, one clock. Measures the collisions ("duplicates")
# created when S is dropped, the redundancy between gap and phase, and the
# degree structure of the joint transition graph with S included.
# Counting and equality only; no probability model.
import sys, warnings, datetime, collections, itertools
warnings.filterwarnings("ignore")
import openpyxl
SRC = sys.argv[1] if len(sys.argv) > 1 else "R1/data/jspreadsheet.xlsx"
def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = list(openpyxl.load_workbook(SRC, read_only=True).active.iter_rows(values_only=True))[1:]
recs = sorted((as_date(r[1]), tuple(int(r[k]) for k in range(2, 8)), int(r[8])) for r in rows)
i0 = next(i for i, r in enumerate(recs) if r[0] == datetime.date(2011, 3, 5))
S11, pred = recs[i0:], recs[i0 - 1]
TUE = 1  # phase p = days since Tuesday (Tue=0 ... Mon=6)
X = []; prev = pred[0]
for d, q, c in S11:
    g = (d - prev).days; prev = d
    X.append(dict(d=d, S=frozenset(q), C=c, g=g, p=(d.weekday() - TUE) % 7))
n = len(X)
print("events:", n, "; one clock = event index t = 1..%d" % n)

print("\n=== 1. COLLISIONS: distinct joint points under each state definition ===")
defs = {
 "(S,C,p)  [S kept]":            lambda x: (x["S"], x["C"], x["p"]),
 "(S)      [S alone]":           lambda x: x["S"],
 "(C,h,p)  [S dropped]":         lambda x: (x["C"], x["g"], x["p"]),
 "(C,p)    [S dropped]":         lambda x: (x["C"], x["p"]),
 "(C)      [S dropped]":         lambda x: x["C"],
}
for k, f in defs.items():
    cnt = collections.Counter(f(x) for x in X)
    print("  %-26s distinct %5d of %d ; events sharing a point with another event: %d ; largest class: %d"
          % (k, len(cnt), n, sum(v for v in cnt.values() if v > 1), max(cnt.values())))

print("\n=== 2. REDUNDANCY inside h: gap vs phase ===")
ok = sum(1 for a, b in zip(X, X[1:]) if b["g"] % 7 == (b["p"] - a["p"]) % 7)
print("  identity p_t = p_{t-1} + gap_t (mod 7) holds on %d of %d transitions" % (ok, n - 1))
big = [(x["d"], x["g"]) for x in X if x["g"] >= 7]
print("  gaps >= 7 (where p does not determine gap):", big)
print("  -> gap_t is a label of the EDGE t-1 -> t (difference of two vertex phases), not an independent vertex coordinate;")
print("     putting both gap_t and p_t on the vertex counts the same information twice on all but", len(big), "edges")

print("\n=== 3. JOINT TRANSITION GRAPH with S included: vertices (S,C,p), edges t -> t+1 ===")
V = [(x["S"], x["C"], x["p"]) for x in X]
outd = collections.Counter(V[:-1]); ind = collections.Counter(V[1:])
E = collections.Counter(zip(V, V[1:]))
print("  vertices:", len(set(V)), "; directed edges (distinct):", len(E), "; max edge multiplicity:", max(E.values()))
print("  max out-degree:", max(outd.values()), "; max in-degree:", max(ind.values()))
print("  -> the observed joint dynamics is a single directed simple path P_%d: no repeated state, no cycle," % n)
print("     path homology / Betti numbers of this graph are those of a path (b0=1, b1=0) by construction, not by finding")

print("\n=== 4. WEEKLY VECTOR v_k in {0..7}^7 (Tuesday-anchored) - the critique's macro-state ===")
w0 = datetime.date(2011, 3, 1)
weeks = collections.defaultdict(lambda: [0] * 7); wS = collections.defaultdict(list)
for x in X:
    k = (x["d"] - w0).days // 7; weeks[k][x["p"]] = x["C"]; wS[k].append(x["S"])
K = (X[-1]["d"] - w0).days // 7 + 1
vec = [tuple(weeks[k]) if k in weeks else (0,) * 7 for k in range(K)]
print("  weeks:", K, "; events per week:", dict(sorted(collections.Counter(sum(1 for v in w if v) for w in vec).items())))
cv = collections.Counter(vec)
print("  distinct v_k:", len(cv), "of", K, "; weeks sharing a vector with another week:", sum(v for v in cv.values() if v > 1))
print("  max |sum of C| variation: sums observed", sorted(set(sum(v) for v in vec))[:5], "...", sorted(set(sum(v) for v in vec))[-3:])
sup = collections.Counter(frozenset(j for j in range(7) if v[j]) for v in vec)
print("  distinct supports (day patterns):", len(sup))
for s, c in sorted(sup.items(), key=lambda kv: -kv[1]): print("     ", sorted(s), c)
SS = set(sup)
miss = sorted({tuple(sorted(f)) for s in SS for r in range(len(s)) for f in itertools.combinations(sorted(s), r) if frozenset(f) not in SS})
print("  downward closure: faces of observed supports that are NOT observed:", miss)
print("  weekly vectors carry S? no: the", sum(len(v) for v in wS.values()), "S-values are absent from v_k")
