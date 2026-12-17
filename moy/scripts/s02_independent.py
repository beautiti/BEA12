# s02: INDEPENDENT re-computation of the key numbers of s01 with a different parser (openpyxl, not the XML dump of s00)
# and different algorithms (no code shared with s01). Output: stdout + <outdir>/s02_independent.json
# Usage: python3 -I s02_independent.py <xlsx> <outdir>
import sys, json, datetime, itertools
from functools import lru_cache
from collections import Counter, defaultdict
import openpyxl

xlsx, outdir = sys.argv[1], sys.argv[2]
ws = openpyxl.load_workbook(xlsx, read_only=True).active
raw = [list(r) for r in ws.iter_rows(min_row=2, max_col=9, values_only=True)]
def num(v): return int(str(v))                 # '08' -> 8 , 8 -> 8
def dt(v):
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, (int, float)): return datetime.date(1899, 12, 30) + datetime.timedelta(days=int(v))
    d, m, y = map(int, str(v).split("/")); return datetime.date(y, m, d)
recs = [{"sheet_row": k + 2, "id": num(r[0]), "date": dt(r[1]), "x": [num(v) for v in r[2:8]], "I": num(r[8]),
         "lz": sum(1 for v in r[2:9] if isinstance(v, str) and v != str(int(v)))} for k, r in enumerate(raw)]
O = {}
O["n_records"] = len(recs)
O["leading_zero_cells"] = sum(r["lz"] for r in recs)
O["dates_strictly_decreasing_down_sheet"] = all(a["date"] > b["date"] for a, b in zip(recs, recs[1:]))
O["ids_unique"] = len({r["id"] for r in recs}) == len(recs)
O["rows_not_strictly_increasing"] = [r["sheet_row"] for r in recs if any(b <= a for a, b in zip(r["x"], r["x"][1:]))]
O["whole_file_duplicate_six_sets"] = len(recs) - len({tuple(sorted(r["x"])) for r in recs})

# block: walk DOWN the sheet from the newest record while all six in 1..37, strictly increasing, I in 1..7
blk = []
for r in recs:
    if 1 <= r["x"][0] and r["x"][-1] <= 37 and all(b > a for a, b in zip(r["x"], r["x"][1:])) and 1 <= r["I"] <= 7:
        blk.append(r)
    else:
        break
blk = blk[::-1]          # chronological
O["block_n"] = len(blk); O["block_first_sheet_row"] = blk[0]["sheet_row"]; O["block_first_date"] = str(blk[0]["date"])
O["block_max_six"] = max(max(r["x"]) for r in blk); O["block_max_I"] = max(r["I"] for r in blk)
O["block_distinct_six_sets"] = len({tuple(r["x"]) for r in blk})
O["block_transitions"] = sum(1 for _ in zip(blk, blk[1:]))
O["block_per_position_min"] = [min(r["x"][i] for r in blk) for i in range(6)]
O["block_per_position_max"] = [max(r["x"][i] for r in blk) for i in range(6)]
O["block_values_seen"] = len({v for r in blk for v in r["x"]})
O["block_I_in_six"] = sum(1 for r in blk if r["I"] in r["x"])
# Omega size by brute counting and slack-form count by memoised recursion
O["omega_count_bruteforce"] = sum(1 for _ in itertools.combinations(range(1, 38), 6))
@lru_cache(None)
def comp(total, parts):
    if parts == 1: return 1
    return sum(comp(total - v, parts - 1) for v in range(total + 1))
O["slack_compositions_31_into_7"] = comp(31, 7)
# faces: number of zero gaps incl. borders
def zeros(x): return (x[0] == 1) + sum(1 for a, b in zip(x, x[1:]) if b == a + 1) + (x[-1] == 37)
O["block_face_dim_hist"] = dict(sorted(Counter(6 - zeros(r["x"]) for r in blk).items()))
# overlap of consecutive records
O["block_overlap_hist"] = dict(sorted(Counter(len(set(a["x"]).intersection(b["x"])) for a, b in zip(blk, blk[1:])).items()))
# Markov contradictions on I (m = 1..6), by a dictionary of continuation-sets built over sliding windows
Iseq = [r["I"] for r in blk]
mk = {}
for m in range(1, 7):
    d = defaultdict(set)
    for t in range(len(Iseq) - m): d[tuple(Iseq[t:t + m])].add(Iseq[t + m])
    mk[m] = [len(d), sum(len(v) > 1 for v in d.values())]
O["block_markov_I_classes_contradictory"] = mk
# Kosaraju SCC on I transition graph
E = set(zip(Iseq, Iseq[1:])); V = sorted(set(Iseq))
adj = defaultdict(list); radj = defaultdict(list)
for a, b in E: adj[a].append(b); radj[b].append(a)
seen, order = set(), []
def dfs(v, g, acc):
    stack = [(v, iter(g[v]))]; seen.add(v)
    while stack:
        u, it = stack[-1]
        for w in it:
            if w not in seen: seen.add(w); stack.append((w, iter(g[w]))); break
        else:
            stack.pop(); acc.append(u)
for v in V:
    if v not in seen: dfs(v, adj, order)
seen = set(); nscc = 0
for v in reversed(order):
    if v not in seen: dfs(v, radj, []); nscc += 1
O["block_I_graph"] = {"V": len(V), "E": len(E), "SCC": nscc}
# AGL(1,37) stabilizer of the block image, by checking each map sends every record-set into the image
img = {frozenset(r["x"]) for r in blk}
stab = 0
for a in range(1, 37):
    for b in range(37):
        if all(frozenset((a * v + b) % 37 or 37 for v in s) in img for s in img): stab += 1
O["block_AGL_stabilizer"] = stab
# lex vs colex discordance via sort-based comparison: lex order = tuple order; colex order = reversed-tuple order
items = sorted({tuple(r["x"]) for r in blk})
colex_pos = {t: k for k, t in enumerate(sorted(items, key=lambda t: t[::-1]))}
seq = [colex_pos[t] for t in items]
def inv(a):
    if len(a) < 2: return a, 0
    h = len(a) // 2; l, x = inv(a[:h]); r, y = inv(a[h:]); out = []; i = j = 0; c = x + y
    while i < len(l) and j < len(r):
        if l[i] <= r[j]: out.append(l[i]); i += 1
        else: out.append(r[j]); j += 1; c += len(l) - i
    out += l[i:] + r[j:]; return out, c
O["block_lex_colex_discordant_pairs"] = inv(seq)[1]
O["regime_option_I_words_len3_absent"] = 7 ** 3 - len({tuple(Iseq[t:t + 3]) for t in range(len(Iseq) - 2)})
for k, v in O.items(): print(k, "=", v)
json.dump(O, open(f"{outdir}/s02_independent.json", "w"), indent=1)
