# 
# timestamp: 2026-11-13T16:41:31.537Z
mkdir -p /home/user/Mor/examiner_review && cat > /home/user/Mor/examiner_review/verify_review.py <<'EOF'
#!/usr/bin/env python3
"""Verification script for the critical review of investigation 2.
No probabilistic model of the data's origin is used. Every quantity is either
(a) a count over the space of all possible sequences, (b) an exact linear-algebra fact, or (c) a direct property of the file.
Usage: python3 -I verify_review.py <inv2/results/seq.json> <jspreadsheet.xlsx>"""
import sys, json, math, datetime, warnings
from math import comb
from collections import Counter
warnings.filterwarnings("ignore")
seq = json.load(open(sys.argv[1])); z = seq["z"]; X = seq["x"]; A = seq["Abc"]; n = len(z)
N = 7 * comb(37, 6)
def out(k, v): print(f"{k} = {v}")
out("n_records", n); out("N_=_|D|", N); out("distinct_z", len(set(z)))

# (1) counting: fraction of ALL sequences of length n over D that have no repeated element
frac = math.exp(sum(math.log1p(-k / N) for k in range(n)))
out("R1_fraction_of_all_length_n_sequences_over_D_that_are_injective", frac)

# (2) counting: minimal fixed-length description of an arbitrary element of D^n vs the 24-bit baseline
out("R2_log2_|D|", math.log2(N)); out("R2_n_log2_|D|_bits", n * math.log2(N)); out("R2_baseline_24n_bits", 24 * n)
out("R2_gap_bits", 24 * n - n * math.log2(N))

# (3) exact GF(2) ranks without early stopping
def bits(v, w=24): return [(v >> (w - 1 - k)) & 1 for k in range(w)]
def row(vb):
    m = 1
    for k, b in enumerate(vb):
        if b: m |= 1 << (len(vb) - k)
    return m
def rank2(rows):
    piv = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in piv: r ^= piv[p]
            else: piv[p] = r; break
    return len(piv)
TR1 = range(873); TR2 = range(1, 873)
out("R3_rank_order1_design_25cols", rank2([row(bits(z[t])) for t in TR1]))
out("R3_rank_order2_design_49cols", rank2([row(bits(z[t]) + bits(z[t - 1])) for t in TR2]))
out("R3_augmented_rank_order1_per_bit", [rank2([(row(bits(z[t])) << 1) | bits(z[t + 1])[j] for t in TR1]) for j in range(24)])
out("R3_augmented_rank_order2_per_bit", [rank2([(row(bits(z[t]) + bits(z[t - 1])) << 1) | bits(z[t + 1])[j] for t in TR2]) for j in range(24)])

# (4) counting: average linear complexity over ALL binary sequences of length m (Rueppel's formula)
def bm(s):
    m = len(s); C = [1] + [0] * m; B = [1] + [0] * m; L = 0; k = 1
    for i in range(m):
        d = s[i]
        for j in range(1, L + 1): d ^= C[j] & s[i - j]
        if d == 0: k += 1; continue
        T = C[:]
        for j in range(k, m + 1): C[j] ^= B[j - k]
        if 2 * L <= i: L = i + 1 - L; B = T; k = 1
        else: k += 1
    return L
m = 874
EL = m / 2 + (4 + (m % 2)) / 18 - 2 ** (-m) * (m / 3 + 2 / 9)
Ls = [bm([bits(v)[j] for v in z][:m]) for j in range(24)]
out("R4_average_L_over_all_binary_sequences_length_874", EL); out("R4_observed_L_per_bit", Ls); out("R4_observed_mean_L", sum(Ls) / 24)

# (5) counting over D: share of addresses in [0,N) whose most significant bit (bit 0 in i2_lib) is 1
out("R5_share_of_D_with_bit0_set", (N - 2 ** 23) / N); out("R5_observed_share_bit0_set", sum(v >= 2 ** 23 for v in z) / n)

# (6) encoding dependence: colex-based z vs a lexicographic-rank-based z for the same records
def lexrank(x):
    r = 0; prev = 0
    for i, v in enumerate(x):
        for u in range(prev + 1, v): r += comb(37 - u, 5 - i)
        prev = v
    return r
zl = [7 * lexrank(x) + a - 1 for x, a in zip(X, A)]
out("R6_first3_z_colex", z[:3]); out("R6_first3_z_lex", zl[:3])
out("R6_first3_dz_colex", [b - a for a, b in zip(z[:3], z[1:4])]); out("R6_first3_dz_lex", [b - a for a, b in zip(zl[:3], zl[1:4])])

# (7) file properties: column order in the file, time gaps between consecutive records
import openpyxl
ws = openpyxl.load_workbook(sys.argv[2], data_only=True).worksheets[0]
rows = [r for r in list(ws.iter_rows(values_only=True))[1:] if any(v is not None for v in r)]
I = lambda v: int(str(v).strip()); ids = set(seq["id"])
uns = [I(r[0]) for r in rows if [I(v) for v in r[2:8]] != sorted(I(v) for v in r[2:8])]
out("R7_file_rows", len(rows)); out("R7_rows_with_non_ascending_columns_whole_file", uns)
out("R7_rows_with_non_ascending_columns_in_S11", [i for i in uns if i in ids])
d = [datetime.date.fromisoformat(s) for s in seq["date"]]
out("R7_day_gaps_between_consecutive_S11_records", dict(sorted(Counter((b - a).days for a, b in zip(d, d[1:])).items())))
EOF
cd /home/user/Mor && python3 -I examiner_review/verify_review.py /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/np/examiner_recomputation/inv2/results/seq.json analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx | tee examiner_review/verify_review_output.txt
