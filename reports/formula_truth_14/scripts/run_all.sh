#!/bin/bash
# Runs the whole pipeline from the inputs and writes LOG.md, MANIFEST.tsv and the zip. Nothing outside this folder is written.
set -e
cd "$(dirname "$0")/.."
rm -rf out && mkdir -p out
{
echo "# יומן ריצה"
echo
echo "- התחלה: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "- python: $(python3 --version 2>&1); openpyxl: $(python3 -c 'import openpyxl;print(openpyxl.__version__)')"
echo "- git HEAD של Mor בזמן הריצה: $(git -C ../.. rev-parse HEAD 2>/dev/null || echo 'לא נמצא')"
echo
echo "## sha256 של הקלטים"
echo '```'
sha256sum inputs/truth_v2_all.zip inputs/input_from_raw_S.csv inputs/jspreadsheet.xlsx inputs/06_LAWS_DEFINITIONS_S.md inputs/formal/SYSTEM_MAP_FORMAL.md inputs/formal/angel33_package.zip scripts/*.py scripts/*.json scripts/*.sh
echo '```'
echo
echo "## python3 -I scripts/gen_schema.py"
echo '```'
python3 -I scripts/gen_schema.py
echo '```'
echo
echo "## python3 -I scripts/build.py"
echo '```'
python3 -I scripts/build.py
echo '```'
echo
echo "## python3 -I scripts/make_md.py"
echo '```'
python3 -I scripts/make_md.py
echo '```'
echo
echo "## python3 -I scripts/check.py --selftest"
echo '```'
python3 -I scripts/check.py --selftest | tee out/check_output.txt
echo '```'
echo
echo "- סיום: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
} > LOG.md 2>&1
find . -type f ! -name MANIFEST.tsv ! -name 'formula_truth_14.zip' | sort | while read -r f; do printf '%s\t%s\t%s\n' "$(sha256sum "$f" | cut -d' ' -f1)" "$(stat -c %s "$f")" "$f"; done > MANIFEST.tsv
rm -f formula_truth_14.zip
python3 -I -c "
import zipfile,os
z=zipfile.ZipFile('formula_truth_14.zip','w',zipfile.ZIP_DEFLATED)
for root,_,fs in os.walk('.'):
    for f in sorted(fs):
        p=os.path.join(root,f)
        if f!='formula_truth_14.zip': z.write(p,os.path.join('formula_truth_14',os.path.relpath(p,'.')))
z.close()"
tail -n 25 LOG.md
