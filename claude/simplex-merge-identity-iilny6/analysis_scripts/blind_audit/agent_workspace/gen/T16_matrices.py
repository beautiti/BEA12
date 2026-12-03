from fractions import Fraction
def bareiss_det(M):
    M = [list(map(int, r)) for r in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if sw is None: return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def frac_rank(M):
    M = [[Fraction(int(v)) for v in r] for r in M]
    rows, cols = len(M), len(M[0]); r = 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        if r == rows: break
    return r

def main():
    xl, sp = get_args()
    df, segs, issues = load_data(xl, sp, verbose=False)
    s = seg_rows(df, "S11"); n = len(s)
    print("T16 -- matrices on S11, n =", n)
    X = s[COLS6].to_numpy(dtype=np.int64); A = s["Abc"].to_numpy(dtype=np.int64)
    Xc = np.column_stack([X, A])
    print("X_coord shape", Xc.shape, "rank (numpy) =", np.linalg.matrix_rank(Xc.astype(float)), "rank (exact) =", frac_rank(Xc.tolist()))
    M7 = Xc[:7]
    print("first 7 rows:\n", M7)
    print("det first 7 rows exact (Bareiss) =", bareiss_det(M7.tolist()))
    print("det first 7 rows float =", repr(float(np.linalg.det(M7.astype(float)))))
    Minc = np.zeros((n, 37), dtype=np.int64)
    for i in range(n): Minc[i, X[i] - 1] = 1
    print("M_inc rank (numpy) =", np.linalg.matrix_rank(Minc.astype(float)), "; rank (exact) =", frac_rank(Minc.tolist()))
    print("M_inc row sums set =", sorted(set(Minc.sum(1).tolist())))
    sv = np.linalg.svd(Minc.astype(float), compute_uv=False)
    print("M_inc singular values (all 37):")
    for i, v in enumerate(sv): print(f"  sigma_{i + 1} = {v:.15g}")
    print("top 5 =", [float("%.15g" % v) for v in sv[:5]])
    print("min =", "%.15g" % sv.min())
    Mabc = np.zeros((n, 7), dtype=np.int64)
    Mabc[np.arange(n), A - 1] = 1
    print("M_abc shape", Mabc.shape, "rank =", np.linalg.matrix_rank(Mabc.astype(float)), "; column sums =", Mabc.sum(0).tolist())
    Mf = np.hstack([Minc, Mabc])
    print("M_full shape", Mf.shape, "rank (numpy) =", np.linalg.matrix_rank(Mf.astype(float)), "; rank (exact) =", frac_rank(Mf.tolist()))
    chk = Minc @ np.ones(37, dtype=np.int64) - 6 * (Mabc @ np.ones(7, dtype=np.int64))
    print("M_inc 1_37 - 6 M_abc 1_7 == 0 for all rows:", bool((chk == 0).all()), "; nonzero entries =", int((chk != 0).sum()))
