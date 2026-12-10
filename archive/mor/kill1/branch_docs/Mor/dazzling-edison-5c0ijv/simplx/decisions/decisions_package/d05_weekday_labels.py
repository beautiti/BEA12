"""d05 - labelling of the weekday inside F_37. Z/7 has no distinguished 0, so a label (Sun=1..Sat=7) is a choice; F_37
arithmetic is not invariant under the cyclic shift w -> w + k (mod 7). Computed on S11 for every shift k = 0..6:
degree-2 rank and consistency over F_37 for all 8 targets, and the best window law for the target w (d10 search)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import *
S = load_s11(); X, C, W, G = arrays(S); n = len(S) - 1
names = ['s0', 's1', 's2', 's3', 's4', 's5', 'C', 'w']
res = []
for k in range(7):
    Wk = (W - 1 + k) % 7 + 1
    V = np.concatenate([G[:, :6], C[:, None], Wk[:, None]], axis=1)
    M = design(V[:-1], 2, 37); r = rank_mod(M, 37)
    cons = [rank_mod(np.concatenate([M, V[1:, j:j + 1] % 37], axis=1), 37) == r for j in range(8)]
    # w' as a function of w alone: exact count of transitions reproduced by the best function g: Z/7 -> Z/7 (labelling-free)
    res.append((k, r, cons))
    print(f'shift k={k}: degree-2 rank {r}; exact degree-2 law per target {dict(zip(names, cons))}')
# best function of w alone (any function on 7 points), independent of labels
from collections import Counter
cnt = Counter((int(W[t]), int(W[t + 1])) for t in range(n))
best = sum(max(v for (a, b), v in cnt.items() if a == a0) for a0 in set(a for a, _ in cnt))
print('best map g: w -> w\' (any function of the weekday, labelling-free): reproduces', best, 'of', n, 'transitions')
print('identical results for all 7 shifts:', len({(r, tuple(c)) for _, r, c in res}) == 1)
print()
print('DECISION: run every F_37 class under all 7 shifts (the label is not part of Z/7). On S11 at degree 2 the outcome is the same')
print('for every shift (line above); for w\' the labelling-free statement is the best function of w, computed above.')
