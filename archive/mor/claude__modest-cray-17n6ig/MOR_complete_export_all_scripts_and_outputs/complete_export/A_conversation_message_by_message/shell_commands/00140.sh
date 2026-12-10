# Fix KK and Johnson bound, rerun
# timestamp: 2026-11-14T07:00:08.159Z
python3 - <<'EOF'
p='t_stage67.py'; s=open(p).read()
s=s.replace("rem -= comb(a, kk); res += comb(a, kk - (k - t)); kk -= 1","rem -= comb(a, kk); res += comb(a, kk - (k - t)) if kk - (k - t) >= 0 else 0; kk -= 1")
s=s.replace("johnson_packing = (N // 6) * ((N - 1) // 5) if N else 0","johnson_packing = (N * ((N - 1) // 5)) // 6        # Johnson bound floor(v/k * floor((v-1)/(k-1)))")
open(p,'w').write(s)
EOF
python3 -I t_stage67.py S11 results/S11_stage01.json results/S11_stage67.json > results/S11_stage67_output.txt 2>&1; tail -3 results/S11_stage67_output.txt | cut -c1-200; python3 -c "
import json;d=json.load(open('results/S11_stage67.json'))
print(d['S6_1_top_implications'][:3]); print(d['S7_1_same_week']['all_same_week_pairs'], d['S7_1_same_week'].get('Tue-Sat'))
for t,v in d['S7_3_shadows_coverings'].items(): print(t, v['schonheim_lower_bound'], v['first_prefix_covering_all'], v['prefix_curve']['m100'])
print(d['S6_2_weekly_series'][:2])"
