# 
# timestamp: 2026-11-13T19:42:47.300Z
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I -c "
import cProfile,pstats,sys
sys.argv=['i3_space.py','results','1','space_test.json']
cProfile.run(open('i3_space.py').read(),'/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/prof')
" > /dev/null 2>&1; python3 -c "
import pstats; p=pstats.Stats('/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/prof'); p.sort_stats('tottime').print_stats(12)" | tail -22
