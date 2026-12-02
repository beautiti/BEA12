import json,subprocess,os,hashlib
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
out=json.load(open(SP+"/a6/dates.json"))
trees={}
def tree(d,br):
    k=(d,br)
    if k not in trees: trees[k]=subprocess.run(["git","-C",d,"ls-tree","-r","--name-only","origin/"+br],capture_output=True,text=True).stdout.split("\n")
    return trees[k]
for i,res in out.items():
    new=[]
    for repo,br,dt,p in res:
        if not dt:
            d="/home/user/Mor" if repo=="Mor" else "/home/user/mor99"
            base=os.path.basename(p)
            cands=[t for t in tree(d,br) if os.path.basename(t)==base]
            for c in cands:
                dt2=subprocess.run(["git","-C",d,"log","-1","--format=%cs","origin/"+br,"--",c],capture_output=True,text=True).stdout.strip()
                if dt2: dt=dt2; p=c; break
        new.append((repo,br,dt,p))
    out[i]=new
json.dump(out,open(SP+"/a6/dates.json","w"),ensure_ascii=False)
print(sum(1 for r in out.values() for x in r if not x[2]),"still empty")
print(out["242"],out["256"])
