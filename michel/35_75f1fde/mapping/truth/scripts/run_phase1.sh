#!/bin/bash
# Rebuilds every Phase-1 output from the 29 files at commit 27199f9, then checks it.
# The registry is cumulative: a rerun keeps permanent ids and writes raw/registry_diff.tsv.
set -e
D="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$D/scripts/build_phase1.py" --out "$D" > "$D/raw/build_phase1_output.txt"
awk -F'\t' 'NR==1||$7=="לא"' "$D/INVENTORY.tsv" | cut -f1-4,9,10 > "$D/raw/not_found.tsv"
python3 "$D/check_against_schema.py" --dir "$D" --selftest
