def interval_elems(x, y):
    rngs = [range(x[k], y[k] + 1) for k in range(6)]
    out = [w for w in itertools.product(*rngs) if all(w[k] < w[k + 1] for k in range(5))]
    return out

def mobius(x, y):
    el = interval_elems(x, y)
    el.sort(key=lambda w: (sum(w), w))
    E = np.array(el, dtype=np.int64)
    m = len(el)
    leq = (E[:, None, :] <= E[None, :, :]).all(2)  # leq[i,j]: el_i <= el_j
    mu = np.zeros(m, dtype=np.int64)
    mu[0] = 1  # el[0] == x
    for j in range(1, m):
        mask = leq[:j, j]
        mu[j] = -int(mu[:j][mask].sum())
    yi = el.index(tuple(y))
    return int(mu[yi]), m

def main():
    xl, sp = get_args()
    df, segs, issues = load_data(xl, sp, verbose=False)
    s = seg_rows(df, "S11")
    X = s[COLS6].to_numpy(dtype=np.int64)
    print("T17 -- lattice (Delta, componentwise <=)")
    n = len(X); fails_m = 0; fails_j = 0; pairs = 0
    for i in range(n):
        Mn = np.minimum(X[i], X[i:]); Mx = np.maximum(X[i], X[i:])
        fails_m += int((~in_delta_np(Mn)).sum()); fails_j += int((~in_delta_np(Mx)).sum()); pairs += len(Mn)
    print(f"(a) S11 all pairs (i<=j incl. i=j): pairs={pairs}, meet not in Delta={fails_m}, join not in Delta={fails_j}")
    D = enum_delta(37).astype(np.int64)
    rng = np.random.default_rng(12345)
    i1 = rng.integers(0, len(D), 10 ** 6); i2 = rng.integers(0, len(D), 10 ** 6)
    Mn = np.minimum(D[i1], D[i2]); Mx = np.maximum(D[i1], D[i2])
    print(f"(b) 10^6 random pairs (seed 12345): meet not in Delta={int((~in_delta_np(Mn)).sum())}, join not in Delta={int((~in_delta_np(Mx)).sum())}")
    r = (D - np.arange(1, 7)).sum(1)
    print("r(x)=sum(x_k-k): min =", r.min(), " max =", r.max())
    bot = D[np.argmin(r)]; top = D[np.argmax(r)]
    print("bottom =", bot.tolist(), " colex rank =", rank_x(bot), "; top =", top.tolist(), " colex rank =", rank_x(top))
    print("elements attaining min r:", int((r == r.min()).sum()), "; max r:", int((r == r.max()).sum()))
    bases = [(1, 2, 3, 4, 5, 6), (5, 6, 7, 8, 9, 10), (3, 4, 10, 11, 20, 21), (1, 4, 7, 10, 13, 16), (2, 17, 19, 21, 26, 31),
             (10, 11, 12, 20, 25, 30), (30, 31, 32, 33, 34, 35)]
    tested = 0; dis = []; sizes_ok = [0, 0]; sizes_bad = [0, 0]
    for x in bases:
        for d in itertools.product((0, 1, 2), repeat=6):
            y = tuple(x[k] + d[k] for k in range(6))
            if not (y[5] <= 37 and all(y[k] < y[k + 1] for k in range(5))): continue
            mu, size = mobius(x, y)
            claim = (-1) ** sum(d) if all(v in (0, 1) for v in d) else 0
            tested += 1
            if mu != claim: dis.append((x, y, mu, claim))
            prod = 1
            for k in range(6): prod *= (y[k] - x[k] + 1)
            cond = all(x[k + 1] > y[k] for k in range(5))
            g = sizes_ok if cond else sizes_bad
            if size == prod: g[0] += 1
            else: g[1] += 1
    print("bases:", bases)
    print("Mobius intervals tested =", tested, "; disagreements with claimed formula =", len(dis))
    for e in dis[:10]: print("   x=%s y=%s mu(recursion)=%d mu(claim)=%d" % e)
    print("interval size |[x,y]| vs prod(y_k-x_k+1):")
    print("   group x_{k+1} > y_k for all k: agree =", sizes_ok[0], " disagree =", sizes_ok[1])
    print("   group condition fails:          agree =", sizes_bad[0], " disagree =", sizes_bad[1])
