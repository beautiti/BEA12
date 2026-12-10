# Stop the run and list everything this branch added
# timestamp: 2026-11-14T11:46:14.960Z
cd /home/user/Mor && pkill -f "run.py S11 --subset" ; sleep 1; git fetch -q origin main 2>/dev/null; git log --oneline origin/main..HEAD | wc -l; git diff --name-only $(git merge-base origin/main HEAD) HEAD | awk -F/ '{print $1}' | sort | uniq -c; git log --reverse --format="%h %s" origin/main..HEAD | head -60
