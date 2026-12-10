"""Fact that determines which transition tests are possible on S11 (not a research test).
Usage: python3 -I facts_identifiability.py <raw.xlsx>"""
import sys, hashlib, warnings, collections
import pandas as pd
warnings.filterwarnings("ignore")
print("raw sha256:", hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest())
df = pd.read_excel(sys.argv[1]); df.columns = ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"]
df["date"] = pd.to_datetime(df["date"], dayfirst=True, format="mixed"); d = df.sort_values("date").reset_index(drop=True)
ok = (d.Abc <= 7).to_numpy(); i = len(d) - 1
while i >= 0 and ok[i]: i -= 1
s = d.iloc[i + 1:]; X = [tuple(r) for r in s[list("QWERTy")].to_numpy()]; A = s.Abc.tolist(); n = len(s)
print(f"S11 n={n}; distinct x={len(set(X))}; distinct (x,Abc)={len(set(zip(X, A)))}")
print("projection repeats (distinct values):", {"Abc": len(set(A)), "Q": len(set(x[0] for x in X)), "y": len(set(x[5] for x in X)),
      "sum": len(set(sum(x) for x in X)), "gap vector": len(set(tuple(b - a for a, b in zip((0,) + x, x + (38,))) for x in X))})
