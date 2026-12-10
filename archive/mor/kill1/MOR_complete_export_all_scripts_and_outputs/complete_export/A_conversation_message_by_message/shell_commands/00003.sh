# 
# timestamp: 2026-11-13T15:47:30.815Z
git fetch origin 2>&1 | tail -2; git branch -r; for b in $(git branch -r | grep -v HEAD); do echo "== $b"; git ls-tree -r --name-only $b | grep -iE "inv2|i2_|examiner|investigation" | head; done
