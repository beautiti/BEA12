"""Shared helpers for the simplx investigation. Deterministic, standard library + numpy/pandas/openpyxl only.
Primary source: data/jspreadsheet.xlsx (raw: id, date, Q,W,E,R,T,y, Abc).
The csv data/stage2_colex_formal.csv is used ONLY for its 'segment' column (the regime labels under test).
"""
import hashlib, os, warnings
from math import comb
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
XLSX = os.path.join(DATA, "jspreadsheet.xlsx")
CSV = os.path.join(DATA, "stage2_colex_formal.csv")
COLS = ["Q", "W", "E", "R", "T", "y"]
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def load_raw():
    """Read the xlsx cell by cell. 4,539 date cells are text 'dd/mm/yyyy', 19 are Excel dates (format dd/mm/yyyy).
    Parsing is explicit (day first) because generic parsers swap day and month when day <= 12."""
    import datetime as dt
    import openpyxl
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        ws = openpyxl.load_workbook(XLSX, read_only=True).active
        rows = list(ws.iter_rows(values_only=True))
    recs = []
    for r in rows[1:]:
        v = r[1]
        if isinstance(v, str):
            dd, mm, yy = v.strip().split("/")
            v = dt.datetime(int(yy), int(mm), int(dd))
        recs.append([int(r[0]), v] + [int(t) for t in r[2:9]])
    x = pd.DataFrame(recs, columns=["id", "date"] + COLS + ["Abc"])
    x["date"] = pd.to_datetime(x["date"])
    x = x.sort_values("date").reset_index(drop=True)
    return x


def load():
    """Raw rows in chronological order + regime label from the csv (joined on id and date)."""
    x = load_raw()
    c = pd.read_csv(CSV, parse_dates=["date"])[["id", "date", "segment"]]
    m = x.merge(c, on=["id", "date"], how="left", validate="one_to_one")
    assert m["segment"].notna().all()
    A = np.sort(m[COLS].to_numpy(dtype=int), axis=1)  # the 6-set x (sorted; one raw row is unsorted, see 00)
    m[COLS] = A
    m["wd"] = m["date"].dt.dayofweek  # 0=Mon .. 6=Sun
    m["gap"] = m["date"].diff().dt.days
    return m


SEG_ORDER = ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10", "S11"]


def gaps_of(A, N):
    """x (sorted 6-set of [N]) -> s in Z>=0^7, s0=x1-1, s_i=x_{i+1}-x_i-1, s6=N-x6; sum = N-6."""
    A = np.asarray(A)
    s = np.empty((A.shape[0], 7), dtype=int)
    s[:, 0] = A[:, 0] - 1
    s[:, 1:6] = np.diff(A, axis=1) - 1
    s[:, 6] = N - A[:, 5]
    return s


def gaps7_of(B, N):
    """7-set (sorted) of [N] -> s in Z>=0^8, sum = N-7."""
    B = np.asarray(B)
    s = np.empty((B.shape[0], 8), dtype=int)
    s[:, 0] = B[:, 0] - 1
    s[:, 1:7] = np.diff(B, axis=1) - 1
    s[:, 7] = N - B[:, 6]
    return s


def next_prime_ge(n):
    def isp(m):
        return m >= 2 and all(m % q for q in range(2, int(m ** 0.5) + 1))
    m = n
    while not isp(m):
        m += 1
    return m


def out(*a):
    print(*a, flush=True)


# ---------- shared definitions for the q* scripts ----------
def arrays(d):
    A = d[COLS].to_numpy(int)
    c = d["Abc"].to_numpy(int)
    merge = (A == c[:, None]).any(1)
    return A, c, merge


def thetas(d):
    """theta_s = (N, K, mu): N = max x6, K = max Abc, mu = 1 iff some row has Abc in x (declared: observed maxima)."""
    A, c, merge = arrays(d)
    th = {}
    for s in SEG_ORDER:
        i = (d.segment == s).to_numpy()
        th[s] = (int(A[i, 5].max()), int(c[i].max()), int(merge[i].any()))
    return th


def inD_rows(A, c, merge, th):
    N, K, mu = th
    return (A[:, 0] >= 1) & (A[:, 5] <= N) & (c >= 1) & (c <= K) & (bool(mu) | ~merge)


def sizeD(N, K, mu):
    """|D(N,K,mu)|; mu=1: C(N,6)*K ; mu=0: sum over c<=K of C(N-[c<=N],6)."""
    if mu:
        return comb(N, 6) * K
    return sum(comb(N - (1 if cc <= N else 0), 6) for cc in range(1, K + 1))


def yn(b):
    return "כן" if b else "לא"
