"""Round 2: build COMPLEMENT_55_DETAILED.md from out/adds_facts.txt (per-content locations, introducing
commit, branch tips, removal commit) plus hand-written annotations (A).
Annotations were written after reading each file and its producer in git (see ROUND2_JOURNAL.md).
usage: python3 -I detailed_doc.py <Mor repo> <Mor99 repo> <adds_facts.txt> <out.md>"""
import sys, re, subprocess, urllib.parse

MOR, MOR99, FACTS, OUT = sys.argv[1:5]
REPO = {'Mor': MOR, 'Mor99': MOR99}

def full(repo, short):
    return subprocess.run(['git', '-C', REPO[repo], 'rev-parse', short], capture_output=True, text=True).stdout.strip()

def link(repo, commit, path):
    arc, _, member = path.partition('!/')
    url = f'https://github.com/beautiti/{repo}/blob/{full(repo, commit)}/' + urllib.parse.quote(arc, safe='/')
    txt = f'[{repo}:{arc}]({url})'
    return txt + (f' → `{member}`' if member else '')

# removal commits -> the branch they sit on (checked with git branch -a --contains)
RM_BRANCH = {'bf868e2': 'Mor:claude/serene-meitner-ufbwlj', '4470898': 'Mor99:titi2',
             '3da600b': 'Mor99:claude/three-agents-system-analysis-23x08h',
             'f60ba15': 'Mor: ענף ה-PR (refs/pull) שהקומיט שלו הובא לפי SHA; אינו בקצה של ענף שמור'}

# ---------------- parse facts ----------------
contents = []
for line in open(FACTS, encoding='utf-8'):
    m = re.match(r'##### (\w{12}) (\S+) (.*?) \| claude: (.*)$', line.rstrip('\n'))
    if m:
        contents.append(dict(sha=m[1], cat=m[2], catname=m[3], claude=m[4].strip(), locs=[])); continue
    m = re.match(r'  LOC (\w+):(.*?) \| intro (\w+) (\S+) (.*?) \| tips (.*?) \| deleted=(\w+) \| rm: ?(.*)$', line.rstrip('\n'))
    if m:
        contents[-1]['locs'].append(dict(repo=m[1], path=m[2], commit=m[3], date=m[4], msg=m[5], tips=m[6], deleted=m[7] == 'True', rm=m[8].strip()))

# ---------------- annotations (A) ----------------
TITI = 'כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha).'
MISS_TITI = 'לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק.'
MISS_RUN = ('הוחרג בכלל "regex hit only, no run line". `RX_RUN` של Claude דורש `k=13` בשורה (`(?<![A-Za-z_])k\\s*=\\s*\\d+`), '
            'אבל שורות הריצה כאן כותבות את K בתוך שם התג (`k13_..._cadical153: ... -> UNSAT`), ולכן אף שורה לא זוהתה כשורת ריצה.')
MISS_CHECK = ('הוחרג בכלל "regex hit only, no run line". בפלט בדיקה אין שורת `K=n ... UNSAT`, '
              'רק `VERIFIED: ... UNSATISFIABLE`, ול-Claude אין כלל לפלט אימות של תעודה.')
MISS_C = 'הוחרג בכלל "file type .c not a script or computation output": `ms_classify.py` מכיר רק `.py/.sh/.ipynb` כסקריפטים.'
A = {
 # ---- AO1
 '9d2153ccb033': dict(
   what='ריצות SAT של מכונת Mealy עם התחלה חופשית בכל בלוק AP1 (h>=7), קלט v2 עם cls קנוני, ב-K=14 וב-K=15. המשך ישיר של ה-K=13 שב-a2_k13_proof.txt.',
   key='v2 cls=canon K=15 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=17 clauses=739051 -> UNSAT (131s)',
   key2='K=16,17: stopped by hand after a4_clique proved k >= 408 (canonical v2); no result',
   prod='`robot/automata/code/a2_mealy.py` (030e52a), קלטים: `records.csv` של titi2 (cls קנוני) ו-`unified_units/06_records_full.csv`. הפקודה לפי README: `python3 code/a2_mealy.py v2 <K> free canon 06_records_full.csv records.csv`.',
   meas='ישירה: SAT/UNSAT על השאלה "האם יש מכונה עם K מצבים". לא נכתבו DRAT ל-K=14/15, ולכן התוצאה לא מאומתת בתעודה.',
   miss=MISS_TITI),
 'ed276e3ec039': dict(
   what='הגרסה הסופית (7 שורות UNSAT ו-ALLDONE) של ריצות K=13 על קלט v2 שעודן בפרמטר אחד של הלוח העברי של תאריך n+1, לכל אחד מ-7 הפרמטרים. מודל: T4 בלי איפוס (constr-on, sb-on).',
   key='k13_B_heb_day_v2_full_constr-on_sb-on_cadical153: symbols=196 constrained_steps=1748 excluded(step,value)=10 freeze_steps=232 vars=96434 clauses=805988 -> UNSAT in 108s',
   prod='`unified_units/CAL_params/runcal.sh`, שמריץ `t4_cal13.py v2 full on on cadical153 "$p" proof` לכל פרמטר. הקלטים: `06_records_full.csv`, `06_transitions_full.csv` ו-`hebrew_timeline_S11.csv` (נתיב scratchpad של סשן 47368e64).',
   meas='ישירה: UNSAT ב-K=13 לכל פרמטר. כל שורה מאומתת ב-out_check.txt. הסתייגות TA9: זו נוסחת T4 בלי איפוס ב-AP1, ולא שאלת ה-AP1.',
   miss=MISS_RUN),
 'd66c250159d3': dict(
   what='ריצות K=13 של T4 בשבעה מפרטים (v0/v2, full/split, constr on/off, sb on/off, cadical153/glucose4). אחרי ALLDONE נוספה ריצה חוזרת של sb-off עם proof.',
   key='k13_v2_full_constr-on_sb-on_cadical153: symbols=23 constrained_steps=1748 excluded(step,value)=10 freeze_steps=232 vars=51454 clauses=578839 -> UNSAT in 17s',
   key2='k13_v0_split_constr-off_sb-off_cadical153: symbols=22 constrained_steps=1400 excluded(step,value)=0 freeze_steps=0 vars=28457 clauses=480670 -> UNSAT in 86s',
   prod='`unified_units/T4_rerun/run13.sh`, שמריץ `t4_exact13.py <var> <mode> <constr> <sb> <solver> [proof]`. הקלטים: `unified_units/06_records_full.csv` ו-`06_transitions_full.csv`.',
   meas='ישירה: UNSAT ב-K=13 בכל שבעת המפרטים. 4 מהם מאומתים ב-out_check_k13.txt. הסתייגות TA9: בלי איפוס.',
   miss=MISS_RUN),
 '9fcfd3c513d0': dict(what='גרסת ביניים של log_cal13.txt (שורה אחת, B_leap). נוצרה בזמן שהריצה עוד רצה.',
   key='k13_B_leap_v2_full_constr-on_sb-on_cadical153: symbols=37 constrained_steps=1748 excluded(step,value)=10 freeze_steps=232 vars=55094 clauses=597221 -> UNSAT in 11s',
   prod='כמו בגרסה הסופית (runcal.sh → t4_cal13.py).', meas='ישירה (חלקית: פרמטר אחד).', miss=MISS_RUN),
 '2d39e9e95b2b': dict(what='גרסת ביניים של log_cal13.txt (5989940): חלק מ-7 השורות, בלי ALLDONE.', key='(שורת B_leap זהה לגרסה הסופית; נוספו שורות לפרמטרים הבאים)',
   prod='runcal.sh → t4_cal13.py', meas='ישירה (חלקית).', miss=MISS_RUN),
 '75b4d062da91': dict(what='גרסת ביניים של log_cal13.txt (1a3a033, "B_year_kind result"): B_leap ו-B_year_kind.',
   key='k13_B_year_kind_v2_full_constr-on_sb-on_cadical153: symbols=47 constrained_steps=1748 excluded(step,value)=10 freeze_steps=232 vars=57694 clauses=610351 -> UNSAT in 25s',
   prod='runcal.sh → t4_cal13.py', meas='ישירה (חלקית).', miss=MISS_RUN),
 '9cf718e98ebd': dict(what='גרסת ביניים של log_cal13.txt (b402a7a).', key='(שורות זהות לתחילת הגרסה הסופית)', prod='runcal.sh → t4_cal13.py', meas='ישירה (חלקית).', miss=MISS_RUN),
 '43aa13ee2222': dict(what='גרסת ביניים של log_cal13.txt (547b082).', key='(שורות זהות לתחילת הגרסה הסופית)', prod='runcal.sh → t4_cal13.py', meas='ישירה (חלקית).', miss=MISS_RUN),
 # ---- AO2
 'ed00c24c3b63': dict(
   what='הפלט של ריצות K=13 עם התחלה חופשית ב-AP1 (v0 ו-v2 קנוני), כולל הנתיבים שאליהם נכתבו `k13_v0_free_canon.cnf/.drat` ו-`k13_v2_free_canon.cnf/.drat`, ובדיקת RUP של שתי התעודות. אלה התעודות הראשונות שעונות על שאלת ה-AP1 (TA9).',
   key='v0 cls=canon K=13 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=16 clauses=565228 -> UNSAT (12s)',
   key2='lemmas checked (RUP): 412002 / VERIFIED: top-level conflict -> UNSATISFIABLE',
   prod='`a2_mealy.py` (030e52a) עם `PROOF=<prefix>`. הקלטים: `records.csv` של titi2 ו-`06_records_full.csv`. הבודק: `c8_rupcheck.c` v2 של Tomi1. קובצי ה-CNF/DRAT נכתבו ל-scratchpad של סשן e40220be, שנמחק, ולא נכנסו ל-git. ראו (E).',
   meas='ישירה: הוכחה מאומתת שאין מכונה עם 13 מצבים בשני הקלטים.',
   miss=MISS_TITI),
 '84323208eb97': dict(what='הגרסה הסופית של out_check.txt: בדיקת RUP של 7 תעודות ה-DRAT של CAL ב-K=13.',
   key='lemmas checked (RUP): 3260885, deletions skipped: 3437714 / VERIFIED: the empty clause is derived -> the formula is UNSATISFIABLE',
   prod='`runcal.sh` (אחרי כל פרמטר: zcat של cnf/drat, ואז `../T4_rerun/checker/rupcheck`). הקלטים: `k13_B_*_v2_full_constr-on_sb-on_cadical153.cnf.gz/.drat.gz`.',
   meas='ישירה (אימות): 7 פעמים VERIFIED, כך ש-UNSAT ב-K=13 מוכח לכל פרמטר. הסתייגות TA9.', miss=MISS_CHECK),
 'd8015e575beb': dict(what='out_check_k13.txt המלא (ba594f4): 4 תעודות T4 מאומתות, כולל sb-off.',
   key='lemmas checked (RUP): 1339911, deletions skipped: 1416211 / VERIFIED: the empty clause is derived -> the formula is UNSATISFIABLE',
   prod='`T4_rerun/checker/rupcheck` (rupcheck.c) על `k13_*.cnf.gz/.drat.gz` של run13.sh.',
   meas='ישירה (אימות). התעודה בלי שבירת סימטריה (sb-off) מראה שה-UNSAT לא נובע מאילוצי הסימטריה.', miss=MISS_CHECK),
 '9259f3eb9e75': dict(what='גרסת ביניים של out_check.txt (5989940), 5 בדיקות.', key='(בלוקים זהים לתחילת הגרסה הסופית)', prod='runcal.sh → rupcheck', meas='ישירה (אימות, חלקי).', miss=MISS_CHECK),
 '40b3a50e5f42': dict(what='גרסת ביניים של out_check.txt (547b082), 5 בדיקות.', key='(בלוקים זהים לתחילת הגרסה הסופית)', prod='runcal.sh → rupcheck', meas='ישירה (אימות, חלקי).', miss=MISS_CHECK),
 'c7360a627d96': dict(what='גרסת ביניים של out_check.txt (2c74512), 6 בדיקות.', key='(בלוקים זהים לתחילת הגרסה הסופית)', prod='runcal.sh → rupcheck', meas='ישירה (אימות, חלקי).', miss=MISS_CHECK),
 '82e83fa402b3': dict(what='גרסת ביניים של out_check.txt (b402a7a), 6 בדיקות.', key='(בלוקים זהים לתחילת הגרסה הסופית)', prod='runcal.sh → rupcheck', meas='ישירה (אימות, חלקי).', miss=MISS_CHECK),
 '9c416495c38b': dict(what='הגרסה הראשונה של out_check.txt (b75f595, "B_leap proof verified"): בדיקה אחת.',
   key='lemmas checked (RUP): 339122, deletions skipped: 500120', prod='runcal.sh → rupcheck', meas='ישירה (אימות, B_leap).', miss=MISS_CHECK),
 'db781f556d07': dict(what='גרסת ביניים של out_check_k13.txt (6ff98ac): 3 VERIFIED. הבלוק של sb-off נקטע (הכותרת קיימת, בלי תוצאה), כמו שכתוב בהודעת הקומיט: "no-SB check pending".',
   key='lemmas checked (RUP): 352131, deletions skipped: 520945', prod='rupcheck.c על תעודות run13.sh', meas='ישירה (אימות, חלקי).', miss=MISS_CHECK),
 # ---- AO3
 'db3b7f989f59': dict(
   what='חסמים על מספר המצבים הנסתרים בכל 4,558 הרשומות (26 בלוקים): גודל קליקה של זוגות לא-תואמים (חסם תחתון) מול מונה (חסם עליון), לשישה זוגות של קלט ופלט. בנוסף: איפוס בכל בלוק בלתי אפשרי בכל גודל.',
   key='input (seg,φ_{n+1}) | output C_{n+1}: distinct inputs=45 distinct outputs=49 | incompatible pairs=925735 | clique lower bound on #states = 519 (verified=True) | upper bound = 4557 (counter)',
   key2='reset-at-each-block variant: incompatible pairs among the 25 block starts = 21 -> NO machine of ANY size with this input resets at every block',
   prod='`angel33/limit/run2/computations/06_hidden_state.py` (Mor99, titi2, 65761ee), על טבלת הרשומות המאוחדת של angel33. הסקריפט נמצא ברשימה של Claude. הפלט לא נמצא שם.',
   meas='ישירה: חסם תחתון מאומת על מספר המצבים (519 עד 760, לפי הקלט והפלט), ושלילת איפוס בכל גודל.',
   miss='הוחרג בכלל "regex hit only, no run line, no automaton output". אין שורת `k=n ... SAT`. `CONSTRUCT_OUT` מחפש "no machine with" ו-"states = N" רק ב-ext_terms, והטקסט הוא "NO machine of ANY size" ו-"#states = 519".'),
 '372e9afa0819': dict(
   what='שתי שאלות כן/לא. Q1: האם קורא משמאל לימין עם מספר סופי של מצבי סיכום מכריע חוקיות של בלוק. Q2: האם אוטומט שקורא את t בבסיס k מחשב את זמני האיפוס.',
   key='R122 | REPORT | bound on the number of summary states for S11 | |Omega_S11| * 7 = 113,479,786 - large, and finite',
   key2='R250 | REPORT | ANSWER Q2 | NO for A1a: not computable by any automaton reading t in any base, because the rule is not a function of t. And not primality either. YES for A1b: period 7, hence k-automatic for every k.',
   prod='`kim2_code/regularity_test.py` (e30db8e), על קובץ הרשומות הגולמי, שה-sha256 שלו נעוץ בקוד (R000 `fd6e00da…`).',
   meas='מעורבת. Q1 ישירה, על אוטומט אחר: חסם על מספר המצבים של קורא החוקיות, וגם "a 7-state counter" (R120). Q2 היא K במובן בסיס האוטומט, לא מספר מצבים. ראו (C).',
   miss='הוחרג בכלל "regex hit only ... automaton". `KIND` נדלק על "automaton", אבל אין ביטוי של `CONSTRUCT_OUT`.'),
 '9752f8b549b7': dict(
   what='אימות ביט-אחר-ביט של שתי שאלות הכן/לא. Q1.40 סופר את מצבי הסיכום שהקורא ביקר בהם. Q2.20–21 בונה DFA בבסיס 2 שמקבל בדיוק את 15 זמני האיפוס, וסופר את מצביו.',
   key='PASS Q1.40 reader-states-used : 4556 | הקורא ביקר 4,556 מצבי סיכום ל-4,557 מעברים; כולם מתוך Omega x 7 סופי',
   key2='PASS Q2.21 dfa-states : 173 | אך הוא בן 173 מצבים ל-15 מספרים: הוא משנן, לא מחשב',
   prod='`kim2_code/yes_no_verify.py` (4f713ae), על אותו קובץ גולמי.',
   meas='מעורבת. Q1.40 היא ספירה ישירה של מצבים (קורא החוקיות). Q2.21 היא ספירת מצבים של DFA לבסיס 2, כלומר K של בסיס האוטומט, שמשמש להראות שאין חישוב. ראו (C).',
   miss='הוחרג בכלל "regex hit only ... dfa, אוטומט". אין ביטוי של `CONSTRUCT_OUT`.'),
 '02736ac22723': dict(
   what='(1) איפוס ל-q0 בתחילת בלוק: זוג תחילות בלוק עם אותו (weekday_beg, C_beg, first input) ופלט שונה. לכן אין מכונה עם איפוס, בשום גודל. (2) אורך תיאור של מכונת Mealy לכל k=13..19 מול L_max=2000 ביט.',
   key="conflicting pairs with identical (weekday_beg, C_beg, first input): [('2011-03-05', '2025-06-28')] -> NO reset machine of any size",
   key2='|Sigma|=16 (Tomi2 v0 AP1): k=13: 1354 / free 1380 | ... | k=18: 2009* / free 2039*',
   prod='`a3_checks.py` (030e52a). הקלטים: `records.csv` של titi2 ו-`06_records_full.csv`.',
   meas='(1) ישירה: שלילה בכל גודל. (2) עקיפה: אורך התיאור כפונקציה של k קובע את ה-k המקסימלי שמותר תחת L_max, ולא מודד את המכונה עצמה.',
   miss=MISS_TITI),
 'd3c310c3895d': dict(
   what='חסם תחתון על k במודל התחלה חופשית (Def 9.1): קליקה של צעדים שלא תואמים זה לזה בזוגות, לשלושה קלטים, ועוד ביקורת של מכונה שתולה עם 3 מצבים. כולל בדיקה עצמאית של a4_verify ואת עלות התיאור של מכונה עם k=411.',
   key='v0 (phi_n,h_{n+1}): positions 1741, incompatible pairs 421488, clique lower bound on k = 411 (verified=True)',
   key2='CONTROL planted 3-state, start=free: positions 1741, incompatible pairs 280288, clique lower bound on k = 3 (verified=True)',
   prod='`a4_clique.py` (030e52a) על `06_records_full.csv` ו-`records.csv`. השורה "clique size 411 pairs 84255 failed 0" באה מ-`a4_verify.py 06_records_full.csv out/clique_v0_411.json`.',
   meas='ישירה: k >= 411 (v0), 408 (v2 קנוני), 411 (v2 comp1). זה מסביר למה K=13..15 יוצא UNSAT.', miss=MISS_TITI),
 '3ab44f7916c9': dict(
   what='sh-2: האם המונים added/replaced (שמתאפסים בכל בלוק AP1) קובעים את הצעד הבא. sh-3: קליקות AP1 עם קלט v2 שעודן בכל אחד מ-7 פרמטרי הלוח העברי, וה-k המקסימלי שמותר תחת L_max.',
   key='v2+B_leap: positions 1741, incompatible pairs 221079, clique lower bound on k = 258 (verified=True)',
   key2='B_leap                     |Sigma|=  31  admissible k <= 10',
   prod='`a5_open.py` (030e52a, מתוקן ב-efff515). הקלטים: `06_records_full.csv`, `06_transitions_full.csv`, `records.csv` ו-`hebrew_timeline_S11.csv`. הוא טוען את `a4_clique.py` ומריץ את `run()` שלו.',
   meas='sh-3 ישירה: חסם תחתון על k לכל פרמטר, בסתירה ל-k המותר (258 מול 10 ומטה). sh-2 עקיפה: הקשרים סותרים מראים שהמונים אינם מצב מספיק.', miss=MISS_TITI),
 'fe8e095520e2': dict(
   what='בדיקה עצמאית, בפייתון רגיל, של 7 קליקות CAL: הליכה קדימה בשני הבלוקים עם קלט זהה עד שהפלט נפרד.',
   key='B_leap                     clique 258 (distinct 258)  pairs  33153  failed 0',
   prod='`a6_verify_cal.py` (efff515) על 7 קובצי `clique_v2+B_*.json` ועל אותם קלטים כמו a5.',
   meas='ישירה (אימות): כל 7 החסמים התחתונים על k מאומתים, 0 כשלים.', miss=MISS_TITI),
 '110eea22fd50': dict(
   what='ביקורת הקלטים של קובצי האוטומטים (Tomi1 c8, Tomi2 t2_c1*, T4): הסכמה של כלל המחלקה, מוסכמת phi, עוגן השבוע, תחילות בלוקי AP1, והתנגשות איפוס ל-q0 בשתי המוסכמות.',
   key="conflicting pairs (same first input, different first output): 5 [(('2011-03-05', ('Sat', 3), 3), ('2020-05-02', ('Sat', 3), 1)), ...",
   prod='`a_inputs.py` (030e52a). הקלטים: `records.csv`, `06_records_full.csv` ו-`control_records.csv`.',
   meas='בעיקר עקיפה (ביקורת קלטים). החלק 5A/5B ישיר: שלילת איפוס ל-q0 בכל גודל.', miss=MISS_TITI),
}
for sha, n, name in [('a6ea01f5c915', 411, 'v0'), ('f44515010dd6', 408, 'v2 קנוני'), ('05eee0c60683', 31, 'v2+B_heb_day'),
                     ('67b555719c6b', 45, 'v2+B_heb_month_no(Nisan=1)'), ('999802d64d77', 258, 'v2+B_leap'), ('cbabc36c72e8', 48, 'v2+B_metonic_year'),
                     ('b28ce8b7502a', 190, 'v2+B_rosh_hashana_weekday'), ('157bb942733b', 211, 'v2+B_year_kind'), ('722b4e6e075e', 145, 'v2+B_year_length')]:
    cal = 'B_' in name
    A[sha] = dict(
        what=f'תעודת הקליקה עצמה: רשימה של {n} אינדקסי מעבר t ב-S11, שבזוגות אינם תואמים, לקלט {name}. כל זוג דורש שני מצבים שונים, ולכן k >= {n}.',
        key=f'(מערך JSON של {n} מספרים שלמים; אין בו טקסט)',
        prod=('`a5_open.py` (efff515), שקורא ל-`run()` של `a4_clique.py`. ב-030e52a הקבצים האלה ריקים (0 בתים), כי `a5_open.py` הישן החליף את `json.dump` בפונקציה ריקה. הקומיט efff515 ("fill CAL clique files (were empty)") מילא אותם.' if cal
              else '`a4_clique.py` (030e52a), דרך `json.dump(... clique_{name.split()[0]}_{len(best)}.json)`.' + (' התוכן זהה בבית ל-`clique_v2_411.json` (קלט v2 comp1): אותה קליקה בדיוק.' if n == 411 else '')),
        meas=f'ישירה: זה הנתון שממנו נובע החסם k >= {n}. אומת בנפרד ב-' + ('`a6_verify_cal_out.txt` ("failed 0").' if cal else ('`a4_verify.py` ("clique size 411 pairs 84255 failed 0").' if n == 411 else '`verified=True` בתוך a4_clique (אין בדיקה חיצונית ל-408).')),
        miss=MISS_TITI + ' בנוסף, אין בקובץ אף ביטוי, רק מספרים.')
A.update({
 'fd9fb99b6ead': dict(
   what='נוסחת DIMACS של שאלת K=13 עם קלט v2+B_metonic_year. זו גרסה קטועה: snapshot שנלקח לפני שהכתיבה של ה-gz הסתיימה.',
   key='p cnf 82654 736399',
   prod='`t4_cal13.py v2 full on on cadical153 B_metonic_year proof` (runcal.sh). הגרסה המלאה (blob `ad6ccd0f`, 2,475,335 בתים) נכנסה ב-5989940, 22 שניות מאוחר יותר, והיא ברשימה של Claude.',
   meas='ישירה (הנוסחה שה-UNSAT שלה נבדק). הגרסה הקטועה מוכיחה שהכותרת זהה לשורה בלוג ("vars=82654 clauses=736399"), אבל אי אפשר להריץ עליה בודק. נפרסו 8,804,187 בתים לפני ה-EOF.',
   miss='לא היה מועמד: Claude לא פתח את ה-gz הקטוע (EOFError), ולכן לא ראה את כותרת ה-DIMACS.'),
 '518e733d1d0c': dict(
   what='הוכחת DRAT של K=13 עם v2+B_year_kind. גרסה קטועה: נכנסה ב-1a3a033 בזמן שהכתיבה עוד רצה.',
   key='(שורות למות DRAT בלבד; אין טקסט)',
   prod='`t4_cal13.py ... B_year_kind proof`. הגרסה המלאה (blob `f136295c`, 12,938,347 בתים) נכנסה ב-547b082, והיא ברשימה של Claude. היא נבדקה ב-out_check.txt ("lemmas checked (RUP): 623573").',
   meas='ישירה (תעודת UNSAT), אבל הגרסה הקטועה לא ניתנת לבדיקה. הערכה שלה היא תיעודית: היא מראה את מצב הקובץ באמצע הריצה. נפרסו 5,692,291 בתים.',
   miss='לא היה מועמד: gz קטוע, ו-`.drat` שבתוכו לא נפתח.'),
 'f72fe7f81db3': dict(
   what='פלט pytest של kim3 (36 בדיקות). 4 מהן בודקות את `kim3/sat.py`, שמזהה מכונת Mealy עם n מצבים מתוך עקבות: ביקורת על מכונה שתולה, UNSAT מוצלב (pysat מול DPLL מול brute force), מינימום מצבים (UNSAT ב-1 ו-SAT ב-2), ופלט כפוי.',
   key='kim3/tests/test_sat.py::test_minimal_states_unsat_then_sat PASSED        [ 50%]',
   key2='============================== 36 passed in 2.24s ==============================',
   prod='`pytest` על `kim3/tests/` (38d7b1f).', meas='עקיפה: בודק את כלי המדידה (`kim3/sat.py`) על מכונות סינתטיות, לא על הנתונים.', miss='הוחרג בכלל "regex hit only ... planted, unsat": אין `k=n` בשורה.'),
 '681a2bfe0185': dict(
   what='הגרסה הקודמת של RESULTS.txt (34 בדיקות). היא הוחלפה ב-38d7b1f באותו ענף.',
   key='============================== 34 passed in 1.90s ==============================',
   prod='`pytest` על `kim3/tests/` (da02014).', meas='עקיפה, כמו בגרסה החדשה.', miss='הוחרג באותו כלל.'),
 '2564b1c2d5a1': dict(
   what='בדיקות היחידה של קידוד ה-SAT ב-`kim3/sat.py`: מכונות Mealy שתולות עם 3 מצבים (חייבות SAT ושחזור), עקבות סותרים (חייבים UNSAT), ומינימום מצבים.',
   key='r1 = sat.identify(tr, 1, I, O)\n    r2 = sat.identify(tr, 2, I, O)\n    assert r1["verdict"] == "UNSAT" and r1["brute_checked"]',
   prod='— (סקריפט; הפלט שלו הוא RESULTS.txt)', meas='עקיפה: מאמת את הכלי שסופר מצבים.',
   miss='הוחרג בכלל "machine-state regex hit only (no solver ...)": הסקריפט מייבא `kim3.sat`, ולא את `pysat` ישירות.'),
 '10630354a16a': dict(
   what='קידוד SAT (pysat, CaDiCaL153) של מכונת Mealy שחוזה את C_{t+1}, עם בלוקי AP1 (h>=7), איפוס q0 או התחלה חופשית, קלט v0 או v2, ו-cls קנוני או comp1. עם `PROOF=<prefix>` הוא כותב `.cnf` ו-`.drat`. יש בו `assert len(canon)==1749`.',
   key="(הקוד) PROOF=<prefix> → <prefix>.cnf / <prefix>.drat",
   prod='— (סקריפט). מפיק את a2_k13_proof.txt ו-a2_v2_canon_free.txt. בסבב 2 הרצתי אותו מחדש, וקיבלתי פלט זהה בבית לשחזור של המתאם. ראו (E).',
   meas='ישירה (הכלי שמודד את K).', miss=MISS_TITI),
 '6b750eca7010': dict(
   what='סקריפט שחזור: מריץ מחדש 9 סקריפטים מהירים, ביניהם `T4_mealy.py --control` (מכונה שתולה), ומשווה כל פלט שורה-שורה לפלט שבקומיט.',
   key='run out_T4_control.txt     T4_mealy.py --control',
   prod='— (driver). הפלט שלו הוא שורות IDENTICAL/DIFFERENT, שלא נשמרו בקומיט.',
   meas='עקיפה: מוודא שפלט ביקורת המצבים של T4 ניתן לשחזור. הוא לא מודד מצבים בעצמו.',
   miss='הוחרג בכלל "machine-state regex hit only (no solver ...)": ה-driver קורא לפייתון ולא לבינארי של solver.'),
 '40b10213b999': dict(
   what='בודק DRUP עצמאי (RUP בלבד, מחיקות מתעלמים מהן), גרסה 1. ההבדל מגרסה 2: למה שהיא יחידה ברמה העליונה לא מופצת כראוי.',
   key='/* tomi1 c8_rupcheck.c: independent DRUP checker (RUP only, deletions ignored).',
   prod='— (קוד מקור C). הגרסה הוחלפה ב-84893db באותו ענף (Mor99:Titi).', meas='עקיפה: מכשיר אימות.', miss=MISS_C),
 '998a55c60a88': dict(
   what='c8_rupcheck.c גרסה 2 ("lemmas that are unit at top level are propagated"). זה הבודק ש-a2_k13_proof.txt השתמש בו, וגם אני והמתאם בסבב 2.',
   key='/* tomi1 c8_rupcheck.c (v2: lemmas that are unit at top level are propagated): independent DRUP checker (RUP only, deletions ignored).',
   prod='— (קוד מקור C)', meas='עקיפה: מכשיר אימות. בלעדיו ה-UNSAT ב-K=13 של AP1 לא מאומת.', miss=MISS_C),
 '3e23658c4cdc': dict(
   what='בודק RUP קדימה, עצמאי, של T4 ("written for this session"). למות RAT נדחות.',
   key='/* Independent forward RUP checker for a DIMACS CNF + DRAT proof (written for this session).',
   prod='— (קוד מקור C). מפיק את out_check_k13.txt ואת out_check.txt של CAL.', meas='עקיפה: מכשיר אימות.', miss=MISS_C),
 '299a2555e440': dict(
   what='mealy_test.py גרסה 1 (525fdeb). בודק אם delta: Q x Sigma -> Q היא פונקציה כש-Q = Omega_r, לכל אלפבית קלט. גרסה 2 (2560803, ברשימה של Claude) הוסיפה את החסמים של B13.',
   key='Reported per alphabet: the number of (q, a) pairs carrying more than one successor. Zero means delta is a function on that alphabet',
   prod='— (סקריפט). הוחלף באותו ענף Kim ב-2560803.', meas='ישירה: סותר מכונת Mealy עם Q ו-Sigma נתונים.',
   miss='הוחרג בכלל "machine-state regex hit only". Claude כלל רק את הגרסה המאוחרת.'),
 '65c7841e10c3': dict(
   what='הסקריפט של regularity_test.out (Q1 מצבי סיכום, Q2 בסיס k).',
   key='Q2  Can the reset-time rule be computed by an automaton reading t in base k\n    (Thue-Morse style), or is it something else - primality, say?',
   prod='— (סקריפט)', meas='מעורבת. ראו (C).', miss='הוחרג בכלל "machine-state regex hit only".'),
 '61f86365b1b7': dict(
   what='הסקריפט של yes_no_verify.out.',
   key="chk('Q1.40 reader-states-used', len(seen), 4556, 'הקורא ביקר 4,556 מצבי סיכום ל-4,557 מעברים; כולם מתוך Omega x 7 סופי')",
   prod='— (סקריפט)', meas='מעורבת. ראו (C).', miss='הוחרג בכלל "machine-state regex hit only".'),
 'a3e63bdd3afb': dict(what='הסקריפט של a3_checks_out.txt.', key='(2) description length per titi2 L_max = 2000 bits for a Mealy machine: k*|Sigma|*(log2 k + log2 7) (+ free start: (B-1)*log2 k).',
   prod='— (סקריפט)', meas='(1) ישירה, (2) עקיפה.', miss=MISS_TITI),
 'd4f659a019f4': dict(what='a4_clique.py גרסה 1 (030e52a). כותב JSON לנתיב היחסי `../out/`.', key='whatever the start state of each block -> the clique size is a lower bound on k for the free-start (Def 9.1) model.',
   prod='— (סקריפט). מפיק את a4_clique_out.txt, clique_v0_411.json, clique_v2_411.json ו-clique_v2_408.json.', meas='ישירה (חסם תחתון).', miss=MISS_TITI),
 '9e6520a35c24': dict(what='a4_clique.py גרסה 2 (efff515). השינוי היחיד: נתיב הפלט מחושב מ-`__file__`.', key="json.dump([int(steps[v]) for v in best],open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out',...",
   prod='— (סקריפט)', meas='ישירה.', miss=MISS_TITI),
 '7c8b4335dbfd': dict(what='בדיקה עצמאית של קליקת v0: לכל זוג, הליכה קדימה בשני הבלוקים עם קלט זהה עד שהפלט נפרד.',
   key="print('clique size',len(Q),'pairs',len(Q)*(len(Q)-1)//2,'failed',bad,...)",
   prod='— (סקריפט). הפלט שלו הוא השורה "clique size 411 pairs 84255 failed 0" שבתוך a4_clique_out.txt.', meas='ישירה (אימות של חסם תחתון).', miss=MISS_TITI + ' בנוסף, אין בו ביטוי.'),
 '434c5d76659f': dict(what='a5_open.py גרסה 2 (efff515): כותב את קובצי הקליקה של CAL.', key='# (clique files are written by run(), one per parameter)',
   prod='— (סקריפט). מפיק את a5_open_out.txt ואת 7 קובצי clique_v2+B_*.json.', meas='sh-3 ישירה, sh-2 עקיפה.', miss=MISS_TITI),
 'af0094e641f3': dict(what='a5_open.py גרסה 1 (030e52a): `json.dump` מוחלף ב-no-op, ולכן קובצי הקליקה של CAL נשארו ריקים.', key='src=src.replace("json.dump(","(lambda *a,**k:None)(")',
   prod='— (סקריפט)', meas='sh-3 ישירה, sh-2 עקיפה.', miss=MISS_TITI),
 '98ada99200b9': dict(what='הסקריפט של a6_verify_cal_out.txt.', key='Any pair where the inputs diverge or a block ends first = FAIL.',
   prod='— (סקריפט)', meas='ישירה (אימות).', miss=MISS_TITI),
 'a21a1200a31d': dict(what='הסקריפט של a_inputs_out.txt.', key='Prints: class-rule agreement, phi convention, week anchor, AP1 block starts, and the reset-to-q0 conflict',
   prod='— (סקריפט)', meas='בעיקר עקיפה. ההתנגשות ב-q0 ישירה.', miss=MISS_TITI),
})

REFS = {r: subprocess.run(['git', '-C', REPO[r], 'for-each-ref', '--format=%(refname)', 'refs/remotes/origin/'], capture_output=True, text=True).stdout.split()
        for r in REPO}
INDEX = {}   # (repo, blob) -> {ref: [paths]} over every server branch tip (refs/remotes/origin/*)
for r in REPO:
    for ref in REFS[r]:
        if ref.endswith('/HEAD'): continue
        for row in subprocess.run(['git', '-C', REPO[r], '-c', 'core.quotePath=false', 'ls-tree', '-r', ref], capture_output=True, text=True).stdout.splitlines():
            meta, path = row.split('\t', 1); blob = meta.split()[2]
            INDEX.setdefault((r, blob), {}).setdefault(ref[len('refs/remotes/origin/'):], []).append(path)
def tips_of(l):
    arc = l['path'].partition('!/')[0]
    blob = subprocess.run(['git', '-C', REPO[l['repo']], 'rev-parse', f"{l['commit']}:{arc}"], capture_output=True, text=True).stdout.strip()
    hit = INDEX.get((l['repo'], blob), {})
    return [(l['repo'] + ':' + ref, arc in ps, ps) for ref, ps in hit.items()]

def deleted_text(c):
    L = c['locs']
    if all(l['deleted'] for l in L):
        if any('robot/automata' in l['path'] for l in L):
            rest = sorted({f'{ref}:{ps[0]}' for l in L for ref, same, ps in tips_of(l)})
            return TITI + (' **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: ' + ', '.join(f'`{r}`' for r in rest[:2]) + '. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.' if rest else '')
        sup = {'299a2555e440': 'גרסה שהוחלפה: ב-Kim הקובץ הוחלף בגרסה 2560803. הקומיט 525fdeb עצמו נמצא בענפים Kim ו-Kim2.',
               '681a2bfe0185': 'גרסה שהוחלפה: ב-Kim3 הקובץ הוחלף ב-38d7b1f. הקומיט da02014 נמצא בענף Kim3.'}
        return sup.get(c['sha'], 'כן (לא בקצה של אף ענף).')
    parts = []
    for l in L:
        if l['deleted']:
            parts.append(f"{l['repo']}:{l['path'].split('/')[-1]} @ {l['commit']}: לא בקצה של אף ענף (גרסה שהוחלפה או ענף שנמחק)")
        if l['rm']:
            rc = l['rm'].split()[0]
            parts.append(f"הוסר מ-{RM_BRANCH.get(rc, '?')} בקומיט `{rc}` (\"{' '.join(l['rm'].split()[2:])[:60]}\")")
    T = {}
    for l in L:
        for ref, same, ps in tips_of(l): T.setdefault(ref, (same, ps))
    tips = sorted(T)
    same = [t for t in tips if T[t][0]]
    s = f'לא. התוכן (אותו blob) קיים בקצה של {len(tips)} ענפים בשרת: ' + ', '.join(f'`{t}`' for t in tips[:8]) + (f' ועוד {len(tips)-8}' if len(tips) > 8 else '') + '.'
    if not same:
        ex = T[tips[0]][1][0] if tips else ''
        s += f' בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `{tips[0]}:{ex}`.'
    else:
        s += ' בנתיב המקורי הוא קיים ב-' + ', '.join(f'`{t}`' for t in same) + '.'
    if c['sha'] == '40b10213b999':
        s = 'חלקי. במקור (Mor99:angel/Tomi1, aefd341) זו גרסה שהוחלפה ב-84893db. העותק בארכיון של Kim2 (c8bf8af) קיים בקצה Kim.'
    return s + (' ' + '; '.join(parts) if parts else '')

SIGNED = {'6b750eca7010': '✍️ כן: ה-sha256 רשום ב-`Mor:step1749_rebuild/MANIFEST.sha256`',
          'db3b7f989f59': 'לא (הקובץ עצמו). הארכיון `angel33_package.zip` שמכיל אותו רשום ב-`Mor:reports/formula_truth_14/MANIFEST.tsv`'}

out = []
w = out.append
w('# פירוט מלא: 55 התכנים (67 מיקומים) של הרשימה המשלימה')
w('')
w('**מקור:** הסוכן העוקב, סבב 2. המסמך מפרט את 55 התכנים של [`AGENT_COMPLEMENT_LIST.md`](../AGENT_COMPLEMENT_LIST.md) אחרי קריאה של התוכן ושל המקור שלו ב-git.')
w('')
w('**איך נבנה:** הלינקים, הקומיט המכניס, קצוות הענפים וקומיט ההסרה נלקחו מ-[`out/adds_facts.txt`](out/adds_facts.txt). הנתונים האלה חושבו מ-`git log --all --find-object`, מ-`for-each-ref --contains` ומ-`git branch -a --contains`. הטקסטים ("מה הוא מחשב", "שורת מפתח", "מפיק" ו"מדידה") נכתבו ביד אחרי קריאת הקובץ, הסקריפט שהפיק אותו, ה-README וה-runs.log של אותו קומיט. הקוד: [`code/detailed_doc.py`](code/detailed_doc.py).')
w('')
w('**שורת מפתח:** ציטוט מילה במילה מהקובץ, מהגרסה שבלינק הראשון.')
w('')
w('**מדידה ישירה:** הקובץ קובע עובדה על מספר המצבים של מכונה שמתאימה לנתונים (SAT/UNSAT ב-K, חסם תחתון או עליון, "אין מכונה בשום גודל"), או מאמת תעודה של עובדה כזו. **מדידה עקיפה:** מכשיר או בדיקה של מכשיר, כמו קוד בודק, בדיקות על מכונות שתולות או driver, או גודל קשור (אורך תיאור כפונקציה של k). לפי הכלל של המשתמשת, שני הסוגים שייכים לרשימה.')
w('')
w('**TA9:** כל ה-DRAT שבקומיטים (T4 ו-CAL) הם של נוסחה בלי איפוס בבלוקי AP1. רק `a2_k13_proof.txt` עונה על שאלת ה-AP1, והתעודות שלו לא נכנסו ל-git. ראו [`K13_FREE_CANON_SEARCH.md`](K13_FREE_CANON_SEARCH.md).')
w('')
n = 0
for c in contents:
    n += 1
    a = A[c['sha']]
    first = c['locs'][0]
    w(f"## {n}. {c['cat']}: `{first['path'].split('!/')[-1].split('/')[-1]}` (sha256 `{c['sha']}…`)")
    w('')
    w('**מיקומים:**')
    for l in c['locs']:
        w(f"- {link(l['repo'], l['commit'], l['path'])}, נכנס ב-`{l['commit']}` ({l['date']}, \"{l['msg'][:90]}\")")
    w('')
    w(f"- **✍️:** {SIGNED.get(c['sha'], 'לא')}")
    w(f"- **נמחק:** {deleted_text(c)}")
    w(f"- **מה הוא מחשב:** {a['what']}")
    w('- **שורת מפתח:**')
    w('```')
    w(a['key'])
    if a.get('key2'): w(a['key2'])
    w('```')
    w(f"- **סקריפט מפיק וקלטים:** {a['prod']}")
    w(f"- **מדידה:** {a['meas']}")
    w(f"- **למה הסריקה הראשונה פספסה:** {a['miss']} (הסטטוס אצל Claude: `{c['claude'][:110]}`)")
    w('')
open(OUT, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('contents', n, 'locations', sum(len(c['locs']) for c in contents), 'missing annotations', [c['sha'] for c in contents if c['sha'] not in A])
