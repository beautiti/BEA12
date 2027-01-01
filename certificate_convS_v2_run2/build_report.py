#!/usr/bin/env python3
# build_report.py - verification_report.json and verification_report.md (Hebrew).
# A claim is PASS only if every check linked to it in claim_map.py exists in its report and is PASS (no PASS by inference).
# Refuses (exit 1): a claim without checks, a linked check missing from its report, a check in a report that no claim links (orphan).
# The fact table re-reads its evidence from git and from the reports at build time.
import json, re, os, sys, hashlib, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # python3 -I leaves the script folder off sys.path
import claim_map as CM

sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
def parse(path):
    d = {}; info = []
    for l in open(path):
        m = re.match(r"^(\S+)\s+(PASS|FAIL)\s\s(.*)$", l.rstrip("\n"))
        if m: d[m.group(1)] = (m.group(2), m.group(3))
        elif "INFO" in l: info.append(l.strip())
    return d, info
REP = {k: parse(v[0]) for k, v in CM.REPORTS.items()}
problems = []
linked = set()
def evaluate(c):
    rows = []; ok = bool(c["checks"])
    if not c["checks"]: problems.append("claim %s has no check" % c["id"])
    for rk, ids in c["checks"].items():
        for i in ids:
            linked.add((rk, i)); st = REP[rk][0].get(i)
            if st is None: problems.append("claim %s: check %s/%s not found" % (c["id"], rk, i)); ok = False; rows.append((rk, i, "MISSING", "")); continue
            ok &= st[0] == "PASS"; rows.append((rk, i, st[0], st[1]))
    return ok, rows
res = [(c,) + evaluate(c) for c in CM.CLAIMS]; ext = [(c,) + evaluate(c) for c in CM.EXTRA]
orphans = sorted("%s/%s" % (rk, i) for rk, (d, _) in REP.items() for i in d if (rk, i) not in linked)
problems += ["orphan check %s (no claim links it)" % o for o in orphans]
ids25 = [c["id"] for c in CM.CLAIMS]
assert ids25 == ["0", "0b"] + [str(i) for i in range(1, 26)], ids25

# ---- fact table: evidence re-read now
def git(rev, path): return subprocess.run(["git", "show", "%s:%s" % (rev, path)], capture_output=True).stdout
A88 = "a88efff56746487f6b884d4498f04fe832eb379b"; BASE = "branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity/"
raw = git(A88, BASE + "certificates/convS_certificate.json"); old = json.loads(raw)
k476 = old["edges"].index([4, 76]); nxt = old["edges"][k476 + 1]
doc = git(A88, BASE + "IDENTITY_36D7_FORMAL.md").decode().splitlines()
q = lambda n: doc[n - 1].strip()
cert = json.load(open("certificate.json")); cl = cert["claimed"]
IND = REP["independent"][0]; TRI = REP["triangulation"][0]; LRS = REP["lrsgmp"][0]; INT = REP["integrality"][0]; EXT = REP["extras"][0]; NMZ = REP["normaliz"][0]
FACTS = [
 ("ברשימה: \"edges נקטע אחרי [4,76], ויש העתק שני של האובייקט\"", "שקר (לגבי הקובץ ב־a88efff)",
  "sha256 של הקובץ %s; הוא נקרא כ־JSON בלי שגיאה; המחרוזת \"claimed\" מופיעה בו %d פעמים; אחרי [4,76] (מקום %d) בא %s; מספר הסימפלקסים %d"
  % (hashlib.sha256(raw).hexdigest(), raw.count(b'"claimed"'), k476, nxt, len(old["triangulation_simplices"]))),
 ("ברשימה: \"m₇ = 36 − Σ₀⁶mᵢ, וזה לא נכון\"", "שקר",
  "מ־Σm = 36 (שדה equalities) נובע m₇ = 36 − Σ₀⁶mᵢ. במסמך, שורה 324: «%s»" % q(324)),
 ("בלי המשוואה, 128 השורות לא חוסמות את m₇ ב־ℝ⁸", "אמת", "lrsgmp L3: %s" % LRS["L3"][1]),
 ("ב־claimed של התעודה הישנה אין n_simplices", "אמת", "המפתחות ב־claimed הישן: %s" % sorted(old["claimed"].keys())),
 ("התעודה הישנה (JSON) לא כוללת את יחס אוילר", "אמת", "המחרוזת euler מופיעה בקובץ %d פעמים" % raw.lower().count(b"euler")),
 ("4,688,720 נקודות שריג פנימיות", "אמת", "integrality I6: %s ; independent Q18: %s" % (INT["I6"][1], IND["Q18"][1])),
 ("יחס הנפח 5,615,587,475 / 13,060,694,016", "אמת", "integrality I9: %s" % INT["I9"][1]),
 ("conv(S) אינו simplicial, וגם אינו simple", "אמת (שני מושגים שונים, ושניהם נבדקו)", "independent Q15: %s" % IND["Q15"][1]),
 ("השילוש אינו אונימודולרי", "אמת", "triangulation T2: %s; מספר הסימפלקסים עם ‎|det| = 1: %d" % (TRI["T2"][1], cl["n_unimodular_simplices"])),
 ("קיים שילוש אונימודולרי כלשהו של conv(S)", "לא הוכרע כאן", "לא נבדק. זו לא טענה של התעודה"),
 ("השילוש הוא pulling", "אמת: pulling לקסיקוגרפי, וגם רגולרי", "T7: %s ; T8: %s" % (TRI["T7"][1], TRI["T8"][1])),
 ("הסימטריה היחידה ששומרת על S היא הזהות", "אמת", "normaliz A1: %s ; A2: %s ; extras X4: %s" % (NMZ["A1"][1], NMZ["A2"][1], EXT["X4"][1])),
 ("P של משפט 4 ≠ conv(S)", "אמת", "שורה 134 במסמך: «%s» ; lrsgmp L4: %s" % (q(134), LRS["L4"][1])),
 ("23 מול 22 מזהי בדיקה", "הוסבר", "extras X5: %s" % EXT["X5"][1]),
 ("37 = טווח הערכים של x; ‏m₇ = 37 − y₇", "אמת", "שורה 39: «%s» ; שורה 43: «%s»" % (q(39), q(43))),
 ("36 = Σm (אורך הצלע של 36Δ₇)", "אמת", "שורה 72: «%s»" % q(72)),
 ("36 ב־C(36,5) = ‏37 הערכים בלי v (= C)", "אמת. הניסוח \"37 בלי v\" הוא שלי, והוא נבדק בספירה", "שורה 108: «%s» ; ספירה ישירה: 7·C(36,5) = 2,638,944 = Σ N_k (integrality I2b)" % q(108)),
]
IDP = json.load(open("integrality_report.json")).get("IDP")

out = {"certificate": "certificate.json", "certificate_sha256": sha("certificate.json"),
       "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
       "rule": "a claim is PASS only if every linked check is PASS in its own report; no PASS is inferred",
       "reports": {k: {"file": v[0], "source": v[1], "sha256": sha(v[0])} for k, v in CM.REPORTS.items()},
       "claims": [{"id": c["id"], "statement": c["statement"], "status": "PASS" if ok else "FAIL", "control_values": c["control_values"],
                   "evidence": [{"report": rk, "source": CM.REPORTS[rk][1], "check": i, "status": st, "message": msg} for rk, i, st, msg in rows]}
                  for c, ok, rows in res],
       "additional_statements": [{"id": c["id"], "statement": c["statement"], "status": "PASS" if ok else "FAIL", "control_values": c["control_values"],
                   "evidence": [{"report": rk, "check": i, "status": st, "message": msg} for rk, i, st, msg in rows]} for c, ok, rows in ext],
       "IDP": IDP, "orphan_checks": orphans, "problems": problems,
       "summary": {"claims_PASS": sum(1 for c, ok, r in res if ok), "claims_total": len(res),
                   "additional_PASS": sum(1 for c, ok, r in ext if ok), "additional_total": len(ext)}}
json.dump(out, open("verification_report.json", "w"), indent=1, ensure_ascii=False)

SRC = {"lrsgmp": "lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד)", "cddgmp": "cddlib‑GMP (scdd_gmp, cdd.gmp)", "normaliz": "Normaliz -B (GMP) + PyNormaliz",
       "independent": "מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם)", "triangulation": "שלם מדויק, לא GMP (Python int, Bareiss)",
       "integrality": "מנייה שלמה מדויקת, לא GMP (numpy עם חסם) + Normaliz -B", "extras": "שלם מדויק, לא GMP (Python)", "negative": "ביקורת נגדית"}
L = []
w = L.append
w("# דוח אימות: התעודה ל־conv(S) (גרסה 2)")
w("")
w("- **התעודה:** `certificate.json`. ‏sha256: `%s`" % out["certificate_sha256"])
w("- **נוצר (UTC):** %s" % out["generated_utc"])
w("- **הכלל:** טענה מקבלת PASS רק אם **כל** הבדיקות שמקושרות אליה עברו, כל אחת בדוח של עצמה. שום PASS לא נגזר בעקיפין.")
w("- **קישור טענה ↔ בדיקה:** `claim_map.py` (מוטמע גם בתעודה, בשדה `claim_to_check_map`). הסקריפט נכשל אם יש טענה בלי בדיקה, בדיקה מקושרת שחסרה, או מזהה בדיקה שאף טענה לא מקשרת. מזהים יתומים: **%s**. בעיות: **%s**." % (len(orphans), len(problems)))
w("")
w("## סיכום: %d/%d טענות PASS (כולל 0 ו־0ב), %d/%d קביעות נוספות PASS" % (out["summary"]["claims_PASS"], out["summary"]["claims_total"], out["summary"]["additional_PASS"], out["summary"]["additional_total"]))
w("")
w("| # | הטענה | תוצאה | מקורות ההוכחה | ערכי ביקורת |")
w("|---|---|---|---|---|")
for c, ok, rows in res + ext:
    srcs = []
    for rk, ids in c["checks"].items():
        srcs.append("%s: %s" % (SRC[rk], ", ".join(ids)))
    cv = "; ".join("%s = %s" % (k, v) for k, v in c["control_values"].items())
    w("| %s | %s | **%s** | %s | %s |" % (c["id"], c["statement_he"], "PASS" if ok else "FAIL", "<br>".join(srcs), cv.replace("|", "/")))
w("")
w("**IDP** (תכונת הפירוק השלם; זו לא טענה של התעודה): %s" % IDP)
w("")
w("## הראיות: כל בדיקה כפי שהודפסה בדוח שלה")
w("")
for c, ok, rows in res + ext:
    w("### %s. %s: **%s**" % (c["id"], c["statement_he"], "PASS" if ok else "FAIL"))
    for rk, i, st, msg in rows:
        w("- `%s` (%s) %s **%s**: %s" % (CM.REPORTS[rk][0], CM.REPORTS[rk][1], i, st, msg))
    w("")
w("## טבלת עובדות: אמת או שקר, עם מקור לכל קביעה")
w("")
w("הראיות נקראות מחדש בכל בנייה של הדוח: מ־git (קומיט a88efff) ומהדוחות שבתיקייה.")
w("")
w("| הקביעה | דין | המקור או החישוב |")
w("|---|---|---|")
for a, b, c in FACTS:
    w("| %s | **%s** | %s |" % (a, b, c.replace("|", "/")))
w("")
w("## איך כל סעיף במפרט נסגר")
w("")
w("ההפניות בטבלה ניתנות לבדיקה: כל אחת מצביעה על בדיקה בדוח או על שדה בתעודה.")
w("")
SPEC = [
 ("עיגון עצמאי של הגדרת S", "שדה `state_set_definition` בתעודה: D, ‏y, ‏Phi, ‏S, שלושת התנאים, ‏`k_range [1, 6]`, הנוסחה ל־|S| והפירוק שלה, ‏`size_by_k`. integrality I1, ‏I2, ‏I2b"),
 ("נעילת k ∈ {1..6}", "`k_range: [1, 6]`. ‏`m7_equal_0`: ‏1,839,292. ‏`if_condition_iii_were_applied_to_k_equal_7`: ‏9,059,324. ביקורת נגדית NC10 (k_range [1,7] נדחה)"),
 ("Σm = 36 כשדה מתמטי", "`equalities: [{a: [1]*8, b: 36}]`. ב־lrs וב־cdd היא מוזנת כ־`linearity` (L2, ‏C5). בלעדיה מתקבל ישר (L3)"),
 ("טענות 6–9: בדיקה ישירה", "independent Q14 בודקת את f₂..f₅ = 1224, 1775, 1476, 665 ישירות. אוילר מסומן כבדיקת שפיות בלבד (X7)"),
 ("23 מול 22", "extras X5 וקובץ `extras/old_verifier_id_mapping.json`"),
 ("שתי רמות בשילוש", "רמה 1 (T2, ‏T3): דטרמיננטות וסכום. בדוח נכתב במפורש שרמה 1 לבדה אינה מוכיחה. רמה 2 (T4–T9, ‏Q10–Q12): זיווג רכסים, דרגת כיסוי, רגולריות"),
 ("הפרדה בין V ∪ H לטענה 25", "integrality I3 (חצי 1), ‏I4 (חצי 2), ‏I5 (שוויון קבוצות). ‏Q16, ‏Q17"),
 ("אריתמטיקה מדויקת בלבד", "lrsgmp (GMP בלבד, נבנה מקוד מקור), ‏scdd_gmp ו־cdd.gmp, ‏Normaliz עם ‎-B. ‏lrs 7.1 ההיברידי משמש להשוואת גרסאות בלבד (L5)"),
 ("ממד 8 מול 7 ועיוות נפח", "הטלה אונימודולרית (Q01, ‏`canonical_projection`). נפח מנורמל בשריג ℤ⁷ (V1, ‏L1)"),
 ("היפוך סימן ומיקום b", "`conventions.engine_translation`. ‏`metadata.sign_checks`: כל שורה מתורגמת נבדקה על קודקוד ועל m*"),
 ("הזזת ממד ב־FVector של Normaliz", "normaliz F1: היישור נקרא מהפלט עצמו (embedding dimension = 8, affine dimension = 7)"),
 ("Volume מול EuclideanVolume", "נקרא רק `volume (lattice normalized)` (normaliz V1)"),
 ("ניוון ב־lrs וחיתוך", "lrsgmp L6: בלי אופציות חיתוך, ובכל פלט יש `end` ושורת `*Totals`"),
 ("LatticePoints וזיכרון", "שימוש ב־NumberLatticePoints וב־EhrhartSeries בלבד (P1, ‏S1)"),
 ("IsIntegrallyClosed מול טענה 25", "IsIntegrallyClosed לא שימש: לפי המדריך של Normaliz 3.10.2, סעיף 5.2.15, הוא עוסק במונואיד שנוצר מהקלט. ‏IDP נבדק דרך HilbertBasis על קלט polytope. טענה 25 מוכרעת רק ב־I3–I5"),
 ("דגלי CLI מול ‎--help", "`engines/outputs/normaliz_help.txt` נשמר. ל־lrsgmp ול־scdd_gmp אין ‎--help: כל אחד מהם מנסה לפתוח קובץ בשם \"--help\" ומדפיס שגיאה. האופציות שלהם נכתבות בתוך קובץ הקלט (linearity, ‏volume)"),
 ("שדות סעיף 4", "spec_version, ‏canonical_projection, ‏state_set_definition, ‏strict_interior_point, ‏vertex_facet_incidence, ‏triangulation_lifting_weights (79 משקולות), ‏ehrhart_h_star_vector, ‏engine_attestations, ‏claim_to_check_map"),
]
w("| הסעיף במפרט | איפה ואיך נסגר |")
w("|---|---|")
for a, b in SPEC:
    w("| %s | %s |" % (a, b))
w("")
w("## המפרט שלך, מילה במילה")
w("")
w("הטקסט המלא, בלי שינוי, נמצא בקובץ `USER_SPEC_verbatim.md` (sha256 `%s`). הוא מועתק כאן במלואו:" % sha("USER_SPEC_verbatim.md"))
w("")
w(open("USER_SPEC_verbatim.md").read().split("\n", 1)[1])
open("verification_report.md", "w").write("\n".join(L) + "\n")
print("claims PASS %d/%d ; additional PASS %d/%d ; orphans %d ; problems %d" % (out["summary"]["claims_PASS"], out["summary"]["claims_total"],
      out["summary"]["additional_PASS"], out["summary"]["additional_total"], len(orphans), len(problems)))
for p in problems: print("PROBLEM", p)
sys.exit(1 if problems or out["summary"]["claims_PASS"] != out["summary"]["claims_total"] or out["summary"]["additional_PASS"] != out["summary"]["additional_total"] else 0)
