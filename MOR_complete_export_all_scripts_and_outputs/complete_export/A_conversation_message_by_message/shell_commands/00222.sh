# Remove leftover line
# timestamp: 2026-11-14T09:16:47.046Z
cd /home/user/Mor/investigation7 && python3 - <<'EOF'
p='s01.py'; s=open(p).read()
s=s.replace("        days = sum(1 for x in range(int(d[0]), int(d[0]) + 1) if False)        # placeholder never used\n","")
open(p,'w').write(s)
EOF
grep -n "placeholder" s01.py; echo ok
