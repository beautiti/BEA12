import csv,subprocess,json
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
rows=list(csv.DictReader(open(SP+"/inv/manifest_A6.tsv"),delimiter="\t"))
out={}
for i,r in enumerate(rows,1):
    res=[]
    for b in r["all_branches"].split(";"):
        repo,br=b.split(":",1)
        d="/home/user/Mor" if repo=="Mor" else "/home/user/mor99"
        p=r["in_zip"] if r["in_zip"] else r["path"]
        if "!" in p: p=p.split("!")[0]
        dt=subprocess.run(["git","-C",d,"log","-1","--format=%cs","origin/"+br,"--",p],capture_output=True,text=True).stdout.strip()
        res.append((repo,br,dt,p))
    out[i]=res
json.dump(out,open(SP+"/a6/dates.json","w"),ensure_ascii=False)
for i in (1,52,54,82,145,180,242,256): print(i,out[i])
