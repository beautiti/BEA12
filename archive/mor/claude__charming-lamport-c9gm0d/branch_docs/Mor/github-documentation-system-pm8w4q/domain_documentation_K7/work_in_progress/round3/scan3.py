import re,csv,json,os,sys,subprocess,collections,gzip
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
sys.path.insert(0,SP+"/v2"); from filters import F
EXTRA=json.load(open(SP+"/v3/dictionary_forms.json")) if os.path.exists(SP+"/v3/dictionary_forms.json") else {}
PASS="2" if EXTRA else "1"
# frozen commits
FROZEN={l.split()[0]:l.split()[1] for l in open(SP+"/v3/frozen_shas.tsv") if l.strip() and not l.startswith("branch")}
# --- recognition rules (methodology 3.1 + the four approved rules) ---
OVR={"PG-M2":r"\\chi(?!\s*\^\s*\{?\s*2)|χ(?!\s*[²2])(?!\s*\^\s*2)\s*(?:\(|=)|Σ\s*\(-1\)\^k|\\sum.{0,20}\(-1\)\^\{?k|f0\s*[−-]\s*f1\s*\+\s*f2",
     "PG-C3":r"N_\{?P\}?\s*\(\s*F\s*\)|(?<![A-Za-z0-9_])N_F(?![A-Za-z0-9_])|\\mathcal\{N\}",
     "PG-C2":r"(?<![0-9A-Za-z])B_?\{?8\}?(?![0-9A-Za-z])|B₈|Boolean lattice|(?<![A-Za-z0-9_])F_I(?![A-Za-z0-9_])|F\s*∩\s*G",
     "CO-C3":r"\\det|(?<![A-Za-z0-9_])[Dd]et\s*\(|\|det\||(?<![A-Za-z0-9_])Det\s*\("}
BROAD=re.compile(r"orbit|מסלול|iterat|איטרצ|trajector|period|מחזור|transition|relax|objective|potential|feasible|cover|כיסוי|vertex|vertices|קודקוד|convex hull|קמור|simplex|simplices|סימפלקס|\bstep|update|bound|חסם|cone|קונוס|terminat|סיום|recurren|recursion|factor|count|ספירה|enumerat|שמור|invarian",re.I)
OBJ=re.compile(r"𝒟|\\mathcal\{D\}|D_eff|36\s*[·\*]?\s*\\?Δ|36\s*\\cdot\s*\\Delta|Δ_?\{?7\}?|Δ₇|\\Delta_\{?7|(?<![A-Za-z0-9_])S11(?![0-9])|P_?\{?128\}?|P₁₂₈|(?<![A-Za-z_\\])(?:Q|f|A|P|S|m)(?![A-Za-z_0-9])")
DERIVED=("domain_filter_documentation/","domain_documentation_K7/")
C={}
for f in F:
    fid=f[0]
    C[(fid,"term")]=re.compile(f[4]+("|"+"|".join(re.escape(x) for x in EXTRA[fid]) if fid in EXTRA else ""),re.I)
    C[(fid,"symbol")]=re.compile(OVR.get(fid,f[5]))
    C[(fid,"role")]=re.compile(f[6],re.I)
    C[(fid,"file")]=re.compile(f[7],re.I)
inv=list(csv.DictReader(open(SP+"/inv/inventory.csv")))
by=collections.defaultdict(list)
for r in inv: by[r['sha256']].append(r)
tipdate={}
for b,s in FROZEN.items():
    rp="/home/user/mor99" if b.startswith("Mor99:") else "/home/user/Mor"
    tipdate[b]=subprocess.run(["git","-C",rp,"log","-1","--format=%cI",s],capture_output=True,text=True).stdout.strip()
cdcache={}
def cdate(b,path):
    p=path.split("!")[0]; k=(b,p)
    if k not in cdcache:
        rp="/home/user/mor99" if b.startswith("Mor99:") else "/home/user/Mor"
        cdcache[k]=subprocess.run(["git","-C",rp,"log","-1","--format=%cs",FROZEN[b],"--",p],capture_output=True,text=True).stdout.strip()
    return cdcache[k]
def cut(line,span=None):
    if len(line)<=2000: return line
    if span: a=max(0,span[0]-300); return f"[…]{line[a:span[1]+300]}[…קוצר משורה של {len(line)} תווים]"
    return line[:300]+f"[…קוצר משורה של {len(line)} תווים]"
out=open(SP+f"/v3/registry_raw_pass{PASS}.tsv","w")
out.write("row_id\tfilter_id\tdomain\tcategory\tangles\tmatch_type\tquote\tfile_line\tbranch\trepo\tcommit_date\tn_other_locations\tother_locations_sample\tsha256\n")
fs=open(SP+f"/v3/file_status_pass{PASS}.tsv","w"); fs.write("sha256\tbranch\tpath\ttype\tsize\tstatus\tn_full\tn_literal\tn_filename\n")
rid=0
for h,rs in by.items():
    locs=sorted({(r['repo']+":"+r['branch'],r['path']) for r in rs},key=lambda x:(tipdate.get(x[0],"9"),x[1]))
    brs={b for b,_ in locs}
    cb,cp=locs[0] if len(brs)>1 else locs[0]
    others=[f"{b}|{p}" for b,p in locs if (b,p)!=(cb,cp)]
    if any(d in cp for d in DERIVED):
        fs.write(f"{h}\t{cb}\t{cp}\t{rs[0]['type']}\t{rs[0]['size']}\tתיעוד נגזר – לא מקור\t0\t0\t0\n"); continue
    lines=open(f"{SP}/text/{h}.txt",errors="replace").read().split("\n")
    names=" ".join({p for _,p in locs})
    nf=nl=nn=0; hits=collections.defaultdict(lambda:collections.defaultdict(list))
    for f in F:
        fid=f[0]
        for ang in ("term","symbol","role"):
            c=C[(fid,ang)]
            for i,l in enumerate(lines):
                m=c.search(l)
                if m: hits[(fid,i)][ang].append((m.group(0),m.span()))
    for (fid,i),angs in sorted(hits.items(),key=lambda x:(x[0][1],x[0][0])):
        strict=any(a=="symbol" or (a=="term" and any(not BROAD.search(t) for t,_ in v)) for a,v in angs.items())
        ctx=any(OBJ.search(lines[j]) for j in range(max(0,i-2),min(len(lines),i+3)))
        mt="התאמה מלאה" if (strict or ctx) else "התאמה מילולית בלבד"
        sp=next(iter(angs.values()))[0][1]
        q=" ⏎ ".join(cut(lines[j],sp if j==i else None) for j in range(max(0,i-2),min(len(lines),i+3))).replace("\t"," ")
        rid+=1; nf+=mt=="התאמה מלאה"; nl+=mt!="התאמה מלאה"
        f=[x for x in F if x[0]==fid][0]
        repo,br=cb.split(":",1)
        out.write(f"P{PASS}-{rid:06d}\t{fid}\t{f[1]}\t{f[2]}\t{','.join(sorted(angs))}\t{mt}\t{q}\t{cp}:{i+1}\t{br}\t{repo}\t{cdate(cb,cp)}\t{len(others)}\t{';'.join(others[:3])}\t{h}\n")
    for f in F:
        if C[(f[0],"file")].search(names):
            rid+=1; nn+=1; repo,br=cb.split(":",1)
            out.write(f"P{PASS}-{rid:06d}\t{f[0]}\t{f[1]}\t{f[2]}\tfile\tהתאמת שם קובץ\t{cp}\t{cp}:0\t{br}\t{repo}\t{cdate(cb,cp)}\t{len(others)}\t{';'.join(others[:3])}\t{h}\n")
    st="נסרק, 0 התאמות" if nf+nl+nn==0 else "נסרק, יש התאמות"
    fs.write(f"{h}\t{cb}\t{cp}\t{rs[0]['type']}\t{rs[0]['size']}\t{st}\t{nf}\t{nl}\t{nn}\n")
out.close(); fs.close(); print("rows",rid)
