"""The UNSAT chain: every line in any text blob (all history, both repos) that reports a state-count SAT run
(`K=n ... UNSAT|SAT|TIMEOUT` or `k=n: UNSAT ...`). K here = number of machine states (meaning 1 of the three).
Dedup: a run = the line with timings stripped; the same run copied into many blobs counts once.
Criterion A (DAG): a blob is LIVE if present at some branch tip of either repo outside _history/ and archive_superseded/;
otherwise SUPERSEDED. Criterion B (monotone frontier): for one encoding signature (file family + config without K),
the kept value is max K with UNSAT and min K with SAT; runs below the frontier add nothing.
Also re-derives the '155 runs / 18 files' count of kim2_code/sat_states_ledger.out and shows its duplication.
Outputs: Kiki/out/unsat_runs.tsv, Kiki/out/unsat_frontier.tsv, Kiki/out/unsat_chain.out"""
import subprocess, re, csv, collections
REPOS={'Mor':'/home/user/Mor','mor99':'/home/user/mor99'}
OUT='/home/user/Mor/Kiki/out'
inv=list(csv.DictReader(open(f'{OUT}/inventory_blobs.tsv',encoding='utf-8'),delimiter='\t'))
TXT=('.out','.txt','.log','.md','.tsv','.json','(none)')
PAT=re.compile(r'(?<![A-Za-z_])[Kk]\s*=\s*(\d+)\b(.{0,260}?)\b(UNSAT|SAT|TIMEOUT|UNKNOWN)\b')
TIME=re.compile(r'(time=\s*[\d.]+s|\(\s*[\d.]+s\)|[\d.]+\s*s\b)')
def cat(s):
    for r in REPOS.values():
        p=subprocess.run(['git','-C',r,'cat-file','blob',s],capture_output=True)
        if p.returncode==0: return p.stdout
# paths per blob, with tip status
paths=collections.defaultdict(set)
for rn,r in REPOS.items():
    for l in subprocess.run(['git','-C',r,'rev-list','--all','--objects'],capture_output=True,text=True).stdout.splitlines():
        if ' ' in l: s,p=l.split(' ',1); paths[s].add((rn,p))
tipfiles=collections.defaultdict(set)
for rn,r in REPOS.items():
    for ref in subprocess.run(['git','-C',r,'for-each-ref','--format=%(refname:short)','refs/remotes/origin'],capture_output=True,text=True).stdout.split():
        if ref.endswith('/HEAD'): continue
        for l in subprocess.run(['git','-C',r,'ls-tree','-r',ref],capture_output=True,text=True).stdout.splitlines():
            m,p=l.split('\t',1); tipfiles[m.split()[2]].add((rn,ref,p))
def live(s):
    return any('/_history/' not in p and 'archive_superseded/' not in p and '/archive/' not in p and not p.startswith('archive/') for _,_,p in tipfiles.get(s,()))
runs=[]
for r in inv:
    if int(r['size'])>8_000_000: continue
    if r['ext'] not in TXT and not r['first_path'].endswith(('.out','.txt','.log')): continue
    b=cat(r['blob']);
    if b is None or b'SAT' not in b: continue
    s=b.decode('utf-8','replace')
    for ln in s.splitlines():
        m=PAT.search(ln)
        if not m: continue
        if len(ln)>400: continue
        if not re.search(r'(clauses|vars|steps|symbols|reset|planted|solver|blocks|split|variant|cadical|states)',ln,re.I): continue
        K=int(m.group(1)); res=m.group(3)
        norm=TIME.sub('',ln).strip()
        sig=re.sub(r'(?<![A-Za-z_])[Kk]\s*=\s*\d+','K=*',norm)
        sig=re.sub(r'\b(clauses|vars)\s*=\s*\d+','',sig); sig=re.sub(r'(->\s*)?\b(UNSAT|SAT|TIMEOUT|UNKNOWN)\b.*$','',sig).strip()
        fam=r['first_path'].rsplit('/',1)[-1]
        fam=re.sub(r'^[0-9a-f]{12}_','',fam)
        seg=re.search(r'segment (S\d+)',s); fam_seg=fam
        runs.append(dict(blob=r['blob'],path=r['first_path'],family=fam,K=K,res=res,norm=norm,sig=sig,live=live(r['blob']),
                         planted='planted=True' in ln, reset=('free' if re.search(r'reset=free|freestart|free start',ln) else 'q0' if re.search(r'reset=q0|reset',ln) else '?')))
# per-blob segment header (05_mealy style files)
for x in runs:
    if x['sig'].startswith('K=*:'):
        b=cat(x['blob']).decode('utf-8','replace'); m=re.search(r'segment (S\d+): ([^\n]*)',b)
        if m: x['sig']=f"05_mealy segment {m.group(1)} reset=q0 input=(dow,h) [{m.group(2)}]"
with open(f'{OUT}/unsat_runs.tsv','w') as f:
    f.write('blob\tlive\tK\tresult\tplanted\tsignature\tline\tpath\n')
    for x in runs: f.write(f"{x['blob']}\t{int(x['live'])}\t{x['K']}\t{x['res']}\t{int(x['planted'])}\t{x['sig']}\t{x['norm']}\t{x['path']}\n")
dist={}
for x in runs: dist.setdefault((x['sig'],x['K'],x['res']),[]).append(x)
print(f'run lines found (all blobs, all history, both repos): {len(runs)} in {len({x["blob"] for x in runs})} blobs')
print(f'distinct runs after removing copies (signature,K,result): {len(dist)}')
print('  by result:',collections.Counter(k[2] for k in dist).most_common())
print(f'  distinct runs present in at least one LIVE blob: {sum(1 for v in dist.values() if any(x["live"] for x in v))}')
print(f'  distinct runs present ONLY in superseded/_history/archive blobs: {sum(1 for v in dist.values() if not any(x["live"] for x in v))}')
# frontier
fr=collections.defaultdict(lambda: dict(maxU=None,minS=None,n=0,planted=False,live=False,blobs=set()))
for (sig,K,res),v in dist.items():
    d=fr[sig]; d['n']+=1; d['planted']|=any(x['planted'] for x in v); d['live']|=any(x['live'] for x in v); d['blobs']|={x['blob'][:10] for x in v}
    if res=='UNSAT': d['maxU']=K if d['maxU'] is None else max(d['maxU'],K)
    if res=='SAT': d['minS']=K if d['minS'] is None else min(d['minS'],K)
with open(f'{OUT}/unsat_frontier.tsv','w') as f:
    f.write('signature\tdistinct_runs\tmax_K_UNSAT\tmin_K_SAT\tplanted\tany_live_blob\tblobs\n')
    for sig,d in sorted(fr.items()):
        f.write(f"{sig}\t{d['n']}\t{d['maxU']}\t{d['minS']}\t{int(d['planted'])}\t{int(d['live'])}\t{','.join(sorted(d['blobs']))}\n")
print(f'encoding signatures (frontiers): {len(fr)}')
# re-derive the 155 of sat_states_ledger: Kim-tip working tree, .txt/.out, lines with blocks=8 or steps_constrained
kimtip=[(s,p) for s,ps in tipfiles.items() for rn,ref,p in ps if rn=='Mor' and ref=='origin/Kim' and p.endswith(('.txt','.out'))]
L=[]
for s,p in kimtip:
    b=cat(s)
    if b is None or (b'steps' not in b): continue
    for ln in b.decode('utf-8','replace').split('\n'):
        m=re.search(r'K=(\d+)([^\n]*?)(?:->\s*)?(UNSAT|SAT|TIMEOUT)',ln,re.I)
        if m and ('blocks=8' in ln or 'steps_constrained' in ln): L.append((p,TIME.sub('',ln).strip()))
print(f'\nKim2 ledger re-derivation: {len(L)} lines in {len({p for p,_ in L})} files at Kim tip; distinct lines: {len({l for _,l in L})}')
print(f'  files under _history/: {len({p for p,_ in L if "/_history/" in p})}; lines from them: {sum(1 for p,_ in L if "/_history/" in p)}')
