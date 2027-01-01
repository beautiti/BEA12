"""Validate the work contract and, only when nothing is blocked, freeze it.
Usage: python3 -I spec_check.py spec_v2.json <raw.xlsx>            (validate + self-test)
       python3 -I spec_check.py spec_v2.json <raw.xlsx> --freeze   (writes spec_frozen.sha256 only if allowed)
"""
import sys, json, hashlib, itertools, warnings
from math import comb
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
spec_path, raw = sys.argv[1], sys.argv[2]; freeze = "--freeze" in sys.argv
spec = json.load(open(spec_path, encoding="utf-8")); errors = []

# 1. every check has every required field, non-empty; ids unique; dependencies exist
ids = [c["id"] for c in spec["checks"]]
if len(ids) != len(set(ids)): errors.append("duplicate check ids")
for c in spec["checks"]:
    for f in spec["required_fields"]:
        if f not in c or c[f] in ("", None): errors.append(f"{c['id']}: missing field {f}")
    for d in c["depends_on"]:
        if d not in ids: errors.append(f"{c['id']}: unknown dependency {d}")
    if c["status"] not in ("READY", "BLOCKED-D0", "BLOCKED-APPROVAL", "EXCLUDED"):
        errors.append(f"{c['id']}: bad status")
    if c["claim_type"] in ("candidate-law", "candidate-structure") and "k_alpha" not in c["decision_rule"]:
        errors.append(f"{c['id']}: inferential check without the code-length decision rule")
print("[1] structure:", "OK" if not errors else errors)

# 2. self-test of the reference numbers the spec relies on (exact, from the raw file / enumeration)
raw_sha = hashlib.sha256(open(raw, "rb").read()).hexdigest()
assert raw_sha == spec["data_sha256"], "raw file differs from the contract"
df = pd.read_excel(raw); df.columns = ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"]
df["date"] = pd.to_datetime(df["date"], dayfirst=True, format="mixed"); d = df.sort_values("date").reset_index(drop=True)
ok = (d.Abc <= 7).to_numpy(); i = len(d) - 1
while i >= 0 and ok[i]: i -= 1
s = d.iloc[i + 1:]; n = len(s); X = s[list("QWERTy")].to_numpy(); A = s.Abc.to_numpy()
Dl = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int16)
share = sum(int((Dl == a).any(1).sum()) for a in range(1, 8)) / (7 * len(Dl))
tests = {
 "S11 n = 1749": n == 1749,
 "S11 dates 2011-03-05..2026-11-07": (str(s.date.min().date()), str(s.date.max().date())) == ("2011-03-05", "2026-11-07"),
 "|D| = 16,273,488": 7 * len(Dl) == 16273488,
 "sum_j C(6,j)C(31,6-j) = C(37,6)": sum(comb(6, j) * comb(31, 6 - j) for j in range(7)) == comb(37, 6),
 "share of D with a in x = 6/37": abs(share - 6 / 37) < 1e-12,
 "rows with Abc in x = 294": int((X == A[:, None]).any(1).sum()) == 294,
 "E[x_k] over Delta = 38k/7": all(abs(Dl[:, k - 1].mean() - 38 * k / 7) < 1e-9 for k in range(1, 7)),
 "rank height = 186": int((Dl - np.arange(1, 7)).sum(1).max()) == 186,
}
for k, v in tests.items():
    print(f"[2] {k}: {'OK' if v else 'FAIL'}");  errors += [] if v else [f"self-test failed: {k}"]
print(f"    n*6/37 = {n*6/37:.1f}")

# 3. what blocks the freeze
blocked_p = {k: v["status"] for k, v in spec["params"].items() if v["status"] != "APPROVED"}
blocked_c = {c["id"]: c["status"] for c in spec["checks"] if c["status"].startswith("BLOCKED")}
print(f"[3] parameters not yet approved ({len(blocked_p)}):", blocked_p)
print(f"    checks blocked ({len(blocked_c)}):", blocked_c)
if errors: print("ERRORS:", errors); sys.exit(1)
if freeze:
    if blocked_p or blocked_c:
        print("FREEZE REFUSED: approve every parameter (status APPROVED) and resolve every BLOCKED check first."); sys.exit(2)
    h = hashlib.sha256(open(spec_path, "rb").read()).hexdigest()
    open("spec_frozen.sha256", "w").write(f"{h}  {spec_path}\n"); print("FROZEN:", h)
