def main():
    xl, sp = get_args()
    print("T01 -- cardinalities (N_A=37, K=7 for S11; read from segments.csv)")
    segs = load_segments(sp)
    s11 = [s for s in segs if s["segment"] == "S11"][0]
    N, K = s11["N_A"], s11["K"]
    print("N_A =", N, " K =", K)
    cnt = 0
    for _ in itertools.combinations(range(1, N + 1), 6): cnt += 1
    print("|Delta| by full enumeration (itertools.combinations) =", cnt)
    cnt2 = 0
    for q in range(1, N + 1):
        for w in range(q + 1, N + 1):
            for e in range(w + 1, N + 1):
                for r in range(e + 1, N + 1):
                    nt = N - r  # choices T<y from r+1..N
                    cnt2 += nt * (nt - 1) // 2
    print("|Delta| by nested-loop enumeration =", cnt2)
    print("C(37,6) =", comb(N, 6))
    print("|Delta| enumeration == C(37,6):", cnt == comb(N, 6))
    kset = list(range(1, K + 1))
    print("|K| = |{1..%d}| =" % K, len(kset))
    dcount = 0
    for a in kset: dcount += cnt
    print("|D| enumeration-based (sum over Abc of enumerated |Delta|) =", dcount)
    print("|D| = 7*C(37,6) =", K * comb(N, 6))
    print("equal:", dcount == K * comb(N, 6))
