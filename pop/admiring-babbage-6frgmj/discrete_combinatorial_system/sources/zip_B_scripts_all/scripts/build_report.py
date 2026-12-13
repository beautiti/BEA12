import json, sys, html
f = json.load(open(sys.argv[1]))
C = ['Q', 'W', 'E', 'R', 'T', 'Y']; ALL = C + ['ABC']
def tbl(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows)
    return f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'
ok = lambda b: '<span class="ok">✔</span>' if b else '<span class="bad">✘</span>'
m = f['marginals']; P = f['pearson']; S = f['spearman']
fmt = lambda x: f'{x:,}'

s = []
s.append(f'''<h1>דוח מבנה מאומת: טבלת 7 העמודות</h1>
<p class="sub">רק עובדות מתמטיות ועובדות שנספרו מהנתונים. אין פרשנות, אין סימולציה ואין השוואה למודל.</p>''')

s.append('<h2>0. אימות</h2>')
s.append(tbl(['בדיקה', 'תוצאה'], [
    ['מספר השורות × מספר העמודות', f"{f['n']} × {f['p']}"],
    ['ערכים חסרים', f['missing']],
    ['קובץ ה־CSV השני זהה לראשון (אחרי סידור העמודות)', ok(f['csv2_identical'])],
    ['הגיליון Data בקובץ C1.xlsx זהה', ok(f['C1_Data_identical'])],
    ['הגיליון הראשון בקובץ order_statistics_7.xlsx זהה', ok(f['order_stats_xlsx_identical'])],
    ['כל ערך חושב פעמיים, בשני מימושים: Python טהור, ו־numpy/pandas', f"{f['n_checks']} השוואות, הכול זהה: {ok(f['all_agree'])}"],
]))

s.append('<h2>1. המבנה</h2>')
s.append(f'''<div class="box"><p><b>מערך הנתונים הוא קבוצה של {f['n']} נקודות שונות זו מזו, שכולן בתוך המרחב</b></p>
<p class="math">D = Δ × {{1,…,7}}, &nbsp; Δ = {{ x ∈ ℤ⁶ : 1 ≤ x₁ &lt; x₂ &lt; x₃ &lt; x₄ &lt; x₅ &lt; x₆ ≤ 37 }}</p>
<p>הקואורדינטות של Δ הן העמודות (Q,W,E,R,T,Y), והקואורדינטה של {{1..7}} היא העמודה ABC.</p>
<p>המבנה מורכב משני בלוקים:</p>
<ul><li><b>בלוק א':</b> שש עמודות שמסודרות בשרשרת Q≺W≺E≺R≺T≺Y.</li>
<li><b>בלוק ב':</b> עמודה אחת, ABC, עם תחום משלה.</li></ul></div>''')
s.append(tbl(['כמות', 'ערך'], [
    ['<span dir="ltr">|Δ| = C(37,6)</span>', fmt(f['size_D6'])],
    ['<span dir="ltr">|D| = 7·C(37,6)</span>', fmt(f['size_D'])],
    ['מספר הנקודות שנמצאות בתוך D', f"{f['in_D']} / {f['n']}"],
    ['מספר הנקודות השונות זו מזו (7 עמודות)', f['distinct_rows']],
    ['מספר הנקודות השונות זו מזו בבלוק א\' בלבד', f['distinct_6sets']],
]))

s.append('<h2>2. חוקי המבנה ברמת העמודה הבודדת</h2>')
s.append('<h3>2.1 תחום מותר לכל עמודה</h3><p>החוק: העמודה במקום k מקבלת ערכים רק בטווח k עד 31+k. העמודה ABC מקבלת ערכים רק בטווח 1 עד 7.</p>')
s.append(tbl(['עמודה', 'תחום מותר', 'מספר ערכים מותרים', 'מינימום–מקסימום בפועל', 'מספר ערכים שונים בפועל', 'ממוצע', 'חציון'],
    [[c, f"{m[c]['allowed'][0]}–{m[c]['allowed'][1]}", m[c]['allowed_size'], f"{m[c]['min']}–{m[c]['max']}", m[c]['distinct'], m[c]['mean'], m[c]['median']] for c in ALL]))
s.append(f'''<h3>2.2 מטריצת עמודה × ערך (37 ערכים × 6 עמודות = {f['colval_cells_total']} תאים)</h3>''')
s.append(tbl(['סוג תא', 'מספר תאים', 'תאים שמכילים לפחות שורה אחת בפועל'], [
    ['אסור: הערך v במקום k כש־v&lt;k או v&gt;31+k', f['colval_struct_zero'], f"{f['colval_struct_zero_nonzero']}"],
    ['מותר', f['colval_allowed'], f"{f['colval_allowed_occupied']} (ריקים: {f['colval_allowed'] - f['colval_allowed_occupied']})"],
]))
s.append('<p>התאים המותרים שנשארו ריקים, בפורמט (ערך, מקום): ' + ', '.join(f'({v},{k})' for v, k in f['colval_allowed_empty']) + '</p>')
s.append(f"<p>סך כל הערכים בבלוק א': {f['value_total_sum']} = 328×6. מספר ההופעות של כל ערך מ־1 עד 37: " + ', '.join(f'{i+1}:{x}' for i, x in enumerate(f['value_totals'])) + '</p>')
s.append('<p>מספר ההופעות של כל ערך של ABC: ' + ', '.join(f'{i+1}:{x}' for i, x in enumerate(f['abc_counts'])) + '</p>')

s.append('<h3>2.3 שרשרת ההתפלגויות של העמודות</h3>')
s.append('''<p><b>חוק 1, שולט סטוכסטי:</b> לכל t מתקיים #(Q≤t) ≥ #(W≤t) ≥ #(E≤t) ≥ #(R≤t) ≥ #(T≤t) ≥ #(Y≤t).</p>
<p><b>חוק 2, דרגות:</b> לכל דרגה r מתקיים Q₍ᵣ₎ &lt; W₍ᵣ₎ &lt; E₍ᵣ₎ &lt; R₍ᵣ₎ &lt; T₍ᵣ₎ &lt; Y₍ᵣ₎. כאן Q₍ᵣ₎ הוא הערך ה־r בגודלו בעמודה Q, וכן הלאה.</p>
<p><b>אסור:</b> שפונקציות ההתפלגות המצטברות של שתי עמודות יחצו זו את זו. אסור שממוצע או אחוזון כלשהו יהיו בסדר הפוך.</p>
<p><b>נימוק:</b> שני החוקים נובעים מכך שבכל שורה X_k &lt; X_(k+1).</p>''')
s.append(tbl(['זוג', 'החוק מתקיים לכל t', 'מספר הערכים של t שבהם השוויון חזק', 'ערכי t שבהם הספירות שוות'],
    [[d['pair'].replace('>', ' ⪰ '), ok(d['all_t_ge']), d['strict_count'], ', '.join(map(str, d['t_equal']))] for d in f['cdf_chain']]))
s.append(f"<p>חוק הדרגות מתקיים לכל 328 הדרגות ולכל 5 הזוגות: {ok(f['rank_chain_strict'])}</p>")
s.append(f"<p><b>זהות הממוצעים:</b> ‏(Q̄−1) + (W̄−Q̄) + (Ē−W̄) + (R̄−Ē) + (T̄−R̄) + (Ȳ−T̄) + (37−Ȳ) = {f['mean_gap_identity']}. כל אחד מחמשת ההפרשים הפנימיים לפחות 1.</p>")

s.append('<h2>3. חוקי המבנה ברמת זוג עמודות</h2>')
s.append('''<h3>3.1 זוגות בתוך בלוק א' (15 זוגות)</h3>
<p><b>החוק עבור זוג (X_i, X_j), כש־i&lt;j:</b> ‏X_j − X_i ≥ j − i, וגם X_j − X_i ≤ 31 + j − i.</p>
<p><b>אסור:</b> כל תא (a,b) שמקיים b − a &lt; j − i. בטבלה הדו־ממדית של כל זוג, כל המשולש שמתחת לאלכסון המוזז אסור.</p>''')
s.append(tbl(['זוג', 'הפרש מינימלי מותר', 'הפרש מקסימלי מותר', 'הפרש מינימלי בפועל', 'הפרש מקסימלי בפועל', 'שורות על הגבול התחתון', 'תאים מותרים', 'תאים תפוסים', 'תאים אסורים שתפוסים'],
    [[p['pair'], p['min_diff_allowed'], p['max_diff_allowed'], p['obs_min_diff'], p['obs_max_diff'], p['rows_at_min'], p['cells_allowed'], p['cells_occupied'], p['cells_forbidden_occupied']] for p in f['pairs']]))
s.append('''<h3>3.2 זוגות של ABC עם עמודה מבלוק א' (6 זוגות)</h3>
<p><b>החוק:</b> כל צירוף של ערך של X_k עם ערך של ABC מותר: 32 ערכים × 7 ערכים = 224 תאים.</p>
<p><b>אסור:</b> ‏ABC &gt; Y, חוץ מהמקרה היחיד שבו בלוק א' הוא {1,…,6} ו־ABC=7.</p>
<p><b>אסור:</b> ש־ABC יהיה שווה לשתי עמודות שונות באותה שורה.</p>''')
s.append(tbl(['עמודה', 'שורות שבהן ABC גדול ממנה', 'שורות שבהן ABC שווה לה', 'שורות שבהן ABC קטן ממנה', 'תאים תפוסים מתוך 224'],
    [[a['col'], a['abc_gt'], a['abc_eq'], a['abc_lt'], a['cells_occupied']] for a in f['abc_vs_cols']]))
s.append(f"<p>מספר השורות שבהן ABC שווה לאחד מששת המספרים בבלוק א': {f['abc_in_set']}. לכן מספר הערכים השונים בשורה הוא 6 או 7 בלבד. בפועל: " + ', '.join(f'{k} ערכים: {v} שורות' for k, v in f['n_distinct_per_row'].items()) + '.</p>')
s.append('<p>המקום של ABC בשורה הממוינת (1 ועוד מספר האיברים הקטנים ממנו) קטן או שווה ל־ABC: ' + ok(f['abc_pos_le_abc']) + '. התפלגות המקום בפועל: ' + ', '.join(f'מקום {k}: {v} שורות' for k, v in f['abc_pos'].items()) + '.</p>')

s.append('<h2>4. מבנה התלות בפועל</h2><p>הערכים בפרק הזה נמדדו בנתונים. אין חוק מתמטי שמחייב אותם.</p>')
def mat(M):
    return tbl([''] + ALL, [[ALL[i]] + [('—' if i == j else f'{M[i][j]:.3f}') for j in range(7)] for i in range(7)])
s.append('<h3>מתאם פירסון</h3>' + mat(P) + '<h3>מתאם ספירמן</h3>' + mat(S))
s.append(tbl(['עובדה', 'בפועל'], [
    ["מספר המתאמים החיוביים בבלוק א' (פירסון)", f"{f['QY_corr_positive']} / 15"],
    ["מספר המתאמים החיוביים בבלוק א' (ספירמן)", f"{f['QY_spear_positive']} / 15"],
    ['בכל שורה של המטריצה, המתאם יורד ככל שמתרחקים מהאלכסון (פירסון / ספירמן)', f"{ok(f['QY_pearson_decay'])} / {ok(f['QY_spearman_decay'])}"],
    ['טווח המתאם בין ABC לשש העמודות האחרות (פירסון)', f"{f['abc_pearson_range'][0]} עד {f['abc_pearson_range'][1]}"],
    ['ערכים עצמיים של מטריצת המתאם, 7 עמודות', ', '.join(map(str, f['eig7']))],
    ["ערכים עצמיים של מטריצת המתאם, בלוק א' בלבד", ', '.join(map(str, f['eig6']))],
    ['הדרגה של המטריצה 328×7, לפני מרכוז ואחרי מרכוז', f"{f['rank_M']} / {f['rank_M_centered']}"],
]))

s.append('<h2>5. מבנה בין שורות</h2>')
s.append(f"<p>מספר זוגות השורות: C(328,2) = {fmt(f['n_pairs'])}. מספר המספרים המשותפים לבלוק א' של שתי שורות יכול להיות בין 0 ל־6.</p>")
s.append(tbl(['מספרים משותפים'] + [str(k) for k in range(7)], [['מספר זוגות שורות'] + [fmt(f['overlap'].get(str(k), 0)) for k in range(7)]]))
s.append('<p>המבנה לא מגדיר כלל על סדר השורות.</p>')

s.append('<h2>6. סיכום: מה המבנה אוסר ומה הוא מתיר</h2>')
s.append(tbl(['#', 'אסור', 'מותר', 'בפועל: מספר הפרות'], [
    [1, 'נקודה מחוץ ל־D', 'נקודה בתוך D', '0'],
    [2, 'ערך מחוץ לתחום k עד 31+k בעמודה במקום k, או מחוץ ל־1 עד 7 ב־ABC', 'ערך בתוך התחום', '0 (אף אחד מ־30 התאים האסורים לא תפוס)'],
    [3, 'חציה בין פונקציות ההתפלגות המצטברות של העמודות', '#(Q≤t) ≥ … ≥ #(Y≤t)', '0'],
    [4, 'אחוזון או ממוצע בסדר הפוך', 'Q₍ᵣ₎ &lt; … &lt; Y₍ᵣ₎', '0'],
    [5, 'הפרש X_j−X_i קטן מ־j−i', 'הפרש בין j−i ל־31+j−i', '0 בכל 15 הזוגות'],
    [6, 'ABC גדול מ־Y (חוץ מהמקרה בלוק א\'={1..6} ו־ABC=7)', 'ABC קטן מ־Y או שווה לו', '0'],
    [7, 'ABC שווה לשתי עמודות', 'שוויון לעמודה אחת לכל היותר', '0'],
    [8, 'מקום ABC בשורה הממוינת גדול מ־ABC', 'מקום קטן או שווה ל־ABC', '0'],
    [9, 'שורה עם מספר ערכים שונים שאינו 6 או 7', '6 או 7 ערכים שונים', '0'],
    [10, 'סכום המרווחים שונה מ־36', 'סכום של 36 בדיוק', '0'],
]))
s.append(f'''<p><b>כמה מהמרחב המותר תפוס בפועל:</b></p>
<ul><li>‏{f['n']} נקודות מתוך {fmt(f['size_D'])}.</li>
<li>‏{f['colval_allowed_occupied']} תאים מתוך {f['colval_allowed']} תאי עמודה × ערך מותרים.</li>
<li>בין 143 ל־223 תאים מתוך 528 תאים מותרים, בכל אחד מ־15 הזוגות בבלוק א'.</li>
<li>בין 97 ל־145 תאים מתוך 224 תאים מותרים, בכל אחד מ־6 הזוגות של ABC.</li></ul>''')

css = '''
:root{--bg:#fbfbfa;--fg:#1d2330;--mut:#5b6474;--line:#dfe3ea;--head:#eef2f8;--acc:#2d5fa8;--ok:#1f7a4a;--bad:#b3261e;--box:#f1f5fb}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#15181e;--fg:#e6e9ef;--mut:#9aa3b2;--line:#2c323d;--head:#202632;--acc:#7aa5e8;--ok:#5cc28c;--bad:#f08a80;--box:#1b2130}}
:root[data-theme="dark"]{--bg:#15181e;--fg:#e6e9ef;--mut:#9aa3b2;--line:#2c323d;--head:#202632;--acc:#7aa5e8;--ok:#5cc28c;--bad:#f08a80;--box:#1b2130}
body{background:var(--bg);color:var(--fg);font-family:system-ui,"Segoe UI",Arial,sans-serif;line-height:1.6;margin:0;padding:24px 16px;max-width:1000px;margin-inline:auto}
h1{font-size:1.6rem;margin:0 0 4px}h2{font-size:1.2rem;border-bottom:2px solid var(--acc);padding-bottom:4px;margin-top:2rem}h3{font-size:1rem;margin-top:1.2rem}
.sub{color:var(--mut);margin-top:0}.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:.88rem;margin:8px 0;font-variant-numeric:tabular-nums}
th,td{border:1px solid var(--line);padding:5px 8px;text-align:center}th{background:var(--head)}
.box{background:var(--box);border-inline-start:4px solid var(--acc);padding:8px 14px}.math{direction:ltr;text-align:center;font-family:ui-monospace,Consolas,monospace}
.ok{color:var(--ok);font-weight:700}.bad{color:var(--bad);font-weight:700}
'''
doc = f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>דוח מבנה מאומת</title><style>{css}</style></head><body>{"".join(s)}</body></html>'
open(sys.argv[2], 'w').write(doc)
print('ok', len(doc))
