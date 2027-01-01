# common.py - shared exact helpers for the v2 verification scripts (no floating point anywhere).
import json, os, hashlib, math
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "outputs")

def load_core():
    return json.load(open(os.path.join(ROOT, "core.json")))

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def dot(a, m):
    return sum(x * y for x, y in zip(a, m))

def rank(rows):
    M = [[Fr(x) for x in r] for r in rows]
    if not M:
        return 0
    r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
        if r == len(M):
            break
    return r

def affine_rank(points):
    pts = list(points)
    if not pts:
        return -1
    return rank([[x - y for x, y in zip(p, pts[0])] for p in pts[1:]]) if len(pts) > 1 else 0

def det(M):
    M = [list(r) for r in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            p = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if p is None:
                return 0
            M[k], M[p] = M[p], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def parse_rep(path):
    """lrs / cdd file: returns (kind, linearity_rows(1-based), rows as Fractions) of the first begin..end block."""
    kind = None; lin = []; rows = []; inside = False; header = False
    for line in open(path):
        s = line.strip()
        if not s or s.startswith("*") and not inside:
            continue
        if s in ("H-representation", "V-representation"):
            kind = s[0]; continue
        if s.startswith("linearity"):
            lin = [int(t) for t in s.split()[2:]]; continue
        if s == "begin":
            inside = True; header = True; continue
        if s == "end":
            break
        if inside:
            if header:
                header = False; continue          # "m n rational" or "***** n rational"
            if s.startswith("*"):
                continue
            rows.append([Fr(t) for t in s.split()])
    return kind, lin, rows

def canon_le(a, b):
    """a.x <= b normalized: integer, divided by gcd of all entries (positive scaling only)."""
    den = 1
    for q in list(a) + [b]:
        q = Fr(q); den = den * q.denominator // math.gcd(den, q.denominator)
    ai = [int(Fr(x) * den) for x in a]; bi = int(Fr(b) * den)
    g = 0
    for x in ai + [bi]:
        g = math.gcd(g, x)
    return tuple(x // g for x in ai), bi // g

def cert_H7(core):
    return [(tuple(h["a"][k] - h["a"][7] for k in range(7)), h["b"] - 36 * h["a"][7]) for h in core["inequalities_a_dot_m_le_b"]]

def face_closure(facet_sets):
    faces = set(facet_sets); frontier = set(facet_sets)
    while frontier:
        new = set()
        for g in frontier:
            for f in facet_sets:
                h = g & f
                if h and h not in faces:
                    new.add(h)
        faces |= new; frontier = new
    return faces

def f_vector_from_incidence(points, facet_sets):
    faces = face_closure(facet_sets)
    fv = [0] * 7; bydim = {}
    for F in faces:
        k = affine_rank([points[i] for i in sorted(F)])
        fv[k] += 1; bydim.setdefault(k, set()).add(F)
    return fv, bydim, faces

def edge_test(n, normals, tight):
    """all pairs (u, v) of n points: number of common tight rows, their rank, and the number of third points tight on all of them.
    (u, v) is an edge iff rank == 6 and no third point (in dimension 7)."""
    res = {}
    for u in range(n):
        for v in range(u + 1, n):
            common = tight[u] & tight[v]
            third = sum(1 for w in range(n) if w != u and w != v and common <= tight[w])
            res[(u, v)] = (len(common), rank([normals[j] for j in sorted(common)]) if common else 0, third)
    return res

# ---------------- Normaliz output parsers (strict: return None when the expected text is absent; callers turn None into FAIL)
import re as _re
def nmz_text(tag):
    p = os.path.join(OUT, tag + ".out")
    return open(p).read() if os.path.exists(p) else ""

def nmz_matrix(txt, header_regex):
    """rows of integers following a header line such as '79 vertices of polyhedron:' (count taken from the header)."""
    m = _re.search(r"^(\d+) " + header_regex + r":\s*$", txt, _re.M)
    if not m:
        return None
    n = int(m.group(1)); lines = txt[m.end():].lstrip("\n").splitlines()[:n]
    return [[int(t) for t in l.split()] for l in lines]

def nmz_lattice_points(txt):
    m = _re.search(r"^(\d+) lattice points in polytope", txt, _re.M)
    return int(m.group(1)) if m else None

def nmz_volume(txt):
    m = _re.search(r"^volume \(lattice normalized\) = (\d+)\s*$", txt, _re.M)
    return int(m.group(1)) if m else None

def nmz_fvector(txt):
    m = _re.search(r"^f-vector:\s*\n([\d ]+)\n", txt, _re.M)
    return [int(t) for t in m.group(1).split()] if m else None

def nmz_series(txt):
    """Hilbert/Ehrhart series block: numerator, denominator factors {e: mult}, polynomial coefficients, common denominator."""
    m = _re.search(r"^(?:Hilbert|Ehrhart) series:\s*\n([-\d ]+)\n\s*denominator with (\d+) factors:\s*\n([\d: ]+)\n", txt, _re.M)
    p = _re.search(r"^(?:Hilbert|Ehrhart) polynomial:\s*\n([-\d ]+)\n\s*with common denominator = (\d+)", txt, _re.M)
    if not m or not p:
        return None
    toks = m.group(3).split(); fac = {}
    for i in range(0, len(toks), 2):
        fac[int(toks[i].rstrip(":"))] = int(toks[i + 1])
    return {"numerator": [int(t) for t in m.group(1).split()], "n_factors": int(m.group(2)), "denominator_factors": fac,
            "polynomial": [int(t) for t in p.group(1).split()], "polynomial_common_denominator": int(p.group(2))}

def nmz_group_order(txt, kind):
    m = _re.search(r"^" + kind + r" automorphism group has order (\d+)", txt, _re.M)
    return int(m.group(1)) if m else None
