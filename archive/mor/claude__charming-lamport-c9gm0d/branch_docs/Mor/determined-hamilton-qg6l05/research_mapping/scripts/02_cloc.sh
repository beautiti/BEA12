#!/usr/bin/env bash
# Stage 1b: cloc per branch (code / comment / blank lines by language and by file).
# Each branch tip is exported with `git archive` into a temp dir (no checkout of the work tree).
set -euo pipefail
ROOT=$(git rev-parse --show-toplevel)
OUT="$ROOT/research_mapping/data/cloc"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$OUT"
for b in $(git -C "$ROOT" branch -r | grep -v -- '->'); do
  name=${b#origin/}; safe=${name//\//__}
  mkdir -p "$TMP/$safe"
  git -C "$ROOT" archive "$b" | tar -x -C "$TMP/$safe"
  ( cd "$TMP/$safe" && cloc --quiet --json --by-file-by-lang  . \
      || cloc --quiet --json --by-file-by-lang . ) > "$OUT/$safe.json"
  echo "$name done"
done
