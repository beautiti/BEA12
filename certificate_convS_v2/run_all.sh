#!/bin/sh
# run_all.sh - the full pipeline, in order (from certificate_convS_v2/). Every step exits 1 on any FAIL; 'set -e' stops at the first one.
# Needs: lrsgmp (lrslib 7.3a built with 'make lrsgmp'), scdd_gmp (libcdd-tools 094m), normaliz 3.10.2, pycddlib 3.0.2, numpy, git with
# the objects of commit a88efff and of origin/Kim3 (git fetch origin Kim3).
set -e
python3 -I build_core.py                    # core.json from the old certificate at a88efff (sha256 checked) + labels, incidence, m*
python3 -I engines/run_engines.py           # lrsgmp, lrs 7.1, scdd_gmp, cdd.gmp, Normaliz -B; raw outputs + engines/run_metadata.json
python3 -I engines/run_idp.py               # Normaliz -B HilbertBasis (IDP), no time or memory limit; engines/run_idp_metadata.json
python3 -I engines/verify_lrs_cdd.py lrsgmp # engines/verify_lrsgmp.txt
python3 -I engines/verify_lrs_cdd.py cddgmp # engines/verify_cddgmp.txt
python3 -I engines/verify_normaliz.py       # engines/verify_normaliz.txt
python3 -I triangulation_witnesses.py       # triangulation_witnesses.txt / .json
python3 -I integrality_report.py            # integrality_report.txt / .json
python3 -I extras.py                        # extras/*.json, extras/extras_report.txt
python3 -I build_certificate.py             # certificate.json + certificate.json.sha256
python3 -I verify_independent.py            # verify_independent.txt (reads certificate.json only)
python3 -I negative_controls.py             # negative_controls.txt
python3 -I build_report.py                  # verification_report.json / .md
sha256sum $(git ls-files --others --cached --exclude-standard . | grep -v '^SHA256SUMS$' | sort) > SHA256SUMS
