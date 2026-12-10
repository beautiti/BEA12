#!/bin/bash
# dump.sh OUT S1 S2 ... : curation helper (auditor)
out=$1; shift; : > $out
for s in "$@"; do python3 /tmp/claude-0/s/773924516103/scratchpad/dup/scripts/show.py "$s" 40 | cut -c1-210 >> $out; echo >> $out; done
