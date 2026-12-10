# 
# timestamp: 2026-11-13T19:02:13.432Z
python3 - <<'EOF'
p="i3_render.py"; s=open(p).read()
s=s.replace('for f in ["data.json", "metrics.json", "order.json", "selftest.json"]}','for f in ["data.json", "metrics.json", "order.json", "selftest.json", "order2.json", "selftest2.json"]}')
s=s.replace('T = lambda p: V("selftest.json", p)','T = lambda p: V("selftest.json", p); O2 = lambda p: V("order2.json", p); T2 = lambda p: V("selftest2.json", p)')
s=s.replace('w("- **לכן U2 לא נסגר.** הוא נענה רק עבור מחלקת התלויות המטריות בפיגור של צעד אחד, על פני כל התקופה כמקשה אחת.")',
 'w("- **לכן U2 לא נסגר בחלק ג.** הוא נענה רק עבור מחלקת התלויות המטריות בפיגור של צעד אחד, על פני כל התקופה כמקשה אחת. חלק ה מרחיב את הבדיקה בלי ההגבלות האלה.")')
sec = r'''
fr = J["order2.json"]["V2_family_results"]; pr2 = J["order2.json"]["V0_prereg"]
w("## חלק ה: U2 במלואו, בלי הגבלה לצעד אחד, לתלות מטרית או לתקופה אחידה")
w()
w("### ה.1 מה נבדק")
w()
w(f"- **מודל ההשוואה:** הרשומות (x, Abc) מעורבבות על פני מקומות הזמן. התאריכים, ימי השבוע, המרווחים והמקומות נשארים צמודים למקום. ‏{O2('V0_prereg.permutations')} ערבובים, זרע {O2('V0_prereg.seed')}.")
w(f"- **פיגורים:** {O2('V0_prereg.lags')}.")
w(f"- **{O2('V1_families')} משפחות, ובהן {O2('V1_statistics_total')} סטטיסטיים:**")
w("  - **PP:** הופעת מספר i ברשומה t מול הופעת מספר j ברשומה `t+k`, לכל זוג מספרים. זו תלות שאינה עוברת דרך מרחקים. למשל, כלל ששולח כל מספר למספר אחר.")
w("  - **AA, PA, AP:** אותו דבר עבור Abc, ובין המספרים ל־Abc בשני הכיוונים.")
w("  - **SS, XX:** ערכי הפערים, וערכי הצירוף הממוין, בין רשומה t לרשומה `t+k`.")
w("  - **MD:** ממוצע המרחק בפיגור k, בארבע המטריקות של חלק ב.")
w(f"  - **PW, AW:** מספרים ו־Abc מול יום בשבוע. ימי השבוע בנתונים, ומספר הרשומות בכל יום (`0` = שני): {O2('V0_weekday_counts')}.")
w(f"  - **PG, AG:** מול המרווח בימים מהרשומה הקודמת. הקטגוריות: {O2('V0_prereg.gap_categories')}. מספר הרשומות בכל קטגוריה: {O2('V0_gap_category_counts')}.")
w(f"  - **PB, AB, SB, XB:** מול {O2('V0_prereg.blocks')} תקופות רצופות: שינויי משטר ויציבות.")
w("  - **PT, AT, ST, XT:** מגמה לינארית לאורך הזמן.")
w("- **שני תיקונים לריבוי מבחנים:**")
w("  - **Westfall–Young maxT** על פני כל הסטטיסטיים יחד. התיקון שולט בטעות מכל סוג ושומר על עוצמה.")
w("  - **מבחן כולל לכל משפחה** (סכום ריבועי z), עם Holm על פני המשפחות.")
w(f"- ערך p הקטן ביותר שאפשר לקבל: {O2('V2_min_attainable_p_exact')}. הוא קטן מהסף הראשון של Holm: {O2('V2_min_p_below_first_holm_threshold')}. סטטיסטיים שהוצאו כי אין להם שונות תחת ערבוב: {O2('V1_statistics_with_zero_permutation_variance_excluded')}.")
w()
w("### ה.2 התוצאות לפי משפחה")
w()
w("| משפחה | סטטיסטיים | p כולל | סף Holm | נדחתה (Holm) | z מרבי בערך מוחלט | p מתוקן (maxT) הקטן ביותר | נדחה סטטיסטי (maxT) |")
w("|---|---|---|---|---|---|---|---|")
for f in fr:
    w(f"| {f} | {O2(f'V2_family_results.{f}.statistics')} | {O2(f'V2_family_results.{f}.omnibus_p_6dp')} | {O2(f'V2_family_results.{f}.holm_threshold_exact')} | {O2(f'V2_family_results.{f}.holm_reject')} | {O2(f'V2_family_results.{f}.max_abs_z_3dp')} | {O2(f'V2_family_results.{f}.min_maxT_adjusted_p_6dp')} | {O2(f'V2_family_results.{f}.maxT_reject_any')} |")
w()
w(f"- **משפחות שנדחו אחרי Holm:** {O2('V2_families_rejected_holm')}.")
w(f"- **משפחות עם סטטיסטי שנדחה ב־maxT:** {O2('V2_families_with_maxT_rejection')}. מספר הסטטיסטיים שנדחו: {O2('V2_statistics_rejected_maxT')}. ערך p המתוקן הקטן ביותר בכל הבדיקה: {O2('V2_global_min_maxT_adjusted_p_exact')}.")
w()
w("### ה.3 אימות: רצפים שהתשובה עליהם ידועה מראש")
w()
w("| רצף | מה נבנה בו | משפחות שנדחו (Holm) | משפחות עם דחייה ב־maxT | ערבובים | אפשר לדחות |")
w("|---|---|---|---|---|---|")
lab2 = {"V0_shuffled": "רשומות אמיתיות בסדר מעורבב: אין תלות",
        "V1_scatter_rule_every_step": "כלל דטרמיניסטי מפזר בכל צעד: `x_(t+1) = sort(σ(x_t))`, ‏`Abc_(t+1) = π(Abc_t)`",
        "V2_scatter_rule_every_5th_step": "אותו כלל, רק בצעד אחד מכל חמישה",
        "V3_scatter_rule_lag3_every_5th_step": "אותו כלל בפיגור `3`, בצעד אחד מכל חמישה",
        "V4_weekday_number1": "המספר `1` מוצב בכל מקום שלישי של יום השבוע הנפוץ",
        "V5_drift_sum_every_5th": "מגמה: הרשומות בכל מקום חמישי ממוינות לפי סכום x",
        "V6_nn_L1x_every_5th": "שכן קרוב לפי `d_L1x`, בצעד אחד מכל חמישה"}
for k in lab2:
    w(f"| `{k}` | {lab2[k]} | {T2(k + '.families_rejected_holm')} | {T2(k + '.families_with_maxT_rejection')} | {T2(k + '.permutations')} | {T2(k + '.min_p_below_first_holm_threshold')} |")
w()
w("### ה.4 ההכרעה על U2")
w()
rejf = J["order2.json"]["V2_families_rejected_holm"]; rejm = J["order2.json"]["V2_families_with_maxT_rejection"]
if rejf or rejm:
    w("- **סדר הזמן נושא מידע** במשפחות שנדחו בטבלה ה.2. אלה המקומות שבהם צריך לחפש את המצב ואת כלל המעבר.")
else:
    w("- **לא נמצא שסדר הזמן נושא מידע,** באף משפחה ובאף סטטיסטי. התוצאה כוללת פיגורים של עד עשרה צעדים, תלות שאינה מטרית (כל זוג מספרים, Abc, פערים וערכים), יום בשבוע, מרווח בימים, תקופות ומגמה.")
    w("- **המבחנים מסוגלים לגלות תלות כזו.** האימות בסעיף ה.3 מראה אילו מהתלויות שנבנו בכוונה זוהו. ביניהן כלל דטרמיניסטי מפזר, שמבחני המרחק של חלק ג לא היו רואים.")
    w("- **הגבול שנשאר, והוא נובע מגודל המרחב ולא מבחירה:** תלות שאינה משאירה עקבות באף אחד מ־" + O2('V1_statistics_total') + " הסטטיסטיים. למשל, כלל שתלוי בכל הצירוף בבת אחת באופן שאינו מתפרק לזוגות מספרים, או תלות בפיגור ארוך מעשרה צעדים. מול " + D('D1_s11_records') + " תצפיות אי אפשר לשלול כל כלל אפשרי.")
'''
s=s.replace('w("## חלק ד: שחזור")', sec.strip("\n") + '\nw()\nw("## חלק ד: שחזור")')
s=s.replace("`i3_order.py`, ‏`i3_selftest.py`, ‏`i3_render.py`","`i3_order.py`, ‏`i3_selftest.py`, ‏`i3_order2.py`, ‏`i3_selftest2.py`, ‏`i3_render.py`")
s=s.replace('w("# חקירה 3, שלב ראשון: המטריקות (U1), והאם סדר הזמן נושא מידע (U2)")','w("# חקירה 3, שלב ראשון: המטריקות (U1), והאם סדר הזמן נושא מידע (U2)")\nw()\nw("**סדר הקריאה:** חלק ב עונה על U1. חלק ג הוא בדיקה ראשונה ומוגבלת של U2. חלק ה הוא הבדיקה המלאה של U2, וההכרעה עליו נמצאת שם.")')
open(p,"w").write(s)
p="i3_check.py"; s=open(p).read()
s=s.replace('for f in ["data.json", "metrics.json", "order.json", "selftest.json"]}','for f in ["data.json", "metrics.json", "order.json", "selftest.json", "order2.json", "selftest2.json"]}')
s=s.replace('CONST = {"0", "1", "2", "6", "7", "31", "37"}','CONST = {"0", "1", "2", "3", "6", "7", "31", "37"}')
open(p,"w").write(s)
p="run_i3.sh"; s=open(p).read()
s=s.replace('python3 -I "$I/i3_render.py" "$R" "$R/report_marked.md" --mark','python3 -I "$I/i3_order2.py" "$R" 10000 order2.json > "$R/order2_output.txt"\npython3 -I "$I/i3_selftest2.py" "$R" 2000 > "$R/selftest2_output.txt"\npython3 -I "$I/i3_render.py" "$R" "$R/report_marked.md" --mark')
open(p,"w").write(s)
EOF
grep -n "order2\|selftest2" run_i3.sh
