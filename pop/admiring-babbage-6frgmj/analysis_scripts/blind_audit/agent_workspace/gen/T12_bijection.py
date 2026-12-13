def main():
    xl, sp = get_args()
    df, segs, issues = load_data(xl, sp)
    print("T12 -- rank/z bijection")
    nonincr = 0; maxez = 0; maxer = 0; maxea = 0; maxex_given = 0; maxex_sorted = 0; errs = 0
    examples = []
    for _, r in df.iterrows():
        x = [int(r[c]) for c in COLS6]; a = int(r["Abc"]); K = int(r["K"])
        if not all(x[i] < x[i + 1] for i in range(5)): nonincr += 1
        rk = rank_x(x); z = K * rk + (a - 1)
        xd, ad = unrank(z, K)
        rd = z // K
        z2 = K * rank_x(xd) + (ad - 1)
        ez = abs(z2 - z); er = abs(rank_x(xd) - rk); ea = abs(ad - a)
        exg = max(abs(p - q) for p, q in zip(xd, x)); exs = max(abs(p - q) for p, q in zip(xd, sorted(x)))
        maxez = max(maxez, ez); maxer = max(maxer, er); maxea = max(maxea, ea)
        maxex_given = max(maxex_given, exg); maxex_sorted = max(maxex_sorted, exs)
        if ez or er or ea or exg:
            errs += 1
            if len(examples) < 20: examples.append((r["segment"], str(r["date"]), x, a, K, z, xd, ad))
    print("rows =", len(df))
    print("rows not strictly increasing as given =", nonincr)
    print("max |z(decode(z)) - z| =", maxez)
    print("max |rank error| =", maxer)
    print("max |Abc error| =", maxea)
    print("max |x error| vs row as given =", maxex_given)
    print("max |x error| vs row sorted =", maxex_sorted)
    print("rows with any error =", errs)
    for e in examples: print("   example:", e)
    s = seg_rows(df, "S11")
    zs = [z_of([int(v) for v in row[COLS6]], int(row["Abc"]), 7) for _, row in s.iterrows()]
    print("S11: n =", len(zs), " distinct z =", len(set(zs)))
    tot = 7 * comb(37, 6)
    Z = np.arange(tot, dtype=np.int64)
    Ad = Z % 7 + 1; R = Z // 7
    Xd = unrank_np(R, maxc=37)
    ind = in_delta_np(Xd, 37)
    Z2 = 7 * rank_np(Xd) + (Ad - 1)
    print("full D of S11: |D| =", tot, "; decode->encode mismatches =", int((Z2 != Z).sum()),
          "; decoded x outside Delta =", int((~ind).sum()), "; decoded Abc outside 1..7 =", int(((Ad < 1) | (Ad > 7)).sum()))
