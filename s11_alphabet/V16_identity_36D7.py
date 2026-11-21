# V16: identity of the simplex 36*Delta_7 and of the subset of it occupied by the system's states.
#   Q = 36*Delta_7 = { m in Z^8 : m_i >= 0, sum m = 36 }, m = (m0..m7), y_k = 1 + m0 + ... + m_{k-1} (k = 1..7).
#   I = image of all states (x, C) (x = 6 distinct values in 1..N, C in 1..K) under m.
#   Characterisation of I in m-coordinates (to be verified):  at most one internal zero among m1..m6 ;
#     if an internal zero m_k = 0 exists, the doubled value y_k = 1 + m0 + ... + m_{k-1} <= K ;
#     if none exists, y_1 = 1 + m0 <= K.
import math, itertools, warnings
warnings.filterwarnings("ignore")
import numpy as np, openpyxl
def in_I(m, K):
    z = [k for k in range(1, len(m) - 1) if m[k] == 0]
    if len(z) > 1: return False
    if z: return 1 + sum(m[:z[0]]) <= K
    return 1 + m[0] <= K
# (a) verification of the characterisation by brute force on analogues
for N, K, k in [(10, 3, 4), (12, 4, 5), (14, 5, 6), (16, 5, 6)]:
    img = set()
    for x in itertools.combinations(range(1, N + 1), k):
        for c in range(1, K + 1):
            y = sorted(list(x) + [c]); img.add(tuple([y[0] - 1] + [y[t + 1] - y[t] for t in range(k)] + [N - y[-1]]))
    allm = [m for m in itertools.product(range(N), repeat=k + 2) if sum(m) == N - 1] if k + 2 <= 7 else None
    if allm is None:
        allm = []
        def gen(pre, rem, left):
            if left == 1: allm.append(tuple(pre + [rem])); return
            for v in range(rem + 1): gen(pre + [v], rem - v, left - 1)
        gen([], N - 1, k + 2)
    char = {m for m in allm if in_I(m, K)}
    print("analogue N=%d K=%d k=%d: |image| = %d ; |characterised set| = %d ; equal sets: %s" % (N, K, k, len(img), len(char), img == char))
# (b) exact count of the characterised set for N=37, K=7 (closed form by cases)
N, K = 37, 7
# simpler exact count: split by whether an internal zero exists
def count_I():
    total = 0
    # case A: no internal zero, m0 <= K-1, m1..m6 >= 1, m7 >= 0
    for m0 in range(0, K):
        rest = 36 - m0 - 6              # m1..m6 >= 1 -> subtract 6 ; m7 >= 0 ; 7 parts (m1..m6 shifted, m7) non-negative
        if rest >= 0: total += math.comb(rest + 6, 6)
    # case B: exactly one internal zero at position k (1..6), with 1 + m0 + ... + m_{k-1} <= K
    for kz in range(1, 7):
        # parts before kz: m0 >= 0, m1..m_{kz-1} >= 1 ; their sum S0 <= K-1 ; parts after: m_{kz+1}..m6 >= 1, m7 >= 0
        for S0 in range(0, K):
            nb = kz - 1                  # number of internal parts before kz (each >= 1)
            if S0 - nb < 0: continue
            ways_before = math.comb(S0 - nb + nb, nb)      # m0 >= 0 plus nb parts >= 1 summing to S0
            na = 6 - kz                  # internal parts after kz (each >= 1)
            rem = 36 - S0 - na
            if rem < 0: continue
            ways_after = math.comb(rem + na, na)            # na parts (shifted to >= 0) plus m7 >= 0 summing to rem
            total += ways_before * ways_after
    return total
cI = count_I()
print("\nN=37, K=7: |characterised set I| by exact counting = %d ; formula of V11 C(37,7)-C(30,7)+7*C(36,5) = %d ; equal: %s"
      % (cI, math.comb(37, 7) - math.comb(30, 7) + 7 * math.comb(36, 5), cI == math.comb(37, 7) - math.comb(30, 7) + 7 * math.comb(36, 5)))
# (c) the simplex Q itself
f = [math.comb(8, k + 1) for k in range(8)]
print("\nQ = 36*Delta_7: f-vector %s ; Euler characteristic %d ; boundary %d (S^6: 2)" % (f, sum((-1) ** k * v for k, v in enumerate(f)), sum((-1) ** k * v for k, v in enumerate(f[:7]))))
print("lattice points C(43,7) = %d ; interior C(35,7) = %d ; by face dimension (relative interiors): %s"
      % (math.comb(43, 7), math.comb(35, 7), {kk - 1: math.comb(8, kk) * math.comb(35, kk - 1) for kk in range(1, 9)}))
B = np.array([[1 if j == i else (-1 if j == i + 1 else 0) for j in range(7)] for i in range(7)], float)
print("projection (m0..m6) on the basis e_i - e_{i+1} of A7: determinant %d -> Q is unimodularly equivalent to 36*conv(0, e1..e7)" % round(np.linalg.det(B)))
Ls = [math.comb(t + 7, 7) for t in range(9)]
print("h*-vector of Delta_7: %s" % [sum((-1) ** i * math.comb(8, i) * Ls[k - i] for i in range(k + 1)) for k in range(8)])
# (d) the observed states (SYS) lie in I
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
E = []
for r in rows:
    x = [int(r[k]) for k in range(2, 8)]; c = int(r[8])
    if max(x) <= 37 and c <= 7:
        y = sorted(x + [c]); E.append(tuple([y[0] - 1] + [y[t + 1] - y[t] for t in range(6)] + [37 - y[6]]))
print("\nobserved: %d points m ; in Q: %d ; in I (characterisation): %d ; with one internal zero (C equal to a QWERTY value): %d"
      % (len(E), sum(min(m) >= 0 and sum(m) == 36 for m in E), sum(in_I(m, 7) for m in E), sum(any(m[k] == 0 for k in range(1, 7)) for m in E)))
