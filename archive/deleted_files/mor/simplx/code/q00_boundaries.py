"""Q0. Regime boundaries by system criteria.
A discrete dynamical system is a triple (T, D, F): time set T, state space D, transition F: D -> D.
A regime is a maximal block on which the triple is constant. So a boundary is a point where T or D changes.
  K1 (state-space exit):  first row of the block that is NOT in D(theta_left)   -> the old system has ended there at the latest.
  K2 (state-space entry): last row of the block that is NOT in D(theta_right)  -> the new system has not started before the next row.
  K3 (clock):             change of the time set T (weekday set, step length in days).
A boundary is determined by the system criteria iff the admissible cut set is a single row.
Lines starting with '>>' are the answer lines copied verbatim into REPORT.md by make_report.py.
"""
from lib import *

d = load()
A, c, merge = arrays(d)
TH = thetas(d)
idx = np.arange(len(d))
out("=== Q0 BOUNDARIES BY SYSTEM CRITERIA ===")
out("theta per regime (N=max x6, K=max Abc, mu=[some Abc in x]):", TH)

# clock signature per regime
clock = {}
for s in SEG_ORDER:
    g = d[d.segment == s]
    clock[s] = (sorted(set(g.wd.tolist())), float(g.gap.iloc[1:].median()))
out("clock per regime (weekday set 0=Mon..6=Sun, median step in days):", clock)

out("\nboundary | K1 first exit row from D_left | K2 last row outside D_right | admissible cuts [lo..hi] | #cuts | "
    "K3 clock cut (first Saturday / step change) | given cut | given in admissible set")
undet = []
flags = []
rule = []
determined = []
for s, t in zip(SEG_ORDER[:-1], SEG_ORDER[1:]):
    L = np.where(d.segment == s)[0]
    R = np.where(d.segment == t)[0]
    J = np.concatenate([L, R])
    inL = inD_rows(A[J], c[J], merge[J], TH[s])
    inR = inD_rows(A[J], c[J], merge[J], TH[t])
    k1 = J[np.where(~inL)[0][0]] if (~inL).any() else None           # first row outside D_left
    k2 = J[np.where(~inR)[0][-1]] if (~inR).any() else None          # last row outside D_right
    cuts = [int(J[k]) for k in range(1, len(J)) if inL[:k].all() and inR[k:].all()]
    # clock criterion: first row of J whose weekday is not in the left regime's weekday set (a new time point type)
    wl = set(clock[s][0])
    newday = [int(j) for j in J if d.wd[j] not in wl]
    k3 = newday[0] if (newday and clock[s][1] != clock[t][1]) else None
    cutset = set(cuts) & ({k3} if k3 is not None else set(cuts))
    det = len(cutset) == 1
    given = int(R[0])
    flags.append(given in cuts)
    rule.append((f'{s}|{t}', 'K1' if (k1 is not None and given == k1) else ('K2+1' if (k2 is not None and given == k2 + 1) else ('K3' if given == k3 else 'none'))))
    out(f"{s}|{t} | {k1} | {k2} | [{cuts[0]}..{cuts[-1]}] | {len(cuts)} | {k3} | {given} | {given in cuts}")
    if det:
        r = list(cutset)[0]
        determined.append((s, t, r, str(d.date[r].date())))
    else:
        undet.append((s, t, len(cutset), str(d.date[min(cutset)].date()), str(d.date[max(cutset)].date())))

out("")
out(">> הגבולות נקבעים לפי שלושה קריטריונים של מערכת (T, D, F): יציאה מ־D (K1), כניסה ל־D (K2), ושינוי שעון T (K3).")
out(f">> גבולות שנקבעים לשורה אחת: {len(determined)} מתוך 10: " +
    "; ".join(f"{a}|{b} בשורה {r} ({dt})" for a, b, r, dt in determined))
out(f">> גבולות שאינם נקבעים לשורה אחת: {len(undet)} מתוך 10: " +
    "; ".join(f"{a}|{b}: {n} חיתוכים אפשריים, {lo}..{hi}" for a, b, n, lo, hi in undet))
out(f">> הגבולות הנתונים (בקובץ csv) שנמצאים בתוך הקבוצה המותרת: {sum(flags)} מתוך {len(flags)}.")
out(">> איזה כלל מייצר כל גבול נתון: " + "; ".join(f"{a}: {b}" for a, b in rule))
k1n = sum(1 for _, b in rule if b == "K1"); k2n = sum(1 for _, b in rule if b == "K2+1")
out(f">> הגבולות הנתונים אינם נוצרים מכלל אחד: {k1n} לפי K1 (יציאה ראשונה), {k2n} לפי K2+1 (אחרי הכניסה האחרונה), השאר לפי K3 או אחרת.")
out(">> בגבולות שאינם נקבעים, הנתונים אינם מכילים קריטריון מתמטי לבחירת שורה. נדרשת הכרעה שלך (או תאריכי שינוי חוקים ממקור חיצוני).")
