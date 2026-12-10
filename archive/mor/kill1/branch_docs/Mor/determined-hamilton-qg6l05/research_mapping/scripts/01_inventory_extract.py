#!/usr/bin/env python3
"""Stage 1: inventory of all branches + extraction of research-meaningful content.

Reads files directly from git objects (no checkout), so every branch is
scanned at its exact remote tip.

Outputs (in research_mapping/data/):
  branches.csv  one row per branch: tip, dates, ahead/behind main, merged?
  files.csv     one row per (branch, path): size, LOC, blob, role, markers, in_main ...
  blobs.jsonl   one row per UNIQUE blob: extracted text used for embeddings,
                python symbols (tree-sitter), imports, referenced file names.

Usage: python3 01_inventory_extract.py [--main origin/claude/fervent-knuth-gd0wpk]
"""
import argparse, csv, io, json, os, re, subprocess, sys, zipfile
from collections import defaultdict

import tree_sitter_python as tspython
from tree_sitter import Language, Parser

PY = Language(tspython.language())
PARSER = Parser(PY)

ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
OUT = os.path.join(ROOT, "research_mapping", "data")

TEXT_EXT = {"py", "md", "txt", "csv", "json", "sh", "tex", "sage", "cpp", "c", "h",
            "hpp", "ipynb", "sha256", "gitignore", "yml", "yaml", "toml", "r", "jl", "m"}
CODE_EXT = {"py", "sh", "sage", "cpp", "c", "h", "hpp", "ipynb", "r", "jl", "m"}

# markers of open / unfinished work (English + Hebrew)
OPEN_RE = re.compile(
    r"\bTODO\b|\bFIXME\b|\bXXX\b|\bWIP\b|work in progress|not yet|\binterim\b|\bdraft\b|"
    r"\bscratch\b|\bpreliminary\b|טיוטה|בתהליך|לא הושלמ|זמני|טרם|פתוח[הות]?\b|לבדוק",
    re.I)
DEF_RE = re.compile(r"\\begin\{(theorem|lemma|definition|proposition|corollary|proof)\}|"
                    r"(^|\n)\s*(\*\*)?(Theorem|Lemma|Definition|Proposition|Corollary|Proof|"
                    r"משפט|למה|הגדרה|טענה|הוכחה|מסקנה)\b", re.I)
PASSFAIL_RE = re.compile(r"\bPASS(ED)?\b|\bFAIL(ED)?\b|\bOK\b|✓|✗", re.I)
FILEREF_RE = re.compile(r"[\w./-]+\.(?:py|json|csv|txt|md|xlsx|sh|zip|png|pkl|gz)\b")


def git(*a, binary=False):
    return subprocess.check_output(["git", "-C", ROOT, *a], text=not binary)


def ext_of(path):
    b = os.path.basename(path)
    if b.startswith(".") and b.count(".") == 1:
        return b[1:].lower()
    return b.rsplit(".", 1)[-1].lower().strip('"') if "." in b else ""


# ---------------------------------------------------------------- extractors
def ts_python(src: bytes):
    tree = PARSER.parse(src)
    funcs, classes, docs, comments, imports, strings = [], [], [], [], set(), []

    def txt(n):
        return src[n.start_byte:n.end_byte].decode("utf8", "replace")

    def docstring(body):
        if body is None or body.named_child_count == 0:
            return None
        first = body.named_children[0]
        if first.type == "expression_statement" and first.named_child_count and \
                first.named_children[0].type == "string":
            return txt(first.named_children[0]).strip("\"' \n")
        return None

    stack = [tree.root_node]
    mod_doc = docstring(tree.root_node)
    if mod_doc:
        docs.append(mod_doc)
    while stack:
        n = stack.pop()
        t = n.type
        if t == "function_definition":
            name = txt(n.child_by_field_name("name"))
            funcs.append(name)
            d = docstring(n.child_by_field_name("body"))
            if d:
                docs.append(f"{name}: {d}")
        elif t == "class_definition":
            name = txt(n.child_by_field_name("name"))
            classes.append(name)
            d = docstring(n.child_by_field_name("body"))
            if d:
                docs.append(f"{name}: {d}")
        elif t == "comment":
            c = txt(n).lstrip("# ").strip()
            if len(c) > 3:
                comments.append(c)
        elif t == "import_statement":
            for c in n.named_children:
                nm = c.child_by_field_name("name") if c.type == "aliased_import" else c
                imports.add(txt(nm).split(".")[0])
        elif t == "import_from_statement":
            m = n.child_by_field_name("module_name")
            if m is not None:
                imports.add(txt(m).lstrip(".").split(".")[0] or ".")
        elif t == "string" and n.end_byte - n.start_byte < 300:
            strings.append(txt(n))
        stack.extend(reversed(n.children))
    asserts = len(re.findall(rb"^\s*assert\b|self\.assert\w+\(|\bcheck\(", src, re.M))
    tests = [f for f in funcs if f.startswith("test")]
    return dict(functions=funcs, classes=classes, docstrings=docs, comments=comments,
                imports=sorted(imports), file_refs=sorted({r for s in strings for r in FILEREF_RE.findall(s)}),
                n_asserts=asserts, n_test_funcs=len(tests), parse_error=tree.root_node.has_error)


def md_extract(s: str):
    heads = re.findall(r"^#{1,6}\s+(.+)$", s, re.M)
    bold = re.findall(r"\*\*([^*\n]{3,80})\*\*", s)
    paras = [p.strip() for p in re.split(r"\n\s*\n", s) if p.strip() and not p.lstrip().startswith(("|", "```", "#"))]
    tex_env = re.findall(r"\\begin\{(\w+)\}", s)
    return heads, bold, paras, tex_env


def tex_extract(s: str):
    title = re.findall(r"\\(?:title|section|subsection|chapter)\*?\{([^}]*)\}", s)
    abstract = re.findall(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", s, re.S)
    thms = re.findall(r"\\begin\{(theorem|lemma|definition|proposition|corollary)\}(.*?)\\end\{\1\}", s, re.S)
    kw = re.findall(r"\\keywords\{([^}]*)\}", s)
    return title, abstract, [f"{a}: {b.strip()[:300]}" for a, b in thms], kw


def json_extract(s: str):
    try:
        obj = json.loads(s)
    except Exception:
        return [], []
    keys, vals = [], []

    def walk(o, depth=0):
        if depth > 4 or len(keys) > 300:
            return
        if isinstance(o, dict):
            for k, v in o.items():
                keys.append(str(k))
                if isinstance(v, str) and 3 < len(v) < 400:
                    vals.append(v)
                walk(v, depth + 1)
        elif isinstance(o, list):
            for v in o[:20]:
                if isinstance(v, str) and 3 < len(v) < 400:
                    vals.append(v)
                walk(v, depth + 1)
    walk(obj)
    return list(dict.fromkeys(keys)), list(dict.fromkeys(vals))


def ipynb_extract(s: str):
    try:
        nb = json.loads(s)
    except Exception:
        return "", ""
    md, code = [], []
    for c in nb.get("cells", []):
        src = "".join(c.get("source", []))
        (md if c.get("cell_type") == "markdown" else code).append(src)
    return "\n".join(md), "\n".join(code)


def zip_members(data: bytes):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            return z.namelist()
    except Exception:
        return []


def xlsx_sheets(data: bytes):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            wb = z.read("xl/workbook.xml").decode("utf8", "replace")
            return re.findall(r'<sheet [^>]*name="([^"]+)"', wb)
    except Exception:
        return []


def pdf_text(data: bytes):
    try:
        from pypdf import PdfReader
        r = PdfReader(io.BytesIO(data))
        return "\n".join((p.extract_text() or "") for p in r.pages[:5])
    except Exception:
        return ""


def extract(path, ext, data: bytes):
    """Return dict with 'text' (research-meaningful text for embedding) + metadata."""
    info = dict(text="", n_lines=0, n_open_markers=0, n_def_blocks=0, n_passfail=0,
                functions=[], classes=[], imports=[], file_refs=[], n_asserts=0,
                n_test_funcs=0, headings=[], members=[])
    s = None
    if ext in TEXT_EXT:
        s = data.decode("utf8", "replace")
        info["n_lines"] = s.count("\n") + (1 if s and not s.endswith("\n") else 0)
        info["n_open_markers"] = len(OPEN_RE.findall(s))
        info["n_def_blocks"] = len(DEF_RE.findall(s))
        info["n_passfail"] = len(PASSFAIL_RE.findall(s))
        info["file_refs"] = sorted(set(FILEREF_RE.findall(s)))[:200]
    parts = [f"file: {path}"]
    if ext == "py" or ext == "sage":
        r = ts_python(data)
        info.update({k: r[k] for k in ("functions", "classes", "imports", "n_asserts", "n_test_funcs")})
        info["_docstrings"], info["_comments"] = r["docstrings"], r["comments"]
        info["file_refs"] = sorted(set(r["file_refs"]) | set(info["file_refs"]))[:200]
        info["n_open_markers"] = sum(1 for c in r["comments"] if OPEN_RE.search(c))
        parts += ["imports: " + " ".join(r["imports"]),
                  "functions: " + " ".join(r["functions"][:80]),
                  "classes: " + " ".join(r["classes"]),
                  "\n".join(r["docstrings"])[:3000], "\n".join(r["comments"])[:2000]]
    elif ext == "ipynb":
        md, code = ipynb_extract(s)
        r = ts_python(code.encode())
        info.update({k: r[k] for k in ("functions", "classes", "imports", "n_asserts", "n_test_funcs")})
        h, b, p, _ = md_extract(md)
        info["headings"] = h
        parts += h + p[:5] + ["imports: " + " ".join(r["imports"]), "functions: " + " ".join(r["functions"])]
    elif ext == "md":
        h, b, p, env = md_extract(s)
        info["headings"] = h[:100]
        parts += ["headings: " + " | ".join(h[:60]), "terms: " + "; ".join(b[:60]),
                  "\n".join(p[:6])[:2500], "envs: " + " ".join(env)]
    elif ext == "tex":
        t, a, th, kw = tex_extract(s)
        info["headings"] = t
        parts += t + a + th + kw
    elif ext == "json":
        k, v = json_extract(s)
        parts += ["keys: " + " ".join(k[:150]), "\n".join(v[:30])[:2000]]
    elif ext == "csv":
        lines = s.splitlines()
        parts += ["header: " + (lines[0][:500] if lines else ""), f"rows: {len(lines) - 1}"]
    elif ext == "txt":
        lines = [l for l in s.splitlines() if l.strip()]
        parts += lines[:40] + (["..."] + lines[-15:] if len(lines) > 55 else lines[40:])
    elif ext == "sh":
        parts += [l for l in s.splitlines() if l.strip()][:60]
    elif ext == "zip":
        info["members"] = zip_members(data)
        parts += ["archive members: " + " ".join(info["members"][:200])]
    elif ext == "xlsx":
        info["members"] = xlsx_sheets(data)
        parts += ["sheets: " + " ".join(info["members"])]
    elif ext == "pdf":
        parts.append(pdf_text(data)[:4000])
    info["text"] = "\n".join(x for x in parts if x)[:6000]
    return info



BOILER_DF = 15  # a line / function name / comment present in >= this many code blobs is boilerplate


def rebuild_code_texts(blob_info, raw):
    """Second pass for code: drop boilerplate shared by many files (e.g. a common preamble
    embedded verbatim in 200 test scripts) so the embedding sees what is DISTINCTIVE:
    docstrings and comments, distinctive function names, and distinctive source lines
    (string literals such as TASK descriptions carry most of the research meaning)."""
    from collections import Counter
    norm = lambda l: re.sub(r"\s+", " ", l.strip())
    line_df, fn_df, cm_df = Counter(), Counter(), Counter()
    for s, src in raw.items():
        line_df.update({norm(l) for l in src.splitlines() if norm(l)})
        fn_df.update(set(blob_info[s]["functions"]))
        cm_df.update(set(blob_info[s].get("_comments", [])) | set(blob_info[s].get("_docstrings", [])))
    for s, src in raw.items():
        info = blob_info[s]
        p = info["path_example"]
        docs = [d for d in info.get("_docstrings", []) if cm_df[d] < BOILER_DF]
        cms = [c for c in info.get("_comments", []) if cm_df[c] < BOILER_DF]
        fns = [f for f in info["functions"] if fn_df[f] < BOILER_DF]
        lines = [norm(l) for l in src.splitlines()
                 if norm(l) and line_df[norm(l)] < BOILER_DF and not norm(l).startswith(("#", "import ", "from "))]
        n_boiler = sum(1 for l in src.splitlines() if norm(l) and line_df[norm(l)] >= BOILER_DF)
        info["n_boilerplate_lines"] = n_boiler
        parts = [f"file: {p}", "\n".join(docs)[:2500], "\n".join(cms)[:1500],
                 "functions: " + " ".join(fns[:80]), "imports: " + " ".join(info["imports"]),
                 "code: " + "\n".join(lines)[:2500]]
        info["text"] = "\n".join(x for x in parts if x.strip() and not x.endswith(": "))[:6000]

# ---------------------------------------------------------------- roles
REPORT_RE = re.compile(r"(^|/)(REPORT|SYNTHESIS|FINAL|CONCLUSION|SUMMARY|HANDOFF|AUDIT|FINDINGS|RESULTS?)\w*\.md$|"
                       r"report\w*\.md$|summary\w*\.md$|conclusions?\w*\.md$", re.I)
SPEC_RE = re.compile(r"spec|protocol|prereg|checklist|plan|framework|decision|DEFINITION|CONCEPT|foundation|axiom", re.I)
TEST_RE = re.compile(r"(^|/|_)(tests?|verify|verification|check|recheck|reproduc|validate|audit|coverage|confirm)", re.I)
DRAFT_RE = re.compile(r"draft|scratch|tmp|temp|wip|interim|old|backup|attempt|try|sandbox|notes?", re.I)
OUTPUT_DIR_RE = re.compile(r"(^|/)(outputs?|results?|logs?|expected_logs|evidence\w*|runs?)(/|$)", re.I)
INPUT_DIR_RE = re.compile(r"(^|/)(uploads?|inputs?|data|sources?|raw)(/|$)", re.I)


def role_of(path, ext, info):
    base = os.path.basename(path)
    if ext in {"zip", "gz", "pkl"}:
        return "archive"
    if ext in {"sha256", "gitignore"} or base in {"MANIFEST.txt", "SHA256SUMS"}:
        return "meta"
    if ext == "png":
        return "figure"
    if ext in CODE_EXT:
        if TEST_RE.search(base) or info["n_test_funcs"] > 0:
            return "code-test"
        if DRAFT_RE.search(base):
            return "code-draft"
        return "code-core"
    if ext in {"md", "tex", "pdf"}:
        if REPORT_RE.search(path):
            return "report"
        if DRAFT_RE.search(base):
            return "note-draft"
        if SPEC_RE.search(path) or info["n_def_blocks"] >= 3:
            return "theory-spec"
        if base.lower() == "readme.md":
            return "readme"
        if info["n_lines"] < 25:
            return "note-draft"
        return "theory-spec"
    if ext in {"xlsx"} or (ext == "csv" and INPUT_DIR_RE.search(path)):
        return "input-data"
    if ext in {"json", "csv", "txt"}:
        if INPUT_DIR_RE.search(path) and not OUTPUT_DIR_RE.search(path):
            return "input-data"
        if ext == "json" and SPEC_RE.search(base):
            return "theory-spec"
        if ext == "txt" and (info["n_passfail"] > 0 or "log" in base.lower() or "output" in base.lower()):
            return "output-log"
        return "output-data"
    return "other"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--main", default="origin/claude/fervent-knuth-gd0wpk")
    a = ap.parse_args()
    MAIN = a.main
    os.makedirs(OUT, exist_ok=True)
    branches = [b.strip() for b in git("branch", "-r").splitlines() if "->" not in b]
    branches.sort()

    # ---------- branch table
    main_tip = git("rev-parse", MAIN).strip()
    brows = []
    for b in branches:
        tip = git("rev-parse", b).strip()
        try:
            mb = git("merge-base", MAIN, b).strip()
        except subprocess.CalledProcessError:
            mb = ""  # unrelated history (independent root commit)
        ahead = int(git("rev-list", "--count", f"{MAIN}..{b}"))
        behind = int(git("rev-list", "--count", f"{b}..{MAIN}"))
        merged = subprocess.call(["git", "-C", ROOT, "merge-base", "--is-ancestor", b, MAIN]) == 0
        log = git("log", "--format=%cI|%s", "-1", b).strip().split("|", 1)
        fork_date = git("log", "-1", "--format=%cI", mb).strip() if mb else "UNRELATED-ROOT"
        brows.append(dict(branch=b.replace("origin/", ""), tip=tip[:10], merge_base=mb[:10],
                          fork_date=fork_date, last_commit=log[0], last_subject=log[1][:140],
                          commits_total=int(git("rev-list", "--count", b)), ahead_of_main=ahead,
                          behind_main=behind, merged_into_main=merged, is_main=(tip == main_tip and b == MAIN)))

    # ---------- main reference sets
    def tree(b):
        out = {}
        for line in git("ls-tree", "-r", "-l", b).splitlines():
            meta, path = line.split("\t", 1)
            mode, typ, sha, size = meta.split()
            if typ == "blob":
                out[path] = (sha, int(size) if size != "-" else 0)
        return out
    main_tree = tree(MAIN)
    main_blobs = {s for s, _ in main_tree.values()}

    # blob -> first branch / date it appears (for provenance)
    blob_branches = defaultdict(set)
    trees = {}
    for b in branches:
        trees[b] = tree(b)
        for p, (s, _) in trees[b].items():
            blob_branches[s].add(b.replace("origin/", ""))

    # ---------- unique blob extraction
    blob_info = {}
    blob_path = {}
    for b in branches:
        for p, (s, _) in trees[b].items():
            blob_path.setdefault(s, p)
    print(f"{len(branches)} branches, {len(blob_path)} unique blobs", file=sys.stderr)
    raw = {}
    for s, p in sorted(blob_path.items(), key=lambda x: x[1]):
        data = git("cat-file", "-p", s, binary=True)
        info = extract(p, ext_of(p), data)
        info["blob"] = s
        info["path_example"] = p
        info["branches"] = sorted(blob_branches[s])
        blob_info[s] = info
        if ext_of(p) in CODE_EXT:
            raw[s] = data.decode("utf8", "replace")
    rebuild_code_texts(blob_info, raw)
    with open(os.path.join(OUT, "blobs.jsonl"), "w") as f:
        for s, info in sorted(blob_info.items(), key=lambda x: x[1]["path_example"]):
            info.pop("_docstrings", None); info.pop("_comments", None)
            f.write(json.dumps(info, ensure_ascii=False) + "\n")

    # ---------- file rows
    rows = []
    for b in branches:
        bn = b.replace("origin/", "")
        for p, (s, size) in sorted(trees[b].items()):
            info = blob_info[s]
            ext = ext_of(p)
            parts = p.split("/")
            rows.append(dict(
                branch=bn, path=p, top_dir=parts[0] if len(parts) > 1 else "(root)",
                dir="/".join(parts[:-1]) or "(root)", ext=ext, size=size, lines=info["n_lines"],
                blob=s[:12], role=role_of(p, ext, info),
                n_functions=len(info["functions"]), n_classes=len(info["classes"]),
                n_asserts=info["n_asserts"], n_test_funcs=info["n_test_funcs"],
                n_open_markers=info["n_open_markers"], n_def_blocks=info["n_def_blocks"],
                n_passfail=info["n_passfail"], imports=" ".join(info["imports"]),
                same_path_same_blob_in_main=(main_tree.get(p, (None,))[0] == s),
                path_in_main=p in main_tree,
                blob_in_main=s in main_blobs,
                n_branches_with_blob=len(blob_branches[s]),
            ))
    with open(os.path.join(OUT, "files.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    with open(os.path.join(OUT, "branches.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(brows[0]))
        w.writeheader(); w.writerows(brows)
    print(f"files.csv: {len(rows)} rows; branches.csv: {len(brows)} rows", file=sys.stderr)


if __name__ == "__main__":
    main()
