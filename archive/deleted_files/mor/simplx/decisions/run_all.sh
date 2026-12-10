#!/usr/bin/env bash
# Runs every decision script on S11; each writes its full output to outputs/<name>.txt. First error stops the run.
set -euo pipefail
cd "$(dirname "$0")"
for s in d01_names d02_dimension_of_state d03_mod_L31 d04_Q d05_weekday_labels d06_D37 d07_weight_vector_name d08_sparsity d09_order_threshold d10_law_with_exceptions; do
  python3 -I $s.py > outputs/$s.txt 2>&1
done
sha256sum dlib.py d*.py run_all.sh outputs/*.txt DECISIONS.md > MANIFEST.sha256
rm -f decisions_package.zip
zip -q -X decisions_package.zip dlib.py d*.py run_all.sh outputs/*.txt DECISIONS.md MANIFEST.sha256
sha256sum decisions_package.zip > PACKAGE.sha256
echo RUN_ALL_COMPLETE
