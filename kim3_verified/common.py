"""kim3_verified/common.py - shared exact tools for the kim3_verified checks.

Standard (copied from 2_verify_certificate.py, branch claude/s1-s11-full-recovery-verification-kfc7lq, f5a3fca):
  * every property is a named check  ok(tag, cond, msg) ; a FAIL stops the run (exit status 1);
  * no floating point in any decision: Python int / Fraction, fraction-free Bareiss, numpy integer dtypes only;
  * external exact engines: lrs, cddlib (GMP, pycddlib cdd.gmp), Normaliz;
  * sha256 of every input is printed;
  * a claim that has no check is printed as OPEN and is never stated as a fact.
The original files (kim3/theta.py, kim3/xhat.py, 4_time_layer_v6.*) are not modified; copies are in inputs/.
"""
import datetime
import hashlib
import json
import math
import os
import sys
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                                   # repository root (R1/data/jspreadsheet.xlsx)
INP = os.path.join(HERE, "inputs")
N_A, K_C, KCH = 37, 7, 6                                       # regime S11: values 1..37, C in 1..7, 6-set x
WD = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]          # phi = t mod 7 (proleptic ordinal), Sun = 0

# ------------------------------------------------------------------ reporting
class Report:
    def __init__(self, path):
        self.f = open(path, "w"); self.n = {"PASS": 0, "OPEN": 0, "SKIPPED": 0, "INFO": 0}

    def line(self, s):
        print(s, file=self.f); self.f.flush()

    def ok(self, tag, cond, msg):
        self.line("[%s] %s %s" % (tag, "PASS" if cond else "FAIL", msg))
        if not cond:
            self.f.close(); sys.exit(1)
        self.n["PASS"] += 1

    def open_(self, tag, msg):                                 # a claim with no check: never stated as a fact
        self.line("[%s] OPEN %s" % (tag, msg)); self.n["OPEN"] += 1

    def skipped(self, tag, msg):
        self.line("[%s] SKIPPED %s" % (tag, msg)); self.n["SKIPPED"] += 1

    def info(self, tag, msg):
        self.line("[%s] INFO %s" % (tag, msg)); self.n["INFO"] += 1

    def section(self, title):
        self.line("\n================ %s ================" % title)


def sha256_file(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def inp(name):
    return os.path.join(INP, name)

# ------------------------------------------------------------------ exact linear algebra
def irank(rows):
    """exact rank of an integer matrix (fraction-free Bareiss)."""
    M = [list(map(int, r)) for r in rows]
    if not M:
        return 0
    rk, prev, nc = 0, 1, len(M[0])
    for c in range(nc):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(rk + 1, len(M)):
            M[i] = [(M[rk][c] * M[i][j] - M[i][c] * M[rk][j]) // prev for j in range(nc)]
        prev = M[rk][c]; rk += 1
    return rk


def idet(rows):
    """exact integer determinant (Bareiss)."""
    M = [list(map(int, r)) for r in rows]; n = len(M); sign, prev = 1, 1
    for c in range(n - 1):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None:
            return 0
        if p != c:
            M[c], M[p] = M[p], M[c]; sign = -sign
        for i in range(c + 1, n):
            for j in range(c + 1, n):
                M[i][j] = (M[c][c] * M[i][j] - M[i][c] * M[c][j]) // prev
        prev = M[c][c]
    return sign * M[n - 1][n - 1]


def dot(a, m):
    return sum(x * y for x, y in zip(a, m))


def prim(v):
    """primitive integer vector on the ray of a rational vector."""
    den = math.lcm(*[Fr(x).denominator for x in v]); w = [int(Fr(x) * den) for x in v]; g = math.gcd(*w)
    return tuple(x // g for x in w) if g else tuple(w)

# ------------------------------------------------------------------ S (Corollary 2.1) and Phi
def inS(m):
    """m in Z^8 on 36*Delta_7 lies in S = Phi(D) iff (i) m0 <= 6 ; (ii) at most one of m1..m6 is 0 ;
    (iii) for k in 1..6 with m_k = 0: m0 + ... + m_(k-1) <= 6.  (certificate state_set_definition)"""
    if m[0] > 6:
        return False
    z = [k for k in range(1, 7) if m[k] == 0]
    return len(z) <= 1 and (not z or sum(m[:z[0]]) <= 6)


def phi_m(x, C):
    """Phi: (x, C) -> m in Z^8 ; y = sorted(x + [C]) ; m0 = y1-1, m_k = y_(k+1)-y_k, m7 = 37-y7. numpy, rows."""
    y = np.sort(np.hstack([x, C[:, None]]), axis=1)
    return np.hstack([y[:, :1] - 1, np.diff(y, axis=1), N_A - y[:, 6:7]])

# ------------------------------------------------------------------ colex rank (index of D)
def _cols():
    return [np.array([math.comb(n, i) for n in range(N_A + 1)], dtype=np.int64) for i in range(KCH + 1)]
COLS = _cols()


def unrank_vec(r):
    r = r.astype(np.int64).copy(); x = np.empty((len(r), KCH), dtype=np.int64)
    for i in range(KCH, 0, -1):
        c = np.searchsorted(COLS[i], r, side="right") - 1
        x[:, i - 1] = c + 1; r -= COLS[i][c]
    assert (r == 0).all()
    return x


def rank_vec(x):
    out = np.zeros(len(x), dtype=np.int64)
    for i in range(KCH):
        out += COLS[i + 1][x[:, i] - 1]
    return out

# ------------------------------------------------------------------ certificate
def load_cert():
    c = json.load(open(inp("certificate_convS_v2_run2.json")))
    V = [tuple(v) for v in c["vertices"]]
    H = [(tuple(h["a"]), h["b"]) for h in c["inequalities_a_dot_m_le_b"]]
    E = [tuple(e) for e in c["edges"]]; TRI = [tuple(s) for s in c["triangulation_simplices"]]
    return c, V, H, E, TRI


def h7(H):
    """canonical projection to (m0..m6): a'_k = a_k - a_7, b' = b - 36 a_7 (certificate canonical_projection)."""
    return [(tuple(a[k] - a[7] for k in range(7)), b - 36 * a[7]) for a, b in H]

# ------------------------------------------------------------------ data: the observed S11 path
def load_xlsx_S11(cfg_section_1):
    """exactly as 4_time_layer_v6.py section 1: sorted records, contiguous block from regime_first_date to end."""
    import openpyxl
    path = os.path.join(ROOT, cfg_section_1["data_path"])
    def as_date(v):
        return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
    rows = [r for r in list(openpyxl.load_workbook(path, read_only=True).active.iter_rows(values_only=True))[1:] if r[2] is not None]
    recs = sorted((as_date(r[1]), [int(r[q]) for q in range(2, 8)], int(r[8])) for r in rows)
    d0 = datetime.date.fromisoformat(cfg_section_1["observations"]["regime_first_date"])
    i0 = next(i for i, r in enumerate(recs) if r[0] == d0)
    return path, recs[i0:]


def load_csv_S11():
    """kim3/data.py logic (copy at inputs/stage2_colex_formal.csv): segment S11, x sorted, C = Abc."""
    import csv
    out = []
    with open(inp("stage2_colex_formal.csv"), newline="") as fh:
        for row in csv.DictReader(fh):
            if row["segment"] != "S11":
                continue
            raw = tuple(int(row[c]) for c in ["Q", "W", "E", "R", "T", "y"])
            out.append((row["date"], int(row["id"]), tuple(sorted(raw)), int(row["Abc"]), raw, int(row["N_A"]), int(row["K"])))
    return out
