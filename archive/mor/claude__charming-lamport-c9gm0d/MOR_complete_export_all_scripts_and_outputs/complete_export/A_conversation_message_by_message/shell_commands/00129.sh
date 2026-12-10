# Improve automaton state lower bound and retest
# timestamp: 2026-11-14T06:55:05.258Z
python3 - <<'EOF'
p='t_stage2.py'; s=open(p).read()
a=s.index('    elems = []\n    for e in range(0, E + 1):'); b=s.index('    return len(clique), len(elems)')
s=s[:a]+'''    levels = []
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
'''+s[b:]
open(p,'w').write(s)
EOF
time python3 -I t_stage2.py S11 results/S11_stage01.json /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/t2test.json Abc x1 2>&1 | tail -3; python3 -c "
import json;d=json.load(open('/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/t2test.json'))
for k,v in d['S2_projections'].items(): print(k, v['classes']['2.7_automatic_c1'], v['classes']['2.7_automatic_c2'])"
