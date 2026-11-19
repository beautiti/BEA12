#!/bin/sh
# reproduce: python3 + numpy + openpyxl; data in ../data (read by ../decisions/dlib.py)
cd "$(dirname "$0")"
python3 -u deg23_Q.py > outputs/deg23_Q.txt 2>&1
python3 -u show_example.py > outputs/show_example.txt 2>&1
python3 -u lattice_points.py > outputs/lattice_points.txt 2>&1
python3 -u x_check.py > outputs/x_check.txt 2>&1
sha256sum deg23_Q.py show_example.py run.sh ../decisions/dlib.py ../data/jspreadsheet.xlsx ../data/stage2_colex_formal.csv outputs/deg23_Q.txt outputs/deg23_Q.json outputs/show_example.txt lattice_points.py outputs/lattice_points.txt outputs/lattice_points_S11.csv x_check.py outputs/x_check.txt > MANIFEST.sha256
