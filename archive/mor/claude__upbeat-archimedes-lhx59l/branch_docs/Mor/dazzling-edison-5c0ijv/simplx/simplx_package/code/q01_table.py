"""Q1. The user's base-space table, row by row: every cell recomputed, with an explicit match flag.
Field criterion for polynomial reconstruction: F_p must hold every coordinate value as a distinct element
(x in [1,N], gap s_i in [0,N-6], C in [1,K]) -> p >= max(N, K); the field used is the smallest such prime."""
from lib import *

d = load()
A, c, merge = arrays(d)
TH = thetas(d)


def comp_dp(total, parts):
    row = [1] + [0] * total
    for _ in range(parts):
        acc, new = 0, []
        for v in row:
            acc += v
            new.append(acc)
        row = new
    return row[total]


claim = {  # user's table: (n, transitions, structure, simplex sum, parts, factor, |D| claim or None, field)
    "S11": (1749, 1748, "merge", 31, 7, 7, 16273488, 37),
    "S10": (221, 220, "merge", 31, 7, 8, None, 37),
    "S9": (549, 548, "merge", 28, 7, 10, None, 37),
    "S1": (170, 169, "7set", 32, 8, 7, "C(N,7)*7", 41),
    "S3": (521, 520, "7set", 32, 8, 7, "C(N,7)*7", 41),
    "S4": (230, 229, "7set", 33, 8, 7, "C(N,7)*7", 41),
    "S5": (230, 229, "7set", 35, 8, 7, "C(N,7)*7", 43),
    "S6": (147, 146, "7set", 38, 8, 7, "C(N,7)*7", 47),
    "S8": (384, 383, "7set", 38, 8, 7, "C(N,7)*7", 47),
    "S7": (354, 353, "7set", 42, 8, 7, "C(N,7)*7", 53),
}
out("=== Q1 TABLE CHECK ===")
out("regime | n ok | trans ok | N,K,mu | structure ok (merge rows) | sum ok (N-6 or N-7) | |simplex| formula = DP | |D| | |D| claim ok | field claimed | field by criterion | field ok")
allok = True
rows = []
for s, (n, tr, st, ssum, parts, fac, dcl, fld) in claim.items():
    i = (d.segment == s).to_numpy()
    N, K, mu = TH[s]
    nn = int(i.sum())
    mrows = int(merge[i].sum())
    st_ok = (mrows == 0) if st == "7set" else (mu == 1 or mrows == 0)
    sum_ok = ssum == (N - 7 if st == "7set" else N - 6)
    f1 = comb(N, parts - 1)
    f2 = comp_dp(ssum, parts)
    D = f1 * fac
    if st == "7set":
        dcl_ok = (D == comb(N, 7) * 7) and (D == sizeD(N, K, 0)) and K == N
    else:
        dcl_ok = (dcl is None) or (D == dcl)
    p = next_prime_ge(max(N, K))
    ok = (nn == n) and (nn - 1 == tr) and st_ok and sum_ok and (f1 == f2) and dcl_ok and (p == fld)
    allok &= ok
    rows.append((s, D, p, ok))
    out(f"{s:4s} | {nn==n} ({nn}) | {nn-1==tr} | {N},{K},{mu} | {st_ok} ({mrows}) | {sum_ok} | {f1:,} = {f2:,} | {D:,} | {dcl_ok} | F_{fld} | F_{p} | {p==fld}")
i2 = (d.segment == "S2").to_numpy()
N2, K2, mu2 = TH["S2"]
out(f"S2: n={int(i2.sum())}, transitions={int(i2.sum())-1}, maxima N={N2}, K={K2}, merge rows={int(merge[i2].sum())}, "
    f"|D(N,K,1)| = C({N2},6)*{K2} = {sizeD(N2,K2,1):,}, field by criterion F_{next_prime_ge(max(N2,K2))}")
out("")
out(f">> כל התאים בטבלה (תצפיות, מעברים, מבנה, סכום, |D|, שדה) חושבו מחדש. שורות שתואמות במלואן: {sum(r[3] for r in rows)} מתוך {len(rows)}.")
out(">> |D| לכל משטר: " + "; ".join(f"{s}: {D:,}" for s, D, p, ok in rows))
out(f">> 'Abc תמיד שונה מאיברי x' ב־S1, S3–S8: שורות עם Abc ∈ x = " +
    str(sum(int(merge[(d.segment == s).to_numpy()].sum()) for s in ['S1','S3','S4','S5','S6','S7','S8'])) + ".")
out(f">> S2: לפי הכלל המוצהר (N, K = מקסימום נצפה) המרחב כן מחושב: N={N2}, K={K2}, |D|={sizeD(N2,K2,1):,}. "
    f"מה שלא נקבע הוא המשטר עצמו: יש {int(i2.sum())} תצפיות ו־{int(i2.sum())-1} מעברים, והגבול S1|S2 אינו נקבע לשורה אחת (Q0).")
