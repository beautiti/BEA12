#!/bin/bash
# Reproduce every committed machine output that has a pipeline, in a clean temporary copy,
# and compare byte for byte with the committed files. Exit code 0 only if everything matches.
# Usage (from anywhere): bash prereg/reproduce.sh
# Requirements: bash, git, Python 3 with numpy and openpyxl. Run time: about 3 minutes.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT
fail=0
echo "== 1. data and file fingerprints"
( cd "$ROOT" && sha256sum -c --quiet prereg/MANIFEST.sha256 ) && echo "MANIFEST: all files match" || { echo "MANIFEST: MISMATCH"; fail=1; }
echo "== 2. clean copy of the committed tree"
( cd "$ROOT" && git archive HEAD ) | tar -x -C "$W"
echo "== 3. investigation 1 pipeline"
bash "$W/examiner_recomputation/scripts/make_all.sh" > "$W/inv1.log" 2>&1
echo "== 4. investigation 2 pipeline"
bash "$W/examiner_recomputation/inv2/make_inv2.sh" > "$W/inv2.log" 2>&1
echo "== 5. investigation 7 unit tests"
( cd "$W/investigation7" && python3 -I tests.py > "$W/inv7_tests.log" 2>&1 ) && tail -1 "$W/inv7_tests.log" || { echo "inv7 tests FAILED"; fail=1; }
echo "== 6. confirmatory power table"
python3 -I "$W/prereg/power.py" 222 > "$W/prereg/power_output_222.txt"
echo "== 7. byte-for-byte comparison"
n=0; d=0
for f in examiner_recomputation/results/* examiner_recomputation/REPORT_corrected_research.md \
         examiner_recomputation/inv2/results/* examiner_recomputation/REPORT_investigation2.md \
         prereg/power_output_222.txt; do
  n=$((n+1))
  if ! cmp -s "$ROOT/$f" "$W/$f"; then echo "DIFF $f"; d=$((d+1)); fi
done
echo "compared: $n ; different: $d"
[ "$d" -eq 0 ] || fail=1
[ "$fail" -eq 0 ] && echo "REPRODUCED: all outputs identical" || { echo "NOT REPRODUCED"; exit 1; }
