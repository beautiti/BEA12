#!/usr/bin/env python3
"""S11 trajectory loader.  Input: stage2_colex_formal.csv (from R1/data/, sha256 fd6e00da...).
Output: s11.json  — 1,749 records in date order with x, C, rank, z, phi, Delta."""
import csv, datetime as dt, json, collections
SRC="stage2_colex_formal.csv"
rows=[]
for r in csv.DictReader(open(SRC)):
    if r["segment"]!="S11": continue
    rows.append(dict(date=r["date"], id=int(r["id"]),
        x=[int(r[k]) for k in ("Q","W","E","R","T","y")], C=int(r["Abc"]),
        rank=int(r["rank"]), z=int(r["z=K*rank+d"])))
rows.sort(key=lambda r:(r["date"], r["id"]))
n=len(rows)
for r in rows: r["phi"]=(dt.date.fromisoformat(r["date"]).weekday()-1)%7     # Tue = 0
for i in range(1,n):
    rows[i]["Delta"]=(dt.date.fromisoformat(rows[i]["date"])-dt.date.fromisoformat(rows[i-1]["date"])).days
print("records:",n)
print("first:",rows[0]["date"],rows[0]["x"],"C",rows[0]["C"],"z",rows[0]["z"])
print("last :",rows[-1]["date"],rows[-1]["x"],"C",rows[-1]["C"],"z",rows[-1]["z"])
print("all z distinct:", len({r['z'] for r in rows})==n)
print("z == 7*rank + (C-1) on all:", all(r["z"]==7*r["rank"]+r["C"]-1 for r in rows))
print("phi_t = phi_(t-1)+Delta_t mod 7 on all:",
      all((rows[i-1]["phi"]+rows[i]["Delta"])%7==rows[i]["phi"] for i in range(1,n)))
print("Delta distribution:", dict(sorted(collections.Counter(rows[i]["Delta"] for i in range(1,n)).items())))
json.dump(rows,open("s11.json","w"))
