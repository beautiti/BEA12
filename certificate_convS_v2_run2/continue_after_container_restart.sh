#!/bin/sh
# The container of this session was restarted at about 20:24 UTC (uptime 0 min at 20:25:23 UTC); every process, including the IDP run
# (normaliz -B HilbertBasis, started 19:23:45 UTC, last output 20:12:45 UTC), ended with it. Nobody stopped it. Its partial output is kept,
# copied unchanged, in engines/outputs/idp_attempt1_stopped_by_container_restart/. This script continues run_all.sh from the step that was
# cut off: the IDP run (again, no time or memory limit), then pass B, then SHA256SUMS. Same commands as run_all.sh.
cd "$(dirname "$0")"
LOG=pipeline_log.txt
step() {
  s=$(date -u +%Y-%m-%dT%H:%M:%SZ); "$@"; c=$?; e=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  echo "$s -> $e  exit $c  $*" >> $LOG
}
echo "==== container restart at ~20:24 UTC ended run_all.sh during the IDP step (no exit code recorded); continued by continue_after_container_restart.sh $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $LOG
step python3 -I engines/run_idp.py
echo "---- pass B" >> $LOG
for s in "engines/verify_lrs_cdd.py lrsgmp" "engines/verify_lrs_cdd.py cddgmp" engines/verify_normaliz.py triangulation_witnesses.py \
         integrality_report.py extras.py build_certificate.py verify_independent.py negative_controls.py build_report.py; do
  step python3 -I $s
done
sha256sum $(git ls-files --others --cached --exclude-standard . | grep -v '^SHA256SUMS$' | grep -v '^pipeline_log.txt$' | sort) > SHA256SUMS
echo "==== finished $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $LOG
