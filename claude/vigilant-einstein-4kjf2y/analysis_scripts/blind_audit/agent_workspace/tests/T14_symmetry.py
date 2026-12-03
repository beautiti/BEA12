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

def main():
    xl, sp = get_args()
    print("T14 -- symmetry")
    J = np.fliplr(np.eye(6, dtype=np.int64)); J7 = np.fliplr(np.eye(7, dtype=np.int64))
    print("J_rev =\n", J); print("J_rev_7 =\n", J7)
    D = enum_delta(37).astype(np.int64)
    mu = lambda X: -(X @ J.T) + 38
    M = mu(D)
    print("mu_x maps into Delta: failures =", int((~in_delta_np(M)).sum()))
    print("mu_x involution: failures =", int((mu(M) != D).any(1).sum()))
    print("G(mu_x x) == J7 G(x): failures =", int((G_np(M) != G_np(D) @ J7.T).any(1).sum()))
    print("S(mu_x x) == J7 S(x): failures =", int((S_np(M) != S_np(D) @ J7.T).any(1).sum()))
    muK = lambda a: 8 - a
    print("mu_K involution on {1..7}: failures =", sum(1 for a in range(1, 8) if muK(muK(a)) != a),
          "; maps into {1..7}: failures =", sum(1 for a in range(1, 8) if not 1 <= muK(a) <= 7))
    # commute on D: (mu_x x mu_K) componentwise; check composition order
    comm_fail = 0
    for a in range(1, 8):
        # f1 = (mu_x then mu_K), f2 = (mu_K then mu_x)
        x1 = mu(D); a1 = muK(a)
        x2 = mu(D); a2 = muK(a)
        comm_fail += int(((x1 != x2).any(1) | (a1 != a2)).sum())
    print("mu_x and mu_K commute on D: failures =", comm_fail)
    # group generated: elements as maps on D, identified by action on all of D
    Rk = rank_np(D)
    def act(g, a):
        X = D; aa = np.full(len(D), a)
        if g[0]: X = mu(X)
        if g[1]: aa = muK(aa)
        return 7 * rank_np(X) + aa - 1
    cands = [(0, 0), (1, 0), (0, 1), (1, 1)]
    sig = {}
    for g in cands:
        v = np.concatenate([act(g, a) for a in range(1, 8)])
        sig[g] = v
    distinct = []
    for g in cands:
        if not any(np.array_equal(sig[g], sig[h]) for h in distinct): distinct.append(g)
    names = {(0, 0): "id", (1, 0): "mu_x", (0, 1): "mu_K", (1, 1): "mu_x*mu_K"}
    print("group generated by mu_x, mu_K (closure over products, elements distinct as maps on D): order =", len(distinct))
    def mult(g, h): return ((g[0] + h[0]) % 2, (g[1] + h[1]) % 2)
    # verify mult via action: composing maps
    print("multiplication table:")
    print("        " + "  ".join(f"{names[h]:>10}" for h in distinct))
    for g in distinct:
        print(f"{names[g]:>8}" + "  ".join(f"{names[mult(g, h)]:>10}" for h in distinct))
    # verify composition by action
    fails = 0
    base = np.concatenate([7 * Rk + a - 1 for a in range(1, 8)])
    for g in distinct:
        for h in distinct:
            # apply h then g on all D
            Xh = mu(D) if h[0] else D
            Xg = mu(Xh) if g[0] else Xh
            for a in range(1, 8):
                ah = muK(a) if h[1] else a
                ag = muK(ah) if g[1] else ah
                lhs = 7 * rank_np(Xg) + ag - 1
                gh = mult(g, h)
                rhs = act(gh, a)
                fails += int((lhs != rhs).sum())
    print("composition check failures =", fails)
    orders = {}
    for g in distinct:
        k = 1; cur = g
        while cur != (0, 0): cur = mult(cur, g); k += 1
        orders[names[g]] = k
    print("element orders:", orders)
    iso = "Z2 x Z2 (Klein four-group)" if len(distinct) == 4 and all(v <= 2 for v in orders.values()) else ("Z4" if len(distinct) == 4 else f"order {len(distinct)}")
    print("isomorphism type:", iso)
    holds = int((rank_np(M) == 2324783 - Rk).sum())
    print("dual-rank claim rank(mu_x(x)) == 2324783 - rank(x): holds for", holds, "of", len(D), "; fails for", len(D) - holds)
    df, segs, issues = load_data(xl, sp, verbose=False)
    s = seg_rows(df, "S11")
    X = s[COLS6].to_numpy(dtype=np.int64)
    MX = mu(X)
    ok = in_delta_np(MX) & (G_np(MX).sum(1) == 36) & (S_np(MX).sum(1) == 31)
    print("S11 n =", len(X), "; rows with mu_x image in Delta & sumG=36 & sumS=31 =", int(ok.sum()))
    X39 = 39 - X
    print("S11 rows with 39-x in [1,37] for all coordinates =", int(((X39 >= 1) & (X39 <= 37)).all(1).sum()))
    v = np.array([2, 17, 19, 21, 26, 31])
    print("38 - x on", v.tolist(), "->", sorted((38 - v).tolist()))
    print("39 - x on", v.tolist(), "->", sorted((39 - v).tolist()))

if __name__ == "__main__":
    main()
