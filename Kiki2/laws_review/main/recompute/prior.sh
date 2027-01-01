pat="$1"
for r in /home/user/Mor /home/user/mor99; do cd $r; refs=$(git for-each-ref --format='%(refname)' refs/remotes); git grep -I -l -E "$pat" $refs -- ':!Kiki2' 2>/dev/null | sed "s#^#$(basename $r) #" ; done | awk '{split($2,a,":"); print $1, a[2]}' | sort -u | head -6
