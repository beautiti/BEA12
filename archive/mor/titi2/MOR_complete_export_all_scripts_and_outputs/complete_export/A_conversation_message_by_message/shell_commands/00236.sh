# Add kernel bound, Toeplitz residual record, clean runner
# timestamp: 2026-11-14T09:24:29.707Z
python3 - <<'EOF'
p='s2.py'; s=open(p).read()
# toeplitz: record residual sizes
s=s.replace('''    span = int(t[-1] - t[0]) if t[-1] != t[0] else len(t)
    best = (0.0, None); tried = 0
    for p1 in range(2, span // 2 + 1):
        s1, fill, c1 = toeplitz_level(v, t % p1, asize, cost_sym); tried += 1
        if c1 == 0:
            s2, rule2, n2 = full_level2; tried += n2
        else:
            vr = v[~fill]; r = len(vr); s2, rule2 = 0.0, None; idx = np.arange(r)''','''    span = int(t[-1] - t[0]) if t[-1] != t[0] else len(t)
    best = (0.0, None); tried = 0; rdist = collections.Counter()
    for p1 in range(2, span // 2 + 1):
        s1, fill, c1 = toeplitz_level(v, t % p1, asize, cost_sym); tried += 1
        if c1 == 0:
            s2, rule2, n2 = full_level2; tried += n2; rdist[len(v)] += 1
        else:
            vr = v[~fill]; r = len(vr); s2, rule2 = 0.0, None; idx = np.arange(r); rdist[r] += 1''')
s=s.replace('''        if tot > best[0]: best = (tot, f"p1={p1} ({c1} classes) {rule2 or ''}".strip())
    return best, tried''','''        if tot > best[0]: best = (tot, f"p1={p1} ({c1} classes) {rule2 or ''}".strip())
    return best, tried, dict(rdist)''')
s=s.replace('''            (g, rule), tr = toeplitz_search(v, C[clk], asize, cost_sym, full2); tried[f"2.5_{clk}"] += tr
            res[f"2.5_{clk}"] = dict(rule=rule, raw_gain=float(g))''','''            (g, rule), tr, rdist = toeplitz_search(v, C[clk], asize, cost_sym, full2); tried[f"2.5_{clk}"] += tr
            res[f"2.5_{clk}"] = dict(rule=rule, raw_gain=float(g), residual_sizes={str(k): c for k, c in rdist.items()}, span=int(C[clk][-1] - C[clk][0]))''')
# kernel lower bound
s=s.replace('''    for k in res: res[k]["raw_gain_3dp"] = f3(res[k]["raw_gain"])
    return dict(alphabet=int(asize), baseline_bits=float(base), classes=res), dict(tried)''','''    for k in res: res[k]["raw_gain_3dp"] = f3(res[k]["raw_gain"])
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
    return len(best), len(elems)''')
open(p,'w').write(s)

p='run.py'; s=open(p).read()
s=s.replace('''                e = rec["result"][nm]["exceptions"]; cost = lg(cnt) + s * (s2.AUTOMATA_SMAX and 1) * 0 + (s if unit_prefix == "automata" else s * (4 if u.startswith("slot") else 5)) * lg(asz) + exc_code(n, int(e), asz)''','''                e = rec["result"][nm]["exceptions"]
                outputs = s if unit_prefix == "automata" else s * (4 if u.startswith("slot") else 5)       # one output per state / per (state, input)
                cost = lg(cnt) + outputs * lg(asz) + exc_code(n, int(e), asz)''')
s=s.replace('''            out[item][nm] = best''','''            if item == "2.7": best["kernel_lower_bounds"] = L["result"]["kernel_lower_bounds"]
            out[item][nm] = best''')
s=s.replace('''        kern = {}
        for nm, (v, asz) in PRJ.items():                       # 2.7: exact kernel lower bound on the number of states
            kern[nm] = {f"{clk}_base{b}": s2_kernel for clk in ("C1", "C2") for b in list(range(2, 11)) + ["zeck"] for s2_kernel in [None]}
''','')
s=s.replace('''                for nm in P2:
                    base = o2["2.1"][nm]["baseline_bits"]
                    gains = [r["raw_gain"] for k_, r in itertools.chain.from_iterable(((k2, r2) for k2, r2 in o2[it].items() if k2 == nm or k2.startswith(nm + "|")) for it in ("2.2", "2.3", "2.4", "2.5", "2.6", "2.7", "2.8", "2.9"))]
                    seg_codes[nm] += base - max([0.0] + gains)''','''                for nm in P2:
                    base = o2["2.1"][nm]["baseline_bits"]; gains = []
                    for it in ("2.2", "2.3", "2.4", "2.5", "2.6", "2.7", "2.8", "2.9"):
                        for k2, r2 in o2[it].items():
                            if k2 == nm or k2.startswith(nm + "|"): gains.append(r2["raw_gain"])
                    seg_codes[nm] += base - max([0.0] + gains)''')
open(p,'w').write(s)
EOF
python3 -c "import ast;[ast.parse(open(f).read()) for f in ['run.py','s2.py']];print('ok')"
