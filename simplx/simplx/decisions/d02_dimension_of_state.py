"""d02 - S11: is the state in Z>=0^7 x [7] (6-set x with C) or in Z>=0^8 x Z_8 (7-set sort(x u {C}) with a marked element)?
Mathematical criterion: a chart is admissible for a regime only if it is DEFINED on every observed state of the regime
and the regime's declared space (N, K = observed maxima, the user's rule) is exactly its domain."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import *

S = load_s11(); X, C, W, G = arrays(S); n = len(S)
print('S11 states:', n)
print('elements in x per state (set size):', sorted(set(len(set(x)) for _, x, _ in S)))
print('largest number in x (N):', int(X.max()), '; smallest:', int(X.min()))
print('values taken by C = Abc:', sorted(set(C.tolist())), '; number of values:', len(set(C.tolist())), '; max K =', int(C.max()))
print('gap vector length (s_0..s_6):', G.shape[1], '; all gaps >= 0:', bool((G >= 0).all()), '; sums:', sorted(set(G.sum(1).tolist())))
inx = np.array([a in x for _, x, a in S])
merged = [sorted(set(x) | {a}) for _, x, a in S]
sizes = {}
for m in merged:
    sizes[len(m)] = sizes.get(len(m), 0) + 1
print('states where C equals an element of x:', int(inx.sum()))
print('size of the merged set sort(x u {C}) over all states:', sizes)
print()
print('Chart A: s in Z>=0^7 with sum 31, C in [7].  defined on states:', n, 'of', n)
okB = sizes.get(7, 0)
print('Chart B: s in Z>=0^8 with sum N-7 = 30 (a 7-set of [37]) plus the position of C.  defined on states:', okB, 'of', n,
      '; undefined on', n - okB, '(merged set has only 6 elements, no 7-set and no marked position exists)')
print('Z_8 for C: value 8 occurs in S11:', bool((C == 8).any()), '; with the declared rule K = max observed = 7 the C-component is [7]')
print()
print('DECISION: S11 lives in Z>=0^7 (sum 31) x [7]. Chart B (Z>=0^8, Z_8) is undefined on', n - okB,
      'observed states and declares a value C=8 that is outside the declared space; it is the chart of regimes S1, S3-S8 (Abc never in x).')
