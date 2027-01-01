#!/usr/bin/env python3
"""Phase 1 / step 1: regimes and populations, computed from the raw files only.

Inputs (read-only):
  RAW_CSV  = /home/user/Mor/mapping/decisions/input_from_raw_S.csv          (4,558 rows; column 'segment')
  XLSX     = git blob cd3e22b4e72c5bf6d070eea1030786a122d5293d
             (Mor, refs/heads/Titi:analysis_scripts/raw/jspreadsheet.xlsx), read with git cat-file
  TABLE_06 = git blob a565641e9f243993410c86739a95c613b1b1967d
             (Mor, claude/upbeat-archimedes-lhx59l:robot/06_LAWS_DEFINITIONS_S.md), definition 3.2, lines 420-432

What it checks, in code:
  (1) every CSV row equals the xlsx row with the same id in date, Q,W,E,R,T,y,Abc (the xlsx has NO segment column);
  (2) the segment of every row equals the regime whose date interval in the 06 §3.2 table contains its date,
      and N_A, K equal that table row;
  (3) counts per segment, compared to the counts written in the table;
  (4) the population of 1,966: which predicate yields it (z mod 7 = C-1 with z = K_r*colex(x)+(C-1)),
      and whether any union of whole segments has 1,966 records.
Outputs: ../populations/*.tsv, ../raw/populations_check.json, ../raw/populations_check.txt
"""
import csv, datetime as dt, hashlib, io, itertools, json, os, re, subprocess, sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..'))
POPDIR = os.path.join(OUT, 'populations'); os.makedirs(POPDIR, exist_ok=True)
RAWDIR = os.path.join(OUT, 'raw'); os.makedirs(RAWDIR, exist_ok=True)
REPO = '/home/user/Mor'
RAW_CSV = os.path.join(REPO, 'mapping/decisions/input_from_raw_S.csv')
XLSX_BLOB = 'cd3e22b4e72c5bf6d070eea1030786a122d5293d'
T06_BLOB = 'a565641e9f243993410c86739a95c613b1b1967d'
LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s)


def blob(b):
    return subprocess.run(['git', '-C', REPO, 'cat-file', 'blob', b], check=True, stdout=subprocess.PIPE).stdout


# ------------------------------------------------------------------ raw csv
raw_bytes = open(RAW_CSV, 'rb').read()
R = list(csv.DictReader(io.StringIO(raw_bytes.decode('utf-8'))))
log('RAW_CSV', RAW_CSV, 'rows', len(R), 'sha256', hashlib.sha256(raw_bytes).hexdigest())

# ------------------------------------------------------------------ xlsx
import warnings; warnings.filterwarnings('ignore')
import openpyxl
xb = blob(XLSX_BLOB)
log('XLSX blob', XLSX_BLOB, 'sha256', hashlib.sha256(xb).hexdigest(), 'bytes', len(xb))
ws = openpyxl.load_workbook(io.BytesIO(xb), read_only=True, data_only=True).worksheets[0]
xrows = list(ws.iter_rows(values_only=True))
hdr = [str(h).strip() if h is not None else '' for h in xrows[0]]
log('XLSX header', hdr)
assert not any('segment' in h.lower() or 'משטר' in h for h in hdr), 'xlsx unexpectedly has a regime column'
ix = {h: hdr.index(h) for h in ('Q', 'W', 'E', 'R', 'T', 'y', 'Abc')}
iid, idate = hdr.index('מספר מזהה'), hdr.index('תאריך')
X = {}
for r in xrows[1:]:
    if r[ix['Q']] is None:
        continue
    d = r[idate]
    if isinstance(d, str):
        dd, mm, yy = d.strip().split('/'); d = dt.date(int(yy), int(mm), int(dd))
    elif isinstance(d, dt.datetime):
        d = d.date()
    key = int(r[iid])
    X.setdefault(key, []).append(dict(date=d.isoformat(), **{c: int(r[ix[c]]) for c in ix}))
log('XLSX data rows', sum(len(v) for v in X.values()), 'distinct ids', len(X))
mism = []
for z in R:
    cand = X.get(int(z['id']), [])
    ok = any(c['date'] == z['date'] and all(c[k] == int(z[k]) for k in ix) for c in cand)
    if not ok:
        mism.append(z['id'])
log('CSV rows NOT equal to an xlsx row (id,date,Q..y,Abc):', len(mism), mism[:5])

# ------------------------------------------------------------------ 06 §3.2 table
t06 = blob(T06_BLOB).decode('utf-8').splitlines()
TAB = []
for ln in range(419, 433):  # lines 420..433 (1-based)
    m = re.match(r'^\| (S\d+) \| (\d{4}-\d\d-\d\d) \| (\d{4}-\d\d-\d\d) \| ([\d,]+) \| (\d+) \| (\d+) \| (\S+) \| ([^|]+) \| (.+) \|$', t06[ln])
    if m:
        TAB.append(dict(seg=m.group(1), frm=m.group(2), to=m.group(3), n_stated=int(m.group(4).replace(',', '')),
                        N_A=int(m.group(5)), K=int(m.group(6)), type=m.group(7), slots=m.group(8).strip(),
                        M4_text=m.group(9).strip(), line=ln + 1, raw=t06[ln]))
assert len(TAB) == 11, len(TAB)
log('06 §3.2 rows parsed:', len(TAB), 'lines', TAB[0]['line'], '..', TAB[-1]['line'])

bad_seg = []
for z in R:
    hit = [t for t in TAB if t['frm'] <= z['date'] <= t['to']]
    if len(hit) != 1 or hit[0]['seg'] != z['segment'] or hit[0]['N_A'] != int(z['N_A']) or hit[0]['K'] != int(z['K']):
        bad_seg.append(z['id'])
log('rows whose segment/N_A/K differ from the 06 §3.2 date table:', len(bad_seg), bad_seg[:5])


# ------------------------------------------------------------------ derived quantities
def derive(z):
    raw = [int(z[k]) for k in ('Q', 'W', 'E', 'R', 'T', 'y')]
    x = sorted(raw)
    C, K, NA = int(z['Abc']), int(z['K']), int(z['N_A'])
    rk = sum(comb(x[i] - 1, i + 1) for i in range(6))  # colex rank, 06 §6.7: Σ binom(x_k − 1, k)
    zr = K * rk + (C - 1)            # z with the regime's own K
    z7 = 7 * rk + (C - 1)            # z with K fixed to 7 (answer4q.py convention)
    j = sum(1 for v in x if v < C)    # 06 §6.4
    return dict(raw=raw, x=x, C=C, K=K, NA=NA, rank=rk, z_Kr=zr, z_7=z7, j=j,
                Cin=C in x, raw_increasing=all(a < b for a, b in zip(raw, raw[1:])),
                pred1966=(zr % 7 == C - 1), pred_z7=(z7 % 7 == C - 1))


D = [dict(z, **derive(z)) for z in R]
SEGS = [t['seg'] for t in TAB]
cnt = {s: sum(1 for d in D if d['segment'] == s) for s in SEGS}
log('records per segment:', cnt, 'total', sum(cnt.values()))
for t in TAB:
    if t['n_stated'] != cnt[t['seg']]:
        log('  table count differs', t['seg'], t['n_stated'], cnt[t['seg']])
log('table stated counts all equal to computed:', all(t['n_stated'] == cnt[t['seg']] for t in TAB))

p1966 = {s: sum(1 for d in D if d['segment'] == s and d['pred1966']) for s in SEGS}
n1966 = sum(p1966.values())
log('z mod 7 = C-1 (z = K_r*colex+C-1): total', n1966, 'per segment', p1966)
pz7 = {s: sum(1 for d in D if d['segment'] == s and d['pred_z7']) for s in SEGS}
log('z mod 7 = C-1 with K fixed to 7 (answer4q.py): total', sum(pz7.values()), 'per segment', pz7)
s11_identity = all(d['pred1966'] for d in D if d['segment'] == 'S11')
log('in S11 (K=7) the predicate holds for every record:', s11_identity)
non_s11 = [d for d in D if d['pred1966'] and d['segment'] != 'S11']
log('records outside S11 in the 1,966 set:', len(non_s11), 'all with C <= 7:', all(d['C'] <= 7 for d in non_s11))

# unions of whole segments whose size is 1,966
subs = [c for r in range(1, 12) for c in itertools.combinations(SEGS, r) if sum(cnt[s] for s in c) == 1966]
log('unions of whole segments with exactly 1,966 records:', len(subs), [list(c) for c in subs])
grp = ['S9', 'S7', 'S2']
log('S9+S7+S2 records:', sum(cnt[s] for s in grp), '; of them in the 1,966 set:', sum(p1966[s] for s in grp))

# other predicates evaluated per population (C ∉ x; M4 per table; raw order increasing)
def m4_table(d):
    t = next(t for t in TAB if t['seg'] == d['segment'])
    m = re.search(r'C ≤ x([₁₂₃₄₅₆])', t['M4_text'])
    if m:
        k = '₁₂₃₄₅₆'.index(m.group(1))
        return d['C'] <= d['x'][k]
    if t['M4_text'].startswith('C ∉ x'):
        return not d['Cin']
    return None


for d in D:
    d['m4_table'] = m4_table(d)

PRED = {
    'C∉x': lambda d: not d['Cin'],
    'C≤x₄ (sorted x)': lambda d: d['C'] <= d['x'][3],
    'C≤R (raw column R)': lambda d: d['C'] <= d['raw'][3],
    'M4 per own regime row of 06 §3.2': lambda d: d['m4_table'] is True,
    'z mod 7 = C−1 (z=K_r·colex+C−1)': lambda d: d['pred1966'],
    'raw Q<W<E<R<T<y': lambda d: d['raw_increasing'],
}
POPS = [('ALL', 'כל הרשומות, S1..S11', lambda d: True)] + \
       [(s, f'segment == {s}', (lambda s: lambda d: d['segment'] == s)(s)) for s in SEGS] + \
       [('Z1966', 'z mod 7 = C−1, z = K_r·colex(sorted x) + (C−1), על כל 4,558', lambda d: d['pred1966'])]
pred_table = []
for pid, pdef, pf in POPS:
    sub = [d for d in D if pf(d)]
    row = dict(population=pid, predicate=pdef, n=len(sub))
    for pn, pp in PRED.items():
        row[pn] = sum(1 for d in sub if pp(d))
    pred_table.append(row)
with open(os.path.join(RAWDIR, 'predicates_by_population.tsv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(pred_table[0]), delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(pred_table)
for r in pred_table:
    log('pred', r)

# ------------------------------------------------------------------ write population files
COLS = ['date', 'id', 'segment', 'N_A', 'K', 'Q', 'W', 'E', 'R', 'T', 'y', 'Abc', 'x_sorted', 'colex_rank', 'z_Kr', 'j',
        'C_in_x', 'M4_own_regime_06', 'in_Z1966']


def dump(name, rows, header_lines):
    p = os.path.join(POPDIR, name)
    with open(p, 'w', newline='', encoding='utf-8') as f:
        for h in header_lines:
            f.write('# ' + h + '\n')
        w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(COLS)
        for d in rows:
            w.writerow([d['date'], d['id'], d['segment'], d['N_A'], d['K'], *d['raw'], d['C'], ' '.join(map(str, d['x'])),
                        d['rank'], d['z_Kr'], d['j'], int(d['Cin']), {True: 1, False: 0, None: ''}[d['m4_table']], int(d['pred1966'])])
    return p


SRC = f'מקור: input_from_raw_S.csv sha256={hashlib.sha256(raw_bytes).hexdigest()}; אומת מול xlsx blob {XLSX_BLOB}; segment לפי טבלת 06 §3.2 (blob {T06_BLOB} שורות 422-432)'
dump('POP_ALL_4558.tsv', D, ['אוכלוסייה POP-ALL: כל הרשומות במשטרים S1..S11', f'n={len(D)}', SRC])
for t in TAB:
    s = t['seg']
    dump(f'POP_{s}.tsv', [d for d in D if d['segment'] == s],
         [f'אוכלוסייה POP-{s}: segment == {s} (תאריך בקטע {t["frm"]}..{t["to"]}, N_A={t["N_A"]}, K={t["K"]})', f'n={cnt[s]}', SRC])
dump('POP_Z1966.tsv', [d for d in D if d['pred1966']],
     ['אוכלוסייה POP-Z1966: הרשומות מתוך 4,558 שבהן z mod 7 = C−1, z = K_r·colex(sorted x) + (C−1)', f'n={n1966}',
      'אינה מוגדרת על ידי פרדיקט של משטר (ראו raw/populations_check.txt)', SRC])
dump('GROUP_S9_S7_S2.tsv', [d for d in D if d['segment'] in grp],
     ['קבוצה GRP-S9-S7-S2: segment ∈ {S9, S7, S2} (ערבוב משטרים, לבקשתך בדוח נפרד)', f'n={sum(cnt[s] for s in grp)}', SRC])

res = dict(raw_csv=RAW_CSV, raw_sha256=hashlib.sha256(raw_bytes).hexdigest(), xlsx_blob=XLSX_BLOB,
           xlsx_sha256=hashlib.sha256(xb).hexdigest(), xlsx_has_regime_column=False,
           csv_rows=len(R), csv_rows_not_matching_xlsx=len(mism), rows_not_matching_06_table=len(bad_seg),
           table06=[{k: t[k] for k in ('seg', 'frm', 'to', 'n_stated', 'N_A', 'K', 'type', 'slots', 'M4_text', 'line')} for t in TAB],
           counts=cnt, total=sum(cnt.values()), z1966_total=n1966, z1966_by_segment=p1966,
           z7fixed_total=sum(pz7.values()), z7fixed_by_segment=pz7, s11_predicate_holds_all=s11_identity,
           segment_unions_with_1966=[list(c) for c in subs],
           group_S9_S7_S2=dict(n=sum(cnt[s] for s in grp), in_Z1966=sum(p1966[s] for s in grp),
                               by_segment={s: dict(n=cnt[s], in_Z1966=p1966[s]) for s in grp}),
           predicates_by_population=pred_table)
json.dump(res, open(os.path.join(RAWDIR, 'populations_check.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(os.path.join(RAWDIR, 'populations_check.txt'), 'w', encoding='utf-8').write('\n'.join(LOG) + '\n')
