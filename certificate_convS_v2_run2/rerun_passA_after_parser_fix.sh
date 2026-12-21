#!/bin/sh
# Pass A again, after fixing the Ehrhart-series parser in engines/common.py (Normaliz prints the denominator as '1:8'; the first parser
# expected '1: 8' and stopped with IndexError in verify_normaliz.py and integrality_report.py). No engine is run again and nothing is
# stopped: the IDP run of run_all.sh continues, and run_all.sh pass B rebuilds every report again afterwards.
cd "$(dirname "$0")"
LOG=pass_A_rerun_log.txt
step() {
  s=$(date -u +%Y-%m-%dT%H:%M:%SZ); "$@"; c=$?; e=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  echo "$s -> $e  exit $c  $*" >> $LOG
}
if [ "$1" = nc ]; then   # after the scdd_gmp output-name fix in negative_controls.py (EN2)
  echo "==== negative_controls + report again (after the EN2 output-name fix) started $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $LOG
  for s in negative_controls.py build_report.py; do step python3 -I $s; done
  echo "==== finished $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $LOG; exit 0
fi
if [ "$1" = tail ]; then
  echo "==== pass A rerun (last four steps, after adding PyNormaliz to build_certificate.py) started $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $LOG
  for s in build_certificate.py verify_independent.py negative_controls.py build_report.py; do step python3 -I $s; done
  echo "==== finished $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $LOG; exit 0
fi
echo "==== pass A rerun started $(date -u +%Y-%m-%dT%H:%M:%SZ)" > $LOG
for s in "engines/verify_lrs_cdd.py lrsgmp" "engines/verify_lrs_cdd.py cddgmp" engines/verify_normaliz.py triangulation_witnesses.py \
         integrality_report.py extras.py build_certificate.py verify_independent.py negative_controls.py build_report.py; do
  step python3 -I $s
done
echo "==== pass A rerun finished $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $LOG
# (appended 19:4x UTC) build_certificate.py stopped with KeyError 'pynormaliz': the engine-name table lacked the new PyNormaliz run;
# after adding it, the last four steps of pass A are run again by: sh rerun_passA_after_parser_fix.sh tail
