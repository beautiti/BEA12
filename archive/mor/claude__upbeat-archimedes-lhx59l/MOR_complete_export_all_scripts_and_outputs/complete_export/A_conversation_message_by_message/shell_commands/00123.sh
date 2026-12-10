# Fix regime model and rerun S11 stage 1
# timestamp: 2026-11-14T06:51:30.729Z
python3 - <<'EOF'
p='t_stage01.py'; s=open(p).read()
s=s.replace('''def seg_cost_table():
    cost = {}
    for i in range(W):
        cnt = collections.Counter(); mode = 0
        for j in range(i, W):
            cnt[patl[j]] += 1; mode = max(mode, cnt[patl[j]]); m = j - i + 1; e = m - mode
            cost[(i, j)] = 7 + lg(m + 1) + lcomb(m, e) + e * 7
    return cost''','''def seg_cost_table():
    """cost of a segment = order-free enumerative code of its weekly patterns (alphabet: the 128 subsets of 7 slots)"""
    cost = {}
    for i in range(W):
        cnt = collections.Counter(); slf = 0.0
        for j in range(i, W):
            c0 = cnt[patl[j]]; slf += LF(c0 + 1) - LF(c0); cnt[patl[j]] = c0 + 1; m = j - i + 1
            cost[(i, j)] = lcomb(m + 127, 127) + LF(m) - slf
    return cost''')
s=s.replace('''    c = collections.Counter(patl[i:j + 1]); mp, mc = c.most_common(1)[0]
    seg_out.append(dict(first_week_sunday=week_date(i), last_week_sunday=week_date(j), weeks=j - i + 1,
                        canonical_slots=[SLOT_NAMES[s] for s in range(7) if mp >> s & 1],
                        weeks_matching=mc, weeks_other=j - i + 1 - mc))''','''    c = collections.Counter(patl[i:j + 1]); m = j - i + 1
    slot_weeks = {SLOT_NAMES[s]: sum(1 for q in patl[i:j + 1] if q >> s & 1) for s in range(7)}
    seg_out.append(dict(first_week_sunday=week_date(i), last_week_sunday=week_date(j), weeks=m,
                        weeks_with_slot=slot_weeks,
                        canonical_slots=[k for k, v in slot_weeks.items() if 2 * v >= m],
                        most_common_patterns=[dict(slots=[SLOT_NAMES[s] for s in range(7) if q >> s & 1], weeks=v) for q, v in c.most_common(4)]))''')
s=s.replace("# 1.7 anomalies: records whose slot is not in their segment's canonical pattern","# 1.7 anomalies: records whose slot is used in fewer than half of their segment's weeks")
open(p,'w').write(s)
EOF
python3 -I t_stage01.py S11 results/S11_stage01.json > results/S11_stage01_output.txt 2>&1; grep -E "S1_6_bits|S1_6_segments =|S1_7_rec" results/S11_stage01_output.txt; python3 -c "
import json;d=json.load(open('results/S11_stage01.json'));[print(s['first_week_sunday'],s['last_week_sunday'],s['weeks'],s['canonical_slots'],s['weeks_with_slot']) for s in d['S1_6_weekly_pattern_segments']]"
