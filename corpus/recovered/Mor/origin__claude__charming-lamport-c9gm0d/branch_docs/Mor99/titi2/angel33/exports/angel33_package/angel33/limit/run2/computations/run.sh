#!/bin/bash
# run.sh NAME : מריץ NAME.py כתהליך מנותק, ללא שום מגבלת זמן, ורושם התחלה/סיום ב-runs.log
D=/home/user/Mor99_titi2/angel33/limit/run2/computations
N=$1
echo "START $N $(date -u +%FT%TZ)" >> $D/runs.log
nohup setsid bash -c "python3 $D/$N.py > $D/$N.out 2>&1; echo \"DONE exit=\$?\" >> $D/$N.out; echo \"END $N \$(date -u +%FT%TZ)\" >> $D/runs.log" >/dev/null 2>&1 < /dev/null &
