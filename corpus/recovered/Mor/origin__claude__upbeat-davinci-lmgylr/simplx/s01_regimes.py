"""s01 - regimes: state space of each regime, where a boundary may lie according to
the state-space criterion, pairwise relation between the spaces, and the
question whether regimes may be pooled into one map F: D -> D."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

rows = load_rows()
P = regime_params(rows)
print('Observed parameters per regime (N = largest number seen, K = largest Abc seen):')
info = {}
for s in REGIMES:
    st = structure(s, P)
    N, K = P[s]['N'], P[s]['K']
    if st == 'set6xC':
        level = N - 6
        nfree = 8
        sizeDelta = comb(N, 6)
        sizeD = comb(N, 6) * K * 7
        formula = f'C({N},6)*{K}*7'
    else:
        level = N - 7
        nfree = 9
        sizeDelta = comb(N, 7)
        sizeD = comb(N, 7) * 7 * 7
        formula = f'C({N},7)*7*7'
        # identity check: (6-set x, Abc not in x) <-> (7-set, marked element)
        assert comb(N, 6) * (N - 6) == comb(N, 7) * 7
    info[s] = dict(n_obs=P[s]['n'], n_trans=P[s]['n'] - 1, N=N, K=K, abc_in_x=P[s]['abc_in_x'],
                   structure=st, simplex_level=level, simplex_ambient=7 if st == 'set6xC' else 8,
                   n_free_coords=nfree, size_Delta=sizeDelta, size_D_with_7_weekdays=sizeD,
                   formula=formula)
    print(f"  {s:4s} obs={P[s]['n']:5d} trans={P[s]['n']-1:5d} N={N:2d} K={K:2d} Abc-in-x rows={P[s]['abc_in_x']:4d} "
          f"structure={st:8s} Delta={{s in Z>=0^{info[s]['simplex_ambient']}: sum s={level}}} "
          f"|Delta|={sizeDelta:,} |D|={formula}={sizeD:,} free coords={nfree}")

# membership of an observed row in the space D of a regime
def in_D(r, s):
    N, K, st = info[s]['N'], info[s]['K'], info[s]['structure']
    if max(r['x']) > N or r['abc'] > K or r['abc'] < 1:
        return False
    if st == 'set7mark' and r['abc'] in r['x']:
        return False
    return True

def subset(a, b):
    """D_a subset of D_b ?  (as sets of observable triples (x, Abc, w))"""
    A, B = info[a], info[b]
    if A['N'] > B['N']:
        return False
    if A['structure'] == 'set6xC':
        if B['structure'] == 'set7mark':
            return False           # D_a contains states with Abc in x
        return A['K'] <= B['K']
    # A: Abc ranges over [N_a] \ x
    if B['structure'] == 'set6xC':
        return A['N'] <= B['K']
    return True

print()
print('Pairwise relation between state spaces (= equal, < proper subset, > proper superset, | incomparable):')
rel = {}
hdr = '      ' + ' '.join(f'{s:>4s}' for s in REGIMES)
print(hdr)
for a in REGIMES:
    line = []
    for b in REGIMES:
        ab, ba = subset(a, b), subset(b, a)
        c = '=' if ab and ba else '<' if ab else '>' if ba else '|'
        rel[a + ',' + b] = c
        line.append(f'{c:>4s}')
    print(f'  {a:4s}' + ' '.join(line))
equal_pairs = [(a, b) for i, a in enumerate(REGIMES) for b in REGIMES[i + 1:] if rel[a + ',' + b] == '=']
print('pairs of distinct regimes with identical D:', equal_pairs)

print()
print('Boundaries. Criterion: a boundary between consecutive regimes a, b is admissible at row t')
print('iff every row before t lies in D_a and every row from t on lies in D_b (rows of a then b).')
bnd = []
for i in range(len(REGIMES) - 1):
    a, b = REGIMES[i], REGIMES[i + 1]
    seq = [r for r in rows if r['segment'] in (a, b)]
    na = P[a]['n']
    inA = [in_D(r, a) for r in seq]
    inB = [in_D(r, b) for r in seq]
    ok = [t for t in range(len(seq) + 1) if all(inA[:t]) and all(inB[t:])]
    lo, hi = (min(ok), max(ok)) if ok else (None, None)
    # cross-boundary transition
    src, tgt = seq[na - 1], seq[na]
    e = dict(a=a, b=b, given_t=na, admissible_count=len(ok),
             admissible_from_date=seq[lo]['date'].isoformat() if ok and lo < len(seq) else 'end',
             admissible_to_date=seq[hi]['date'].isoformat() if ok and hi < len(seq) else 'end (after last row of b)',
             given_inside=na in ok, rows_of_b_not_in_Da=sum(not in_D(r, a) for r in seq[na:]),
             rows_of_a_not_in_Db=sum(not in_D(r, b) for r in seq[:na]),
             cross_transition=(src['date'].isoformat(), tgt['date'].isoformat()),
             cross_target_in_Da=in_D(tgt, a), cross_source_in_Db=in_D(src, b))
    bnd.append(e)
    print(f"  {a}->{b}: given boundary at row {na} (first row of {b} = {seq[na]['date']}); "
          f"admissible split positions: {len(ok)} (from {e['admissible_from_date']} to {e['admissible_to_date']}); "
          f"given inside: {e['given_inside']}")
    print(f"        rows of {b} outside D_{a}: {e['rows_of_b_not_in_Da']};  rows of {a} outside D_{b}: {e['rows_of_a_not_in_Db']};"
          f"  cross transition {e['cross_transition'][0]} -> {e['cross_transition'][1]}: target in D_{a}={e['cross_target_in_Da']}, source in D_{b}={e['cross_source_in_Db']}")

n_trans_within = sum(info[s]['n_trans'] for s in REGIMES)
print()
print('transitions inside regimes:', n_trans_within, '; transitions that cross a boundary:', len(bnd),
      '; total', n_trans_within + len(bnd), '= 4558-1 =', 4557)
cross_out = sum(not e['cross_target_in_Da'] for e in bnd)
print('cross-boundary transitions whose target is NOT in the domain of the source regime:', cross_out, 'of', len(bnd))
save('s01', dict(info=info, relation=rel, equal_pairs=equal_pairs, boundaries=bnd,
                 n_trans_within=n_trans_within, cross_out=cross_out))
