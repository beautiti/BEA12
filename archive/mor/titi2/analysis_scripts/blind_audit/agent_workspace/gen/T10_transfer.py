def main():
    xl, sp = get_args()
    df, segs, issues = load_data(xl, sp)
    s = seg_rows(df, "S11"); n = len(s)
    print("T10 -- transfer tests on S11, n =", n)
    X = s[COLS6].to_numpy(dtype=np.int64); A = s["Abc"].to_numpy(dtype=np.int64)
    K = 7
    rk = np.array([rank_x(x) for x in X], dtype=np.int64)
    z = K * rk + (A - 1)
    G = G_np(X); S = S_np(X)
    idx = np.arange(n)
    parts = [
        ("halves A: first 874", idx[:874]), ("halves A: last 875", idx[874:]),
        ("halves B: first 875", idx[:875]), ("halves B: last 874", idx[875:]),
        ("parity 0-based: even", idx[idx % 2 == 0]), ("parity 0-based: odd", idx[idx % 2 == 1]),
        ("parity 1-based: even", idx[(idx + 1) % 2 == 0]), ("parity 1-based: odd", idx[(idx + 1) % 2 == 1]),
        ("thirds: 0..582", idx[0:583]), ("thirds: 583..1165", idx[583:1166]), ("thirds: 1166..n-1", idx[1166:]),
    ]
    print("(note: 'last 875' / 'last 874' are taken as the remaining rows after the first part)")
    for lab, p in parts:
        zz = z[p].astype(float)
        print(f"{lab}: n={len(p)} sumG set={sorted(set(G[p].sum(1).tolist()))} sumS set={sorted(set(S[p].sum(1).tolist()))} "
              f"mean z={zz.mean():.12f} std z ddof0={zz.std(ddof=0):.12f} ddof1={zz.std(ddof=1):.12f} "
              f"mean rowsum={X[p].sum(1).mean():.12f} mean rank={rk[p].astype(float).mean():.12f}")
