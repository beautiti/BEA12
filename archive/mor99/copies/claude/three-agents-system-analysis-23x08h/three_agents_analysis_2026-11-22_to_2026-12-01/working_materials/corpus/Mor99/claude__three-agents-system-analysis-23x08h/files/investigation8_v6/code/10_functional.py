# 10_functional.py - is the next state a FUNCTION of the current (coarse) state, with or without the time class as input?
# A relation k -> next is a function on the data iff every key that occurs >= 2 times has a single next value. Output: out/10_functional.json
import collections
from common import *
def func(keyf, valf):
    d = collections.defaultdict(set); c = collections.Counter()
    for n in range(N - 1): k = keyf(n); d[k].add(valf(n)); c[k] += 1
    rep = [k for k in c if c[k] >= 2]; uni = sum(1 for k in rep if len(d[k]) == 1)
    return dict(keys=len(c), repeated_keys=len(rep), repeated_with_unique_next=uni, is_function=uni == len(rep))
res = {"distinct_states": len({tuple(r) for r in M.tolist()}), "N": N,
       "face -> face": func(lambda n: FACE[n], lambda n: FACE[n + 1]),
       "(face, time class) -> face": func(lambda n: (FACE[n], TC[n]), lambda n: FACE[n + 1]),
       "j -> j": func(lambda n: int(J[n]), lambda n: int(J[n + 1])),
       "(j, time class) -> j": func(lambda n: (int(J[n]), TC[n]), lambda n: int(J[n + 1])),
       "(j, f, inner, time class) -> (j, f, inner)": func(lambda n: (int(J[n]), int(F[n]), int(INN[n]), TC[n]), lambda n: (int(J[n + 1]), int(F[n + 1]), int(INN[n + 1]))),
       "time class -> step v": func(lambda n: TC[n], lambda n: tuple(int(x) for x in V[n]))}
dump("10_functional.json", res); print(json.dumps(res, indent=1))
