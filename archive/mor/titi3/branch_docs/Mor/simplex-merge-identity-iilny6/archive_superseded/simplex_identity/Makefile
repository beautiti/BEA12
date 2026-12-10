# Run from the repository root:  make -f simplex_identity/Makefile all
# Each target stops on the first failed check (scripts exit with status 1).
SHELL := /bin/bash
.SHELLFLAGS := -o pipefail -c
D := simplex_identity
all: tests verify hull certificate independent record
tests:        ; python3 -I $(D)/tests/test_analogues.py
verify:       ; python3 -I $(D)/verify_36D7.py 2>&1 | grep -iv warn > $(D)/verify_36D7_output.txt
hull:         ; python3 -I $(D)/hull_convS.py > $(D)/hull_convS_output.txt 2>&1
certificate:  ; python3 -I $(D)/verify_certificate.py > $(D)/verify_certificate_output.txt 2>&1
independent:  ; python3 -I $(D)/independent_check.py $(D)/hull_convS_output.txt > $(D)/independent_check_output.txt 2>&1
record:       ; cd $(D) && sha256sum ../R1/data/jspreadsheet.xlsx *.py *_output.txt certificates/* tests/*.py ENVIRONMENT.lock > SHA256SUMS && cat SHA256SUMS
.PHONY: all tests verify hull certificate independent record
