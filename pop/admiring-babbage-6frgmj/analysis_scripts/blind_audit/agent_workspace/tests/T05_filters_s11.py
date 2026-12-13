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
    df, segs, issues = load_data(xl, sp)
    s = seg_rows(df, "S11")
    n = len(s)
    print("T05 -- filters on S11, n =", n)
    X = s[COLS6].to_numpy(dtype=np.int64)
    A = s["Abc"].to_numpy(dtype=np.int64)
    Q, W, E, R, T, Y = X.T
    G = G_np(X); S = S_np(X)
    inc = in_delta_np(X)
    phi = inc & (A >= 1) & (A <= 7) & (G.sum(1) == 36) & (S.sum(1) == 31)
    keys = [tuple(r) + (a,) for r, a in zip(X.tolist(), A.tolist())]
    from collections import Counter
    c = Counter(keys)
    seen = set(); repeat = np.zeros(n, bool)
    for i, k in enumerate(keys):
        if k in seen: repeat[i] = True
        seen.add(k)
    in_dup_group = np.array([c[k] > 1 for k in keys])
    e1 = ~repeat
    e2 = (A != R) & (A != T) & (A != Y)
    pos_before = 1 + (X < A[:, None]).sum(1)
    pos_after = 1 + (X <= A[:, None]).sum(1)
    e3_pb = pos_before <= 4
    e3_pa = pos_after <= 4
    e3_r = R >= A
    e4 = Q <= 23
    e5 = Y >= 11
    e6 = ((T - Q) > 4) & ((Y - W) > 4)
    sm = X.sum(1)
    e7 = (sm >= 41) & (sm <= 182)
    print("Phi_Axiomatic pass =", int(phi.sum()), " fail =", int((~phi).sum()))
    print("E1: distinct (x,Abc) keys =", len(c), "; duplicate groups (keys occurring >1) =", sum(1 for v in c.values() if v > 1),
          "; rows that are repeats (2nd+ occurrence) =", int(repeat.sum()), "; rows in any duplicate group =", int(in_dup_group.sum()))
    print("E1 pass (first occurrence kept) =", int(e1.sum()), "; E1 pass (rows not in any duplicate group) =", int((~in_dup_group).sum()))
    for k, v in c.items():
        if v > 1:
            dts = [str(s["date"][i]) for i in range(n) if keys[i] == k]
            print("   duplicate key", k, "count", v, "dates", dts)
    print("E2 pass =", int(e2.sum()), " fail =", int((~e2).sum()))
    print("E3 pos-form (tie: Abc before equal values) pass =", int(e3_pb.sum()), " fail =", int((~e3_pb).sum()))
    print("E3 pos-form (tie: Abc after equal values)  pass =", int(e3_pa.sum()), " fail =", int((~e3_pa).sum()))
    print("E3 R>=Abc form pass =", int(e3_r.sum()), " fail =", int((~e3_r).sum()))
    print("E3 disagreements pos(before) vs R>=Abc =", int((e3_pb != e3_r).sum()), "; pos(after) vs R>=Abc =", int((e3_pa != e3_r).sum()))
    print("E4 pass =", int(e4.sum()), " fail =", int((~e4).sum()))
    print("E5 pass =", int(e5.sum()), " fail =", int((~e5).sum()))
    print("E6 pass =", int(e6.sum()), " fail =", int((~e6).sum()))
    print("E7 pass =", int(e7.sum()), " fail =", int((~e7).sum()))
    base = phi & e2 & e4 & e5 & e6 & e7
    for lab3, e3 in [("R>=Abc", e3_r), ("pos-before", e3_pb), ("pos-after", e3_pa)]:
        for lab1, ee1 in [("first-occurrence", e1), ("no-dup-group", ~in_dup_group)]:
            print(f"Conjunction Phi & E1({lab1}) & E2 & E3({lab3}) & E4..E7 pass =", int((base & e3 & ee1).sum()))
    print("S11 rows with Q <= 24 =", int((Q <= 24).sum()))
    print("--- failing rows (any filter, any variant) ---")
    nfail = 0
    for i in range(n):
        f = []
        if not phi[i]: f.append("Phi")
        if repeat[i]: f.append("E1(repeat)")
        elif in_dup_group[i]: f.append("E1(dup-group-first)")
        if not e2[i]: f.append("E2")
        if not e3_pb[i]: f.append("E3pos-before")
        if not e3_pa[i]: f.append("E3pos-after")
        if not e3_r[i]: f.append("E3R>=Abc")
        if not e4[i]: f.append("E4")
        if not e5[i]: f.append("E5")
        if not e6[i]: f.append("E6")
        if not e7[i]: f.append("E7")
        if f:
            nfail += 1
            print(f"  idx {i} date {s['date'][i]} id {s['id'][i]} x={X[i].tolist()} Abc={A[i]} failed: {','.join(f)}")
    print("number of rows failing at least one filter/variant =", nfail)

if __name__ == "__main__":
    main()
