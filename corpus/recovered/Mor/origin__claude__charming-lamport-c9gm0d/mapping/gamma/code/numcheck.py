import json,re
R="/tmp/claude-0/s/773924516103/scratchpad/wt3/"
X=json.load(open("gamma_ledger.json"))
norm=lambda t:t.replace(",","").replace("‏","").replace("−","-")
for f in X:
    txt=""
    for e in f["evidence"]:
        L=open(R+e["file"],encoding="utf-8").read().split("\n")
        txt+=" ".join(L[max(0,e["line"]-1):e["line"]+0])+" "
    T=norm(txt)
    nums=set(re.findall(r"\d+(?:\.\d+)?",norm(f["claim"])))
    miss=sorted(n for n in nums if len(n)>=3 and n not in T)
    f["numbers_not_in_cited_lines"]=miss
    if miss: print(f["id"],miss)
json.dump(X,open("gamma_ledger.json","w"),ensure_ascii=False,indent=1)
