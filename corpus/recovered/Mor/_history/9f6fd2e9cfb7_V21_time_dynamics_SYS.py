# V21: the dynamics of the TIME COMPONENT of the 36*Delta_7 system (population SYS, D1; real transitions only, D3).
#   Time state b = (phi, h): phi = d mod 7 (Tue = 0), h = days since the previous record in the file. Time step h+ = d+ - d.
#   Only time coordinates enter; m and j do not. Exact counts, no probability model.
import warnings, datetime, collections
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import openpyxl
def as_date(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
raw = sorted((as_date(r[1]), [int(r[k]) for k in range(2, 8)], int(r[8])) for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:])
T0 = datetime.date(2011, 3, 1); W = "Tue Wed Thu Fri Sat Sun Mon".split()
ALL = [dict(d=(d - T0).days, phi=(d - T0).days % 7, h=(d - raw[i - 1][0]).days if i else None, sys=max(x) <= 37 and c <= 7) for i, (d, x, c) in enumerate(raw)]
T = [(ALL[i], ALL[i + 1]) for i in range(len(ALL) - 1) if ALL[i]["sys"] and ALL[i + 1]["sys"]]
TB = [(a, b) for a, b in T if a["h"] is not None]
print("SYS %d ; real transitions %d ; with source time state (phi,h) defined %d" % (sum(p["sys"] for p in ALL), len(T), len(TB)))
print("\n1. EXACT UPDATE RULE OF THE CLOCK")
print("   d+ = d + h+ : %d/%d ; phi+ = phi + h+ (mod 7) : %d/%d ; h+ = (phi+ - phi) mod 7 when h+ < 7 : %d/%d"
      % (sum(b["d"] == a["d"] + b["h"] for a, b in T), len(T), sum(b["phi"] == (a["phi"] + b["h"]) % 7 for a, b in T), len(T),
         sum(b["h"] == (b["phi"] - a["phi"]) % 7 for a, b in T if b["h"] < 7), sum(b["h"] < 7 for a, b in T)))
print("\n2. TIME STATES OCCUPIED: weekday of the record")
print("  ", {W[k]: v for k, v in sorted(collections.Counter(a["phi"] for a, b in T).items())})
print("\n3. WEEKDAY TRANSITION phi -> phi+ (count)")
for (u, w), v in sorted(collections.Counter((a["phi"], b["phi"]) for a, b in T).items(), key=lambda t: -t[1]): print("   %s -> %s : %d" % (W[u], W[w], v))
print("\n4. IS THE NEXT TIME STEP h+ DETERMINED BY THE CURRENT TIME STATE?")
for name, key in (("phi", lambda a: a["phi"]), ("(phi, h)", lambda a: (a["phi"], a["h"]))):
    g = collections.defaultdict(collections.Counter)
    for a, b in TB: g[key(a)][b["h"]] += 1
    det = [k for k in g if len(g[k]) == 1]
    print("   by %-8s states %d ; states with a single h+ %d (carrying %d of %d transitions)" % (name, len(g), len(det), sum(sum(g[k].values()) for k in det), len(TB)))
    if name == "phi":
        for k in sorted(g): print("      %s : h+ counts %s" % (W[k], dict(sorted(g[k].items()))))
print("\n5. THE TWO-STATE CYCLE Tue -> Sat -> Tue (h+ = 4 then 3, period 7 days)")
cyc = sum(1 for a, b in T if (a["phi"], b["phi"], b["h"]) in {(0, 4, 4), (4, 0, 3)})
print("   transitions Tue->Sat with h+=4 or Sat->Tue with h+=3: %d of %d ; other transitions %d" % (cyc, len(T), len(T) - cyc))
print("\n6. ROTATION: exact mean time step over the real transitions = %s days (= %s per 7 days)" % (Fr(sum(b["h"] for a, b in T), len(T)), Fr(7 * len(T), sum(b["h"] for a, b in T))))
seg, run = [], 0
for i, p in enumerate(ALL):
    if p["sys"]: run += 1
    if (not p["sys"] or i == len(ALL) - 1) and run: seg.append(run); run = 0
print("\n7. SEGMENTS of consecutive SYS records on the day clock: %d segments ; lengths min %d max %d ; sum %d" % (len(seg), min(seg), max(seg), sum(seg)))
