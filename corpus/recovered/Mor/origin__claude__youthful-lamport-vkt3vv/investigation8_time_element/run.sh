#!/bin/sh
# Investigation 8: full reproduction. Stops at the first failure.
set -e
cd "$(dirname "$0")"
python3 -I te_tests.py > results/tests_output.txt
python3 -I te_run.py > results/run_output.txt
python3 -I te_render.py > /dev/null
python3 -I te_check.py | tee results/check_output.txt
