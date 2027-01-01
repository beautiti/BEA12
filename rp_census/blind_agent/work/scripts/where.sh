#!/bin/bash
# usage: where.sh repo blob
r=$1; b=$2; W=/home/user/blind_agent_out/work
full=$(grep -m1 "^$b" $W/text_$r/_index.tsv | cut -f1)
echo "blob $full paths: $(grep -m1 "^$b" $W/text_$r/_index.tsv | cut -f4 | cut -c1-300)"
echo "intro: $(grep -m1 "^$full" $W/$r.intro | cut -f2,3)"
echo "tips: $(grep "^$full" $W/$r.tips | cut -f2 | sort -u | tr '\n' ' ' | cut -c1-300)"
