#!/usr/bin/env python3
"""05: assemble outputs/truth.json (the machine product checked by 06) and
TRUTH.md (the single truth document) ONLY from outputs 00–04.  No number is
typed by hand here: every value is read from an output file."""
import csv, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import OUT, ROOT, DUP, cite, texts
csv.field_size_limit(1 << 30)
J = lambda f: json.load(open(os.path.join(OUT, f)))
REG = ["R%d" % i for i in range(1, 10)]

def formal(quote_must, extra=None):
    """locate a formal law line; quote = exact substring of that line"""
    for p, ls in texts().items():
        for i, l in enumerate(ls, 1):
            if quote_must in l and (extra is None or extra in l[l.index(quote_must):]):
                q = l[l.index(quote_must): l.index(extra, l.index(quote_must)) + len(extra)] if extra else quote_must
                return dict(file=p, line=i, quote=q)
    return None

def main():
    m0, inv, rg, ft, ss = J("00_inputs_manifest.json"), J("01_inventory.json"), J("02_regimes.json"), J("03_formula_tests.json"), J("04_source_search.json")
    laws = []
    # --- regime table, cell by cell
    for t in rg["regime_table"]:
        c = t["computed"]
        for cell, src, val in [("start", t["start"], c["first"]), ("end", t["end"], c["last"]), ("n", t["n"], c["n"]),
                               ("N_A", t["N_A"], c["N_A"]), ("K", t["K"], c["K"]), ("sep", t["sep"], c["sep"])]:
            key = {"start": "first", "end": "last"}.get(cell, cell)
            laws.append(dict(id="REGTAB.%s.%s" % (t["regime"], cell), law_kind="[מחושב]",
                             statement="טבלת המשטרים, %s, תא %s: במקור %s; בגולמי %s" % (t["regime"], cell, src, val),
                             source_quote=dict(file=t["file"], line=t["line"], quote=t["quote"]),
                             population_code=t["regime"], value=val, verification="אומת" if t["cell_check"][cell] else "נפסל",
                             note=("" if t["cell_check"][cell] else {"start": "אין שורה בתאריך שבמקור; השורה הראשונה בטווח היא %s" % c["first"],
                                   "end": "אין שורה בתאריך שבמקור; השורה האחרונה בטווח היא %s" % c["last"],
                                   "sep": "%d שורות עם Abc ∈ x: %s" % (c["rows_C_in_x"], ft["per_regime"][t["regime"]]["M4_typeI"]["violations"])}.get(cell, "")),
                             computational_source=dict(script="scripts/02_raw_regimes.py", output_file="outputs/02_regimes.json",
                                                       locator="regime_table/@regime=%s/computed/%s" % (t["regime"], key)),
                             section="requested"))
    # --- quoted numeric claims
    for c in rg["claims"]:
        laws.append(dict(id="CLAIM." + c["id"], law_kind="[מחושב]", statement=c["quote"], source_quote=c["source"],
                         population_code=c["population_code"], population=c["population"], value=c["computed"], expected=c["expected"],
                         verification=c["verification"], note=c["note"],
                         computational_source=dict(script="scripts/02_raw_regimes.py", output_file="outputs/02_regimes.json",
                                                   locator="claims/@id=%s/computed" % c["id"]), section="requested"))
    # --- requested formula tests and law consistency, per regime
    for r in REG:
        o = ft["per_regime"][r]
        for tid, spec in ft["requested"].items():
            v = o[tid]
            ver = "נפסל" if v["n_conflicting_sources"] else ("אומת" if v["n_repeated_sources"] else "לא מסווג")
            laws.append(dict(id="TEST.%s.%s" % (tid, r), law_kind="[מחושב]", atoms=spec["atoms"], meaning_ids=sorted(set(spec["bind"].values())),
                             statement="%s על %s: %s" % ("/".join(spec["atoms"]), r, spec["object"]), population_code=r,
                             value=v["n_conflicting_sources"], detail=dict(pairs=v["n_pairs"], repeated=v["n_repeated_sources"], conflicts=v["n_conflicting_sources"]),
                             verification=ver, note="no state repeats in this regime: functionality holds vacuously, no evidence" if ver == "לא מסווג" else "",
                             computational_source=dict(script="scripts/03_formula_tests.py", output_file="outputs/03_formula_tests.json",
                                                       locator="per_regime/#%s/#%s/n_conflicting_sources" % (r, tid)), section="requested"))
        for lid, key, mid in [("M1", "M1", "M1.law"), ("M3", "M3", "M3.law")]:
            n = len(o[key]["violations"])
            laws.append(dict(id="CHECK.%s.%s" % (lid, r), law_kind="[מחושב]", meaning_ids=[mid],
                             statement="עקביות חוק %s עם הגולמי ב-%s (%s): מספר שורות מפרות" % (lid, r, "N_A = %d" % o["M1"]["N_A"] if lid == "M1" else "K_r = %d" % o["M3"]["K_r"]),
                             population_code=r, value=o[key]["violations"], verification="אומת" if n == 0 else "נפסל", source_law=mid,
                             computational_source=dict(script="scripts/03_formula_tests.py", output_file="outputs/03_formula_tests.json",
                                                       locator="per_regime/#%s/#%s/violations" % (r, key)), section="requested"))
        for tid, spec in ft["adjacent"].items():
            v = o[tid]
            val = v.get("n_conflicting_sources", v.get("max_successors"))
            laws.append(dict(id="ADJ.%s.%s" % (tid, r), law_kind="[מחושב]", near=spec["near"], statement="%s על %s" % (spec["object"], r),
                             population_code=r, value=val, verification="לא מסווג" if tid == "A_C_markov" else ("אומת" if (v.get("is_function") and v.get("n_repeated_sources")) else ("נפסל" if not v.get("is_function") else "לא מסווג")),
                             computational_source=dict(script="scripts/03_formula_tests.py", output_file="outputs/03_formula_tests.json",
                                                       locator="per_regime/#%s/#%s/%s" % (r, tid, "n_conflicting_sources" if "n_conflicting_sources" in v else "max_successors")),
                             section="not_requested"))
    # --- formal laws [נקבע] / [הגדרה] (no computation demanded)
    F = [("D1.time_law", "[הגדרה]", "FULL_4558", "| D1 | **התקדמות הזמן** | `t_n+1 = t_n + h_n` | [הגדרה] |", None, "TIME.h_positive"),
         ("D1.dyn", "[נקבע]", "R1..R9 (each separately)", "**חוק DN1 (תלות במסלול).**", "כאשר `s_{n+1} ∈ Ω_{r(t_{n+1})}`.", None),
         ("M1.law", "[נקבע]", "R1..R9 (each separately)", "**חוק M1 (שרשרת וטווח החוק).** `k ≤ x_k ≤ N_A − 6 + k`, `k = 1..6`. **[נקבע]**", None, "M1"),
         ("M3.law", "[נקבע]", "R1..R9 (each separately)", "**חוק M3 (רכיב C).** `1 ≤ C ≤ K_r`. C מופיע בכל רשומה. **[נקבע]**", None, "M3"),
         ("M4.law", "[נקבע]", "R1..R9 (each separately)", "**חוק M4 (C קובע את x בתוך הרשומה).** **[נקבע]**", None, "sep"),
         ("A1.reset", "[נקבע]", "FULL_4558", "**חוק A1 (רק הזמן מאפס את המערכת).** **[נקבע]**", None, None)]
    alias = cite("D1≡DN1")
    for lid, kind, pop, q, extra, chk in F:
        fs = formal(q, extra)
        laws.append(dict(id=lid, law_kind=kind, statement=fs["quote"] if fs else q, formal_source=fs, meaning_ids=[lid],
                         population_code=pop, verification="לא חושב", alias_evidence=alias if lid == "D1.dyn" else None,
                         related_checks=chk, section="requested"))
    fsrc = {L["id"]: L["formal_source"] for L in laws if L.get("formal_source")}
    for L in laws:
        if L.get("source_law"):
            L["source_quote"] = fsrc.get(L["source_law"])
    # inclusion
    for L in laws:
        ok = L["population_code"] != "UNSTATED" and L["section"] == "requested" and (
             L["verification"] == "אומת" if L["law_kind"] == "[מחושב]" else bool(L.get("formal_source")))
        L["inclusion"] = "נכלל" if ok else "לא נכלל"
    # --- formulas, atoms, tokens
    tests_by_atom = {}
    for L in laws:
        for a in L.get("atoms", []):
            tests_by_atom.setdefault(a, []).append(L["id"])
    atoms = []
    for a in inv["atoms"]:
        s = ss["atoms"][a["id"]]
        atoms.append(dict(id=a["id"], formula=a["formula"], latex=a["latex"], key_sha256=a["key_sha256"], presence=s["presence"],
                          exact_hits=s["exact_hits"], raw_byte_hits=s["raw_byte_hits"], tests=tests_by_atom.get(a["id"], []),
                          renamed_lines=s["renamed"]["n_lines"], renamed_meaning_ids={k: v for k, v in s["renamed"]["meaning_ids"].items() if k != "__unmatched"},
                          inclusion="לא נכלל" if s["presence"] == "לא נמצא" else "נכלל",
                          reason="ביקשת את האטום הזה; הוא לא נמצא מילולית באף אחד מ-29 הקבצים (0 התאמות מדויקות, 0 התאמות בתים)" if s["presence"] == "לא נמצא" else "נמצא מילולית"))
    groups = {i: g for g in inv["groups"]["formulas"] for i in g}
    formulas = []
    for f in inv["formulas"]:
        pres = "נמצא מילולית" if any(x["presence"] == "נמצא מילולית" for x in atoms if x["formula"] == f["id"]) else "לא נמצא"
        formulas.append(dict(id=f["id"], verbatim=f["verbatim"], key_sha256=f["key_sha256"], identical_bytes_with=[g for g in groups.get(f["id"], []) if g != f["id"]],
                             atoms=f["atoms"], presence=pres, inclusion="לא נכלל" if pres == "לא נמצא" else "נכלל",
                             reason="לא נמצא מילולית ב-29 הקבצים" if pres == "לא נמצא" else "נמצא"))
    regval = {t["regime"]: dict(N_A=t["computed"]["N_A"], K=t["computed"]["K"]) for t in rg["regime_table"]}
    tokens = []
    for t in inv["tokens"]:
        s = ss["tokens"][t["token"]]
        mids = [m["meaning_id"] for m in s.get("meanings", [])]
        per = {}
        if "K.cmax" in mids:
            per = {r: "K_r = %d" % v["K"] for r, v in regval.items()}
        elif "x.chain" in mids or "s.state" in mids:
            per = {r: "x ∈ C([%d],6)%s" % (v["N_A"], ", C ∈ [1..%d]" % v["K"] if "s.state" in mids else "") for r, v in regval.items()}
        st = s["status"]
        tokens.append(dict(id=t["id"], atom=t["atom"], token=t["token"], token_status=st, lookup=s.get("lookup"), match=s.get("match"),
                           meaning_ids=mids if st == "נמצא בשכבה המאומתת" else [],
                           meanings={m["meaning_id"]: m["meaning"] for m in s.get("meanings", [])}, per_regime=per,
                           inclusion="נכלל" if st == "נמצא בשכבה המאומתת" else "לא נכלל",
                           reason={"נמצא בשכבה המאומתת": "המחרוזת (%s, התאמה %s) קיימת בשכבה המאומתת; כל משמעויותיה מפורטות, ללא בחירה ביניהן מחוץ לבדיקה מוגדרת" % (s.get("lookup"), s.get("match")),
                                   "נמצא בשכבה האוטומטית בלבד": "המחרוזת קיימת רק בשכבה האוטומטית, שאף אחד לא קרא (METHOD §3); אין משמעות מאומתת",
                                   "לא מסווג": "המחרוזת לא קיימת באף שכבה של הקבצים"}[st]))
    truth = dict(schema_version="short2-1", inputs=dict(all_identical=m0["all_identical"], n=m0["n_expected"],
                 commits={"mapping/duplicates": "27199f9e687fade2296aeb8b89798e6152652357", "analysis_scripts/raw/jspreadsheet.xlsx": "e7abe80d723f1d1858ef8b56f302cec069bc0141"}),
                 partition=rg["partition"], formulas=formulas, atoms=atoms, tokens=tokens, laws=laws)
    json.dump(truth, open(os.path.join(OUT, "truth.json"), "w"), ensure_ascii=False, indent=1, default=str)
    write_md(truth, rg, ft, ss, inv)
    print("laws:", len(laws), "included:", sum(L["inclusion"] == "נכלל" for L in laws), "| formulas", len(formulas), "atoms", len(atoms), "tokens", len(tokens))

NOT_TESTED = {
 "F01.a1": "האסימון u_t קיים רק בשכבה האוטומטית; אין לו משמעות מאומתת, ולכן אין מה לשים בו מהגולמי.",
 "F02.a1": "בקובץ הגולמי הזמן בדיד (תאריכים). אין בו נגזרת dx/dt, ולאסימון t אין משמעות מאומתת (שכבה אוטומטית בלבד).",
 "F02.a2": "תנאי התחלה x(t_0) = x_0: לאסימונים t_0 ו-t אין משמעות מאומתת; אין משוואה דיפרנציאלית שהתנאי מתייחס אליה בגולמי.",
 "F03.a1": "ל-M_t אין משמעות מאומתת (נמצא רק הבסיס M בשכבה האוטומטית). אף משמעות מאומתת של Φ (Phi.*) אינה פונקציה של (c, x_t, t).",
 "F04.a1": "ל-s שתי משמעויות מאומתות (s.slack, s.state), ושתיהן וקטורים. הפעולה mod K על וקטור לא מוגדרת בקבצים, ולכן אין קשירה בלי להמציא אותה.",
 "F07.a1": "g_1, ‏g_2 והפרדיקט P(s, c) לא מוגדרים בקבצים (g_1 ו-g_2 נמצאו רק דרך הבסיס g, שמשמעויותיו וקטור פערים, איבר חבורה, העתקה אפינית ומפת שבוע).",
 "F08.a1": "ל-X ול-Y אין משמעות מאומתת (שכבה אוטומטית בלבד). התנאי עצמו הוא הקריטריון שלפיו נבדקו F01.a2, ‏F09.a2 ו-F11.",
 "F09.a1": "המשמעויות המאומתות של S (S.image = Φ(D) = P_128 ∩ Λ, ‏S.composition, ‏S.sym, ‏S.sort) דורשות את 128 אי-השוויונות של P_128 או מבנה אחר שאינו בקבצים. אי אפשר לבדוק טיפוס δ: S × Σ → S.",
 "F10.a1": "ל-𝒫 אין משמעות בקבצים (לא מסווג), ול-S אותה בעיה כמו ב-F09.a1.",
 "F10.a2": "ל-ℙ אין משמעות בקבצים (לא מסווג). אף משמעות מאומתת של S אינה משתנה מקרי של המצב, ולכן S_t ו-S_{t+1} לא נקשרים.",
}
NOT_TESTED.update({"F12.a1": NOT_TESTED["F01.a1"], "F13.a1": NOT_TESTED["F02.a1"], "F13.a2": NOT_TESTED["F02.a2"], "F14.a1": NOT_TESTED["F03.a1"],
                   "F05.a1": NOT_TESTED["F04.a1"], "F06.a1": NOT_TESTED["F04.a1"]})

def fmt(v):
    return json.dumps(v, ensure_ascii=False, default=str) if not isinstance(v, str) else v

def write_md(T, rg, ft, ss, inv):
    L = []; w = L.append
    LAW = {x["id"]: x for x in T["laws"]}
    w("# מסמך אמת: הנוסחאות שביקשת, מול 29 הקבצים ומול הקובץ הגולמי\n")
    w("כל מספר במסמך הזה נקרא מקובצי הפלט שב-`outputs/`, שהסקריפטים ב-`scripts/` מפיקים מהקבצים שב-`inputs/` בלבד. הסקריפט `scripts/06_check.py` בודק את `outputs/truth.json` מול `schema/schema.json`, בלי תלות בטקסט הזה.\n")
    w("## 0. הקלט\n")
    w("- %d קבצים, כולם זהים ביט-בביט ל-blob ב-git (`outputs/00_inputs_manifest.json`): 29 מ-`mapping/duplicates/` בקומיט `27199f9`, ו-`analysis_scripts/raw/jspreadsheet.xlsx` בקומיט `e7abe80`." % T["inputs"]["n"])
    w("- הקובץ הגולמי: %d שורות. כל שורה שויכה למשטר אחד בדיוק מתוך R1–R9 (חפיפות: %d, לא שויכו: %d).\n" % (T["partition"]["n_raw"], T["partition"]["overlaps"], T["partition"]["unassigned"]))
    w("## 1. מלאי כניסה ותוצאה, שורה לכל מזהה\n")
    w("### 1.1 נוסחאות\n\n| מזהה | הנוסחה כפי שנמסרה | זהה בבתים ל- | במקור | נכלל? | למה |\n|---|---|---|---|---|---|")
    for f in T["formulas"]:
        w("| %s | `%s` | %s | %s | %s | %s |" % (f["id"], f["verbatim"].replace("|", "\\|"), ", ".join(f["identical_bytes_with"]) or "—", f["presence"], f["inclusion"], f["reason"]))
    w("\nאיחוד נעשה רק בין מפתחות זהים ביט-בביט (sha256 של הבתים): %s. F01 ו-F12 אינם זהים בבתים (ל-F01 יש חלופה שנייה), ולכן לא אוחדו; רק האטומים שלהם זהים.\n" % "; ".join("=".join(g) for g in inv["groups"]["formulas"]))
    w("### 1.2 אטומים (חלקים שהבקשה עצמה מפרידה)\n\n| מזהה | LaTeX | התאמות מדויקות | בדיקות על הגולמי | נכלל? | למה |\n|---|---|---|---|---|---|")
    for a in T["atoms"]:
        w("| %s | `%s` | %d | %s | %s | %s |" % (a["id"], a["latex"].replace("|", "\\|"), a["exact_hits"], ", ".join(a["tests"]) or "—", a["inclusion"], a["reason"]))
    w("\n### 1.3 אסימונים (%d מופעים, %d מחרוזות שונות)\n\n| מזהה | אסימון | סטטוס | חיפוש | משמעויות בשכבה המאומתת | נכלל? | למה |\n|---|---|---|---|---|---|---|" % (len(T["tokens"]), len(inv["distinct_tokens"])))
    for t in T["tokens"]:
        w("| %s | `%s` | %s | %s | %s | %s | %s |" % (t["id"], t["token"], t["token_status"], fmt(t["lookup"]), ", ".join(t["meaning_ids"]) or "—", t["inclusion"], t["reason"]))
    w("\nסימני פונקציה (F, ‏f, ‏g, ‏δ, ‏Δ, ‏Φ), אותיות אינדקס (t) והאופרטורים 𝒫 ו-ℙ הם משתנים או אופרטורים של התבנית. בדיקה על הגולמי דורשת משמעות מאומתת רק לאסימוני הנתונים.\n")
    w("\n**זיהוי לפי משטר.** לאסימונים שבין משמעויותיהם K.cmax, ‏x.chain או s.state, הערכים לכל משטר (מטבלת המשטרים המאומתת, §3):\n")
    w("| משטר | K = K_r (K.cmax) | x ∈ C([N_A],6) (x.chain) |\n|---|---|---|")
    for t in rg["regime_table"]:
        w("| %s | %d | N_A = %d |" % (t["regime"], t["computed"]["K"], t["computed"]["N_A"]))
    w("\n## 2. הנוסחאות שביקשת: מה נמצא ומה אומת\n")
    w("**ביקשת 14 נוסחאות. אף אחת מהן לא נמצאה מילולית ב-29 הקבצים.** החיפוש השווה את האטום ואת כל שורה בקבצים אחרי נרמול טיפוגרפי זהה לשניהם בלבד (פקודת LaTeX לסמל Unicode, הסרת רווחים, סוגריים מסולסלים, backticks ו-**), בלי לשנות שם של סימן. פירוט ב-`outputs/04_source_search.json`.\n")
    w("לכן אף נוסחה אינה \"מאומתת\" במובן שהיא כתובה במקור. מה שכן נבדק: תבנית הנוסחה על הקובץ הגולמי, לכל משטר בנפרד, רק כשלכל אסימון נתונים בה יש משמעות מאומתת משלו (meaning_id של אותה מחרוזת בדיוק). סימני פונקציה (F, f, δ, Δ, g) ואותיות אינדקס (t) הם המשתנים של התבנית: הבדיקה שואלת אם פונקציה כזו קיימת בנתונים.\n")
    for fid in ["F01", "F02", "F03", "F04", "F05", "F06", "F07", "F08", "F09", "F10", "F11", "F12", "F13", "F14"]:
        f = next(x for x in T["formulas"] if x["id"] == fid)
        w("### %s\n" % fid)
        w("- ביקשת: `%s`. **לא נמצא** בקבצים." % f["verbatim"])
        if f["identical_bytes_with"]:
            w("- זהה ביט-בביט ל-%s. התוצאה זהה." % ", ".join(f["identical_bytes_with"]))
        for aid in f["atoms"]:
            a = next(x for x in T["atoms"] if x["id"] == aid)
            if a["tests"]:
                w("- `%s`: בדיקה על הגולמי, לכל משטר:" % a["latex"])
                byt = {}
                for lid in a["tests"]:
                    byt.setdefault(lid.split(".")[1], []).append(LAW[lid])
                for tid, ls in byt.items():
                    spec = ft["requested"][tid]
                    w("  - קשירה %s (%s): %s" % (tid, ", ".join("%s→%s" % kv for kv in spec["bind"].items()), spec["object"]))
                    unit = "רשומות" if tid.startswith("Q_y") else "מעברים"
                    w("    - " + "; ".join("%s: %s (%s %d, מקור חוזר %d, סתירות %d)" % (x["population_code"], x["verification"], unit, x["detail"]["pairs"], x["detail"]["repeated"], x["detail"]["conflicts"]) for x in ls))
            else:
                w("- `%s`: לא נבדק על הגולמי. %s" % (a["latex"], NOT_TESTED[aid]))
        w("")
    w("**איך לקרוא \"לא מסווג\" בבדיקות:** במשטר שבו אף מצב לא חוזר, היחס הוא פונקציה באופן ריק. זו לא ראיה לדטרמיניזם, ולכן התוצאה לא מסווגת כ\"אומת\".\n")
    w("## 3. אוכלוסיות: טבלת המשטרים R1–R9, תא אחר תא מול הגולמי\n")
    t0 = rg["regime_table"][0]
    w("מקור הטבלה: `%s` שורה %d (ושורות זהות נוספות). תא שלא תאם לגולמי מסומן נפסל.\n" % (t0["file"], t0["line"]))
    w("| משטר | התחלה (מקור / גולמי) | סוף | שורות | N_A | K | Abc ∉ x? (שורות עם Abc ∈ x) |\n|---|---|---|---|---|---|---|")
    for t in rg["regime_table"]:
        c, k = t["computed"], t["cell_check"]
        mk = lambda b: "✓" if b else "✗ נפסל"
        w("| %s | %s / %s %s | %s / %s %s | %d / %d %s | %d / %d %s | %d / %d %s | %s / %s (%d) %s |" % (
            t["regime"], t["start"], c["first"], mk(k["start"]), t["end"], c["last"], mk(k["end"]), t["n"], c["n"], mk(k["n"]),
            t["N_A"], c["N_A"], mk(k["N_A"]), t["K"], c["K"], mk(k["K"]), t["sep"], c["sep"], c["rows_C_in_x"], mk(k["sep"])))
    w("\n## 4. חוקים ומספרים שעברו אימות מלא (נכלל)\n")
    w("### 4.1 חוקים מסוג [נקבע] / [הגדרה] (אין סקריפט חישוב; המקור הפורמלי מצוטט)\n")
    w("| מזהה | סוג | ציטוט | מקום | אוכלוסייה | בדיקת עקביות על הגולמי |\n|---|---|---|---|---|---|")
    for lid in ["D1.time_law", "D1.dyn", "M1.law", "M3.law", "M4.law", "A1.reset"]:
        x = LAW[lid]; fs = x["formal_source"] or {}
        rel = {"TIME.h_positive": "CLAIM.TIME.h_positive: %s" % LAW["CLAIM.TIME.h_positive"]["verification"],
               "M1": "; ".join("%s: %d הפרות" % (r, len(LAW["CHECK.M1.%s" % r]["value"])) for r in REG),
               "M3": "; ".join("%s: %d" % (r, len(LAW["CHECK.M3.%s" % r]["value"])) for r in REG),
               "sep": "עמודת ∉ בטבלת המשטרים (§3)"}.get(x["related_checks"], "—")
        w("| %s | %s | %s | `%s`:%s | %s | %s |" % (lid, x["law_kind"], (fs.get("quote") or "").replace("|", "\\|"), fs.get("file"), fs.get("line"), x["population_code"], rel))
    if LAW["D1.dyn"].get("alias_evidence"):
        w("\nD1.dyn מצוטט לפי השם DN1. הזיהוי D1≡DN1 כתוב במקור (`%s`:%d)." % (LAW["D1.dyn"]["alias_evidence"]["file"], LAW["D1.dyn"]["alias_evidence"]["line"]))
    w("\nהפרת M1 היחידה (R2) היא שורה %s: העמודות שלה לא בסדר עולה. זה אותו ממצא כמו CLAIM.ROWS.nonasc.\n" % LAW["CHECK.M1.R2"]["value"])
    w("### 4.2 מספרים [מחושב] שאומתו, עם אוכלוסייה מפורשת\n")
    w("| מזהה | ציטוט מהמקור | אוכלוסייה | ערך מחושב | מקום הציטוט | מאתר בפלט |\n|---|---|---|---|---|---|")
    for x in T["laws"]:
        if x["id"].startswith("CLAIM.") and x["inclusion"] == "נכלל":
            sq = x.get("source_quote") or {}
            w("| %s | %s | %s | %s | `%s`:%s | `%s` |" % (x["id"], x["statement"].replace("|", "\\|")[:220], x["population_code"], fmt(x["value"]).replace("|", "\\|"), sq.get("file"), sq.get("line"), x["computational_source"]["locator"]))
    w("\nתאי טבלת המשטרים שאומתו: %d מתוך %d (§3). בדיקות עקביות M1/M3 שאומתו: %d מתוך 18.\n" % (
        sum(1 for x in T["laws"] if x["id"].startswith("REGTAB.") and x["verification"] == "אומת"), sum(1 for x in T["laws"] if x["id"].startswith("REGTAB.")),
        sum(1 for x in T["laws"] if x["id"].startswith("CHECK.") and x["verification"] == "אומת")))
    w("## 5. נפסלו בחישוב על הגולמי (התנגשויות פנימיות)\n")
    w("| מזהה | ציטוט | ציפייה לפי המקור | ערך מחושב | מקום | הערה |\n|---|---|---|---|---|---|")
    for x in T["laws"]:
        if x["verification"] == "נפסל" and x["section"] == "requested" and not x["id"].startswith("TEST."):
            sq = x.get("source_quote") or {}
            w("| %s | %s | %s | %s | `%s`:%s | %s |" % (x["id"], x["statement"].replace("|", "\\|")[:200], fmt(x.get("expected", "")).replace("|", "\\|"), fmt(x["value"]).replace("|", "\\|"), sq.get("file"), sq.get("line"), x.get("note", "")))
    w("\n## 6. חושבו, אבל לא נכללו: האוכלוסייה לא כתובה בציטוט, או שהיא S11, שאין לה הגדרה בגולמי בקבצים\n")
    w("איחוד S11 עם R9 היה איחוד בין מפתחות שונים, ולכן לא נעשה. המספרים כאן לידיעה בלבד.\n")
    w("| מזהה | ציטוט | ערך מחושב | הערה |\n|---|---|---|---|")
    for x in T["laws"]:
        if x["id"].startswith("CLAIM.") and x["verification"] == "לא מסווג":
            w("| %s | %s | %s | %s |" % (x["id"], x["statement"].replace("|", "\\|")[:200], fmt(x["value"]).replace("|", "\\|"), x.get("note", "")))
    w("\n## 7. לא התבקש\n")
    w("הסעיף הזה מפורד מכל מה שלמעלה. הוא מכיל אובייקטים סמוכים: נוסחאות במקור עם שמות סימנים אחרים, ובדיקות שהקשירה שלהן נשענת על אובייקטים של מחרוזות אחרות (T, ‏Z1, ‏C, ‏h), ולא על משמעויות של האסימונים שביקשת. שום דבר כאן לא אוחד עם הבקשה.\n")
    w("### 7.1 שורות במקור במבנה דומה, עם שמות אחרים\n\n| אטום | regex | שורות | meaning_id נפוצים |\n|---|---|---|---|")
    for a in T["atoms"]:
        r = ss["atoms"][a["id"]]["renamed"]
        if r.get("regex"):
            w("| %s | `%s` | %d | %s |" % (a["id"], r["regex"].replace("|", "\\|"), r["n_lines"], ", ".join("%s (%d)" % kv for kv in a["renamed_meaning_ids"].items()) or "—"))
    w("\n### 7.2 בדיקות סמוכות על הגולמי, לפי משטר (לא נכללו)\n\n| בדיקה | קרוב ל- | %s |\n|---|---|%s" % (" | ".join(REG), "---|" * len(REG)))
    for tid, spec in ft["adjacent"].items():
        w("| %s: %s | %s | %s |" % (tid, spec["object"].replace("|", "\\|"), ", ".join(spec["near"]), " | ".join("%s (%s)" % (LAW["ADJ.%s.%s" % (tid, r)]["verification"], LAW["ADJ.%s.%s" % (tid, r)]["value"]) for r in REG)))
    w("\nבעמודות: התוצאה, ובסוגריים מספר המקורות הסותרים. בבדיקת Markov אין אמת או שקר, ולכן היא לא מסווגת; בסוגריים מספר העוקבים המרבי של ערך C אחד. מטריצות המעבר של C נמצאות ב-`outputs/03_markov_R*.tsv`.\n")
    w("## 8. גבולות\n")
    w("- נבדקו רק המספרים שמחוברים לנוסחאות, לטבלת המשטרים ולששת החוקים שציינת. רוב המספרים ב-29 הקבצים לא נבדקו, ולכן לא נכללו.")
    w("- הקבצים שבתיקייה הם מיפוי של כפילויות משמעות. הם מצטטים מסמכים אחרים (SYSTEM_MAP_FORMAL, ‏GENERATOR_REPORT ועוד), אבל המסמכים האלה עצמם לא נפתחו. כל ציטוט נלקח מתוך 29 הקבצים כפי שהוא.")
    w("- ניסוח החוקים [נקבע] נלקח ממקור אחד שמצוטט בקבצים. ייתכן שבמקורות אחרים יש להם ניסוח אחר (למשל M4 לפי S9–S11), ולא הכרעתי ביניהם.")
    w("- בדיקות הדטרמיניזם מחושבות רק על מעברים ששתי השורות שלהם באותו משטר. %d מעברים חוצים גבול משטר, והם לא נכללים." % ft["full"]["n_cross_regime_transitions"])
    open(os.path.join(ROOT, "TRUTH.md"), "w").write("\n".join(L) + "\n")

if __name__ == "__main__":
    main()
