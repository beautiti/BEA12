#!/usr/bin/env bash
# Reproducibility check of simplex_identity/hull_convS.py (branch claude/simplex-merge-identity-iilny6):
# runs the committed script in an empty temporary directory and compares its output with the committed output
# (timing lines excluded). Writes hull_convS_rerun_output.txt and hull_convS_rerun_diff.txt next to this file.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(git -C "$HERE" rev-parse --show-toplevel)
REF=00a0873a2a3fd94931ca4b3db3dc2c9e174a7a7d   # PINNED: reviewed version (00a0873)
git -C "$ROOT" fetch -q origin +refs/heads/claude/simplex-merge-identity-iilny6:refs/remotes/origin/claude/simplex-merge-identity-iilny6
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
git -C "$ROOT" show $REF:simplex_identity/hull_convS.py > "$TMP/hull_convS.py"
git -C "$ROOT" show $REF:simplex_identity/hull_convS_output.txt > "$TMP/committed.txt"
echo "source commit: $(git -C "$ROOT" rev-parse $REF)" > "$HERE/hull_convS_rerun_output.txt"
( cd "$TMP" && python3 -I hull_convS.py ) >> "$HERE/hull_convS_rerun_output.txt"
if diff <(grep -v -E "time" "$TMP/committed.txt") <(grep -v -E "time|^source commit" "$HERE/hull_convS_rerun_output.txt") > "$HERE/hull_convS_rerun_diff.txt"; then
  echo "IDENTICAL to the committed output (timing lines excluded)" | tee -a "$HERE/hull_convS_rerun_diff.txt"
else
  echo "DIFFERENT - see hull_convS_rerun_diff.txt"; exit 1
fi
