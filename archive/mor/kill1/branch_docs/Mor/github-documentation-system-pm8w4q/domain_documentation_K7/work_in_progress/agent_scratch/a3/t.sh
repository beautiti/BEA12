#!/bin/bash
SP=/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad
awk -F'\t' -v n=$1 '$1==n{print $2}' $SP/a3/idx.tsv
