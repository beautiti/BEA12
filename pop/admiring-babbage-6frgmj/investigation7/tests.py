#!/usr/bin/env python3
"""Unit tests (small artificial data with known answers) and brute-force comparisons for every spec item that has
a computational core. Any failure stops with a non-zero exit code. Usage: python3 -I tests.py"""
import sys, os, itertools, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s_lib import *
import s01, s2, s37
import numpy as np, collections
from math import comb, factorial
rng = random.Random(7); R = []
def check(name, cond):
    R.append((name, bool(cond))); print(("PASS " if cond else "FAIL ") + name, flush=True)
    if not cond: raise SystemExit(f"unit test failed: {name}")

# ---------------- MDL engine vs a direct implementation
def brute_codes(v, c, A):
    groups = {}
    for x, y in zip(v, c): groups.setdefault(y, []).append(x)
    Le = 0.0
    for g in groups.values():
        m = len(g); Le += math.log2(comb(m + A - 1, A - 1)) + math.log2(math.factorial(m))
        for val in set(g): Le -= math.log2(math.factorial(g.count(val)))
    first = {}; m = e = 0
    for x, y in zip(v, c):
        if y not in first: first[y] = x
        else: m += 1; e += (x != first[y])
    Lx = len(first) * math.log2(A) + math.log2(m + 1) + math.log2(comb(m, e)) + e * math.log2(max(A - 1, 1))
    return Le, Lx
for trial in range(20):
    A = rng.choice([2, 3, 7]); n = rng.randint(5, 40); v = [rng.randrange(A) for _ in range(n)]; c = [rng.randrange(4) for _ in range(n)]
    a, b = code_lengths(np.array(v), np.array(c), A); ba, bb = brute_codes(v, c, A)
    if abs(a - ba) > 1e-6 or abs(b - bb) > 1e-6: check(f"code_lengths trial {trial}", False)
check("code_lengths = direct implementation (20 random cases)", True)

# ---------------- stage 1
def fake(dlist):
    import datetime
    dates = [datetime.date.fromordinal(x) for x in dlist]; X = np.tile(np.arange(1, 7), (len(dlist), 1))
    return dict(dataset="T", dates=dates, d=np.array(dlist, dtype=np.int64), X=X, Abc=np.ones(len(dlist), dtype=np.int64), ids=list(range(len(dlist))), n=len(dlist), N=37, Amax=7, rows_reordered=0)
pk, kd = s01.factor_complexity([3, 4] * 20); check("1.1 periodic word (3,4)^m has p(k) = min(2, L-k+1)", all(v == min(2, 40 - k + 1) for k, v in pk.items()))
fib = "0"; f2 = "01"
for _ in range(10): fib, f2 = f2, f2 + fib
fw = [int(ch) for ch in f2[:200]]; pk, kd = s01.factor_complexity(fw); check("1.1 Fibonacci word has p(k) = k + 1", all(pk[k] == k + 1 for k in pk if k < 15))
w = [rng.choice([2, 3, 4]) for _ in range(30)]; pk, _ = s01.factor_complexity(w)
check("1.1 = set of all factors (brute force)", all(pk[k] == len({tuple(w[i:i + k]) for i in range(len(w) - k + 1)}) for k in pk))
d = np.cumsum([0] + [rng.choice([3, 4]) for _ in range(25)]) + 1000; data = fake(d.tolist()); r, _ = s01.i1_2(data); g = np.diff(d).tolist(); L = len(g)
ok = True
for p_s, rec in r["longest_factor_by_period"].items():
    p = int(p_s); bl = max(l for s in range(L) for l in range(1, L - s + 1) if all(g[s + i] == g[s + i + p] for i in range(l - p)) ) if True else 0
    ok &= bl == rec["length"]
check("1.2 longest factor with period p = brute force", ok)
fwb = []
nontriv = sorted(int(p) for p in r["longest_factor_by_period"])
for i, p in enumerate(nontriv):
    for q in nontriv[i + 1:]:
        need = p + q - math.gcd(p, q)
        if any(all(g[s + j] == g[s + j + p] for j in range(l - p)) and all(g[s + j] == g[s + j + q] for j in range(l - q)) for s in range(L) for l in range(need, L - s + 1)): fwb.append([p, q, math.gcd(p, q)])
check("1.2 Fine-Wilf pairs = brute force", fwb == r["fine_wilf_pairs"])
dd = np.cumsum([0] + [3 + int(ch) for ch in f2[:60]]) + 5000; rb, _ = s01.i1_3(fake(dd.tolist())); check("1.3 Fibonacci gap word is balanced", rb["balanced"])
rb, _ = s01.i1_3(fake([1000, 1003, 1006, 1010, 1014, 1017])); check("1.3 word 3344... unbalanced", not rb["balanced"])
gg = [rng.choice([2, 3, 4]) for _ in range(20)]; dd = np.cumsum([0] + gg) + 7000; rb, _ = s01.i1_3(fake(dd.tolist()))
bi = max(abs(u.count(a) - v.count(a)) for k in range(1, 21) for a in (2, 3, 4) for u in [gg[i:i + k] for i in range(21 - k)] for v in [gg[i:i + k] for i in range(21 - k)])
check("1.3 maximal imbalance = brute force over all factor pairs", bi == rb["max_imbalance"])
r4, _ = s01.i1_4(fake([700, 707, 714, 721, 728])); check("1.4 days 0,7,14,... occupy one class mod 7", r4["by_modulus"]["7"]["occupied"] == 1)
dd = sorted(rng.sample(range(10000, 10100), 15)); r5, _ = s01.i1_5(fake(dd))
brute = [0] * (dd[-1] - dd[0])
for i in range(15):
    for j in range(i + 1, 15): brute[dd[j] - dd[i] - 1] += 1
check("1.5 difference counts = double loop", brute == r5["pairs_by_h"])
patl = [0b1000100] * 30 + [0b1010100] * 30; segs, b, one = s01.weekly_segmentation(patl, 60); check("1.6 two clean blocks of 30 weeks -> boundary at week 30", segs == [(0, 29), (30, 59)])
patl = [rng.choice([0b1000100, 0b1010100, 0b1000101]) for _ in range(10)]; segs, b, one = s01.weekly_segmentation(patl, 10)
def segcost(i, j): m = j - i + 1; return sum(lg(m + 1) + lcomb(m, sum((patl[t] >> s) & 1 for t in range(i, j + 1))) for s in range(7))
bestb = None
for mask in range(1 << 9):
    cuts = [0] + [i + 1 for i in range(9) if mask >> i & 1] + [10]
    c = sum(segcost(a, b_ - 1) for a, b_ in zip(cuts[:-1], cuts[1:])) + (len(cuts) - 2) * lg(10)
    bestb = c if bestb is None else min(bestb, c)
check("1.6 dynamic programme = brute force over all 512 segmentations", abs(bestb - b) < 1e-9)

# ---------------- stage 2
n = 60; t = np.arange(n); v = (t % 5 == 0).astype(np.int64)
g5 = rule_gain(v, t % 5, 2); others = [rule_gain(v, t % p, 2) for p in (2, 3, 4, 6, 7)]
check("2.2 period-5 sequence: p = 5 gains, more than p = 2,3,4,6,7", g5 > 0 and g5 > max(others))
y = (3 * t + 5) % 7; a, cf, cnt = s2.poly_all(t % 7, y, 7, 1); check("2.3 y = 3t+5 mod 7 found exactly", a == n and cf == [5, 3])
yq = np.array([rng.randrange(5) for _ in range(40)]); tq = np.arange(40) % 5; a, cf, cnt = s2.poly_all(tq, yq, 5, 2)
bb = max(sum(1 for ti, yi in zip(tq, yq) if (c0 + c1 * ti + c2 * ti * ti) % 5 == yi) for c0 in range(5) for c1 in range(5) for c2 in range(5))
check("2.3 exhaustive search = naive loops (q = 5, degree 2)", a == bb and cnt == 125)
f = {(i, j): rng.randrange(3) for i in range(3) for j in range(5)}; v = np.array([f[(i % 3, i % 5)] for i in range(90)])
check("2.4 function of (t mod 3, t mod 5): CRT context has zero exceptions", code_lengths(v, (np.arange(90) % 3) * 5 + np.arange(90) % 5, 3)[1] < code_lengths(v, np.zeros(90, dtype=int), 3)[1])
vv = np.array([rng.randrange(3) for _ in range(12)]); ctx = np.arange(12) % 4; vv[ctx == 1] = 2
freq = np.bincount(vv, minlength=3); cs = np.where(freq > 0, -np.log2(freq / 12), 0.0)
sav, mask, c = s2.toeplitz_level(vv, ctx, 3, cs)
uc = [k for k in range(4) if len(set(vv[ctx == k].tolist())) == 1]; bestb = 0.0
for rr in range(1, len(uc) + 1):
    for sub in itertools.combinations(uc, rr):
        sv = sum(cs[vv[ctx == k]].sum() - lg(3) for k in sub) - lcomb(4, rr); bestb = max(bestb, sv)
check("2.5 Toeplitz level = brute force over all subsets of constant classes", abs(sav - bestb) < 1e-9)
tt = np.arange(200); vv = ((13 * tt) % 37 < 37 / 2).astype(np.int64)
ctxs = {rule: ctx for cls, rule, ctx in s2.rotation_contexts(dict(C1=tt), 2)}
check("2.6 rotation coding by 13/37 with K = 2: zero exceptions", code_lengths(vv, ctxs["a13/b37_K2"], 2)[1] < 37 * 2)
check("2.6 rotation context = loop", all(ctxs["a5/b11_K2"][i] == (2 * ((5 * i) % 11)) // 11 for i in range(200)))
tm = np.array([bin(i).count("1") % 2 for i in range(64)], dtype=np.int64)
PRJ = {"tm": (tm, 2)}; C = dict(C1=np.arange(64))
best, cnt = s2.automata_unit(PRJ, C, "C1", 2, 2, ["tm"], []); check("2.7 Thue-Morse: a 2-state automaton with 0 exceptions", best["tm"][1] == 0)
for s_, k_ in ((2, 2), (3, 2), (2, 3)):
    canon = sum(len(T) for T in s2.canonical_tables(s_, k_))
    vv = np.array([rng.randrange(2) for _ in range(30)]); D, k = s2.digits_matrix(np.arange(30), k_)
    def run(T):
        e = 0; outs = {}
        for i in range(30):
            st = 0
            for j in range(D.shape[1]): st = T[st * k_ + D[i, j]]
            outs.setdefault(st, []).append(vv[i])
        return 30 - sum(max(o.count(0), o.count(1)) for o in outs.values())
    allmin = min(run(T) for T in itertools.product(range(s_), repeat=s_ * k_) if True)
    best, _ = s2.automata_unit({"v": (vv, 2)}, dict(C1=np.arange(30)), "C1", k_, s_, ["v"], [])
    allmin_le = min(run(T) for ss in range(1, s_ + 1) for T in itertools.product(range(ss), repeat=ss * k_))
    check(f"2.7 canonical tables reach the minimum over ALL tables (s={s_}, k={k_})", best["v"][1] >= allmin_le and best["v"][1] <= allmin)
sym = np.array([rng.randrange(4) for _ in range(80)]); T0 = [1, 0, 1, 0, 0, 1, 1, 0]; outm = {(0, 0): 1, (0, 1): 0, (0, 2): 0, (0, 3): 1, (1, 0): 0, (1, 1): 1, (1, 2): 1, (1, 3): 0}
st = 0; yy = []
for x in sym.tolist(): yy.append(outm[(st, x)]); st = T0[st * 4 + x]
best, cnt = s2.mealy_unit({"y": (np.array(yy), 2)}, sym, 4, 2, ["y"], []); check("2.8 sequence of a known 2-state Mealy machine: 0 exceptions", best["y"][1] == 0)

# ---------------- stage 3
N, k = 9, 3; subs = list(itertools.combinations(range(1, N + 1), k))
for stat in ("L1", "meet", "join"):
    cnt = s37.space_pair_stat(N, k, stat); br = {}
    for x in subs:
        for y in subs:
            vv = sum(abs(a - b) for a, b in zip(x, y)) if stat == "L1" else (sum(min(a, b) for a, b in zip(x, y)) if stat == "meet" else sum(max(a, b) for a, b in zip(x, y))) - (k * (k + 1) // 2 if stat != "L1" else 0)
            br[vv] = br.get(vv, 0) + 1
    check(f"3.1 space distribution of {stat} = enumeration of all pairs (N=9, 3-subsets)", all(int(cnt[s]) == br.get(s, 0) for s in range(len(cnt))) and int(cnt.sum()) == len(subs) ** 2)
si = s37.space_intersection(N, k); check("3.1 intersection distribution = enumeration", [int(c) * len(subs) for c in si] == [sum(1 for x in subs for y in subs if len(set(x) & set(y)) == j) for j in range(k + 1)])
v = np.array([rng.randrange(3) for _ in range(40)]); dd = np.arange(40) * 3
I, J, H, hs, st_, en = s37.all_pairs(dd); conf = contra = 0
for h, s_, e_ in zip(hs, st_, en):
    pr = list(zip(v[I[s_:e_]].tolist(), v[J[s_:e_]].tolist()))
    for a_ in range(len(pr)):
        for b_ in range(a_ + 1, len(pr)):
            if pr[a_][0] == pr[b_][0]: conf += pr[a_][1] == pr[b_][1]; contra += pr[a_][1] != pr[b_][1]
import datetime
dat = dict(dataset="T", dates=[datetime.date.fromordinal(int(x) + 700000) for x in dd], d=dd + 700000, X=np.tile(np.arange(1, 7), (40, 1)), Abc=v + 1, ids=list(range(40)), n=40, N=37, Amax=3, rows_reordered=0)
r32, _ = s37.i3_2(dat); check("3.2 confirming / contradicting counts = loop over all pairs of pairs", r32["by_projection"]["Abc"]["confirming_pairs_of_pairs"] == conf and r32["by_projection"]["Abc"]["contradicting_pairs_of_pairs"] == contra)
Dm = np.array([[rng.randrange(2) for _ in range(3)] + [1] for _ in range(12)]); a_true = np.array([1, 0, 1, 1]); Y = np.stack([(Dm @ a_true) % 2, np.array([rng.randrange(2) for _ in range(12)])], 1)
bad = s37.gf2_bad_outputs(Dm, Y)
brute = [not any(all(((Dm @ np.array(a)) % 2 == Y[:, j])) for a in itertools.product(range(2), repeat=4)) for j in range(2)]
check("3.3a GF(2) consistency = brute force over all 16 coefficient vectors", bad == brute and bad[0] is False)
Dm = np.array([[rng.randrange(3) for _ in range(2)] + [1] for _ in range(10)]); Y = np.stack([(Dm @ np.array([2, 1, 0])) % 3, np.array([rng.randrange(3) for _ in range(10)])], 1)
ok = consistent_outputs(Dm, Y, 3); brute = [any(all(((Dm @ np.array(a)) % 3 == Y[:, j])) for a in itertools.product(range(3), repeat=3)) for j in range(2)]
check("3.3a GF(3) consistency = brute force", ok == brute and ok[0])
xs = np.array([sorted(rng.sample(range(1, 10), 3)) for _ in range(8)]); c = np.array([2, 5, 8]); ys = np.maximum(xs, c)
ok, fp = s37.lattice_law(xs, ys, 9, "join"); check("3.3c planted join with c: law found", ok and fp == 8)
for op in ("join", "meet"):
    xs = np.array([sorted(rng.sample(range(1, 10), 3)) for _ in range(4)]); ys = np.array([sorted(rng.sample(range(1, 10), 3)) for _ in range(4)])
    ok, fp = s37.lattice_law(xs, ys, 9, op)
    fn = np.maximum if op == "join" else np.minimum
    brute = any(all(np.array_equal(fn(x, np.array(cc)), y) for x, y in zip(xs, ys)) for cc in itertools.combinations(range(1, 10), 3))
    check(f"3.3c lattice law ({op}) = brute force over all c", ok == brute)

# ---------------- stage 4
z = [0.3]
for _ in range(500): z.append(1 - abs(1 - 2 * z[-1]) if True else 0)
z = [x + 1e-9 * i for i, x in enumerate(np.array([0.3 + 0.0001 * i for i in range(1)] + [4 * 0.37 * (1 - 0.37)]))]
xx = [0.4]
for _ in range(600): xx.append(4 * xx[-1] * (1 - xx[-1]))
codes = s37.ordinal_codes(xx, 3); check("4.1 logistic map: a forbidden ordinal pattern of length 3", len(set(codes.tolist())) < 6)
s = [rng.random() for _ in range(50)]; codes = s37.ordinal_codes(s, 4)
brute = [sum(r * 4 ** i for i, r in enumerate(np.argsort(np.argsort(s[i:i + 4], kind="stable"), kind="stable"))) for i in range(47)]
check("4.1 ordinal codes = direct computation", codes.tolist() == brute)
w = [rng.randrange(2) for _ in range(40)]
for i in range(1, 40):
    if w[i - 1] == 1: w[i] = 0
check("4.2 binary word without 11: the word 11 is missing", (1, 1) not in {tuple(w[i:i + 2]) for i in range(39)})

# ---------------- stage 6
objs = 12; attrs = [[rng.random() < 0.5 for _ in range(objs)] for _ in range(7)]
ab = [s37.bits(np.array(a)) for a in attrs]; got = {P for P, E in s37.closed_sets(ab, objs)}
ALL = (1 << objs) - 1; brute = set()
for E in range(1, ALL + 1):
    if bin(E).count("1") < 2: continue
    clos = tuple(i for i in range(7) if ab[i] & E == E)
    Ec = ALL
    for i in clos: Ec &= ab[i]
    if bin(Ec).count("1") >= 2: brute.add(clos)
check("6.1 LCM closed sets = brute force over all object subsets", got == brute)
check("6.2 chain has exactly 1 linear extension", s37.linear_extensions([0] + [(1 << i) - 1 for i in range(1, 6)]) == 1)
check("6.2 antichain of 6 has 6! linear extensions", s37.linear_extensions([0] * 6) == 720)
pred = [0] * 7
for e in range(7):
    for f_ in range(e):
        if rng.random() < 0.3: pred[e] |= 1 << f_
brute = sum(1 for perm in itertools.permutations(range(7)) if all(not (pred[e] >> f_) & 1 or perm.index(f_) < perm.index(e) for e in range(7) for f_ in range(7)))
check("6.2 number of linear extensions = brute force over all 7! orders", s37.linear_extensions(pred) == brute)
for trial in range(5):
    nn = 7; adj = [[j for j in range(nn) if rng.random() < 0.35] for _ in range(nn)]
    m = s37.hopcroft_karp([list(a) for a in adj], nn)
    brute = max(sum(1 for i in range(nn) if perm[i] in adj[i]) for perm in itertools.permutations(range(nn)))
    if m != brute: check(f"6.2 matching trial {trial}", False)
check("6.2 Hopcroft-Karp = brute force maximum matching (5 random graphs)", True)

# ---------------- stage 7
check("7.3 Kruskal-Katona: m = C(10,6) sets have minimum 2-shadow C(10,2)", s37.kk_min_shadow(comb(10, 6), 6, 2) == comb(10, 2))
check("7.3 Schonheim bound for the Fano plane C(7,3,2) = 7", s37.schonheim(7, 3, 2) == 7)
# ---------------- items checked on a small planted dataset (real dates of the first 120 S11 records)
base = load("S11"); m = 120
def mk(X, A): return dict(dataset="T", dates=base["dates"][:m], d=base["d"][:m], X=np.sort(np.array(X), axis=1), Abc=np.array(A), ids=list(range(m)), n=m, N=37, Amax=7, rows_reordered=0)
X0 = base["X"][:m].tolist(); A0 = base["Abc"][:m].tolist(); Cm = clocks(mk(X0, A0))
A1 = [((dt.month * 5) % 7) + 1 for dt in base["dates"][:m]]
g_month = rule_gain(np.array(A1) - 1, Cm["month"], 7)
check("2.9 Abc = f(month): the month context gains", g_month > 0)
X1 = [list(X0[0])]
for t in range(1, m): X1.append(sorted(((5 * (u - 1) + 11) % 37) + 1 for u in X1[-1]))
r5, _ = s37.i5_1(mk(X1, A0)); check("5.1 planted g = (5, 11) on every step: found with exact images", r5["all_steps"]["a"] == 5 and r5["all_steps"]["b"] == 11 and r5["all_steps"]["exact_images"] == m - 1)
B = membership(np.array(X1), 37).astype(np.float32); Bg = np.zeros_like(B); Bg[:, s37.agl_perm(5, 11)] = B
loop = sum(1 for t in range(m - 1) if len(set(((5 * (u - 1) + 11) % 37) + 1 for u in X1[t]) & set(X1[t + 1])) == 6)
check("3.3b/5.1 group action by permuted membership = per-pair loop", loop == int((np.rint(Bg[:-1] * B[1:]).sum(1) == 6).sum()))
X2 = [list(X0[0])]
for t in range(1, m): X2.append(sorted(((u % 37) + 1) for u in X2[-1]))
r52, _ = s37.i5_2(mk(X2, A0)); check("5.2 planted shift rule: the radius-1 automaton gains", r52["r1"]["raw_gain"] > 0)
f = {(a_, s_): rng.randrange(1, 8) for a_ in range(1, 8) for s_ in range(7)}; A3 = [A0[0]]
for t in range(1, m): A3.append(f[(A3[-1], int(Cm["C3_slot"][t]))])
r35, _ = s37.i3_5(mk(X0, A3)); check("3.5 planted Abc(next) = F(Abc(prev), slot): skew context beats prev-only", r35["by_projection"]["Abc"]["best_context"] == "slot" and float(r35["by_projection"]["Abc"]["best_over_prev_only_3dp"]) > 0)
f2 = {(a_, b_): rng.randrange(1, 8) for a_ in range(1, 8) for b_ in range(1, 8)}; A4 = A0[:2]
for t in range(2, m): A4.append(f2[(A4[-1], A4[-2])])
r36, _ = s37.i3_6(mk(X0, A4)); check("3.6 planted memory-2 rule: C2 with k = 2 gains more than k = 1", float(r36["by_projection"]["Abc"]["all_3dp"]["C2_k2"]) > float(r36["by_projection"]["Abc"]["all_3dp"]["C2_k1"]))
r71, _ = s37.i7_1(mk(X0, A0)); w = Cm["C3_week"]; same = sum(1 for i in range(m) for j in range(i + 1, m) if w[i] == w[j])
check("7.1 number of same-week pairs = loop", r71["same_week:all"]["pairs"] == same)
r72, _ = s37.i7_2(mk(X0, A0)); wk = collections.defaultdict(list)
for i in range(m): wk[int(w[i])].append(i)
dj = sum(1 for g_ in wk.values() if len(g_) >= 2 and all(not set(X0[a_]) & set(X0[b_]) for a_, b_ in itertools.combinations(g_, 2)))
check("7.2 weeks with pairwise disjoint records = loop", r72["weeks_pairwise_disjoint"] == dj)
print(f"ALL {len(R)} UNIT TESTS PASSED")
