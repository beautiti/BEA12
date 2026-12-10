#!/usr/bin/env bash
# Beni1: pack everything (journal, documents, every output, every script, the inputs: 29 files of 27199f9,
# jspreadsheet.xlsx, the 06 table file, records.tsv) into one archive, with a SHA256SUMS of every file.
set -euo pipefail
B="$(cd "$(dirname "$0")/.." && pwd)"
cd "$B"
mkdir -p bundle
find . -type f ! -path './bundle/*' | LC_ALL=C sort | xargs sha256sum > bundle/SHA256SUMS
cp bundle/SHA256SUMS SHA256SUMS
cd "$B/.."
tar --sort=name --mtime='2026-12-07 00:00Z' --owner=0 --group=0 --numeric-owner -czf "$B/bundle/Beni1_bundle.tar.gz" --exclude='Beni1/bundle' Beni1
sha256sum "$B/bundle/Beni1_bundle.tar.gz" > "$B/bundle/Beni1_bundle.tar.gz.sha256"
echo "files: $(wc -l < "$B/bundle/SHA256SUMS")"; cat "$B/bundle/Beni1_bundle.tar.gz.sha256"
