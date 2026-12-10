#!/bin/bash
# usage: run.sh <script.py>  -> detached run, output <script>.out ending with DONE line; log to runs.log
S=$1; B=${S%.py}; D=/home/user/Mor99_titi2/angel33/limit/computations
echo "$B START $(date -u +%FT%TZ)" >> $D/runs.log
nohup setsid bash -c "cd $D; python3 -u $S > $B.out 2>&1; echo \"DONE exit=\$?\" >> $B.out; echo \"$B END \$(date -u +%FT%TZ) exit=\$(tail -1 $B.out)\" >> $D/runs.log" >/dev/null 2>&1 < /dev/null &
