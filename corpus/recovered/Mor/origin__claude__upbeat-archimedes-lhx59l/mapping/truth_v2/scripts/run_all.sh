#!/bin/bash
set -e
cd "$(dirname "$0")/.."
python3 scripts/01_populations.py
python3 scripts/02_inventory.py > raw/build_02_output.txt
python3 scripts/03_truth.py
python3 check_truth.py --selftest | tee raw/check_output.txt
