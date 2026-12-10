import sys, re, html, json
SP = sys.argv[1]
src = open(f'{SP}/structure_report_v3.html').read()
head, body = src.split('<body>', 1); body = body.replace('</body></html>', '')
parts = body.split('<h2>')
pre, secs = parts[0], ['<h2>' + p for p in parts[1:]]
def title(s): return re.match(r'<h2>([^<]*)</h2>', s).group(1)
bynum = {re.match(r'(\d+)\.', title(s)).group(1): s for s in secs}
def renum(s, new):
    t = title(s); t2 = re.sub(r'^\d+\.\s*', '', t)
    s = s.replace(f'<h2>{t}</h2>', f'<h2>{new} {t2}</h2>', 1)
    # renumber h3 like "7.1" -> new.1
    return re.sub(r'<h3>\d+\.(\d+)\s', lambda m: f'<h3>{new}.{m.group(1)} ', s)
F = json.load(open(f'{SP}/facts.json'))
box = re.search(r'<div class="box">.*?</div>', pre, re.S).group(0)
space = f'''<h2>1.1 המבנה: הגדרה מפורשת</h2>
<div class="box"><p><b>המבנה:</b> מערך הנתונים הוא קבוצה של {F['n']} נקודות שונות זו מזו, שכולן נמצאות בתוך המרחב</p>
<p dir="ltr" style="text-align:center;font-family:ui-monospace,monospace">D = Δ × {{1,…,7}}, &nbsp; Δ = {{ x ∈ ℤ⁶ : 1 ≤ x₁ &lt; x₂ &lt; x₃ &lt; x₄ &lt; x₅ &lt; x₆ ≤ 37 }}</p>
<ul>
<li><b>בלוק א':</b> העמודות (Q,W,E,R,T,Y). זו שרשרת סדר חזקה של 6 ערכים שונים מתוך 1–37.</li>
<li><b>בלוק ב':</b> העמודה ABC, מתוך 1–7.</li>
<li><b>גודל המרחב:</b> <span dir="ltr">|Δ| = 2,324,784</span>, ‏<span dir="ltr">|D| = 16,273,488</span>.</li>
<li>כל 328 הנקודות נמצאות בתוך D.</li>
<li>המבנה נקבע כולו על ידי שלושה אילוצי יסוד:
  <ul>
  <li><b>P1:</b> כל ערך ב־Q..Y בטווח <span dir="ltr">1–37</span></li>
  <li><b>P2:</b> שרשרת סדר חזקה <span dir="ltr">Q &lt; W &lt; E &lt; R &lt; T &lt; Y</span></li>
  <li><b>P3:</b> ABC בטווח <span dir="ltr">1–7</span></li>
  </ul>
  כל שאר האילוצים נגזרים מהם (פרק 2).</li>
</ul></div>'''
part = lambda t: f'<h1 class="part">{t}</h1>'
out = [re.sub(r'<div class="box">.*?</div>', '', pre, flags=re.S).replace('דוח מבנה מאומת: טבלת 7 העמודות', 'דוח מיפוי מאומת: המבנה, העובדות והאילוצים, חוקי המבנה'),
       '<nav class="toc"><b>תוכן:</b>'
       '<ul>'
       '<li><b>חלק 1:</b> המבנה</li>'
       '<li><b>חלק 2:</b> העובדות על המבנה, ואילוצי המבנה</li>'
       '<li><b>חלק 3:</b> חוקי המבנה</li>'
       '<li><b>נספח א\':</b> יומן אימות עצמאי (פלט מכונה)</li>'
       '<li><b>נספח ב\':</b> הפלט הגולמי של סקריפטי הניתוח</li>'
       '</ul></nav>',
       part('חלק 1: המבנה'), box, space,
       renum(bynum['0'], '1.2'), renum(bynum['1'], '1.3'), renum(bynum['4'], '1.4'),
       part('חלק 2: העובדות על המבנה, ואילוצי המבנה'),
       renum(bynum['7'], '2.1'), renum(bynum['2'], '2.2'), renum(bynum['3'], '2.3'), renum(bynum['5'], '2.4'), renum(bynum['6'], '2.5'),
       '<p class="note">על שני חישובי הביטים:</p><ul class="note">'
       '<li>בפרק 2.5 נחסכים 10.108 ביטים לכל שורה. נקודת המוצא שם היא 37⁶ × 7, כלומר אחרי שכבר הוחל P3.</li>'
       '<li>בפרק 2.1 נחסכים 12.510 ביטים לכל שורה. נקודת המוצא שם היא 37⁷, כלומר לפני כל אילוץ.</li>'
       '<li>ההפרש בין שני המספרים, 2.402 ביטים, הוא בדיוק התרומה של P3.</li></ul>',
       part('חלק 3: חוקי המבנה'), renum(bynum['8'], '3.1')]
log = open(f'{SP}/verification_log.txt').read()
raw = open(f'{SP}/machine_output_analysis.txt').read()
out.append(part('נספח א\': יומן אימות עצמאי (פלט מכונה כפי שהוא)'))
out.append('<p>הקובץ structure_log.py מאמת מחדש את כל הטענות בדוח. הוא כתוב ב־Python טהור, בלי numpy ובלי pandas, ומחשב כל טענה מחדש מתוך שורות הנתונים הגולמיות. הוא מדפיס את טביעות האצבע (sha256) של קובצי הקלט ושל הסקריפטים, ואחריהן שורת PASS או FAIL לכל טענה.</p>')
out.append(f'<pre dir="ltr">{html.escape(log)}</pre>')
out.append(part('נספח ב\': הפלט הגולמי של סקריפטי הניתוח (כפי שהוא)'))
out.append(f'<pre dir="ltr">{html.escape(raw)}</pre>')
css_add = '.part{font-size:1.45rem;margin-top:2.6rem;padding:8px 12px;background:var(--box);border-inline-start:6px solid var(--acc)}.toc{background:var(--box);padding:8px 14px;margin:10px 0}pre{background:var(--head);border:1px solid var(--line);padding:10px;overflow-x:auto;font-size:.74rem;line-height:1.35;white-space:pre}.note{color:var(--mut);font-size:.85rem}'
head = head.replace('</style>', css_add + '</style>').replace('<title>דוח מבנה מאומת</title>', '<title>מיפוי מבנה מאומת</title>')
final = ''.join(out).replace('חד־חד־ערכית בשני הכיוונים (פרק 4)', 'חד־חד־ערכית בשני הכיוונים (פרק 1.4)').replace('<td>פרקים 1 ו־2</td>', '<td>פרקים 1.3 ו־2.2</td>')
open(f'{SP}/structure_mapping_report.html', 'w').write(head + '<body>' + final + '</body></html>')
print('ok', len(''.join(out)))
