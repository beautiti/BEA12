import openpyxl
ws=openpyxl.load_workbook('R1/data/jspreadsheet.xlsx',read_only=True).active
rows=list(ws.iter_rows(values_only=True))[1:]
from collections import Counter
for k in range(9): print(k,Counter(type(r[k]).__name__ for r in rows))
print(rows[19:22])
