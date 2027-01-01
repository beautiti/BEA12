# 
# timestamp: 2026-11-13T19:46:32.492Z
python3 - <<'EOF'
p="i3_render.py"; s=open(p).read()
s=s.replace('"order2.json", "selftest2.json"]}','"order2.json", "selftest2.json", "space.json", "selftest3.json"]}',1)
s=s.replace('O2 = lambda p: V("order2.json", p); T2 = lambda p: V("selftest2.json", p)','O2 = lambda p: V("order2.json", p); T2 = lambda p: V("selftest2.json", p); SP = lambda p: V("space.json", p); T3 = lambda p: V("selftest3.json", p)')
sec = r'''
ROWHE = {"A1": "א1", "A2": "א2", "B": "ב", "C1": "ג1", "C2": "ג2", "C3": "ג3", "C4": "ג4", "C5": "ג5", "C6": "ג6", "D": "ד", "E": "ה", "F": "ו", "G": "ז", "H": "ח", "none": "—"}
ROWDESC = {"A1": "המספרים הבודדים, בכל פערי הזמן", "A2": "זוגות ושלשות: שיתוף לפי פער זמן, כיסוי מצטבר, וזמני חזרה",
 "B": "סכמת Johnson: ההתפלגות המלאה של מספר המשותפים, לפי כל פער זמן", "C1": "הדרגה בסריג: תלות בכל פער, וריוגרמה, תקופות, מגמה, התפלגות ולוח שנה",
 "C2": "השוואה בסדר: ברות השוואה, וכיוון עלייה או ירידה, לפי כל פער", "C3": "שימור הסדר בין זוגות, בכמה איטרציות של המעבר",
 "C4": "הדרגה של ה־meet ושל ה־join, לפי כל פער", "C5": "שיאים בסדר החלקי, וגודל חזית המקסימליים והמינימליים לאורך הזמן",
 "C6": "המרחק בסריג, לפי כל פער", "D": "הפערים S: מרחק, תלות של כל רכיב בכל פער, ערכי הצירוף, ולוח שנה",
 "E": "קרבה להיפוך μ של רשומה קודמת, בשלוש המטריקות, בכל פער", "F": "Abc: חזרה בכל פער, ותלות בין המספרים ל־Abc בשני הכיוונים",
 "G": "חזרות: המרחק לשכן הקרוב מהעבר, מתי הוא היה, ושיעור החזרות לסביבה קרובה לפי פער", "H": "מבנה מעגלי מודולו שלושים ושבע: חפיפה אחרי הזזה, הכפלה, או שתיהן, לפי כל פער"}
rows3 = J["space.json"]["W3_rows"]; fam3 = J["space.json"]["W2_family_results"]; st3 = J["selftest3.json"]
tgt = {v["target_row"]: k for k, v in st3.items()}
w("## חלק ו: האם הזמן נושא מידע במבני המרחב")
w()
w("### ו.1 מה נבדק")
w()
w(f"- **{SP('W1_families')} משפחות, ובהן {SP('W1_statistics_total')} סטטיסטיים,** לפי כל שורות המפה. {SP('W0_prereg.permutations')} ערבובים, זרע {SP('W0_prereg.seed')}.")
w("- **מודל ההשוואה:** הרשומות (x, Abc) מעורבבות על פני מקומות הזמן. התאריכים נשארים צמודים למקום.")
w(f"- **פערי זמן:** כל פער בנפרד, מהקטן ביותר עד הגדול ביותר, ובנוסף רצועות של פערים: {SP('W0_prereg.gap_bands')}.")
w(f"- **שימור הסדר** נבדק בפיגורים {SP('W0_prereg.order_preservation_k')}. ספי החזרה לסביבה קרובה, שנקבעו מהנתונים: {SP('W0_prereg.recurrence_eps')}.")
w("- **שני תיקונים לריבוי מבחנים:** ‏Westfall–Young maxT על פני כל הסטטיסטיים, ומבחן כולל לכל משפחה עם Holm על פני המשפחות.")
w(f"- ערך p הקטן ביותר שאפשר לקבל: {SP('W3_min_attainable_p_exact')}. הוא קטן מהסף הראשון של Holm: {SP('W3_min_p_below_first_holm_threshold')}. סטטיסטיים שהוצאו כי אין להם שונות תחת ערבוב: {SP('W1_statistics_with_zero_permutation_variance_excluded')}. אלה בעיקר פערים גדולים, שבהם הערך קבוע בכל סידור.")
w()
w("### ו.2 המפה המלאה: כל שורה נבדקה")
w()
w("| שורה | מה נבדק | משפחות | סטטיסטיים | p כולל הקטן ביותר | p מתוקן (maxT) הקטן ביותר | נמצא מידע בזמן | האימות זיהה תלות שתולה בשורה זו | נבדק |")
w("|---|---|---|---|---|---|---|---|---|")
for r in ["A1", "A2", "B", "C1", "C2", "C3", "C4", "C5", "C6", "D", "E", "F", "G", "H"]:
    found = SP(f"W3_rows.{r}.families_rejected_holm") + " / " + SP(f"W3_rows.{r}.families_with_maxT_rejection")
    val = T3(f"{tgt[r]}.target_detected") if r in tgt else "לא נבנה רצף נפרד: נבדק בחלק ה"
    w(f"| {ROWHE[r]} | {ROWDESC[r]} | {SP(f'W3_rows.{r}.families')} | {SP(f'W3_rows.{r}.statistics')} | {SP(f'W3_rows.{r}.min_omnibus_p_6dp')} | {SP(f'W3_rows.{r}.min_maxT_adjusted_p_6dp')} | {found} | {val} | ✔ |")
w()
w("בעמודה \"נמצא מידע בזמן\": משמאל, משפחות שנדחו ב־Holm. מימין, משפחות שבהן נדחה סטטיסטי ב־maxT. רשימה ריקה פירושה שלא נמצא דבר.")
w()
w("### ו.3 התוצאות לפי משפחה")
w()
w("| משפחה | שורה | סטטיסטיים | p כולל | סף Holm | נדחתה (Holm) | z מרבי בערך מוחלט | p מתוקן (maxT) הקטן ביותר | נדחה (maxT) |")
w("|---|---|---|---|---|---|---|---|---|")
for f in fam3:
    w(f"| {f} | {ROWHE[fam3[f]['row']]} | {SP(f'W2_family_results.{f}.statistics')} | {SP(f'W2_family_results.{f}.omnibus_p_6dp')} | {SP(f'W2_family_results.{f}.holm_threshold_exact')} | {SP(f'W2_family_results.{f}.holm_reject')} | {SP(f'W2_family_results.{f}.max_abs_z_3dp')} | {SP(f'W2_family_results.{f}.min_maxT_adjusted_p_6dp')} | {SP(f'W2_family_results.{f}.maxT_reject_any')} |")
w()
w(f"- **משפחות שנדחו אחרי Holm:** {SP('W3_families_rejected_holm')}. **משפחות עם דחייה ב־maxT:** {SP('W3_families_with_maxT_rejection')}. **סטטיסטיים שנדחו ב־maxT:** {SP('W3_statistics_rejected_maxT')}.")
w()
w("### ו.4 אימות: לכל שורה, רצף שבו שתולה תלות באותו מבנה בדיוק")
w()
w("| רצף | שורת היעד | התלות זוהתה בשורת היעד | שורות שנדחו (Holm) | שורות עם דחייה (maxT) | ערבובים | אפשר לדחות |")
w("|---|---|---|---|---|---|---|")
for k in st3:
    tr = st3[k]["target_row"]
    w(f"| `{k}` | {ROWHE[tr]} | {T3(k + '.target_detected') if tr != 'none' else 'אין יעד: נדרש שלא יזוהה דבר. זוהה: ' + T3(k + '.any_rejection')} | {T3(k + '.rows_rejected_holm')} | {T3(k + '.rows_with_maxT_rejection')} | {T3(k + '.permutations')} | {T3(k + '.min_p_below_first_holm_threshold')} |")
w()
w("**מה נשתל בכל רצף:** ברצפים שבהם נשתלה תלות, היא נשתלה בצעד אחד מכל חמישה. ‏א2: רשומה שחולקת כמה שיותר מספרים עם הרשומה שחמישים צעדים קודם. ‏ב: אותו דבר, עם הרשומה שבעה צעדים קודם. ‏ג1: הרשומות במקומות האלה ממוינות לפי הדרגה. ‏ג2: רשומה שנמצאת מעל הקודמת בסדר, בלי לבחור דווקא קרובה. ‏ג3: העתקה ששומרת סדר (join עם צירוף קבוע). ‏ג4: רשומה עם meet גבוה עם הקודמת. ‏ג5: רשומות מהעשירון העליון בדרגה, בסדר עולה, במקום אחד מכל עשרה. ‏ד: פערים קרובים לרשומה שמאה צעדים קודם. ‏ה: רשומה קרובה להיפוך μ של הקודמת. ‏ו: ערך Abc שנקבע מהצירוף הקודם. ‏ז: חזרה לסביבה של רשומה מוקדמת שנבחרה באקראי. ‏ח: הזזה והכפלה מודולו שלושים ושבע שמשתנות בכל צעד.")
w()
w("### ו.5 ההכרעה")
w()
r3f = J["space.json"]["W3_families_rejected_holm"]; r3m = J["space.json"]["W3_families_with_maxT_rejection"]
if r3f or r3m:
    w("- **הזמן נושא מידע במבנים שנדחו בטבלאות ו.2 ו־ו.3.** אלה המקומות במרחב שבהם צריך לחפש את המצב ואת כלל המעבר.")
else:
    w("- **לא נמצא שהזמן נושא מידע באף אחד ממבני המרחב:** לא במספרים, בזוגות ובשלשות, בסכמת Johnson, בדרגה בסריג, בהשוואה בסדר, בשימור הסדר, ב־meet וב־join, בשיאים ובחזיתות, במרחק בסריג, בפערים, בסימטריה μ, ב־Abc, בחזרות, או במבנה המעגלי. הבדיקה כיסתה כל פער זמן.")
w("- **יכולת הגילוי:** טבלה ו.4 מראה, לכל מבנה בנפרד, אם תלות שנשתלה בו זוהתה. ההכרעה על מבנה תקפה במלואה רק אם התלות השתולה בו זוהתה.")
'''
s=s.replace('w("## חלק ד: שחזור")', sec.strip("\n") + '\nw()\nw("## חלק ד: שחזור")')
s=s.replace("`i3_order2.py`, ‏`i3_selftest2.py`, ‏`i3_render.py`","`i3_order2.py`, ‏`i3_selftest2.py`, ‏`i3_space.py`, ‏`i3_selftest3.py`, ‏`i3_render.py`")
s=s.replace('חלק ה הוא הבדיקה המלאה של U2, וההכרעה עליו נמצאת שם.")','חלק ה בודק את U2 על המספרים והערכים. חלק ו בודק את U2 בכל מבני המרחב, וההכרעה הסופית נמצאת שם.")')
open(p,"w").write(s)
p="i3_check.py"; s=open(p).read()
s=s.replace('"order2.json", "selftest2.json"]}','"order2.json", "selftest2.json", "space.json", "selftest3.json"]}')
s=s.replace('for tok in re.findall(r"(?<![A-Za-z_\\d.])\\d+(?:[.,/]\\d+)*", ln2):','for tok in re.findall(r"(?<![A-Za-z_\\d.א-ת])\\d+(?:[.,/]\\d+)*", ln2):                # a digit glued to a letter is a label (A1, ג1)')
open(p,"w").write(s)
p="run_i3.sh"; s=open(p).read()
s=s.replace('python3 -I "$I/i3_render.py" "$R" "$R/report_marked.md" --mark','python3 -I "$I/i3_space.py" "$R" 2000 space.json > "$R/space_output.txt"\npython3 -I "$I/i3_selftest3.py" "$R" 1400 4 > "$R/selftest3_output.txt"\npython3 -I "$I/i3_render.py" "$R" "$R/report_marked.md" --mark')
open(p,"w").write(s)
EOF
grep -n "א-ת" i3_check.py; grep -n space run_i3.sh
