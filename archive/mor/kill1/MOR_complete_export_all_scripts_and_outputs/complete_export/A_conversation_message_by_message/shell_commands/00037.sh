# 
# timestamp: 2026-11-13T18:29:33.678Z
python3 - <<'EOF'
import re
p="i3_selftest.py"; s=open(p).read()
s=s.replace('''summary = {}
for nm, o in orders.items():
    assert sorted(o) == list(range(n))
    sub = os.path.join(od, "selftest", nm); os.makedirs(sub, exist_ok=True)
    json.dump(dict(x=[X[i] for i in o], Abc=[A[i] for i in o]), open(os.path.join(sub, "s11.json"), "w"))
    r = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "i3_order.py"), sub, B], capture_output=True, text=True)
    open(os.path.join(sub, "order_output.txt"), "w").write(r.stdout + r.stderr)
    res = json.load(open(os.path.join(sub, "order.json")))''','''summary = {}; procs = {}
for nm, o in orders.items():                      # the four re-orderings run in parallel
    assert sorted(o) == list(range(n))
    sub = os.path.join(od, "selftest", nm); os.makedirs(sub, exist_ok=True)
    json.dump(dict(x=[X[i] for i in o], Abc=[A[i] for i in o]), open(os.path.join(sub, "s11.json"), "w"))
    procs[nm] = (sub, subprocess.Popen([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "i3_order.py"), sub, B],
                                       stdout=open(os.path.join(sub, "order_output.txt"), "w"), stderr=subprocess.STDOUT))
for nm, (sub, pr) in procs.items():
    assert pr.wait() == 0, nm
    res = json.load(open(os.path.join(sub, "order.json")))''')
open(p,"w").write(s)
p="i3_check.py"; s=open(p).read()
s=s.replace('''    ln2 = re.sub(r"`[^`]*`", " ", ln)''','''    ln2 = re.sub(r"`[^`]*`", " ", ln)
    ln2 = re.sub(r"חקירה \\d+", " ", ln2)                                  # references to investigations 1, 2, 3 (labels)''')
open(p,"w").write(s)
p="i3_render.py"; s=open(p).read()
s=s.replace("(בזמן t ← בזמן t+1)","(בזמן `t` ← בזמן `t+1`)")
s=s.replace('''ערך p הקטן ביותר שאפשר לקבל: {O('O2_min_attainable_p_exact')}.")''','''ערך p הקטן ביותר שאפשר לקבל: {O('O2_min_attainable_p_exact')}. הוא קטן מהסף הראשון של Holm: {O('O2_min_p_below_first_holm_threshold')}. לכן מספר הערבובים מספיק כדי שמבחן יוכל להידחות.")''')
open(p,"w").write(s)
p="i3_order.py"; s=open(p).read()
s=s.replace('''put("O2_tests_total", m_); put("O2_min_attainable_p_exact", fstr(Fr(1, B + 1)))''','''put("O2_tests_total", m_); put("O2_min_attainable_p_exact", fstr(Fr(1, B + 1)))
put("O2_min_p_below_first_holm_threshold", Fr(1, B + 1) <= ALPHA / m_)''')
open(p,"w").write(s)
p="run_i3.sh"; s=open(p).read(); s=s.replace('i3_selftest.py" "$R" 200','i3_selftest.py" "$R" 500'); open(p,"w").write(s)
EOF
grep -n "selftest" run_i3.sh; grep -n "חקירה" i3_check.py
