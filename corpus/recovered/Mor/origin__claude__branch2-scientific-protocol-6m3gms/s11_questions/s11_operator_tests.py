"""S11 only. Tests of the transition f: D -> D itself, on sub-structures of the simplex lattice, under MDL.
D = {s in Z>=0^7 : sum s = 31} x {1..7}. Time = date (Rata Die). Observations of f: every date pair (d, d+h);
under a day-step clock, s(d+h) = f^h(s(d)).
  T1  level sets L = phi^{-1}(v) (strict and with drift phi0 + kappa*day), exact |L| over all of D, MDL vs n*log2|D|
  T2  order preservation (x<=y => f(x)<=f(y)) and order reversal, per h, against the exact counting reference
  T3  lattice homomorphism f(x^y)=f(x)^f(y), f(xvy)=f(x)vf(y): how many observations make it testable
  T4  affine/linear classes on the simplex: S7 on s, mu, AGL(1,37) on the elements, matched on date pairs
  T5  calibration of T1: a planted level-set law at 100/75/50/25/10/0 %
No probability model, no sampling, no randomness. Usage: python3 -I s11_operator_tests.py <raw.xlsx>"""
import sys, hashlib, itertools, json, math, warnings, collections
from math import comb, log2, lgamma
from fractions import Fraction
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
O = {}; raw = sys.argv[1]; O["raw_sha256"] = hashlib.sha256(open(raw, "rb").read()).hexdigest()
df = pd.read_excel(raw); df.columns = ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"]
df["date"] = pd.to_datetime(df["date"], dayfirst=True, format="mixed"); d = df.sort_values("date").reset_index(drop=True)
ok = (d.Abc <= 7).to_numpy(); i = len(d) - 1
while i >= 0 and ok[i]: i -= 1
s11 = d.iloc[i + 1:].reset_index(drop=True)
X = s11[list("QWERTy")].to_numpy(np.int64); C = s11.Abc.to_numpy(np.int64); n = len(s11)
DAY = np.array([t.toordinal() for t in s11.date.dt.date]); assert (np.diff(DAY) > 0).all()
t = DAY - DAY[0]
def slack(A): return np.column_stack([A[:, 0] - 1] + [A[:, k+1] - A[:, k] - 1 for k in range(5)] + [37 - A[:, 5]])
def esym(A):
    E = np.ones((len(A), 1), dtype=np.int64)
    for k in range(6):
        v = A[:, k:k+1] % 37; E = np.concatenate([E, np.zeros((len(A), 1), dtype=np.int64)], 1); E[:, 1:] = (E[:, 1:] - v * E[:, :-1]) % 37
    return E[:, 1:]
rank = lambda A: (A - np.arange(1, 7)).sum(1)
S = slack(X); DL = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int64); SD = slack(DL); ND = 7 * len(DL)
L0 = n * log2(ND); log2C = lambda a, b: (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / math.log(2)
O["S11"] = dict(n=n, first=str(s11.date.min().date()), last=str(s11.date.max().date()), L0_bits=L0)
# ======================= T1: level sets =======================
# phi(x,c) = (A(x) + alpha*c) mod m ; exact level-set sizes over D by convolution of the x-part with c in {1..7}
xparts = {"rank": (rank(DL), rank(X)), "sum_x": (DL.sum(1), X.sum(1))}
for j in range(7): xparts[f"s{j}"] = (SD[:, j], S[:, j])
ED, EX = esym(DL), esym(X)
fam = []
for m in range(2, 38):
    for nm, (aD, aX) in xparts.items():
        cnt_x = np.bincount(aD % m, minlength=m)
        for al in range(0, min(m, 8)):
            cnt = np.zeros(m, dtype=np.int64)
            for c in range(1, 8): cnt += np.roll(cnt_x, (al * c) % m)
            fam.append((f"({nm} + {al}*c) mod {m}" if al else f"{nm} mod {m}", m, cnt, (aX + al * C) % m))
for m in range(2, 8):
    cnt = np.array([sum(1 for c in range(1, 8) if c % m == v) * len(DL) for v in range(m)]); fam.append((f"c mod {m}", m, cnt, C % m))
for k in range(6):
    fam.append((f"e{k+1} mod 37", 37, np.bincount(ED[:, k], minlength=37) * 7, EX[:, k]))
R1 = sum(m * m for _, m, _, _ in fam)          # (phi, phi0, kappa) hypotheses
def mdl_level(vals, cnt, m):
    """law: phi(s(d)) = (phi0 + kappa*day) mod m. The target value changes with the date, so the level-set size is taken
    per date: inside dates cost log2 |L_value(d)|, exceptions cost log2(|D| - |L_value(d)|)."""
    with np.errstate(divide="ignore"):
        lc = np.where(cnt > 0, np.log2(np.maximum(cnt, 1)), -np.inf); lnc = np.where(cnt < ND, np.log2(np.maximum(ND - cnt, 1)), -np.inf)
    share = cnt / ND; best = None
    for kap in range(m):
        r = (kap * t) % m; rh = np.bincount(r, minlength=m)
        w = (vals - r) % m                                           # the phi0 for which date d is inside
        ins_cnt = np.bincount(w, minlength=m)
        ins_lc = np.bincount(w, weights=lc[vals], minlength=m); ins_lnc = np.bincount(w, weights=lnc[vals], minlength=m)
        idx = (np.arange(m)[:, None] + np.arange(m)[None, :]) % m   # [phi0, r] -> value
        ex_all = (lnc[idx] * rh[None, :]).sum(1); exp_in = (share[idx] * rh[None, :]).sum(1)
        for v0 in range(m):
            k = n - int(ins_cnt[v0])
            if not np.isfinite(ex_all[v0]) and k > 0: continue
            Lbits = log2(R1) + log2(n + 1) + log2C(n, k) + ins_lc[v0] + (ex_all[v0] - ins_lnc[v0])
            g = L0 - Lbits
            if best is None or g > best[0]: best = (float(g), v0, kap, k, float(exp_in[v0] / n), bool(ins_cnt[v0] > exp_in[v0]))
    return best
rows = []
for nm, m, cnt, vals in fam:
    res = mdl_level(vals, cnt, m)
    if res is None: continue
    g, v0, kap, k, share, os_ = res
    rows.append(dict(phi=nm, m=m, phi0=v0, kappa=kap, exceptions=k, mean_share_of_D_of_target_level_set=share, net_gain_bits=g, inside_exceeds_share=os_))
rows.sort(key=lambda r: -r["net_gain_bits"])
THR = 7.643856
O["T1_level_sets"] = dict(hypotheses_R=R1, log2R=log2(R1), threshold_bits=f"net gain >= {THR} (after log2 R)",
    candidate_functions=len(fam), exact_laws=[r["phi"] for r in rows if r["exceptions"] == 0],
    passing_MDL=[r for r in rows if r["net_gain_bits"] >= THR and r["inside_exceeds_share"]], top5=rows[:5])
# ======================= T2/T3: order preservation, homomorphism =======================
idx = {dd: j for j, dd in enumerate(DAY)}
byh = collections.defaultdict(list)
for a in range(n):
    for b in range(a + 1, n): byh[int(DAY[b] - DAY[a])].append((a, b))
# exact counting reference: #{(u,v) in Delta^2 : u <= v} = plane partitions in a 6 x 31 x 2 box (MacMahon)
pp = Fraction(1)
for i_ in range(1, 7):
    for j_ in range(1, 32):
        for k_ in range(1, 3): pp *= Fraction(i_ + j_ + k_ - 1, i_ + j_ + k_ - 2)
N_le = int(pp); p_le = N_le / len(DL) ** 2
comp = pres = rev = incomp = 0; viol_h = []
for h, pr in byh.items():
    if len(pr) < 2: continue
    P = np.array(pr); A = X[P[:, 0]]; B = X[P[:, 1]]
    le = (A[:, None, :] <= A[None, :, :]).all(2); np.fill_diagonal(le, False)
    tle = (B[:, None, :] <= B[None, :, :]).all(2); tge = (B[:, None, :] >= B[None, :, :]).all(2)
    c_ = int(le.sum()); p_ = int((le & tle).sum()); r_ = int((le & tge).sum())
    comp += c_; pres += p_; rev += r_; incomp += c_ - int((le & (tle | tge)).sum())
g_pres = pres * log2(1 / p_le) - (comp * 0) if comp else 0     # gain if each preserved target is coded inside the "<=" relation
O["T2_order"] = dict(reference_pairs_u_le_v_in_Delta=N_le, reference_share=p_le,
    comparable_source_pairs=comp, targets_order_preserved=pres, targets_order_reversed=rev, targets_incomparable=incomp,
    exact_order_preserving_law=comp > 0 and pres == comp, exact_order_reversing_law=comp > 0 and rev == comp,
    preserved_share=pres / comp if comp else None, reference_share_for_comparison=p_le)
# T3: f(x^y)=f(x)^f(y) is testable only if x^y (or xvy) of two observed states is itself an observed state w,
#     and for some h all three of x, y, w have observations h days later.
stx = {tuple(r): j for j, r in enumerate(X)}; dayset = set(DAY.tolist()); hits = []; testable = 0
for a in range(n):
    M = np.minimum(X[a], X[a+1:]); J = np.maximum(X[a], X[a+1:])
    for Arr in (M, J):
        for off, r in enumerate(Arr):
            w = stx.get(tuple(r))
            if w is not None and w != a and w != a + 1 + off: hits.append((a, a + 1 + off, w))
hom_ok = hom_bad = 0
for a, b, w in hits:
    is_meet = tuple(np.minimum(X[a], X[b])) == tuple(X[w])
    for h in set(int(dd) - int(DAY[a]) for dd in DAY if dd > DAY[a]):
        if all((int(DAY[q]) + h) in idx for q in (a, b, w)):
            testable += 1
            A2, B2, W2 = X[idx[int(DAY[a]) + h]], X[idx[int(DAY[b]) + h]], X[idx[int(DAY[w]) + h]]
            pred = np.minimum(A2, B2) if is_meet else np.maximum(A2, B2)
            if (pred == W2).all(): hom_ok += 1
            else: hom_bad += 1
O["T3_homomorphism"] = dict(observed_triples_with_meet_or_join_observed=len(hits), testable_instances=testable, homomorphism_satisfied=hom_ok, homomorphism_violated=hom_bad, exact_lattice_homomorphism=(testable > 0 and hom_bad == 0),
    meaning="number of (pair, pair) at the same h whose meet or join is itself an observed state that also has an observation h days later")
# ======================= T4: affine / linear classes on the simplex =======================
srt = {}
for j, r in enumerate(np.sort(S, 1)): srt.setdefault(tuple(r), []).append(j)
s7_pairs = sum(1 for js in srt.values() for a in js for b in js if DAY[b] > DAY[a])   # same slack multiset = some sigma in S7 maps s(d) to s(d')
sig = collections.Counter()
for js in srt.values():
    for a in js:
        for b in js:
            if DAY[b] > DAY[a]:
                for p in itertools.permutations(range(7)):
                    if (S[a][list(p)] == S[b]).all(): sig[p] += 1
sset = {tuple(r): j for j, r in enumerate(S)}
mu_pairs = sum(1 for j, r in enumerate(S) if tuple(r[::-1]) in sset and DAY[sset[tuple(r[::-1])]] > DAY[j])
xset = {frozenset(r.tolist()): j for j, r in enumerate(X)}; agl = collections.Counter(); agl_pairs = 0
for a_ in range(1, 37):
    for b_ in range(37):
        if a_ == 1 and b_ == 0: continue
        for j, r in enumerate(X):
            img = frozenset((((a_ * (v % 37) + b_) % 37) or 37) for v in r.tolist())
            k2 = xset.get(img)
            if k2 is not None and DAY[k2] > DAY[j]: agl[(a_, b_)] += 1; agl_pairs += 1
O["T4_affine_linear"] = dict(date_pairs_total=sum(len(v) for v in byh.values()),
    pairs_explained_by_some_S7_permutation_of_s=s7_pairs, best_single_S7_permutation=[(list(k), v) for k, v in sig.most_common(1)], pairs_explained_by_mu=mu_pairs,
    pairs_explained_by_some_AGL_1_37_element=agl_pairs, best_single_AGL_element=agl.most_common(1),
    orbit_bounds_from_facts_file={"S7 x (S7|AGL(1,7))": 84, "linear 0/1 x c": 89, "AGL(1,37) x c": 444})
# ======================= T5: calibration of T1 =======================
target = "(sum_x + 1*c) mod 7"; cal = {}
for pct in (100, 75, 50, 25, 10, 0):
    Cp = C.copy(); kk = int(round(n * pct / 100))
    sel = np.arange(n)[: kk]                                   # deterministic: the first kk dates
    Cp[sel] = ((-X[sel].sum(1)) % 7); Cp[Cp == 0] = 7           # plant (sum x + c) = 0 mod 7
    for nm, m, cnt, vals in fam:
        if nm == target: g = mdl_level((X.sum(1) + Cp) % 7, cnt, m); break
    cal[pct] = dict(net_gain_bits=g[0], exceptions=g[3], detected=g[0] >= THR and g[5])
O["T5_calibration_T1"] = dict(planted_law=target + " = 0", results=cal)
json.dump(O, open("s11_operator_tests_output.json", "w"), indent=1, ensure_ascii=False, default=str)
print(json.dumps(O, indent=1, ensure_ascii=False, default=str))
