#!/usr/bin/env python3
"""
End-to-end structural scan for the 17 skew-product / control components.

Not a path scan and not a name scan. It enumerates EVERY git object in each
repository via `git cat-file --batch-all-objects` -- which includes objects that
are reachable from no branch at all (deleted commits, orphaned blobs, anything
pushed and then removed) -- decompresses archive members recursively, and
matches MATHEMATICAL FORMS, not English names.

For every hit it records whether the containing blob is reachable from any ref.
A hit whose blob is unreachable is content that a static scan over branches
cannot see.
"""
import io, re, subprocess, sys, zipfile, tarfile, gzip, bz2, lzma, json, collections

REPOS = {"Mor": "/home/user/Mor", "Mor99": "/home/user/mor99"}
MAX_BLOB = 64 * 1024 * 1024
MAX_MEMBER = 32 * 1024 * 1024

# Each component: list of (label, compiled regex over the MATHEMATICAL FORM).
def R(p): return re.compile(p, re.I)
PATTERNS = {
 1:  ("Base State b in B", [
      ("b in B",            R(r"\bb\s*(?:\\in|∈|in)\s*B\b")),
      ("omega in Omega",    R(r"(?:\\omega|ω|omega)\s*(?:\\in|∈|in)\s*(?:\\Omega|Ω|Omega)")),
      ("|B| = ",            R(r"\|\s*B\s*\|\s*=")),
      ("base point/cell",   R(r"base\s+(?:point|cell|state)s?")),
     ]),
 2:  ("Fiber State x in X", [
      ("x in X or M",       R(r"\bx\s*(?:\\in|∈|in)\s*[XM]\b")),
      ("|F| = ",            R(r"\|\s*F\s*\|\s*=")),
      ("fibre/fiber",       R(r"fib(?:re|er)")),
      ("x(0) = x_0",        R(r"x\s*\(\s*0\s*\)\s*=\s*x_?\{?0")),
     ]),
 3:  ("Base Evolution Law theta(t,b)", [
      ("phi_{t+1}=phi_t+h", R(r"(?:phi|φ|\\varphi)_?\{?[tn]\s*\+\s*1\}?\s*=\s*(?:phi|φ|\\varphi)_?\{?[tn]\}?\s*\+")),
      ("theta(t,b)",        R(r"(?:theta|θ|\\theta)\s*\(\s*t\s*,\s*b\s*\)")),
      ("theta_t: B -> B",   R(r"(?:theta|θ|\\theta)_?\{?t\}?\s*:\s*B\s*(?:->|→|\\to)\s*B")),
      ("+ h mod 7",         R(r"\+\s*h_?\{?[tn][^)]{0,8}\}?\s*\(?\s*mod\s*7")),
     ]),
 4:  ("Fiber Evolution Law phi(t,b)x", [
      ("F_r( )",            R(r"\bF_?\{?\s*r\s*\}?\s*\(")),
      ("fibre map",         R(r"fib(?:re|er)\s+map")),
      ("varphi(t,b)x",      R(r"(?:varphi|φ|\\varphi|phi)\s*\(\s*t\s*,\s*b\s*\)\s*x")),
      ("(s,C)_{t+1} =",     R(r"\(\s*s\s*,\s*C\s*\)_?\{?t\s*\+\s*1\}?\s*=")),
     ]),
 5:  ("System State (b,x)", [
      ("(b,x) in BxX",      R(r"\(\s*b\s*,\s*x\s*\)\s*(?:\\in|∈|in)\s*B\s*(?:×|x|\\times)\s*X")),
      ("X_t = (s,C,phi,h)", R(r"X_?\{?t\}?\s*=\s*\(\s*s_?\{?t\}?\s*,\s*C")),
      ("(omega,x)",         R(r"\(\s*(?:\\omega|ω|omega)\s*,\s*x\s*\)")),
      ("(u,omega,x)",       R(r"\(\s*u\s*,\s*(?:\\omega|ω|omega)\s*,\s*x\s*\)")),
     ]),
 6:  ("Control Signal u in U", [
      ("u in U",            R(r"\bu\s*(?:\\in|∈|in)\s*(?:\\mathcal\{U\}|𝒰|U)\b")),
      ("Theta_filter",      R(r"Theta_?filter|Θ_?filter")),
      ("Sel",               R(r"\bSel\b")),
      ("Gamma output",      R(r"(?:lambda|λ)\s*:\s*Q\s*(?:×|x|\\times)\s*(?:Sigma|Σ)\s*(?:->|→|\\to)\s*(?:Gamma|Γ)")),
     ]),
 7:  ("Uncontrolled Dynamics u=0", [
      ("u identically 0",   R(r"\bu\s*(?:\\equiv|≡)\s*0|\bu\s*=\s*0\b")),
      ("no input",          R(r"no\s+input")),
      ("autonomous",        R(r"autonomous")),
      ("uncontrolled",      R(r"uncontrolled")),
     ]),
 8:  ("Control Influence", [
      ("forced",            R(r"\bforced?\b")),
      ("enable or disable", R(r"\benabl\w*|\bdisabl\w*")),
      ("same input",        R(r"same\s+input")),
      ("different output",  R(r"different\s+output")),
     ]),
 9:  ("Dynamic Environment", [
      ("background flow",   R(r"background\s+flow")),
      ("theta_t omega",     R(r"(?:theta|θ|\\theta)_?\{?t\}?\s*(?:\\omega|ω|omega)")),
      ("shift map",         R(r"shift\s+(?:map|operator|flow)")),
      ("regime",            R(r"\bregimes?\b")),
      ("clock",             R(r"\bclocks?\b")),
     ]),
 10: ("Control Actions on Trajectory", [
      ("trajectory",        R(r"trajector\w+")),
      ("rest forced",       R(r"rest\s+(?:is\s+)?forced")),
      ("orbit in OmegaxM",  R(r"(?:\\Omega|Ω|Omega)\s*(?:×|x|\\times)\s*M")),
     ]),
 11: ("Structural Asymmetry / skew", [
      ("skew product",      R(r"skew[\s_-]*product")),
      ("base not read fib", R(r"(?:does\s+not|doesn't|אינה?)\s+(?:read|depend|קורא\w*)")),
      ("indep of fiber",    R(r"independent\s+of\s+(?:the\s+)?fib(?:re|er)")),
     ]),
 12: ("Asymmetric Dependence + Control", [
      ("supervisory",       R(r"supervisor\w*|Ramadge|Wonham")),
      ("skew product tok",  R(r"skew[\s_-]*product")),
     ]),
 13: ("Base Dependence", [
      ("r = regime of b",   R(r"r\s*=\s*regime\s+of")),
      ("depends on base",   R(r"depend\w*\s+on\s+(?:the\s+)?base")),
      ("varphi_1/2/3",      R(r"(?:varphi|φ|\\varphi)_?\{?[123]\}?\b")),
     ]),
 14: ("COCYCLE PROPERTY", [
      ("cocycle literal",   R(r"co-?cycle|קוקיי?ק(?:ל|ב)|קו-?ציקל")),
      ("phi(t+s,b)",        R(r"(?:phi|φ|\\varphi|F|theta|θ)\s*[\(_]\s*\{?\s*[tn]\s*\+\s*[sm]\b")),
      ("arcs compose",      R(r"arcs?\s+compos|compos\w+\s+law|composition\s+check")),
      ("(phi,a) then",      R(r"\(\s*(?:phi|φ)\s*,\s*\w+\s*\)\s*(?:then|∘|o|followed)")),
      ("F_7 = F_4 o F_3",   R(r"F_?\{?7\}?\s*=\s*F_?\{?4\}?\s*(?:∘|o|\*|\\circ)\s*F_?\{?3\}?")),
      ("associativity",     R(r"associativ\w*|\bassoc\b")),
      ("semigroup/monoid",  R(r"semi-?group|monoid")),
      ("groupoid",          R(r"groupoid")),
      ("homomorphism",      R(r"homomorphis\w*")),
      ("phi(0,b)=id",       R(r"(?:phi|φ|F|theta|θ)\s*\(\s*0\s*,?\s*b?\s*\)\s*=\s*(?:id|identity|1\b)")),
     ]),
 15: ("Base/Control Shift Operators", [
      ("ThetaHat",          R(r"Theta\s*Hat|ThetaHat|Θ\^|\\hat\{\\?[Tt]heta\}")),
      ("theta(phi,Delta)",  R(r"(?:theta|θ)\s*\(\s*(?:phi|φ)\s*,\s*(?:Delta|Δ|a)\s*\)")),
      ("shift of control",  R(r"shift\w*\s+(?:of\s+)?(?:the\s+)?(?:control|signal|environment)")),
      ("(theta(b), T_b(s))",R(r"\(\s*(?:theta|θ)\s*\(\s*b\s*\)\s*,\s*T_?\{?b\}?")),
     ]),
 16: ("Extended State Space", [
      ("B x X",             R(r"\bB\s*(?:×|\\times|x)\s*X\b")),
      ("|X| = |B| x |F|",   R(r"\|\s*X\s*\|\s*=\s*\|\s*B\s*\|")),
      ("U x Omega x M",     R(r"(?:\\mathcal\{U\}|𝒰|U)\s*(?:×|x|\\times)\s*(?:\\Omega|Ω|Omega)\s*(?:×|x|\\times)\s*M")),
      ("1139144160",        R(r"1[,_ ]?139[,_ ]?144[,_ ]?160")),
     ]),
 17: ("Admissible Control Signals", [
      ("admissible",        R(r"admissibl\w*|קביל\w*|מותר\w*")),
      ("weak-*",            R(r"weak\s*[-\*]|weak\^?\*")),
      ("L^infty",           R(r"L\s*\^?\s*\{?\s*\\?infty|L\s*\^?\s*∞|L\^?oo\b")),
      ("compact",           R(r"\bcompact\b")),
     ]),
}

def git(repo, args, binary=False):
    return subprocess.run(["git", "-C", repo] + args, capture_output=True,
                          check=False).stdout if binary else \
           subprocess.run(["git", "-C", repo] + args, capture_output=True,
                          check=False, text=True, errors="replace").stdout

def reachable_blobs(repo):
    out = git(repo, ["rev-list", "--objects", "--all"])
    s = set()
    for line in out.splitlines():
        p = line.split(" ", 1)
        if len(p) == 2:
            s.add(p[0])
    return s

def all_objects(repo):
    """EVERY object in the object database, reachable or not."""
    out = git(repo, ["cat-file", "--batch-all-objects", "--batch-check=%(objectname) %(objecttype) %(objectsize)"])
    for line in out.splitlines():
        f = line.split()
        if len(f) == 3 and f[1] == "blob":
            yield f[0], int(f[2])

def expand(name, data, depth=0):
    """Yield (member_label, bytes) for the blob and any archive members inside."""
    yield name, data
    if depth > 2 or len(data) > MAX_BLOB:
        return
    head = data[:6]
    try:
        if head[:2] == b"PK":
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for i in z.infolist():
                    if not i.is_dir() and i.file_size <= MAX_MEMBER:
                        yield from expand(f"{name}!{i.filename}", z.read(i), depth+1)
        elif head[:2] == b"\x1f\x8b":
            raw = gzip.decompress(data)
            if raw[257:262] == b"ustar":
                with tarfile.open(fileobj=io.BytesIO(raw)) as t:
                    for m in t.getmembers():
                        if m.isfile() and m.size <= MAX_MEMBER:
                            yield from expand(f"{name}!{m.name}", t.extractfile(m).read(), depth+1)
            else:
                yield from expand(f"{name}!gunzip", raw, depth+1)
        elif head[:3] == b"BZh":
            yield from expand(f"{name}!bunzip2", bz2.decompress(data), depth+1)
        elif head[:6] == b"\xfd7zXZ\x00":
            yield from expand(f"{name}!unxz", lzma.decompress(data), depth+1)
    except Exception:
        return

# ---- one combined regex: a single pass replaces 45 passes per blob ----
_parts, GROUP2KEY = [], {}
for _item, (_t, _ps) in PATTERNS.items():
    for _i, (_pn, _rx) in enumerate(_ps):
        _g = "g%02d_%02d" % (_item, _i)
        GROUP2KEY[_g] = (_item, _pn)
        _parts.append("(?P<%s>%s)" % (_g, _rx.pattern))
COMBINED = re.compile("|".join(_parts), re.I)

hits = collections.defaultdict(lambda: collections.defaultdict(
        lambda: {"blobs": set(), "unreachable": set(), "lines": 0, "sample": None}))
stats = {}

for repo_name, repo in REPOS.items():
    reach = reachable_blobs(repo)
    objs = list(all_objects(repo))
    n_scanned = n_text = n_arch = 0
    # ONE persistent git process streams every blob, instead of one process per blob.
    cf = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, bufsize=0)
    def read_blob(oid):
        cf.stdin.write((oid + "\n").encode())
        cf.stdin.flush()
        hdr = b""
        while not hdr.endswith(b"\n"):
            c = cf.stdout.read(1)
            if not c:
                return b""
            hdr += c
        parts = hdr.decode().split()
        if len(parts) != 3:
            return b""
        n = int(parts[2])
        buf = bytearray()
        while len(buf) < n:
            chunk = cf.stdout.read(n - len(buf))
            if not chunk:
                break
            buf += chunk
        cf.stdout.read(1)   # trailing newline
        return bytes(buf)
    for oid, size in objs:
        if size > MAX_BLOB:
            continue
        data = read_blob(oid)
        n_scanned += 1
        if n_scanned % 500 == 0:
            print(f'{repo_name}: {n_scanned}/{len(objs)}', file=sys.stderr, flush=True)
        members = list(expand(oid, data))
        if len(members) > 1:
            n_arch += 1
        for label, blob in members:
            if b"\x00" in blob[:4096] and label == oid:
                continue
            try:
                text = blob.decode("utf-8", errors="replace")
            except Exception:
                continue
            n_text += 1
            seen_here = set()
            for m in COMBINED.finditer(text):
                key = GROUP2KEY[m.lastgroup]
                item, pname = key
                h = hits[item][pname]
                h["lines"] += 1
                if key not in seen_here:
                    seen_here.add(key)
                    h["blobs"].add((repo_name, oid))
                    if oid not in reach:
                        h["unreachable"].add((repo_name, oid))
                    if h["sample"] is None:
                        s = text.rfind("\n", 0, m.start()) + 1
                        e = text.find("\n", m.end())
                        ln = text.count("\n", 0, m.start()) + 1
                        h["sample"] = (repo_name, label, ln,
                                       text[s:e if e != -1 else len(text)].strip()[:200])
    cf.stdin.close(); cf.wait()
    stats[repo_name] = {"objects_total": len(objs), "blobs_scanned": n_scanned,
                        "texts_matched_against": n_text, "archives_expanded": n_arch,
                        "reachable_blobs": len(reach),
                        "unreachable_blobs": len([o for o, _ in objs if o not in reach])}

print(json.dumps({"stats": stats}, indent=2))
print()
print("=" * 100)
for item in sorted(PATTERNS):
    title, pats = PATTERNS[item]
    tot = set()
    for pname, _ in pats:
        tot |= hits[item][pname]["blobs"]
    print(f"\n### {item:2d}. {title}   ->  {len(tot)} distinct blobs")
    for pname, _ in pats:
        h = hits[item][pname]
        if not h["blobs"]:
            print(f"      [ 0 ] {pname}")
            continue
        print(f"      [{len(h['blobs']):5d} blobs, {h['lines']:6d} matches, "
              f"{len(h['unreachable']):4d} UNREACHABLE] {pname}")
        if h["sample"]:
            r, lbl, ln, txt = h["sample"]
            print(f"              e.g. {r} {lbl}:{ln}  {txt}")
