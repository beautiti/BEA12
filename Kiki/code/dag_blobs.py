"""Blob currency by git DAG reachability (criterion A), for both repos.
For each repo: every (blob, path) ever introduced in any commit reachable from any ref
(git log --all --raw), versus blobs present in the tree of some branch tip.
Output: per-repo counts + TSV of blobs that exist only in history (deleted / superseded),
with whether the same blob survives at a tip of the *other* repo or in Kim's corpus/."""
import subprocess, sys, collections, os
def run(repo, *a):
    return subprocess.run(['git','-C',repo,*a],capture_output=True,text=True,check=True).stdout
repos={'Mor':'/home/user/Mor','mor99':'/home/user/mor99'}
tips={}; hist={}
for name,r in repos.items():
    refs=[l.split()[1] for l in run(r,'for-each-ref','--format=%(objectname) %(refname)','refs/remotes/origin','refs/heads').splitlines() if not l.endswith('/HEAD')]
    t=collections.defaultdict(set)
    for ref in refs:
        for l in run(r,'ls-tree','-r',ref).splitlines():
            meta,path=l.split('\t',1); typ,sha=meta.split()[1:3]
            if typ=='blob': t[sha].add((ref.replace('refs/remotes/',''),path))
    tips[name]=t
    h=collections.defaultdict(set)
    out=run(r,'log','--all','--raw','--no-abbrev','--format=C %H %ad','--date=short')
    cur=None
    for l in out.splitlines():
        if l.startswith('C '): cur=l.split()[1:3]; continue
        if l.startswith(':'):
            meta,paths=l.split('\t',1); f=meta.split()
            new,status=f[3],f[4]
            if new!='0'*40: h[new].add((cur[0][:8],cur[1],status,paths.split('\t')[-1]))
            old=f[2]
            if status.startswith('D'): h[old].add((cur[0][:8],cur[1],'D',paths))
    hist[name]=h
alltip=set(tips['Mor'])|set(tips['mor99'])
# blobs at Kim tip only under _history/ or archive_superseded/
kim=collections.defaultdict(set)
for l in run(repos['Mor'],'ls-tree','-r','Kim').splitlines():
    meta,path=l.split('\t',1); sha=meta.split()[2]; kim[sha].add(path)
os.makedirs('/home/user/Mor/Kiki/out',exist_ok=True)
with open('/home/user/Mor/Kiki/out/dag_history_only_blobs.tsv','w') as f:
    f.write('repo\tblob\tlast_path\tcommits\tin_Kim_corpus_paths\n')
    for name in repos:
        H=hist[name]; T=tips[name]
        only=[b for b in H if b not in alltip]
        print(f'{name}: blobs ever={len(H)}  at own tips={len(set(T))}  at any tip(both repos)={sum(1 for b in H if b in alltip)}  history-only={len(only)}')
        for b in only:
            ev=sorted(H[b],key=lambda x:x[1]); last=ev[-1][3]
            f.write(f'{name}\t{b}\t{last}\t{";".join(e[0]+":"+e[2] for e in ev)}\t{"|".join(sorted(kim.get(b,[])))[:300]}\n')
# Kim tip blobs that live only under _history/ or archive_superseded/  (superseded per criterion A)
sup=[(b,p) for b,ps in kim.items() for p in ps if ('/_history/' in p or 'archive_superseded/' in p)]
supb={b for b,_ in sup}
live_elsewhere={b for b in supb if any(('/_history/' not in p and 'archive_superseded/' not in p) for p in kim[b])}
print(f'Kim: files under _history/ or archive_superseded/: {len(sup)} ; distinct blobs {len(supb)} ; of which same blob also at a live path: {len(live_elsewhere)} ; superseded-only: {len(supb-live_elsewhere)}')
