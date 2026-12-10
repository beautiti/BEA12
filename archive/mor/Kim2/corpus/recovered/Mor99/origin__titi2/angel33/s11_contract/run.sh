#!/usr/bin/env bash
# Runner for the locked contract. No time limits. Each job runs detached; its main output ends with DONE.
# A job whose main output already ends with DONE is skipped. If the machine restarts, rerun this file:
# unfinished jobs are re-executed from the start and the partial output is first renamed *_INTERRUPTED_<utc>.txt.
cd "$(dirname "$0")"
mkdir -p outputs logs
run () {   # $1 = job name, $2 = main output file, rest = arguments
  local name="$1" main="$2"; shift 2
  if [ -f "outputs/$main" ] && tail -n 1 "outputs/$main" | grep -q '^DONE$'; then echo "skip $name (DONE)"; return; fi
  if [ -f "outputs/$main" ]; then mv "outputs/$main" "outputs/${main%.txt}_INTERRUPTED_$(date -u +%Y%m%dT%H%M%SZ).txt"; fi
  echo "$name START $(date -u +%FT%TZ)" >> logs/runs.log
  python3 contract_s11.py "$@" > "logs/$name.stdout" 2>&1
  echo "$name END $(date -u +%FT%TZ) exit=$?" >> logs/runs.log
}
run comp1 comp1_out.txt comp1
run comp2 comp2_out.txt comp2
run comp3 comp3_out.txt comp3
run comp4 comp4_out.txt comp4
run comp5_lag0 comp5_lag0_out.txt comp5 --lag 0
run comp5_lag400 comp5_lag400_out.txt comp5 --lag 400
run comp5cmp comp5_compare_out.txt comp5cmp
echo "ALL DONE $(date -u +%FT%TZ)" >> logs/runs.log
