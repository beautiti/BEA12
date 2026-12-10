def main():
    xl, sp = get_args()
    df, segs, issues = load_data(xl, sp, verbose=False)
    s = seg_rows(df, "S11"); n = len(s)
    print("T11 -- S11 marginals, n =", n)
    X = s[COLS6].to_numpy(dtype=np.int64)
    for k, c in enumerate(COLS6):
        v = X[:, k].astype(float)
        mn, mx = int(X[:, k].min()), int(X[:, k].max())
        unobs = sorted(set(range(mn, mx + 1)) - set(X[:, k].tolist()))
        print(f"{c}: mean={v.mean():.12f} std ddof0={v.std(ddof=0):.12f} ddof1={v.std(ddof=1):.12f} min={mn} max={mx} "
              f"theoretical mean {k + 1}*38/7={(k + 1) * 38 / 7:.12f} unobserved in [min,max]={unobs}")
    G = G_np(X)
    for j in range(7):
        g = G[:, j].astype(float)
        print(f"g{j + 1}: mean={g.mean():.12f} min={int(G[:, j].min())} max={int(G[:, j].max())}")
    from collections import Counter
    c2 = Counter(map(tuple, X[:, :2].tolist()))
    c3 = Counter(map(tuple, X[:, :3].tolist()))
    print("distinct (Q,W) pairs =", len(c2), "of C(37,2) =", comb(37, 2), "; max pair frequency =", max(c2.values()),
          "; pairs at max:", [k for k, v in c2.items() if v == max(c2.values())])
    print("distinct (Q,W,E) triples =", len(c3), "of C(37,3) =", comb(37, 3), "; max triple frequency =", max(c3.values()),
          "; triples at max:", [k for k, v in c3.items() if v == max(c3.values())])
