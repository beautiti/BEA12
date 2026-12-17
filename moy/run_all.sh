#!/usr/bin/env bash
# Full reproduction from the raw file only. Usage: bash run_all.sh <outdir>   (run from inside moy/)
set -euo pipefail
OUT="${1:-outputs/repro}"; mkdir -p "$OUT/s00"
python3 -I scripts/s00_raw_cells.py jspreadsheet_3.xlsx "$OUT/s00/s00_cells.tsv" > "$OUT/s00/s00_raw_cells.out"
python3 -I scripts/s01_checks.py jspreadsheet_3.xlsx "$OUT/s00/s00_cells.tsv" "$OUT" > "$OUT/s01_checks.out" 2>&1
python3 -I scripts/s02_independent.py jspreadsheet_3.xlsx "$OUT" > "$OUT/s02_independent.out" 2>&1
python3 -I scripts/s03_compare.py "$OUT/s01_results.json" "$OUT/s02_independent.json" > "$OUT/s03_compare.out"
sha256sum jspreadsheet_3.xlsx "$OUT"/s00/* "$OUT"/*.out "$OUT"/*.json "$OUT"/*.tsv > "$OUT/SHA256SUMS.txt"
