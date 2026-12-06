#!/bin/bash
# Phase 1 (inventory, schema, registry) + Phase 2 (TRUTH.json, TRUTH.md) + checker.
# The registry is cumulative: a rerun keeps permanent ids; the diff goes to raw/registry_diff_<date>.tsv.
set -e
D="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$D/scripts/build_phase1.py" --out "$D" --diff-name "registry_diff_$(date -u +%Y%m%dT%H%M%S).tsv" > "$D/raw/build_phase1_output.txt"
awk -F'\t' 'NR==1||$7=="לא"' "$D/INVENTORY.tsv" | cut -f1-4,9,10 > "$D/raw/not_found.tsv"
python3 "$D/scripts/build_phase2.py" > "$D/raw/build_phase2_output.txt"
python3 "$D/check_against_schema.py" --dir "$D" --selftest
python3 "$D/scripts/build_truth_md.py"
