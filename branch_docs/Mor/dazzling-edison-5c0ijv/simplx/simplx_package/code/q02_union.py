"""Q2. Must the union of regimes be blocked?
Mathematical criterion: a transition function F: D -> D is defined on ONE set D, with ONE coordinate system
(arity), over ONE field F_p (polynomial reconstruction), stepping on ONE clock T.
Two regimes a, b can share one F iff  D_a = D_b  and  arity_a = arity_b  and  p_a = p_b  and  T_a = T_b.
If D_a != D_b, then F_a: D_a -> D_a cannot accept the states of b that lie outside D_a (counted below)."""
from lib import *

d = load()
A, c, merge = arrays(d)
TH = thetas(d)
segs = [s for s in SEG_ORDER if s != "S2"]
out("=== Q2 UNION ===")
ar = {s: (7 if TH[s][2] else 8) for s in segs}            # coordinates: 6 free gaps + C, or 7 free gaps + marked position
fp = {s: next_prime_ge(max(TH[s][:2])) for s in segs}
clk = {}
for s in segs:
    g = d[d.segment == s]
    clk[s] = (tuple(sorted(set(g.wd.tolist()))), float(g.gap.iloc[1:].median()))
out("regime | theta | |D| | arity (coordinates of D) | field | clock (weekday set, median step days)")
for s in segs:
    out(f"{s} | {TH[s]} | {sizeD(*TH[s]):,} | {ar[s]} | F_{fp[s]} | {clk[s]}")

out("\n--- 2.1 observations of regime b (column) outside D_a (row): F_a cannot take them as input ---")
out("      " + " ".join(f"{t:>5s}" for t in segs))
M = {}
for a in segs:
    line = []
    for b in segs:
        j = (d.segment == b).to_numpy()
        k = int((~inD_rows(A[j], c[j], merge[j], TH[a])).sum())
        M[(a, b)] = k
        line.append(f"{k:>5d}")
    out(f"{a:5s} " + " ".join(line))

out("\n--- 2.2 pairwise criteria (D equal, arity equal, field equal, clock equal) ---")
ok_pairs = []
same_d_diff_clock = []
nd = narr = nfld = nclk = 0
pairs = [(a, b) for i, a in enumerate(segs) for b in segs[i + 1:]]
for a, b in pairs:
    e1 = TH[a] == TH[b]
    e2 = ar[a] == ar[b]
    e3 = fp[a] == fp[b]
    e4 = clk[a][1] == clk[b][1]
    nd += e1; narr += e2; nfld += e3; nclk += e4
    if e1 and not e4:
        same_d_diff_clock.append((a, b))
    if e1 and e2 and e3 and e4:
        ok_pairs.append((a, b))
    if e1:
        out(f"{a},{b}: D equal {e1}, arity equal {e2}, field equal {e3}, clock step equal {e4} ({clk[a][1]} vs {clk[b][1]})")
out(f"pairs: {len(pairs)}; D equal: {nd}; arity equal: {narr}; field equal: {nfld}; clock step equal: {nclk}")

out("\n--- 2.3 boundary transitions: image (first row of right regime) in D_left? ---")
nb = 0
for s, t in zip(SEG_ORDER[:-1], SEG_ORDER[1:]):
    a = np.where(d.segment == s)[0][-1]
    b = np.where(d.segment == t)[0][0]
    m = bool(inD_rows(A[[b]], c[[b]], merge[[b]], TH[s])[0])
    nb += (not m)
    out(f"{s}->{t}: first row of {t} ({d.date[b].date()}) in D_{s}: {m}")

out("\n--- 2.4 the alternative: replace all D_s by one new space D_U and test F_U for contradictions ---")
NU = max(TH[s][0] for s in segs); KU = max(TH[s][1] for s in segs)
out(f"D_U = D({NU},{KU},1), |D_U| = {sizeD(NU,KU,1):,}, field F_{next_prime_ge(max(NU,KU))}")
full = [tuple(A[t].tolist()) + (int(c[t]),) for t in range(len(d))]
succ = {}
for t in range(len(d) - 1):
    succ.setdefault(full[t], set()).add(full[t + 1])
conf = [k for k, v in succ.items() if len(v) > 1]
reg = {}
for t, k in enumerate(full):
    reg.setdefault(k, set()).add(d.segment[t])
cross = sum(len(v) > 1 for v in reg.values())
for k in conf:
    ts = [t for t in range(len(d)) if full[t] == k]
    out("contradiction of F_U (same state, two successors):", k, [(str(d.date[t].date()), d.segment[t]) for t in ts])
out(f"contradictions of F_U: {len(conf)}; of them inside a single regime: "
    f"{sum(1 for k in conf if len(reg[k]) == 1)}; states shared by two regimes: {cross}")

out("")
out(f">> כן, חובה לחסום איחוד. F: D → D מוגדרת על קבוצה אחת. מבין {len(pairs)} זוגות המשטרים, ב־{len(pairs)-nd} זוגות D_a ≠ D_b.")
offd = sum(1 for (a, b), k in M.items() if a != b and k > 0)
out(f">> מטריצה 2.1: בזוגות סדורים (a,b) עם a≠b, ב־{offd} מתוך {len(segs)*(len(segs)-1)} יש תצפיות של b מחוץ ל־D_a, כלומר F_a אינה מוגדרת עליהן.")
out(f">> גם מספר הקואורדינטות שונה: S9–S11 ב־7 קואורדינטות, S1, S3–S8 ב־8. זוגות עם אותו מספר קואורדינטות: {narr} מתוך {len(pairs)}. השדה שונה: זוגות עם אותו שדה: {nfld}.")
out(f">> זוגות שעומדים בכל ארבעת התנאים (D, קואורדינטות, שדה, שעון) ולכן מותר לאחד: {ok_pairs}. "
    f"זוגות עם אותו D אבל שעון שונה, ולכן אסור לאחדם: {same_d_diff_clock}.")
out(f">> מעברי גבול שהתמונה שלהם מחוץ ל־D של המשטר השמאלי: {nb} מתוך 10. אותם חובה לחסום תמיד.")
out(f">> החלופה (מרחב חדש D_U אחד) אינה איחוד של המרחבים הקיימים אלא מרחב אחר, בשדה אחר. בה יש {len(conf)} סתירה, "
    f"והיא בתוך משטר יחיד; האיחוד לא מוסיף סתירות ({cross} מצבים משותפים לשני משטרים).")
