#!/usr/bin/env python3
"""Build the truth document from stage 1 (01_extract.py) and stage 2 (02_verify.py).

Unit of truth = (claim, population). A claim enters TRUTH only when
  (1) its quote is in the 29 files (stage 1, located by file:line),
  (2) its population is explicit (a token in the quote, or record dates in the quote looked up in the raw file),
  (3) a computation in raw/verification.tsv for THAT population reproduces it (basis computed), or the quote carries
      a formal status tag [הגדרה] / [נקבע] (basis formal, formal_source = the quote and its tag).
Two entries are merged only if their merge_key (sha256 of claim object, population, check variant) is bit-identical.
Everything else is accounted for in exactly one other bucket (N in = N out, checked by check_truth.py).

BINDINGS (below) say which check verifies which claim. They are decisions of this script's author, written out.
"""
import collections, csv, gzip, hashlib, io, json, os, re, subprocess, sys, datetime as dt

csv.field_size_limit(10 ** 9)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..'))
RAW = os.path.join(OUT, 'raw')
BYP = os.path.join(OUT, 'by_population')
os.makedirs(BYP, exist_ok=True)
sys.path.insert(0, HERE)
from common import pops_in, label_of, TAGRX  # noqa: E402
LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a)
    LOG.append(s)
    print(s)


def tsv(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


F14 = json.load(open(os.path.join(OUT, 'INPUT_FORMULAS.json')))
POPD = json.load(open(os.path.join(OUT, 'POPULATIONS.json')))
POPN = {p: v['n'] for p, v in POPD['populations'].items()}
MAIN_POPS = [p for p, v in POPD['populations'].items() if v['main_document']]
SEP_POPS = POPD['separate_report']
ITEMS_OF_KEY = {}
for it in F14['items']:
    ITEMS_OF_KEY.setdefault(it['key'][:12], []).append(it['n'])

VER = {}
for i, r in enumerate(tsv(os.path.join(RAW, 'verification.tsv')), start=2):
    r['_line'] = i
    VER[(r['check'], r['variant'], r['population'])] = r
PAIRS1 = tsv(os.path.join(RAW, 'pairs_stage1.tsv'))
STMTS = tsv(os.path.join(RAW, 'statements.tsv'))
POPROWS = tsv(os.path.join(RAW, 'populations.tsv'))
DATE2SEG = {r['date']: r['segment'] for r in POPROWS}
log('stage-1 pairs (layer A):', len(PAIRS1), '; layer-B statements:', len(STMTS), '; verification rows:', len(VER))


def pops_from_dates(q):
    segs = sorted({DATE2SEG[d] for d in re.findall(r'\d{4}-\d\d-\d\d', q) if d in DATE2SEG}, key=lambda s: int(s[1:]))
    return ['POP-' + s for s in segs]


# ====================================================================== label dictionary (closed), verbatim
def blob_lines(rel):
    """the file as stored at commit 27199f9 (git), or the bundle's bit-identical copy when git is not available"""
    try:
        b = subprocess.run(['git', '-C', os.environ.get('MOR_REPO', '/home/user/Mor'), 'show', f'27199f9:mapping/duplicates/{rel}'],
                           check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout
    except Exception:
        b = open(os.path.join(OUT, 'inputs', 'duplicates_27199f9', rel), 'rb').read()
    if rel.endswith('.gz'):
        b = gzip.decompress(b)
    return b.decode('utf-8', errors='replace').split('\n')


SD = blob_lines('raw/strong_defs.tsv.gz')
LABEL_WORDS = {'חוק': ['חוק'], 'אילוץ': ['אילוץ'], 'אסימון': ['אסימון'], 'דטרמיניסטיות': ['דטרמיניסטיות', 'דטרמיניסטית', 'דטרמיניסטי']}
LAB = {'closed': True, 'source': 'raw/strong_defs.tsv.gz (one of the 29 files), rows whose column `string` is the label word',
       'policy': 'אסור להמציא תווית. פריט שלא מתאים מסומן "לא מסווג" ולא מקבל שם חדש. ההגדרות מצוטטות מילה במילה; כשאין ציטוט נכתב "לא נמצא".',
       'labels': [], 'fallback': 'לא מסווג',
       'assignment_rules': {'a': 'המילה (חוק/אילוץ/דטרמיניסט…) פותחת את שם המשמעות',
                            'b': r'המילה פותחת את הטקסט אחרי מזהה ונקודתיים: ^[^:]+:\s*(?:חוק|אילוץ|דטרמיניסט)',
                            'c': 'משמעות של אסימון שמגדירה חוק מפורש "(חוק X …)" מקבלת חוק ולא את ברירת המחדל אסימון',
                            'd': 'אילוץ כמילה שלמה, עם אות שימוש אחת לכל היותר',
                            'computed': 'בדיקת פונקציונליות שהסקריפט הריץ על הקובץ הגולמי (חילוץ דטרמיניסטי) מקבלת דטרמיניסטיות',
                            'default': 'אסימון אם kind=token, אחרת לא מסווג'}}
for lab, words in LABEL_WORDS.items():
    cands = []
    for i, line in enumerate(SD[1:], start=2):
        c = line.split('\t')
        if len(c) > 7 and c[1] in words:
            cands.append({'defined_string': c[1], 'pattern': c[2], 'quote_verbatim': c[4], 'location': c[7] + ':' + c[6],
                          'row_in_strong_defs': f'raw/strong_defs.tsv.gz:{i}'})
    LAB['labels'].append({'label': lab, 'definition_candidates_verbatim': cands or 'לא נמצא',
                          'note': 'לא בחרתי בין המועמדים; כולם מצוטטים מילה במילה.' if cands else 'לא נמצאה שורה מגדירה ב-29 הקבצים.'})
json.dump(LAB, open(os.path.join(OUT, 'LABELS.json'), 'w'), ensure_ascii=False, indent=1)
LABEL_ENUM = ['חוק', 'אילוץ', 'אסימון', 'דטרמיניסטיות', 'לא מסווג']
log('label candidates:', {l['label']: (len(l['definition_candidates_verbatim']) if isinstance(l['definition_candidates_verbatim'], list) else 0) for l in LAB['labels']})

# ====================================================================== bindings (claims -> checks)
# select: ('meaning', meaning_id) | ('statement', regex on the verbatim quote)
# each claim: population (must be explicit in the quote, by token or by dates), check, variant, test on the row, items
fn = lambda r: 'NOT A FUNCTION' in r['verdict']
isf = lambda r: r['verdict'].startswith('FUNCTION ON DATA')
BINDINGS = [
    dict(bid='B01', select=('meaning', 'Z1.law'), claims=[
        dict(pop='POP-ALL', check='C-WEEKDAY', variant='φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)', expect='4557/4557',
             test=lambda r: r['value'] == '4557/4557', items=[1, 12])]),
    dict(bid='B02', select=('meaning', 'D2.weekday_law'), claims=[
        dict(pop='POP-ALL', check='C-WEEKDAY', variant='φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)', expect='4557/4557',
             test=lambda r: r['value'] == '4557/4557', items=[1, 12])]),
    dict(bid='B03', select=('meaning', 'Z2.phi'), claims=[
        dict(pop='POP-ALL', check='C-WEEKDAY', variant='φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)', expect='4557/4557',
             test=lambda r: r['value'] == '4557/4557', items=[1, 12]),
        dict(pop='POP-S11', check='C-WEEKDAY', variant='φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)', expect='1748/1748',
             test=lambda r: r['value'] == '1748/1748', items=[1, 12])]),
    dict(bid='B04', select=('meaning', 'D1.time_law'), claims=[
        dict(pop='POP-ALL', formal='[הגדרה]', items=[1, 12])]),
    dict(bid='B05', select=('meaning', 'match.exact'), quote_rx=r'C_n\+1=f\(C_n,h_n,slot\)', claims=[
        dict(pop='POP-S11', check='C-C-F', variant='C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n',
             expect='92 keys, 62 contradictory', test=lambda r: 'distinct keys=92;' in r['value'] and r['numerator'] == '62', items=[8, 10, 1, 12])]),
    dict(bid='B06', select=('meaning', 'Gam.pairs'), quote_rx=r'כל 1,749 המצבים שונים', claims=[
        dict(pop='POP-S11', check='C-DISTINCT-STATES', variant='s = (x, C)', expect='1749/1749 distinct',
             test=lambda r: r['value'] == '1749/1749', items=[8]),
        dict(pop='POP-S11', check='C-F', variant='s_{n+1} = F(s_n), s = (x, C)', expect='0 contradictions',
             test=lambda r: r['numerator'] == '0' and 'pairs=1748' in r['value'], items=[8, 11])]),
    dict(bid='B07', select=('meaning', 'T1.ident'), quote_rx=r'כל 1,749 המצבים שונים', claims=[
        dict(pop='POP-S11', check='C-F', variant='s_{n+1} = F(s_n), s = (x, C)', expect='no repeated state, so not refutable',
             test=lambda r: 'repeated keys=0' in r['value'], items=[8])]),
    dict(bid='B08', select=('meaning', 'T.table'), quote_rx=r'1,748 זוגות', claims=[
        dict(pop='POP-S11', check='C-F', variant='s_{n+1} = F(s_n), s = (x, C)', expect='1,748 pairs, no state repeats, no contradiction',
             test=lambda r: 'pairs=1748' in r['value'] and 'repeated keys=0' in r['value'], items=[8])]),
    dict(bid='B09', select=('meaning', 'w.weeks'), quote_rx=r'4 מתוך 7 ימי השבוע', claims=[
        dict(pop='POP-S11', check='C-GAP-BY-WEEKDAY', variant='grouped by φ of the earlier record (φ_n)', expect='10 gap values; 4 of 7 weekdays with more than one',
             test=lambda r: 'distinct gap values=10' in r['value'] and r['numerator'] == '4', items=[8])]),
    dict(bid='B10', select=('statement', r'כל פונקציה F\(x_n, C_n, h_n, slot\) מופרכת ב-S3, וכל F\(x_n\) מופרכת ב-S3, ב-S9 וב-S10'), claims=[
        dict(pop='POP-S3', check='C-F', variant='s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1}', expect='refuted (≥1 conflicting key)',
             test=fn, items=[1, 12, 8, 10]),
        dict(pop='POP-S3', check='C-F', variant='x_{n+1} = F(x_n)', expect='refuted', test=fn, items=[11, 8, 10]),
        dict(pop='POP-S9', check='C-F', variant='x_{n+1} = F(x_n)', expect='refuted', test=fn, items=[11, 8, 10]),
        dict(pop='POP-S10', check='C-F', variant='x_{n+1} = F(x_n)', expect='refuted', test=fn, items=[11, 8, 10])]),
    dict(bid='B11', select=('statement', r'N5: ניווט מסדר ראשון על המצב המלא, x_\{t\+1\} = F_s\(x_t\): ב-1981-12-22 וב-1981-12-29'), claims=[
        dict(pop='POP-S3', check='C-1981-DUP', variant='consecutive identical s = (x, C)', expect='1981-12-22 = 1981-12-29 = (4,7,19,28,31,32)+18, then (4,7,12,15,27,29)+21',
             test=lambda r: '(4, 7, 19, 28, 31, 32)+18' in r['value'] and '(4, 7, 12, 15, 27, 29)+21' in r['value'], items=[11, 8, 10])]),
]

MID_PAIRS = collections.defaultdict(list)
for p in PAIRS1:
    MID_PAIRS[p['mid']].append(p)

ENTRIES, CONSUMED_PAIRS, CONSUMED_ST = [], set(), set()


def mkid(*parts):
    return hashlib.sha256('\x00'.join(parts).encode()).hexdigest()[:12]


for b in BINDINGS:
    kind, sel = b['select']
    for c in b['claims']:
        pop = c['pop']
        if kind == 'meaning':
            cands = [p for p in MID_PAIRS[sel] if p['pop'] == pop and (not b.get('quote_rx') or re.search(b['quote_rx'], p['quote']))]
            assert cands, (b['bid'], sel, pop, 'no stage-1 pair of this meaning carries this population (with quote_rx)')
            p0 = cands[0]
            src = dict(quote=p0['quote'], where=p0['where'], corpus=p0['corpus'], tags=p0['tags'])
            items_sig = sorted({int(n) for p in MID_PAIRS[sel] if p['pop'] == pop for n in p['items'].split(',')})
            base = dict(source_kind='curated meaning', meaning_id=sel, statement_id='', string=p0['string'], kind=p0['kind'],
                        meaning_verbatim=p0['meaning'], label=p0['label'], label_rule=p0['label_rule'])
            for p in MID_PAIRS[sel]:
                if p['pop'] == pop:
                    CONSUMED_PAIRS.add(p['pair_id'])
        else:
            cc = [s for s in STMTS if re.search(sel, s['quote_verbatim'])]
            assert cc, (b['bid'], 'statement regex not found in layer B')
            s0 = cc[0]
            src = dict(quote=s0['quote_verbatim'], where=s0['first_row_in_29'], corpus=s0['first_corpus_location'],
                       tags=s0['status_tags_in_text'])
            items_sig = sorted({int(n) for s in cc for n in s['formula_items'].split(',')})
            base = dict(source_kind='layer-B statement', meaning_id='', statement_id=';'.join(s['statement_id'] for s in cc), string='', kind='',
                        meaning_verbatim='', label='לא מסווג', label_rule='default (layer-B statement: no meaning name)')
            for s in cc:
                CONSUMED_ST.add(s['statement_id'])
        q = src['quote']
        # population tokens are recomputed from the quote with the same rules as stage 1 (common.pops_in)
        tokpops = set(pops_in(q))
        datepops = set(pops_from_dates(q))
        assert pop in tokpops or pop in datepops, (b['bid'], pop, 'population not explicit in the quote', tokpops, datepops)
        e = dict(base)
        e.update(items_found_by_signature=items_sig)
        e.update(binding=b['bid'], population=pop, population_n=POPN[pop],
                 population_source='token in quote' if pop in tokpops else 'record dates in quote, regime looked up in the raw file',
                 claim_quote_verbatim=q, quote_where_in_29=src['where'], corpus_location=src['corpus'],
                 status_tags_in_quote=src['tags'] or 'לא נמצא')
        if 'formal' in c:
            assert c['formal'] in q, (b['bid'], 'formal tag not in quote')
            e.update(basis='formal', basis_tag=c['formal'], formal_source=dict(file_in_29=src['where'].rsplit(':', 1)[0],
                     line=int(src['where'].rsplit(':', 1)[1]), tag_verbatim=c['formal']),
                     computational_source=None, check='', variant='', expected='', computed_value='', verdict=c['formal'],
                     items=c['items'])
            e['merge_key'] = mkid(e['meaning_id'] or e['statement_id'], pop, 'formal', c['formal'])
        else:
            r = VER[(c['check'], c['variant'], pop)]
            ok = c['test'](r)
            e.update(basis='computed', basis_tag='[מחושב]', formal_source=None,
                     computational_source=dict(script='scripts/02_verify.py', output_file='raw/verification.tsv', locator=f"line {r['_line']}",
                                               row_key=f"{c['check']} | {c['variant']} | {pop}"),
                     check=c['check'], variant=c['variant'], expected=c['expect'], computed_value=r['value'], verdict=r['verdict'],
                     reproduced='yes' if ok else 'NO', items=c['items'])
            e['merge_key'] = mkid(e['meaning_id'] or e['statement_id'], pop, c['check'], c['variant'])
        e['entry_id'] = 'TR-' + e['merge_key']
        ENTRIES.append(e)
log('bound claims:', len(ENTRIES), '; reproduced:', sum(1 for e in ENTRIES if e.get('reproduced', 'yes') == 'yes'))
for e in ENTRIES:
    e['claim_type'] = 'corpus claim'

# ====================================================================== deterministic extraction (computed facts)
# Every functionality test of 02_verify.py, per population. These are code results, not corpus claims; the claim
# column holds the test as the script words it. Label: דטרמיניסטיות (rule "computed").
DET_CHECKS = {
    ('C-F', 'x_{n+1} = F(x_n)'): ([11, 8], [10]),
    ('C-F', 's_{n+1} = F(s_n), s = (x, C)'): ([11, 8], [10]),
    ('C-F', 's_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n'): ([1, 12, 9, 8], [10]),
    ('C-F', 's_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1})'): ([1, 12, 9, 8], [10]),
    ('C-F', 's_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1}'): ([1, 12, 9, 8], [10]),
    ('C-C-F', 'C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n'): ([1, 12, 8], [10]),
    ('C-C-F', 'C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1}'): ([1, 12, 8], [10]),
    # the exact shape of items 4-6 needs Δ(s_t): the entry carries 4, 5, 6 only where Δ IS a function of φ_n on the data
    ('C-DELTA-OF-STATE', 'Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t))'): ([8], [10], [4, 5, 6]),
}
for (chk, var), spec in DET_CHECKS.items():
    items_base, items_if_not_function = spec[0], spec[1]
    items_if_function = spec[2] if len(spec) > 2 else []
    for pop in POPN:
        r = VER[(chk, var, pop)]
        notf = 'NOT A FUNCTION' in r['verdict']
        items = sorted(set(items_base) | (set(items_if_not_function) if notf else set(items_if_function)))
        mk = mkid('computation', pop, chk, var)
        ENTRIES.append(dict(claim_type='deterministic extraction (computed)', source_kind='computation on the raw file', meaning_id='', statement_id='',
                            string='', kind='', meaning_verbatim='', label='דטרמיניסטיות', label_rule='computed',
                            items_found_by_signature=[], binding='DET', population=pop, population_n=POPN[pop],
                            population_source='computed predicate (POPULATIONS.json)',
                            claim_quote_verbatim='', test_wording_of_script=var, quote_where_in_29='', corpus_location='',
                            status_tags_in_quote='', basis='computed', basis_tag='[מחושב]', formal_source=None,
                            computational_source=dict(script='scripts/02_verify.py', output_file='raw/verification.tsv',
                                                      locator=f"line {r['_line']}", row_key=f'{chk} | {var} | {pop}'),
                            check=chk, variant=var, expected='(no corpus number; computed fact)', computed_value=r['value'],
                            verdict=r['verdict'], reproduced='n/a', items=items, merge_key=mk, entry_id='TR-' + mk,
                            detail=r['detail']))
log('entries after deterministic extraction:', len(ENTRIES))

# merge rule: bit-identical merge_key only; a second entry with the same key and a different value is a real contradiction
seen = {}
CONTRA = []
for e in ENTRIES:
    k = e['merge_key']
    if k in seen and (seen[k]['computed_value'], seen[k]['verdict']) != (e['computed_value'], e['verdict']):
        CONTRA.append((seen[k]['entry_id'], e['entry_id']))
    seen.setdefault(k, e)
assert len(seen) == len(ENTRIES), 'duplicate merge_key'
log('real contradictions (same merge_key, different value):', len(CONTRA))

# ====================================================================== buckets (N in = N out)
def where_pop(p):
    if p in MAIN_POPS:
        return 'MAIN'
    if p in SEP_POPS:
        return 'SEPARATE'
    if p.startswith('OTHER:'):
        return 'OTHER_POPULATION'
    return 'UNSCOPED'


for e in ENTRIES:
    ok = e['basis'] == 'formal' or e.get('reproduced') in ('yes', 'n/a')
    e['bucket'] = (where_pop(e['population']) if ok else 'CHECKED_NOT_REPRODUCED')
BUCKET_ROWS = []   # every stage-1 pair and every layer-B statement ends in exactly one bucket
for p in PAIRS1:
    if p['pair_id'] in CONSUMED_PAIRS:
        b = 'BOUND -> ' + ','.join(sorted({e['entry_id'] for e in ENTRIES if e['meaning_id'] == p['mid'] and e['population'] == p['pop']}))
    elif p['pop'] == 'לא נמצא':
        b = 'UNSCOPED'
    elif p['pop'].startswith('OTHER:'):
        b = 'OTHER_POPULATION (found, not verified)'
    else:
        b = 'FOUND_NOT_VERIFIED (' + where_pop(p['pop']) + ')'
    BUCKET_ROWS.append(['A', p['pair_id'], p['items'], p['mid'], p['pop'], p['label'], b, p['where'], p['quote']])
for s in STMTS:
    if s['statement_id'] in CONSUMED_ST:
        b = 'BOUND -> ' + ','.join(sorted({e['entry_id'] for e in ENTRIES if s['statement_id'] in e['statement_id'].split(';')}))
    elif s['populations_in_text'] == 'לא נמצא':
        b = 'UNSCOPED'
    else:
        b = 'FOUND_NOT_VERIFIED (' + ';'.join(sorted({where_pop(x) for x in s['populations_in_text'].split(';')})) + ')'
    BUCKET_ROWS.append(['B', s['statement_id'], s['formula_items'], s['meaning_ids'], s['populations_in_text'], '', b, s['first_row_in_29'], s['quote_verbatim']])
with open(os.path.join(OUT, 'ACCOUNTING.tsv'), 'w', newline='') as fo:
    w = csv.writer(fo, delimiter='\t', lineterminator='\n')
    w.writerow(['layer', 'id', 'formula_items', 'meaning_id', 'populations', 'label', 'bucket', 'first_row_in_29', 'quote_verbatim'])
    w.writerows(BUCKET_ROWS)
bc = collections.Counter(r[6].split(' ')[0] for r in BUCKET_ROWS)
log('accounting: in =', len(PAIRS1) + len(STMTS), '; out =', len(BUCKET_ROWS), dict(bc))

# ====================================================================== inventory of the 14 items
INV = []
for it in F14['items']:
    n = it['n']
    nA = sum(1 for p in PAIRS1 if str(n) in p['items'].split(','))
    nB = sum(1 for s in STMTS if str(n) in s['formula_items'].split(','))
    main_claim = [e for e in ENTRIES if n in e['items'] and e['bucket'] == 'MAIN' and e['claim_type'] == 'corpus claim']
    main_det = [e for e in ENTRIES if n in e['items'] and e['bucket'] == 'MAIN' and e['claim_type'] != 'corpus claim']
    sep = [e for e in ENTRIES if n in e['items'] and e['bucket'] == 'SEPARATE']
    code = sum(1 for s in STMTS if str(n) in s['formula_items'].split(',') and re.search(r'np\.|\bint\(|\bdef |\breturn\b|\[:|\)\)', s['quote_verbatim']))
    if nA + nB == 0:
        status, why = 'לא נכלל', 'לא נמצא: אף שורה ב-29 הקבצים לא תואמת את החתימות של הפריט (INPUT_FORMULAS.json)'
    elif main_claim or main_det:
        status = 'נכלל'
        why = f'{len(main_claim)} טענות מהקורפוס שאומתו ו-{len(main_det)} תוצאות חילוץ דטרמיניסטי, באוכלוסיות של המסמך הראשי'
    elif sep:
        status, why = 'לא נכלל במסמך הראשי', f'אומת רק באוכלוסיות של הדוח הנפרד ({len(sep)} רשומות)'
    else:
        status, why = 'לא נכלל', (f'נמצא ({nA} זוגות בשכבה A, {nB} היגדים בשכבה B) ולא אומת: אין בדיקה חישובית או תג [הגדרה]/[נקבע] באוכלוסייה מפורשת'
                                  + (f'; {code} מתוך {nB} ההיגדים הם שורות קוד' if code else ''))
    if n in (4, 5, 6):
        r = [e for e in ENTRIES if e['check'] == 'C-DELTA-OF-STATE' and e['population'] in MAIN_POPS]
        holds = [e['population'] for e in r if e['verdict'].startswith('FUNCTION ON DATA')]
        why += ('; הצורה המדויקת Δ(s_t) (התוספת פונקציה של המצב בלבד, בדיקה C-DELTA-OF-STATE): ' +
                ('לא מתקיימת באף אוכלוסייה של המסמך הראשי' if not holds else 'מתקיימת רק ב-' + ', '.join(
                    f"{e['population']} ({e['computed_value']})" for e in r if e['population'] in holds) +
                 ', כלומר יום שבוע אחד ומרווח אחד: Δ קבוע ו-φ קבוע; בכל אוכלוסייה אחרת של המסמך הראשי Δ אינו פונקציה של φ_n') +
                '. חוקי היום בשבוע (Z1, D2, Z2, K = 7) אומתו בצורה s_{t+1} = (s_t + u_t) mod 7 עם קלט חיצוני u_t = t_{n+1} − t_n, '
                'ולכן הם נרשמו תחת פריטים 1 ו-12, ולא כמופע של הפריט הזה')
    INV.append(dict(n=n, text=it['text'], key=it['key'][:12], same_key_as=it['same_key_as'], layerA_pairs=nA, layerB_statements=nB,
                    main_corpus_claims=[e['entry_id'] for e in main_claim], main_computed=len(main_det),
                    separate_report_entries=len(sep), status=status, why=why))
with open(os.path.join(OUT, 'INVENTORY_14.tsv'), 'w', newline='') as fo:
    w = csv.writer(fo, delimiter='\t', lineterminator='\n')
    w.writerow(['n', 'text_verbatim', 'key', 'same_key_as', 'layerA_pairs', 'layerB_statements', 'main_corpus_claims', 'main_computed_entries',
                'separate_report_entries', 'status', 'why'])
    for i in INV:
        w.writerow([i['n'], i['text'], i['key'], ','.join(map(str, i['same_key_as'])), i['layerA_pairs'], i['layerB_statements'],
                    ';'.join(i['main_corpus_claims']), i['main_computed'], i['separate_report_entries'], i['status'], i['why']])

# ====================================================================== TRUTH.json, per-population files
built = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
TRUTH = dict(schema='SCHEMA.json', built=built, source_commit='27199f9', source_files=29,
             raw_file='mapping/decisions/input_from_raw_S.csv', populations=POPD['populations'], items=INV,
             entries=ENTRIES, real_contradictions=CONTRA,
             accounting=dict(n_in=len(PAIRS1) + len(STMTS), n_out=len(BUCKET_ROWS), buckets=dict(bc)))
json.dump(TRUTH, open(os.path.join(OUT, 'TRUTH.json'), 'w'), ensure_ascii=False, indent=1, default=str)
COLS = ['entry_id', 'population', 'population_n', 'claim_type', 'label', 'label_rule', 'items', 'meaning_id', 'statement_id', 'basis', 'basis_tag',
        'check', 'variant', 'expected', 'computed_value', 'verdict', 'reproduced', 'bucket', 'quote_where_in_29', 'claim_quote_verbatim']
for pop in list(POPN) + ['UNSCOPED']:
    rows = [e for e in ENTRIES if e['population'] == pop]
    with open(os.path.join(BYP, f'{pop}.tsv'), 'w', newline='') as fo:
        w = csv.writer(fo, delimiter='\t', lineterminator='\n')
        w.writerow(COLS)
        for e in rows:
            w.writerow([','.join(map(str, e[c])) if isinstance(e.get(c), list) else e.get(c, '') for c in COLS])

# ====================================================================== SCHEMA.json
SCHEMA = dict(
    schema_version='formulas14-v1', source_commit='27199f9', source_files_count=29,
    label_enum=LABEL_ENUM, label_fallback='לא מסווג',
    required_item_ids=[it['n'] for it in F14['items']], item_keys={str(it['n']): it['key'] for it in F14['items']},
    population_enum=list(POPN), population_n={p: POPN[p] for p in POPN}, main_document_populations=MAIN_POPS,
    separate_report_populations=SEP_POPS,
    bucket_enum=['MAIN', 'SEPARATE', 'OTHER_POPULATION', 'UNSCOPED', 'CHECKED_NOT_REPRODUCED'],
    basis_enum=['computed', 'formal'],
    formal_tags_accepted=['[הגדרה]', '[נקבע]'],
    entry_required_fields=['entry_id', 'merge_key', 'claim_type', 'label', 'label_rule', 'population', 'population_n', 'items', 'basis',
                           'basis_tag', 'computed_value', 'verdict', 'bucket'],
    rules={
        'computed': 'basis = computed ⇒ computational_source = {script, output_file, locator} is required; the checker opens output_file, '
                    'goes to the locator line and requires its (check, variant, population, value, verdict) to equal the entry',
        'formal': 'basis = formal ⇒ formal_source = {file_in_29, line, tag_verbatim} is required, tag ∈ formal_tags_accepted, and the quote '
                  'must be byte-identical to the text at that line of that file at commit 27199f9 (or contained in its quote column); no script is required '
                  '(D1.time_law, D1.dyn, M1.law, M3.law, M4.law, A1.reset are of this kind when their quote carries the tag)',
        'label': 'label ∈ label_enum; anything else is rejected',
        'population': 'population ∈ population_enum and population_n equals POPULATIONS.json; MAIN entries only in main_document_populations',
        'items': 'every required item id has exactly one inventory row with status and why',
        'merge': 'two entries share a merge_key only if bit-identical; same merge_key with a different value = contradiction = reject',
        'accounting': 'n_in (stage-1 pairs + layer-B statements) = n_out (rows of ACCOUNTING.tsv), each in exactly one bucket',
    })
json.dump(SCHEMA, open(os.path.join(OUT, 'SCHEMA.json'), 'w'), ensure_ascii=False, indent=1)
open(os.path.join(RAW, 'build_log.txt'), 'w').write('\n'.join(LOG) + '\n')
