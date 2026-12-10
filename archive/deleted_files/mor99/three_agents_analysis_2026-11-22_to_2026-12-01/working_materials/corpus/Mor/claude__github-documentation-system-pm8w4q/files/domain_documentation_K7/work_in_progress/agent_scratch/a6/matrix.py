import re,csv,json,collections,sys
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
src=open(SP+"/scripts/qmatrix.py").read()
qblock=src[src.index("Q={"):src.index("\n}\n",src.index("Q={"))+2]
ns={}; exec(qblock,ns); Q=ns["Q"]
rows=list(csv.DictReader(open(SP+"/inv/manifest_A6.tsv"),delimiter="\t"))
BR=["Mor:claude/simplex-merge-identity-iilny6","Mor:claude/stoic-cannon-9xo0uh","Mor:claude/github-documentation-system-29xco7","Mor99:claude/fervent-bell-fnpcy4"]
CQ={k:re.compile(v,re.I) for k,v in Q.items()}
cnt=collections.defaultdict(lambda: collections.Counter()); perfile={}
for r in rows:
    txt=open(r["text_sidecar"],errors="replace").read()
    hits={}
    for k,c in CQ.items():
        s=r["path"] if k.endswith("|file") else txt
        n=len(c.findall(s))
        if n: hits[k]=n
    perfile[r["sha256"]+"|"+r["path"]]=hits
    for b in r["all_branches"].split(";"):
        for k in hits: cnt[k][b]+=1
json.dump(perfile,open(SP+"/a6/perfile_hits.json","w"))
print("key\t"+"\t".join(b.split("/")[-1] for b in BR))
for k in Q: print(k+"\t"+"\t".join(str(cnt[k][b]) for b in BR))
