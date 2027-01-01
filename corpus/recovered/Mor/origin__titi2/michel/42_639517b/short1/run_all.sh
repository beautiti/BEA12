#!/usr/bin/env bash
# Rebuild everything in short1 from inputs/ only. Run from any directory.
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"
cd "$D/scripts"
for s in 00_inputs 01_inventory 02_search 03_tokens 04_compute 05_laws 06_schema 07_build; do
  echo "== $s"; python3 "$s.py" "$D" | tee "$D/out/log_$s.txt"
done
echo "== 08_check"; python3 08_check.py "$D" | tee "$D/out/log_08_check.txt"
echo "== 08_check --selftest"; python3 08_check.py "$D" --selftest | tee "$D/out/log_08_selftest.txt"
echo "== 09_report"; python3 09_report.py "$D" | tee "$D/out/log_09_report.txt"
