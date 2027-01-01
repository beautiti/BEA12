#!/usr/bin/env bash
# Beni1: run the whole pipeline in order, then the external checker. Python 3 + openpyxl (only step 00 needs openpyxl).
# Inside the repository: run from the repository root or from anywhere (paths are resolved from this file).
# Outside the repository (bundle): step 00 reads Beni1/inputs/ as shipped.
set -euo pipefail
B="$(cd "$(dirname "$0")/.." && pwd)"
cd "$B/.."
python3 "$B/scripts/00_inputs.py"  > "$B/out/run_00.txt"
python3 "$B/scripts/01_found.py"   > "$B/out/run_01.txt"
python3 "$B/scripts/02_verify.py"  > "$B/out/run_02.txt"
python3 "$B/scripts/03_build.py"   > "$B/out/run_03.txt"
python3 "$B/scripts/04_render.py"  > "$B/out/run_04.txt"
python3 "$B/check/beni1_check.py" --selftest
