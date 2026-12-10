# 5_dynamics_checks.py - exact checks of the dynamics of the S11 series (N = 1,749) against the textbook definitions:
#   deterministic finite automaton (Hopcroft-Motwani-Ullman ch. 2; Sipser Def. 1.5): delta: Q x Sigma -> Q is a FUNCTION ;
#   deterministic dynamical system (Brin-Stuck ch. 1): x_n+1 = F(x_n), non-autonomous x_n+1 = F(x_n, input_n) ;
#   walk in a graph (Diestel ch. 1): consecutive vertices are adjacent.
# Input: the tables states / transitions written by geometric_study/4_time_layer_v6.py into geometric_study/4_time_layer_v6.txt.
# Single output: geometric_study/5_dynamics_checks.txt
# Run from the repository root:  python3 -I geometric_study/5_dynamics_checks.py
import csv, io, collections, hashlib
SRC = "geometric_study/4_time_layer_v6.txt"
OUT = open("geometric_study/5_dynamics_checks.txt", "w")
def log(*a): print(*a, file=OUT); OUT.flush()
raw = open(SRC, "rb").read(); t = raw.decode()
log("input %s sha256 %s" % (SRC, hashlib.sha256(raw).hexdigest()))
def tab(name, nxt):
    h = "===== TABLE %s (CSV) =====\n" % name; a = t.index(h) + len(h); b = t.index("\n===== TABLE " + nxt) if nxt else len(t)
    return list(csv.DictReader(io.StringIO(t[a:b], newline="")))
S = tab("states", "transitions"); R = tab("transitions", "face_transitions")
assert len(S) == 1749 and len(R) == 1748
m = [s["m"] for s in S]
log("[D0] states %d, distinct %d ; every state occurs exactly once: %s" % (len(m), len(set(m)), len(set(m)) == len(m)))
# D1: on m itself, F(m_n) := m_n+1 is well defined because the sources are distinct (any non-recurrent orbit fits a deterministic map)
src = collections.defaultdict(set)
for n in range(len(R)): src[m[n]].add(m[n + 1])
log("[D1] level m: sources occurring >= 2 times: %d ; F(m_n) := m_n+1 is a well-defined function on the %d sources: %s -> determinism at level m is neither confirmed nor refuted by one non-recurrent orbit"
    % (sum(1 for k in src if len(src[k]) > 1), len(src), all(len(v) == 1 for v in src.values())))
# D2: autonomous / input-driven functions on coarse states
tc = [(r["phi_n"], r["phi_n+1"], int(r["h_n+1"]) // 7) for r in R]
car = [s["tight_facets"] for s in S]; j = [s["j"] for s in S]; f = [s["fibre_size"] for s in S]
for name, seq in (("carrier face", car), ("cell j", j), ("fibre size f", f), ("(face, j, f)", list(zip(car, j, f)))):
    for inp in ("none", "time class (phi_n, phi_n+1, floor(h/7))"):
        rel = collections.defaultdict(set); cnt = collections.Counter()
        for n in range(len(R)):
            key = (seq[n],) if inp == "none" else (seq[n], tc[n]); rel[key].add(seq[n + 1]); cnt[key] += 1
        rep = [k for k in cnt if cnt[k] >= 2]; uniq = sum(len(rel[k]) == 1 for k in rep)
        log("[D2] state %-14s input %-40s : states occurring >= 2 times %4d ; with a unique successor %4d ; transition relation is a function: %s"
            % (name, inp, len(rep), uniq, uniq == len(rep)))
# D3: steps as edges of the lattice graph of Lambda (edges m -> m + e_a - e_b, i.e. ||v||_1 = 2)
L1 = [int(r["L1"]) for r in R]
log("[D3] ||v_n||_1: min %d, max %d ; lattice move distance (1/2)||v||_1: min %d, max %d ; steps that are one edge e_a - e_b of the lattice graph: %d of %d"
    % (min(L1), max(L1), min(L1) // 2, max(L1) // 2, sum(x == 2 for x in L1), len(L1)))
log("[D3] distribution of (1/2)||v||_1: %s" % dict(sorted(collections.Counter(x // 2 for x in L1).items())))
OUT.close()
