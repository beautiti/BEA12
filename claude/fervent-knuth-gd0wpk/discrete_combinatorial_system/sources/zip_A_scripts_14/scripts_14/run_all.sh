#!/usr/bin/env bash
# הרצת כל 14 הסקריפטים לפי סדר התלויות. הרצה מתוך תיקיית החבילה: bash run_all.sh
set -u
T=uploads/d20451ca-table7_sorted.csv
mkdir -p logs
run(){ name=$1; shift; echo "== $name"; python3 "$@" > "logs/$name.txt" 2>&1; echo "   rc=$? | $(tail -1 logs/$name.txt | cut -c1-120)"; }
run constraints       constraints.py uploads constraints.json
run verify_structure  verify_structure.py uploads facts.json
run structure_tests   structure_tests.py uploads tests.json
run structure_log     structure_log.py uploads .
run recheck_table     recheck_table.py $T
run math_structure    math_structure.py uploads .
run math_axioms       math_axioms.py uploads .
run chi_D             chi_D.py --file $T
run answer4q          answer4q.py $T
run facts4q           facts4q.py $T
run why_329           why_329.py $T
run verify_answers    verify_answers.py $T
run filter_enum       filter_enum.py $T
run codec_file_order  codec/verify_codec.py uploads/combinations_QWERTYABC.csv --outdir codec_out/file_order
run codec_sorted      codec/verify_codec.py uploads/combinations_QWERTYABC_sorted.csv --outdir codec_out/sorted
