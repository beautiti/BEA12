"""Q3. 'The only time variable is w in {Tue, Sat}, and it is a coordinate of D?'
Part (a): which time variables exist, and whether w determines the others (if not, w is not the only one).
Part (b): does w take only the values Tue, Sat (S11 and every regime)?
Part (c): is w a coordinate of D as defined in the table (D = Delta x [7])?"""
from lib import *

d = load()
out("=== Q3 TIME VARIABLE ===")
s11 = d[d.segment == "S11"].reset_index(drop=True)
n = len(s11)
wd = s11.wd.to_numpy()
gap = s11.gap.to_numpy().copy()
gap[0] = (s11.date[0] - d[d.segment == "S10"].date.iloc[-1]).days
out("--- (a) time variables computable from the raw rows of S11 ---")
tv = {"date": s11.date.nunique(), "row index t": n, "id": s11.id.nunique(), "weekday w": int(len(set(wd))),
      "gap in days": int(len(set(gap.tolist()))), "month": int(s11.date.dt.month.nunique()), "year": int(s11.date.dt.year.nunique())}
for k, v in tv.items():
    out(f"  {k}: {v} distinct values")
gw = {WD[k]: sorted(int(v) for v in set(gap[wd == k])) for k in range(7) if (wd == k).any()}
out("gap (days since previous row) for each weekday:", gw)
nonfunc = sum(1 for v in gw.values() if len(v) > 1)
out(f"weekdays whose gap takes more than one value: {nonfunc} of {len(gw)} -> the gap is NOT a function of w")
out("date is not a function of w: 7 weekday values, distinct dates =", tv["date"])

out("\n--- (b) values of w ---")
cnt = np.bincount(wd, minlength=7)
out("S11 weekday counts:", {WD[k]: int(cnt[k]) for k in range(7)})
other = int(n - cnt[1] - cnt[5])
out(f"S11 rows on Tue or Sat: {int(cnt[1]+cnt[5])}; on other days: {other}; share other = {other}/{n} = {other/n:.6f}")
for s in SEG_ORDER:
    g = d[d.segment == s]
    o = int((~g.wd.isin([1, 5])).sum())
    out(f"  {s}: rows not on Tue/Sat = {o} of {len(g)}")

out("\n--- (c) is w a coordinate of the table's D = Delta x [7]? ---")
coords = ["s0", "s1", "s2", "s3", "s4", "s5", "s6 (=31-sum)", "C"]
out("coordinates of D in the table:", coords, "-> time coordinates among them:", [x for x in coords if x == "w"])
out("w is computed from the date column, which is not one of the 7 state columns Q,W,E,R,T,y,Abc.")
out("")
out(f">> לא. w אינו משתנה הזמן היחיד: מהנתונים מחושבים גם תאריך ({tv['date']} ערכים), אינדקס t, id, ומרווח בימים "
    f"({tv['gap in days']} ערכים). המרווח אינו פונקציה של w: ב־{nonfunc} מתוך {len(gw)} ימי השבוע יש לו יותר מערך אחד.")
out(f">> לא. w אינו מוגבל ל־{{שלישי, שבת}}: ב־S11 יש {other} מתוך {n} שורות ({100*other/n:.2f}%) בימים אחרים: "
    + ", ".join(f"{WD[k]} {int(cnt[k])}" for k in (3, 6, 2, 0, 4)) + ".")
out(">> לא. w אינו קואורדינטה של D בטבלה: ל־D = Δ × [7] יש 7 קואורדינטות חופשיות (6 של s ועוד C), ואף אחת מהן אינה זמן. "
    "w נכנס רק בהגדרה החדשה של א1, D = Δ × [7] × W.")
