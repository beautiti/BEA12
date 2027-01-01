# common.py -- טעינת כל 4,558 הרשומות של S1–S11 וחישוב השדות הנגזרים (לפי DEFINITIONS_AND_FORMULAS.md)
import csv, hashlib, datetime, os
from math import comb

DATA = '/home/user/Mor99_titi2/angel33/data/stage2_colex_formal.csv'
SHA = 'fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e'
SEGS = ['S%d' % i for i in range(1, 12)]
TYPE_I = {'S1', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8'}
BIWEEKLY = {'S8', 'S9', 'S10', 'S11'}


def nominal_slots(seg):
    return {1, 5} if seg in BIWEEKLY else {1}


def load():
    h = hashlib.sha256(open(DATA, 'rb').read()).hexdigest()
    assert h == SHA, h
    rows = list(csv.DictReader(open(DATA)))
    assert len(rows) == 4558
    R = []
    for n, r in enumerate(rows):
        d = datetime.date.fromisoformat(r['date'])
        x = sorted(int(r[c]) for c in ['Q', 'W', 'E', 'R', 'T', 'y'])
        NA, K = int(r['N_A']), int(r['K'])
        C = int(r['Abc'])
        rank = sum(comb(x[k] - 1, k + 1) for k in range(6))
        g = [x[0] - 1] + [x[k] - x[k - 1] - 1 for k in range(1, 6)] + [NA - x[5]]
        R.append(dict(n=n, date=d, t=d.toordinal(), phi=d.weekday(), id=int(r['id']),
                      seg=r['segment'], NA=NA, K=K, x=tuple(x), C=C, rank=rank,
                      z=K * rank + C - 1, g=tuple(g), j=sum(1 for v in x if v < C),
                      edge=(C in x), Rraw=int(r['R']), csv_rank=int(r['rank']),
                      csv_z=int(r['z=K*rank+d'])))
    return R


def transitions(R):
    """מעברים בתוך משטר: (n, n+1) עם אותו segment"""
    return [n for n in range(len(R) - 1) if R[n]['seg'] == R[n + 1]['seg']]


def is_nominal(a, b):
    h = b['t'] - a['t']
    if a['seg'] in BIWEEKLY:
        return (a['phi'] == 1 and b['phi'] == 5 and h == 4) or (a['phi'] == 5 and b['phi'] == 1 and h == 3)
    return a['phi'] == 1 and b['phi'] == 1 and h == 7


def is_break(a, b):
    h = b['t'] - a['t']
    return h >= (7 if a['seg'] in BIWEEKLY else 14)


def blocks(R):
    """בלוק = רצף מקסימלי באותו משטר בלי הפסקה"""
    B = [0]
    for n in range(1, len(R)):
        a, b = R[n - 1], R[n]
        new = (a['seg'] != b['seg']) or is_break(a, b)
        B.append(B[-1] + (1 if new else 0))
    return B


def week_key(d):
    # שבוע עברי בגרסה B: מתחיל בשבת האזרחית
    return d - datetime.timedelta(days=(d.weekday() + 2) % 7)


def classify(R):
    """regular / added / replaced לכל רשומה, לפי שבוע עברי (גרסה B) בתוך משטר"""
    from collections import defaultdict
    W = defaultdict(list)
    for r in R:
        W[(r['seg'], week_key(r['date']))].append(r)
    cls = {}
    for (seg, wk), rs in W.items():
        nom = nominal_slots(seg)
        present = {r['phi'] for r in rs if r['phi'] in nom}
        missing = len(nom - present)
        off = sorted([r for r in rs if r['phi'] not in nom], key=lambda r: r['t'])
        for r in rs:
            if r['phi'] in nom:
                cls[r['n']] = 'regular'
        for i, r in enumerate(off):
            cls[r['n']] = 'replaced' if i < missing else 'added'
    return cls


def conflicts(pairs):
    """בדיקת פונקציה (§7.1): pairs = [(key, y)]. מחזיר (מפתחות, מפתחות סותרים, מפתחות עם >=2 מעברים)"""
    from collections import defaultdict
    D = defaultdict(set)
    cnt = defaultdict(int)
    for k, y in pairs:
        D[k].add(y)
        cnt[k] += 1
    nkeys = len(D)
    bad = sum(1 for k in D if len(D[k]) > 1)
    multi = sum(1 for k in D if cnt[k] > 1)
    return nkeys, bad, multi


def done():
    pass  # שורת DONE נכתבת על ידי run.sh בסוף הריצה
