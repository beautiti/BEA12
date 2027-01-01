#!/bin/bash
# One command: recompute every maps3 output from angel33/data/stage2_colex_formal.csv, rebuild the item files, the report and the
# checklist, verify every output against out/SHA256SUMS, and run check_complete.py (its output goes to LOG.md via logrun).
set -e
cd "$(dirname "$0")"
for u in a_maps b_maps q_maps; do
  python3 logrun.py $u.py S1 > /dev/null
  python3 logrun.py $u.py all > /dev/null
done
python3 logrun.py make_items.py > /dev/null
python3 logrun.py make_report.py > /dev/null
(cd ../out && sha256sum -c --quiet SHA256SUMS && echo "ALL $(wc -l < SHA256SUMS) OUTPUT FILES MATCH out/SHA256SUMS")
python3 logrun.py check_complete.py
