import json,re,subprocess,collections
U=json.load(open("universe.json"))
R={"Mor":"/home/user/Mor","mor99":"/home/user/mor99"}
def text(u):
    return subprocess.check_output(["git","-C",R[u[0]],"cat-file","blob",u[3]]).decode("utf-8","replace")
bysuf=collections.defaultdict(list)
for i,u in enumerate(U):
    parts=u[2].split("/")
    for k in range(1,len(parts)+1): bysuf["/".join(parts[-k:])].append(i)
TOK=re.compile(r"[A-Za-z0-9_\-./֐-׿]+\.(?:md|py|txt|csv|json|tsv|out|html|pdf|xlsx|sh|ipynb)\b")
def cites(t):
    out=set()
    for tok in TOK.findall(t):
        tok=tok.strip("./")
        if "/" not in tok and len(tok)<6: continue
        hits=bysuf.get(tok,[])
        if "/" not in tok and len(set(U[i][3] for i in hits))>3: continue  # ambiguous bare filename
        out|=set(hits)
    return out
EXCL=re.compile(r"(^|/)(registry_Titi_titi2|branch_reports|docs_index|DOCS_INDEX|MANIFEST|exports|provenance|dedup)(/|\.|$)",re.I)
start=[i for i,u in enumerate(U) if u[0]=="Mor" and u[1]=="titi3" and u[2].startswith("robot/")]
level={i:0 for i in start}
frontier=[i for i in start if U[i][2]=="robot/06_LAWS_DEFINITIONS_S.md" or U[i][2].endswith((".md",".tsv"))]
via={}
for depth in (1,2):
    nxt=[]
    for i in frontier:
        try: t=text(U[i])
        except Exception: continue
        for j in cites(t):
            if j not in level:
                level[j]=depth; via[j]=U[i][2]
                if U[j][2].endswith(".md") and not EXCL.search(U[j][2]): nxt.append(j)
    frontier=nxt
json.dump({"level":level,"via":via},open("cite.json","w"))
c=collections.Counter(level.values()); print(c)
print(collections.Counter((U[i][1].split(":")[0]) for i in level))
