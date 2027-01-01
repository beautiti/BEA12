# -*- coding: utf-8 -*-
"""סורק דור שני. שלושה תיקונים מול הדור הראשון:
(1) חיפוש לפי האובייקט/החישוב, לא לפי האסימון או התווית.
(2) כל ביטוי דו-לשוני. 66.3% מן הקבצים אינם מכילים עברית כלל.
(3) ללא החרגת .json/.tsv/.csv/.md - שם יושב המידע הליבתי, ובכללו B13.json."""
import os, re, sys, csv, hashlib, subprocess, collections
csv.field_size_limit(10**9)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAP = 4 << 20
HEB = re.compile(r'[֐-׿]')

# ---------- חתימות אובייקט: מה הקובץ מחשב, לא איך הוא קורא לזה ----------
# כל חתימה דורשת שני רכיבים ומעלה, כדי שלא תיתפס אזכרה בלבד.
OBJ = {
 # ש1: בניית פונקציית מעבר ובדיקת חד-ערכיות / מניית מצבים
 'Q1.transition': [r'\bdelta\b|\bδ\b|transition|מעבר', r'single.?valued|conflict|collision|חד.?ערכי|התנגשות|\bq0\b|state'],
 'Q1.statecount': [r'\bUNSAT\b|\bSAT\b|cnf|clauses?\s*=|vars\s*=|solver|minisat|cadical|pysat',
                   r'\bK\s*=\s*\d+|states?\s*=\s*\d+|מצבים'],
 'Q1.blocks':     [r'block_starts|beg\s*\(|בלוק|block', r'reset|איפוס|AP1|A1a|\bgap'],
 'Q1.quotient':   [r'Myhill|Nerode|quotient|מנה', r'congruence|equivalen|קונגרואנצ'],
 # ש2: חישוב פער בין תאריכים עוקבים והשוואה לסף / קריאת ספרות t בבסיס
 'Q2.gapthresh':  [r'\.days\b|timedelta|toordinal|ordinal|date', r'>=\s*\d+|>\s*\d+|threshold|סף|theta|θ'],
 'Q2.basedigits': [r'k.?kernel|digits?|base\s*\d|\bbin\s*\(|%\s*\(?\s*k|\*\*\s*e\b|\[r::', r'automat|אוטומט|Thue|Morse|Cobham|Zeckendorf|זקנדורף'],
 'Q2.primality':  [r'is.?prime|sympy|primerange|ראשוני', r'\bfor\b|\bwhile\b|%\s*i|sqrt'],
 'Q2.weekcount':  [r'%\s*7|mod\s*7|weekday|isoweekday|hebrew|pyluach|עברי', r'reset|counter|מונה|A1b|שבוע'],
 # ש3: פילוח לפי משטר וזיהוי שינוי פרמטר
 'Q3.regimesplit':[r'segment|regime|משטר|\bS1[01]?\b', r'group|partition|split|פילוח|for\s+s\s+in'],
 'Q3.paramchange':[r'N_A|NA\b|\bK\b', r'change|switch|!=|diff|שינוי|חילוף|מיתוג'],
 'Q3.slots':      [r'slot|משבצ|weekday|Z2', r'count|Counter|histogram|threshold|סף|ספירה'],
}
# ---------- פירוק הפולמיות של K לפי הקשר מקומי, לא לפי השם ----------
KCTX = {
 'K=מצבי מכונה': r'(?:clauses?\s*=|vars\s*=|UNSAT|\bSAT\b|cnf|solver|symbols\s*=|planted|reset\s*=\s*(?:q0|free))',
 'K=רדיוס הסיב': r'(?:N_A|segment|Abc|z\s*=\s*K|C\s*<=|C\s*\\in|\bz_?mod)',
 'K=בסיס אוטומט': r'(?:k.?kernel|base\s*\d|digits|Thue|Morse|Cobham|Zeckendorf)',
}
KRX = re.compile(r'\b[Kk]\s*=\s*(\d+)')

def hit(t, pats): return all(re.search(p, t, re.I) for p in pats)

fs = [f for f in subprocess.run(['git','ls-files'],cwd=ROOT,capture_output=True,text=True).stdout.split('\n')
      if f and os.path.isfile(os.path.join(ROOT, f))]
TEXT = ('.py','.sh','.out','.txt','.json','.tsv','.csv','.md')
cand = [f for f in fs if f.lower().endswith(TEXT)]
uniq, trunc = {}, 0
for f in cand:
    p = os.path.join(ROOT, f)
    try:
        sz = os.path.getsize(p)
        with open(p,'rb') as fh: b = fh.read(CAP)
        if sz > CAP: trunc += 1
    except Exception: continue
    h = hashlib.sha256(b).hexdigest()
    if h not in uniq: uniq[h] = dict(path=f, size=sz, text=b.decode('utf-8','ignore'))
print('=== מצאי דור שני ===')
print('  סיומות שנכללו: %s' % ', '.join(TEXT))
print('  מופעים %d   ייחודיים %d   נקראו 100%%   נחתכו ב-4MiB: %d' % (len(cand), len(uniq), trunc))
print('  לעומת דור ראשון: 2,923 ייחודיים -> תוספת של %d קבצים' % (len(uniq) - 2923))

res, kmean = [], collections.Counter()
objcnt = collections.Counter(); qcnt = collections.Counter()
for h, u in uniq.items():
    t = u['text']
    objs = [k for k, pats in OBJ.items() if hit(t, pats)]
    if not objs: continue
    for o in objs: objcnt[o] += 1
    qs = sorted({o.split('.')[0] for o in objs})
    qcnt['+'.join(qs)] += 1
    # פירוק K לפי הקשר: חלון של 200 תווים סביב כל מופע
    kinds = set()
    for m in KRX.finditer(t):
        w = t[max(0, m.start()-200): m.end()+200]
        for name, cx in KCTX.items():
            if re.search(cx, w, re.I): kinds.add(name)
    for kk in kinds: kmean[kk] += 1
    res.append(dict(sha=h[:12], path=u['path'], size=u['size'], ext=os.path.splitext(u['path'])[1],
                    objs='|'.join(objs), q='+'.join(qs), kinds='|'.join(sorted(kinds)),
                    heb=bool(HEB.search(t))))
print()
print('=== התאמה לפי אובייקט (שני רכיבים ומעלה בכל חתימה) ===')
for o, n in sorted(objcnt.items()): print('  %-18s %5d' % (o, n))
print()
print('=== קבצים לפי שאלה ===')
for q, n in qcnt.most_common(): print('  %-14s %5d' % (q, n))
print('  סה"כ נוגעים: %d   (דור ראשון: 1,212)' % len(res))
print()
print('=== פירוק הפולמיות של K לפי הקשר ===')
for k, n in kmean.most_common(): print('  %-18s %5d קבצים' % (k, n))
print()
print('=== התפלגות לפי סיומת, ומה הדור הראשון היה מפסיד ===')
ec = collections.Counter(r['ext'] for r in res)
newext = {'.json','.tsv','.csv','.md'}
for e, n in ec.most_common():
    print('  %-6s %5d%s' % (e, n, '   <-- הוחרג בדור הראשון' if e in newext else ''))
print('  קבצים נוגעים שהדור הראשון החריג לחלוטין: %d' % sum(n for e, n in ec.items() if e in newext))
print()
print('=== השפעת הדו-לשוניות ===')
print('  נוגעים ללא עברית כלל: %d   עם עברית: %d' % (sum(1 for r in res if not r['heb']), sum(1 for r in res if r['heb'])))
with open(os.path.join(ROOT,'kim2_code','scan_v2_objects.tsv'),'w',encoding='utf-8',newline='') as fh:
    w = csv.writer(fh, delimiter='\t')
    w.writerow(['sha12','question','objects','K_meanings','ext','hebrew','size','path'])
    for r in sorted(res, key=lambda z: -z['size']):
        w.writerow([r['sha'],r['q'],r['objs'],r['kinds'],r['ext'],int(r['heb']),r['size'],r['path']])
print()
print('נכתב: kim2_code/scan_v2_objects.tsv')
