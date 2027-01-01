#!/usr/bin/env python3
"""Test 4 (pre-registered): smallest Mealy machine consistent with the TRAIN trace.
Input symbol a_t = (phi_t, Delta_(t+1)), output o_t = C_(t+1).  States q in 0..k-1, start q = 0.
SAT encoding (one-hot): x[t][q] = machine in state q before step t; T[q][a][q'] transition;
O[q][a][o] output.  For k = 1, 2, ... the first satisfiable k is the minimum (UNSAT is a proof).
MDL rule: the machine counts as compression only if k*|Sigma|*(ceil(log2 k)+3) < train data bits
(train steps * log2 7).  20 minutes per k; 'unknown' is reported as such.  A found machine is run
unchanged on the test inputs and its outputs are compared with the test C values."""
import sys, os, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z3
from common import load_records

R = load_records(); n = len(R); SPLIT = 1400
phi = [r["phi"] for r in R]; D = [0] + [R[i]["Delta"] for i in range(1, n)]
sym = sorted({(phi[t], D[t + 1]) for t in range(n - 1)}); SI = {s: i for i, s in enumerate(sym)}
A_ = [SI[(phi[t], D[t + 1])] for t in range(n - 1)]; O_ = [R[t + 1]["C"] - 1 for t in range(n - 1)]
TR = [t for t in range(n - 1) if t + 1 <= SPLIT]; TE = [t for t in range(n - 1) if t + 1 > SPLIT]
S = len(sym); bits_data = len(TR) * math.log2(7)
mdl = lambda k: k * S * (math.ceil(math.log2(k)) if k > 1 else 0) + k * S * 3

def build(k, a_all, o_tr, timeout_s=1200):
    """Solver over the whole input word a_all; outputs constrained only on the train prefix o_tr."""
    s = z3.SolverFor("QF_FD"); s.set("timeout", timeout_s * 1000)
    L = len(a_all)
    x = [[z3.Bool(f"x{t}_{q}") for q in range(k)] for t in range(L + 1)]
    T = [[[z3.Bool(f"T{q}_{b}_{p}") for p in range(k)] for b in range(S)] for q in range(k)]
    O = [[[z3.Bool(f"O{q}_{b}_{c}") for c in range(7)] for b in range(S)] for q in range(k)]
    one = lambda vs: [z3.PbEq([(v, 1) for v in vs], 1)]
    s.add(x[0][0])
    for t in range(L + 1): s.add(*one(x[t]))
    for q in range(k):
        for b in range(S): s.add(*one(T[q][b])); s.add(*one(O[q][b]))
    for t in range(L):
        for q in range(k):
            if t < len(o_tr): s.add(z3.Implies(x[t][q], O[q][a_all[t]][o_tr[t]]))
            for p in range(k): s.add(z3.Implies(z3.And(x[t][q], T[q][a_all[t]][p]), x[t + 1][p]))
    return s, x, T, O

def solve(k, a_all, o_tr, timeout_s=1200):
    s, x, T, O = build(k, a_all, o_tr, timeout_s)
    r = s.check()
    if r != z3.sat: return str(r), None, None
    m = s.model()
    tr = [[next(p for p in range(k) if z3.is_true(m.eval(T[q][b][p], model_completion=True))) for b in range(S)] for q in range(k)]
    out = [[next(c for c in range(7) if z3.is_true(m.eval(O[q][b][c], model_completion=True))) for b in range(S)] for q in range(k)]
    return "sat", (tr, out), (s, x, O)

def forced(ctx, mach, a_all, test_idx):
    """For each test step: is its predicted output the same in EVERY k-state machine consistent with train?"""
    s, x, O = ctx; pred = run_machine(mach, a_all); res = {}
    for t in test_idx:
        s.push(); s.add(*[z3.Implies(x[t][q], z3.Not(O[q][a_all[t]][pred[t]])) for q in range(len(x[t]))])
        res[t] = (s.check() == z3.unsat); s.pop()
    return pred, res

def run_machine(mach, a):
    tr, out = mach; q = 0; outs = []
    for b in a: outs.append(out[q][b]); q = tr[q][b]
    return outs

def search(a_tr, o_tr, a_all, o_all, label, kmax):
    print(f"\n=== {label}")
    print(f"  input symbols {S}; train steps {len(a_tr)}; train data bits {len(a_tr)*math.log2(7):.0f}; MDL limit: k <= {max(k for k in range(1, 200) if mdl(k) < len(a_tr)*math.log2(7))}")
    for k in range(1, kmax + 1):
        t0 = time.time(); r, mach, ctx = solve(k, a_all, o_tr)
        print(f"  k = {k:2d}: {r:8s} ({time.time()-t0:.0f}s)  machine bits {mdl(k)}", flush=True)
        if r == "sat":
            te = [i for i in range(len(a_tr), len(a_all))]
            pred, fz = forced(ctx, mach, a_all, te)
            ok = sum(1 for i in te if pred[i] == o_all[i]); nf = sum(fz.values()); okf = sum(1 for i in te if fz[i] and pred[i] == o_all[i])
            print(f"  minimal consistent machine: k = {k}; compression: {mdl(k) < len(a_tr)*math.log2(7)}")
            print(f"  test: outputs forced (same in every consistent {k}-state machine) {nf} of {len(te)}, of them correct {okf};"
                  f" one particular machine: correct {ok} of {len(te)}")
            return
        if r == "unknown":
            print(f"  k = {k} undecided within the time limit; search stops here (minimum not established)")
            return
    print(f"  no consistent machine with k <= {kmax} (each k proved UNSAT)")

kmax = max(k for k in range(1, 200) if mdl(k) < bits_data)
if len(sys.argv) > 1 and sys.argv[1] == "--control":
    # planted 3-state machine on the real input word
    tr = [[(q * 5 + b) % 3 for b in range(S)] for q in range(3)]; out = [[(q * 3 + b * 2) % 7 for b in range(S)] for q in range(3)]
    o_pl = run_machine((tr, out), A_)
    search([A_[t] for t in TR], [o_pl[t] for t in TR], A_, o_pl, "CONTROL: planted 3-state machine", 5)
else:
    search([A_[t] for t in TR], [O_[t] for t in TR], A_, O_, "real data: (phi_t, Delta) -> C_(t+1)", kmax)
