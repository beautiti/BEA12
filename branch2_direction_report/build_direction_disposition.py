"""Verdict for each of the 2,287 branch-2 checks against the research direction:
'find the deterministic structure and the state-to-state transition function' (state s(d) = (x, Abc) on D, time = day d, finite dynamical system (V=F_q^n embedding, f: V->V), identification + criteria A-D, S11).
Usage: python3 -I build_direction_disposition.py 02_brave-brown_CHECK_LEDGER.csv -> direction_disposition_2287.csv
Verdicts:
  KEEP     in the direction, valid as a fact/refutation; rerun on S11
  REPLACE  question is in the direction, the method is invalid -> disqualified as executed; replaced by mandatory test T#
  INFRA    not a test: precondition or exact reference used by the mandatory tests
  OUT      disqualified: outside the direction (does not ask what F is or what F must satisfy)
  INVALID  disqualified: invalid in itself (tautology, false claim, pooled across regimes)
"""
import sys, csv, collections
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
def has(t, *k): t = t.lower(); return any(x.lower() in t for x in k)
TRANS = ("transition", "z+1", "dz", "lag", "פיגור", "acf", "ljung", "next", "consecutive", "increase", "continu",
         "counter", "row 32", "row 33", "row 34", "מעבר", "עוקב", "המשך", "position increases", "monoton")
def verdict(r):
    c, s, t = r["קטגוריה"], r["מקור"], r["הבדיקה"]
    if c == "TAUT":  return "INVALID", "-", "טאוטולוגיה: נובעת מהגדרת המרחב או מהמיון, ואינה מידע על F"
    if c == "FALSE": return "INVALID", "-", "טענה שקרית, מופרכת על S11 או בלי קוד"
    if c == "POOL":
        if has(t + s, *TRANS): return "INVALID", "I2/I4/I5", "סדרה מאוחדת על פני משטרים. השאלה על מעבר נבדקת מחדש בתוך S11 בבדיקת החובה"
        return "INVALID", "-", "סדרה מאוחדת על פני משטרים, ואינה שאלה על מעבר"
    if c == "STAT":
        if "lattice_path" in s: return "REPLACE", "I2/I3/I4", "שאלה על מעברים עוקבים. השיטה (p, Poisson, ייחוס 'כל הזוגות') פסולה"
        if "abc_clock" in s or "stage1_time" in s: return "REPLACE", "I1", "שאלה על תלות בזמן (F לא־אוטונומית או G(d)). השיטה (Fisher g, χ², ANOVA) פסולה"
        if "relations" in s:
            if has(t, "פיגור", "lag", "חפיפה"): return "REPLACE", "I2/I3", "שאלה על מעברים עוקבים. השיטה (z, p) פסולה"
            if has(t, "חודש", "יום בשבוע", "יום בחודש", "מגמת", "מחזור", "m="): return "REPLACE", "I1", "שאלה על תלות בזמן. השיטה (F, η², p) פסולה"
            return "OUT", "-", "מבחן התפלגות (χ² מול אחידות). אינו שאלה על F"
        if "generator" in s:
            if has(t, *TRANS): return "REPLACE", "I2", "שאלה על תלות ברשומה הקודמת. השיטה (acf, Ljung–Box) פסולה"
            return "OUT", "-", "מבחן התפלגות או אחידות. אינו שאלה על F"
        if "structural_breaks" in s: return "OUT", "-", "חלוקת משטרים (LR, BIC). ההיקף קבוע ל־S11, ואינה שאלה על F"
        return "OUT", "-", "ערך צפוי תחת אי־תלות. אינו שאלה על F"
    if c == "ENC":
        if has(t + s, *TRANS) or "T13" in s or "why_329" in s or "answer4q" in s or "facts4q" in s or "verify_answers" in s:
            return "REPLACE", "I2/I3/I4", "שאלה על מעבר או המשך, נמדדה על z או rank שתלויים בקידוד. מוחלפת במעבר מבני"
        return "OUT", "-", "תכונה של הקידוד z, לא של המערכת"
    if c == "REV":   return "REPLACE", "I2/I6", "שאלה על המשך או מונוטוניות במעבר. רצה בסדר זמן הפוך על W328"
    if c == "SORT":  return "OUT", "-", "מתאם בין קואורדינטות בתוך רשומה (תכונת המיון). אינו מעבר"
    if c == "SAMPLE":return "OUT", "-", "טענה על המרחב בדגימה. אינה שאלה על F"
    if c == "V-SPACE":
        if has(t, "lattice", "meet", "join", "distribut", "mu", "μ", "aut", "biject", "gap map", "incidence", "intersection", "overlap",
               "c(37,6)", "|delta|", "|d|", "2,324,784", "16,273,488", "covering", "rank"):
            return "INFRA", "I0", "נקודת ייחוס או מבנה שבדיקות המעבר נשענות עליו. לא בדיקה"
        return "OUT", "-", "עובדה על המרחב שאינה נדרשת לבדיקת F"
    if c == "V-DATA":
        if has(t, "duplicate", "repeat", "distinct", "כפול", "unique", "ייחוד"): return "KEEP", "I0/I8", "חזרות של מצבים: קובע מה אפשר לבדוק על F"
        if has(t, *TRANS): return "REPLACE", "I2/I3", "עובדה על מעברים, נספרה על W328 או בייחוס פסול. נספרת מחדש ב־S11"
        if has(t, "subset of d", "1 <=", "<=", "q<w", "range", "טווח", "member"): return "INFRA", "I0/I8", "תנאי מקדים: כל מצב ב־D"
        return "OUT", "-", "תכונה סטטית של קבוצת הרשומות (סימטריה, כיסוי, חוקים E). אינה מעבר"
    if c == "DESC":
        if "stage1_time" in s: return "INFRA", "I1", "טבלאות ימים ופערים: הקלט מהזמן ל־F לא־אוטונומית. לא בדיקה"
        return "OUT", "-", "תיאור סטטיסטי. אינו שאלה על F"
    if c == "ARITH": return "OUT", "-", "חשבון. אינו שאלה על F"
    if c == "CATCH":
        if "verify_answers" in s: return "KEEP", "I2", "הפרכה נכונה של טענת המשך (מעבר). נרשמת כהפרכה"
        return "OUT", "-", "הפרכה של טענה שאינה על F (נפח, אנטרופיה, מוביוס). נרשמת במרשם התיקונים בלבד"
    if c == "IMPL":  return "OUT", "-", "בדיקת יחידה של קוד. שייכת ל־CI, לא למחקר"
    if c == "HARD":
        if "constraints" in s: return "REPLACE", "I0/I8", "חזרות של רשומות, עם ערך מוקלד. מחושב מחדש ב־T1"
        return "OUT", "-", "צפי מוקלד במדחסים. אינו שאלה על F"
    if c == "BUG":   return "OUT", "-", "בדיקה ריקה מתוכן. אינה שאלה על F"
    return "UNMAPPED", "?", "?"
out = csv.writer(open("direction_disposition_2287.csv", "w", encoding="utf-8-sig", newline=""))
out.writerow(["#", "מקור", "מזהה", "הבדיקה", "היקף", "קטגוריה", "פסיקה לפי הכיוון", "בדיקת חובה מחליפה", "נימוק", "הערת היקף"])
cnt = collections.Counter(); bycat = collections.defaultdict(collections.Counter); bysrc = collections.defaultdict(collections.Counter)
for r in rows:
    v, tgt, why = verdict(r)
    if v == "KEEP" and "S11" not in r["היקף"]:
        v, why = "REPLACE", why + ". רץ על " + r["היקף"] + " ולא על S11, ולכן נספר מחדש ב־S11"
    cnt[v] += 1; bycat[r["קטגוריה"]][v] += 1
    src = r["מקור"].split(" (")[0]; src = "blind_audit" if src.startswith("blind_audit") else ("full_4558" if src.startswith("full_4558") else src)
    bysrc[src][v] += 1
    notes = []
    if r["היקף"].startswith("W328"): notes.append("רץ על W328: פסול בהיקף")
    if has(r["הבדיקה"] + r["מקור"], *TRANS) or r["קטגוריה"] == "REV" or "lattice_path" in r["מקור"]:
        notes.append("מעבר לפי אינדקס שורה (שורה עוקבת), לא לפי ימים: סותר את K3")
    note = "; ".join(notes)
    out.writerow([r.get("﻿#") or r.get("#"), r["מקור"], r["מזהה"], r["הבדיקה"], r["היקף"], r["קטגוריה"], v, tgt, why, note])
assert "UNMAPPED" not in cnt
V = ["KEEP", "REPLACE", "INFRA", "OUT", "INVALID"]
print("TOTAL", len(rows), {k: cnt[k] for k in V})
print("\nBY CATEGORY"); [print(f"| {c} | {sum(v.values())} | " + " | ".join(str(v[k]) for k in V) + " |") for c, v in sorted(bycat.items(), key=lambda z: -sum(z[1].values()))]
print("\nBY SOURCE");   [print(f"| `{c}` | {sum(v.values())} | " + " | ".join(str(v[k]) for k in V) + " |") for c, v in sorted(bysrc.items(), key=lambda z: -sum(z[1].values()))]
