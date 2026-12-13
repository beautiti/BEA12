#!/usr/bin/env python3
"""Does time carry information in the space?  Deterministic formulation, no probability model, no shuffling.

Definition used (description length, counting only):
  For a projection pi of the record (a coordinate, a gap, Abc, the rank, one membership bit, a transition quantity),
  the ORDER-FREE description of the sequence pi_1..pi_n costs
        L_free = log2 C(n+|A|-1, |A|-1)  [which multiset of values]  +  log2 multinomial(n; counts)  [which arrangement]
  i.e. the number of bits needed to say WHICH of all sequences with those values it is.  |A| is the size of pi's value
  set as defined by the space (not as observed).
  A RULE says that pi_t depends on a context c_t that is known from time: the previous k values (memory k), or a
  calendar/index feature of the date.  The rule is coded by the same order-free code applied separately inside every
  context (the decoder knows c_t), plus the first k values of a memory-k rule literally.  An exact function of the
  context is the extreme case; a partial dependence also shortens the description.  "exceptions" reports how many
  records disagree with the most common value of their context (0 = the projection is an exact function of it).
  The order of the sequence is one of the M arrangements of its own values, M = multinomial(n; counts), log2 M bits.
  TIME CARRIES INFORMATION in pi iff some rule describes the whole sequence (values included) in fewer than log2 M bits,
  after paying log2(R) bits for having chosen that rule out of the R rule-codes tried (every rule, both codes, every
  projection).  By Kraft's inequality at most 2^(-gain) of the M arrangements can be described that briefly, so a
  positive gain is a counting fact about the observed order, not a statement about chance.
  Each rule is coded both ways below (L_rule, L_exc) and the shorter is used.
Usage: python3 -I i4_rules.py <results_dir> <out.json>"""
import sys, os, json, datetime, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i3_lib import *

R_DIR, OUT = sys.argv[1], sys.argv[2]
s = json.load(open(os.path.join(R_DIR, "s11.json")))
X, A, DATES = s["x"], s["Abc"], [datetime.date.fromisoformat(d) for d in s["date"]]
n = len(X)

def lg(v): return math.log2(v) if v > 0 else 0.0
def lcomb(a, b): return lg(comb(a, b))
def multinom_bits(counts):
    tot = sum(counts); b = lg(math.factorial(tot))
    for c in counts: b -= lg(math.factorial(c))
    return b

def L_free(seq, asize):
    cnt = {}
    for v in seq: cnt[v] = cnt.get(v, 0) + 1
    return lcomb(len(seq) + asize - 1, asize - 1) + multinom_bits(list(cnt.values()))

def L_rule(seq, ctx, asize, warm):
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

def L_exc(seq, ctx, asize, warm):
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
# ---------- projections (value-set sizes defined by the space) ----------
def projections(X, A):
    P = {}
    for k in range(6): P[f"x{k+1}"] = ([x[k] for x in X], 32)
    Ss = [gaps_S(x) for x in X]
    for k in range(7): P[f"S{k+1}"] = ([g[k] for g in Ss], 32)
    P["Abc"] = (list(A), 7)
    P["rank"] = ([sum(x) - 21 for x in X], 187)
    for v in range(1, 38): P[f"b{v}"] = ([int(v in x) for x in X], 2)
    P["meet_prev_common"] = ([0] + [len(set(X[t]) & set(X[t-1])) for t in range(1, len(X))], 7)
    P["L1_prev"] = ([0] + [d_L1x(X[t], X[t-1]) for t in range(1, len(X))], 187)
    P["x_full"] = ([colex(x) for x in X], comb(37, 6))
    P["x_abc_full"] = ([7 * colex(x) + a - 1 for x, a in zip(X, A)], 7 * comb(37, 6))
    return P

def date_contexts(D):
    t0 = D[0]; C = {}
    C["weekday"] = [d.weekday() for d in D]; C["month"] = [d.month for d in D]; C["day_of_month"] = [d.day for d in D]
    C["year"] = [d.year for d in D]; C["month_day"] = [(d.month, d.day) for d in D]
    C["weekday_month"] = [(d.weekday(), d.month) for d in D]; C["iso_week"] = [d.isocalendar()[1] for d in D]
    for m in range(2, 11): C[f"days_mod_{m}"] = [(d - t0).days % m for d in D]
    for m in range(2, 11): C[f"index_mod_{m}"] = [t % m for t in range(len(D))]
    return C

MEM = (1, 2, 3, 4)
def rules_for(seq, D):
    out = {}
    for k in MEM: out[f"memory_{k}"] = ([None] * k + [tuple(seq[t-k:t]) for t in range(k, len(seq))], k)
    for name, c in date_contexts(D).items(): out[f"date:{name}"] = (c, 0)
    out["memory_1+weekday"] = ([None] + [(seq[t-1], D[t].weekday()) for t in range(1, len(seq))], 1)
    return out

def analyse(X, A, D, R_total=None):
    P = projections(X, A)
    n_rules = len(rules_for(P["Abc"][0], D))
    R = R_total or n_rules * len(P) * CODES
    res = {}
    for name, (seq, asize) in P.items():
        Lf = L_arrangement(seq); best = None; per = {}
        for rname, (ctx, warm) in rules_for(seq, D).items():
            b, info = L_rule(seq, ctx, asize, warm)
            b = min(b, L_exc(seq, ctx, asize, warm))
            per[rname] = dict(bits=b, **info)
            if best is None or b < per[best]["bits"]: best = rname
        gain = Lf - per[best]["bits"] - lg(R)
        res[name] = dict(alphabet=asize, L_arrangements=Lf, best_rule=best, L_best=per[best]["bits"],
                         gain_after_selection_cost=gain, time_carries_information=gain > 0, rules=per)
    return res, R

out = {}
def put(k, v): out[k] = v; print(f"{k} = {v}" if not isinstance(v, dict) else f"{k} = <{len(v)} entries>")
res, R = analyse(X, A, DATES)
put("T0_records", n); put("T0_rules_per_projection", len(rules_for([0] * n, DATES)))
put("T0_projections", len(res)); put("T0_rules_total_R", R); put("T0_selection_cost_bits_3dp", f"{lg(R):.3f}")
put("T1_distinct_states_x", len(set(map(tuple, X))))
put("T1_exact_state_repeats", n - len(set(map(tuple, X))))
summ = {}
for name, r in res.items():
    summ[name] = dict(alphabet=r["alphabet"], L_arrangements_3dp=f"{r['L_arrangements']:.3f}", best_rule=r["best_rule"],
                      L_best_3dp=f"{r['L_best']:.3f}", gain_3dp=f"{r['gain_after_selection_cost']:.3f}",
                      time_carries_information=r["time_carries_information"],
                      best_rule_exceptions=r["rules"][r["best_rule"]]["exceptions"],
                      best_rule_repeated_positions=r["rules"][r["best_rule"]]["repeated_positions"],
                      conflict_free_rules=[k for k, v in r["rules"].items() if v["conflict_free"]],
                      conflict_free_rules_with_repeats=[k for k, v in r["rules"].items()
                                                        if v["conflict_free"] and v["repeated_positions"] > 0])
put("T2_projection_results", summ)
put("T2_projections_where_time_carries_information", [k for k, v in res.items() if v["time_carries_information"]])
put("T2_max_gain_3dp", f"{max(v['gain_after_selection_cost'] for v in res.values()):.3f}")
put("T2_projection_with_max_gain", max(res, key=lambda k: res[k]["gain_after_selection_cost"]))
put("T2_full_detail", {k: {rn: dict(bits_3dp=f"{rv['bits']:.3f}", contexts=rv["contexts"],
                                   repeated_positions=rv["repeated_positions"], exceptions=rv["exceptions"])
                          for rn, rv in v["rules"].items()} for k, v in res.items()})

# ---------- validation: deterministic rules planted into the real sequence; does the method find them? ----------
# Construction only (the planted rule is a fixed table, so the planted sequence is deterministic given its start).
rng = random.Random(20261113)
VALS = {"Abc": list(range(1, 8)), "x1": list(range(1, 33)), "S4": list(range(32)), "b7": [0, 1], "rank": list(range(187))}
def plant_memory1(seq, vals, q):
    """with fraction q of positions following v_t = f(v_{t-1}) for one fixed table f; other positions unchanged"""
    f = {v: rng.choice(vals) for v in vals}
    obey = set(rng.sample(range(1, len(seq)), round(q * (len(seq) - 1))))
    out = list(seq)
    for t in range(1, len(seq)):
        if t in obey: out[t] = f[out[t-1]]
    return out
def plant_date(seq, vals, q, feat):
    h = {}; obey = set(rng.sample(range(len(seq)), round(q * len(seq)))); out = list(seq)
    for t in range(len(seq)):
        if t in obey:
            key = feat[t]
            if key not in h: h[key] = rng.choice(vals)
            out[t] = h[key]
    return out
QS = (1.0, 0.75, 0.5, 0.35, 0.25, 0.15, 0.10, 0.05)
P0 = projections(X, A); DC = date_contexts(DATES)
VAL = {}
for pname in ("Abc", "x1", "S4", "b7", "rank"):
    seq, asize = P0[pname]
    for kind in ("memory_1", "date:weekday", "date:month_day"):
        row = {}
        for q in QS:
            if kind == "memory_1": pl = plant_memory1(seq, VALS[pname], q)
            else: pl = plant_date(seq, VALS[pname], q, DC[kind.split(":")[1]])
            Lf = L_arrangement(pl); best, bb = None, None
            for rname, (ctx, warm) in rules_for(pl, DATES).items():
                b = min(L_rule(pl, ctx, asize, warm)[0], L_exc(pl, ctx, asize, warm))
                if bb is None or b < bb: best, bb = rname, b
            g = Lf - bb - lg(R)
            row[f"q{round(q*100):03d}"] = dict(detected=g > 0, best_rule=best, planted_rule_found=(best == kind), gain_3dp=f"{g:.3f}")
        VAL[f"{pname}~{kind}"] = row
put("V1_planted_rules", VAL)
put("V1_smallest_percent_of_steps_detected", {k: min([int(q[1:]) for q, v in r.items() if v["detected"] and v["planted_rule_found"]],
                                             default=None) for k, r in VAL.items()})
save(OUT, out)
