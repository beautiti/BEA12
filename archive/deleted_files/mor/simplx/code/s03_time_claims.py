"""Step 3. Time variable w in {Tue, Sat}, and claims A1, A2, A3 (S11)."""
from lib import *


def ci(sr):
    return {int(k) if not isinstance(k, str) else k: int(v) for k, v in dict(sr).items()}


d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
A = s11[COLS].to_numpy(int)
C = s11["Abc"].to_numpy(int)
wd = s11["wd"].to_numpy(int)
n = len(s11)
TUE, SAT = 1, 5
out("=== 03 TIME AND CLAIMS A1-A3 (S11) ===")

out("--- 3.1 which time variables exist in the data ---")
out("raw columns:", ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"])
out("time-type quantities computable from the raw data: date; row index t; id; weekday(date); gap(days) = date_t - date_{t-1}.")
out("w is a FUNCTION of the date (weekday). It is not a raw column and not one of the 7 state columns.")
ids = s11.id.to_numpy()
out("S11: id strictly increasing with date:", bool((np.diff(ids) > 0).all()), "; id - t constant:", len(set(ids - np.arange(n))) == 1)

out("\n--- 3.2 weekday distribution in S11 ---")
cnt = np.bincount(wd, minlength=7)
for k in range(7):
    out(f"  {WD[k]}: {cnt[k]}")
inW = (wd == TUE) | (wd == SAT)
out(f"rows on Tue or Sat: {int(inW.sum())} ; rows on other days: {int((~inW).sum())} ; total {n}")
out(f"share outside W: {int((~inW).sum())}/{n} = {(~inW).sum()/n:.6f}")
yrs = s11.date.dt.year.to_numpy()
mon = s11.date.dt.month.to_numpy()
out("other-day rows by year x weekday:")
tab = pd.crosstab(yrs[~inW], wd[~inW]).rename(columns=dict(enumerate(WD)))
out(tab.to_string())
out("Thursday rows by month (all years):", ci(pd.Series(mon[wd == 3]).value_counts().sort_index()))

out("\n--- 3.3 is w an autonomous 2-cycle (w -> w-bar)? ---")
pairs = pd.crosstab(pd.Series(wd[:-1], name="w_t").map(dict(enumerate(WD))),
                    pd.Series(wd[1:], name="w_t+1").map(dict(enumerate(WD))))
out(pairs.to_string())
alt = ((wd[:-1] == TUE) & (wd[1:] == SAT)) | ((wd[:-1] == SAT) & (wd[1:] == TUE))
out(f"transitions Tue->Sat or Sat->Tue: {int(alt.sum())} of {n-1}; all other transitions: {int((~alt).sum())}")
succ = {k: sorted(set(wd[1:][wd[:-1] == k])) for k in range(7) if (wd[:-1] == k).any()}
out("successor weekday sets (a function needs exactly 1):", {WD[k]: [WD[v] for v in vs] for k, vs in succ.items()})
gap = s11.gap.to_numpy()[1:]
gsucc = {WD[k]: sorted(int(v) for v in set(gap[wd[:-1] == k])) for k in range(7) if (wd[:-1] == k).any()}
out("day gap to next row given current weekday (a function needs exactly 1):", gsucc)
per = None
for P in range(1, n // 2 + 1):
    if (wd[P:] == wd[:-P]).all():
        per = P
        break
out("smallest period P <= n/2 of the weekday sequence (None = no period):", per)
# longest run of strict alternation
best, cur = 0, 0
for a in alt:
    cur = cur + 1 if a else 0
    best = max(best, cur)
out("longest run of consecutive alternating transitions:", best)

out("\n--- A1: D = Delta x [7] x W ---")
nD = comb(37, 6)
out(f"|Delta| = C(37,6) = {nD:,} ; check C(31+6,6) = {comb(31+6,6):,}")
out(f"|D| = {nD:,} x 7 x 2 = {nD*7*2:,}")
s = gaps_of(A, 37)
inDelta = (s.min(1) >= 0) & (s.sum(1) == 31)
inC = (C >= 1) & (C <= 7)
out(f"S11 rows with s in Delta: {int(inDelta.sum())}/{n}; C in [7]: {int(inC.sum())}/{n}; w in W: {int(inW.sum())}/{n}")
out(f"S11 rows inside D = Delta x [7] x W: {int((inDelta & inC & inW).sum())}/{n}; outside: {int((~(inDelta & inC & inW)).sum())}")

out("\n--- A2: coordinates ---")
out("s_k: s0 = x1-1, s_k = x_{k+1}-x_k-1 (k=1..5), s6 = 37-x6. Inverse: x_k = k + s0+...+s_{k-1}.")
x_back = np.cumsum(s[:, :6], axis=1) + np.arange(1, 7)
out("inverse map reproduces x on all S11 rows:", bool((x_back == A).all()))
out("s6 = 31 - (s0+...+s5) on all rows:", bool((s[:, 6] == 31 - s[:, :6].sum(1)).all()), "-> 6 free coordinates")
_cs = {}
for r, cc in zip(map(tuple, s), C):
    _cs.setdefault(r, set()).add(int(cc))
out("C: one coordinate, C in {1,...,7}. Embedded in F_37 as the residues 1..7 (distinct since 7 < 37).")
out("   C is not a function of s: number of distinct s in S11 =", len({tuple(r) for r in s}),
    "; s values that occur with >1 value of C =", sum(1 for v in _cs.values() if len(v) > 1))
merge = (A == C[:, None]).any(1)
mf = np.zeros(n, bool)
for k in range(6):
    mf |= (C == (k + 1) + s[:, :k + 1].sum(1))  # x_{k+1} = (k+1) + s0+..+s_k
out("   coupling of C with s: C in x  <=>  exists k in 1..6 with C = x_k = k + s0+...+s_{k-1} (x_1 = 1+s0). rows:", int(merge.sum()),
    "; formula agrees on all rows:", bool((mf == merge).all()))
out("   since C <= 7, C in x requires x_k = C <= 7, i.e. x_k <= 7.")
out("w: one binary coordinate, w in {Tue, Sat}; encoding Tue=0, Sat=1; w-bar = 1-w (= w+1 in F_2).")
out("   w is defined only on the 1517 rows dated Tue or Sat; the 232 other rows have no value in W.")

out("\n--- A3: f(s,C,w) = (f_s, f_C, w-bar), branches, week map g ---")
both = inW[:-1] & inW[1:]
out(f"S11 transitions with both endpoints in W: {int(both.sum())} of {n-1}")
out(f"  of these, third coordinate equals w-bar: {int((alt & both).sum())}; equals w (no flip): {int((both & ~alt).sum())}")
out(f"transitions with an endpoint outside W (f undefined there): {int((~both).sum())}")
tue_sat = int(((wd[:-1] == TUE) & (wd[1:] == SAT)).sum())
sat_tue = int(((wd[:-1] == SAT) & (wd[1:] == TUE)).sum())
out(f"branch f_Tue (Tue fibre -> Sat fibre): {tue_sat} observed transitions; branch f_Sat (Sat -> Tue): {sat_tue}")
out("Logical check (no data): if the 3rd output coordinate is w-bar, then f(Delta x [7] x {Tue}) is inside Delta x [7] x {Sat} "
    "and conversely; each branch is then a map Delta x [7] -> Delta x [7]. g = f_Sat o f_Tue maps the Tue fibre into itself.")
trip = (wd[:-2] == TUE) & (wd[1:-1] == SAT) & (wd[2:] == TUE)
span = (s11.date.iloc[2:].to_numpy() - s11.date.iloc[:-2].to_numpy()).astype("timedelta64[D]").astype(int)
out(f"observed Tue->Sat->Tue triples (instances of g): {int(trip.sum())}; their day spans: "
    f"{ci(pd.Series(span[trip]).value_counts())}")
tues = np.where(wd == TUE)[0]
nxt = np.diff(tues)
out(f"Tue rows: {len(tues)}; rows strictly between consecutive Tue rows: {ci(pd.Series(nxt-1).value_counts().sort_index())}")
out("  (g as a 2-step map needs exactly 1 row between consecutive Tuesdays)")

out("\n--- A3: g against weekly / monthly / quarterly / yearly steps ---")
out("step length in days of each regime (median gap, gap set):")
for sg in SEG_ORDER:
    gg = d[d.segment == sg].gap.iloc[1:]
    out(f"  {sg}: median {gg.median():.0f}, set {sorted(gg.astype(int).unique().tolist())}")
cal = pd.date_range("2011-03-01", "2026-11-30", freq="D")
tu = cal[cal.dayofweek == 1]
pm = pd.Series(1, index=tu).groupby([tu.year, tu.month]).sum()
cq = pd.date_range("2011-04-01", "2026-09-30", freq="D")
tq = cq[cq.dayofweek == 1]
pq = pd.Series(1, index=tq).groupby([tq.year, tq.quarter]).sum()
cy = pd.date_range("2012-01-01", "2025-12-31", freq="D")
ty = cy[cy.dayofweek == 1]
py = pd.Series(1, index=ty).groupby(ty.year).sum()
out(f"Tuesdays per calendar month (2011-03..2026-11): values {sorted(pm.unique().tolist())}, counts {ci(pm.value_counts().sort_index())}")
out(f"Tuesdays per full calendar quarter 2011Q2..2026Q3: values {sorted(pq.unique().tolist())}, counts {ci(pq.value_counts().sort_index())}")
out(f"Tuesdays per full calendar year 2012..2025: values {sorted(py.unique().tolist())}, counts {ci(py.value_counts().sort_index())}")
g3 = d[d.segment == "S3"].gap.iloc[1:]
out(f"=> one g-step = 7 days = one step of a Tue-only weekly regime (S1, S2, S3 are Tue-only; S3 gaps equal to 7: {int((g3 == 7).sum())}/{len(g3)}).")
out("=> no fixed power g^k equals a calendar month, quarter or year (the number of Tuesdays varies).")
out("=> no regime in the file has a monthly, quarterly or yearly step (largest regime median gap = 7 days).")
