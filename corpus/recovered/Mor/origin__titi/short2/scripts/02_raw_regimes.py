#!/usr/bin/env python3
"""02: populations (משטרים) of the raw file, and numeric claims checked on it.

The regime key is the R1–R9 table that appears verbatim in the inputs
(GENERATOR_REPORT rows quoted inside the mapping/duplicates tables).  The
script extracts those rows from the inputs by regex, assigns every raw row to
the regime whose [start, end] contains its date, and recomputes every cell from
the raw xlsx.  Every other claim is a verbatim quote that the script first
locates in the inputs (cite); a claim whose quote is not found is not checked.
Output: outputs/02_regimes.json"""
import collections, json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import texts, cite, load_rows, pdate, OUT

ROW_RE = re.compile(r"\| (R[1-9]) \| (\d\d\.\d\d\.\d{4}) \| (\d\d\.\d\d\.\d{4}) \| ([\d,]+) \| (\d+) \| (\d+) \| (∉|בלתי תלוי) \| ([^\t]*?) \|(?=\t|$)")

def regime_table():
    found = {}
    for p, lines in texts().items():
        for i, l in enumerate(lines, 1):
            for m in ROW_RE.finditer(l):
                r = m.group(1)
                if r not in found:
                    found[r] = dict(regime=r, start=m.group(2), end=m.group(3), n=int(m.group(4).replace(",", "")),
                                    N_A=int(m.group(5)), K=int(m.group(6)), sep=m.group(7), marker=m.group(8).strip(),
                                    quote=m.group(0), file=p, line=i)
    return [found[k] for k in sorted(found)]

def first_last(rows, pred):
    ds = [r["date"] for r in rows if pred(r)]
    return (str(min(ds)) if ds else None, str(max(ds)) if ds else None)

def gaps(rs):
    return collections.Counter((rs[k + 1]["date"] - rs[k]["date"]).days for k in range(len(rs) - 1))

POPCODE = {"FULL_4558": "FULL_4558", "R1..R6 (per regime)": "R1..R6", "rows dated before 2004-04-01": "PRE_2004_04",
           "rows dated 2012-01-01..2026": "FROM_2012", "R9 space (N_A = 37)": "ARITH"}
def claim(cid, quote, population, population_explicit, expected, computed, prefer=None, note=""):
    c = cite(quote, prefer)
    st = "לא חושב" if c is None else ("לא מסווג" if not population_explicit else ("אומת" if expected == computed else "נפסל"))
    code = population if re.fullmatch(r"R[1-9]", population) else POPCODE.get(population, "UNSTATED")
    return dict(id=cid, quote=quote, source=c, population=population, population_code=code, population_explicit=population_explicit,
                expected=expected, computed=computed, verification=st, note=note)

def main():
    rows = load_rows(); N = len(rows)
    tab = regime_table()
    reg = {}
    for t in tab:
        a, b = pdate(t["start"]), pdate(t["end"])
        rs = [r for r in rows if a <= r["date"] <= b]
        reg[t["regime"]] = rs
        allv = [v for r in rs for v in r["x"]]
        t["computed"] = dict(n=len(rs), first=str(rs[0]["date"]), last=str(rs[-1]["date"]),
                             N_A=max(allv), x_min=min(allv), K=max(r["C"] for r in rs), C_min=min(r["C"] for r in rs),
                             rows_C_in_x=sum(r["C"] in r["x"] for r in rs),
                             sep="∉" if all(r["C"] not in r["x"] for r in rs) else "בלתי תלוי",
                             gaps=dict(sorted(gaps(rs).items())),
                             weekday=dict(sorted(collections.Counter(r["date"].strftime("%a") for r in rs).items())))
        c = t["computed"]
        t["cell_check"] = dict(start=c["first"] == str(a), end=c["last"] == str(b), n=c["n"] == t["n"],
                               N_A=c["N_A"] == t["N_A"], K=c["K"] == t["K"], sep=c["sep"] == t["sep"])
    assigned = sum(len(v) for v in reg.values())
    ids = [r["xlsx_row"] for v in reg.values() for r in v]
    partition = dict(n_raw=N, n_assigned=assigned, overlaps=len(ids) - len(set(ids)), unassigned=N - len(set(ids)))

    def R(x):
        return reg[x]
    C = []
    # boundary markers, parsed literally from the marker column
    fl = lambda rs, v: first_last(rs, lambda r: v in r["x"])
    C.append(claim("REG.R1.marker", "40 מופיע לראשונה ב־19.01.1982", "FULL_4558", True, "1982-01-19", fl(rows, 40)[0]))
    C.append(claim("REG.R2.marker", "42 לראשונה ב־17.06.1986", "FULL_4558", True, "1986-06-17", fl(rows, 42)[0]))
    C.append(claim("REG.R3.marker", "44 ו־45 לראשונה ב־13.11.1990", "FULL_4558", True, ["1990-11-13", "1990-11-13"], [fl(rows, 44)[0], fl(rows, 45)[0]]))
    C.append(claim("REG.R4.marker", "46 לראשונה ב־14.09.1993", "FULL_4558", True, "1993-09-14", fl(rows, 46)[0]))
    C.append(claim("REG.R5.marker", "הופעה אחרונה של 46–49 ב־04.07.2000", "FULL_4558", True, "2000-07-04",
                   first_last(rows, lambda r: any(46 <= v <= 49 for v in r["x"]))[1], note="נספרו ערכים בעמודות Q..y"))
    C.append(claim("REG.R6.marker", "הופעה אחרונה של 38–45 ב־09.03.2004", "FULL_4558", True, "2004-03-09",
                   first_last(rows, lambda r: any(38 <= v <= 45 for v in r["x"]))[1], note="נספרו ערכים בעמודות Q..y"))
    C.append(claim("REG.R7.marker.a", "Abc = 10 בפעם האחרונה ב־06.12.2008", "FULL_4558", True, "2008-12-06", first_last(rows, lambda r: r["C"] == 10)[1]))
    C.append(claim("REG.R7.marker.b", "Abc = 9 בפעם האחרונה ב־05.02.2009", "FULL_4558", True, "2009-02-05", first_last(rows, lambda r: r["C"] == 9)[1]))
    r7on = [r for r in rows if r["date"] >= pdate("12.03.2004")]
    C.append(claim("REG.R7.marker.c", "ו־35 מופיע לראשונה ב־28.02.2009", "not written in the quote", False, "2009-02-28",
                   {"FULL_4558": fl(rows, 35)[0], "from R7 start 2004-03-12": fl(r7on, 35)[0]},
                   note="בקריאה מילולית על כל הקובץ יוצא תאריך אחר; התאריך תואם רק אם סופרים מתחילת R7. האוכלוסייה לא כתובה בציטוט"))
    C.append(claim("REG.R8.marker", "Abc = 8 בפעם האחרונה ב־01.03.2011", "FULL_4558", True, "2011-03-01", first_last(rows, lambda r: r["C"] == 8)[1]))
    w328 = [r for r in rows if pdate("02.01.2024") <= r["date"] <= pdate("17.10.2026")]
    C.append(claim("REG.R9.window328", "**כולל את חלון 328 השורות** (02.01.2024–17.10.2026)", "R9", True, 328, len(w328)))
    # space sizes quoted with the table
    for r, na, k, rule, val in [("R1", 39, 39, "∉", "107,666,559"), ("R2", 40, 40, "∉", "130,504,920"), ("R3", 42, 42, "∉", "188,848,296"),
                                ("R4", 45, 45, "∉", "317,657,340"), ("R5", 49, 49, "∉", "601,304,088"), ("R7", 34, 10, "i", "13,449,040"),
                                ("R8", 37, 8, "i", "18,598,272"), ("R9", 37, 7, "i", "**16,273,488**")]:
        mult = (na - 6) if rule == "∉" else k
        q = "| %s | %d | %d | %s | C(%d,6)·%d = %s |" % (r, na, k, "Abc ∉ A" if rule == "∉" else "בלתי תלוי", na, mult, val)
        C.append(claim("SPACE.%s" % r, q, r, True, int(val.strip("*").replace(",", "")), math.comb(na, 6) * mult,
                       note="חשבון C(N_A,6)·מכפיל; N_A ו-K מהשורה המאומתת בטבלה"))
    # conflicting regime parameter claims
    C.append(claim("CONFLICT.stage2.R1", "=== 1968-09-03 | משטר R1 | K = 49 | N_A = 49", "R1", True, [49, 49],
                   [tab[0]["computed"]["K"], tab[0]["computed"]["N_A"]]))
    early = [r for k in ("R1", "R2", "R3", "R4", "R5", "R6") for r in R(k)]
    C.append(claim("CONFLICT.stage1.R1_R6", "R1–R6 (משטרים מוקדמים): K = 49, N_A = 49, כלל הפרדה: Abc ∉ {Q..y}", "R1..R6 (per regime)", True,
                   {k: [49, 49, "∉"] for k in ("R1", "R2", "R3", "R4", "R5", "R6")},
                   {k: [max(r["C"] for r in R(k)), max(v for r in R(k) for v in r["x"]), "∉" if all(r["C"] not in r["x"] for r in R(k)) else "בלתי תלוי"] for k in ("R1", "R2", "R3", "R4", "R5", "R6")}))
    for tup, (r, a, b, na, k) in [("('R1', '1968-09-03', '1982-01-12', 39, 39)", ("R1", 0, 0, 39, 39)), ("('R2', '1982-01-19', '1986-06-10', 40, 40)", ("R2", 0, 0, 40, 40)),
                                  ("('R5', '1993-09-14', '2000-07-04', 49, 49)", ("R5", 0, 0, 49, 49)), ("('R6', '2000-07-08', '2004-03-09', 45, 45)", ("R6", 0, 0, 45, 45)),
                                  ("('R9', '2011-03-03', '2026-12-31', 37, 7)", ("R9", 0, 0, 37, 7))]:
        rs = R(r)
        C.append(claim("REGTUPLE.%s" % r, tup, r, True, [na, k], [max(v for x in rs for v in x["x"]), max(x["C"] for x in rs)],
                       note="הזוג נקרא כ-(N_A, K)"))
    k49 = [r for r in rows if r["date"] < pdate("01.04.2004")]
    C.append(claim("TWOREG.K49", "* המשטר ההיסטורי המוקדם (עד אפריל 2004): בדיוק 2,045 שורות שבהן בסיס המיפוי הוא K = 49 (תקרת ערכים עליונה).",
                   "rows dated before 2004-04-01", True, [2045, 49], [len(k49), max(r["C"] for r in k49)],
                   note="'עד אפריל 2004' נקרא כ'לפני 1.4.2004' (2,045 שורות). אם אפריל כלול: %d שורות" % sum(r["date"] < pdate("01.05.2004") for r in rows)))
    k7 = [r for r in rows if r["date"] >= pdate("01.01.2012")]
    C.append(claim("TWOREG.K7", "* המשטר המודרני המצומצם (2012–2026): בדיוק 1,662 שורות שבהן הבסיס התייצב קשיחה על K = 7 (וכלל בתוכו את 328 השורות האחרונות).",
                   "rows dated 2012-01-01..2026", True, [1662, 7], [len(k7), max(r["C"] for r in k7)]))
    # gap distributions with explicit population in the quote
    for r, q, exp in [("R3", "מרווחי ימים: R3: 2 ימים:1, 5 ימים:5, 6 ימים:6, 7 ימים:204, 8 ימים:8, 9 ימים:4, 12 ימים:1", {2: 1, 5: 5, 6: 6, 7: 204, 8: 8, 9: 4, 12: 1}),
                      ("R4", "מרווחי ימים: R4: 5 ימים:3, 6 ימים:6, 7 ימים:128, 8 ימים:4, 9 ימים:4, 14 ימים:1", {5: 3, 6: 6, 7: 128, 8: 4, 9: 4, 14: 1}),
                      ("R7", "מרווחי ימים: R7: 2 ימים:71, 3 ימים:247, 4 ימים:216, 5 ימים:6, 7 ימים:2", {2: 71, 3: 247, 4: 216, 5: 6, 7: 2})]:
        C.append(claim("GAPS.%s" % r, q, r, True, {str(k): v for k, v in exp.items()}, {str(k): v for k, v in sorted(gaps(R(r)).items())}))
    # gap distribution whose population is NOT written in the quote: compute which population matches
    k16 = {2: 346, 3: 737, 4: 594, 5: 64, 7: 2, 9: 1, 11: 1, 21: 1, 33: 1, 39: 1}
    match = [k for k in reg if dict(gaps(R(k))) == k16]
    C.append(claim("GAPS.K16", "{2: 346, 3: 737, 4: 594, 5: 64, 7: 2, 9: 1, 11: 1, 21: 1, 33: 1, 39: 1}", "not written in the quote", False,
                   {str(k): v for k, v in k16.items()}, {str(k): v for k, v in sorted(gaps(R(match[0])).items())} if match else None,
                   note="האוכלוסייה לא כתובה בציטוט. משטרים שהמרווחים המחושבים שלהם שווים לציטוט: %s" % match))
    # weekday law Z1 over the full file
    phi = lambda d: (d.toordinal() % 7)  # any fixed origin; the congruence does not depend on it
    z1 = sum((phi(rows[k + 1]["date"]) - phi(rows[k]["date"]) - (rows[k + 1]["date"] - rows[k]["date"]).days) % 7 == 0 for k in range(N - 1))
    C.append(claim("Z1.count", "**חוק Z1 (משוואת היום בשבוע).** `φ_n+1 ≡ φ_n + h_n (mod 7)`. **[מחושב 4,557/4,557]**", "FULL_4558", True,
                   [4557, 4557], [z1, N - 1], note="זהות חשבונית של לוח השנה; h_n = ימים בין רשומות עוקבות"))
    C.append(claim("TIME.h_positive", "| D1 | **התקדמות הזמן** | `t_n+1 = t_n + h_n` | [הגדרה] |", "FULL_4558", True,
                   "h_n >= 1 for all 4557 pairs", "h_n >= 1 for all 4557 pairs" if all((rows[k + 1]["date"] - rows[k]["date"]).days >= 1 for k in range(N - 1)) else "violated",
                   note="החוק עצמו [הגדרה]; החלק המחושב הוא רק שהתאריכים עולים ממש, ולכן h_n מוגדר היטב"))
    # S11 / R9 claims (population written as S11 with 1,749 rows)
    r9 = R("R9")
    viol = [r for r in r9 if r["C"] in r["x"][3:6]]
    C.append(claim("E2.S11", "✗ | S11 | E2 ABC ∉ {R,T,y} | 1747/1749 | מפרות: 2011-08-30 [1, 2, 3, 5, 22, 28] ABC=5, 2021-04-12 [2, 5, 6, 7, 15, 30] ABC=7",
                   "S11 as written (1,749 rows); S11 has no raw definition in the inputs, so it is NOT merged with R9", False,
                   [1747, 1749, ["2011-08-30 [1, 2, 3, 5, 22, 28] ABC=5", "2021-04-12 [2, 5, 6, 7, 15, 30] ABC=7"]],
                   [len(r9) - len(viol), len(r9), ["%s %s ABC=%d" % (r["date"], list(r["x"]), r["C"]) for r in viol]],
                   note="לידיעה בלבד: המספרים חושבו על שורות R9. S11 לא אוחד עם R9"))
    tue_sat = [r for r in r9 if r["date"].weekday() in (1, 5)]
    C.append(claim("W.rows", "w is defined only on the 1517 rows dated Tue or Sat; the 232 other rows have no value in W.", "not written in the quote", False,
                   [1517, 232], [len(tue_sat), len(r9) - len(tue_sat)], note="חושב על R9; הציטוט לא כותב אוכלוסייה"))
    tr = [(r9[k], r9[k + 1]) for k in range(len(r9) - 1)]
    inW = lambda r: r["date"].weekday() in (1, 5)
    sw = sum(inW(a) and inW(b) and a["date"].weekday() != b["date"].weekday() for a, b in tr)
    same = sum(inW(a) and inW(b) and a["date"].weekday() == b["date"].weekday() for a, b in tr)
    out = sum(not (inW(a) and inW(b)) for a, b in tr)
    C.append(claim("W.trans", "מתוך 1748 מעברים, רק 1285 עוברים שלישי↔שבת. 3 מעברים בתוך W אינם מחליפים יום, ו־460 מעברים יוצאים מ־W", "not written in the quote", False,
                   [1748, 1285, 3, 460], [len(tr), sw, same, out], note="חושב על זוגות עוקבים ב-R9; הציטוט לא כותב אוכלוסייה"))
    nonasc = [r for r in rows if any(r["x"][k] >= r["x"][k + 1] for k in range(5))]
    C.append(claim("ROWS.nonasc", "עמודות לא בסדר עולה: מזהה 8316 בקובץ המלא", "FULL_4558", True, [8316], [r["id"] for r in nonasc]))
    C.append(claim("ROWS.nonasc.S11", "מזהה 8316 בקובץ המלא, אף שורה ב־S11", "S11 (no raw definition in the inputs)", False, 0, sum(r in r9 for r in nonasc),
                   note="לידיעה בלבד: חושב על שורות R9. S11 לא אוחד עם R9"))
    xs = collections.defaultdict(set)
    for k in range(N - 1):
        xs[rows[k]["x"]].add(rows[k + 1]["x"])
    wit = sorted(str(k) for k, v in xs.items() if len(v) > 1)
    C.append(claim("T4.noF", "| T4 | **אין `F : 𝒳 → 𝒳` עם `x_n+1 = F(x_n)`** (5 עדים) | [מוכח] |", "not written in the quote", False, 5, len(wit),
                   note="הציטוט לא כותב אוכלוסייה ולא מגדיר את 𝒳. על כל הקובץ (4,558), עם 𝒳 = שישיות x (Q..y), יש %d עדים: %s" % (len(wit), wit)))
    C.append(claim("DELTA.size", "| A1 | \\|Δ\\| | 2,324,784 | 2,324,784 (`A.2`) | ✅ | |", "R9 space (N_A = 37)", True, 2324784, math.comb(37, 6), note="חשבון C(37,6)"))
    res = dict(regime_table=tab, partition=partition, claims=C,
               full=dict(n=N, first=str(rows[0]["date"]), last=str(rows[-1]["date"]), ids_unique=len({r["id"] for r in rows}) == N))
    json.dump(res, open(os.path.join(OUT, "02_regimes.json"), "w"), ensure_ascii=False, indent=1, default=str)
    for t in tab:
        print(t["regime"], t["start"], t["end"], t["n"], t["N_A"], t["K"], t["sep"], "->", {k: v for k, v in t["computed"].items() if k in ("n", "N_A", "K", "sep", "rows_C_in_x")}, all(t["cell_check"].values()))
    print("partition", partition)
    for c in C:
        print(c["verification"], c["id"], "| exp", c["expected"], "| got", c["computed"], "|", (c["source"] or {}).get("file"))

if __name__ == "__main__":
    main()
