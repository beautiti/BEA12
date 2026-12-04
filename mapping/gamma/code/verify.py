import json,sys
R="/tmp/claude-0/s/773924516103/scratchpad/wt3/"
X=json.load(open("gamma_ledger.json")); bad=0; n=0
for f in X:
    for e in f["evidence"]:
        n+=1
        try: lines=open(R+e["file"],encoding="utf-8").read().split("\n")
        except Exception as ex: print("NOFILE",f["id"],e["file"]); bad+=1; continue
        ln=lines[e["line"]-1] if e["line"]<=len(lines) else ""
        if e["quote"] in ln: e["verified"]="exact-line"
        else:
            hits=[i+1 for i,l in enumerate(lines) if e["quote"] in l]
            print("MISS",f["id"],e["file"].split("/")[-1],e["line"],repr(e["quote"][:40]),"found at",hits[:5]); bad+=1
            e["verified"]="FAIL"
json.dump(X,open("gamma_ledger.json","w"),ensure_ascii=False,indent=1)
print(f"quotes {n}, failures {bad}")
