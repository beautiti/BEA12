def main():
    print("T08 -- E_supp and Ehrhart")
    np.set_printoptions(linewidth=250, threshold=100000)
    F = np.array([[comb(v - 1, k) * comb(37 - v, 5 - k) for v in range(1, 38)] for k in range(6)], dtype=np.int64)
    D = enum_delta(37)
    Ee = np.zeros((6, 37), dtype=np.int64)
    for k in range(6):
        Ee[k] = np.bincount(D[:, k].astype(np.int64), minlength=38)[1:38]
    print("E_supp (formula), rows k=0..5, columns v=1..37:")
    for k in range(6): print("  k=%d:" % k, F[k].tolist())
    print("E_supp (enumeration):")
    for k in range(6): print("  k=%d:" % k, Ee[k].tolist())
    print("differing cells =", int((F != Ee).sum()))
    print("row sums (formula) =", F.sum(1).tolist())
    print("row sums (enum)    =", Ee.sum(1).tolist())
    print("column sums (formula) =", F.sum(0).tolist())
    print("column sums (enum)    =", Ee.sum(0).tolist())
    print("C(36,5) =", comb(36, 5))
    print("C(37,6) =", comb(37, 6))
    t = 31
    L = comb(t + 6, 6)
    # direct DP count of lattice points y in Z^6_{>=0}, sum(y) <= t
    ways = [1] + [0] * t
    for _ in range(6):
        new = [0] * (t + 1)
        for s_ in range(t + 1):
            new[s_] = sum(ways[: s_ + 1])
        ways = new
    Ldp = sum(ways)
    print("Ehrhart L(31) = C(37,6) formula =", L, "; DP lattice count =", Ldp)
    print("|Delta| (enumeration) =", len(D), "; L(31)==|Delta|:", L == len(D))
