# Run stages 0-1 on full file in background
# timestamp: 2026-11-14T06:51:56.659Z
python3 - <<'EOF'
p='t_stage01.py'; s=open(p).read()
s=s.replace("c = bestr[i] + (j - i) * (lg(comb(Nm, 6)) + lg(Am)) + NB","c = bestr[i] + (j - i) * (LCB[Nm] + LGA[Am]) + NB")
s=s.replace("X, A = data[\"X\"], data[\"Abc\"]; mx = X.max(1).tolist(); am = A.tolist(); NB = lg(n) + lg(64) + lg(64)","X, A = data[\"X\"], data[\"Abc\"]; mx = X.max(1).tolist(); am = A.tolist(); NB = lg(n) + lg(64) + lg(64)\n    LCB = [lg(comb(N_, 6)) for N_ in range(65)]; LGA = [lg(a_) for a_ in range(65)]")
open(p,'w').write(s)
EOF
(time python3 -I t_stage01.py FULL results/FULL_stage01.json > results/FULL_stage01_output.txt 2>&1) 2> results/FULL_stage01_time.txt &
echo started
