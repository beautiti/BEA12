#!/bin/bash
# Reproduce everything from the inputs. Works inside the Mor repository (reads commit 27199f9 with git) or from the
# unpacked bundle (reads inputs/duplicates_27199f9/ and inputs/input_from_raw_S.csv). No Claude needed.
set -euo pipefail
cd "$(dirname "$0")/.."
if [ -f inputs/input_from_raw_S.csv ] && ! git -C "${MOR_REPO:-/home/user/Mor}" cat-file -e 27199f9 2>/dev/null; then
  export RAW_CSV="$PWD/inputs/input_from_raw_S.csv"
fi
python3 scripts/01_extract.py  > raw/run_01.txt
python3 scripts/02_verify.py   > raw/run_02.txt
python3 scripts/03_build.py    > raw/run_03.txt
python3 scripts/04_render.py   > raw/run_04.txt
python3 check_truth.py --selftest | tee raw/check_output.txt
