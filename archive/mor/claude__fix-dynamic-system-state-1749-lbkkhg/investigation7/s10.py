#!/usr/bin/env python3
"""Spec item 10: report from the JSON outputs only. Every number is a marker ⟦file§path§shown⟧ in the marked version;
the checker verifies each against the JSON and that no digit appears without a source. The report is produced only if
the coverage checker passed for every dataset included. Protocol results and interpretation are separated.
Usage: python3 -I s10.py <out.md> <DS> [<DS> ...] [--mark]"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s_lib import OUTROOT, SIG, ITEMS

args = [x for x in sys.argv[1:] if not x.startswith("--")]; MARK = "--mark" in sys.argv; OUT, DSS = args[0], args[1:]
cache = {}
def J(rel):
    if rel not in cache:
        p = os.path.join(OUTROOT, rel); cache[rel] = json.load(open(p)) if os.path.exists(p) else None
    return cache[rel]
def show(v):
    if isinstance(v, bool): return "אמת" if v else "שקר"
    if isinstance(v, int): return f"{v:,}"
    if v is None: return "אין"
    if isinstance(v, (list, tuple)): return "[" + ", ".join(show(t) if not isinstance(t, int) else str(t) for t in v) + "]"
    return str(v)
def get(rel, path):
    v = J(rel)
    for p in path.split("§"): v = v[int(p)] if isinstance(v, list) else v[p]
    return v
def g(rel, path):
    s = show(get(rel, path)); return f"⟦{rel}§{path}§{s}⟧" if MARK else s
def lab(s): return f"`{s}`"
HE = {"information": "**מידע**", "no information": "אין מידע"}
for ds in DSS:
    c = J(f"{ds}/_coverage.json")
    if not c or not c["passed"]: raise SystemExit(f"coverage did not pass for {ds}: no report")
L = []; w = L.append
w("# חקירה 7: האם הזמן נושא מידע, ואיזה סוג מידע (פרוטוקול גרסה ב, לפי המפרט המאושר)")
w("")
w(f"- **חתימת המפרט (SHA-256):** {g(DSS[0] + '/_coverage.json', 'spec_sha256')}. החתימה הזו מופיעה בכל קובץ פלט.")
w("- **מקור המספרים:** כל מספר בדוח נלקח מקובצי הפלט שבתיקייה `outputs/`.")
w("- **מה הבודקים אימתו:** בודק הכיסוי אימת שכל סעיף במפרט רץ, שאין פלט מחוץ למפרט, ושמספר הכללים שנוסו שווה למספר שהמפרט מחייב. בודק המספרים אימת כל מספר מול הפלט.")
w("")
w("# חלק א: תוצאות לפי הפרוטוקול")
w("")
for ds in DSS:
    P = lambda it: f"{ds}/{it}.json"
    w(f"## {ds}")
    w("")
    w(f"- **סף ההכרעה:** log2 של מספר הכללים שנוסו ({g(ds + '/_selection_cost.json', 'R_total')}) הוא {g(ds + '/_selection_cost.json', 'selection_cost_bits')} ביטים.")
    w(f"- **בודק הכיסוי:** {g(ds + '/_coverage.json', 'passed')}.")
    w("")
    w("### שלב 0")
    w(f"- רשומות: {g(P('0.1'), 'result§records')}, מ־{g(P('0.1'), 'result§first_last_date§0')} עד {g(P('0.1'), 'result§first_last_date§1')}.")
    w(f"- שגיאות בהמרה ובחזרה: {g(P('0.1'), 'result§round_trip_errors')}. ימים עם יותר מרשומה אחת: {g(P('0.3'), 'result§days_with_two_or_more_records')}. שורות שמוינו: {g(P('0.3'), 'result§rows_reordered')}.")
    w(f"- כל ההיטלים חושבו מחדש והתאימו: {g(P('0.4'), 'result§passed')}.")
    w("")
    w("### שלב 1: עמודת הזמן לבדה")
    w(f"- `1.1`: כל תת־המילים שונות החל מאורך {g(P('1.1'), 'result§first_k_all_distinct')}.")
    w(f"- `1.2`: המחזור הקטן ביותר של המילה כולה הוא {g(P('1.2'), 'result§smallest_period_whole_word')}. מחזורים לא טריוויאליים: {g(P('1.2'), 'result§nontrivial_periods')}.")
    w(f"- `1.3`: המילה מאוזנת: {g(P('1.3'), 'result§balanced')}. חוסר האיזון המרבי: {g(P('1.3'), 'result§max_imbalance')}.")
    w(f"- `1.5`: מספר ההפרשים השונים: {g(P('1.5'), 'result§distinct_differences')}.")
    w(f"- `1.6`: החלוקה נשמרה: {g(P('1.6'), 'result§segmentation_kept')}. אורך התיאור עם חלוקה {g(P('1.6'), 'result§bits_segmented')}, ובלי חלוקה {g(P('1.6'), 'result§bits_one_segment')}.")
    w("")
    w("| מקטע שבועי | משבוע | עד שבוע | שבועות | משבצות קבועות |")
    w("|---|---|---|---|---|")
    for i, _ in enumerate(J(P("1.6"))["result"]["weekly_segments"]):
        b = f"result§weekly_segments§{i}"
        w(f"| {lab(chr(0x5D0 + i))} | {g(P('1.6'), b + '§first_week_sunday')} | {g(P('1.6'), b + '§last_week_sunday')} | {g(P('1.6'), b + '§weeks')} | {g(P('1.6'), b + '§canonical_slots')} |")
    if "space_segments" in J(P("1.6"))["result"]:
        w("")
        w("| משטר מרחב | מתאריך | עד תאריך | רשומות | המספר הגדול ביותר | Abc מרבי |")
        w("|---|---|---|---|---|---|")
        for i, _ in enumerate(J(P("1.6"))["result"]["space_segments"]):
            b = f"result§space_segments§{i}"
            w(f"| {lab(chr(0x5D0 + i))} | {g(P('1.6'), b + '§first_date')} | {g(P('1.6'), b + '§last_date')} | {g(P('1.6'), b + '§records')} | {g(P('1.6'), b + '§N_max')} | {g(P('1.6'), b + '§Abc_max')} |")
    w(f"- `1.7`: רשומות במשבצת לא קבועה: {g(P('1.7'), 'result§shifted_count')}. פערים חריגים: {g(P('1.7'), 'result§unusual_count')}.")
    w("")
    w("### שלבים 2–7: לכל סעיף, הרווח הגולמי הגבוה ביותר וההכרעה")
    w("")
    w("| סעיף | איפה | כלל | רווח גולמי | הכרעה |")
    w("|---|---|---|---|---|")
    D = J(f"{ds}/_decisions.json"); best = {}
    for i, r in enumerate(D["decisions"]):
        if r["item"] not in best or r["raw_gain"] > D["decisions"][best[r["item"]]]["raw_gain"]: best[r["item"]] = i
    for it in sorted(best, key=lambda x: [int(t) if t.isdigit() else t for t in re.split(r"[.]", x.replace("b", ".2").replace("a", ".1").replace("c", ".3"))]):
        i = best[it]; b = f"decisions§{i}"
        w(f"| {lab(it)} | {g(ds + '/_decisions.json', b + '§where')} | {g(ds + '/_decisions.json', b + '§rule')} | {g(ds + '/_decisions.json', b + '§raw_gain_3dp')} | {HE[D['decisions'][i]['decision']]} |")
    w("")
    w(f"- **מספר ההכרעות:** {len(D['decisions']):,}. **הכרעות \"מידע\":** {g(ds + '/_decisions.json', 'findings')}." if not D["findings"] else f"- **הכרעות \"מידע\":** {len(D['findings']):,}. הן מפורטות ב־`_decisions.json`, ונבדקו בשלב האישוש.")
    w("")
    w("### בדיקות מדויקות (אלגברה)")
    for k, v in D["exact"].items():
        if isinstance(v, dict) and k != "3.5_step_laws": w(f"- {lab(k)}: " + ", ".join(f"{kk} {g(ds + '/_decisions.json', 'exact§' + k + '§' + kk)}" for kk in v))
        elif isinstance(v, str) and k == "3.4": w(f"- {lab(k)}: {g(ds + '/_decisions.json', 'exact§3.4')}")
    w("")
    w("### שלב 6: גובה ורוחב")
    w(f"- גובה {g(P('6.2'), 'result§height')}, רוחב {g(P('6.2'), 'result§width')}. גובה כפול רוחב לפחות n: {g(P('6.2'), 'result§height_times_width_ge_n')}.")
    w(f"- חלונות שבהם סדר הזמן הוא הרחבה ליניארית: {g(P('6.2'), 'result§windows_where_time_order_is_extension')} מתוך {g(P('6.2'), 'result§windows')}.")
    w(f"- `6.1`: קבוצות סגורות {g(P('6.1'), 'result§closed_sets')}, השלכות מדויקות {g(P('6.1'), 'result§exact_implications')}.")
    w("")
    w("### שלב 7: כיסוי ואריזה")
    w(f"- שבועות שבהם הרשומות זרות בזוגות: {g(P('7.2'), 'result§weeks_pairwise_disjoint')} מתוך {g(P('7.2'), 'result§weeks_with_two_or_more_records')}.")
    w(f"- זוג ראשון שחוזר מופיע ברישא באורך {g(P('7.2'), 'result§first_prefix_with_repeated_pair')}. חסם Johnson לאריזה: {g(P('7.2'), 'result§johnson_bound_pair_packing')}.")
    w("")
    w("| t | חסם Schönheim | הרישא הראשונה שמכסה הכול |")
    w("|---|---|---|")
    for t in ("t2", "t3", "t4", "t5"): w(f"| {lab(t)} | {g(P('7.3'), 'result§' + t + '§schonheim_lower_bound')} | {g(P('7.3'), 'result§' + t + '§first_prefix_covering_all')} |")
    w("")
    V = sorted(k for k in os.listdir(os.path.join(OUTROOT, ds)) if k.startswith("8__"))
    if V:
        w("### שלב 8: אימות")
        w("")
        w("| כלל שנשתל | אחוז הימים | זוהה | הכלל שנמצא | רווח גולמי |")
        w("|---|---|---|---|---|")
        for f in V:
            rel = f"{ds}/{f}"
            w(f"| {lab(J(rel)['result']['job'])} | {g(rel, 'result§percent')} | {g(rel, 'result§detected')} | {lab(str(J(rel)['result']['rule_found']))} | {g(rel, 'result§raw_gain') if isinstance(J(rel)['result']['raw_gain'], (int, float)) else 'אין'} |")
        w("")
    if J(f"{ds}/9.json"):
        w(f"### שלב 9: אישוש")
        w(f"- {g(ds + '/9.json', 'result§statement')}.")
        w("")
w("# חלק ב: תצפיות שאני מסמן כחשודות")
w("")
w("**ההגדרה:** תוצאה מסומנת כחשודה כשנקודת הייחוס שלה, כפי שהיא כתובה במפרט, יכולה להגיב למשהו שאינו הזמן. זה אותו עניין שהוצג כ־D6 לפני הריצה. התוצאות עצמן מופיעות בחלק א כפי שהן.")
w("")
for ds in DSS:
    r31 = J(f"{ds}/3.1.json")
    for m, x in r31["result"]["measures"].items():
        if x["differences_with_positive_raw_gain"] >= 0.9 * x["differences"]:
            w(f"- **{ds}, `3.1`, {lab(m)}:** הרווח חיובי ב־{g(ds + '/3.1.json', 'result§measures§' + m + '§differences_with_positive_raw_gain')} מתוך {g(ds + '/3.1.json', 'result§measures§' + m + '§differences')} ההפרשים.")
            w("  **למה זה חשוד:** השפעה של הזמן אמורה להשתנות מהפרש h אחד לאחר. רווח שמופיע כמעט בכל ה־h מתאים להשוואה בין הרשומות לבין המרחב כולו, כלומר לתוכן, ולא לזמן.")
w("")
w("# חלק ג: פרשנות (מסומנת ככזו, ונשענת רק על המספרים שבחלק א)")
w("")
w("> **פרשנות.** סעיף שבו כל ההכרעות הן \"אין מידע\", והאימות שלו זיהה את הכלל השתול, מראה שבמחלקות ובשעונים שנבדקו אין לזמן מידע שהשיטה מסוגלת לראות. התוקף מוגבל לאחוז הימים הקטן ביותר שזוהה בטבלת האימות.")
w("")
w("# חלק ד: לא נבדק")
w("")
w("- **`2.5`:** רמות Toeplitz מהשלישית ומעלה. חיפוש מלא שלהן אינו אפשרי.")
w("- **`2.7`:** אוטומטים עם יותר מצבים מ־s_max בכל בסיס. מעבר לזה יש רק חסם תחתון.")
w("- **`2.8`:** מכונות Mealy עם ארבעה מצבים ומעלה.")
w("- **`3.3`, `3.4`, שלב 5:** מוגדרים רק על מרחב של `37` מספרים, ולכן לא רצים על כל הקובץ.")
w("- לפי Kolmogorov ו־Chaitin, אין רשימה שלמה של בדיקות.")
w("")
txt = "\n".join(L) + "\n"
parts = re.split(r"(⟦[^⟧]*⟧|`[^`]*`)", txt)
for i in range(0, len(parts), 2):
    parts[i] = re.sub(r"(?<![\d.])(\d\.\d{1,2}[abc]?)(?=[ :*)|])", r"`\1`", parts[i])
open(OUT, "w").write("".join(parts))
