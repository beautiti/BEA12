# 
# timestamp: 2026-11-13T19:12:32.165Z
pkill -f i3_selftest2.py; pkill -f i3_order2.py; sleep 1; cd /home/user/Mor/investigation3 && python3 - <<'EOF'
p="i3_selftest2.py"; s=open(p).read()
s=s.replace("procs = {}\nfor nm, (x, a) in seqs.items():","env = dict(os.environ, OMP_NUM_THREADS=\"1\", OPENBLAS_NUM_THREADS=\"1\", MKL_NUM_THREADS=\"1\")   # one thread per run: runs are parallel\nprocs = {}\nfor nm, (x, a) in seqs.items():")
s=s.replace("stdout=open(os.path.join(sub, \"order2_output.txt\"), \"w\"), stderr=subprocess.STDOUT))","stdout=open(os.path.join(sub, \"order2_output.txt\"), \"w\"), stderr=subprocess.STDOUT, env=env))")
open(p,"w").write(s)
EOF
grep -n "env" i3_selftest2.py | head; rm -rf results/selftest2
