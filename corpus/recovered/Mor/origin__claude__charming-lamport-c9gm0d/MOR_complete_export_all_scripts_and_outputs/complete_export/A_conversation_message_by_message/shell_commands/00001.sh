# 
# timestamp: 2026-11-13T15:47:24.577Z
git log --oneline | head -5 && ls && find . -path ./.git -prune -o -type f -print | grep -iE "inv2|investigation|REPORT|log|יומן" | head -50
