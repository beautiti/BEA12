"""Hebrew holidays and appointed days (Israel rules), from exact Hebrew calendar arithmetic (hebrew.py).
Weekday convention: w = fixed % 7, Sunday = 0 ... Saturday = 6 (identical to phi = t mod 7).
Categories:
  yom_tov        - full festival day (Israel: one day, except Rosh Hashana: two)
  chol_hamoed    - intermediate festival days (incl. Hoshana Rabba)
  fast           - public fast days, with the standard postponement rules
  rabbinic       - Hanukkah, Purim, Shushan Purim, Purim Katan, Tu BiShvat, Lag BaOmer, Pesach Sheni, Tu BeAv
  erev           - eve of Rosh Hashana, Yom Kippur, Sukkot, Pesach, Shavuot
  rosh_chodesh   - new-month days (day 30 of a full month and day 1 of the next; 1 Tishri is Rosh Hashana)
  national       - Israeli days fixed on the Hebrew calendar (Yom HaShoah, Yom HaZikaron, Yom HaAtzmaut,
                   Yom Yerushalayim), with the postponement rules in force since 5764 (2004)"""
from hebrew import fixed_from_hebrew, month_length, leap, last_month, hebrew_from_fixed

MONTH_HE = {1: "ניסן", 2: "אייר", 3: "סיוון", 4: "תמוז", 5: "אב", 6: "אלול", 7: "תשרי", 8: "חשוון",
            9: "כסלו", 10: "טבת", 11: "שבט", 12: "אדר", 13: "אדר ב׳"}
def month_name(m, y):
    if m == 12 and leap(y): return "אדר א׳"
    return MONTH_HE[m]
WD_HE = ["ראשון", "שני", "שלישי", "רביעי", "חמישי", "שישי", "שבת"]

def holidays(y):
    """All holidays of Hebrew year y (1 Tishri y .. 29 Elul y) as a list of (fixed, name, category)."""
    F = lambda m, d: fixed_from_hebrew(y, m, d)
    wd = lambda f: f % 7
    H = []
    a = lambda f, name, cat: H.append((f, name, cat))
    # Tishri
    a(F(7, 1), "ראש השנה א׳", "yom_tov"); a(F(7, 2), "ראש השנה ב׳", "yom_tov")
    g = F(7, 3); a(g + 1 if wd(g) == 6 else g, "צום גדליה", "fast")
    a(F(7, 9), "ערב יום כיפור", "erev"); a(F(7, 10), "יום כיפור", "yom_tov")
    a(F(7, 14), "ערב סוכות", "erev"); a(F(7, 15), "סוכות", "yom_tov")
    for d in range(16, 21): a(F(7, d), "חול המועד סוכות", "chol_hamoed")
    a(F(7, 21), "הושענא רבה", "chol_hamoed"); a(F(7, 22), "שמיני עצרת / שמחת תורה", "yom_tov")
    # Hanukkah, Tevet, Shevat
    for k in range(8): a(F(9, 25) + k, f"חנוכה, נר {k+1}", "rabbinic")
    a(F(10, 10), "עשרה בטבת", "fast")
    a(F(11, 15), "ט״ו בשבט", "rabbinic")
    # Adar
    pm = 13 if leap(y) else 12
    if leap(y): a(F(12, 14), "פורים קטן", "rabbinic"); a(F(12, 15), "שושן פורים קטן", "rabbinic")
    te = F(pm, 13); a(te - 2 if wd(te) == 6 else te, "תענית אסתר", "fast")
    a(F(pm, 14), "פורים", "rabbinic"); a(F(pm, 15), "שושן פורים", "rabbinic")
    # Nisan
    a(F(1, 14), "ערב פסח", "erev"); a(F(1, 15), "פסח", "yom_tov")
    for d in range(16, 21): a(F(1, d), "חול המועד פסח", "chol_hamoed")
    a(F(1, 21), "שביעי של פסח", "yom_tov")
    s = F(1, 27); a(s - 1 if wd(s) == 5 else s + 1 if wd(s) == 0 else s, "יום הזיכרון לשואה ולגבורה", "national")
    # Iyar
    at = F(2, 5)
    if wd(at) == 5: at = F(2, 4)
    elif wd(at) == 6: at = F(2, 3)
    elif wd(at) == 1: at = F(2, 6)
    a(at - 1, "יום הזיכרון לחללי מערכות ישראל", "national"); a(at, "יום העצמאות", "national")
    a(F(2, 14), "פסח שני", "rabbinic"); a(F(2, 18), "ל״ג בעומר", "rabbinic")
    a(F(2, 28), "יום ירושלים", "national")
    # Sivan
    a(F(3, 5), "ערב שבועות", "erev"); a(F(3, 6), "שבועות", "yom_tov")
    # Tammuz, Av, Elul
    t = F(4, 17); a(t + 1 if wd(t) == 6 else t, "שבעה עשר בתמוז", "fast")
    b = F(5, 9); a(b + 1 if wd(b) == 6 else b, "תשעה באב", "fast")
    a(F(5, 15), "ט״ו באב", "rabbinic")
    a(F(6, 29), "ערב ראש השנה", "erev")
    # Rosh Chodesh
    order = [7, 8, 9, 10, 11, 12] + ([13] if leap(y) else []) + [1, 2, 3, 4, 5, 6]
    for i, m in enumerate(order):
        if m == 7: continue
        prev = order[i - 1]
        if month_length(prev, y) == 30: a(F(m, 1) - 1, f"ראש חודש {month_name(m, y)}", "rosh_chodesh")
        a(F(m, 1), f"ראש חודש {month_name(m, y)}", "rosh_chodesh")
    return sorted(H)

def omer_day(f):
    y, m, d = hebrew_from_fixed(f)
    start = fixed_from_hebrew(y, 1, 16)
    k = f - start + 1
    return k if 1 <= k <= 49 else 0

def selftest():
    import datetime as dt
    D = lambda s: dt.date.fromisoformat(s).toordinal()
    known = [("2024-10-03", "ראש השנה א׳"), ("2024-10-12", "יום כיפור"), ("2025-04-13", "פסח"),
             ("2025-06-02", "שבועות"), ("2024-12-26", "חנוכה, נר 1"), ("2025-03-14", "פורים"),
             ("2025-08-03", "תשעה באב"), ("2022-08-07", "תשעה באב"), ("2024-08-13", "תשעה באב"),
             ("2024-05-14", "יום העצמאות"), ("2025-05-01", "יום העצמאות"), ("2025-04-24", "יום הזיכרון לשואה ולגבורה"),
             ("2024-03-21", "תענית אסתר"), ("2025-12-15", "חנוכה, נר 1"), ("2026-09-12", "ראש השנה א׳"),
             ("2026-04-02", "פסח"), ("2025-10-07", "סוכות")]
    allh = {}
    for y in range(5770, 5789):
        for f, nm, c in holidays(y): allh.setdefault(f, []).append(nm)
    bad = [(s, nm, allh.get(D(s))) for s, nm in known if nm not in allh.get(D(s), [])]
    return bad, len(known)
