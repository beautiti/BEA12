#!/usr/bin/env python3
"""Days that only one external library names are compared with the rule implementation in this
repository (hebrew_holidays.py), so that each of them has a second, independent source."""
import sys, os, csv, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hebrew_holidays as hh
rows = list(csv.DictReader(open("hebrew_holidays_verified.csv", encoding="utf-8-sig")))
lo, hi = rows[0]["civil_date"], rows[-1]["civil_date"]
ours = {}
for y in range(5769, 5790):
    for f, nm, cat in hh.holidays(y):
        d = dt.date.fromordinal(f).isoformat()
        if lo <= d <= hi: ours.setdefault(nm, set()).add(d)
CMP = [("hdate", "יום השואה", "יום הזיכרון לשואה ולגבורה"), ("hdate", "יום הזכרון", "יום הזיכרון לחללי מערכות ישראל"),
       ("hdate", "יום העצמאות", "יום העצמאות"), ("hdate", "יום ירושלים", "יום ירושלים"),
       ("hdate", "ערב פסח", "ערב פסח"), ("hdate", "ערב שבועות", "ערב שבועות"), ("hdate", "ערב ראש השנה", "ערב ראש השנה"),
       ("hdate", "עיוה\"כ", "ערב יום כיפור"), ("hdate", "ערב סוכות", "ערב סוכות"),
       ("pyluach", "פסח שני", "פסח שני"), ("pyluach", "פורים קטן", "פורים קטן")]
for src, ext, mine in CMP:
    col = "holiday_hdate" if src == "hdate" else "holiday_pyluach"
    a = {r["civil_date"] for r in rows if ext in r[col].split(" | ")}
    b = ours.get(mine, set())
    print(f"{src:7s} '{ext}'  vs hebrew_holidays.py '{mine}': {len(a)} / {len(b)} days ; identical: {a == b}"
          + ("" if a == b else f"  only {src} {sorted(a-b)[:5]} ; only ours {sorted(b-a)[:5]}"))
print("\nnamed by hdate only, with no second source in this repository (listed as the library gives them):")
for nm in ("יום ז'בוטינסקי", "יום הזכרון ליצחק רבין", "יום המשפחה", "יום זכרון..."):
    ds = sorted(r["civil_date"] for r in rows if nm in r["holiday_hdate"].split(" | "))
    print(f"   {nm}: {len(ds)} days, e.g. {ds[:3]}")
