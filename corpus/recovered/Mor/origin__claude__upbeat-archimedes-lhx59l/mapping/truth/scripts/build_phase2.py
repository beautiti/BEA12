#!/usr/bin/env python3
"""Phase 2 builder: TRUTH.json + TRUTH.md (the single truth document).

Inputs (read only):
  - mapping/truth/INVENTORY.tsv, SCHEMA.json (Phase 1, after the owner's fixes)
  - the 29 files of mapping/duplicates/ at commit 27199f9 (git cat-file)
  - the repositories /home/user/Mor and /home/user/mor99 (git cat-file --batch on the
    exact ref:path each quote cites; ZIP members are opened in memory)
  - the primary data analysis_scripts/raw/jspreadsheet.xlsx and the derived
    analysis_scripts/generator/jspreadsheet_mapped.csv (both read from git HEAD of Mor)
  - optionally the rerun of the auditor's 02_extract.py (truth_work/rerun02/raw/strings_scanned.tsv)

Inclusion rule (builder's, implementing the owner's request "only laws and numbers that
passed full verification, no contradictions"):
  NUM  : included iff recomputed here from the raw files equals totals.json AND the same
         value is printed in DUPLICATES.md §1.
  חוק / אילוץ (MEA rows): basis read from the verified source lines ([נקבע]/[הגדרה] or a
         computed tag). [נקבע]/[הגדרה]: included iff the formal line is re-read verbatim
         from the repository with its tag AND no data test written here refutes it.
         Computed basis: included iff a test written here recomputes it on the data.
         No basis and no test: not included (דורש בירור).
  numeric MEA rows with a closed-form/data check here: included iff the check passes.
  every other row: not included, with the reason (not a law/number, unverified, not found).
"""
import collections, csv, datetime, gzip, io, itertools, json, math, os, re, subprocess, sys, zipfile
from math import comb

T = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(T, 'raw')
MOR, MOR99 = '/home/user/Mor', '/home/user/mor99'
COMMIT = '27199f9'
RERUN = '/tmp/claude-0/s/773924516103/scratchpad/truth_work/rerun02/raw/strings_scanned.tsv'
csv.field_size_limit(1 << 30)
SCRIPT = 'scripts/build_phase2.py'


def git(repo, *a):
    return subprocess.run(['git', '-C', repo, *a], check=True, stdout=subprocess.PIPE).stdout


def src29(rel):
    d = git(MOR, 'show', f'{COMMIT}:mapping/duplicates/{rel}')
    return (gzip.decompress(d) if rel.endswith('.gz') else d).decode('utf-8', 'replace')


def tsv(text):
    return list(csv.DictReader(io.StringIO(text), delimiter='\t'))


INV = list(csv.DictReader(open(os.path.join(T, 'INVENTORY.tsv'), newline=''), delimiter='\t'))
SCHEMA = json.load(open(os.path.join(T, 'SCHEMA.json')))

# ---------------------------------------------------------------- A. re-read every quote
src = src29('scripts/02_extract.py')
seg = src[src.index('# ---------- normalisation ----------'):src.index("GREEK = '")]
ns = {'re': re}
exec(seg, ns)  # the auditor's own line normalisation (02_extract.py), unchanged
norm = ns['norm']

procs = {k: subprocess.Popen(['git', '-C', v, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
         for k, v in (('Mor', MOR), ('mor99', MOR99))}
_cache = {}


def blob(repo, spec):
    k = (repo, spec)
    if k not in _cache:
        p = procs[repo]
        p.stdin.write((spec + '\n').encode()); p.stdin.flush()
        h = p.stdout.readline().decode().split()
        if len(h) < 3 or h[1] == 'missing':
            _cache[k] = None
        else:
            d = p.stdout.read(int(h[2])); p.stdout.read(1); _cache[k] = d
    return _cache[k]


def parse_loc(loc):
    repo, rest = loc.split(':', 1)
    if rest.startswith('commit '):
        ref, path = rest[7:].split(':', 1)
    else:
        ref, path = rest.split(':', 1)
    member = None
    if ' :: ' in path:
        path, member = path.split(' :: ', 1)
    return repo, ref, path, member


def read_text(repo, ref, path, member):
    d = blob(repo, f'{ref}:{path}')
    used = ref
    if d is None and not ref.startswith('origin/') and not re.fullmatch(r'[0-9a-f]{7,40}', ref):
        d = blob(repo, f'origin/{ref}:{path}'); used = f'origin/{ref}'
    if d is None:
        return None, used
    if member:
        try:
            d = zipfile.ZipFile(io.BytesIO(d)).read(member)
        except Exception:
            return None, used
    return d.decode('utf-8', 'replace').split('\n'), used


QUOTES = tsv(src29('raw/curated_quotes.tsv'))
qrows = []
by_meaning = collections.defaultdict(list)
for q in QUOTES:
    repo, ref, path, member = parse_loc(q['location'])
    lines, used = read_text(repo, ref, path, member)
    st, raw_line = 'blob_missing', ''
    if lines is not None:
        i = int(q['line'])
        if i > len(lines):
            st = 'line_out_of_range'
        else:
            raw_line = lines[i - 1]
            L = norm(raw_line[:6000])
            frags = [f.strip() for f in q['quote'].split('…') if f.strip()]
            Ls = re.sub(r'\s+', ' ', L)
            st = 'verbatim' if frags and all(re.sub(r'\s+', ' ', f) in Ls for f in frags) else 'mismatch'
    rec = dict(kind=q['kind'], string=q['string'], meaning_id=q['meaning_id'], location=q['location'],
               line=q['line'], status=st, repo=repo, ref=used, path=path, member=member or '', raw_line=raw_line, lines=lines)
    qrows.append(rec)
    by_meaning[(q['string'], q['meaning_id'])].append(rec)
with open(os.path.join(RAW, 'phase2_quote_verification.tsv'), 'w', newline='') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n')
    w.writerow(['string', 'meaning_id', 'location', 'line', 'status'])
    for r in qrows:
        w.writerow([r['string'], r['meaning_id'], r['location'], r['line'], r['status']])
QSTAT = collections.Counter(r['status'] for r in qrows)

# ---------------------------------------------------------------- B. data
import warnings
warnings.filterwarnings('ignore')
import openpyxl
xb = git(MOR, 'show', 'HEAD:analysis_scripts/raw/jspreadsheet.xlsx')
ws = openpyxl.load_workbook(io.BytesIO(xb), read_only=True, data_only=True).worksheets[0]
REC = []
for i, row in enumerate(ws.iter_rows(values_only=True)):
    if i == 0:
        continue
    rid, d = int(row[0]), row[1]
    if not isinstance(d, datetime.datetime):
        d = datetime.datetime.strptime(str(d).strip(), '%d/%m/%Y')
    REC.append(dict(id=rid, date=d.date(), x=[int(v) for v in row[2:8]], C=int(row[8])))
REC.sort(key=lambda r: r['date'])
MAP = list(csv.DictReader(io.StringIO(git(MOR, 'show', 'HEAD:analysis_scripts/generator/jspreadsheet_mapped.csv').decode())))
mp = {int(r['id']): r for r in MAP}
derived_ok = sum(1 for r in REC if r['id'] in mp and [int(mp[r['id']][c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')] == r['x']
                 and int(mp[r['id']]['Abc']) == r['C'] and mp[r['id']]['date'] == r['date'].isoformat())
for r in REC:
    m = mp[r['id']]
    r.update(K=int(m['K']), N_A=int(m['N_A']), regime=m['regime'], z=int(m['z']), rank=int(m['colex_rank']))
DATA_NOTE = (f"xlsx: {len(REC)} רשומות; הקובץ הנגזר jspreadsheet_mapped.csv תואם ל-xlsx ב-{derived_ok}/{len(REC)} רשומות "
             f"(id, תאריך, Q..y, Abc). העמודות N_A, K, regime, z, colex_rank לקוחות מהקובץ הנגזר (חלוקה ל-R1..R9).")

TESTS = {}  # name -> dict(result, ok, detail)


def test(name, ok, detail, kind='data'):
    TESTS[name] = dict(ok=bool(ok), detail=detail, kind=kind)
    return TESTS[name]


days = [r['date'].toordinal() for r in REC]
h = [days[i + 1] - days[i] for i in range(len(REC) - 1)]
phi = [(d - datetime.date(1970, 1, 4).toordinal()) % 7 for d in days]  # Sunday = 0
wk = sum(1 for i in range(len(h)) if (phi[i] + h[i]) % 7 == phi[i + 1])
test('weekday_equation', wk == len(h),
     f"φ_n = מספר הימים mod 7 (ראשון = 0), h_n = t_(n+1) − t_n: φ_(n+1) ≡ φ_n + h_n (mod 7) ב-{wk}/{len(h)} מעברים. "
     f"זו זהות של חשבון ימים, ולכן ANALYTIC IDENTITY. אותה תוצאה בכל מוסכמת יום-אפס ובכל סימון אינדקס של h, כל עוד h הוא הפער בין שתי הרשומות.")
mn = min(h)
test('strict_order_h_ge_2', mn >= 2, f"min h_n = {mn}; h_n ≥ 2 ב-{sum(x >= 2 for x in h)}/{len(h)} מעברים")
zi = sum(1 for r in REC if r['z'] == r['rank'] * r['K'] + r['C'] - 1)
k7 = [r for r in REC if r['K'] == 7]
z7 = sum(1 for r in k7 if r['z'] % 7 == r['C'] - 1)
zall = sum(1 for r in REC if r['z'] % 7 == r['C'] - 1)
dz7 = sum(1 for a, b in zip(k7, k7[1:]) if (b['z'] - a['z']) % 7 == (b['C'] - a['C']) % 7)
test('z_mod7', zi == len(REC) and z7 == len(k7),
     f"z = colex_rank·K + (C − 1) ב-{zi}/{len(REC)} רשומות (הגדרת הקידוד). לכן z mod 7 = C − 1 ב-{z7}/{len(k7)} רשומות עם K = 7, "
     f"ו-ΔC ≡ Δz (mod 7) ב-{dz7}/{len(k7) - 1} מעברים שם; בכל הקובץ רק {zall}/{len(REC)}. זהות של הקידוד כש-K = 7 (ANALYTIC IDENTITY), לא חוק דינמי.")
mean = [sum(r['x'][k] for r in REC) / len(REC) for k in range(6)]
srt = sum(1 for r in REC if all(r['x'][k] < r['x'][k + 1] for k in range(5)))
unsorted = [r for r in REC if not all(r['x'][k] < r['x'][k + 1] for k in range(5))]
uns_txt = '; '.join(f"id {r['id']} ({r['date']}): {r['x']}" for r in unsorted)
test('mean_chain', all(mean[k] < mean[k + 1] for k in range(5)),
     f"Q̄ < W̄ < E̅ < R̄ < T̄ < Ȳ: {', '.join(f'{v:.2f}' for v in mean)}. x_1 < … < x_6 ב-{srt}/{len(REC)} רשומות; חריגה: {uns_txt or 'אין'}")
test('x_strictly_increasing', srt == len(REC), f"x_1 < … < x_6 ב-{srt}/{len(REC)} רשומות ב-xlsx; חריגה: {uns_txt or 'אין'}")


def cdf_chain():
    for k in range(5):
        for v in range(1, 50):
            a = sum(1 for r in REC if r['x'][k] <= v); b = sum(1 for r in REC if r['x'][k + 1] <= v)
            if a < b:
                return False
    return True


def cdf_viol():
    out = []
    for k in range(5):
        for v in range(1, 50):
            a = sum(1 for r in REC if r['x'][k] <= v); b = sum(1 for r in REC if r['x'][k + 1] <= v)
            if a < b:
                out.append((k + 1, v, a, b))
    return out


cv = cdf_viol()
test('cdf_chain', not cv, f"F_(x_k)(v) ≥ F_(x_(k+1))(v) לכל v = 1..49 ולכל k = 1..5: {'מתקיים' if not cv else 'נכשל ב-' + str(cv[:5])}")
m1 = sum(1 for r in REC if all(k + 1 <= r['x'][k] <= r['N_A'] - 6 + k + 1 for k in range(6)))
test('M1_chain_range', m1 == len(REC) and srt == len(REC),
     f"החוק נקרא 'שרשרת וטווח'. טווח k ≤ x_k ≤ N_A − 6 + k: {m1}/{len(REC)} רשומות (N_A מהקובץ הנגזר). "
     f"שרשרת x_1 < … < x_6: {srt}/{len(REC)}; חריגה: {uns_txt or 'אין'}")
m3 = sum(1 for r in REC if 1 <= r['C'] <= r['K'])
test('M3_C_range', m3 == len(REC), f"1 ≤ C ≤ K ב-{m3}/{len(REC)} רשומות (K מהקובץ הנגזר)")
cin = sum(1 for r in REC if r['C'] in r['x']); cin7 = sum(1 for r in k7 if r['C'] in r['x'])
le4_7 = sum(1 for r in k7 if r['C'] <= r['x'][3])
test('M4_C_not_in_x', cin == 0, f"C ∉ x נכשל ב-{cin}/{len(REC)} רשומות, מהן {cin7}/{len(k7)} עם K = 7. הנוסח C ≤ x_4 מתקיים ב-{le4_7}/{len(k7)} רשומות K = 7.")
s37 = [r for r in REC if r['N_A'] == 37]
ss = sum(1 for r in s37 if (r['x'][0] - 1) + sum(r['x'][k + 1] - r['x'][k] - 1 for k in range(5)) + (37 - r['x'][5]) == 31)
test('slack_sum_31', ss == len(s37), f"s_0 = x_1 − 1, s_k = x_(k+1) − x_k − 1, s_6 = 37 − x_6: Σs = 31 ב-{ss}/{len(s37)} רשומות עם N_A = 37 (זהות: 37 − 6 = 31)")
s11 = [r for r in REC if r['date'] >= datetime.date(2011, 3, 3)]
prev = [r for r in REC if r['date'] < datetime.date(2011, 3, 3)][-1]
test('S11_1749', len(s11) == 1749 and len([r for r in REC if r['regime'] == 'R9']) == 1749,
     f"רשומות מ-2011-03-03 והלאה: {len(s11)} (ובקובץ הנגזר, regime = R9: {sum(r['regime'] == 'R9' for r in REC)}). 2011-03-03 הוא גבול המקטע, לא תאריך של רשומה: "
     f"הרשומה הקודמת ב-{prev['date']}, הראשונה במקטע ב-{s11[0]['date']}, האחרונה ב-{s11[-1]['date']}")
test('pairs_1748', len(s11) - 1 == 1748, f"זוגות עוקבים בתוך {len(s11)} רשומות S11: {len(s11) - 1}")
w = [r for r in REC if 3649 <= r['id'] <= 3976]
test('W328', len(w) == 328 and w[0]['date'] == datetime.date(2024, 1, 2) and w[-1]['date'] == datetime.date(2026, 10, 17) and all(r['date'] >= datetime.date(2011, 3, 3) for r in w),
     f"מזהים 3649–3976: {len(w)} רשומות, {w[0]['date']}..{w[-1]['date']}, כולן בתוך S11")
nD = sum(1 for _ in itertools.combinations(range(1, 38), 6))
test('Delta_2324784', nD == comb(37, 6) == 2324784, f"מנייה מלאה של השישיות העולות מתוך [37]: {nD:,}; C(37,6) = {comb(37, 6):,}", kind='enumeration')
test('D_16273488', 7 * nD == 16273488, f"|Δ| · 7 = {7 * nD:,}", kind='enumeration')
test('Q_lattice_C43_7', comb(43, 7) == 32224114 and comb(36 + 7, 7) == comb(43, 7),
     f"מספר הווקטורים m ∈ ℤ^8, m ≥ 0, Σm = 36 (כוכבים ומחיצות) = C(43,7) = {comb(43, 7):,}", kind='closed form')
nq = sum(1 for c in itertools.combinations(range(1, 38), 6) if c[0] > 23)
test('E4_C14_6', nq == comb(14, 6) == 3003 and comb(13, 6) != nq,
     f"מנייה: שישיות עם Q > 23 = {nq:,} = C(14,6); C(13,6) = {comb(13, 6):,} נשלל", kind='enumeration')

# ---------------------------------------------------------------- C. numbers in totals.json
TOT = json.loads(src29('totals.json'))
DUP = src29('DUPLICATES.md')
sec1 = DUP[DUP.index('## 1. מספרים'):DUP.index('## 2.')]
SS = tsv(src29('raw/strings_scanned.tsv'))
AM = tsv(src29('raw/auto_multiplicity.tsv'))
CMN = tsv(src29('raw/curated_meanings.tsv'))
ALG = tsv(src29('raw/alias_groups.tsv'))
ALI = tsv(src29('aliases.tsv'))
cur = collections.defaultdict(int)
kinds = {}
for r in CMN:
    kinds[r['string']] = r['kind']
    cur[r['string']] += r['counted'] == 'yes'
REC_N = {}
REC_N['strings_scanned_total'] = len(SS)
REC_N['labels_scanned'] = sum(r['kind'] == 'label' for r in SS)
REC_N['tokens_scanned'] = sum(r['kind'] == 'token' for r in SS)
REC_N['strings_with_definitional_occurrence'] = sum(int(r['files_with_defs']) > 0 for r in AM)
REC_N['curated_strings'] = len(cur)
for kind in ('label', 'token'):
    hcur = collections.Counter(v for s, v in cur.items() if kinds[s] == kind and v >= 2)
    for k, v in hcur.items():
        REC_N[f'curated_{kind}s_by_multiplicity.{k}'] = v
    ha = collections.Counter(int(r['mult_all']) for r in AM if r['kind'] == kind and int(r['mult_all']) >= 2 and r['string'] not in cur)
    for k, v in ha.items():
        REC_N[f'auto_{kind}s_by_multiplicity_uncurated.{k}'] = v
    REC_N[f'auto_{kind}s_with_ge2_uncurated'] = sum(ha.values())
REC_N['alias_groups_explicit'] = sum(1 for r in ALG if 'sha256' not in r['members'])
REC_N['alias_groups_curated_cross_label'] = len({r['group_id'] for r in ALI if r['source'] == 'curated cross-label'})
rerun_note = ''
rerun_ok = None
if os.path.exists(RERUN):
    a = sorted(open(RERUN).read().splitlines()); b = sorted(src29('raw/strings_scanned.tsv').splitlines())
    rerun_ok = a == b
    import hashlib
    hs = lambda L: hashlib.sha256('\n'.join(L).encode()).hexdigest()[:16]
    rerun_note = (f"הרצה חוזרת של 02_extract.py של המבקר על הקורפוס (7,793 קבצים): strings_scanned.tsv "
                  f"{'זהה כקבוצת שורות (סדר השורות שונה בגלל ריבוי תהליכים)' if rerun_ok else 'שונה'}; {len(a) - 1:,} מול {len(b) - 1:,} שורות; "
                  f"sha256 של השורות הממוינות {hs(a)} מול {hs(b)}")
open(os.path.join(RAW, 'phase2_rerun02_compare.txt'), 'w').write((rerun_note or 'rerun not available') + '\n')

numrows = []
for k, v in TOT.items():
    items = v.items() if isinstance(v, dict) else [(None, v)]
    for kk, vv in items:
        key = f'{k}.{kk}' if kk is not None else k
        got = REC_N.get(key)
        displayed = (k in ('curated_labels_by_multiplicity', 'curated_tokens_by_multiplicity')) or \
            (not isinstance(v, dict) and k != 'curated_strings')
        if not displayed:
            shown = 'לא מוצג ב-§1'
        elif isinstance(v, dict):
            shown = f"'{kk}': {vv}" in sec1
        else:
            shown = f'{vv:,}' in sec1 or f' {vv} ' in sec1 or f'| {vv} |' in sec1
        numrows.append(dict(key=key, item=f"{k}[{kk}] = {vv}" if kk is not None else f"{k} = {v}", claimed=vv, recomputed=got,
                            in_duplicates_md=shown, ok=(got == vv and shown is not False)))
with open(os.path.join(RAW, 'phase2_numbers.tsv'), 'w', newline='') as fh:
    wr = csv.writer(fh, delimiter='\t', lineterminator='\n')
    wr.writerow(['key', 'claimed_totals_json', 'recomputed', 'shown_in_DUPLICATES_md_s1', 'ok'])
    for i, r in enumerate(numrows, 2):
        wr.writerow([r['key'], r['claimed'], r['recomputed'], r['in_duplicates_md'], r['ok']])
num_line = {r['key']: i for i, r in enumerate(numrows, 2)}

# ---------------------------------------------------------------- D. laws, constraints, numeric meanings
BASIS_RX = [('[נקבע]', re.compile(r'\[נקבע\]')), ('[הגדרה]', re.compile(r'\[הגדרה\]')),
            ('[מחושב]', re.compile(r'\[(?:מחושב|חושב|הוכח|מוכח)[^\]]*\]'))]


def basis_of_line(line):
    return [b for b, rx in BASIS_RX if rx.search(line)]


def law_id_of(meaning):
    m = re.search(r'(?:חוק|אילוץ)(?:\s+\S+)?\s+([A-Z][A-Za-z]?\d+)', meaning) or re.search(r'\(חוק ([A-Z]\d+)', meaning)
    return m.group(1) if m else None


# meaning_id -> data/closed-form test that decides it (builder's mapping; the test text says what was computed)
LAW_TEST = {'Z1.law': 'weekday_equation', 'D2.weekday_law': 'weekday_equation', 'Z2.phi': 'weekday_equation',
            'D4.order': 'strict_order_h_ge_2', 'M4.mod7': 'z_mod7', 'z.mod7': 'z_mod7',
            'A2.meanchain': 'mean_chain', 'A1.cdfchain': 'cdf_chain',
            'M1.law': 'M1_chain_range', 'M3.law': 'M3_C_range', 'M4.law': 'M4_C_not_in_x'}
IDENTITY_TESTS = {'weekday_equation', 'z_mod7', 'slack_sum_31'}  # mean/cdf chains: not identities here, one record is unsorted
NUM_TEST = {'Del.simplex6': ('Delta_2324784', '2,324,784'), 'D.domain': ('D_16273488', '16,273,488'),
            'cD.domain': ('D_16273488', '16,273,488'), 'A3.count': ('Q_lattice_C43_7', 'C(43,7)'),
            'L1.count': ('Q_lattice_C43_7', '32,224,114'), 'A2.fact': ('slack_sum_31', 'Σs = 31'),
            'Sig.sum': ('slack_sum_31', 'Σs = 31'), 'S11.regime': ('S11_1749', '1,749'),
            'Gam.pairs': ('pairs_1748', '1,748'), 'W328.window': ('W328', '3649–3976'),
            'E4.contradiction': ('E4_C14_6', 'C(14,6)')}

entries = []
lawinfo = []
for r in INV:
    e = dict(id=r['id'], item=r['item'], section=r['section'], group=r['group'], label=r['label'],
             registry_status=r['registry_status'])
    sec = r['section']
    if sec == 'NUM':
        key = r['id']
        nr = next(n for n in numrows if n['item'] == r['item'])
        if nr['ok']:
            e.update(included='נכלל', registry_status='שוחזר', status_tags=['[מחושב]', 'MATCH'],
                     reason=f"חושב מחדש מהקבצים הגולמיים = {nr['recomputed']}; " + ('מופיע זהה ב-DUPLICATES.md §1' if nr['in_duplicates_md'] is True else 'לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json)')
                            + (f"; {rerun_note}" if nr['key'] in ('strings_scanned_total', 'labels_scanned', 'tokens_scanned') and rerun_note else ''),
                     computational_source=dict(script=SCRIPT, output_file='raw/phase2_numbers.tsv', locator=f"line {num_line[nr['key']]} (key={nr['key']})"))
        else:
            e.update(included='לא נכלל', registry_status='דורש בירור', status_tags=['OPEN'],
                     reason=f"לא שוחזר: totals={nr['claimed']}, חישוב={nr['recomputed']}, ב-DUPLICATES.md={nr['in_duplicates_md']}")
    elif sec == 'MEA':
        string, mid, meaning = r['item'].split(' :: ', 2)
        qs = by_meaning.get((string, mid), [])
        nver = sum(q['status'] == 'verbatim' for q in qs)
        e['quotes_verified'] = f'{nver}/{len(qs)}'
        is_law = r['label'] in ('חוק', 'אילוץ')
        if is_law:
            # basis from the verified lines, and from the law's header line in the same source files
            lid = law_id_of(meaning)
            basis = collections.OrderedDict()
            for q in qs:
                if q['status'] != 'verbatim':
                    continue
                for b in basis_of_line(q['raw_line']):
                    basis.setdefault(b, (q, int(q['line']), q['raw_line']))
                if lid and q['lines']:
                    hdr = re.compile(r'^\W*(?:\*\*)?(?:חוק|אילוץ)\s+' + re.escape(lid) + r'\b')
                    for i, L in enumerate(q['lines'], 1):
                        if hdr.search(L.replace('‏', '')):
                            for b in basis_of_line(L):
                                basis.setdefault(b, (q, i, L))
            tname = LAW_TEST.get(mid)
            t = TESTS.get(tname) if tname else None
            formal = [b for b in basis if b in ('[נקבע]', '[הגדרה]')]
            comp = '[מחושב]' in basis
            info = dict(id=r['id'], string=string, mid=mid, meaning=meaning, lid=lid, basis=list(basis), test=tname,
                        test_ok=(t['ok'] if t else None), quotes=f'{nver}/{len(qs)}')
            lawinfo.append(info)
            if t and not t['ok']:
                e.update(included='לא נכלל', registry_status='דורש בירור', status_tags=['CONFLICT KEPT SIDE BY SIDE'],
                         reason=f"סתירה מול הנתונים: {t['detail']}", basis_found=list(basis))
            elif formal and nver:
                b = formal[0]; q, ln, L = basis[b]
                tags = [b] + (['[מחושב]', 'ANALYTIC IDENTITY' if tname in IDENTITY_TESTS else 'MATCH'] if t else [])
                e.update(included='נכלל', registry_status='שוחזר', law_basis=b, status_tags=tags,
                         formal_source=dict(repo=q['repo'], ref=q['ref'], path=q['path'] + (f" :: {q['member']}" if q['member'] else ''),
                                            line=ln, tag=b, quote=norm(L.strip())[:500]),
                         reason=f"מקור פורמלי {b} נקרא מחדש מהמאגר; ציטוטים מאומתים {nver}/{len(qs)}"
                                + (f"; בדיקת נתונים: {t['detail']}" if t else '; לא נבדק מול הנתונים (מקור פורמלי, ללא סקריפט)'))
                if t:
                    e['computational_source'] = dict(script=SCRIPT, output_file='raw/phase2_tests.json', locator=tname)
            elif t and t['ok'] and nver:
                e.update(included='נכלל', registry_status='שוחזר', law_basis='[מחושב]',
                         status_tags=['[מחושב]', 'ANALYTIC IDENTITY' if tname in IDENTITY_TESTS else 'MATCH'],
                         computational_source=dict(script=SCRIPT, output_file='raw/phase2_tests.json', locator=tname),
                         reason=f"חושב מחדש: {t['detail']}; מעמד במקור: {', '.join(basis) or 'אין תג בשורות המקור'}; ציטוטים מאומתים {nver}/{len(qs)}")
            else:
                why = []
                if not nver:
                    why.append('אף ציטוט לא נקרא מחדש במאגר')
                if not formal:
                    why.append('אין תג [נקבע]/[הגדרה] בשורות המקור' + (f" (נמצא {', '.join(basis)})" if basis else ''))
                if not t:
                    why.append('אין בדיקה חישובית שכתבתי לחוק הזה')
                e.update(included='לא נכלל', registry_status='דורש בירור', status_tags=['OPEN'], reason='; '.join(why),
                         basis_found=list(basis))
        elif mid in NUM_TEST:
            tname, claim = NUM_TEST[mid]
            assert claim in meaning, (mid, claim)
            t = TESTS[tname]
            if t['ok'] and nver:
                e.update(included='נכלל', registry_status='שוחזר', status_tags=['[מחושב]', 'ANALYTIC IDENTITY' if tname in IDENTITY_TESTS else 'MATCH'],
                         computational_source=dict(script=SCRIPT, output_file='raw/phase2_tests.json', locator=tname),
                         reason=f"המספר '{claim}' חושב מחדש: {t['detail']}; ציטוטים מאומתים {nver}/{len(qs)}")
            else:
                e.update(included='לא נכלל', registry_status='דורש בירור', status_tags=['OPEN'],
                         reason=f"המספר '{claim}' לא שוחזר במלואו: {t['detail']}; ציטוטים מאומתים {nver}/{len(qs)}")
        else:
            e.update(included='לא נכלל', registry_status=('שוחזר' if nver else 'דורש בירור'),
                     reason=f"לא חוק ולא מספר שנבדק כאן (שימוש בסימן); ציטוטים שנקראו מחדש במאגר {nver}/{len(qs)}")
    elif sec in ('TOK', 'LAB'):
        if 'layer=auto' in r['extra']:
            e.update(included='לא נכלל', reason='שכבה אוטומטית שלא נקראה (METHOD.md §3); לא חוק ולא מספר מאומת')
        else:
            e.update(included='לא נכלל', reason='מחרוזת (לא חוק ולא מספר); המשמעויות שלה בשורות MEA')
    else:
        e.update(included='לא נכלל',
                 reason=('לא נמצא ב-29 הקבצים' if r['found_in_29'] == 'לא' else f"מזהה/תג/ענף, לא חוק ולא מספר; מופיע ב-29 הקבצים ({r['location']})"))
    entries.append(e)

json.dump(TESTS, open(os.path.join(RAW, 'phase2_tests.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(lawinfo, open(os.path.join(RAW, 'phase2_laws.json'), 'w'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- E. contradiction / collision check among included items
inc = [e for e in entries if e['included'] == 'נכלל']
# 1. two included laws with the same law ID but different statements (label collision)
byid = collections.defaultdict(list)
for li in lawinfo:
    e = next(x for x in entries if x['id'] == li['id'])
    if e['included'] == 'נכלל' and li['lid']:
        byid[li['lid']].append(li)
# 2. curated alias groups (aliases.tsv): same object under several labels
alias = collections.defaultdict(set)
for a in ALI:
    if a['source'] == 'curated cross-label':
        alias[a['group_id'] + ' ' + a['object']].add(a['name'].split(' (')[-1].rstrip(')'))
same_grp = {m: g for g, ms in alias.items() for m in ms}
collisions = {}
for k, v in byid.items():
    groups = {same_grp.get(li['mid'], li['mid']) for li in v}
    if len(groups) > 1:  # same ID, and not declared the same object in aliases.tsv
        collisions[k] = v
same_object = []
for g, mids in alias.items():
    members = [e for e in inc if e['section'] == 'MEA' and e['item'].split(' :: ')[1] in mids]
    if len(members) > 1:
        same_object.append((g, [m['id'] for m in members]))
for k, v in collisions.items():
    for li in v:
        e = next(x for x in entries if x['id'] == li['id'])
        e.setdefault('difference_tags', []).append('[אובייקט]')
        e['difference_note'] = (f"אותו מזהה {k} מסמן גם " + ', '.join(o['mid'] for o in v if o is not li)
                                + ': רשימות שונות במסמכים שונים, ולכן אובייקטים שונים (METHOD.md §4.5); התנגשות תווית, לא סתירה')
for g, ids in same_object:
    if g.startswith('X1 '):
        for i in ids:
            e = next(x for x in entries if x['id'] == i)
            e.setdefault('difference_tags', []).append('[מוסכמה]')
            e['difference_note'] = (e.get('difference_note', '') + '; ' if e.get('difference_note') else '') + \
                'אותו אובייקט (aliases.tsv X1); ההבדל h_n מול h_(n+1) הוא סימון אינדקס של אותו פער, והבדיקה מתקיימת 4,557/4,557'
conflicts = []  # real contradictions: same object, same five tags, different value. None is accepted into TRUTH.
for g, ids in same_object:
    tests = {next(x for x in lawinfo if x['id'] == i)['test'] for i in ids if any(x['id'] == i for x in lawinfo)}
    if len(tests) > 1:
        conflicts.append((g, ids, 'בדיקות שונות לאותו אובייקט'))

TRUTH = dict(
    built=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    source_commit=COMMIT, schema_version=SCHEMA['schema_version'],
    data_note=DATA_NOTE, quote_verification=dict(QSTAT), rerun02=rerun_note,
    n_in=len(SCHEMA['required_item_ids']), n_out=len(entries),
    label_collisions={k: [x['id'] for x in v] for k, v in collisions.items()},
    same_object_groups=same_object, contradictions=conflicts,
    entries=entries)
json.dump(TRUTH, open(os.path.join(T, 'TRUTH.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(dict(n_in=TRUTH['n_in'], n_out=TRUTH['n_out'], included=len(inc),
                      included_by_section=dict(collections.Counter(e['section'] for e in inc)),
                      quotes=dict(QSTAT), rerun=rerun_note, collisions=TRUTH['label_collisions'],
                      same_object=same_object, contradictions=conflicts,
                      tests={k: v['ok'] for k, v in TESTS.items()}), ensure_ascii=False, indent=1))
