#!/bin/bash
SP=/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad
h=$(sed -n "$(( $1 + 1 ))p" $SP/inv/manifest_A6.tsv | cut -f1)
cat -n $SP/text/$h.txt | sed -n "${2:-1},${3:-100000}p"
