def main():
    xl, sp = get_args()
    df, segs, issues = load_data(xl, sp)
    print("T03 -- row counts")
    print("total data rows in file =", len(df))
    print("rows with no segment =", int(df["segment"].isna().sum()))
    for s in segs:
        sub = df[df["segment"] == s["segment"]]
        print(f"{s['segment']}: rows = {len(sub)}  (range {s['start']}..{s['end']}; observed first {sub['date'].min()} last {sub['date'].max()})")
    print("sum over segments =", int(sum((df['segment'] == s['segment']).sum() for s in segs)))
    w = window_w328(df)
    print("W328 (id 3649..3976): rows =", len(w))
    print("W328 first date =", w["date"].min(), " last date =", w["date"].max())
    print("W328 id min/max present =", int(w["id"].min()), int(w["id"].max()))
    print("W328 segments:", sorted(w["segment"].dropna().unique().tolist()))
