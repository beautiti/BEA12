# 08: הזמן t כבורר: מה נקבע בנוסחה סגורה מ-t_n לבדו, מה דורש את t_{n+1}, ומה דורש את כל השבוע העברי. כל S1–S11.
# + בדיקה ישירה mod 2 לבלוק S6 הראשון (שבו gcd הדטרמיננטות של z יצא 2 בקובץ 07)
import sys; sys.path.insert(0, '/home/user/Mor99_titi2/angel33/limit/run2/computations')
from common import *
from collections import Counter

R = load()
cls = classify(R)
cuts = [R[n + 1]['t'] for n in range(len(R) - 1) if R[n]['seg'] != R[n + 1]['seg']]
def seg_of_t(t):
    i = sum(1 for c in cuts if t >= c)
    return SEGS[i]
print('seg == interval-lookup(t) with 10 cut points:', sum(seg_of_t(r['t']) == r['seg'] for r in R), '/4558')
print('cut points (first t of S2..S11):', cuts)
print('(N_A,K,type) constant inside each regime:', all(len({(r['NA'], r['K']) for r in R if r['seg'] == s}) == 1 for s in SEGS))
print('φ == (t−1) mod 7:', sum(r['phi'] == (r['t'] - 1) % 7 for r in R), '/4558')
reg = sum((cls[r['n']] == 'regular') == (r['phi'] in nominal_slots(r['seg'])) for r in R)
print('regular ⇔ φ ∈ nominal(seg(t)) [closed form in t_n alone]:', reg, '/4558')
nonreg = [r for r in R if cls[r['n']] != 'regular']
print('non-regular records:', len(nonreg), '; (seg,φ) -> added/replaced : (keys, contradicting, shared) =',
      conflicts([((r['seg'], r['phi']), cls[r['n']]) for r in nonreg]))
print('  => added/replaced is NOT a function of t_n through (seg,φ); it needs the other t in the same hebrew week (definition, §3)')
# t injective: כל שדה הוא פונקציה (טבלה) של t
print('t injective =>', 'every field is a lookup-table function of t (vacuous); only closed-form selections count as information transfer')
# h: לא פונקציה של t_n דרך (seg,φ)
T = transitions(R)
print('h_n from (seg,φ_n):', conflicts([((R[n]['seg'], R[n]['phi']), R[n + 1]['t'] - R[n]['t']) for n in T]),
      '-> h needs t_{n+1}')
# S6 בלוק ראשון: LCG על z mod 2
B = blocks(R)
blk = [r for r in R if B[r['n']] == B[[q for q in R if q['seg'] == 'S6'][0]['n']]]
print('\nS6 first block', blk[0]['date'], '..', blk[-1]['date'], 'len', len(blk))
sols = [(a, c) for a in range(2) for c in range(2)
        if all((blk[i + 1]['z'] - a * blk[i]['z'] - c) % 2 == 0 for i in range(len(blk) - 1))]
print('LCG mod 2 on z in this block: solutions (a,c) =', sols, ' z mod 2 sequence:', [r['z'] % 2 for r in blk])
done()
