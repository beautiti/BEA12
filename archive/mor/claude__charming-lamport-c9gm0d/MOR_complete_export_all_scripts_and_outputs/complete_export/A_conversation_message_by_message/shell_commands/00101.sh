# Add conclusions, check, render, commit, push
# timestamp: 2026-11-13T22:59:20.659Z
python3 - <<'EOF'
p='i5_render.py'; s=open(p).read()
s=s.replace("צירוף ליניארי של 37 ביטי","צירוף ליניארי של `37` ביטי")
s=s.replace('''open(OUT, "w")''','''w("## ה. מה יוצא מכל נקודות הייחוס")
w("")
w(f"- **אינווריאנטים.** אין אינווריאנט מעבר לזה שידוע מהגדרת המרחב: הממד הוא {g('I1_static_affine_invariants.p2.affine_invariants_dimension')} בכל השדות שנבדקו.")
w(f"- **חוקים ליניאריים.** כל הרצפים נמצאים בסיבוכיות ליניארית של חצי האורך, בסטייה של {g('I2_max_abs_deviation_from_half')} לכל היותר. לפי המנייה המדויקת, זו בדיוק הסיבוכיות שיש לרוב הרצפים, ולא הסיבוכיות של רצף שמציית לחוק רקורסיבי. מספר החוקים האפיניים העקביים: {g('I3_total_consistent_outputs')}.")
w(f"- **נורמת השארית.** החוק הליניארי מהעבר בולע בערך את מה שספירת הממדים מחייבת. דוגמה: בביטי השייכות בצעד אחד הוא בולע {g('R_residual_norm.b_lags1.share_absorbed_forward_6dp')}, מול ייחוס של {g('R_residual_norm.b_lags1.dimension_count_reference_6dp')}.")
w(f"- **Erdős–Szekeres.** התת־סדרות המונוטוניות הן ברמה שהמשפט מחייב. בחלונות, הקצה הקיצוני ביותר ({g('E2_min_log2_share_any_tail')} ביטים) קטן ממספר הקצוות שנבדקו ({g('E2_log2_number_of_tails_examined')} ביטים), ולכן אין בו מבנה.")
w(f"- **Dilworth: כיוון הזמן מול הסדר בסריג.** מבין הזוגות ברי ההשוואה בסריג, חלק {g('D_dilworth_mirsky.share_of_lattice_comparabilities_that_respect_time_6dp')} הולך בכיוון הזמן. כל זוג בר השוואה הולך בכיוון הזמן או נגדו. חלק של חצי פירושו שלזמן אין כיוון בסריג. אילו הזמן היה מתקדם במעלה הסריג או במורדו, החלק היה קרוב לאחד או לאפס.")
w(f"- **כיסויים.** כל הזוגות כוסו לראשונה ברישא באורך {g('C_coverings.t2.first_prefix_covering_all')}. חסם Schönheim הוא {g('C_coverings.t2.schonheim_lower_bound')}, ומאותן רשומות אפשר לכסות ב־{g('C_coverings.t2.greedy_cover_from_same_records')}. לכן סדר הזמן אינו סדר של כיסוי מתוכנן.")
w(f"- **van der Waerden.** הסדרות החשבוניות החד־צבעיות ארוכות לכל היותר {g('V_max_over_bits_of_longest_AP_of_present')}, כשהמשפט מחייב {g('V_forced_length_for_2_colourings_W_2_6_1132')}. כלומר הן ברמה שהמשפט מחייב, ולא מעליה.")
w("")
w("**מסקנה.** לפי כל נקודות הייחוס האלה, סדר הזמן לא מכיל מבנה מעבר למה שהמתמטיקה מחייבת מכל רצף באורך הזה, בהיטלים ובמחלקות שנבדקו. עדיין לא נבדקו: כללים מבניים לא ליניאריים על המצב המלא, כמו פעולות סריג ו־μ עם פרמטרים, ומשפט de Bruijn–Erdős. אם התכוונת אליהם, אוסיף אותם.")
w("")
open(OUT, "w")''')
open(p,'w').write(s)
EOF
python3 -I i5_render.py results results/report5_marked.md --mark && python3 -I i3_check.py results results/report5_marked.md | tee results/check5_output.txt | head -8 && python3 -I i5_render.py results REPORT_investigation5_structures.md && cd .. && git add investigation3 && git commit -qm "Investigation 5: time information against discrete-mathematics reference points (invariants, linear complexity enumeration, residual norm, Erdos-Szekeres, Dilworth, Schonheim coverings, van der Waerden); checked report

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01BnjUbKvkPqQYfmpJ9svrXZ" && for i in 1 2 3 4; do git push -qu origin claude/focused-ramanujan-rznyro && break || sleep $((2**i)); done; git log --oneline -1
