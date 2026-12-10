# 
# timestamp: 2026-11-13T18:22:29.030Z
mkdir -p /home/user/Mor/investigation3/results && cat > /home/user/Mor/investigation3/i3_lib.py <<'EOF'
"""Investigation 3 - shared helpers. Exact integer arithmetic wherever a value is reported.
No probabilistic model of the data's origin is used anywhere in this package."""
import datetime, itertools, json
from math import comb
from fractions import Fraction as Fr
import numpy as np

N_MAX, K = 37, 6          # definitional constants of the space (investigation 1, section 01)

def as_int(v):
    if isinstance(v, bool): raise ValueError(v)
    if isinstance(v, int): return v
    if isinstance(v, float):
        if v != int(v): raise ValueError(v)
        return int(v)
    s = str(v).strip()
    if not s.lstrip("+-").isdigit(): raise ValueError(repr(v))
    return int(s)

def as_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date): return v
    d, m, y = str(v).strip().split("/")
    return datetime.date(int(y), int(m), int(d))

def load_s11(xlsx):
    """S11 = records after the last record with Abc > 7, chronological order (date, id). Same definition as investigation 1."""
    import openpyxl, warnings
    warnings.filterwarnings("ignore")
    ws = openpyxl.load_workbook(xlsx, data_only=True).worksheets[0]
    raw = [r for r in list(ws.iter_rows(values_only=True))[1:] if any(v is not None for v in r)]
    rows = [dict(id=as_int(r[0]), date=as_date(r[1]), x=[as_int(v) for v in r[2:8]], abc=as_int(r[8])) for r in raw]
    chron = sorted(rows, key=lambda r: (r["date"], r["id"]))
    last = max(t for t, r in enumerate(chron) if r["abc"] > 7)
    return rows, chron[last + 1:]

def colex(x): return sum(comb(int(x[k]) - 1, k + 1) for k in range(K))
def gaps_S(x): return [x[0] - 1] + [x[k] - x[k - 1] - 1 for k in range(1, K)] + [N_MAX - x[K - 1]]
def mu(x): return [N_MAX + 1 - x[K - 1 - k] for k in range(K)]          # order-reversing involution of investigation 1

# ---------- the three metrics on the 6-set x, and the discrete metric on Abc ----------
def d_J(x, y): return K - len(set(x) & set(y))                            # Johnson distance = |x symmetric-difference y| / 2
def d_L1x(x, y): return sum(abs(a - b) for a, b in zip(x, y))             # L1 on sorted coordinates = lattice (covering-graph) distance
def d_L1S(x, y): return sum(abs(a - b) for a, b in zip(gaps_S(x), gaps_S(y)))   # L1 on the gap composition S
def d_eq(a, b): return 0 if a == b else 1                                 # discrete metric on Abc

def matrices(X, A):
    """full pairwise distance matrices (int64) for the records, all four metrics"""
    X = np.asarray(X, dtype=np.int64); n = len(X)
    M = np.zeros((n, N_MAX + 1), dtype=np.int64); M[np.arange(n)[:, None], X] = 1
    J = K - M @ M.T
    L1x = np.abs(X[:, None, :] - X[None, :, :]).sum(2)
    S = np.array([gaps_S(x) for x in X.tolist()], dtype=np.int64)
    L1S = np.abs(S[:, None, :] - S[None, :, :]).sum(2)
    Aa = np.asarray(A, dtype=np.int64); E = (Aa[:, None] != Aa[None, :]).astype(np.int64)
    return {"d_J": J, "d_L1x": L1x, "d_L1S": L1S, "d_eq_Abc": E}

def fstr(fr):
    fr = Fr(fr); return str(fr.numerator) if fr.denominator == 1 else f"{fr.numerator}/{fr.denominator}"

def dec(fr, digits=6):
    """round-half-even decimal string of an exact Fraction"""
    fr = Fr(fr); q = round(fr * 10 ** digits)
    s = f"{abs(q) // 10 ** digits}.{abs(q) % 10 ** digits:0{digits}d}"
    return ("-" if q < 0 else "") + s

def save(path, d): json.dump(d, open(path, "w"), ensure_ascii=False, indent=1)
EOF
cat > /home/user/Mor/investigation3/i3_data.py <<'EOF'
#!/usr/bin/env python3
"""Step 1: extract S11 from the raw file; optional cross-check against investigation 2's seq.json.
Usage: python3 -I i3_data.py <xlsx> <out_dir> [<inv2 seq.json>]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i3_lib import *
xlsx, od = sys.argv[1], sys.argv[2]
rows, s11 = load_s11(xlsx)
X = [r["x"] for r in s11]; A = [r["abc"] for r in s11]; D = [str(r["date"]) for r in s11]; I = [r["id"] for r in s11]
out = {}
def put(k, v): out[k] = v; print(f"{k} = {v}")
put("D1_file_records", len(rows)); put("D1_s11_records", len(s11)); put("D1_s11_first_last_date", [D[0], D[-1]])
put("D1_s11_rows_not_strictly_increasing", sum(1 for x in X if not all(x[k] < x[k + 1] for k in range(5))))
put("D1_s11_values_in_1_37", all(1 <= v <= 37 for x in X for v in x))
put("D1_s11_abc_values", sorted(set(A)))
put("D1_s11_distinct_x", len(set(map(tuple, X)))); put("D1_s11_distinct_x_abc", len(set((tuple(x), a) for x, a in zip(X, A))))
if len(sys.argv) > 3:
    q = json.load(open(sys.argv[3]))
    put("D1_crosscheck_inv2_seq_equal", q["x"] == X and q["Abc"] == A and q["date"] == D and q["id"] == I)
json.dump(dict(id=I, date=D, x=X, Abc=A), open(os.path.join(od, "s11.json"), "w"))
save(os.path.join(od, "data.json"), out)
EOF
echo done
