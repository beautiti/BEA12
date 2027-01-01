"""Build verify.py's RAW input directly from jspreadsheet.xlsx (own parser, openpyxl), not via the repo pipeline.
import warnings; warnings.filterwarnings("ignore")
Fields date,id,Q..y,Abc come from the xlsx cells. segment/N_A/K come from a partition table given on the command line:
  S = 06 §3.2 table (06:420-432, text of the source)   R = stage1 PARAMS (regimes_side_by_side.tsv rows 'stage1 PARAMS')
For R, N_A and K are written twice: as stated by stage1 (R_stated) and as raw max per regime (R_rawmax).
Usage: build_input_from_raw.py <xlsx> <S|R_stated|R_rawmax> <out.csv>"""
import sys, csv, datetime as dt, openpyxl, hashlib
xlsx, part, out = sys.argv[1:4]
S_TAB = [('S1','1968-09-03','1971-11-30',39,39),('S2','1971-12-07','1971-12-21',36,8),('S3','1972-01-04','1982-01-12',39,39),
 ('S4','1982-01-19','1986-06-10',40,40),('S5','1986-06-17','1990-11-06',42,42),('S6','1990-11-13','1993-09-07',45,45),
 ('S7','1993-09-14','2000-07-04',49,49),('S8','2000-07-08','2004-03-09',45,45),('S9','2004-03-12','2009-02-24',34,10),
 ('S10','2009-02-28','2011-03-01',37,8),('S11','2011-03-05','2026-11-07',37,7)]
R_TAB = []
for r in csv.DictReader(open('../provenance/regimes_side_by_side.tsv'), delimiter='\t'):
    if r['source'] == 'stage1 PARAMS': R_TAB.append((r['name'], r['from'], r['to'], int(r['N_A_stated']), int(r['K_stated'])))
tab = S_TAB if part == 'S' else R_TAB
wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True); ws = wb[wb.sheetnames[0]]
rows = list(ws.iter_rows(values_only=True)); hdr = [str(h).strip() if h is not None else '' for h in rows[0]]
ix = {h: hdr.index(h) for h in ('Q','W','E','R','T','y','Abc')}
dcol = [i for i, h in enumerate(hdr) if h.lower() in ('date', 'תאריך')]
icol = [i for i, h in enumerate(hdr) if h.lower() in ('id', 'מספר מזהה')]
print('header:', hdr, 'date col', dcol, 'id col', icol, file=sys.stderr)
recs = []
for r in rows[1:]:
    if r[ix['Q']] is None: continue
    d = r[dcol[0]]
    if isinstance(d, str): dd, mm, yy = d.strip().split('/'); d = dt.date(int(yy), int(mm), int(dd))   # day/month/year (ASSUMPTIONS 4)
    elif isinstance(d, dt.datetime): d = d.date()
    recs.append(dict(date=d.isoformat(), id=int(r[icol[0]]), **{c: int(r[ix[c]]) for c in ('Q','W','E','R','T','y','Abc')}))
recs.sort(key=lambda z: (z['date'], z['id']))
def regime(d):
    for name, a, b, na, k in tab:
        if a <= d <= b: return name, na, k
    return None
miss = 0
for z in recs:
    g = regime(z['date'])
    if g is None: miss += 1; continue
    z['segment'], z['N_A'], z['K'] = g
recs = [z for z in recs if 'segment' in z]
if part == 'R_rawmax':
    for name, *_ in tab:
        sub = [z for z in recs if z['segment'] == name]
        na = max(max(z[c] for c in 'QWERTy') for z in sub); k = max(z['Abc'] for z in sub)
        for z in sub: z['N_A'], z['K'] = na, k
cols = ['date','id','segment','N_A','K','Q','W','E','R','T','y','Abc']
with open(out, 'w', newline='') as f:
    w = csv.DictWriter(f, cols, extrasaction='ignore'); w.writeheader(); w.writerows(recs)
print(f'{part}: records {len(recs)}, outside table {miss}, sha256 {hashlib.sha256(open(out,"rb").read()).hexdigest()}')
