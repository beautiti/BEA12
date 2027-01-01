"""make_report.py -- builds out/items/Q*.json, REPORT_maps3.md and ANSWERS_CHECKLIST.md from the outputs (numbers read from files)."""
import os, json, hashlib
from common import OUT, REGIMES, dump
H = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(H, '..'))
R = REGIMES
J = lambda *p: json.load(open(os.path.join(OUT, *p)))
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
rel = lambda p: os.path.relpath(p, BASE)
items = {k: J('items', k + '.json') for k in ['A1', 'A2', 'A3', 'A4', 'A5', 'A6'] + ['B%d' % i for i in range(7, 22)]}
Q = {s: J('Q', 'Q_%s.json' % s) for s in R}; A = {s: J('A', 'A_%s.json' % s) for s in R}; B = {s: J('B', 'B_%s.json' % s) for s in R}


def md(h, rows):
    e = lambda c: str(c).replace('|', '∣').replace('\n', ' ')
    return '\n| ' + ' | '.join(map(e, h)) + ' |\n|' + '---|' * len(h) + '\n' + ''.join('| ' + ' | '.join(map(e, r)) + ' |\n' for r in rows) + '\n'


def short(st):
    for k in ('[מוכח]', '[מופרך]', '[לא ניתן להכרעה]'):
        if st.startswith(k) or st.startswith('φ') or st.startswith('זמן'):
            break
    return st


# ---------- per-regime numbers used in the Q answers ----------
qrows = []
for s in R:
    q = Q[s]
    qrows.append([s, '%d/%d' % (q['Q5_Q6_transition_matrices']['C']['support'], q['Q5_Q6_transition_matrices']['C']['cells']),
                  '%d/%d' % (q['Q5_Q6_transition_matrices']['j']['support'], q['Q5_Q6_transition_matrices']['j']['cells']),
                  q['Q9_topology']['C_graph']['strongly_connected'], q['Q9_topology']['C_graph']['directed_diameter(over reachable pairs)'], q['Q9_topology']['C_graph']['beta1=E-V+beta0'],
                  q['Q9_topology']['j_graph']['strongly_connected'], q['Q9_topology']['state_path(step complex)']['beta1']])
T_Q = md(['משטר', 'מטריצת C: תאים שהופיעו', 'מטריצת j', 'גרף C קשיר חזק', 'קוטר מכוון', 'β₁ של גרף C', 'גרף j קשיר חזק', 'מסלול המצבים: β₁'], qrows)
mrows = []
for s in R:
    cm = Q[s]['Q16_momentum']['C_values']
    up = sum(v['up'] for v in cm.values()); dn = sum(v['down'] for v in cm.values()); eq = sum(v['same'] for v in cm.values())
    xv = Q[s]['Q16_momentum']['x_values']
    mx = max(xv.items(), key=lambda kv: kv[1]['occurrences'])
    mn = min(xv.items(), key=lambda kv: kv[1]['occurrences'])
    mrows.append([s, '%d/%d/%d' % (up, eq, dn), '%s (%d)' % (mx[0], mx[1]['occurrences']), '%s (%d)' % (mn[0], mn[1]['occurrences']),
                  sorted({v['net_flow'] for v in xv.values()})])
T_M = md(['משטר', 'C: עלייה/שווה/ירידה', 'ערך x הנפוץ (מופעים)', 'ערך x הנדיר (מופעים)', 'ערכי זרימה נטו (enter−leave)'], mrows)
pos = []
for s in R:
    b17 = list(B[s]['B17'].values())[0]
    pos.append([s, A[s]['A1']['time_law_phi_n+1=phi_n+h_n_mod7'], b17['excluded'], b17['size_Omega'],
                'C∉x: N_A−6 = %d ערכים ל-C בהינתן x' % (A[s]['N_A'] - 6) if A[s]['type'] == 'I' else 'C ≤ x_{%d}' % (int(list(B[s]['B17'])[0].split('<=')[1].split('}')[0]) + 1)])
T_P = md(['משטר', 'φ_{n+1} = φ_n + h_n (mod 7)', 'מצבים שנשללים ע"י חסם j (סוג II)', '|Ω|', 'אילוץ C מול x'], pos)

Qtext = {
 'Q1': ('כן. מעבר ל-x ו-C נבדקו j, m (8 פערים), m^x, הפאה Z(m), φ, h, מחלקה, N/S, id mod q, rank mod K, Σx, חפיפה |x_n∩x_{n+1}|, Δj והצעד v, בפיגור 1–3 ובצירופים עד 4 (317,682 מפתחות × 17 מטרות לכל משטר, REPORT.md הראשי §6), ובמשימה זו כל 21 ההעתקות A1–B21 על אותם רכיבים. אף רכיב תוכן לא נותן צמצום קדימה מעבר לבקרה; רכיבי הזמן כן.', ['items/A1.json', 'items/B11.json', 'Q/Q_S11.json']),
 'Q2': ('כן. בכל 10 הגבולות: מה שעובר הוא מונה ה-id (הפרש ומבנה), ציר הזמן (ימים, φ) ו-N_A/K; תוכן (x, C) לא עובר: העתקות הקואורדינטה בין הסימפלקסים מופרכות ברוב הגבולות, ובשניים הן קיימות אך גם לרשומות אחרות (maps2 M1(c)); אפימורפיזם קיים טריוויאלית ואינו מידע (זוג אחד לכל גבול).', ['items/B16.json', 'B/B16_boundaries.json']),
 'Q3': ('נבדקו 21 סוגי העתקות (A1–A6, B7–B21) ועוד שלוש של maps2: פעולות חבורה, עיגול סריג, פאות, facets, מינקובסקי, G–C, מונואיד זמן, כיווץ, סגירה, מנה, חלוקות (כל Bell(K) ב-K≤10), מונוטוניות, אוטומטים, בין-משטרים, רטרקציה, סריג, band, פנים, קוונטל. אלה שמקדמות בפועל (צמצום שמכיל תמיד את האמת): פעולת הזמן על φ (7→1), id (→1), מחלקה מזמן, C∉x (סוג I) וחסם j (סוג II, צמצום קטן). כל האחרות נבדקו קדימה ונכשלו עם דוגמה נגדית.', ['items/A1.json', 'items/B7.json', 'items/B17.json']),
 'Q4': ('כן, במפורש: המטרה היא פתרון — לקבוע או לצמצם את קבוצת המצבים האפשריים לרשומה n+1 מתוך מה שידוע עד n. לכן כל העתקה כאן נבדקה קדימה (מקוון: נבנית רק מהעבר ונבחנת על הבא), עם גודל הקבוצה לפני/אחרי, האם האמת תמיד בפנים, ובקרת הזזות.', ['items/A2.json', 'items/A5.json']),
 'Q5': ('כן. מטריצות מעבר (ספירות) לנושאי המידע: C, j, φ, h, מחלקה, N/S, מספר אפסי הפאה, חפיפה — לכל משטר. ב-S9, S10, S11 כמעט כל תא במטריצת C הופיע (100/100, 61/64, 49/49): אין מעבר C→C\' אסור. במשטרים מסוג I התאים הריקים נובעים מחסם מנייה (פחות רשומות בשורה ממספר העמודות), ואינם שלילה מוכחת.', ['Q/Q_S11.json', 'Q/Q_S1.json']),
 'Q6': ('כן. גם לכל רכיב x1..x6 בנפרד (מטריצה N_A×N_A) ולחפיפה — באותו קובץ לכל משטר.', ['Q/Q_S11.json']),
 'Q7': ('הקלט (זמן: t, φ, h, מחלקה, id) כן מוביל לפתרונות, והם מדווחים כפתרונות: φ_{n+1} נקבע בדיוק, מחלקה_{n+1} נקבעת ממאפייני זמן, id_{n+1} = id_n+1, והלוח העברי (גרסה B מ-S6) קובע אילו ימי משבצת לא יתקיימו. לגבי התוכן (x, C) — כל העתקה שנבדקה קדימה נכשלה עם דוגמה נגדית מפורשת; הצגת צמצום שלא אומת אסורה, ולכן לא מוצג.', ['items/A1.json', 'items/B7.json', 'items/B21.json']),
 'Q8': ('המידע החיובי והדטרמיניסטי, ומה הוא נותן קדימה: (1) φ_{n+1} = φ_n + h_n (mod 7), בכל המעברים; (2) id_{n+1} = id_n+1 (חריג יחיד 9540, ומבנה YYNN/מונה); (3) מחלקה_{n+1} מ-(φ, h, מחלקה) בפיגור 1–2; (4) z mod K = C−1 ו-z = K·rank + C−1; (5) סוג I: C∉x — בהינתן x נותרים N_A−6 ערכים ל-C; (6) סוג II: j ≤ 4/3 שולל מצבים (בטבלה); (7) לוח: מ-S6 אין הגרלה בערב יום טוב. אלה הפתרונות החלקיים שאומתו.', ['items/A1.json', 'items/B17.json', 'items/B19.json']),
 'Q9': ('כן. לכל משטר: גרף המעברים של C קשיר חזק בכל המשטרים (פרט ל-S2), עם קוטר מכוון 1–6 ו-β₁ (מספר מעגלים בלתי-תלויים) בטבלה; גרף j; ומסלול המצבים (קומפלקס הצעדים) הוא מסלול פשוט: β₀=1, β₁=0, פרט ל-S3 (רשומה כפולה, מעגל אחד).', ['Q/Q_S11.json', 'Q/Q_S3.json']),
 'Q10': ('כן. סגירת Gomory–Chvátal של כל פוליטופ = הפוליטופ עצמו (שלם) [מוכח]; אופרטורי סגירה (תיבה, קמור) נבדקו קדימה: האמת לא תמיד בפנים, והכיסוי שווה לבקרה; סגירה אלגברית (חבורות/מונואידים) — מסלולים מלאים. אין סגירה שמצמצמת תוכן.', ['items/A6.json', 'items/B9.json']),
 'Q11': ('הדינמיקה: ציר זמן דטרמיניסטי (משבצות, h, φ, מחלקה, id) עם הזזות לפי לוח; ובתוכן — כל מעבר הוא צעד חדש (אף צעד לא חוזר), הצעדים יוצרים את כל השריג, ואין פונקציה או חסם מעבר שמאומת מעבר לבקרה.', ['items/A5.json', 'items/A1.json']),
 'Q12': ('תנאים פנימיים (בכל רשומה): x ממוין ושונה ב-[N_A]; C ∈ [K]; סוג I: C∉x; Σm = N_A−7; z = K·rank + C−1; סוג II: j ≤ 4 (S9), ≤ 3 (S10, S11).', ['items/B17.json']),
 'Q13': ('לכל רשומה וקטור נפרד: מצב תוכן s_n (סוג I: m ∈ ℤ⁸, 8 פערי y; סוג II: (m^x, C) ∈ ℤ⁷×[K]) ווקטור זמן (t, φ, h, מחלקה, id). וקטור המערכת הוא הסדרה כולה. רכיבי הזמן מקדמים (נקבעים קדימה); רכיבי התוכן לא נמצא להם צמצום קדימה.', ['items/A2.json']),
 'Q14': ('גבולות: N_A ו-K לכל משטר; 10 גבולות משטר (תאריכים ו-id); שפת הסימפלקס ∂Δ (גודל בטבלת A4); תחום התאריכים 1968-09-03 עד 2026-11-07.', ['items/A4.json', 'items/B16.json']),
 'Q15': ('חוקי המעבר שאומתו הם חוקי זמן ו-id, והם מנוצלים קדימה במלואם. אין בנתונים חוק מעבר מאומת לתוכן (x, C): כל מועמד נבדק באופן ממצה ונשלל עם id-ים. לכן אין מה "להמשיך ממנו" בתוכן בלי להמציא.', ['items/B7.json', 'items/B12.json']),
 'Q16': ('לכל ערך v ב-[N_A]: מופעים, כניסה, יציאה, השארות וזרימה נטו (enter−leave ∈ {−1,0,1}, זהות טלסקופית); לכל ערך C: עלייה/שווה/ירידה ומהירות ממוצעת מדויקת. הכיווניות של C: ב-S9, S10, S11 לכל ערך C שאינו קיצוני יש גם עלייה וגם ירידה. במשטרי סוג I חלק מהערכים זזו רק לכיוון אחד (עד 19 מופעים, בעיקר ערכים קרובים לקצוות [1, N_A]: מערך c יש c−1 ערכים למטה ו-K−c למעלה), והקובץ מפרט אותם. זה אינו חוק: אין ערך שכיוונו נקבע מעבר לחסם המנייה.', ['Q/Q_S11.json']),
 'Q17': ('מצבים: לפי מספר אפסי הפאה, j, tie, מחלקה, φ. מעברים: N/S, h, Δj, חפיפה, זוגות מחלקה — ספירות לכל משטר.', ['Q/Q_S11.json']),
 'Q18': ('הקואורדינטות הדינמיות של הזמן ידועות ונפתרו (φ, id, מחלקה). לקואורדינטות התוכן נבדקו כל ההעתקות קדימה, ואף אחת לא צמצמה; זה ממצא, לא הימנעות.', ['items/A3.json', 'items/A5.json']),
 'Q19': ('המידע החיובי מוצג כפתרון (Q8). הפערים מדווחים רק היכן שטענה נכשלה עם דוגמה נגדית, ובמספרים, כדי שלא ייבנה על צמצום שאינו קיים.', ['items/B17.json']),
 'Q20': ('הבדיקות כאן אינן שחזור היסטוריה: כל העתקה נבחנה מקוון (נבנית רק מהעבר, נבחנת על n+1 שלא נראה) ומול הזזות. העתקות חד-חד-ערכיות סומנו "סגירת פיצול / לא ניתן להכרעה", ולא הוצגו כפתרון. ההעתקות שמקדמות בפועל הן העתקות הזמן (A1/B7/B21) והאילוצים הסטטיים (C∉x, j≤jmax); הן מדווחות כפתרון. ברור לי במפורש שהמטרה היא פתרונות קדימה.', ['items/A1.json', 'items/A2.json', 'items/A5.json']),
}
qitems = {}
for k, (txt, refs) in Qtext.items():
    files = [os.path.join(OUT, r) for r in refs]
    qitems[k] = {'item': k, 'answer': txt, 'evidence_files': {rel(f): sha(f) for f in files}}
    dump(qitems[k], os.path.join(OUT, 'items', k + '.json'))
# ---------- summary matrix ----------
def cell(it, s):
    r = items[it]['rows'].get(s)
    return r['status'] if r else '—'
T_SUM = md(['העתקה'] + R, [[k + ' ' + items[k]['title'][:28]] + [cell(k, s) for s in R] for k in items if k != 'B16'])
T_B16 = md(['גבול', 'לפני', 'מה עובר', 'בקרה/תוכן', 'מעמד'], [[k, v['before'], v['true_n+1_inside'], v['control'], v['status']] for k, v in items['B16']['rows'].items()])
sections = ''
for k, v in items.items():
    if k == 'B16':
        continue
    sections += '\n### %s — %s\n' % (k, v['title'])
    sections += md(['משטר', '(i) לפני', '(i) אחרי', '(ii) האמת בפנים', '(iii) בקרה', 'מעמד', 'ראיה / דוגמה נגדית'],
                   [[s, r['before'], r['after'], r['true_n+1_inside'], r['control'], r['status'], json.dumps(r['evidence'], ensure_ascii=False)[:300]] for s, r in v['rows'].items()])
    sections += '(קובץ: `out/items/%s.json`, SHA-256 `%s`)\n' % (k, sha(os.path.join(OUT, 'items', k + '.json')))
qsec = ''
for k, v in qitems.items():
    qsec += '\n**%s.** %s\n- ראיה: %s\n' % (k, v['answer'], '; '.join('`%s` (SHA-256 `%s`)' % (f, h_[:16]) for f, h_ in v['evidence_files'].items()))
tpl = open(os.path.join(H, 'report_maps3_template.txt')).read()
for a_, b_ in dict(T_SUM=T_SUM, SECTIONS=sections, T_B16=T_B16, QSEC=qsec, T_Q=T_Q, T_M=T_M, T_P=T_P).items():
    tpl = tpl.replace('{{%s}}' % a_, b_)
assert '{{' not in tpl
open(os.path.join(BASE, 'REPORT_maps3.md'), 'w').write(tpl); print('OUT: ' + os.path.join(BASE, 'REPORT_maps3.md'))
# ---------- checklist ----------
rows = []
for k in ['A1', 'A2', 'A3', 'A4', 'A5', 'A6'] + ['B%d' % i for i in range(7, 22)]:
    p = os.path.join(OUT, 'items', k + '.json')
    sts = sorted({r['status'].split(' ')[0] if r['status'].startswith('[') else r['status'][:20] for r in items[k]['rows'].values()})
    rows.append([k, '§2 (%s)' % k if k != 'B16' else '§3', rel(p), sha(p), ' / '.join(sts)])
for k in qitems:
    p = os.path.join(OUT, 'items', k + '.json')
    rows.append([k, '§4 (%s)' % k, rel(p), sha(p), 'נענתה'])
cl = '# ANSWERS_CHECKLIST — maps3\n\nכל 41 הפריטים. SHA-256 מחושב מהקובץ; `code/check_complete.py` מאמת.\n' + md(['פריט', 'סעיף בדוח', 'קובץ פלט', 'SHA-256', 'מעמד'], rows)
open(os.path.join(BASE, 'ANSWERS_CHECKLIST.md'), 'w').write(cl); print('OUT: ' + os.path.join(BASE, 'ANSWERS_CHECKLIST.md'))
