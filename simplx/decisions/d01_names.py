"""d01 - names of the components. The user's text contains two readings: (A1) "C = Abc, W = weekday" and
(line) "W = abc, C = weekday". Computed on S11: the degree-2 law test (rank and consistency over F_37, all 8 targets) under
both readings. The two readings differ only by the names of two coordinates; the computation is run on both."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import *
S = load_s11(); X, C, W, G = arrays(S); n = len(S) - 1
def run(V, names):
    M = design(V[:-1], 2, 37); r = rank_mod(M, 37)
    out = {}
    for j, nm in enumerate(names):
        out[nm] = rank_mod(np.concatenate([M, V[1:, j:j + 1] % 37], axis=1), 37) == r
    return r, out
VA = np.concatenate([G[:, :6], C[:, None], W[:, None]], axis=1)
rA, oA = run(VA, ['s0', 's1', 's2', 's3', 's4', 's5', 'C(=Abc)', 'w(=weekday)'])
VB = np.concatenate([G[:, :6], W[:, None], C[:, None]], axis=1)
rB, oB = run(VB, ['s0', 's1', 's2', 's3', 's4', 's5', 'C(=weekday)', 'W(=Abc)'])
print('reading A1 (C = Abc, w = weekday): rank', rA, 'consistent targets', oA)
print('other reading (C = weekday, W = Abc): rank', rB, 'consistent targets', oB)
same = rA == rB and [oA['C(=Abc)'], oA['w(=weekday)']] == [oB['W(=Abc)'], oB['C(=weekday)']] and all(oA[k] == oB[k] for k in ['s0','s1','s2','s3','s4','s5'])
print('the two readings give identical results for every quantity (matched by object, not by letter):', same)
print('the object "Abc" takes values', sorted(set(C.tolist())), '; the object "weekday" takes values', sorted(set(W.tolist())),
      '; Abc equals an element of x in', int(sum(a in x for _, x, a in S)), 'states (it lives on the number line of x)')
print()
print('DECISION: the letters do not change any result (identical above). The objects are fixed by the data: Abc is the number')
print('in [7] on the number line of x; the weekday is the calendar coordinate in Z/7. A1\'s definition ("[7] = values of C,')
print('i.e. Abc", "W = weekday") is used: C = Abc, w = weekday.')
