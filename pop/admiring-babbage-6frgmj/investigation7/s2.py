"""Spec items 2.1-2.10. Every class returns, per projection, the best rule, its absolute code length, the time-free
code length and the raw gain, plus the exact number of rules tried."""
import itertools, math, collections
import numpy as np
from math import gcd
from s_lib import *

PRIMES97 = [p for p in range(2, 98) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
PRIMES37 = [p for p in PRIMES97 if p <= 37]

def _best(store, cls, rule, gain, extra=None):
    b = store.get(cls)
    if b is None or gain > b["raw_gain"]: store[cls] = dict(rule=rule, raw_gain=float(gain), **(extra or {}))

# ------------------------------------------------------------------ context classes: 2.2, 2.4, 2.6, 2.9
def periodic_contexts(C, n):
    span = int(C["C1"][-1]); W = int(C["C3_week"].max()) + 1
    for p in range(2, span // 2 + 1): yield "2.2_C1", f"p{p}", C["C1"] % p
    for p in range(2, n // 2 + 1): yield "2.2_C2", f"p{p}", C["C2"] % p
    for p in range(1, W // 2 + 1): yield "2.2_C3", f"weekmod{p}_slot", (C["C3_week"] % p) * 7 + C["C3_slot"]
def crt_contexts(C):
    for clk in ("C1", "C2"):
        t = C[clk]
        for i, p in enumerate(PRIMES97):
            for q in PRIMES97[i + 1:]: yield f"2.4_{clk}", f"crt{p}x{q}", (t % p) * q + (t % q)
def rotation_contexts(C, asize):
    t = C["C1"]
    for b in range(2, 201):
        for a in range(1, b):
            if gcd(a, b) != 1: continue
            r = (a * t) % b
            for K in range(2, min(asize, 7) + 1): yield "2.6_C4", f"a{a}/b{b}_K{K}", (K * r) // b
def calendar_contexts(C):
    yield "2.9_C5", "year", C["year"]; yield "2.9_C5", "month", C["month"]; yield "2.9_C5", "day_of_month", C["dom"]; yield "2.9_C5", "day_of_year", C["doy"]
    for i in range(8): yield "2.9_C5", f"digit{i+1}_DDMMYYYY", C["digits"][:, i]

# ------------------------------------------------------------------ 2.3 polynomials over GF(q)
def poly_all(tq, yq, q, k):
    """agreements of every polynomial of degree <= k with y = P(t) mod q (exhaustive); returns (max agreement, argmax coefs, count)"""
    cnt = np.zeros((q, q), dtype=np.int64); np.add.at(cnt, (tq, yq), 1)
    coefs = np.array(list(itertools.product(range(q), repeat=k + 1)), dtype=np.int64)
    r = np.arange(q); powers = np.stack([pow_mod_vec(r, i, q) for i in range(k + 1)], 1)
    vals = (coefs @ powers.T) % q; agree = cnt[r[None, :], vals].sum(1); j = int(agree.argmax())
    return int(agree[j]), coefs[j].tolist(), len(coefs)
def pow_mod_vec(r, i, q): return np.array([pow(int(x), i, q) for x in r], dtype=np.int64)

# ------------------------------------------------------------------ 2.5 Toeplitz (levels 1 and 2)
def toeplitz_level(v, ctx, asize, cost_sym):
    """MDL-optimal choice of constant classes for one level (additive per-symbol code, exact optimum):
    returns (saving_bits, chosen classes as boolean mask over positions)"""
    uc, inv = np.unique(ctx, return_inverse=True); G = len(uc)
    mn = np.full(G, 1 << 60, dtype=np.int64); mx = np.full(G, -1, dtype=np.int64)
    np.minimum.at(mn, inv, v); np.maximum.at(mx, inv, v)
    const = mn == mx
    sav = np.bincount(inv, weights=cost_sym[v], minlength=G) - lg(asize)
    cand = np.nonzero(const & (sav > 0))[0]
    if len(cand) == 0: return 0.0, np.zeros(len(v), dtype=bool), 0
    order = cand[np.argsort(-sav[cand])]; cs = np.cumsum(sav[order])
    tot = cs - np.array([lcomb(G, c) for c in range(1, len(order) + 1)])
    c = int(tot.argmax()) + 1
    if tot[c - 1] <= 0: return 0.0, np.zeros(len(v), dtype=bool), 0
    chosen = np.zeros(G, dtype=bool); chosen[order[:c]] = True
    return float(tot[c - 1]), chosen[inv], c
def toeplitz_search(v, t, asize, cost_sym, full_level2):
    """level 1: every p1 = 2..floor(span_t/2) on clock values t; level 2: every p2 = 2..floor(r/2) on the residual
    (holes in time order, re-indexed 0..r-1). full_level2: precomputed best level-2 result on the whole sequence
    (identical whenever level 1 fills nothing)."""
    span = int(t[-1] - t[0]) if t[-1] != t[0] else len(t)
    best = (0.0, None); tried = 0; rdist = collections.Counter()
    for p1 in range(2, span // 2 + 1):
        s1, fill, c1 = toeplitz_level(v, t % p1, asize, cost_sym); tried += 1
        if c1 == 0:
            s2, rule2, n2 = full_level2; tried += n2; rdist[len(v)] += 1
        else:
            vr = v[~fill]; r = len(vr); s2, rule2 = 0.0, None; idx = np.arange(r); rdist[r] += 1
            for p2 in range(2, r // 2 + 1):
                ss, _, cc = toeplitz_level(vr, idx % p2, asize, cost_sym); tried += 1
                if ss - lg(max(r // 2, 1)) > s2: s2, rule2 = ss - lg(max(r // 2, 1)), f"p2={p2}"
        tot = s1 + s2 - lg(span // 2)                # the periods p1 (and p2, inside s2) are part of the description
        if tot > best[0]: best = (tot, f"p1={p1} ({c1} classes) {rule2 or ''}".strip())
    return best, tried, dict(rdist)
def level2_full(v, asize, cost_sym):
    idx = np.arange(len(v)); s2, rule2 = 0.0, None; n2 = 0
    for p2 in range(2, len(v) // 2 + 1):
        ss, _, cc = toeplitz_level(v, idx % p2, asize, cost_sym); n2 += 1
        if ss - lg(len(v) // 2) > s2: s2, rule2 = ss - lg(len(v) // 2), f"p2={p2}"
    return s2, rule2, n2

# ------------------------------------------------------------------ per projection: 2.1-2.6, 2.9
def light_classes(name, v, asize, C, n):
    base = baseline(v, asize); res = {}; tried = collections.Counter()
    for cls, rule, ctx in itertools.chain(periodic_contexts(C, n), crt_contexts(C), rotation_contexts(C, asize), calendar_contexts(C)):
        g = rule_gain(v, ctx, asize, base=base); tried[cls] += 1; _best(res, cls, rule, g)
    for clk in ("C1", "C2"):                                             # 2.3
        for q in PRIMES37:
            yq = v % q; tq = C[clk] % q
            a0, _, _ = poly_all(tq, yq, q, 0); L0 = lg(q) + exc_code(n, n - a0, q)
            for k in (1, 2):
                a, cf, cnt = poly_all(tq, yq, q, k); Lk = (k + 1) * lg(q) + exc_code(n, n - a, q); tried[f"2.3_{clk}"] += cnt
                _best(res, f"2.3_{clk}", f"mod{q}_deg{k}_coefs{cf}", L0 - Lk, dict(agreements=a, best_constant_agreements=a0))
    freq = np.bincount(v, minlength=asize) if asize <= 50_000_000 else None
    if freq is not None:                                                 # 2.5 (additive per-symbol reference code)
        with np.errstate(divide="ignore"): cost_sym = np.where(freq > 0, -np.log2(freq / n), 0.0)
        full2 = level2_full(v, asize, cost_sym)
        for clk in ("C1", "C2"):
            (g, rule), tr, rdist = toeplitz_search(v, C[clk], asize, cost_sym, full2); tried[f"2.5_{clk}"] += tr
            res[f"2.5_{clk}"] = dict(rule=rule, raw_gain=float(g), residual_sizes={str(k): c for k, c in rdist.items()}, span=int(C[clk][-1] - C[clk][0]))
    else:
        for clk in ("C1", "C2"): res[f"2.5_{clk}"] = dict(rule=None, raw_gain=0.0, note="alphabet too large for an array of counts")
    for k in res: res[k]["raw_gain_3dp"] = f3(res[k]["raw_gain"])
    kern = {}
    for clk in ("C1", "C2"):
        for bse in list(range(2, 11)) + ["zeck"]:
            lb, ne = kernel_lower_bound(C[clk], v, bse); kern[f"{clk}_base{bse}"] = dict(states_lower_bound=lb, kernel_elements=ne)
    return dict(alphabet=int(asize), baseline_bits=float(base), classes=res, kernel_lower_bounds=kern), dict(tried)
def digits_list(t, base):
    if base == "zeck":
        F = [1, 2]
        while F[-1] <= t: F.append(F[-1] + F[-2])
        ds = [0] * len(F)
        for i in range(len(F) - 1, -1, -1):
            if F[i] <= t: ds[i] = 1; t -= F[i]
        while ds and ds[-1] == 0: ds.pop()
        return ds
    out = []
    while t: out.append(t % base); t //= base
    return out
def kernel_lower_bound(tvals, v, base):
    """greedy set of pairwise-incompatible kernel elements (low digits fixed -> partial function of the high digits);
    every automaton reading least-significant digit first needs a distinct state for each: exact lower bound"""
    digs = [digits_list(int(x), base) for x in tvals]; E = max(len(x) for x in digs); levels = []
    for e in range(E + 1):
        grp = collections.defaultdict(dict)
        for ds, val in zip(digs, v.tolist()):
            suf = tuple(ds[:e]) + (0,) * max(0, e - len(ds)); grp[suf][tuple(ds[e:])] = val
        levels.append([f for f in grp.values() if len(f) >= 2])
    elems = [f for lv in levels for f in lv]
    def inc(f, g):
        a, b = (f, g) if len(f) < len(g) else (g, f); return any(m in b and b[m] != x for m, x in a.items())
    best = []
    for order in [sorted(elems, key=len, reverse=True)] + [sorted(lv, key=len, reverse=True) + sorted([f for f in elems if not any(f is g for g in lv)], key=len, reverse=True) for lv in levels if lv]:
        cl = []
        for f in order:
            if all(inc(f, g) for g in cl): cl.append(f)
        if len(cl) > len(best): best = cl
    return len(best), len(elems)

# ------------------------------------------------------------------ 2.7 automata and 2.8 Mealy machines (all projections at once)
def canonical_tables(s, k, chunk=4096):
    """every initially-connected table (initial state 0, states numbered in order of discovery, all s states used):
    entries in row-major order (state, symbol); yields int8 arrays (F, s*k)"""
    m = s * k; total = s ** m; start = 0
    while start < total:
        ids = np.arange(start, min(total, start + chunk), dtype=np.int64); start += chunk
        T = np.zeros((len(ids), m), dtype=np.int8); x = ids.copy()
        for j in range(m - 1, -1, -1): T[:, j] = x % s; x //= s
        ok = np.ones(len(ids), dtype=bool); mx = np.zeros(len(ids), dtype=np.int64)
        for j in range(m):
            st = j // k; ok &= (mx >= st); ok &= (T[:, j] <= mx + 1); mx = np.maximum(mx, T[:, j])
        ok &= (mx == s - 1)
        if ok.any(): yield T[ok]
def onehot_groups(PRJ, names):
    cols = []; groups = {}; c0 = 0
    for nm in names:
        v, a = PRJ[nm]; M = np.zeros((len(v), a), dtype=np.float32); M[np.arange(len(v)), v] = 1; cols.append(M); groups[nm] = (c0, c0 + a); c0 += a
    return np.hstack(cols), groups
def digits_matrix(t, base):
    t = np.asarray(t, dtype=np.int64)
    if base == "zeck":
        F = [1, 2]
        while F[-1] <= t.max(): F.append(F[-1] + F[-2])
        D = np.zeros((len(t), len(F)), dtype=np.int64); r = t.copy()
        for i in range(len(F) - 1, -1, -1): take = r >= F[i]; D[take, i] = 1; r[take] -= F[i]
        return D, 2
    L = max(1, int(math.floor(math.log(max(int(t.max()), 1), base))) + 1); D = np.zeros((len(t), L), dtype=np.int64); r = t.copy()
    for i in range(L): D[:, i] = r % base; r //= base
    return D, base
def exceptions_from_states(states, s, V, groups, distinct, symbols=None, Sigma=1):
    """states (F, n) int8; symbols (n,) or None. For every projection group: n - sum over cells of max count."""
    F, n = states.shape; tot = {nm: np.zeros(F) for nm in groups}; dist = {nm: np.zeros(F) for nm in distinct}
    cells = [(j, i) for j in range(s) for i in range(Sigma)]
    for j, i in cells:
        mask = (states == j) if symbols is None else ((states == j) & (symbols[None, :] == i))
        mf = mask.astype(np.float32)
        if groups:
            cnt = mf @ V
            for nm, (a, b) in groups.items(): tot[nm] += cnt[:, a:b].max(1)
        nonempty = mask.any(1)
        for nm in distinct: dist[nm] += nonempty
    out = {nm: n - tot[nm] for nm in groups}; out.update({nm: n - dist[nm] for nm in distinct})
    return out
def automata_unit(PRJ, C, clk, base, s, small, distinct):
    t = C[clk]; D, k = digits_matrix(t, base); n = len(t)
    V, groups = onehot_groups(PRJ, small); best = {nm: (None, n + 1) for nm in list(groups) + distinct}; count = 0
    for T in canonical_tables(s, k):
        F = len(T); count += F; Tf = T.reshape(-1).astype(np.int64); bidx = (np.arange(F, dtype=np.int64) * s * k)[:, None]
        st = np.zeros((F, n), dtype=np.int64)
        for j in range(D.shape[1]): st = Tf[bidx + st * k + D[None, :, j]]
        ex = exceptions_from_states(st.astype(np.int8), s, V, groups, distinct)
        for nm, e in ex.items():
            jm = int(e.argmin())
            if e[jm] < best[nm][1]: best[nm] = (T[jm].tolist(), float(e[jm]))
    return best, count
def mealy_unit(PRJ, symbols, Sigma, s, small, distinct):
    n = len(symbols); V, groups = onehot_groups(PRJ, small); best = {nm: (None, n + 1) for nm in list(groups) + distinct}; count = 0
    for T in canonical_tables(s, Sigma):
        F = len(T); count += F; Tf = T.reshape(-1).astype(np.int64); bidx = np.arange(F, dtype=np.int64) * s * Sigma
        st = np.zeros(F, dtype=np.int64); S = np.zeros((F, n), dtype=np.int8)
        for t in range(n):
            S[:, t] = st; st = Tf[bidx + st * Sigma + symbols[t]]
        ex = exceptions_from_states(S, s, V, groups, distinct, symbols=symbols, Sigma=Sigma)
        for nm, e in ex.items():
            jm = int(e.argmin())
            if e[jm] < best[nm][1]: best[nm] = (T[jm].tolist(), float(e[jm]))
    return best, count
AUTOMATA_SMAX = {2: 5, 3: 4, 4: 3, 5: 3, 6: 3, 7: 2, 8: 2, 9: 2, 10: 2, "zeck": 5}
def split_projections(PRJ):
    small = [k for k, (v, a) in PRJ.items() if a <= 400]; large = [k for k in PRJ if k not in small]
    distinct = [k for k in large if len(np.unique(PRJ[k][0])) == len(PRJ[k][0])]
    if len(distinct) != len(large): raise SystemExit(f"large-alphabet projections with repeated values not supported exactly: {set(large) - set(distinct)}")
    return small, distinct
def slot_symbols(C):
    s = C["C3_slot"]; return np.select([s == 2, s == 4, s == 6], [0, 1, 2], 3).astype(np.int64)
def gap_symbols(C):
    g = C["gap"]; return np.select([g == 2, g == 3, g == 4, g == 5], [0, 1, 2, 3], 4).astype(np.int64)
