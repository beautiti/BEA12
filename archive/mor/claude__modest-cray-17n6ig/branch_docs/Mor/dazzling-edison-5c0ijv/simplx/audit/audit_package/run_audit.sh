#!/usr/bin/env bash
# Reproduces the audit: run the inventory script, then write the manifest and the package.
set -euo pipefail
cd "$(dirname "$0")"
python3 -I audit_inventory.py > outputs/audit_inventory.txt 2>&1
sha256sum audit_inventory.py run_audit.sh outputs/audit_inventory.txt AUDIT_REPORT.md ../CHECKLISTS.md > MANIFEST.sha256
rm -f audit_package.zip
zip -q -X audit_package.zip audit_inventory.py run_audit.sh outputs/audit_inventory.txt AUDIT_REPORT.md MANIFEST.sha256
(cd .. && zip -q -X audit/audit_package.zip CHECKLISTS.md)
sha256sum audit_package.zip > PACKAGE.sha256
echo AUDIT_COMPLETE
