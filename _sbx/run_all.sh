#!/bin/sh
# run_all.sh - one continuous, complete run of the whole pipeline (from certificate_convS_v2/). No step stops the run:
# every step runs, and its command, UTC start/end and exit code are appended to pipeline_log.txt (exit 1 = some FAIL in that step).
# No time limit and no memory limit anywhere. Order:
#   1. core + all engines;  2. pass A: every report, the certificate, the independent verifier, negative controls, the report;
#   3. the IDP run (Normaliz HilbertBasis, no limits; it can take long);  4. pass B: the same reports again, now with the IDP result;
#   5. SHA256SUMS.
# Needs: lrsgmp (lrslib 7.3a, 'make lrsgmp'), scdd_gmp (libcdd-tools 094m), normaliz 3.10.2, pycddlib 3.0.2, numpy, and git objects of
# commit a88efff and of origin/Kim3 (git fetch origin Kim3).
cd "$(dirname "$0")"
LOG=pipeline_log.txt
step() {
  s=$(date -u +%Y-%m-%dT%H:%M:%SZ); "$@"; c=$?; e=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  echo "$s -> $e  exit $c  $*" >> $LOG
}
pass() {
  echo "---- pass $1" >> $LOG
  step python3 -I engines/verify_lrs_cdd.py lrsgmp
  step python3 -I engines/verify_lrs_cdd.py cddgmp
  step python3 -I engines/verify_normaliz.py
  step python3 -I triangulation_witnesses.py
  step python3 -I integrality_report.py
  step python3 -I extras.py
  step python3 -I build_certificate.py
  step python3 -I verify_independent.py
  step python3 -I negative_controls.py
  step python3 -I build_report.py
}
echo "==== run_all.sh started $(date -u +%Y-%m-%dT%H:%M:%SZ)" > $LOG
step python3 -I build_core.py
step python3 -I engines/run_engines.py
pass A
step python3 -I engines/run_idp.py
pass B
sha256sum $(git ls-files --others --cached --exclude-standard . | grep -v '^SHA256SUMS$' | grep -v '^pipeline_log.txt$' | sort) > SHA256SUMS
echo "==== run_all.sh finished $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $LOG
