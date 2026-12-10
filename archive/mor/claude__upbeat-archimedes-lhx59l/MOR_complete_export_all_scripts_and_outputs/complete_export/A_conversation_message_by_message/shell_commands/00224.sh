# Charge period descriptions in Toeplitz code
# timestamp: 2026-11-14T09:17:52.991Z
python3 - <<'EOF'
p='s2.py'; s=open(p).read()
s=s.replace('''            for p2 in range(2, r // 2 + 1):
                ss, _, cc = toeplitz_level(vr, idx % p2, asize, cost_sym); tried += 1
                if ss > s2: s2, rule2 = ss, f"p2={p2}"''','''            for p2 in range(2, r // 2 + 1):
                ss, _, cc = toeplitz_level(vr, idx % p2, asize, cost_sym); tried += 1
                if ss - lg(max(r // 2, 1)) > s2: s2, rule2 = ss - lg(max(r // 2, 1)), f"p2={p2}"''')
s=s.replace('''    for p2 in range(2, len(v) // 2 + 1):
        ss, _, cc = toeplitz_level(v, idx % p2, asize, cost_sym); n2 += 1
        if ss > s2: s2, rule2 = ss, f"p2={p2}"''','''    for p2 in range(2, len(v) // 2 + 1):
        ss, _, cc = toeplitz_level(v, idx % p2, asize, cost_sym); n2 += 1
        if ss - lg(len(v) // 2) > s2: s2, rule2 = ss - lg(len(v) // 2), f"p2={p2}"''')
s=s.replace("        tot = s1 + s2 - lg(span)                     # the period p1 is part of the description","        tot = s1 + s2 - lg(span // 2)                # the periods p1 (and p2, inside s2) are part of the description")
open(p,'w').write(s)
EOF
grep -n "lg(span // 2)\|lg(max(r" s2.py
