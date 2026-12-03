"""Investigation 6 (work protocol v2) - shared library.
Time = Rata Die day number d (datetime.date.toordinal: RD 1 = Monday 0001-01-01). Five clocks are derived from d.
No probability model. Reference points: exact counts, extremal theorems, exact algebra, description length (MDL)."""
import sys, os, json, math, datetime, itertools
from math import comb
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "investigation3"))
from i3_lib import load_s11, colex, gaps_S          # same loader as investigations 1-5 (S11 definition unchanged)
XLSX = os.path.join(HERE, "..", "analysis_scripts", "blind_audit", "agent_workspace", "data", "jspreadsheet.xlsx")

# ---------------- exact log2-factorial table (code lengths are reported to 3 decimals) ----------------
_LF = np.concatenate([[0.0], np.cumsum(np.log2(np.arange(1, 400001, dtype=float)))])
def LF(k): return _LF[k]
def lcomb(a, b): return _LF[a] - _LF[b] - _LF[a - b]
def lg(v): return math.log2(v) if v > 0 else 0.0

# ---------------- data ----------------
def load(dataset):
    """dataset 'S11' (1,749 records) or 'FULL' (4,558 records); chronological by (date, id).
    Validation (protocol stage 8): if the environment variable T_PLANT names a JSON file, that planted dataset
    (same days, modified records) is loaded instead, so every stage script runs unchanged on it."""
    if os.environ.get("T_PLANT"):
        q = json.load(open(os.environ["T_PLANT"]))
        dates = [datetime.date.fromisoformat(x) for x in q["dates"]]
        return dict(dataset=dataset, d=np.array([x.toordinal() for x in dates], dtype=np.int64), X=np.array(q["X"], dtype=np.int64),
                    Abc=np.array(q["Abc"], dtype=np.int64), dates=dates, ids=list(range(len(dates))), n=len(dates))
    rows, s11 = load_s11(XLSX)
    recs = s11 if dataset == "S11" else sorted(rows, key=lambda r: (r["date"], r["id"]))
    D = np.array([r["date"].toordinal() for r in recs], dtype=np.int64)
    raw = np.array([r["x"] for r in recs], dtype=np.int64)
    X = np.sort(raw, axis=1)                                     # a record is a 6-subset; its order in the file carries no meaning
    unsorted = int((raw != X).any(1).sum())
    A = np.array([r["abc"] for r in recs], dtype=np.int64)
    dates = [r["date"] for r in recs]
    return dict(dataset=dataset, d=D, X=X, Abc=A, dates=dates, ids=[r["id"] for r in recs], n=len(recs), rows_reordered=unsorted)

def space_N(X): return int(X.max())             # largest number used (37 in S11; varies in FULL)

# ---------------- clocks ----------------
SLOT_NAMES = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]   # RD mod 7: 0 = Sunday ... 6 = Saturday
def clocks(data):
    d = data["d"]; n = data["n"]
    c = {}
    c["c1_day"] = d - d[0]                                     # clock 1: days since first record (shift-invariant classes)
    c["c2_event"] = np.arange(n, dtype=np.int64)               # clock 2: event index (order only)
    c["c3_week"] = d // 7 - d[0] // 7                          # clock 3: week index (weeks Sunday..Saturday)
    c["c3_slot"] = d % 7                                       #          and slot = weekday
    c["gap_before"] = np.concatenate([[0], np.diff(d)])        # days since previous record
    c["year"] = np.array([x.year for x in data["dates"]]); c["month"] = np.array([x.month for x in data["dates"]])
    c["dom"] = np.array([x.day for x in data["dates"]]); c["doy"] = np.array([x.timetuple().tm_yday for x in data["dates"]])
    return c

# ---------------- projections (alphabets defined by the space, not by the observations) ----------------
def projections(data):
    X, A = data["X"], data["Abc"]; N = space_N(X); n = data["n"]
    P = {}
    for k in range(6): P[f"x{k+1}"] = (X[:, k] - (k + 1), N - 5)
    S = np.array([gaps_S_N(x, N) for x in X])
    for k in range(7): P[f"S{k+1}"] = (S[:, k], N - 5)
    amax = int(A.max()); P["Abc"] = (A - 1, amax)
    P["rank"] = (X.sum(1) - 21, 6 * (N - 6) + 1)
    B = membership(X, N)
    for v in range(1, N + 1): P[f"b{v}"] = (B[:, v - 1], 2)
    return P

def gaps_S_N(x, N): return [x[0] - 1] + [x[k] - x[k - 1] - 1 for k in range(1, 6)] + [N - x[5]]
def membership(X, N):
    B = np.zeros((len(X), N), dtype=np.int64); B[np.arange(len(X))[:, None], X - 1] = 1; return B

# ---------------- description-length engine ----------------
def L_free_counts(cnt, asize):
    """order-free enumerative code of one group with value counts cnt (array over the alphabet)"""
    m = int(cnt.sum())
    return lcomb(m + asize - 1, asize - 1) + LF(m) - float(_LF[cnt].sum())

def code_lengths(vals, ctx, asize, warm=0):
    """vals: int array in 0..asize-1; ctx: int array >= 0 (context id per position); first `warm` positions literal.
    Returns (L_cond, L_exc):
      L_cond = literal warm-up + sum over contexts of the order-free enumerative code of that context's values;
      L_exc  = exact-rule code: first value of each context literal, then agree/disagree flags enumerated over all
               repeated positions, each disagreeing value written among asize-1."""
    v = vals[warm:]; c = ctx[warm:]
    if len(v) == 0: return warm * lg(asize), warm * lg(asize)
    uc, inv = np.unique(c, return_inverse=True); G = len(uc)
    cnt = np.bincount(inv * asize + v, minlength=G * asize).reshape(G, asize)
    mg = cnt.sum(1)
    Lc = warm * lg(asize) + float((_LF[mg + asize - 1] - _LF[asize - 1] - _LF[mg]).sum() + _LF[mg].sum() - _LF[cnt].sum())
    order = np.argsort(inv, kind="stable"); first_pos = order[np.r_[0, np.cumsum(mg)[:-1]]]
    first_val = v[first_pos]; agree = cnt[np.arange(G), first_val] - 1
    m = int((mg - 1).sum()); e = m - int(agree.sum())
    Le = warm * lg(asize) + G * lg(asize) + lg(m + 1) + lcomb(m, e) + e * lg(max(asize - 1, 1))
    return Lc, Le

def baseline(vals, asize):
    """time-free reference: the same two codes with a single context"""
    Lc, Le = code_lengths(vals, np.zeros(len(vals), dtype=np.int64), asize)
    return min(Lc, Le)

def rule_gain(vals, ctx, asize, warm=0, base=None):
    """raw gain in bits = baseline - best rule code (selection cost is applied later, globally)"""
    b = baseline(vals, asize) if base is None else base
    Lc, Le = code_lengths(vals, ctx, asize, warm)
    return b - min(Lc, Le), min(Lc, Le), b

# ---------------- exact algebra over GF(p) ----------------
def rank_mod(M, p):
    M = np.array(M, dtype=np.int64) % p; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]; M[r] = (M[r] * pow(int(M[r, c]), -1, p)) % p
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows: break
    return r

def gf2_rank_rows(rows_int):
    """rank over GF(2) of rows given as python ints (bitsets); full elimination"""
    basis = {}
    for r in rows_int:
        while r:
            h = r.bit_length() - 1
            if h in basis: r ^= basis[h]
            else: basis[h] = r; break
    return len(basis)

# ---------------- output helpers ----------------
def f3(x): return f"{x:.3f}"
def save(path, d): json.dump(d, open(path, "w"), ensure_ascii=False, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
def put(out, k, v, quiet=False):
    out[k] = v
    s = str(v)
    print(f"{k} = {v}" if len(s) < 400 else f"{k} = <{type(v).__name__} with {len(v)} entries>")
