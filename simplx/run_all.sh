#!/usr/bin/env bash
# Full run of every script. Each script writes its complete stdout+stderr to outputs/<script>.txt. Any error stops the run.
set -euo pipefail
cd "$(dirname "$0")"
python3 -c "import sys,numpy,pandas,openpyxl;print('python',sys.version.split()[0],'numpy',numpy.__version__,'pandas',pandas.__version__,'openpyxl',openpyxl.__version__)" > outputs/env.txt
for s in s00_data s01_segments s02_spaces s03_time_claims s04_lattice_closure \
         q00_boundaries q01_table q02_union q03_time q04_A1 q05_A2 q06_A3 q07_otherdays q08_lattice q09_closure \
         c00_assumptions c02_modular c03_promotion c04_homomesy c05_criteria; do
  python3 code/$s.py > outputs/$s.txt 2>&1
done
# the four long polynomial runs (degrees 1..7, all primes <= 53 and Q) in parallel; each must succeed
pids=()
for v in V1 V2; do for k in static dynamic; do
  python3 code/c01_poly.py $v $k > outputs/c01_poly_${v}_${k}.txt 2>&1 & pids+=($!)
done; done
for p in "${pids[@]}"; do wait $p; done
python3 code/c06_excess_check.py > outputs/c06_excess_check.txt 2>&1
python3 code/make_report.py > outputs/make_report.txt 2>&1
sha256sum data/* code/*.py run_all.sh outputs/*.txt outputs/*.json REPORT.md > MANIFEST.sha256
rm -f simplx_package.zip
zip -q -X -r simplx_package.zip data code/*.py run_all.sh outputs REPORT.md MANIFEST.sha256
sha256sum simplx_package.zip > PACKAGE.sha256
echo RUN_ALL_COMPLETE
