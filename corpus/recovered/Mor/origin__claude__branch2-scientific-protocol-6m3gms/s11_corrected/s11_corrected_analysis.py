"""S11 only. State space D = {s in Z>=0^7 : sum s = 31} x {1..7} (s = slack vector of x, C = Abc).
Time = the date, a variable: a transition is from one observation date d to the next observation date d', and the
two dates enter through their calendar features (weekday of d and of d', month, year). No time-homogeneity is assumed:
every law is fitted separately per calendar context. No Markov assumption beyond what each test states explicitly.
  P1  conservation / level-set laws on transitions, two-sided (in L and avoid L), per calendar context, exact |L| over D, MDL
  P2  static level-set laws phi(s(d)) = g(calendar context of d), two-sided, MDL
  P3  order preservation on the product order of D (x<=x' and C<=C'), per context, global and local references
  P4  lattice homomorphism on the product order, per context, testability + local reference
  P5  operators per context: S7 on s, mu, and polynomial maps of degree 1..7 over F37 on the elements of x; maps on C
  P6  calibration, planted laws spread over the whole time axis (not at the start)
No probability model, no sampling, no randomness. Usage: python3 -I s11_corrected_analysis.py <raw.xlsx>"""
import sys, hashlib, itertools, json, math, warnings, collections
from math import comb, log2, lgamma
from fractions import Fraction
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
O = {}; raw = sys.argv[1]; O["raw_sha256"] = hashlib.sha256(open(raw, "rb").read()).hexdigest()
df = pd.read_excel(raw); df.columns = ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"]
df["date"] = pd.to_datetime(df["date"], dayfirst=True, format="mixed"); d = df.sort_values("date").reset_index(drop=True)
ok = (d.Abc <= 7).to_numpy(); i0 = len(d) - 1
while i0 >= 0 and ok[i0]: i0 -= 1
s11 = d.iloc[i0 + 1:].reset_index(drop=True)
X = s11[list("QWERTy")].to_numpy(np.int64); C = s11.Abc.to_numpy(np.int64); n = len(s11)
DATES = list(s11.date.dt.date); DAY = np.array([t.toordinal() for t in DATES]); assert (np.diff(DAY) > 0).all()
WD = np.array([t.weekday() for t in DATES]); MON = np.array([t.month for t in DATES]); YR = np.array([t.year for t in DATES])
def slack(A): return np.column_stack([A[:, 0] - 1] + [A[:, k+1] - A[:, k] - 1 for k in range(5)] + [37 - A[:, 5]])
def esym(A):
    E = np.ones((len(A), 1), dtype=np.int64)
    for k in range(6):
        v = A[:, k:k+1] % 37; E = np.concatenate([E, np.zeros((len(A), 1), dtype=np.int64)], 1); E[:, 1:] = (E[:, 1:] - v * E[:, :-1]) % 37
    return E[:, 1:]
rank = lambda A: (A - np.arange(1, 7)).sum(1)
S = slack(X); DL = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int64); SD = slack(DL)
NX = len(DL); ND = 7 * NX
log2C = lambda a, b: (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / math.log(2)
THR = log2(200)
src = np.arange(n - 1); tgt = np.arange(1, n)                       # transitions d -> next observation date d'
CTX = {"none": np.zeros(n - 1, int), "weekday pair": WD[src] * 7 + WD[tgt],
       "weekday pair x month": (WD[src] * 7 + WD[tgt]) * 13 + MON[tgt], "weekday pair x year": (WD[src] * 7 + WD[tgt]) * 3000 + YR[tgt]}
O["S11"] = dict(n=n, first=str(DATES[0]), last=str(DATES[-1]), transitions=n - 1,
                weekday_pairs={f"{a}->{b}": int(v) for (a, b), v in collections.Counter(zip(WD[src], WD[tgt])).most_common()})
# ---------------- candidate functions phi: D -> Z_m with exact level-set sizes over D ----------------
xparts = {"rank": (rank(DL), rank(X)), "sum_x": (DL.sum(1), X.sum(1))}
for j in range(7): xparts[f"s{j}"] = (SD[:, j], S[:, j])
ED, EX = esym(DL), esym(X)
fam = []
for m in range(2, 38):
    for nm, (aD, aX) in xparts.items():
        cx = np.bincount(aD % m, minlength=m)
        for al in range(0, min(m, 8)):
            cnt = np.zeros(m, dtype=np.int64)
            for c in range(1, 8): cnt += np.roll(cx, (al * c) % m)
            fam.append((f"({nm} + {al}*C) mod {m}" if al else f"{nm} mod {m}", m, cnt, (aX + al * C) % m))
for m in range(2, 8):
    fam.append((f"C mod {m}", m, np.array([sum(1 for c in range(1, 8) if c % m == v) * NX for v in range(m)]), C % m))
for k in range(6): fam.append((f"e{k+1} mod 37", 37, np.bincount(ED[:, k], minlength=37) * 7, EX[:, k]))
O["candidate_functions"] = len(fam)
LG = np.array([lgamma(i + 1) for i in range(n + 2)])
def law_gain(base, val, cnt, m, ctx, mode, R):
    """target value t = (base + delta[context]) mod m, delta chosen per context; mode 'in': val == t; 'out': val != t.
    Code length of phi(target state) inside D per item: in-law -> log2|L| (in) or log2(|D|-|L|) (out); exception -> the
    other set; per context log2(N+1) + log2 C(N,k) for exception positions and log2 m for delta. Vectorized over contexts."""
    with np.errstate(divide="ignore"):
        lin = np.where(cnt > 0, np.log2(np.maximum(cnt, 1)), -np.inf); lout = np.where(cnt < ND, np.log2(np.maximum(ND - cnt, 1)), -np.inf)
    _, gi = np.unique(ctx, return_inverse=True); G = gi.max() + 1; Ng = np.bincount(gi, minlength=G)
    best = np.full(G, -np.inf); bestk = np.zeros(G, int)
    for dl in range(m):
        tv = (base + dl) % m; hit = val == tv
        law = hit if mode == "in" else ~hit
        item = np.where(hit, lin[val], lout[tv]) if mode == "in" else np.where(hit, lin[val], lout[tv])
        bits = np.bincount(gi, weights=item, minlength=G) if np.isfinite(item).all() else np.array(
            [item[gi == g].sum() for g in range(G)])
        k = np.bincount(gi, weights=(~law).astype(float), minlength=G).astype(int)
        L = bits + np.log2(Ng + 1) + (LG[Ng] - LG[k] - LG[Ng - k]) / math.log(2) + log2(m)
        gg = Ng * log2(ND) - L
        upd = gg > best; best[upd] = gg[upd]; bestk[upd] = k[upd]
    if not np.isfinite(best).all(): return None
    return float(best.sum() - log2(R)), int(bestk.sum()), int(Ng.sum())
def scan(base_of, val_of, ctxs, label):
    R = len(fam) * len(ctxs) * 2; out = []
    for nm, m, cnt, vals in fam:
        base = base_of(vals, m); val = val_of(vals)
        for cn, cv in ctxs.items():
            for mode in ("in", "out"):
                r = law_gain(base, val, cnt, m, cv, mode, R)
                if r is not None: out.append(dict(phi=nm, context=cn, mode=mode, net_gain_bits=float(r[0]), exceptions=r[1], items=r[2]))
    out.sort(key=lambda r: -r["net_gain_bits"])
    return dict(hypotheses_R=R, log2R=log2(R), threshold=f"net gain >= {THR:.3f} bits after log2 R",
                exact_laws=[r for r in out if r["exceptions"] == 0][:10], passing=[r for r in out if r["net_gain_bits"] >= THR][:20], top5=out[:5])
# P1: conservation along transitions: phi(s(d')) = phi(s(d)) + delta(context), or avoids that value
O["P1_conservation_on_transitions"] = scan(lambda v, m: v[src], lambda v: v[tgt], CTX, "P1")
# P2: static: phi(s(d)) = g(context of d), or avoids it
SCTX = {"none": np.zeros(n, int), "weekday": WD, "month": MON, "year": YR}
O["P2_static_level_sets"] = scan(lambda v, m: np.zeros(n, int), lambda v: v, SCTX, "P2")
# ---------------- P3 / P4: order and homomorphism on the product order, per weekday-pair context ----------------
pp = Fraction(1)
for a_ in range(1, 7):
    for b_ in range(1, 32):
        for c_ in range(1, 3): pp *= Fraction(a_ + b_ + c_ - 1, a_ + b_ + c_ - 2)
p_glob = float(pp) / NX ** 2 * (28 / 49)                              # share of ordered pairs in D x D (product order)
Z = np.column_stack([X, C])                                          # product order: all 7 coordinates <=
ordres = []; homres = []
for g in np.unique(CTX["weekday pair"]):
    sel = np.nonzero(CTX["weekday pair"] == g)[0]
    if len(sel) < 3: continue
    A = Z[src[sel]]; B = Z[tgt[sel]]
    le = (A[:, None, :] <= A[None, :, :]).all(2); np.fill_diagonal(le, False)
    tle = (B[:, None, :] <= B[None, :, :]).all(2); tge = (B[:, None, :] >= B[None, :, :]).all(2)
    np.fill_diagonal(tle, False)
    loc = tle.sum() / (len(sel) * (len(sel) - 1))                    # local reference: ordered pairs among observed targets
    ordres.append(dict(context=int(g), transitions=len(sel), comparable_sources=int(le.sum()), preserved=int((le & tle).sum()),
                       reversed=int((le & tge).sum()), local_reference=float(loc), global_reference=p_glob))
    dsrc = {tuple(r): k for k, r in enumerate(A)}; dtgt = {tuple(r): k for k, r in enumerate(B)}
    tst = ok_ = 0; ref_hits = ref_tot = 0
    for u in range(len(sel)):
        for w in range(u + 1, len(sel)):
            for op in (np.minimum, np.maximum):
                k = dsrc.get(tuple(op(A[u], A[w])))
                if k is not None and k not in (u, w):
                    tst += 1; ok_ += int(tuple(op(B[u], B[w])) == tuple(B[k]))
                kt = dtgt.get(tuple(op(B[u], B[w])))
                ref_tot += 1; ref_hits += int(kt is not None and kt not in (u, w))
    homres.append(dict(context=int(g), transitions=len(sel), testable=tst, satisfied=ok_,
                       local_reference_share=ref_hits / ref_tot if ref_tot else None))
O["P3_order_product"] = dict(per_context=ordres, totals=dict(comparable=sum(r["comparable_sources"] for r in ordres),
    preserved=sum(r["preserved"] for r in ordres), reversed=sum(r["reversed"] for r in ordres)))
O["P4_homomorphism_product"] = dict(per_context=homres, testable=sum(r["testable"] for r in homres), satisfied=sum(r["satisfied"] for r in homres),
    verdict_rule="testable == 0 -> not decidable; satisfied == testable > 0 -> homomorphism; else not")
# ---------------- P5: operators per context ----------------
F = 37; POW = np.array([[pow(v, k, F) for k in range(8)] for v in range(F)], dtype=np.int64)   # v^k mod 37
lab = lambda A: A % 37                                                                     # label 37 -> 0
def poly_search(Asets, Bsets, deg, anchors):
    """largest number of transitions (A_i -> B_i, as sets in F37) explained by ONE polynomial of degree <= deg"""
    N = len(Asets); Bsorted = np.sort(Bsets, 1); best = (0, None)
    checks = sorted(set(int(round(q)) for q in np.linspace(0, N - 1, min(N, 40))))
    for a in anchors:
        Av = Asets[a]; V = POW[Av][:, :deg + 1]
        for perm in itertools.permutations(Bsets[a].tolist()):
            rhs = np.array(perm)
            M = np.concatenate([V, rhs[:, None]], 1) % F; r = 0; piv = []
            Mm = M.copy()
            for col in range(deg + 1):
                p = next((i for i in range(r, 6) if Mm[i, col] % F), None)
                if p is None: continue
                Mm[[r, p]] = Mm[[p, r]]; Mm[r] = Mm[r] * pow(int(Mm[r, col]), F - 2, F) % F
                for i in range(6):
                    if i != r and Mm[i, col]: Mm[i] = (Mm[i] - Mm[i, col] * Mm[r]) % F
                piv.append(col); r += 1
            if any(Mm[i, deg + 1] % F for i in range(r, 6)): continue                         # inconsistent
            free = [c for c in range(deg + 1) if c not in piv]
            base = np.zeros(deg + 1, dtype=np.int64)
            for i, c in enumerate(piv): base[c] = Mm[i, deg + 1]
            dirs = []
            for f_ in free:
                vec = np.zeros(deg + 1, dtype=np.int64); vec[f_] = 1
                for i, c in enumerate(piv): vec[c] = (-Mm[i, f_]) % F
                dirs.append(vec)
            if dirs:
                grid = np.array(list(itertools.product(range(F), repeat=len(dirs))))
                coefs = (base[None, :] + grid @ np.array(dirs)) % F
            else:
                coefs = base[None, :]
            tables = (coefs @ POW[:, :deg + 1].T) % F                                          # candidates x 37
            pre = np.zeros(len(coefs), dtype=np.int64)
            for i in checks:
                if i == a: continue
                pre += (np.sort(tables[:, Asets[i]], 1) == Bsorted[i]).all(1)
            keep = np.nonzero(pre > 0)[0]
            if len(keep) == 0:                                  # no candidate explains any check transition besides the anchor
                if best[0] < 1: best = (1, coefs[0].tolist())
                continue
            cnt = np.zeros(len(keep), dtype=np.int64)
            for i in range(N):
                cnt += (np.sort(tables[keep][:, Asets[i]], 1) == Bsorted[i]).all(1)
            j = int(cnt.argmax())
            if cnt[j] > best[0]: best = (int(cnt[j]), coefs[keep[j]].tolist())
    return best
opres = []
for g in np.unique(CTX["weekday pair"]):
    sel = np.nonzero(CTX["weekday pair"] == g)[0]; N = len(sel)
    if N < 20: continue
    As = lab(X[src[sel]]); Bs = lab(X[tgt[sel]])
    anchors = [int(round(q)) for q in np.linspace(0, N - 1, 6)]                               # spread over the whole time axis
    polys = {}
    for deg in range(1, 8):
        k, co = poly_search(As, Bs, deg, anchors)
        cost = (deg + 1) * log2(F) + log2(N + 1) + log2C(N, k) + log2(7 * sum(F ** (dd + 1) for dd in range(1, 8)))
        polys[deg] = dict(max_explained=k, coefficients=co, net_gain_bits=float(k * log2(NX) - cost))
    s7 = collections.Counter()
    for a, b in zip(S[src[sel]], S[tgt[sel]]):
        if sorted(a) == sorted(b):
            for p in itertools.permutations(range(7)):
                if (a[list(p)] == b).all(): s7[p] += 1
    mu = int(sum((a[::-1] == b).all() for a, b in zip(S[src[sel]], S[tgt[sel]])))
    cmap = collections.Counter(zip(C[src[sel]], C[tgt[sel]])); expl = sum(max(v for (a2, b2), v in cmap.items() if a2 == a) for a in set(C[src[sel]]))
    opres.append(dict(context=int(g), transitions=N, polynomial_F37_on_elements=polys,
                      best_S7=s7.most_common(1)[0][1] if s7 else 0, mu=mu, C_function_best_explained=int(expl),
                      C_function_net_gain_bits=float(expl * log2(7) - 7 * log2(7) - log2(N + 1) - log2C(N, expl))))
O["P5_operators_per_context"] = opres
# ---------------- P6: calibration, planted laws spread over the whole time axis ----------------
def spread(N, p): return np.unique(np.floor(np.arange(int(round(N * p))) / p).astype(int)) if p > 0 else np.array([], int)
cal1 = {}
nm_t = "(sum_x + 1*C) mod 7"; m_t, cnt_t = next((m, c) for nm, m, c, v in fam if nm == nm_t)
for p in (1.0, 0.75, 0.5, 0.25, 0.10, 0.0):
    Cp = C.copy()
    for j in spread(n - 1, p):                                       # make (sum x + C) conserved on transition j
        v = (X[j].sum() + Cp[j] - X[j + 1].sum()) % 7; Cp[j + 1] = 7 if v == 0 else v
    vals = (X.sum(1) + Cp) % 7
    r = law_gain(vals[src], vals[tgt], cnt_t, m_t, CTX["none"], "in", len(fam) * len(CTX) * 2)
    cal1[str(p)] = dict(net_gain_bits=float(r[0]), exceptions=r[1], detected=bool(r[0] >= THR))
cal2 = {}
g0 = collections.Counter(CTX["weekday pair"]).most_common(1)[0][0]; sel = np.nonzero(CTX["weekday pair"] == g0)[0]; N = len(sel)
for p in (1.0, 0.5, 0.25, 0.10, 0.0):
    As = lab(X[src[sel]]); Bs = lab(X[tgt[sel]]).copy()
    for j in spread(N, p): Bs[j] = np.sort(np.array([pow(int(v), 5, F) for v in As[j]]))   # plant P(v) = v^5 (a permutation of F37)
    anchors = [int(round(q)) for q in np.linspace(0, N - 1, 6)]
    k, co = poly_search(As, Bs, 5, anchors)
    cost = 6 * log2(F) + log2(N + 1) + log2C(N, k) + log2(7 * sum(F ** (dd + 1) for dd in range(1, 8)))
    cal2[str(p)] = dict(max_explained=k, planted=len(spread(N, p)), coefficients=co, net_gain_bits=float(k * log2(NX) - cost),
                        recovered_x5=co == [0, 0, 0, 0, 0, 1], detected=bool(k * log2(NX) - cost >= THR))
O["P6_calibration"] = dict(P1_planted_conservation=dict(law=nm_t + " conserved on transitions", spread="evenly over all transitions", results=cal1),
                           P5_planted_polynomial=dict(law="x -> {v^5 : v in x} over F37", context=int(g0), spread="evenly over the context", results=cal2))
json.dump(O, open("s11_corrected_output.json", "w"), indent=1, ensure_ascii=False, default=str)
print(json.dumps(O, indent=1, ensure_ascii=False, default=str))
