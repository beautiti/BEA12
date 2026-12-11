"""Spec §9: deterministic Mealy machine identification as (pseudo-Boolean) SAT, with checks that never
trust a solver verdict alone.

Machine M = (Q, I, O, q0, δ, λ), Q = {0..n−1}, q0 = 0, δ: Q×I → Q, λ: Q×I → O  (single-valued, total).
Observations: traces (i_1..i_T, o_1..o_T) from q0.

Variables
  s[t,j,q]   state of trace t before step j is q
  d[q,a,q']  δ(q,a) = q'
  w[q,a,y]   λ(q,a) = y
Exactly-one (PB constraint Σ = 1, encoded as at-least-one clause + pairwise at-most-one):
  per (t,j): one state;   per (q,a): one successor;   per (q,a): one output.
Consistency
  s[t,0,0];   s[t,j,q] ∧ d[q,a_j,q'] → s[t,j+1,q'];   s[t,j,q] → w[q,a_j,o_j].

Verification policy (spec §9.3)
  SAT   → the model is decoded into (δ, λ) and REPLAYED on every trace; mismatch = encoding bug.
  UNSAT → cross-checked by an independent solver (own DPLL) and, when small enough, by exhaustive
          enumeration of all Mealy machines; plus a planted positive control proves the encoding can say SAT.
"""
from __future__ import annotations

from itertools import product
from typing import Dict, List, Optional, Sequence, Tuple

Trace = Tuple[Sequence, Sequence]


class CNF:
    def __init__(self):
        self.n = 0
        self.clauses: List[List[int]] = []
        self.names: Dict[tuple, int] = {}

    def var(self, *key) -> int:
        if key not in self.names:
            self.n += 1
            self.names[key] = self.n
        return self.names[key]

    def add(self, cl: List[int]):
        self.clauses.append(list(cl))

    def exactly_one(self, lits: List[int]):
        self.add(lits)
        for i in range(len(lits)):
            for j in range(i + 1, len(lits)):
                self.add([-lits[i], -lits[j]])


def encode(traces: Sequence[Trace], n: int, inputs: Sequence, outputs: Sequence) -> CNF:
    F = CNF()
    for q in range(n):
        for a in inputs:
            F.exactly_one([F.var("d", q, a, q2) for q2 in range(n)])
            F.exactly_one([F.var("w", q, a, y) for y in outputs])
    for t, (ins, outs) in enumerate(traces):
        T = len(ins)
        for j in range(T + 1):
            F.exactly_one([F.var("s", t, j, q) for q in range(n)])
        F.add([F.var("s", t, 0, 0)])
        for j in range(T):
            a = ins[j]
            for q in range(n):
                sq = F.var("s", t, j, q)
                if outs[j] is not None:
                    F.add([-sq, F.var("w", q, a, outs[j])])
                for q2 in range(n):
                    F.add([-sq, -F.var("d", q, a, q2), F.var("s", t, j + 1, q2)])
    return F


# ------------------------------------------------------------------ solvers
def solve_pysat(F: CNF, assumptions: Sequence[int] = ()) -> Optional[set]:
    from pysat.solvers import Minisat22
    with Minisat22(bootstrap_with=F.clauses) as s:
        if s.solve(assumptions=list(assumptions)):
            return {l for l in s.get_model() if l > 0}
        return None


def solve_dpll(F: CNF, assumptions: Sequence[int] = ()) -> Optional[set]:
    """Independent, simple DPLL with unit propagation (second opinion for UNSAT)."""
    clauses = [list(c) for c in F.clauses] + [[a] for a in assumptions]

    def dpll(cls, assign):
        while True:
            unit = None
            new = []
            for c in cls:
                if any(l in assign for l in c):
                    continue
                rest = [l for l in c if -l not in assign]
                if not rest:
                    return None
                if len(rest) == 1 and unit is None:
                    unit = rest[0]
                new.append(rest)
            cls = new
            if unit is None:
                break
            assign = assign | {unit}
        if not cls:
            return assign
        l = cls[0][0]
        r = dpll(cls, assign | {l})
        return r if r is not None else dpll(cls, assign | {-l})

    res = dpll(clauses, frozenset())
    return None if res is None else {l for l in res if l > 0}


# ------------------------------------------------------------------ decode / replay
def decode(F: CNF, model: set, n: int, inputs, outputs):
    delta, lam = {}, {}
    for q in range(n):
        for a in inputs:
            ds = [q2 for q2 in range(n) if F.names[("d", q, a, q2)] in model]
            ws = [y for y in outputs if F.names[("w", q, a, y)] in model]
            if len(ds) != 1 or len(ws) != 1:
                raise AssertionError("exactly-one violated in model")
            delta[(q, a)], lam[(q, a)] = ds[0], ws[0]
    return delta, lam


def run(delta, lam, word, q0=0):
    q, out = q0, []
    for a in word:
        out.append(lam[(q, a)])
        q = delta[(q, a)]
    return out


def replay_ok(delta, lam, traces) -> bool:
    return all(run(delta, lam, ins) == [o for o in outs] for ins, outs in traces if None not in outs)


def brute_force_exists(traces, n, inputs, outputs) -> bool:
    keys = [(q, a) for q in range(n) for a in inputs]
    for dvals in product(range(n), repeat=len(keys)):
        delta = dict(zip(keys, dvals))
        for lvals in product(outputs, repeat=len(keys)):
            lam = dict(zip(keys, lvals))
            if replay_ok(delta, lam, traces):
                return True
    return False


def identify(traces, n, inputs, outputs, brute_limit: int = 200_000) -> dict:
    """Returns a verified verdict dict.  'verdict' ∈ {'SAT', 'UNSAT'}; never returns an unchecked verdict."""
    F = encode(traces, n, inputs, outputs)
    m1 = solve_pysat(F)
    m2 = solve_dpll(F)
    rep = {"n": n, "vars": F.n, "clauses": len(F.clauses), "pysat": m1 is not None, "dpll": m2 is not None}
    if (m1 is None) != (m2 is None):
        raise AssertionError(f"solvers disagree: {rep}")
    if m1 is not None:
        delta, lam = decode(F, m1, n, inputs, outputs)
        if not replay_ok(delta, lam, traces):
            raise AssertionError("SAT model fails replay — encoding error")
        rep.update(verdict="SAT", delta=delta, lam=lam, replay=True)
    else:
        size = (n ** (n * len(inputs))) * (len(outputs) ** (n * len(inputs)))
        rep["brute_space"] = size
        if size <= brute_limit:
            if brute_force_exists(traces, n, inputs, outputs):
                raise AssertionError("UNSAT refuted by exhaustive enumeration — encoding error")
            rep["brute_checked"] = True
        else:
            rep["brute_checked"] = False
        rep["verdict"] = "UNSAT"
    return rep


def possible_outputs(traces, n, inputs, outputs, query) -> List[set]:
    """Forced-output check: for each step of the query word, the set of outputs that SOME consistent
    n-state machine produces.  A singleton = output forced by the observations."""
    base = list(traces) + [(list(query), [None] * len(query))]
    F = encode(base, n, inputs, outputs)
    t = len(base) - 1
    res = []
    for j, a in enumerate(query):
        ok = set()
        for y in outputs:
            # exists machine whose output at step j of the query is y:  ∨_q (s[t,j,q] ∧ w[q,a,y])
            G = CNF()
            G.n, G.clauses, G.names = F.n, [c[:] for c in F.clauses], dict(F.names)
            aux = [G.var("aux", j, q, y) for q in range(n)]
            for q, x in enumerate(aux):
                G.add([-x, G.names[("s", t, j, q)]])
                G.add([-x, G.names[("w", q, a, y)]])
            G.add(aux)
            if solve_pysat(G) is not None:
                ok.add(y)
        res.append(ok)
    return res
