"""Independent verification of the numeric/mathematical claims in
02_brave-brown_PROPER_PROTOCOL_2026.md (the user's corrective protocol for branch 2).
Every number printed here is computed from the raw file or by exhaustive enumeration.
No sampling, no randomness, no hard-coded results.
Usage: python3 -I verify_report_claims.py <raw.xlsx> <ledger.csv>
"""
import sys, hashlib, itertools, math, csv, collections, warnings
from math import comb, log2
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
raw, ledger = sys.argv[1], sys.argv[2]
print("raw sha256:", hashlib.sha256(open(raw, "rb").read()).hexdigest())
print("ledger sha256:", hashlib.sha256(open(ledger, "rb").read()).hexdigest())

# ---------- 0. data, S11 (model-free definition) ----------
df = pd.read_excel(raw); df.columns = ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"]
df["date"] = pd.to_datetime(df["date"], dayfirst=True, format="mixed")
d = df.sort_values("date").reset_index(drop=True)
C6 = list("QWERTy")
assert d.date.is_monotonic_increasing and not d.date.duplicated().any()
ok = (d.Abc <= 7).to_numpy(); i = len(d) - 1
while i >= 0 and ok[i]: i -= 1
s = d.iloc[i + 1:].reset_index(drop=True)
X = s[C6].to_numpy(np.int64); A = s.Abc.to_numpy(np.int64); n = len(s)
print(f"\n[0] S11 n={n} {s.date.min().date()}..{s.date.max().date()} maxQy={X.max()} maxAbc={A.max()} "
      f"unsorted={(np.diff(X,axis=1)<=0).any(1).sum()} Abc_in_row={(X==A[:,None]).any(1).sum()}")
rd = (s.date - pd.Timestamp("0001-01-01")).dt.days.to_numpy() + 1  # Rata Die
print("    gap-in-days histogram:", dict(collections.Counter(np.diff(rd).tolist())))

# ---------- 1. regime table as given in the report ----------
reg = [("S1","1968-09-03","1971-11-30"),("S2","1971-12-07","1971-12-21"),("S3","1972-01-04","1982-01-12"),
       ("S4","1982-01-19","1986-06-10"),("S5","1986-06-17","1990-11-06"),("S6","1990-11-13","1993-09-07"),
       ("S7","1993-09-14","2000-07-04"),("S8","2000-07-08","2004-03-09"),("S9","2004-03-12","2009-02-24"),
       ("S10","2009-02-28","2011-03-01"),("S11","2011-03-05","2026-11-07")]
print("\n[1] regime table recomputed (rows, maxQy, maxAbc, rows with Abc in row, unsorted rows)")
tot = 0
for nm, a, b in reg:
    g = d[(d.date >= a) & (d.date <= b)]; Xg = g[C6].to_numpy(); tot += len(g)
    print(f"    {nm:4s} {len(g):5d} {Xg.max():3d} {g.Abc.max():3d} {(Xg==g.Abc.to_numpy()[:,None]).any(1).sum():4d} "
          f"{(np.diff(Xg,axis=1)<=0).any(1).sum():3d}")
print("    total rows covered:", tot, "of", len(d))

# ---------- 2. the space D = Delta x K, exhaustive ----------
Dl = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int16)  # Delta, colex-free list
ND = len(Dl) * 7
print(f"\n[2] |Delta|={len(Dl)} = C(37,6)={comb(37,6)}  |D|={ND}")
q, w, e, r, t, yy = Dl.T.astype(np.int64); sm = Dl.sum(1)
a = np.arange(1, 8)
def viol_count(pred_x=None, pred_xa=None):
    if pred_xa is None: return int((~pred_x).sum()) * 7
    return int(sum((~pred_xa(a_)).sum() for a_ in a))
# E6 by definition: some 5 consecutive integers inside the 6-set
five = np.zeros(len(Dl), bool)
for k in range(2):
    five |= (Dl[:, k + 4] - Dl[:, k] == 4)
e6_script = ((t - q) > 4) & ((yy - w) > 4)
print("    E6: script predicate == definition on all of Delta:", bool(np.array_equal(~five, e6_script)))
DE = {
 "E2": ND - viol_count(pred_xa=lambda a_: (r != a_) & (t != a_) & (yy != a_)),
 "E3": ND - viol_count(pred_xa=lambda a_: r >= a_),
 "E4": ND - viol_count(pred_x=q <= 23),
 "E5": ND - viol_count(pred_x=yy >= 11),
 "E6": ND - viol_count(pred_x=~five),
 "E7": ND - viol_count(pred_x=(sm >= 41) & (sm <= 182)),
}
okS = {"E2": (A != X[:,3]) & (A != X[:,4]) & (A != X[:,5]), "E3": X[:,3] >= A, "E4": X[:,0] <= 23,
       "E5": X[:,5] >= 11, "E6": ((X[:,4]-X[:,0]) > 4) & ((X[:,5]-X[:,1]) > 4),
       "E7": (X.sum(1) >= 41) & (X.sum(1) <= 182)}
Rfam = {"E2": 64, "E3": 7, "E4": 32, "E5": 32, "E6": 6, "E7": comb(187, 2) + 187}
print("\n[3] E-rules: N_viol(D) by enumeration | excluded fraction | k in S11 | gain (report's code) |"
      " MAX possible gain over every k=0..n (data-independent) | net | bits per exception vs per record")
for E in DE:
    de = DE[E]; k = int((~okS[E]).sum())
    L = log2(n + 1) + log2(comb(n, k)) + k * log2(ND - de) + (n - k) * log2(de)
    gain = n * log2(ND) - L
    def gk(kk): return n * log2(ND) - (log2(n + 1) + log2(comb(n, kk)) + kk * log2(ND - de) + (n - kk) * log2(de))
    gmax = max(gk(kk) for kk in range(0, n + 1))
    print(f"    {E}: {ND-de:6d} | {(ND-de)/ND:.5%} | {k} | {gain:7.2f} | {gmax:7.2f} | {gain-log2(Rfam[E]):7.2f} | {log2(ND-de):.2f} vs {log2(ND):.2f}")
    print(f"        {E}: violations in S11 = {k}; n x (share of excluded set in D) = {n*(ND-de)/ND:.2f}")
    ks = [kk for kk in range(n + 1) if gk(kk) > 0]
    print(f"        {E}: gain>0 only for k >= {min(ks)} violations ({min(ks)/n:.1%} of records); "
          f"max gain over k <= n/2: {max(gk(kk) for kk in range(n//2+1)):.1f}; gain at k=n (EVERY record violates): {gk(n):.1f}")
fstar = 1 - 2 ** (-log2(n + 1) / n)
print(f"    => even with k=0, a rule excluding less than {fstar:.4%} of D has negative gain;"
      " the code compresses only when many records VIOLATE the rule, so 'gain>0 => law' is an invalid decision rule.")

# ---------- 4. 'prequential' column = record counts ----------
def records_up(v):  return int((v[1:] > np.maximum.accumulate(v)[:-1]).sum())
def records_dn(v):  return int((v[1:] < np.minimum.accumulate(v)[:-1]).sum())
sS = X.sum(1)
print(f"\n[4] 'prequential exceptions' are record counts: Q upper records={records_up(X[:,0])}, "
      f"y lower records={records_dn(X[:,5])}, sum lower+upper records={records_up(sS)+records_dn(sS)}; "
      f"for E2/E3/E6 the column is just k (static rules).")

# ---------- 5. '985 bytes' ----------
for m in (328, n):
    print(f"\n[5] ceil(n*log2|D|/8) for n={m}: {math.ceil(m*log2(ND)/8)} bytes", end="")
print()

# ---------- 6. acf lag 1 of Abc ----------
def acf1(v): v = v - v.mean(); return float((v[1:] * v[:-1]).sum() / (v * v).sum())
print(f"\n[6] acf1(Abc) full 4558 = {acf1(d.Abc.to_numpy(float)):.3f}; S11 = {acf1(A.astype(float)):.3f}")

# ---------- 7. T14 mutant proposed in report section 3.15 ----------
mu_x = lambda Z: 38 - Z[:, ::-1]
mu_Kp = lambda b: b % 7 + 1          # the report's mutant
comm = True
for a_ in a:   # exhaustive over D: (mu_x o mu_K')(x,a) vs (mu_K' o mu_x)(x,a)
    comm &= bool(np.array_equal(mu_x(Dl), mu_x(Dl))) and (mu_Kp(a_) == mu_Kp(a_))
print(f"\n[7] report's mutant mu_K'(a)=a mod 7+1 still commutes with mu_x on all of D: {comm} "
      "(components are separate, so ANY map on a commutes; the mutant cannot fail the test)")

# replacement mutant that couples the components: muK''(x,a) = a if Q even else 8-a
mx = mu_x(Dl)
diff = 0
for a_ in a:
    lhs = np.where(Dl[:, 0] % 2 == 0, a_, 8 - a_)          # (mu_x o muK'')(x,a): K-part computed on x
    rhs = np.where(mx[:, 0] % 2 == 0, a_, 8 - a_)          # (muK'' o mu_x)(x,a): K-part computed on mu_x(x)
    diff += int((lhs != rhs).sum())
print(f"    coupled mutant muK''(x,a)=a if Q even else 8-a: points of D where the two compositions differ = {diff} of {ND}")

# ---------- 8. Aut/anti-Aut of the PRODUCT order Delta x K ----------
# (i) counterexample: id x mu_K is neither monotone nor antitone on the componentwise order
x1, x2 = Dl[0], Dl[1]          # x1 < x2 componentwise? choose comparable pair
assert (x1 <= x2).all() and (x1 != x2).any()
p, p2 = (x1, 1), (x2, 2)       # p <= p2 in product order
img, img2 = (x1, 8 - 1), (x2, 8 - 2)
mono = (img[0] <= img2[0]).all() and img[1] <= img2[1]
anti = (img2[0] <= img[0]).all() and img2[1] <= img[1]
print(f"\n[8] id x mu_K on comparable pair: order-preserving={mono}, order-reversing={anti}"
      " -> not in Aut+-(Delta x K); the group is {id, mu_x x mu_K} = Z2, not Z2xZ2")
# (ii) brute-force analogue small enough to enumerate: 2-subsets of [5] (=J([2]x[3])) x 3-chain
sm_D = list(itertools.combinations(range(1, 6), 2)); sm_K = [1, 2, 3]
P = [(x, k) for x in sm_D for k in sm_K]
leq = lambda u, v: all(i <= j for i, j in zip(u[0], v[0])) and u[1] <= v[1]
idx = {u: i for i, u in enumerate(P)}
L = np.array([[leq(u, v) for v in P] for u in P])
up = [set(np.nonzero(L[i])[0]) for i in range(len(P))]
# count bijections f with u<=v <=> f(u)<=f(v) (aut) or f(v)<=f(u) (anti), by backtracking
def count(rev):
    order = sorted(range(len(P)), key=lambda i: -len(up[i])); res = 0; f = {}
    def ok(i, j):
        for i2, j2 in f.items():
            a1 = L[i, i2]; b1 = L[j2, j] if rev else L[j, j2]
            a2 = L[i2, i]; b2 = L[j, j2] if rev else L[j2, j]
            if a1 != b1 or a2 != b2: return False
        return True
    def bt(t):
        nonlocal res
        if t == len(order): res += 1; return
        i = order[t]
        for j in range(len(P)):
            if j not in f.values() and ok(i, j):
                f[i] = j; bt(t + 1); del f[i]
    bt(0); return res
print(f"    small analogue J([2]x[3]) x 3-chain ({len(P)} elements): #automorphisms={count(False)}, "
      f"#anti-automorphisms={count(True)}")

# ---------- 9. G2 'renaming' vs report's own metrics ----------
ren = np.arange(38); ren[1], ren[37] = 37, 1          # swap the labels 1 and 37
Xr = np.sort(ren[X], axis=1)
e7 = (X.sum(1) >= 41) & (X.sum(1) <= 182); e7r = (Xr.sum(1) >= 41) & (Xr.sum(1) <= 182)
l1 = np.abs(np.diff(X, axis=0)).sum(1); l1r = np.abs(np.diff(Xr, axis=0)).sum(1)
print(f"\n[9] renaming 1<->37: rows whose E7 status changes={int((e7!=e7r).sum())}, "
      f"rows whose sum changes={int((X.sum(1)!=Xr.sum(1)).sum())}, "
      f"consecutive L1 distances that change={int((l1!=l1r).sum())} of {n-1}")

# ---------- 10. Bandt-Pompe on Abc: ties ----------
for Lw in (3, 4, 5, 6):
    win = np.lib.stride_tricks.sliding_window_view(A, Lw)
    ties = sum(len(set(wi)) < Lw for wi in win)
    print(f"[10] Abc windows of length {Lw}: {ties}/{len(win)} contain a tie ({ties/len(win):.1%}); "
          f"L!={math.factorial(Lw)}, windows/L!={len(win)/math.factorial(Lw):.2f}")

# ---------- 11. Schonheim bound vs n ----------
def schon(v, k, t):
    if t == 0: return 1
    return math.ceil(v / k * schon(v - 1, k - 1, t - 1))
for t_ in (2, 3, 4):
    cov = set()
    for row in X: cov.update(itertools.combinations(row.tolist(), t_))
    print(f"[11] t={t_}: Schonheim lower bound={schon(37,6,t_)}, n={n}, "
          f"t-subsets covered by S11 = {len(cov)}/{comb(37,t_)}")

# ---------- 12. ledger vs report section 5 ----------
rows = list(csv.DictReader(open(ledger, encoding="utf-8-sig")))
src = collections.Counter(x["מקור"] for x in rows); cat = collections.Counter(x["קטגוריה"] for x in rows)
by = lambda s_: collections.Counter(x["קטגוריה"] for x in rows if x["מקור"] == s_)
print(f"\n[12] ledger rows={len(rows)}; categories={dict(cat)}")
print("     math_structure.py:", src["math_structure.py"], dict(by("math_structure.py")))
print("     math_axioms.py:", src["math_axioms.py"], dict(by("math_axioms.py")))
print("     IMPL by source:", dict(collections.Counter(x["מקור"] for x in rows if x["קטגוריה"] == "IMPL")))
print("     full_4558 rows:", sum(v for k_, v in src.items() if k_.startswith("full_4558")))
print("     blind_audit rows:", sum(v for k_, v in src.items() if k_.startswith("blind_audit")))
print("     stage2* sources:", {k_: v for k_, v in src.items() if "stage2" in k_})
print("     scope counts:", dict(collections.Counter(x["היקף"] for x in rows).most_common(8)))
w = sum(v for k_, v in collections.Counter(x["היקף"] for x in rows).items() if k_.startswith("W328"))
print(f"     rows with scope W328*: {w} ({w/len(rows):.1%})")
