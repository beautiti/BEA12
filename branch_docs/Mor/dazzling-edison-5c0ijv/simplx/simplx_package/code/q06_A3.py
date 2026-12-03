"""Q6 = claim A3 (S11): f(s,C,w) = (f_s, f_C, w-bar); two branches; week map g = f_Sat o f_Tue;
use of g to compare with weekly / monthly / quarterly / yearly regimes."""
from lib import *

d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
wd = s11.wd.to_numpy()
dates = s11.date.to_numpy()
n = len(s11)
TUE, SAT = 1, 5
out("=== Q6 CLAIM A3 ===")
inw = (wd == TUE) | (wd == SAT)
both = inw[:-1] & inw[1:]
flip = ((wd[:-1] == TUE) & (wd[1:] == SAT)) | ((wd[:-1] == SAT) & (wd[1:] == TUE))
out(f"transitions: {n-1}; both ends in W: {int(both.sum())}; of these w_(t+1) = w-bar: {int((both & flip).sum())}; "
    f"w_(t+1) = w: {int((both & ~flip).sum())}; at least one end outside W (f undefined): {int((~both).sum())}")
out("third coordinate as a function of w (successor weekday sets):",
    {WD[k]: sorted(WD[v] for v in set(wd[1:][wd[:-1] == k])) for k in (TUE, SAT)})

out("\n--- branches (pure logic, then counts) ---")
# exhaustive logical check on the 2 fibres: if 3rd coord = 1-w then fibre w maps into fibre 1-w
logic = all((1 - w) != w for w in (0, 1))
out(f"for every w in {{0,1}}: w-bar = 1-w != w (so each fibre maps to the other fibre): {logic}")
tue_sat = int(((wd[:-1] == TUE) & (wd[1:] == SAT)).sum())
sat_tue = int(((wd[:-1] == SAT) & (wd[1:] == TUE)).sum())
out(f"branch f_Tue (Tue -> Sat) observed: {tue_sat}; branch f_Sat (Sat -> Tue) observed: {sat_tue}")
out("each branch acts on (s,C) in Delta x [7] -> Delta x [7]: all S11 (s,C) lie in Delta x [7] (Q4).")

out("\n--- g = f_Sat o f_Tue ---")
out("g on the w coordinate: Tue=0 -> 1-0 = 1 (Sat) -> 1-1 = 0 (Tue):", 1 - (1 - 0) == 0)
trip = (wd[:-2] == TUE) & (wd[1:-1] == SAT) & (wd[2:] == TUE)
span = ((dates[2:] - dates[:-2]) / np.timedelta64(1, "D")).astype(int)
sp = {int(k): int(v) for k, v in zip(*np.unique(span[trip], return_counts=True))}
out(f"observed Tue->Sat->Tue triples: {int(trip.sum())}; day spans: {sp}")
tues = np.where(wd == TUE)[0]
between = np.diff(tues) - 1
bt = {int(k): int(v) for k, v in zip(*np.unique(between, return_counts=True))}
out(f"consecutive Tuesday rows: {len(tues)-1} pairs; rows between them: {bt}")
tue_days = ((dates[tues[1:]] - dates[tues[:-1]]) / np.timedelta64(1, "D")).astype(int)
out("days between consecutive Tuesday rows:", {int(k): int(v) for k, v in zip(*np.unique(tue_days, return_counts=True))})

out("\n--- comparison scales ---")
med = {}
for s in SEG_ORDER:
    gg = d[d.segment == s].gap.iloc[1:]
    med[s] = float(gg.median())
out("median step (days) per regime:", med)
weekly = [s for s in SEG_ORDER if med[s] == 7]
out("regimes with a 7-day step (weekly):", weekly)
cal = pd.date_range("2011-03-01", "2026-11-30", freq="D")
tu = cal[cal.dayofweek == 1]
pm = pd.Series(1, index=tu).groupby([tu.year, tu.month]).sum()
cq = pd.date_range("2011-04-01", "2026-09-30", freq="D")
tq = cq[cq.dayofweek == 1]
pq = pd.Series(1, index=tq).groupby([tq.year, tq.quarter]).sum()
cy = pd.date_range("2012-01-01", "2025-12-31", freq="D")
ty = cy[cy.dayofweek == 1]
py = pd.Series(1, index=ty).groupby(ty.year).sum()
vm, vq, vy = sorted(pm.unique().tolist()), sorted(pq.unique().tolist()), sorted(py.unique().tolist())
out(f"g-steps (Tuesdays) per month: {vm}; per full quarter: {vq}; per full year: {vy}")
out(f"days per month/quarter/year divisible by 7 in every case? month {all(x % 7 == 0 for x in [28,29,30,31])}, "
    f"quarter {all(x % 7 == 0 for x in [90,91,92])}, year {all(x % 7 == 0 for x in [365,366])}")
mregs = [s for s in SEG_ORDER if med[s] >= 28]
out("regimes with a step of >= 28 days (monthly or longer):", mregs)
out("")
fl = int((both & flip).sum()); nb = int(both.sum())
out(f">> הצורה f(s,C,w) = (f_s, f_C, w̄): לא מתקיימת בנתונים. מתוך {n-1} מעברים, רק {fl} עוברים שלישי↔שבת. "
    f"{nb-fl} מעברים בתוך W אינם מחליפים יום, ו־{int((~both).sum())} מעברים יוצאים מ־W, ושם f אינה מוגדרת.")
out(f">> הפירוק לשני ענפים: נכון לוגית בתנאי ש־w̄ = 1 − w ({yn(logic)}). כל ענף הוא העתקה Δ×[7] → Δ×[7]. "
    f"נצפו {tue_sat} מעברים בענף שלישי→שבת ו־{sat_tue} בענף שבת→שלישי.")
out(f">> g = f_ש״ב ∘ f_ש׳ שולח שלישי לשלישי: נכון לוגית. בנתונים {int(trip.sum())} מופעים של g, אורכם בימים: {sp}. "
    f"רק ב־{bt.get(1,0)} מתוך {len(tues)-1} זוגות של ימי שלישי עוקבים יש בדיוק שורה אחת ביניהם.")
out(f">> g הוא שבוע (7 ימים) ולכן בר־השוואה לצעד אחד של המשטרים השבועיים {weekly}. "
    f"להשוואה לחודש/רבעון/שנה אין חזקה קבועה של g: בחודש {vm} צעדי g, ברבעון {vq}, בשנה {vy}. "
    f"משטרים חודשיים או ארוכים יותר בקובץ: {mregs if mregs else 'אין'}.")
