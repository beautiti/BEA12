#!/usr/bin/env python3
"""Does time carry information?  Reference points taken from discrete mathematics, combinatorics and lattice theory.
No probability model, no shuffling, no sampling.  Every reference is an exact count, an extremal theorem, or an
exact algebraic fact.

 I  Invariants and laws (exact algebra over finite fields)
    I1 static affine invariants of the membership vectors b_t in GF(p)^37  (a.b_t = c for every t)
    I2 linear complexity (Berlekamp-Massey) of every projection sequence over GF(p); reference = the EXACT number of
       sequences of length n over GF(q) with linear complexity L:  1 for L=0, (q-1) q^(2L-1) for 1<=L<=n/2,
       (q-1) q^(2(n-L)) for L>n/2  (Rueppel / Niederreiter enumeration).
    I3 affine time law  v_{t+1} = M v_t + c  (and with two lags) over GF(p): exact rank and consistency of the
       over-determined linear system (unknowns << equations, so consistency would be a law, not a lookup table).
 R  Residual norm: real least-squares law  v_{t+1} = M v_t + c ;  reference = the dimension count k/(n-1), the
    share of the squared norm that a k-parameter linear fit absorbs from ANY vector (exact algebraic fact: projecting
    onto a k-dim subspace).  Reported for forward and for reversed time.
 E  Erdos-Szekeres: longest increasing / decreasing subsequence in time of the colex index z (all distinct).
    Forced bound: LIS*LDS >= n.  Exact enumeration on windows of W records: the number of permutations of W
    with LIS = a and LDS = b is the sum of f_lambda^2 over partitions lambda of W with lambda_1 = a and
    length b (RSK + hook-length formula); reported as the exact share of the W! orders.
 D  Dilworth / Mirsky: the record poset under (earlier in time AND <= in the lattice) versus the lattice order alone.
    Forced bound: height*width >= n.  Width by Dilworth = n - maximum matching (Hopcroft-Karp).
 C  Coverings of t-subsets of {1..37} by the time-prefixes: first prefix covering every t-subset, against the
    Schonheim lower bound L(37,6,t) (no family of fewer 6-sets can cover) and against a greedy covering built from
    the same records in the best order found (an upper bound on the minimum).
 V  van der Waerden: longest monochromatic arithmetic progression of time indices for every 2-colouring b_v and the
    7-colouring Abc. Forced: W(2,6)=1132 <= n, so every 2-colouring of n indices has one of length >= 6.
 M  Multinomial: the exact number of orders of the observed values (log2), for reference (see i4_rules.py).
Usage: python3 -I i5_structures.py <results_dir> <out.json>"""
import sys, os, json, math
from math import comb, factorial
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i3_lib import *
import numpy as np

R_DIR, OUT = sys.argv[1], sys.argv[2]
s = json.load(open(os.path.join(R_DIR, "s11.json")))
X, A = s["x"], s["Abc"]; n = len(X)
B = np.zeros((n, 37), dtype=np.int64)
for t, x in enumerate(X): B[t, np.array(x) - 1] = 1
Xa = np.array(X, dtype=np.int64); Sa = np.array([gaps_S(x) for x in X], dtype=np.int64)
Z = [colex(x) for x in X]
out = {}
def put(k, v): out[k] = v; print(f"{k} = {v}" if not isinstance(v, (dict, list)) or len(str(v)) < 300 else f"{k} = <{len(v)} entries>")
def lg(v): return math.log2(v) if v > 0 else float("-inf")
put("N_records", n)

# ================= I. exact algebra over GF(p) =================
def rank_mod(M, p):
    """full Gaussian elimination over GF(p); returns rank (no early exit)"""
    M = np.array(M, dtype=np.int64) % p; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]
        M[r] = (M[r] * pow(int(M[r, c]), -1, p)) % p
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows: break
    return r
PR = (2, 3, 5, 7, 37)
I1 = {}
for p in PR:
    rk = rank_mod(np.hstack([B, np.ones((n, 1), dtype=np.int64)]), p)
    I1[f"p{p}"] = dict(rank_of_B_with_constant=rk, affine_invariants_dimension=38 - rk)
put("I1_static_affine_invariants", I1)
put("I1_note_known_invariant", "sum of the 37 membership bits = 6 for every record (definition of the space)")

def berlekamp_massey(seq, p):
    Cc, Bb = [1], [1]; L, m, b = 0, 1, 1
    for i in range(len(seq)):
        d = seq[i] % p
        for j in range(1, L + 1): d = (d + Cc[j] * seq[i - j]) % p
        if d == 0: m += 1; continue
        coef = d * pow(b, -1, p) % p
        T = list(Cc); Cc = Cc + [0] * max(0, len(Bb) + m - len(Cc))
        for j in range(len(Bb)): Cc[j + m] = (Cc[j + m] - coef * Bb[j]) % p
        if 2 * L <= i: L, Bb, b, m = i + 1 - L, T, d, 1
        else: m += 1
    return L
def lc_count(nn, L, q):
    if L == 0: return 1
    return (q - 1) * q ** (2 * L - 1) if 2 * L <= nn else (q - 1) * q ** (2 * (nn - L))
def lc_share_le(nn, L, q):
    """exact share of all q^n sequences whose linear complexity is <= L, as log2"""
    return lg(sum(lc_count(nn, l, q) for l in range(L + 1))) - nn * lg(q)
SEQS = {}
for v in range(1, 38): SEQS[(f"b{v}", 2)] = B[:, v - 1].tolist()
for k in range(6):
    for p in PR: SEQS[(f"x{k+1}_mod{p}", p)] = (Xa[:, k] % p).tolist()
for k in range(7):
    for p in (2, 3, 5, 7): SEQS[(f"S{k+1}_mod{p}", p)] = (Sa[:, k] % p).tolist()
for p in (2, 3, 5, 7): SEQS[(f"Abc_mod{p}", p)] = [a % p for a in A]
for p in PR: SEQS[(f"rank_mod{p}", p)] = [(sum(x) - 21) % p for x in X]
for p in PR: SEQS[(f"z_mod{p}", p)] = [zz % p for zz in Z]
I2 = {}
for (name, p), seq in SEQS.items():
    L = berlekamp_massey(seq, p)
    I2[name] = dict(field=p, linear_complexity=L, half_length=n // 2, deviation_from_half=L - n // 2,
                    log2_share_of_sequences_with_LC_at_most_this=f"{lc_share_le(n, L, p):.3f}")
put("I2_linear_complexity", I2)
put("I2_min_linear_complexity", min(v["linear_complexity"] for v in I2.values()))
put("I2_sequences_tested", len(I2))
put("I2_max_abs_deviation_from_half", max(abs(v["deviation_from_half"]) for v in I2.values()))
put("I2_min_log2_share", min(I2.values(), key=lambda v: float(v["log2_share_of_sequences_with_LC_at_most_this"]))["log2_share_of_sequences_with_LC_at_most_this"])

def affine_law(V, p, lags):
    """v_{t+1} = sum_l M_l v_{t+1-l} + c over GF(p): for each output coordinate, rank of design and of augmented."""
    V = np.asarray(V, dtype=np.int64) % p; rows = []
    for t in range(lags, len(V)): rows.append(np.concatenate([V[t - l] for l in range(1, lags + 1)] + [[1]]))
    Dm = np.array(rows); r0 = rank_mod(Dm, p); res = []
    for j in range(V.shape[1]):
        r1 = rank_mod(np.hstack([Dm, V[lags:, j:j + 1]]), p); res.append(r1 == r0)
    return dict(equations_per_output=len(rows), unknowns_per_output=Dm.shape[1], design_rank=r0,
                outputs=V.shape[1], outputs_with_consistent_law=sum(res))
I3 = {}
for lags in (1, 2):
    I3[f"b_GF2_lags{lags}"] = affine_law(B, 2, lags)
    I3[f"x_GF37_lags{lags}"] = affine_law(Xa, 37, lags)
    for p in (2, 3, 5, 7): I3[f"S_GF{p}_lags{lags}"] = affine_law(Sa, p, lags)
put("I3_affine_time_laws", I3)
put("I3_total_consistent_outputs", sum(v["outputs_with_consistent_law"] for v in I3.values()))

# ================= R. residual norm (real least squares) =================
def resid(V, lags, reverse=False):
    V = np.asarray(V, dtype=float)
    if reverse: V = V[::-1]
    Y = V[lags:]; Xd = np.hstack([V[lags - l:len(V) - l] for l in range(1, lags + 1)] + [np.ones((len(Y), 1))])
    coef, *_ = np.linalg.lstsq(Xd, Y, rcond=None)
    rr = ((Y - Xd @ coef) ** 2).sum(); tot = ((Y - Y.mean(0)) ** 2).sum()
    return 1 - rr / tot, (Xd.shape[1] - 1) / (len(Y) - 1)
RN = {}
for name, V in (("b", B), ("x", Xa), ("S", Sa), ("rank", (Xa.sum(1) - 21)[:, None])):
    for lags in (1, 2, 5):
        f, dim = resid(V, lags); rv, _ = resid(V, lags, True)
        RN[f"{name}_lags{lags}"] = dict(share_absorbed_forward_6dp=f"{f:.6f}", share_absorbed_reversed_6dp=f"{rv:.6f}",
                                       dimension_count_reference_6dp=f"{dim:.6f}",
                                       forward_over_reference_3dp=f"{f / dim:.3f}")
put("R_residual_norm", RN)
put("R_max_forward_over_reference", max(RN.values(), key=lambda v: float(v["forward_over_reference_3dp"]))["forward_over_reference_3dp"])

# ================= E. Erdos-Szekeres with exact enumeration on windows =================
def lis(seq):
    import bisect
    tails = []
    for v in seq:
        i = bisect.bisect_left(tails, v)
        if i == len(tails): tails.append(v)
        else: tails[i] = v
    return len(tails)
LIS_all, LDS_all = lis(Z), lis([-v for v in Z])
put("E1_LIS_full", LIS_all); put("E1_LDS_full", LDS_all); put("E1_product", LIS_all * LDS_all)
put("E1_forced_bound_product_at_least_n", LIS_all * LDS_all >= n)
put("E1_forced_min_of_max_ceil_sqrt_n", math.isqrt(n - 1) + 1)
W = 40
def partitions(m, mx=None):
    mx = m if mx is None else mx
    if m == 0: yield (); return
    for k in range(min(m, mx), 0, -1):
        for r in partitions(m - k, k): yield (k,) + r
def flam(lam):
    m = sum(lam); conj = [sum(1 for x in lam if x > j) for j in range(lam[0])]; h = 1
    for i, li in enumerate(lam):
        for j in range(li): h *= (li - j - 1) + (conj[j] - i - 1) + 1
    return factorial(m) // h
JOINT = {}
for lam in partitions(W):
    key = (lam[0], len(lam)); JOINT[key] = JOINT.get(key, 0) + flam(lam) ** 2
assert sum(JOINT.values()) == factorial(W)
put("E2_window_size", W); put("E2_enumeration_total_equals_W_factorial", True)
def share_ge(a, idx):
    return sum(c for k, c in JOINT.items() if k[idx] >= a)
def share_le(a, idx):
    return sum(c for k, c in JOINT.items() if k[idx] <= a)
E2 = []
for w0 in range(0, n - W + 1, W):
    seg = Z[w0:w0 + W]; a, b = lis(seg), lis([-v for v in seg])
    E2.append(dict(start=w0, LIS=a, LDS=b,
                   log2_share_LIS_ge=f"{lg(share_ge(a, 0)) - lg(factorial(W)):.3f}",
                   log2_share_LIS_le=f"{lg(share_le(a, 0)) - lg(factorial(W)):.3f}",
                   log2_share_LDS_ge=f"{lg(share_ge(b, 1)) - lg(factorial(W)):.3f}",
                   log2_share_LDS_le=f"{lg(share_le(b, 1)) - lg(factorial(W)):.3f}"))
put("E2_windows", E2); put("E2_number_of_windows", len(E2))
put("E2_min_log2_share_any_tail", min(min(float(e[k]) for k in e if k.startswith("log2")) for e in E2))
put("E2_log2_number_of_tails_examined", f"{lg(4 * len(E2)):.3f}")

# ================= D. Dilworth / Mirsky =================
LE = np.all(Xa[:, None, :] <= Xa[None, :, :], axis=2); np.fill_diagonal(LE, False)
T = np.triu(np.ones((n, n), dtype=bool), 1)
def height(rel):
    """longest chain; rel[i,j] means i < j in the poset; topological order = by rank then index"""
    order = np.lexsort((np.arange(n), Xa.sum(1))); h = np.ones(n, dtype=np.int64)
    for j in order:
        pred = np.nonzero(rel[:, j])[0]
        if len(pred): h[j] = h[pred].max() + 1
    return int(h.max())
def width(rel):
    adj = [np.nonzero(rel[i])[0].tolist() for i in range(n)]
    INF = 1 << 30; mu_, mv = [-1] * n, [-1] * n
    from collections import deque
    def bfs():
        dist = [INF] * n; dq = deque()
        for u in range(n):
            if mu_[u] == -1: dist[u] = 0; dq.append(u)
        found = False
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                w = mv[v]
                if w == -1: found = True
                elif dist[w] == INF: dist[w] = dist[u] + 1; dq.append(w)
        return found, dist
    def dfs(u, dist):
        stack = [(u, iter(adj[u]))]; path = []
        while stack:
            node, it = stack[-1]; advanced = False
            for v in it:
                w = mv[v]
                if w == -1:
                    path.append((node, v))
                    for (a, bb) in [(st[0], None) for st in stack]: pass
                    # augment along the stack
                    chain = [s_[0] for s_ in stack]; vs = [pv for (_, pv) in path_v] if False else None
                    return ("free", v, stack)
                if dist[w] == dist[node] + 1:
                    stack.append((w, iter(adj[w]))); path_v_append = None; advanced = True; break
            if not advanced: dist[node] = INF; stack.pop()
        return None
    # simple augmenting-path matching (Kuhn) with iterative DFS: adequate for this size
    match = 0
    for u in range(n):
        seen = set(); stack = [(u, iter(adj[u]))]; parent = {}
        found = None
        while stack and found is None:
            node, it = stack[-1]
            for v in it:
                if v in seen: continue
                seen.add(v); parent[v] = node
                if mv[v] == -1: found = v; break
                stack.append((mv[v], iter(adj[mv[v]]))); break
            else: stack.pop()
        if found is not None:
            v = found
            while True:
                uu = parent[v]; prev = mu_[uu]; mu_[uu] = v; mv[v] = uu
                if uu == u: break
                v = prev
            match += 1
    return n - match
REL_T, REL_L = LE & T, LE
D = dict(time_and_lattice=dict(comparable_pairs=int(REL_T.sum()), height=height(REL_T), width=width(REL_T)),
         lattice_only=dict(comparable_pairs=int(REL_L.sum()), height=height(REL_L), width=width(REL_L)))
for k in D: D[k]["height_times_width_at_least_n"] = D[k]["height"] * D[k]["width"] >= n
D["share_of_lattice_comparabilities_that_respect_time_6dp"] = dec(Fr(int(REL_T.sum()), int(REL_L.sum())))
put("D_dilworth_mirsky", D)

# ================= C. coverings vs the Schonheim bound =================
def schonheim(v, k, t):
    if t == 0: return 1
    return -(-v * schonheim(v - 1, k - 1, t - 1) // k)
def tsub_ids(x, t):
    return [sum(comb(c - 1, i + 1) for i, c in enumerate(sub)) for sub in itertools.combinations(x, t)]
C = {}
for t in (2, 3, 4):
    total = comb(37, t); covered = set(); first = None; curve = {}
    for m, x in enumerate(X, 1):
        covered.update(tsub_ids(x, t))
        if m in (10, 25, 50, 100, 200, 400, 800, 1600): curve[f"m{m}"] = dict(covered=len(covered), max_possible=min(total, m * comb(6, t)))
        if first is None and len(covered) == total: first = m
    # greedy covering from the same records (deterministic: ties broken by earliest record)
    sets = [set(tsub_ids(x, t)) for x in X]; left = set().union(*sets); chosen = 0; used = [False] * n
    all_cov = len(left) == total
    while left:
        best = max(range(n), key=lambda i: (len(sets[i] & left) if not used[i] else -1, -i))
        used[best] = True; left -= sets[best]; chosen += 1
    C[f"t{t}"] = dict(t_subsets=total, schonheim_lower_bound=schonheim(37, 6, t), first_prefix_covering_all=first,
                      records_cover_all=all_cov, greedy_cover_from_same_records=chosen, prefix_curve=curve)
put("C_coverings", C)

# ================= V. van der Waerden =================
def longest_mono_ap(col):
    col = np.asarray(col); best = {}
    for d in range(1, len(col)):
        for r in range(d):
            sub = col[r::d]
            if len(sub) == 0: continue
            ch = np.flatnonzero(np.diff(sub) != 0); bounds = np.concatenate([[-1], ch, [len(sub) - 1]])
            runs = np.diff(bounds); ends = bounds[1:]
            for L_, e in zip(runs, ends):
                c = int(sub[e])
                if L_ > best.get(c, 0): best[c] = int(L_)
    return best
V = {}
for v in range(1, 38): V[f"b{v}"] = longest_mono_ap(B[:, v - 1])
V["Abc"] = longest_mono_ap(A)
put("V_longest_monochromatic_AP", {k: {str(c): L_ for c, L_ in sorted(d.items())} for k, d in V.items()})
put("V_forced_length_for_2_colourings_W_2_6_1132", 6)
put("V_min_over_bits_of_longest_AP_of_present", min(V[f"b{v}"].get(1, 0) for v in range(1, 38)))
put("V_max_over_bits_of_longest_AP_of_present", max(V[f"b{v}"].get(1, 0) for v in range(1, 38)))

# ================= M. multinomial reference =================
cnt = {}
for zz in Z: cnt[zz] = cnt.get(zz, 0) + 1
put("M_log2_orders_of_full_states_3dp", f"{lg(factorial(n)) - sum(lg(factorial(c)) for c in cnt.values()):.3f}")
save(OUT, out)
