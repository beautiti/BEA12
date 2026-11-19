"""s03 - the weekday coordinate w as part of the state, and its transitions.
  * 7x7 table of (w -> w') for every regime and for S11
  * is w' a function of w?  (number of distinct w' per w)
  * calendar identity w' = w + (day gap) mod 7 checked on every transition
  * decomposition of f into fiber maps  f_d : (Delta x [7]) x {d} -> (Delta x [7]) x {d'}
  * two-step map g = f_Sat o f_Tue: how many observed Tue -> Sat -> Tue chains, and
    how many of them span exactly 7 days (one week)
  * weekly transitions (gap 7, Tue -> Tue) per regime, for comparison with weekly regimes
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from collections import Counter

rows = load_rows()
out = {}
for s in REGIMES:
    g = [r for r in rows if r['segment'] == s]
    T = Counter((g[i]['w'], g[i + 1]['w']) for i in range(len(g) - 1))
    gaps = Counter((g[i + 1]['date'] - g[i]['date']).days for i in range(len(g) - 1))
    cal = all((g[i]['w'] + (g[i + 1]['date'] - g[i]['date']).days - 1) % 7 + 1 == g[i + 1]['w']
              for i in range(len(g) - 1))
    nimg = {DAY_NAMES[a]: len({b for (aa, b) in T if aa == a}) for a in range(1, 8)
            if any(aa == a for (aa, _) in T)}
    tt = sum(1 for i in range(len(g) - 1) if g[i]['w'] == 3 and g[i + 1]['w'] == 3 and
             (g[i + 1]['date'] - g[i]['date']).days == 7)
    out[s] = dict(n_trans=len(g) - 1, table={f'{DAY_NAMES[a]}->{DAY_NAMES[b]}': v for (a, b), v in sorted(T.items())},
                  n_distinct_targets_per_source=nimg, w_next_is_function_of_w=all(v == 1 for v in nimg.values()),
                  calendar_identity_all=cal, day_gaps=dict(sorted(gaps.items())), tue_tue_7days=tt)
    print(f'{s}: transitions={len(g)-1}; day gaps={dict(sorted(gaps.items()))}')
    print(f'     w->w\' table: {out[s]["table"]}')
    print(f'     distinct w\' per w: {nimg};  w\' is a function of w: {out[s]["w_next_is_function_of_w"]};'
          f'  w\' = w + gap (mod 7) on every transition: {cal};  Tue->Tue with gap 7: {tt}')

# S11 in detail
g = [r for r in rows if r['segment'] == 'S11']
print()
print('S11: 7x7 matrix  rows = w (source), cols = w\' (target), order Sun..Sat')
M = np.zeros((7, 7), dtype=int)
for i in range(len(g) - 1):
    M[g[i]['w'] - 1, g[i + 1]['w'] - 1] += 1
print('       ' + ' '.join(f'{DAY_NAMES[k]:>4s}' for k in range(1, 8)))
for a in range(7):
    print(f'  {DAY_NAMES[a+1]:>4s} ' + ' '.join(f'{v:4d}' for v in M[a]))
print('  sum =', int(M.sum()))
alt = int(M[2, 6] + M[6, 2])
print('transitions of the form Tue->Sat or Sat->Tue (the alternation of claim A3):', alt, 'of', int(M.sum()))
print('transitions of any other form:', int(M.sum()) - alt)
# chains
chains = []
for i in range(len(g) - 2):
    if g[i]['w'] == 3 and g[i + 1]['w'] == 7 and g[i + 2]['w'] == 3:
        chains.append((g[i + 2]['date'] - g[i]['date']).days)
print('observed two-step chains Tue -> Sat -> Tue:', len(chains), '; of these spanning exactly 7 days:',
      sum(c == 7 for c in chains), '; span distribution', dict(Counter(chains)))
twostep = Counter((g[i]['w'], g[i + 2]['w'], (g[i + 2]['date'] - g[i]['date']).days) for i in range(len(g) - 2))
same_w_7 = sum(v for (a, b, d), v in twostep.items() if a == b and d == 7)
print('two-step transitions p_t -> p_{t+2} with w_{t+2} = w_t and span 7 days:', same_w_7, 'of', len(g) - 2)
out['S11_matrix'] = M.tolist()
out['S11_alternation'] = alt
out['S11_tue_sat_tue_chains'] = len(chains)
out['S11_tue_sat_tue_7days'] = sum(c == 7 for c in chains)
out['S11_twostep_same_w_7days'] = same_w_7
save('s03', out)
