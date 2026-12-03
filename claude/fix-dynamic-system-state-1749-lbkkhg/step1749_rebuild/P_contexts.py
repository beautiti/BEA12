"""Pre-registered calendar context families for every transition t -> t+1 (PREREG_P.md).
Contexts depend on dates only, so they are identical for the real and the planted datasets.
Hebrew fields are taken for the TARGET date, variant B (after sunset = next civil day), except hmonthA."""
import datetime as dt
import hebrew as hb
from hdate import HDateInfo

def build(R):
    n = len(R); T = n - 1
    d = [dt.date.fromisoformat(r["date"]) for r in R]
    ctx = {k: [] for k in ["all", "phi", "phi_h", "hmonthA", "hmonthB", "season", "hmlen", "ylen", "leap", "metonic",
                           "holtype", "gmonth", "gday", "hday"] + [f"dmod{m}" for m in range(2, 11)]}
    year = []
    for t in range(T):
        tgt = d[t + 1]; f = tgt.toordinal()
        yA, mA, dA = hb.hebrew_from_fixed(f)
        yB, mB, dB = hb.hebrew_from_fixed(f + 1)
        ctx["all"].append(0)
        ctx["phi"].append(d[t].toordinal() % 7)
        ctx["phi_h"].append((d[t].toordinal() % 7, (tgt - d[t]).days))
        ctx["hmonthA"].append(mA); ctx["hmonthB"].append(mB)
        ctx["season"].append(0 if mB in (7, 8, 9) else 1 if mB in (10, 11, 12, 13) else 2 if mB in (1, 2, 3) else 3)
        ctx["hmlen"].append(hb.month_length(mB, yB))
        ctx["ylen"].append(hb.year_length(yB)); ctx["leap"].append(int(hb.leap(yB)))
        ctx["metonic"].append((yB - 1) % 19 + 1)
        ctx["holtype"].append("|".join(sorted({h.type.name for h in HDateInfo(tgt + dt.timedelta(1), diaspora=False).holidays})) or "none")
        ctx["gmonth"].append(tgt.month); ctx["gday"].append(tgt.day); ctx["hday"].append(dB)
        for m in range(2, 11): ctx[f"dmod{m}"].append(f % m)
        year.append(yB)
    return ctx, year
