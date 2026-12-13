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
    print("T06 -- filters over all of D (full enumeration)")
    D = enum_delta(37).astype(np.int16)
    nD = len(D); K = 7; tot = nD * K
    print("|Delta| =", nD, " |D| =", tot)
    Q, W, E, R, T, Y = [D[:, k] for k in range(6)]
    sm = D.sum(1, dtype=np.int64)
    e4 = Q <= 23; e5 = Y >= 11; e6 = ((T - Q) > 4) & ((Y - W) > 4); e7 = (sm >= 41) & (sm <= 182)
    e2c = 0; e3pb = 0; e3pa = 0; e3r = 0
    dis_b = 0; dis_a = 0
    deff = {"R>=Abc": 0, "pos-before": 0, "pos-after": 0}
    x4567 = e4 & e5 & e6 & e7
    for a in range(1, K + 1):
        e2 = (R != a) & (T != a) & (Y != a)
        pb = (1 + (D < a).sum(1)) <= 4
        pa = (1 + (D <= a).sum(1)) <= 4
        r = R >= a
        e2c += int(e2.sum()); e3pb += int(pb.sum()); e3pa += int(pa.sum()); e3r += int(r.sum())
        dis_b += int((pb != r).sum()); dis_a += int((pa != r).sum())
        deff["R>=Abc"] += int((e2 & r & x4567).sum())
        deff["pos-before"] += int((e2 & pb & x4567).sum())
        deff["pos-after"] += int((e2 & pa & x4567).sum())
    def rep(name, p, total):
        print(f"{name}: pass={p} reject={total - p} pass%={100.0 * p / total:.6f} reject%={100.0 * (total - p) / total:.6f}  (over {total})")
    rep("E2 (over D)", e2c, tot)
    rep("E3 pos-before (over D)", e3pb, tot)
    rep("E3 pos-after (over D)", e3pa, tot)
    rep("E3 R>=Abc (over D)", e3r, tot)
    for nm, e in [("E4", e4), ("E5", e5), ("E6", e6), ("E7", e7)]:
        rep(nm + " (over Delta)", int(e.sum()), nD)
        rep(nm + " (over D, x7)", int(e.sum()) * K, tot)
    de = int(x4567.sum())
    print("|Delta_eff| (E4&E5&E6&E7) =", de)
    for k, v in deff.items(): print(f"|D_eff| (E2..E7, E3 as {k}) =", v)
    n11 = None
    # n_S11 computed from data if available
    if len(sys.argv) >= 3:
        df, segs, issues = load_data(sys.argv[1], sys.argv[2], verbose=False)
        n11 = int((df["segment"] == "S11").sum())
    print("n_S11 =", n11)
    print(f"n_S11/|D| = {n11 / tot:.10f} = {100 * n11 / tot:.10f} %")
    for k, v in deff.items():
        print(f"n_S11/|D_eff| (E3 as {k}) = {n11 / v:.10f} = {100 * n11 / v:.10f} %")
    print("E3 pos-form vs R>=Abc disagreements over D: tie-before =", dis_b, " tie-after =", dis_a)
    G = G_np(D); S = S_np(D)
    print("sum(G)==36 failures over Delta =", int((G.sum(1) != 36).sum()))
    print("sum(S)==31 failures over Delta =", int((S.sum(1) != 31).sum()))

if __name__ == "__main__":
    main()
