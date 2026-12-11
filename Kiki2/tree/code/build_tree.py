"""Builds Kiki2/tree/TREE.md and tree/out/tree.json: the findings tree of the machine-states question.
Every node text below was written after reading the output files in full (tree/out/content/, JOURNAL_TREE.md);
the numbers in the node texts are copied from those files. This script only attaches the evidence:
links, signature, and the status of every referenced file, resolved from git and from the two included lists."""
import json, subprocess, hashlib, csv, urllib.parse, collections, os
csv.field_size_limit(10**9)
K2 = '/home/user/Mor/Kiki2'
REP = {'Mor': '/home/user/Mor', 'Mor99': '/home/user/mor99'}
IDX = {x['sha12']: x for x in json.load(open(f'{K2}/tree/out/included_index.json'))}
def git(repo, *a): return subprocess.run(['git', '-C', REP[repo], *a], capture_output=True).stdout
SIGNED = {}
for l in open(f'{K2}/agent/out/ag_checksums.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) >= 2 and len(p[0]) == 64: SIGNED[p[0]] = p[1][:120]
LIVE = {}
for repo in REP:
    refs = [r for r in git(repo, 'for-each-ref', '--format=%(refname)', 'refs/remotes/origin').decode().split() if not r.endswith('/HEAD')]
    LIVE[repo] = refs
def live_paths(repo):
    s = set()
    for r in LIVE[repo]:
        s |= set(git(repo, '-c', 'core.quotePath=false', 'ls-tree', '-r', '--name-only', r).decode().split('\n'))
    return s
LP = {r: live_paths(r) for r in REP}
def extra(repo, path):
    """A file that is in neither included list: newest commit that has it, its link and status."""
    for c in git(repo, 'log', '--all', '--format=%H', '--', path).decode().split():
        if subprocess.run(['git', '-C', REP[repo], 'cat-file', '-e', f'{c}:{path}'], capture_output=True).returncode == 0:
            if True:
                b = git(repo, 'cat-file', 'blob', f'{c}:{path}')
                sh = hashlib.sha256(b).hexdigest()
                return {'name': os.path.basename(path), 'sha256': sh,
                        'locs': [(repo, path, f'https://github.com/beautiti/{repo}/blob/{c}/{urllib.parse.quote(path)}',
                                  'False' if path in LP[repo] else 'True', 'sha256' if sh in SIGNED else 'no')]}
    raise SystemExit(f'not found {repo}:{path}')
def ref(key):
    if isinstance(key, tuple): x = extra(*key); src = 'לא היה באף רשימה (נמצא בבניית העץ)'
    else: x = IDX[key]; src = {'AC': 'בשתי הרשימות', 'A': 'רשימת הסוכן', 'C': 'הרשימה שלי'}[x['by']]
    locs = x['locs']
    live = [l for l in locs if str(l[3]) in ('False', '0', '')]
    if any('robot/automata/' in l[1] for l in locs): st = 'נמחק עם ענף Titi; שוחזר ביט-בביט ב-Kiki2/restore/Titi_efff515'
    elif live: st = 'קיים בענף חי'
    else: st = 'נמחק מכל הענפים; נשמר בהיסטוריה / בארכיון'
    sig = sorted({l[4] for l in locs if l[4] != 'no'})
    show = (live or locs)[:2]
    links = ' · '.join(f'[{l[0]}:{l[1].split("!")[-1] if "!" in l[1] else l[1]}]({l[2]})' for l in show)
    more = f' (+{len(locs) - len(show)} מיקומים)' if len(locs) > len(show) else ''
    return f'{links}{more} — ✍️ {"/".join(sig)}' if sig else f'{links}{more} — ✍️ לא', st, src
TAG = {'P': '🟢 ממצא חיובי', 'R': '🔴 הפרכה', 'B': '🟠 חסם', 'U': '⚪ לא הוכרע', 'I': '⚫ נקטע, אין תוצאה', 'C': '🔵 בקרה', 'V': '✅ אימות', 'T': '🧰 כלי'}
REGEN = ('Kiki2/restore/k13_free_canon_REGENERATED/', 'https://github.com/beautiti/Mor/tree/Kim/Kiki2/restore/k13_free_canon_REGENERATED')
T = []  # (depth, tag, text, [refs], note)
def N(d, tag, text, refs=(), note=''): T.append((d, tag, text, list(refs), note))
# ---------------- the tree (texts from reading the outputs) ----------------
N(0, '', 'שורש: כמה מצבי מכונה (K) נדרשים כדי לייצר את רצף הרשומות?')
N(1, '', 'א. מכונת Mealy על S11: קלט לוח, פלט C_{n+1} (1,749 רשומות, 1,748 מעברים)')
N(2, '', 'א1. בלי איפוס: ריצה אחת על כל הקטע')
N(3, 'U', 'T4 המקורי (Z3, אימון על 1,400 צעדים): k = 1..12 UNSAT; ‏k = 13 "unknown" אחרי 1,218 שניות. המינימום לא נקבע', ['63cfae38052b', 'e0428d4b8ed4'])
N(3, 'C', 'בקרת T4: מכונה שתולה בת 3 מצבים נמצאת ב-k = 3 (k = 1, 2 UNSAT). אבל בבדיקה: 0 מתוך 348 פלטים נכפים, ומכונה אחת צודקת ב-167/348', ['09cb920c1f40', 'e914d3ed0f4a'])
N(3, 'R', 'T4 מחדש (CaDiCaL), v0 (22 סמלים): K = 13..17 UNSAT, גם על כל 1,748 הצעדים וגם על 1,400 (split)', ['6d6e82b8df85', '03c234eac358'])
N(3, 'R', 'T4 מחדש, v2 (23 סמלים): K = 1..16 UNSAT על 1,748 צעדים; ‏K = 1..15 UNSAT על 1,400', ['2da61bac6ba7', '694de3c5636e'])
N(3, 'R', 'K = 13 מדויק עם תעודות (t4_exact13 + run13.sh): 4 נוסחאות UNSAT (CaDiCaL), ושתיים מהן גם ב-Glucose', ['d66c250159d3', '240c0dd8eb4c', 'e279c4861f3e'])
N(4, '', 'שרשרת הראיה: נוסחה ← הוכחה ← בדיקה', [])
N(5, 'V', 'k13_v2_full_constr-on_sb-on: CNF ‏578,839 סעיפים → DRAT → RUP ‏352,131 lemmas: VERIFIED', ['ef1e03ddc078', 'a93be5973be4', 'd8015e575beb'])
N(5, 'V', 'k13_v2_split_constr-on_sb-on: ‏574,315 → DRAT → RUP ‏352,790: VERIFIED', ['3da35cc82642', '9900098312c5'])
N(5, 'V', 'k13_v0_split_constr-off_sb-on: ‏569,856 → DRAT → RUP ‏353,999: VERIFIED', ['fec88e966476', 'f21fde2eb079'])
N(5, 'V', 'k13_v0_split_constr-off_sb-off (בלי שבירת סימטריה): ‏480,670 → DRAT → RUP ‏1,339,911: VERIFIED', ['91480cacf5aa', 'ba4a5f1a45c5'])
N(3, 'R', 'CAL: v2 מורחב בפרמטר אחד של הלוח העברי (t4_cal13 + runcal.sh), K = 13: כל 7 הפרמטרים UNSAT', ['ed276e3ec039', '2f63747cb738', '41b4eccf2c90'])
N(4, 'V', '7 נוסחאות CNF ‏(597,221 עד 805,988 סעיפים) → 7 הוכחות DRAT → RUP: כל 7 VERIFIED', ['84323208eb97', 'c5f7c0d86da5', '16ac0b57eb9e', 'aa3ae5ba5228', '548c5714f79f'])
N(4, 'I', 'שני קובצי gz קטועים (metonic cnf, ‏year_kind drat): צילום באמצע כתיבה. הגרסאות המלאות נמצאות בצומת שמעל', ['fd9fb99b6ead', '518e733d1d0c'])
N(2, '', 'א2. איפוס ל-q₀ בתחילת כל בלוק (AP1: פער h ≥ 7, ‏8 בלוקים)')
N(3, 'R', 'הפרכה מבנית, בלי פותר: 4 בלוקים מתחילים באותו קלט (Sat, 3) עם פלט ראשון שונה (3, 1, 6, 6). לכן אין מכונה עם איפוס ל-q₀ בשום גודל', [('Mor99', 'angel/Tomi1/computations/c8_reset_first_steps_out.txt'), '02736ac22723', '110eea22fd50'], 'c8_reset_first_steps_out.txt לא נכלל באף אחת משתי הרשימות; נמצא בבניית העץ')
N(3, 'R', 'בכל המערכת (4,558 רשומות, 26 בלוקים): "NO machine of ANY size with this input resets at every block", בכל 6 צורות הקלט', ['db3b7f989f59', 'bc044c2ef2b0'])
N(3, 'R', 'SAT (Tomi2 t2_c1): ‏K = 13 UNSAT ב-v0 וב-v2; ‏t2_c1c: ‏K = 13 (פער h > 7) ו-K = 30 UNSAT', ['80a34565cbcd', '7a72ad64392c', 'ddc2b3e4ddd7', '90a45c184e7d'])
N(2, '', 'א3. התחלה חופשית בכל בלוק (מצב התחלה שרירותי)')
N(3, 'R', 'Tomi2 t2_c1b: ‏K = 13 UNSAT ב-v0 וב-v2, עם שבירת סימטריה ובלעדיה', ['80a34565cbcd', '601c3186c584'])
N(3, 'R', 'Tomi2 t2_c1d: ‏K = 14, 15, 16 UNSAT ב-v0 וב-v2; ‏K = 17 ב-v2: ‏UNSAT ‏(1,163 שניות)', ['f43c765eba29', '90a45c184e7d'])
N(3, 'U', 'K = 17 ב-v0: ‏TIMEOUT של 1,200 שניות, לא הוכרע', ['f43c765eba29'])
N(4, 'I', 'הרצה חוזרת בלי מגבלת זמן (t2_c1e): התחילה ב-2026-12-01 16:17:26, ונשמרה רק שורת הכותרת. אין תוצאה', [('Mor99', 'angel/Tomi2/computations/t2_c1e_out_k17_v0_notimeout.txt')], 'לא היה מועמד באף סריקה (אין בו אף מילת מפתח)')
N(3, 'R', 'robot/automata a2 (מחלקה קנונית): ‏K = 13 UNSAT ב-v0 ‏(565,228 סעיפים) וב-v2 ‏(566,541); ‏K = 14, 15 UNSAT ב-v2', ['ed00c24c3b63', '9d2153ccb033', '10630354a16a'])
N(4, 'V', 'שרשרת הראיה: CNF ← DRAT ← RUP ‏330,518 / 412,002 lemmas: VERIFIED (לפי a2_k13_proof.txt)', ['ed00c24c3b63'])
N(5, 'V', 'קובצי ה-CNF וה-DRAT המקוריים אבדו (נכתבו לתיקייה זמנית). נוצרו מחדש: אותם מספרי סעיפים, אותם מספרי lemmas, ‏VERIFIED. מסומנים REGENERATED', [], 'regen')
N(4, 'I', 'K = 16, 17 ב-v2 ו-K = 17 ב-v0: נעצרו ביד אחרי שחסם הקליקה הוכיח k ≥ 408. אין תוצאה', ['9d2153ccb033'])
N(2, '', 'א4. חסמים תחתונים בלי פותר (קליקה של צעדים שאינם יכולים לחלוק מצב)')
N(3, 'B', 'a4_clique: ‏k ≥ 411 (v0), ‏k ≥ 408 (v2 קנוני), ‏k ≥ 411 (v2 comp1). בקרה שתולה: k ≥ 3', ['d3c310c3895d', 'd4f659a019f4', '9e6520a35c24'])
N(4, 'V', 'a4_verify: קליקה בת 411, ‏84,255 זוגות, 0 נכשלו', ['7c8b4335dbfd', 'a6ea01f5c915', 'f44515010dd6'])
N(3, 'B', 'CAL: עידון בפרמטר עברי אחד: k ≥ 258, ‏211, ‏190, ‏145, ‏48, ‏45, ‏31', ['3ab44f7916c9', '434c5d76659f', 'af0094e641f3'])
N(4, 'V', 'a6_verify_cal: כל 7 הקליקות, 0 זוגות נכשלו; 7 קובצי JSON של הקליקות', ['fe8e095520e2', '98ada99200b9', '999802d64d77', '157bb942733b', 'b28ce8b7502a', '722b4e6e075e', 'cbabc36c72e8', '67b555719c6b', '05eee0c60683'])
N(4, 'R', 'מול L_max = 2,000 ביט: ה-k המותר הוא 10 עד 2, והחסם הוא 31 עד 258. לכן אין מכונה בתוך L_max באף פרמטר', ['3ab44f7916c9'])
N(3, 'B', 'a3: אורך התיאור של מכונה. מ-k = 18–19 (לפי האלפבית) המכונה ארוכה מ-L_max', ['02736ac22723', 'a3e63bdd3afb'])
N(3, 'R', 'מונים שמתאפסים בתחילת בלוק (sh-2): ‏201–377 הקשרים סותרים. אין חוק מונה', ['3ab44f7916c9', 'fe8e095520e2'])
N(2, '', 'א5. בקרות: מכונה שתולה ידועה חייבת להימצא')
N(3, 'C', 'c8_control: מכונה שתולה בת 3 מצבים: k = 2 UNSAT, ‏k = 3 SAT, בשלושת משטרי האיפוס', ['637126d26c5d', '2258b786b866', 'bf7cea42887e'])
N(3, 'C', 't2_c1c: מכונה שתולה: K = 3 SAT, ‏K = 2 UNSAT, ב-q₀ ובהתחלה חופשית, v0 ו-v2', ['7a72ad64392c'])
N(3, 'C', 'kim3: בדיקות pytest למקודד SAT (בקרה שתולה, UNSAT שנבדק פעמיים, מינימום): 36 עברו', ['f72fe7f81db3', '2564b1c2d5a1', '7f576fa9b035'])
N(1, '', 'ב. לפי קטע, S1..S11 (05_mealy: קלט לוח (day, h), כל קטע לחוד)')
N(2, 'P', 'S2: ‏k = 2 SAT. המינימום המדויק הוא 2 מצבים (2 פלטים)', ['f1f2805ebf23', '42340d51949c'])
N(2, 'R', 'S3, S4, S5, S6, S11: "no machine with k ≤ 20 states (all UNSAT)"', ['457c030ff4ee', '0cd238f80ee8', 'c4a137e04ed0', 'dd7ba4df5aaa', '44e36a2e053a'])
N(2, 'U', 'S1 (UNSAT עד k = 14), ‏S7 ו-S10 (עד 13), ‏S8 (עד 11), ‏S9 (עד 12): הריצה נקטעה. הערך המינימלי לא נקבע', ['c61a42ea9822', '0110ee889a20', '6e93d9b014be', '7baeb7f8a4d9', '86cee4a13d9e'])
N(3, 'I', '05b, ההרחבה ל-k = 21..60 ב-S7..S10: נקטעה אחרי שורת הכותרת. אין תוצאה', ['3ae0afe7f455', '377023acaa80', '1fef117e106a', '1ef464b943d9'])
N(2, 'P', '07_reset_conflict: גודל מינימלי מדויק של מכונה אוטונומית: S1 = 168, ‏S2 = 2, ‏S10 = 218', ['7607e7256a99', '4bbabd3a3854'])
N(2, 'R', '07_reset_conflict: זוגות בלוקים עם אותו קלט ופלט שונה. ב-S3..S6 ו-S11 אין איפוס לקלט לוח (S11: ‏6 זוגות)', ['7607e7256a99'])
N(2, 'B', 'mealy_test: חסמי B13 לכל קטע (תחתון/עליון): S1 38/169, ‏S3 39/520, ‏S9 10/548, ‏S11 7/1748, ועוד. רק S1 ו-S2 מדויקים', ['087646b9d9d9', 'a7f623f92007', '299a2555e440'])
N(2, 'R', 'mealy_test: עם אלפבית קטן (בלי קלט, h, ‏φ…), δ אינה פונקציה ב-S3: "REFUTED". הגדלת Q ל-(s, H_n) נותנת 520 מצבים ל-521 רשומות, כלומר שינון', ['087646b9d9d9'])
N(1, '', 'ג. המערכת כולה (4,558 רשומות, 26 בלוקים): 06_hidden_state')
N(2, 'B', 'חסם קליקה על מספר המצבים: 519 (קלט (seg, φ), פלט C), ‏760 (פלט (x, C)), ‏504 / 712 (עם h, ‏cls). חסם עליון 4,557 (מונה)', ['db3b7f989f59', 'bc044c2ef2b0'])
N(1, '', 'ד. מצבי סיכום סופיים (K = מצבים של קורא)')
N(2, 'P', 'φ_{n+1} = φ_n + h_n (mod 7) מתקיים ב-4,547/4,547: מונה בן 7 מצבים. חלון כל החוקים ≤ 2, ולכן מספיק מספר סופי של מצבי סיכום (|Ω_S11|·7 = 113,479,786)', ['372e9afa0819', '65c7841e10c3'])
N(2, 'P', 'הקורא ביקר ב-4,556 מצבי סיכום ב-4,557 מעברים, 0 שגיאות; אין צורך במונה של מספר הרשומות', ['9752f8b549b7', '61f86365b1b7'])
N(1, '', 'ה. משמעות אחרת של K: אוטומט בבסיס k שקורא את t (מסומן כ"מעורב")')
N(2, 'R', 'כלל האיפוס A1a אינו ניתן לחישוב על ידי אוטומט שקורא את t, בשום בסיס: מודולו 2..1200 אותה שארית נותנת גם איפוס וגם לא איפוס; ראשוניות לא מכריעה (0 מתוך 15)', ['372e9afa0819', '9752f8b549b7'])
N(2, 'P', 'A1b (מעבר שבוע עברי) הוא מחזורי ב-7, ולכן k-אוטומטי לכל k ≥ 2', ['372e9afa0819'])
N(2, 'R', 'DFA בבסיס 2 שמקבל בדיוק את 15 זמני האיפוס: 173 מצבים ל-15 מספרים. הוא משנן, לא מחשב', ['9752f8b549b7'])
N(1, '', 'ו. מודלים מתחרים לאותו מעבר (עקיף: לא מודדים K)')
N(2, 'R', 'T1b שלב A (העדפה נגלית): בכל 5 מחלקות המעבר (51, 102, 173, 404, 501 צעדים) יש מעגל העדפות. לכן אף פונקציית תועלת, מכל צורה, לא מסבירה אותן', [('Mor', 'archive/mor/Kim2/branch_docs/Mor/serene-meitner-ufbwlj/unified_units/T4_rerun/log_t1b_B.txt'), 'a7a70935af1b'])
N(2, 'U', 'T1b, תועלת לינארית (LP): בחלוקות (φ, Δ) ו-(φ, Δ, חודש עברי) נמצאה מחלקה אחת "feasible", אבל היא חזתה 0 מתוך 1. הבקרה השתולה נעצרה ב-timeout ‏(exit=124), כך שהשיטה לא אומתה', [('Mor', 'archive/mor/Kim2/branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_rebuild/out_T1b_lp.txt'), 'f30f619539fc', 'bba2de617c91'])
N(2, 'R', 'deg23: אין חוק מעבר פולינומי מדויק ממעלה ≤ 3 מעל ℚ, ב-9 קואורדינטות × 7 הזזות; ‏126 תעודות Bareiss', ['03a3febc2a2c', ('Mor', 'archive/mor/Kim2/corpus/recovered/Mor/origin__claude__dazzling-edison-5c0ijv/simplx/deg23/deg23_Q.py')])
N(2, 'P', 'deg23: הפונקציה הטובה ביותר יום → יום משחזרת 1,503/1,748 (מכונה בת מצב אחד לרכיב יום השבוע); פולינום ממעלה 2: ‏1,472/1,748', ['03a3febc2a2c'])
N(1, '', 'ז. כלים (עקיף: המכשיר שמאמת את ההוכחות)')
N(2, 'T', 'בודקי RUP: ‏rupcheck.c ‏(T4), ‏c8_rupcheck.c v1 ו-v2 ‏(Tomi1). קובצי בדיקה t1/t2 (cnf, drat)', ['3e23658c4cdc', '998a55c60a88', '40b10213b999', 'd9231948f391', '4ebde5db3a19', 'efeda76d1642', 'b7d379cb3d9c'])
N(2, 'T', 'reproduce_fast.sh (step1749_rebuild), חתום ב-MANIFEST.sha256', ['6b750eca7010'])
# ---------------- render ----------------
L = ['# עץ הממצאים: מצבי מכונה', '',
     '**הקריאה:** כל צומת הוא ממצא שנקרא בקובץ הפלט עצמו. ההפרכות, החסמים, הריצות שלא הוכרעו והריצות שנקטעו הם ממצאים, ולכן גם הם בעץ.', '',
     '**סוגי הצמתים:**', '', ' · '.join(f'{v}' for v in TAG.values()), '',
     '**ליד כל ראיה:** לינק לחיץ, חתימה ✍️, מצב הקובץ (קיים בענף חי / נמחק ונשמר בהיסטוריה / שוחזר / נוצר מחדש), ומאיזו רשימה הוא הגיע.', '']
J = []; cnt = collections.Counter(); missing_lists = []
for d, tag, text, refs, note in T:
    ind = '  ' * d
    head = f'{TAG[tag]}: ' if tag else ''
    L.append(f'{ind}- {"**" if not tag else ""}{head}{text}{"**" if not tag else ""}')
    if tag: cnt[tag] += 1
    node = {'depth': d, 'tag': tag, 'text': text, 'evidence': []}
    for r in refs:
        links, st, src = ref(r)
        L.append(f'{ind}  - {links} · {st} · {src}')
        node['evidence'].append({'ref': r if isinstance(r, str) else list(r), 'links': links, 'status': st, 'source': src})
        if isinstance(r, tuple): missing_lists.append(r)
    if note == 'regen':
        L.append(f'{ind}  - [{REGEN[0]}]({REGEN[1]}) · נוצר מחדש (REGENERATED), לא המקור · `round2/RESTORE.md`')
    elif note:
        L.append(f'{ind}  - *הערה:* {note}')
    J.append(node)
L += ['', '## סיכום', '', '| סוג | צמתים |', '|---|---|'] + [f'| {TAG[k]} | {v} |' for k, v in sorted(cnt.items())]
L += ['', f'**קבצים שלא היו באף אחת משתי הרשימות ונמצאו בבניית העץ:** {len(set(missing_lists))}']
L += [f'- `{r[0]}:{r[1]}`' for r in sorted(set(missing_lists))]
open(f'{K2}/tree/TREE.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
json.dump(J, open(f'{K2}/tree/out/tree.json', 'w'), ensure_ascii=False, indent=1)
print(len(T), 'nodes', dict(cnt), 'extras', len(set(missing_lists)))
