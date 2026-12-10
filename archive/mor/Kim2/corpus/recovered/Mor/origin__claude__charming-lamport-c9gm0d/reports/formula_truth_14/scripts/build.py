#!/usr/bin/env python3
"""formula_truth_14 / build.py — single truth document for the 14 formulas, per population.

Run:  python3 -I scripts/build.py      (from reports/formula_truth_14; paths are relative to this script)

Inputs (read-only, all under ../inputs, sha256 logged):
  truth_v2_all.zip        output of the previous independent agent, built from the 29 files of
                          mapping/duplicates/ at commit 27199f9 (manifest: truth_v2/raw/files29.tsv). Read in place with zipfile.
  input_from_raw_S.csv    raw records with 'segment' (git blob ebc2f0d3, Mor commit 7db82ae:mapping/decisions/)
  jspreadsheet.xlsx       raw xlsx (git blob cd3e22b4)
  06_LAWS_DEFINITIONS_S.md   regime table, definition 3.2 (git blob a565641e)
  formal/SYSTEM_MAP_FORMAL.md, formal/angel33_package.zip   local copies used to re-read formal ([נקבע]/[הגדרה]) quotes
  scripts/formulas.json   the 14 formulas, search patterns, test→formula structural links

Nothing outside ../out is written. No input is modified.
"""
import csv, collections, datetime as dt, hashlib, io, itertools, json, os, re, subprocess, sys, zipfile
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
INP = os.path.join(ROOT, 'inputs')
OUT = os.path.join(ROOT, 'out')
REPO = os.path.normpath(os.path.join(ROOT, '..', '..'))
csv.field_size_limit(10 ** 9)
LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a)
    LOG.append(s)
    print(s)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def wtsv(name, rows, cols):
    p = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter='\t', lineterminator='\n', extrasaction='ignore')
        w.writeheader()
        for r in rows:
            w.writerow({k: (json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v) for k, v in r.items()})
    return p


# =============================================================== 0. inputs + availability of the 29 files
INPUTS = {}
for fn in ['truth_v2_all.zip', 'input_from_raw_S.csv', 'jspreadsheet.xlsx', '06_LAWS_DEFINITIONS_S.md',
           'formal/SYSTEM_MAP_FORMAL.md', 'formal/angel33_package.zip']:
    b = open(os.path.join(INP, fn), 'rb').read()
    INPUTS[fn] = dict(sha256=sha(b), bytes=len(b))
    log('input', fn, INPUTS[fn])
CFG = json.load(open(os.path.join(HERE, 'formulas.json'), encoding='utf-8'))
INPUTS['scripts/formulas.json'] = dict(sha256=sha(open(os.path.join(HERE, 'formulas.json'), 'rb').read()))

Z = zipfile.ZipFile(os.path.join(INP, 'truth_v2_all.zip'))


def zread(name):
    return Z.read('truth_v2/' + name)


def ztsv(name):
    return list(csv.DictReader(io.StringIO(zread(name).decode('utf-8')), delimiter='\t'))


FILES29 = ztsv('raw/files29.tsv')
assert len(FILES29) == 29, len(FILES29)


def git_type(obj):
    r = subprocess.run(['git', '-C', REPO, 'cat-file', '-t', obj], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return r.stdout.decode().strip() if r.returncode == 0 else 'לא נמצא'


avail = [dict(n=0, path='commit 27199f9', object='27199f9', in_local_git=git_type('27199f9'),
              note='commit המקור שצוין בבקשה')]
for r in FILES29:
    avail.append(dict(n=r['n'], path='mapping/duplicates/' + r['path'], object=r['blob'], in_local_git=git_type(r['blob']),
                      note=f"sha256={r['sha256_of_blob']}; bytes={r['bytes']}; מקור הרשומה: truth_v2/raw/files29.tsv"))
wtsv('00_AVAILABILITY_29.tsv', avail, ['n', 'path', 'object', 'in_local_git', 'note'])
n_avail = sum(1 for a in avail if a['in_local_git'] != 'לא נמצא')
log('29 files + commit available in local git:', n_avail, 'of', len(avail))

# =============================================================== 1. populations from the raw file
raw_b = open(os.path.join(INP, 'input_from_raw_S.csv'), 'rb').read()
RAW = list(csv.DictReader(io.StringIO(raw_b.decode('utf-8'))))
T06 = open(os.path.join(INP, '06_LAWS_DEFINITIONS_S.md'), encoding='utf-8').read().splitlines()
TAB = []
for i, ln in enumerate(T06):
    m = re.match(r'^\| (S\d+) \| (\d{4}-\d\d-\d\d) \| (\d{4}-\d\d-\d\d) \| ([\d,]+) \| (\d+) \| (\d+) \| [^|]+ \| ([^|]+) \| (.+) \|$', ln)
    if m:
        TAB.append(dict(seg=m.group(1), frm=m.group(2), to=m.group(3), n_stated=int(m.group(4).replace(',', '')),
                        N_A=int(m.group(5)), K=int(m.group(6)), slots=m.group(7).strip(), M4=m.group(8).strip(), line=i + 1))
assert [t['seg'] for t in TAB] == [f'S{k}' for k in range(1, 12)], [t['seg'] for t in TAB]
TABS = {t['seg']: t for t in TAB}

import warnings
warnings.filterwarnings('ignore')
import openpyxl
ws = openpyxl.load_workbook(os.path.join(INP, 'jspreadsheet.xlsx'), read_only=True, data_only=True).worksheets[0]
xr = list(ws.iter_rows(values_only=True))
hdr = [str(h).strip() if h is not None else '' for h in xr[0]]
cols = ('Q', 'W', 'E', 'R', 'T', 'y', 'Abc')
ix = {c: hdr.index(c) for c in cols}
iid, idate = hdr.index('מספר מזהה'), hdr.index('תאריך')
XL = collections.defaultdict(list)
for r in xr[1:]:
    if r[ix['Q']] is None:
        continue
    d = r[idate]
    if isinstance(d, str):
        dd, mm, yy = d.strip().split('/')
        d = dt.date(int(yy), int(mm), int(dd))
    elif isinstance(d, dt.datetime):
        d = d.date()
    XL[int(r[iid])].append((d.isoformat(),) + tuple(int(r[ix[c]]) for c in cols))
xl_mis = [z['id'] for z in RAW if (z['date'],) + tuple(int(z[c]) for c in cols) not in XL.get(int(z['id']), [])]
seg_mis = []
for z in RAW:
    hit = [t for t in TAB if t['frm'] <= z['date'] <= t['to']]
    if len(hit) != 1 or hit[0]['seg'] != z['segment'] or hit[0]['N_A'] != int(z['N_A']) or hit[0]['K'] != int(z['K']):
        seg_mis.append(z['id'])
log('raw rows', len(RAW), '; rows not equal to an xlsx row:', len(xl_mis), '; rows whose segment/N_A/K differ from 06 §3.2 date table:', len(seg_mis))

SUB = '₁₂₃₄₅₆'


def m4_own(seg, x, C):
    t = TABS[seg]['M4']
    m = re.search('C ≤ x([' + SUB + '])', t)
    if m:
        return C <= x[SUB.index(m.group(1))]
    if t.startswith('C ∉ x'):
        return C not in x
    raise ValueError(t)


D = []
for z in RAW:
    raw = [int(z[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')]
    x = sorted(raw)
    C, K, NA = int(z['Abc']), int(z['K']), int(z['N_A'])
    rank = sum(comb(x[k] - 1, k + 1) for k in range(6))
    d = dt.date.fromisoformat(z['date'])
    D.append(dict(id=z['id'], date=z['date'], d=d, seg=z['segment'], raw=raw, x=x, C=C, K=K, NA=NA, rank=rank,
                  z=K * rank + (C - 1), wd=d.weekday(), m4=m4_own(z['segment'], x, C)))
SEGS = [t['seg'] for t in TAB]
POP = collections.OrderedDict()
POP['POP-ALL'] = dict(kind='main', predicate='כל השורות של input_from_raw_S.csv (משטרים S1..S11)', rows=D)
for s in SEGS:
    t = TABS[s]
    POP['POP-' + s] = dict(kind='main', predicate=f"segment == {s} (תאריך ב-[{t['frm']}, {t['to']}], N_A={t['N_A']}, K={t['K']}; 06 §3.2 שורה {t['line']})",
                           rows=[r for r in D if r['seg'] == s])
POP['POP-Z1966'] = dict(kind='separate', predicate='z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558',
                        rows=[r for r in D if r['z'] % 7 == r['C'] - 1])
POP['GRP-S9-S7-S2'] = dict(kind='separate', predicate='segment ∈ {S9, S7, S2}', rows=[r for r in D if r['seg'] in ('S9', 'S7', 'S2')])
for p in POP.values():
    p['n'] = len(p['rows'])
TV2_POPS = json.loads(zread('POPULATIONS.json'))
poprows = []
for pid, p in POP.items():
    tv = TV2_POPS.get(pid, {}) if isinstance(TV2_POPS, dict) else {}
    tvn = tv.get('n') if isinstance(tv, dict) else None
    if tvn is None and isinstance(TV2_POPS, dict):
        for v in TV2_POPS.values():
            if isinstance(v, dict) and pid in v and isinstance(v[pid], dict):
                tvn = v[pid].get('n')
    poprows.append(dict(population=pid, kind=p['kind'], predicate=p['predicate'], n_recomputed=p['n'],
                        n_truth_v2=tvn if tvn is not None else 'לא נמצא', n_06_table=TABS[pid[4:]]['n_stated'] if pid[4:] in TABS else '—',
                        equal=('כן' if tvn == p['n'] else 'לא') if tvn is not None else 'לא נמצא'))
wtsv('01_POPULATIONS.tsv', poprows, ['population', 'kind', 'predicate', 'n_recomputed', 'n_truth_v2', 'n_06_table', 'equal'])
assert POP['POP-ALL']['n'] == 4558 and POP['POP-S11']['n'] == 1749 and POP['POP-Z1966']['n'] == 1966
assert sum(POP['POP-' + s]['n'] for s in SEGS) == 4558
subs = [c for r in range(1, 12) for c in itertools.combinations(SEGS, r) if sum(POP['POP-' + s]['n'] for s in c) == 1966]
z1966_by_seg = collections.Counter(r['seg'] for r in POP['POP-Z1966']['rows'])
log('populations:', {k: v['n'] for k, v in POP.items()})
log('unions of whole regimes with exactly 1,966 records:', len(subs), '; Z1966 by regime:', dict(z1966_by_seg))

# =============================================================== 2. the 14 formulas (input inventory)
F = CFG['formulas']
assert [f['id'] for f in F] == [f'F{k:02d}' for k in range(1, 15)]
by_text = collections.defaultdict(list)
for f in F:
    f['key_sha256'] = sha(f['latex'].encode('utf-8'))
    by_text[f['key_sha256']].append(f['id'])
frows = []
for f in F:
    same = [g for g in by_text[f['key_sha256']] if g != f['id']]
    frows.append(dict(formula_id=f['id'], latex_verbatim=f['latex'], key_sha256=f['key_sha256'],
                      bit_identical_to=';'.join(same) or '—', n_patterns=len(f['patterns']), patterns=f['patterns']))
wtsv('02_FORMULAS_IN.tsv', frows, ['formula_id', 'latex_verbatim', 'key_sha256', 'bit_identical_to', 'n_patterns', 'patterns'])
log('formulas in:', len(F), '; bit-identical groups:', [v for v in by_text.values() if len(v) > 1])

# =============================================================== 3. stage 1 — "found" in the truth_v2 inventory (29-file derived)
INV = ztsv('INVENTORY.tsv')
MP = {r['meaning_row_id']: r for r in ztsv('MEANING_POPULATION_PAIRS.tsv')}
LABELS = json.loads(zread('LABELS.json'))
SCHEMA_V2 = json.loads(zread('SCHEMA.json'))
LABEL_ENUM = SCHEMA_V2['label_enum']
assert LABEL_ENUM == ['חוק', 'אילוץ', 'אסימון', 'דטרמיניסטיות', 'לא מסווג'], LABEL_ENUM
RX_PREFIX = re.compile(r'^[^:]+:\s*(?:חוק|אילוץ|דטרמיניסטי)')
RX_LAW_EXPLICIT = re.compile(r'(?:^|[\s(":])(חוק|אילוץ)\s+[A-Za-zΑ-ω]\w*')


def meaning_name(item):
    parts = item.split(' :: ')
    return parts[2] if len(parts) >= 3 else item


def resolve_label(r):
    """closed dictionary only. corpus label first; חוק/אילוץ get priority over the default אסימון (only אסימון, not
    לא מסווג) when the meaning line itself names an explicit law/constraint (rule from LABEL_RULES alignment)."""
    lab = r['label']
    labs = [x.strip() for x in lab.split('|')] if '|' in lab else [lab]
    assert all(x in LABEL_ENUM for x in labs), (r['id'], lab)
    name = meaning_name(r['item'])
    rule = []
    m1 = RX_PREFIX.search(name)
    m2 = RX_LAW_EXPLICIT.search(name)
    hit = None
    if m1:
        rule.append('prefix-rule: ' + m1.group(0))
        hit = 'חוק' if 'חוק' in m1.group(0) else ('אילוץ' if 'אילוץ' in m1.group(0) else 'דטרמיניסטיות')
    elif m2:
        rule.append('explicit-law: ' + m2.group(0).strip())
        hit = m2.group(1)
    if hit and hit in labs:
        return hit, ';'.join(rule) + ' (תואם לתווית הקורפוס)'
    if hit and labs == ['אסימון'] and hit in ('חוק', 'אילוץ'):
        return hit, ';'.join(rule) + f' (עדיפות על "{lab}")'
    return (labs[0] if len(labs) == 1 else lab), (';'.join(rule) + ' (לא שונה)') if rule else 'תווית הקורפוס כמות שהיא'


FOUND = []
for f in F:
    rxs = [re.compile(p, re.I) for p in f['patterns']]
    for r in INV:
        if r['section'] != 'MEA':
            continue
        fld, pat, snip = None, None, ''
        for rx in rxs:
            m = rx.search(meaning_name(r['item']))
            if m:
                fld, pat, snip = 'item', rx.pattern, meaning_name(r['item'])[max(0, m.start() - 50):m.end() + 40]
                break
        if not fld:
            for rx in rxs:
                m = rx.search(r['verbatim_quote'] or '')
                if m:
                    q = r['verbatim_quote']
                    fld, pat, snip = 'verbatim_quote', rx.pattern, q[max(0, m.start() - 60):m.end() + 40].replace('\n', ' ')
                    break
        if fld:
            lab_res, rule = resolve_label(r)
            mp = MP.get(r['id'], {})
            FOUND.append(dict(formula_id=f['id'], id=r['id'], label_corpus=r['label'], label_resolved=lab_res, label_rule=rule,
                              population_inventory=r['population'], population_mp=mp.get('population', 'לא נמצא'),
                              matched_field=fld, matched_pattern=pat, matched_snippet=snip, item_verbatim=r['item'],
                              location_in_29=r['location'], stage='נמצא (שלב 1)'))
# determinism label definition (LABELS.json) is attached to F08 as found text
for L in LABELS['labels']:
    if L['label'] == 'דטרמיניסטיות' and isinstance(L['definition_candidates_in_repo_corpus_verbatim'], list):
        for c in L['definition_candidates_in_repo_corpus_verbatim']:
            FOUND.append(dict(formula_id='F08', id='LBL:דטרמיניסטיות', label_corpus='דטרמיניסטיות', label_resolved='דטרמיניסטיות',
                              label_rule='הגדרת התווית במילון הסגור (LABELS.json)', population_inventory='לא נמצא', population_mp='לא נמצא',
                              matched_field='LABELS.json', matched_pattern='label == דטרמיניסטיות', matched_snippet=c['quote_verbatim'][:160], item_verbatim=c['quote_verbatim'],
                              location_in_29=c['row_in_strong_defs'] + ' ← ' + c['first_location'], stage='נמצא (שלב 1)'))
FCOLS = ['formula_id', 'id', 'label_corpus', 'label_resolved', 'label_rule', 'population_inventory', 'population_mp', 'matched_field',
         'matched_pattern', 'matched_snippet', 'item_verbatim', 'location_in_29', 'stage']
wtsv('03_FOUND_STAGE1.tsv', FOUND, FCOLS)
log('stage-1 matches:', len(FOUND), dict(collections.Counter(r['formula_id'] for r in FOUND)))
overrides = [r for r in FOUND if 'עדיפות' in r['label_rule']]
log('label priority overrides (אסימון/לא מסווג → חוק/אילוץ):', len(overrides), sorted({r['id'] for r in overrides}))
LABEL_RULE_ALL = []
for r in INV:
    if r['section'] == 'MEA':
        lr, rule = resolve_label(r)
        LABEL_RULE_ALL.append(dict(id=r['id'], label_corpus=r['label'], label_resolved=lr, label_rule=rule, item=r['item']))
wtsv('03b_LABEL_RULE_ALL_MEA.tsv', LABEL_RULE_ALL, ['id', 'label_corpus', 'label_resolved', 'label_rule', 'item'])
ovr_all = [r for r in LABEL_RULE_ALL if r['label_corpus'] != r['label_resolved']]
log('label rule over all', len(LABEL_RULE_ALL), 'MEA rows: changed', len(ovr_all), [(r['id'], r['label_corpus'], r['label_resolved']) for r in ovr_all][:20])


# =============================================================== 4. recompute every per-population test on the raw data
def pairs(rows, within_seg):
    P = list(zip(rows, rows[1:]))
    return [(a, b) for a, b in P if a['seg'] == b['seg']] if within_seg else P


DAY = ['שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת', 'ראשון']


def t_weekday_eq(rows):
    P = pairs(rows, False)
    return sum(1 for a, b in P if (b['wd'] - a['wd'] - (b['d'] - a['d']).days) % 7 == 0), len(P)


def t_h_ge_2(rows):
    P = pairs(rows, False)
    return sum(1 for a, b in P if (b['d'] - a['d']).days >= 2), len(P)


def t_z_mod7(rows):
    return sum(1 for r in rows if r['z'] % 7 == r['C'] - 1), len(rows)


def t_dz_dC(rows):
    P = pairs(rows, True)
    return sum(1 for a, b in P if (b['z'] - a['z'] - (b['C'] - a['C'])) % 7 == 0), len(P)


def t_raw_increasing(rows):
    return sum(1 for r in rows if all(r['raw'][k] < r['raw'][k + 1] for k in range(5))), len(rows)


def t_mean_chain(rows):
    m = [sum(r['raw'][k] for r in rows) / len(rows) for k in range(6)]
    return int(all(m[k] < m[k + 1] for k in range(5))), 1


def t_cdf_chain(rows):
    vmax = max(r['NA'] for r in rows)
    bad = 0
    for k in range(5):
        for v in range(1, vmax + 1):
            if sum(1 for r in rows if r['raw'][k] <= v) < sum(1 for r in rows if r['raw'][k + 1] <= v):
                bad += 1
    return 5 * vmax - bad, 5 * vmax


def t_M1_range(rows):
    return sum(1 for r in rows if all(k + 1 <= r['x'][k] <= r['NA'] - 6 + k + 1 for k in range(6))), len(rows)


def t_M3_C_range(rows):
    return sum(1 for r in rows if 1 <= r['C'] <= r['K']), len(rows)


def t_M4_C_notin_x(rows):
    return sum(1 for r in rows if r['C'] not in r['x']), len(rows)


def t_M4_C_le_x4(rows):
    return sum(1 for r in rows if r['C'] <= r['x'][3]), len(rows)


def t_M4_own(rows):
    return sum(1 for r in rows if r['m4']), len(rows)


def t_slack_sum(rows):
    return sum(1 for r in rows if (r['x'][0] - 1) + sum(r['x'][k + 1] - r['x'][k] - 1 for k in range(5)) + (r['NA'] - r['x'][5]) == r['NA'] - 6), len(rows)


def t_Z2_slots(rows):
    return sum(1 for r in rows if r['wd'] in ({1} if int(r['seg'][1:]) <= 7 else {1, 5})), len(rows)


TESTS = {k[2:]: v for k, v in globals().items() if k.startswith('t_') and callable(v)}
PPT = ztsv('raw/per_population_tests.tsv')
REC = []
for r in PPT:
    hold, n = TESTS[r['test']](POP[r['population']]['rows'])
    REC.append(dict(pair_id=r['pair_id'], test=r['test'], claim=r['claim'], population=r['population'],
                    population_n=POP[r['population']]['n'], hold_truth_v2=int(r['hold']), n_truth_v2=int(r['n']),
                    hold_recomputed=hold, n_recomputed=n, equal='כן' if (hold, n) == (int(r['hold']), int(r['n'])) else 'לא',
                    full='כן' if hold == n else 'לא', verdict_truth_v2=r['verdict'], detail_truth_v2=r['detail'],
                    merge_key_truth_v2=r['merge_key'], sm_object=r['sm_object'], sm_encoding=r['sm_encoding'], sm_norm=r['sm_norm'],
                    sm_population=r['sm_population'], sm_convention=r['sm_convention']))
RCOLS = list(REC[0])
wtsv('04_TESTS_RECOMPUTED.tsv', REC, RCOLS)
n_eq = sum(1 for r in REC if r['equal'] == 'כן')
log('tests recomputed from raw:', len(REC), '; equal to truth_v2:', n_eq, '; differing:', [(r['test'], r['population']) for r in REC if r['equal'] != 'כן'])
RECI = {(r['test'], r['population']): r for r in REC}

# =============================================================== 5. formal sources ([נקבע] / [הגדרה]) — re-read quotes locally
TRUTH = json.loads(zread('TRUTH.json'))
SMF = open(os.path.join(INP, 'formal/SYSTEM_MAP_FORMAL.md'), encoding='utf-8').read().splitlines()
A33 = zipfile.ZipFile(os.path.join(INP, 'formal/angel33_package.zip'))
LAWSEP = A33.read('angel33/laws_separation/LAWS_SEPARATION.md').decode('utf-8').splitlines()


def find_quote(q):
    for name, lines, src in (('formal/SYSTEM_MAP_FORMAL.md', SMF, 'Mor@claude/charming-lamport-c9gm0d:branch_docs/Mor99/titi2/angel33/formal_map/SYSTEM_MAP_FORMAL.md'),
                             ('formal/angel33_package.zip :: angel33/laws_separation/LAWS_SEPARATION.md', LAWSEP, 'Mor@titi3:branch_docs/Mor99/titi2/angel33/exports/angel33_package.zip')):
        for i, ln in enumerate(lines):
            if q in ln:
                return dict(found='כן', local_file=name, local_line=i + 1, local_origin=src)
    BIDI = dict.fromkeys(map(ord, '\u200e\u200f\u202a\u202b\u202c\u202d\u202e'), None)
    qn = q.translate(BIDI)
    for name, lines, src in (('formal/SYSTEM_MAP_FORMAL.md', SMF, ''), ('formal/angel33_package.zip :: angel33/laws_separation/LAWS_SEPARATION.md', LAWSEP, '')):
        for i, ln in enumerate(lines):
            if qn in ln.translate(BIDI):
                return dict(found='בנוסח מנורמל בלבד (סימני כיווניות הוסרו); לא ביט-בביט', local_file=name, local_line=i + 1, local_origin=src)
    return dict(found='לא נמצא', local_file='', local_line='', local_origin='')


FORMAL = {}
for e in TRUTH['entries'] + TRUTH['not_included']:
    fs = e.get('formal_source')
    if fs and e['id'] not in FORMAL:
        FORMAL[e['id']] = dict(fs, **find_quote(fs['quote']), tv2_included=e.get('included'), tv2_reason=e.get('reason', ''),
                               tv2_population=e.get('population'), tv2_population_n=e.get('population_n'), item=e.get('item'), label=e.get('label'),
                               law_basis=e.get('law_basis'))
log('formal sources in truth_v2:', len(FORMAL), {k: v['found'] for k, v in FORMAL.items()})

# =============================================================== 6. truth rows (formula × instance × test × population)
INVI = {r['id']: r for r in INV}
TRUTH_ROWS, SEPARATE_ROWS, PARTIAL_ROWS, NOT_EQUAL = [], [], [], []


def mkey(fid, obj, enc, norm, pop, conv):
    return sha('\x1f'.join([fid, obj, enc, norm, pop, conv]).encode('utf-8'))[:16]


for L in CFG['test_links']:
    for fid, fb in L['formulas'].items():
        for iid in L['ids']:
            inv = INVI[iid]
            lab, rule = resolve_label(inv)
            for pid in POP:
                rr = RECI[(L['test'], pid)]
                row = dict(formula_id=fid, id=iid, item_verbatim=inv['item'], label=lab, label_rule=rule, test=L['test'], claim=rr['claim'],
                           binding=fb['binding'], diff_tags=fb['diff_tags'], diff_note=fb.get('diff_note', ''),
                           population=pid, population_predicate=POP[pid]['predicate'], population_n=POP[pid]['n'], population_kind=POP[pid]['kind'],
                           hold=rr['hold_recomputed'], n=rr['n_recomputed'], hold_truth_v2=rr['hold_truth_v2'], n_truth_v2=rr['n_truth_v2'],
                           equal_to_truth_v2=rr['equal'], full=rr['full'], verdict_truth_v2=rr['verdict_truth_v2'],
                           law_basis='[מחושב]',
                           computational_source=dict(script='scripts/build.py', output_file='out/04_TESTS_RECOMPUTED.tsv',
                                                     locator=f"test={L['test']}, population={pid}"),
                           merge_key=mkey(fid, rr['sm_object'], rr['sm_encoding'], rr['sm_norm'], pid, rr['sm_convention']),
                           stage='אומת (שלב 2)' if rr['equal'] == 'כן' else 'נמצא, לא אומת')
                if rr['equal'] != 'כן':
                    NOT_EQUAL.append(row)
                elif POP[pid]['kind'] == 'separate':
                    SEPARATE_ROWS.append(row)
                elif rr['full'] == 'כן':
                    TRUTH_ROWS.append(row)
                else:
                    PARTIAL_ROWS.append(row)

FORMAL_ROWS = []
for L in CFG['formal_links']:
    iid = L['id']
    inv = INVI[iid]
    lab, rule = resolve_label(inv)
    fs = FORMAL.get(iid)
    for fid, fb in L['formulas'].items():
        row = dict(formula_id=fid, id=iid, item_verbatim=inv['item'], label=lab, label_rule=rule, binding=fb['binding'],
                   diff_tags=fb['diff_tags'], diff_note=fb.get('diff_note', ''))
        if fs:
            row.update(law_basis=fs['tag'], formal_source={k: fs[k] for k in ('repo', 'ref', 'path', 'line', 'tag', 'quote')},
                       quote_found_locally=fs['found'], local_file=fs['local_file'], local_line=fs['local_line'], local_origin=fs['local_origin'],
                       population=fs['tv2_population'], population_n=fs['tv2_population_n'],
                       tv2_included=fs['tv2_included'], tv2_reason=fs['tv2_reason'])
            row['status'] = ('מקור פורמלי נקרא מחדש' if fs['found'] == 'כן' else 'מקור פורמלי לא נמצא מקומית') + \
                            ('; truth_v2: ' + fs['tv2_included'])
        else:
            row.update(law_basis='לא נמצא', formal_source='לא נמצא', quote_found_locally='לא נמצא', population='לא נמצא', population_n='',
                       tv2_included='לא נמצא', tv2_reason='אין formal_source ב-TRUTH.json למזהה הזה', status='מקור פורמלי לא נמצא')
        FORMAL_ROWS.append(row)

TCOLS = ['formula_id', 'id', 'label', 'label_rule', 'test', 'claim', 'binding', 'diff_tags', 'diff_note', 'population', 'population_predicate',
         'population_n', 'population_kind', 'hold', 'n', 'hold_truth_v2', 'n_truth_v2', 'equal_to_truth_v2', 'full', 'verdict_truth_v2',
         'law_basis', 'computational_source', 'merge_key', 'stage', 'item_verbatim']
wtsv('05_TRUTH_ROWS.tsv', TRUTH_ROWS, TCOLS)
wtsv('05b_PARTIAL_ROWS.tsv', PARTIAL_ROWS, TCOLS)
wtsv('05c_NOT_EQUAL_ROWS.tsv', NOT_EQUAL, TCOLS)
wtsv('separate/SEPARATE_ROWS_Z1966_GRP.tsv', SEPARATE_ROWS, TCOLS)
FOCOLS = ['formula_id', 'id', 'label', 'label_rule', 'binding', 'diff_tags', 'diff_note', 'law_basis', 'formal_source', 'quote_found_locally',
          'local_file', 'local_line', 'local_origin', 'population', 'population_n', 'tv2_included', 'tv2_reason', 'status', 'item_verbatim']
wtsv('06_FORMAL_ROWS.tsv', FORMAL_ROWS, FOCOLS)
for pid in POP:
    rows = [r for r in TRUTH_ROWS + PARTIAL_ROWS + SEPARATE_ROWS if r['population'] == pid]
    wtsv(('separate/' if POP[pid]['kind'] == 'separate' else 'by_population/') + pid + '.tsv', rows, TCOLS)

# contradictions: same merge_key, different (hold, n)
mk = collections.defaultdict(set)
for r in TRUTH_ROWS + PARTIAL_ROWS + SEPARATE_ROWS:
    mk[r['merge_key']].add((r['hold'], r['n']))
REAL_CONTRA = {k: v for k, v in mk.items() if len(v) > 1}
log('truth rows (full):', len(TRUTH_ROWS), '; partial (number verified, claim not full):', len(PARTIAL_ROWS),
    '; separate populations:', len(SEPARATE_ROWS), '; not equal to truth_v2:', len(NOT_EQUAL), '; formal rows:', len(FORMAL_ROWS),
    '; real contradictions (same merge_key, different value):', len(REAL_CONTRA))

# =============================================================== 7. deterministic extraction (formula F08 applied on the data)
DET = []


def det(name, source, inp, out, pid, rows_pairs):
    m = collections.defaultdict(set)
    for k, v in rows_pairs:
        m[k].add(v)
    rep = [k for k, v in m.items() if len(v) > 1]
    keys_seen_twice = collections.Counter(k for k, _ in rows_pairs)
    n_repeated_inputs = sum(1 for k, c in keys_seen_twice.items() if c > 1)
    if rep:
        verdict = 'לא דטרמיניסטי על הנתונים'
    elif n_repeated_inputs == 0:
        verdict = 'לא ניתן להכריע: אין קלט שחוזר'
    else:
        verdict = 'דטרמיניסטי על הנתונים'
    ex = ''
    if rep:
        k = sorted(rep, key=str)[0]
        ex = f'{k} ↦ {sorted(m[k], key=str)}'
    DET.append(dict(check=name, source=source, input=inp, output=out, population=pid, population_n=POP[pid]['n'],
                    population_kind=POP[pid]['kind'], n_cases=len(rows_pairs), n_distinct_inputs=len(m),
                    n_inputs_seen_more_than_once=n_repeated_inputs, n_inputs_with_more_than_one_output=len(rep), verdict=verdict, example=ex))


for pid, p in POP.items():
    rows = p['rows']
    P_all, P_in = pairs(rows, False), pairs(rows, True)
    det('DET-1 weekday_eq', 'טענת קורפוס (Z1/D2/Z2) — F01/F09/F12', '(φ_n, h_n)', 'φ_{n+1}', pid,
        [((a['wd'], (b['d'] - a['d']).days), b['wd']) for a, b in P_all])
    det('DET-2 dz_dC', 'טענת קורפוס (M4.mod7 / z.mod7) — F04/F05/F06', '(C_n, Δz mod 7) בתוך משטר', '(C_{n+1} − 1) mod 7', pid,
        [((a['C'], (b['z'] - a['z']) % 7), (b['C'] - 1) % 7) for a, b in P_in])
    det('DET-3 z_mod7', 'טענת קורפוס (M4.mod7 / z.mod7) — F11', 'z (עם K_r) ו-K_r', 'C', pid, [((r['z'], r['K']), r['C']) for r in rows])
    det('DET-4 full-state', 'חישוב חדש של סקריפט זה (לא טענת קורפוס; קשור ל-T4 MEA-148c938c) — F01/F12', '(sorted x_n, C_n, φ_{n+1}, h_n)',
        '(sorted x_{n+1}, C_{n+1})', pid, [((tuple(a['x']), a['C'], b['wd'], (b['d'] - a['d']).days), (tuple(b['x']), b['C'])) for a, b in P_in])
    det('DET-5 C-state', 'חישוב חדש של סקריפט זה (לא טענת קורפוס) — F01/F12 עם x = C', '(C_n, φ_{n+1}, h_n)', 'C_{n+1}', pid,
        [((a['C'], b['wd'], (b['d'] - a['d']).days), b['C']) for a, b in P_in])
wtsv('07_DETERMINISM.tsv', DET, list(DET[0]))
log('determinism checks:', len(DET))

# =============================================================== 8. ledger: every input id → included / not included, and why
truth_ids = {}
for r in TRUTH_ROWS:
    truth_ids.setdefault(r['id'], set()).add(r['formula_id'])
partial_ids = {r['id'] for r in PARTIAL_ROWS}
sep_ids = {r['id'] for r in SEPARATE_ROWS}
formal_ids = {r['id']: r for r in FORMAL_ROWS}
found_by_id = collections.defaultdict(set)
for r in FOUND:
    found_by_id[r['id']].add(r['formula_id'])
LEDGER = []
for r in INV:
    iid = r['id']
    fids = sorted(found_by_id.get(iid, set()) | {x['formula_id'] for x in FORMAL_ROWS if x['id'] == iid} |
                  {x['formula_id'] for x in TRUTH_ROWS + PARTIAL_ROWS + SEPARATE_ROWS if x['id'] == iid})
    if iid in truth_ids:
        inc, why = 'נכלל', 'אומת במלואו באוכלוסייה אחת לפחות: ' + ','.join(sorted(truth_ids[iid]))
    elif iid in formal_ids and formal_ids[iid]['quote_found_locally'] == 'כן':
        inc, why = 'נכלל', f"מקור פורמלי {formal_ids[iid]['law_basis']} נקרא מחדש (ציטוט נמצא מילולית); לא סקריפט"
    elif iid in partial_ids or iid in sep_ids:
        inc, why = 'לא נכלל', 'נבדק: המספר אומת אבל הטענה לא מתקיימת במלואה באף אוכלוסייה ראשית (מופיע בחלק "מספרים מאומתים, טענה חלקית" או בדוח הנפרד)'
    elif iid in formal_ids:
        inc, why = 'לא נכלל', formal_ids[iid]['status']
    elif fids:
        inc, why = 'לא נכלל', 'נמצא בשלב 1 (תואם לתבנית) אבל אין לו בדיקה מחושבת ב-truth_v2 ואין מקור פורמלי: לא אומת'
    elif r['section'] == 'MEA':
        inc, why = 'לא נכלל', 'אינו תואם לתבנית של אף אחת מ-14 הנוסחאות'
    else:
        inc, why = 'לא נכלל', f"פריט מסוג {r['section']} (לא משמעות); מחוץ להיקף 14 הנוסחאות"
    LEDGER.append(dict(n=r['n'], id=iid, section=r['section'], label=r['label'], population_inventory=r['population'],
                       formulas=';'.join(fids) or '—', included=inc, reason=why, item=r['item'][:300]))
# formula-level rows
for f in F:
    nf = sum(1 for r in FOUND if r['formula_id'] == f['id'])
    nt = sum(1 for r in TRUTH_ROWS if r['formula_id'] == f['id'])
    npar = sum(1 for r in PARTIAL_ROWS if r['formula_id'] == f['id'])
    nfo = sum(1 for r in FORMAL_ROWS if r['formula_id'] == f['id'] and r['quote_found_locally'] == 'כן')
    if nt or nfo:
        inc, why = 'נכלל', f'שורות אמת מחושבות {nt}; שורות מקור פורמלי שנקרא מחדש {nfo}; מספרים חלקיים {npar}; התאמות שלב 1 {nf}'
    elif nf:
        inc, why = 'לא נכלל', f'נמצאו {nf} התאמות בשלב 1, אף אחת לא אומתה (אין בדיקה מחושבת ואין מקור פורמלי)'
    else:
        inc, why = 'לא נכלל', 'לא נמצא: אין אף משמעות ב-29 הקבצים (דרך truth_v2) שתואמת לתבנית'
    LEDGER.append(dict(n='', id=f['id'], section='FORMULA', label='—', population_inventory='—', formulas=f['id'], included=inc, reason=why,
                       item=f['latex']))
wtsv('08_LEDGER_IN_OUT.tsv', LEDGER, ['n', 'id', 'section', 'label', 'population_inventory', 'formulas', 'included', 'reason', 'item'])
log('ledger rows:', len(LEDGER), '; inventory in:', len(INV), '; included:', sum(1 for r in LEDGER if r['included'] == 'נכלל'))

# =============================================================== 9. summary json (read by check.py and by the md writer)
SUMMARY = dict(built=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), inputs=INPUTS,
               availability_29=dict(found=n_avail, total=len(avail)), raw=dict(rows=len(RAW), xlsx_mismatch=len(xl_mis), seg_mismatch=len(seg_mis)),
               populations={k: dict(kind=v['kind'], predicate=v['predicate'], n=v['n']) for k, v in POP.items()},
               unions_1966=[list(c) for c in subs], z1966_by_regime=dict(z1966_by_seg),
               n_formulas=len(F), bit_identical_groups=[v for v in by_text.values() if len(v) > 1],
               n_found=len(FOUND), found_by_formula=dict(collections.Counter(r['formula_id'] for r in FOUND)),
               label_overrides=sorted({r['id'] for r in overrides}), label_rule_changed_all_mea=[(r['id'], r['label_corpus'], r['label_resolved']) for r in ovr_all],
               n_tests=len(REC), n_tests_equal=n_eq, n_truth_rows=len(TRUTH_ROWS), n_partial_rows=len(PARTIAL_ROWS),
               n_separate_rows=len(SEPARATE_ROWS), n_not_equal=len(NOT_EQUAL), n_formal_rows=len(FORMAL_ROWS), real_contradictions=len(REAL_CONTRA),
               n_inventory_in=len(INV), n_ledger=len(LEDGER), label_enum=LABEL_ENUM)
json.dump(SUMMARY, open(os.path.join(OUT, 'SUMMARY.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(os.path.join(OUT, 'build_log.txt'), 'w', encoding='utf-8').write('\n'.join(LOG) + '\n')
print('OK')
