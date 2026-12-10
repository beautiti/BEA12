# 
# timestamp: 2026-11-13T19:44:10.529Z
time python3 -I i3_selftest3.py results 3 4 2>&1 | tail -14 | cut -c1-200; rm -rf results/selftest3 results/selftest3.json
