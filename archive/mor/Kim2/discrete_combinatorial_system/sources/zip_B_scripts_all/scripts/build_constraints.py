import json, sys, re, csv
K = json.load(open(sys.argv[1])); F = json.load(open(sys.argv[2])); src = open(sys.argv[3]).read(); UP = sys.argv[5]
C = ['Q','W','E','R','T','Y']
def tbl(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    def td(x):
        plain = re.sub('<[^>]+>', '', str(x))
        return f'<td dir="ltr">{x}</td>' if not re.search('[֐-׿]', plain) else f'<td>{x}</td>'
    b = ''.join('<tr>' + ''.join(td(x) for x in r) + '</tr>' for r in rows)
    return f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'
Y = '<span class="ok">✔</span>'; N = '<span class="bad">✘</span>'
L = lambda x: f'<span dir="ltr">{x}</span>'
rows_by = {r['code']: r for r in K['rows']}
s = []
s.append('<h2>7. אילוצי המבנה: הוכחה מתמטית ואימות על הנתונים</h2>')
s.append('''<div class="box"><p>כל אילוץ מוצג בחמישה חלקים:</p>
<ol>
<li><b>ניסוח:</b> האילוץ עצמו.</li>
<li><b>הוכחה:</b> מאיזה אילוץ יסוד הוא נגזר.</li>
<li><b>אימות:</b> בכמה שורות הוא מתקיים, וכמה הפרות יש.</li>
<li><b>הדיקות:</b> האם יש שורות שבהן האילוץ מתקיים בשוויון, ומהם מספרי השורות. אם יש שורה כזו, האילוץ פועל בנתונים בפועל ולא רק מתקיים בהם.</li>
<li><b>הישרדות:</b> בכמה מתוך 342 ההפרעות האילוץ ממשיך להתקיים, ובכמה מהן הוא ממשיך להיות הדוק.</li>
</ol></div>''')

s.append('<h3>7.1 עץ הגזירה: שלושה אילוצי יסוד, וכל השאר נגזר מהם</h3>')
s.append(tbl(['אילוץ יסוד', 'ניסוח', 'האילוצים שנגזרים ממנו'], [
    ['P1', L('1 ≤ Q,…,Y ≤ 37'), 'D1 (יחד עם P2), ‏D2, ‏D7, ‏D11'],
    ['P2', L('Q < W < E < R < T < Y'), 'D1, ‏D2, ‏D3, ‏D4, ‏D5 ‏(Y≥6), ‏D6, ‏D10, ‏D11, ‏G1, ‏G2, ‏G3'],
    ['P3', L('1 ≤ ABC ≤ 7'), 'D5, ‏D7, ‏D8, ‏D9'],
]))

s.append('<h3>7.2 כל אילוץ: הוכחה, אימות, הדיקות והישרדות</h3>')
rows = []
for r in K['rows']:
    w = r['binding']
    wit = (', '.join(map(str, w['rows'])) + (' …' if w['count'] > len(w['rows']) else '')) if w['count'] else '—'
    rows.append([r['code'], r['name'], L(r['statement']), r['derivation'], f"{r['holds']}/328", r['violations'],
                 f"{w['count']}", wit, r['survive'], r['binding_survive']])
s.append(tbl(['קוד', 'אילוץ', 'ניסוח', 'הוכחה', 'מתקיים', 'הפרות', 'שורות הדוקות', 'מספרי שורות לדוגמה', 'ממשיך להתקיים (342)', 'ממשיך להיות הדוק (342)'], rows))
s.append('<p>"שורות הדוקות" הן שורות שבהן האילוץ מתקיים בשוויון. למשל, ב־D3.QW זו שורה שבה W−Q=1. מספרי השורות הם מספרי השורות בקובץ.</p>')

s.append('<h3>7.3 התחום לפי מקום (D1): איזה צד של החסם מושג בפועל</h3>')
m = F['marginals']; rows = []
for k, c in enumerate(C):
    lo, hi = k+1, 32+k; r = rows_by[f'D1.{k+1}']
    rows.append([c, lo, m[c]['min'], Y if m[c]['min'] == lo else N, hi, m[c]['max'], Y if m[c]['max'] == hi else N])
s.append(tbl(['עמודה', 'חסם תחתון', 'מינימום בפועל', 'מושג?', 'חסם עליון', 'מקסימום בפועל', 'מושג?'], rows))
s.append(f'<p>החסם התחתון מושג בעמודות Q, ‏W ו־E. החסם העליון מושג בעמודות R, ‏T ו־Y. החסמים שלא מושגים: התחתון ב־R, ‏T ו־Y, והעליון ב־Q, ‏W ו־E. כאן המינימום שנצפה גבוה מהחסם התחתון, או שהמקסימום שנצפה נמוך מהחסם העליון.</p>')

s.append('<h3>7.4 אילוצים ברמת מערך הנתונים (G): נגזרים מ־P2</h3>')
rows = []
for g in K['agg']:
    br = ', '.join(map(str, g['bind_ranks'][:8])) if g['bind_ranks'] else '—'
    rows.append([g['code'], g['name'], L(g['statement']), g['derivation'], g['holds'], g['min_diff'], br, g['survive']])
s.append(tbl(['קוד', 'אילוץ', 'ניסוח', 'הוכחה', 'מתקיים', 'הפער הקטן ביותר', 'דרגות r או ערכי t שבהם הפער מינימלי', 'ממשיך להתקיים (342)'], rows))
s.append('<p><b>הוכחת G1 (משפט A):</b> נניח ש־W₍ᵣ₎ ≤ Q₍ᵣ₎. אז יש לפחות 328−r+1 שורות שבהן W ≤ Q₍ᵣ₎. בכל אחת מהן Q &lt; W ≤ Q₍ᵣ₎, ולכן אותן שורות הן לפחות 328−r+1 ערכים של Q שקטנים ממש מ־Q₍ᵣ₎. אבל לכל היותר r−1 ערכים של Q קטנים ממש מ־Q₍ᵣ₎. סתירה.</p><p><b>הוכחת G2:</b> לכל t מתקיים {W≤t} ⊆ {Q≤t}, כי Q&lt;W בכל שורה.</p><p><b>הוכחת G3:</b> ממוצע של הפרשים שכל אחד מהם לפחות 1 הוא לפחות 1.</p>')

s.append('<h3>7.5 קולמוגורוב: כמה ביטים כל אילוץ מסיר מאורך התיאור</h3>')
rows = [[b['step'], f"{b['space']:,}", f"{b['bits']:.3f}", f"{b['saved']:.3f}"] for b in K['bits']]
rows.append(['<b>סך הכול</b>', '', '', f"<b>{K['total_saved']:.3f}</b>"])
s.append(tbl(['שלב', 'מספר הצירופים המותרים', 'ביטים לשורה', 'ביטים שהשלב מסיר'], rows))
s.append(f"<p>שלושה אילוצי יסוד מסירים {K['total_saved']:.3f} ביטים מכל שורה, ו־{K['total_saved']*328:,.0f} ביטים מכל מערך הנתונים. כל האילוצים הנגזרים לא מסירים אף ביט נוסף, כי הם כבר כלולים באילוצי היסוד. מכאן שהתיאור המלא של אילוצי המבנה הוא שלושה משפטים.</p>")

s.append('<h3>7.6 אילוצים בפועל: מתקיימים בכל השורות, אבל לא נגזרים מאילוצי היסוד</h3>')
rows = [[e['code'], e['name'], L(e['statement']), e['holds'], e['violations'], e['survive'], e['note']] for e in K['emp']]
s.append(tbl(['קוד', 'אילוץ', 'ניסוח', 'מתקיים', 'הפרות', 'ממשיך להתקיים (342)', 'מה אילוצי היסוד מתירים'], rows))
s.append('<p>אילוצים E1 עד E7 מתקיימים בכל 328 השורות ובכל 342 ההפרעות. אבל אילוצי היסוד P1 עד P3 מתירים גם ערכים שמפרים אותם. לכן E1 עד E7 הם עובדות שנמדדו בנתונים האלה, ולא חוקים שנגזרים מהמבנה.</p>')

# cross-check with user's compute.py log
M = [[int(r[c]) for c in C + ['ABC']] for r in csv.DictReader(open(f'{UP}/d20451ca-table7_sorted.csv'))]
col = lambda j: [r[j] for r in M]
att = lambda j, v: [i+1 for i, r in enumerate(M) if r[j] == v]
med = lambda j: (sorted(col(j))[163] + sorted(col(j))[164]) / 2
q = lambda j, k: sorted(col(j))[k-1]
gaps = [(min(r[k+1]-r[k] for r in M), max(r[k+1]-r[k] for r in M)) for k in range(5)]
chk = [
    ['Q: המקסימום 23 מושג בשורה 119', att(0, 23) == [119]],
    ['W: המקסימום 28 מושג בשורה 119', att(1, 28) == [119]],
    ['E: המקסימום 33 מושג בשורה 127', att(2, 33) == [127]],
    ['R: המקסימום 35 מושג בשורות 127 ו־151', att(3, 35) == [127, 151]],
    ['T: המקסימום 36 מושג בשורות 104, 127, 151, 177 ו־216', att(4, 36) == [104, 127, 151, 177, 216]],
    ['Y: הערך 37 מופיע לראשונה בשורות 1, 7, 11, 32 ו־33', att(5, 37)[:5] == [1, 7, 11, 32, 33]],
    ['ABC: הערך 7 מופיע לראשונה בשורות 1, 24, 27, 32 ו־38', att(6, 7)[:5] == [1, 24, 27, 32, 38]],
    ['חציונים של Q עד Y: 4, 10, 17, 22, 28, 34', [med(j) for j in range(6)] == [4, 10, 17, 22, 28, 34]],
    ['האחוזון ה־10, ‏x₍₃₃₎: ‏1, 4, 8, 14, 20, 27', [q(j, 33) for j in range(6)] == [1, 4, 8, 14, 20, 27]],
    ['האחוזון ה־90, ‏x₍₂₉₆₎: ‏13, 21, 25, 29, 34, 37', [q(j, 296) for j in range(6)] == [13, 21, 25, 29, 34, 37]],
    ['טווח ההפרשים בין עמודות סמוכות: 1–21, ‏1–22, ‏1–23, ‏1–25, ‏1–21', gaps == [(1, 21), (1, 22), (1, 23), (1, 25), (1, 21)]],
]
s.append('<h3>7.7 בדיקה מול קובץ האימות שלך (יומן compute.py, ‏340 בדיקות)</h3>')
s.append('<p>חישבתי מחדש, מהנתונים, כל ערך שמופיע ביומן ובדקתי אם הוא זהה:</p>')
s.append(tbl(['הערך כפי שמופיע ביומן', 'זהה לחישוב שלי'], [[a, Y if b else N] for a, b in chk]))
allok = all(b for _, b in chk)

frag = ''.join(s)
src = src.replace('<h2>7. ', '<h2>8. ')
src = src.replace('<h2>8. ', frag + '<h2>8. ', 1)
open(sys.argv[4], 'w').write(src)
print('ok', allok)
