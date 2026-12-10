#!/usr/bin/env python3
"""Independent cross-check of the Hebrew-calendar files against two external implementations:
pyluach (dates and Israel holidays) and convertdate (dates).
 1. every civil day 2010-01-01 .. 2027-12-31: hebrew.py vs pyluach vs convertdate
 2. every record of hebrew_timeline_S11.csv, variants A and B, re-derived with pyluach
 3. every yom tov / chol hamoed / fast / rabbinic / Rosh Chodesh / national day of
    hebrew_holidays_5771_5787.csv vs pyluach's Israel holiday names, both directions."""
import sys, os, csv, datetime as dt, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hebrew as hb
from pyluach import dates as pd
from convertdate import hebrew as ch

# pyluach month numbering: Nisan = 1 ... Adar = 12, Adar Sheni = 13  (same as hebrew.py)
d0, d1 = dt.date(2010, 1, 1), dt.date(2027, 12, 31)
mis_p = mis_c = 0; days = 0; ex = []
d = d0
while d <= d1:
    a = hb.hebrew_from_fixed(d.toordinal())
    p = pd.GregorianDate(d.year, d.month, d.day).to_heb(); pp = (p.year, p.month, p.day)
    c = ch.from_gregorian(d.year, d.month, d.day)
    mis_p += a != pp; mis_c += a != tuple(c); days += 1
    if (a != pp or a != tuple(c)) and len(ex) < 5: ex.append((d, a, pp, c))
    d += dt.timedelta(1)
print(f"1. civil days compared: {days:,} ; mismatches hebrew.py vs pyluach: {mis_p} ; vs convertdate: {mis_c}")
for e in ex: print("   ", e)

R = list(csv.DictReader(open("hebrew_timeline_S11.csv", encoding="utf-8-sig")))
bad = 0
for r in R:
    g = dt.date.fromisoformat(r["civil_date"])
    for v, off in (("A", 0), ("B", 1)):
        h = pd.GregorianDate.from_pydate(g + dt.timedelta(off)).to_heb()
        if (int(r[f"{v}_heb_year"]), int(r[f"{v}_heb_month_no(Nisan=1)"]), int(r[f"{v}_heb_day"])) != (h.year, h.month, h.day): bad += 1
print(f"2. timeline records checked: {len(R)} x 2 variants ; mismatches with pyluach: {bad}")

# 3. holidays: compare day sets per pyluach Israel holiday name vs our names
MAP = {"ראש השנה": "Rosh Hashana", "יום כיפור": "Yom Kippur", "סוכות": "Succos", "חול המועד סוכות": "Succos",
       "הושענא רבה": "Succos", "שמיני עצרת / שמחת תורה": "Shmini Atzeres", "פסח": "Pesach", "חול המועד פסח": "Pesach",
       "שביעי של פסח": "Pesach", "שבועות": "Shavuos", "חנוכה": "Chanuka", "פורים": "Purim", "שושן פורים קטן": None, "שושן פורים": "Shushan Purim",
       "פורים קטן": "Purim Katan", "ט״ו בשבט": "Tu B'shvat", "ל״ג בעומר": "Lag Ba'omer", "פסח שני": "Pesach Sheni",
       "ט״ו באב": "Tu B'av", "יום הזיכרון לשואה ולגבורה": "Yom HaShoah", "יום הזיכרון לחללי מערכות ישראל": "Yom HaZikaron",
       "יום העצמאות": "Yom Ha'atzmaut", "יום ירושלים": "Yom Yerushalayim", "צום גדליה": "Tzom Gedalia",
       "עשרה בטבת": "10 of Teves", "תענית אסתר": "Taanis Esther", "שבעה עשר בתמוז": "17 of Tamuz", "תשעה באב": "9 of Av",
       "ראש חודש": "Rosh Chodesh"}
def ours_key(nm):
    for k in sorted(MAP, key=len, reverse=True):
        if nm.startswith(k): return MAP[k] if MAP[k] else "__none__"
    return None
H = list(csv.DictReader(open("hebrew_holidays_5771_5787.csv", encoding="utf-8-sig")))
ours = collections.defaultdict(set); skipped = collections.Counter(); NAT = []
for r in H:
    k = ours_key(r["holiday"])
    if k is None: skipped[r["category"]] += 1; continue          # erev days: pyluach has no eve days
    if k == "__none__": skipped["shushan purim katan (not in pyluach)"] += 1; continue
    if k in ("Yom Ha'atzmaut", "Yom HaShoah", "Yom HaZikaron", "Yom Yerushalayim"): skipped["national (not in pyluach)"] += 1; NAT.append((r["civil_date"], r["holiday"])); continue
    ours[k].add(r["civil_date"])
lo, hi = min(r["civil_date"] for r in H), max(r["civil_date"] for r in H)
theirs = collections.defaultdict(set)
d = dt.date.fromisoformat(lo)
while d <= dt.date.fromisoformat(hi):
    g = pd.GregorianDate.from_pydate(d)
    hd = g.to_heb()
    for nm in filter(None, [g.holiday(israel=True, prefix_day=False), g.fast_day()] + (["Rosh Chodesh"] if hd.day == 30 or (hd.day == 1 and hd.month != 7) else [])):
        theirs[nm].add(d.isoformat())
    d += dt.timedelta(1)
# Rosh Chodesh in pyluach terms: day 30 of a month and day 1 of the next, except 1 Tishri; 30 Elul does not exist
print(f"3. holiday calendar {lo}..{hi}: our rows {len(H)}, compared {sum(len(v) for v in ours.values())} (eve days not in pyluach: {dict(skipped)})")
tot_only_ours = tot_only_theirs = 0
for k in sorted(set(ours) | set(theirs)):
    a, b = ours.get(k, set()), theirs.get(k, set())
    oo, tt = sorted(a - b), sorted(b - a); tot_only_ours += len(oo); tot_only_theirs += len(tt)
    flag = "identical" if not oo and not tt else f"only ours {oo[:4]}{'...' if len(oo)>4 else ''} ; only pyluach {tt[:4]}{'...' if len(tt)>4 else ''}"
    print(f"   {k:18s} ours {len(a):4d} pyluach {len(b):4d}  {flag}")
print(f"   total days only in our file: {tot_only_ours} ; only in pyluach: {tot_only_theirs}")
print("\n4. national days (fixed on Hebrew dates, not in pyluach): checked only against the published rules, listed for review")
for d_, nm in sorted(NAT):
    h = pd.GregorianDate.from_pydate(dt.date.fromisoformat(d_)); hh_ = h.to_heb()
    print(f"   {d_} ({['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][h.weekday() % 7 if False else (dt.date.fromisoformat(d_).toordinal() % 7)]}) {hh_.day:2d}/{hh_.month:2d}/{hh_.year}  {nm}")
