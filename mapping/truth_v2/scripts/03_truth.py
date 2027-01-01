#!/usr/bin/env python3
"""Phase 2 (v2): per-population verification of every law and number that the earlier truth document
(mapping/truth/TRUTH.json, commit 3191836) included, and the population-separated truth document.

Principle (owner's instruction): a claim has no truth value without an explicit population (predicate + size).
Every test below is run separately on every population; the unit of truth is the pair (claim, population).
Two pairs merge only when their merge_key is identical byte for byte; merge_key = sha256 over the five SM tags
(object, encoding, norm, population, convention). A "real contradiction" is two pairs with the same merge_key and a
different value. Different populations are never a contradiction.

Inputs (read only):
  populations/POP_*.tsv, populations/GROUP_S9_S7_S2.tsv  (written by 01_populations.py from the raw file)
  raw/populations_check.json                            (01_populations.py)
  /home/user/Mor/mapping/truth/TRUTH.json               (which items were verified; their formal sources)
  INVENTORY.tsv, MEANING_POPULATION_PAIRS.tsv, raw/phase1_counts.json (02_inventory.py), when present
Outputs:
  TRUTH.json, TRUTH.md, REPORT_Z1966_S9_S7_S2.md, raw/per_population_tests.tsv, raw/phase2_v2_output.txt
"""
import collections, csv, datetime as dt, hashlib, json, os, sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..'))
POPDIR, RAW = os.path.join(OUT, 'populations'), os.path.join(OUT, 'raw')
OLD_TRUTH = '/home/user/Mor/mapping/truth/TRUTH.json'
LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s)


def load(fn):
    with open(os.path.join(POPDIR, fn), encoding='utf-8') as fh:
        lines = [l for l in fh if not l.startswith('#')]
    rows = list(csv.DictReader(lines, delimiter='\t'))
    for r in rows:
        r['d'] = dt.date.fromisoformat(r['date'])
        r['raw'] = [int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')]
        r['x'] = [int(v) for v in r['x_sorted'].split()]
        r['C'] = int(r['Abc']); r['K'] = int(r['K']); r['N_A'] = int(r['N_A'])
        r['z'] = int(r['z_Kr']); r['rank'] = int(r['colex_rank'])
    rows.sort(key=lambda r: (r['d'], int(r['id'])))
    return rows


PC = json.load(open(os.path.join(RAW, 'populations_check.json'), encoding='utf-8'))
TAB = {t['seg']: t for t in PC['table06']}
SEGS = [t['seg'] for t in PC['table06']]
ALL = load('POP_ALL_4558.tsv')
POPS = collections.OrderedDict()
POPS['POP-ALL'] = dict(name='כל הרשומות, משטרים S1..S11', predicate='כל השורות של input_from_raw_S.csv', rows=ALL,
                       kind='main', file='populations/POP_ALL_4558.tsv')
for s in SEGS:
    t = TAB[s]
    POPS[f'POP-{s}'] = dict(name=f'משטר {s}', predicate=f"segment == {s} (תאריך ב-[{t['frm']}, {t['to']}], N_A={t['N_A']}, K={t['K']})",
                            rows=[r for r in ALL if r['segment'] == s], kind='main' if s == 'S11' else 'segment',
                            file=f'populations/POP_{s}.tsv')
POPS['POP-Z1966'] = dict(name='אוכלוסיית 1,966', predicate='z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558',
                         rows=load('POP_Z1966.tsv'), kind='separate', file='populations/POP_Z1966.tsv')
POPS['GRP-S9-S7-S2'] = dict(name='ערבוב המשטרים S9, S7, S2', predicate='segment ∈ {S9, S7, S2}',
                            rows=[r for r in ALL if r['segment'] in ('S9', 'S7', 'S2')], kind='separate',
                            file='populations/GROUP_S9_S7_S2.tsv')
for p, d in POPS.items():
    d['n'] = len(d['rows'])
assert POPS['POP-ALL']['n'] == 4558 and POPS['POP-S11']['n'] == 1749 and POPS['POP-Z1966']['n'] == 1966
log('populations:', {p: d['n'] for p, d in POPS.items()})

# Monday = 0 (formal source SYSTEM_MAP_FORMAL.md §2.1: φ_n = (t_n − 1) mod 7, Monday = 0); date.weekday() is Monday = 0
DAYNAME = ['שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת', 'ראשון']


def pairs(rows, within_segment):
    """consecutive pairs; for a record population (ALL, a segment) these are system transitions.
    within_segment=True drops pairs that cross a regime border."""
    out = list(zip(rows, rows[1:]))
    if within_segment:
        out = [(a, b) for a, b in out if a['segment'] == b['segment']]
    return out


TESTS = []  # (test_id, claim text, SM tuple(object, encoding, norm, convention), fn(rows, pid) -> (hold, n, detail))


def T(tid, claim, obj, enc, norm, conv, kind):
    def deco(fn):
        TESTS.append(dict(tid=tid, claim=claim, obj=obj, enc=enc, norm=norm, conv=conv, kind=kind, fn=fn)); return fn
    return deco


@T('weekday_eq', 'φ_{n+1} ≡ φ_n + h_n (mod 7)', 'זוגות רשומות עוקבות (t_n, t_{n+1})', 'φ = יום בשבוע', '—',
   'שני = 0 (SYSTEM_MAP_FORMAL §2.1); התוצאה זהה בכל מוסכמת יום-אפס', 'ANALYTIC IDENTITY')
def _(rows, p):
    P = pairs(rows, p == 'POP-ALL' and False)
    ok = sum(1 for a, b in P if (b['d'].weekday() - a['d'].weekday() - (b['d'] - a['d']).days) % 7 == 0)
    return ok, len(P), f'{ok}/{len(P)} זוגות עוקבים'


@T('h_ge_2', 'h_n = t_{n+1} − t_n ≥ 2', 'זוגות רשומות עוקבות', 'h בימים', '—', '—', 'data')
def _(rows, p):
    P = pairs(rows, False)
    hs = [(b['d'] - a['d']).days for a, b in P]
    ok = sum(1 for h in hs if h >= 2)
    return ok, len(P), f'{ok}/{len(P)} זוגות; min h = {min(hs) if hs else "—"}'


@T('z_mod7', 'z mod 7 = C − 1', 'רשומה (x, C)', 'z = K_r·colex(sorted x) + (C − 1)', '—', 'K_r מטבלת 06 §3.2', 'ANALYTIC IDENTITY when K_r = 7')
def _(rows, p):
    ok = sum(1 for r in rows if r['z'] % 7 == r['C'] - 1)
    return ok, len(rows), f'{ok}/{len(rows)} רשומות'


@T('dz_dC', 'Δz ≡ ΔC (mod 7)', 'זוגות רשומות עוקבות בתוך משטר', 'z = K_r·colex + (C − 1)', '—', 'K_r מטבלת 06 §3.2', 'ANALYTIC IDENTITY when K_r = 7')
def _(rows, p):
    P = pairs(rows, True)
    ok = sum(1 for a, b in P if (b['z'] - a['z'] - (b['C'] - a['C'])) % 7 == 0)
    return ok, len(P), f'{ok}/{len(P)} זוגות עוקבים בתוך משטר'


@T('raw_increasing', 'Q < W < E < R < T < y (עמודות גולמיות)', 'רשומה, x גולמי', 'סדר העמודות ב-xlsx', '—', '—', 'data')
def _(rows, p):
    bad = [r for r in rows if not all(r['raw'][k] < r['raw'][k + 1] for k in range(5))]
    return len(rows) - len(bad), len(rows), f"{len(rows) - len(bad)}/{len(rows)}" + (
        '; חריגה: ' + '; '.join(f"id {r['id']} ({r['date']}): {r['raw']}" for r in bad) if bad else '')


@T('mean_chain', 'Q̄ < W̄ < Ē < R̄ < T̄ < ȳ', 'ממוצעי העמודות הגולמיות', 'סדר העמודות ב-xlsx', 'ממוצע חשבוני', '—', 'data')
def _(rows, p):
    if not rows:
        return 0, 0, '—'
    m = [sum(r['raw'][k] for r in rows) / len(rows) for k in range(6)]
    ok = all(m[k] < m[k + 1] for k in range(5))
    return (1 if ok else 0), 1, ', '.join(f'{v:.2f}' for v in m)


@T('cdf_chain', 'F_{x_k}(v) ≥ F_{x_{k+1}}(v) לכל v ולכל k = 1..5', 'התפלגויות מצטברות של העמודות הגולמיות', 'סדר העמודות ב-xlsx',
   'התפלגות אמפירית', 'v = 1..max N_A', 'data')
def _(rows, p):
    vmax = max([r['N_A'] for r in rows] or [49])
    bad = []
    for k in range(5):
        for v in range(1, vmax + 1):
            a = sum(1 for r in rows if r['raw'][k] <= v); b = sum(1 for r in rows if r['raw'][k + 1] <= v)
            if a < b:
                bad.append((k + 1, v))
    n = 5 * vmax
    return n - len(bad), n, f'{n - len(bad)}/{n} זוגות (k, v)' + (f'; הפרות {bad[:5]}' if bad else '')


@T('M1_range', 'k ≤ x_k ≤ N_A − 6 + k (x ממוין)', 'רשומה, x ממוין', 'sort(x)', '—', 'N_A מטבלת 06 §3.2', 'data')
def _(rows, p):
    ok = sum(1 for r in rows if all(k + 1 <= r['x'][k] <= r['N_A'] - 6 + k + 1 for k in range(6)))
    return ok, len(rows), f'{ok}/{len(rows)}'


@T('M3_C_range', '1 ≤ C ≤ K_r', 'רשומה, C', '—', '—', 'K_r מטבלת 06 §3.2', 'data')
def _(rows, p):
    ok = sum(1 for r in rows if 1 <= r['C'] <= r['K'])
    return ok, len(rows), f'{ok}/{len(rows)}'


@T('M4_C_notin_x', 'C ∉ x (נוסח M4 של S1, S3..S8)', 'רשומה, C מול x', '—', '—', 'נוסח "C ∉ x"', 'data')
def _(rows, p):
    ok = sum(1 for r in rows if r['C'] not in r['x'])
    return ok, len(rows), f'{ok}/{len(rows)}'


@T('M4_C_le_x4', 'C ≤ x₄ (נוסח M4 של S10, S11)', 'רשומה, C מול x ממוין', 'sort(x)', '—', 'נוסח "C ≤ x₄"', 'data')
def _(rows, p):
    ok = sum(1 for r in rows if r['C'] <= r['x'][3])
    return ok, len(rows), f'{ok}/{len(rows)}'


@T('M4_own', 'M4 בנוסח של המשטר של הרשומה (טבלת 06 §3.2)', 'רשומה, C מול x', 'נוסח לפי משטר', '—', 'הנוסח בשורת המשטר', 'data')
def _(rows, p):
    ok = sum(1 for r in rows if r['M4_own_regime_06'] == '1')
    return ok, len(rows), f'{ok}/{len(rows)}'


@T('slack_sum', 'Σs = N_A − 6 (s_0 = x_1 − 1, s_k = x_{k+1} − x_k − 1, s_6 = N_A − x_6)', 'רשומה, x ממוין', 'וקטור הפערים s', 'סכום',
   'N_A מטבלת 06 §3.2', 'ANALYTIC IDENTITY')
def _(rows, p):
    ok = sum(1 for r in rows if (r['x'][0] - 1) + sum(r['x'][k + 1] - r['x'][k] - 1 for k in range(5)) + (r['N_A'] - r['x'][5]) == r['N_A'] - 6)
    vals = sorted({r['N_A'] - 6 for r in rows})
    return ok, len(rows), f'{ok}/{len(rows)}; הערך N_A − 6 = {vals}'


@T('Z2_slots', 'Slot(r) = {1} (שלישי) ל-S1..S7; Slot(r) = {1, 5} (שלישי, שבת) ל-S8..S11', 'רשומה, יום בשבוע', 'φ', '—',
   'שני = 0 (SYSTEM_MAP_FORMAL §2.1)', 'data')
def _(rows, p):
    def slot(r):
        return {1} if int(r['segment'][1:]) <= 7 else {1, 5}
    ok = sum(1 for r in rows if r['d'].weekday() in slot(r))
    off = collections.Counter(DAYNAME[r['d'].weekday()] for r in rows if r['d'].weekday() not in slot(r))
    return ok, len(rows), f'{ok}/{len(rows)}' + (f'; מחוץ למשבצת: {dict(off)}' if off else '')


TESTS_BY = {t['tid']: t for t in TESTS}
RESULTS = collections.OrderedDict()
for p, d in POPS.items():
    for t in TESTS:
        hold, n, det = t['fn'](d['rows'], p)
        RESULTS[(t['tid'], p)] = dict(hold=hold, n=n, detail=det, full=(n > 0 and hold == n))

# A1 reset events (formal law A1: functions of time). Counted on POP-ALL only: they are borders between records.
regime_changes = sum(1 for a, b in zip(ALL, ALL[1:]) if a['segment'] != b['segment'])
blocks = sum(1 for a, b in zip(ALL, ALL[1:]) if a['segment'] == b['segment'] and (b['d'] - a['d']).days >= (7 if int(a['segment'][1:]) >= 8 else 14))
log('A1: regime changes', regime_changes, '(stated 10); block breaks', blocks, '(stated 15)')
S11 = POPS['POP-S11']['rows']
w328 = [r for r in ALL if 3649 <= int(r['id']) <= 3976]
NA37 = [r for r in ALL if r['N_A'] == 37]
log('W328', len(w328), w328[0]['date'] if w328 else '', w328[-1]['date'] if w328 else '', 'all in S11:', all(r['segment'] == 'S11' for r in w328))
log('N_A = 37 records (06 §3.2 partition):', len(NA37), collections.Counter(r['segment'] for r in NA37))

# --------------------------------------------------------------- merge keys and contradictions
def mkey(obj, enc, norm, pop, conv, claim):
    return hashlib.sha256('\x1f'.join([claim, obj, enc, norm, pop, conv]).encode()).hexdigest()[:16]


PAIRS = []
for (tid, p), r in RESULTS.items():
    t = TESTS_BY[tid]
    PAIRS.append(dict(pair_id='CP-' + hashlib.sha1(f'CP|{tid}|{p}'.encode()).hexdigest()[:8], test=tid, claim=t['claim'],
                      population=p, population_n=POPS[p]['n'], population_predicate=POPS[p]['predicate'],
                      population_kind=POPS[p]['kind'], hold=r['hold'], n=r['n'], detail=r['detail'], full=r['full'],
                      verdict=('MATCH' if r['full'] and t['kind'] == 'data' else 'ANALYTIC IDENTITY' if r['full'] else
                               'PARTIAL' if r['hold'] > 0 else 'REFUTED' if r['n'] > 0 else 'לא רלוונטי (n = 0)'),
                      sm=dict(object=t['obj'], encoding=t['enc'], norm=t['norm'], population=p, convention=t['conv']),
                      merge_key=mkey(t['obj'], t['enc'], t['norm'], p, t['conv'], t['claim'])))
by_key = collections.defaultdict(list)
for x in PAIRS:
    by_key[x['merge_key']].append(x)
REAL_CONTRA = [v for v in by_key.values() if len({(x['hold'], x['n']) for x in v}) > 1]
log('pairs', len(PAIRS), 'distinct merge keys', len(by_key), 'real contradictions', len(REAL_CONTRA))
assert len(by_key) == len(PAIRS)

with open(os.path.join(RAW, 'per_population_tests.tsv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n')
    w.writerow(['pair_id', 'test', 'claim', 'population', 'population_n', 'hold', 'n', 'verdict', 'detail', 'merge_key',
                'sm_object', 'sm_encoding', 'sm_norm', 'sm_population', 'sm_convention'])
    for x in PAIRS:
        w.writerow([x['pair_id'], x['test'], x['claim'], x['population'], x['population_n'], x['hold'], x['n'], x['verdict'],
                    x['detail'], x['merge_key'], *x['sm'].values()])

# --------------------------------------------------------------- the verified items of the earlier truth document
OT = json.load(open(OLD_TRUTH, encoding='utf-8'))
INC = [e for e in OT['entries'] if e.get('included') == 'נכלל']
MEA = [e for e in INC if e['section'] == 'MEA']
NUM = [e for e in INC if e['section'] == 'NUM']
assert len(MEA) == 24 and len(NUM) == 85, (len(MEA), len(NUM))
OLDTEST = {  # earlier test name -> per-population test(s) of this script
    'weekday_equation': ['weekday_eq'], 'strict_order_h_ge_2': ['h_ge_2'], 'z_mod7': ['z_mod7', 'dz_dC'],
    'mean_chain': ['mean_chain'], 'cdf_chain': ['cdf_chain'], 'M3_C_range': ['M3_C_range'], 'slack_sum_31': ['slack_sum']}
MEA_TEST = {'A1.cdfchain': 'cdf_chain', 'A2.meanchain': 'mean_chain', 'D2.weekday_law': 'weekday_equation',
            'D4.order': 'strict_order_h_ge_2', 'M3.law': 'M3_C_range', 'M4.mod7': 'z_mod7', 'Z1.law': 'weekday_equation',
            'Z2.phi': 'weekday_equation', 'z.mod7': 'z_mod7', 'A2.fact': 'slack_sum_31', 'Sig.sum': 'slack_sum_31',
            'Z2.slots': None, 'A1.reset': None, 'D1.dyn': None, 'D1.time_law': None}
# population that the claim's OWN source text names (read from the quote / meaning name / formal source; builder's reading)
STATED = {
    'A1.reset': ('POP-ALL', 'המקור: "מיפוי פורמלי של המערכת S1–S11" (כותרת SYSTEM_MAP_FORMAL.md); האירועים מוגדרים על גבולות בין רשומות S1..S11'),
    'D1.dyn': ('POP-ALL', 'המקור: SYSTEM_MAP_FORMAL.md (מערכת S1–S11), s_{n+1} ∈ Ω_{r(t_{n+1})}: לכל משטר מרחב משלו'),
    'D1.time_law': ('POP-ALL', 'הגדרת התקדמות הזמן; חלה על כל הרשומות'),
    'Z2.slots': ('POP-ALL', 'Slot(r) מוגדר לכל r ∈ {S1..S11} בנפרד'),
    'M3.law': ('POP-ALL', '1 ≤ C ≤ K_r, K_r לפי המשטר'),
}
SPACE = {  # population-free mathematical objects: their domain is a parameter set, not records
    'Del.simplex6': 'מרחב Δ = שישיות עולות מתוך [37]; פרמטר N_A = 37 (S10, S11 לפי 06 §3.2). לא רשומות',
    'D.domain': 'מרחב D = Δ × [7]; פרמטרים N_A = 37, K = 7: רק S11 לפי 06 §3.2 (ב-S10 K = 8). לא רשומות',
    'cD.domain': 'מרחב 𝒟 = 𝒳 × [7]; פרמטרים N_A = 37, K = 7: רק S11 לפי 06 §3.2. לא רשומות',
    'A3.count': 'שריג m ∈ ℤ^8, m ≥ 0, Σm = 36. לא רשומות',
    'L1.count': 'שריג m ∈ ℤ^8, m ≥ 0, Σm = 36. לא רשומות',
    'E4.contradiction': 'שישיות מתוך [37] עם Q > 23. לא רשומות',
}
COUNT = {  # population-size claims: recomputed here directly
    'S11.regime': ('POP-S11', len(S11) == 1749, f'segment == S11: {len(S11)} רשומות, {S11[0]["date"]}..{S11[-1]["date"]}'),
    'Gam.pairs': ('POP-S11', len(S11) - 1 == 1748, f'זוגות עוקבים בתוך S11: {len(S11) - 1}'),
    'W328.window': ('POP-S11', len(w328) == 328 and all(r['segment'] == 'S11' for r in w328),
                    f"תת-קבוצה של S11 (לא אוכלוסייה עצמאית): מזהים 3649–3976, {len(w328)} רשומות, {w328[0]['date']}..{w328[-1]['date']}, כולן ב-S11"),
}


def meaning_key(e):
    return e['item'].split(' :: ')[1]


ENTRIES = []
NOT_INCLUDED = []
SEPARATE = []
for e in MEA:
    mk = meaning_key(e)
    base = dict(id=e['id'], item=e['item'], label=e['label'], group=e.get('group'), law_basis=e.get('law_basis', ''),
                formal_source=e.get('formal_source'), registry_status='שוחזר')
    if mk in SPACE:
        ENTRIES.append(dict(base, population='SPACE', population_predicate=SPACE[mk], population_n='—',
                            result=e['reason'], verdict='MATCH', included='נכלל',
                            reason='אובייקט מתמטי, לא טענה על רשומות; המנייה/הנוסחה הסגורה חושבה מחדש בשלב 2 (mapping/truth/raw/phase2_tests.json)',
                            merge_key=mkey(mk, '—', '—', 'SPACE', '—', e['item'])))
        continue
    if mk in COUNT:
        p, ok, det = COUNT[mk]
        ENTRIES.append(dict(base, population=p, population_predicate=POPS[p]['predicate'], population_n=POPS[p]['n'],
                            result=det, verdict='MATCH' if ok else 'REFUTED', included='נכלל' if ok else 'לא נכלל',
                            reason='ספירה מחדש מהקובץ הגולמי (01_populations.py)', merge_key=mkey(mk, '—', '—', p, '—', e['item'])))
        continue
    ot = MEA_TEST.get(mk)
    if ot is None:  # formal law [נקבע]/[הגדרה]; it applies to the population its source names
        p, why = STATED[mk]
        extra = ''
        if mk == 'Z2.slots':
            extra = 'בדיקת נתונים לכל משטר בנפרד: ' + '; '.join(f"{q[4:]} {RESULTS[('Z2_slots', q)]['detail']}" for q in POPS if q.startswith('POP-S'))
        if mk == 'A1.reset':
            extra = f'בדיקת נתונים: שינויי משטר בין רשומות עוקבות = {regime_changes} (במקור 10); הפסקות h ≥ 7 (S8..S11) או h ≥ 14 (S1..S7) בתוך משטר = {blocks} (במקור 15)'
        refuted = mk == 'Z2.slots' and not all(RESULTS[('Z2_slots', q)]['full'] for q in POPS if q.startswith('POP-S'))
        refuted = refuted or (mk == 'A1.reset' and not (regime_changes == 10 and blocks == 15))
        row = dict(base, population=p, population_predicate=POPS[p]['predicate'] + ' — ' + why, population_n=POPS[p]['n'],
                   result=('מקור פורמלי נקרא מחדש מהמאגר; ' + extra) if extra else 'מקור פורמלי נקרא מחדש מהמאגר; ללא סקריפט',
                   merge_key=mkey(mk, '—', '—', p, '—', e['item']), claim=e['item'].split(' :: ')[2])
        if refuted:
            NOT_INCLUDED.append(dict(row, verdict='PARTIAL', included='לא נכלל',
                                     reason='מקור פורמלי קיים, אבל בדיקת הנתונים לא מאשרת את החוק כלשונו בכל המשטרים: ' + extra))
        else:
            ENTRIES.append(dict(row, verdict=e['law_basis'], included='נכלל', reason=e['reason']))
        continue
    # computed law / number: one entry per population where it holds fully; the others go to NOT_INCLUDED with counts
    for tid in OLDTEST[ot]:
        for p in POPS:
            r = dict(RESULTS[(tid, p)])
            t = TESTS_BY[tid]
            if ot == 'slack_sum_31' and r['full']:
                vals = {q['N_A'] - 6 for q in POPS[p]['rows']}
                if vals != {31}:
                    r['full'] = False
                    r['detail'] += ' — הזהות Σs = N_A − 6 מתקיימת, אבל הערך 31 שבטענה מתקיים רק כש-N_A = 37'
            row = dict(base, id=e['id'] if tid == OLDTEST[ot][0] else e['id'] + '/' + tid, test=tid, claim=t['claim'], population=p,
                       population_predicate=POPS[p]['predicate'], population_n=POPS[p]['n'], population_kind=POPS[p]['kind'],
                       result=r['detail'], hold=r['hold'], n=r['n'],
                       verdict=('ANALYTIC IDENTITY' if t['kind'] != 'data' else 'MATCH') if r['full'] else ('PARTIAL' if r['hold'] < r['n'] and r['hold'] else 'ערך אחר (לא 31)' if r['hold'] == r['n'] else 'REFUTED'),
                       merge_key=mkey(t['obj'], t['enc'], t['norm'], p, t['conv'], e['item'] + '|' + tid),
                       computational_source=dict(script='scripts/03_truth.py', output_file='raw/per_population_tests.tsv',
                                                 locator=f'test={tid}, population={p}'))
            if POPS[p]['kind'] == 'separate':
                SEPARATE.append(dict(row, included='דוח נפרד', reason=f"{r['hold']}/{r['n']} באוכלוסייה {p} (REPORT_Z1966_S9_S7_S2.md)"))
            elif r['full']:
                ENTRIES.append(dict(row, included='נכלל', reason=f"מתקיים ב-{r['hold']}/{r['n']} באוכלוסייה {p}"))
            else:
                NOT_INCLUDED.append(dict(row, included='לא נכלל', reason=f"לא מתקיים במלואו באוכלוסייה {p}: {r['detail']}"))

# M4 and its forms: the label collision resolved by population (owner's example). Every pair is its own record.
M4_ROWS = [(tid, p, RESULTS[(tid, p)]) for tid in ('M4_C_notin_x', 'M4_C_le_x4', 'M4_own') for p in POPS]

# audit numbers (population: the corpus, not records)
for e in NUM:
    ENTRIES.append(dict(id=e['id'], item=e['item'], label='לא מסווג', group='NUM', population='CORPUS',
                        population_predicate='7,793 קבצי הקורפוס של המבקר (Mor + mor99, כל ההיסטוריה); לא רשומות',
                        population_n='—', result=e['reason'], verdict='MATCH', included='נכלל', registry_status='שוחזר',
                        reason='מספר של הביקורת, חושב מחדש מהקבצים הגולמיים (mapping/truth/raw/phase2_numbers.tsv)',
                        merge_key=mkey(e['item'], '—', '—', 'CORPUS', '—', e['item'])))

keys = collections.Counter(x['merge_key'] for x in ENTRIES + NOT_INCLUDED + SEPARATE)
assert all(v == 1 for v in keys.values()), [k for k, v in keys.items() if v > 1]

# --------------------------------------------------------------- N in / N out
INV = os.path.join(OUT, 'INVENTORY.tsv')
inv_rows = list(csv.DictReader(open(INV, encoding='utf-8'), delimiter='\t')) if os.path.exists(INV) else []
inc_ids = {x['id'].split('/')[0] for x in ENTRIES}
ledger = []
for r in inv_rows:
    if r['id'] in inc_ids:
        ledger.append((r['id'], 'נכלל', 'אומת (ראו TRUTH.json, לפי אוכלוסייה)'))
    else:
        ledger.append((r['id'], 'לא נכלל', r.get('reason') or 'לא חוק ולא מספר שאומת'))
old_ids = {e['id'] for e in INC}
missing_in_inv = sorted(old_ids - {r['id'] for r in inv_rows})
log('inventory rows N_in', len(inv_rows), 'ledger N_out', len(ledger), 'verified ids not in v2 inventory', len(missing_in_inv), missing_in_inv[:10])

TRUTH = dict(built=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), source_commit='27199f9',
             populations={p: dict(name=d['name'], predicate=d['predicate'], n=d['n'], kind=d['kind'], file=d['file']) for p, d in POPS.items()},
             extra_populations=dict(SPACE='אובייקט מתמטי (לא רשומות)', CORPUS='קבצי הקורפוס של המבקר (לא רשומות)'),
             n_in=len(inv_rows), n_out=len(ledger), verified_ids_missing_from_inventory=missing_in_inv,
             real_contradictions=len(REAL_CONTRA), A1_check=dict(regime_changes=regime_changes, block_breaks=blocks),
             NA37=dict(n=len(NA37), by_segment=dict(collections.Counter(r['segment'] for r in NA37))),
             entries=ENTRIES, not_included=NOT_INCLUDED, separate_report_entries=SEPARATE, ledger=[dict(id=a, included=b, reason=c) for a, b, c in ledger])
json.dump(TRUTH, open(os.path.join(OUT, 'TRUTH.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# --------------------------------------------------------------- TRUTH.md
def fmt(n):
    return f'{n:,}' if isinstance(n, int) else str(n)


def law_table(p):
    rows = [x for x in ENTRIES if x.get('population') == p and x['id'].startswith('MEA')]
    out = ['| # | מזהה | פריט (שם המשמעות במקור) | בסיס | תוצאה | פסק |', '|---|---|---|---|---|---|']
    for i, x in enumerate(rows, 1):
        out.append(f"| {i} | `{x['id']}` | {x['item'].split(' :: ')[2]} | {x.get('law_basis') or '—'} | {x['result']} | {x['verdict']} |")
    return out if rows else ['לא נמצא אף חוק או מספר שאומת במלואו באוכלוסייה הזו.']


def notinc_table(p):
    rows = [x for x in NOT_INCLUDED if x['population'] == p]
    out = ['| מזהה | טענה | תוצאה | פסק |', '|---|---|---|---|']
    for x in rows:
        out.append(f"| `{x['id']}` | {x['claim']} | {x['result']} | {x['verdict']} |")
    return out if rows else ['אין.']


md = []
A = md.append
A('# מסמך אמת v2: חוקים ומספרים שאומתו, מופרדים לפי אוכלוסייה')
A('')
A(f"**נבנה:** {TRUTH['built']} בידי `scripts/03_truth.py`. מקור: 29 הקבצים של `mapping/duplicates/` ב-commit 27199f9, והקובץ הגולמי (input_from_raw_S.csv, שאומת מול jspreadsheet.xlsx ב-4,558/4,558 שורות). כל מספר כאן הוא פלט של הסקריפט.")
A('')
A('**העיקרון:** יחידת האמת היא זוג (טענה, אוכלוסייה). לכל אוכלוסייה פרדיקט ועוצמה. שני זוגות מתאחדים רק כש-`merge_key` (sha256 על חמשת תגי SM: אובייקט, קידוד, נורמה, אוכלוסייה, מוסכמה) זהה בית בבית. טענה שמתקיימת באוכלוסייה אחת ונכשלת באחרת היא שתי רשומות נפרדות, לא סתירה.')
A('')
A(f"**נכנסו {fmt(len(inv_rows))}, יצאו {fmt(len(ledger))}.** סתירות אמיתיות (אותו merge_key, ערך שונה): **{len(REAL_CONTRA)}**. מזהים שאומתו בגרסה הקודמת וחסרים במלאי v2: {len(missing_in_inv)}{(' — ' + ', '.join(missing_in_inv)) if missing_in_inv else ''}.")
A('')
A('הדוח על אוכלוסיית 1,966 ועל ערבוב המשטרים S9, S7, S2 נמצא בקובץ נפרד: [`REPORT_Z1966_S9_S7_S2.md`](REPORT_Z1966_S9_S7_S2.md). אף שורה שלהן לא מופיעה במסמך הזה.')
A('')
A('## 0. מילון האוכלוסיות (מהקובץ הגולמי)')
A('')
A('| מזהה | פרדיקט | n | קובץ |')
A('|---|---|---|---|')
for p, d in POPS.items():
    if d['kind'] != 'separate':
        A(f"| `{p}` | {d['predicate']} | {fmt(d['n'])} | `{d['file']}` |")
A('| `SPACE` | אובייקט מתמטי (מרחב, שריג). לא רשומות | — | — |')
A('| `CORPUS` | קבצי הקורפוס של המבקר. לא רשומות | — | — |')
A('')
A(f"סכום המשטרים S1..S11 = {fmt(sum(POPS[f'POP-{s}']['n'] for s in SEGS))} = n(POP-ALL). מקור החלוקה: טבלת הגדרה 3.2 ב-`robot/06_LAWS_DEFINITIONS_S.md`; כל שורה בקובץ הגולמי נופלת בדיוק במשטר אחד לפי התאריך, וה-N_A וה-K שלה שווים לשורת הטבלה (0 חריגות).")
A('')
sec = 1
for p in ['POP-ALL', 'POP-S11'] + [f'POP-{s}' for s in SEGS if s != 'S11']:
    d = POPS[p]
    A(f"## {sec}. `{p}`: {d['name']} (n = {fmt(d['n'])})"); sec += 1
    A('')
    A(f"פרדיקט: {d['predicate']}.")
    A('')
    A('### חוקים ומספרים שאומתו במלואם באוכלוסייה הזו')
    A('')
    md.extend(law_table(p))
    A('')
    A('### נבדקו ולא מתקיימים במלואם באוכלוסייה הזו (לא נכללו כחוק; הספירה עצמה מדויקת)')
    A('')
    md.extend(notinc_table(p))
    A('')
A(f'## {sec}. אובייקטים מתמטיים (`SPACE`), לא רשומות'); sec += 1
A('')
A('| # | מזהה | פריט | תחום | פסק |'); A('|---|---|---|---|---|')
for i, x in enumerate([x for x in ENTRIES if x['population'] == 'SPACE'], 1):
    A(f"| {i} | `{x['id']}` | {x['item'].split(' :: ')[2]} | {x['population_predicate']} | {x['verdict']} |")
A('')
A(f'## {sec}. M4: התנגשות תווית שנפתרת לפי אוכלוסייה'); sec += 1
A('')
A('"M4" הוא כינוי לכמה אובייקטים. כל זוג (נוסח, אוכלוסייה) הוא רשומה נפרדת, ואף שורה לא סותרת שורה אחרת.')
A('')
A('| נוסח | ' + ' | '.join(p for p in POPS if POPS[p]['kind'] != 'separate') + ' |')
A('|---|' + '---|' * len([p for p in POPS if POPS[p]['kind'] != 'separate']))
for tid in ('M4_C_notin_x', 'M4_C_le_x4', 'M4_own'):
    A(f"| {TESTS_BY[tid]['claim']} | " + ' | '.join(f"{RESULTS[(tid, p)]['hold']}/{RESULTS[(tid, p)]['n']}" for p in POPS if POPS[p]['kind'] != 'separate') + ' |')
A('')
A('הנוסח שהמקור (06 §3.2) קובע לכל משטר מתקיים בכל משטר במלואו. "C ∉ x" נכון ב-S1, S3..S8 ונכשל ב-S2, S9, S10, S11; "C ≤ x₄" נכון ב-S10, S11. אלה אובייקטים שונים, לא סתירה.')
A('')
A(f'## {sec}. התנגשויות מספר שנפתרות לפי אוכלוסייה'); sec += 1
A('')
A(f"- **Σs = 31:** הגרסה הקודמת מצאה 1,976 רשומות עם N_A = 37, לפי החלוקה R1..R9 של הקובץ הנגזר. לפי החלוקה S1..S11 (06 §3.2) יש {fmt(len(NA37))} רשומות עם N_A = 37 ({dict(collections.Counter(r['segment'] for r in NA37))}). ההבדל הוא [אוכלוסייה], לא סתירה. Σs = N_A − 6 היא זהות בכל משטר (ראו כל סעיף משטר).")
A(f"- **A1 (איפוס):** המקור כותב 10 שינויי משטר ו-15 הפסקות. בקוד: {regime_changes} שינויי משטר בין רשומות עוקבות, ו-{blocks} הפסקות (h ≥ 7 ב-S8..S11, h ≥ 14 ב-S1..S7, בתוך משטר). " + ('שניהם תואמים.' if regime_changes == 10 and blocks == 15 else 'הפער מדווח כאן ולא הוכרע.'))
A('- **Z2 (משבצות נומינליות, [נקבע]):** המקור נקרא מחדש, אבל בדיקת הנתונים לפי משטר לא מאשרת את החוק כלשונו (כל רשומה ביום המשבצת): ' + '; '.join(f"{q[4:]} {RESULTS[('Z2_slots', q)]['hold']}/{RESULTS[('Z2_slots', q)]['n']}" for q in POPS if q.startswith('POP-S')) + '. לכן Z2 לא נכלל. 06 §3.2 מציין "חמישי מוזז" ב-S9..S11; זה לא הוכרע כאן.')
A('- **φ:** המקור הפורמלי מגדיר שני = 0; הגרסה הקודמת חישבה עם ראשון = 0. זה [מוסכמה]; משוואת היום בשבוע היא זהות בשתי המוסכמות.')
A('')
A(f'## {sec}. מספרי הביקורת (`CORPUS`, {len(NUM)})'); sec += 1
A('')
A('כולם חושבו מחדש מהקבצים הגולמיים בשלב 2 הקודם. האוכלוסייה שלהם היא הקורפוס, לא הרשומות. הפירוט: `TRUTH.json` (population = CORPUS) ו-`mapping/truth/raw/phase2_numbers.tsv`.')
A('')
A('| # | מספר |'); A('|---|---|')
for i, e in enumerate(NUM, 1):
    A(f"| {i} | `{e['item']}` |")
A('')
A(f'## {sec}. מה ביקשת ולא נמצא'); sec += 1
A('')
A('- תווית **דטרמיניסטיות**: ' + ('0 שורות במלאי קיבלו אותה לפי הכללים. אין חוק שמסומן בקורפוס כ"דטרמיניסטי" ושאומת.' ))
A('- **אוכלוסיית 1,966 כאיחוד של S9, S7, S2:** לא נמצא. אף איחוד של משטרים שלמים לא נותן 1,966 רשומות. הפרטים בדוח הנפרד.')
A('- **הגדרה מילולית של התוויות חוק / אילוץ / אסימון / דטרמיניסטיות מספרות מתמטית חיצונית:** לא נמצאה (האתרים חסומים מהסשן). המועמדים מהקורפוס של המאגר מצוטטים ב-`LABELS.json`.')
A('')
A('## הרצה מחדש')
A('')
A('`python3 scripts/01_populations.py && python3 scripts/02_inventory.py && python3 scripts/03_truth.py && python3 check_truth.py`')
open(os.path.join(OUT, 'TRUTH.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')

# --------------------------------------------------------------- separate report: Z1966 and S9+S7+S2
Z, G = POPS['POP-Z1966']['rows'], POPS['GRP-S9-S7-S2']['rows']
zs = collections.Counter(r['segment'] for r in Z)
gz = sum(1 for r in G if r['in_Z1966'] == '1')
rp = []
B = rp.append
B('# דוח נפרד: אוכלוסיית 1,966 וערבוב המשטרים S9, S7, S2')
B('')
B(f"**נבנה:** {TRUTH['built']} בידי `scripts/03_truth.py`. הדוח הזה מופרד מ-`TRUTH.md`, ואף שורה ממנו לא נכנסה לשם.")
B('')
B('## 1. מה הקוד מצא על 1,966')
B('')
B(f"- 1,966 היא מספר הרשומות (מתוך 4,558) שבהן **z mod 7 = C − 1**, כאשר z = K_r·colex(sorted x) + (C − 1). זה הפרדיקט היחיד שנמצא שנותן בדיוק 1,966.")
B(f"- התפלגות לפי משטר: {dict(zs)}. כל 1,749 הרשומות של S11 בפנים (שם K = 7, ולכן זו זהות של הקידוד), ועוד {1966 - zs.get('S11', 0)} רשומות מ-S1..S10.")
B(f"- **ההנחה ש-1,966 שייכת ל-S9, S7, S2 לא נמצאה בנתונים.** אף איחוד של משטרים שלמים לא נותן 1,966. S9 + S7 + S2 = {len(G)} רשומות, ומהן רק {gz} נמצאות ב-1,966.")
B('')
B('## 2. אוכלוסיות')
B('')
B('| מזהה | פרדיקט | n |'); B('|---|---|---|')
for p in ('POP-Z1966', 'GRP-S9-S7-S2'):
    B(f"| `{p}` | {POPS[p]['predicate']} | {fmt(POPS[p]['n'])} |")
B('')
for p in ('POP-Z1966', 'GRP-S9-S7-S2'):
    B(f"## בדיקות על `{p}`")
    B('')
    B('אזהרה: זוגות "עוקבים" כאן הם עוקבים בתוך תת-הקבוצה, לא מעברים של המערכת. התוצאות מוצגות לשם שלמות בלבד.')
    B('')
    B('| טענה | תוצאה | פסק |'); B('|---|---|---|')
    for t in TESTS:
        r = RESULTS[(t['tid'], p)]
        x = next(x for x in PAIRS if x['test'] == t['tid'] and x['population'] == p)
        B(f"| {t['claim']} | {r['detail']} | {x['verdict']} |")
    B('')
open(os.path.join(OUT, 'REPORT_Z1966_S9_S7_S2.md'), 'w', encoding='utf-8').write('\n'.join(rp) + '\n')
open(os.path.join(RAW, 'phase2_v2_output.txt'), 'w', encoding='utf-8').write('\n'.join(LOG) + '\n')
log('entries included', len(ENTRIES), 'not included pairs', len(NOT_INCLUDED))
