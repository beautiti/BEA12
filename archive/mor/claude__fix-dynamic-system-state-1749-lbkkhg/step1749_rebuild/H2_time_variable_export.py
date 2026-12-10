#!/usr/bin/env python3
"""Time variable of S11 crossed with the Hebrew date and with Jewish and Israeli holidays.
Nothing is taken from memory: every value comes from an external library, and every value is
checked against at least one other independent source.
  weekday     : 4 independent methods - Python datetime, pyluach, hdate, Zeller's congruence
  Hebrew date : 4 independent implementations - pyluach, convertdate, hdate, hebrew.py (this repo)
  holidays    : pyluach (Israel, Hebrew names) and hdate (Israel, Hebrew names, incl. national and
                memorial days); a day lists every name either source gives, and which source gave it
Two variants per record because the time of day is not in the data and the Hebrew day starts at sunset:
  A = Hebrew date of the civil date (event before sunset)
  B = Hebrew date of the following civil day (event after sunset)
Israel rules (diaspora = False) in both libraries."""
import sys, os, csv, datetime as dt, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyluach import dates as pd
from convertdate import hebrew as ch
from hdate import HDateInfo
import hebrew as hb
from common import load_records

WD = ["ראשון", "שני", "שלישי", "רביעי", "חמישי", "שישי", "שבת"]          # index 0 = Sunday
HMON = {"NISAN": 1, "IYYAR": 2, "SIVAN": 3, "TAMMUZ": 4, "AV": 5, "ELUL": 6, "TISHREI": 7, "MARCHESHVAN": 8,
        "KISLEV": 9, "TEVET": 10, "SHVAT": 11, "ADAR": 12, "ADAR_I": 12, "ADAR_II": 13}

def wd_python(d): return (d.weekday() + 1) % 7                           # Monday=0 -> Sunday=0
def wd_pyluach(d): return pd.GregorianDate.from_pydate(d).weekday() - 1   # Sunday=1 -> 0
def wd_hdate(d): return (HDateInfo(d, diaspora=False).gdate.isoweekday()) % 7 if hasattr(HDateInfo(d, diaspora=False), "gdate") else None
def wd_zeller(d):
    q, m, y = d.day, d.month, d.year
    if m < 3: m += 12; y -= 1
    h = (q + (13 * (m + 1)) // 5 + y % 100 + (y % 100) // 4 + (y // 100) // 4 + 5 * (y // 100)) % 7   # 0 = Saturday
    return (h + 6) % 7

def heb_all(d):
    p = pd.GregorianDate.from_pydate(d).to_heb()
    c = ch.from_gregorian(d.year, d.month, d.day)
    h = HDateInfo(d, diaspora=False).hdate
    o = hb.hebrew_from_fixed(d.toordinal())
    return (p.year, p.month, p.day), tuple(c), (h.year, HMON[h.month.name], h.day), o, p.hebrew_date_string()

def holidays(d):
    g = pd.GregorianDate.from_pydate(d); hd = g.to_heb()
    pl = [x for x in (g.holiday(israel=True, hebrew=True), g.fast_day(hebrew=True)) if x]
    if hd.day == 30 or (hd.day == 1 and hd.month != 7): pl.append("ראש חודש")
    hi = HDateInfo(d, diaspora=False)
    hl = [(str(x), x.type.name) for x in hi.holidays]
    return pl, hl

R = load_records(); n = len(R)
dates = [dt.date.fromisoformat(r["date"]) for r in R]
lo, hi_ = dates[0] - dt.timedelta(400), dates[-1] + dt.timedelta(400)

# ---------------- verification over every civil day of the covered range
wd_dis = []; heb_dis = []; ndays = 0
cal = []
d = lo
while d <= hi_:
    ndays += 1
    w = [wd_python(d), wd_pyluach(d), wd_hdate(d), wd_zeller(d)]
    if len(set(w)) != 1: wd_dis.append((d, w))
    p, c, h, o, s = heb_all(d)
    if not (p == c == h == o): heb_dis.append((d, p, c, h, o))
    pl, hl = holidays(d)
    if pl or hl:
        cal.append([d.isoformat(), WD[w[0]], s, " | ".join(pl), " | ".join(n_ for n_, t in hl), " | ".join(t for n_, t in hl)])
    d += dt.timedelta(1)

# ---------------- the time variable, one row per record
hdr = ["index", "civil_date", "t_day_count", "weekday", "weekday_methods_agree(4)", "Delta_days", "x", "C"]
for v in ("A", "B"):
    hdr += [f"{v}_hebrew_date", f"{v}_heb_day", f"{v}_heb_month(Nisan=1)", f"{v}_heb_year", f"{v}_hebrew_weekday",
            f"{v}_implementations_agree(4)", f"{v}_holiday_pyluach", f"{v}_holiday_hdate", f"{v}_hdate_type", f"{v}_is_shabbat"]
rows = []
for i, r in enumerate(R):
    g = dates[i]
    w = [wd_python(g), wd_pyluach(g), wd_hdate(g), wd_zeller(g)]
    row = [i, r["date"], g.toordinal(), WD[w[0]], int(len(set(w)) == 1), r.get("Delta", ""), " ".join(map(str, r["x"])), r["C"]]
    for off in (0, 1):
        d = g + dt.timedelta(off)
        p, c, h, o, s = heb_all(d); pl, hl = holidays(d); wd = wd_python(d)
        row += [s, p[2], p[1], p[0], WD[wd], int(p == c == h == o), " | ".join(pl), " | ".join(n_ for n_, t in hl),
                " | ".join(t for n_, t in hl), int(wd == 6)]
    rows.append(row)
with open("time_variable_hebrew_S11.csv", "w", encoding="utf-8-sig", newline="") as fh:
    wr = csv.writer(fh); wr.writerow(hdr); wr.writerows(rows)
with open("hebrew_holidays_verified.csv", "w", encoding="utf-8-sig", newline="") as fh:
    wr = csv.writer(fh); wr.writerow(["civil_date", "weekday", "hebrew_date", "holiday_pyluach", "holiday_hdate", "hdate_type"]); wr.writerows(cal)

# ---------------- report
P = print
P(f"range verified: {lo} .. {hi_}  ({ndays:,} civil days)")
P(f"weekday, 4 methods (datetime, pyluach, hdate, Zeller): disagreements {len(wd_dis)}")
for e in wd_dis[:5]: P("   ", e)
P(f"Hebrew date, 4 implementations (pyluach, convertdate, hdate, hebrew.py): disagreements {len(heb_dis)}")
for e in heb_dis[:5]: P("   ", e)
P(f"records: {n}; rows with all 4 weekday methods agreeing: {sum(r[4] for r in rows)}")
P(f"holiday days in the range: {len(cal)}")

# agreement between the two holiday sources, per canonical holiday, on the days both cover
KEY = [("ראש השנה", "ראש השנה"), ("יום כיפור", "יום כיפור"), ("סוכות", "סוכות"), ("שמיני עצרת", "שמיני עצרת"),
       ("פסח", "פסח"), ("שבועות", "שבועות"), ("חנוכה", "חנוכה"), ("פורים", "פורים"), ("ט״ו בשבט", "שבט"),
       ("ל״ג בעומר", "בעומר"), ("ט״ו באב", "באב"), ("גדליה", "גדליה"), ("טבת", "טבת"), ("אסתר", "אסתר"),
       ("תמוז", "תמוז"), ("תשעה באב", "באב"), ("ראש חודש", "ראש חודש")]
P("\nholiday sources side by side (days where at least one source names a holiday):")
both = sum(1 for c in cal if c[3] and c[4]); only_p = [c for c in cal if c[3] and not c[4]]; only_h = [c for c in cal if c[4] and not c[3]]
P(f"  days named by both sources: {both}")
P(f"  days named only by pyluach: {len(only_p)} -> names: {dict(collections.Counter(c[3] for c in only_p))}")
P(f"  days named only by hdate  : {len(only_h)} -> names: {dict(collections.Counter(c[4] for c in only_h))}")

P("\nrecords on holidays, by source and variant")
for v, col_p, col_h in (("A", 14, 15), ("B", 24, 25)):
    pass
idx = {h: k for k, h in enumerate(hdr)}
for v in ("A", "B"):
    cp = collections.Counter(); chd = collections.Counter(); ty = collections.Counter()
    for r in rows:
        for x in filter(None, r[idx[f"{v}_holiday_pyluach"]].split(" | ")): cp[x] += 1
        for x in filter(None, r[idx[f"{v}_holiday_hdate"]].split(" | ")): chd[x] += 1
        for x in filter(None, r[idx[f"{v}_hdate_type"]].split(" | ")): ty[x] += 1
    P(f"  variant {v}: records on Shabbat {sum(r[idx[f'{v}_is_shabbat']] for r in rows)}")
    P(f"     hdate types : {dict(sorted(ty.items()))}")
    P(f"     pyluach     : {dict(sorted(cp.items(), key=lambda t: -t[1]))}")
    P(f"     hdate       : {dict(sorted(chd.items(), key=lambda t: -t[1]))}")
d49 = dt.date(2026, 11, 10)
for off, v in ((0, "A"), (1, "B")):
    d = d49 + dt.timedelta(off); p, c, h, o, s = heb_all(d); pl, hl = holidays(d)
    P(f"step 1749 (2026-11-10, {WD[wd_python(d49)]}) variant {v}: {s} ; pyluach {pl} ; hdate {[x for x, _ in hl]}")
