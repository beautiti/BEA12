import openpyxl, collections, datetime, hashlib, itertools, math
import numpy as np
RAW = '/home/opop/jspreadsheet.xlsx'
SHA = hashlib.sha256(open(RAW, 'rb').read()).hexdigest()
out = []
def P(tag, s): out.append(f"[{tag}] {s}")
N, K, L, CMAX = 37, 6, 31, 7
P('Ω', f"RAW sha256={SHA}")
wb = openpyxl.load_workbook(RAW, read_only=True)
allrows = list(wb.worksheets[0].iter_rows(values_only=True))
hdr, rows = allrows[0], allrows[1:]
def toint(v): return v if isinstance(v, int) else int(v)
def todate(v):
    if isinstance(v, datetime.datetime): return v.date()
    d, m, y = v.split('/'); return datetime.date(int(y), int(m), int(d))
recs = [dict(file_row=fi+2, id=toint(r[0]), date=todate(r[1]), x=tuple(toint(v) for v in r[2:8]), C=toint(r[8]), raw=r[:9]) for fi, r in enumerate(rows)]
P('O', f"header={hdr[:9]}; data rows={len(recs)}; cols 10-11 empty in all rows={all(r[9] is None and r[10] is None for r in rows)}")
fdates = [r['date'] for r in recs]
P('O', f"file order date-descending strictly: {all(fdates[i] > fdates[i+1] for i in range(len(fdates)-1))}; duplicate dates={len(fdates)-len(set(fdates))}")
O = list(reversed(recs)); n = len(O)
for t, r in enumerate(O):
    r['t'] = t; r['phi_t'] = t % 7; r['phi_wd'] = (r['date'].weekday()+1) % 7
P('O', f"|T|=n={n}; date range {O[0]['date']}..{O[-1]['date']}")
P('O', f"φ: reading A φ=t mod 7 (t=0 first chronological record) computed for all rows; reading B weekday Sunday=0 counts={dict(sorted(collections.Counter(r['phi_wd'] for r in O).items()))}")
blocks, cur = [], [O[0]]
for a, b in zip(O, O[1:]):
    if b['id'] - a['id'] == 1: cur.append(b)
    else: blocks.append(cur); cur = [b]
blocks.append(cur)
bnd = [(a['id'], b['id'], str(a['date']), str(b['date'])) for a, b in zip(O, O[1:]) if b['id'] - a['id'] != 1]
P('O', f"partition 'B_id' (break iff id[t+1]-id[t]!=1): b={len(blocks)}; sizes={[len(B) for B in blocks]}; breaks={bnd}")
for i, B in enumerate(blocks): P('O', f"block {i}: ids {B[0]['id']}..{B[-1]['id']}, dates {B[0]['date']}..{B[-1]['date']}, n={len(B)}")
U_size = N**K*CMAX
combos = np.array(list(itertools.combinations(range(1, N+1), K)), dtype=np.int64)
nX = len(combos); Omega_size = nX*CMAX
P('Ω', f"|U|=37^6*7={U_size}; |Ω_def| enumerated={nX}×7={Omega_size}; C(37,6)*7={math.comb(37,6)*7}")
P('Ω', f"P2: Ω=∅? {Omega_size==0}; Ω=U? {Omega_size==U_size}; |Ω|/|U|={Omega_size/U_size:.6e}; ∅⊊Ω⊊U: {0<Omega_size<U_size}")
def slack(x):
    x = np.asarray(x); s = np.empty(x.shape[:-1]+(K+1,), dtype=np.int64)
    s[...,0] = x[...,0]-1; s[...,1:K] = x[...,1:]-x[...,:-1]-1; s[...,K] = N-x[...,-1]; return s
def unslack(s):
    s = np.asarray(s); return 1+np.cumsum(s[...,:K], axis=-1)+np.arange(K)
ct = [[math.comb(a, b) for b in range(K+1)] for a in range(N+1)]
def crank(xs):
    r = np.zeros(len(xs), dtype=np.int64)
    for i in range(K): r += np.array([ct[v][i+1] for v in range(N+1)], dtype=np.int64)[xs[:, i]-1]
    return r
def cunrank(r):
    r = r.copy(); X = np.zeros((len(r), K), dtype=np.int64)
    for i in range(K, 0, -1):
        col = np.array([ct[v][i] for v in range(N+1)], dtype=np.int64)
        v = np.searchsorted(col, r, side='right')-1; X[:, i-1] = v+1; r -= col[v]
    return X
ranks = crank(combos)
inj = len(np.unique(ranks)) == nX and ranks.min() == 0 and ranks.max() == nX-1
rt_fail = int((cunrank(ranks) != combos).any(axis=1).sum())
P('Ω', f"P1: Φ=(colex rank(x), C): bijective onto [0,{nX})×[1,7]: {inj}; |{{u∈Ω: Φ⁻¹Φ(u)≠u}}|={rt_fail*CMAX}")
P('Ω', f"order: colex rank monotone along lex order? {bool((np.diff(ranks)>0).all())}; descents={int((np.diff(ranks)<0).sum())}")
comp = []
for bars in itertools.combinations(range(L+K), K):
    prev, s = -1, []
    for b in bars: s.append(b-prev-1); prev = b
    s.append(L+K-1-prev); comp.append(s)
comp = np.array(comp, dtype=np.int64)
setA = set(map(tuple, combos.tolist())); setB = set(map(tuple, unslack(comp).tolist()))
sx = slack(combos)
P('Ω', f"P3: |Ω_slack|={len(comp)}×7={len(comp)*7}; |Ω_x|={nX}×7; unslack(Ω_slack)==Ω_x: {setA==setB}; |A△B|={len(setA^setB)}; slack(Ω_x)≥0: {bool((sx>=0).all())}; unslack∘slack=id: {bool((unslack(sx)==combos).all())}")
Xo = np.array([r['x'] for r in O]); Co = np.array([r['C'] for r in O]); So = slack(Xo)
inO_order = np.all(np.diff(Xo, axis=1) > 0, axis=1)
inO_range = (Xo >= 1).all(1) & (Xo <= N).all(1)
inO_C = (Co >= 1) & (Co <= CMAX)
inOmega = inO_order & inO_range & inO_C
P('Ω', f"I1 Σs=31 (s defined from x): residual≠0 on Ω = {int((sx.sum(1)!=L).sum())*CMAX}")
P('O', f"I1 Σs=31: residual≠0 on O = {int((So.sum(1)!=L).sum())}/{n}; rows with some s_i<0 = {int((So<0).any(1).sum())}")
P('Ω', "I1 note: Σs = (x1−1)+Σ(x_{i+1}−x_i−1)+(37−x6) = 31 for EVERY integer 6-tuple (telescoping): a definitional tautology in x-rep; content only in slack-rep with s≥0.")
dom = inO_order & inO_range
rO = crank(Xo[dom]); i2 = int((cunrank(rO) != Xo[dom]).any(1).sum())
P('Ω', f"I2 Φ⁻¹Φ=id: residual≠0 on Ω = {rt_fail*CMAX}")
P('O', f"I2 Φ⁻¹Φ=id: residual≠0 on O = {i2} of {int(dom.sum())} rows in dom(Φ); {int((~dom).sum())} rows outside dom(Φ)")
P('Ω', f"I3 unslack∘slack=id: residual≠0 on Ω = {int((unslack(sx)!=combos).any(1).sum())*CMAX}")
P('O', f"I3 unslack∘slack=id: residual≠0 on O = {int((unslack(So)!=Xo).any(1).sum())}/{n}")
P('O', f"D1: |O∖Ω_def|={int((~inOmega).sum())}; fail order={int((~inO_order).sum())}, fail x-range={int((~inO_range).sum())}, fail C-range={int((~inO_C).sum())}")
outr = [r for r in O if not inOmega[r['t']]]
P('O', f"D1: O∖Ω t∈[{outr[0]['t']},{outr[-1]['t']}], count {len(outr)}, contiguous={outr[-1]['t']-outr[0]['t']+1==len(outr)}; dates {outr[0]['date']}..{outr[-1]['date']}")
P('O', f"D1: min/max over all O: x {int(Xo.min())}/{int(Xo.max())}, C {int(Co.min())}/{int(Co.max())}")
last_out = outr[-1]['t']
P('O', f"D1: last row outside Ω: t={last_out}, file_row={outr[-1]['file_row']}, id={outr[-1]['id']}, date={outr[-1]['date']}, x={outr[-1]['x']}, C={outr[-1]['C']}; all rows t>{last_out} in Ω: {bool(inOmega[last_out+1:].all())} ({n-last_out-1} rows)")
P('O', f"D1: rows in Ω before t={last_out}: {int(inOmega[:last_out].sum())}")
for i, B in enumerate(blocks):
    ts = [r['t'] for r in B]; k = int(inOmega[ts].sum()); P('O', f"D1 block {i}: in Ω {k}/{len(B)}")
def data_layer(tag, R):
    keys = [r['x']+(r['C'],) for r in R]; m = collections.Counter(keys)
    P('O', f"{tag}: |T|={len(R)}; |Im O|={len(m)}; n−|Im|={len(R)-len(m)}; max m(u)={max(m.values())}; #u with m≥2={sum(1 for v in m.values() if v>=2)}")
    inR = [r for r in R if inOmega[r['t']]]
    if not inR: P('O', f"{tag}: no rows in Ω"); return
    imO = len(set(r['x']+(r['C'],) for r in inR)); imX = len(set(r['x'] for r in inR))
    P('O', f"{tag}: rows∈Ω={len(inR)}; |Im∩Ω|={imO}; |Im|/|Ω|={imO/Omega_size:.6e}; |Ω∖Im|={Omega_size-imO}; x-only |Im_x|={imX}/{nX} ({imX/nX:.6e}); x-only duplicates={len(inR)-imX}")
    X = np.array([r['x'] for r in inR]); Cc = np.array([r['C'] for r in inR]); S = slack(X)
    P('O', f"{tag}: min x_i={X.min(0).tolist()} (Ω inf {list(range(1,7))}); max x_i={X.max(0).tolist()} (Ω sup {list(range(32,38))}); C min/max={int(Cc.min())}/{int(Cc.max())} (Ω 1/7)")
    P('O', f"{tag}: slack min={S.min(0).tolist()} max={S.max(0).tolist()} (Ω inf 0, sup 31 each)")
    P('O', f"{tag}: x-values never observed={[v for v in range(1,N+1) if not (X==v).any()]}; C never observed={[c for c in range(1,8) if not (Cc==c).any()]}")
for i, B in enumerate(blocks): data_layer(f"block {i}", B)
data_layer("union", O)
P('O', f"transitions |T|−b={n}−{len(blocks)}={n-len(blocks)}; with b=1: {n-1}")
def reser(r):
    vals = [r['id'], r['date']]+list(r['x'])+[r['C']]; o = []
    for v, orig in zip(vals, r['raw']):
        if isinstance(orig, datetime.datetime): o.append(datetime.datetime(v.year, v.month, v.day))
        elif isinstance(v, datetime.date): o.append(v.strftime('%d/%m/%Y'))
        elif isinstance(orig, int): o.append(v)
        else: o.append(str(v).zfill(len(orig)))
    return tuple(o)
rt = sum(1 for r in recs if reser(r) == tuple(r['raw']))
naive = sum(1 for r in recs if tuple([r['id'], r['date']]+list(r['x'])+[r['C']]) == tuple(r['raw']))
lz = sum(1 for r in recs for v in r['raw'] if isinstance(v, str) and len(v) > 1 and v[0] == '0' and '/' not in v)
mixed = collections.Counter(tuple(type(v).__name__ for v in r['raw']) for r in recs)
P('O', f"D4 round-trip RAW→parsed→RAW: cell-exact {rt}/{n} with per-cell type+zero-pad metadata; without metadata {naive}/{n}; row order recovered: {[r['file_row'] for r in reversed(O)]==list(range(2,n+2))}")
P('O', f"D4: raw cell-type patterns={dict(mixed)}; zero-padded numeric strings={lz}")
P('O', "D4 leakage: transition/automaton counts are per B_id block; 'union-within-blocks' pools per-block counts; 'b=1' lines ignore the partition and are labelled.")
keyf = lambda r: r['x']+(r['C'],)
for scope, Rs in [(f"block {i}", [B]) for i, B in enumerate(blocks)]+[("union-within-blocks", blocks), ("b=1 no partition", [O])]:
    for m in (0, 1, 2):
        succ = collections.defaultdict(set); cnt = collections.Counter()
        for R in Rs:
            for i in range(m, len(R)):
                k = tuple(keyf(R[j]) for j in range(i-m, i)); succ[k].add(keyf(R[i])); cnt[k] += 1
        keys = len(succ); coll = sum(1 for v in succ.values() if len(v) > 1); single = sum(1 for v in cnt.values() if v == 1)
        P('O', f"Markov-{m} [{scope}]: transitions={sum(cnt.values())}; keys={keys}; contradicting keys={coll}; keys seen once={single} ({single/keys:.4f})")
def min_factor_dfa(seq):
    sl, link, nxt = [0], [-1], [dict()]; last = 0
    for c in seq:
        cur = len(sl); sl.append(sl[last]+1); link.append(-1); nxt.append({}); p = last
        while p != -1 and c not in nxt[p]: nxt[p][c] = cur; p = link[p]
        if p == -1: link[cur] = 0
        else:
            q = nxt[p][c]
            if sl[p]+1 == sl[q]: link[cur] = q
            else:
                cl = len(sl); sl.append(sl[p]+1); link.append(link[q]); nxt.append(dict(nxt[q]))
                while p != -1 and nxt[p].get(c) == q: nxt[p][c] = cl; p = link[p]
                link[q] = link[cur] = cl
        last = cur
    S = len(sl); cls = [0]*S; k = 1
    while True:
        sig = {}; new = [sig.setdefault((cls[s], tuple(sorted((c, cls[t]) for c, t in nxt[s].items()))), len(sig)) for s in range(S)]
        if len(sig) == k: return S, k
        cls, k = new, len(sig)
for scope, R in [(f"block {i}", B) for i, B in enumerate(blocks)]+[("b=1 no partition", O)]:
    S, q = min_factor_dfa([keyf(r) for r in R])
    P('O', f"S1 Myhill–Nerode minimal DFA of factor language [{scope}]: |Q|={q} (+sink), suffix-automaton states={S}; extremes 1 and |O|={len(R)}; |Q|/|O|={q/len(R):.4f}")
ImX = sorted(set(r['x'] for r in O if inOmega[r['t']])); ImXs = set(ImX)
rev = lambda x: tuple(N+1-v for v in reversed(x))
fx = sum(1 for x in combos.tolist() if tuple(x) == rev(tuple(x)))
P('Ω', f"G1=Z2 reversal x_i→38−x_(7−i) on Ω_x: fixed={fx}; orbits={(nX+fx)//2}; Burnside integral={(nX+fx)%2==0}")
P('O', f"G1 on Im_x: |Im_x|={len(ImX)}; rev-closed={all(rev(x) in ImXs for x in ImX)}; #x with rev(x)∈Im={sum(1 for x in ImX if rev(x) in ImXs)}; fixed in Im={sum(1 for x in ImX if rev(x)==x)}")
perms = list(itertools.permutations(range(K+1))); ok = True; hits = tot = 0
for x in ImX:
    s = tuple(slack(np.array(x)).tolist()); imgs = [tuple(s[p[i]] for i in range(K+1)) for p in perms]
    orb = set(imgs); stab = imgs.count(s)
    ok &= len(orb)*stab == 5040 and len(orb) == math.factorial(7)//math.prod(math.factorial(v) for v in collections.Counter(s).values())
    xo = [tuple(unslack(np.array(o)).tolist()) for o in orb]; hits += sum(1 for y in xo if y in ImXs); tot += len(xo)
P('O', f"G2=S7 on slack vectors (|G|=5040): orbit·stab=|G| for all x∈Im_x: {ok}; Im S7-invariant={hits==tot}; orbit members in Im {hits}/{tot}")
P('Ω', f"G2 on Ω_x: #S7-orbits={len(set(tuple(sorted(r)) for r in comp.tolist()))} (partitions of 31 into ≤7 parts)")
ok3 = True; h3 = t3 = 0; hist = collections.Counter()
for x in ImX:
    imgs = [tuple(sorted(((a*(v % N)+b) % N) or N for v in x)) for a in range(1, N) for b in range(N)]
    orb = set(imgs); stab = imgs.count(x); ok3 &= len(orb)*stab == N*(N-1); hist[len(orb)] += 1
    h3 += sum(1 for y in orb if y in ImXs); t3 += len(orb)
P('O', f"G3=AGL(1,37) on 6-subsets of Z37 (37≡0), |G|=1332: orbit·stab=|G| for all: {ok3}; orbit sizes={dict(hist)}; Im invariant={h3==t3}; members in Im {h3}/{t3}")
vol = L**K/math.factorial(K)
P('Ω', f"Ehrhart: rel. volume Δ_6(31)=31^6/6!={vol:.3f}; C(37,6)={math.comb(L+K,K)}; enumeration={len(comp)}; equal={math.comb(L+K,K)==len(comp)}; points/volume={len(comp)/vol:.4f}; cube [0,31]^7={32**7}; simplex/cube={len(comp)/32**7:.4e}")
def chain_count(lo, hi, order):
    comps, cur = [], [0]
    for k in range(K-1):
        if k in order: cur.append(k+1)
        else: comps.append(cur); cur = [k+1]
    comps.append(cur); total = 1
    for cmp in comps:
        el, eh = [], []
        for i in range(len(cmp)):
            c = [lo[cmp[j]]+(i-j) for j in range(i+1) if lo[cmp[j]] is not None]; el.append(max(c) if c else None)
            c = [hi[cmp[j]]-(j-i) for j in range(i, len(cmp)) if hi[cmp[j]] is not None]; eh.append(min(c) if c else None)
        if None in el+eh: return math.inf
        dp = {v: 1 for v in range(el[0], eh[0]+1)}
        for i in range(1, len(cmp)):
            nd = {}
            for v in range(el[i], eh[i]+1): nd[v] = sum(c for u, c in dp.items() if u < v)
            dp = nd
        total *= sum(dp.values())
    return total
blo, bhi, bord = [1]*K, [N]*K, set(range(K-1))
base = chain_count(blo, bhi, bord)*CMAX
P('Ω', f"S2 baseline via constraint DP={base}; equals enumeration={base==Omega_size}")
res = [(f"x{k+1}<x{k+2}", chain_count(blo, bhi, bord-{k})*CMAX) for k in range(K-1)]
for i in range(K):
    lo = blo.copy(); lo[i] = None; res.append((f"x{i+1}≥1", chain_count(lo, bhi, bord)*CMAX))
    hi = bhi.copy(); hi[i] = None; res.append((f"x{i+1}≤37", chain_count(blo, hi, bord)*CMAX))
res += [("Σs=31 (x-rep)", base), ("C≥1", math.inf), ("C≤7", math.inf)]
for nm, v in res: P('Ω', f"S2 remove {nm}: |Ω|={v}; strictly larger={v>base}")
P('Ω', "S2 slack-rep (s∈Z^7; s_i≥0 ×7; Σs=31; C∈[1,7]): removing any one → unbounded set (∞) → every constraint irredundant in slack-rep.")
txt = "\n".join(out)+"\n"
open('results.txt', 'w').write(txt); print(txt)
print("OUTPUT sha256 =", hashlib.sha256(txt.encode()).hexdigest())
