#!/bin/sh
# python3 + openpyxl; raw data in ../data. Exactly one output file per script.
cd "$(dirname "$0")"
for f in F1_coordinates F2_lattice_space F3_dimensions F4_simplex; do python3 -u $f.py > outputs/$f.txt 2>&1; done
sha256sum F*.py run_all.sh ../data/jspreadsheet.xlsx ../data/stage2_colex_formal.csv outputs/*.txt > MANIFEST.sha256
