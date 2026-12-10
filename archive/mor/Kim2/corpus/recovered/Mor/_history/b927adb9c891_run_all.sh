#!/usr/bin/env bash
# Full run of every script. Each script writes its complete stdout+stderr to outputs/<script>.txt. Any error stops the run.
set -euo pipefail
cd "$(dirname "$0")"
python3 -c "import sys,numpy,pandas,openpyxl;print('python',sys.version.split()[0],'numpy',numpy.__version__,'pandas',pandas.__version__,'openpyxl',openpyxl.__version__)" > outputs/env.txt
for s in s00_data s01_segments s02_spaces s03_time_claims s04_lattice_closure \
         q00_boundaries q01_table q02_union q03_time q04_A1 q05_A2 q06_A3 q07_otherdays q08_lattice q09_closure; do
  python3 code/$s.py > outputs/$s.txt 2>&1
done
python3 code/make_report.py > outputs/make_report.txt 2>&1
sha256sum data/* code/*.py run_all.sh outputs/*.txt REPORT.md > MANIFEST.sha256
