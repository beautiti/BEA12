import subprocess,json,collections
def git(repo,*a): return subprocess.check_output(["git","-c","core.quotePath=false","-C",repo,*a])
U=[]  # repo, branch, path, blob, mode
R={"Mor":"/home/user/Mor","mor99":"/home/user/mor99"}
for rn,d in R.items():
    for line in subprocess.check_output(["gh","api",f"repos/beautiti/{rn}/branches?per_page=100","--jq",'.[]|.name+" "+.commit.sha']).decode().splitlines():
        b,s=line.split()
        if b=="copies" or b=="claude/upbeat-archimedes-lhx59l": continue
        try: git(d,"cat-file","-e",s)
        except: git(d,"fetch","-q","--depth=1","origin",f"+refs/heads/{b}:refs/remotes/origin/{b}")
        for e in git(d,"ls-tree","-r","-z",s).decode().split("\0"):
            if not e: continue
            meta,p=e.split("\t",1); m,t,h=meta.split()
            U.append((rn,b,p,h,m))
json.dump(U,open("universe.json","w"))
c=collections.Counter((u[0],u[1]) for u in U); print(len(U),c)
