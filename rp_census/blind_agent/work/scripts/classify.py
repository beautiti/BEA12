import sys,re,os,collections
W='/home/user/blind_agent_out/work'
keys=[l.split('\t')[0] for l in open(W+'/keys.tsv')]
TOK=re.compile(r'\b(PASS(ED)?|FAIL(ED)?|OK|True|False|HOLDS|VIOLATED|UNSAT|SAT|verdict)\b|[=:]\s*-?\d|✓|✗|✔|✘|→\s*-?\d|\b\d+\s*/\s*\d+\b|\|\s*-?\d+(\.\d+)?\s*\|',re.I)
CODE=re.compile(r'^\s*[+-]?\s*(def |import |from \S+ import|for .* in |if .*:$|print\(|assert |return |#!|[A-Za-z_][A-Za-z_0-9\.]*\s*=\s*[A-Za-z_\[\(\{])')
META=re.compile(r'hits\d*(_blobs)?\.tsv|selection_search|REFERENCE_POINTS_AUDIT|DATA_PROPERTIES_robot_vs_Kiki|registry_raw|inventory|ast_scripts|archive_members|matrix_query|transcript\.jsonl|ALL_TOKENS|auto_meanings|weak_usage|labels_meanings|registry(_enriched|_interim)?\.tsv|Kiki2/tree/out/content|blind_agent_out',re.I)
OUTX={'out','log','txt','json','jsonl','tsv','csv','err','done','drat'}
CODEX={'py','sh','c','ipynb','js','cnf'}
rows=[];summ=collections.defaultdict(lambda: {'check':set(),'mention':set(),'meta':set()})
for repo in ['Mor','mor99']:
    idx={};
    for l in open(f'{W}/text_{repo}/_index.tsv'):
        s,k,n,p=l.rstrip('\n').split('\t'); idx[s]=p.split('|')
    tips=collections.defaultdict(list)
    for l in open(f'{W}/{repo}.tips'):
        b,ref,p=l.rstrip('\n').split('\t'); tips[b].append((ref,p))
    intro={}
    for l in open(f'{W}/{repo}.intro'):
        b,c,p=l.rstrip('\n').split('\t'); intro[b]=c
    for k in keys:
        per=collections.OrderedDict()
        for l in open(f'{W}/rg/{repo}.{k}.txt',errors='replace'):
            m=re.match(r'text_\w+/([0-9a-f]{40}):(\d+):(.*)',l.rstrip('\n'))
            if not m: continue
            b,ln,txt=m.groups(); per.setdefault(b,[]).append((int(ln),txt))
        for b,lines in per.items():
            paths=idx.get(b,['?']); 
            if b in tips: ref,path=tips[b][0]; refs=sorted(set(r for r,_ in tips[b])); refstr=ref+(f' (+{len(refs)-1} refs)' if len(refs)>1 else '')
            else: refstr='history-only'; path=paths[0]
            name=path.lower()
            if name.endswith('.gz'): name=name[:-3]
            ext=name.rsplit('.',1)[-1] if '.' in name.rsplit('/',1)[-1] else ''
            ismeta=any(META.search(p) for p in paths)
            best=None
            for ln,txt in lines:
                if ismeta: kind='meta'
                elif ext in CODEX: kind='mention'
                elif CODE.search(txt): kind='mention'
                elif ext in OUTX: kind='check' if TOK.search(txt) or ext in('tsv','csv') else 'mention'
                else: kind='check' if TOK.search(txt) else 'mention'
                if best is None or (kind=='check' and best[0]!='check'): best=(kind,ln,txt)
            kind,ln,txt=best
            ev=re.sub(r'\s+',' ',txt).strip()[:200]
            rows.append((repo,refstr,path,b,intro.get(b,'?'),k,kind,ln,ev))
            summ[k][kind].add((repo,b))
with open('/home/user/blind_agent_out/hits_auto.tsv','w') as f:
    f.write('repo\tref\tpath\tblob_sha\tcommit_that_introduced_or_last_touched\tref_point_key\tkind\tline_no\tevidence\n')
    for r in rows: f.write('\t'.join(map(str,r)).replace('\r','')+'\n')
for k in keys: print(k,{x:len(v) for x,v in summ[k].items()})
