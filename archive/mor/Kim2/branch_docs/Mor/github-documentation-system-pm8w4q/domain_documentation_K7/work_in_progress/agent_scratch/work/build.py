import csv, subprocess, sys, collections
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
sys.path.insert(0, SP+"/work")
exec(open(SP+"/work/claims_src.py").read())
# replacements: AR-cited R1 values -> primary outputs
REPL = {
 ("AR",278): ("R1/outputs/B4.1.txt",8,"images inside Delta: 1947792 of 2324784 ; images outside (contain value 38, i.e. x contains 1): 376992 ; S11 rows with image inside Delta: 1441 of 1749"),
 ("AR",247): ("R1/outputs/A.8.txt",13,None),
 ("AR",129): ("R1/outputs/03.10.txt",12,None),
 ("AR",270): ("R1/outputs/B3.1.txt",5,None),
 ("AR",211): ("R1/outputs/11.8.txt",17,None),
 ("AR",274): ("R1/outputs/B3.5.txt",20,"sizes: [16273488, 16261476, 16260006, 16259873, 16251977, 16251578, 16242723, 1749] ; strictly decreasing chain: True (D ⊃ D(E4) ⊃ D(E4,E5) ⊃ D(E4..E6) ⊃ D(E4..E7) ⊃ D(+E2) ⊃ D(+E3) ⊃ מצבי S11)"),
 ("AR",251): ("R1/outputs/B1.11.txt",9,None),
 ("AR",137): ("R1/outputs/03.7.txt",12,"Pass_E2 on D: passed = 16272844 of 16273488 ; rejected = 644 (E2: Abc ∉ {T,y})"),
}
LINEFIX = {("R1/tests/01.7.py",98):331, ("R1/tests/05.1.py",330):334}
DERIVED = {"FC","AR","RC","CK","GR","RL"}
man = list(csv.DictReader(open(SP+"/inv/manifest_A1.tsv"), delimiter="\t"))
path2br = {m['path']: m['all_branches'] for m in man}
br_of = lambda p: path2br.get(p, "Mor:claude/R1-blind")
def cdate(p):
    br = br_of(p).split(":",1)[1].split(";")[0].split(",")[0]
    return subprocess.run(["git","-C","/home/user/Mor","log","-1","--format=%cs","origin/"+br,"--",p],capture_output=True,text=True).stdout.strip()
rows=[]; n=0
for (d,cat,flt,obj,val,tag,al,ln,st,sc) in C:
    if al=="RL": continue
    if (al,ln) in REPL:
        np_,nl,nv = REPL[(al,ln)]; al, ln = np_, nl
        if nv: val=nv
        tag = "פלט מכונה (R1)"
    path = P.get(al, al)
    ln = LINEFIX.get((path,ln), ln)
    if al in DERIVED: tag = "תיעוד נגזר: "+tag
    n+=1
    rows.append([f"A1-{d}-{n:03d}", d, cat, flt, obj, val, tag, path, str(ln), br_of(path).replace(",",";"), "Mor", cdate(path), st, sc])
hdr=["id","domain","category","filter","object","value_or_formula","source_tag","file_path","line","branches","repo","commit_date","status","scope"]
with open(SP+"/out/A1_claims.tsv","w") as f:
    f.write("\t".join(hdr)+"\n")
    for r in rows: f.write("\t".join(x.replace("\t"," ").replace("\n"," ") for x in r)+"\n")
cnt=collections.Counter(p for p in (r[7] for r in rows))
dom=collections.Counter(r[1] for r in rows); dc=collections.Counter((r[1],r[2]) for r in rows)
print(len(rows), dom, dc)
import json; json.dump(dict(cnt), open(SP+"/work/claimcount.json","w"))
