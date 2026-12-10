# Find default branch and branch history
# timestamp: 2026-11-14T11:46:22.143Z
git branch -a | head; git remote show origin 2>/dev/null | grep "HEAD branch"; git log --reverse --format="%h %ad %s" --date=short | head -80 | cut -c1-140
