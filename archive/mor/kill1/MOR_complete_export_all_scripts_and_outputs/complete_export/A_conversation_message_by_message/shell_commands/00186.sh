# Make FULL references regime-conditioned in stages 4-7
# timestamp: 2026-11-14T07:34:48.550Z
python3 - <<'EOF'
p='t_stage45.py'; s=open(p).read()
s=s.replace('''DS, OUT = sys.argv[1], sys.argv[2]''','''DS, OUT = sys.argv[1], sys.argv[2]
S01 = sys.argv[3] if len(sys.argv) > 3 else None''')
s=s.replace('''P("S45_dataset", DS)\n''','''P("S45_dataset", DS)
reg = np.zeros(n, dtype=np.int64)
if S01:
    s01 = json.load(open(S01))
    if "S1_6_space_regimes" in s01:
        dates_ = [str(x) for x in data["dates"]]
        for r_, sg in enumerate(s01["S1_6_space_regimes"]): reg[dates_.index(sg["first_date"]):] = r_
NREG = int(reg.max()) + 1
''',1)
s=s.replace('''    va = v.astype(np.int64); v = va.tolist(); res = {}; base = baseline(va, A_)''','''    va = v.astype(np.int64); v = va.tolist(); res = {}
    if NREG > 1: Lc0, Le0 = code_lengths(va, reg, A_); base = min(Lc0, Le0)      # FULL: reference inside each space regime
    else: base = baseline(va, A_)''')
s=s.replace('''            g = rule_gain(va, ctx, A_, warm=k - 1, base=base)[0]''','''            g = rule_gain(va, ctx * NREG + reg if NREG > 1 else ctx, A_, warm=k - 1, base=base)[0]''')
open(p,'w').write(s)

p='t_stage67.py'; s=open(p).read()
s=s.replace('''slot = C["c3_slot"]; gap = C["gap_before"]; month = C["month"]\n''','''slot = C["c3_slot"]; gap = C["gap_before"]; month = C["month"]
reg = np.zeros(n, dtype=np.int64)
if "S1_6_space_regimes" in s01:
    dates_ = [str(x) for x in data["dates"]]
    for r_, sg in enumerate(s01["S1_6_space_regimes"]): reg[dates_.index(sg["first_date"]):] = r_
NREG = int(reg.max()) + 1          # FULL: references are taken inside each space regime
''',1)
s=s.replace('''    freq = RM.mean(1); bits_per = -np.log2(np.where(freq > 0, freq, 1.0))''','''    freq_r = np.stack([RM[:, reg == r_].mean(1) for r_ in range(NREG)], 1)          # (R, regimes)
    bits_rec = -np.log2(np.where(freq_r > 0, freq_r, 1.0))[:, reg]                   # (R, n): bits of each attribute value per record''')
s=s.replace('''            impl.append(dict(premise=list(pr), conclusion=rnames[ri], support=m, raw_gain=float(m * bits_per[ri])))''','''            impl.append(dict(premise=list(pr), conclusion=rnames[ri], support=m, raw_gain=float(bits_rec[ri, ext].sum())))''')
s=s.replace('''    inter_all = (Bm[I] * Bm[J]).sum(1)
    pool = np.bincount(inter_all, minlength=7).astype(float); nl = -np.log2(np.where(pool > 0, pool / pool.sum(), 1.0))''','''    inter_all = (Bm[I] * Bm[J]).sum(1)
    pool = np.bincount(inter_all, minlength=7).astype(float)
    rp = np.zeros((NREG, 7)); okp = reg[I] == reg[J]; np.add.at(rp, (reg[I][okp], inter_all[okp]), 1)
    nlr = -np.log2(np.where(rp > 0, rp / np.maximum(rp.sum(1, keepdims=True), 1), 1.0))
    nl_pair = nlr[reg[I], inter_all]                                                  # per-pair code length, regime pooled''')
s=s.replace('''    types = collections.defaultdict(list)
    for i, j, s in zip(I[same].tolist(), J[same].tolist(), (inter_all[same]).tolist()): types[f"{SLOT_NAMES[slot[i]]}-{SLOT_NAMES[slot[j]]}"].append(s)
    r71 = {}
    for k, vals in sorted(types.items(), key=lambda kv: -len(kv[1])):
        c = np.bincount(np.array(vals), minlength=7); g = float((c * nl).sum()) - L_free_counts(c, 7)
        r71[k] = dict(pairs=len(vals), counts=c.tolist(), raw_gain_3dp=f3(g), raw_gain=g)
    c = np.bincount(inter_all[same], minlength=7); g = float((c * nl).sum()) - L_free_counts(c, 7)
    r71["all_same_week_pairs"] = dict(pairs=int(same.sum()), counts=c.tolist(), raw_gain_3dp=f3(g), raw_gain=g)''','''    same = same & (reg[I] == reg[J])
    def wk_gain(mask):
        idx = np.nonzero(mask)[0]; vals = inter_all[idx]; rg = reg[I][idx]
        Lp = float(nl_pair[idx].sum()); Le = 0.0
        for r_ in np.unique(rg): Le += L_free_counts(np.bincount(vals[rg == r_], minlength=7), 7)
        return Lp - Le, np.bincount(vals, minlength=7)
    tkey = np.array([f"{SLOT_NAMES[slot[i]]}-{SLOT_NAMES[slot[j]]}" for i, j in zip(I.tolist(), J.tolist())]) if same.any() else None
    r71 = {}
    keys = collections.Counter(tkey[same].tolist())
    for k, cntk in keys.most_common():
        g, c = wk_gain(same & (tkey == k)); r71[k] = dict(pairs=int(cntk), counts=c.tolist(), raw_gain_3dp=f3(g), raw_gain=g)
    g, c = wk_gain(same); r71["all_same_week_pairs"] = dict(pairs=int(same.sum()), counts=c.tolist(), raw_gain_3dp=f3(g), raw_gain=g)''')
open(p,'w').write(s)
EOF
python3 -c "import ast;[ast.parse(open(f).read()) for f in ['t_stage2.py','t_stage3.py','t_stage45.py','t_stage67.py']];print('ok')"
