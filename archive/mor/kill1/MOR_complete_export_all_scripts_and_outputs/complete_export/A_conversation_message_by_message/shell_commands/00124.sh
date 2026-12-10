# Use slot-wise segment model and rerun
# timestamp: 2026-11-14T06:51:43.921Z
python3 - <<'EOF'
p='t_stage01.py'; s=open(p).read()
a=s.index('def seg_cost_table():'); b=s.index('cost = seg_cost_table()')
s=s[:a]+'''def seg_cost_table():
    """cost of a segment: for each of the 7 slots, which of the segment's m weeks contain it, coded enumeratively
    (log2(m+1) for the count + log2 C(m, count) for the positions)"""
    bits = [[(q >> sl) & 1 for q in patl] for sl in range(7)]
    cost = {}
    for i in range(W):
        k = [0] * 7
        for j in range(i, W):
            m = j - i + 1
            for sl in range(7): k[sl] += bits[sl][j]
            cost[(i, j)] = sum(lg(m + 1) + lcomb(m, k[sl]) for sl in range(7))
    return cost
'''+s[b:]
open(p,'w').write(s)
EOF
time python3 -I t_stage01.py S11 results/S11_stage01.json > results/S11_stage01_output.txt 2>&1; grep -E "S1_6_bits|S1_6_segments =|S1_7_rec|Error" results/S11_stage01_output.txt; python3 -c "
import json;d=json.load(open('results/S11_stage01.json'));[print(s['first_week_sunday'],s['last_week_sunday'],s['weeks'],s['canonical_slots'],s['weeks_with_slot']) for s in d['S1_6_weekly_pattern_segments']]"
