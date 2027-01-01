# Add section selection to stage scripts
# timestamp: 2026-11-14T06:59:33.654Z
python3 - <<'EOF'
import re
WANT='''def want(sec):
    s = os.environ.get("T_SECTIONS")
    return (not s) or sec in s.split(",")
'''
# stage3
p='t_stage3.py'; s=open(p).read()
s=s.replace("P = lambda k, v: put(out, k, v)\nB = membership", "P = lambda k, v: put(out, k, v)\n"+WANT+"B = membership",1)
s=s.replace("r31 = {}; tried31 = 0\nfor mname, (vals, A_) in metrics.items():","r31 = {}; tried31 = 0\nfor mname, (vals, A_) in (metrics.items() if want(\"3.1\") else []):")
s=s.replace("r32 = {}; tried32 = 0\nfor pname, (v, A_) in PRJ.items():","r32 = {}; tried32 = 0\nfor pname, (v, A_) in (PRJ.items() if want(\"3.2\") else []):")
s=s.replace('P("S3_2_projections_with_zero_contradictions"','if r32: P("S3_2_projections_with_zero_contradictions"')
s=s.replace("r33 = {}\nif DS == \"S11\":","r33 = {}\nif DS == \"S11\" and want(\"3.3\"):")
s=s.replace("r35 = {}; tried35 = 0","r35 = {}; tried35 = 0\nPRJ35 = PRJ if want(\"3.5\") else {}")
s=s.replace("for pname, (v, A_) in PRJ.items():\n    v = v.astype(np.int64); base = baseline(v, A_); res = {}","for pname, (v, A_) in PRJ35.items():\n    v = v.astype(np.int64); base = baseline(v, A_); res = {}")
s=s.replace("if DS == \"S11\":\n    steps = {}","if DS == \"S11\" and want(\"3.5\"):\n    steps = {}")
s=s.replace("if DS == \"S11\":\n    bins = 7","if DS == \"S11\" and want(\"3.7\"):\n    bins = 7")
open(p,'w').write(s)
# stage45
p='t_stage45.py'; s=open(p).read()
s=s.replace('P("S45_dataset", DS)\n','P("S45_dataset", DS)\n'+WANT,1)
s=s.replace("r41 = {}\nfor sname, series in","r41 = {}\nfor sname, series in [] if not want(\"4.1\") else")
s=s.replace("r42 = {}\nfor pname, (v, A_) in PRJ.items():","r42 = {}\nfor pname, (v, A_) in (PRJ.items() if want(\"4.2\") else []):")
s=s.replace("if N == 37:\n    # ================= 5.1","if N == 37 and want(\"5.1\"):\n    # ================= 5.1")
s=s.replace('    P("S5_1_group_actions", res); P("S5_1_rules_tried", tried)\n\n    # ================= 5.2 cellular automata =================\n','    P("S5_1_group_actions", res); P("S5_1_rules_tried", tried)\nif N == 37 and want("5.2"):\n    # ================= 5.2 cellular automata =================\n    slot = C["c3_slot"]\n')
s=s.replace('else:\n    P("S5_note"','if N != 37:\n    P("S5_note"')
open(p,'w').write(s)
# stage67
p='t_stage67.py'; s=open(p).read()
s=s.replace('P("S67_dataset", DS)\n','P("S67_dataset", DS)\n'+WANT,1)
open(p,'w').write(s)
EOF
python3 -c "import ast;[ast.parse(open(f).read()) for f in ['t_stage3.py','t_stage45.py','t_stage67.py']];print('ok')"; grep -n "for sname, series in" t_stage45.py
