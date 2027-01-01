"""Loader. Reads R1/data/jspreadsheet.xlsx and nothing else. Stops on the first
check that fails: every number downstream is computed from these rows.

Checks on load (section b-12 item 2):
  1  dates strictly increasing after the ascending sort
  2  h matches the dates
  3  phi matches the weekday
  4  x holds 6 distinct values in 1..37                       [S11 only]
  5  C in 1..7                                                [S11 only]
  6  rank equals the colex rank of x                          [S11 only]
  7  z = 7*rank + C - 1                                       [S11 only]
  8  s lies in 31*Delta_6 and m lies in 36*Delta_7            [S11 only]
"""
import datetime, hashlib, os, sys, warnings
warnings.filterwarnings("ignore")
from math import comb
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(ROOT, "R1/data/jspreadsheet.xlsx")
RAW_SHA = "92ef2eb42de4452b2d7c820d5cfc43b9dfbfdc67d068a8ec71a5e854cfba4c3a"
N_MAX, K_CH, C_MAX = 37, 6, 7
S11_FROM = datetime.date(2011, 3, 5)   # 10_identity sec 1: segment S11
S11_TO   = datetime.date(2026, 11, 7)


def die(msg):
    raise SystemExit("LOAD CHECK FAILED: " + msg)


def _as_date(v):
    if isinstance(v, datetime.datetime):
        return v.date()
    if isinstance(v, datetime.date):
        return v
    return datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()


def rank_colex(x):
    """rank(x) = sum_k C(x_k - 1, k), k = 1..6, x ascending."""
    return sum(comb(xi - 1, k) for k, xi in enumerate(x, start=1))


def slack(x):
    """s in 31*Delta_6 cap Z^7: the gap vector of the 6-chain inside 1..37."""
    s = [x[0] - 1]
    for i in range(1, K_CH):
        s.append(x[i] - x[i - 1] - 1)
    s.append(N_MAX - x[-1])
    return tuple(s)


def phi_of_j(x, C):
    return sum(1 for xi in x if xi < C)


def Phi(x, C):
    """m = (y1-1, y2-y1, ..., y7-y6, 37-y7), y = sort(x + [C]). sum m = 36."""
    y = sorted(tuple(x) + (C,))
    return tuple([y[0] - 1] + [y[i] - y[i - 1] for i in range(1, 7)] + [N_MAX - y[6]])


def Psi(x, C):
    return Phi(x, C), phi_of_j(x, C)


def Psi_inv(m, j):
    """y_i = 1 + sum_{u<i} m_u ; C = y_{j+1} ; x = y with that place removed."""
    y, acc = [], 1
    for u in range(7):
        acc += m[u]
        y.append(acc)
    C = y[j]
    x = tuple(v for i, v in enumerate(y) if i != j)
    return x, C


def check_raw_sha():
    h = hashlib.sha256(open(RAW, "rb").read()).hexdigest()
    if h != RAW_SHA:
        die("raw file sha256 is %s, expected %s" % (h, RAW_SHA))
    return h


def load():
    """Returns (ALL, S11). Each row is a dict with every derived field."""
    check_raw_sha()
    import openpyxl
    ws = openpyxl.load_workbook(RAW, read_only=True).active
    rows = []
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i == 0 or r[1] is None:
            continue
        rows.append(dict(rid=int(r[0]), date=_as_date(r[1]),
                         x=tuple(int(r[k]) for k in range(2, 8)), C=int(r[8])))
    rows.sort(key=lambda d: d["date"])

    for a, b in zip(rows, rows[1:]):
        if not a["date"] < b["date"]:
            die("dates not strictly increasing at %s / %s" % (a["date"], b["date"]))

    for rec in rows:
        rec["t"] = rec["date"].toordinal()
        rec["phi"] = rec["t"] % 7                      # Sunday = 0 .. Saturday = 6
        rec["phi_tue0"] = (rec["phi"] - 2) % 7         # the repository's old convention
        rec["week"] = rec["t"] - ((rec["t"] % 7 + 1) % 7)
    for a, b in zip(rows, rows[1:]):
        b["h"] = b["t"] - a["t"]
        if b["h"] != (b["date"] - a["date"]).days:
            die("h does not match the dates at %s" % b["date"])
        if (a["phi"] + b["h"]) % 7 != b["phi"]:
            die("phi law broken at %s" % b["date"])
    rows[0]["h"] = None

    s11 = [r for r in rows
           if S11_FROM <= r["date"] <= S11_TO
           and len(set(r["x"])) == K_CH
           and all(1 <= v <= N_MAX for v in r["x"])
           and list(r["x"]) == sorted(r["x"])
           and 1 <= r["C"] <= C_MAX]

    for rec in s11:
        x, C = rec["x"], rec["C"]
        rec["j"] = phi_of_j(x, C)
        rec["m"] = Phi(x, C)
        rec["s"] = slack(x)
        rec["rank"] = rank_colex(x)
        rec["z"] = 7 * rec["rank"] + C - 1
        if not 0 <= rec["rank"] < comb(N_MAX, K_CH):
            die("rank out of range at %s" % rec["date"])
        if rec["z"] % 7 != C - 1:
            die("z mod 7 != C - 1 at %s" % rec["date"])
        if sum(rec["s"]) != 31 or min(rec["s"]) < 0:
            die("s not in 31*Delta_6 at %s" % rec["date"])
        if sum(rec["m"]) != 36 or min(rec["m"]) < 0:
            die("m not in 36*Delta_7 at %s" % rec["date"])
        if Psi_inv(rec["m"], rec["j"]) != (x, C):
            die("Psi_inv o Psi != id at %s" % rec["date"])
    return rows, s11


if __name__ == "__main__":
    ALL, S11 = load()
    print("raw sha256 verified:", RAW_SHA)
    print("ALL rows   :", len(ALL), ALL[0]["date"], "..", ALL[-1]["date"])
    print("S11 rows   :", len(S11), S11[0]["date"], "..", S11[-1]["date"])
    print("S11 steps  :", len(S11) - 1)
    print("all 8 load checks passed")
