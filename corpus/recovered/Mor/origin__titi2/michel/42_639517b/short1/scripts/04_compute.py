"""Step 4: numbers recomputed from the raw log (inputs/analysis_scripts/raw/jspreadsheet.xlsx) and by exact
enumeration. Each number is tied to ONE existing meaning_id of the closed dictionary and to a claim line that the
script locates verbatim inside the 29 files (file + line). Population is explicit for every number.
Writes out/04_numbers.tsv, out/04_numbers.json, out/04_records_parsed.tsv (the parsed log, one row per record)."""
import datetime, itertools, math, os, warnings
from common import DUP, XLSX, OUT, iter_lines, write_tsv, dump
import openpyxl

warnings.simplefilter('ignore')
ws = openpyxl.load_workbook(XLSX).active
raw = list(ws.iter_rows(values_only=True))
header, body = raw[0], raw[1:]


def pdate(v):
    if isinstance(v, datetime.datetime):
        return v.date(), 'datetime'
    return datetime.datetime.strptime(str(v).strip(), '%d/%m/%Y').date(), 'text dd/mm/yyyy'


R = []
for i, r in enumerate(body, 2):
    d, kind = pdate(r[1])
    R.append({'xlsx_row': i, 'id': int(r[0]), 'date': d, 'date_cell': kind, 'x': [int(v) for v in r[2:8]], 'C': int(r[8])})
R.sort(key=lambda r: r['date'])
write_tsv(os.path.join(OUT, '04_records_parsed.tsv'), ['xlsx_row', 'id', 'date', 'date_cell_type', 'Q', 'W', 'E', 'R', 'T', 'y', 'Abc'],
          [[r['xlsx_row'], r['id'], r['date'], r['date_cell']] + r['x'] + [r['C']] for r in R])

POP = {
    'ALL_4558': R,
    'SYS': [r for r in R if max(r['x']) <= 37 and r['C'] <= 7],
    'S11': [r for r in R if r['date'] >= datetime.date(2011, 3, 3)],
    'W328': [r for r in R if 3649 <= r['id'] <= 3976],
}
POPDEF = {
    'ALL_4558': 'כל השורות בקובץ הגולמי',
    'SYS': 'כל ערכי QWERTY ≤ 37 ו-C ≤ 7 (ההגדרה בציטוט D1.population)',
    'S11': 'תאריך ≥ 2011-03-03 (הגבול בהגדרת R9.regime / S11.regime)',
    'W328': 'מזהים 3649–3976 (W328.window)',
}

_cache = {}
def claim(rel, *subs):
    """Locate the first line of an input file containing every substring. Returns 'rel:line' or ''."""
    path = os.path.join(DUP, rel)
    if path not in _cache:
        _cache[path] = list(iter_lines(path))
    for ln, t in _cache[path]:
        if all(s in t for s in subs):
            return f'mapping/duplicates/{rel}:{ln}'
    return ''


def trans(rs):
    return list(zip(rs, rs[1:]))

N = []
def num(nid, meaning_id, population, definition, value, claimed, loc, kind='computed'):
    match = (str(value) == str(claimed)) if claimed != '' else None
    N.append({'num_id': nid, 'meaning_id': meaning_id, 'population': population, 'definition': definition,
              'computed_value': value, 'claimed_value': claimed, 'claim_location': loc,
              'match': match, 'kind': kind, 'script': 'scripts/04_compute.py', 'output_file': 'out/04_numbers.json',
              'locator': f'num_id={nid}'})

c376 = math.comb(37, 6)
num('N01', 'Del.simplex6', 'S11', 'C(37,6): מספר השישיות הממוינות מתוך [37] (N_A = 37 ב-S11, ראו N26)', f'{c376:,}', '2,324,784', claim('raw/curated_meanings.tsv', 'Del.simplex6', '2,324,784'))
num('N02', 'cD.domain', 'S11', '7·C(37,6): הזוגות (x,C) עם C ∈ [7] (K = 7 ו-N_A = 37 ב-S11, ראו N27)', f'{7 * c376:,}', '16,273,488', claim('raw/curated_meanings.tsv', 'cD.domain', '16,273,488'))
s11 = POP['S11']
num('N03', 'S11.regime', 'S11', 'מספר הרשומות עם תאריך ≥ 2011-03-03', f'{len(s11):,}', '1,749', claim('raw/curated_meanings.tsv', 'S11.regime', '1,749'))
num('N04', 'D4.population', 'S11', 'תאריך הרשומה הראשונה והאחרונה ב-S11', f"{s11[0]['date']}..{s11[-1]['date']}", '2011-03-05..2026-11-07',
    claim('raw/curated_quotes.tsv', 'D4.population', '2011-03-05', '2026-11-07'))
num('N05', 'Gam.pairs', 'S11', 'מספר זוגות עוקבים (n, n+1) בתוך S11', f'{len(s11) - 1:,}', '1,748', claim('raw/curated_meanings.tsv', 'Gam.pairs', '1,748'))
w = POP['W328']
num('N06', 'W328.window', 'W328', 'מספר שורות, מזהה מינימלי ומקסימלי, טווח תאריכים',
    f"{len(w)} rows; ids {min(r['id'] for r in w)}–{max(r['id'] for r in w)}; {w[0]['date']}..{w[-1]['date']}",
    '328 rows; ids 3649–3976; 2024-01-02..2026-10-17', claim('raw/curated_meanings.tsv', 'W328.window', '3649–3976'))
num('N07', 'W328.window', 'W328', 'כל השורות ב-W328 בתוך S11 (תאריך ≥ 2011-03-03)', str(all(r['date'] >= datetime.date(2011, 3, 3) for r in w)), 'True',
    claim('raw/curated_meanings.tsv', 'W328.window', 'בתוך S11'))
sysp = POP['SYS']
out31 = sum(max(r['x']) > 37 for r in R)
cgt7 = sum(max(r['x']) <= 37 and r['C'] > 7 for r in R)
num('N08', 'D1.population', 'SYS', 'מספר הרשומות עם max(x) ≤ 37 ו-C ≤ 7', f'{len(sysp):,}', '2,505', claim('raw/curated_quotes.tsv', 'D1.population', '2,505 איברים'))
num('N09', 'D1.population', 'ALL_4558', 'רשומות עם max(x) > 37 (מחוץ ל-31Δ_6)', f'{out31:,}', '1,079', claim('raw/curated_quotes.tsv', 'D1.population', '1,079'))
num('N10', 'D1.population', 'ALL_4558', 'רשומות עם max(x) ≤ 37 ו-C > 7', f'{cgt7:,}', '974', claim('raw/curated_quotes.tsv', 'D1.population', '974'))
num('N11', 'E1.count', 'ALL_4558', 'מספר השורות בקובץ', f'{len(R):,}', '4,558', claim('raw/curated_quotes.tsv', 'E1.count', '4,558 שורות'))
num('N12', 'E1.count', 'SYS', '"2,505 עוברות את הסינון": משוחזר רק כהגדרת SYS של D1 (max(x) ≤ 37, C ≤ 7); ראו N13–N14', f'{len(sysp):,}', '2,505',
    claim('raw/curated_quotes.tsv', 'E1.count', '2,505 עוברות'))


def efilter(rs, owner):
    seen, out = set(), []
    for r in rs:
        x, C = r['x'], r['C']
        k = (tuple(x), C)
        if k in seen:
            continue
        seen.add(k)
        if C in ((x[3], x[4], x[5]) if owner else (x[4], x[5])):
            continue
        if x[0] > (23 if owner else 24) or x[5] < 11:
            continue
        if not ((41 <= sum(x) <= 182) if owner else (39 <= sum(x) <= 187)):
            continue
        out.append(r)
    return out
num('N13', 'E1.count', 'ALL_4558', 'קריאה שלי של E1,E2,E4,E5,E7 בנוסח הבעלים (ייחודיות (x,C); C∉{R,T,y}; Q≤23; y≥11; 41≤Σx≤182)',
    f'{len(efilter(R, True)):,}', '2,505', claim('raw/curated_quotes.tsv', 'E1.count', '2,505 עוברות'), kind='computed_interpretation')
num('N14', 'E1.count', 'ALL_4558', 'קריאה שלי בנוסח הסוכן (C∉{T,y}; Q≤24; y≥11; 39≤Σx≤187)',
    f'{len(efilter(R, False)):,}', '2,505', claim('raw/curated_quotes.tsv', 'E1.count', '2,505 עוברות'), kind='computed_interpretation')

# Omega_S11 by exact enumeration over all sorted 6-subsets of [37] and C in [7]
f0 = holes = m12 = 0
for x in itertools.combinations(range(1, 38), 6):
    if x[0] > 24 or x[5] < 11 or x[1] in (29, 30, 31, 33) or x[4] in (5, 6, 8):
        continue
    nc = min(7, x[3])
    f0 += nc
    if x[5] not in (12, 14):
        holes += nc
        m12 += 1
num('N15', 'OmS11.without', 'S11', 'F_0 = D ∩ {C ≤ x_4} ∩ {x_1 ≤ 24, x_6 ≥ 11, x_2 ∉ {29,30,31,33}, x_5 ∉ {5,6,8}}, מנייה מלאה', f'{f0:,}', '16,222,857',
    claim('raw/curated_quotes.tsv', 'OmS11.without', '16,222,857'))
num('N16', 'OmS11.with_holes', 'S11', 'F_0 ∩ {x_6 ∉ {12,14}} (החורים של x_6 ב-S11), מנייה מלאה', f'{holes:,}', '16,211,398',
    claim('raw/curated_quotes.tsv', 'OmS11.with_holes', '16,211,398', '16,222,857'))
num('N17', 'OmS11.with_holes', 'S11', 'מספר ה-x בלבד אחרי תנאי ה-x של F_0 והחורים של x_6', f'{m12:,}', '2,317,180',
    claim('raw/curated_quotes.tsv', 'OmS11.with_holes', '2,317,180'))


def zcheck(rs, h_of):
    ok = tot = 0
    for a, b in trans(rs):
        h = (b['date'] - a['date']).days
        tot += 1
        ok += (a['date'].toordinal() + h_of(h)) % 7 == b['date'].toordinal() % 7
    return f'{ok:,}/{tot:,}'
num('N18', 'Z1.law', 'ALL_4558', 'φ_n+1 ≡ φ_n + h_n (mod 7), h_n = t_n+1 − t_n (D1.time_law), φ = מספר הימים mod 7, על כל המעברים העוקבים בקובץ ממוין לפי תאריך',
    zcheck(R, lambda h: h), '4,557/4,557', claim('raw/curated_quotes.tsv', 'Z1.law', '4,557/4,557'))
num('N19', 'D2.weekday_law', 'ALL_4558', 'φ_n+1 ≡ φ_n + h_n (mod 7), h_n = t_n+1 − t_n, על כל המעברים העוקבים בקובץ ממוין לפי תאריך', zcheck(R, lambda h: h), '4,557/4,557', claim('raw/curated_quotes.tsv', 'D2.weekday_law', '4,557/4,557'))
num('N20', 'Z2.phi', 'S11', 'φ_n+1 = (φ_n + h_n+1) mod 7, h_n+1 = t_n+1 − t_n, בתוך S11', zcheck(s11, lambda h: h), '1,748/1,748', claim('raw/curated_quotes.tsv', 'Z2.phi', '1,748/1,748'))
num('N21', 'Z2.phi', 'ALL_4558', 'φ_n+1 = (φ_n + h_n+1) mod 7, h_n+1 = t_n+1 − t_n, על כל המעברים העוקבים בקובץ', zcheck(R, lambda h: h), '4,557/4,557', claim('raw/curated_quotes.tsv', 'Z2.phi', '4,557/4,557'))
hs = [(b['date'] - a['date']).days for a, b in trans(R)]
num('N22', 'D4.order', 'ALL_4558', 'h_n ≥ 2 על כל המעברים העוקבים', f'{sum(h >= 2 for h in hs):,}/{len(hs):,}', '4,557/4,557', claim('raw/curated_quotes.tsv', 'D4.order', '4,557/4,557'))
chain = [r for r in R if all(a < b for a, b in zip(r['x'], r['x'][1:]))]
bad = [r for r in R if r not in chain]
num('N23', 'G1.owner_law2', 'ALL_4558', 'x_1 < … < x_6 (חלק השרשרת בלבד)', f'{len(chain):,}/{len(R):,}', '4,557/4,558', claim('raw/curated_quotes.tsv', 'G1.owner_law2', '4,557/4,558'))
num('N24', 'G1.owner_law2', 'ALL_4558', 'הרשומה החריגה: תאריך, T, y', '; '.join(f"{r['date']} T={r['x'][4]} y={r['x'][5]}" for r in bad), '1983-04-19 T=34 y=33',
    claim('raw/curated_quotes.tsv', 'G1.owner_law2', '1983-04-19'))
num('N25', 'P1.axiom', 'W328', '1 ≤ Q..Y ≤ 37 בכל שורה', f"{sum(all(1 <= v <= 37 for v in r['x']) for r in w)}/{len(w)}", '328/328', claim('raw/curated_quotes.tsv', 'P1.axiom', '328/328'))
num('N26', 'NA.max', 'S11', 'max x ב-S11', max(max(r['x']) for r in s11), 37, claim('raw/curated_meanings.tsv', 'NA.max', '37 ב-S11'))
num('N27', 'R9.regime', 'S11', 'K = max C ו-N_A = max x בשורות מ-2011-03-03', f"K={max(r['C'] for r in s11)}, N_A={max(max(r['x']) for r in s11)}", 'K=7, N_A=37',
    claim('raw/curated_meanings.tsv', 'R9.regime', 'K=7, N_A=37'))
# data checks of formal laws (no number is claimed in the source; the law itself stays [נקבע])
num('N28', 'M1.law', 'S11', 'מספר הרשומות ב-S11 שמקיימות k ≤ x_k ≤ 37 − 6 + k לכל k', f"{sum(all(k <= r['x'][k-1] <= 31 + k for k in range(1, 7)) for r in s11)}/{len(s11)}", '', '', kind='data_check_of_formal_law')
num('N29', 'M3.law', 'S11', 'מספר הרשומות ב-S11 עם 1 ≤ C ≤ 7', f"{sum(1 <= r['C'] <= 7 for r in s11)}/{len(s11)}", '', '', kind='data_check_of_formal_law')
num('N30', 'M4.law', 'S11', 'מספר הרשומות ב-S11 עם C ≤ x_4', f"{sum(r['C'] <= r['x'][3] for r in s11)}/{len(s11)}", '', '', kind='data_check_of_formal_law')
num('N31', 'M4.law', 'S11', 'מספר הרשומות ב-S11 עם C ∉ x', f"{sum(r['C'] not in r['x'] for r in s11)}/{len(s11)}", '', '', kind='data_check_of_formal_law')
num('N32', 'M1.law', 'SYS', 'מספר הרשומות ב-SYS שמקיימות k ≤ x_k ≤ 31 + k', f"{sum(all(k <= r['x'][k-1] <= 31 + k for k in range(1, 7)) for r in sysp)}/{len(sysp)}", '', '', kind='data_check_of_formal_law')

for n in N:
    if n['claimed_value'] != '' and not n['claim_location']:
        n['match'] = None
        n['kind'] += ' (claim line NOT located)'
write_tsv(os.path.join(OUT, '04_numbers.tsv'), list(N[0].keys()), [list(n.values()) for n in N])
dump(os.path.join(OUT, '04_numbers.json'), {'populations': {k: {'definition': POPDEF[k], 'n_records': len(v)} for k, v in POP.items()},
     'xlsx_header': [str(h) for h in header], 'numbers': N})
for n in N:
    print(n['num_id'], n['meaning_id'], n['population'], n['computed_value'], '| claimed', n['claimed_value'], '| match', n['match'], '|', n['claim_location'])
