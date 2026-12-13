"""שלב 2: אינדוקס קומבינטורי בסדר Colexicographic (Colex Ranking / Unranking) + קידוד מעורב־בסיס.
פרמטרים: המקטעים, N_A ו־K מהשבר המבני הפורמלי של שלב 1 (structural_breaks_results.json → base_segments).

מוסכמות אינדוקס (מוצהרות במפורש):
  * ערכי Q..y הם 1..N_A (1-based). לאינדוקס Colex הם ממופים ל־0..N_A−1 על ידי c_i = x_i − 1.
  * Colex rank (0-based) של c_1 < … < c_6:  rank = Σ_{i=1..6} C(c_i, i)  ∈ [0, C(N_A, 6) − 1]
    (Knuth, TAOCP 4A §7.2.1.3, משוואה "combinatorial number system"; Lehmer 1964)
  * Abc הוא 1..K. הספרה במעורב־בסיס היא d = Abc − 1 ∈ [0, K − 1].
  * קידוד מעורב־בסיס עם בסיסים (C(N_A,6), K):  z = K · rank + d  ∈ [0, K·C(N_A,6) − 1]
Unranking:
  * d = z mod K → Abc = d + 1
  * rank = z div K (חלוקה שלמה)
  * לכל i = 6, 5, …, 1: c_i = הגדול ביותר כך ש־C(c_i, i) ≤ שארית; שארית −= C(c_i, i). אחר כך x_i = c_i + 1
  * אילוצים: c_1 < … < c_6, 0 ≤ c_1, c_6 ≤ N_A − 1 (כלומר x_6 ≤ N_A), 0 ≤ d ≤ K − 1
שימוש: python3 stage2_colex_formal.py <stage1_sec2_params.csv> <structural_breaks_results.json> <out_dir>"""
import sys, csv, json, datetime as dt
from math import comb
SRC, SEG, OUT = sys.argv[1], sys.argv[2], sys.argv[3]

segs = json.load(open(SEG, encoding='utf-8'))['base_segments']
for k, s in enumerate(segs, start=1): s['name'] = f'S{k}'
def segment_of(d):
    for s in segs:
        if s['start'] <= d <= s['end']: return s
    raise ValueError(d)

def colex_rank(six):
    c = [x - 1 for x in sorted(six)]                       # 1-based → 0-based
    terms = [comb(ci, i) for i, ci in enumerate(c, start=1)]
    return c, terms, sum(terms)

def colex_unrank(rank, NA):
    assert 0 <= rank < comb(NA, 6)
    rem, steps = rank, []
    for i in range(6, 0, -1):
        ci = i - 1                                         # הערך הקטן ביותר האפשרי ב־0-based
        while comb(ci + 1, i) <= rem: ci += 1             # ci = הגדול ביותר עם C(ci, i) ≤ rem
        steps.append((i, rem, ci, comb(ci, i), comb(ci + 1, i), rem - comb(ci, i)))
        rem -= comb(ci, i)
    c = sorted(s[2] for s in steps)
    return c, steps, rem

rows = list(csv.DictReader(open(SRC, encoding='utf-8')))
hdr = ['date', 'id', 'segment', 'N_A', 'K', 'Q', 'W', 'E', 'R', 'T', 'y', 'Abc',
       'c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'C(c1,1)', 'C(c2,2)', 'C(c3,3)', 'C(c4,4)', 'C(c5,5)', 'C(c6,6)',
       'rank', 'C(N_A,6)', 'd=Abc-1', 'z=K*rank+d', 'z_mod_K', 'Abc_back', 'z_div_K']
for i in range(6, 0, -1): hdr += [f'u{i}_rem_before', f'u{i}_c', f'u{i}_C(c,{i})', f'u{i}_rem_after']
hdr += ['dec_Q', 'dec_W', 'dec_E', 'dec_R', 'dec_T', 'dec_y', 'dec_Abc', 'order_ok', 'c1>=0', 'x6<=N_A', 'd_in_0..K-1', 'rem_0', 'equals_sorted_input']
summ = {}; first = {}; last = None
with open(f'{OUT}/stage2_colex_formal.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(hdr)
    for r in rows:
        s = segment_of(r['date']); NA, K = s['N_A'], s['K']
        six = [int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')]; abc = int(r['Abc'])
        c, terms, rank = colex_rank(six); d = abc - 1; z = K * rank + d
        d_b = z % K; rank_b = z // K
        cb, steps, rem = colex_unrank(rank_b, NA); xb = [v + 1 for v in cb]
        chk = dict(order=all(a < b for a, b in zip(cb, cb[1:])), low=cb[0] >= 0, high=xb[-1] <= NA, d=0 <= d_b <= K - 1, rem0=rem == 0)
        eq = xb == sorted(six) and d_b + 1 == abc
        line = [r['date'], r['id'], s['name'], NA, K, *six, abc, *c, *terms, rank, comb(NA, 6), d, z, d_b, d_b + 1, rank_b]
        for st in steps: line += [st[1], st[2], st[3], st[5]]
        line += [*xb, d_b + 1, *[int(v) for v in chk.values()], int(eq)]
        w.writerow(line)
        g = summ.setdefault(s['name'], dict(span=f"{s['start']}…{s['end']}", NA=NA, K=K, rows=0, ok=0, eq=0, zmax=0, zspace=K * comb(NA, 6)))
        g['rows'] += 1; g['ok'] += all(chk.values()); g['eq'] += eq; g['zmax'] = max(g['zmax'], z)
        t = (r, NA, K, six, abc, c, terms, rank, d, z, d_b, rank_b, steps, xb, chk, eq)
        first.setdefault(s['name'], t); last = t

def trace(t):
    r, NA, K, six, abc, c, terms, rank, d, z, d_b, rank_b, steps, xb, chk, eq = t
    L = [f"=== {r['date']} | מקטע {segment_of(r['date'])['name']} | N_A = {NA} | K = {K} | Q..y = {six} | Abc = {abc}",
         '1. Ranking',
         f"   ממוין (1-based): {sorted(six)} → c = x − 1 (0-based): {c}"]
    L += [f"   i={i}: C({ci},{i}) = {tv:,}" for i, (ci, tv) in enumerate(zip(c, terms), start=1)]
    L += [f"   rank = {' + '.join(f'{v:,}' for v in terms)} = {rank:,}   (0 ≤ rank < C({NA},6) = {comb(NA,6):,})",
          f"   d = Abc − 1 = {d}",
          f"   z = K·rank + d = {K}·{rank:,} + {d} = {z:,}   (0 ≤ z < K·C(N_A,6) = {K*comb(NA,6):,})",
          '2. Unranking',
          f"   d = z mod K = {z:,} mod {K} = {d_b} → Abc = {d_b + 1}",
          f"   rank = z div K = {z:,} div {K} = {rank_b:,}"]
    L += [f"   i={i}: שארית {rb:,} → c_{i} = {ci} (C({ci},{i}) = {cu:,} ≤ {rb:,} < C({ci+1},{i}) = {cn:,}) → שארית {ra:,}" for i, rb, ci, cu, cn, ra in steps]
    L += [f"   x = c + 1: {xb} | Abc = {d_b + 1}",
          f"   אילוצים: סדר={chk['order']} c1≥0={chk['low']} x6≤N_A={chk['high']} 0≤d≤K−1={chk['d']} שארית0={chk['rem0']} | זהה לקלט הממוין: {eq}"]
    return '\n'.join(L)

print('מקטע | תקופה | N_A | K | שורות | אילוצים בפענוח | זהה לקלט | z מקס׳ | גודל מרחב z')
for k, g in summ.items():
    print(f"{k} | {g['span']} | {g['NA']} | {g['K']} | {g['rows']} | {g['ok']}/{g['rows']} | {g['eq']}/{g['rows']} | {g['zmax']:,} | {g['zspace']:,}")
T = sum(g['rows'] for g in summ.values())
print(f"סה״כ | | | | {T} | {sum(g['ok'] for g in summ.values())}/{T} | {sum(g['eq'] for g in summ.values())}/{T}")
with open(f'{OUT}/stage2_formal_traces.txt', 'w', encoding='utf-8') as fh:
    for k in summ: fh.write(trace(first[k]) + '\n\n')
    fh.write(trace(last) + '\n')
print(); print(trace(first['S1'])); print(); print(trace(last))
