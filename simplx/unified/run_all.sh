#!/bin/sh
# python3 + numpy + openpyxl; raw data in ../data. Exactly one output file per script.
cd "$(dirname "$0")"
python3 -u X1_unified.py > outputs/X1_unified.txt 2>&1
sha256sum X1_unified.py run_all.sh ../data/jspreadsheet.xlsx ../data/stage2_colex_formal.csv outputs/X1_unified.txt > MANIFEST.sha256
