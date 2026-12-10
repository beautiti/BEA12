# 
# timestamp: 2026-11-13T19:45:41.300Z
R=results && (time ( (OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I i3_space.py $R 2000 space.json > $R/space_output.txt) & python3 -I i3_selftest3.py $R 1400 3 > $R/selftest3_output.txt; wait )) > $R/run3_log.txt 2>&1
