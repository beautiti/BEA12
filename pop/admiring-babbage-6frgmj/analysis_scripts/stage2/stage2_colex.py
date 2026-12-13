"""שלב 2: מיפוי קולקסגרפי (Ranking / Unranking).
קלט: stage1_sec2_params.csv (מה־K וה־N_A שהוגדרו בשלב 1, סעיף 2).
1. Ranking:   rank = Σ_{i=1..6} C(x_i − 1, i) על ששת המספרים הממוינים, תחת תקרת N_A (בדיקה: rank < C(N_A, 6))
              z    = K · rank + (Abc − 1)
2. Unranking: Abc  = (z mod K) + 1
              rank = z div K
              פענוח: לכל i = 6..1, x_i הוא הגדול ביותר כך ש־C(x_i − 1, i) ≤ שארית, ומחסירים את C(x_i − 1, i)
              בדיקת אקסיומות: x_1 < … < x_6, 1 ≤ x_1, x_6 ≤ N_A, 1 ≤ Abc ≤ K, שארית סופית 0
שימוש: python3 stage2_colex.py <stage1_sec2_params.csv> <out_dir>"""
import sys, csv
from math import comb
SRC, OUT = sys.argv[1], sys.argv[2]

def ranking(six, abc, K, NA):
    xs = sorted(six)
    terms = [comb(x - 1, i) for i, x in enumerate(xs, start=1)]
    rank = sum(terms)
    in_simplex = rank < comb(NA, 6)
    z = K * rank + (abc - 1)
    return xs, terms, rank, in_simplex, z

def unranking(z, K, NA):
    abc = z % K + 1
    rank = z // K
    rem, steps = rank, []
    for i in range(6, 0, -1):
        x = i
        while comb(x, i) <= rem: x += 1
        c = comb(x - 1, i)
        steps.append((i, rem, x, c, rem - c))
        rem -= c
    vec = sorted(s[2] for s in steps)
    axioms = dict(order=all(a < b for a, b in zip(vec, vec[1:])), low=vec[0] >= 1, high=vec[-1] <= NA,
                  abc=1 <= abc <= K, rem0=rem == 0)
    return abc, rank, steps, vec, axioms

rows = list(csv.DictReader(open(SRC, encoding='utf-8')))
hdr = ['date', 'id', 'regime', 'K', 'N_A', 'Q', 'W', 'E', 'R', 'T', 'y', 'Abc',
       'x1', 'x2', 'x3', 'x4', 'x5', 'x6', 'C(x1-1,1)', 'C(x2-1,2)', 'C(x3-1,3)', 'C(x4-1,4)', 'C(x5-1,5)', 'C(x6-1,6)',
       'rank', 'C(N_A,6)', 'rank<C(N_A,6)', 'K*rank', 'Abc-1', 'z',
       'z_mod_K', 'Abc_decoded', 'z_div_K']
for i in range(6, 0, -1): hdr += [f'd{i}_rem_before', f'd{i}_x', f'd{i}_C(x-1,{i})', f'd{i}_rem_after']
hdr += ['dec_Q', 'dec_W', 'dec_E', 'dec_R', 'dec_T', 'dec_y', 'dec_Abc',
        'ax_order', 'ax_x1_ge_1', 'ax_x6_le_N_A', 'ax_Abc_in_1..K', 'ax_rem_0', 'equals_input']
summ = {}; traces = {}
with open(f'{OUT}/stage2_colex.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(hdr)
    for r in rows:
        K, NA = int(r['K']), int(r['N_A'])
        six = [int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')]; abc = int(r['Abc'])
        xs, terms, rank, ins, z = ranking(six, abc, K, NA)
        abc_d, rank_d, steps, vec, ax = unranking(z, K, NA)
        eq = vec == xs and abc_d == abc
        line = [r['date'], r['id'], r['regime'], K, NA, *six, abc, *xs, *terms, rank, comb(NA, 6), int(ins), K * rank, abc - 1, z,
                z % K, abc_d, rank_d]
        for s in steps: line += [s[1], s[2], s[3], s[4]]
        line += [*vec, abc_d, *[int(v) for v in ax.values()], int(eq)]
        w.writerow(line)
        g = summ.setdefault(r['regime'], dict(K=K, NA=NA, rows=0, in_simplex=0, equal=0, axioms=0, z_min=None, z_max=0))
        g['rows'] += 1; g['in_simplex'] += ins; g['equal'] += eq; g['axioms'] += all(ax.values())
        g['z_min'] = z if g['z_min'] is None else min(g['z_min'], z); g['z_max'] = max(g['z_max'], z)
        if r['regime'] not in traces: traces[r['regime']] = (r, xs, terms, rank, ins, z, abc_d, rank_d, steps, vec, ax, eq, abc, K, NA)
        traces['LAST'] = (r, xs, terms, rank, ins, z, abc_d, rank_d, steps, vec, ax, eq, abc, K, NA)

def show(t):
    r, xs, terms, rank, ins, z, abc_d, rank_d, steps, vec, ax, eq, abc, K, NA = t
    L = [f"=== {r['date']} | משטר {r['regime']} | K = {K} | N_A = {NA} | קלט: Q..y = {[int(r[c]) for c in ('Q','W','E','R','T','y')]}, Abc = {abc}",
         '1. Ranking',
         f"   ממוין: {xs}"]
    L += [f"   i={i}: C({x-1},{i}) = {c:,}" for i, (x, c) in enumerate(zip(xs, terms), start=1)]
    L += [f"   rank = {' + '.join(f'{c:,}' for c in terms)} = {rank:,}",
          f"   תקרת N_A: rank < C({NA},6) = {comb(NA,6):,} → {ins}",
          f"   z = K·rank + (Abc − 1) = {K}·{rank:,} + ({abc} − 1) = {K*rank:,} + {abc-1} = {z:,}",
          '2. Unranking',
          f"   Abc = (z mod K) + 1 = ({z:,} mod {K}) + 1 = {z % K} + 1 = {abc_d}",
          f"   rank = z div K = {z:,} div {K} = {rank_d:,}"]
    L += [f"   i={i}: שארית {rb:,} → x_{i} = {x} (C({x-1},{i}) = {c:,} ≤ {rb:,} < C({x},{i}) = {comb(x,i):,}) → שארית {ra:,}" for i, rb, x, c, ra in steps]
    L += [f"   וקטור מפוענח: {vec}, Abc = {abc_d}",
          f"   אקסיומות: סדר={ax['order']} x1≥1={ax['low']} x6≤N_A={ax['high']} 1≤Abc≤K={ax['abc']} שארית0={ax['rem0']}",
          f"   זהה לקלט: {eq}"]
    return '\n'.join(L)

print('משטר | K | N_A | שורות | rank < C(N_A,6) | אקסיומות בפענוח | זהה לקלט | z מינ׳ | z מקס׳')
for k, g in summ.items():
    print(f"{k} | {g['K']} | {g['NA']} | {g['rows']} | {g['in_simplex']}/{g['rows']} | {g['axioms']}/{g['rows']} | {g['equal']}/{g['rows']} | {g['z_min']:,} | {g['z_max']:,}")
tot = sum(g['rows'] for g in summ.values())
print(f"סה״כ | | | {tot} | {sum(g['in_simplex'] for g in summ.values())}/{tot} | {sum(g['axioms'] for g in summ.values())}/{tot} | {sum(g['equal'] for g in summ.values())}/{tot}")
with open(f'{OUT}/stage2_traces.txt', 'w', encoding='utf-8') as fh:
    for k in list(summ) + ['LAST']: fh.write(show(traces[k]) + '\n\n')
print(); print(show(traces['R1'])); print(); print(show(traces['LAST']))
