"""Facts that determine which tests are possible on S11 in day time (not research tests).
Usage: python3 -I facts_identifiability.py <raw.xlsx>"""
import sys, hashlib, warnings, collections, datetime
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
print("raw sha256:", hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest())
df = pd.read_excel(sys.argv[1]); df.columns = ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"]
df["date"] = pd.to_datetime(df["date"], dayfirst=True, format="mixed"); d = df.sort_values("date").reset_index(drop=True)
ok = (d.Abc <= 7).to_numpy(); i = len(d) - 1
while i >= 0 and ok[i]: i -= 1
s = d.iloc[i + 1:]; X = [tuple(r) for r in s[list("QWERTy")].to_numpy()]; A = s.Abc.tolist(); n = len(s)
rd = np.array([t.toordinal() for t in s.date.dt.date])
assert (np.diff(rd) > 0).all()
print(f"S11 n={n}; distinct states (x,Abc)={len(set(zip(X, A)))} of {n}")
print(f"day span = {rd[-1]-rd[0]} days; observed days = {n}; days without observation = {rd[-1]-rd[0]+1-n}")
H = collections.Counter((rd[None, :] - rd[:, None])[np.triu_indices(n, 1)].tolist())
print(f"pairs of observations (d, d+h): {sum(H.values())}; distinct h: {len(H)}; h with >= 2 pairs: {sum(1 for v in H.values() if v >= 2)}")
print("pairs for h = 1..7:", {h: H.get(h, 0) for h in range(1, 8)})
print("projection distinct values:", {"Abc": len(set(A)), "Q": len(set(x[0] for x in X)), "y": len(set(x[5] for x in X)), "sum": len(set(sum(x) for x in X))})
