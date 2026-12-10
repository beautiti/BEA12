# Fix plot and check stage 2 progress
# timestamp: 2026-11-14T06:57:06.528Z
python3 - <<'EOF'
p='t_stage3.py'; s=open(p).read()
s=s.replace("        img[bi[i], bi] = np.minimum(img[bi[i], bi], (255 - full[i] * 42).astype(np.uint8))","        np.minimum.at(img, (np.full(n, bi[i]), bi), (255 - full[i] * 42).astype(np.uint8))")
open(p,'w').write(s)
EOF
wc -l results/S11_stage2_output.txt; tail -3 results/S11_stage2_output.txt
