def main():
    print("T06 -- filters over all of D (full enumeration)")
    D = enum_delta(37).astype(np.int16)
    nD = len(D); K = 7; tot = nD * K
    print("|Delta| =", nD, " |D| =", tot)
    Q, W, E, R, T, Y = [D[:, k] for k in range(6)]
    sm = D.sum(1, dtype=np.int64)
    e4 = Q <= 23; e5 = Y >= 11; e6 = ((T - Q) > 4) & ((Y - W) > 4); e7 = (sm >= 41) & (sm <= 182)
    e2c = 0; e3pb = 0; e3pa = 0; e3r = 0
    dis_b = 0; dis_a = 0
    deff = {"R>=Abc": 0, "pos-before": 0, "pos-after": 0}
    x4567 = e4 & e5 & e6 & e7
    for a in range(1, K + 1):
        e2 = (R != a) & (T != a) & (Y != a)
        pb = (1 + (D < a).sum(1)) <= 4
        pa = (1 + (D <= a).sum(1)) <= 4
        r = R >= a
        e2c += int(e2.sum()); e3pb += int(pb.sum()); e3pa += int(pa.sum()); e3r += int(r.sum())
        dis_b += int((pb != r).sum()); dis_a += int((pa != r).sum())
        deff["R>=Abc"] += int((e2 & r & x4567).sum())
        deff["pos-before"] += int((e2 & pb & x4567).sum())
        deff["pos-after"] += int((e2 & pa & x4567).sum())
    def rep(name, p, total):
        print(f"{name}: pass={p} reject={total - p} pass%={100.0 * p / total:.6f} reject%={100.0 * (total - p) / total:.6f}  (over {total})")
    rep("E2 (over D)", e2c, tot)
    rep("E3 pos-before (over D)", e3pb, tot)
    rep("E3 pos-after (over D)", e3pa, tot)
    rep("E3 R>=Abc (over D)", e3r, tot)
    for nm, e in [("E4", e4), ("E5", e5), ("E6", e6), ("E7", e7)]:
        rep(nm + " (over Delta)", int(e.sum()), nD)
        rep(nm + " (over D, x7)", int(e.sum()) * K, tot)
    de = int(x4567.sum())
    print("|Delta_eff| (E4&E5&E6&E7) =", de)
    for k, v in deff.items(): print(f"|D_eff| (E2..E7, E3 as {k}) =", v)
    n11 = None
    # n_S11 computed from data if available
    if len(sys.argv) >= 3:
        df, segs, issues = load_data(sys.argv[1], sys.argv[2], verbose=False)
        n11 = int((df["segment"] == "S11").sum())
    print("n_S11 =", n11)
    print(f"n_S11/|D| = {n11 / tot:.10f} = {100 * n11 / tot:.10f} %")
    for k, v in deff.items():
        print(f"n_S11/|D_eff| (E3 as {k}) = {n11 / v:.10f} = {100 * n11 / v:.10f} %")
    print("E3 pos-form vs R>=Abc disagreements over D: tie-before =", dis_b, " tie-after =", dis_a)
    G = G_np(D); S = S_np(D)
    print("sum(G)==36 failures over Delta =", int((G.sum(1) != 36).sum()))
    print("sum(S)==31 failures over Delta =", int((S.sum(1) != 31).sum()))
