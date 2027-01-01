#!/usr/bin/env python3
"""Check that the input files of the reproduced computations carry exactly the raw (date, id, x, C) values.
Raw = jspreadsheet.xlsx (sha256 92ef2eb4…). Each input is read from git at the commit where the computation ran."""
import sys, json, csv, io, subprocess, datetime as dt, warnings, hashlib
warnings.filterwarnings('ignore'); import openpyxl
X = sys.argv[1]
ws = openpyxl.load_workbook(X, read_only=True, data_only=True).worksheets[0]
def pd(v):
    if isinstance(v, dt.datetime): return v.date()
    d,m,y = str(v).strip().split('/'); return dt.date(int(y),int(m),int(d))
RAW = {pd(r[1]).isoformat(): (int(str(r[0]).strip()), tuple(sorted(int(str(v).strip()) for v in r[2:8])), int(str(r[8]).strip()))
       for r in list(ws.iter_rows(values_only=True))[1:] if r[0] is not None}
def show(repo, ref, path): return subprocess.run(['git','-C',repo,'show',f'{ref}:{path}'],capture_output=True).stdout
def report(name, repo, ref, path, recs, file=None):
    blob = open(file,'rb').read() if file else show(repo, ref, path); h = hashlib.sha256(blob).hexdigest()[:16]
    bad = [(d, i, x, c) for d, i, x, c in recs if RAW.get(d) != (i, tuple(sorted(x)), c)]
    print(f'{name} | {repo.split("/")[-1]}@{ref}:{path} sha256 {h}… | records {len(recs)} | mismatching raw (date,id,x,C): {len(bad)} {bad[:3]}')
M, Q = '/home/user/Mor', '/home/user/mor99'
# 01_states.csv  (input of system_report 02/04 -> §11.1 rows A1, D1, D2)
rows = list(csv.DictReader(io.StringIO(show(Q,'4b6ac4e^','investigation8_v4/out/01_states.csv').decode())))
report('01_states.csv', Q, '4b6ac4e^', 'investigation8_v4/out/01_states.csv', [(r['date'], int(r['id']), [int(r[f'x{k}']) for k in range(1,7)], int(r['C'])) for r in rows])
# s11.json (input of T1_garp.py -> §11.1 row D4)
R = json.loads(show(M,'f60ba15^','step1749_rebuild/s11.json'))
report('s11.json (garp)', M, 'f60ba15^', 'step1749_rebuild/s11.json', [(r['date'], int(r['id']), r['x'], int(r['C'])) for r in R])
R = json.loads(show(M,'6e02a9d2ad','step1749_analysis/s11.json'))
report('s11.json (congruence)', M, '6e02a9d2ad', 'step1749_analysis/s11.json', [(r['date'], int(r['id']), r['x'], int(r['C'])) for r in R])
# records_titi2.csv (REC; input of blockgraphs.py -> §11.1 row B)
W = '/tmp/claude-0/s/773924516103/scratchpad/wt3'
rows = list(csv.DictReader(open(f'{W}/robot/inputs/records_titi2.csv', encoding='utf-8')))
print('REC columns:', list(rows[0])[:20])
import ast
def px(s):
    s = s.strip()
    return [int(v) for v in (ast.literal_eval(s) if s[0] in '[(' else s.replace(';',' ').split())]
report('records_titi2.csv (REC)', '/tmp/claude-0/s/773924516103/scratchpad/wt3', 'HEAD', 'robot/inputs/records_titi2.csv',
       [(r['date'], int(r['id']), px(r['x']), int(r['C'])) for r in rows], file=f'{W}/robot/inputs/records_titi2.csv')
