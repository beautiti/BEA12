#!/usr/bin/env python3
"""Verification, on S11 ONLY (1,749 records, stage2_colex_formal.csv on main), of the claims about the merge
(x, C) -> y = sorted(x + [C]) -> m, previously computed on SYS (2,505 records mixing S1..S11).

Lemma (affinity test on a finite set). Let P = {p_1..p_n} in R^a and values q_i in R^b. There exists an affine
map F(p) = Lp + t with F(p_i) = q_i for all i  <=>  rank[P | 1] = rank[P | 1 | Q].
Proof. F exists iff every column of Q is a linear combination of the columns of [P | 1] (the coefficients are
the entries of L and t), i.e. iff the column space of [P|1|Q] equals that of [P|1], i.e. iff the ranks are equal. QED
(Standard linear algebra: a linear system Mx = c is solvable iff rank M = rank [M | c].)

Checks:
 A. rank tests of the three steps and of the whole merge, exact over Q (fractions), on S11
 B. position j of C (first occurrence) on S11
 C. |image of (x,C) -> m| and |image of (x,C) -> (m,j)| over the WHOLE S11 space (N=37, K=7) by exhaustive
    enumeration of all 16,273,488 states (not only the observed ones) and against the closed formula
"""
import io, json, os, subprocess, collections, itertools
from fractions import Fraction as Fr
from math import comb
import numpy as np, pandas as pd

ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
d = pd.read_csv(io.BytesIO(subprocess.check_output(["git", "-C", ROOT, "show", "e1c38e0b6ec72900d491e107591d17620fdfe486:R1/data/stage2_colex_formal.csv"])))
g = d[d.segment == "S11"]
recs = [(sorted(map(int, r[:6])), int(r[6])) for r in g[["Q", "W", "E", "R", "T", "y", "Abc"]].values]
N, K = 37, 7

def rank_Q(M):
    M = [[Fr(v) for v in r] for r in M]; r = 0
    for col in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r

S, X, Y, Mv, J = [], [], [], [], []
for x, c in recs:
    s = [x[0] - 1] + [x[k + 1] - x[k] - 1 for k in range(5)] + [N - x[5]]
    y = sorted(x + [c]); m = [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [N - y[6]]
    S.append(s + [c]); X.append(x + [c]); Y.append(y); Mv.append(m); J.append(y.index(c))
def test(I, O):
    r1 = rank_Q([i + [1] for i in I]); r2 = rank_Q([i + [1] + o for i, o in zip(I, O)])
    return dict(rank_in_1=r1, rank_in_1_out=r2, affine_map_exists=(r1 == r2))
res = {"population": "S11", "records": len(recs)}
res["A_rank_tests"] = {"step1_(s,C)->(x,C)": test(S, X), "step2_(x,C)->y": test(X, Y), "step3_y->m": test(Y, Mv), "whole_(s,C)->m": test(S, Mv)}
res["B_position_j"] = dict(sorted(collections.Counter(J).items()))
res["B_C_in_x"] = sum(c in x for x, c in recs)
# C: whole S11 space, exhaustive
img_m, img_mj = set(), set(); n = 0
for x in itertools.combinations(range(1, N + 1), 6):
    for c in range(1, K + 1):
        y = sorted(x + (c,)); m = (y[0] - 1,) + tuple(y[k + 1] - y[k] for k in range(6)) + (N - y[6],)
        img_m.add(m); img_mj.add((m, y.index(c))); n += 1
formula = comb(N, 7) - comb(N - K, 7) + K * comb(N - 1, 5)
res["C_whole_space"] = dict(states=n, image_m=len(img_m), image_m_j=len(img_mj), formula_image_m=formula,
                            formula_matches=len(img_m) == formula, lattice_points_36Delta7=comb(43, 7),
                            share_of_36Delta7=round(len(img_m) / comb(43, 7), 6))
json.dump(res, open(os.path.join(ROOT, "research_mapping", "verification", "merge_claims_S11.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
