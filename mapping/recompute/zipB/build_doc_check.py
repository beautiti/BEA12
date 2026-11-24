# lines 1-31 of zip_B doc/build_doc.py (transcription cross-check only; images are missing)
import base64, csv, re, sys, statistics as st
import sys; DATA = sys.argv[1]
def tbl(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    td = lambda x: f'<td dir="ltr">{x}</td>' if not re.search('[֐-׿]', re.sub('<[^>]+>', '', str(x))) else f'<td>{x}</td>'
    return '<table><thead><tr>' + h + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(td(x) for x in r) + '</tr>' for r in rows) + '</tbody></table>'
L = lambda x: f'<span dir="ltr" class="m">{x}</span>'

# ---------- transcription of image 1 (section 2) ----------
T2 = [  # n, min, 5%, Q1, median, mean, Q3, 95%, max, sd, IQR, skew, kurt, mode
 ['Q',  328, 1, 1, 2, 4, 5.75, 8.25, 16, 23, 4.93, 6.25, 1.24, 1, 1],
 ['W',  328, 2, 3, 6, 10, 11.07, 15, 22, 28, 6.11, 9, 0.54, -0.61, 7],
 ['E',  328, 3, 7, 11.75, 17, 16.79, 22, 27, 33, 6.4, 10.25, 0.07, -0.82, 18],
 ['R',  328, 6, 11, 18, 22, 21.91, 26, 31, 35, 5.9, 8, -0.3, -0.34, 24],
 ['T',  328, 7, 17.35, 24, 28, 27.13, 31, 35, 36, 5.57, 7, -0.82, 0.77, 30],
 ['Y',  328, 11, 24.35, 31, 34, 32.59, 36, 37, 37, 4.34, 5, -1.59, 3.31, 37],
 ['ABC',328, 1, 1, 2, 4, 4.09, 6, 7, 7, 1.95, 4, -0.09, -1.22, 5]]
B2 = {'lo': [67, 10, 1, 2, 1, 1, 38], 'hi': [1, 1, 1, 2, 5, 50, 43], 'dist': [23, 26, 30, 29, 29, 21, 7]}
cols = ['Q','W','E','R','T','Y','ABC']

# ---------- cross-check transcription against the raw data ----------
rows = [[int(r[c]) for c in cols] for r in csv.DictReader(open(DATA))]
chk = []
for j, c in enumerate(cols):
    x = [r[j] for r in rows]; t = T2[j]
    ok = (len(x) == t[1] and min(x) == t[2] and max(x) == t[9] and st.median(x) == t[5] and round(st.mean(x), 2) == t[6]
          and round(st.stdev(x), 2) == t[10] and st.mode(x) == t[14] and len(set(x)) == B2['dist'][j]
          and x.count(min(x)) == B2['lo'][j] and x.count(max(x)) == B2['hi'][j])
    chk.append(ok)
print('transcription of image 1 matches the raw data:', sum(chk), 'of 7 columns')
