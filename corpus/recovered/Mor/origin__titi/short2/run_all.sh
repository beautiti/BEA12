#!/usr/bin/env bash
# Re-runs the whole verification from the 30 input files in inputs/ only.
# Requirements: python3 (3.9+) and openpyxl.  No network, no git, no Claude.
# Exit code is non-zero if the inputs are not bit-identical or the checker rejects truth.json.
set -euo pipefail
cd "$(dirname "$0")"
{
  echo "run started: $(date -u +%Y-%m-%dT%H:%M:%SZ)  python: $(python3 --version 2>&1)"
  for s in 00_verify_inputs 01_inventory 02_raw_regimes 03_formula_tests 04_source_search 05_build_truth; do
    echo "== scripts/$s.py"; python3 -I "scripts/$s.py"
  done
  echo "== scripts/06_check.py --selftest"; python3 -I scripts/06_check.py --selftest
  echo "run finished: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
} 2>&1 | tee outputs/run_log.txt
exit "${PIPESTATUS[0]}"
