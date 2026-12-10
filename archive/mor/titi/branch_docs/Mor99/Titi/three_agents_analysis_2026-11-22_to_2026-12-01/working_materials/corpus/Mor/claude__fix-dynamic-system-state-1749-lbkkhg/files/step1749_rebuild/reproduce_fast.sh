#!/usr/bin/env bash
# Re-runs every script that finishes in minutes and compares its output, line by line, with the
# committed output.  Lines that only report elapsed time are removed before comparing.
# Usage:  PY=/path/to/python bash reproduce_fast.sh        (python with numpy 2.x and z3-solver)
set -euo pipefail
cd "$(dirname "$0")"
PY="${PY:-python3}"
OUT="$(mktemp -d)"
norm() { sed -E -e '/^elapsed /d' -e 's/\(([0-9]+)s\)//g' -e 's/  +[0-9]+s$//' "$1"; }
fail=0
run() {   # run <committed output> <script> [args...]
  local ref="$1"; shift
  "$PY" -I -u "$@" > "$OUT/$ref" 2>&1
  if diff <(norm "$ref") <(norm "$OUT/$ref") > "$OUT/$ref.diff"; then
    echo "IDENTICAL  $ref"
  else
    echo "DIFFERENT  $ref   (see $OUT/$ref.diff)"; fail=1
  fi
}
sha256sum -c inputs.sha256
run out_C2_algebraic.txt   C2_algebraic.py
run out_C3_phi_coupling.txt C3_phi_coupling.py
run out_C4_full_state.txt  C4_full_state.py
run out_C5_operators.txt   C5_operators.py
run out_T1_garp.txt        T1_garp.py
run out_T2_control.txt     T2_enum.py --control
run out_T2_enum.txt        T2_enum.py
run out_T5_ffield.txt      T5_ffield.py
run out_T4_control.txt     T4_mealy.py --control
echo "outputs written to $OUT"
exit $fail
