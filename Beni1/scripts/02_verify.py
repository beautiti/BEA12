#!/usr/bin/env python3
"""Beni1 / step 02 — stage 2 "אומת" (verified): deterministic extraction computed from the raw file only.

Input : inputs/records.tsv (built by 00_inputs.py from jspreadsheet.xlsx + 06 table §3.2 lines 422-432).
Every test is computed SEPARATELY for every population. A population is (predicate, n). Nothing is pooled.

Populations
  POP-ALL    all 4,558 rows (S1..S11)
  POP-Sk     rows whose date lies in regime Sk (06 §3.2), k = 1..11
  POP-Z1966  rows with z mod 7 = C - 1, where z = colex(x)*K_r + (C - 1)   (computed; n is printed, not assumed)
  RANGE:Sa-Sb  union of regimes a..b (only the ranges that occur in found statements; see 01 output)
Pairs: two rows adjacent in the raw order (date, id) that both belong to the population.
Notation (06 §3.2): t = date ordinal, phi = t mod 7 (Sunday = 0), h_n = t_{n+1} - t_n.

Output: out/verification.tsv (one row per test x population; the locator of a value is `test_id@population`),
        out/populations.tsv, out/02_verify_log.txt
"""
import os, sys, csv, json, collections, datetime as dt
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

LOG = []
def log(*a):
    s = ' '.join(map(str, a)); LOG.append(s); print(s)

R = []
for r in csv.DictReader(open(os.path.join(ROOT, 'inputs', 'records.tsv')), delimiter='\t'):
    d = dt.date.fromisoformat(r['date'])
    x = tuple(int(r['x%d' % i]) for i in range(1, 7)); C = int(r['C']); K = int(r['K'])
    colex = sum(comb(v - 1, i + 1) for i, v in enumerate(sorted(x)))
    z = colex * K + (C - 1)
    R.append(dict(row=int(r['row']), date=d, id=int(r['id']), seg=r['segment'], NA=int(r['N_A']), K=K, x=x, C=C,
                  t=d.toordinal(), phi=d.toordinal() % 7, colex=colex, z=z))
N = len(R)
log('records', N)

# ---------- populations ----------
POPS = {'POP-ALL': ('כל השורות של הקובץ הגולמי (S1..S11)', lambda r: True)}
for k in range(1, 12):
    POPS['POP-S%d' % k] = ('משטר S%d לפי תאריך (06 §3.2 שורה %d)' % (k, 421 + k), (lambda s: lambda r: r['seg'] == s)('S%d' % k))
POPS['POP-Z1966'] = ('z mod 7 = C − 1, z = colex(x)·K_r + (C − 1), על כל שורות הקובץ', lambda r: r['z'] % 7 == r['C'] - 1)
# ranges that occur in the found statements
ranges = set()
st_path = os.path.join(OUT, 'statements.tsv')
if os.path.exists(st_path):
    for s in csv.DictReader(open(st_path), delimiter='\t', quoting=csv.QUOTE_NONE):
        for p in s['populations'].split('|'):
            if p.startswith('RANGE:'): ranges.add(p)
for p in sorted(ranges):
    a, b = [int(v) for v in p[len('RANGE:S'):].split('-S')]
    POPS[p] = ('איחוד המשטרים S%d..S%d' % (a, b), (lambda a, b: lambda r: a <= int(r['seg'][1:]) <= b)(a, b))

rows_out, pop_rows = [], []
def add(test, pop, items, quantity, value, holds=None, n=None, note=''):
    rows_out.append(dict(test_id=test, population=pop, items='|'.join(map(str, items)), quantity=quantity,
                         value=value, holds='' if holds is None else holds, n='' if n is None else n,
                         locator=f'{test}@{pop}', note=note))

def fn_check(pairs, keyf, valf):
    """Determinism test, item 8 literally: for every key x, all observed y must be equal."""
    m = collections.defaultdict(set); occ = collections.Counter()
    for a, b in pairs:
        k = keyf(a, b); m[k].add(valf(a, b)); occ[k] += 1
    keys = len(m); rep = sum(1 for k in m if occ[k] >= 2); conf = sum(1 for k in m if len(m[k]) >= 2)
    return keys, rep, conf

for pop, (pred_text, pred) in POPS.items():
    idx = [i for i, r in enumerate(R) if pred(r)]
    S = set(idx)
    pairs = [(R[i], R[i + 1]) for i in idx if i + 1 in S]
    n, np_ = len(idx), len(pairs)
    by_seg = collections.Counter(R[i]['seg'] for i in idx)
    pop_rows.append(dict(population=pop, predicate=pred_text, n=n, pairs=np_,
                         by_regime=';'.join(f'{s}:{by_seg[s]}' for s in REGIMES if by_seg[s])))
    add('T00_N', pop, [], 'מספר רשומות', n, n=n)
    add('T00_PAIRS', pop, [], 'מספר זוגות עוקבים (סמוכים בקובץ, שניהם באוכלוסייה)', np_, n=np_)
    if n == 0: continue
    # ---- items 4/5/6 (one key): s_{t+1} = (s_t + Δ(s_t)) mod K ----
    ok = sum(1 for a, b in pairs if b['phi'] == (a['phi'] + (b['t'] - a['t'])) % 7)
    add('T01_PHI_REC', pop, [4, 5, 6], 'φ_{n+1} ≡ φ_n + h_n (mod 7)', f'{ok}/{np_}', ok, np_,
        'זהות לוח שנה; מתקיימת בכל קידוד של φ (06 §3.3)')
    keys, rep, conf = fn_check(pairs, lambda a, b: a['phi'], lambda a, b: (b['t'] - a['t']) % 7)
    add('T02_DELTA_PHI_FN', pop, [4, 5, 6, 8], 'Δ = h_n mod 7 הוא פונקציה של φ_n (s = φ, K = 7)',
        f'ערכי φ_n: {keys}; עם חזרה: {rep}; עם יותר מ-Δ אחד: {conf}', keys - conf, keys,
        'פונקציה' if conf == 0 else 'לא פונקציה')
    same_k = [(a, b) for a, b in pairs if a['K'] == b['K']]
    okc = sum(1 for a, b in same_k if 1 <= b['C'] <= b['K'])
    keys, rep, conf = fn_check(same_k, lambda a, b: a['C'], lambda a, b: (b['C'] - a['C']) % a['K'])
    add('T03_DELTA_C_FN', pop, [4, 5, 6, 8], 'Δ = (C_{n+1} − C_n) mod K הוא פונקציה של C_n (s = C, K = K_r)',
        f'ערכי C_n: {keys}; עם חזרה: {rep}; עם יותר מ-Δ אחד: {conf}; זוגות עם K שווה: {len(same_k)}/{np_}', keys - conf, keys,
        'פונקציה' if conf == 0 else 'לא פונקציה')
    # ---- items 1/12/9/11/8: x_{t+1} = F(x_t, u_t) ----
    keys, rep, conf = fn_check(pairs, lambda a, b: (a['x'], a['C']), lambda a, b: (b['x'], b['C']))
    add('T04_FULLSTATE_FN', pop, [1, 8, 9, 11, 12], 's_{n+1} = F(s_n), s = (x, C)',
        f'מצבים שונים: {keys}; עם חזרה: {rep}; עם יותר מעוקב אחד: {conf}', keys - conf, keys,
        'לא ניתן להכרעה: אין מצב שחוזר' if rep == 0 else ('פונקציה על החזרות' if conf == 0 else 'לא פונקציה'))
    keys, rep, conf = fn_check(pairs, lambda a, b: (a['x'], a['C'], b['t'] - a['t']), lambda a, b: (b['x'], b['C']))
    add('T05_FULLSTATE_INPUT_FN', pop, [1, 8, 9, 12], 's_{n+1} = F(s_n, u_n), u_n = h_n',
        f'מפתחות (s_n, h_n) שונים: {keys}; עם חזרה: {rep}; עם יותר מעוקב אחד: {conf}', keys - conf, keys,
        'לא ניתן להכרעה: אין מפתח שחוזר' if rep == 0 else ('פונקציה על החזרות' if conf == 0 else 'לא פונקציה'))
    keys, rep, conf = fn_check(pairs, lambda a, b: (a['C'], b['t'] - a['t']), lambda a, b: b['C'])
    add('T06_C_INPUT_FN', pop, [1, 8, 9, 12], 'C_{n+1} = F(C_n, h_n)',
        f'מפתחות (C_n, h_n): {keys}; עם חזרה: {rep}; עם יותר מעוקב אחד: {conf}', keys - conf, keys,
        'פונקציה' if conf == 0 else 'לא פונקציה')
    keys, rep, conf = fn_check(pairs, lambda a, b: (a['phi'], b['t'] - a['t']), lambda a, b: b['phi'])
    add('T07_PHI_INPUT_FN', pop, [1, 8, 9, 12], 'φ_{n+1} = δ(φ_n, h_n)',
        f'מפתחות (φ_n, h_n): {keys}; עם חזרה: {rep}; עם יותר מעוקב אחד: {conf}', keys - conf, keys,
        'פונקציה' if conf == 0 else 'לא פונקציה')
    # ---- item 10: δ : S × Σ → P(S), P(s'|s) ----
    succ = collections.defaultdict(collections.Counter)
    for a, b in pairs: succ[a['phi']][b['phi']] += 1
    multi = sum(1 for s in succ if len(succ[s]) > 1)
    dist = '; '.join(f"φ={s}→{{" + ', '.join(f'{v}:{c}' for v, c in sorted(succ[s].items())) + '}' for s in sorted(succ))
    add('T08_PHI_SUCC_SETS', pop, [10], 'קבוצות העוקבים של φ_n וספירות P(φ\'|φ) (ללא קלט)',
        f'מצבי φ: {len(succ)}; עם יותר מעוקב אחד: {multi}; {dist}', len(succ) - multi, len(succ))
    succ = collections.defaultdict(set)
    for a, b in pairs: succ[a['C']].add(b['C'])
    multi = sum(1 for s in succ if len(succ[s]) > 1)
    sizes = collections.Counter(len(v) for v in succ.values())
    add('T09_C_SUCC_SETS', pop, [10], 'קבוצות העוקבים של C_n (δ: S → P(S))',
        f'ערכי C: {len(succ)}; עם יותר מעוקב אחד: {multi}; גדלי קבוצות: ' + ', '.join(f'{k}:{v}' for k, v in sorted(sizes.items())),
        len(succ) - multi, len(succ))
    # ---- z mod 7 (items 4/5/6: mod-K identity as written in the corpus "M4 / מזהה") ----
    okz = sum(1 for i in idx if R[i]['z'] % 7 == R[i]['C'] - 1)
    add('T10_Z_MOD7', pop, [4, 5, 6], 'z mod 7 = C − 1, z = colex(x)·K_r + (C − 1)', f'{okz}/{n}', okz, n)
    okd = sum(1 for a, b in pairs if (b['C'] - a['C']) % 7 == (b['z'] - a['z']) % 7)
    add('T11_DC_DZ_MOD7', pop, [4, 5, 6], 'ΔC ≡ Δz (mod 7)', f'{okd}/{np_}', okd, np_)
    # ---- not requested (owner's example): M4 per population, each wording separately ----
    for tid, txt, f in [('X01_M4_C_NOTIN_X', 'C ∉ x', lambda r: r['C'] not in r['x']),
                        ('X02_M4_C_LE_X4', 'C ≤ x₄', lambda r: r['C'] <= r['x'][3]),
                        ('X03_M4_C_LE_X5', 'C ≤ x₅', lambda r: r['C'] <= r['x'][4]),
                        ('X04_M4_C_LE_X2', 'C ≤ x₂', lambda r: r['C'] <= r['x'][1])]:
        ok = sum(1 for i in idx if f(R[i]))
        add(tid, pop, [], 'לא התבקש — M4 בניסוח: ' + txt, f'{ok}/{n}', ok, n)
    # duplicates of full state inside the population (needed to read T04)
    cnt = collections.Counter((R[i]['x'], R[i]['C']) for i in idx)
    d = sum(1 for v in cnt.values() if v > 1)
    add('T12_STATE_REPEATS', pop, [1, 8, 12], 'מצבים (x, C) שמופיעים יותר מפעם אחת באוכלוסייה', d, d, len(cnt))

# items 2/13 and 3/14: what is (not) computable
for pop in POPS:
    add('T13_ODE', pop, [2, 13], 'dx/dt = f(x(t))', 'לא ניתן לחישוב: הקובץ הגולמי הוא סדרה בדידה (תאריכים ושלמים); אין t רציף ואין נגזרת',
        note='not computable')
    add('T14_ARGMIN', pop, [3, 14], 'x_{t+1} = argmin_{c∈M_t} Φ(c, x_t, t)',
        'לא ניתן לחישוב: Φ לא מוגדר בשום שורה שנמצאה ב-29 הקבצים (ראו statements.tsv, פריטים 3/14)', note='not computable')


# where does the number 1,966 occur in the 29 files? (needed to say whether the population is named there)
import gzip, re as _re
rx1966 = [rx for rx, p in CNT if p == 'POP-Z1966'][0]
occ = []
for dp, _, fs in os.walk(D29):
    for fn in sorted(fs):
        pth = os.path.join(dp, fn); rel = os.path.relpath(pth, D29); op = gzip.open if fn.endswith('.gz') else open
        with op(pth, 'rt', encoding='utf-8', errors='backslashreplace') as fh:
            hdr = None
            for k, line in enumerate(fh, 1):
                line = line.rstrip('\n')
                if '.tsv' in rel and hdr is None: hdr = line.split('\t')
                if not rx1966.search(line): continue
                cells = line.split('\t') if '.tsv' in rel else [line]
                for ci, c in enumerate(cells):
                    m = rx1966.search(c)
                    if m:
                        col = hdr[ci] if hdr and ci < len(hdr) else 'md/txt line'
                        occ.append((rel, k, col, c[max(0, m.start() - 80):m.end() + 60].replace('\t', ' ')))
with open(os.path.join(OUT, 'occurrences_1966.tsv'), 'w') as f:
    f.write('file\tline\tcolumn\tcontext\n')
    for o in occ: f.write('\t'.join(map(str, o)) + '\n')
lines1966 = len({(o[0], o[1]) for o in occ})
textcol = [o for o in occ if o[2] in ('quote', 'evidence_quote', 'gloss', 'meaning', 'rep_gloss', 'md/txt line') and not o[3].strip().isdigit()]
add('T15_1966_IN_29', 'POP-Z1966', [], 'הופעות של 1,966 כמספר עומד בפני עצמו ב-29 הקבצים (regex של common.CNT)',
    f'שורות: {lines1966}; תאים: {len(occ)}; מהם בתא טקסט (quote/gloss/meaning/שורת md): {len(textcol)}; כל ההופעות: out/occurrences_1966.tsv',
    n=lines1966, note='; '.join(f'{o[0]}:{o[1]} [{o[2]}] …{o[3][-90:]}' for o in textcol) or 'אין')
n1966, ex1966 = lines1966, (occ[0][0] + ':' + str(occ[0][1])) if occ else ''
log('1,966 as a standalone number in the 29 files:', n1966, ex1966)

cols = ['test_id', 'population', 'items', 'quantity', 'value', 'holds', 'n', 'locator', 'note']
with open(os.path.join(OUT, 'verification.tsv'), 'w') as f:
    f.write('\t'.join(cols) + '\n')
    for r in rows_out: f.write('\t'.join(str(r[c]).replace('\t', ' ') for c in cols) + '\n')
with open(os.path.join(OUT, 'populations.tsv'), 'w') as f:
    f.write('population\tpredicate\tn\tpairs\tby_regime\n')
    for p in pop_rows: f.write(f"{p['population']}\t{p['predicate']}\t{p['n']}\t{p['pairs']}\t{p['by_regime']}\n")
for p in pop_rows: log(p['population'], 'n', p['n'], 'pairs', p['pairs'], p['by_regime'])
for r in rows_out:
    if r['population'] in ('POP-ALL', 'POP-S11', 'POP-Z1966'): log(r['locator'], '=', r['value'], r['note'])
open(os.path.join(OUT, '02_verify_log.txt'), 'w').write('\n'.join(LOG) + '\n')
