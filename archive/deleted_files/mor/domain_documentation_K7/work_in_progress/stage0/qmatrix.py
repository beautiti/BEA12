import re,csv,glob,os,json,collections
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
Q={ # domain|category|qtype : regex
# ---- D1 dynamical
"DS|metric|term":r"invarian|אינווריאנט|periodic|מחזורי|fixed point|נקודת שבת|conjuga|צמידות|factor map|Lipschitz|ליפשיץ|contraction|כיווץ",
"DS|metric|symbol":r"f\(A\)\s*(⊆|\\subseteq)|f\^\{?-1\}?\(A\)|f\^p|f\^\{p\}|x\^\*|\\pi\s*\\circ|π\s*∘|\\operatorname\{Lip\}|Lip\(f\)|\bLip\b",
"DS|metric|role":r"forward[- ]invariant|backward[- ]invariant|non-?expansive|non-?expansiveness|period\s*p|orbit|מסלול",
"DS|metric|file":r"invariant_|lipschitz|conjugacy|dynamics|fixed_point|orbit_",
"DS|compute|term":r"recurrence|נסיגה|iteration|איטרצי|admissible|תחום מותר|Lyapunov|ליאפונוב|ליפאנוב",
"DS|compute|symbol":r"x_\{?n\+1\}?|f\^n\(x_0\)|F\(x_n\)|V\(x_n\)|d\(f\(x\),\s*f\(y\)\)",
"DS|compute|role":r"set-valued|multivalued|רב-ערכי|distance (shrink|contract)|iterate",
"DS|compute|file":r"iterat|recurr|lyapunov|admissib",
"DS|check|term":r"closure|סגירות|diagram commut|commuting diagram|non-?expansive",
"DS|check|symbol":r"x_n\s*\\in\s*A|\\implies\s*f\(x_n\)|Lip\(f\)\s*(≤|<=|\\le)\s*1",
"DS|check|role":r"stays in|remains in|closed under|נשאר ב|commutes",
"DS|check|file":r"closure|commut|nonexp",
# ---- D2 polytopes
"PG|metric|term":r"f-vector|face vector|וקטור פאות|Euler characteristic|מאפיין אוילר|Euler.Poincar|facet|פאה|Ehrhart|ארהרט|h\^\*|h-star|h_star|lattice point|נקודות סריג|irredundan|אי-יתירות",
"PG|metric|symbol":r"f_0|f_\{d-1\}|\\chi|χ|L_P\(t\)|tP\s*\\cap|\\mathbb\{Z\}\^d|ℤ\^d|Z\^d|h\^\*",
"PG|metric|role":r"tight inequalit|הדוק|rank of tight|redundant",
"PG|metric|file":r"facet|ehrhart|fvector|f_vector|euler|hstar|lattice",
"PG|compute|term":r"vertex|vertices|קודקוד|half-?space|חצי-?מרחב|H-?representation|V-?representation|face lattice|סריג הפאות|normal cone|חרוט נורמלי|recession cone|triangulat|טריאנגולצי|simplex|סימפלקס|simplic",
"PG|compute|symbol":r"\\operatorname\{ext\}|ext\(P\)|Ax\s*(\\le|≤|<=)\s*b|\\Delta_7|Δ_7|Δ₇|36\s*\\cdot\s*\\Delta|36·Δ|36\*Delta",
"PG|compute|role":r"enumerat|convex hull|קמור|dual(ity)? (between|representation)|decompos|פירוק",
"PG|compute|file":r"triang|polytope|simplex|hull|vertex|cone",
"PG|check|term":r"integrality|שלמות|interior-?disjoint|cover|כיסוי|Ehrhart (count|match)",
"PG|check|symbol":r"P\s*\\cap\s*\\mathbb\{Z\}|P\s*∩\s*ℤ",
"PG|check|role":r"no overlap|disjoint interior|count match|matches Ehrhart",
"PG|check|file":r"integral|cover|check_",
# ---- D3 comb opt
"CO|metric|term":r"integrality gap|פער שלמות|LP relaxation|הרפיה|potential function|פונקציית פוטנציאל|monovariant|מונוטוני|slack|tightness|totally unimodular|TUM|TDI|total dual integral|יונימודולר",
"CO|metric|symbol":r"a_i\^\\top x|a_i\^T x|a_i·x|\bTUM\b|\bTDI\b|\bIP\b|\bLP\b",
"CO|metric|role":r"objective|פונקציית מטרה|potential|decreas|increas",
"CO|metric|file":r"gap|tum|tdi|potential|slack|lp_|ilp",
"CO|compute|term":r"feasible|חוקי|state transition|מעבר מצב|determinant|דטרמיננט|submatri",
"CO|compute|symbol":r"s_t\s*(\\to|→)\s*s_\{?t\+1|s_\{t\+1\}|\\det|det\(",
"CO|compute|role":r"update|step|greedy|augment|pivot",
"CO|compute|file":r"feasib|determin|transition|greedy",
"CO|check|term":r"loop invariant|אינווריאנט לולאה|termination|סיום|pigeonhole|שובך היונים|integer solution|פתרון שלם",
"CO|check|symbol":r"t\s*(\\to|→)\s*t\+1|\\lceil|⌈",
"CO|check|role":r"base case|inductive step|terminat|infeasib|אי-?היתכנות",
"CO|check|file":r"invariant|pigeon|terminat|infeas",
}
SCOPE={"K7":r"K\s*=\s*7\b|\bK=7\b|36\s*\\cdot\s*\\Delta_7|36·Δ_?7|Δ₇|Delta_7|16[,]?273[,]?488","K36":r"K\s*=\s*36\b","K31":r"K\s*=\s*31\b","QWERTY":r"QWERTY","abc":r"\babc\b","S11":r"\bS11\b"}
CQ={k:re.compile(v,re.I) for k,v in Q.items()}; CS={k:re.compile(v) for k,v in SCOPE.items()}
inv=list(csv.DictReader(open(SP+"/inv/inventory.csv")))
by=collections.defaultdict(list)
for r in inv: by[r['sha256']].append(r)
uniq={}
for h,rs in by.items():
    txt=open(f"{SP}/text/{h}.txt",errors="replace").read()
    name=" ".join({r['path'] for r in rs})
    hits={}
    for k,c in CQ.items():
        src=name if k.endswith("|file") else txt
        n=len(c.findall(src))
        if n: hits[k]=n
    sc={k:len(c.findall(txt)) for k,c in CS.items()}
    uniq[h]=dict(hits=hits,scope=sc,branches=sorted({r['repo']+":"+r['branch'] for r in rs}),paths=sorted({r['path'] for r in rs})[:5],type=rs[0]['type'],size=rs[0]['size'],nocc=len(rs))
json.dump(uniq,open(SP+"/inv/qmatrix.json","w"))
# coverage matrix query x branch (number of unique files matching)
br=sorted({r['repo']+":"+r['branch'] for r in inv})
with open(SP+"/inv/coverage_query_branch.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["query"]+br)
    for k in Q:
        w.writerow([k]+[sum(1 for h,u in uniq.items() if k in u['hits'] and b in u['branches']) for b in br])
# relevance: domain hit in >=2 query types
rel={}
for h,u in uniq.items():
    doms={d for d in ("DS","PG","CO") if len({k.split("|")[1]+k.split("|")[2] for k in u['hits'] if k.startswith(d)})>=2}
    rel[h]=sorted(doms)
json.dump(rel,open(SP+"/inv/relevant.json","w"))
print("relevant to any domain:",sum(1 for v in rel.values() if v))
for d in ("DS","PG","CO"): print(d,sum(1 for v in rel.values() if d in v))
print("K7 files",sum(1 for u in uniq.values() if u['scope']['K7']),"K36",sum(1 for u in uniq.values() if u['scope']['K36']),"K31",sum(1 for u in uniq.values() if u['scope']['K31']))
