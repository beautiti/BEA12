#!/usr/bin/env sh
set -eu

output_dir="${1:-dist}"
rm -rf "$output_dir"
mkdir -p "$output_dir"

archive="$output_dir/BEA12-outputs.tar.gz"
file_list=$(mktemp)
trap 'rm -f "$file_list"' EXIT HUP INT TERM

git ls-files -z > "$file_list"
tar --null --verbatim-files-from --files-from="$file_list" -czf "$archive"

(cd "$output_dir" && sha256sum BEA12-outputs.tar.gz > SHA256SUMS.txt)
cat "$output_dir/SHA256SUMS.txt"