# A6b: locate the 16 degree<=3 relations found in A6/A3: which variables do they involve?
import sys, itertools, math, datetime, warnings
warnings.filterwarnings("ignore")
sys.argv = [sys.argv[0]]
src = open("s11_alphabet/A6_identity.py").read().split("print(\"\\n################ GEOMETRY")[0]
exec(src)
vec = lambda p: list(p["s"][:6]) + [p["C"], p["h"], p["phi"]]
Gv = [vec(P[t]) + vec(P[t + 1]) for t in range(n - 1)]
names = ["s0","s1","s2","s3","s4","s5","C","h","phi","s0+","s1+","s2+","s3+","s4+","s5+","C+","h+","phi+"]
def deficiency(vars_):
    ms = monos(len(vars_), 3); V = [[g[i] for i in vars_] for g in Gv]
    return len(ms) - rank_mod(evalmat(V, ms, P1), P1), len(ms)
clock = [7, 8, 16, 17]
print("clock variables only (h, phi, h+, phi+): relations %d of %d monomials" % deficiency(clock))
print("distinct (h, phi, h+, phi+) tuples on the graph:", len({tuple(g[i] for i in clock) for g in Gv}))
print("all variables except the clock ones (s, C, s+, C+): relations %d of %d monomials" % deficiency([i for i in range(18) if i not in clock]))
for drop in clock:
    rest = [i for i in range(18) if i != drop]
    print("all variables except %-4s: relations %d of %d" % ((names[drop],) + deficiency(rest)))
