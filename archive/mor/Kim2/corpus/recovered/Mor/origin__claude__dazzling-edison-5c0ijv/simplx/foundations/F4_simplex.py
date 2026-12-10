"""F4 - IS THE SYSTEM STILL DESCRIBED BY A SIMPLEX AFTER w IS ADDED? (exact integers only)
 Definition: a k-simplex is the convex hull of k+1 affinely independent points; it has exactly k+1 vertices. The number of
 vertices is invariant under affine bijections: a polytope with more than dim+1 vertices is a simplex in NO affine coordinates.
 conv(A x B x ...) = conv(products of vertices), since each point of a factor is a convex combination of its vertices.
 Each product point p is certified a vertex by a linear functional maximal at p and strictly smaller at every other product point.
 Cases: Delta; the w-factor 7*Delta_1 alone; D_nom = Delta x C x {(4,3),(3,4)}; D_phase = Delta x C x Z/7 (one-hot);
        every fibre Delta x {(C, w)}."""
from fractions import Fraction
P = 2147483647
def rank_mod(M, p=P):
    A = [[v % p for v in r] for r in M]; r = 0
    for c in range(len(A[0])):
        piv = next((i for i in range(r, len(A)) if A[i][c]), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]; iv = pow(A[r][c], p - 2, p); A[r] = [v * iv % p for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [(a - f * b) % p for a, b in zip(A[i], A[r])]
        r += 1
    return r
def certify(pts, func):
    ok = 0
    for k, p in pts.items():
        f = func(k); val = lambda q: sum(a * b for a, b in zip(f, q))
        ok += all(val(p) > val(q) for kk, q in pts.items() if kk != k)
    dim = rank_mod([[1] + q for q in pts.values()]) - 1
    return len(pts), ok, dim, ok == dim + 1
V = [[31 if j == i else 0 for j in range(7)] for i in range(7)]
oh = lambda p: [1 if j == p else 0 for j in range(7)]
e = lambda i, n, big: [big if j == i else 0 for j in range(n)]
r = certify({i: V[i] for i in range(7)}, lambda i: e(i, 7, 1))
print(f'Delta: points {r[0]}, certified vertices {r[1]}, dimension {r[2]}, simplex: {r[3]}')
r = certify({a: [a, 7 - a] for a in (0, 7)}, lambda a: [1 if a == 7 else -1, 0])
print(f'7*Delta_1 (week compositions (a,7-a), a=0..7; vertices (0,7),(7,0)): certified vertices {r[1]}, dimension {r[2]}, simplex: {r[3]}')
r = certify({a: [a, 7 - a] for a in (3, 4)}, lambda a: [1 if a == 4 else -1, 0])
print(f'nominal w-factor {{(4,3),(3,4)}}: certified vertices {r[1]}, dimension {r[2]}, simplex (segment): {r[3]}')
Dn = {(i, c, a): V[i] + [c, a, 7 - a] for i in range(7) for c in (1, 7) for a in (3, 4)}
r = certify(Dn, lambda k: e(k[0], 7, 1000) + [1 if k[1] == 7 else -1, 1 if k[2] == 4 else -1, 0])
print(f'D_nom = Delta x C x {{(4,3),(3,4)}}: points {r[0]}, certified vertices {r[1]}, dimension {r[2]}, a {r[2]}-simplex has {r[2] + 1} vertices -> simplex: {r[3]}')
Dp = {(i, c, p): V[i] + [c] + oh(p) for i in range(7) for c in (1, 7) for p in range(7)}
r = certify(Dp, lambda k: e(k[0], 7, 1000) + [1 if k[1] == 7 else -1] + e(k[2], 7, 1000))
print(f'D_phase = Delta x C x Z/7: points {r[0]}, certified vertices {r[1]}, dimension {r[2]}, a {r[2]}-simplex has {r[2] + 1} vertices -> simplex: {r[3]}')
a, b, c, d = Dn[(0, 1, 3)], Dn[(1, 7, 3)], Dn[(0, 7, 3)], Dn[(1, 1, 3)]
print('explicit affine dependency among vertices of D_nom: v(0,1,3) + v(1,7,3) = v(0,7,3) + v(1,1,3):', [x + y for x, y in zip(a, b)] == [x + y for x, y in zip(c, d)])
for cc, aa in ((1, 3), (7, 4)):
    r = certify({i: V[i] + [cc, aa, 7 - aa] for i in range(7)}, lambda i: e(i, 7, 1) + [0, 0, 0])
    print(f'fibre Delta x {{(C={cc}, w-point=({aa},{7 - aa}))}}: certified vertices {r[1]}, dimension {r[2]}, simplex: {r[3]}')
print('ANSWER: Delta is a 6-simplex and the w-factor is a 1-simplex (lattice segment 7*Delta_1); their product with the chain C')
print('        is NOT a simplex (vertices > dim + 1). The simplex describes the S-component and every fibre, not the base space.')
