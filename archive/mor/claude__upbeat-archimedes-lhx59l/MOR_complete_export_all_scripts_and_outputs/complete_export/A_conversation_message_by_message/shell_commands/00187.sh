# Rerun affected stages with final code
# timestamp: 2026-11-14T07:35:01.750Z
python3 - <<'EOF'
p='t_stage67.py'; s=open(p).read()
s=s.replace('''    tkey = np.array([f"{SLOT_NAMES[slot[i]]}-{SLOT_NAMES[slot[j]]}" for i, j in zip(I.tolist(), J.tolist())]) if same.any() else None
    r71 = {}
    keys = collections.Counter(tkey[same].tolist())
    for k, cntk in keys.most_common():
        g, c = wk_gain(same & (tkey == k)); r71[k] = dict(pairs=int(cntk), counts=c.tolist(), raw_gain_3dp=f3(g), raw_gain=g)''','''    sidx = np.nonzero(same)[0]
    tkey = np.array([f"{SLOT_NAMES[slot[I[q]]]}-{SLOT_NAMES[slot[J[q]]]}" for q in sidx.tolist()])
    r71 = {}
    for k, cntk in collections.Counter(tkey.tolist()).most_common():
        m_ = np.zeros(len(I), dtype=bool); m_[sidx[tkey == k]] = True
        g, c = wk_gain(m_); r71[k] = dict(pairs=int(cntk), counts=c.tolist(), raw_gain_3dp=f3(g), raw_gain=g)''')
open(p,'w').write(s)
EOF
(python3 -I t_stage67.py S11 results/S11_stage01.json results/S11_stage67.json > results/S11_stage67_output.txt 2>&1; python3 -I t_stage67.py FULL results/FULL_stage01.json results/FULL_stage67.json > results/FULL_stage67_output.txt 2>&1; python3 -I t_stage45.py FULL results/FULL_stage45.json results/FULL_stage01.json > results/FULL_stage45_output.txt 2>&1; python3 -I t_stage45.py S11 results/S11_stage45.json results/S11_stage01.json > results/S11_stage45_output.txt 2>&1; (time python3 -I t_stage3.py FULL results/FULL_stage01.json results/FULL_stage3.json /dev/null > results/FULL_stage3_output.txt 2>&1) 2> results/FULL_stage3_time.txt; echo SEQDONE > results/seq_done.txt) &
(time python3 -I t_stage2.py FULL results/FULL_stage01.json results/FULL_stage2.json > results/FULL_stage2_output.txt 2>&1) 2> results/FULL_stage2_time.txt &
(time python3 -I t_stage3.py S11 results/S11_stage01.json results/S11_stage3.json results/S11_recurrence_plot.png > results/S11_stage3_output.txt 2>&1) 2> results/S11_stage3_time.txt &
echo launched
