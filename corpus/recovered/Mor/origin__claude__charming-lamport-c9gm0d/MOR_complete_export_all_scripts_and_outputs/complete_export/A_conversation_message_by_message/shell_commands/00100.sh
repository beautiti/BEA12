# Render investigation 5 report and check numbers
# timestamp: 2026-11-13T22:59:00.530Z
python3 - <<'EOF'
p='i5_render.py'; s=open(p).read()
s=s.replace("חייבת לצאת סדרה חשבונית חד־צבעית שאורכה לפחות שש, כי W(2,6) שווה 1132 וזה לא יותר מ־n.","חייבת לצאת סדרה חשבונית חד־צבעית שאורכה לפחות שש. הסיבה: מספר van der Waerden `W(2,6)` (ערך ידוע מהספרות) אינו גדול מ־n.")
s=s.replace("התאמה עם k פרמטרים בולעת חלק k/(n-1) מכל וקטור","התאמה עם k פרמטרים בולעת חלק `k/(n-1)` מכל וקטור")
open(p,'w').write(s)
EOF
sed -i 's/"selftest3.json", "rules.json"\]/"selftest3.json", "rules.json", "structures.json"]/' i3_check.py && python3 -I i5_render.py results results/report5_marked.md --mark && python3 -I i3_check.py results results/report5_marked.md | tee results/check5_output.txt | head -12
