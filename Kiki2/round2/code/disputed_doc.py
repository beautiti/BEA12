"""Builds round2/DISPUTED_36.md: the 36 contents the agent says Claude included wrongly, each with all its links,
what it is (structure, headers and samples read by hand; every run line in them extracted and checked by code, J-R2-05), whether it holds a measurement of machine states, and whether that measurement
survives in an original output (orphan.py / out/orphan_table.tsv)."""
import csv, collections
csv.field_size_limit(10**9)
K2 = '/home/user/Mor/Kiki2'
D = [r for r in csv.DictReader(open(f'{K2}/agent/out/ag_delta.tsv'), delimiter='\t') if r['kind'] == 'AGENT_REJECTS_CLAUDE']
locs = collections.defaultdict(list)
for r in csv.DictReader(open(f'{K2}/out/ms_classified.tsv'), delimiter='\t'):
    if r['decision'] == 'INCLUDE': locs[r['sha256'][:12]].append(r)
orph = collections.defaultdict(collections.Counter)
for l in open(f'{K2}/round2/out/orphan_table.tsv', encoding='utf-8'):
    k, core, holders, ex = (l.rstrip('\n').split('\t') + ['', '', ''])[:4]
    for h in holders.split(','):
        if h: orph[h][k] += 1
# groups: written by hand after reading each file (structure, headers, samples; scripts in full)
G = {
 'A': ('קובצי אינדקס ומלאי של המאגר', 'שורה לכל קטע טקסט, הגדרה, אסימון או ציטוט מכל המאגר: עמודות כמו blob, line, text, quote, location. הם לא מריצים שום חישוב. הם מעתיקים משפטים מקבצים אחרים, וחלק מהמשפטים האלה הם שורות ריצה ("K=13 … UNSAT").',
       'לא מודדים. לכל שורת ריצה גולמית שמצוטטת בהם נמצא קובץ פלט מקורי שכבר ברשימה. שאר הציטוטים הם משפטי סיכום (למשל "k ≤ 12 הוכחו UNSAT").', 'עקיפה בלבד: אינדקס שמצביע על המדידות'),
 'B': ('רשימות קומיטים', 'רשימת קומיטים של ענף serene-meitner: hash, תאריך והודעת קומיט. שורת "הריצה" היא הודעת קומיט שמתארת ריצה.',
       'לא מודדות. הודעת הקומיט מתארת ריצה שהפלט שלה נמצא בענף.', 'עקיפה בלבד: מתעדות מתי נוצרה מדידה'),
 'C': ('קטלוגים של קובצי מצבי מכונה (audit77)', 'טבלת סיווג שנכתבה ביד בתוך copies63.py ו-titi14.py. יש בה שורה לכל קובץ מצבי מכונה: קוד K, קטגוריה (למשל "מכונת Mealy מינימלית, T4 המקורי"), משטר האיפוס, מה הקובץ עושה, האם יש לו פלט, גודל, וקישור.',
       'לא מודדים, אבל יחד עם הגרסאות שלהם ב-.md (שאינן ברשימה) הם המקור שמתאר, לכל קובץ מצבי מכונה, מה הוא עושה ואם הורץ. שורות התוצאה שבהם ("k = 13 … UNSAT") מצוטטות מפלטים שקיימים ברשימה.', 'עקיפה וחזקה: מפת הקבצים של מצבי המכונה'),
 'D': ('titi14.py', 'הסקריפט שמפיק את titi14_categories.tsv ואת TITI14_CATEGORIES.md. כל התוכן הוא מילון שנכתב ביד (CAT, F), ואין בו קלט נתונים, פותר או חישוב.',
       'לא מודד. הוא כותב קטלוג (קבוצה C).', 'עקיפה: מפיק את הקטלוג'),
 'E': ('T1b_lp.py ו-t1b_B.py (מודל תועלת לינארית, z3)', 'מבחן אחר על אותו מעבר X_t → X_{t+1}: האם קיים וקטור משקלים w(c) לכל מחלקת לוח, כך שהמצב הבא תמיד ממקסם w·φ(y) על השכנים. z3 פותר אי-שוויונות לינאריים, ולא נוסחת SAT של מכונה. "planted" כאן הוא פונקציית מטרה לינארית שתולה, לא מכונה שתולה. "states" הם רשומות המערכת (X_t), לא מצבי מכונה.',
       'לא מודדים מספר מצבי מכונה K. הם בודקים מודל מתחרה (בחירה רציונלית) לאותו מעבר.', 'אין מדידה של K. קשורים רק דרך אותו מעבר'),
 'F': ('deg23_Q.txt (מבחן פולינום)', 'פלט של deg23_Q.py: האם X_{t+1} הוא פולינום מדרגה 2 או 3 של המצב, תחת הזזה k = 0..6. "k" כאן הוא הזזה של יום בשבוע, ו-"Sat" הוא שבת, בשורה "states per weekday label k=0 (1=Sun..7=Sat)".',
       'לא מודד מצבי מכונה. הוא בודק מודל מתחרה (מפה פולינומית) לאותו מעבר, והתוצאה היא שאין פולינום כזה (rank מלא).', 'אין מדידה של K. קשור רק דרך אותו מעבר'),
}
def grp(path):
    if 'COMMITS' in path: return 'B'
    if 'audit77/code/titi14.py' in path: return 'D'
    if 'audit77/' in path: return 'C'
    if 'T1b_lp.py' in path or 't1b_B.py' in path: return 'E'
    if 'deg23_Q' in path: return 'F'
    return 'A'
by = collections.defaultdict(list)
for r in D:
    L = locs[r['sha12']]
    by[grp(L[0]['path'] + L[0]['member'])].append((r, L))
O = ['# 36 התכנים השנויים במחלוקת: האם הם מודדים מצבי מכונה?', '',
     'הסוכן טען ש-36 תכנים שנכללו ברשימה שלי (`MACHINE_STATES_LIST.md`) לא שייכים לה. כאן קראתי את המבנה, את הכותרות ודגימות מכל אחד מהם. את הסקריפטים קראתי במלואם. כל שורת ריצה שמצוטטת בו נבדקה מול כל ה-blobs וכל קובצי הארכיון בשני המאגרים (`code/orphan.py`).', '',
     '**הכלל שלך:** מה שיש בו מדידה ישירה או עקיפה של מצבי מכונה, שייך.', '',
     '**התשובה בקצרה:**',
     '- **אין מדידה שאבדה:** אף אחד מ-36 התכנים לא מכיל מדידה של מצבי מכונה שאין לה קובץ פלט מקורי במאגר.',
     '- **181 שורות ריצה שונות מצוטטות בהם:**',
     '  - ל-105 מהן נמצא קובץ מקורי שכבר ברשימה.',
     '  - 76 השורות האחרות הן משפטי סיכום ("k ≤ 12 הוכחו UNSAT") או שורות קטלוג שמתארות קובץ, ולא שורות פלט.',
     '  - 4 מהן מקוצרות משורות פלט שקיימות ברשימה, למשל `K=14 free gaps(h>=7) sb=on -> UNSAT` מתוך `t2_c1d_out_k14_17.txt`.',
     '  - הפירוט המלא נמצא ב-`out/orphan_table.tsv`.',
     '- **הקשר העקיף:**',
     '  - **קבוצה C (שני קטלוגי audit77) וקבוצה D (titi14.py):** קשר עקיף חזק. הם מפת הקבצים של מצבי המכונה: מה כל קובץ עושה, באיזה משטר איפוס, והאם הורץ.',
     '  - **קבוצות A ו-B:** קשר עקיף חלש. הן אינדקס של כל המאגר.',
     '- **קבוצות E ו-F:** בודקות מודלים מתחרים לאותו מעבר (תועלת לינארית, פולינום) ולא את מספר המצבים K.', '',
     '| קבוצה | מה זה | מודד מצבי מכונה? | סוג הקשר | תכנים | מיקומים |', '|---|---|---|---|---|---|']
for g in 'ABCDEF':
    if g in by:
        t = G[g]; O.append(f'| {g} | {t[0]} | {t[2]} | {t[3]} | {len(by[g])} | {sum(len(L) for _, L in by[g])} |')
for g in 'ABCDEF':
    if g not in by: continue
    t = G[g]; O += ['', f'## קבוצה {g}: {t[0]}', '', f'**מה יש בתוכן:** {t[1]}', '', f'**מדידה:** {t[2]}', '',
                    '| # | קישור | ✍️ | נמחק | שורות ריצה מצוטטות: מקור ברשימה / משפט או קטלוג בלבד | נימוק הסוכן |', '|---|---|---|---|---|---|']
    for i, (r, L) in enumerate(sorted(by[g], key=lambda x: x[1][0]['path']), 1):
        c = orph[r['sha12']]
        links = '<br>'.join(f"[{x['repo']}:{x['path']}{('!' + x['member']) if x['member'] else ''}]({x['link']})" for x in L)
        sig = '✍️ ' + L[0]['signed'] if L[0]['signed'] != 'no' else 'לא'
        dele = 'כן' if L[0]['deleted_everywhere'] == '1' else 'לא'
        O.append(f"| {i} | {links} | {sig} | {dele} | {c['ORIGINAL_INCLUDED']} / {c['ONLY_IN_NONINCLUDED_FILES'] + c['ONLY_IN_DISPUTED']} | {r['agent_reason']} |")
open(f'{K2}/round2/DISPUTED_36.md', 'w', encoding='utf-8').write('\n'.join(O) + '\n')
print({g: len(v) for g, v in by.items()})
