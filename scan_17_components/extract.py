import re, sys, json, csv, collections, os
sys.path.insert(0,'/home/user/scan')
src = open('/home/user/scan/scan17.py').read()
ns = {}
exec(src.split('def git(')[0], ns)
PAT = ns['PATTERNS']
pats = []
for item,(title,ps) in PAT.items():
    for pname,rx in ps:
        pats.append((item,title,pname,re.compile(rx.pattern, re.I)))
print("patterns:",len(pats), flush=True)
# map export_file -> provenance
prov = {}
with open('/home/user/scan/export/INDEX.tsv',newline='') as f:
    r=csv.reader(f,delimiter='\t'); h=next(r)
    ix={k:h.index(k) for k in ('export_file','repo','oid','member','reachable','known_path')}
    for row in r:
        if len(row)<len(h): continue
        prov[os.path.basename(row[ix['export_file']])] = (row[ix['repo']],row[ix['oid']][:12],row[ix['member']],row[ix['reachable']],row[ix['known_path']])
print("prov:",len(prov), flush=True)
out = collections.defaultdict(list)
n=0
for raw in sys.stdin.buffer:
    n+=1
    try: line = raw.decode('utf-8','replace')
    except: continue
    p = line.split(':',2)
    if len(p)<3: continue
    fpath, lno, text = p[0], p[1], p[2].rstrip('\n')
    text = text[:400]
    base = os.path.basename(fpath)
    pv = prov.get(base, ('?','?','','?',''))
    for item,title,pname,rx in pats:
        if rx.search(text):
            k=(item,title,pname)
            if len(out[k])<60:
                out[k].append({'repo':pv[0],'oid':pv[1],'member':pv[2],'reachable':pv[3],'path':pv[4],'line':lno,'text':text})
print("candidate lines read:",n, flush=True)
res={}
for (item,title,pname),v in sorted(out.items()):
    res.setdefault(str(item),{'title':title,'patterns':{}})['patterns'][pname]=v
json.dump(res, open('/home/user/scan/lines/LINES.json','w'), ensure_ascii=False, indent=1)
print("wrote LINES.json with", sum(len(p['patterns']) for p in res.values()), "patterns having lines", flush=True)
