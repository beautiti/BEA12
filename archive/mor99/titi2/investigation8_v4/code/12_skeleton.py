"""12: skeleton of P_128: shortest path in the 465-edge graph between consecutive states, (i) between minimal faces F(m_n), F(m_{n+1})
(intrinsic) and (ii) between carrier faces of the lex pulling triangulation (2,915 simplices). Face-transition relation
F(m_n) -> F(m_{n+1}): distances per exact h and per transition class. Output: 12_skeleton.json"""
import csv, json, os, collections
import numpy as np
OUT = os.environ["OUT"]
G = json.load(open(os.path.join(OUT, "05_state_geometry.json"))); P = json.load(open(os.path.join(OUT, "03_P128.json")))
TC = json.load(open(os.path.join(OUT, "04_time_classes.json"))); R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv"))))
t = np.array([int(r["t"]) for r in R]); h = np.diff(t); nV = len(P["vertices"])
adj = collections.defaultdict(list)
for a, b in P["edges"]: adj[a].append(b); adj[b].append(a)
D = np.full((nV, nV), 10 ** 9, int)
for s in range(nV):
    D[s, s] = 0; fr = [s]
    while fr:
        nx = []
        for u in fr:
            for w in adj[u]:
                if D[s, w] > D[s, u] + 1: D[s, w] = D[s, u] + 1; nx.append(w)
        fr = nx
assert D.max() < 10 ** 9
dist = lambda A, B: int(D[np.ix_(A, B)].min())
dP = [dist(G[n]["face"], G[n + 1]["face"]) for n in range(len(G) - 1)]
dT = [dist(G[n]["carrier_face"], G[n + 1]["carrier_face"]) for n in range(len(G) - 1)]
cnt = lambda a: {str(k): int(c) for k, c in zip(*np.unique(a, return_counts=True))} if len(a) else {}
dP, dT = np.array(dP), np.array(dT)
json.dump(dict(graph_diameter=int(D.max()), dP_all=cnt(dP), dT_all=cnt(dT),
               by_exact_h={str(x): dict(dP=cnt(dP[h == x]), dT=cnt(dT[h == x])) for x in sorted(set(h.tolist()))},
               by_transition_class={k: dict(dP=cnt(dP[c["steps"]]), dT=cnt(dT[c["steps"]])) for k, c in TC["transition_classes"].items()},
               n_distinct_face_transitions=len({(tuple(G[n]["face"]), tuple(G[n + 1]["face"])) for n in range(len(G) - 1)})),
          open(os.path.join(OUT, "12_skeleton.json"), "w"), indent=1)
print("12 done")
