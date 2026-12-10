#!/usr/bin/env bash
# Last part of run_all.sh, rerun after c06 was strengthened (fibre exposure + MDL). Inputs: the c01 outputs of the full run
# (c01 code unchanged; its sha256 is in MANIFEST.sha256). Any error stops the run.
set -euo pipefail
cd "$(dirname "$0")"
python3 code/c06_excess_check.py > outputs/c06_excess_check.txt 2>&1
python3 code/make_report.py > outputs/make_report.txt 2>&1
sha256sum data/* code/*.py run_all.sh run_tail.sh outputs/*.txt outputs/*.json REPORT.md > MANIFEST.sha256
rm -f simplx_package.zip
zip -q -X -r simplx_package.zip data code/*.py run_all.sh run_tail.sh outputs REPORT.md MANIFEST.sha256
sha256sum simplx_package.zip > PACKAGE.sha256
echo RUN_TAIL_COMPLETE
