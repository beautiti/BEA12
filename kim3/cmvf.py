"""Source [A] (combinatorial multivector fields, pre-Morse / Morse decompositions), executable on finite data.

D-A1  relations / preorders, induced preorder ≤_R                 (reflexive–transitive closure)       [A §2.1]
D-A2  digraphs, walks, cycles, strongly connected components        (Tarjan)                             [A §2.2]
D-A3  finite T0 space ≡ poset (Alexandrov): x ≤ y ⇔ x ∈ cl y;  locally closed ⇔ convex              [A §2.4]
D-A4  combinatorial dynamical system Π : X ⊸ X; solution, path, full solution                           [A §3.5]
D-A5  multivector field 𝒱 (partition into locally closed sets); critical ⇔ H(cl V, mo V) ≠ 0;
      Π_𝒱(x) = cl x ∪ [x]_𝒱;  𝒱-compatible;  𝒱-hull ⟨A⟩_𝒱                                             [A §3.6]
D-A6  essential solution, Inv, isolated invariant set (Thm 3.6: ⇔ invariant, locally closed, 𝒱-compatible)
D-A7  link / connection, pre-Morse decomposition (Def 4.3), saturation, Morse decomposition (Def 4.6)

Finite-space characterisations used (each derived in spec §10 from the definitions, not assumed):
  (F1) every x has a loop in G_𝒱 because x ∈ cl x.
  (F2) a full solution's α/ω limit = hull of a strongly connected set W visited infinitely often; it is
       non-essential iff W ⊂ V for one regular V.  Hence the minimal essential W are:
       {x} with [x] critical, and simple cycles of G_𝒱 that meet ≥ 2 multivectors.
  (F3) x ∈ Inv S ⇔ in G_𝒱|S, x is reachable from and reaches an "essential" SCC
       (an SCC containing a critical point or meeting ≥ 2 multivectors).
  (F4) for isolated invariant M_p ≠ M_q: a non-trivial link M_p → M_q exists ⇔ a path M_p → M_q exists
       (Prop 4.2).  Non-trivial homoclinic CONNECTION of M_p exists ⇔ a walk M_p → y₁ … y_m → M_p, m ≥ 1,
       with all y_i ∉ ⋃ℳ (Def 4.5) — saturation fails iff such a walk exists.
  (F5) ℳ admits an admissible partial order ⇔ the digraph {p → q : p ≠ q, link M_p → M_q} is acyclic
       (Prop 2.1 + [A §2.2]: the preorder of an acyclic digraph is a partial order).
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from typing import Dict, FrozenSet, Hashable, Iterable, List, Optional, Sequence, Set, Tuple

from .algebra import rank_mod_p, rank_Q

Pt = Hashable


# ------------------------------------------------------------------ D-A1 / D-A2
def induced_preorder(X: Iterable[Pt], R: Iterable[Tuple[Pt, Pt]]) -> Set[Tuple[Pt, Pt]]:
    X = list(X)
    le = {(x, x) for x in X} | set(R)
    changed = True
    while changed:
        changed = False
        for (a, b) in list(le):
            for (c, d) in list(le):
                if b == c and (a, d) not in le:
                    le.add((a, d))
                    changed = True
    return le


def is_partial_order(le: Set[Tuple[Pt, Pt]]) -> bool:
    return all(not ((b, a) in le and a != b) for (a, b) in le)


def scc(V: Iterable[Pt], succ: Dict[Pt, Iterable[Pt]]) -> List[FrozenSet[Pt]]:
    V = list(V)
    index, low, on, st, out = {}, {}, set(), [], []
    counter = [0]

    def strong(v):
        stack = [(v, iter(succ.get(v, ())))]
        index[v] = low[v] = counter[0]; counter[0] += 1
        st.append(v); on.add(v)
        while stack:
            u, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                stack.pop()
                if stack:
                    w = stack[-1][0]
                    low[w] = min(low[w], low[u])
                if low[u] == index[u]:
                    comp = set()
                    while True:
                        w = st.pop(); on.discard(w); comp.add(w)
                        if w == u:
                            break
                    out.append(frozenset(comp))
            elif nxt not in index:
                index[nxt] = low[nxt] = counter[0]; counter[0] += 1
                st.append(nxt); on.add(nxt)
                stack.append((nxt, iter(succ.get(nxt, ()))))
            elif nxt in on:
                low[u] = min(low[u], index[nxt])

    for v in V:
        if v not in index:
            strong(v)
    return out


def reach(src: Iterable[Pt], succ: Dict[Pt, Iterable[Pt]], allowed: Optional[Set[Pt]] = None) -> Set[Pt]:
    seen = set(s for s in src if allowed is None or s in allowed)
    todo = list(seen)
    while todo:
        u = todo.pop()
        for w in succ.get(u, ()):
            if (allowed is None or w in allowed) and w not in seen:
                seen.add(w); todo.append(w)
    return seen


# ------------------------------------------------------------------ D-A3 finite T0 space
class FiniteT0:
    """Finite T0 space given by its face poset: le(x, y) ⇔ x ≤_𝒯 y ⇔ x ∈ cl y."""

    def __init__(self, points: Iterable[Pt], le_pairs: Iterable[Tuple[Pt, Pt]]):
        self.X = list(points)
        self.le = induced_preorder(self.X, le_pairs)
        if not is_partial_order(self.le):
            raise ValueError("not antisymmetric: a finite T0 space must be a poset (Alexandrov)")
        self._cl = {y: frozenset(x for x in self.X if (x, y) in self.le) for y in self.X}

    def cl(self, A: Iterable[Pt]) -> FrozenSet[Pt]:
        out = set()
        for a in A:
            out |= self._cl[a]
        return frozenset(out)

    def mo(self, A: Iterable[Pt]) -> FrozenSet[Pt]:
        A = frozenset(A)
        return self.cl(A) - A

    def is_closed(self, A) -> bool:
        A = frozenset(A)
        return self.cl(A) == A

    def is_locally_closed(self, A) -> bool:
        return self.is_closed(self.mo(A))

    def is_convex(self, A) -> bool:
        A = frozenset(A)
        return all(not ((x, y) in self.le and (y, z) in self.le) or y in A
                   for x in A for z in A for y in self.X)


# ------------------------------------------------------------------ homology of pairs (simplicial / cellular)
def relative_betti(cells: Dict[Pt, int], boundary: Dict[Pt, Dict[Pt, int]],
                   A: Iterable[Pt], B: Iterable[Pt], p: Optional[int] = None) -> List[int]:
    """Betti numbers of the relative chain complex C(A)/C(B), B ⊂ A closed, over ℚ (p=None) or F_p.
    cells: cell → dimension; boundary: cell → {face: incidence coefficient}."""
    A, B = set(A), set(B)
    rel = [c for c in A if c not in B]
    if not rel:
        return []
    top = max(cells[c] for c in rel)
    by_dim = {k: sorted((c for c in rel if cells[c] == k), key=repr) for k in range(top + 1)}

    def rk(k):
        rows, cols = by_dim.get(k - 1, []), by_dim.get(k, [])
        if not rows or not cols:
            return 0
        M = [[boundary.get(c, {}).get(r, 0) for c in cols] for r in rows]
        return rank_Q(M) if p is None else rank_mod_p(M, p)

    return [len(by_dim[k]) - rk(k) - rk(k + 1) for k in range(top + 1)]


# ------------------------------------------------------------------ D-A5 multivector field and Π_𝒱
class MultivectorField:
    def __init__(self, space: FiniteT0, parts: Sequence[Iterable[Pt]],
                 cells: Optional[Dict[Pt, int]] = None, boundary=None, critical: Optional[Dict[int, bool]] = None):
        self.T = space
        self.parts = [frozenset(P) for P in parts]
        allpts = [x for P in self.parts for x in P]
        if sorted(map(repr, allpts)) != sorted(map(repr, space.X)) or len(set(allpts)) != len(allpts):
            raise ValueError("𝒱 is not a partition of X")
        for P in self.parts:
            if not space.is_locally_closed(P):
                raise ValueError(f"multivector {set(P)} is not locally closed")
        self.of = {x: i for i, P in enumerate(self.parts) for x in P}
        if critical is not None:
            self.critical = dict(critical)
        else:
            if cells is None:
                raise ValueError("need cells/boundary to decide criticality")
            self.critical = {}
            for i, V in enumerate(self.parts):
                clV, moV = space.cl(V), space.mo(V)
                nontriv = any(sum(relative_betti(cells, boundary, clV, moV, p)) > 0 for p in (None, 2, 3))
                self.critical[i] = nontriv

    def block(self, A: Iterable[Pt]) -> FrozenSet[Pt]:          # [A]_𝒱
        out = set()
        for a in A:
            out |= self.parts[self.of[a]]
        return frozenset(out)

    def is_compatible(self, A) -> bool:
        A = frozenset(A)
        return self.block(A) == A

    def hull(self, A) -> FrozenSet[Pt]:                         # ⟨A⟩_𝒱
        A = frozenset(A)
        while True:
            B = self.block(A)
            B = frozenset(y for y in self.T.X
                          if any((x, y) in self.T.le for x in B) and any((y, z) in self.T.le for z in B))
            if B == A:
                return A
            A = B

    def Pi(self, x: Pt) -> FrozenSet[Pt]:                       # Π_𝒱(x) = cl x ∪ [x]_𝒱
        return self.T.cl([x]) | self.parts[self.of[x]]

    def succ(self, S: Optional[Set[Pt]] = None) -> Dict[Pt, FrozenSet[Pt]]:
        X = self.T.X if S is None else [x for x in self.T.X if x in S]
        Sset = set(X)
        return {x: frozenset(y for y in self.Pi(x) if y in Sset) for x in X}

    # ---- invariance (F3)
    def essential_sccs(self, S: Set[Pt]) -> List[FrozenSet[Pt]]:
        sc = self.succ(S)
        out = []
        for C in scc(sc.keys(), sc):
            if any(self.critical[self.of[x]] for x in C) or len({self.of[x] for x in C}) >= 2:
                out.append(C)
        return out

    def Inv(self, S: Iterable[Pt]) -> FrozenSet[Pt]:
        S = set(S)
        sc = self.succ(S)
        pred: Dict[Pt, Set[Pt]] = {x: set() for x in S}
        for x, ys in sc.items():
            for y in ys:
                pred[y].add(x)
        ess = [x for C in self.essential_sccs(S) for x in C]
        fwd = reach(ess, sc)              # reachable FROM an essential SCC  (backward half of a full solution)
        bwd = reach(ess, pred)            # reaches an essential SCC        (forward half)
        return frozenset(fwd & bwd)

    def is_invariant(self, S) -> bool:
        return self.Inv(S) == frozenset(S)

    def is_isolated_invariant(self, S) -> bool:                 # Theorem 3.6
        S = frozenset(S)
        return self.is_invariant(S) and self.T.is_locally_closed(S) and self.is_compatible(S)

    # ---- minimal essential strongly connected sets (F2)
    def minimal_essential_sets(self) -> List[FrozenSet[Pt]]:
        out = [frozenset([x]) for x in self.T.X if self.critical[self.of[x]]]
        sc = self.succ()
        for cyc in simple_cycles(sc):
            if len({self.of[x] for x in cyc}) >= 2:
                out.append(frozenset(cyc))
        return out


def simple_cycles(succ: Dict[Pt, Iterable[Pt]], limit: int = 200_000) -> List[Tuple[Pt, ...]]:
    """All simple cycles (length ≥ 2) by DFS from each start vertex using only larger-indexed vertices."""
    order = {v: i for i, v in enumerate(sorted(succ, key=repr))}
    out = []
    for s in succ:
        stack = [(s, [s], {s})]
        while stack:
            u, path, onp = stack.pop()
            for w in succ[u]:
                if w == s and len(path) >= 2:
                    out.append(tuple(path))
                    if len(out) > limit:
                        raise RuntimeError("too many cycles")
                elif w not in onp and order[w] > order[s]:
                    stack.append((w, path + [w], onp | {w}))
    return out


# ------------------------------------------------------------------ D-A7 decompositions
def check_pre_morse(F: MultivectorField, M: Dict[Hashable, Iterable[Pt]]) -> dict:
    Ms = {p: frozenset(v) for p, v in M.items()}
    rep = {"isolated": {p: F.is_isolated_invariant(S) for p, S in Ms.items()}}
    keys = list(Ms)
    rep["disjoint"] = all(not (Ms[a] & Ms[b]) for a, b in combinations(keys, 2))
    U = frozenset().union(*Ms.values()) if Ms else frozenset()
    failing = [W for W in F.minimal_essential_sets() if not (F.hull(W) & U)]
    rep["every_essential_solution_is_a_link"] = not failing
    rep["counterexamples"] = [sorted(map(repr, W)) for W in failing[:5]]
    rep["pre_morse"] = all(rep["isolated"].values()) and rep["disjoint"] and not failing
    return rep


def link_digraph(F: MultivectorField, M: Dict[Hashable, Iterable[Pt]]) -> Set[Tuple[Hashable, Hashable]]:
    """Edges p → q, p ≠ q, iff a (non-trivial, heteroclinic) link M_p → M_q exists (F4, Prop 4.2)."""
    sc = F.succ()
    E = set()
    for p, Sp in M.items():
        R = reach(set(Sp), sc)
        for q, Sq in M.items():
            if p != q and R & set(Sq):
                E.add((p, q))
    return E


def saturated(F: MultivectorField, M: Dict[Hashable, Iterable[Pt]]) -> Dict[Hashable, bool]:
    sc = F.succ()
    U = set().union(*[set(v) for v in M.values()])
    out = {}
    for p, Sp in M.items():
        Sp = set(Sp)
        outside = set(F.T.X) - U
        first = {y for x in Sp for y in sc[x] if y in outside}
        R = reach(first, sc, allowed=outside)
        out[p] = not any(z in Sp for y in R for z in sc[y])
    return out


def check_morse(F: MultivectorField, M: Dict[Hashable, Iterable[Pt]]) -> dict:
    rep = check_pre_morse(F, M)
    rep["saturated"] = saturated(F, M)
    E = link_digraph(F, M)
    rep["link_digraph"] = sorted(E, key=repr)
    le = induced_preorder(M.keys(), {(q, p) for (p, q) in E})     # link p→q ⇒ q ≤ p
    rep["admissible_partial_order_exists"] = is_partial_order(le)
    rep["morse"] = rep["pre_morse"] and all(rep["saturated"].values()) and rep["admissible_partial_order_exists"]
    return rep


# ------------------------------------------------------------------ simplicial complex helper
def simplicial_complex(maximal: Iterable[str]):
    """Faces of simplices named by vertex strings ('ACD'); returns (FiniteT0, cells, boundary)."""
    faces = set()
    for s in maximal:
        s = "".join(sorted(s))
        for k in range(1, len(s) + 1):
            for c in combinations(s, k):
                faces.add("".join(c))
    le = [(a, b) for a in faces for b in faces if set(a) <= set(b)]
    T = FiniteT0(sorted(faces), le)
    cells = {f: len(f) - 1 for f in faces}
    bd = {}
    for f in faces:
        bd[f] = {}
        if len(f) > 1:
            for i in range(len(f)):
                bd[f][f[:i] + f[i + 1:]] = (-1) ** i
    return T, cells, bd
