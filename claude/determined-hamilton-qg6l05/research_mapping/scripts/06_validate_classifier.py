#!/usr/bin/env python3
"""Validation of the domain classifier against a hand-labelled gold sample.

Gold sample: 60 research-bearing blobs (code + documents) drawn uniformly at random
(pandas .sample, random_state=20261121) BEFORE looking at any classifier output for them;
labelled by reading the file content (data/gold_labels.csv: primary label + acceptable
secondary labels for genuinely multi-domain files).

Variants compared:
  raw      argmax cosine(file, anchor)
  colz     argmax of per-domain standardized cosine (hubness correction:
           (S - mean_over_files) / sd_over_files for each anchor)
  lexical  keyword counts (independent baseline)
Metrics with Wilson 95% intervals:
  top1_exact      predicted == gold primary
  top1_acceptable predicted in {primary} U acceptable
  top3_contains   gold primary among the top-3 predictions
Note: choosing the best variant on the same 60 files is a selection step; the chosen
variant's accuracy is therefore slightly optimistic (reported as such).
"""
import json, os, subprocess, sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from taxonomy import KEYS, TAXONOMY, MACRO_OF, ENSEMBLE_LAMBDA

ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
D = os.path.join(ROOT, "research_mapping", "data")

z = np.load(os.path.join(D, "embeddings_bge_m3.npz"), allow_pickle=True)
E = z["E"].astype(np.float32)
A = z["A_en"].astype(np.float32) + z["A_he"].astype(np.float32)
A /= np.linalg.norm(A, axis=1, keepdims=True)
ids = list(z["ids"])
S = E @ A.T
Sz = (S - S.mean(0)) / S.std(0)

blobs = {json.loads(l)["blob"][:12]: json.loads(l)["text"] for l in open(os.path.join(D, "blobs.jsonl"))}
def lex_scores(t):
    t = t.lower()
    return np.array([sum(t.count(k.lower()) for k in tax[5]) for tax in TAXONOMY], float)

_txt = [blobs[i] if blobs[i].strip() else "" for i in ids]
Ll = np.log1p(np.array([lex_scores(t) for t in _txt])); Lz = (Ll - Ll.mean(0)) / (Ll.std(0) + 1e-9)
VARIANTS = {"raw": lambda i, b: S[i], "colz": lambda i, b: Sz[i], "lexical": lambda i, b: lex_scores(blobs[b])}
for lam in (0.25, 0.5, 0.75, 1.0, 1.5):
    VARIANTS[f"ensemble_{lam}"] = (lambda l: (lambda i, b: Sz[i] + l * Lz[i]))(lam)

gold = pd.read_csv(os.path.join(D, "gold_labels.csv")).fillna("")
gid = pd.read_csv(os.path.join(D, "gold_sample_ids.csv"))
gold["blob"] = gid.blob.values
assert (gold.path.values == gid.path_example.values).all()


def wilson(k, n, zc=1.96):
    p = k / n
    d = 1 + zc ** 2 / n
    c = (p + zc ** 2 / (2 * n)) / d
    h = zc * np.sqrt(p * (1 - p) / n + zc ** 2 / (4 * n ** 2)) / d
    return [round(p, 3), round(c - h, 3), round(c + h, 3)]


def evaluate(fn, rows):
    e1 = ea = e3 = em = ema = 0
    for r in rows.itertuples():
        i = ids.index(r.blob)
        sc = fn(i, r.blob)
        order = [KEYS[k] for k in np.argsort(-sc)]
        acc = {r.gold} | set(filter(None, r.acceptable.split(";")))
        e1 += order[0] == r.gold; ea += order[0] in acc; e3 += r.gold in order[:3]
        em += MACRO_OF[order[0]] == MACRO_OF[r.gold]; ema += MACRO_OF[order[0]] in {MACRO_OF[a] for a in acc}
    return e1, ea, e3, em, ema


res = {}
n = len(gold)
for name, fn in VARIANTS.items():
    e1, ea, e3, em, ema = evaluate(fn, gold)
    res[name] = dict(top1_exact=wilson(e1, n), top1_acceptable=wilson(ea, n), top3_contains=wilson(e3, n),
                     macro_exact=wilson(em, n), macro_acceptable=wilson(ema, n))
# honest estimate of the selection procedure: leave-one-out choice of lambda
lams = [k for k in VARIANTS if k.startswith("ensemble_")]
loo = np.zeros(5)
for j in range(n):
    train = gold.drop(index=gold.index[j])
    best = max(lams, key=lambda k: evaluate(VARIANTS[k], train)[1])
    loo += evaluate(VARIANTS[best], gold.iloc[[j]])
res["loo_selected_ensemble"] = dict(zip(["top1_exact", "top1_acceptable", "top3_contains", "macro_exact", "macro_acceptable"],
                                        [wilson(int(x), n) for x in loo]))
res["n_gold"] = n
res["chance_top1"] = round(1 / len(KEYS), 3)
res["chance_macro"] = round(1 / 8, 3)
res["final_variant"] = f"ensemble_{ENSEMBLE_LAMBDA}"
json.dump(res, open(os.path.join(D, "classifier_validation.json"), "w"), indent=2)
print(pd.DataFrame({k: {m: v[m][0] for m in v} for k, v in res.items() if isinstance(v, dict)}).T.to_string())
