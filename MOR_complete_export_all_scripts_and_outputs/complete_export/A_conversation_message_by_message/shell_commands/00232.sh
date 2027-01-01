# Fix Fine-Wilf boundary and rerun tests
# timestamp: 2026-11-14T09:22:31.609Z
python3 - <<'EOF'
p='s01.py'; s=open(p).read()
s=s.replace('''            Lm = min(len(Rs[p]), len(Rs[q])); lmax = np.minimum(Rs[p][:Lm] + p, Rs[q][:Lm] + q)''','''            Lm = L - q + 1                                   # every start s with a factor of length >= q
            Rq = np.r_[Rs[q], 0]; Rp = Rs[p][:Lm]; lmax = np.minimum(Rp + p, Rq[:Lm] + q)''')
open(p,'w').write(s)
p='tests.py'; s=open(p).read()
s=s.replace('print("FW code", r["fine_wilf_pairs"], "brute", fwb, "g", g)\n','')
open(p,'w').write(s)
EOF
timeout 1500 python3 -I tests.py 2>&1 | tail -40
