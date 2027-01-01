# 01: אימות חוקי המערכת על כל S1–S11 (4,558 רשומות): קידוד, z mod K, חסמים על C, משבצות, מעברים, סיווג, id
import sys; sys.path.insert(0, '/home/user/Mor99_titi2/angel33/limit/run2/computations')
from common import *
from collections import Counter, defaultdict

R = load()
print('records', len(R), 'sha ok')
# --- סדר ותקינות
assert all(R[i]['t'] < R[i + 1]['t'] for i in range(len(R) - 1))
print('t strictly increasing: 4558/4558 -> t injective (no two records same day)')
segorder = [r['seg'] for r in R]
runs = [s for i, s in enumerate(segorder) if i == 0 or segorder[i - 1] != s]
print('segment runs in time order:', runs, '-> each segment one contiguous t-interval:', runs == SEGS)
for s in SEGS:
    rs = [r for r in R if r['seg'] == s]
    print(f"  {s}: n={len(rs)} t∈[{rs[0]['t']},{rs[-1]['t']}] {rs[0]['date']}..{rs[-1]['date']} N_A={rs[0]['NA']} K={rs[0]['K']} type={'I' if s in TYPE_I else 'II'}")
# --- קידוד
ok_rank = sum(r['rank'] == r['csv_rank'] for r in R)
ok_z = sum(r['z'] == r['csv_z'] for r in R)
zmod = sum(r['z'] % r['K'] == r['C'] - 1 for r in R)
print('rank recomputed == csv:', ok_rank, '/4558; z == csv:', ok_z, '/4558; z mod K == C-1:', zmod, '/4558')
rng = sum(all(k + 1 <= r['x'][k] <= r['NA'] - 6 + k + 1 for k in range(6)) for r in R)
print('law range k<=x_k<=N_A-6+k:', rng, '/4558; strictly increasing x:', sum(len(set(r['x'])) == 6 for r in R))
crng = sum(1 <= r['C'] <= r['K'] for r in R)
print('1<=C<=K:', crng, '/4558')
# --- K/N_A
print('type I (K=N_A) segments:', sorted({r['seg'] for r in R if r['K'] == r['NA']}, key=lambda s: int(s[1:])),
      'records', sum(r['K'] == r['NA'] for r in R))
# --- חסמים על C
print('\n== bounds on C ==')
for s in SEGS:
    rs = [r for r in R if r['seg'] == s]
    notin = sum(not r['edge'] for r in rs)
    le4 = sum(r['C'] <= r['x'][3] for r in rs)
    le5 = sum(r['C'] <= r['x'][4] for r in rs)
    jd = Counter(r['j'] for r in rs)
    act4 = sum(r['x'][3] < r['K'] for r in rs)  # רשומות שבהן x4<K: החסם C<=x4 אינו טריוויאלי
    act5 = sum(r['x'][4] < r['K'] for r in rs)
    print(f"  {s} n={len(rs)} C∉x={notin} C<=x4={le4} C<=x5={le5} j-dist={dict(sorted(jd.items()))} "
          f"records with x4<K (C<=x4 binding possible)={act4} with x5<K={act5}")
tI = [r for r in R if r['seg'] in TYPE_I]
print('type I total', len(tI), 'C∉x', sum(not r['edge'] for r in tI))
tII = [r for r in R if r['seg'] not in TYPE_I]
print('type II total', len(tII), 'edge (C∈x)', sum(r['edge'] for r in tII))
print('R column == x4 (sorted):', sum(r['Rraw'] == r['x'][3] for r in R), '/4558 (R raw column vs sorted x4)')
for s in ['S9', 'S10', 'S11']:
    print(f"  {s} R_raw>=C:", sum(r['Rraw'] >= r['C'] for r in R if r['seg'] == s), '/', sum(1 for r in R if r['seg'] == s))
# --- משבצות
print('\n== slots ==')
for s in SEGS:
    rs = [r for r in R if r['seg'] == s]
    print(f"  {s}: weekday counts", dict(sorted(Counter(r['phi'] for r in rs).items())))
T = transitions(R)
print('within-regime transitions:', len(T), '; regime boundaries:', len(R) - 1 - len(T))
nom = [n for n in T if is_nominal(R[n], R[n + 1])]
print('nominal', len(nom), 'shifted', len(T) - len(nom))
for s in SEGS:
    Ts = [n for n in T if R[n]['seg'] == s]
    ns = sum(is_nominal(R[n], R[n + 1]) for n in Ts)
    print(f"  {s}: transitions {len(Ts)} nominal {ns} shifted {len(Ts) - ns}")
cls = classify(R)
print('classes', Counter(cls.values()))
for s in SEGS:
    print(f"  {s}", dict(Counter(cls[r['n']] for r in R if r['seg'] == s)))
# --- id
print('\n== id ==')
ok = 0; bad = []
cnt = defaultdict(int)
for r in R:
    if r['date'] <= datetime.date(1999, 8, 24):
        cnt[r['date'].year] += 1
        pred = 100 * (r['date'].year % 100) + cnt[r['date'].year]
    else:
        pred = r['n'] - 575
    if pred == r['id']: ok += 1
    else: bad.append((r['n'], str(r['date']), r['id'], pred))
print('id formula (annual 100*(yy)+r / counter n-575):', ok, '/4558; mismatches', len(bad), bad[:10])
# בדיקת דילוג: בתוך שנה id עולה ב-1?
jumps = []
for i in range(len(R) - 1):
    a, b = R[i], R[i + 1]
    if a['date'].year == b['date'].year or b['date'] > datetime.date(1999, 8, 24):
        if b['id'] - a['id'] != 1:
            jumps.append((str(a['date']), a['id'], str(b['date']), b['id']))
print('id steps != +1 (excluding new-year resets in annual period):', jumps)
ids = sorted(r['id'] for r in R)
print('9540 present?', 9540 in ids, '; 9539,9541 present?', 9539 in ids, 9541 in ids)
# id לאורך הפסקות
B = blocks(R)
print('blocks:', B[-1] + 1)
br = [(str(R[i]['date']), str(R[i + 1]['date']), R[i + 1]['t'] - R[i]['t'], R[i]['id'], R[i + 1]['id'])
      for i in range(len(R) - 1) if R[i]['seg'] == R[i + 1]['seg'] and is_break(R[i], R[i + 1])]
print('breaks (within regime):', len(br))
for b in br: print('  ', b)
print('id is injective on records:', len(set(ids)) == 4558)
done()
