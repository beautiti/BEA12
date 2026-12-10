def main():
    xl, sp = get_args()
    df, segs, issues = load_data(xl, sp)
    s = seg_rows(df, "S11")
    n = len(s)
    print("T05 -- filters on S11, n =", n)
    X = s[COLS6].to_numpy(dtype=np.int64)
    A = s["Abc"].to_numpy(dtype=np.int64)
    Q, W, E, R, T, Y = X.T
    G = G_np(X); S = S_np(X)
    inc = in_delta_np(X)
    phi = inc & (A >= 1) & (A <= 7) & (G.sum(1) == 36) & (S.sum(1) == 31)
    keys = [tuple(r) + (a,) for r, a in zip(X.tolist(), A.tolist())]
    from collections import Counter
    c = Counter(keys)
    seen = set(); repeat = np.zeros(n, bool)
    for i, k in enumerate(keys):
        if k in seen: repeat[i] = True
        seen.add(k)
    in_dup_group = np.array([c[k] > 1 for k in keys])
    e1 = ~repeat
    e2 = (A != R) & (A != T) & (A != Y)
    pos_before = 1 + (X < A[:, None]).sum(1)
    pos_after = 1 + (X <= A[:, None]).sum(1)
    e3_pb = pos_before <= 4
    e3_pa = pos_after <= 4
    e3_r = R >= A
    e4 = Q <= 23
    e5 = Y >= 11
    e6 = ((T - Q) > 4) & ((Y - W) > 4)
    sm = X.sum(1)
    e7 = (sm >= 41) & (sm <= 182)
    print("Phi_Axiomatic pass =", int(phi.sum()), " fail =", int((~phi).sum()))
    print("E1: distinct (x,Abc) keys =", len(c), "; duplicate groups (keys occurring >1) =", sum(1 for v in c.values() if v > 1),
          "; rows that are repeats (2nd+ occurrence) =", int(repeat.sum()), "; rows in any duplicate group =", int(in_dup_group.sum()))
    print("E1 pass (first occurrence kept) =", int(e1.sum()), "; E1 pass (rows not in any duplicate group) =", int((~in_dup_group).sum()))
    for k, v in c.items():
        if v > 1:
            dts = [str(s["date"][i]) for i in range(n) if keys[i] == k]
            print("   duplicate key", k, "count", v, "dates", dts)
    print("E2 pass =", int(e2.sum()), " fail =", int((~e2).sum()))
    print("E3 pos-form (tie: Abc before equal values) pass =", int(e3_pb.sum()), " fail =", int((~e3_pb).sum()))
    print("E3 pos-form (tie: Abc after equal values)  pass =", int(e3_pa.sum()), " fail =", int((~e3_pa).sum()))
    print("E3 R>=Abc form pass =", int(e3_r.sum()), " fail =", int((~e3_r).sum()))
    print("E3 disagreements pos(before) vs R>=Abc =", int((e3_pb != e3_r).sum()), "; pos(after) vs R>=Abc =", int((e3_pa != e3_r).sum()))
    print("E4 pass =", int(e4.sum()), " fail =", int((~e4).sum()))
    print("E5 pass =", int(e5.sum()), " fail =", int((~e5).sum()))
    print("E6 pass =", int(e6.sum()), " fail =", int((~e6).sum()))
    print("E7 pass =", int(e7.sum()), " fail =", int((~e7).sum()))
    base = phi & e2 & e4 & e5 & e6 & e7
    for lab3, e3 in [("R>=Abc", e3_r), ("pos-before", e3_pb), ("pos-after", e3_pa)]:
        for lab1, ee1 in [("first-occurrence", e1), ("no-dup-group", ~in_dup_group)]:
            print(f"Conjunction Phi & E1({lab1}) & E2 & E3({lab3}) & E4..E7 pass =", int((base & e3 & ee1).sum()))
    print("S11 rows with Q <= 24 =", int((Q <= 24).sum()))
    print("--- failing rows (any filter, any variant) ---")
    nfail = 0
    for i in range(n):
        f = []
        if not phi[i]: f.append("Phi")
        if repeat[i]: f.append("E1(repeat)")
        elif in_dup_group[i]: f.append("E1(dup-group-first)")
        if not e2[i]: f.append("E2")
        if not e3_pb[i]: f.append("E3pos-before")
        if not e3_pa[i]: f.append("E3pos-after")
        if not e3_r[i]: f.append("E3R>=Abc")
        if not e4[i]: f.append("E4")
        if not e5[i]: f.append("E5")
        if not e6[i]: f.append("E6")
        if not e7[i]: f.append("E7")
        if f:
            nfail += 1
            print(f"  idx {i} date {s['date'][i]} id {s['id'][i]} x={X[i].tolist()} Abc={A[i]} failed: {','.join(f)}")
    print("number of rows failing at least one filter/variant =", nfail)
