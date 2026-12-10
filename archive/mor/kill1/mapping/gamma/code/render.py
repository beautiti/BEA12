import json,collections
X=json.load(open("gamma_ledger.json"))
GH="https://github.com/beautiti/Mor/blob/titi3/"
def ev(e): return f"[`{e['file'].split('/')[-1]}:{e['line']}`]({GH}{e['file']}#L{e['line']})"
# TSV
with open("GAMMA_LEDGER.tsv","w") as o:
    o.write("id\ttree\tnode\ttype\tstatus\tclaim\tevidence(file:line)\tquotes\tconformance\tnote\n")
    for f in X:
        o.write("\t".join([f["id"],f["tree"],f["node"],f["type"],f["status"],f["claim"],
          " | ".join(f"{e['file']}:{e['line']}" for e in f["evidence"]),
          " | ".join(e["quote"] for e in f["evidence"]),f["check"],f["note"]]).replace("\n"," ")+"\n")
def bucket(t):
    t=t.split(" ")[0]
    if t in("נשלל","משפט","הוכח") or "נשלל" in t: return "נשלל / הוכח שלילית"
    if t in("שאלה","השערה","תוכנית","סתירה","הסקה"): return "פתוח"
    return "ידוע"
def write(tree,fn,title,intro):
    by=collections.OrderedDict()
    for f in sorted([f for f in X if f["tree"]==tree],key=lambda f:(int(f["node"].split(" ")[0].split(".")[1]),int(f["id"][2:]))): by.setdefault(f["node"],[]).append(f)
    o=open(fn,"w"); o.write(f"# {title}\n\n{intro}\n\n")
    for node,fs in by.items():
        o.write(f"## {node}\n\n")
        if tree=="1":
            g=collections.OrderedDict((k,[]) for k in["ידוע","נשלל / הוכח שלילית","פתוח"])
            for f in fs: g[bucket(f["type"])].append(f)
            for k,v in g.items():
                if not v: continue
                o.write(f"- **{k}**\n")
                for f in v: o.write(f"  - **{f['id']}** [{f['type']} · {f['status']}] {f['claim']}  \n    מקור: {', '.join(ev(e) for e in f['evidence'])}" + (f"  \n    בדיקות: {f['check']}" if f['check'] else "") + (f"  \n    הערה: {f['note']}" if f['note'] else "")+"\n")
        else:
            for f in fs: o.write(f"- **{f['id']}** [{f['type']} · {f['status']}] {f['claim']}  \n  מקור: {', '.join(ev(e) for e in f['evidence'])}" + (f"  \n  בדיקות: {f['check']}" if f['check'] else "") + (f"  \n  הערה: {f['note']}" if f['note'] else "")+"\n")
        o.write("\n")
write("1","TREE_1_GAMMA_CURRENT.md","עץ 1 · Γ (D1): מידע רלוונטי ועדכני",
 "כל צומת מחולק לשלושה ענפים: **ידוע**, **נשלל**, **פתוח**. כל ממצא מגובה בציטוט מילולי שנבדק אוטומטית מול השורה המצוטטת בענף `titi3`. מספר הממצא (Γ-nn) זהה בעץ ובטבלה `GAMMA_LEDGER.tsv`.")
write("2","TREE_2_GAMMA_MILESTONES.md","עץ 2 · Γ (D1): אבני דרך שאינן רלוונטיות עוד",
 "לכל פריט: מה נטען, למה זה כבר לא בתוקף (שגוי, הוחלף, מודל שסותר את A1a, נפסל בביקורת, הוצג בחוזקה יתרה), ומה מחליף אותו.")
c=collections.Counter((f["tree"],bucket(f["type"]) if f["tree"]=="1" else f["node"].split(" ")[0]) for f in X)
print(c, sum(len(f["evidence"]) for f in X))
