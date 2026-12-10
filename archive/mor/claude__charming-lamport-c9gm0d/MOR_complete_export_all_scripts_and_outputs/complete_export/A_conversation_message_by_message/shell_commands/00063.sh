# 
# timestamp: 2026-11-13T19:42:22.569Z
python3 - <<'EOF'
p="i3_space.py"; s=open(p).read()
s=s.replace("    return np.rint(c[1:n]) if U.dtype.kind == \"f\" and np.all(np.mod(U, 1) == 0) else c[1:n]","    return c[1:n]")
s=s.replace("rac = xcorr(Rp, Rp)[:, 0, 0]","rac = xcorr(Rp[:, None], Rp[:, None])[:, 0, 0]")
s=s.replace("""        rec_stats += [BL.T @ weak_new[1:].tolist().__class__(np.r_[False, weak_new[1:]]).astype(float) if False else BL.T @ np.r_[0, weak_new[1:]].astype(float),
                      BL.T @ np.r_[0, strong[1:]].astype(float)]""","""        rec_stats += [BL.T @ np.r_[0, weak_new[1:]].astype(float), BL.T @ np.r_[0, strong[1:]].astype(float)]""")
open(p,"w").write(s)
EOF
timeout 900 python3 -I i3_space.py results 3 space_test.json 2>&1 | grep -E "W0_sec|W1_|W3_rows|Error|Trace|line" | cut -c1-300
