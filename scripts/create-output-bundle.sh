#!/usr/bin/env sh
set -eu

output_dir="${1:-dist}"
rm -rf "$output_dir"
mkdir -p "$output_dir"

find . -type f \
  -not -path './.git/*' \
  -not -path "./$output_dir/*" \
  -print0 | sort -z | xargs -0 tar -czf "$output_dir/BEA12-outputs.tar.gz"

(cd "$output_dir" && sha256sum BEA12-outputs.tar.gz > SHA256SUMS.txt)

cat "$output_dir/SHA256SUMS.txt"
