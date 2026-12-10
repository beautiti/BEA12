import pandas as pd
x=pd.read_excel('R1/data/jspreadsheet.xlsx',sheet_name=None)
for k,v in x.items(): print(k,v.shape); print(v.head(8)); print(v.tail(3))
