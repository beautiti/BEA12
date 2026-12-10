# Locate investigation 2 sources on the original branch
# timestamp: 2026-11-14T11:46:43.156Z
git ls-tree -r --name-only origin/claude/nice-pasteur-w3a30u -- examiner_recomputation | wc -l; git ls-tree -r --name-only origin/claude/nice-pasteur-w3a30u -- examiner_recomputation | awk -F/ '{print $2}' | sort | uniq -c | head
