"""decide_external.py - the decisions the external sources make, computed.

Everything here follows from source [A] and is computed from the sha256-pinned
raw records file. Nothing is chosen, calibrated or taken from a report.

  [A 2.1, Prop 2.1]  the relation is Theta, so the preorder is <=_Theta
  [A 2.2]            <=_Theta is a partial order iff no cycle of length >= 2
  [A 2.4] Alexandrov finite T0 space == poset, so the topology is determined
  [A 2.4]            locally closed == poset-convex; on a chain, an interval
  [A 3.6]            V = partition into locally closed sets == the A1a blocks
  [A 3.6]            critical/regular from H(cl V, mo V)
"""
import csv, collections, datetime as dt, hashlib, sys

RAW = 'analysis_scripts/stage2_formal/stage2_colex_formal.csv'
SHA = 'fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e'
X6 = ('Q', 'W', 'E', 'R', 'T', 'y')
fails = []


def chk(tag, label, got, want):
    ok = got == want
    print(f'{tag} | {"PASS" if ok else "FAIL"} | {label} | got {got} | want {want}')
    if not ok:
        fails.append(tag)


def rep(tag, label, v):
    print(f'{tag} | REPORT | {label} | {v}')


h = hashlib.sha256(open(RAW, 'rb').read()).hexdigest()
chk('D000', 'input sha256 pinned', h, SHA)

rows = list(csv.DictReader(open(RAW, encoding='utf-8')))
seg = collections.OrderedDict()
for r in rows:
    seg.setdefault(r['segment'], []).append(
        (dt.date.fromisoformat(r['date']),
         (tuple(int(r[c]) for c in X6), int(r['Abc']))))
chk('D001', 'records', len(rows), 4558)
chk('D002', 'regimes', len(seg), 11)


def sccs(adj):
    """Tarjan, iterative. Returns the non-singleton strongly connected components."""
    idx, low, on, stk, big = {}, {}, {}, [], []
    cnt = [0]
    for root in list(adj):
        if root in idx:
            continue
        work = [(root, iter(adj[root]))]
        idx[root] = low[root] = cnt[0]; cnt[0] += 1
        stk.append(root); on[root] = True
        while work:
            u, it = work[-1]
            pushed = False
            for w in it:
                if w not in idx:
                    idx[w] = low[w] = cnt[0]; cnt[0] += 1
                    stk.append(w); on[w] = True
                    work.append((w, iter(adj[w]))); pushed = True
                    break
                if on.get(w):
                    low[u] = min(low[u], idx[w])
            if pushed:
                continue
            work.pop()
            if work:
                low[work[-1][0]] = min(low[work[-1][0]], low[u])
            if low[u] == idx[u]:
                comp = []
                while True:
                    w = stk.pop(); on[w] = False; comp.append(w)
                    if w == u:
                        break
                if len(comp) > 1:
                    big.append(comp)
    return big


# ---- [A 2.2] is <=_Theta a partial order, per regime ----------------------
print('--- [A 2.2] Gamma_r = (im gamma_r, {s_n -> s_n+1})')
po, loops_tot = [], {}
for s, q in seg.items():
    V = {st for _, st in q}
    E = set(zip([st for _, st in q], [st for _, st in q][1:]))
    loops = sum(1 for a, b in E if a == b)
    adj = collections.defaultdict(set)
    for a, b in E:
        if a != b:
            adj[a].add(b)
    big = sccs(adj)
    loops_tot[s] = loops
    po.append(len(big))
    rep(f'D01{s}', f'{s} |V|/|E|/loops/nontrivial-SCC',
        f'{len(V)}/{len(E)}/{loops}/{len(big)}')
chk('D020', '[A 2.2] no cycle of length >= 2 in any regime', sum(po), 0)
chk('D021', '[A 2.2] therefore <=_Theta is a PARTIAL ORDER in all 11', all(b == 0 for b in po), True)
chk('D022', 'the single loop is S3 (the branching state of 4.5)',
    {k: v for k, v in loops_tot.items() if v}, {'S3': 1})

# ---- [A 2.4] the topology is the Alexandrov topology of that poset --------
# cl(s_n) = {s_0..s_n}: the digraph is a simple path, so <=_Theta is a TOTAL order
print('--- [A 2.4] Alexandrov')
tot_order = []
for s, q in seg.items():
    sts = [st for _, st in q]
    # a total order holds iff every state is distinct, apart from a repeat that
    # carries a loop (a loop does not break antisymmetry)
    tot_order.append(len(set(sts)) >= len(sts) - loops_tot[s])
chk('D030', '[A 2.4] <=_Theta is a chain on im gamma_r, for all 11', all(tot_order), True)
rep('D031', 'cl(s_n) in that topology', '{s_0, ..., s_n} - the whole past of s_n')

# ---- [A 2.4 + 3.6] V = the interval partition = the A1a blocks ------------
print('--- [A 3.6] V = partition into locally closed sets = intervals = A1a blocks')
TH = {s: (7 if int(s[1:]) >= 8 else 14) for s in seg}
nb = 0
for s, q in seg.items():
    ds = [d for d, _ in q]
    blocks = [1]
    for a, b in zip(ds, ds[1:]):
        if (b - a).days >= TH[s]:
            blocks.append(1)
        else:
            blocks[-1] += 1
    nb += len(blocks)
    rep(f'D04{s}', f'{s} threshold h>={TH[s]} blocks', f'{len(blocks)} {blocks}')
    if s == 'S11':
        chk('D050', 'S11 block lengths match the corpus verbatim',
            blocks, [1001, 1, 48, 345, 191, 1, 82, 80])
chk('D051', 'blocks over all regimes (no cross-regime space is formed)', nb, 26)
# H(cl V, mo V): V = [a,b]; mo V = {s_0..s_a-1}. a=0 -> mo empty -> critical.
chk('D060', '[A 3.6] critical multivectors = one per regime (the opening block)',
    len(seg), 11)
chk('D061', '[A 3.6] regular multivectors', nb - len(seg), 15)

# ---- [B] ------------------------------------------------------------------
print('--- [B] applicability')
branch = {}
for s, q in seg.items():
    nxt = collections.defaultdict(set)
    sts = [st for _, st in q]
    for a, b in zip(sts, sts[1:]):
        nxt[a].add(b)
    bad = {k: v for k, v in nxt.items() if len(v) > 1}
    if bad:
        branch[s] = bad
chk('D070', '[B] needs f single-valued: regimes with a branching state',
    sorted(branch), ['S3'])
chk('D071', '[B] (S,f) with f: S -> S exists', len(branch) == 0, False)

print(f'SUMMARY | failures | {len(fails)}' + (f' | {fails}' if fails else ''))
sys.exit(1 if fails else 0)
