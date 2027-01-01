# Use sparse counting for huge alphabets; retest; resume
# timestamp: 2026-11-14T09:30:47.994Z
pkill -f "run.py S11 --subset"; sed -i 's/    if asize \* G <= 50_000_000:/    if asize * G <= max(1_000_000, 20 * len(v)):/' s_lib.py && grep -n "asize \* G <=" s_lib.py && timeout 900 python3 -I tests.py 2>&1 | tail -1 && nohup python3 -I run.py S11 --subset 150 >> outputs_subset150_log.txt 2>&1 & sleep 5; echo restarted
