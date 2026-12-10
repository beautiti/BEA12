import json,subprocess,re,os,collections
L=json.load(open('links.json'))
repos={'Mor':'/home/user/mor','Mor99':'/home/user/mor99'}
extra=[('Mor99','origin/Titi',p,'Titi-graph') for p in ['system_report/code/04_data.py','system_report/code/02_polytope.py','angel/Tomi1/computations/c6_main.py','geometric_study/4_time_layer.py','batch9_geometric_study/files/4_time_layer_v6.py','batch9_geometric_study/files/5_dynamics_checks.py','master_synthesis/code/01_verify_S11_claims.py']]
files={}
for o in L: files.setdefault((o['repo'],o['used'],o['path']),set()).add(o['sec'])
for r,u,p,s in extra: files.setdefault((r,u,p),set()).add(s)
os.makedirs('src',exist_ok=True)
F={
 'S11only':r"S11|== *1749|1749|N_?A *== *37|seg *== *['\"]S11",
 'allrec':r"4558|4557|S1\b.*S11|for +\w+ +in +.*(regimes|segs|SEG)",
 'perRegime':r"groupby\(['\"](seg|regime)|for +\w+ +in +(SEGS|regimes|segments|segs)|by_reg|per_reg",
 'blockAware':r"h *>= *7|h *>= *14|gap|block|E_valid|reset|beg\(|break",
 'weekReset':r"\(phi *\+ *2\)|week\(|hebrew_week|week_id",
 'pairsOnly':r"\[1:\]|\[:-1\]|n *\+ *1|i *\+ *1|zip\(\w+, *\w+\[1:\]",
 'perCoord':r"\bQ\b.*\bW\b|x\[:, *[0-5]\]|x_?[1-6]\b|for +k +in +range\(6\)",
 'usesM':r"\bm_n\b|Phi|\bm\b *=|gaps8|36Δ|Psi",
 'usesTime':r"phi|weekday|\bh\b|date",
}
res=[]
for (repo,used,path),secs in files.items():
    if not re.search(r'\.(py|ipynb|sage|txt|json|md|tsv|csv|log)$',path): kind='other'
    kind='code' if path.endswith(('.py','.ipynb','.sage')) else 'out/doc'
    t=subprocess.run(['git','-C',repos[repo],'show',f'{used}:{path}'],capture_output=True,text=True,errors='replace').stdout
    fn='src/'+repo+'__'+used.replace('/','_')+'__'+path.replace('/','__')
    open(fn,'w').write(t)
    feat={k:len(re.findall(v,t)) for k,v in F.items()} if kind=='code' else {}
    res.append(dict(repo=repo,ref=used,path=path,secs=sorted(secs),kind=kind,lines=t.count('\n'),feat=feat,local=fn))
json.dump(res,open('scan.json','w'),ensure_ascii=False,indent=0)
print(len(res),collections.Counter(r['kind'] for r in res))
for r in res:
    if r['kind']=='code': print(r['repo'],r['ref'][-22:],r['path'][-55:],r['lines'],' '.join(f"{k}={v}" for k,v in r['feat'].items()),r['secs'])
