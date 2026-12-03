def main():
    xl, sp = get_args()
    df, segs, issues = load_data(xl, sp, verbose=False)
    s = seg_rows(df, "S11")
    X = s[COLS6].to_numpy(dtype=np.int64); A = s["Abc"].to_numpy(dtype=np.int64); n = len(X)
    print("T18 -- D2, rigidity, shift; S11 n =", n)
    D2 = np.array([[1, -2, 1, 0, 0, 0], [0, 1, -2, 1, 0, 0], [0, 0, 1, -2, 1, 0], [0, 0, 0, 1, -2, 1]], dtype=np.int64)
    print("D2 =\n", D2)
    V = (X @ D2.T).ravel()
    print(f"D2 x over S11 ({V.size} values): mean = {V.mean():.12f} min = {V.min()} max = {V.max()}")
    dx = set(map(tuple, X.tolist()))
    rk = {rank_x(x) for x in dx}
    print("distinct x in S11 =", len(dx), "; distinct rank among them =", len(rk))
    D = enum_delta(37).astype(np.int64)
    R = rank_np(D)
    print("rank injective on Delta: distinct ranks =", len(np.unique(R)), "of", len(D), "; ranks == 0..|Delta|-1:", bool(np.array_equal(np.sort(R), np.arange(len(D)))))
    dxa = set(tuple(x) + (a,) for x, a in zip(X.tolist(), A.tolist()))
    zs = {7 * rank_x(k[:6]) + k[6] - 1 for k in dxa}
    print("distinct (x,Abc) in S11 =", len(dxa), "; distinct z among them =", len(zs))
    tot = 7 * len(D)
    Zall = (7 * R[:, None] + np.arange(7)[None, :]).ravel()
    print("z injective on D: distinct z =", len(np.unique(Zall)), "of", tot, "; z covers 0..|D|-1:", bool(Zall.min() == 0 and Zall.max() == tot - 1 and len(np.unique(Zall)) == tot))
    sm = D.sum(1)
    for k in range(6):
        others = np.delete(D, k, axis=1)
        key = sm.copy()
        for j in range(5): key = key * 64 + others[:, j]
        nu = len(np.unique(key))
        rec = sm - others.sum(1)
        print(f"omit {COLS6[k]}: distinct (5 coords + sum) keys = {nu} of {len(D)}; recovered coordinate errors = {int((rec != D[:, k]).sum())}")
    N = tot
    visited = bytearray(N); cycles = 0; lengths = {}
    for st in range(N):
        if visited[st]: continue
        cycles += 1; L = 0; c = st
        while not visited[c]:
            visited[c] = 1; L += 1; c = c + 1
            if c == N: c = 0
        lengths[L] = lengths.get(L, 0) + 1
    print("T(z)=(z+1) mod |D|: number of cycles =", cycles, "; cycle lengths {length: count} =", lengths, "; gcd(1,|D|) =", math.gcd(1, N))
    zlist = [7 * rank_x(x) + a - 1 for x, a in zip(X.tolist(), A.tolist())]
    from collections import Counter
    c = Counter(zlist)
    rep = {k: v for k, v in c.items() if v > 1}
    print("repeated z values in S11:", len(rep), "values;", sum(v - 1 for v in rep.values()), "extra occurrences")
    for k, v in rep.items():
        x, a = unrank(k, 7)
        print("   z =", k, "count", v, "x =", x, "Abc =", a, "dates", [str(s['date'][i]) for i in range(n) if zlist[i] == k])
