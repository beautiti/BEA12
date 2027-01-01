# Make forbidden-word gain content-aware
# timestamp: 2026-11-14T07:00:52.979Z
python3 - <<'EOF'
p='t_stage45.py'; s=open(p).read()
old_start=s.index("for pname, (v, A_) in (PRJ.items() if want(\"4.2\") else []):")
old_end=s.index('P("S4_2_forbidden_words", r42)')
new='''for pname, (v, A_) in (PRJ.items() if want("4.2") else []):
    va = v.astype(np.int64); v = va.tolist(); res = {}; base = baseline(va, A_)
    for k in range(1, 12):
        if A_ ** k > 4 * n: break
        words = collections.Counter(tuple(v[i:i + k]) for i in range(n - k + 1)); win = n - k + 1
        miss = A_ ** k - len(words); forced = max(0, A_ ** k - win)
        edges = len(set(tuple(v[i:i + k + 1]) for i in range(n - k)))
        # a forbidden word w = (u, a) means symbol a never follows context u: the memory-(k-1) conditional code
        # exploits exactly this, against the time-free code of the same values (content-aware reference)
        if k >= 2:
            ctx = np.zeros(n, dtype=np.int64)
            for j in range(1, k): ctx = ctx * A_ + np.r_[[0] * j, va[:-j]]
            g = rule_gain(va, ctx, A_, warm=k - 1, base=base)[0]
        else: g = 0.0
        res[f"k{k}"] = dict(possible=A_ ** k, observed=len(words), missing=miss, forced_missing=forced,
                            rauzy_vertices=len(words), rauzy_edges=edges, raw_gain_3dp=f3(g), raw_gain=g)
    if res: r42[pname] = res
'''
s=s[:old_start]+new+s[old_end:]
open(p,'w').write(s)
EOF
T_SECTIONS=4.2 python3 -I t_stage45.py S11 /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/t45.json >/dev/null 2>&1; python3 -c "
import json;d=json.load(open('/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/t45.json'))
print(max((x['raw_gain'],p,k) for p,v in d['S4_2_forbidden_words'].items() for k,x in v.items()))"
