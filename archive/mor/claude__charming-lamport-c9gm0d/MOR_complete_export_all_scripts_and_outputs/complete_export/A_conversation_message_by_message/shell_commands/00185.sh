# Make FULL references regime-conditioned in stages 2 and 3
# timestamp: 2026-11-14T07:34:22.726Z
python3 - <<'EOF'
p='t_stage2.py'; s=open(p).read()
# regime-conditioned reference for FULL
s=s.replace('''    name, v, asize, data, C, regimes = args
    n = len(v); base = baseline(v, asize); res = {}; tried = collections.Counter()''','''    name, v, asize, data, C, regimes, reg = args
    n = len(v); res = {}; tried = collections.Counter()
    gbase = baseline(v, asize)
    nreg = int(reg.max()) + 1
    # FULL: the reference is the time-free code inside each space regime, so that a rule is credited only with what it
    # adds beyond the (trivial) change of space; every context is combined with the regime id. S11: one regime.
    if nreg > 1:
        Lc, Le = code_lengths(v, reg, asize); base = min(Lc, Le)
    else: base = gbase
    _rule_gain = rule_gain
    def rule_gain(v_, ctx, asize_, warm=0, base=None):
        return _rule_gain(v_, ctx * nreg + reg if nreg > 1 else ctx, asize_, warm=warm, base=base)''')
s=s.replace('''        rec("2.10_regimes", rname, base - cost)''','''        rec("2.10_regimes", rname, gbase - cost)''')
s=s.replace('''    return name, dict(alphabet=asize, baseline_bits_3dp=f3(base), classes=res, rules_tried=dict(tried))''','''    return name, dict(alphabet=asize, baseline_bits_3dp=f3(base), global_baseline_bits_3dp=f3(gbase), regimes_in_reference=nreg, classes=res, rules_tried=dict(tried))''')
s=s.replace('''    jobs = [(k, v.astype(np.int64), int(a), data, C, regimes) for k, (v, a) in PRJ.items() if not only or k in only]''','''    reg = np.zeros(data["n"], dtype=np.int64)
    if "S1_6_space_regimes" in s01:
        for r_, sg in enumerate(s01["S1_6_space_regimes"]): reg[dates.index(sg["first_date"]):] = r_
    jobs = [(k, v.astype(np.int64), int(a), data, C, regimes, reg) for k, (v, a) in PRJ.items() if not only or k in only]''')
open(p,'w').write(s)

p='t_stage3.py'; s=open(p).read()
# 3.1: pooled reference and empirical code per regime
s=s.replace('''for mname, (vals, A_) in (metrics.items() if want("3.1") else []):
    vs = vals[order]; pool = np.bincount(vals, minlength=A_).astype(float); ppool = pool / pool.sum()
    nl = -np.log2(np.where(ppool > 0, ppool, 1.0))
    best = None; gains = []
    for h, a, b in zip(hs.tolist(), starts.tolist(), ends.tolist()):
        seg = vs[a:b]; cnt = np.bincount(seg, minlength=A_)
        Lpool = float((cnt * nl).sum()); Lemp = L_free_counts(cnt, A_); g = Lpool - Lemp; tried31 += 1''','''NREG = int(reg.max()) + 1; preg = reg[I][order]                       # regime of each pair (both records in it)
for mname, (vals, A_) in (metrics.items() if want("3.1") else []):
    vs = vals[order]; pool = np.bincount(vals, minlength=A_).astype(float)
    regpool = np.zeros((NREG, A_))
    np.add.at(regpool, (reg[I], vals), 1)
    nlr = -np.log2(np.where(regpool > 0, regpool / np.maximum(regpool.sum(1, keepdims=True), 1), 1.0))
    nl = nlr[0]
    best = None; gains = []
    for h, a, b in zip(hs.tolist(), starts.tolist(), ends.tolist()):
        seg = vs[a:b]; rg = preg[a:b]; cntr = np.zeros((NREG, A_), dtype=np.int64); np.add.at(cntr, (rg, seg), 1)
        cnt = cntr.sum(0)
        Lpool = float((cntr * nlr).sum()); Lemp = sum(L_free_counts(cntr[r_], A_) for r_ in range(NREG) if cntr[r_].sum()); g = Lpool - Lemp; tried31 += 1''')
# 3.2: contexts and reference per regime
s=s.replace('''        ctx = vi[a:b]; tgt = vj[a:b]; tried32 += 1
        g, Lr, Lb = rule_gain(tgt, ctx, A_)''','''        ctx = vi[a:b]; tgt = vj[a:b]; tried32 += 1
        if NREG > 1:
            rg = preg[a:b]; Lc0, Le0 = code_lengths(tgt, rg, A_); g, Lr, Lb = rule_gain(tgt, ctx * NREG + rg, A_, base=min(Lc0, Le0))
        else: g, Lr, Lb = rule_gain(tgt, ctx, A_)''')
# 3.5: reference per regime
s=s.replace('''    v = v.astype(np.int64); base = baseline(v, A_); res = {}
    for cname, ctx in ctxs_for(v, A_).items():
        ctx = np.asarray(ctx, dtype=np.int64); w = warm.get(cname, 1 if cname.startswith("memory1") else 0)
        g, Lr, Lb = rule_gain(v, ctx, A_, warm=w, base=base); tried35 += 1''','''    v = v.astype(np.int64); res = {}
    if NREG > 1: Lc0, Le0 = code_lengths(v, reg, A_); base = min(Lc0, Le0)
    else: base = baseline(v, A_)
    for cname, ctx in ctxs_for(v, A_).items():
        ctx = np.asarray(ctx, dtype=np.int64); w = warm.get(cname, 1 if cname.startswith("memory1") else 0)
        if NREG > 1: ctx = ctx * NREG + reg
        g, Lr, Lb = rule_gain(v, ctx, A_, warm=w, base=base); tried35 += 1''')
open(p,'w').write(s)
EOF
grep -n "NREG = int" t_stage3.py | head -2
