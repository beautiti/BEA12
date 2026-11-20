#!/bin/bash
# Freeze the preregistration. Run ONLY after explicit approval and after every [למלא] field is filled.
set -euo pipefail
cd "$(dirname "$0")"
if grep -q "\[למלא" PREREGISTRATION.md QUESTIONS.md; then echo "Refusing: unfilled [למלא] fields remain"; exit 1; fi
if [ -e FROZEN.sha256 ]; then echo "Refusing: already frozen (FROZEN.sha256 exists)"; exit 1; fi
sed -i 's/^| \*\*מצב\*\* | .*$/| **מצב** | **מוקפא.** הטביעה ב־`prereg\/FROZEN.sha256` |/' PREREGISTRATION.md
{ date -u +"# frozen_at_utc %Y-%m-%dT%H:%M:%SZ"; sha256sum PREREGISTRATION.md QUESTIONS.md power.py power_output_222.txt; } > FROZEN.sha256
cat FROZEN.sha256
echo "Now commit FROZEN.sha256 (its commit date is F) and upload the files and the hashes to an external registry."
