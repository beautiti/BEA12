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
    print("T12 -- rank/z bijection")
    nonincr = 0; maxez = 0; maxer = 0; maxea = 0; maxex_given = 0; maxex_sorted = 0; errs = 0
    examples = []
    for _, r in df.iterrows():
        x = [int(r[c]) for c in COLS6]; a = int(r["Abc"]); K = int(r["K"])
        if not all(x[i] < x[i + 1] for i in range(5)): nonincr += 1
        rk = rank_x(x); z = K * rk + (a - 1)
        xd, ad = unrank(z, K)
        rd = z // K
        z2 = K * rank_x(xd) + (ad - 1)
        ez = abs(z2 - z); er = abs(rank_x(xd) - rk); ea = abs(ad - a)
        exg = max(abs(p - q) for p, q in zip(xd, x)); exs = max(abs(p - q) for p, q in zip(xd, sorted(x)))
        maxez = max(maxez, ez); maxer = max(maxer, er); maxea = max(maxea, ea)
        maxex_given = max(maxex_given, exg); maxex_sorted = max(maxex_sorted, exs)
        if ez or er or ea or exg:
            errs += 1
            if len(examples) < 20: examples.append((r["segment"], str(r["date"]), x, a, K, z, xd, ad))
    print("rows =", len(df))
    print("rows not strictly increasing as given =", nonincr)
    print("max |z(decode(z)) - z| =", maxez)
    print("max |rank error| =", maxer)
    print("max |Abc error| =", maxea)
    print("max |x error| vs row as given =", maxex_given)
    print("max |x error| vs row sorted =", maxex_sorted)
    print("rows with any error =", errs)
    for e in examples: print("   example:", e)
    s = seg_rows(df, "S11")
    zs = [z_of([int(v) for v in row[COLS6]], int(row["Abc"]), 7) for _, row in s.iterrows()]
    print("S11: n =", len(zs), " distinct z =", len(set(zs)))
    tot = 7 * comb(37, 6)
    Z = np.arange(tot, dtype=np.int64)
    Ad = Z % 7 + 1; R = Z // 7
    Xd = unrank_np(R, maxc=37)
    ind = in_delta_np(Xd, 37)
    Z2 = 7 * rank_np(Xd) + (Ad - 1)
    print("full D of S11: |D| =", tot, "; decode->encode mismatches =", int((Z2 != Z).sum()),
          "; decoded x outside Delta =", int((~ind).sum()), "; decoded Abc outside 1..7 =", int(((Ad < 1) | (Ad > 7)).sum()))

if __name__ == "__main__":
    main()
