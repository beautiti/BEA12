# Wrap stage 6-7 sections
# timestamp: 2026-11-14T06:59:41.570Z
python3 - <<'EOF'
p='t_stage67.py'; s=open(p).read()
marks=[("# ================= 6.1 FCA implications =================","6.1"),("# ================= 6.2 time direction vs lattice order =================","6.2"),("# ================= 7.1-7.2 same-week structure =================","7.1"),("# ================= 7.3 shadows and coverings =================","7.3")]
end=s.index("save(OUT, out)")
pos=[s.index(m) for m,_ in marks]+[end]
head=s[:pos[0]]; parts=[]
for k,(m,sec) in enumerate(marks):
    blk=s[pos[k]:pos[k+1]]
    lines=blk.split("\n")
    body="\n".join(("    "+l if l.strip() else l) for l in lines[1:])
    parts.append(lines[0]+f"\nif want(\"{sec}\"):\n"+body)
s=head+"".join(parts)+s[end:]
# 6.2 helpers are used only inside; 7.3 uses Bm only. defs inside if-blocks are fine
open(p,'w').write(s)
EOF
python3 -c "import ast;ast.parse(open('t_stage67.py').read());print('ok')"; wc -l < results/S11_stage2_output.txt
