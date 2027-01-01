# Print Fine-Wilf comparison in test
# timestamp: 2026-11-14T09:22:15.008Z
python3 - <<'EOF'
p='tests.py'; s=open(p).read()
s=s.replace('check("1.2 Fine-Wilf pairs = brute force", fwb == r["fine_wilf_pairs"])','print("FW code", r["fine_wilf_pairs"], "brute", fwb, "g", g)\ncheck("1.2 Fine-Wilf pairs = brute force", fwb == r["fine_wilf_pairs"])')
open(p,'w').write(s)
EOF
timeout 600 python3 -I tests.py 2>&1 | grep -E "FW code|FAIL" | head
