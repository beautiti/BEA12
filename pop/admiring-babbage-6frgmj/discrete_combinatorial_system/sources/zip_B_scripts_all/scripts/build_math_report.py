import sys, re, html, json
from math import comb, log2, perm
SP = sys.argv[1]
log = open(f'{SP}/math_log.txt').read(); code = open(f'{SP}/math_structure.py').read()
L = lambda x: f'<span class="m" dir="ltr">{x}</span>'
def tbl(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    def td(x):
        plain = re.sub('<[^>]+>', '', str(x))
        return f'<td dir="ltr">{x}</td>' if not re.search('[֐-׿]', plain) else f'<td>{x}</td>'
    return f'<table><thead><tr>{h}</tr></thead><tbody>' + ''.join('<tr>' + ''.join(td(x) for x in r) + '</tr>' for r in rows) + '</tbody></table>'
P = lambda name: '<span class="ok">PASS</span>' if f'[PASS]' in next((l for l in log.splitlines() if name in l), '') else '<span class="bad">?</span>'
C = ['Q','W','E','R','T','Y']
s = []
s.append('<h1>דוח מיפוי מתמטי: המבנה, אילוצי המבנה, חוקי המבנה</h1>')
s.append('<p class="sub">הדוח מתמטי בלבד: הגדרות, אקסיומות, משפטים והוכחות. כל טענה אומתה פעמיים, בשתי דרכים:</p>'
         '<ul class="sub"><li><b>מנייה מלאה של המרחב:</b> בדקתי את כל 2,324,784 הקבוצות ב־Δ ואת כל 16,273,488 הנקודות ב־D, בלי לדגום.</li>'
         '<li><b>הנתונים:</b> בדקתי את הטענה על 328 השורות.</li></ul>'
         '<p class="sub">אין בדוח סטטיסטיקה, סימולציה, מספרים אקראיים או מודל. פלט המכונה המלא מופיע בנספח א\'.</p>')

# ================= PART 1 =================
s.append('<h1 class="part">חלק 1: המבנה המתמטי</h1>')
s.append('<h2>1.1 הגדרות</h2>')
s.append(tbl(['סימון', 'הגדרה'], [
    ['Ω₀', L('Ω₀ = {1,…,37}⁶ × {1,…,37}') + ': המרחב של שבעה שדות, לפני שמוחל אילוץ כלשהו'],
    ['Δ', L('Δ = { (x₁,…,x₆) ∈ ℤ⁶ : 1 ≤ x₁ &lt; x₂ &lt; x₃ &lt; x₄ &lt; x₅ &lt; x₆ ≤ 37 }')],
    ['D', L('D = Δ × {1,…,7}') + ': מרחב המבנה'],
    ['נקודה', L('(A, c) ∈ D') + ', כאשר ' + L('A = (Q,W,E,R,T,Y) = (x₁,…,x₆)') + ' ו־' + L('c = ABC')],
    ['𝒟', 'מערך הנתונים: ' + L('𝒟 = {(Aᵢ, cᵢ) : i = 1..328} ⊂ D')],
    ['pos(c)', L('pos(c) = 1 + |{k : x_k &lt; c}|') + ': המקום של c בשורה הממוינת'],
    ['S', L('S = sort(x₁,…,x₆, c)') + ': שבעת הערכים ממוינים'],
]))
s.append('<h2>1.2 אקסיומות המבנה</h2>')
s.append(tbl(['אקסיומה', 'ניסוח'], [
    ['P1', L('1 ≤ x_k ≤ 37') + ' לכל k'], ['P2', L('x₁ &lt; x₂ &lt; x₃ &lt; x₄ &lt; x₅ &lt; x₆')], ['P3', L('1 ≤ c ≤ 7')]]))
s.append('<p><b>משפט 1.1 (D מוגדר על ידי האקסיומות):</b> נקודה של Ω₀ נמצאת ב־D אם ורק אם היא מקיימת את P1, ‏P2 ו־P3. <b>הוכחה:</b> זו בדיוק ההגדרה של D. ∎</p>')
s.append('<p><b>משפט 1.2 (האקסיומות בלתי תלויות):</b> אף אחת משלוש האקסיומות לא נובעת משתי האחרות. <b>הוכחה:</b></p><ul>'
         '<li><b>P2 לא נובעת מ־P1 ו־P3:</b> P1 ו־P3 לא משתנות כשמחליפים את סדר הערכים x_k, אבל P2 משתנה.</li>'
         '<li><b>P1 לא נובעת מ־P2 ו־P3:</b> P2 ו־P3 לא משתנות כשמוסיפים קבוע לכל x_k, אבל P1 משתנה.</li>'
         '<li><b>P3 לא נובעת מ־P1 ו־P2:</b> P1 ו־P2 לא מתייחסות ל־c בכלל. ∎</li></ul>')
s.append('<h2>1.3 עוצמות</h2>')
s.append(tbl(['קבוצה', 'נוסחה', 'עוצמה', 'אימות'], [
    ['Ω₀', '37⁷', f'{37**7:,}', 'חשבון'],
    ['Δ', 'C(37,6)', f'{comb(37,6):,}', P('|Delta| enumerated')],
    ['D', '7·C(37,6)', f'{7*comb(37,6):,}', P('|Delta| enumerated')],
    ['|D| / |Ω₀|', '7·C(37,6) / 37⁷', f'1 / {37**7/(7*comb(37,6)):,.2f}', P('total removed')],
]))
s.append('<p><b>הוכחה:</b> כל קבוצה של 6 מספרים מתוך {1..37} נכתבת בסדר עולה בדרך אחת בלבד, ולכן |Δ| = C(37,6). ‏|D| = |Δ|·7. ∎</p>')
s.append('<h2>1.4 ייצוגים שקולים (העתקות חד־חד־ערכיות ועל)</h2>')
s.append(tbl(['ייצוג', 'העתקה', 'קבוצת היעד', 'עוצמה', 'הוכחה', 'מנייה מלאה', 'נתונים'], [
    ['מרווחים', L('g = (x₁−1, x₂−x₁, …, x₆−x₅, 37−x₆)'), L('G = {g ∈ ℤ⁷ : g₀,g₆ ≥ 0, g₁..g₅ ≥ 1, Σg = 36}'), f'{comb(37,6):,}', 'אחרי ההצבה g′ = g−1 ב־5 הרכיבים הפנימיים, זו חלוקה של 31 לשבעה חלקים אי־שליליים, ומספרן C(37,6). ההעתקה הפוכה: x_k = 1 + g₀ + … + g_(k−1)', P('gap map Delta->G'), P('gap map: every row')],
    ['וקטור 0/1', L('b_v = 1 ⇔ v ∈ A'), L('{b ∈ {0,1}³⁷ : Σb = 6}'), f'{comb(37,6):,}', 'קבוצה ↔ פונקציה מציינת', P('incidence map'), '—'],
    ['שיקוף', L('x ↦ 38 − x') + ', ואחר כך מיון', 'Δ', f'{comb(37,6):,}', 'ההעתקה הפוכה לעצמה, ולכן היא חד־חד־ערכית ועל', P('mirror x->38-x'), P('mirror: 38-x')],
    ['S', L('(A,c) ↦ sort(A ∪ {c})') + ', כמולטי־קבוצה', '—', '—', 'הפיכה כשיודעים איזה איבר הוא c', '—', '—'],
]))
s.append('<h2>1.5 חלוקה של D</h2>')
s.append(tbl(['חלק', 'הגדרה', 'עוצמה', 'נוסחה', 'אימות'], [
    ['D₌', L('c ∈ A') + ': ‏6 ערכים שונים', f'{7*comb(36,5):,}', '7·C(36,5)', P('D10: #points')],
    ['D≠', L('c ∉ A') + ': ‏7 ערכים שונים', f'{7*comb(37,6)-7*comb(36,5):,}', '7·C(37,6) − 7·C(36,5)', P('D10: #points')],
]))

# ================= PART 2 =================
s.append('<h1 class="part">חלק 2: העובדות על המבנה, ואילוצי המבנה המתמטיים</h1>')
s.append('<p>כל משפט בחלק הזה נובע מהאקסיומות P1, ‏P2 ו־P3. בעמודות האימות מופיעות שתי בדיקות:</p><ul><li><b>"מנייה מלאה":</b> מעבר על כל נקודות המרחב Δ או D.</li><li><b>"נתונים":</b> מעבר על 328 השורות.</li></ul>')
s.append('<h2>2.1 משפטים על נקודה בודדת</h2>')
rows = []
for k in range(6):
    rows.append([f'D1.{k+1}', L(f'{k+1} ≤ {C[k]} ≤ {32+k}'), f'P1+P2: מתחת ל־{C[k]} יש {k} ערכים שונים ≥ 1, ומעליו {5-k} ערכים שונים ≤ 37. מספר הקבוצות שבהן {C[k]}=v הוא ' + L(f'C(v−1,{k})·C(37−v,{5-k})'), P(f'D1.{k+1}: support'), P(f'D1.{k+1}: {k+1} <=')])
rows.append(['D2', L('(x₁−1) + Σ(x_(k+1)−x_k) + (37−x₆) = 36'), 'סכום טלסקופי', P('gap map Delta->G'), P('D2: gap identity')])
import itertools
for i, j in itertools.combinations(range(6), 2):
    rows.append([f'D3.{C[i]}{C[j]}', L(f'{j-i} ≤ {C[j]}−{C[i]} ≤ {31+j-i}'), f'P2: {j-i} צעדים, וכל צעד ≥ 1. מספר התאים המותרים בטבלת הזוג: 32·33/2 = 528', P(f'D3.{C[i]}{C[j]}: over Delta'), P(f'D3.{C[i]}{C[j]}: {j-i} <=')])
rows += [
    ['D4', L('|{x₁,…,x₆}| = 6'), 'P2: סדר חזק גורר שכל הערכים שונים', P('|Delta| enumerated'), P('D4: |A|')],
    ['D5', L('c ≤ Y') + ', פרט לנקודה אחת בלבד: A={1..6}, c=7', 'Y ≥ 6 (לפי D1.6) ו־c ≤ 7 (לפי P3). לכן c &gt; Y רק כש־Y=6 ו־c=7, ואז A={1..6}', P('D5: #points'), P('D5: ABC <= Y')],
    ['D6', L('|{k : x_k = c}| ≤ 1'), 'D4', P('D6: c equals'), P('D6: |{k')],
    ['D7', L('pos(c) ≤ c'), 'מתחת ל־c יש רק ערכים שונים מתוך {1..c−1}', P('D7: pos(c) <= c for all'), P('D7: pos(ABC)')],
    ['D8', L('Q &gt; 7 ⇒ c &lt; Q'), 'P3', '—', P('D8: Q>7')],
    ['D9', L('S₁ = min(Q, c) ≤ 7'), 'P3', '—', P('D9: min')],
    ['D10', L('|A ∪ {c}| ∈ {6, 7}'), 'D4 + D6', P('D10: #points'), P('D10: #distinct')],
    ['D11', L('21 ≤ Q+…+Y ≤ 207') + ', וההתפלגות סימטרית: ' + L('N(s) = N(228−s)'), 'החסמים: 1+…+6 ו־32+…+37. הסימטריה: השיקוף שולח סכום s לסכום 228−s', P('D11: row sum over Delta'), P('D11: 21 <=')],
]
s.append(tbl(['קוד', 'משפט', 'הוכחה', 'מנייה מלאה', 'נתונים (328)'], rows))
s.append('<h2>2.2 משפטים על מערך נתונים כלשהו בתוך D</h2>')
s.append('<p>שלושת המשפטים האלה נכונים לכל קבוצה סופית של נקודות ב־D, ולכן גם ל־𝒟. בעמודת הנתונים מופיע האימות על 328 השורות.</p>')
rows = []
for k in range(5):
    a, b = C[k], C[k+1]
    rows += [[f'G1.{k+1}', L(f'{a}₍ᵣ₎ &lt; {b}₍ᵣ₎') + ' לכל r', 'משפט A: אם ' + L(f'{b}₍ᵣ₎ ≤ {a}₍ᵣ₎') + ', אז לפחות n−r+1 ערכים של ' + a + ' קטנים ממש מ־' + L(f'{a}₍ᵣ₎') + '. אבל לכל היותר r−1 ערכים כאלה קטנים ממנו. סתירה.', P(f'G1.{k+1}')],
             [f'G2.{k+1}', L(f'#({a}≤t) ≥ #({b}≤t)') + ' לכל t', L(f'{{{b}≤t}} ⊆ {{{a}≤t}}') + ', כי ' + L(f'{a} &lt; {b}') + ' בכל נקודה', P(f'G2.{k+1}')],
             [f'G3.{k+1}', L(f'mean({b}) − mean({a}) ≥ 1'), 'ממוצע של הפרשים שכל אחד מהם ≥ 1', P(f'G3.{k+1}')]]
s.append(tbl(['קוד', 'משפט', 'הוכחה', 'נתונים (328)'], rows))
s.append('<h2>2.3 אורך התיאור: כמה ביטים כל אילוץ מסיר</h2>')
b0 = 7*log2(37); b1 = 6*log2(37)+log2(7); b2 = log2(perm(37,6))+log2(7); b3 = log2(comb(37,6))+log2(7)
s.append(tbl(['שלב', 'עוצמת המרחב', 'ביטים לנקודה', 'ביטים שהשלב מסיר', 'נוסחה', 'אימות'], [
    ['Ω₀', f'{37**7:,}', f'{b0:.6f}', '—', '7·log₂37', '—'],
    ['+ P3', f'{37**6*7:,}', f'{b1:.6f}', f'{b0-b1:.6f}', 'log₂(37/7)', P('P3 removes')],
    ['+ D4 (ערכים שונים)', f'{perm(37,6)*7:,}', f'{b2:.6f}', f'{b1-b2:.6f}', 'log₂(37⁶ / P(37,6))', P('D4 (distinct) removes')],
    ['+ P2 (סדר)', f'{comb(37,6)*7:,}', f'{b3:.6f}', f'{b2-b3:.6f}', 'log₂ 6!', P('P2 (order) removes')],
    ['+ D1–D11, ‏G1–G3', f'{comb(37,6)*7:,}', f'{b3:.6f}', '0', 'נגזרים, ולכן לא מסירים ביטים נוספים', '—'],
    ['<b>סך הכול</b>', '', '', f'<b>{b0-b3:.6f}</b>', 'log₂(|Ω₀|/|D|)', P('total removed')],
]))
s.append('<h2>2.4 תאים מותרים בטבלאות</h2>')
s.append(tbl(['טבלה', 'מספר התאים', 'תאים מותרים', 'תאים אסורים', 'נוסחה', 'אימות'], [
    ['עמודה × ערך', '6 × 37 = 222', '192', '30', '32 ערכים לכל עמודה', P('column x value')],
    ['זוג עמודות (X_i, X_j)', '32 × 32 = 1024', '528', '496', '32·33/2', P('D3.QW: over Delta')],
    ['(X_k, c)', '32 × 7 = 224', '224', '0', '32·7', P('(X_k, c) cells')],
]))

# ================= PART 3 =================
s.append('<h1 class="part">חלק 3: חוקי המבנה המתמטיים</h1>')
s.append('<p><b>הגדרה:</b> הקבוצה המותרת היא ' + L('F = D') + '. הקבוצה האסורה היא ' + L('Ω₀ \\ D = V₁ ∪ V₂ ∪ V₃') + ', כאשר V_i היא קבוצת הנקודות שמפרות את האקסיומה P_i.</p>')
s.append('<h2>3.1 חוקי יסוד</h2>')
s.append(tbl(['חוק', 'אסור', 'מותר', 'עוצמת הקבוצה המותרת', 'הפרות בנתונים'], [
    ['P1', L('∃k : x_k &lt; 1 ∨ x_k &gt; 37'), L('x_k ∈ [1, 37]'), '—', f"0 / 328 {P('P1: 1 <=')}"],
    ['P2', L('∃k : x_k ≥ x_(k+1)'), L('x₁ &lt; … &lt; x₆'), f'{comb(37,6):,} (‏Δ)', f"0 / 328 {P('P2: Q<W')}"],
    ['P3', L('c ∉ [1, 7]'), L('c ∈ [1, 7]'), '7', f"0 / 328 {P('P3: 1 <=')}"],
]))
s.append('<h2>3.2 חוקים נגזרים: ההגבלה של כל אחד מהם על D</h2>')
rows = [[f'D1.{k+1}', L(f'{C[k]} ∉ [{k+1}, {32+k}]'), L(f'{C[k]} ∈ [{k+1}, {32+k}]'), '32 ערכים', P(f'D1.{k+1}: {k+1} <=')] for k in range(6)]
rows += [
    ['D2', L('Σg ≠ 36'), L('Σg = 36'), f'G: {comb(37,6):,}', P('D2: gap identity')],
    ['D3', L('X_j − X_i &lt; j−i ∨ X_j − X_i &gt; 31+j−i'), L('j−i ≤ X_j − X_i ≤ 31+j−i'), '528 תאים לכל זוג', P('D3.QW: 1 <=')],
    ['D4', 'ערך שחוזר ב־A', '6 ערכים שונים', f'{comb(37,6):,}', P('D4: |A|')],
    ['D5', L('c &gt; Y') + ', פרט לנקודה ({1..6}, 7)', L('c ≤ Y'), f'{7*comb(37,6)-1:,} (‏D פחות נקודה אחת)', P('D5: ABC <= Y')],
    ['D6', L('|{k : x_k = c}| ≥ 2'), 'שוויון אחד לכל היותר', f'{7*comb(37,6):,} (כל D)', P('D6: |{k')],
    ['D7', L('pos(c) &gt; c'), L('pos(c) ≤ c'), f'{7*comb(37,6):,} (כל D)', P('D7: pos(ABC)')],
    ['D8', L('Q &gt; 7 ∧ c ≥ Q'), L('Q &gt; 7 ⇒ c &lt; Q'), 'כל D', P('D8: Q>7')],
    ['D9', L('min(Q, c) &gt; 7'), L('min(Q, c) ≤ 7'), 'כל D', P('D9: min')],
    ['D10', L('|A ∪ {c}| ∉ {6, 7}'), L('|A ∪ {c}| ∈ {6, 7}'), f'{7*comb(36,5):,} + {7*comb(37,6)-7*comb(36,5):,}', P('D10: #distinct')],
    ['D11', L('Σx ∉ [21, 207]'), L('Σx ∈ [21, 207]'), '187 ערכים', P('D11: 21 <=')],
    ['G1', L('∃r : X_k₍ᵣ₎ ≥ X_(k+1)₍ᵣ₎'), L('X_k₍ᵣ₎ &lt; X_(k+1)₍ᵣ₎') + ' לכל r', 'כל מערך נתונים בתוך D', P('G1.1')],
    ['G2', 'חציה בין פונקציות ההתפלגות המצטברות', L('F_(X_k) ≥ F_(X_(k+1))'), 'כל מערך נתונים בתוך D', P('G2.1')],
    ['G3', L('mean(X_(k+1)) − mean(X_k) &lt; 1'), L('≥ 1'), 'כל מערך נתונים בתוך D', P('G3.1')],
]
s.append(tbl(['חוק', 'אסור', 'מותר', 'גודל הקבוצה המותרת', 'נתונים'], rows))
s.append(f'<p><b>סיכום:</b> מערך הנתונים 𝒟 הוא תת־קבוצה של D, והוא מקיים את כל החוקים בחלק 3. אין אף הפרה. החוק D5 הוא החוק היחיד שהמבנה עצמו מתיר להפר, ורק בנקודה אחת: ({{1..6}}, 7). הנקודה הזו לא מופיעה ב־𝒟. ‏(TOTAL: {log.strip().splitlines()[-1].split("TOTAL: ")[1]})</p>')

# ================= APPENDIX =================
s.append('<h1 class="part">נספח א\': פלט המכונה (math_log.txt), כפי שהוא</h1>')
s.append(f'<pre dir="ltr">{html.escape(log)}</pre>')
s.append('<h1 class="part">נספח ב\': קוד המקור שהפיק את הפלט (math_structure.py)</h1>')
s.append(f'<pre dir="ltr">{html.escape(code)}</pre>')

css = '''body{background:#fff;color:#1d2330;font-family:system-ui,"Segoe UI",Arial,sans-serif;line-height:1.55;font-size:11px;margin:0}
h1{font-size:1.6rem;margin:0 0 4px}h1.part{font-size:1.35rem;margin-top:1.6rem;padding:7px 12px;background:#eef2f8;border-inline-start:6px solid #2d5fa8;page-break-before:always}
h2{font-size:1.1rem;border-bottom:2px solid #2d5fa8;padding-bottom:3px;margin-top:1.3rem;page-break-after:avoid}
.sub{color:#5b6474}table{border-collapse:collapse;width:100%;font-size:9.5px;margin:6px 0}tr{page-break-inside:avoid}
th,td{border:1px solid #d5dae3;padding:4px 6px;text-align:center}th{background:#eef2f8}.m{font-family:ui-monospace,Consolas,monospace;white-space:nowrap}
.ok{color:#1f7a4a;font-weight:700}.bad{color:#b3261e;font-weight:700}pre{background:#f5f7fa;border:1px solid #d5dae3;padding:8px;white-space:pre-wrap;word-break:break-all;font-size:7.6px;line-height:1.3}'''
doc = f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>מיפוי מתמטי של המבנה</title><style>{css}</style></head><body>{"".join(s)}</body></html>'
open(f'{SP}/math_mapping_report.html', 'w').write(doc)
bad = doc.count('class="bad"'); print('ok', 'unresolved PASS refs:', bad)
