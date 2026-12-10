#!/usr/bin/env python3
"""Beni1 / step 00: fix the inputs.

1. The 29 files of mapping/duplicates/ are read from commit 27199f9 with git (not from the working tree),
   written to Beni1/inputs/duplicates_27199f9/ and hashed (git blob sha1 + sha256).
2. The raw source jspreadsheet.xlsx is parsed by this script (openpyxl, own parser), not via any earlier CSV.
3. The regime table (definition 3.2) is parsed verbatim from robot/06_LAWS_DEFINITIONS_S.md lines 422-432.
   Every raw row is assigned to exactly one regime by its date; N_A and K are taken from the table.
4. Output: Beni1/inputs/records.tsv (one row per raw record, sorted by date then id) and out/00_inputs_log.txt.

Run from the repository root:  python3 Beni1/scripts/00_inputs.py
Outside the repository (bundle) it reads Beni1/inputs/ only (the files are already there).
"""
import hashlib, os, subprocess, sys, csv, datetime as dt, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # .../Beni1
REPO = os.path.dirname(ROOT)
COMMIT = '27199f9'
INP = os.path.join(ROOT, 'inputs')
D29 = os.path.join(INP, 'duplicates_27199f9')
LOG = []
def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s)

def git(*args):
    return subprocess.run(['git', '-C', REPO] + list(args), capture_output=True, check=True).stdout

in_repo = os.path.isdir(os.path.join(REPO, '.git')) or os.path.isfile(os.path.join(REPO, '.git'))

# ---------- 1. the 29 files ----------
rows29 = []
if in_repo:
    full = git('rev-parse', COMMIT).decode().strip()
    log('commit', COMMIT, '=', full)
    ls = git('ls-tree', '-r', COMMIT, 'mapping/duplicates/').decode().splitlines()
    for line in ls:
        meta, path = line.split('\t', 1)
        _, typ, blob = meta.split()
        data = git('cat-file', 'blob', blob)
        rel = path[len('mapping/duplicates/'):]
        dst = os.path.join(D29, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, 'wb') as f: f.write(data)
        rows29.append((rel, blob, hashlib.sha256(data).hexdigest(), len(data)))
else:
    log('not inside a git repository: using inputs/ as shipped')
    for dp, _, fs in os.walk(D29):
        for fn in fs:
            p = os.path.join(dp, fn); data = open(p, 'rb').read()
            blob = hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()
            rows29.append((os.path.relpath(p, D29), blob, hashlib.sha256(data).hexdigest(), len(data)))
rows29.sort()
# verify git blob ids recomputed from the bytes
bad = 0
for rel, blob, sha, n in rows29:
    data = open(os.path.join(D29, rel), 'rb').read()
    if hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest() != blob: bad += 1
with open(os.path.join(ROOT, 'out', 'files29.tsv'), 'w') as f:
    f.write('path\tgit_blob_sha1\tsha256\tbytes\n')
    for r in rows29: f.write('\t'.join(map(str, r)) + '\n')
log('files from mapping/duplicates at', COMMIT, ':', len(rows29), '| blob-id mismatches:', bad)
assert len(rows29) == 29 and bad == 0

# ---------- 2. regime table, verbatim from 06 ----------
SRC06 = 'robot/06_LAWS_DEFINITIONS_S.md'
if in_repo:
    txt06 = open(os.path.join(REPO, SRC06), encoding='utf-8').read()
    blob06 = git('hash-object', SRC06).decode().strip()
    with open(os.path.join(INP, '06_LAWS_DEFINITIONS_S.md'), 'w', encoding='utf-8') as f: f.write(txt06)
else:
    txt06 = open(os.path.join(INP, '06_LAWS_DEFINITIONS_S.md'), encoding='utf-8').read()
    blob06 = hashlib.sha1(b'blob %d\0' % len(txt06.encode()) + txt06.encode()).hexdigest()
lines06 = txt06.split('\n')
REG = []
for ln in range(422, 433):
    s = lines06[ln - 1]
    cells = [c.strip() for c in s.strip().strip('|').split('|')]
    name, a, b, n, na, k = cells[0], cells[1], cells[2], int(cells[3].replace(',', '')), int(cells[4]), int(cells[5])
    REG.append(dict(name=name, start=a, end=b, n_stated=n, N_A=na, K=k, line=ln, verbatim=s,
                    m4_text=cells[8] if len(cells) > 8 else ''))
log('06 blob', blob06, '| regime rows parsed from lines 422-432:', [r['name'] for r in REG])
assert [r['name'] for r in REG] == ['S%d' % i for i in range(1, 12)]
with open(os.path.join(ROOT, 'out', 'regime_table_06.json'), 'w', encoding='utf-8') as f:
    json.dump(dict(source=SRC06, blob=blob06, rows=REG), f, ensure_ascii=False, indent=1)

# ---------- 3. raw xlsx ----------
XLSX_REL = 'analysis_scripts/raw/jspreadsheet.xlsx'
xl = os.path.join(REPO, XLSX_REL) if in_repo else os.path.join(INP, 'jspreadsheet.xlsx')
if in_repo:
    import shutil; shutil.copyfile(xl, os.path.join(INP, 'jspreadsheet.xlsx'))
xsha = hashlib.sha256(open(xl, 'rb').read()).hexdigest()
log('raw xlsx', XLSX_REL, 'sha256', xsha)
import warnings; warnings.filterwarnings('ignore')
import openpyxl
wb = openpyxl.load_workbook(xl, read_only=True, data_only=True)
ws = wb[wb.sheetnames[0]]
rows = list(ws.iter_rows(values_only=True))
hdr = [str(h).strip() if h is not None else '' for h in rows[0]]
log('sheet', wb.sheetnames[0], '| header', hdr, '| data rows', len(rows) - 1)
ci = {h: hdr.index(h) for h in ('Q', 'W', 'E', 'R', 'T', 'y', 'Abc')}
cid, cdate = hdr.index('מספר מזהה'), hdr.index('תאריך')
recs, skipped = [], 0
for r in rows[1:]:
    if r[ci['Q']] is None: skipped += 1; continue
    d = r[cdate]
    if isinstance(d, str):
        dd, mm, yy = d.strip().split('/'); d = dt.date(int(yy), int(mm), int(dd))   # dd/mm/yyyy (string cells)
    elif isinstance(d, dt.datetime): d = d.date()
    recs.append(dict(date=d, id=int(r[cid]), x=[int(r[ci[c]]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')], C=int(r[ci['Abc']])))
recs.sort(key=lambda z: (z['date'], z['id']))
log('records parsed', len(recs), '| skipped empty', skipped)
out_of_table, na_viol, k_viol = 0, 0, 0
for z in recs:
    ds = z['date'].isoformat(); z['seg'] = None
    for g in REG:
        if g['start'] <= ds <= g['end']:
            z['seg'], z['N_A'], z['K'] = g['name'], g['N_A'], g['K']; break
    if z['seg'] is None: out_of_table += 1; continue
    if max(z['x']) > z['N_A'] or min(z['x']) < 1: na_viol += 1
    if not 1 <= z['C'] <= z['K']: k_viol += 1
log('rows outside regime table', out_of_table, '| rows with x outside [1,N_A]', na_viol, '| rows with C outside [1,K]', k_viol)
cnt = {}
for z in recs: cnt[z['seg']] = cnt.get(z['seg'], 0) + 1
for g in REG:
    log('regime', g['name'], 'n_raw', cnt.get(g['name'], 0), 'n_stated_in_06', g['n_stated'],
        'MATCH' if cnt.get(g['name'], 0) == g['n_stated'] else 'MISMATCH')
log('total', sum(cnt.values()))
with open(os.path.join(INP, 'records.tsv'), 'w') as f:
    f.write('row\tdate\tid\tsegment\tN_A\tK\tx1\tx2\tx3\tx4\tx5\tx6\tC\n')
    for i, z in enumerate(recs, 1):
        f.write('\t'.join(map(str, [i, z['date'].isoformat(), z['id'], z['seg'], z['N_A'], z['K']] + z['x'] + [z['C']])) + '\n')
log('records.tsv sha256', hashlib.sha256(open(os.path.join(INP, 'records.tsv'), 'rb').read()).hexdigest())
# cross-check (read only) against the earlier CSV built by another agent; not used as input
oth = os.path.join(REPO, 'mapping/decisions/input_from_raw_S.csv')
if in_repo and os.path.exists(oth):
    o = list(csv.DictReader(open(oth)))
    same = sum(1 for a, b in zip(o, recs) if a['date'] == b['date'].isoformat() and int(a['id']) == b['id'] and a['segment'] == b['seg']
               and [int(a[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')] == b['x'] and int(a['Abc']) == b['C'])
    log('cross-check vs mapping/decisions/input_from_raw_S.csv (read only, not an input):', same, '/', len(recs), 'rows identical')
open(os.path.join(ROOT, 'out', '00_inputs_log.txt'), 'w').write('\n'.join(LOG) + '\n')
