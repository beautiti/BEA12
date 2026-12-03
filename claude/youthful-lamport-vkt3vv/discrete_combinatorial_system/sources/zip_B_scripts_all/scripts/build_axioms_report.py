import sys, re, html, json
from math import comb
SP, UP = sys.argv[1], sys.argv[2]
log = open(f'{SP}/axioms_log.txt').read(); code = open(f'{SP}/math_axioms.py').read(); J = json.load(open(f'{SP}/axioms.json'))
ulog = open(f'{UP}/7282986c-________3.txt').read().splitlines()
L = lambda x: f'<span class="m" dir="ltr">{x}</span>'
def tbl(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    def td(x):
        plain = re.sub('<[^>]+>', '', str(x))
        return f'<td dir="ltr">{x}</td>' if not re.search('[֐-׿]', plain) else f'<td>{x}</td>'
    return '<table><thead><tr>' + h + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(td(x) for x in r) + '</tr>' for r in rows) + '</tbody></table>'
def P(sub):
    line = next((l for l in log.splitlines() if sub in l and l.startswith('[')), None)
    if line is None: return '<span class="bad">?</span>'
    return '<span class="ok">PASS</span>' if line.startswith('[PASS]') else ('<span class="inf">INFO</span>' if line.startswith('[INFO]') else '<span class="bad">FAIL</span>')
def sec_lines(tag): return '\n'.join(l for l in log.splitlines() if f'] {tag} |' in l)
pre = lambda t: f'<pre dir="ltr">{html.escape(t)}</pre>'
Y = '✔'
s = []
s.append('<h1>מיפוי מתמטי: צורה גאומטרית רב־ממדית, חסומה, בעלת סימטריה שבורה</h1>')
s.append('<p class="sub">הדוח כולל אקסיומות, חוקים, הוכחות ואימות מכונה. כל טענה אומתה במנייה מדויקת של האובייקט המתמטי כולו, או על 328 השורות, או בשתי הדרכים.</p>'
         '<p class="sub">אין בדוח מספרים אקראיים, סימולציה, מודל או סטטיסטיקה. פלט המכונה המלא מופיע בנספח א\'.</p>')
s.append('<div class="box"><p><b>הדרישה:</b> המבנה דטרמיניסטי, יש לו פירוק יחיד, והוא מתקיים על כל תת־קבוצה.</p><p>הטבלה מראה, לכל אקסיומה ולכל חוק, אם הוא עומד בשלוש הדרישות.</p></div>')
s.append(tbl(['רכיב', 'דטרמיניסטי', 'פירוק יחיד', 'מתקיים על כל תת־קבוצה', 'הנימוק'], [
    ['אקסיומה 1: הסדר והנבדלות', Y, Y, Y, 'טענה כמותית "לכל שורה", ולכן נשמרת גם בכל תת־קבוצה. אומת על כל 53,628 תת־הקבוצות בנות 2 שורות, ועל כל 328 תת־הקבוצות בנות 327 שורות.'],
    ['אקסיומה 2: היציבות המקומית', Y, Y, Y, 'טענה "לכל שורה" על שכנים צמודים'],
    ['אקסיומה 3: השלמות הקינונית', Y, Y, Y, 'השרשרת מקוננת בכל שורה בנפרד. משפט A נכון לכל תת־קבוצה, לפי ההוכחה.'],
    ['אקסיומה 4: השימור והשלילה', Y, Y, Y, 'זהויות שמתקיימות בכל שורה'],
    ['חוק 1: מערכת האילוצים האלגברית', Y, Y, Y, 'Hx ≤ b בכל שורה'],
    ['חוק 2: הגבולות והחלונות החסומים', Y, Y, Y + ' (החלונות עצמם)', 'החלונות נקבעים על ידי המבנה. הקצוות שנצפו (מינימום ומקסימום) אינם נשמרים בתת־קבוצה, ולכן הם אינם חוק.'],
    ['חוק 3: השבירה הלוגית', Y, Y, 'השבירה שגורם ABC: ' + Y + '<br>השבירה ברמת מערך הנתונים: לא', 'השבירה שגורם ABC היא תכונה של D, ולכן נכונה לכל תת־קבוצה. השבירה ברמת מערך הנתונים, כלומר שהקבוצה המיוצבת היא רק הזהות, היא תכונה של כל 328 השורות יחד. היא לא נשמרת בכל תת־קבוצה.'],
    ['חוק 4: הפירוק היחיד', Y, Y, Y, 'העתקה חד־חד־ערכית ועל, שפועלת על כל שורה בנפרד'],
]))

# ---------------- PART 1: SHAPE ----------------
s.append('<h1 class="part">חלק 1: הצורה, האובייקט הגאומטרי</h1>')
s.append('<h2>1.1 הגדרה</h2>')
s.append('<p>' + L('Δ = { x ∈ ℤ⁶ : 1 ≤ x₁ &lt; x₂ &lt; … &lt; x₆ ≤ 37 }') + ', ‏' + L('D = Δ × {1,…,7}') + '. העמודות: ‏' + L('(x₁,…,x₆) = (Q,W,E,R,T,Y)') + ', ‏' + L('c = ABC') + '.</p>')
s.append('<p><b>משפט 1.1 (הצורה היא סימפלקס):</b> נגדיר את ההעתקה ' + L("g′(x) = (x₁−1, x₂−x₁−1, …, x₆−x₅−1, 37−x₆)") + '. היא מעתיקה את Δ, בהתאמה חד־חד־ערכית ועל, על נקודות השריג של הסימפלקס ' + L("Σ₃₁ = { g′ ∈ ℤ⁷ : g′ ≥ 0, Σg′ = 31 }") + ', שהוא סימפלקס בממד 6. מכאן ש־Δ היא צורה <b>קמורה, חסומה ובממד 6</b>, עם 7 קודקודים. ‏D מורכב מ־7 עותקים מקבילים שלה, אחד לכל ערך של c. ' + P('slack map Delta') + '</p>')
s.append(tbl(['גודל', 'ערך', 'אימות'], [
    ['מספר נקודות השריג |Δ| (פולינום ארהרט C(t+6,6) ב־t=31)', f'{comb(37,6):,}', P('enumerated |Delta|')],
    ['הנפח האוקלידי בממד 6 של הפוליטופ הממשי: 31⁶/6!', f"{J['vol']:,.4f}", P('Euclidean 6-volume')],
    ['|D| (שבע שכבות)', f'{7*comb(37,6):,}', P('full structure D')],
    ['מספר הקודקודים', '7', P('exactly 7 vertices')],
]))
s.append('<h2>1.2 שבעת הקודקודים</h2><p>בכל קודקוד, כל 31 יחידות המרווח נמצאות במרווח אחד מתוך 7.</p>')
s.append(tbl(['קודקוד', 'המרווח שמכיל את כל 31 היחידות', '(Q,W,E,R,T,Y)'], [[f'v{j}', ['Q−1', 'W−Q−1', 'E−W−1', 'R−E−1', 'T−R−1', 'Y−T−1', '37−Y'][j], str(tuple(v))] for j, v in enumerate(J['verts'])]))
s.append(f'<p>אף שורה בנתונים אינה קודקוד. {P("no data row is a vertex")}</p>')
s.append('<h2>1.3 הסימטריה של הצורה</h2><p>כל תמורה של 7 המרווחים g′ שומרת על התנאים g′ ≥ 0 ו־Σg′ = 31. לכן חבורת הסימטריה של הסימפלקס היא S₇, עם 7! = 5,040 איברים. השיקוף ' + L('x ↦ 38 − x') + ' הוא איבר של S₇: התמורה שהופכת את סדר המרווחים. ' + P('shape symmetry') + '</p>')

# ---------------- PART 2: AXIOMS ----------------
s.append('<h1 class="part">חלק 2: האקסיומות</h1>')
s.append('<h2>אקסיומה 1: הסדר והנבדלות</h2>')
s.append('<p><b>ניסוח:</b></p><ul><li>' + L('1 ≤ x_k ≤ 37') + '</li><li>' + L('x₁ &lt; x₂ &lt; … &lt; x₆') + '</li><li>' + L('1 ≤ c ≤ 7') + '</li></ul>'
         '<p><b>מה נובע ממנה:</b></p><ul><li>כל ששת הערכים בשורה שונים זה מזה.</li><li>' + L('x_i &lt; x_j') + ' לכל i&lt;j (טרנזיטיביות).</li></ul>'
         '<p><b>מתקיימת על כל תת־קבוצה:</b> כן. זו טענה "לכל שורה", וגם משפט A שנגזר ממנה נשמר בכל תת־קבוצה.</p>'
         '<p><b>שימי לב:</b> השונות בין שורות, כלומר שאין שתי שורות זהות, נצפתה בנתונים. היא לא נובעת מהאקסיומה.</p>')
s.append(pre(sec_lines('AX1-ORDER')))
s.append('<h2>אקסיומה 2: היציבות המקומית</h2>')
s.append('<p><b>ניסוח:</b> כל קואורדינטה כלואה בחלון שנקבע רק על ידי שתי השכנות הצמודות שלה: ' + L('x_(k−1)+1 ≤ x_k ≤ x_(k+1)−1') + ', כאשר ' + L('x₀ = 0') + ' ו־' + L('x₇ = 38') + '.</p>'
         '<p><b>משפט (מקומי גורר גלובלי):</b> שבעת אי־השוויונות בין קואורדינטות צמודות גוררים את כל 15 אי־השוויונות בין זוגות, ואת כל חלונות המקום. ההוכחה בסכום טלסקופי.</p>'
         '<p><b>יציבות:</b> אם מזיזים קואורדינטה אחת ביחידה אחת והיא נשארת בתוך החלון המקומי שלה, הנקודה נשארת בתוך Δ. מספר התזוזות האפשריות בכל שורה: ' + str(J['moves']) + '.</p>')
s.append(pre(sec_lines('AX2-LOCAL')))
s.append('<h2>אקסיומה 3: השלמות הקינונית</h2>')
s.append('<p><b>ניסוח:</b> לכל רישא קבילה ' + L('(x₁,…,x_k)') + ', כלומר רישא שבה ' + L('x_j ≤ 31+j') + ', קבוצת ההשלמות לנקודה מלאה מקיימת שלושה דברים:</p><ul>'
         '<li>היא לא ריקה.</li>'
         '<li>גודלה בדיוק ' + L('C(37 − x_k, 6 − k)') + '.</li>'
         '<li>הקבוצות מקוננות: ' + L('Δ ⊇ Δ(x₁) ⊇ Δ(x₁,x₂) ⊇ … ⊇ {x}') + '.</li></ul>'
         '<p><b>הוכחה:</b> זהות "מקל ההוקי": ' + L('Σ_v C(37−v, 5−k) = C(37−x_k, 6−k)') + '.</p>'
         '<p><b>מתי השרשרת מתקצרת:</b> השרשרת יורדת ממש עד שהיא מגיעה ל־1. היא מגיעה ל־1 לפני הצעד השישי אם ורק אם ' + L('x_t = 31+t') + ', ואז כל הקואורדינטות הבאות כפויות.</p>'
         '<p><b>ברמת מערך הנתונים:</b> משפט A, ' + L('X_k₍ᵣ₎ &lt; X_(k+1)₍ᵣ₎') + ' לכל דרגה r.</p>')
s.append(pre(sec_lines('AX3-NESTED')))
s.append('<h2>אקסיומה 4: השימור והשלילה</h2>')
s.append('<p><b>שימור:</b></p><ul>'
         '<li>' + L('Σg = 36') + '</li><li>' + L("Σg′ = 31") + '</li>'
         '<li>' + L('|A| + |Aᶜ| = 37') + '</li><li>' + L('ΣA + ΣAᶜ = 703') + '</li></ul>'
         '<p><b>שלילה:</b> ההעתקה ' + L('μ(x) = 38 − x') + ' היא אינוולוציה, כלומר ' + L('μ∘μ = id') + '. היא שומרת על Δ, הופכת את סדר וקטור המרווחים, ומעתיקה סכום s לסכום 228 − s.</p>'
         f"<p>בנתונים: מספר השורות ש־μ משאירה במקומן הוא {J['mirror_fixed']}. מספר השורות שהתמונה שלהן תחת μ היא גם שורה בנתונים הוא {J['mirror_inter']}.</p>")
s.append(pre(sec_lines('AX4-CONSERVE')))

# ---------------- PART 3: LAWS ----------------
s.append('<h1 class="part">חלק 3: החוקים המתמטיים של המבנה</h1>')
s.append('<h2>חוק 1: מערכת האילוצים האלגברית</h2>')
s.append('<p>המערכת היא ' + L('Hx ≤ b') + ', עם 7 אי־שוויונות לינאריים על x. נוספים עליהם שני אי־שוויונות על c: ' + L('1 ≤ c ≤ 7') + '.</p>')
s.append(tbl(['שורה', 'H (על x₁..x₆)', 'b', 'המרווח המתאים (g′)'], [
    ['1', '(−1, 0, 0, 0, 0, 0)', '−1', 'x₁ − 1'], ['2', '(1, −1, 0, 0, 0, 0)', '−1', 'x₂ − x₁ − 1'], ['3', '(0, 1, −1, 0, 0, 0)', '−1', 'x₃ − x₂ − 1'],
    ['4', '(0, 0, 1, −1, 0, 0)', '−1', 'x₄ − x₃ − 1'], ['5', '(0, 0, 0, 1, −1, 0)', '−1', 'x₅ − x₄ − 1'], ['6', '(0, 0, 0, 0, 1, −1)', '−1', 'x₆ − x₅ − 1'], ['7', '(0, 0, 0, 0, 0, 1)', '37', '37 − x₆']]))
s.append(f"<p>הזהות: סכום שבעת המרווחים תמיד 31. מספר אי־השוויונות ההדוקים (שמתקיימים בשוויון) בכל שורה: {J['tight']}. שורה עם 0 אי־שוויונות הדוקים היא נקודה פנימית של הצורה.</p>")
s.append(pre(sec_lines('L1-ALGEBRA')))
s.append('<h2>חוק 2: הגבולות והחלונות החסומים</h2>')
s.append('<p>החלונות שהמבנה קובע:</p><ul>'
         '<li><b>חלון לפי מקום:</b> ' + L('[k, 31+k]') + ', ברוחב 32.</li>'
         '<li><b>חלון לזוג קואורדינטות:</b> ' + L('[j−i, 31+j−i]') + '.</li>'
         '<li><b>סכום השורה:</b> ' + L('[21, 207]') + '.</li>'
         '<li><b>טווח השורה:</b> ' + L('[5, 36]') + '.</li>'
         '<li><b>ABC:</b> ' + L('[1, 7]') + '.</li></ul>'
         '<p>הטווחים ש"observed" מציין בפלט הם הערכים שנצפו בנתונים.</p>')
s.append(pre(sec_lines('L2-WINDOWS')))
s.append('<h2>חוק 3: השבירה הלוגית (שבירת הסימטריה)</h2>')
s.append('<p>לצורה יש סימטריה מלאה S₇, עם 5,040 איברים. הסימטריה נשברת בשתי רמות:</p>'
         '<ol><li><b>ברמת המבנה:</b> כל אחת מ־5,039 התמורות שאינן הזהות משנה, בנקודה אחת לפחות של D, את התשובה לשאלה "האם c ∈ A". לכן הקואורדינטה ABC שוברת את כל הסימטריות של הצורה.</li>'
         '<li><b>ברמת מערך הנתונים:</b> התמורה היחידה שמעתיקה את מערך הנתונים על עצמו היא הזהות. מבין שאר התמורות, החפיפה הגדולה ביותר בין מערך הנתונים לתמונה שלו היא ' + str(J['best_overlap']) + ' שורות מתוך 328.</li></ol>'
         '<p><b>השבירה בחוק c ≤ Y:</b> החוק מתקיים בכל D חוץ מנקודה אחת בדיוק: ((1,…,6), 7). הנקודה הזו לא מופיעה בנתונים.</p>'
         '<p><b>החוק pos(ABC) ≤ ABC אינו סימטרי:</b> הוא מתקיים בכל השורות, אבל הגרסה המשוקפת שלו, pos(ABC) ≥ 8 − ABC, נכשלת לפחות בשורה אחת.</p>')
s.append(pre(sec_lines('L3-BREAK')))
s.append('<h2>חוק 4: הפירוק היחיד</h2>')
s.append('<p>לכל נקודה יש פירוק יחיד בכל אחד מהייצוגים האלה:</p><ul>'
         '<li><b>דרגה במערכת המספרים הקומבינטורית:</b> ' + L('rank(A) = Σ C(x_k − 1, k)') + '. זו התאמה חד־חד־ערכית ועל בין Δ לבין ' + L('{0,…,2,324,783}') + '.</li>'
         '<li><b>הנקודה (A,c):</b> מתאימה למספר יחיד ' + L('7·rank(A) + c − 1') + ' בטווח ' + L('[0, |D| − 1]') + '.</li>'
         '<li><b>וקטור המרווחים.</b></li>'
         '<li><b>וקטור 0/1.</b></li>'
         '<li><b>השורה הממוינת S יחד עם pos(c).</b></li></ul>'
         '<p>D עצמו מתפרק, באופן יחיד, לאיחוד זר של 7 שכבות.</p>')
s.append(pre(sec_lines('L4-UNIQUE')))

# ---------------- PART 4: user log mapping ----------------
cats = [('בדיקות שלמות: כותרות ואורכים', r'header is|length =', 'שלמות הקלט'),
        ('מיון: תמורה, סדר לא יורד, מולטי־קבוצה, יציבות', r'pi is a permutation|x_\(1\) <= x_\(2\)|same multiset|ties ordered|r-\(i\)', 'אקסיומה 1'),
        ('sup/inf, חסמים שמושגים', r'upper bound|is attained|no b <|lower bound|inf = min|sup = x_', 'חוק 2'),
        ('שרשרת וטרנזיטיביות', r'chain:|transitivity', 'אקסיומה 1, אקסיומה 2'),
        ('משפט A ומסקנותיו', r'Theorem A|Corollary of A', 'אקסיומה 3'),
        ('חציון, כמותונים (משפט B), טווח, ממוצע גזום', r'median|Theorem B|Q\(\d|range =|trimmed|x_\(1\) <= Q', 'חוק 2'),
        ('F_n', r'F_n is', 'אקסיומה 3'),
        ('חלוקה לבלוקים ומשפט C', r'partition|Theorem C|block', 'מתקיים על כל תת־קבוצה'),
        ('תת־סדרות מונוטוניות ורצפים לפי סדר השורות', r' inc:| nondec:| dec:|run |witness subsequence', 'סדר השורות. לא חלק מ־D'),]
rows = []; used = set()
for name, pat, m in cats:
    idx = [i for i, l in enumerate(ulog) if l.startswith('[PASS]') and i not in used and re.search(pat, l)]
    used.update(idx); rows.append([name, len(idx), m])
tot = sum(1 for l in ulog if l.startswith('[PASS]'))
rows.append(['<b>סך הכול</b>', f'{len(used)} / {tot}', ''])
s.append('<h1 class="part">חלק 4: המיפוי של יומן compute.py שלך (340 בדיקות)</h1>')
s.append(tbl(['קטגוריה', 'מספר הבדיקות', 'האקסיומה או החוק שהיא מאמתת'], rows))
s.append('<p>תת־הסדרות המונוטוניות והרצפים תלויים בסדר השורות בקובץ. המבנה D לא מגדיר סדר על השורות, ולכן הבדיקות האלה הן עובדות דטרמיניסטיות על הסדרה הזו, ולא חוקים של הצורה.</p>')

s.append('<h1 class="part">נספח א\': פלט המכונה (axioms_log.txt) כפי שהוא</h1>' + pre(log))
s.append('<h1 class="part">נספח ב\': קוד המקור (math_axioms.py)</h1>' + pre(code))
css = '''body{background:#fff;color:#1d2330;font-family:system-ui,"Segoe UI",Arial,sans-serif;line-height:1.55;font-size:11px;margin:0}
h1{font-size:1.55rem;margin:0 0 4px}h1.part{font-size:1.3rem;margin-top:1.4rem;padding:7px 12px;background:#eef2f8;border-inline-start:6px solid #2d5fa8;page-break-before:always}
h2{font-size:1.08rem;border-bottom:2px solid #2d5fa8;padding-bottom:3px;margin-top:1.2rem;page-break-after:avoid}
.sub{color:#5b6474}.box{background:#f1f5fb;border-inline-start:4px solid #2d5fa8;padding:6px 12px;margin:8px 0}
table{border-collapse:collapse;width:100%;font-size:9.5px;margin:6px 0}tr{page-break-inside:avoid}th,td{border:1px solid #d5dae3;padding:4px 6px;text-align:center}th{background:#eef2f8}
.m{font-family:ui-monospace,Consolas,monospace;white-space:nowrap}.ok{color:#1f7a4a;font-weight:700}.inf{color:#5b6474;font-weight:700}.bad{color:#b3261e;font-weight:700}
pre{background:#f5f7fa;border:1px solid #d5dae3;padding:7px;white-space:pre-wrap;word-break:break-word;font-size:7.8px;line-height:1.3}'''
doc = f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>מיפוי מתמטי: הצורה, האקסיומות והחוקים</title><style>{css}</style></head><body>{"".join(s)}</body></html>'
open(f'{SP}/axioms_report.html', 'w').write(doc)
print('ok; unresolved:', doc.count('class="bad"'), '| user-log mapped', len(used), 'of', tot, rows)
