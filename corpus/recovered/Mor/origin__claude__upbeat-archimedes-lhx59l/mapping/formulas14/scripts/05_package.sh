#!/bin/bash
# Pack the whole study into one self-contained archive: every script, every output, the journal, the 29 input files
# exactly as stored at commit 27199f9 (git archive, bit-for-bit), the raw record file and the 06 regime table blob.
# Writes bundle/formulas14_bundle.tar.gz and bundle/SHA256SUMS (outside the archive, for checking it).
set -euo pipefail
REPO="${MOR_REPO:-/home/user/Mor}"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
STAGE="$(mktemp -d)"
DEST="$STAGE/formulas14"
mkdir -p "$DEST/inputs/duplicates_27199f9" "$HERE/bundle"
# the study folder itself (without a previous bundle)
tar -C "$HERE" --exclude=./bundle --exclude=./inputs -cf - . | tar -C "$DEST" -xf -
# the 29 files, bit-for-bit from the commit
git -C "$REPO" archive 27199f9 mapping/duplicates | tar -C "$STAGE" -xf -
cp -a "$STAGE/mapping/duplicates/." "$DEST/inputs/duplicates_27199f9/"
rm -rf "$STAGE/mapping"
# raw record file and the regime table
cp "$REPO/mapping/decisions/input_from_raw_S.csv" "$DEST/inputs/input_from_raw_S.csv"
git -C "$REPO" cat-file blob a565641e9f243993410c86739a95c613b1b1967d > "$DEST/inputs/TABLE_06_blob_a565641e.md"
# verify the 29 files against their blob ids
( cd "$DEST/inputs/duplicates_27199f9" && git -C "$REPO" ls-tree -r 27199f9 mapping/duplicates | while read -r mode type sha path; do
    rel="${path#mapping/duplicates/}"; got=$(git hash-object "$rel"); [ "$got" = "$sha" ] || { echo "MISMATCH $rel"; exit 1; }; done )
echo "29 input files verified against their git blob ids"
( cd "$DEST" && find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS )
tar -C "$STAGE" -czf "$HERE/bundle/formulas14_bundle.tar.gz" formulas14
( cd "$HERE/bundle" && sha256sum formulas14_bundle.tar.gz > SHA256SUMS )
echo "files in bundle: $(wc -l < "$DEST/SHA256SUMS")"
cat "$HERE/bundle/SHA256SUMS"
rm -rf "$STAGE"
