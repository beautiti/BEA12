#!/usr/bin/env python3
"""04: (a) is each requested atom present in the 29 files?  (b) what does
each token mean in the inputs?

(a) EXACT: the atom, after a typography-only normalisation applied identically
to atom and source line (LaTeX command -> Unicode symbol, braces/spaces/
backticks/** removed), must occur as a substring.  No symbol is renamed.
    RENAMED (for the section "לא התבקש" only): a regex per atom family that
allows other symbol names / index letters.  These are never merged with the
request.
(b) token lookup by exact string in the curated layer (raw/curated_meanings.tsv,
counted=yes), else in the automatic layer (labels/tokens_meanings.tsv
layer=auto), else in raw/strings_scanned.tsv; otherwise "לא מסווג".
Output: outputs/04_source_search.json"""
import collections, csv, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import texts, DUP, OUT
csv.field_size_limit(1 << 30)

LATEX = [(r"\frac{dx}{dt}", "dx/dt"), (r"\arg\min", "argmin"), (r"\text{if }", "if"), (r"\begin{cases}", "{"), (r"\end{cases}", "}"),
         (r"\mathcal{P}", "𝒫"), (r"\mathbb{P}", "ℙ"), (r"\delta", "δ"), (r"\sigma", "σ"), (r"\Sigma", "Σ"), (r"\Phi", "Φ"),
         (r"\Delta", "Δ"), (r"\big", ""), (r"\bmod", "mod"), (r"\quad", ""), (r"\forall", "∀"), (r"\in", "∈"), (r"\land", "∧"),
         (r"\implies", "⇒"), (r"\neg", "¬"), (r"\times", "×"), (r"\to", "→"), (r"\mid", "|"), (r"\left", ""), (r"\right", "")]
def norm(s):
    for a, b in LATEX:
        s = s.replace(a, b)
    s = s.replace("**", "").replace("`", "")
    return re.sub(r"[\s{}‏‎ \\]", "", s)

RENAMED = {  # atom -> regex on normalised lines (other names/indices allowed)
 "F01.a1": r"[a-zA-Z𝒳]_?[a-z]\+1=[A-ZΓΘ][A-Za-z_^]*\([a-zA-Z]_[a-z],[a-z]_[a-z]",
 "F01.a2": r"[a-zA-Z]'?(_[a-z]\+1)?=δ(_A)?\([a-zA-Z](_[a-z])?,σ",
 "F02.a1": r"dx/dt|ẋ|d[a-z]/dt",
 "F02.a2": r"x\(t_0\)=x_0",
 "F03.a1": r"argmin",
 "F04.a1": r"\+.{0,25}\)?mod[0-9K]|≡[^=]{0,20}\+[^=]{0,20}\(mod7\)",
 "F07.a1": r"g_1\(|g_2\(|g₁|g₂",
 "F08.a1": r"y_1=f\(x\)|y₁=f\(x\)",
 "F09.a1": r"δ(_A)?:[QS]×Σ→[QS]",
 "F10.a1": r"δ:[QS]×Σ→(P|𝒫)\([QS]\)",
 "F10.a2": r"P\([a-z]'?\|[a-z]\)|ℙ\(",
 "F11.a1": r"(?<![A-Za-z_])y=f\(x\)",
}

def main():
    inv = json.load(open(os.path.join(OUT, "01_inventory.json")))
    T = texts(); NL = {p: [norm(l) for l in ls] for p, ls in T.items()}
    # curated quotes index: normalised quote -> meaning ids
    cq = collections.defaultdict(set)
    with open(os.path.join(DUP, "raw", "curated_quotes.tsv"), newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            cq[norm(r["quote"])].add(r["meaning_id"])
    res = dict(atoms={}, tokens={})
    for a in inv["atoms"]:
        na = norm(a["latex"]); raw = a["latex"]
        exact = [(p, i + 1) for p, ls in NL.items() for i, l in enumerate(ls) if na in l]
        rawhits = [(p, i + 1) for p, ls in T.items() for i, l in enumerate(ls) if raw in l]
        fam = a["id"] if a["id"] in RENAMED else {"F12.a1": "F01.a1", "F09.a2": "F01.a2", "F13.a1": "F02.a1", "F13.a2": "F02.a2",
                                                  "F14.a1": "F03.a1", "F05.a1": "F04.a1", "F06.a1": "F04.a1"}.get(a["id"])
        ren = dict(regex=None, n_lines=0, by_file={}, meaning_ids={}, examples=[])
        if fam:
            rx = re.compile(RENAMED[fam]); hits = []
            for p, ls in NL.items():
                for i, l in enumerate(ls):
                    if rx.search(l):
                        hits.append((p, i + 1))
            mids = collections.Counter()
            for p, i in hits:
                l = NL[p][i - 1]
                for q, ms in cq.items():
                    if q and q in l:
                        mids.update(ms)
                        break
            ren = dict(regex=RENAMED[fam], family=fam, n_lines=len(hits), by_file=dict(collections.Counter(p for p, _ in hits)),
                       meaning_ids=dict(mids.most_common(15)),
                       examples=[dict(file=p, line=i, text=T[p][i - 1][:300]) for p, i in hits[:8]])
        res["atoms"][a["id"]] = dict(latex=raw, normalised=na, exact_hits=len(exact), exact_locations=exact[:10],
                                     raw_byte_hits=len(rawhits), presence="נמצא מילולית" if exact or rawhits else "לא נמצא", renamed=ren)
    # token lookup
    cur = collections.defaultdict(list)
    with open(os.path.join(DUP, "raw", "curated_meanings.tsv"), newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["counted"] == "yes":
                cur[r["string"]].append(dict(meaning_id=r["meaning_id"], meaning=r["meaning"], n_lines=int(r["n_lines"]), kind=r["kind"]))
    auto = collections.Counter()
    for fn in ("tokens_meanings.tsv", "labels_meanings.tsv"):
        with open(os.path.join(DUP, fn), newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if r["layer"].startswith("auto"):
                    auto[r["string"]] += 1
    scanned = {}
    with open(os.path.join(DUP, "raw", "strings_scanned.tsv"), newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            scanned[r["string"]] = int(r["lines"])
    for t in inv["distinct_tokens"]:
        key = re.sub(r"_\{([^}]*)\}", r"_\1", t)  # same brace normalisation as the source extractor (X_{n} -> X_n)
        tried = [key] + ([re.split(r"[_']", key)[0]] if re.split(r"[_']", key)[0] != key else [])
        hit = None
        for k in tried:
            if k in cur:
                hit = dict(status="נמצא בשכבה המאומתת", lookup=k, match="exact" if k == key else "base symbol",
                           meanings=sorted(cur[k], key=lambda m: -m["n_lines"]))
                break
        if hit is None:
            for k in tried:
                if k in auto:
                    hit = dict(status="נמצא בשכבה האוטומטית בלבד", lookup=k, match="exact" if k == key else "base symbol", n_auto_clusters=auto[k])
                    break
        if hit is None:
            hit = dict(status="לא מסווג", lookup=tried, scanned_lines={k: scanned.get(k) for k in tried})
        res["tokens"][t] = hit
    json.dump(res, open(os.path.join(OUT, "04_source_search.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in res["atoms"].items():
        print(k, v["presence"], "exact", v["exact_hits"], "raw", v["raw_byte_hits"], "| renamed", v["renamed"]["n_lines"], list(v["renamed"]["meaning_ids"].items())[:6])
    for k, v in res["tokens"].items():
        print(" ", k, v["status"], v.get("lookup"), v.get("match", ""), [m["meaning_id"] for m in v.get("meanings", [])])

if __name__ == "__main__":
    main()
