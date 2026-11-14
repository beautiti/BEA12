#!/usr/bin/env python3
"""Protocol stage 2: the values as a function of time - nested classes, on every clock.
For every projection and every rule the RAW gain (time-free reference code minus rule code, bits) is recorded together
with the number of rules tried; the selection cost log2(R_total) is applied globally in t_aggregate.py.
Usage: python3 -I t_stage2.py <S11|FULL> <stage01.json> <out.json> [projection ...]"""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_lib import *
from multiprocessing import Pool

PRIMES = [p for p in range(2, 100) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
NR = 5003                                                    # rotation grid: alpha = j / NR (prime, larger than every period tested on S11)

# ----------------------------------------------------------------- context families
def periodic_family(c, pmax):
    for p in range(2, pmax + 1): yield f"p{p}", c % p
def week_slot_family(C, pmax):
    for p in range(1, pmax + 1): yield f"weekmod{p}_slot", (C["c3_week"] % p) * 7 + C["c3_slot"]
def crt_family(c, pmax):
    for i, p in enumerate(PRIMES):
        for q in PRIMES[i + 1:]:
            if p * q > pmax: yield f"crt{p}x{q}", c % (p * q)
def rotation_family(c):
    for j in range(1, NR):
        r = (j * c) % NR
        for K in (2, 3, 4, 6): yield f"rot{j}/{NR}_K{K}", (K * r) // NR
def calendar_family(data, C):
    yield "year", C["year"]; yield "month", C["month"]; yield "day_of_month", C["dom"]; yield "day_of_year", C["doy"]
    yield "month_day", C["month"] * 32 + C["dom"]
    s = [f"{x.day:02d}{x.month:02d}{x.year:04d}" for x in data["dates"]]
    for i in range(8): yield f"date_digit{i+1}_DDMMYYYY", np.array([int(t[i]) for t in s])
    yield "date_digit_sum", np.array([sum(int(ch) for ch in t) for t in s])
    ddmm = np.array([int(t) for t in s]); ymd = np.array([int(x.strftime("%Y%m%d")) for x in data["dates"]])
    for p in range(2, 201): yield f"DDMMYYYY_mod{p}", ddmm % p
    for p in range(2, 201): yield f"YYYYMMDD_mod{p}", ymd % p

# ----------------------------------------------------------------- class 2.3: low-degree polynomials over GF(q)
def poly_best(tq, yq, q, k):
    """max agreement of y = P(t) mod q over all polynomials of degree <= k; t, y already reduced mod q"""
    cnt = np.zeros((q, q), dtype=np.int64); np.add.at(cnt, (tq, yq), 1)
    coefs = np.array(list(itertools.product(range(q), repeat=k + 1)), dtype=np.int64)       # (q^(k+1), k+1)
    r = np.arange(q); powers = np.stack([r ** i % q for i in range(k + 1)], 1)             # (q, k+1)
    vals = (coefs @ powers.T) % q                                                         # (npoly, q)
    agree = cnt[r[None, :], vals].sum(1)
    return int(agree.max()), len(coefs)
def exc_code(n, e, asize): return lg(n + 1) + lcomb(n, e) + e * lg(max(asize - 1, 1))

# ----------------------------------------------------------------- class 2.5: Toeplitz level 1
def toeplitz_gain(v, ctx, asize, base):
    uc, inv = np.unique(ctx, return_inverse=True); G = len(uc)
    cnt = np.bincount(inv * asize + v, minlength=G * asize).reshape(G, asize); mg = cnt.sum(1)
    const = (mg >= 3) & (cnt.max(1) == mg)
    c = int(const.sum())
    if c == 0: return None
    rest = ~const[inv]
    cost = lcomb(G, c) + c * lg(asize) + (baseline(v[rest], asize) if rest.any() else 0.0)
    return base - cost, c

# ----------------------------------------------------------------- class 2.7: automatic (kernel lower bound on states)
def digits_base(t, k):
    out = []
    while t: out.append(t % k); t //= k
    return out
def digits_zeck(t):
    F = [1, 2]
    while F[-1] <= t: F.append(F[-1] + F[-2])
    ds = [0] * len(F)
    for i in range(len(F) - 1, -1, -1):
        if F[i] <= t: ds[i] = 1; t -= F[i]
    while ds and ds[-1] == 0: ds.pop()
    return ds
def kernel_lower_bound(tvals, v, base):
    """greedy set of pairwise-incompatible kernel elements (suffix of e low digits -> partial function of the
    remaining high digits); every automaton needs one state per such element"""
    digs = [digits_zeck(int(t)) if base == "zeck" else digits_base(int(t), base) for t in tvals]
    E = max(len(x) for x in digs)
    levels = []
    for e in range(0, E + 1):
        grp = collections.defaultdict(dict)
        for ds, val in zip(digs, v.tolist()):
            suf = tuple(ds[:e]) + (0,) * max(0, e - len(ds)); hi = tuple(ds[e:])
            grp[suf][hi] = val
        levels.append([f for f in grp.values() if len(f) >= 2])
    elems = [f for lv in levels for f in lv]
    def incompatible(f, g):
        a, b = (f, g) if len(f) < len(g) else (g, f)
        return any(m in b and b[m] != val for m, val in a.items())
    def greedy(order):
        cl = []
        for f in order:
            if all(incompatible(f, g) for g in cl): cl.append(f)
        return cl
    best = []
    # several deterministic seeds: all elements by size, and each level first followed by the rest
    seeds = [sorted(elems, key=len, reverse=True)]
    for lv in levels:
        if lv: seeds.append(sorted(lv, key=len, reverse=True) + sorted([f for f in elems if not any(f is g for g in lv)], key=len, reverse=True))
    for order in seeds:
        cl = greedy(order)
        if len(cl) > len(best): best = cl
    clique = best
    return len(clique), len(elems)
def automaton_cost(s, k, asize): return s * k * lg(s) + s * lg(asize) - LF(s)

# ----------------------------------------------------------------- class 2.8: Mealy machines driven by a clock symbol
def mealy_best(y, inp, Sigma, s, asize):
    n = len(y); sS = s * Sigma
    F = s ** sS
    trans = np.array(list(itertools.product(range(s), repeat=sS)), dtype=np.int8) if F <= 2 ** 20 else None
    Far = np.arange(F, dtype=np.int64); state = np.zeros(F, dtype=np.int64)
    if asize == 2:
        tot = np.zeros(F * sS, dtype=np.int32); ones = np.zeros(F * sS, dtype=np.int32)
    else:
        cnt = np.zeros(F * sS * asize, dtype=np.int32)
    tflat = trans.reshape(-1).astype(np.int64)
    for t in range(n):
        idx = Far * sS + state * Sigma + inp[t]
        if asize == 2: tot[idx] += 1; ones[idx] += int(y[t])
        else: cnt[idx * asize + int(y[t])] += 1
        state = tflat[idx]
    if asize == 2:
        tot = tot.reshape(F, sS); ones = ones.reshape(F, sS); e = np.minimum(ones, tot - ones).sum(1)
    else:
        c3 = cnt.reshape(F, sS, asize); e = n - c3.max(2).sum(1)
    emin = int(e.min()); fbest = int(e.argmin())
    cost = sS * lg(s) + sS * lg(asize) + exc_code(n, emin, asize)
    return cost, emin, F, trans[fbest].tolist()

# ----------------------------------------------------------------- per projection
def work(args):
    name, v, asize, data, C, regimes, reg = args
    n = len(v); res = {}; tried = collections.Counter()
    gbase = baseline(v, asize)
    nreg = int(reg.max()) + 1
    # FULL: the reference is the time-free code inside each space regime, so that a rule is credited only with what it
    # adds beyond the (trivial) change of space; every context is combined with the regime id. S11: one regime.
    if nreg > 1:
        Lc, Le = code_lengths(v, reg, asize); base = min(Lc, Le)
    else: base = gbase
    def rg_(v_, ctx, asize_, warm=0, base=None):
        return rule_gain(v_, ctx * nreg + reg if nreg > 1 else ctx, asize_, warm=warm, base=base)
    def rec(cls, rule, gain, extra=None):
        tried[cls] += 1
        b = res.get(cls)
        if b is None or gain > b["raw_gain"]: res[cls] = dict(rule=rule, raw_gain=gain, **(extra or {}))
    span = int(C["c1_day"][-1]); W = int(C["c3_week"].max()) + 1
    # 2.2 periodic on clocks 1, 2, 3
    for clk, c, pmax in (("c1", C["c1_day"], span // 2), ("c2", C["c2_event"], n // 2)):
        for rule, ctx in periodic_family(c, pmax): rec(f"2.2_periodic_{clk}", rule, rg_(v, ctx, asize, base=base)[0])
        for rule, ctx in crt_family(c, pmax): rec(f"2.4_crt_{clk}", rule, rg_(v, ctx, asize, base=base)[0])
        for p in range(2, min(pmax, 400) + 1):
            tg = toeplitz_gain(v, c % p, asize, base); tried[f"2.5_toeplitz_{clk}"] += 1
            if tg is not None:
                b = res.get(f"2.5_toeplitz_{clk}")
                if b is None or tg[0] > b["raw_gain"]: res[f"2.5_toeplitz_{clk}"] = dict(rule=f"p{p}", raw_gain=tg[0], constant_classes=tg[1])
    for rule, ctx in week_slot_family(C, W // 2): rec("2.2_periodic_c3", rule, rg_(v, ctx, asize, base=base)[0])
    # 2.3 low-degree polynomials over GF(q) of the projection reduced mod q (reference: best constant, same code)
    if asize > 2:
        for clk, c in (("c1", C["c1_day"]), ("c2", C["c2_event"])):
            for q in [p for p in PRIMES if p <= 37]:
                yq = v % q; tq = c % q
                a0, _ = poly_best(tq, yq, q, 0); L0 = lg(q) + exc_code(n, n - a0, q)
                for k in (1, 2):
                    a, npoly = poly_best(tq, yq, q, k); Lk = (k + 1) * lg(q) + exc_code(n, n - a, q)
                    tried[f"2.3_poly_{clk}"] += npoly
                    g = L0 - Lk
                    b = res.get(f"2.3_poly_{clk}")
                    if b is None or g > b["raw_gain"]: res[f"2.3_poly_{clk}"] = dict(rule=f"mod{q}_deg{k}", raw_gain=g, agreements=a, best_constant_agreements=a0)
    # 2.6 rotations on the circular clock derived from c1
    for rule, ctx in rotation_family(C["c1_day"]): rec("2.6_rotation_c4", rule, rg_(v, ctx, asize, base=base)[0])
    # 2.7 automatic sequences: kernel lower bound -> upper bound on the gain
    for clk, c in (("c1", C["c1_day"]), ("c2", C["c2_event"])):
        best = None
        for bse in list(range(2, 11)) + ["zeck"]:
            lb, ne = kernel_lower_bound(c, v, bse); kk = 2 if bse == "zeck" else bse
            gub = base - automaton_cost(lb, kk, asize); tried[f"2.7_automatic_{clk}"] += 1
            if best is None or gub > best["raw_gain"]: best = dict(rule=f"base_{bse}", raw_gain=gub, states_lower_bound=lb, kernel_elements=ne, is_upper_bound=True)
        res[f"2.7_automatic_{clk}"] = best
    # 2.8 Mealy machines (s = 2 for every projection; s = 3 for binary projections), inputs: slot class / gap class
    slot = C["c3_slot"]; slot_cls = np.select([slot == 2, slot == 4, slot == 6], [0, 1, 2], 3)
    gp = C["gap_before"]; gap_cls = np.select([gp == 2, gp == 3, gp == 4, gp == 5], [0, 1, 2, 3], 4)
    for iname, inp, Sig in (("slot", slot_cls, 4), ("gap", gap_cls, 5)):
        for s in ((2, 3) if (asize == 2 and iname == "slot") else (2,)):
            cost, emin, F, tb = mealy_best(v, inp, Sig, s, asize)
            tried[f"2.8_mealy"] += F
            g = base - cost; b = res.get("2.8_mealy")
            if b is None or g > b["raw_gain"]: res["2.8_mealy"] = dict(rule=f"{s}states_input_{iname}", raw_gain=g, exceptions=emin)
    # 2.9 calendar clock
    for rule, ctx in calendar_family(data, C): rec("2.9_calendar_c5", rule, rg_(v, ctx, asize, base=base)[0])
    # 2.10 regimes: time-free code inside each regime + boundary cost, against one regime
    for rname, bounds in regimes.items():
        cuts = [0] + bounds + [n]; cost = len(bounds) * lg(n)
        cost += sum(baseline(v[a:b], asize) for a, b in zip(cuts[:-1], cuts[1:]) if b > a)
        rec("2.10_regimes", rname, gbase - cost)
    for k in res: res[k]["raw_gain_3dp"] = f3(res[k]["raw_gain"])
    return name, dict(alphabet=asize, baseline_bits_3dp=f3(base), global_baseline_bits_3dp=f3(gbase), regimes_in_reference=nreg, classes=res, rules_tried=dict(tried))

if __name__ == "__main__":
    DS, S01, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; only = sys.argv[4:]
    data = load(DS); C = clocks(data); PRJ = projections(data); s01 = json.load(open(S01))
    dates = [str(x) for x in data["dates"]]
    def idx_of_week(sunday):
        import datetime as dt
        s = dt.date.fromisoformat(sunday).toordinal()
        return int(np.searchsorted(data["d"], s))
    regimes = {"weekly_pattern_segments": [idx_of_week(sg["first_week_sunday"]) for sg in s01["S1_6_weekly_pattern_segments"][1:]]}
    if "S1_6_space_regimes" in s01:
        regimes["space_regimes"] = [dates.index(sg["first_date"]) for sg in s01["S1_6_space_regimes"][1:]]
        regimes["space_and_weekly"] = sorted(set(regimes["space_regimes"]) | set(regimes["weekly_pattern_segments"]))
    reg = np.zeros(data["n"], dtype=np.int64)
    if "S1_6_space_regimes" in s01:
        for r_, sg in enumerate(s01["S1_6_space_regimes"]): reg[dates.index(sg["first_date"]):] = r_
    jobs = [(k, v.astype(np.int64), int(a), data, C, regimes, reg) for k, (v, a) in PRJ.items() if not only or k in only]
    out = {}
    with Pool(4) as pool:
        for name, r in pool.imap_unordered(work, jobs):
            out[name] = r
            top = max(r["classes"].items(), key=lambda kv: kv[1]["raw_gain"])
            print(f"{name}: best class {top[0]} rule {top[1]['rule']} raw gain {top[1]['raw_gain_3dp']}", flush=True)
    res = {"S2_dataset": DS, "S2_regime_boundaries": regimes, "S2_projections": dict(sorted(out.items()))}
    tot = collections.Counter()
    for r in out.values(): tot.update(r["rules_tried"])
    res["S2_rules_tried_by_class"] = dict(tot); res["S2_rules_tried_total"] = int(sum(tot.values()))
    print("S2_rules_tried_total =", res["S2_rules_tried_total"])
    save(OUT, res)
