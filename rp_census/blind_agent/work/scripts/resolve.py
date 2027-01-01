import sys,re,collections
W='/home/user/blind_agent_out/work'
data={}
for repo in ['Mor','mor99']:
    idx={};tips=collections.defaultdict(list);intro={}
    for l in open(f'{W}/text_{repo}/_index.tsv'):
        s,k,n,p=l.rstrip('\n').split('\t'); idx[s]=p.split('|')
    for l in open(f'{W}/{repo}.tips'):
        b,ref,p=l.rstrip('\n').split('\t'); tips[b].append((ref,p))
    for l in open(f'{W}/{repo}.intro'):
        b,c,p=l.rstrip('\n').split('\t'); intro[b]=(c,p)
    data[repo]=(idx,tips,intro)
out=[];miss=[]
for l in open(W+'/curated.txt'):
    l=l.rstrip('\n')
    if not l: continue
    repo,psub,key,ev=l.split('|',3)
    idx,tips,intro=data[repo]
    found=0
    for b,paths in idx.items():
        if not any(p.endswith(psub) or ('/'+psub) in p for p in paths): continue
        try: lines=open(f'{W}/text_{repo}/{b}',errors='replace').read().split('\n')
        except FileNotFoundError: continue
        hit=[(i+1,t) for i,t in enumerate(lines) if ev in t]
        if not hit: continue
        ln,t=hit[0]
        if b in tips:
            refs=sorted(set(r for r,_ in tips[b])); ref=refs[0]+(f' (+{len(refs)-1} refs)' if len(refs)>1 else ''); path=[p for r,p in tips[b] if r==refs[0]][0]
        else:
            ref='history-only (deleted; not at any remote tip)'; path=paths[0]
        c,op=intro.get(b,('?','?'))
        out.append((repo,ref,path,b,c+' (introduced as '+op+')',key,'check',ln,re.sub(r'\s+',' ',t).strip()[:200]))
        found+=1
    if not found: miss.append(l)
with open('/home/user/blind_agent_out/work/curated_resolved.tsv','w') as f:
    for r in out: f.write('\t'.join(map(str,r))+'\n')
print(len(out),'rows'); print('MISSING:',*miss,sep='\n')
