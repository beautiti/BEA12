#!/bin/sh
# python3 + openpyxl; raw data in ../data. Exactly one output file per script.
cd "$(dirname "$0")"
for f in G1_C_structure G2_h_structure; do python3 -u $f.py > outputs/$f.txt 2>&1; done
sha256sum G*.py run_all.sh ../data/jspreadsheet.xlsx ../data/stage2_colex_formal.csv outputs/*.txt > MANIFEST.sha256
