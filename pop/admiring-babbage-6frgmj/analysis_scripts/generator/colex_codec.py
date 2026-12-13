"""colex_codec.py — שלב 2: מיפוי קולקסגרפי (Ranking / Unranking) לפי משטר.
  Ranking:   rank = Σ_{k=1..6} C(x_k − 1, k)   (x_1<…<x_6 ≤ N_A)
             z    = K · rank + (Abc − 1)
  Unranking: Abc  = (z mod K) + 1
             rank = z div K
             x_6..x_1 = פענוח חמדני: לכל k=6..1, x_k הוא הגדול ביותר כך ש־C(x_k − 1, k) ≤ rank
  K ו־N_A נקבעים לפי תאריך השורה (9 המשטרים של שלב 1).
שימוש: python3 colex_codec.py <jspreadsheet_mapped.csv> <out_dir>"""
import sys, csv, json, datetime as dt
from math import comb

REG = [('R1', '1968-09-03', '1982-01-12', 39, 39), ('R2', '1982-01-19', '1986-06-10', 40, 40),
       ('R3', '1986-06-17', '1990-11-06', 42, 42), ('R4', '1990-11-13', '1993-09-07', 45, 45),
       ('R5', '1993-09-14', '2000-07-04', 49, 49), ('R6', '2000-07-08', '2004-03-09', 45, 45),
       ('R7', '2004-03-12', '2009-02-05', 34, 10), ('R8', '2009-02-07', '2011-03-01', 37, 8),
       ('R9', '2011-03-03', '2026-12-31', 37, 7)]

def regime(date):
    d = dt.date.fromisoformat(str(date))
    for name, a, b, NA, K in REG:
        if dt.date.fromisoformat(a) <= d <= dt.date.fromisoformat(b): return name, NA, K
    raise ValueError(date)

def rank(six):
    return sum(comb(x - 1, k) for k, x in enumerate(sorted(six), start=1))

def unrank(r, NA):
    assert 0 <= r < comb(NA, 6), 'rank מחוץ לסימפלקס של המשטר'
    out = []
    for k in range(6, 0, -1):
        x = k                                   # הערך הקטן ביותר האפשרי במקום k
        while comb(x, k) <= r: x += 1           # x = הגדול ביותר כך ש־C(x−1,k) ≤ r
        out.append(x); r -= comb(x - 1, k)
    out = tuple(sorted(out))
    assert all(a < b for a, b in zip(out, out[1:])) and 1 <= out[0] and out[-1] <= NA
    return out

def encode(six, abc, date):
    _, NA, K = regime(date)
    assert 1 <= abc <= K and max(six) <= NA
    return K * rank(six) + (abc - 1)

def decode(z, date):
    _, NA, K = regime(date)
    abc = z % K + 1
    return unrank(z // K, NA) + (abc,)

if __name__ == '__main__':
    SRC, OUT = sys.argv[1], sys.argv[2]
    rows = list(csv.DictReader(open(SRC, encoding='utf-8')))
    stats = dict(rows=len(rows), encode_ok=0, decode_exact=0, decode_sorted_only=0, rank_inside_simplex=0, per_regime={})
    out = []
    for r in rows:
        six = tuple(int(r[c]) for c in 'QWERT') + (int(r['y']),); abc = int(r['Abc'])
        name, NA, K = regime(r['date'])
        z = encode(six, abc, r['date']); stats['encode_ok'] += (z == int(r['z']))
        rk = z // K; stats['rank_inside_simplex'] += rk < comb(NA, 6)
        back = decode(z, r['date'])
        exact = back == six + (abc,); sorted_only = (not exact) and back == tuple(sorted(six)) + (abc,)
        stats['decode_exact'] += exact; stats['decode_sorted_only'] += sorted_only
        pr = stats['per_regime'].setdefault(name, dict(N_A=NA, K=K, rows=0, exact=0, rank_max=0, C_NA_6=comb(NA, 6), z_max=0, z_space=K * comb(NA, 6)))
        pr['rows'] += 1; pr['exact'] += exact or sorted_only; pr['rank_max'] = max(pr['rank_max'], rk); pr['z_max'] = max(pr['z_max'], z)
        out.append([r['date'], r['id'], name, NA, K, *six, abc, rk, z, *back, 'exact' if exact else ('sorted' if sorted_only else 'FAIL')])
    with open(f'{OUT}/colex_roundtrip.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['date', 'id', 'regime', 'N_A', 'K', 'Q', 'W', 'E', 'R', 'T', 'y', 'Abc', 'rank', 'z',
                    'dec_Q', 'dec_W', 'dec_E', 'dec_R', 'dec_T', 'dec_y', 'dec_Abc', 'roundtrip'])
        w.writerows(out)
    # דוגמאות פענוח מלאות לשורה אחת מכל משטר
    ex = {}
    for o in out:
        if o[2] not in ex: ex[o[2]] = dict(date=o[0], vector=o[5:12], rank=o[12], z=o[13], K=o[4], abc_from_mod=o[13] % o[4] + 1, rank_from_div=o[13] // o[4], decoded=o[14:21])
    stats['examples'] = ex
    json.dump(stats, open(f'{OUT}/colex_roundtrip_summary.json', 'w'), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in stats.items() if k != 'examples'}, ensure_ascii=False, indent=1))
    for k, v in ex.items(): print(k, v)
