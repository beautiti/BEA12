# V2: recomputes every "observed in the system" fact of the pasted five-question answer, from the repository data
# and code, and prints TRUE/FALSE per fact. Inputs: R1/data/jspreadsheet.xlsx (raw), R1/data/stage2_colex_formal.csv
# (segments, flags), examiner_recomputation/scripts/xcommon.py (A_GAP, B_GAP, B_SLACK, S11 rule).
import csv, datetime, warnings, collections, math, re, itertools
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import numpy as np, openpyxl
out = []
def V(code, claim, ok, ev): out.append((code, ok)); print("%-6s %-5s | %s\n              evidence: %s" % (code, "TRUE" if ok else "FALSE", claim, ev))
def as_date(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
raw = [(int(r[0]), as_date(r[1]), tuple(int(r[k]) for k in range(2, 8)), int(r[8]))
       for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]]
C = list(csv.DictReader(open("R1/data/stage2_colex_formal.csv")))
seg = collections.OrderedDict()
for r in sorted(C, key=lambda r: r["date"]): seg.setdefault(r["segment"], []).append(r)
xs = lambda r: [int(r[k]) for k in "QWERTy"]

print("################ Q1 table ################")
claimed = {"S1": (170, 39, 39, 0), "S2": (3, 36, 8, Fr(1, 3)), "S3": (521, 39, 39, 0), "S4": (230, 40, 40, 0), "S5": (230, 42, 42, 0),
           "S6": (147, 45, 45, 0), "S7": (354, 49, 49, 0), "S8": (384, 45, 45, 0), "S9": (549, 34, 10, 0.173), "S10": (221, 37, 8, 0.244), "S11": (1749, 37, 7, 0.168)}
allok = True; rowsd = {}
for s, v in seg.items():
    n = len(v); NA = int(v[0]["N_A"]); K = int(v[0]["K"]); mx = max(max(xs(r)) for r in v); ma = max(int(r["Abc"]) for r in v)
    share = Fr(sum(int(r["Abc"]) in xs(r) for r in v), n)
    c = claimed[s]; ok = n == c[0] and NA == c[1] and mx == NA and K == c[2] and ma == K and (abs(float(share) - float(c[3])) < 0.0005)
    allok &= ok; rowsd[s] = (n, NA, mx, K, ma, share)
    print("   %-4s rows %4d N_A %d max_x %d K %d max_Abc %d share(Abc in x) %.3f  match: %s" % (s, n, NA, mx, K, ma, float(share), ok))
V("Q1.T", "table of the 11 segments (rows, N_A = max x, K = max Abc, share Abc in x) as stated", allok, "per-row match above")
src = open("examiner_recomputation/scripts/xcommon.py").read()
V("Q1.a", "S11 is defined in xcommon.py as the rows after the last row with Abc > 7", "last_gt7 = max(t for t, r in enumerate(chron) if r[\"abc\"] > 7)" in src and "s11 = chron[last_gt7 + 1:]" in src, "lines 62-63 of xcommon.py")
z = sum(sum(int(r["Abc"]) in xs(r) for r in seg[s]) for s in ["S1", "S3", "S4", "S5", "S6", "S7", "S8"]); nz = sum(len(seg[s]) for s in ["S1", "S3", "S4", "S5", "S6", "S7", "S8"])
V("Q1.b", "S1 and S3-S8: 0 of 2,036 rows with Abc in x ; from S9 on there are such rows", z == 0 and nz == 2036 and all(any(int(r["Abc"]) in xs(r) for r in seg[s]) for s in ["S9", "S10", "S11"]), "%d of %d" % (z, nz))
def nmeans(s):
    v = seg[s]; N = int(v[0]["N_A"]); X = np.array([sorted(xs(r)) for r in v], float)
    return [X[:, k].mean() / ((k + 1) * (N + 1) / 7) for k in range(6)]     # E[x_(k)] over all 6-subsets of [N] = k(N+1)/7
rng = {s: (min(nmeans(s)), max(nmeans(s))) for s in ["S11", "S3", "S6"]}
claim_r = {"S11": (0.997, 1.010), "S3": (0.992, 1.003), "S6": (0.917, 1.013)}
okm = all(abs(rng[s][0] - claim_r[s][0]) < 0.0015 and abs(rng[s][1] - claim_r[s][1]) < 0.0015 for s in rng)
V("Q1.c", "normalized means (observed mean / mean over all subsets of the segment space): S11 0.997-1.010, S3 0.992-1.003, S6 0.917-1.013", okm,
  "computed (order statistics x_(1..6)): %s" % {s: (round(a, 3), round(b, 3)) for s, (a, b) in rng.items()})

print("\n################ Q2 ################")
names = list(seg); ch = {}
for a, b in zip(names, names[1:]):
    ch[a + "->" + b] = (rowsd[a][1] != rowsd[b][1], rowsd[a][3] != rowsd[b][3])
onlyN = [k for k, (n_, k_) in ch.items() if n_ and not k_]; both = [k for k, (n_, k_) in ch.items() if n_ and k_]; onlyK = [k for k, (n_, k_) in ch.items() if k_ and not n_]
V("Q2.a", "only N_A changes: S3->S4 .. S7->S8 ; both: S1->S2, S2->S3, S8->S9, S9->S10 ; only K: S10->S11",
  onlyN == ["S3->S4", "S4->S5", "S5->S6", "S6->S7", "S7->S8"] and both == ["S1->S2", "S2->S3", "S8->S9", "S9->S10"] and onlyK == ["S10->S11"],
  "only N_A %s ; both %s ; only K %s" % (onlyN, both, onlyK))
V("Q2.b", "the relation Abc vs x changed at S8->S9", rowsd["S8"][5] == 0 and rowsd["S9"][5] > 0, "share S8 %s, S9 %.3f (S2 already had 1/3)" % (rowsd["S8"][5], float(rowsd["S9"][5])))
V("Q2.c", "C(39,6) = 3,262,623 and C(37,6) = 2,324,784", math.comb(39, 6) == 3262623 and math.comb(37, 6) == 2324784, "%d, %d" % (math.comb(39, 6), math.comb(37, 6)))
hf = open("HANDOFF.md").read()
V("Q2.d", "HANDOFF.md forbids probabilistic models and shuffling", "אין מודלים הסתברותיים" in hf and "ערבוב" in hf, "phrase found in HANDOFF.md")

print("\n################ Q3 ################")
A = np.array(eval(re.search(r"A_GAP = np.array\((\[\[.*?\]\])", src, re.S).group(1)))
bg = np.array([-1, 0, 0, 0, 0, 0, 37]); bs = np.array([-1, -1, -1, -1, -1, -1, 37])
V("Q3.a", "A_gap is 7x6 with 1 on the diagonal and -1 below it, rank 6, 1^T A_gap = 0", A.shape == (7, 6) and np.linalg.matrix_rank(A) == 6 and not (A.sum(0)).any()
  and all(A[i, i] == 1 for i in range(6)) and all(A[i + 1, i] == -1 for i in range(6)), "shape %s rank %d column sums %s" % (A.shape, np.linalg.matrix_rank(A), A.sum(0).tolist()))
V("Q3.b", "b_gap = (-1,0,0,0,0,0,37), b_slack = (-1,...,-1,37) in xcommon.py", "B_GAP = np.array([-1, 0, 0, 0, 0, 0, 37]" in src and "B_SLACK = np.array([-1, -1, -1, -1, -1, -1, 37]" in src, "lines 81-82")
X6 = np.array([sorted(x) for _, _, x, _ in raw]); G = X6 @ A.T + bg; S = X6 @ A.T + bs
V("Q3.c", "sum G = 36 and sum S = 31 for every x (an identity of the formulas)", (G.sum(1) == 36).all() and (S.sum(1) == 31).all(), "all %d rows" % len(X6))
V("Q3.d", "the value 37 is hard-coded and matches only S10 and S11 (N_A = 37)", [s for s in seg if rowsd[s][1] == 37] == ["S10", "S11"], "segments with N_A = 37: %s" % [s for s in seg if rowsd[s][1] == 37])
s11 = [r for r in raw if r[1] >= datetime.date(2011, 3, 5)]; S11s = np.array([sorted(x) for _, _, x, _ in s11]) @ A.T + bs
V("Q3.e", "S11: rows with at least one zero slack 1,304 of 1,749 ; zero cells 1,990 of 12,243", int((S11s == 0).any(1).sum()) == 1304 and int((S11s == 0).sum()) == 1990 and S11s.size == 12243,
  "rows %d, zero cells %d of %d" % (int((S11s == 0).any(1).sum()), int((S11s == 0).sum()), S11s.size))

print("\n################ Q4 ################")
V("Q4.a", "S11: |Delta x K| = 2,324,784 x 7 = 16,273,488", math.comb(37, 6) * 7 == 16273488, "%d" % (math.comb(37, 6) * 7))
V("Q4.b", "N_A = 39: full product 39 x 3,262,623 = 127,242,297 ; without Abc in x: 33 x 3,262,623 = 107,666,559", 39 * 3262623 == 127242297 and 33 * 3262623 == 107666559, "%d, %d" % (39 * 3262623, 33 * 3262623))

print("\n################ Q5 ################")
V("Q5.a", "(id, date) unique in all 4,558 rows", len({(i, d) for i, d, _, _ in raw}) == 4558 and len({i for i, *_ in raw}) == 4558, "distinct (id,date) %d ; distinct id %d" % (len({(i, d) for i, d, _, _ in raw}), len({i for i, *_ in raw})))
cnt = collections.Counter(tuple(sorted(x)) for _, _, x, _ in raw); rep = {k: v for k, v in cnt.items() if v > 1}
segof = {r["date"]: r["segment"] for r in C}
where = {k: [segof[str(d)] for _, d, x, _ in raw if tuple(sorted(x)) == k] for k in rep}
V("Q5.b", "5 x-sextuples occur twice; {1,11,15,16,23,32} in S3 and S11; {10,21,28,30,31,35} in S8 and S11",
  len(rep) == 5 and all(v == 2 for v in rep.values()) and sorted(where[(1, 11, 15, 16, 23, 32)]) == ["S11", "S3"] and sorted(where[(10, 21, 28, 30, 31, 35)]) == ["S11", "S8"], "%s" % where)
byid = {i: (d, tuple(sorted(x)), a) for i, d, x, a in raw}
V("Q5.c", "ids 8151 and 8152 (1981-12-22, 1981-12-29) carry the same full state", byid[8151][1:] == byid[8152][1:] and str(byid[8151][0]) == "1981-12-22" and str(byid[8152][0]) == "1981-12-29",
  "8151 %s ; 8152 %s" % (byid[8151], byid[8152]))
r8316 = [x for i, d, x, a in raw if i == 8316][0]; c8316 = [r for r in C if r["id"] == "8316"][0]
flags = {k: c8316[k] for k in ["order_ok", "equals_sorted_input"]}
V("Q5.d", "id 8316 (1983-04-19) is [6,12,13,31,34,33] in the raw file; the CSV sorts it and its flags mark it valid",
  list(r8316) == [6, 12, 13, 31, 34, 33] and xs(c8316) == [6, 12, 13, 31, 33, 34] and all(v == "1" for v in flags.values()), "raw %s ; csv %s ; flags %s" % (list(r8316), xs(c8316), flags))
Ks = [rowsd[s][3] for s in seg]
V("Q5.e", "z depends on K, which takes 39, 8, 39, 40, 42, 45, 49, 45, 10, 8, 7 over the segments ; rank does not contain N_A",
  Ks == [39, 8, 39, 40, 42, 45, 49, 45, 10, 8, 7] and "def colex(x): return sum(comb(int(x[k]) - 1, k + 1)" in src, "K list %s ; colex formula in xcommon.py line 74" % Ks)
print("\nSUMMARY: observed facts TRUE %d, FALSE %d" % (sum(o for _, o in out), sum(not o for _, o in out)))
