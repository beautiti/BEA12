exec(open('run.py').read().split("txt = \"\\n\".join(out)")[0])
out.clear()
m = collections.defaultdict(list)
for r in O: m[keyf(r)].append(r)
for k, v in m.items():
    if len(v) > 1: P('O', f"duplicate full record {k}: rows {[(r['file_row'], r['id'], str(r['date'])) for r in v]}")
mx = collections.defaultdict(list)
for r in O:
    if inOmega[r['t']]: mx[r['x']].append(r)
for k, v in mx.items():
    if len(v) > 1: P('O', f"duplicate x (rows∈Ω) {k}: {[(r['file_row'], r['id'], str(r['date']), r['C']) for r in v]}")
for r in O:
    if not inO_order[r['t']]: P('O', f"order failure row: file_row={r['file_row']} id={r['id']} date={r['date']} x={r['x']} C={r['C']}")
# partition B_Ω: break at last row outside Ω (computed this run)
suf = O[last_out+1:]
P('O', f"scope 'B_Ω-suffix' = rows t>{last_out} (all in Ω): n={len(suf)}, ids {suf[0]['id']}..{suf[-1]['id']}, dates {suf[0]['date']}..{suf[-1]['date']}; id-contiguous={all(b['id']-a['id']==1 for a,b in zip(suf,suf[1:]))}; transitions={len(suf)-1}")
data_layer("B_Ω-suffix", suf)
for mm in (0, 1, 2):
    succ = collections.defaultdict(set); cnt = collections.Counter()
    for i in range(mm, len(suf)):
        k = tuple(keyf(suf[j]) for j in range(i-mm, i)); succ[k].add(keyf(suf[i])); cnt[k] += 1
    keys = len(succ); coll = sum(1 for v in succ.values() if len(v) > 1); single = sum(1 for v in cnt.values() if v == 1)
    P('O', f"Markov-{mm} [B_Ω-suffix]: transitions={sum(cnt.values())}; keys={keys}; contradicting={coll}; once-seen keys={single} ({single/keys:.4f})")
S, q = min_factor_dfa([keyf(r) for r in suf])
P('O', f"S1 [B_Ω-suffix]: minimal factor-DFA |Q|={q} (+sink); extremes 1 and |O|={len(suf)}")
# per-block S1 / Markov summary
import re
txt = "\n".join(out)+"\n"; open('results_extra.txt','w').write(txt); print(txt)
print("sha256", hashlib.sha256(txt.encode()).hexdigest())
