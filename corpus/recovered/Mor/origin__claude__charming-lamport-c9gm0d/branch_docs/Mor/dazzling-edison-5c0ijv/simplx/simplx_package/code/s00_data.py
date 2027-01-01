"""Step 0. Data integrity: raw xlsx vs csv, row counts, chronology, regime contiguity, transitions count."""
from lib import *

out("=== 00 DATA ===")
out("sha256 xlsx", sha(XLSX))
out("sha256 csv ", sha(CSV))
x = load_raw()
c = pd.read_csv(CSV, parse_dates=["date"])
out("rows raw =", len(x), " rows csv =", len(c))
# raw columns present
out("raw columns:", list(x.columns))
out("csv has regime column 'segment' and N_A,K: these are NOT in the raw file (derived columns).")
m = x.merge(c, on=["id", "date"], suffixes=("_raw", "_csv"))
out("rows joined on (id,date) =", len(m))
raw = m[[k + "_raw" for k in COLS]].to_numpy(int)
srt = np.sort(raw, axis=1)
csv6 = m[[k + "_csv" for k in COLS]].to_numpy(int)
out("rows where raw x is not sorted ascending =", int((raw != srt).any(1).sum()))
for i in np.where((raw != srt).any(1))[0]:
    out("   unsorted raw row: date", m.date[i].date(), "raw", raw[i].tolist())
out("rows where sorted raw x != csv x =", int((srt != csv6).any(1).sum()))
out("rows where raw Abc != csv Abc =", int((m.Abc_raw != m.Abc_csv).sum()))
d = load()
out("dates strictly increasing:", bool((d.date.diff().dropna().dt.days > 0).all()))
out("first date", d.date.iloc[0].date(), " last date", d.date.iloc[-1].date())
# contiguity of each regime label
runs = (d.segment != d.segment.shift()).cumsum()
nrun = d.groupby("segment").apply(lambda g: runs[g.index].nunique(), include_groups=False)
out("number of contiguous runs per regime label (must be 1):", dict(nrun[SEG_ORDER]))
out("regime order in time:", list(d.segment[d.segment != d.segment.shift()]))
tot_tr = 0
out("regime | n | transitions inside (n-1) | first date | last date")
for s in SEG_ORDER:
    g = d[d.segment == s]
    out(f"{s:4s} | {len(g):5d} | {len(g)-1:5d} | {g.date.iloc[0].date()} | {g.date.iloc[-1].date()}")
    tot_tr += len(g) - 1
out("sum of within-regime transitions =", tot_tr, "; boundary transitions =", len(d) - 1 - tot_tr,
    "; all consecutive pairs =", len(d) - 1)
