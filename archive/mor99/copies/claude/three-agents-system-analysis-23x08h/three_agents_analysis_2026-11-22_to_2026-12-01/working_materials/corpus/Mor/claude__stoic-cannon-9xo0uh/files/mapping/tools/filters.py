#!/usr/bin/env python3
"""Search-and-collect filters for the three foundations (existence, state space, transitions).
Read-only line scan of every text file and archive member. Usage: python3 -I mapping/tools/filters.py <out.json>"""
import sys, os, re, json, zipfile, tarfile, collections
F = {
 # ---------- A: the system exists as a deterministic combinatorial-geometric structure
 "A1 הגדרת המרחב Δ ו־D": r"C\(37,\s*6\)|2[,.]?324[,.]?784|16[,.]?273[,.]?488|Δ\s*[×x]\s*\[7\]|D\s*=\s*Δ",
 "A2 מניה מלאה של המרחב": r"מני[י]?ה מלאה|exhaustive|על כל 16|over all 16|0 (mismatches|כשלים|אי־התאמות)|enumerat\w* (all|D\b)",
 "A3 ייצוג חח״ע: colex, rank, unrank, z": r"colex|unrank|roundtrip|z\s*=\s*7|z\s*=\s*K\s*[·*]|bijecti|חח\"?ע|חד־חד־ערכי",
 "A4 מבנה גאומטרי: סריג, סימפלקס, μ, Johnson, L1": r"lattice|סריג|simplex|סימפלקס|meet|join|μ_?x|involution|אינבולוציה|johnson|\bL1\b|slack|ehrhart|ארהארט|נפח",
 "A5 זהויות אלגבריות של המצב": r"Σ\s*g\s*=\s*36|ΣG\s*=\s*36|ΣS\s*=\s*31|Σg′\s*=\s*31|\b703\b|telescop|טלסקופ|A_gap",
 "A6 הגדרת המסגרת: סופית, דטרמיניסטית": r"דטרמיניסטית|deterministic|סופית ודטרמיניסטית|finite",
 # ---------- B: the state space is defined and contains the allowed states
 "B1 אילוצים P1–P3, D1–D11, χ_D": r"\bP[1-3]\b|\bD(1[01]|[1-9])\b|χ_D|chi_D|constraint|אילוץ",
 "B2 מסננים ו־D_eff": r"E7|Φ_?Total|Phi_?Total|D_eff|Δ_eff|filter|מסנן",
 "B3 שייכות הנתונים למרחב": r"328\s*/\s*328|1[,.]?749\s*/\s*1[,.]?749|values_in_1_37|in_D|∈\s*D|rows_not_strictly_increasing|distinct_x",
 "B4 מקטעים D_s, N_A, K": r"\bS(1[01]|[1-9])\b|N_A|D_s\b|segment|מקטע",
 "B5 יחס המיזוג ו־pos(c)": r"merge|מיזוג|pos\(c\)|c\s*∈\s*A|c\s*∉\s*A",
 "B6 מצבים אסורים, תפוסים, חורים": r"forbidden|occupied|unobserved|holes|אסור|תפוס|לא נצפ",
 "B7 נתון גולמי: 1983-04-19 ו־1981-12-22/29": r"1983-04-19|1981-12-2[29]",
 # ---------- C: transition rules are defined, valid, preserve or change structures
 "C1 הגדרת כלל מעבר F": r"x_\{?t\+1\}?\s*=\s*F|F\(x|פונקציית הניווט|navigation|transition|כלל מעבר|memory_[1-4]|mealy|automat",
 "C2 מה נשמר לאורך המעבר": r"preserv|invariant|שמורה|נשמר|z\s*mod\s*7|conserv",
 "C3 מה משתנה: Δz, צעדי סריג, הדרגה, ΔAbc": r"Δz|\bdz\b|delta_z|d_L1|L1_prev|meet_prev|rank_drift|ΔABC|ΔAbc|step|צעד",
 "C4 מעברי ימים: שלישי↔שבת, מרווחים, משבצות, משטרים": r"\bTue\b|\bSat\b|שלישי|שבת|weekday|gap|מרווח|slot|משבצת|regime|משטר|2000-07-08",
 "C5 כיוון הזמן: כרונולוגי מול table7 הפוך": r"chronolog|כרונולוג|table7|reversed|הפוך|אחורה",
 "C6 טענות המחקר: טענה, הנחה, מסקנה, משפט": r"claim|טענ|premise|conclusion|מסקנה|theorem|משפט|THM",
}
P = {k: re.compile(v, re.I) for k, v in F.items()}
inv = json.load(open('mapping/inventory.json')); TEXT = {'.json','.py','.txt','.md','.csv','.sh','(none)','.sha256'}
def dec(b):
    for e in ('utf-8','cp1255','latin-1'):
        try: return b.decode(e)
        except UnicodeDecodeError: pass
def docs():
    for r in inv:
        p = r['path']
        if r['type'] in TEXT: yield p, dec(open(p,'rb').read())
        elif r['type'] == '.zip':
            with zipfile.ZipFile(p) as z:
                for m in z.infolist():
                    if not m.is_dir() and (os.path.splitext(m.filename)[1].lower() or '(none)') in TEXT: yield p+'!'+m.filename, dec(z.read(m))
        elif r['type'] == '.gz':
            with tarfile.open(p) as t:
                for m in t.getmembers():
                    if m.isfile() and (os.path.splitext(m.name)[1].lower() or '(none)') in TEXT: yield p+'!'+m.name, dec(t.extractfile(m).read())
lines = collections.Counter(); files = collections.defaultdict(collections.Counter); ex = {}
nd = 0
for name, txt in docs():
    nd += 1
    for i, line in enumerate(txt.split('\n'), 1):
        for k, pat in P.items():
            if pat.search(line):
                lines[k] += 1; files[k][name] += 1
                if k not in ex and name.endswith('.md') and len(line) < 400: ex[k] = f"{name}:{i}: {line.strip()[:240]}"
out = dict(documents=nd, filters={k: dict(regex=F[k], lines=lines[k], files=len(files[k]),
            top_files=files[k].most_common(6), first_md_example=ex.get(k)) for k in F})
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for k in F: print(f"{k}\t{len(files[k])}\t{lines[k]}")
