"""Q5 = claim A2 (S11): coordinates of s, of C, of w."""
from lib import *

d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
A, C, merge = arrays(s11)
wd = s11.wd.to_numpy()
n = len(s11)
out("=== Q5 CLAIM A2 ===")
s = gaps_of(A, 37)
out("s0 = x1-1; s_k = x_{k+1}-x_k-1 (k=1..5); s6 = 37-x6.  inverse: x_k = k + s0+...+s_{k-1}")
xb = np.cumsum(s[:, :6], axis=1) + np.arange(1, 7)
inv_ok = bool((xb == A).all())
s6_ok = bool((s[:, 6] == 31 - s[:, :6].sum(1)).all())
J = np.ones((1, 7))
free = 7 - np.linalg.matrix_rank(J)
out(f"inverse reproduces x on all rows: {inv_ok}; s6 = 31-(s0+..+s5) on all rows: {s6_ok}")
out(f"constraint matrix [1 1 1 1 1 1 1] has rank {np.linalg.matrix_rank(J)} -> free coordinates = 7 - 1 = {free}")
out("ranges observed:", {f"s{k}": (int(s[:, k].min()), int(s[:, k].max())) for k in range(7)})

out("\n--- C ---")
vals = sorted(set(C.tolist()))
out("values of C in S11:", vals, "; number of coordinates for C: 1")
p = 37
out(f"in F_{p}: C -> residue C mod {p}; residues {[v % p for v in vals]}; distinct: {len(set(v % p for v in vals)) == len(vals)}")
kpos = np.zeros(n, int)
for k in range(6):
    hit = C == (k + 1) + s[:, :k + 1].sum(1)
    kpos[hit] = k + 1
out(f"coupling C in x <=> C = x_k = k + s0+...+s_(k-1) for some k: rows {int(merge.sum())}; formula agrees: {bool(((kpos > 0) == merge).all())}")
out("position k of C inside x when C in x:", {int(k): int(v) for k, v in zip(*np.unique(kpos[kpos > 0], return_counts=True))})

out("\n--- w ---")
inw = (wd == 1) | (wd == 5)
wv = np.where(wd == 1, 0, np.where(wd == 5, 1, -1))
out(f"w encoded Tue=0, Sat=1 on {int(inw.sum())} rows; undefined (other weekday) on {int((~inw).sum())} rows")
out("w-bar = 1 - w: check on encoded values {0,1} ->", {0: 1 - 0, 1: 1 - 1}, "; in F_2: w+1 mod 2 ->", {0: (0 + 1) % 2, 1: (1 + 1) % 2})
out("")
out(f">> s: נכון. 7 קואורדינטות s₀..s₆ ואילוץ אחד Σs = 31 (דרגה 1), ולכן {free} חופשיות: s₆ = 31 − (s₀+…+s₅). נבדק על {n} שורות: {yn(s6_ok and inv_ok)}.")
out(f">> C: קואורדינטה אחת. ערכיה {vals[0]}..{vals[-1]}; ב־F₃₇ אלה השאריות {vals[0]}..{vals[-1]}. "
    f"C אינה קואורדינטה של הסימפלקס; היא נוגעת בו רק כאשר C = x_k = k + s₀+…+s_(k−1) ({int(merge.sum())} שורות).")
out(f">> w: קואורדינטה בינארית אחת, שלישי = 0, שבת = 1, w̄ = 1 − w (ב־F₂: w + 1). מוגדרת על {int(inw.sum())} מתוך {n} שורות.")
