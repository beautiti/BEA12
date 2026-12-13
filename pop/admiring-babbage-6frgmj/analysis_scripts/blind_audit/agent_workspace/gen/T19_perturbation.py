def main():
    xl, sp = get_args()
    df, segs, issues = load_data(xl, sp, verbose=False)
    s = seg_rows(df, "S11")
    X = s[COLS6].to_numpy(dtype=np.int64); n = len(X)
    print("T19 -- perturbation on S11, n =", n)
    G0 = G_np(X)
    tot = 0; stay = 0; leave = 0; sum_ok = 0; two_ok = 0; two_fail = 0
    per = {}
    for k in range(6):
        for d in (+1, -1):
            P = X.copy(); P[:, k] += d
            ind = in_delta_np(P)
            Gp = G_np(P)
            dG = Gp - G0
            st = int(ind.sum()); lv = int((~ind).sum())
            so = int((Gp[ind].sum(1) == 36).sum())
            # exactly two adjacent gaps change, one +1 and one -1 (gap indices k and k+1)
            ok2 = 0
            for row in dG[ind]:
                nzi = np.nonzero(row)[0]
                if len(nzi) == 2 and nzi[1] == nzi[0] + 1 and sorted(row[nzi].tolist()) == [-1, 1]: ok2 += 1
            per[(COLS6[k], d)] = (st, lv, so, ok2)
            tot += n; stay += st; leave += lv; sum_ok += so; two_ok += ok2; two_fail += st - ok2
    for key, v in per.items():
        print(f"coord {key[0]} {'+1' if key[1] > 0 else '-1'}: remain={v[0]} leave={v[1]} remain&sumG==36={v[2]} remain&exactly-two-adjacent-gaps(+1/-1)={v[3]}")
    print("total perturbed vectors =", tot, "; remain in Delta =", stay, "; leave =", leave)
    print("of remaining: sum(G)==36 holds =", sum_ok, "; exactly two adjacent gaps change by +1/-1 =", two_ok, "; fails =", two_fail)
    v = [2, 17, 19, 21, 26, 31]
    p = v.copy(); p[2] = 17
    P = np.array([p])
    print("specific case: original", v, "-> E set to 17:", p)
    print("   in Delta:", bool(in_delta_np(P)[0]))
    print("   G =", G_np(P)[0].tolist(), " sum(G) =", int(G_np(P)[0].sum()))
    print("   S =", S_np(P)[0].tolist(), " sum(S) =", int(S_np(P)[0].sum()), " min(S) =", int(S_np(P)[0].min()))
    print("   original G =", G_np(np.array([v]))[0].tolist(), " original S =", S_np(np.array([v]))[0].tolist())
    print("   rank(perturbed) by formula =", rank_x(p), "; rank(original) =", rank_x(v))
