#!/usr/bin/env python3
# ---------------- common loader / helpers (embedded in every script) ----------------
import sys, re, csv, warnings, datetime, itertools, math
from math import comb
import numpy as np
import pandas as pd
warnings.filterwarnings("ignore")
import openpyxl

COLS6 = ["Q", "W", "E", "R", "T", "y"]

def _to_int(v, issues, ctx):
    if v is None:
        issues.append(f"{ctx}: empty cell"); return None
    if isinstance(v, bool):
        issues.append(f"{ctx}: boolean {v!r}"); return int(v)
    if isinstance(v, int):
        return v
    if isinstance(v, float):
        if v != int(v): issues.append(f"{ctx}: non-integer float {v!r}")
        return int(round(v))
    if isinstance(v, str):
        s = v.strip()
        if s != v: issues.append(f"{ctx}: whitespace around {v!r}")
        if re.fullmatch(r"[+-]?\d+", s): return int(s)
        if re.fullmatch(r"[+-]?\d+\.0*", s): return int(float(s))
        issues.append(f"{ctx}: unparseable {v!r}"); return None
    issues.append(f"{ctx}: unexpected type {type(v).__name__}"); return None

def _to_date(v, issues, ctx):
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date): return v
    if isinstance(v, str):
        s = v.strip()
        m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
        if m:
            d, mo, yv = map(int, m.groups())
            try: return datetime.date(yv, mo, d)
            except ValueError:
                issues.append(f"{ctx}: invalid dd/mm/yyyy date {v!r}"); return None
        m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2}).*", s)
        if m: return datetime.date(*map(int, m.groups()))
        issues.append(f"{ctx}: unparseable date {v!r}"); return None
    if isinstance(v, (int, float)):
        issues.append(f"{ctx}: numeric date serial {v!r}")
        return (datetime.date(1899, 12, 30) + datetime.timedelta(days=int(v)))
    issues.append(f"{ctx}: missing date"); return None

def load_segments(path):
    segs = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            segs.append(dict(segment=r["segment"].strip(),
                             start=datetime.date.fromisoformat(r["start_date"].strip()),
                             end=datetime.date.fromisoformat(r["end_date"].strip()),
                             N_A=int(r["N_A"]), K=int(r["K"]),
                             separation=r["separation"].strip()))
    return segs

def load_data(xlsx_path, seg_path, verbose=True):
    issues = []
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    ws = wb["Sheet1"] if "Sheet1" in wb.sheetnames else wb[wb.sheetnames[0]]
    rows = list(ws.iter_rows(values_only=True))
    header = rows[0]
    recs = []
    type_counts = {}
    for i, r in enumerate(rows[1:], start=2):
        r = list(r) + [None] * max(0, 9 - len(r))
        if all(v is None for v in r): continue
        extra = [v for v in r[9:] if v is not None]
        if extra: issues.append(f"row {i}: non-empty trailing cells {extra!r}")
        key = tuple(type(v).__name__ for v in r[:9])
        type_counts[key] = type_counts.get(key, 0) + 1
        rid = _to_int(r[0], issues, f"row {i} id")
        d = _to_date(r[1], issues, f"row {i} date")
        vals = [_to_int(r[j], issues, f"row {i} col{j}") for j in range(2, 9)]
        recs.append(dict(excel_row=i, id=rid, date=d, Q=vals[0], W=vals[1], E=vals[2],
                         R=vals[3], T=vals[4], y=vals[5], Abc=vals[6],
                         date_was_str=isinstance(r[1], str), vals_str=sum(isinstance(r[j], str) for j in range(2, 9))))
    df = pd.DataFrame(recs)
    segs = load_segments(seg_path)
    seglab, segNA, segK = [], [], []
    for d in df["date"]:
        hit = [s for s in segs if d is not None and s["start"] <= d <= s["end"]]
        if len(hit) > 1: issues.append(f"date {d} in multiple segments {[s['segment'] for s in hit]}")
        if hit:
            seglab.append(hit[0]["segment"]); segNA.append(hit[0]["N_A"]); segK.append(hit[0]["K"])
        else:
            seglab.append(None); segNA.append(None); segK.append(None)
            issues.append(f"date {d}: no segment")
    df["segment"] = seglab; df["N_A"] = segNA; df["K"] = segK
    # chronology / id checks
    if df["id"].duplicated().any(): issues.append(f"duplicate ids: {int(df['id'].duplicated().sum())}")
    if df["date"].duplicated().any():
        issues.append(f"duplicate dates: {int(df['date'].duplicated().sum())} rows share a date with another row")
    s = df.sort_values("id")
    dd = list(s["date"])
    ii = list(s["id"])
    bad = [(ii[j], dd[j], ii[j + 1], dd[j + 1]) for j in range(len(dd) - 1) if not (dd[j] < dd[j + 1])]
    for b in bad: issues.append(f"date not strictly increasing with id: id {b[0]} date {b[1]} -> id {b[2]} date {b[3]}")
    gaps = [(ii[j], ii[j + 1]) for j in range(len(ii) - 1) if ii[j + 1] != ii[j] + 1]
    if gaps: issues.append(f"id sequence not contiguous: {len(gaps)} jumps, e.g. {gaps[:10]} (id min {min(ii)}, max {max(ii)}, n {len(ii)})")
    if verbose:
        print("=== PARSING REPORT ===")
        print("header:", header)
        print("cell type patterns (id,date,Q,W,E,R,T,y,Abc):")
        for k, v in type_counts.items(): print("   ", k, v)
        print("rows parsed:", len(df))
        print("parsing issues:", len(issues))
        for m in issues[:50]: print("   ", m)
        if len(issues) > 50: print("    ... (%d more)" % (len(issues) - 50))
        print("======================")
    return df, segs, issues

def chrono(df):
    return df.sort_values(["date", "id"]).reset_index(drop=True)

def seg_rows(df, name):
    return chrono(df[df["segment"] == name])

def window_w328(df):
    return df[(df["id"] >= 3649) & (df["id"] <= 3976)]

def rank_x(x):
    return sum(comb(int(x[k]) - 1, k + 1) for k in range(6))

def z_of(x, abc, K):
    return K * rank_x(x) + (int(abc) - 1)

def unrank(z, K):
    abc = z % K + 1
    rem = z // K
    xs = [0] * 6
    for k in range(6, 0, -1):
        c = k - 1
        while comb(c + 1, k) <= rem: c += 1
        xs[k - 1] = c + 1
        rem -= comb(c, k)
    return xs, abc

# vectorised versions
def rank_np(X):
    X = np.asarray(X, dtype=np.int64)
    out = np.zeros(X.shape[0], dtype=np.int64)
    for k in range(6):
        tab = np.array([comb(c, k + 1) for c in range(0, 200)], dtype=np.int64)
        out += tab[X[:, k] - 1]
    return out

def unrank_np(R, maxc=200):
    R = np.asarray(R, dtype=np.int64).copy()
    X = np.zeros((R.shape[0], 6), dtype=np.int64)
    for k in range(6, 0, -1):
        tab = np.array([comb(c, k) for c in range(k - 1, maxc)], dtype=np.int64)
        idx = np.searchsorted(tab, R, side="right") - 1
        c = k - 1 + idx
        X[:, k - 1] = c + 1
        R -= tab[idx]
    return X

A_GAP = np.array([[1, 0, 0, 0, 0, 0],
                  [-1, 1, 0, 0, 0, 0],
                  [0, -1, 1, 0, 0, 0],
                  [0, 0, -1, 1, 0, 0],
                  [0, 0, 0, -1, 1, 0],
                  [0, 0, 0, 0, -1, 1],
                  [0, 0, 0, 0, 0, -1]], dtype=np.int64)
B_GAP = np.array([-1, 0, 0, 0, 0, 0, 37], dtype=np.int64)
B_SLACK = np.array([-1, -1, -1, -1, -1, -1, 37], dtype=np.int64)

def G_np(X): return np.asarray(X, dtype=np.int64) @ A_GAP.T + B_GAP
def S_np(X): return np.asarray(X, dtype=np.int64) @ A_GAP.T + B_SLACK

def enum_delta(N=37):
    it = itertools.chain.from_iterable(itertools.combinations(range(1, N + 1), 6))
    arr = np.fromiter(it, dtype=np.int8, count=comb(N, 6) * 6).reshape(-1, 6)
    return arr

def in_delta_np(X, N=37):
    X = np.asarray(X, dtype=np.int64)
    ok = (X[:, 0] >= 1) & (X[:, 5] <= N)
    for k in range(5): ok &= X[:, k] < X[:, k + 1]
    return ok

def fmt(v):
    if isinstance(v, (float, np.floating)):
        return "%.15g" % v
    return str(v)

def get_args():
    if len(sys.argv) < 3:
        print("usage: script.py data/jspreadsheet.xlsx data/segments.csv"); sys.exit(2)
    return sys.argv[1], sys.argv[2]
# ---------------- end common ----------------

def interval_elems(x, y):
    rngs = [range(x[k], y[k] + 1) for k in range(6)]
    out = [w for w in itertools.product(*rngs) if all(w[k] < w[k + 1] for k in range(5))]
    return out

def mobius(x, y):
    el = interval_elems(x, y)
    el.sort(key=lambda w: (sum(w), w))
    E = np.array(el, dtype=np.int64)
    m = len(el)
    leq = (E[:, None, :] <= E[None, :, :]).all(2)  # leq[i,j]: el_i <= el_j
    mu = np.zeros(m, dtype=np.int64)
    mu[0] = 1  # el[0] == x
    for j in range(1, m):
        mask = leq[:j, j]
        mu[j] = -int(mu[:j][mask].sum())
    yi = el.index(tuple(y))
    return int(mu[yi]), m

def main():
    xl, sp = get_args()
    df, segs, issues = load_data(xl, sp, verbose=False)
    s = seg_rows(df, "S11")
    X = s[COLS6].to_numpy(dtype=np.int64)
    print("T17 -- lattice (Delta, componentwise <=)")
    n = len(X); fails_m = 0; fails_j = 0; pairs = 0
    for i in range(n):
        Mn = np.minimum(X[i], X[i:]); Mx = np.maximum(X[i], X[i:])
        fails_m += int((~in_delta_np(Mn)).sum()); fails_j += int((~in_delta_np(Mx)).sum()); pairs += len(Mn)
    print(f"(a) S11 all pairs (i<=j incl. i=j): pairs={pairs}, meet not in Delta={fails_m}, join not in Delta={fails_j}")
    D = enum_delta(37).astype(np.int64)
    rng = np.random.default_rng(12345)
    i1 = rng.integers(0, len(D), 10 ** 6); i2 = rng.integers(0, len(D), 10 ** 6)
    Mn = np.minimum(D[i1], D[i2]); Mx = np.maximum(D[i1], D[i2])
    print(f"(b) 10^6 random pairs (seed 12345): meet not in Delta={int((~in_delta_np(Mn)).sum())}, join not in Delta={int((~in_delta_np(Mx)).sum())}")
    r = (D - np.arange(1, 7)).sum(1)
    print("r(x)=sum(x_k-k): min =", r.min(), " max =", r.max())
    bot = D[np.argmin(r)]; top = D[np.argmax(r)]
    print("bottom =", bot.tolist(), " colex rank =", rank_x(bot), "; top =", top.tolist(), " colex rank =", rank_x(top))
    print("elements attaining min r:", int((r == r.min()).sum()), "; max r:", int((r == r.max()).sum()))
    bases = [(1, 2, 3, 4, 5, 6), (5, 6, 7, 8, 9, 10), (3, 4, 10, 11, 20, 21), (1, 4, 7, 10, 13, 16), (2, 17, 19, 21, 26, 31),
             (10, 11, 12, 20, 25, 30), (30, 31, 32, 33, 34, 35)]
    tested = 0; dis = []; sizes_ok = [0, 0]; sizes_bad = [0, 0]
    for x in bases:
        for d in itertools.product((0, 1, 2), repeat=6):
            y = tuple(x[k] + d[k] for k in range(6))
            if not (y[5] <= 37 and all(y[k] < y[k + 1] for k in range(5))): continue
            mu, size = mobius(x, y)
            claim = (-1) ** sum(d) if all(v in (0, 1) for v in d) else 0
            tested += 1
            if mu != claim: dis.append((x, y, mu, claim))
            prod = 1
            for k in range(6): prod *= (y[k] - x[k] + 1)
            cond = all(x[k + 1] > y[k] for k in range(5))
            g = sizes_ok if cond else sizes_bad
            if size == prod: g[0] += 1
            else: g[1] += 1
    print("bases:", bases)
    print("Mobius intervals tested =", tested, "; disagreements with claimed formula =", len(dis))
    for e in dis[:10]: print("   x=%s y=%s mu(recursion)=%d mu(claim)=%d" % e)
    print("interval size |[x,y]| vs prod(y_k-x_k+1):")
    print("   group x_{k+1} > y_k for all k: agree =", sizes_ok[0], " disagree =", sizes_ok[1])
    print("   group condition fails:          agree =", sizes_bad[0], " disagree =", sizes_bad[1])

if __name__ == "__main__":
    main()
