# Sort record numbers, rerun stage 1, relaunch FULL stage 2, show S11 stage 3
# timestamp: 2026-11-14T07:30:23.662Z
python3 - <<'EOF'
p='t_lib.py'; s=open(p).read()
s=s.replace('''    X = np.array([r["x"] for r in recs], dtype=np.int64)''','''    raw = np.array([r["x"] for r in recs], dtype=np.int64)
    X = np.sort(raw, axis=1)                                     # a record is a 6-subset; its order in the file carries no meaning
    unsorted = int((raw != X).any(1).sum())''')
s=s.replace('''    return dict(dataset=dataset, d=D, X=X, Abc=A, dates=dates, ids=[r["id"] for r in recs], n=len(recs))''','''    return dict(dataset=dataset, d=D, X=X, Abc=A, dates=dates, ids=[r["id"] for r in recs], n=len(recs), rows_reordered=unsorted)''')
open(p,'w').write(s)
p='t_stage01.py'; s=open(p).read()
s=s.replace('P("S0_strictly_increasing", bool(np.all(np.diff(d) > 0)))','P("S0_strictly_increasing", bool(np.all(np.diff(d) > 0)))\nP("S0_rows_whose_numbers_were_not_in_increasing_order_and_were_sorted", data.get("rows_reordered", 0))')
open(p,'w').write(s)
EOF
python3 -I t_stage01.py FULL results/FULL_stage01.json > results/FULL_stage01_output.txt 2>&1 && python3 -I t_stage01.py S11 results/S11_stage01.json > results/S11_stage01_output.txt 2>&1 && grep sorted results/*_stage01_output.txt
(time python3 -I t_stage2.py FULL results/FULL_stage01.json results/FULL_stage2.json > results/FULL_stage2_output.txt 2>&1) 2> results/FULL_stage2_time.txt &
cat results/S11_stage3_time.txt; grep -v "^ " results/S11_stage3_output.txt | cut -c1-200
