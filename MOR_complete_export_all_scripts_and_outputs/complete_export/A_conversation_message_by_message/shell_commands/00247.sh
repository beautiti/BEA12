# Exact fast multiset term for huge alphabets; verify and retest
# timestamp: 2026-11-14T09:29:46.630Z
pkill -f "run.py S11 --subset" ; python3 - <<'EOF'
p='s_lib.py'; s=open(p).read()
s=s.replace('''def code_lengths(vals, ctx, asize, warm=0):''','''_MSET = {}
def lmultiset(m, asize):
    """log2 C(m + asize - 1, asize - 1) for an array m, exact up to float rounding: cumulative table per alphabet size"""
    m = np.asarray(m, dtype=np.int64)
    if asize - 1 + int(m.max(initial=0)) < len(_LF): return _LF[m + asize - 1] - _LF[asize - 1] - _LF[m]
    T = _MSET.get(asize)
    if T is None or len(T) <= int(m.max(initial=0)):
        top = max(int(m.max(initial=0)), 5000) + 1; i = np.arange(1, top, dtype=float)
        T = np.concatenate([[0.0], np.cumsum(np.log2((asize - 1 + i) / i))]); _MSET[asize] = T
    return T[m]
def code_lengths(vals, ctx, asize, warm=0):''')
s=s.replace('''    Lenum = w0 + float((LF(mg + asize - 1) - LF(np.full(G, asize - 1)) - LF(mg)).sum()) + float(LF(mg).sum()) - within''','''    Lenum = w0 + float(lmultiset(mg, asize).sum()) + float(LF(mg).sum()) - within''')
s=s.replace('''def enum_code_counts(cnt, asize):
    m = int(np.sum(cnt)); return lcomb(m + asize - 1, asize - 1) + float(LF(m)) - float(LF(np.asarray(cnt)).sum())''','''def enum_code_counts(cnt, asize):
    m = int(np.sum(cnt)); return float(lmultiset(np.array([m]), asize)[0]) + float(LF(m)) - float(LF(np.asarray(cnt)).sum())''')
open(p,'w').write(s)
EOF
python3 -I -c "
import sys; sys.path.insert(0,'.')
from s_lib import *; import numpy as np, math
for A in (7, 2324784, 16273488):
  m=np.array([1,5,40,300]); print(A, lmultiset(m,A).round(6), [round(math.log2(math.comb(int(x)+A-1, A-1)),6) for x in m])
" && timeout 1500 python3 -I tests.py 2>&1 | tail -2
