#!/usr/bin/env bash
# every code file has exactly one output file; first error stops; manifest and package
set -euo pipefail
cd "$(dirname "$0")"
python3 -I dlib.py > outputs/dlib.txt 2>&1
for s in c_structure h_structure; do python3 -I $s.py > outputs/$s.txt 2>&1; done
{ echo "run_all.sh ran: dlib.py c_structure.py h_structure.py"; date -u +%Y-%m-%dT%H:%M:%SZ; echo RUN_ALL_COMPLETE; } > outputs/run_all.txt
sha256sum dlib.py c_structure.py h_structure.py run_all.sh outputs/*.txt STRUCTURE_C_h.md > MANIFEST.sha256
rm -f structure_Ch_package.zip
zip -q -X structure_Ch_package.zip dlib.py c_structure.py h_structure.py run_all.sh outputs/*.txt STRUCTURE_C_h.md MANIFEST.sha256
sha256sum structure_Ch_package.zip > PACKAGE.sha256
