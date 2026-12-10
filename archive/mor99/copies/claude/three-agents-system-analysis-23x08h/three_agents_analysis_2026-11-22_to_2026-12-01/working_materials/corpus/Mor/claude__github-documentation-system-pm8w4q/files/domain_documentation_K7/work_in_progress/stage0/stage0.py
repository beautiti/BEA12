import subprocess, hashlib, zipfile, io, os, json, csv, sys
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
STORE=SP+"/store"   # unique content by sha256
os.makedirs(STORE,exist_ok=True)
rows=[]
def sh(repo,*a): return subprocess.run(["git","-C",repo,*a],capture_output=True).stdout
def store(data,name):
    h=hashlib.sha256(data).hexdigest()
    ext=os.path.splitext(name)[1].lower()[:10]
    p=f"{STORE}/{h}{ext}"
    if not os.path.exists(p):
        open(p,"wb").write(data)
    return h
def walkzip(data,repo,branch,outer,path_prefix,depth=0):
    try: z=zipfile.ZipFile(io.BytesIO(data))
    except Exception as e: return
    for info in z.infolist():
        if info.is_dir(): continue
        try: d=z.read(info)
        except Exception: continue
        name=info.filename
        h=store(d,name)
        rows.append(dict(repo=repo,branch=branch,in_zip=outer,path=path_prefix+"!"+name,type=os.path.splitext(name)[1].lower() or "(none)",size=len(d),sha256=h))
        if name.lower().endswith(".zip") and depth<4:
            walkzip(d,repo,branch,outer+"!"+name,path_prefix+"!"+name,depth+1)
repos=[("Mor","/home/user/Mor"),("Mor99","/home/user/mor99")]
for rname,rp in repos:
    refs=[l.strip() for l in sh(rp,"branch","-r","--format=%(refname:short)").decode().split("\n") if l.strip() and not l.strip().endswith("HEAD") and l.strip()!="origin"]
    for ref in refs:
        br=ref.replace("origin/","",1)
        ls=sh(rp,"ls-tree","-r","-l",ref).decode("utf-8","replace").split("\n")
        for l in ls:
            if not l: continue
            meta,path=l.split("\t",1)
            _,typ,obj,size=meta.split()
            if typ!="blob": continue
            d=sh(rp,"cat-file","blob",obj)
            h=store(d,path)
            rows.append(dict(repo=rname,branch=br,in_zip="",path=path,type=os.path.splitext(path)[1].lower() or "(none)",size=len(d),sha256=h))
            if path.lower().endswith(".zip"):
                walkzip(d,rname,br,path,path)
        print(rname,br,len(rows),file=sys.stderr)
with open(SP+"/inv/inventory.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("rows",len(rows),"unique",len({r['sha256'] for r in rows}))
