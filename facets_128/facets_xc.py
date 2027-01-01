#!/usr/bin/env python3
"""List the 128 facets of P128 in (x,C) terms, with exhaustive tight counts and data touches.
Usage: python3 -I facets_xc.py <hull_certificate.json> <jspreadsheet.xlsx> <out.md>"""
import sys, json, itertools, datetime
import numpy as np
import openpyxl

cert, xlsx, out = sys.argv[1:4]
I = [(tuple(e['a']), e['b']) for e in json.load(open(cert))['inequalities_a_dot_m_le_b']]
A = np.array([a for a, _ in I], dtype=np.int64)
B = np.array([b for _, b in I], dtype=np.int64)
assert len(I) == 128

def sub(k): return str(k).translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"))
def y(i): return "y" + sub(i)
def gap(k): return f"(y{sub(k+1)}−y{sub(k)})"

# ---- classify each facet into its family and write formula + meaning ----
def describe(a, b):
    a = list(a)
    if a == [-1, 0, 0, 0, 0, 0, 0, 0]:
        return ("L0", "תחתון", f"{y(1)} ≥ 1", "min(x₁, C) ≥ 1: אין ערך מתחת ל־1",
                "x₁ = 1 או C = 1")
    if a == [1] * 7 + [0]:
        return ("U0", "עליון", f"{y(7)} ≤ 37", "x₆ ≤ 37: אין ערך מעל 37", "x₆ = 37")
    if all(v <= 0 for v in a) and a[0] == 0 and a[7] == 0:
        T = [k for k in range(1, 7) if a[k] == -1]
        if len(T) == 1:
            k = T[0]
            return (f"L1[{k}]", "תחתון", f"{y(k+1)} ≥ {y(k)}",
                    f"הסדר בין הערך ה־{k} לערך ה־{k+1}",
                    f"C = x{sub(k)} (C מתלכד עם x{sub(k)})")
        s = " + ".join(gap(k) for k in T)
        ks = ",".join(str(k) for k in T)
        return (f"L2{{{ks}}}", "תחתון", f"{s} ≥ {len(T)-1}",
                f"במקומות {{{ks}}} לכל היותר התלכדות אחת של C עם x",
                f"C = x_k עבור k אחד מ־{{{ks}}}, ובשאר המקומות האלה הרווח בדיוק 1")
    if a[0] == 1 and a[1] == 0:
        T = [k for k in range(2, 7) if a[k] != 0]
        assert all(a[k] == -(k - 1) for k in T) and b == 6 - sum(k - 1 for k in T)
        terms = "".join(f" + {k-1}·({gap(k)}−1)" if k > 2 else f" + ({gap(k)}−1)" for k in T)
        ks = ",".join(str(k) for k in T)
        if not T:
            mean = "y₁ = min(x₁,C) ≤ C ≤ 7"
            tight = "min(x₁, C) = 7, כלומר C = 7 ו־x₁ ≥ 7"
        else:
            mean = ("y₁ ≤ 7; ואם C = x_k במקום k מתוך {" + ks + "} אז y₁ ≤ 8−k")
            tight = "y₁ שווה בדיוק לחסם (ראו דוגמה)"
        return (f"B{{{ks}}}", "עליון", f"{y(1)} ≤ 7{terms}", mean, tight)
    # family C
    p = max(i for i in range(7) if all(a[t] == 1 for t in range(i + 1)))
    assert a[p + 1] == -(24 + p)
    T = [k for k in range(p + 2, 7) if a[k] != 0]
    assert all(a[k] == -(23 + k) for k in T) and b == 6 - sum(23 + k for k in T)
    terms = f" + {24+p}·{gap(p+1)}" + "".join(f" + {23+k}·({gap(k)}−1)" for k in T)
    ks = ",".join(str(k) for k in T)
    mean = (f"אם C = x{sub(p+1)} (התלכדות במקום {p+1}) אז {y(p+1)} = C ≤ 7; "
            f"אחרת {y(p+1)} ≤ {31+p}")
    if T:
        mean += f"; ואם C = x_k במקום מאוחר k מתוך {{{ks}}} אז {y(p+1)} ≤ {8+p}−k"
    return (f"C{p}{{{ks}}}", "עליון", f"{y(p+1)} ≤ 7{terms}", mean,
            f"{y(p+1)} שווה בדיוק לחסם (ראו דוגמה)")

D = [describe(a, b) for a, b in I]

# ---- exhaustive enumeration of all (x,C) pairs ----
X = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int16)
tight = np.zeros(128, dtype=np.int64)
witness = [None] * 128
maxslack_viol = 0
for C in range(1, 8):
    Y = np.sort(np.hstack([X, np.full((len(X), 1), C, np.int16)]), axis=1).astype(np.int64)
    M = np.hstack([Y[:, :1] - 1, np.diff(Y, axis=1), 37 - Y[:, 6:]])
    for s in range(0, len(M), 200000):
        V = M[s:s+200000] @ A.T
        maxslack_viol += int((V > B).sum())
        eq = V == B
        tight += eq.sum(axis=0)
        for f in np.nonzero(eq.any(axis=0))[0]:
            if witness[f] is None:
                r = s + int(np.argmax(eq[:, f]))
                witness[f] = (tuple(int(v) for v in X[r]), C)
assert maxslack_viol == 0 and all(w is not None for w in witness)

# ---- data: S11 records (2011-03-05 .. end) ----
ws = openpyxl.load_workbook(xlsx, data_only=True).worksheets[0]
rows = []
for r in list(ws.iter_rows(values_only=True))[1:]:
    if not any(v is not None for v in r): continue
    d = r[1]
    if isinstance(d, (datetime.datetime, datetime.date)):
        d = d.date() if isinstance(d, datetime.datetime) else d
    else:
        a_, b_, yy = map(int, str(d).strip().split("/")); d = datetime.date(yy, b_, a_)
    rows.append((d, [int(v) for v in r[2:8]], int(r[8])))
s11 = [r for r in rows if r[0] >= datetime.date(2011, 3, 5)]
Md = []
for _, x, C in s11:
    yv = sorted(x + [C]); Md.append([yv[0]-1] + [yv[i+1]-yv[i] for i in range(6)] + [37-yv[6]])
Vd = np.array(Md) @ A.T
assert (Vd <= B).all()
data_touch = (Vd == B).sum(axis=0)

# ---- write markdown ----
order = sorted(range(128), key=lambda f: ({"L": 0, "U": 2, "B": 3, "C": 4}[D[f][0][0]]
                                          if D[f][0] != "L0" else -1, f))
lower = [f for f in order if D[f][1] == "תחתון"]
upper = [f for f in order if D[f][1] == "עליון"]
L = []
L.append("# רשימה מלאה של 128 הגבולות של P₁₂₈ במונחי (x,C)\n")
L.append("**סימון.** ‏x = (x₁ < … < x₆) ⊂ {1..37}, ‏C ∈ {1..7}. "
         "‏y = sorted(x₁,…,x₆,C), כלומר y = (x₁,…,x_j, C, x_{j+1},…,x₆) כאשר j = #{i : x_i < C}. "
         "‏(y_{k+1}−y_k) הוא הרווח במקום k. הוא שווה 0 רק כש־C = x_k.\n")
L.append(f"**מקור.** `1_hull_certificate.json` (128 אי־שוויונות a·m ≤ b). כל השורות נבדקו על כל "
         f"{7*len(X):,} הזוגות (x,C): אין אף הפרה. "
         f"עמודת \"זוגות על הגבול\" סופרת זוגות (x,C) שמקיימים את הגבול בשוויון. "
         f"עמודת \"בנתונים\" סופרת רשומות מתוך {len(s11)} רשומות S11 (2011-03-05 והלאה) שנמצאות על הגבול.\n")
L.append(f"**סיכום.** {len(lower)} תחתונים, {len(upper)} עליונים. "
         f"הנתונים נוגעים ב־{int((data_touch>0).sum())} מתוך 128 הגבולות.\n")
def table(title, fs):
    L.append(f"\n## {title}\n")
    L.append("| # | שם | גבול (y = sorted(x∪{C})) | משמעות ב־(x,C) | מתי בשוויון | דוגמה (x ; C) על הגבול | זוגות על הגבול | בנתונים |")
    L.append("|---|---|---|---|---|---|---|---|")
    for n, f in enumerate(fs, 1):
        name, _, form, mean, when = D[f]
        (x, C) = witness[f]
        L.append(f"| {n} | {name} | {form} | {mean} | {when} | ({','.join(map(str,x))}) ; {C} | "
                 f"{int(tight[f]):,} | {int(data_touch[f])} |")
table(f"גבולות תחתונים ({len(lower)})", lower)
table(f"גבולות עליונים ({len(upper)})", upper)
L.append("\n## מקרא לשמות\n")
L.append("- **L0**: רצפה. **L1[k]**: סדר במקום k. **L2{T}**: לכל היותר התלכדות אחת במקומות T.")
L.append("- **U0**: תקרה 37. **B{T}**: חסם על y₁ שנובע מ־C ≤ 7. "
         "**Cp{T}**: חסם על y_{p+1} שנובע מ־C ≤ 7 (מתג: התלכדות במקום p+1 → ≤7, אחרת ≤ 31+p).")
L.append(f"- מספר הגבול בתעודה (0..127) לפי השם: " +
         ", ".join(f"{D[f][0]}={f}" for f in order))
open(out, "w").write("\n".join(L) + "\n")
print("lower", len(lower), "upper", len(upper), "touched", int((data_touch > 0).sum()), "S11", len(s11))
