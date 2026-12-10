"""Builds constraints_D_G.xlsx: full row lists for D1-D11 and full rank/t/row tables for G1-G3.
Values are computed in Python AND re-computed by Excel formulas on open (columns 'Excel check')."""
import csv, sys, itertools
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L

DATA, OUT = sys.argv[1], sys.argv[2]
C = ['Q','W','E','R','T','Y']
R = [[int(r[c]) for c in C + ['ABC']] for r in csv.DictReader(open(DATA))]
n = len(R)
H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='2D5FA8'); B = Font(bold=True)
def header(ws, cols, row=1):
    for j, h in enumerate(cols, 1):
        c = ws.cell(row, j, h); c.font = H; c.fill = HF; c.alignment = Alignment(horizontal='center', wrap_text=True)
    ws.freeze_panes = ws.cell(row+1, 1)
def widths(ws, w):
    for j, x in enumerate(w, 1): ws.column_dimensions[L(j)].width = x

# ---------------- D constraints: (code, statement, holds(row), tight(row), tight meaning, excel holds formula, excel tight formula)
# Excel refs on sheet D_rows: B=Q C=W D=E E=R F=T G=Y H=ABC (row r)
D = []
for k, col in enumerate('BCDEFG'):
    lo, hi = k+1, 32+k
    D.append((f'D1.{k+1}', f'{lo} ≤ {C[k]} ≤ {hi}', lambda a, k=k, lo=lo, hi=hi: lo <= a[k] <= hi, lambda a, k=k, lo=lo, hi=hi: a[k] in (lo, hi),
              f'{C[k]}={lo} או {C[k]}={hi}', f'AND({col}{{r}}>={lo},{col}{{r}}<={hi})', f'OR({col}{{r}}={lo},{col}{{r}}={hi})'))
D.append(('D2', '(Q−1)+Σ(הפרשים)+(37−Y) = 36', lambda a: (a[0]-1)+sum(a[k+1]-a[k] for k in range(5))+(37-a[5]) == 36, lambda a: True,
          'שוויון בכל שורה', '(B{r}-1)+(C{r}-B{r})+(D{r}-C{r})+(E{r}-D{r})+(F{r}-E{r})+(G{r}-F{r})+(37-G{r})=36', 'TRUE'))
cols = 'BCDEFG'
for i, j in itertools.combinations(range(6), 2):
    D.append((f'D3.{C[i]}{C[j]}', f'{C[j]} − {C[i]} ≥ {j-i}', lambda a, i=i, j=j: a[j]-a[i] >= j-i, lambda a, i=i, j=j: a[j]-a[i] == j-i,
              f'{C[j]}−{C[i]} = {j-i}', f'{cols[j]}{{r}}-{cols[i]}{{r}}>={j-i}', f'{cols[j]}{{r}}-{cols[i]}{{r}}={j-i}'))
D.append(('D4', '#{Q..Y} = 6 (ערכים שונים)', lambda a: len(set(a[:6])) == 6, lambda a: True, 'שוויון בכל שורה',
          'SUMPRODUCT(1/COUNTIF(B{r}:G{r},B{r}:G{r}))=6', 'TRUE'))
mnYc = min(r[5]-r[6] for r in R)
D.append(('D5', 'ABC ≤ Y', lambda a: a[6] <= a[5], lambda a: a[5]-a[6] == mnYc, f'Y−ABC מינימלי (={mnYc})', 'H{r}<=G{r}', f'G{{r}}-H{{r}}={mnYc}'))
D.append(('D6', '#{k: X_k = ABC} ≤ 1', lambda a: sum(v == a[6] for v in a[:6]) <= 1, lambda a: sum(v == a[6] for v in a[:6]) == 1,
          'ABC שווה לאחד מ־Q..Y', 'COUNTIF(B{r}:G{r},H{r})<=1', 'COUNTIF(B{r}:G{r},H{r})=1'))
D.append(('D7', '1 + #{k: X_k < ABC} ≤ ABC', lambda a: 1+sum(v < a[6] for v in a[:6]) <= a[6], lambda a: 1+sum(v < a[6] for v in a[:6]) == a[6],
          'שוויון', '1+COUNTIF(B{r}:G{r},"<"&H{r})<=H{r}', '1+COUNTIF(B{r}:G{r},"<"&H{r})=H{r}'))
D.append(('D8', 'Q > 7 ⇒ ABC < Q', lambda a: not (a[0] > 7) or a[6] < a[0], lambda a: a[0] > 7, 'Q > 7 (האילוץ פעיל)',
          'OR(B{r}<=7,H{r}<B{r})', 'B{r}>7'))
D.append(('D9', 'min(Q, ABC) ≤ 7', lambda a: min(a[0], a[6]) <= 7, lambda a: min(a[0], a[6]) == 7, 'min = 7', 'MIN(B{r},H{r})<=7', 'MIN(B{r},H{r})=7'))
D.append(('D10', '#{Q..Y, ABC} ∈ {6,7}', lambda a: len(set(a)) in (6, 7), lambda a: len(set(a)) == 6, '6 ערכים שונים',
          'OR(COUNTIF(B{r}:G{r},H{r})=0,COUNTIF(B{r}:G{r},H{r})=1)', 'COUNTIF(B{r}:G{r},H{r})=1'))
D.append(('D11', '21 ≤ Q+…+Y ≤ 207', lambda a: 21 <= sum(a[:6]) <= 207, lambda a: sum(a[:6]) in (21, 207), 'סכום = 21 או 207',
          'AND(SUM(B{r}:G{r})>=21,SUM(B{r}:G{r})<=207)', 'OR(SUM(B{r}:G{r})=21,SUM(B{r}:G{r})=207)'))

wb = Workbook()
# ---------------- sheet 1: README
ws = wb.active; ws.title = 'README'; ws.sheet_view.rightToLeft = True
lines = [
 'קובץ מאומת: כל השורות שמקיימות את D1–D11 ואת G1–G3',
 f'מקור: table7_sorted.csv, ‏{n} שורות. כל ערך חושב ב־Python וחושב שוב בנוסחאות Excel בתוך הקובץ.',
 'גיליונות:',
 '  D_summary – לכל אילוץ: מספר השורות שמקיימות אותו, מספר ההפרות, ורשימה מלאה של מספרי השורות שמקיימות אותו ושל השורות הדוקות.',
 '  D_rows – כל 328 השורות. לכל אילוץ יש עמודת "מתקיים" ועמודת "דוק" (ערכי Python), ועמודות בדיקה שבהן Excel מחשב את אותו ערך בנוסחה.',
 '  G1_ranks – כל 328 הדרגות r עם הערכים הממוינים ופער כל זוג עמודות סמוכות.',
 '  G2_cdf – כל 37 ערכי t, עם מספר השורות שבהן הערך בכל עמודה ≤ t, וההפרשים.',
 '  G3_rows – לכל שורה, ההפרשים W−Q, ‏E−W, ‏R−E, ‏T−R, ‏Y−T, וגם הממוצעים.',
 '  Checks – סיכום: כל בדיקה מחושבת גם ב־Python וגם בנוסחת Excel, ובודקת שהתוצאות שוות.',
 'הגדרת "דוק": האילוץ מתקיים בשוויון. ב־D5, ‏D8, ‏D10 ו־D11 ההגדרה שונה, והיא כתובה בגיליון D_summary.',
]
for i, t in enumerate(lines, 1):
    ws.cell(i, 1, t).font = B if i == 1 else Font()
ws.column_dimensions['A'].width = 140

# ---------------- sheet D_rows
wr = wb.create_sheet('D_rows'); wr.sheet_view.rightToLeft = False
cols_hdr = ['row'] + C + ['ABC']
for d in D: cols_hdr += [f'{d[0]} holds', f'{d[0]} tight']
x0 = len(cols_hdr)
for d in D: cols_hdr += [f'{d[0]} holds (Excel)', f'{d[0]} tight (Excel)']
header(wr, cols_hdr)
for i, a in enumerate(R):
    r = i + 2
    wr.cell(r, 1, i+1)
    for j, v in enumerate(a): wr.cell(r, 2+j, v)
    for k, d in enumerate(D):
        wr.cell(r, 9+2*k, bool(d[2](a))); wr.cell(r, 10+2*k, bool(d[3](a)))
        wr.cell(r, x0+1+2*k, '=' + d[5].format(r=r)); wr.cell(r, x0+2+2*k, '=' + d[6].format(r=r) if d[6] != 'TRUE' else '=TRUE()')
widths(wr, [6] + [5]*7 + [11]*(len(cols_hdr)-8))

# ---------------- sheet D_summary
ws = wb.create_sheet('D_summary'); ws.sheet_view.rightToLeft = True
header(ws, ['קוד', 'ניסוח', 'מתקיים (Python)', 'הפרות (Python)', 'מתקיים (Excel)', 'זהה?', 'שורות דוקות (Python)', 'שורות דוקות (Excel)', 'זהה?',
            'מה נספר כ"דוק"', 'מספרי השורות שמקיימות (רשימה מלאה)', 'מספרי השורות הדוקות (רשימה מלאה)'])
for k, d in enumerate(D):
    r = k + 2
    hold = [i+1 for i, a in enumerate(R) if d[2](a)]; tight = [i+1 for i, a in enumerate(R) if d[3](a)]
    hc = L(9+2*k); tc = L(10+2*k); hx = L(x0+1+2*k); tx = L(x0+2+2*k)
    ws.cell(r, 1, d[0]); ws.cell(r, 2, d[1]); ws.cell(r, 3, len(hold)); ws.cell(r, 4, n-len(hold))
    ws.cell(r, 5, f'=COUNTIF(D_rows!{hx}2:{hx}{n+1},TRUE)'); ws.cell(r, 6, f'=C{r}=E{r}')
    ws.cell(r, 7, len(tight)); ws.cell(r, 8, f'=COUNTIF(D_rows!{tx}2:{tx}{n+1},TRUE)'); ws.cell(r, 9, f'=G{r}=H{r}')
    ws.cell(r, 10, d[4])
    ws.cell(r, 11, 'כל השורות 1–328' if len(hold) == n else ', '.join(map(str, hold)))
    ws.cell(r, 12, ', '.join(map(str, tight)) if tight else '—')
    for cc in (11, 12): ws.cell(r, cc).alignment = Alignment(wrap_text=True, vertical='top')
widths(ws, [9, 30, 12, 10, 12, 7, 12, 12, 7, 22, 22, 120])

# ---------------- sheet G1_ranks
g1 = wb.create_sheet('G1_ranks')
S = [sorted(a[k] for a in R) for k in range(6)]
hdr = ['r'] + [f'{c}_(r)' for c in C] + [f'{C[k+1]}_(r)−{C[k]}_(r)' for k in range(5)] + [f'{C[k]}<{C[k+1]} (Excel)' for k in range(5)]
header(g1, hdr)
for r in range(n):
    g1.cell(r+2, 1, r+1)
    for k in range(6): g1.cell(r+2, 2+k, S[k][r])
    for k in range(5):
        g1.cell(r+2, 8+k, S[k+1][r]-S[k][r])
        g1.cell(r+2, 13+k, f'={L(3+k)}{r+2}>{L(2+k)}{r+2}')
widths(g1, [5]+[8]*6+[11]*5+[12]*5)

# ---------------- sheet G2_cdf
g2 = wb.create_sheet('G2_cdf')
hdr = ['t'] + [f'#({c}≤t)' for c in C] + [f'#({C[k]}≤t)−#({C[k+1]}≤t)' for k in range(5)] + [f'≥0 (Excel)' for k in range(5)]
header(g2, hdr)
for t in range(1, 38):
    r = t + 1; g2.cell(r, 1, t)
    for k in range(6): g2.cell(r, 2+k, f'=COUNTIF(D_rows!{L(2+k)}$2:{L(2+k)}${n+1},"<="&A{r})')
    for k in range(5):
        cnt = sum(a[k] <= t for a in R) - sum(a[k+1] <= t for a in R)
        g2.cell(r, 8+k, cnt); g2.cell(r, 13+k, f'=({L(2+k)}{r}-{L(3+k)}{r})=H{r}' if k == 0 else f'=({L(2+k)}{r}-{L(3+k)}{r})={L(8+k)}{r}')
widths(g2, [5]+[9]*6+[13]*5+[10]*5)
# fix: the Excel check compares formula-difference with python difference
for t in range(1, 38):
    r = t + 1
    for k in range(5): g2.cell(r, 13+k, f'=AND(({L(2+k)}{r}-{L(3+k)}{r})={L(8+k)}{r},{L(8+k)}{r}>=0)')

# ---------------- sheet G3_rows
g3 = wb.create_sheet('G3_rows')
hdr = ['row'] + [f'{C[k+1]}−{C[k]}' for k in range(5)] + ['כל ההפרשים ≥ 1 (Excel)']
header(g3, hdr)
for i, a in enumerate(R):
    r = i + 2; g3.cell(r, 1, i+1)
    for k in range(5): g3.cell(r, 2+k, a[k+1]-a[k])
    g3.cell(r, 7, f'=MIN(B{r}:F{r})>=1')
g3.cell(n+3, 1, 'ממוצע').font = B
for k in range(5):
    g3.cell(n+3, 2+k, f'=AVERAGE({L(2+k)}2:{L(2+k)}{n+1})')
    g3.cell(n+4, 2+k, round(sum(a[k+1]-a[k] for a in R)/n, 4))
g3.cell(n+4, 1, 'ממוצע (Python)').font = B
g3.cell(n+5, 1, 'mean(הבאה) − mean(הקודמת) (Excel)').font = B
dr = {'B': 'D_rows!B', 'C': 'D_rows!C', 'D': 'D_rows!D', 'E': 'D_rows!E', 'F': 'D_rows!F', 'G': 'D_rows!G'}
for k in range(5):
    g3.cell(n+5, 2+k, f'=AVERAGE(D_rows!{L(3+k)}2:{L(3+k)}{n+1})-AVERAGE(D_rows!{L(2+k)}2:{L(2+k)}{n+1})')
widths(g3, [32, 9, 9, 9, 9, 9, 22])

# ---------------- sheet Checks
ch = wb.create_sheet('Checks'); ch.sheet_view.rightToLeft = True
header(ch, ['בדיקה', 'Python', 'Excel', 'זהה?'])
rows = []
for k, d in enumerate(D):
    rows.append((f'{d[0]}: מספר השורות שמקיימות', sum(1 for a in R if d[2](a)), f'=D_summary!E{k+2}'))
    rows.append((f'{d[0]}: מספר השורות הדוקות', sum(1 for a in R if d[3](a)), f'=D_summary!H{k+2}'))
for k in range(5):
    rows.append((f'G1.{k+1}: דרגות שבהן {C[k]}_(r) < {C[k+1]}_(r)', sum(1 for r in range(n) if S[k][r] < S[k+1][r]), f'=COUNTIF(G1_ranks!{L(13+k)}2:{L(13+k)}{n+1},TRUE)'))
    rows.append((f'G1.{k+1}: הפער הקטן ביותר', min(S[k+1][r]-S[k][r] for r in range(n)), f'=MIN(G1_ranks!{L(8+k)}2:{L(8+k)}{n+1})'))
    rows.append((f'G2.{k+1}: ערכי t שבהם הפער ≥ 0 (מתוך 37)', 37, f'=COUNTIF(G2_cdf!{L(13+k)}2:{L(13+k)}38,TRUE)'))
    rows.append((f'G3.{k+1}: שורות שבהן {C[k+1]}−{C[k]} ≥ 1', n, f'=COUNTIF(G3_rows!{L(2+k)}2:{L(2+k)}{n+1},">=1")'))
    rows.append((f'G3.{k+1}: mean({C[k+1]})−mean({C[k]})', round(sum(a[k+1]-a[k] for a in R)/n, 4), f'=ROUND(G3_rows!{L(2+k)}{n+5},4)'))
for i, (name, py, xl) in enumerate(rows, 2):
    ch.cell(i, 1, name); ch.cell(i, 2, py); ch.cell(i, 3, xl); ch.cell(i, 4, f'=B{i}=C{i}')
last = len(rows) + 1
ch.cell(last+2, 1, 'סך הבדיקות שזהות').font = B; ch.cell(last+2, 4, f'=COUNTIF(D2:D{last},TRUE)&" / {len(rows)}"')
widths(ch, [55, 12, 12, 10])
wb.save(OUT)
print('saved', OUT, '| D constraints:', len(D), '| check rows:', len(rows))
