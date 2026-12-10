import json,csv,collections,os
U=json.load(open("universe.json")); C=json.load(open("cite.json")); level={int(k):v for k,v in C["level"].items()}; via={int(k):v for k,v in C["via"].items()}
CORE_SUFFIX=["angel33/formal_map/SYSTEM_MAP_FORMAL.md","angel33/DEFINITIONS_AND_FORMULAS.md","angel33/claude/code/derive.py","angel33/claude/out/records.csv",
 "unified_units/06_records_full.csv","user_reviewer_reports/03_RESET_REVIEW.md","comparison_v6/other/4_time_layer_v6.txt","comparison_v6/other/4_time_layer_v6.py",
 "batch9_geometric_study/files/config.json","batch9_geometric_study/REPORT.md","batch9_geometric_study/files/4_time_layer_v6.txt","system_report/out/03_S_strata.json",
 "angel/Tomi1/TOMI1_REPORT_POSITIVE.md","angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md","angel/Tomi2/TOMI2_REPORT3_VERIFICATION_AND_HANDOFF.md",
 "COMPARISON.md","LIMIT_RUN2_REPORT.md","run2/computations/06_hidden_state.out","reset/computations/r2b_reference_out.txt","exports/pdf/ALL_REPORTS.html",
 "stage2_colex_formal.csv","interim_report/02_PG.md"]
reg={}
for r in csv.DictReader(open("../wt3/robot/registry.tsv"),delimiter="\t"): reg[r["path"]]=r["error_codes"]
aud={}
for r in csv.DictReader(open("../wt3/robot/audit77/audit_matrix.tsv"),delimiter="\t"): aud[r["file"]]=r["verdict"]
def kind(p):
    e=os.path.splitext(p)[1].lower()
    if e==".py" or e==".sh": return "קוד"
    if e in(".md",".html",".pdf",".docx"): return "מסמך"
    if e in(".csv",".xlsx") and ("stage2_colex" in p or "records" in p or "jspreadsheet" in p): return "נתונים"
    if e==".zip": return "ארכיון"
    return "פלט/רישום חישובי"
info=collections.defaultdict(lambda:{"locs":[],"cls":"D","why":"לא מצוטט בשרשרת המקורות של מסמך החוקים"})
rank={"A":0,"C":1,"B":2,"D":3}
for i,(rn,b,p,h,m) in enumerate(U):
    if m=="120000": continue
    d=info[h]; d["locs"].append((rn,b,p))
    cls=None;why=None
    if rn=="Mor" and b=="titi3" and p.startswith("robot/"): cls,why="A","הסינתזה העדכנית (robot/)"
    elif any(p==s or p.endswith("/"+s) for s in CORE_SUFFIX) and (p.endswith(".md") or i in level or "stage2_colex" in p): cls,why="A","מקור מפורש במסמך החוקים §16/§16.1"
    else:
        rk=[k for k in reg if p==k or p.endswith("/"+k)]
        ak=[k for k in aud if p==k or p.endswith("/"+k)]
        if rk and reg[rk[0]].startswith("T"): cls,why="C","נבדק ב-robot/registry.tsv ונמצא שגוי: "+reg[rk[0]]
        elif ak and aud[ak[0]]!="תקין": cls,why="C","נבדק ב-AUDIT_77: "+aud[ak[0]]
        elif i in level: cls,why="B",f"מצוטט ברמה {level[i]} (דרך {via.get(i,'robot')})"+(f"; registry: {reg[rk[0]]}" if rk else "")+(f"; AUDIT_77: {aud[ak[0]]}" if ak else "")
    if cls and rank[cls]<rank[d["cls"]]: d["cls"],d["why"]=cls,why
def canon(locs):
    order=lambda l:(0 if l[1]=="titi3" else 1 if l[0]=="Mor" else 2 if not l[1].startswith("copies") else 3, l[2].count("__dup_"), len(l[2]))
    return sorted(locs,key=order)[0]
rows=[]
for h,d in info.items():
    rn,b,p=canon(d["locs"])
    orig=sorted({(l[1].replace("copies:","")) for l in d["locs"] if l[0]=="mor99"})
    rows.append(dict(cls=d["cls"],kind=kind(p),repo=rn,branch=b,path=p,blob=h,reason=d["why"],copies=len(d["locs"])))
rows.sort(key=lambda r:(r["cls"],r["repo"],r["branch"],r["path"]))
w=csv.DictWriter(open("RELEVANCE_MAP.tsv","w",newline=""),fieldnames=list(rows[0]),delimiter="\t"); w.writeheader(); w.writerows(rows)
c=collections.Counter((r["cls"],r["kind"]) for r in rows)
for k in sorted(c): print(k,c[k])
print(collections.Counter(r["cls"] for r in rows))

# --- stage 2: computation packages of core sources ---
import re
def norm(p):
    p=re.sub(r"^branch_docs/(Mor|Mor99)/[^/]+/","",p); p=re.sub(r"__dup_[0-9a-f]+/","",p)
    p=re.sub(r"^.*?/files/(?=comparison_v6|batch9)","",p)
    return p
roots=set()
for h,d in info.items():
    if d["cls"]=="A":
        for rn,b,p in d["locs"]:
            if p.startswith("robot/") or "stage2_colex" in p or p.endswith(".html") or "02_PG.md" in p or "06_records_full" in p: continue
            q=os.path.dirname(norm(p))
            q=re.sub(r"/(computations|out|files|other|code)$","",q)
            if q.count("/")>=1 or q in("batch9_geometric_study","comparison_v6","system_report"): roots.add(q)
roots={x for x in roots if "working_materials" not in x}; roots.discard("angel33"); roots.discard("angel33/claude")
roots.add("angel33/claude/code"); roots.add("angel33/claude/out")
print("package roots:",sorted(roots))
moved=0
for h,d in info.items():
    if d["cls"]!="D": continue
    for rn,b,p in d["locs"]:
        q=norm(p)
        r=[x for x in roots if q.startswith(x+"/")]
        if r: d["cls"],d["why"]="B","חבילת החישוב של מקור ליבה: "+max(r,key=len)+"/"; moved+=1; break
print("moved to B:",moved)
m2=0
for h,d in info.items():
    if d["cls"]!="D": continue
    if any(norm(p).startswith(("angel33/","user_reviewer_reports/")) for rn,b,p in d["locs"]):
        d["cls"],d["why"]="B2","חלק מנקודת הייחוס titi2/angel33; לא מצוטט ישירות במסמך החוקים"; m2+=1
print("B2:",m2)
rows=[]
for h,d in info.items():
    rn,b,p=canon(d["locs"])
    rows.append(dict(cls=d["cls"],kind=kind(p),repo=rn,branch=b,path=p,blob=h,reason=d["why"],copies=len(d["locs"])))
rows.sort(key=lambda r:(r["cls"],r["repo"],r["branch"],r["path"]))
w=csv.DictWriter(open("RELEVANCE_MAP.tsv","w",newline=""),fieldnames=list(rows[0]),delimiter="\t"); w.writeheader(); w.writerows(rows)
print(collections.Counter(r["cls"] for r in rows))
