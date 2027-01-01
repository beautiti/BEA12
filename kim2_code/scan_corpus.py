# -*- coding: utf-8 -*-
"""סריקה ממצה של כל קבצי הסקריפט/פלט הייחודיים בקורפוס, מול מפתחות שלמות
שנגזרים מן הנתונים הגולמיים. מדווח כל סטייה ופער במפורש.
שיטה: סריקה ממצה (100%), מיעון לפי sha256. ללא קומבינדיקה - קבצים אינם נקודות ב-D_r."""
import csv, os, re, sys, json, hashlib, subprocess, collections, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'analysis_scripts', 'stage2_formal', 'stage2_colex_formal.csv')
SEG = ['S%d' % i for i in range(1, 12)]

# ---------- שלב א: גזירת מפתחות השלמות מן הגולמי ----------
rows = list(csv.DictReader(open(RAW, encoding='utf-8')))
REC = [dict(d=dt.date.fromisoformat(r['date']), s=r['segment'], NA=int(r['N_A']), K=int(r['K']),
            x=tuple(int(r['c%d' % i]) for i in range(1, 7)), C=int(r['Abc'])) for r in rows]
ORD = {s: i for i, s in enumerate(SEG)}
REC.sort(key=lambda z: (ORD[z['s']], z['d']))
slots = {}
for s in SEG:
    g = [z for z in REC if z['s'] == s]; c = collections.Counter(z['d'].weekday() for z in g)
    slots[s] = sorted(w for w, k in c.items() if k >= 0.2 * len(g))
theta = {s: 2 * 7 // len(slots[s]) for s in SEG}
S11 = [z for z in REC if z['s'] == 'S11']
bs = [0] + [i for i in range(1, len(S11)) if (S11[i]['d'] - S11[i-1]['d']).days >= theta['S11']]
# מוסכמה שנייה שקיימת בקורפוס: gaps(h>7), כלומר h>=8
bs8 = [0] + [i for i in range(1, len(S11)) if (S11[i]['d'] - S11[i-1]['d']).days >= theta['S11'] + 1]
STEP = list(zip(REC, REC[1:]))
nrec = [sum(1 for z in REC if z['s'] == s) for s in SEG]
nak = [(next(z for z in REC if z['s'] == s)['NA'], next(z for z in REC if z['s'] == s)['K']) for s in SEG]
KEY = {
 'S11_block_starts': bs,
 'S11_blocks': len(bs),
 'S11_block_starts_h_gt': bs8,
 'S11_blocks_h_gt': len(bs8),
 'S11_steps_constrained_h_gt': len(S11) - 1 - (len(bs8) - 1),
 'S11_records': len(S11),
 'S11_steps': len(S11) - 1,
 'S11_steps_constrained': len(S11) - 1 - (len(bs) - 1),
 'total_blocks': 26,
 'total_records': len(REC),
 'total_steps': len(STEP),
 'resets_within': sum(1 for a, b in STEP if a['s'] == b['s'] and (b['d']-a['d']).days >= theta[a['s']]),
 'switches': sum(1 for a, b in STEP if a['s'] != b['s']),
 'nrec_per_regime': nrec,
 'NA_K_sequence': nak,
 'theta_per_regime': [theta[s] for s in SEG],
 'slots_per_regime': [slots[s] for s in SEG],
 'distinct_x_system': len({z['x'] for z in REC}),
 'distinct_xC': len({(z['x'], z['C']) for z in REC}),
}
print('=== שלב א: מפתחות שלמות מן הגולמי ===')
for k, v in KEY.items(): print('  %-24s %s' % (k, v))

# ---------- שלב ב: מצאי ממצה ----------
fs = [f for f in subprocess.run(['git','ls-files'],cwd=ROOT,capture_output=True,text=True).stdout.split('\n') if f]
SCR, OUT = ('.py','.sh'), ('.out','.txt')
cand = [f for f in fs if f.lower().endswith(SCR+OUT) and os.path.isfile(os.path.join(ROOT, f))]
uniq = {}
for f in cand:
    p = os.path.join(ROOT, f)
    try: b = open(p,'rb').read()
    except Exception: continue
    h = hashlib.sha256(b).hexdigest()
    if h not in uniq: uniq[h] = dict(path=f, size=len(b), text=b.decode('utf-8','ignore'))
    else: uniq[h].setdefault('also',[]).append(f)
print()
print('=== שלב ב: מצאי ===')
print('  מופעים: %d   ייחודיים לפי תוכן: %d   נסרקו: 100%%' % (len(cand), len(uniq)))

# ---------- שלב ג: מעמד - MANIFEST (היסטוריה בלבד?) ו-AUDIT ----------
hist_only, refs_of = set(), collections.defaultdict(set)
mf = os.path.join(ROOT,'corpus','index','MANIFEST.tsv')
if os.path.exists(mf):
    with open(mf, encoding='utf-8') as fh:
        rd = csv.DictReader(fh, delimiter='\t')
        for r in rd:
            ra = (r.get('recovered_as') or '').strip()
            if ra: refs_of[ra].add((r.get('repo',''), r.get('ref','')))
    for ra, rs in refs_of.items():
        if rs and all(ref == '<history>' for _, ref in rs): hist_only.add(ra)
AUD = {}
af = os.path.join(ROOT,'robot','audit77','audit_findings.tsv')
if os.path.exists(af):
    for ln in open(af, encoding='utf-8'):
        p = ln.rstrip('\n').split('\t')
        if len(p) >= 7 and p[1]:
            v = p[6].strip()
            cur = AUD.get(p[1])
            rank = {'פסול':0,'חלקי':1,'תקין':2}
            if cur is None or rank.get(v,1) < rank.get(cur,1): AUD[p[1]] = v
print('  קבצים שקיימים רק בהיסטוריה (MANIFEST): %d' % len(hist_only))
print('  קבצים עם מעמד ביקורתי ב-AUDIT_77: %d  (%s)' % (len(AUD), collections.Counter(AUD.values())))

# ---------- שלב ד: חילוץ מזהים + מפתחות ----------
QPAT = {
 'Q1': [r'Mealy',r'\bDFA\b',r'אוטומט',r'automat',r'UNSAT',r'block_starts',r'beg\(n\)',r'Myhill'],
 'Q2': [r'AP1',r'A1a',r'A1b',r'איפוס',r'\breset',r'Thue',r'Morse',r'k.?kernel',r'is_?prime'],
 'Q3': [r'חילוף משטר',r'מיתוג',r'N_A',r'משבצ',r'\bslot',r'\bZ2\b',r'threshold'],
}
RX = {
 'blocks':            re.compile(r'blocks\s*=\s*(\d+)'),
 'block_starts':      re.compile(r'block_starts\s*=\s*\[([0-9,\s]+)\]'),
 'steps_constrained': re.compile(r'steps?_?constrained\s*=\s*(\d+)'),
 'steps':             re.compile(r'\bsteps\s*=\s*(\d+)'),
 'K':                 re.compile(r'\bK\s*=\s*(\d+)'),
 'planted':           re.compile(r'planted\s*=\s*(True|False)'),
 'resetmode':         re.compile(r'reset\s*=\s*(q0|free)'),
 'symbols':           re.compile(r'symbols\s*=\s*(\d+)'),
 'result':            re.compile(r'\b(UNSAT|SAT|TIMEOUT)\b'),
}
HARD = re.compile(r'(h\w*\s*[><]=?\s*(?:7|14)\b)|(\b(?:7|14)\s*(?:#|;)?\s*(?:threshold|סף))', re.I)
SPACES = {'16273488':'D_S11','16263286':'D after M4','16211398':'Omega_S11',
          '16242723':'D_eff R1','16202683':'D_eff all','16244296':'C_1749'}
SPRX = re.compile(r'16[,\s]?(?:273[,\s]?488|263[,\s]?286|211[,\s]?398|242[,\s]?723|202[,\s]?683|244[,\s]?296)')
DEV = []   # סטיות
GAP = []   # פערים
rec = []
for h, u in uniq.items():
    t, path = u['text'], u['path']
    qs = [q for q, pats in QPAT.items() if any(re.search(p, t, re.I) for p in pats)]
    if not qs: continue
    base = os.path.basename(path)
    status = AUD.get(base, '')
    histonly = path in hist_only
    found = {k: sorted(set(rx.findall(t))) for k, rx in RX.items()}
    # --- מפתח 1: block_starts מול הגולמי
    for m in RX['block_starts'].finditer(t):
        got = [int(v) for v in m.group(1).replace(' ','').split(',') if v != '']
        if got not in (KEY['S11_block_starts'], KEY['S11_block_starts_h_gt']):
            DEV.append(('block_starts != גולמי בשתי המוסכמות', path, str(got)))
    # --- מפתח 2: blocks=8 בהקשר S11
    if 'S11' in t or 'block_starts' in t:
        for v in found['blocks']:
            if int(v) not in (8, 26, KEY['S11_blocks_h_gt']) and not re.search(r'id_blocks|_id_block', t):
                DEV.append(('blocks=%s (גולמי: 8 ב-S11, 26 בסך)' % v, path, ''))
    # --- מפתח 3: steps_constrained
    for v in found['steps_constrained'] + found['steps']:
        if int(v) not in (1741, 1748, 1400, KEY['total_steps'], 4547, KEY['S11_steps_constrained_h_gt']):
            if int(v) > 1000: DEV.append(('steps=%s אינו 1741/1748/1400/4557/4547/1743' % v, path, ''))
    # --- פער 1: סף מוקשח במקום נגזר
    if ('reset' in t or 'איפוס' in t) and HARD.search(t) and 'Slot' not in t and 'משבצ' not in t:
        GAP.append(('סף מוקשח 7/14 ולא נגזר מ-|Slot|', path, HARD.search(t).group(0)[:40]))
    # --- פער 2: k-kernel מוכרז ולא מחושב
    if re.search(r'k.?kernel|k-אוטומט', t, re.I) and not re.search(r'for\s+e\b|k\s*\*\*\s*e|\[r::', t):
        GAP.append(('k-kernel מוכרז ולא מחושב', path, ''))
    # --- פער 3: ערבוב שלושת המרחבים
    sp = sorted({SPACES[re.sub(r'[,\s]','',m)] for m in SPRX.findall(t)})
    if len(sp) >= 2: GAP.append(('מופיעים %d מרחבים שונים בקובץ אחד: %s' % (len(sp), sp), path, ''))
    rec.append(dict(sha=h[:12], path=path, size=u['size'], q='+'.join(qs),
                    hist_only=histonly, audit=status,
                    planted=found['planted'], resetmode=found['resetmode'],
                    Kmax=max((int(v) for v in found['K']), default=''),
                    results=found['result'], spaces=sp))

print()
print('=== שלב ה: סיכום הסריקה ===')
print('  קבצים נוגעים (מתוך %d הייחודיים): %d' % (len(uniq), len(rec)))
cq = collections.Counter(x['q'] for x in rec)
for k, v in cq.most_common(): print('    %-12s %4d' % (k, v))
print('  רק בהיסטוריה (נדחקו): %d' % sum(1 for x in rec if x['hist_only']))
print('  עם מעמד ביקורתי:      %s' % collections.Counter(x['audit'] for x in rec if x['audit']))

print()
print('=== סטיות מן הנתונים הגולמיים (מפורש) ===')
if not DEV: print('  אין. 0 סטיות.')
for w, p, extra in DEV[:40]: print('  [סטייה] %-52s %s %s' % (w, p, extra))
print('  סה"כ סטיות: %d' % len(DEV))

print()
print('=== פערים (מפורש) ===')
gc = collections.Counter(w for w, p, e in GAP)
for w, n in gc.most_common(): print('  [פער] %-56s %d קבצים' % (w, n))
print('  סה"כ פערים: %d' % len(GAP))

with open(os.path.join(ROOT,'kim2_code','scan_corpus.tsv'),'w',encoding='utf-8',newline='') as fh:
    w = csv.writer(fh, delimiter='\t')
    w.writerow(['sha12','question','audit','hist_only','Kmax','planted','reset','results','spaces','size','path'])
    for x in sorted(rec, key=lambda z: (-z['size'])):
        w.writerow([x['sha'],x['q'],x['audit'],int(x['hist_only']),x['Kmax'],
                    ','.join(x['planted']),','.join(x['resetmode']),','.join(x['results']),
                    ','.join(x['spaces']),x['size'],x['path']])
with open(os.path.join(ROOT,'kim2_code','scan_deviations.tsv'),'w',encoding='utf-8',newline='') as fh:
    w = csv.writer(fh, delimiter='\t'); w.writerow(['kind','what','path','extra'])
    for a,b,c in DEV: w.writerow(['סטייה',a,b,c])
    for a,b,c in GAP: w.writerow(['פער',a,b,c])
print()
print('=== מגבלות הסורק עצמו (פער בשיטה שלי, מדווח במפורש) ===')
print('  1. הסורק בודק רק מפתחות ממוספרים בתווית. ערך שמופיע בפרוזה ללא תווית אינו נבדק.')
print('  2. "blocks" הוא אסימון דו-משמעי: בלוקי AP1 מול בלוקי רציפות id. הוחרג לפי id_blocks.')
print('  3. קיימות שתי מוסכמות סף בקורפוס, h>=theta ו-h>theta; שתיהן נבדקות, ושתיהן תקפות מול הגולמי.')
print('  4. הסורק אינו מריץ מחדש את ה-SAT. UNSAT עדיין מצוטט ולא אומת.')
print()
print('נכתבו: kim2_code/scan_corpus.tsv  ו-  kim2_code/scan_deviations.tsv')
