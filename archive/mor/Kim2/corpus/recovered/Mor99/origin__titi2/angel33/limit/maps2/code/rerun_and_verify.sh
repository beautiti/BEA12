#!/bin/bash
# One command: recompute every maps2 output from angel33/data/stage2_colex_formal.csv (SHA-256 checked on load)
# and compare every output file with the SHA-256 values stored in out/SHA256SUMS.
set -e
cd "$(dirname "$0")"
for u in m1 m2 m3; do
  python3 logrun.py $u.py S1 > /dev/null
  python3 logrun.py $u.py all > /dev/null
done
cd ../out && sha256sum -c --quiet SHA256SUMS && echo "ALL $(wc -l < SHA256SUMS) OUTPUT FILES MATCH out/SHA256SUMS"
