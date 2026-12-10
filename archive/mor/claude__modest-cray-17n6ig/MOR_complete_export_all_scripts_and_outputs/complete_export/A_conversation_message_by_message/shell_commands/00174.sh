# Test render and checker on partial results
# timestamp: 2026-11-14T07:31:45.605Z
python3 - <<'EOF'
p='t_aggregate.py'; s=open(p).read()
s=s.replace('''    P(f"{DS}_tests_undecided", [r for r in rows if r["decision"] == "undecided"])''','''    und = [r for r in rows if r["decision"] == "undecided"]
    P(f"{DS}_tests_undecided", und); P(f"{DS}_undecided_count", len(und))
    P(f"{DS}_undecided_test_names", sorted({r["test"] for r in und}))
    if und: P(f"{DS}_undecided_max_upper_bound_3dp", f3(max(r["raw_gain"] for r in und)))''')
open(p,'w').write(s)
p='t_render.py'; s=open(p).read()
s=s.replace('''    if nu:
        w("- בדיקות שלא הוכרעו (רק חסם עליון):")
        for i in range(nu):
            b = f"{DS}_tests_undecided§{i}"
            w(f"  - {g(AG, b + '§test')}, {g(AG, b + '§where')}: חסם עליון על הרווח {g(AG, b + '§raw_gain_3dp')}.")''','''    if nu:
        w(f"- בדיקות שלא הוכרעו (יש להן רק חסם עליון על הרווח): {g(AG, f'{DS}_undecided_count')}, כולן מהמחלקה {g(AG, f'{DS}_undecided_test_names')}. החסם העליון הגבוה ביותר הוא {g(AG, f'{DS}_undecided_max_upper_bound_3dp')}. החסם הזה לא מוכיח שיש מידע. הוא רק לא מצליח לשלול אוטומט.")''')
open(p,'w').write(s)
EOF
python3 -I t_aggregate.py results results/aggregate.json > results/aggregate_output.txt 2>&1; python3 -I t_render.py results results/report_marked.md --mark && python3 -I t_check.py results results/report_marked.md | head -30
