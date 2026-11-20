import pandas as pd
d=pd.read_csv('R1/data/stage2_colex_formal.csv'); print(d.columns.tolist()); print(d.groupby('segment').agg({c:['min','max','count'] for c in d.columns if c not in ('segment',)}).to_string()[:4000])
