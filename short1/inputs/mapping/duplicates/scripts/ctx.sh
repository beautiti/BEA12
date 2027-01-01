#!/bin/bash
# ctx.sh 'TOKEN_REGEX' [N]  -- curation helper: definitional snippets for a token over the whole corpus
N=${2:-40}
cd /tmp/claude-0/s/773924516103/scratchpad/dup/corpus
rg -o --no-filename -N "(?:^|[^A-Za-z0-9_])$1\s*(?:[:≔≡=—–]|:=|הוא|היא|מסמן|denotes|is the)\s*[^|\t]{3,70}" . | sed 's/[0-9][0-9,.]*/#/g' | sort | uniq -c | sort -rn | head -$N
