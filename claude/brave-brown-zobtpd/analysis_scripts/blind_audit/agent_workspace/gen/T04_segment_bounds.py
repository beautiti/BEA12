def main():
    xl, sp = get_args()
    df, segs, issues = load_data(xl, sp)
    print("T04 -- per-segment bounds")
    for s in segs:
        sub = df[df["segment"] == s["segment"]]
        X = sub[COLS6].to_numpy(dtype=np.int64)
        A = sub["Abc"].to_numpy(dtype=np.int64)
        over_x = (X > s["N_A"]).any(axis=1)
        over_k = A > s["K"]
        below = (X < 1).any(axis=1) | (A < 1)
        print(f"{s['segment']}: n={len(sub)} N_A(given)={s['N_A']} obs max(Q..y)={X.max()} obs min(Q..y)={X.min()} "
              f"obs max Abc={A.max()} obs min Abc={A.min()} K(given)={s['K']} "
              f"rows with any value>N_A or Abc>K = {int((over_x | over_k).sum())} "
              f"[value>N_A: {int(over_x.sum())}, Abc>K: {int(over_k.sum())}] rows with any value<1: {int(below.sum())}")
