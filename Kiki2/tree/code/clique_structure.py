"""Which steps form the clique lower bounds (a4_clique, restored in Kiki2/restore/Titi_efff515): input symbol of every clique position."""
import csv, json, collections
B = '/home/user/Mor/Kiki2/'
R = list(csv.DictReader(open(B + 'restore/k13_free_canon_REGENERATED/inputs/06_records_full.csv', encoding='utf-8-sig')))
for f in ['clique_v0_411.json', 'clique_v2_408.json', 'clique_v2_411.json']:
    P = json.load(open(B + 'restore/Titi_efff515/robot/automata/out/' + f))
    c = collections.Counter((R[t]['weekday'], R[t + 1]['weekday'], 'phi_n=' + R[t]['phi'], 'h_n+1=' + R[t + 1]['h']) for t in P)
    print(f, len(P), dict(c))
allst = collections.Counter((R[t]['weekday'], R[t + 1]['weekday']) for t in range(1748) if int(R[t + 1]['h']) < 7)
print('in-block steps Sat->Tue in S11:', allst[('Sat', 'Tue')], 'of', sum(allst.values()))
