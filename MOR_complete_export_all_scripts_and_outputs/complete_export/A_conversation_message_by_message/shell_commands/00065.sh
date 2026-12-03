# 
# timestamp: 2026-11-13T19:42:55.643Z
time (OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I i3_space.py results 20 space_test.json | grep -E "W0_sec|permutations") ; rm -f results/space_test.json
