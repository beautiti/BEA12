#!/bin/sh
# python3 + openpyxl; raw data in ../data. One output file per script.
cd "$(dirname "$0")"
for f in k01_coordinates k02_space k03_dimensions k04_simplex; do python3 -u $f.py > outputs/$f.txt 2>&1; done
sha256sum k0*.py run_all.sh ../data/jspreadsheet.xlsx ../data/stage2_colex_formal.csv outputs/*.txt > MANIFEST.sha256
