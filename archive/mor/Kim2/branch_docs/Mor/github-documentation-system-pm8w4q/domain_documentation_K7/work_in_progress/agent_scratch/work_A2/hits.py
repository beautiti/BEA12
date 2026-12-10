import re,sys,csv,collections
sys.path.insert(0,'')
exec(open(sys.argv[1]).read().split("CQ=")[0])  # load Q, SCOPE
r=list(csv.DictReader(open(sys.argv[2]),delimiter='\t'))
CQ={k:re.compile(v,re.I) for k,v in Q.items()}
seen=set()
for i,x in enumerate(r):
    t=open(x['text_sidecar'],errors='replace').read()
    hs={k.replace('|',''):len(c.findall(t if not k.endswith('file') else x['path'])) for k,c in CQ.items()}
    hs={k:v for k,v in hs.items() if v}
    tot=sum(hs.values())
    print(i,x['sha256'][:8],tot,' '.join(f"{k}:{v}" for k,v in sorted(hs.items())))
