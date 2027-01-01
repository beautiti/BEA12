#!/usr/bin/env bash
# Reproduce: run the audit of the two folders, write the manifest and the package.
set -euo pipefail
cd "$(dirname "$0")"
git fetch -q origin '+refs/heads/*:refs/remotes/origin/*' || true
mkdir -p outputs
python3 -I audit_two_folders.py > outputs/audit_two_folders.txt 2>&1
sha256sum audit_two_folders.py run_audit.sh outputs/audit_two_folders.txt AUDIT_TWO_FOLDERS.md > MANIFEST.sha256
rm -f audit_two_folders_package.zip
zip -q -X audit_two_folders_package.zip audit_two_folders.py run_audit.sh outputs/audit_two_folders.txt AUDIT_TWO_FOLDERS.md MANIFEST.sha256
sha256sum audit_two_folders_package.zip > PACKAGE.sha256
echo AUDIT_COMPLETE
