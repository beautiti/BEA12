# Switch to conditional enumerative code and rerun
# timestamp: 2026-11-13T22:10:44.544Z
python3 - <<'EOF'
p='i4_rules.py'; s=open(p).read()
old_start=s.index('def L_rule(seq, ctx, asize, warm):')
old_end=s.index('# ---------- projections')
new='''def L_rule(seq, ctx, asize, warm):
    """conditional enumerative code: the warm-up values literally, then for every context separately the order-free
    code of the values that occurred in it (which multiset, which arrangement). An exact rule (one value per context)
    costs only the multiset part; a context that never repeats pays the full price, so no rule gains by having many
    contexts. Pure counting; L_free is the same code with a single context."""
    groups = {}
    for t in range(warm, len(seq)): groups.setdefault(ctx[t], []).append(seq[t])
    bits = warm * lg(asize) + sum(L_free(g, asize) for g in groups.values())
    m = sum(len(g) for g in groups.values() if len(g) > 1)
    e = sum(len(g) - max(g.count(v) for v in set(g)) for g in groups.values())
    return bits, dict(contexts=len(groups), repeated_positions=m, exceptions=e, conflict_free=(e == 0))

'''
s=s[:old_start]+new+s[old_end:]
s=s.replace('''  A RULE says that pi_t is a function of a context c_t that is known from time: the previous k values (memory k), or a
  calendar/index feature of the date.  The rule is coded sequentially, the decoder knowing c_t:
        new context  -> the value is written literally (log2|A|) and becomes the table entry for that context;
        seen context -> one of m positions; the e exceptions are listed (log2(m+1) + log2 C(m,e)) and each exception
                        value is written (log2(|A|-1)); the first k values of a memory-k rule are literal.''','''  A RULE says that pi_t depends on a context c_t that is known from time: the previous k values (memory k), or a
  calendar/index feature of the date.  The rule is coded by the same order-free code applied separately inside every
  context (the decoder knows c_t), plus the first k values of a memory-k rule literally.  An exact function of the
  context is the extreme case; a partial dependence also shortens the description.  "exceptions" reports how many
  records disagree with the most common value of their context (0 = the projection is an exact function of it).''')
open(p,'w').write(s)
EOF
time python3 -I i4_rules.py results results/rules.json > results/rules_output.txt; python3 -c "
import json;d=json.load(open('results/rules.json'))
for k,v in d['T2_projection_results'].items(): print(k,v['L_free_3dp'],v['best_rule'],v['L_best_3dp'],v['gain_3dp'],v['best_rule_exceptions'],v['conflict_free_rules_with_repeats'])
print(d['T2_projections_where_time_carries_information'])
print(d['V1_smallest_fraction_detected'])"
