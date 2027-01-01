"""Facts for the protocol with D = simplex x {1..K} x {Tue, Sat}. Per regime (dates from the report's regime table):
records, Tue/Sat points, excluded points by weekday, steps of f (adjacent records, Tue->Sat gap 4 or Sat->Tue gap 3),
max coordinate values, repeated points of D (same (s, C, w)) and whether their successors agree.
No model, no randomness. Usage: python3 -I d_weekday_facts.py <raw.xlsx>"""
import sys, hashlib, json, collections
import numpy as np, pandas as pd
raw = sys.argv[1]; O = {"raw_sha256": hashlib.sha256(open(raw, "rb").read()).hexdigest()}
df = pd.read_excel(raw); df.columns = ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"]
df["date"] = pd.to_datetime(df["date"], dayfirst=True, format="mixed"); d = df.sort_values("date").reset_index(drop=True)
reg = [("S1","1968-09-03","1971-11-30"),("S2","1971-12-07","1971-12-21"),("S3","1972-01-04","1982-01-12"),
       ("S4","1982-01-19","1986-06-10"),("S5","1986-06-17","1990-11-06"),("S6","1990-11-13","1993-09-07"),
       ("S7","1993-09-14","2000-07-04"),("S8","2000-07-08","2004-03-09"),("S9","2004-03-12","2009-02-24"),
       ("S10","2009-02-28","2011-03-01"),("S11","2011-03-05","2026-11-07")]
for nm, a, b in reg:
    r = d[(d.date >= a) & (d.date <= b)].reset_index(drop=True)
    X = r[list("QWERTy")].to_numpy(np.int64); C = r.Abc.to_numpy(np.int64); N = int(X.max()); K = int(C.max())
    wd = r.date.dt.weekday.to_numpy()                       # Tue = 1, Sat = 5
    keep = np.isin(wd, [1, 5]); gap = np.diff(r.date.to_numpy()).astype("timedelta64[D]").astype(int)
    step = keep[:-1] & keep[1:] & (((wd[:-1] == 1) & (wd[1:] == 5) & (gap == 4)) | ((wd[:-1] == 5) & (wd[1:] == 1) & (gap == 3)))
    abc_in = int((X == C[:, None]).any(1).sum())
    if abc_in == 0:                                          # 7-subset with a marked element: slack over 8 parts, sum N-7
        Y = np.sort(np.column_stack([X, C]), 1); s = np.column_stack([Y[:, 0] - 1] + [Y[:, k+1] - Y[:, k] - 1 for k in range(6)] + [N - Y[:, 6]])
        mark = (Y == C[:, None]).argmax(1) + 1; pt = np.column_stack([s, mark, wd])
    else:                                                    # 6-subset slack over 7 parts, sum N-6, plus C
        s = np.column_stack([X[:, 0] - 1] + [X[:, k+1] - X[:, k] - 1 for k in range(5)] + [N - X[:, 5]]); pt = np.column_stack([s, C, wd])
    src = collections.defaultdict(set)
    for i in np.nonzero(step)[0]: src[tuple(pt[i])].add(tuple(pt[i + 1]))
    rep = collections.Counter(tuple(p) for p in pt[keep])
    O[nm] = dict(records=len(r), max_label=N, max_C=K, abc_in_x_rows=abc_in, slack_parts=int(s.shape[1]), slack_sum=int(s[0].sum()),
                 max_slack=int(s.max()), tue_sat_points=int(keep.sum()), tue=int((wd == 1).sum()), sat=int((wd == 5).sum()),
                 excluded_by_weekday={k: int(v) for k, v in collections.Counter(r.date[~keep].dt.day_name()).items()},
                 steps_tue_to_sat=int((step & (wd[:-1] == 1)).sum()), steps_sat_to_tue=int((step & (wd[:-1] == 5)).sum()),
                 distinct_points=len(rep), points_seen_twice_or_more=sum(1 for v in rep.values() if v > 1),
                 step_sources_with_conflicting_successors=sum(1 for v in src.values() if len(v) > 1))
json.dump(O, open("d_weekday_facts_output.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(O, indent=1, ensure_ascii=False))
