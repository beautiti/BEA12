# Clarify record attribute count
# timestamp: 2026-11-14T09:25:20.202Z
python3 - <<'EOF'
p='coverage.py'; s=open(p).read()
s=s.replace('''rec = json.load(open(os.path.join(D, "6.1.json"))); ra = 2 * N - sum(1 for v in range(1, N + 1) if (data["X"] == v).any(1).all() or not (data["X"] == v).any())
        ra += len(set(data["Abc"].tolist())); return rec["result"]["closed_sets"] * ra''','''rec = json.load(open(os.path.join(D, "6.1.json"))); pres = [(data["X"] == v).any(1) for v in range(1, N + 1)]
        ra = sum(int(p_.any()) for p_ in pres) + sum(int((~p_).any()) for p_ in pres) + len(set(data["Abc"].tolist()))
        return rec["result"]["closed_sets"] * ra''')
open(p,'w').write(s)
EOF
echo ok
