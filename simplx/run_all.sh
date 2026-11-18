#!/usr/bin/env bash
# Full run of every step. Each step writes its complete stdout+stderr to outputs/. Any error stops the run.
set -euo pipefail
cd "$(dirname "$0")"
python3 -c "import sys,numpy,pandas,openpyxl;print('python',sys.version.split()[0],'numpy',numpy.__version__,'pandas',pandas.__version__,'openpyxl',openpyxl.__version__)" > outputs/env.txt
for s in s00_data s01_segments s02_spaces s03_time_claims s04_lattice_closure; do
  python3 code/$s.py > outputs/$s.txt 2>&1
done
sha256sum data/* code/*.py run_all.sh outputs/*.txt > MANIFEST.sha256
