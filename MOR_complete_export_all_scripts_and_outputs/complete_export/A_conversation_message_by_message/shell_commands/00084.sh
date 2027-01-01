# Use arrangement-count criterion with both codes
# timestamp: 2026-11-13T22:11:34.562Z
python3 - <<'EOF'
p='i4_rules.py'; s=open(p).read()
# add exception code back as second coding; criterion vs arrangements of the observed values
s=s.replace('''# ---------- projections''','''def L_exc(seq, ctx, asize, warm):
    """exact-rule code: first value seen in a context is the rule's value (literal); later positions in that context
    are listed as agreeing or not (log2(m+1) + log2 C(m,e)); each disagreeing value is written (log2(|A|-1))"""
    table, lit, m, e = {}, warm, 0, 0
    for t in range(warm, len(seq)):
        c = ctx[t]
        if c not in table: table[c] = seq[t]; lit += 1
        else:
            m += 1; e += table[c] != seq[t]
    return lit * lg(asize) + lg(m + 1) + lcomb(m, e) + e * lg(asize - 1)

def L_arrangement(seq):
    """log2 of the number of distinct arrangements of exactly these values = log2 multinomial"""
    cnt = {}
    for v in seq: cnt[v] = cnt.get(v, 0) + 1
    return multinom_bits(list(cnt.values()))

CODES = 2
# ---------- projections''')
s=s.replace('''        Lf = L_free(seq, asize); best = None; per = {}
        for rname, (ctx, warm) in rules_for(seq, D).items():
            b, info = L_rule(seq, ctx, asize, warm)
            per[rname] = dict(bits=b, **info)''','''        Lf = L_arrangement(seq); best = None; per = {}
        for rname, (ctx, warm) in rules_for(seq, D).items():
            b, info = L_rule(seq, ctx, asize, warm)
            b = min(b, L_exc(seq, ctx, asize, warm))
            per[rname] = dict(bits=b, **info)''')
s=s.replace('''    R = R_total or n_rules * len(P)''','''    R = R_total or n_rules * len(P) * CODES''')
s=s.replace('''            Lf = L_free(pl, asize); best, bb = None, None
            for rname, (ctx, warm) in rules_for(pl, DATES).items():
                b, _ = L_rule(pl, ctx, asize, warm)''','''            Lf = L_arrangement(pl); best, bb = None, None
            for rname, (ctx, warm) in rules_for(pl, DATES).items():
                b = min(L_rule(pl, ctx, asize, warm)[0], L_exc(pl, ctx, asize, warm))''')
s=s.replace('''res[name] = dict(alphabet=asize, L_free=Lf,''','''res[name] = dict(alphabet=asize, L_arrangements=Lf,''')
s=s.replace('''L_free_3dp=f"{r['L_free']:.3f}"''','''L_arrangements_3dp=f"{r['L_arrangements']:.3f}"''')
s=s.replace('''  TIME CARRIES INFORMATION in pi iff some rule describes the sequence in fewer bits than L_free, after paying
  log2(R) bits for having chosen that rule out of the R rules tried (R counts every rule on every projection).''','''  The order of the sequence is one of the M arrangements of its own values, M = multinomial(n; counts), log2 M bits.
  TIME CARRIES INFORMATION in pi iff some rule describes the whole sequence (values included) in fewer than log2 M bits,
  after paying log2(R) bits for having chosen that rule out of the R rule-codes tried (every rule, both codes, every
  projection).  By Kraft's inequality at most 2^(-gain) of the M arrangements can be described that briefly, so a
  positive gain is a counting fact about the observed order, not a statement about chance.
  Each rule is coded both ways below (L_rule, L_exc) and the shorter is used.''')
open(p,'w').write(s)
EOF
python3 -I i4_rules.py results results/rules.json > results/rules_output.txt; python3 -c "
import json;d=json.load(open('results/rules.json'))
print(d['T0_rules_total_R'],d['T0_selection_cost_bits_3dp'])
for k,v in d['T2_projection_results'].items(): print(k,v['L_arrangements_3dp'],v['best_rule'],v['L_best_3dp'],v['gain_3dp'])
print(d['T2_projections_where_time_carries_information'],d['T2_max_gain_3dp'],d['T2_projection_with_max_gain'])
print(d['V1_smallest_fraction_detected'])"
