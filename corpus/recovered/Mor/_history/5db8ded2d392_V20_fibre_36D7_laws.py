# V20: transition-law tests on the FIBRE 36*Delta_7 ONLY: fibre point (m, j), m in 36*Delta_7, j = position of C in y.
#   No base coordinate (phi, h, d) enters any vector. Population SYS (D1). Real transitions only (D3): consecutive in time, both in SYS.
#   Polynomial relations of degree <= 1 and <= 2 between (m0..m6, j) and (m0+..m6+, j+). Full rank mod a prime implies full rank over Q.
import warnings, datetime, itertools
warnings.filterwarnings("ignore")
import openpyxl
def as_date(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
raw = sorted((as_date(r[1]), [int(r[k]) for k in range(2, 8)], int(r[8])) for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:])
ALL = []
for d, x, c in raw:
    y = sorted(x + [c]); m = [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [37 - y[6]]
    ALL.append(dict(v=m[:7] + [y.index(c)], sys=max(x) <= 37 and c <= 7))
T = [(ALL[i]["v"], ALL[i + 1]["v"]) for i in range(len(ALL) - 1) if ALL[i]["sys"] and ALL[i + 1]["sys"]]
print("fibre point (m0..m6, j) [m7 = 36 - (m0+..+m6)] ; real transitions in SYS: %d" % len(T))
def rank_mod(M, p):
    M = [[a % p for a in r] for r in M]; r = 0
    for c in range(len(M[0])):
        q = next((i for i in range(r, len(M)) if M[i][c]), None)
        if q is None: continue
        M[r], M[q] = M[q], M[r]; inv = pow(M[r][c], p - 2, p); M[r] = [a * inv % p for a in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r
for deg in (1, 2):
    mons = [()] + [(i,) for i in range(16)] + ([t for t in itertools.combinations_with_replacement(range(16), 2)] if deg == 2 else [])
    rows = []
    for a, b in T:
        z = a + b; rows.append([__import__("math").prod(z[i] for i in t) for t in mons])
    rk = [rank_mod(rows, p) for p in (1000003, 998244353)]
    print("degree <= %d: monomials %d ; rank mod 1000003 = %d, mod 998244353 = %d -> polynomial relations: %s" % (deg, len(mons), rk[0], rk[1], "none" if max(rk) == len(mons) else "rank deficient by %d (to be resolved over Q)" % (len(mons) - max(rk))))
