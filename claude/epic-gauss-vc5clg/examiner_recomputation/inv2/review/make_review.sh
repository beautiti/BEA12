#!/bin/bash
# Review of investigation 2. Run after inv2/make_inv2.sh. Run from anywhere: bash examiner_recomputation/inv2/review/make_review.sh
set -e
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"; I="$ROOT/examiner_recomputation/inv2"; RV="$I/review"; mkdir -p "$RV/results"
python3 -I "$RV/r_fixes.py" "$I/results/seq.json" "$ROOT/examiner_recomputation/results/sources.json" "$RV/results/fixes.json" > "$RV/results/fixes_output.txt"
python3 -I "$RV/render_review.py" "$I/results" "$RV/results" "$RV/results/review_marked.md" --mark
python3 -I "$RV/check_review.py" "$RV/results/sources_review.json" "$RV/results/review_marked.md" "$ROOT/examiner_recomputation/CHECKLIST.md"
python3 -I "$RV/render_review.py" "$I/results" "$RV/results" "$ROOT/examiner_recomputation/REPORT_investigation2_review.md"
