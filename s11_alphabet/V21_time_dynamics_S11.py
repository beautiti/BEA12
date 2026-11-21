# V21: the time component (d, phi, h) of the 36*Delta_7 system, population S11 only (decision D4):
#   segment == 'S11' in R1/data/stage2_colex_formal.csv. Consecutive S11 records on the day clock (D3).
#   d = days since Tuesday 2011-03-01 ; phi = d mod 7 (Tue = 0) ; h = days since the previous S11 record (undefined for the first).
#   Section 1 checks DEFINITIONAL IDENTITIES of this encoding; they are not laws of the data (they hold for any dates).
#   Sections 2-5 are exact counts on the observed dates. No model, no shuffling, no probability statement.
import csv, datetime, collections
from fractions import Fraction
import openpyxl
SRC_CSV, SRC_XLSX = "R1/data/stage2_colex_formal.csv", "R1/data/jspreadsheet.xlsx"
with open(SRC_CSV, newline="") as fh:
    rows = list(csv.DictReader(fh))
for col in ("date", "segment"):
    if col not in rows[0]: raise SystemExit("missing column %r in %s: the run stops" % (col, SRC_CSV))
S11 = sorted(datetime.date.fromisoformat(r["date"]) for r in rows if r["segment"] == "S11")
if not (len(S11) == len(set(S11)) == 1749): raise SystemExit("S11 must hold 1,749 distinct dates: the run stops")
def as_date(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
wb = openpyxl.load_workbook(SRC_XLSX, read_only=True)
FULL = sorted(as_date(r[1]) for r in list(wb.active.iter_rows(values_only=True))[1:]); wb.close()
T0 = datetime.date(2011, 3, 1); W = "Tue Wed Thu Fri Sat Sun Mon".split()
P = [dict(d=(t - T0).days, phi=(t - T0).days % 7, h=(t - S11[i - 1]).days if i else None, date=t) for i, t in enumerate(S11)]
T = list(zip(P, P[1:]))
TB = [(a, b) for a, b in T if a["h"] is not None]
print("S11 %d records (%s .. %s) ; consecutive pairs %d ; pairs whose first record has h defined %d" % (len(P), S11[0], S11[-1], len(T), len(TB)))
print("0. data check: every S11 date is in %s: %s ; records of %s inside the S11 date range that are not in S11: %d"
      % (SRC_XLSX, set(S11) <= set(FULL), SRC_XLSX, sum(1 for t in FULL if S11[0] <= t <= S11[-1] and t not in set(S11))))
print("\n1. DEFINITIONAL IDENTITIES (encoding check, not a law): d+ = d + h+ : %d/%d ; phi+ = phi + h+ (mod 7) : %d/%d"
      % (sum(b["d"] == a["d"] + b["h"] for a, b in T), len(T), sum(b["phi"] == (a["phi"] + b["h"]) % 7 for a, b in T), len(T)))
print("\n2. GAPS h+ >= 7 and the number of records of the full file strictly inside each gap")
for a, b in T:
    if b["h"] >= 7: print("   %s -> %s : h+ = %d ; full-file records inside: %d" % (a["date"], b["date"], b["h"], sum(1 for t in FULL if a["date"] < t < b["date"])))
print("\n3. RECORDS PER WEEKDAY:", {W[k]: v for k, v in sorted(collections.Counter(p["phi"] for p in P).items())})
print("\n4. CONSECUTIVE WEEKDAY PAIRS (phi, phi+) with h+ (count)")
for (u, w, h), v in sorted(collections.Counter((a["phi"], b["phi"], b["h"]) for a, b in T).items(), key=lambda t: (-t[1], t[0])): print("   %s -> %s, h+ = %-2d : %d" % (W[u], W[w], h, v))
print("\n5. IS h+ A FUNCTION OF THE CURRENT TIME STATE?")
for name, key in (("phi", lambda a: a["phi"]), ("(phi, h)", lambda a: (a["phi"], a["h"]))):
    g = collections.defaultdict(collections.Counter)
    for a, b in TB: g[key(a)][b["h"]] += 1
    det = [k for k in g if len(g[k]) == 1]
    print("   by %-8s states %d ; states with a single h+ %d (carrying %d of %d pairs) -> h+ is a function of %s: %s"
          % (name, len(g), len(det), sum(sum(g[k].values()) for k in det), len(TB), name, len(det) == len(g)))
print("\n6. exact mean of h+ over the %d pairs: %s days" % (len(T), Fraction(sum(b["h"] for a, b in T), len(T))))
