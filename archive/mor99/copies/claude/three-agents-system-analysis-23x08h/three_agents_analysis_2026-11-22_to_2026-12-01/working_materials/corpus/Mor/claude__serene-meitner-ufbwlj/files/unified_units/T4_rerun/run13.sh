#!/bin/bash
: > log_k13_exact.txt
for args in "v2 full on on cadical153 proof" "v2 split on on cadical153 proof" "v0 split off on cadical153 proof" "v2 full off on cadical153" "v2 full on on glucose4" "v0 split off on glucose4" "v0 split off off cadical153"; do
  timeout 3600 python3 t4_exact13.py $args >> log_k13_exact.txt 2>&1 || echo "[$args] exit=$? (124 = 3600s time limit, no answer)" >> log_k13_exact.txt
done
echo ALLDONE >> log_k13_exact.txt
