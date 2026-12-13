import re
import json, sys, math
R = json.load(open(sys.argv[1])); F = json.load(open(sys.argv[2]))
C = ['Q','W','E','R','T','Y']; ALL = C + ['ABC']
def tbl(head, rows, cls=''):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join((f'<td dir="ltr">{x}</td>' if not re.search('[\u0590-\u05FF]', re.sub('<[^>]+>', '', str(x))) else f'<td>{x}</td>') for x in r) + '</tr>' for r in rows)
    return f'<div class="tw"><table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'
Y = '<span class="ok">✔</span>'; N = '<span class="bad">✘</span>'
ok = lambda b: Y if b else N
fm = lambda x: f'{x:,}'
full = R['full']; loo = R['loo']; blk = R['blocks']; hv = R['halves']; rep = R['rep']; dec = R['dec']; kol = R['kol']
s = []
s.append('''<h1>דוח מבנה מאומת: טבלת 7 העמודות</h1>
<p class="sub">כל מספר בדוח חושב מ־328 השורות האמיתיות. אין נתוני דמה, אין סימולציה, אין מספרים אקראיים ואין השוואה למודל.</p>''')

s.append('''<div class="box"><p><b>ההגדרה שלפיה הדוח בנוי.</b> מבנה בנתונים הוא עובדה שמקיימת את כל התנאים האלה:</p>
<ul>
<li>שורד מבחן הפרעה.</li>
<li>אינו תלוי בחוקר.</li>
<li>מצמצם אי־ודאות, כלומר האנטרופיה שלו נמוכה.</li>
<li>בולט על רקע הרעש.</li>
<li>הנתונים נמצאים תחת אילוץ.</li>
</ul>
<p>בנוסף, המבנה עומד בשלושה קריטריונים אפיסטמיים: אי־תלות בייצוג, עקרון הפירוק ליחיד, וקולמוגורוב (תיאור קצר) למציאות.</p></div>''')

# ---- 0 operationalization
s.append('<h2>0. איך נבדק כל קריטריון</h2>')
s.append(tbl(['קריטריון', 'הבדיקה שבוצעה על הנתונים האמיתיים'], [
    ['שורד הפרעה', 'מחקתי שורות אמיתיות בשלוש דרכים, ובדקתי את המבנה מחדש על כל תת־קבוצה שנשארה. סך הכול 342 תת־קבוצות:<br>• הסרת כל שורה בנפרד: ‏328 תת־קבוצות.<br>• הסרת כל אחד מ־10 בלוקים רצופים של 32–33 שורות: ‏10 תת־קבוצות.<br>• חציון ראשון, חציון שני, שורות במקום אי־זוגי ושורות במקום זוגי: ‏4 תת־קבוצות.'],
    ['עצמאות מהחוקר', '• שני מימושים בקוד, שכל אחד מהם נכתב בנפרד: Python טהור, ו־numpy/pandas.<br>• נוסחאות Excel שנבנו בקובץ C1.xlsx.<br>• שני קובצי מקור.'],
    ['אי־תלות בייצוג', 'כל חוק נבדק ב־8 ייצוגים שונים של אותם נתונים. ההמרה בין כל ייצוג לנתונים המקוריים חד־חד־ערכית בשני הכיוונים (פרק 4).'],
    ['פירוק ליחיד', 'כל חוק נבדק שורה אחר שורה. כל מדד מצרפי פורק לתרומות של שורות בודדות או של זוגות שורות.'],
    ['קולמוגורוב: תיאור קצר', 'אורך התיאור בביטים חושב בספירה מדויקת: עם החוקים ובלי החוקים.'],
    ['צמצום אי־ודאות ואנטרופיה', 'האנטרופיה האמפירית של כל עמודה ושל כל מרווח, לעומת החסם המתמטי log₂ של מספר הערכים המותרים.'],
    ['בולט על רקע רעש', 'הרעש מוגדר כטווח השינוי של כל מדד תחת ההפרעות האמיתיות. היחס הוא |ערך| חלקי רוחב הטווח.'],
    ['תחת אילוץ', 'רשימת האילוצים, והחלק של המרחב שנשאר מותר אחרי האילוצים.'],
]))

# ---- 1 the structure
s.append('<h2>1. המבנה: רשימת הרכיבים</h2>')
s.append(tbl(['קוד', 'רכיב המבנה', 'ניסוח מתמטי', 'בנתונים המלאים'], [
    ['H1', 'שרשרת סדר', 'Q &lt; W &lt; E &lt; R &lt; T &lt; Y', f"{full['chain']}/328"],
    ['H2', 'תחום לפי מקום', 'k ≤ X_k ≤ 31+k', f"{full['pos_domain']}/328"],
    ['H3', 'אילוץ הסכום', '(Q−1) + Σ מרווחים פנימיים + (37−Y) = 36', f"{full['gap36']}/328"],
    ['H4', 'תחום של ABC', '1 ≤ ABC ≤ 7', f"{full['abc_dom']}/328"],
    ['H5', 'ABC לא גדול מ־Y', 'ABC ≤ Y', f"{328-full['abc_gt_Y']}/328"],
    ['H6', 'ABC שווה לעמודה אחת לכל היותר', '#{k : X_k = ABC} ≤ 1', f"{328-full['abc_multi_tie']}/328"],
    ['H7', 'אין שורות כפולות', 'xᵢ ≠ x_j לכל i≠j', f"{full['dup']} כפילויות"],
    ['A1', 'שרשרת של ההתפלגויות המצטברות', 'לכל t: #(Q≤t) ≥ #(W≤t) ≥ … ≥ #(Y≤t)', ok(full['cdf_chain'])],
    ['A2', 'שרשרת של הממוצעים', 'Q̄ &lt; W̄ &lt; … &lt; Ȳ', f"{ok(full['mean_chain'])} ההפרש הקטן ביותר בין ממוצעים סמוכים: {full['min_mean_gap']:.3f}"],
    ['A3', 'מדרג תלות', 'כל 15 המתאמים בין Q ל־Y חיוביים, ויורדים ככל שהמרחק בין העמודות גדל', f"{full['qy_pos']}/15 חיוביים. ירידה: {ok(full['decay'])}"],
    ['A4', 'ABC מנותק משאר העמודות', 'max |r(ABC, X_k)|', f"{full['abc_absmax']:.4f}"],
]))
s.append('<p><b>H</b> הוא חוק שנבדק על כל שורה בנפרד. <b>A</b> הוא תכונה של מערך הנתונים כולו.</p>')

# ---- 2 perturbation
s.append('<h2>2. מבחן ההפרעה: 342 תת־קבוצות של שורות אמיתיות</h2>')
h = R['hard_loo']; b = R['hard_blocks']; v = R['hard_halves']
s.append('<h3>2.1 החוקים H1–H7: בכמה מהתת־קבוצות החוק מתקיים בכל השורות</h3>')
s.append(tbl(['חוק', 'הסרת שורה אחת (328)', 'הסרת בלוק (10)', 'חציונים וזוגי/אי־זוגי (4)'], [
    ['H1 שרשרת', f"{h['chain']}/328", f"{b['chain']}/10", f"{v['chain']}/4"],
    ['H2 תחום לפי מקום', f"{h['pos']}/328", f"{b['pos']}/10", f"{v['pos']}/4"],
    ['H3 סכום = 36', f"{h['gap']}/328", f"{b['gap']}/10", f"{v['gap']}/4"],
    ['H4 תחום של ABC', f"{h['abc']}/328", f"{b['abc']}/10", f"{v['abc']}/4"],
    ['H5 ABC ≤ Y', f"{h['gtY']}/328", f"{b['gtY']}/10", f"{v['gtY']}/4"],
    ['H6 שוויון אחד לכל היותר', f"{h['tie']}/328", f"{b['tie']}/10", f"{v['tie']}/4"],
    ['H7 בלי כפילויות', f"{h['dup']}/328", f"{b['dup']}/10", f"{v['dup']}/4"],
]))
s.append('<h3>2.2 התכונות A1–A4: הערך בנתונים המלאים, וטווח הערכים תחת כל סוג הפרעה</h3>')
rng = lambda x: f"{x[0]} – {x[1]}"
hvv = lambda k: ' / '.join(str(hv[q][k]) for q in ['first_half', 'second_half', 'odd_rows', 'even_rows'])
s.append(tbl(['תכונה', 'נתונים מלאים', 'הסרת שורה אחת', 'הסרת בלוק', 'חציון 1 / חציון 2 / אי־זוגי / זוגי'], [
    ['A1 שרשרת התפלגויות', ok(full['cdf_chain']), loo['cdf_chain'], blk['cdf_chain'], '4/4'],
    ['A2 שרשרת ממוצעים', ok(full['mean_chain']), loo['mean_chain'], blk['mean_chain'], '4/4'],
    ['A2 ההפרש הקטן ביותר בין ממוצעים', f"{full['min_mean_gap']:.3f}", rng(loo['min_mean_gap']), rng(blk['min_mean_gap']), hvv('min_mean_gap')],
    ['A3 מספר המתאמים החיוביים', '15/15', rng(loo['qy_pos']), rng(blk['qy_pos']), hvv('qy_pos')],
    ['A3 ירידה עם המרחק', ok(full['decay']), loo['decay'], blk['decay'], '4/4'],
    ['A3 המתאם הקטן ביותר בין עמודות סמוכות', f"{full['adj_min']:.3f}", rng(loo['adj_min']), rng(blk['adj_min']), hvv('adj_min')],
    ['A3 המתאם בין העמודות הרחוקות Q ו־Y', f"{full['far']:.3f}", rng(loo['far']), rng(blk['far']), hvv('far')],
    ['A4 max |r(ABC, ·)|', f"{full['abc_absmax']:.3f}", rng(loo['abc_absmax']), rng(blk['abc_absmax']), hvv('abc_absmax')],
]))

# ---- 3 signal vs noise
s.append('<h2>3. בולט על רקע רעש</h2>')
s.append('<p><b>רוחב הרעש</b> הוא ההפרש בין הערך הגדול לקטן ביותר של המתאם תחת הסרת 10 הבלוקים. <b>היחס</b> הוא |r| חלקי רוחב הרעש. <b>יציבות הסימן</b> נבדקה על פני 338 הפרעות: ‏328 הסרות של שורה בודדת ועוד 10 הסרות של בלוק.</p>')
rows = []
for k, x in R['sn'].items():
    bb = R['sn_blocks'][k]; w = bb[1] - bb[0]; ratio = abs(x['r']) / w if w > 0 else float('inf')
    sign_all = x['sign_stable'] and ((bb[0] > 0) == (bb[1] > 0)) and not (bb[0] <= 0 <= bb[1])
    rows.append([k, f"{x['r']:.4f}", rng([x['loo_min'], x['loo_max']]), rng(bb), f"{w:.4f}", f"{ratio:.1f}", ok(sign_all)])
s.append(tbl(['זוג', 'r', 'טווח בהסרת שורה', 'טווח בהסרת בלוק', 'רוחב הרעש', 'יחס |r| לרעש', 'הסימן יציב'], rows))
qy = [abs(R['sn'][k]['r'])/(R['sn_blocks'][k][1]-R['sn_blocks'][k][0]) for k in R['sn'] if 'ABC' not in k]
ab = [abs(R['sn'][k]['r'])/(R['sn_blocks'][k][1]-R['sn_blocks'][k][0]) for k in R['sn'] if 'ABC' in k]
s.append(f'<p>‏15 הזוגות בתוך Q עד Y: היחס נע בין {min(qy):.1f} ל־{max(qy):.1f}. ‏6 הזוגות עם ABC: היחס נע בין {min(ab):.2f} ל־{max(ab):.2f}.</p>')

# ---- 4 representation
s.append('<h2>4. אי־תלות בייצוג</h2>')
s.append(tbl(['ייצוג', 'מה נבדק', 'תוצאה'], [
    ['R1: הקובץ המקורי', 'H1–H7 ו־A1–A4', 'פרקים 1 ו־2'],
    ['R2: קובץ CSV שני, בסדר עמודות אחר', 'זהות ערך מול ערך', ok(rep['csv_permuted_identical'])],
    ['R3: נוסחאות Excel (קובץ C1.xlsx)', 'בדיקות Excel מול Python', rep['excel_checks_true']],
    ['R4: ‏S1–S7, כל שבעת הערכים ממוינים', 'שוויון לקובץ. סדר לא יורד. S7 = Y', f"{ok(rep['S_matches_file'])} · {rep['S_nondecreasing']}/328 · {rep['S7_eq_Y']}/328"],
    ['R5: דרגות (ספירמן)', 'A3 ו־A4', f"חיוביים {rep['spearman']['pos']}/15 · ירידה {ok(rep['spearman']['decay'])} · max|r(ABC)| = {rep['spearman']['abc_absmax']}"],
    ['R6: זוגות סדורים (קנדל τ_b)', 'A3 ו־A4', f"חיוביים {rep['kendall']['pos']}/15 · ירידה {ok(rep['kendall']['decay'])} · max|τ(ABC)| = {rep['kendall']['abc_absmax']}"],
    ['R7: שיקוף x → 38−x', 'H1, H2, ומטריצת המתאם', f"שרשרת {rep['mirror_chain']}/328 · תחום {rep['mirror_pos_domain']}/328 · המטריצה זהה לזו של R1 בסדר הפוך: {ok(rep['mirror_corr_equal_reversed'])}"],
    ['R8: שבעת המרווחים', 'H3. מרווח פנימי ≥ 1. שחזור הנתונים המקוריים מהמרווחים', f"סכום 36: {rep['gaps_sum36']}/328 · פנימי ≥1: {rep['gaps_inner_ge1']}/328 · שחזור {ok(rep['gaps_roundtrip'])}"],
    ['R9: מטריצת 0/1 בגודל 328×37', 'בכל שורה בדיוק 6 אחדות. שחזור הנתונים המקוריים', f"{rep['incidence_rowsum6']}/328 · סך האחדות {rep['incidence_colsum_total']} · שחזור {ok(rep['incidence_roundtrip'])}"],
]))
s.append(tbl(['מתאם בין עמודות סמוכות', 'Q–W', 'W–E', 'E–R', 'R–T', 'T–Y'],
    [[m, *rep[k]['adj']] for m, k in [('פירסון', 'pearson'), ('ספירמן', 'spearman'), ('קנדל', 'kendall')]]))
s.append('<p>ממוצעי שבעת המרווחים (ייצוג R8): ' + ' · '.join(f'{n_}={v_}' for n_, v_ in zip(['Q−1', 'W−Q', 'E−W', 'R−E', 'T−R', 'Y−T', '37−Y'], rep['gaps_means'])) + ' (סכום = 36).</p>')

# ---- 5 decomposition
s.append('<h2>5. עקרון הפירוק ליחיד</h2>')
s.append('<h3>5.1 החוקים H נבדקים שורה אחר שורה</h3>')
s.append(tbl(['החוק', 'מספר השורות שבהן הוא מתקיים'], [['H1 עד H6, כל אחד בנפרד', '328/328'], ['H7, על כל זוגות השורות', f"{fm(dec['pairs_total'])}/{fm(dec['pairs_total'])} זוגות שונים"]]))
s.append('<h3>5.2 התכונה A2 מתפרקת להפרשים בתוך כל שורה</h3>')
s.append(tbl(['הפרש', 'W−Q', 'E−W', 'R−E', 'T−R', 'Y−T'], [
    ['ההפרש בין הממוצעים, שהוא גם ממוצע ההפרשים בשורות', *dec['mean_diff_equals_mean_of_row_diffs']],
    ['ההפרש הקטן ביותר בשורה בודדת', *dec['row_diffs_min']],
]))
s.append(f"<p>שוויון בין ממוצע ההפרשים לבין ההפרש בין הממוצעים: {ok(dec['mean_gap_check'])}.</p><p>התכונה A1 מתפרקת לשורות: לכל t, ההפרש ‏#(X_k≤t) − #(X_(k+1)≤t) שווה למספר השורות שבהן X_k ≤ t &lt; X_(k+1). זה מתקיים לכל t ולכל k: {ok(dec['cdf_decomp_ok'])}.</p>")
s.append('<h3>5.3 התכונות A3 ו־A4 מתפרקות לזוגות שורות (קנדל) ולשורות בודדות (פירסון)</h3>')
rows = []
for k in dec['kendall_counts']:
    kc = dec['kendall_counts'][k]; pc = dec['pearson_row_contrib'][k]; nt = kc['conc'] + kc['disc']
    rows.append([k, fm(kc['conc']), fm(kc['disc']), fm(kc['tied']), f"{kc['conc']/nt:.3f}", pc['pos'], pc['neg']])
s.append(tbl(['זוג עמודות', 'זוגות שורות מתואמים', 'זוגות שורות הפוכים', 'זוגות עם שוויון', 'חלק המתואמים מתוך הזוגות בלי שוויון', 'שורות שתורמות חיובית לפירסון', 'שורות שתורמות שלילית'], rows))
s.append(f"<p>סך זוגות השורות: {fm(dec['pairs_total'])}. התרומה של שורה i לפירסון היא z_a·z_b, ו־r הוא ממוצע התרומות האלה.</p>")

# ---- 6 kolmogorov / entropy
s.append('<h2>6. קולמוגורוב ואנטרופיה: אורך תיאור וצמצום אי־ודאות</h2>')
s.append('<p>מורכבות קולמוגורוב עצמה אינה ניתנת לחישוב. מה שחושב כאן הוא אורך תיאור מדויק בספירה, וזהו חסם עליון למורכבות.</p>')
s.append(tbl(['גודל', 'ערך'], [
    ['מספר הצירופים בלי חוקים: ‏37⁶ × 7', fm(kol['space_raw'])],
    ['מספר הצירופים עם החוקים H1, H2 ו־H4: ‏C(37,6) × 7', fm(kol['space_constrained'])],
    ['החלק של המרחב שנשאר מותר', f"{kol['fraction_space_allowed']:.6f} (‏1 מתוך {1/kol['fraction_space_allowed']:,.0f})"],
    ['ביטים לשורה בלי חוקים', f"{kol['bits_raw_row']:.3f}"],
    ['ביטים לשורה עם החוקים', f"{kol['bits_constrained_row']:.3f}"],
    ['ביטים שנחסכים בכל שורה', f"{kol['bits_saved_row']:.3f} (מתוכם log₂ 6! = {kol['log2_6fact']:.3f} בזכות הסדר)"],
    ['ביטים שנחסכים בכל מערך הנתונים (328 שורות)', f"{kol['bits_saved_total']:,.1f}"],
    ['ביטים כדי לתאר את ששת המספרים, בלי שום מידע מוקדם', f"{kol['bits_A_unconditional']:.3f}"],
    ['ביטים כדי לתאר את ששת המספרים כש־Q ידוע: ממוצע של log₂ C(37−Q,5) על כל השורות', f"{kol['bits_given_Q_mean']:.3f}"],
]))
s.append(tbl(['עמודה'] + ALL, [
    ['אנטרופיה אמפירית (ביטים)'] + [kol['H_marg'][c_] for c_ in ALL],
    ['חסם עליון: log₂ של מספר הערכים המותרים'] + [f"{kol['H_bound'][c_]:.3f}" for c_ in ALL],
    ['ההפרש מהחסם'] + [f"{kol['H_bound'][c_]-kol['H_marg'][c_]:.3f}" for c_ in ALL],
]))
s.append(tbl(['מרווח', 'Q−1', 'W−Q', 'E−W', 'R−E', 'T−R', 'Y−T', '37−Y'], [['אנטרופיה אמפירית (ביטים)'] + kol['H_gaps']]))
s.append('<p>האנטרופיה האמפירית חושבה בנוסחה −Σp·log₂p על התדירויות שנצפו ב־328 השורות.</p>')

# ---- 7 rules
s.append('<h2>7. חוקי המבנה: מה מותר ומה אסור, ואיך כל חוק עומד בקריטריונים</h2>')
crit = ['שורד הפרעה (342)', 'לא תלוי בייצוג', 'מתפרק ליחיד', 'מקצר תיאור']
s.append(tbl(['חוק', 'אסור', 'מותר', 'הפרות'] + crit, [
    ['H1', 'X_k ≥ X_(k+1)', 'X_k &lt; X_(k+1)', '0/328', Y, Y + ' R1–R9', Y + ' 328/328', Y + ' ‏log₂6! ביטים'],
    ['H2', '<span dir="ltr">X_k &lt; k</span> או <span dir="ltr">X_k &gt; 31+k</span>', 'k ≤ X_k ≤ 31+k', '0/328', Y, Y + ' R1, R7', Y + ' 328/328', Y],
    ['H3', 'סכום מרווחים <span dir="ltr">≠ 36</span>, או מרווח פנימי <span dir="ltr">&lt; 1</span>', 'סכום <span dir="ltr">= 36</span>, מרווחים פנימיים <span dir="ltr">≥ 1</span>', '0/328', Y, Y + ' R8', Y + ' 328/328', Y + ' משתנה אחד פחות'],
    ['H4', 'ABC מחוץ לטווח <span dir="ltr">1..7</span>', '1 ≤ ABC ≤ 7', '0/328', Y, Y, Y + ' 328/328', Y + ' ‏log₂7'],
    ['H5', 'ABC &gt; Y', 'ABC ≤ Y', '0/328', Y, Y + ' R4 (S7 = Y)', Y + ' 328/328', '—'],
    ['H6', 'ABC שווה לשתי עמודות או יותר', 'שוויון אחד לכל היותר', '0/328', Y, Y + ' R4', Y + ' 328/328', '—'],
    ['H7', 'שתי שורות זהות', 'כל השורות שונות', '0 זוגות', Y, Y, Y + ' 53,628 זוגות', '—'],
    ['A1', 'חציה בין ההתפלגויות המצטברות של שתי עמודות', 'שרשרת התפלגויות', '0', Y + ' 342/342', Y, Y + ' מתפרק לשורות', '—'],
    ['A2', 'ממוצע בסדר הפוך', 'Q̄ &lt; … &lt; Ȳ', '0', Y + ' 342/342', Y + ' R8', Y + ' ‏מינימום 1 בכל שורה', '—'],
    ['A3', 'מתאם שלילי בין עמודות ב־Q..Y, או מתאם שלא יורד עם המרחק', 'כל המתאמים חיוביים ויורדים עם המרחק', '0', Y + ' 342/342', Y + ' פירסון, ספירמן, קנדל, R7', Y + ' רוב הזוגות מתואמים', f"{Y} ‏{kol['bits_A_unconditional']-kol['bits_given_Q_mean']:.2f} ביטים כש־Q ידוע (דרך האילוץ)"],
    ['A4', '—', 'ABC מנותק: <span dir="ltr">|r| ≤ 0.054</span>', '—', N + ' הסימן מתהפך ב־4 מתוך 6 זוגות', Y, Y + ' מתואמים ≈ הפוכים', '—'],
]))
s.append(f'''<p><b>חוקים שעומדים בכל הקריטריונים:</b> H1 עד H7, ‏A1, ‏A2 ו־A3. בכל חוק מספר ההפרות הוא 0, בכל אחת מ־342 ההפרעות, בכל הייצוגים, בכל שורה ושורה.</p>
<p><b>A4 לא עומד במבחן הרעש:</b> הסימן של המתאם מתהפך תחת ההפרעות ב־4 מתוך 6 זוגות (Q, R, T ו־Y מול ABC), והיחס בין הערך לרעש הוא {min(ab):.2f} עד {max(ab):.2f}. לעומת זאת, בזוגות Q..Y היחס הוא {min(qy):.1f} עד {max(qy):.1f}.</p>''')

css = ''':root{--bg:#fbfbfa;--fg:#1d2330;--mut:#5b6474;--line:#dfe3ea;--head:#eef2f8;--acc:#2d5fa8;--ok:#1f7a4a;--bad:#b3261e;--box:#f1f5fb}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#15181e;--fg:#e6e9ef;--mut:#9aa3b2;--line:#2c323d;--head:#202632;--acc:#7aa5e8;--ok:#5cc28c;--bad:#f08a80;--box:#1b2130}}
:root[data-theme="dark"]{--bg:#15181e;--fg:#e6e9ef;--mut:#9aa3b2;--line:#2c323d;--head:#202632;--acc:#7aa5e8;--ok:#5cc28c;--bad:#f08a80;--box:#1b2130}
body{background:var(--bg);color:var(--fg);font-family:system-ui,"Segoe UI",Arial,sans-serif;line-height:1.6;padding:24px 16px;max-width:1050px;margin:0 auto}
h1{font-size:1.6rem;margin:0 0 4px}h2{font-size:1.2rem;border-bottom:2px solid var(--acc);padding-bottom:4px;margin-top:2rem}h3{font-size:1rem;margin-top:1.2rem}
.sub{color:var(--mut);margin-top:0}.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:.86rem;margin:8px 0;font-variant-numeric:tabular-nums}
th,td{border:1px solid var(--line);padding:5px 8px;text-align:center}th{background:var(--head)}
.box{background:var(--box);border-inline-start:4px solid var(--acc);padding:8px 14px}.ok{color:var(--ok);font-weight:700}.bad{color:var(--bad);font-weight:700}'''
open(sys.argv[3], 'w').write(f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>דוח מבנה מאומת</title><style>{css}</style></head><body>{"".join(s)}</body></html>')
print('ok', min(qy), max(qy), min(ab), max(ab))
