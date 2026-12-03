"""Q7. Are Sun, Mon, Wed, Thu, Fri excluded from the simplex lattice points?
Two different sets: the lattice Delta (points s) and the product D = Delta x [7] x W."""
from lib import *

d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
A, C, _ = arrays(s11)
wd = s11.wd.to_numpy()
n = len(s11)
out("=== Q7 OTHER WEEKDAYS ===")
s = gaps_of(A, 37)
oth = ~((wd == 1) | (wd == 5))
so = s[oth]
in_delta = int(((so.min(1) >= 0) & (so.sum(1) == 31)).sum())
out(f"rows on Sun/Mon/Wed/Thu/Fri: {int(oth.sum())}; their s in Delta: {in_delta}/{int(oth.sum())}; their C in [7]: {int(((C[oth]>=1)&(C[oth]<=7)).sum())}")
out("by weekday:", {WD[k]: int((wd == k).sum()) for k in (6, 0, 2, 3, 4)})
setW = {tuple(r) for r in s[~oth]}
setO = {tuple(r) for r in so}
out(f"distinct lattice points s on Tue/Sat rows: {len(setW)}; on other rows: {len(setO)}; shared: {len(setW & setO)}")
lost_tr = int((oth[:-1] | oth[1:]).sum())
out(f"transitions with an endpoint on another weekday (removed if those days are excluded): {lost_tr} of {n-1}")
out(f"|Delta| does not depend on w: |Delta| = C(37,6) = {comb(37,6):,} with or without the other days")
out("")
out(f">> מנקודות השריג Δ: לא מוחרגות. ה־s של כל {int(oth.sum())} השורות בימים האחרים נמצא ב־Δ ({in_delta}/{int(oth.sum())}). "
    "Δ אינו תלוי בזמן.")
out(f">> מ־D = Δ × [7] × W: כן, מוחרגות לפי ההגדרה, כי יום שאינו שלישי או שבת אינו ערך של W. "
    f"המחיר: {int(oth.sum())} נקודות נצפות ו־{lost_tr} מתוך {n-1} מעברים יוצאים מהמרחב.")
