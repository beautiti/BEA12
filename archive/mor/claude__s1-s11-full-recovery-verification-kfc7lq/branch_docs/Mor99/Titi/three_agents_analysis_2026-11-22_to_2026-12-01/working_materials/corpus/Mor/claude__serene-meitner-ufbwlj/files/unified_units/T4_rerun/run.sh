#!/bin/bash
# $1 variant, $2 kstart, $3 kmax, $4 flag(--split or full), $5 logfile ; stop at first SAT or at timeout
v=$1; k=$2; kmax=$3; f=$4; log=$5; : > $log
while [ $k -le $kmax ]; do
  out=$(timeout 2400 python3 t4_sb.py $v $k $f 2>&1); rc=$?
  if [ $rc -eq 124 ]; then echo "variant=$v K=$k flag=$f result=UNKNOWN (timeout 2400s)" >> $log; break; fi
  echo "$out" >> $log
  echo "$out" | grep -q "result=SAT" && break
  k=$((k+1))
done
echo DONE >> $log
