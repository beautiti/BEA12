#!/bin/bash
# rr.sh <clone> <commit> <workdir-rel> <cmd> <expected-output-path-in-commit> <mode stdout|file> <produced-path>
S=/tmp/claude-0/s/773924516103/scratchpad; src=$1; c=$2; wd=$3; cmd=$4; exp=$5; mode=$6; prod=$7
d=$S/rr_$(echo "$c$exp" | md5sum | cut -c1-8); rm -rf $d; git clone -q --shared --no-checkout $src $d && git -C $d checkout -q --detach $(git -C $src rev-parse $c)
git -C $d fetch -q $src "+refs/remotes/origin/*:refs/remotes/origin/*" 2>/dev/null
for o in $OVR; do git -C $d update-ref refs/remotes/origin/${o%%=*} $(git -C $src rev-parse ${o#*=}); done
for b in $BLOB; do mkdir -p $d/$(dirname ${b%%=*}); git -C $src cat-file -p ${b#*=} > $d/${b%%=*}; done
[ $mode = file ] && rm -f $d/$prod
cd $d/$wd; start=$(date +%s); timeout 1500 bash -c "$cmd" > $d/.stdout 2> $d/.stderr; rc=$?
if [ $mode = stdout ]; then got=$d/.stdout; else got=$d/$prod; fi
git -C $d show HEAD:$exp > $d/.expected
if [ ! -s $got ]; then r="NOT-PRODUCED"; elif cmp -s $got $d/.expected; then r=IDENTICAL; else r="DIFF($(diff $got $d/.expected | grep -c '^[<>]') lines)"; fi
echo "$exp | rc=$rc | $(( $(date +%s)-start ))s | $r"; [ "$r" != IDENTICAL ] && diff $got $d/.expected | head -6 | cut -c1-200; tail -2 $d/.stderr | cut -c1-200
