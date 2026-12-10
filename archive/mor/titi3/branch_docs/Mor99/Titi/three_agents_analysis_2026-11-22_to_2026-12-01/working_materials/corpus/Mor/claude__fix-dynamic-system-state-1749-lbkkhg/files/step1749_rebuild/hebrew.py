"""Exact Hebrew calendar arithmetic (Dershowitz & Reingold, Calendrical Calculations, ch. 8).
Fixed day numbers are Python date.toordinal() (R.D.; 0001-01-01 Gregorian = 1).
Months: Nisan = 1 ... Adar (Adar I in leap years) = 12, Adar II = 13, Tishri = 7."""
from functools import lru_cache

EPOCH = -1373427                                  # R.D. of 1 Tishri AM 1

def leap(y): return (7 * y + 1) % 19 < 7
def last_month(y): return 13 if leap(y) else 12

@lru_cache(None)
def elapsed(y):
    me = (235 * y - 234) // 19
    parts = 12084 + 13753 * me
    day = 29 * me + parts // 25920
    return day + 1 if (3 * (day + 1)) % 7 < 3 else day

@lru_cache(None)
def correction(y):
    ny0, ny1, ny2 = elapsed(y - 1), elapsed(y), elapsed(y + 1)
    if ny2 - ny1 == 356: return 2
    if ny1 - ny0 == 382: return 1
    return 0

@lru_cache(None)
def new_year(y): return EPOCH + elapsed(y) + correction(y)

def year_length(y): return new_year(y + 1) - new_year(y)

def month_length(m, y):
    L = year_length(y)
    if m in (2, 4, 6, 10, 13): return 29
    if m == 12 and not leap(y): return 29
    if m == 8 and L % 10 != 5: return 29          # Marheshvan long only in 355/385-day years
    if m == 9 and L % 10 == 3: return 29          # Kislev short in 353/383-day years
    return 30

def fixed_from_hebrew(y, m, d):
    f = new_year(y) + d - 1
    if m < 7:
        f += sum(month_length(k, y) for k in range(7, last_month(y) + 1))
        f += sum(month_length(k, y) for k in range(1, m))
    else:
        f += sum(month_length(k, y) for k in range(7, m))
    return f

def hebrew_from_fixed(f):
    approx = int((f - EPOCH) // (35975351 / 98496)) + 1
    y = approx - 1
    while new_year(y + 1) <= f: y += 1
    start = 7 if f < fixed_from_hebrew(y, 1, 1) else 1
    m = start
    while f > fixed_from_hebrew(y, m, month_length(m, y)): m += 1
    return y, m, f - fixed_from_hebrew(y, m, 1) + 1

def selftest():
    import datetime as dt
    known = {dt.date(2024, 10, 3): (5785, 7, 1), dt.date(2025, 9, 23): (5786, 7, 1),
             dt.date(2026, 9, 12): (5787, 7, 1), dt.date(2026, 4, 2): (5786, 1, 15),
             dt.date(2011, 4, 19): (5771, 1, 15), dt.date(2016, 3, 24): (5776, 13, 14)}
    bad = {d: (hebrew_from_fixed(d.toordinal()), e) for d, e in known.items()
           if hebrew_from_fixed(d.toordinal()) != e}
    # round trip over every day 2010..2027
    d0 = dt.date(2010, 1, 1).toordinal(); d1 = dt.date(2027, 12, 31).toordinal()
    rt = sum(1 for f in range(d0, d1 + 1) if fixed_from_hebrew(*hebrew_from_fixed(f)) != f)
    return bad, rt, d1 - d0 + 1
