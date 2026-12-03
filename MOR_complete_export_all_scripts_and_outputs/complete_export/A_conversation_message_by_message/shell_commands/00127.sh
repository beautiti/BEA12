# Test stage 2 on three projections
# timestamp: 2026-11-14T06:53:32.595Z
time python3 -I t_stage2.py S11 results/S11_stage01.json /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/t2test.json Abc b7 x1 2>&1 | tail -5; cat results/FULL_stage01_time.txt 2>/dev/null; tail -2 results/FULL_stage01_output.txt
