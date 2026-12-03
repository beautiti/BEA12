#!/usr/bin/env python3
"""Section 12: code lengths (cardinality-based; no probability model). Usage: python3 -I c4_info.py <out.json>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xcommon import *
st = Store(sys.argv[1]); P = st.put
L2 = lambda n: Decimal(n).ln() / Decimal(2).ln()
P("log2_CN_50", d50(L2(CN)), "PROOF", "exact form log2(2324784)")
P("log2_7_50", d50(L2(7)), "PROOF")
P("log2_D_50", d50(L2(ND)), "PROOF", "exact form log2(16273488)")
P("log2_D_minus_sum_parts_50", d50(L2(ND) - L2(CN) - L2(7)), "PROOF")
P("six_log2_37_50", d50(6 * L2(37)), "PROOF")
P("six_log2_37_plus_log2_7_50", d50(6 * L2(37) + L2(7)), "PROOF")
P("difference_50", d50(6 * L2(37) + L2(7) - L2(ND)), "PROOF", "= log2(37^6/C(37,6)) exactly")
P("difference_equals_log2_37pow6_over_CN", d50(L2(Fr(37 ** 6, CN).numerator) - L2(Fr(37 ** 6, CN).denominator)) == d50(6 * L2(37) + L2(7) - L2(ND)), "PROOF")
P("ratio_50", d50((6 * L2(37) + L2(7)) / L2(ND)), "PROOF")
def minbits(n):
    b = 0
    while 2 ** b < n: b += 1
    return b
for nm, v in [("Delta", CN), ("K", 7), ("D", ND), ("coordinate_37", 37)]:
    b = minbits(v); P(f"minbits_{nm}", b, "PROOF"); P(f"minbits_{nm}_check", [2 ** (b - 1), v, 2 ** b], "PROOF", "2^(b-1) < n <= 2^b")
P("fieldwise_bits_6x6_plus_3", 6 * minbits(37) + minbits(7), "PROOF")
st.save()
