#!/usr/bin/env python3
"""Full conversion of the S11 time layer to the Hebrew calendar, and its crossing with the Hebrew
holidays (Israel rules).  The time of day of the records is not in the data, and the Hebrew day
starts at sunset, so every record gets two Hebrew dates:
   A = the Hebrew date of the civil date before sunset (daytime)
   B = the Hebrew date after sunset (evening) = the Hebrew date of the next civil day
Outputs (UTF-8 with BOM, opens in Excel with Hebrew):
   hebrew_timeline_S11.csv      one row per record, both variants, with holidays on each
   hebrew_holidays_5771_5787.csv the Hebrew holiday calendar covering the whole series
   out_H_hebrew_cross.txt       the crossing, counted exactly"""
import sys, os, csv, collections, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hebrew as hb
import hebrew_holidays as hh
from common import load_records

bad, nk = hh.selftest(); rt = hb.selftest()
if bad or rt[0] or rt[1]: raise AssertionError(f"calendar self-test failed: {bad} {rt}")
R = load_records(); n = len(R)
dates = [dt.date.fromisoformat(r["date"]) for r in R]

Y0 = hb.hebrew_from_fixed(dates[0].toordinal())[0] - 1
Y1 = hb.hebrew_from_fixed(dates[-1].toordinal() + 30)[0] + 1
HOL = collections.defaultdict(list)
cal_rows = []
for y in range(Y0, Y1 + 1):
    for f, nm, cat in hh.holidays(y):
        HOL[f].append((nm, cat))
        hy, hm, hd = hb.hebrew_from_fixed(f)
        cal_rows.append([dt.date.fromordinal(f).isoformat(), f % 7, hh.WD_HE[f % 7], hd, hh.month_name(hm, hy), hy, nm, cat])

def heb(f):
    y, m, d = hb.hebrew_from_fixed(f)
    ny = hb.new_year(y); L = hb.year_length(y)
    kind = {353: "חסרה", 354: "כסדרה", 355: "שלמה", 383: "חסרה", 384: "כסדרה", 385: "שלמה"}[L]
    months_elapsed = (235 * y - 234) // 19 + (m - 7 if m >= 7 else hb.last_month(y) - 6 + m - 1)
    return dict(y=y, m=m, d=d, mname=hh.month_name(m, y), doy=f - ny + 1, leap=int(hb.leap(y)), ylen=L, kind=kind,
                rh_wd=ny % 7, metonic=(y - 1) % 19 + 1, months_elapsed=months_elapsed, omer=hh.omer_day(f),
                hol=" | ".join(nm for nm, c in HOL.get(f, [])), cat=" | ".join(sorted({c for nm, c in HOL.get(f, [])})))

hdr = ["index", "civil_date", "t", "phi(Sun=0)", "weekday", "Delta_days", "x", "C", "z"]
for v in ("A", "B"):
    hdr += [f"{v}_heb_day", f"{v}_heb_month", f"{v}_heb_month_no(Nisan=1)", f"{v}_heb_year", f"{v}_day_of_heb_year",
            f"{v}_months_since_epoch", f"{v}_leap", f"{v}_year_length", f"{v}_year_kind", f"{v}_rosh_hashana_weekday",
            f"{v}_metonic_year", f"{v}_omer_day", f"{v}_holidays", f"{v}_categories", f"{v}_is_shabbat"]
rows = []; HA = []; HBv = []
for i, r in enumerate(R):
    f = dates[i].toordinal(); a = heb(f); b = heb(f + 1); HA.append(a); HBv.append(b)
    row = [i, r["date"], f, f % 7, hh.WD_HE[f % 7], r.get("Delta", ""), " ".join(map(str, r["x"])), r["C"], r["z"]]
    for h, ff in ((a, f), (b, f + 1)):
        row += [h["d"], h["mname"], h["m"], h["y"], h["doy"], h["months_elapsed"], h["leap"], h["ylen"], h["kind"],
                hh.WD_HE[h["rh_wd"]], h["metonic"], h["omer"], h["hol"], h["cat"], int(ff % 7 == 6)]
    rows.append(row)
with open("hebrew_timeline_S11.csv", "w", encoding="utf-8-sig", newline="") as fh:
    w = csv.writer(fh); w.writerow(hdr); w.writerows(rows)
with open("hebrew_holidays_5771_5787.csv", "w", encoding="utf-8-sig", newline="") as fh:
    w = csv.writer(fh); w.writerow(["civil_date", "weekday_no(Sun=0)", "weekday", "heb_day", "heb_month", "heb_year", "holiday", "category"])
    w.writerows(sorted(cal_rows))

P = print
P(f"calendar self-tests: {nk} known holiday dates exact; Hebrew round trip on {rt[2]:,} days exact")
P(f"records {n}: {R[0]['date']} .. {R[-1]['date']}  ->  Hebrew years {HA[0]['y']} .. {HA[-1]['y']}")
P(f"holiday calendar written: years {Y0}..{Y1}, {len(cal_rows)} holiday-days")
P(f"first record: A = {HA[0]['d']} {HA[0]['mname']} {HA[0]['y']} ; B = {HBv[0]['d']} {HBv[0]['mname']} {HBv[0]['y']}")
P(f"last  record: A = {HA[-1]['d']} {HA[-1]['mname']} {HA[-1]['y']} ; B = {HBv[-1]['d']} {HBv[-1]['mname']} {HBv[-1]['y']}")
f49 = dt.date(2026, 11, 10).toordinal(); a49, b49 = heb(f49), heb(f49 + 1)
P(f"step 1749 (2026-11-10): A = {a49['d']} {a49['mname']} {a49['y']} {('['+a49['hol']+']') if a49['hol'] else ''} ;"
  f" B = {b49['d']} {b49['mname']} {b49['y']} {('['+b49['hol']+']') if b49['hol'] else ''}")

P("\n=== records by weekday (civil date)")
P("  " + ", ".join(f"{hh.WD_HE[k]} {v}" for k, v in sorted(collections.Counter(d.toordinal() % 7 for d in dates).items())))
P("  under variant A the Hebrew weekday equals the civil weekday; under B it is the next day")
P(f"  records on Shabbat: variant A {sum(1 for d in dates if d.toordinal() % 7 == 6)} ; variant B {sum(1 for d in dates if (d.toordinal()+1) % 7 == 6)}")

for v, HH in (("A (before sunset)", HA), ("B (after sunset)", HBv)):
    P(f"\n=== variant {v}: records falling on a holiday, by category")
    cc = collections.Counter(); names = collections.Counter()
    for h in HH:
        for c in (h["cat"].split(" | ") if h["cat"] else []): cc[c] += 1
        for nm in (h["hol"].split(" | ") if h["hol"] else []): names[nm] += 1
    P(f"  records on any holiday day: {sum(1 for h in HH if h['hol'])} of {n}")
    for c in ("yom_tov", "chol_hamoed", "fast", "rabbinic", "erev", "rosh_chodesh", "national"):
        P(f"     {c:13s} {cc[c]:4d}")
    P("  by holiday name:")
    for nm, k in sorted(names.items(), key=lambda t: (-t[1], t[0])): P(f"     {nm:34s} {k:4d}")
    P("  records by Hebrew month:  " + ", ".join(f"{hh.MONTH_HE[m] if m != 12 else 'אדר/אדר א׳'} {k}"
                                                for m, k in sorted(collections.Counter(h['m'] for h in HH).items(), key=lambda t: (t[0] < 7, t[0]))))

P("\n=== intervals between consecutive records that contain a full festival day (yom tov), counted exactly")
iv = collections.Counter(); ivl = collections.defaultdict(list)
for i in range(1, n):
    f0, f1 = dates[i-1].toordinal(), dates[i].toordinal()
    inside = sorted({nm for f in range(f0 + 1, f1) for nm, c in HOL.get(f, []) if c == "yom_tov"})
    key = "contains yom tov" if inside else "no yom tov inside"
    iv[(key, R[i]["Delta"])] += 1
    if inside: ivl[R[i]["Delta"]].append((R[i-1]["date"], R[i]["date"], inside))
for key in ("contains yom tov", "no yom tov inside"):
    P(f"  {key:18s}: " + ", ".join(f"Delta={d}: {k}" for (kk, d), k in sorted(iv.items(), key=lambda t: t[0][1]) if kk == key))

P("\n=== the 7 long intervals (Delta >= 7): every holiday day inside")
for i in range(1, n):
    if R[i]["Delta"] >= 7:
        f0, f1 = dates[i-1].toordinal(), dates[i].toordinal()
        inside = [f"{dt.date.fromordinal(f).isoformat()} {nm}" for f in range(f0 + 1, f1) for nm, c in HOL.get(f, [])]
        P(f"  {R[i-1]['date']} -> {R[i]['date']} (Delta {R[i]['Delta']}): {len(inside)} holiday-days" + (": " + "; ".join(inside) if inside else ""))

P("\n=== festival periods: records dated inside each Pesach and Sukkot week (15-21 Nisan / 15-22 Tishri), variant A")
for y in range(HA[0]['y'], HA[-1]['y'] + 1):
    for lbl, m, d0, d1 in (("סוכות", 7, 15, 22), ("פסח", 1, 15, 21)):
        a0, a1 = hb.fixed_from_hebrew(y, m, d0), hb.fixed_from_hebrew(y, m, d1)
        if a1 < dates[0].toordinal() or a0 > dates[-1].toordinal(): continue
        inn = [R[i]["date"] for i in range(n) if a0 <= dates[i].toordinal() <= a1]
        P(f"  {lbl} {y} ({dt.date.fromordinal(a0)}..{dt.date.fromordinal(a1)}): {len(inn)} records {inn}")
