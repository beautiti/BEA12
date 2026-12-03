#!/usr/bin/env python3
"""Closed-form proof quantities (independent of enumeration) used in the report's proofs.
Usage: python3 -I c5_derived.py <results_dir>"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xcommon import *
res = sys.argv[1]
src = json.load(open(os.path.join(res, "sources.json")))
st = Store(os.path.join(res, "c5.json")); P = st.put
Fm = src["Esupp_formula"]["value"]
# E2: Abc=a coincides with R, T or y (distinct values) -> rejections = sum_a (#x4=a + #x5=a + #x6=a)
terms = {f"x{k+1}=a": [Fm[k][a - 1] for a in range(1, 8)] for k in (3, 4, 5)}
P("E2_rej_terms_by_Esupp", terms, "PROOF"); P("E2_rej_by_Esupp", sum(sum(v) for v in terms.values()), "PROOF")
# E3 tie-after vs R>=Abc differ exactly when R == Abc
t3 = [Fm[3][a - 1] for a in range(1, 8)]
P("E3_disagree_terms_R_eq_a", t3, "PROOF"); P("E3_disagree_by_Esupp", sum(t3), "PROOF")
# E3 (R>=Abc) rejections = #(R < a) summed over a
P("E3_rej_by_Esupp", sum(sum(Fm[3][v - 1] for v in range(1, a)) for a in range(1, 8)), "PROOF")
# E6: T-Q==4 (Q..T consecutive) or y-W==4 (W..y consecutive)
a1 = sum(37 - (q + 4) for q in range(1, 33))          # Q=q, T=q+4, y in q+5..37
a2 = sum(w - 1 for w in range(2, 34))                 # W=w, y=w+4, Q in 1..w-1
a12 = 32                                              # six consecutive: Q=q..q+5, q=1..32
P("E6_count_TQ4", a1, "PROOF"); P("E6_count_yW4", a2, "PROOF"); P("E6_count_both", a12, "PROOF")
P("E6_rej_by_inclusion_exclusion", a1 + a2 - a12, "PROOF")
# E7 asymmetry: mu_x maps rowsum s -> 228 - s ; rowsum > 182  <=>  rowsum(mu_x x) < 46
dp = [[0] * 300 for _ in range(7)]; dp[0][0] = 1
for v in range(1, N + 1):
    for j in range(6, 0, -1):
        for s_ in range(299, v - 1, -1): dp[j][s_] += dp[j - 1][s_ - v]
P("rowsum_lt46_count", sum(dp[6][s_] for s_ in range(0, 46)), "PROOF")
P("rowsum_total_check", sum(dp[6]), "PROOF")
# 5-consecutive check counts already in c1; slack total identity
P("slack_sum_identity_value", (36 - 5), "DEF")
st.save()
