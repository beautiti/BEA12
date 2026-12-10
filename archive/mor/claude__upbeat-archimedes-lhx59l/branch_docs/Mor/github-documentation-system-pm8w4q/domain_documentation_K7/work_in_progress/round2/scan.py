import re,csv,glob,os,json,collections,gzip,sys
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
sys.path.insert(0,SP+"/v2"); from filters import F
ANG=["term","symbol","role","file"]
C={(f[0],a):re.compile(f[4+i],re.I) for f in F for i,a in enumerate(ANG)}
inv=list(csv.DictReader(open(SP+"/inv/inventory.csv")))
by=collections.defaultdict(list)
for r in inv: by[r['sha256']].append(r)
hits={}  # sha -> {fid|ang: [lines]}
for h,rs in by.items():
    lines=open(f"{SP}/text/{h}.txt",errors="replace").read().split("\n")
    names=" ".join({r['path'] for r in rs})
    d={}
    for f in F:
        for a in ANG[:3]:
            c=C[(f[0],a)]; L=[i+1 for i,l in enumerate(lines) if c.search(l)]
            if L: d[f"{f[0]}|{a}"]=L
        if C[(f[0],"file")].search(names): d[f"{f[0]}|file"]=[0]
    hits[h]=d
json.dump(hits,open(SP+"/v2/hits.json","w"))
# long matrix query x file x branch x repo
with gzip.open(SP+"/v2/matrix_query_file_branch_repo.tsv.gz","wt") as w:
    w.write("filter_id\tangle\trepo\tbranch\tpath\tsha256\tn_lines\tfirst_lines\n")
    for h,d in hits.items():
        for k,L in d.items():
            fid,a=k.split("|")
            for r in by[h]:
                w.write(f"{fid}\t{a}\t{r['repo']}\t{r['branch']}\t{r['path']}\t{h}\t{len(L) if L!=[0] else 0}\t{','.join(map(str,L[:10]))}\n")
# summary
any_hit=sum(1 for d in hits.values() if any(not k.endswith('|file') for k in d))
anyall=sum(1 for d in hits.values() if d)
print("contents with >=1 content-line hit:",any_hit,"with any hit incl filename:",anyall,"of",len(hits))
pf=collections.Counter()
for d in hits.values():
    for k in d: pf[k.split('|')[0]]+=1
for f in F: print(f[0],pf[f[0]])
