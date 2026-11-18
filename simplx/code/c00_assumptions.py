"""C0. Why are 232 observations outside D?  And: every assumption used anywhere, stated and checked.
Also: self-tests of the exact algebra used in c01-c05 (rank, kernel, Smith invariants) against known answers."""
import datetime as dt
from lib import *
from alg import rank_mod, kernel_mod, smith_invariants, monomials

d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
n = len(s11)
out("=== C0 THE 232 OBSERVATIONS AND ALL ASSUMPTIONS ===")


def zeller(y, m, q):
    """Zeller's congruence, Gregorian. returns 0=Sat,1=Sun,...,6=Fri"""
    if m < 3:
        m += 12
        y -= 1
    K, J = y % 100, y // 100
    return (q + (13 * (m + 1)) // 5 + K + K // 4 + J // 4 + 5 * J) % 7


zmap = {0: 5, 1: 6, 2: 0, 3: 1, 4: 2, 5: 3, 6: 4}   # Zeller -> Mon=0..Sun=6
zw = np.array([zmap[zeller(t.year, t.month, t.day)] for t in s11.date])
out(f"weekday by library == weekday by Zeller's congruence (independent formula): {int((zw == s11.wd.to_numpy()).sum())}/{n}")
oth = ~s11.wd.isin([1, 5]).to_numpy()
out(f"S11 rows whose date is not Tue/Sat: {int(oth.sum())}")
# could a day/month swap in the raw text have produced them?
swap_ok = 0
swap_tuesat = 0
for t in s11.date[oth]:
    if t.day <= 12:
        swap_ok += 1
        try:
            u = dt.date(t.year, t.day, t.month)
            if u.weekday() in (1, 5):
                swap_tuesat += 1
        except ValueError:
            pass
out(f"of these, dates with day<=12 (swap possible): {swap_ok}; swap would give Tue/Sat: {swap_tuesat}")
# chronology check: if they were mis-dated, order would break
mono = bool((s11.date.diff().dropna().dt.days > 0).all())
out(f"dates strictly increasing together with id in S11: {mono}; id - row index constant: {len(set(s11.id - np.arange(n))) == 1}")
thu = s11[s11.wd == 3]
out("Thursday rows per year:", {int(k): int(v) for k, v in thu.date.dt.year.value_counts().sort_index().items()})
out("")
out(f">> למה 232 תצפיות מחוץ ל־D? רק בגלל ההגדרה W = {{שלישי, שבת}} שבטענה א1. התאריך של {int(oth.sum())} שורות ב־S11 "
    "נופל ביום אחר, ולכן אין להן ערך w ב־W, ולכן p = (s, C, w) אינה מוגדרת עבורן. s ∈ Δ ו־C ∈ [7] בכולן.")
out(f">> זה אינו שגיאת פענוח: יום השבוע חושב בשתי שיטות בלתי תלויות (ספרייה ונוסחת צלר), התאמה {int((zw == s11.wd.to_numpy()).sum())}/{n}; "
    f"החלפת יום/חודש הייתה הופכת רק {swap_tuesat} מתוך {int(oth.sum())} לשלישי/שבת; והתאריכים עולים ממש יחד עם id ({mono}).")
out(">> לא הנחתי את ההחרגה. היא נובעת מההגדרה שלך. כדי לבטל אותה צריך להגדיר W אחר (למשל 7 ימים); זו הכרעה שלך.")

out("\n--- every assumption used in s*, q*, c* scripts ---")
A_ = [
    ("H1", "dates in the xlsx are day/month/year", "4539 text cells dd/mm/yyyy + 19 Excel dates; after parsing, 4558/4558 match the csv on (id,date) (s00)"),
    ("H2", "the state x is the SET {Q..y} (sorted)", "1 raw row unsorted (1983-04-19); sorting it is the only change (s00)"),
    ("H3", "regime labels are the 'segment' column of the csv", "not in the raw file; tested against system criteria in q00"),
    ("H4", "N, K = observed maxima per regime (user's declaration)", "used as given; q00 shows it does not locate boundaries"),
    ("H5", "W = {Tue, Sat} only where the user's A1 says so", "q04-q07; c01-c05 run BOTH with W={Tue,Sat} (1517 points) and with w = weekday 0..6 (all 1749)"),
    ("H6", "encodings: s0..s5 free, s6 = 31 - sum; C as the integer 1..7; w as 0/1 (or 0..6)", "relations are searched in these coordinates AND under coordinate changes (c05)"),
    ("H7", "no probability model anywhere", "MDL uses enumeration code lengths log2|set| (counting), not probabilities"),
    ("H8", "rank over Q is computed as rank over two unrelated large primes", "both primes must agree; agreement is printed in c01/c02"),
]
for a in A_:
    out(f"  {a[0]}: {a[1]} | check: {a[2]}")
out(">> ההנחות המלאות שבהן השתמשתי (H1–H8) מודפסות למעלה, כל אחת עם הבדיקה שלה. אין הנחה נוספת שאינה מודפסת כאן.")

out("\n--- self-tests of the exact algebra ---")
M = [[1, 2, 3], [2, 4, 6], [1, 0, 1]]
t1 = rank_mod(M, 37) == 2 and rank_mod(M, 2147483647) == 2
k = kernel_mod(M, 37)
t2 = len(k) == 1 and all((np.array(M) @ k[0]) % 37 == 0)
inv, r, nc = smith_invariants([[2, 4, 4], [-6, 6, 12], [10, -4, -16]])   # known SNF: diag(2, 6, 12)
t3 = inv == [2, 6, 12]
inv2, _, _ = smith_invariants([[1, 1, 1], [0, 3, 3]])                    # Z-span: invariants (1, 3)
t4 = inv2 == [1, 3]
t5 = len(monomials(8, 2, [99] * 8)) == comb(10, 2)
out(f"rank test {t1}; kernel test {t2}; Smith diag(2,6,12) test {t3} ({inv}); Smith (1,3) test {t4} ({inv2}); monomial count C(10,2)=45 test {t5}")
assert t1 and t2 and t3 and t4 and t5
