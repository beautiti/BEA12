#!/usr/bin/env python3
"""Stages 3-4: maturity levels, heatmaps, treemap / sunburst, orphan-branch report,
and a deep report per branch.

Maturity (per file instance = branch x path). Rules are deterministic and listed in
reports/METHOD.md:
  base level from the file's role
     note-draft, code-draft                      -> 1  (exploration)
     theory-spec, readme, code-core (no outputs)  -> 2  (formulation)
     code-core with linked outputs, code-test,
     output-log, output-data, figure              -> 3  (verification / simulation)
     report                                       -> 4  (closed) candidate
     input-data, meta, archive                    -> no level (support material)
  modifiers
     tiny file (<5 lines, text)                   -> 1
     report with open markers (TODO, "בתהליך"...) -> 3
     >=3 open markers or draft-like name           -> level - 1 (min 1)
     code-core/code-test with outputs, cited by a document, no open markers -> 4 candidate
  main gate (the user's definition of level 4 requires the main branch):
     effective = intrinsic if the identical blob sits at the same path in main,
     otherwise min(intrinsic, 3)
  void flag: header says the file is void / superseded / invalid ("בטל", "הוחלף", "לא תקף",
     superseded, deprecated) -> shown as its own row (V) in the heatmaps.

Coverage % (treemap colour) of a node = 100 * (mean effective level - 1) / 3 over the
files of the node that carry a level (void files count as level 1).
"""
import json, os, re, subprocess, sys
from collections import Counter, defaultdict
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from taxonomy import KEYS, NAME_EN, NAME_HE, MACRO, MACRO_OF

ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
RM = os.path.join(ROOT, "research_mapping")
D, R, V = (os.path.join(RM, x) for x in ("data", "reports", "viz"))
for p in (R, V):
    os.makedirs(p, exist_ok=True)
MAIN = "claude/fervent-knuth-gd0wpk"
PLOTLY_CDN = "https://cdnjs.cloudflare.com/ajax/libs/plotly.js/2.35.2/plotly.min.js"

files = pd.read_csv(os.path.join(D, "files.csv"))
flags = pd.read_csv(os.path.join(D, "file_graph_flags.csv"))
bd = pd.read_csv(os.path.join(D, "blob_domains.csv"))
branches = pd.read_csv(os.path.join(D, "branches.csv"))
clusters = pd.read_csv(os.path.join(D, "clusters.csv"))
rclusters = pd.read_csv(os.path.join(D, "clusters_research.csv"))
valid = json.load(open(os.path.join(D, "classifier_validation.json")))
edges = pd.read_csv(os.path.join(D, "edges.csv"))
agree = json.load(open(os.path.join(D, "classifier_agreement.json")))
f = files.merge(flags, on=["branch", "path"], how="left").merge(
    bd[["blob", "domain", "macro", "domain2", "domain3", "margin", "score1", "cluster", "rcluster"]], on="blob", how="left")

# ------------------------------------------------------------- provenance-based domain for outputs
# Output files carry little semantic text (keys, numbers). Where possible an output inherits the
# domain of the code that produces it:  (1) ref edge code<->output, (2) same file stem
# (x.py -> x_output.txt / x.json) in the same or parent dir, (3) majority domain of the code
# files in the directory that owns the outputs/ results/ folder. Recorded in `domain_source`.
f["domain_source"] = "semantic"
OUTR = {"output-data", "output-log"}
code_dom = {(r.branch, r.path): (r.domain, r.macro) for r in f[f.role.str.startswith("code")].itertuples()}
link = defaultdict(list)
for r in edges.itertuples():
    if r.src_role.startswith("code") and r.dst_role in OUTR:
        link[(r.branch, r.dst)].append((r.branch, r.src))
    elif r.dst_role.startswith("code") and r.src_role in OUTR:
        link[(r.branch, r.src)].append((r.branch, r.dst))
stem_idx = {}
for (b, p_) in code_dom:
    stem_idx[(b, os.path.dirname(p_), os.path.splitext(os.path.basename(p_))[0])] = (b, p_)
SUFS = ("_output", "_outputs", "_log", "_out", "_result", "_results", "_summary", "_stdout")
OWNER_RE = re.compile(r"/(outputs?|results?|logs?|expected_logs|runs?)(/.*)?$")
dir_major = {}
for (b, d), g_ in f[f.role.str.startswith("code")].groupby(["branch", "dir"]):
    dir_major[(b, d)] = (g_.domain.mode().iat[0], g_.macro.mode().iat[0])
new_dom, new_mac, src = [], [], []
for r in f.itertuples():
    dom, mac, how = r.domain, r.macro, "semantic"
    if r.role in OUTR:
        key = (r.branch, r.path)
        if link.get(key):
            ds = pd.Series([code_dom[c][0] for c in link[key]]).mode()
            dom = ds.iat[0]; mac = MACRO_OF[dom]; how = "provenance-ref"
        else:
            st = os.path.splitext(os.path.basename(r.path))[0]
            for sf in SUFS:
                if st.endswith(sf):
                    st = st[: -len(sf)]
            d0 = os.path.dirname(r.path)
            hit = stem_idx.get((r.branch, d0, st)) or stem_idx.get((r.branch, os.path.dirname(d0), st))
            if hit:
                dom, mac = code_dom[hit]; how = "provenance-stem"
            else:
                m = OWNER_RE.search("/" + d0)
                owner = ("/" + d0)[: m.start()].lstrip("/") if m else None
                if owner and (r.branch, owner) in dir_major:
                    dom, mac = dir_major[(r.branch, owner)]; how = "provenance-dir"
    new_dom.append(dom); new_mac.append(mac); src.append(how)
f["domain_semantic"] = f.domain
f["domain"], f["macro"], f["domain_source"] = new_dom, new_mac, src
print(f[f.role.isin(OUTR)].domain_source.value_counts().to_string(), file=sys.stderr)

# ------------------------------------------------------------- void detection
VOID_RE = re.compile(r"בטל\b|\(בטל|הוחלף|לא תקף|לא תקפה|superseded|deprecated|\bvoid\b|\binvalid\b|obsolete", re.I)
void_blob = {}
for b in f.loc[f.ext.isin(["md", "py", "txt", "json"]), "blob"].unique():
    head = subprocess.run(["git", "-C", ROOT, "cat-file", "-p", b], capture_output=True).stdout[:700].decode("utf8", "replace")
    void_blob[b] = bool(VOID_RE.search(head))
f["void"] = f.blob.map(void_blob).fillna(False).astype(bool)

DRAFT_NAME = re.compile(r"draft|scratch|tmp|temp|wip|interim|attempt|sandbox|טיוטה", re.I)
BASE = {"note-draft": 1, "code-draft": 1, "theory-spec": 2, "readme": 2, "code-core": 2,
        "code-test": 3, "output-log": 3, "output-data": 3, "figure": 3, "report": 4}


def intrinsic(r):
    if r.role not in BASE:
        return np.nan
    lvl = BASE[r.role]
    if r.role == "code-core" and r.executed_evidence == 1:
        lvl = 3
    if r.role in ("code-core", "code-test") and r.executed_evidence == 1 and r.cited_by_doc > 0 and r.n_open_markers == 0:
        lvl = 4
    if r.ext in ("md", "py", "txt", "sh", "tex") and r.lines < 5:
        lvl = 1
    if lvl == 4 and r.n_open_markers > 0:
        lvl = 3
    if lvl >= 2 and (r.n_open_markers >= 3 or DRAFT_NAME.search(os.path.basename(r.path))):
        lvl = max(1, lvl - 1)
    return lvl


f["level_intrinsic"] = f.apply(intrinsic, axis=1)
f["level"] = np.where(f.same_path_same_blob_in_main, f.level_intrinsic, np.minimum(f.level_intrinsic, 3))
f.loc[f.level_intrinsic.isna(), "level"] = np.nan
f["level_for_cov"] = np.where(f.void, 1, f.level)
f.to_csv(os.path.join(D, "files_classified.csv"), index=False)

merged = dict(zip(branches.branch, branches.merged_into_main))
is_unrelated = dict(zip(branches.branch, branches.fork_date.eq("UNRELATED-ROOT")))
LVL_LABEL = {1: "1 גישוש ראשוני", 2: "2 ניסוח תיאורטי/אלגוריתמי", 3: "3 אימות וסימולציה", 4: "4 כיסוי מלא (סגור)"}


def dom_label(k):
    return f"{NAME_HE[k]} · {NAME_EN[k]}"


def cov(s):
    s = s.dropna()
    return float(100 * (s.mean() - 1) / 3) if len(s) else np.nan


# ------------------------------------------------------------- unique-content view
# a blob is counted once, at its *best* effective level over all branches holding it
u = f.dropna(subset=["level"]).sort_values("level", ascending=False).drop_duplicates("blob")


def heat_matrix(df):
    m = pd.crosstab(df.level.astype(int), df.domain).reindex(index=[1, 2, 3, 4], columns=KEYS, fill_value=0)
    vrow = df[df.void].groupby("domain").size().reindex(KEYS, fill_value=0)
    return m, vrow


# ------------------------------------------------------------- plotly figures
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def write_fig(fig, name, title):
    html = fig.to_html(include_plotlyjs=False, full_html=False, div_id=name)
    page = f"""<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<script src="{PLOTLY_CDN}"></script><style>body{{font-family:system-ui,sans-serif;margin:16px;background:#fff}}</style>
</head><body><h2>{title}</h2>{html}</body></html>"""
    open(os.path.join(V, name + ".html"), "w").write(page)
    return fig


def heatmap_fig(df, title):
    m, vrow = heat_matrix(df)
    order = sorted(KEYS, key=lambda k: -(m[k].sum() + vrow[k]))
    m, vrow = m[order], vrow[order]
    zz = np.vstack([vrow.values[None, :], m.values])
    ylab = ["V בטל/הוחלף"] + [LVL_LABEL[i] for i in [1, 2, 3, 4]]
    fig = go.Figure(go.Heatmap(z=np.log1p(zz), text=zz, texttemplate="%{text}", x=[dom_label(k) for k in order], y=ylab,
                               colorscale="YlGnBu", showscale=False,
                               hovertemplate="%{x}<br>%{y}<br>קבצים: %{text}<extra></extra>"))
    fig.update_layout(title=title, height=560, margin=dict(l=210, r=10, t=60, b=260), xaxis_tickangle=-60)
    return fig, m, vrow


fig_all, M_all, V_all = heatmap_fig(u, "מפת חום: תחום מחקר × רמת בשלות (תוכן ייחודי בכל הענפים, כל blob פעם אחת)")
write_fig(fig_all, "heatmap_all_branches", "מפת חום — כל הענפים")
RESEARCH = {"code-core", "code-test", "code-draft", "report", "theory-spec", "readme", "note-draft"}
ur = u[u.role.isin(RESEARCH)]
fig_r, M_r, V_r = heatmap_fig(ur, "מפת חום: קבצי מחקר בלבד (קוד + מסמכים, בלי פלטים) — כל blob ייחודי פעם אחת")
write_fig(fig_r, "heatmap_research_files", "מפת חום — קבצי מחקר בלבד")
fig_main, M_main, V_main = heatmap_fig(f[(f.branch == MAIN)].dropna(subset=["level"]), "מפת חום: הענף הראשי (main = " + MAIN + ")")
write_fig(fig_main, "heatmap_main", "מפת חום — הענף הראשי")

# macro-domain heatmap (8 groups; more reliable classification, see classifier_validation.json)
MK = list(MACRO)
def macro_fig(df, title):
    m = pd.crosstab(df.level.astype(int), df.macro).reindex(index=[1, 2, 3, 4], columns=MK, fill_value=0)
    vrow = df[df.void].groupby("macro").size().reindex(MK, fill_value=0)
    zz = np.vstack([vrow.values[None, :], m.values])
    fig = go.Figure(go.Heatmap(z=np.log1p(zz), text=zz, texttemplate="%{text}", x=[f"{k}. {MACRO[k][0]}" for k in MK],
                               y=["V בטל/הוחלף"] + [LVL_LABEL[i] for i in [1, 2, 3, 4]], colorscale="YlGnBu", showscale=False,
                               hovertemplate="%{x}<br>%{y}<br>קבצים: %{text}<extra></extra>"))
    fig.update_layout(title=title, height=480, margin=dict(l=210, r=10, t=60, b=140))
    return fig, m, vrow
fig_mac, MM_all, MV_all = macro_fig(u, "מפת חום ברמת מאקרו-תחום (8 קבוצות) — תוכן ייחודי בכל הענפים")
write_fig(fig_mac, "heatmap_macro_all", "מפת חום — מאקרו-תחומים")

# per-branch heatmaps with dropdown
bl = sorted(f.branch.unique(), key=lambda b: (b != MAIN, b))
figb = go.Figure()
for i, b in enumerate(bl):
    df = f[f.branch == b].dropna(subset=["level"])
    m, vrow = heat_matrix(df)
    zz = np.vstack([vrow.values[None, :], m.values])
    figb.add_trace(go.Heatmap(z=np.log1p(zz), text=zz, texttemplate="%{text}", x=[dom_label(k) for k in KEYS],
                              y=["V בטל/הוחלף"] + [LVL_LABEL[j] for j in [1, 2, 3, 4]], colorscale="YlGnBu",
                              showscale=False, visible=(i == 0), name=b,
                              hovertemplate="%{x}<br>%{y}<br>קבצים: %{text}<extra></extra>"))
figb.update_layout(height=600, margin=dict(l=210, r=10, t=90, b=260), xaxis_tickangle=-60,
                   updatemenus=[dict(buttons=[dict(label=b, method="update",
                                                   args=[{"visible": [j == i for j in range(len(bl))]}, {"title": b}])
                                              for i, b in enumerate(bl)], x=0, y=1.15, xanchor="left")])
write_fig(figb, "heatmap_per_branch", "מפת חום לכל ענף בנפרד")

# treemap: branch -> top_dir -> dir ; size = lines ; colour = coverage %
def treemap_frame(df, root_label):
    ids, parents, labels, values, colors, hover = [], [], [], [], [], []
    def add(i, p, lab, sub):
        ids.append(i); parents.append(p); labels.append(lab)
        values.append(int(sub.lines.sum()) or 1)
        c = cov(sub.level_for_cov); colors.append(c if c == c else -1)
        hover.append(f"{len(sub)} קבצים · {int(sub.lines.sum()):,} שורות · כיסוי {c:.0f}%" if c == c else f"{len(sub)} קבצים · ללא רמה (חומר תומך)")
    add(root_label, "", root_label, df)
    for b, gb in df.groupby("branch"):
        add(b, root_label, b, gb)
        for t, gt in gb.groupby("top_dir"):
            tid = f"{b}/{t}"; add(tid, b, t, gt)
            for d, gd in gt.groupby("dir"):
                if d == t or d == "(root)":
                    continue
                add(f"{b}/{d}", tid, d[len(t) + 1:] if d.startswith(t + "/") else d, gd)
    return ids, parents, labels, values, colors, hover


def treemap_fig(df, root, title, kind="treemap"):
    ids, parents, labels, values, colors, hover = treemap_frame(df, root)
    colors = [c if c >= 0 else None for c in colors]
    T = go.Treemap if kind == "treemap" else go.Sunburst
    tr = T(ids=ids, parents=parents, labels=labels, values=values, branchvalues="remainder" if kind == "treemap" else "remainder",
           marker=dict(colors=[c if c is not None else 50 for c in colors], colorscale=[[0, "#b2182b"], [0.5, "#fddb6d"], [1, "#1a7837"]],
                       cmin=0, cmax=100, showscale=True, colorbar=dict(title="כיסוי %")),
           customdata=hover, hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>", maxdepth=3)
    fig = go.Figure(tr)
    fig.update_layout(title=title, height=800, margin=dict(l=5, r=5, t=50, b=5))
    return fig


# values must be leaf-only for 'remainder': give internal nodes 0 extra size
def treemap_fig_leafsized(df, root, title, kind="treemap"):
    ids, parents, labels, values, colors, hover = treemap_frame(df, root)
    child = Counter(parents)
    # convert totals to own-size: own = total - sum(children totals)
    tot = dict(zip(ids, values))
    own = {i: tot[i] for i in ids}
    for i, p in zip(ids, parents):
        if p:
            own[p] -= tot[i]
    vals = [max(own[i], 0) for i in ids]
    T = go.Treemap if kind == "treemap" else go.Sunburst
    fig = go.Figure(T(ids=ids, parents=parents, labels=labels, values=vals, branchvalues="remainder",
                      marker=dict(colors=[c if c >= 0 else 50 for c in colors],
                                  colorscale=[[0, "#b2182b"], [0.5, "#fddb6d"], [1, "#1a7837"]],
                                  cmin=0, cmax=100, showscale=True, colorbar=dict(title="כיסוי %")),
                      customdata=hover, hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>",
                      maxdepth=3))
    fig.update_layout(title=title, height=820, margin=dict(l=5, r=5, t=50, b=5))
    return fig


write_fig(treemap_fig_leafsized(f, "כל הענפים", "Treemap: ענף → תיקייה → תת-תיקייה · גודל = שורות · צבע = כיסוי"),
          "treemap_branches_dirs", "Treemap — ענפים ותיקיות")
# unique (non-main) content only
fu = f[~f.blob_in_main]
write_fig(treemap_fig_leafsized(fu, "תוכן שאינו ב-main", "Treemap: רק תוכן שאינו קיים ב-main · צבע = כיסוי (בשלות פנימית מוגבלת ל-3)"),
          "treemap_non_main_content", "Treemap — תוכן שלא מוזג")

# sunburst: domain -> level (unique blobs)
sb = u.copy(); sb["lvl"] = sb.level.astype(int).map(LVL_LABEL)
ids, parents, labels, values, colors = ["תחומים"], [""], ["תחומים"], [0], [cov(sb.level_for_cov)]
for k, g in sb.groupby("domain"):
    ids.append(k); parents.append("תחומים"); labels.append(NAME_HE[k]); values.append(0); colors.append(cov(g.level_for_cov))
    for l, gl in g.groupby("lvl"):
        ids.append(f"{k}/{l}"); parents.append(k); labels.append(l); values.append(len(gl)); colors.append(cov(gl.level_for_cov))
figsb = go.Figure(go.Sunburst(ids=ids, parents=parents, labels=labels, values=values, branchvalues="remainder",
                              marker=dict(colors=colors, colorscale=[[0, "#b2182b"], [0.5, "#fddb6d"], [1, "#1a7837"]], cmin=0, cmax=100,
                                          showscale=True, colorbar=dict(title="כיסוי %")),
                              hovertemplate="<b>%{label}</b><br>blobs: %{value}<extra></extra>"))
figsb.update_layout(height=780, margin=dict(l=5, r=5, t=40, b=5), title="Sunburst: תחום → רמת בשלות (blob ייחודי)")
write_fig(figsb, "sunburst_domains_levels", "Sunburst — תחומים ורמות")

# module dependency graph of main + union of branch-only modules
import networkx as nx
me = pd.read_csv(os.path.join(D, "module_edges.csv"))
G = nx.DiGraph()
for r in me.itertuples():
    if G.has_edge(r.src_mod, r.dst_mod):
        G[r.src_mod][r.dst_mod]["w"] = max(G[r.src_mod][r.dst_mod]["w"], r.n)
        G[r.src_mod][r.dst_mod]["br"].add(r.branch)
    else:
        G.add_edge(r.src_mod, r.dst_mod, w=r.n, br={r.branch})
main_mods = set(me[me.branch == MAIN].src_mod) | set(me[me.branch == MAIN].dst_mod)
pos = nx.spring_layout(G, seed=1, k=0.9)
ex, ey = [], []
for a, b in G.edges():
    ex += [pos[a][0], pos[b][0], None]; ey += [pos[a][1], pos[b][1], None]
nodes = list(G.nodes())
figg = go.Figure([go.Scatter(x=ex, y=ey, mode="lines", line=dict(width=0.5, color="#999"), hoverinfo="none"),
                  go.Scatter(x=[pos[n][0] for n in nodes], y=[pos[n][1] for n in nodes], mode="markers+text",
                             text=nodes, textposition="top center", textfont=dict(size=9),
                             marker=dict(size=[6 + 2 * np.sqrt(G.degree(n, weight="w")) for n in nodes],
                                         color=["#2166ac" if n in main_mods else "#d6604d" for n in nodes]),
                             hovertext=[f"{n}<br>in:{G.in_degree(n)} out:{G.out_degree(n)}<br>{'ב-main' if n in main_mods else 'רק בענפים'}" for n in nodes],
                             hoverinfo="text")])
figg.update_layout(showlegend=False, height=850, title="גרף תלויות מודולים (איחוד כל הענפים) · כחול = קיים ב-main · אדום = רק בענפים",
                   xaxis=dict(visible=False), yaxis=dict(visible=False), margin=dict(l=5, r=5, t=50, b=5))
write_fig(figg, "dependency_graph_modules", "גרף תלויות מודולים")

# ------------------------------------------------------------- tables
dom_branch = f.dropna(subset=["level"]).groupby(["branch", "domain"]).agg(
    files=("path", "size"), max_level=("level", "max"), coverage=("level_for_cov", cov)).reset_index()
dom_branch.to_csv(os.path.join(D, "domain_by_branch.csv"), index=False)

dom_sum = []
for k in KEYS:
    g = u[u.domain == k]
    gm = f[(f.branch == MAIN) & (f.domain == k)].dropna(subset=["level"])
    dom_sum.append(dict(domain=k, macro=MACRO_OF[k], name=dom_label(k), unique_blobs=len(g),
                        L1=int((g.level == 1).sum()), L2=int((g.level == 2).sum()), L3=int((g.level == 3).sum()),
                        L4=int((g.level == 4).sum()), void=int(g.void.sum()), coverage_all=round(cov(g.level_for_cov), 1) if len(g) else None,
                        main_files=len(gm), main_max_level=gm.level.max() if len(gm) else 0,
                        coverage_main=round(cov(gm.level_for_cov), 1) if len(gm) else None,
                        blobs_only_outside_main=int((~g.blob_in_main).sum())))
DS = pd.DataFrame(dom_sum)
DS.to_csv(os.path.join(D, "domain_summary.csv"), index=False)

# ------------------------------------------------------------- orphan report
orph = f[(~f.branch.map(merged)) & (~f.blob_in_main) & (f.level_intrinsic >= 2)].copy()
orph["kind"] = np.where(orph.path_in_main, "גרסה שונה של קובץ שקיים ב-main", "קובץ חדש שאינו ב-main")
# collapse identical blobs held by several unmerged branches
orph_u = orph.groupby("blob").agg(path=("path", "first"), branches=("branch", lambda s: ";".join(sorted(set(s)))),
                                  role=("role", "first"), domain=("domain", "first"), level=("level_intrinsic", "max"),
                                  void=("void", "first"), kind=("kind", "first"), lines=("lines", "first")).reset_index()
orph_u.to_csv(os.path.join(D, "orphans.csv"), index=False)

# superseded (merged branches whose old blob versions are no longer in main)
sup = f[(f.branch.map(merged)) & (~f.blob_in_main)]

# ------------------------------------------------------------- markdown helpers
def md_table(df, cols=None, maxrows=None):
    df = df if cols is None else df[cols]
    if maxrows:
        df = df.head(maxrows)
    s = "| " + " | ".join(map(str, df.columns)) + " |\n|" + "---|" * len(df.columns) + "\n"
    for r in df.itertuples(index=False):
        s += "| " + " | ".join(str(x).replace("|", "\\|").replace("\n", " ") for x in r) + " |\n"
    return s


# cloc totals per branch
def cloc_summary(b):
    p = os.path.join(D, "cloc", b.replace("/", "__") + ".json")
    if not os.path.exists(p):
        return pd.DataFrame()
    j = json.load(open(p))
    langs = j.get("by_lang", {})
    rows = [dict(language=k, files=v["nFiles"], code=v["code"], comment=v["comment"], blank=v["blank"])
            for k, v in langs.items() if k not in ("header", "SUM")]
    return pd.DataFrame(rows).sort_values("code", ascending=False)


# ------------------------------------------------------------- per-branch reports
B = branches.set_index("branch")
for b in bl:
    g = f[f.branch == b]
    meta = B.loc[b]
    unrelated = is_unrelated[b]
    st = ("**הענף הראשי (main / default)**" if b == MAIN else
          "היסטוריה בלתי קשורה ל-main (שורש נפרד)" if unrelated else
          "מוזג במלואו ל-main" if meta.merged_into_main else "לא מוזג ל-main")
    out = [f"# מיפוי ענף: `{b}`\n",
           f"- **מצב מול main:** {st}",
           f"- **קומיט אחרון:** {meta.last_commit} — {meta.last_subject}",
           f"- **קומיטים:** {meta.commits_total} סה\"כ · {meta.ahead_of_main} לפני main · {meta.behind_main} מאחורי main",
           f"- **נקודת התפצלות:** {meta.fork_date} (merge-base `{meta.merge_base}`)" if not unrelated else "- **נקודת התפצלות:** אין (שורש נפרד, `git merge-base` נכשל)",
           f"- **קבצים:** {len(g):,} · **שורות טקסט:** {int(g.lines.sum()):,} · **blobs שאינם ב-main:** {int((~g.blob_in_main).sum())}",
           ""]
    out.append("## 1. מבנה תיקיות (רמה עליונה)\n")
    td = g.groupby("top_dir").agg(files=("path", "size"), lines=("lines", "sum"),
                                  not_in_main=("blob_in_main", lambda s: int((~s).sum())),
                                  coverage=("level_for_cov", cov)).reset_index().sort_values("lines", ascending=False)
    td["coverage"] = td.coverage.round(0)
    out.append(md_table(td))
    out.append("\n## 2. cloc לפי שפה\n")
    cs = cloc_summary(b)
    out.append(md_table(cs) if len(cs) else "_אין נתוני cloc_\n")
    out.append("\n## 3. תפקידי קבצים\n")
    out.append(md_table(g.role.value_counts().rename_axis("role").reset_index(name="files")))
    out.append("\n## 4. תחומי מחקר (BGE-M3 + מילות מפתח; לפלטים: תחום לפי מקור) × רמת בשלות אפקטיבית\n")
    gl = g.dropna(subset=["level"])
    ct = pd.crosstab(gl.domain, gl.level.astype(int)).reindex(columns=[1, 2, 3, 4], fill_value=0)
    ct["void"] = gl[gl.void].groupby("domain").size().reindex(ct.index, fill_value=0)
    ct["coverage%"] = gl.groupby("domain").level_for_cov.apply(cov).round(0)
    ct = ct.sort_values([4, 3, 2, 1], ascending=False).reset_index()
    ct.insert(1, "שם", ct.domain.map(NAME_HE))
    ct.columns = [str(c) for c in ct.columns]
    out.append(md_table(ct))
    covered = set(ct.domain)
    missing = [NAME_HE[k] for k in KEYS if k not in covered]
    stuck = ct[(ct["3"] == 0) & (ct["4"] == 0)].domain.map(NAME_HE).tolist()
    out.append(f"\n- **תחומים שאין להם אף קובץ בענף:** {', '.join(missing) or '—'}")
    out.append(f"- **תחומים תקועים ברמה 1–2 בלבד:** {', '.join(stuck) or '—'}\n")
    out.append("## 5. תלויות (tree-sitter imports + הפניות לקבצים)\n")
    e = edges[edges.branch == b]
    imp = Counter(" ".join(g[g.ext == "py"].imports.fillna("")).split())
    out.append(f"- קשתות import מקומיות: {int((e.kind == 'import').sum())} · קשתות הפניה (קוד↔פלט, מסמך→קוד): {int((e.kind == 'ref').sum())}")
    out.append(f"- קבצי קוד עם עדות להרצה (פלט מקושר): {int(g.executed_evidence.fillna(0).astype(float).sum())} מתוך {int(g.role.str.startswith('code').sum())}")
    out.append("- ספריות מיובאות נפוצות: " + ", ".join(f"`{k}`×{v}" for k, v in imp.most_common(15)))
    indeg = e.groupby("dst").size().sort_values(ascending=False).head(8)
    out.append("- הקבצים המרכזיים ביותר (הכי הרבה הפניות נכנסות): " + "; ".join(f"`{p}` ({n})" for p, n in indeg.items()))
    out.append("\n## 6. אשכולות מחקר לא מונחים (HDBSCAN על קבצי קוד ומסמכים) שהענף מחזיק\n")
    cl = g[g.rcluster >= 0].groupby("rcluster").size().rename("files").reset_index().rename(columns={"rcluster": "cluster"}).merge(rclusters, on="cluster")
    cl = cl.sort_values("files", ascending=False)
    out.append(md_table(cl[["cluster", "files", "top_domain", "share_not_in_main", "top_terms"]], maxrows=25))
    out.append("\n## 7. תוכן ייחודי לענף (לא קיים ב-main)\n")
    gu = g[~g.blob_in_main]
    if len(gu) == 0:
        out.append("_אין — כל התוכן של הענף זהה לתוכן שב-main._\n")
    else:
        gx = gu.copy(); gx["level_intrinsic"] = gx.level_intrinsic.fillna(-1).astype(int).replace(-1, "")
        out.append(md_table(gx.sort_values(["level_intrinsic", "lines"], ascending=False, key=lambda s: s.astype(str)),
                            ["path", "role", "domain", "level_intrinsic", "void", "lines", "path_in_main"], maxrows=120))
        if len(gu) > 120:
            out.append(f"\n_…ועוד {len(gu) - 120} קבצים; הרשימה המלאה ב-data/files_classified.csv_\n")
    out.append("\n## 8. סימני עבודה פתוחה (TODO / בתהליך / טיוטה) וקבצים מבוטלים\n")
    op = g[(g.n_open_markers > 0) & g.role.isin(["report", "theory-spec", "readme", "code-core", "code-test", "note-draft"])].sort_values("n_open_markers", ascending=False)
    out.append(md_table(op, ["path", "role", "n_open_markers", "void"], maxrows=30) if len(op) else "_אין_\n")
    vd = g[g.void]
    out.append(f"\nקבצים שמסומנים כבטלים/מוחלפים בכותרת: {len(vd)}" + ("" if not len(vd) else ": " + ", ".join(f"`{p}`" for p in vd.path.head(30))))
    fn = os.path.join(R, "branches", f"BRANCH_{b.replace('/', '__')}.md")
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, "w").write("\n".join(out) + "\n")

# ------------------------------------------------------------- orphan markdown
ob = []
ob.append("# דוח ענפים יתומים (Orphan Branches Report)\n")
ob.append(f"main = `{MAIN}` (ענף ברירת המחדל של המאגר). ענף \"יתום\" = ענף שאינו אב-קדמון של main ומחזיק קבצים "
          "ברמת בשלות פנימית 2 ומעלה, שאין להם עותק זהה בשום מקום ב-main.\n")
ob.append("## סיכום לפי ענף\n")
rows = []
for b in bl:
    if merged[b]:
        continue
    o = orph[orph.branch == b]
    rows.append(dict(branch=b, status="שורש נפרד" if is_unrelated[b] else "לא מוזג",
                     ahead=int(B.loc[b].ahead_of_main), behind=int(B.loc[b].behind_main),
                     orphan_files=len(o), L2=int((o.level_intrinsic == 2).sum()), L3=int((o.level_intrinsic == 3).sum()),
                     L4=int((o.level_intrinsic == 4).sum()), void=int(o.void.sum()),
                     main_domains=", ".join(NAME_HE[k] for k in o.domain.value_counts().head(4).index),
                     new_dirs=", ".join(sorted(set(o[~o.path_in_main].top_dir))[:6]),
                     last_commit=B.loc[b].last_commit[:10]))
OB = pd.DataFrame(rows).sort_values("orphan_files", ascending=False)
OB.to_csv(os.path.join(D, "orphan_branches_summary.csv"), index=False)
ob.append(md_table(OB))
# overlap between unmerged branches (non-main blobs): which orphan branches are versions of one line
um = [b for b in OB.branch]
sets = {b: set(f[(f.branch == b) & (~f.blob_in_main)].blob) for b in um}
ov = pd.DataFrame([[len(sets[a] & sets[b2]) / max(1, len(sets[a] | sets[b2])) for b2 in um] for a in um], index=um, columns=um).round(2)
ov.to_csv(os.path.join(D, "orphan_overlap_jaccard.csv"))
pairs = [(a, b2, ov.loc[a, b2], len(sets[a] & sets[b2])) for i, a in enumerate(um) for b2 in um[i + 1:] if ov.loc[a, b2] > 0]
pairs.sort(key=lambda x: -x[2])
ob.append("\n## חפיפה בין ענפים יתומים (Jaccard על blobs שאינם ב-main)\n")
ob.append("זוגות עם חפיפה חיובית; חפיפה גבוהה = אותו קו מחקר בשתי גרסאות (יש למזג אחד מהם, לא את שניהם):\n")
ob.append(md_table(pd.DataFrame(pairs, columns=["branch_a", "branch_b", "jaccard", "shared_blobs"])) if pairs else "_אין חפיפה_\n")
ob.append("\n_L4 פנימי = מסמך מסכם/קוד מתועד ומורץ שלא מוזג; לפי ההגדרה הוא נשאר ברמה 3 עד שימוזג ל-main._\n")
ob.append("## ענפים שמוזגו (לא יתומים)\n")
for b in bl:
    if merged[b] and b != MAIN:
        s = sup[sup.branch == b]
        ob.append(f"- `{b}` — מוזג. {len(s)} גרסאות ישנות של קבצים שהוחלפו מאז ב-main (superseded), לא תוכן אבוד.")
ob.append("\n## פירוט: הקבצים המשמעותיים בכל ענף יתום (רמה 3–4 פנימית, דוחות/קוד/מפרטים)\n")
for b in OB.branch:
    o = orph[(orph.branch == b) & orph.role.isin(["report", "theory-spec", "readme", "code-core", "code-test"])]
    o = o.sort_values(["level_intrinsic", "lines"], ascending=False)
    ob.append(f"### `{b}` ({len(o)} קבצי מחקר)\n")
    ob.append(md_table(o.assign(domain_he=o.domain.map(NAME_HE)), ["path", "role", "domain_he", "level_intrinsic", "void", "lines", "kind"], maxrows=40))
    shared = orph_u[orph_u.branches.str.contains(";") & orph_u.branches.str.contains(re.escape(b))]
    if len(shared):
        ob.append(f"\n_{len(shared)} מהקבצים האלה זהים גם בענפים לא-ממוזגים אחרים: "
                  + ", ".join(sorted(set(";".join(shared.branches).split(";")) - {b})) + "_\n")
open(os.path.join(R, "ORPHAN_BRANCHES_REPORT.md"), "w").write("\n".join(ob) + "\n")

# ------------------------------------------------------------- gap report
gp = ["# דוח פערים: תחום מחקר × רמת בשלות\n",
      "מקור: `data/domain_summary.csv`. כל blob ייחודי נספר פעם אחת ברמה הגבוהה ביותר שהוא מגיע אליה בענף כלשהו. "
      "מפת החום האינטראקטיבית: `viz/heatmap_all_branches.html`.\n",
      md_table(DS.sort_values("unique_blobs", ascending=False)[["name", "unique_blobs", "L1", "L2", "L3", "L4", "void", "coverage_all",
                                                                 "main_files", "main_max_level", "coverage_main", "blobs_only_outside_main"]]),
      "\n## תחומים בלי שום קובץ ברמה 4 ב-main\n",
      ", ".join(DS[DS.main_max_level < 4].name) or "—",
      "\n## תחומים שקיימים רק מחוץ ל-main (אין בהם אף קובץ ב-main)\n",
      ", ".join(DS[(DS.main_files == 0) & (DS.unique_blobs > 0)].name) or "—",
      "\n## תחומים בלי שום קובץ (בכל הענפים)\n",
      ", ".join(DS[DS.unique_blobs == 0].name) or "—"]
open(os.path.join(R, "GAPS_REPORT.md"), "w").write("\n".join(gp) + "\n")

# ------------------------------------------------------------- clusters markdown
cm = ["# אשכולות לא מונחים (HDBSCAN על BGE-M3)\n",
      "## א. אשכולות מחקר: קבצי קוד ומסמכים בלבד\n",
      f"רעש (לא שויכו לאשכול): {int((bd.rcluster == -1).sum())} מתוך {int((bd.rcluster >= -1).sum())} blobs של קוד ומסמכים. "
      "אשכול שכל התוכן שלו מחוץ ל-main הוא **תת-תחום שלא מוזג**.\n",
      md_table(rclusters.sort_values(["share_not_in_main", "n_blobs"], ascending=False)[["cluster", "n_blobs", "share_not_in_main", "top_domain",
               "top_dirs", "only_in", "top_terms"]]),
      "\n## ב. אשכולות על כל הקבצים (כולל פלטים)\n",
      f"רעש: {int((bd.cluster == -1).sum())} מתוך {int((bd.cluster >= -1).sum())}.\n",
      md_table(clusters.sort_values("share_not_in_main", ascending=False)[["cluster", "n_blobs", "share_not_in_main", "top_domain",
                                                                           "domain_purity", "top_dirs", "top_terms"]])]
open(os.path.join(R, "CLUSTERS.md"), "w").write("\n".join(cm) + "\n")

json.dump(dict(n_branches=len(bl), n_file_instances=len(f), n_unique_blobs=int(f.blob.nunique()),
               agreement=agree, orphan_branches=OB.to_dict("records")),
          open(os.path.join(D, "summary.json"), "w"), ensure_ascii=False, indent=1, default=str)
print("done", file=sys.stderr)
