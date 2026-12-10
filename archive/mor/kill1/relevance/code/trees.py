import csv,collections
R=list(csv.DictReader(open("RELEVANCE_MAP.tsv"),delimiter="\t"))
K={"קוד":"py","פלט/רישום חישובי":"out","מסמך":"doc","נתונים":"data","ארכיון":"zip"}
def tree(rows,maxdepth,files=False):
    T={}
    for r in rows:
        parts=[f"{r['repo']} · {r['branch']}"]+r["path"].split("/")
        node=T
        for i,pt in enumerate(parts[:-1]):
            node=node.setdefault(pt,{})
            node.setdefault("__c",collections.Counter())[K[r["kind"]]]+=1
        node.setdefault("__f",[]).append(r)
    out=[]
    def cnt(c): return " ".join(f"{k}:{c[k]}" for k in ("py","out","doc","data","zip") if c[k])
    def walk(n,pre,d):
        keys=sorted(k for k in n if not k.startswith("__"))
        fs=n.get("__f",[]) if (files or d<maxdepth) else []
        items=[(k,True) for k in keys]+[(f,False) for f in sorted(fs,key=lambda r:r["path"])] if files else [(k,True) for k in keys]
        for i,(it,isdir) in enumerate(items):
            last=i==len(items)-1; br="└── " if last else "├── "; nx=pre+("    " if last else "│   ")
            if isdir:
                c=n[it]["__c"]; out.append(f"{pre}{br}{it}/  [{sum(c.values())}: {cnt(c)}]")
                if d+1<maxdepth or files: walk(n[it],nx,d+1)
            else:
                out.append(f"{pre}{br}{it['path'].split('/')[-1]}  ({K[it['kind']]})")
    walk(T,"",0); return "\n".join(out)
def sec(title,rows,depth,files,expl):
    c=collections.Counter(K[r["kind"]] for r in rows)
    return f"## {title}\n\n{expl}\n\n**{len(rows)} תכנים ייחודיים** (py {c['py']}, פלט/רישום {c['out']}, מסמך {c['doc']}, נתונים {c['data']}, zip {c['zip']}).\n\n```\n{tree(rows,depth,files)}\n```\n"
by=lambda k:[r for r in R if r["cls"]==k]
LEG="מקרא: py = קוד חישוב · out = פלט או רישום חישובי (txt/json/csv/tsv/out) · doc = מסמך · data = נתונים גולמיים · zip = ארכיון. המספר בסוגריים = מספר תכנים ייחודיים (ביט-בביט) בתיקייה. כל תוכן מופיע פעם אחת, במיקום הקנוני שלו: titi3 קודם, אחר כך ענף אחר ב-Mor, אחר כך ענף ב-Mor99, ואחר כך copies של Mor99. הרשימה המלאה, קובץ-קובץ עם סיבת הסיווג, נמצאת ב-RELEVANCE_MAP.tsv."
open("TREE_1_RELEVANT.md","w").write("# עץ 1: מידע רלוונטי ועדכני למערכת 𝓢\n\n"+LEG+"\n\n**כלל הסיווג:** רלוונטי הוא מה שמסמך החוקים `robot/06_LAWS_DEFINITIONS_S.md` (ענף titi3) נשען עליו: הסינתזה עצמה, המקורות שהוא מצטט, המקורות של המקורות (רמה 2), וחבילות החישוב של מקורות הליבה. קובץ שנבדק במסמכי robot ונמצא שגוי אינו נכנס לכאן, גם אם הוא מצוטט.\n\n"
 +sec("A. ליבה: הסינתזה העדכנית, הנתונים הגולמיים והמקורות המפורשים (§16, §16.1)",by("A"),0,True,"כל קובץ ברשימה. אלה הקבצים שמהם המערכת מוגדרת ונבדקת היום (`verify.py`: 125 בדיקות, 0 כשלים).")
 +sec("B. תומך: מצוטט ישירות או ברמה 2, או חלק מחבילת החישוב של מקור ליבה",by("B"),5,False,"חישובים ומסמכים שהליבה מפנה אליהם, ובדיקתם ב-robot לא מצאה שגיאה, או שלא נבדקו לעומק (מסומן ב-RELEVANCE_MAP.tsv).")
 +sec("B2. נקודת הייחוס titi2/angel33, לא מצוטט ישירות",by("B2"),5,False,"חלק מנקודת הייחוס שכל robot נשען עליה, אבל מסמך החוקים לא מפנה לקבצים האלה. רובם פלטי QA של מחקר הגבול (`angel33/limit/out/qa/S1..S11`) ומפות 2–4. **דורש הכרעה שלך:** רלוונטי או אבן דרך."))
open("TREE_2_MILESTONES.md","w").write("# עץ 2: אבני דרך בדרך לגילוי המערכת, לא רלוונטיים להמשך\n\n"+LEG+"\n\n"
 +sec("C. אבני דרך שנבדקו ונמצאו שגויות",by("C"),0,True,"נבדקו ב-`robot/registry.tsv` (קודי T1–T9: איפוס לא מיושם, בלוק שגוי, שבוע מעוגן לשלישי, ערבוב משטרים, הטלה לרכיב, זהות כממצא דינמי, מוסכמת φ) או ב-`robot/audit77` (פסול/חלקי). הקוד המדויק לכל קובץ ב-RELEVANCE_MAP.tsv.")
 +sec("D. אבני דרך שמסמך החוקים אינו נשען עליהן",by("D"),4,False,"החקירות הקודמות (investigation3/6/7, analysis_scripts, discrete_combinatorial_system, examiner_*, R1), דוחות ענפים ורשמי מיפוי, וייצואים. הם תיעדו את הדרך, אבל אף טענה במסמך החוקים אינה נשענת עליהם ישירות."))
for f in ("TREE_1_RELEVANT.md","TREE_2_MILESTONES.md"): print(f,sum(1 for _ in open(f)))
