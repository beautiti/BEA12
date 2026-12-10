# Add planted-dataset hook to loader
# timestamp: 2026-11-14T06:59:17.977Z
python3 - <<'EOF'
p='t_lib.py'; s=open(p).read()
s=s.replace('''def load(dataset):
    """dataset 'S11' (1,749 records) or 'FULL' (4,558 records); chronological by (date, id)"""
    rows, s11 = load_s11(XLSX)''','''def load(dataset):
    """dataset 'S11' (1,749 records) or 'FULL' (4,558 records); chronological by (date, id).
    Validation (protocol stage 8): if the environment variable T_PLANT names a JSON file, that planted dataset
    (same days, modified records) is loaded instead, so every stage script runs unchanged on it."""
    if os.environ.get("T_PLANT"):
        q = json.load(open(os.environ["T_PLANT"]))
        dates = [datetime.date.fromisoformat(x) for x in q["dates"]]
        return dict(dataset=dataset, d=np.array([x.toordinal() for x in dates], dtype=np.int64), X=np.array(q["X"], dtype=np.int64),
                    Abc=np.array(q["Abc"], dtype=np.int64), dates=dates, ids=list(range(len(dates))), n=len(dates))
    rows, s11 = load_s11(XLSX)''')
open(p,'w').write(s)
EOF
grep -n "T_SECTIONS" t_stage3.py | head -2; wc -l < results/S11_stage2_output.txt
