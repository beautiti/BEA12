#!/bin/bash
SP=/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad
: > log_cal13.txt
for p in B_leap B_year_kind B_rosh_hashana_weekday B_year_length "B_heb_month_no(Nisan=1)" B_metonic_year B_heb_day; do
  timeout 2400 python3 t4_cal13.py v2 full on on cadical153 "$p" proof >> log_cal13.txt 2>&1 || echo "[$p] exit=$? (124 = 2400s time limit, no answer)" >> log_cal13.txt
  tag=$(ls -t k13_*.drat.gz 2>/dev/null | head -1); tag=${tag%.drat.gz}
  if [ -n "$tag" ] && [ -f "$tag.drat.gz" ] && ! grep -q "== $tag" out_check.txt 2>/dev/null; then
    zcat $tag.cnf.gz > $SP/c.cnf; zcat $tag.drat.gz > $SP/c.drat
    (echo "== $tag"; ../T4_rerun/checker/rupcheck $SP/c.cnf $SP/c.drat) >> out_check.txt 2>&1
  fi
done
echo ALLDONE >> log_cal13.txt
