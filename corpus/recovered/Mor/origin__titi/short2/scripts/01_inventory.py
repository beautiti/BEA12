#!/usr/bin/env python3
"""01: entry inventory (מלאי כניסה).  The 14 requested formulas are copied
verbatim from the request.  Each formula is split into atoms only where the
request itself separates alternatives/parts ("או", "/", ", \\quad").  Tokens are
extracted mechanically (rules below).  Keys are the exact bytes of the atom
(outer whitespace stripped); atoms/formulas are grouped ONLY when their bytes
are identical (sha256 equal).  Output: outputs/01_inventory.json"""
import hashlib, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

FORMULAS = [  # (id, verbatim text as given, [atoms as separated in the request])
 ("F01", r"\(x_{t+1} = F(x_t, u_t)\) או \(s' = \delta(s, \sigma)\)", [r"x_{t+1} = F(x_t, u_t)", r"s' = \delta(s, \sigma)"]),
 ("F02", r"\(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\)", [r"\frac{dx}{dt} = f(x(t))", r"x(t_0) = x_0"]),
 ("F03", r"\(x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)\)", [r"x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)"]),
 ("F04", r"\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)", [r"s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K"]),
 ("F05", r"\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)", [r"s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K"]),
 ("F06", r"\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)", [r"s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K"]),
 ("F07", r"\(g(s, c) = \begin{cases} g_1(s) & \text{if } P(s, c) \\ g_2(s) & \text{if } \neg P(s, c) \end{cases}\)",
         [r"g(s, c) = \begin{cases} g_1(s) & \text{if } P(s, c) \\ g_2(s) & \text{if } \neg P(s, c) \end{cases}"]),
 ("F08", r"\(\forall x \in X, \forall y_1, y_2 \in Y : \big(y_1 = f(x) \land y_2 = f(x)\big) \implies y_1 = y_2\)",
         [r"\forall x \in X, \forall y_1, y_2 \in Y : \big(y_1 = f(x) \land y_2 = f(x)\big) \implies y_1 = y_2"]),
 ("F09", r"\(\delta : S \times \Sigma \to S, \quad s' = \delta(s, \sigma)\)", [r"\delta : S \times \Sigma \to S", r"s' = \delta(s, \sigma)"]),
 ("F10", r"\(\delta : S \times \Sigma \to \mathcal{P}(S)\) / \(P(s' \mid s) = \mathbb{P}(S_{t+1} = s' \mid S_t = s)\)",
         [r"\delta : S \times \Sigma \to \mathcal{P}(S)", r"P(s' \mid s) = \mathbb{P}(S_{t+1} = s' \mid S_t = s)"]),
 ("F11", r"\(y = f(x)\)", [r"y = f(x)"]),
 ("F12", r"\(x_{t+1} = F(x_t, u_t)\)", [r"x_{t+1} = F(x_t, u_t)"]),
 ("F13", r"\(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\)", [r"\frac{dx}{dt} = f(x(t))", r"x(t_0) = x_0"]),
 ("F14", r"\(x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)\)", [r"x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)"]),
]

# Mechanical token rules.  LaTeX operators/keywords are NOT tokens.
REPL = [(r"\frac{dx}{dt}", " ⅆ/ⅆt x "), (r"\arg\min_{c \in M_t}", " argmin[ c ∈ M_t ] "),
        (r"\text{if }", " if "), (r"\begin{cases}", " { "), (r"\end{cases}", " } "),
        (r"\mathcal{P}", "𝒫"), (r"\mathbb{P}", "ℙ"), (r"\delta", "δ"), (r"\sigma", "σ"), (r"\Sigma", "Σ"),
        (r"\Phi", "Φ"), (r"\Delta", "Δ"), (r"\big", " "), (r"\bmod", " mod "), (r"\quad", " "), (r"\forall", " ∀ "),
        (r"\in", " ∈ "), (r"\land", " ∧ "), (r"\implies", " ⇒ "), (r"\neg", " ¬ "), (r"\times", " × "),
        (r"\to", " → "), (r"\mid", " | "), (r"\\", " ; "), ("&", " ")]
KEYWORDS = {"argmin", "mod", "if"}
TOK = re.compile(r"[A-Za-zΑ-Ωα-ω𝒫ℙ](?:_\{[^}]*\}|_[A-Za-z0-9])?'?")

def tokens_of(atom):
    s = atom
    for a, b in REPL:
        s = s.replace(a, b)
    out = []
    for m in re.finditer(r"[A-Za-z]{2,}|" + TOK.pattern, s):
        w = m.group(0)
        if w in KEYWORDS or (len(w) > 1 and w.isalpha() and w.isascii()):
            continue
        out.append(w)
    return s, out

def key(b):
    return hashlib.sha256(b.strip().encode("utf-8")).hexdigest()

def main():
    inv = dict(formulas=[], atoms=[], tokens=[], groups={})
    for fid, text, atoms in FORMULAS:
        fk = key(text)
        inv["formulas"].append(dict(id=fid, verbatim=text, key_sha256=fk, atoms=["%s.a%d" % (fid, i + 1) for i in range(len(atoms))]))
        for i, a in enumerate(atoms):
            aid = "%s.a%d" % (fid, i + 1); norm, toks = tokens_of(a)
            inv["atoms"].append(dict(id=aid, formula=fid, latex=a, key_sha256=key(a), tokenized=norm.strip()))
            for j, t in enumerate(toks):
                base = re.split(r"[_']", t)[0]
                inv["tokens"].append(dict(id="%s.t%d" % (aid, j + 1), atom=aid, formula=fid, token=t, base=base))
    # bitwise grouping
    for kind in ("formulas", "atoms"):
        g = {}
        for it in inv[kind]:
            g.setdefault(it["key_sha256"], []).append(it["id"])
        inv["groups"][kind] = [v for v in g.values() if len(v) > 1]
    g = {}
    for t in inv["tokens"]:
        g.setdefault(t["token"], []).append(t["id"])
    inv["distinct_tokens"] = sorted(g)
    inv["n"] = dict(formulas=len(inv["formulas"]), atoms=len(inv["atoms"]), token_occurrences=len(inv["tokens"]), distinct_tokens=len(g))
    json.dump(inv, open(os.path.join(ROOT, "outputs", "01_inventory.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(inv["n"]), "groups:", inv["groups"])
    print("distinct tokens:", " ".join(inv["distinct_tokens"]))

if __name__ == "__main__":
    main()
