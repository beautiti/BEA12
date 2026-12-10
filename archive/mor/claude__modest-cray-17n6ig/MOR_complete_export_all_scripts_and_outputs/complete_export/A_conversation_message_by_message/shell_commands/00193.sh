# Fix wrapper name bug in stage 2
# timestamp: 2026-11-14T07:45:57.564Z
pkill -f "t_stage2.py FULL"; python3 - <<'EOF'
p='t_stage2.py'; s=open(p).read()
a=s.index("def work(args):"); b=s.index('if __name__ == "__main__":')
body=s[a:b]
body=body.replace('''    _rule_gain = rule_gain
    def rule_gain(v_, ctx, asize_, warm=0, base=None):
        return _rule_gain(v_, ctx * nreg + reg if nreg > 1 else ctx, asize_, warm=warm, base=base)''','''    def rg_(v_, ctx, asize_, warm=0, base=None):
        return rule_gain(v_, ctx * nreg + reg if nreg > 1 else ctx, asize_, warm=warm, base=base)''')
body=body.replace("rule_gain(v, ctx, asize, base=base)","rg_(v, ctx, asize, base=base)")
s=s[:a]+body+s[b:]
open(p,'w').write(s)
EOF
grep -n "rule_gain\|rg_(" t_stage2.py | head; tail -3 results/FULL_stage2_output.txt | cut -c1-150
