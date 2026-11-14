"""Investigation 7 - shared library. Runs ONLY what spec_frozen.json defines.
- the spec signature (SHA-256) is verified at import; every output carries it
- no exception is ever swallowed: any error stops the run
- outputs are written per item (and per unit inside heavy items) so a long run resumes after an interruption"""
import os, sys, json, math, hashlib, datetime, itertools
from math import comb
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC_PATH = os.path.join(HERE, "spec_frozen.json")
def spec_signature():
    h = hashlib.sha256(open(SPEC_PATH, "rb").read()).hexdigest()
    stored = open(os.path.join(HERE, "spec_frozen.sha256")).read().split()[0]
    if h != stored: raise SystemExit(f"SPEC SIGNATURE MISMATCH: file {h} != stored {stored}")
    return h
SIG = spec_signature()
SPEC = json.load(open(SPEC_PATH))
ITEMS = {it["id"]: it for it in SPEC["items"]}
XLSX = os.path.join(HERE, "..", "analysis_scripts", "blind_audit", "agent_workspace", "data", "jspreadsheet.xlsx")

# ------------------------------------------------------------------ data
def _as_int(v):
    if isinstance(v, bool): raise ValueError(v)
    if isinstance(v, int): return v
    if isinstance(v, float):
        if v != int(v): raise ValueError(v)
        return int(v)
    s = str(v).strip()
    if not s.lstrip("+-").isdigit(): raise ValueError(repr(v))
    return int(s)
def _as_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date): return v
    dd, mm, yy = str(v).strip().split("/"); return datetime.date(int(yy), int(mm), int(dd))
def load(dataset):
    """S11 = records after the last record with Abc > 7 (investigation 1); FULL = all records; chronological (date, id).
    T_PLANT (validation) replaces the records by a planted dataset on the same days."""
    if os.environ.get("T_PLANT"):
        q = json.load(open(os.environ["T_PLANT"]))
        dates = [datetime.date.fromisoformat(x) for x in q["dates"]]
        X = np.sort(np.array(q["X"], dtype=np.int64), axis=1)
        return _pack(dataset, dates, X, np.array(q["Abc"], dtype=np.int64), list(range(len(dates))), int(q["N"]), int(q["A"]), 0)
    import openpyxl, warnings
    warnings.filterwarnings("ignore")
    ws = openpyxl.load_workbook(XLSX, data_only=True).worksheets[0]
    raw = [r for r in list(ws.iter_rows(values_only=True))[1:] if any(v is not None for v in r)]
    rows = [dict(id=_as_int(r[0]), date=_as_date(r[1]), x=[_as_int(v) for v in r[2:8]], abc=_as_int(r[8])) for r in raw]
    chron = sorted(rows, key=lambda r: (r["date"], r["id"]))
    if dataset == "S11":
        last = max(t for t, r in enumerate(chron) if r["abc"] > 7); chron = chron[last + 1:]
    rawX = np.array([r["x"] for r in chron], dtype=np.int64); X = np.sort(rawX, axis=1)
    A = np.array([r["abc"] for r in chron], dtype=np.int64)
    return _pack(dataset, [r["date"] for r in chron], X, A, [r["id"] for r in chron], int(X.max()), int(A.max()), int((rawX != X).any(1).sum()))
def _pack(ds, dates, X, A, ids, N, Amax, reordered):
    d = np.array([x.toordinal() for x in dates], dtype=np.int64)
    return dict(dataset=ds, dates=dates, d=d, X=X, Abc=A, ids=ids, n=len(d), N=N, Amax=Amax, rows_reordered=reordered)

# ------------------------------------------------------------------ clocks (all from d)
SLOTS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]          # d mod 7: 0 = Sunday (RD 1 = Monday)
def clocks(data):
    d = data["d"]; dates = [datetime.date.fromordinal(int(x)) for x in d]
    return dict(C1=d - d[0], C2=np.arange(data["n"], dtype=np.int64), C3_week=d // 7 - d[0] // 7, C3_slot=d % 7,
                gap=np.concatenate([[0], np.diff(d)]), year=np.array([x.year for x in dates]), month=np.array([x.month for x in dates]),
                dom=np.array([x.day for x in dates]), doy=np.array([x.timetuple().tm_yday for x in dates]),
                digits=np.array([[int(c) for c in f"{x.day:02d}{x.month:02d}{x.year:04d}"] for x in dates]))

# ------------------------------------------------------------------ projections (alphabet from the space)
def colex(x): return sum(comb(int(x[k]) - 1, k + 1) for k in range(len(x)))
def unrank_colex(z, k=6):
    out = []
    for j in range(k, 0, -1):
        m = j - 1
        while comb(m + 1, j) <= z: m += 1
        out.append(m + 1); z -= comb(m, j)
    return sorted(out)
def membership(X, N):
    B = np.zeros((len(X), N), dtype=np.int64); B[np.arange(len(X))[:, None], X - 1] = 1; return B
def gaps(X, N): return np.concatenate([X[:, :1] - 1, np.diff(X, axis=1) - 1, N - X[:, -1:]], 1)
def projections(data):
    X, A, N, Am = data["X"], data["Abc"], data["N"], data["Amax"]; P = {}
    for k in range(6): P[f"x{k+1}"] = (X[:, k] - (k + 1), N - 5)
    S = gaps(X, N)
    for k in range(7): P[f"S{k+1}"] = (S[:, k], N - 5)
    P["Abc"] = (A - 1, Am)
    P["rank"] = (X.sum(1) - 21, 6 * (N - 6) + 1)
    B = membership(X, N)
    for v in range(1, N + 1): P[f"b{v}"] = (B[:, v - 1], 2)
    Z = np.array([colex(x) for x in X], dtype=np.int64)
    P["z"] = (Z, comb(N, 6)); P["full"] = (Z.copy(), comb(N, 6)); P["fullAbc"] = (Z * Am + (A - 1), comb(N, 6) * Am)
    return P

# ------------------------------------------------------------------ exact log2 helpers
_LF = np.concatenate([[0.0], np.cumsum(np.log2(np.arange(1, 2_000_001, dtype=float)))])
def LF(k):
    k = np.asarray(k)
    if k.size and k.max() < len(_LF): return _LF[k]
    return np.vectorize(lambda t: math.lgamma(t + 1) / math.log(2))(k)
def lcomb(a, b): return float(LF(a) - LF(b) - LF(a - b))
def lg(v): return math.log2(v) if v > 0 else 0.0
def lcomb_vec(a, b): return LF(a) - LF(b) - LF(a - b)

# ------------------------------------------------------------------ description-length engine (MDL)
_MSET = {}
def lmultiset(m, asize):
    """log2 C(m + asize - 1, asize - 1) for an array m, exact up to float rounding: cumulative table per alphabet size"""
    m = np.asarray(m, dtype=np.int64)
    if asize - 1 + int(m.max(initial=0)) < len(_LF): return _LF[m + asize - 1] - _LF[asize - 1] - _LF[m]
    T = _MSET.get(asize)
    if T is None or len(T) <= int(m.max(initial=0)):
        top = max(int(m.max(initial=0)), 5000) + 1; i = np.arange(1, top, dtype=float)
        T = np.concatenate([[0.0], np.cumsum(np.log2((asize - 1 + i) / i))]); _MSET[asize] = T
    return T[m]
def code_lengths(vals, ctx, asize, warm=0):
    """vals in 0..asize-1, ctx >= 0. Returns (L_enum, L_exc):
    L_enum: warm literals + for every context the order-free enumerative code (which multiset, which arrangement)
    L_exc : warm literals + first value of every context literal; agree/disagree flags over all repeated positions
            enumerated; every disagreeing value written among asize-1"""
    v = np.asarray(vals[warm:], dtype=np.int64); c = np.asarray(ctx[warm:], dtype=np.int64); w0 = warm * lg(asize)
    if len(v) == 0: return w0, w0
    uc, inv = np.unique(c, return_inverse=True); G = len(uc)
    if asize * G <= max(1_000_000, 20 * len(v)):
        cnt = np.bincount(inv * asize + v, minlength=G * asize).reshape(G, asize); mg = cnt.sum(1)
        within = float(LF(cnt).sum()); agree_first = None
    else:                                                   # huge alphabet: sparse counts
        key = inv.astype(np.int64) * asize + v; uk, kc = np.unique(key, return_counts=True)
        mg = np.bincount(inv, minlength=G); within = float(LF(kc).sum()); cnt = None
    Lenum = w0 + float(lmultiset(mg, asize).sum()) + float(LF(mg).sum()) - within
    order = np.argsort(inv, kind="stable"); first_pos = order[np.r_[0, np.cumsum(mg)[:-1]]]; fv = v[first_pos]
    if cnt is not None: agree = cnt[np.arange(G), fv] - 1
    else:
        same = (v == fv[inv]); agree = np.bincount(inv, weights=same, minlength=G).astype(np.int64) - 1
    m = int((mg - 1).sum()); e = m - int(agree.sum())
    Lexc = w0 + G * lg(asize) + lg(m + 1) + lcomb(m, e) + e * lg(max(asize - 1, 1))
    return Lenum, Lexc
def baseline(vals, asize):
    return min(code_lengths(vals, np.zeros(len(vals), dtype=np.int64), asize))
def rule_gain(vals, ctx, asize, warm=0, base=None):
    b = baseline(vals, asize) if base is None else base
    return b - min(code_lengths(vals, ctx, asize, warm))
def exc_code(n, e, asize): return lg(n + 1) + lcomb(n, e) + e * lg(max(asize - 1, 1))
def enum_code_counts(cnt, asize):
    m = int(np.sum(cnt)); return float(lmultiset(np.array([m]), asize)[0]) + float(LF(m)) - float(LF(np.asarray(cnt)).sum())

# ------------------------------------------------------------------ exact algebra over GF(p)
def rank_mod(M, p):
    M = np.array(M, dtype=np.int64) % p; r = 0; rows, cols = M.shape
    for c in range(cols):
        nzr = np.nonzero(M[r:, c])[0]
        if len(nzr) == 0: continue
        piv = r + nzr[0]; M[[r, piv]] = M[[piv, r]]; M[r] = (M[r] * pow(int(M[r, c]), -1, p)) % p
        nz = np.nonzero(M[:, c])[0]; nz = nz[nz != r]
        if len(nz): M[nz] = (M[nz] - np.outer(M[nz, c], M[r])) % p
        r += 1
        if r == rows: break
    return r
def consistent_outputs(D, Y, p):
    """for every column of Y: is D a = y solvable over GF(p)? (exact ranks)"""
    r0 = rank_mod(D, p); return [rank_mod(np.hstack([D, Y[:, j:j + 1]]), p) == r0 for j in range(Y.shape[1])]

# ------------------------------------------------------------------ outputs, checkpoints, counting
OUTROOT = os.path.join(HERE, "outputs")
def out_path(ds, item, unit=None):
    d = os.path.join(OUTROOT, ds); os.makedirs(d, exist_ok=True)
    return os.path.join(d, f"{item}.json" if unit is None else f"{item}__{unit}.json")
def _clean(o):
    if isinstance(o, dict): return {str(k): _clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [_clean(v) for v in o]
    if isinstance(o, (np.integer,)): return int(o)
    if isinstance(o, (np.floating,)): return float(o)
    if isinstance(o, np.bool_): return bool(o)
    if isinstance(o, np.ndarray): return _clean(o.tolist())
    return o
def write(ds, item, result, rules_tried, unit=None, extra=None):
    rec = dict(spec_sha256=SIG, dataset=ds, item=item, unit=unit, rules_tried=int(rules_tried), result=_clean(result))
    if extra: rec.update(_clean(extra))
    p = out_path(ds, item, unit); tmp = p + ".tmp"
    json.dump(rec, open(tmp, "w"), ensure_ascii=False, indent=1); os.replace(tmp, p)
    return rec
def done(ds, item, unit=None):
    p = out_path(ds, item, unit)
    if not os.path.exists(p): return None
    r = json.load(open(p))
    if r.get("spec_sha256") != SIG: raise SystemExit(f"stale output with another spec signature: {p}")
    return r
def f3(x): return f"{x:.3f}"
