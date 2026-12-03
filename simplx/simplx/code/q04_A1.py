"""Q4 = claim A1 (S11): D = Delta x [7] x W, |Delta| = 2,324,784, |D| = 32,546,976, point p = (s, C, w).
Criterion for 'base space of a regime' (declared by the user: N, K are the observed maxima, i.e. D bounds the data):
every observation of the regime must be a point of D."""
from itertools import combinations
from lib import *

d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
A, C, _ = arrays(s11)
wd = s11.wd.to_numpy()
n = len(s11)
out("=== Q4 CLAIM A1 ===")
cnt = 0
for x in combinations(range(1, 38), 6):
    cnt += 1
out(f"|Delta| by enumeration of all 6-subsets of [37] (bijection with gap vectors, see s02): {cnt:,}")
out(f"|Delta| by formula C(31+6,6) = {comb(37,6):,}")
D = cnt * 7 * 2
out(f"|D| = {cnt:,} x 7 x 2 = {D:,}")
s = gaps_of(A, 37)
ins = (s.min(1) >= 0) & (s.sum(1) == 31)
inc = (C >= 1) & (C <= 7)
inw = (wd == 1) | (wd == 5)
inall = ins & inc & inw
out(f"S11 rows: s in Delta {int(ins.sum())}/{n}; C in [7] {int(inc.sum())}/{n}; w in W {int(inw.sum())}/{n}; p=(s,C,w) in D {int(inall.sum())}/{n}")
ex = s11.loc[~inall, ["date", "Abc"]].head(3)
for _, r in ex.iterrows():
    out(f"  example outside D: {r.date.date()} ({WD[r.date.dayofweek]})")
out("")
out(f">> |Δ| = {cnt:,}: נכון (מנייה ממצה ונוסחה). |D| = {cnt:,} × 7 × 2 = {D:,}: {yn(D == 32546976)}, החשבון נכון.")
out(f">> הנקודה p = (s, C, w): מוגדרת רק כאשר התאריך נופל בשלישי או בשבת. כך עבור {int(inall.sum())} מתוך {n} תצפיות.")
out(f">> האם זה מרחב הבסיס של S11? לא. {n-int(inall.sum())} תצפיות של S11 אינן נקודות של D (s ∈ Δ ו־C ∈ [7] בכולן; רק w ∉ W). "
    "מרחב בסיס חייב להכיל את כל תצפיות המשטר, לפי הכלל המוצהר שלך.")
