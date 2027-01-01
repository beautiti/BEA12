# Fix planting and rerun
# timestamp: 2026-11-13T22:10:23.548Z
python3 - <<'EOF'
p='i4_rules.py'; s=open(p).read()
s=s.replace('''def plant_memory1(seq, asize, q):
    """with fraction q of positions following v_t = f(v_{t-1}) for one fixed table f; other positions unchanged"""
    f = {v: rng.randrange(asize) for v in range(asize)}''','''VALS = {"Abc": list(range(1, 8)), "x1": list(range(1, 33)), "S4": list(range(32)), "b7": [0, 1], "rank": list(range(187))}
def plant_memory1(seq, vals, q):
    """with fraction q of positions following v_t = f(v_{t-1}) for one fixed table f; other positions unchanged"""
    f = {v: rng.choice(vals) for v in vals}''')
s=s.replace('''def plant_date(seq, asize, q, feat):''','''def plant_date(seq, vals, q, feat):''')
s=s.replace('''            if key not in h: h[key] = rng.randrange(asize)''','''            if key not in h: h[key] = rng.choice(vals)''')
s=s.replace('''            if kind == "memory_1": pl = plant_memory1(seq, asize, q)
            else: pl = plant_date(seq, asize, q, DC[kind.split(":")[1]])''','''            if kind == "memory_1": pl = plant_memory1(seq, VALS[pname], q)
            else: pl = plant_date(seq, VALS[pname], q, DC[kind.split(":")[1]])''')
open(p,'w').write(s)
EOF
grep -n "VALS\|rng.choice" i4_rules.py | head; time python3 -I i4_rules.py results results/rules.json > results/rules_output.txt; python3 -c "
import json;d=json.load(open('results/rules.json'))
for k,v in d['T2_projection_results'].items(): print(k,v['alphabet'],v['L_free_3dp'],v['best_rule'],v['L_best_3dp'],v['gain_3dp'],v['conflict_free_rules_with_repeats'])
print(d['V1_smallest_fraction_detected'])"
