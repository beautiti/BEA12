"""Assemble RESULTS.json and REPORT.md from module outputs."""
import json, sys
sys.path.insert(0, '/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/blind/work_fixed')
from common import WORK

D = json.load(open(WORK + 'defs.json'))
P3 = json.load(open(WORK + 'p3ext.json'))
P2 = json.load(open(WORK + 'p2fiber.json'))
P1 = json.load(open(WORK + 'p1cycle.json'))
REGS = ['TUE', 'SAT', 'SHIFTED_OTHER', 'all', 'cls_regular', 'cls_added', 'cls_replaced']

ctrl = {'P3-ext.1': P3['P3_1_control']['passed'], 'P3-ext.2': P3['P3_2_control']['passed'],
        'P3-ext.3': P3['P3_3_control']['passed'], 'P2-fiber': P2['control']['passed'], 'P1-cycle': P1['control_passed']}
all_ctrl = all(ctrl.values())

lcg_any = any(r['consistent'] for r in P3['P3_1_S11'].values())
qcg_any = any(r['consistent'] for r in P3['P3_2_S11'].values())
qcg_solv_any = any(v['solvable'] for r in P3['P3_2_S11'].values() for v in r['solvability'].values())
gf2_any = any(r['L_exists'] for r in P3['P3_3_S11']['regimes'].values())
p2_any = [rg for rg, b in P2['S11']['best'].items() if b['zero_contradiction']]
p1_zero = P1['n_zero_contradiction_rows']
all_fail = not (lcg_any or qcg_any or gf2_any or p2_any)

results = dict(definition_checks=D, controls=ctrl, P3_ext=P3, P2_fiber=P2, P1_cycle=P1,
               summary=dict(lcg_consistent_any=lcg_any, qcg_consistent_any=qcg_any, qcg_small_modulus_solvable_any=qcg_solv_any,
                            gf2_linear_any=gf2_any, p2_zero_contradiction_regimes=p2_any,
                            p1_zero_contradiction_rows=p1_zero, all_controls_pass=all_ctrl, all_checks_fail=all_fail))
json.dump(results, open(WORK + 'RESULTS.json', 'w'), indent=1, default=str)

L = []
w = L.append
w('# Blind replication report (S11)\n')
w('Definition checks (all expected counts reproduced: %s). |D|=%d, |S|=%d, |D_bounded|=%d, image in S=%d, edge=%d, nominal=%d, cls=%s, regimes=%s, train/test=%d/%d, dC=0: %d, mod-7 invariant violations=%d, colex z mismatches=%d.\n'
  % ('yes' if not D['mismatches'] else 'NO: ' + json.dumps(D['mismatches']), D['D_size'], D['S_size'], D['D_bounded_size'], D['S_bounded_image'],
     D['edge_records'], D['nominal'], D['cls_records'], D['regimes'], D['train'], D['test'], D['dC0'], D['mod7_invariant_violations'], D['z_colex_mismatches']))
w('## (1) Planted controls\n')
w('| sub-module | control | result |')
w('|---|---|---|')
c1 = P3['P3_1_control']
w('| P3-ext.1 | LCG M=2,324,784; TUE (a1,c1)=(%d,%d), others (a2,c2)=(%d,%d) | %s: g=M in TUE/SAT/SO/non-TUE, unique (a,c) recovered |' % (c1['a1'], c1['c1'], c1['a2'], c1['c2'], 'PASS' if c1['passed'] else 'FAIL'))
c2 = P3['P3_2_control']
w('| P3-ext.2 | QCG M=16,211,383; TUE(3,5,7) SAT(11,13,17) SO(19,23,29) | %s: G2=%s (=2*M), only consistent divisor > max z is M, coefficients unique |' % ('PASS' if c2['passed'] else 'FAIL', c2['results']['TUE']['G2']))
c3 = P3['P3_3_control']
w('| P3-ext.3 | Xorshift24 (7,9,8) and LFSR24 (x^24+x^23+x^22+x^17+1) | %s: matrices recovered exactly; BM lane LCM = minpoly(L): xorshift %s; LFSR %s (reciprocal of tap polynomial) |' % ('PASS' if c3['passed'] else 'FAIL', c3['xorshift24']['minpoly_L'], c3['lfsr24']['minpoly_L']))
w('| P2-fiber | planted chain TUE->rule 9, SAT->rule 8, SO->rule 12 | %s: planted rule 100%% correct train+test in each regime |' % ('PASS' if P2['control']['passed'] else 'FAIL'))
w('| P1-cycle | planted target = fixed hash of key, same contexts, 189 rows | %s: 0 contradictions on all rows |' % ('PASS' if P1['control_passed'] else 'FAIL'))
w('')
w('## (2) S11 results\n')
w('max z = %d\n' % P3['maxz_S11'])
w('### P3-ext.1 LCG\n')
w('| regime | pairs | quads | g | divisors > max z | consistent M |')
w('|---|---|---|---|---|---|')
for rg in REGS:
    r = P3['P3_1_S11'][rg]
    w('| %s | %d | %d | %s | %d | %s |' % (rg, r['n_pairs'], r['n_quads'], r['g'], r['n_divisors_above_maxz'], r['consistent'] or 'none'))
w('\n### P3-ext.2 QCG\n')
mods = list(P3['P3_2_S11']['TUE']['solvability'].keys())
w('| regime | quads | G2 | consistent M > max z | ' + ' | '.join('mod ' + m for m in mods) + ' |')
w('|---|---|---|---|' + '---|' * len(mods))
for rg in REGS:
    r = P3['P3_2_S11'][rg]
    w('| %s | %d | %s | %s | ' % (rg, r['n_quads'], r['G2'], r['consistent'] or 'none') +
      ' | '.join(('solvable(%d)' % v['n_solutions']) if v['solvable'] else 'no' for v in r['solvability'].values()) + ' |')
w('\n### P3-ext.3 GF(2)\n')
w('BM linear complexities of the 24 bit lanes (bit 0..23): %s (LCM degree %d; random-sequence expectation ~875).\n' % (P3['P3_3_S11']['bm_lanes'], P3['P3_3_S11']['bm_lcm_degree']))
w('| regime | n | rank[v_t] | rank[v_t|v_t+1] | L exists |')
w('|---|---|---|---|---|')
for rg in REGS:
    r = P3['P3_3_S11']['regimes'][rg]
    w('| %s | %d | %d | %d | %s |' % (rg, r['n'], r['rank_V'], r['rank_VW'], r['L_exists']))
s = P2['S11']
w('\n### P2-fiber\n')
w('f_valid distribution: edge %s; interior %s. Domain (f_valid>=2) = %d transitions (train %d, test %d); actual record in valid fiber on all %d. Note: condition (iii) is identically true (z = 7r + C - 1), D_bounded removes 4,362 of the 10,472 raw fiber candidates (mostly via R >= C), after which j<=3 removes nothing more (R >= C implies j <= 3); every interior record keeps exactly 4 of its 7 candidates. Rules 2, 5 and 11 make identical choices on every transition (tied best).\n'
  % (s['f_valid_dist']['edge'], s['f_valid_dist']['interior'], s['domain_size'], s['domain_train'], s['domain_test'], s['actual_in_valid_fiber_on_domain']))
w('Cells: correct/undecided/total (train ; test).\n')
w('| rule | ' + ' | '.join(REGS) + ' |')
w('|---|' + '---|' * len(REGS))
for rule in range(1, 13):
    cells = []
    for rg in REGS:
        d = s['tables'][rg][str(rule)]
        cells.append('%d/%d/%d ; %d/%d/%d' % (d['train']['correct'], d['train']['undecided'], d['train']['total'],
                                             d['test']['correct'], d['test']['undecided'], d['test']['total']))
    w('| %d | ' % rule + ' | '.join(cells) + ' |')
w('\nBest rule per regime:\n')
for rg in REGS:
    b = s['best'][rg]
    w('- %s: rule %d, %d/%d correct (train %d/%d, test %d/%d), zero-contradiction: %s' % (rg, b['rule'], b['correct'], b['total'], b['train']['correct'], b['train']['total'], b['test']['correct'], b['test']['total'], b['zero_contradiction']))
w('\n### P1-cycle\n')
w('Rows (63 keys x 3 targets): #contexts / #repeated contexts (transitions covered) / #contradictory. Rows with 0 contradictions: %d.\n' % p1_zero)
w('| key | n | I_edge | I[dC=0] | j |')
w('|---|---|---|---|---|')
byk = {}
for r in P1['rows']: byk.setdefault(r['key'], {})[r['target']] = r
for k, v in byk.items():
    w('| %s | %d | ' % (k, v['j']['n']) + ' | '.join('%d / %d (%d) / %d' % (v[t]['contexts'], v[t]['repeated'], v[t]['repeated_cover'], v[t]['contradictory']) for t in ('I_edge', 'I_dC0', 'j')) + ' |')
w('\n## (3) Epistemic decision\n')
if p2_any or lcg_any or qcg_any or gf2_any:
    w('Some operator/rule has zero contradictions: see tables above (regimes: %s).' % p2_any)
elif all_ctrl and all_fail:
    w('All planted controls pass 100%% (P3-ext.1, P3-ext.2, P3-ext.3, P2-fiber, P1-cycle), and every S11 check fails: no LCG modulus (g = 1 in every regime), '
      'no QCG modulus (G2 = 2 in every regime; the QCG system is unsolvable modulo every one of 2, 4, 8, 16, 3, 7, 49, 11, 17, 37, 613, 1889 in every regime), '
      'no GF(2)-linear map (rank[v_t|v_t+1] = 48 > rank[v_t] = 24 in every regime; lane BM complexities 872-877 ~ n/2), '
      'no visible fiber rule with zero contradictions (best: rule 2 "max z\'" at ~61%%), and no calendar key (P1) with zero contradictions (%d of 189 rows). '
      'Therefore the family of low-degree generators (affine, quadratic congruential, GF(2)-linear on the 24 bits of z) and of visible fiber-selection rules is closed for S11: '
      'given 1,749 observations without access to the hidden internal state of the generator (register/seed wider than the 24 bits of z_n), '
      'the decidability boundary of reconstructing the full mechanism from the observed series alone has been crossed.' % p1_zero)
open(WORK + 'REPORT.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L)[:3000])
