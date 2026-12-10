#!/usr/bin/env python3
"""Beni1 / step 03 — build: bind (statement x population) pairs to computed values, sort every pair into
exactly one bucket, build the truth records, the 14-item inventory, the closed label dictionary and the schema.

Binding rule (Beni1 decision, mechanical, no judgement):
  a pair (statement, population P) is VERIFIED iff the statement contains a fraction a/b (or "a מתוך b")
  and some computed row of verification.tsv for the SAME population P, whose items intersect the statement's
  items, has holds == a and n == b. Otherwise:
    NOT_REPRODUCED      the statement names the quantity (cue) and a fraction, but no fraction equals the computed value
    FOUND_NOT_VERIFIED  population is computable but the statement has no fraction that matches
    UNSCOPED            the statement names no population ("לא נמצא") — no label in force, not in the truth document
    POP_NOT_IN_RAW      the statement names a population that is not definable from the raw file (2,505, W328 ...)
Truth records = computed rows (per population) + VERIFIED pairs + formal laws ([נקבע]/[הגדרה]) that name a population.
Merge only on identical keys: a record id is sha256(merge_key | population); merge_key = sha256 of the exact bytes.
"""
import os, sys, csv, json, re, gzip, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
csv.field_size_limit(10**9)
LOG = []
def log(*a):
    s = ' '.join(map(str, a)); LOG.append(s); print(s)

ST = list(csv.DictReader(open(os.path.join(OUT, 'statements.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE))
HITS = list(csv.DictReader(open(os.path.join(OUT, 'hits.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE, escapechar='\\'))
VER = list(csv.DictReader(open(os.path.join(OUT, 'verification.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE))
POPN = {r['population']: r for r in csv.DictReader(open(os.path.join(OUT, 'populations.tsv')), delimiter='\t')}
log('statements', len(ST), 'hits', len(HITS), 'verification rows', len(VER))

def doc_of(p):
    if p in POP_MAIN: return 'TRUTH.md'
    if p in POP_SEPARATE: return 'REPORT_Z1966_S9_S7_S2.md'
    if p in POP_OTHER_REGIMES or p.startswith('RANGE:'): return 'REPORT_OTHER_REGIMES.md'
    return ''

NUM = r'(\d{1,3}(?:,\d{3})+|\d+)'
FRAC = re.compile(r'(?<![\d/.\-])' + NUM + r'\s*(?:/|מתוך|out of)\s*' + NUM + r'(?![\d/]|\.\d)')
def fracs(t):
    out = []
    for m in FRAC.finditer(t):
        a, b = int(m.group(1).replace(',', '')), int(m.group(2).replace(',', ''))
        if 0 <= a <= b and b > 1: out.append((a, b, m.group(0)))
    return out

# Only tests whose value is "a/b of the population's rows or pairs" can be compared with a claimed fraction,
# and only when the statement names the quantity (textual cue). Beni1 decision, written here:
CUES = {'T01_PHI_REC':    re.compile(r'φ.{0,40}h|h.{0,40}φ'),
        'T10_Z_MOD7':     re.compile(r'z\s*mod\s*7\s*=\s*C'),
        'T11_DC_DZ_MOD7': re.compile(r'ΔC\s*≡\s*Δz|Δz\s*≡\s*ΔC')}
vidx = collections.defaultdict(list)
for v in VER:
    if v['test_id'] in CUES: vidx[v['population']].append(v)

pairs = []
for s in ST:
    items = set(int(i) for i in s['items'].split('|') if i)
    pops = s['populations'].split('|')
    fr = fracs(s['text'])
    for p in pops:
        pid = 'B1-' + sha(s['statement_key'] + '|' + p)[:12]
        b = dict(pair_id=pid, statement_key=s['statement_key'], population=p, items=s['items'], label=s['label'],
                 label_rule=s['label_rule'], basis_tags=s['basis_tags'], first_hit=s['first_hit'],
                 source_location=s['source_location_example'], binding='', claimed='', computed='', bucket='', doc='')
        if p == 'UNSCOPED':
            b['bucket'] = 'UNSCOPED'
        elif p.startswith('OTHER:') or p not in POPN:
            b['bucket'] = 'POP_NOT_IN_RAW'
        else:
            b['doc'] = doc_of(p)
            bound = [v for v in vidx[p] if items & set(int(i) for i in v['items'].split('|') if i) and CUES[v['test_id']].search(s['text'])]
            hit = [(a, n, txt, v) for a, n, txt in fr for v in bound if int(v['holds']) == a and int(v['n']) == n]
            if hit:
                b.update(bucket='VERIFIED', binding='|'.join(sorted({h[3]['locator'] for h in hit})),
                         claimed='|'.join(sorted({h[2] for h in hit})), computed='|'.join(sorted({h[3]['value'] for h in hit})))
            elif bound and fr:
                b.update(bucket='NOT_REPRODUCED', binding='|'.join(v['locator'] for v in bound),
                         claimed='|'.join(f[2] for f in fr), computed='|'.join(v['value'] for v in bound))
            else:
                b['bucket'] = 'FOUND_NOT_VERIFIED'
        pairs.append(b)
bc = collections.Counter(p['bucket'] for p in pairs)
log('pairs (statement x population):', len(pairs), dict(bc))

# ---------- formal source for laws tagged [נקבע] / [הגדרה] ----------
def find_line(rel, text):
    """first line of the 29-file whose content contains the statement (for the formal_source locator)."""
    p = os.path.join(D29, rel)
    op = gzip.open if rel.endswith('.gz') else open
    with op(p, 'rt', encoding='utf-8', errors='backslashreplace', newline='') as fh:
        for n, line in enumerate(fh.read().split('\n'), 1):
            if text in line: return n
    return None

text_of = {s['statement_key']: s['text'] for s in ST}
records = []
# (1) computed records
for v in VER:
    p = v['population']
    computable = v['note'] != 'not computable'
    records.append(dict(record_id='B1-' + sha(v['test_id'] + '|' + p)[:12], merge_key=sha(v['test_id']), population=p,
        population_n=int(POPN[p]['n']), doc=doc_of(p), kind='computed' if computable else 'not_computable', label='לא מסווג',
        basis='[מחושב]' if computable else '', items=v['items'], statement=v['quantity'], value=v['value'], note=v['note'],
        computational_source=dict(script='scripts/02_verify.py', output_file='out/verification.tsv', locator=v['locator']) if computable else None,
        formal_source=None, found_in_29=None))
# (2) verified corpus pairs
for b in pairs:
    if b['bucket'] != 'VERIFIED': continue
    rel, ln = b['first_hit'].rsplit(':', 1)
    records.append(dict(record_id=b['pair_id'], merge_key=b['statement_key'], population=b['population'],
        population_n=int(POPN[b['population']]['n']), doc=b['doc'], kind='verified_statement', label=b['label'],
        basis='[מחושב]', items=b['items'], statement=text_of[b['statement_key']], value=b['computed'].split('|')[0], note='claimed: ' + b['claimed'],
        computational_source=dict(script='scripts/02_verify.py', output_file='out/verification.tsv', locator=b['binding'].split('|')[0]),
        formal_source=None, found_in_29=dict(file=rel, line=int(ln), source_location=b['source_location'])))
# (3) formal laws that name a computable population
nform = 0
for b in pairs:
    tags = [t for t in b['basis_tags'].split('|') if t in ('[נקבע]', '[הגדרה]')]
    if b['label'] != 'חוק' or not tags or not b['doc'] or b['bucket'] == 'VERIFIED': continue
    rel, ln = b['first_hit'].rsplit(':', 1)
    records.append(dict(record_id=b['pair_id'], merge_key=b['statement_key'], population=b['population'],
        population_n=int(POPN[b['population']]['n']), doc=b['doc'], kind='formal_law', label='חוק', basis=tags[0],
        items=b['items'], statement=text_of[b['statement_key']], value='', note='חוק פורמלי: אין סקריפט חישוב; המקור הוא התג המילולי',
        computational_source=None, formal_source=dict(file_in_29=rel, line=int(ln), tag_verbatim=tags[0]),
        found_in_29=dict(file=rel, line=int(ln), source_location=b['source_location'])))
    b['bucket'] = 'FORMAL_LAW'; nform += 1
log('truth records:', len(records), collections.Counter(r['kind'] for r in records), '| formal laws', nform)

# ---------- contradiction check: same record_id must carry one value; across populations no comparison ----------
by_id = collections.defaultdict(set)
for r in records: by_id[r['record_id']].add(json.dumps([r['value'], r['statement']], ensure_ascii=False))
real = [k for k, v in by_id.items() if len(v) > 1]
log('record ids', len(by_id), '| real contradictions (same id, different value):', len(real))
# apparent contradictions = same test, different verdict in different populations (not contradictions)
verd = collections.defaultdict(dict)
for v in VER:
    if v['note'] in ('פונקציה', 'לא פונקציה') or v['note'].startswith('לא ניתן להכרעה') or v['note'].startswith('פונקציה על'):
        verd[v['test_id']][v['population']] = v['note']
    elif v['test_id'].startswith('X0') or v['test_id'] in ('T10_Z_MOD7', 'T11_DC_DZ_MOD7', 'T01_PHI_REC'):
        verd[v['test_id']][v['population']] = 'כל השורות' if v['holds'] == v['n'] else 'לא בכל השורות'
apparent = []
for t, d in verd.items():
    if len(set(d.values())) > 1:
        apparent.append(dict(test_id=t, verdicts=d))
log('apparent contradictions resolved by population (same test, different verdict per population):', len(apparent))

# ---------- inventory of the 14 items ----------
st_by_item = collections.defaultdict(list)
for s in ST:
    for i in s['items'].split('|'):
        if i: st_by_item[int(i)].append(s)
hits_by_item = collections.Counter()
for h in HITS:
    for i in h['items'].split('|'):
        if i: hits_by_item[int(i)] += 1
groups = collections.defaultdict(list)
for i, k in ITEM_KEY.items(): groups[k].append(i)
NOCOMP = {3: 'אין חישוב אפשרי על הגולמי: Φ ו-M_t לא מוגדרים (T14_ARGMIN ב-out/verification.tsv)',
          2: 'אין חישוב אפשרי על הגולמי: סדרה בדידה (T13_ODE ב-out/verification.tsv)'}
inv = []
for i in range(1, 15):
    first = min(groups[ITEM_KEY[i]])
    recs_i = [r for r in records if str(i) in r['items'].split('|') and r['kind'] in ('computed', 'verified_statement', 'formal_law')]
    ver_i = [p for p in pairs if str(i) in p['items'].split('|') and p['bucket'] == 'VERIFIED']
    nf = len(st_by_item[i])
    if first != i:
        status = inv[first - 1]['status'] + ' (מפתח זהה בית בבית לפריט %d)' % first
        why = 'הטקסט של פריט %d זהה בית בבית לפריט %d (מפתח %s). איחוד מותר רק על מפתח זהה, ולכן כל הרשומות של פריט %d הן גם של פריט %d. המזהה %d לא הושמט.' % (i, first, ITEM_KEY[i][:12], first, i, i)
    elif nf == 0 and not recs_i:
        status = 'לא נכלל'; why = 'לא נמצא: אף שורה ב-29 הקבצים לא תאמה לחתימות ' + ','.join(ITEM_FAMS[i]) + '; אין גם חישוב אפשרי על הגולמי.'
    elif nf == 0:
        status = 'נכלל (חישוב בלבד)'
        why = 'לא נמצא ב-29 הקבצים (0 שורות לחתימות ' + ','.join(ITEM_FAMS[i]) + '). החילוץ הדטרמיניסטי חושב על הגולמי: ' + ', '.join(sorted({r['computational_source']['locator'].split('@')[0] for r in recs_i if r['computational_source']}))
    else:
        comp = sorted({r['computational_source']['locator'].split('@')[0] for r in recs_i if r['computational_source']})
        status = 'נכלל' if recs_i else 'לא נכלל'
        why = f'נמצא: {hits_by_item[i]} שורות, {nf} היגדים שונים. אומת (היגד x אוכלוסייה): {len(ver_i)}. ' + \
              ('חישוב על הגולמי: ' + ', '.join(comp) if comp else NOCOMP.get(i, 'אין בדיקה על הגולמי שמבטאת את הפריט: בהיגדים שנמצאו אין g₁, g₂, P או שבר לבדוק (TRUTH.md §4)'))
    inv.append(dict(item=i, key=ITEM_KEY[i], identical_ids='|'.join(map(str, groups[ITEM_KEY[i]])), text_verbatim=ITEMS[i],
                    found_hit_lines=hits_by_item[i], found_statements=nf, verified_pairs=len(ver_i),
                    truth_records=len(recs_i), status=status, why=why))
with open(os.path.join(ROOT, 'INVENTORY_14.tsv'), 'w') as f:
    cols = list(inv[0].keys()); f.write('\t'.join(cols) + '\n')
    for r in inv: f.write('\t'.join(str(r[c]).replace('\t', ' ') for c in cols) + '\n')
for r in inv: log('item', r['item'], '|', r['status'], '|', r['why'][:160])

# ---------- accounting: every hit line in -> exactly one row out ----------
pairs_by_key = collections.defaultdict(list)
for b in pairs: pairs_by_key[b['statement_key']].append(b)
with open(os.path.join(ROOT, 'ACCOUNTING.tsv'), 'w') as f:
    f.write('hit_id\tfile\tline\tstatement_key\tpair_ids\tbuckets\tpopulations\n')
    for h in HITS:
        ps = pairs_by_key[h['statement_key']]
        f.write('\t'.join([h['hit_id'], h['file'], h['line'], h['statement_key'], '|'.join(p['pair_id'] for p in ps),
                           '|'.join(p['bucket'] for p in ps), '|'.join(p['population'] for p in ps)]) + '\n')
log('accounting: hit lines in', len(HITS), '| rows out', len(HITS))
with open(os.path.join(OUT, 'pairs.tsv'), 'w') as f:
    cols = ['pair_id', 'statement_key', 'population', 'bucket', 'doc', 'items', 'label', 'label_rule', 'basis_tags',
            'binding', 'claimed', 'computed', 'first_hit', 'source_location']
    f.write('\t'.join(cols) + '\n')
    for b in pairs: f.write('\t'.join(str(b[c]).replace('\t', ' ') for c in cols) + '\n')

# ---------- closed label dictionary, definitions verbatim from the 29 files ----------
defs = collections.defaultdict(list)
want = {'חוק': 'חוק', 'אילוץ': 'אילוץ', 'דטרמיניסטית': 'דטרמיניסטיות', 'עקביות דטרמיניסטית': 'דטרמיניסטיות'}
with gzip.open(os.path.join(D29, 'raw', 'strong_defs.tsv.gz'), 'rt', encoding='utf-8') as fh:
    for n, line in enumerate(fh, 1):
        c = line.rstrip('\n').split('\t')
        if len(c) > 7 and c[1] in want:
            q = dict(defined_string=c[1], quote_verbatim=c[4], source_location=c[7] + ':' + c[6], row_in_29='raw/strong_defs.tsv.gz:%d' % n)
            if q['quote_verbatim'] not in [d['quote_verbatim'] for d in defs[want[c[1]]]]: defs[want[c[1]]].append(q)
mline = open(os.path.join(D29, 'METHOD.md'), encoding='utf-8').read().split('\n')
mi = next(i for i, l in enumerate(mline, 1) if l.startswith('- **אסימון:**'))
defs['אסימון'].append(dict(defined_string='אסימון', quote_verbatim=mline[mi - 1], source_location='METHOD.md:%d' % mi,
                           row_in_29='METHOD.md:%d' % mi, note='הגדרה של המבקר הקודם (METHOD.md §2), לא של הקורפוס; אין הגדרה אחרת של "אסימון" ב-strong_defs'))
labels = dict(closed=True, labels=LABELS, policy='אסור להמציא תווית. פריט שלא מתאים מסומן "לא מסווג" ולא מקבל שם חדש. ההגדרות מצוטטות מילה במילה.',
              definitions={l: defs.get(l, []) for l in LABELS if l != 'לא מסווג'},
              assignment_rules=[dict(label=l, rule=r, regex=x.pattern) for l, r, x in LAB_RULES] +
                               [dict(label='אסימון', rule='e:token-row', regex='kind == token (TSV row of a token) and no rule above fired'),
                                dict(label='לא מסווג', rule='none', regex='nothing above fired')],
              basis_rule={'[מחושב]': 'computational_source = {script, output_file, locator} חובה',
                          '[נקבע]': 'formal_source = {file_in_29, line, tag_verbatim} חובה; אין סקריפט',
                          '[הגדרה]': 'formal_source = {file_in_29, line, tag_verbatim} חובה; אין סקריפט'})
json.dump(labels, open(os.path.join(ROOT, 'LABELS.json'), 'w'), ensure_ascii=False, indent=1)
for l in LABELS[:-1]: log('label', l, 'verbatim definitions:', len(labels['definitions'][l]))

# ---------- schema ----------
schema = dict(
    title='Beni1 truth schema', closed_labels=LABELS, required_items=list(range(1, 15)),
    item_keys={str(i): ITEM_KEY[i] for i in range(1, 15)},
    populations={p: dict(n=int(POPN[p]['n']), predicate=POPN[p]['predicate']) for p in POPN},
    documents={'TRUTH.md': POP_MAIN, 'REPORT_Z1966_S9_S7_S2.md': POP_SEPARATE,
               'REPORT_OTHER_REGIMES.md': POP_OTHER_REGIMES + sorted(p for p in POPN if p.startswith('RANGE:'))},
    record_required=['record_id', 'merge_key', 'population', 'population_n', 'doc', 'kind', 'label', 'basis', 'items', 'statement', 'value'],
    kinds={'computed': 'basis [מחושב]; computational_source {script, output_file, locator} חובה',
           'verified_statement': 'basis [מחושב]; computational_source חובה; found_in_29 {file, line} חובה',
           'formal_law': 'label חוק; basis [נקבע] או [הגדרה]; formal_source {file_in_29, line, tag_verbatim} חובה; tag_verbatim מופיע בשורה',
           'not_computable': 'אין ערך מספרי; מוצג כ"לא ניתן לחישוב"'},
    merge_rule='record_id = sha256(merge_key | population)[:12]; ערכים שונים לאותו record_id = סתירה = דחייה',
    accounting_rule='מספר שורות ACCOUNTING.tsv = מספר שורות hits.tsv; כל hit_id פעם אחת',
)
json.dump(schema, open(os.path.join(ROOT, 'SCHEMA.json'), 'w'), ensure_ascii=False, indent=1)
truth = dict(generated_by='scripts/03_build.py', commit_of_29='27199f9', records=records, apparent_contradictions=apparent,
             real_contradictions=real, bucket_counts=dict(bc), n_pairs=len(pairs), n_hits=len(HITS), n_statements=len(ST),
             populations={p: POPN[p] for p in POPN})
json.dump(truth, open(os.path.join(ROOT, 'TRUTH.json'), 'w'), ensure_ascii=False, indent=1)
open(os.path.join(OUT, '03_build_log.txt'), 'w').write('\n'.join(LOG) + '\n')
