#!/usr/bin/env python3
"""Stage 2: semantic classification (anchor-based zero-shot) + unsupervised clustering.

Unit of analysis: UNIQUE blob (identical content on several branches is embedded once,
then mapped back to every (branch, path) that holds it).

1. Embeddings: BAAI/bge-m3 (multilingual, Hebrew+English, dense CLS, normalized).
   The extracted research text from stage 1 is embedded (max 512 tokens).
2. Zero-shot: each domain anchor = mean of normalized embeddings of its English and Hebrew
   descriptions. Score = cosine(file, anchor). Primary domain = argmax; we keep top-3,
   margin (top1-top2) and a standardized score z = (top1 - mean)/sd over the 33 domains.
3. Independent lexical classifier (keyword anchors) -> Cohen's kappa vs embedding labels,
   as an inter-method agreement check (no ground truth exists).
4. Unsupervised: PCA(50) on the embeddings -> HDBSCAN (euclidean on unit vectors ~ cosine).
   Cluster labels via class-based TF-IDF (BERTopic-style c-TF-IDF), branch composition,
   and share of blobs not present in main.

Outputs: data/embeddings_bge_m3.npz, data/blob_domains.csv, data/clusters.csv,
         data/cluster_terms.csv, data/classifier_agreement.json
"""
import json, os, re, subprocess, sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from taxonomy import TAXONOMY, KEYS, MACRO_OF, ENSEMBLE_LAMBDA

ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
D = os.path.join(ROOT, "research_mapping", "data")
MODEL = "BAAI/bge-m3"
SKIP_ROLES_CLUSTER = {"meta", "archive"}

blobs = [json.loads(l) for l in open(os.path.join(D, "blobs.jsonl"))]
ids = [b["blob"][:12] for b in blobs]
texts = [b["text"] if b["text"].strip() else "file: " + b["path_example"] for b in blobs]
files = pd.read_csv(os.path.join(D, "files.csv"))
role_by_blob = files.groupby("blob").role.agg(lambda s: s.mode().iat[0]).to_dict()
main_name = "claude/fervent-knuth-gd0wpk"
in_main = files.groupby("blob").blob_in_main.any().to_dict()

# ------------------------------------------------------------------ embeddings
emb_path = os.path.join(D, "embeddings_bge_m3.npz")
import hashlib
th = [hashlib.sha1(t.encode()).hexdigest() for t in texts]
cache = {}
if os.path.exists(emb_path):
    z = np.load(emb_path, allow_pickle=True)
    if "text_sha1" in z:
        cache = dict(zip(z["text_sha1"], z["E"].astype(np.float32)))
        A_en, A_he = z["A_en"].astype(np.float32), z["A_he"].astype(np.float32)
todo = [i for i, h in enumerate(th) if h not in cache]
print(f"embeddings: {len(texts) - len(todo)} cached, {len(todo)} to compute", file=sys.stderr)
if todo or not cache:
    from sentence_transformers import SentenceTransformer
    m = SentenceTransformer(MODEL)
    m.max_seq_length = 512
    if todo:
        new = m.encode([texts[i] for i in todo], batch_size=16, normalize_embeddings=True, show_progress_bar=False)
        for i, v in zip(todo, new):
            cache[th[i]] = v
    A_en = m.encode([f"{t[1]}. {t[3]}" for t in TAXONOMY], normalize_embeddings=True)
    A_he = m.encode([f"{t[2]}. {t[4]}" for t in TAXONOMY], normalize_embeddings=True)
E = np.stack([cache[h] for h in th]).astype(np.float32)
np.savez_compressed(emb_path, ids=np.array(ids), text_sha1=np.array(th), E=E.astype(np.float16),
                    A_en=np.asarray(A_en, dtype=np.float16), A_he=np.asarray(A_he, dtype=np.float16))

A = A_en + A_he
A /= np.linalg.norm(A, axis=1, keepdims=True)
S = E @ A.T                                    # cosine similarities, (n_blobs, 33)
S_sem = S.copy()
# final score = per-domain standardized cosine (hubness correction) + lambda * standardized log keyword counts
Sz = (S - S.mean(0)) / S.std(0)
Lc = np.array([[sum(t.lower().count(k.lower()) for k in tax[5]) for tax in TAXONOMY] for t in texts], float)
Ll = np.log1p(Lc); Lz = (Ll - Ll.mean(0)) / (Ll.std(0) + 1e-9)
S = Sz + ENSEMBLE_LAMBDA * Lz
order = np.argsort(-S, axis=1)
top1, top2, top3 = order[:, 0], order[:, 1], order[:, 2]
rows = np.arange(len(ids))
margin = S[rows, top1] - S[rows, top2]
zscore = (S[rows, top1] - S.mean(1)) / S.std(1)

# ------------------------------------------------------------------ lexical classifier
def lexical(text):
    t = text.lower()
    sc = [sum(t.count(k.lower()) for k in tax[5]) for tax in TAXONOMY]
    return int(np.argmax(sc)) if max(sc) > 0 else -1

lex = np.array([lexical(t) for t in texts])

def kappa(a, b, k):
    a, b = np.asarray(a), np.asarray(b)
    po = (a == b).mean()
    pa = np.bincount(a, minlength=k) / len(a)
    pb = np.bincount(b, minlength=k) / len(b)
    pe = (pa * pb).sum()
    return (po - pe) / (1 - pe)

sem_top1 = np.argmax(S_sem, 1)   # agreement is measured between the PURE semantic and the lexical classifier
mask = lex >= 0
agree = dict(n_blobs=len(ids), n_lexical_assigned=int(mask.sum()),
             raw_agreement_top1=float((lex[mask] == sem_top1[mask]).mean()),
             agreement_lexical_in_top3=float(np.mean([lex[i] in np.argsort(-S_sem[i])[:3] for i in np.where(mask)[0]])),
             cohen_kappa_top1=float(kappa(lex[mask], sem_top1[mask], len(KEYS))),
             median_margin=float(np.median(margin)), median_z=float(np.median(zscore)),
             share_low_confidence_margin_lt_0_25sd=float(np.mean(margin < 0.25)))
# agreement restricted to research-bearing roles (code + documents)
rb = np.array([role_by_blob.get(i, "") in ("code-core", "code-test", "code-draft", "report", "theory-spec",
                                            "readme", "note-draft") for i in ids]) & mask
agree.update(n_research_bearing=int(rb.sum()),
             raw_agreement_top1_research=float((lex[rb] == sem_top1[rb]).mean()),
             agreement_lexical_in_top3_research=float(np.mean([lex[i] in np.argsort(-S_sem[i])[:3] for i in np.where(rb)[0]])),
             cohen_kappa_top1_research=float(kappa(lex[rb], sem_top1[rb], len(KEYS))))
json.dump(agree, open(os.path.join(D, "classifier_agreement.json"), "w"), indent=2)
print(json.dumps(agree, indent=1), file=sys.stderr)

# ------------------------------------------------------------------ clustering
from sklearn.decomposition import PCA
import hdbscan
from sklearn.feature_extraction.text import CountVectorizer

RESEARCH_ROLES = {"code-core", "code-test", "code-draft", "report", "theory-spec", "readme", "note-draft"}


def cluster(mask, min_size, tag):
    X = PCA(n_components=50, random_state=0).fit_transform(E[mask])
    X /= np.linalg.norm(X, axis=1, keepdims=True)
    cl = hdbscan.HDBSCAN(min_cluster_size=min_size, min_samples=3, metric="euclidean",
                         cluster_selection_method="leaf").fit(X)
    lab = np.full(len(ids), -2); lab[mask] = cl.labels_
    pr = np.zeros(len(ids)); pr[mask] = cl.probabilities_
    print(f"[{tag}] clusters={lab.max() + 1} noise={(cl.labels_ == -1).mean():.2f}", file=sys.stderr)
    return lab, pr


def ctfidf_terms(lab_arr, mask):
    docs = pd.DataFrame(dict(lab=lab_arr[mask], text=np.array(texts, dtype=object)[mask]))
    docs = docs[docs.lab >= 0].groupby("lab").text.apply(" ".join)
    cv = CountVectorizer(token_pattern=None, tokenizer=lambda s: [w.lower() for w in tok.findall(s)
                                                                 if w.lower() not in STOP], lowercase=False)
    C = cv.fit_transform(docs.values).astype(float)
    tf = C.multiply(1 / (C.sum(1) + 1e-9)).tocsr()
    idf = np.log(1 + (C.sum() / C.shape[0]) / (np.asarray(C.sum(0)).ravel() + 1e-9))
    ct = tf.multiply(idf).tocsr()
    vocab = np.array(cv.get_feature_names_out())
    return {lab: list(vocab[np.argsort(-ct.getrow(r).toarray().ravel())[:10]]) for r, lab in enumerate(docs.index)}


STOP = set("""file py json txt csv md sh the and of to in for is a on with by from as at be are this that or not
an it if all each per no yes true false none null self def return import print output outputs result results code functions imports
של את על עם לא זה הוא היא או כל גם אם כי אין יש מה רק בין לפי אחד שלא כמו הם זו אבל עד ה ו ב ל מ ש""".split())
tok = re.compile(r"(?u)\b[^\W\d_][\w\-]{2,}\b")
clu_mask = np.array([role_by_blob.get(i, "") not in SKIP_ROLES_CLUSTER for i in ids])
res_mask = np.array([role_by_blob.get(i, "") in RESEARCH_ROLES for i in ids])
labels, prob = cluster(clu_mask, 8, "all")
rlabels, rprob = cluster(res_mask, 5, "research")
terms = ctfidf_terms(labels, clu_mask)
rterms = ctfidf_terms(rlabels, res_mask)

# ------------------------------------------------------------------ outputs
bd = pd.DataFrame(dict(
    blob=ids, path_example=[b["path_example"] for b in blobs],
    n_branches=[len(b["branches"]) for b in blobs], branches=[";".join(b["branches"]) for b in blobs],
    role=[role_by_blob.get(i, "") for i in ids], in_main=[bool(in_main.get(i, False)) for i in ids],
    domain=[KEYS[k] for k in top1], macro=[MACRO_OF[KEYS[k]] for k in top1], domain2=[KEYS[k] for k in top2], domain3=[KEYS[k] for k in top3],
    score1=S[rows, top1].round(4), score2=S[rows, top2].round(4), margin=margin.round(4), cos1=S_sem[rows, top1].round(4), z=zscore.round(3),
    lexical_domain=[KEYS[k] if k >= 0 else "" for k in lex],
    cluster=labels, cluster_prob=prob.round(3), rcluster=rlabels, rcluster_prob=rprob.round(3)))
bd.to_csv(os.path.join(D, "blob_domains.csv"), index=False)
pd.DataFrame(S_sem.round(4), columns=KEYS).assign(blob=ids).to_csv(os.path.join(D, "blob_domain_scores.csv"), index=False)

def summarize(col, term_map, fname):
    cs = []
    for lab in sorted(set(bd[col]) - {-2, -1}):
        g = bd[bd[col] == lab]
        brs = pd.Series(";".join(g.branches).split(";")).value_counts()
        cs.append(dict(cluster=lab, n_blobs=len(g), share_not_in_main=round((~g.in_main).mean(), 3),
                       top_domain=g.domain.mode().iat[0], domain_purity=round((g.domain == g.domain.mode().iat[0]).mean(), 3),
                       top_dirs=";".join(g.path_example.map(lambda p: "/".join(p.split("/")[:2])).value_counts().head(3).index),
                       branches_holding=len(brs), only_in=";".join(sorted(set(";".join(g.branches).split(";")))) if len(brs) <= 3 else "",
                       top_terms=" ".join(term_map.get(lab, [])), examples=";".join(g.path_example.head(4))))
    out = pd.DataFrame(cs)
    out.to_csv(os.path.join(D, fname), index=False)
    return out


c1 = summarize("cluster", terms, "clusters.csv")
c2 = summarize("rcluster", rterms, "clusters_research.csv")
print(c2[["cluster", "n_blobs", "share_not_in_main", "top_domain", "top_dirs", "top_terms"]].to_string(), file=sys.stderr)
