# V21: the dynamics of the TIME COMPONENT of the 36*Delta_7 system. Population S11 only (decision D4): segment == 'S11' in
#   R1/data/stage2_colex_formal.csv (1,749 records). Transition = consecutive records of S11 on the day clock (D3).
#   Time state b = (phi, h): phi = d mod 7 (Tue = 0), h = days since the previous record of S11. Time step h+ = d+ - d.
#   Only time coordinates enter; m and j do not. Exact counts, no probability model.
import warnings, datetime, collections
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import csv
S11 = sorted(datetime.date.fromisoformat(r["date"]) for r in csv.DictReader(open("R1/data/stage2_colex_formal.csv")) if r["segment"] == "S11")
assert len(S11) == len(set(S11)) == 1749, "S11 must hold 1,749 distinct dates: an error stops the run"
T0 = datetime.date(2011, 3, 1); W = "Tue Wed Thu Fri Sat Sun Mon".split()
# h is measured inside S11 only: the first S11 record has no predecessor in S11, so h = None there.
ALL = [dict(d=(d - T0).days, phi=(d - T0).days % 7, h=(d - S11[i - 1]).days if i else None) for i, d in enumerate(S11)]
T = [(ALL[i], ALL[i + 1]) for i in range(len(ALL) - 1)]
TB = [(a, b) for a, b in T if a["h"] is not None]
print("S11 %d records (%s .. %s) ; transitions %d ; with source time state (phi,h) defined %d" % (len(ALL), S11[0], S11[-1], len(T), len(TB)))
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
