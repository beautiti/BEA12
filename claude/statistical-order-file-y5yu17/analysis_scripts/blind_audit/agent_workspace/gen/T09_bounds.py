def main():
    xl, sp = get_args()
    print("T09 -- bounds")
    D = enum_delta(37).astype(np.int64)
    for k, c in enumerate(COLS6):
        print(f"Delta {c}: min={D[:, k].min()} max={D[:, k].max()}")
    sm = D.sum(1)
    print("Delta row sum: min =", sm.min(), " max =", sm.max())
    df, segs, issues = load_data(xl, sp, verbose=False)
    s = seg_rows(df, "S11")
    X = s[COLS6].to_numpy(dtype=np.int64)
    print("S11 n =", len(X))
    for k, c in enumerate(COLS6):
        print(f"S11 {c}: min={X[:, k].min()} max={X[:, k].max()}")
    A = s["Abc"].to_numpy(dtype=np.int64)
    print(f"S11 Abc: min={A.min()} max={A.max()}")
    rs = X.sum(1).astype(float)
    print("S11 row sum: min =", int(rs.min()), " max =", int(rs.max()), " mean = %.12f" % rs.mean(),
          " std(ddof=0) = %.12f" % rs.std(ddof=0), " std(ddof=1) = %.12f" % rs.std(ddof=1))
    q = int((D[:, 0] > 23).sum())
    print("Delta tuples with Q > 23 (enumeration) =", q, "; C(13,6) =", comb(13, 6), "match:", q == comb(13, 6),
          "; C(14,6) =", comb(14, 6), "match:", q == comb(14, 6))
    yy = int((D[:, 5] < 11).sum())
    print("Delta tuples with y < 11 (enumeration) =", yy, "; C(10,6) =", comb(10, 6), "match:", yy == comb(10, 6))
    print("States (x7): Q>23 ->", 7 * q, "; 7*C(13,6) =", 7 * comb(13, 6), "; 7*C(14,6) =", 7 * comb(14, 6))
    print("States (x7): y<11 ->", 7 * yy, "; 7*C(10,6) =", 7 * comb(10, 6))
