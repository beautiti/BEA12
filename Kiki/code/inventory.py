"""Inventory of every blob ever committed in both repos (all refs, all history), by extension.
Scopes: (A) paths at Kim tip, (B) distinct blobs at Kim tip, (C) distinct blobs at any branch tip of either repo,
(D) distinct blobs in the whole history of both repos (git rev-list --all --objects).
Writes Kiki/out/inventory_blobs.tsv (one row per distinct blob in D) and prints counts."""
import subprocess, collections, os, sys
REPOS={'Mor':'/home/user/Mor','mor99':'/home/user/mor99'}
OUT='/home/user/Mor/Kiki/out'
def git(r,*a,inp=None):
    return subprocess.run(['git','-C',r,*a],input=inp,capture_output=True,check=True).stdout
def ext(p):
    b=p.rsplit('/',1)[-1].lower()
    for e in ('.tar.gz','.cnf.gz','.drat.gz'):
        if b.endswith(e): return '.gz'
    return os.path.splitext(b)[1] or '(none)'
blobs={}   # sha -> dict(size, paths{(repo,path)}, tips{(repo,ref)})
for rn,r in REPOS.items():
    objs=git(r,'rev-list','--all','--objects').decode('utf-8','replace').splitlines()
    cand=[l.split(' ',1) for l in objs if ' ' in l]
    q='\n'.join(s for s,_ in cand).encode()+b'\n'
    chk=git(r,'cat-file','--batch-check=%(objectname) %(objecttype) %(objectsize)',inp=q).decode().splitlines()
    for (s,p),c in zip(cand,chk):
        sha,typ,sz=c.split()
        if typ!='blob': continue
        d=blobs.setdefault(sha,dict(size=int(sz),paths=set(),tips=set()))
        d['paths'].add((rn,p))
    refs=[l.split() for l in git(r,'for-each-ref','--format=%(objectname) %(refname:short)','refs/remotes/origin').decode().splitlines()]
    for sha_c,ref in refs:
        if ref.endswith('/HEAD'): continue
        for l in git(r,'ls-tree','-r',ref).decode('utf-8','replace').splitlines():
            meta,p=l.split('\t',1); t,sha=meta.split()[1:3]
            if t=='blob' and sha in blobs: blobs[sha]['tips'].add((rn,ref))
kim=[l.split('\t',1) for l in git(REPOS['Mor'],'ls-tree','-r','origin/Kim').decode('utf-8','replace').splitlines()]
kim=[(m.split()[2],p) for m,p in kim if m.split()[1]=='blob']
def primary_ext(d): return collections.Counter(ext(p) for _,p in d['paths']).most_common(1)[0][0]
EXTS=['.py','.log','.zip','.gz','.dot','.svg','.html','.out','.txt','.md','.json','.csv','.tsv']
cA=collections.Counter(ext(p) for _,p in kim)
cB=collections.Counter(); seen=set()
for s,p in kim:
    if s not in seen: seen.add(s); cB[ext(p)]+=1
cC=collections.Counter(primary_ext(d) for d in blobs.values() if d['tips'])
cD=collections.Counter(primary_ext(d) for d in blobs.values())
print('scope                                   '+' '.join(f'{e:>6}' for e in EXTS)+'   total')
for name,c,tot in [('A paths at Kim tip',cA,len(kim)),('B distinct blobs at Kim tip',cB,len(seen)),
                   ('C distinct blobs at any tip, both repos',cC,sum(1 for d in blobs.values() if d['tips'])),
                   ('D distinct blobs, all history, both',cD,len(blobs))]:
    print(f'{name:40s}'+' '.join(f'{c[e]:>6}' for e in EXTS)+f'   {tot}')
big=[(s,d) for s,d in blobs.items() if d['size']>2*1024*1024]
print(f'\nblobs > 2 MiB (all history, both repos): {len(big)}; total {sum(d["size"] for _,d in big):,} bytes')
hist_only=[s for s,d in blobs.items() if not d['tips']]
print(f'blobs in history only (at no branch tip of either repo): {len(hist_only)}')
with open(f'{OUT}/inventory_blobs.tsv','w') as f:
    f.write('blob\tsize\text\tn_paths\tat_tip\trepos\tfirst_path\ttips_sample\n')
    for s,d in sorted(blobs.items(),key=lambda x:-x[1]['size']):
        ps=sorted(d['paths'])
        f.write(f"{s}\t{d['size']}\t{primary_ext(d)}\t{len(ps)}\t{int(bool(d['tips']))}\t{','.join(sorted({r for r,_ in ps}))}\t{ps[0][0]}:{ps[0][1]}\t{';'.join(sorted(r+':'+x for r,x in d['tips']))[:200]}\n")
with open(f'{OUT}/blobs_over_2MiB.tsv','w') as f:
    f.write('blob\tsize\tat_tip\tpaths\n')
    for s,d in sorted(big,key=lambda x:-x[1]['size']):
        f.write(f"{s}\t{d['size']}\t{int(bool(d['tips']))}\t{' | '.join(sorted(r+':'+p for r,p in d['paths']))[:800]}\n")
