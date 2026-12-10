# fragment supplied by the owner: section E of the space-identity script, extended to the 2,505 records (original lines 118-139).
# Not runnable on its own: relies on N, K, C, out, m_of, in_S_m and itertools defined earlier in the full script.
# ---------- E. the 2,505 records ----------
import openpyxl
rows = [r for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:] if r[2] is not None]
SYS = [([int(r[q]) for q in range(2, 8)], int(r[8])) for r in rows if max(int(r[q]) for q in range(2, 8)) <= N and int(r[8]) <= K]
out("E1", len(rows) == 4558 and len(SYS) == 2505, "rows in file: %d ; rows with max(x) <= 37 and C <= 7 (the population studied): %d" % (len(rows), len(SYS)))
out("E2", all(all(x[q] < x[q + 1] for q in range(5)) for x, _ in SYS), "x strictly increasing in every selected row")
Ms = [m_of(tuple(sorted(x + [c]))) for x, c in SYS]
out("E3", all(in_S_m(m) for m in Ms), "all 2,505 records lie in S")
out("E4", len(set(Ms)) == 2505, "distinct m among records: %d" % len(set(Ms)))
out("E5", sum(c in x for x, c in SYS) == 405, "records with C in x (m on a facet m_k=0, 1<=k<=6): %d" % sum(c in x for x, c in SYS))
out("E6", sum(0 in m for m in Ms) == 1211, "records with at least one zero coordinate in m: %d" % sum(0 in m for m in Ms))
viol = 0
for a, b in itertools.combinations(range(len(SYS)), 2):
    (x, c), (u, d) = SYS[a], SYS[b]
    din = sum(abs(p - q) for p, q in zip(x, u)) + abs(c - d)
    dout = sum(abs(p - q) for p, q in zip(sorted(x + [c]), sorted(u + [d])))
    viol += dout > din
out("E7", viol == 0, "L1(y,y') <= L1(x,x') + |C-C'| on all %d record pairs (Theorem 7 instance)" % C(2505, 2))
# non-affinity witness (Theorem 5): three equally spaced collinear inputs, outputs not equally spaced
x = [2, 27, 28, 32, 35, 36]; mm = [m_of(tuple(sorted(x + [c]))) for c in (1, 2, 3)]
d1 = [b - a for a, b in zip(mm[0], mm[1])]; d2 = [b - a for a, b in zip(mm[1], mm[2])]
out("E8", d1 != d2, "witness: m(C=2)-m(C=1) = %s != m(C=3)-m(C=2) = %s" % (d1, d2))
