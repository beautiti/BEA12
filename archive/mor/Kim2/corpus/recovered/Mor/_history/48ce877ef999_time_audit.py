# Time audit of SYS: is the filter (max x <= 37, C <= 7) a single time regime?  Exact counts; chi2 p-values via closed forms.
import openpyxl, warnings, datetime, collections, math
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
def d(v):
    if isinstance(v, datetime.datetime): return v.date()
    return datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
R = sorted(((d(r[1]), int(r[0]), [int(r[k]) for k in range(2, 8)], int(r[8])) for r in rows), key=lambda t: (t[0], t[1]))
ok = lambda x, c: max(x) <= 37 and c <= 7
# regime start = first date after which every record satisfies the filter
last_bad = max(i for i, (dt, _, x, c) in enumerate(R) if not ok(x, c)); t0 = R[last_bad + 1][0]
print("all records: %d, dates %s .. %s" % (len(R), R[0][0], R[-1][0]))
print("last record violating the filter: %s (id %d, max x = %d, C = %d)" % (R[last_bad][0], R[last_bad][1], max(R[last_bad][2]), R[last_bad][3]))
pure = [(dt, x, c) for dt, _, x, c in R[last_bad + 1:]]
pre = [(dt, x, c) for dt, _, x, c in R[:last_bad + 1] if ok(x, c)]
print("SYS = %d = %d contiguous records from %s (pure 37/7 regime) + %d records before it that pass the filter by truncation" % (len(pure) + len(pre), len(pure), t0, len(pre)))
print("pre-regime passing records by era (max x of their game era unknown per record; years):", dict(sorted(collections.Counter(dt.year for dt, _, _ in pre).items())))
C = math.comb
def j_of(x, c): return sum(v < c for v in x)
p = {t: Fr(sum(C(c - 1, t) * C(38 - c, 6 - t) for c in range(1, 8)), 7 * C(37, 6)) for t in range(7)}
def sf(chi, df):                       # chi2 survival function, integer df (closed forms)
    if df % 2 == 0:
        return math.exp(-chi / 2) * sum((chi / 2) ** i / math.factorial(i) for i in range(df // 2))
    s = math.erfc(math.sqrt(chi / 2)); term = math.sqrt(2 * chi / math.pi) * math.exp(-chi / 2)
    for i in range(1, (df + 1) // 2): s += term; term *= chi / (2 * i + 1)
    return s
def gof(name, S):
    n = len(S); o = collections.Counter(j_of(x, c) for _, x, c in S)
    O = [o[0], o[1], o[2], sum(o[t] for t in range(3, 7))]; E = [n * float(p[0]), n * float(p[1]), n * float(p[2]), n * float(sum(p[t] for t in range(3, 7)))]
    chi = sum((a - b) ** 2 / b for a, b in zip(O, E))
    print("%-34s n=%4d  O=%s  E=%s  chi2=%.3f df=3 p=%.4g" % (name, n, O, [round(e, 1) for e in E], chi, sf(chi, 3)))
print("\n(1) goodness of fit of j under H0 (x uniform 6-subset of [37], C uniform [7], independent):")
gof("SYS (as used in V11-V13 / REPORT)", pure + pre); gof("pure regime only", pure); gof("pre-regime filtered records", pre)
print("    note: the pre-regime records come from other draw mechanisms, selected by conditioning on max x <= 37 and C <= 7 (see (1b))")
print("\n(1b) generating mechanism of the pre-regime records, by era (as visible in the data):")
eras = [("1968-01-01", "2004-03-31"), ("2004-04-01", "2008-12-31"), ("2009-01-01", "2011-03-04")]
for a, b in eras:
    a, b = datetime.date.fromisoformat(a), datetime.date.fromisoformat(b)
    E_ = [(dt, x, c) for dt, _, x, c in R if a <= dt <= b]; K_ = [r for r in E_ if ok(r[1], r[2])]
    print("    %s..%s: all n=%d, max x=%d, C range %d..%d, C in x: %d ; passing filter: %d, of them C in x: %d"
          % (a, b, len(E_), max(max(x) for _, x, _ in E_), min(c for *_, c in E_), max(c for *_, c in E_), sum(c in x for _, x, c in E_), len(K_), sum(c in x for _, x, c in K_)))
mean = lambda v: sum(v) / len(v)
print("\n(2) selection effect on the pre-regime records: mean x = %.2f (pure %.2f, H0 %.2f); mean C = %.2f (pure %.2f, H0 4.00)"
      % (mean([v for _, x, _ in pre for v in x]), mean([v for _, x, _ in pure for v in x]), 19.0, mean([c for *_, c in pre]), mean([c for *_, c in pure])))
print("\n(3) time homogeneity of j inside the pure regime (8 consecutive blocks, j pooled 0/1/>=2):")
B = 8; n = len(pure); blocks = [pure[i * n // B:(i + 1) * n // B] for i in range(B)]
tab = [[sum(j_of(x, c) == 0 for _, x, c in b), sum(j_of(x, c) == 1 for _, x, c in b), sum(j_of(x, c) >= 2 for _, x, c in b)] for b in blocks]
rt = [sum(r) for r in tab]; ct = [sum(r[k] for r in tab) for k in range(3)]
chi = sum((tab[i][k] - rt[i] * ct[k] / n) ** 2 / (rt[i] * ct[k] / n) for i in range(B) for k in range(3))
for b, r in zip(blocks, tab): print("    %s .. %s  %s" % (b[0][0], b[-1][0], r))
print("    chi2 homogeneity = %.3f, df = %d, p = %.4g" % (chi, (B - 1) * 2, sf(chi, (B - 1) * 2)))
print("\n(4) serial dependence inside the pure regime (consecutive draws):")
Cs = [c for *_, c in pure]; js = [j_of(x, c) for _, x, c in pure]
def lag1(v):
    m = mean(v); num = sum((a - m) * (b - m) for a, b in zip(v, v[1:])); den = sum((a - m) ** 2 for a in v); r = num / den
    return r, r * math.sqrt(len(v))       # under independence r*sqrt(n) ~ N(0,1) approx
for name, v in (("C", Cs), ("j", js)):
    r, z = lag1(v); print("    lag-1 autocorrelation of %s: r = %.4f, z = %.2f, two-sided p = %.4g" % (name, r, z, math.erfc(abs(z) / math.sqrt(2))))
T = collections.Counter(zip(Cs, Cs[1:])); rs = collections.Counter(Cs[:-1]); cs = collections.Counter(Cs[1:]); m = len(Cs) - 1
chi = sum((T[(a, b)] - rs[a] * cs[b] / m) ** 2 / (rs[a] * cs[b] / m) for a in range(1, 8) for b in range(1, 8))
print("    C_t vs C_{t+1} independence (7x7): chi2 = %.3f, df = 36, p = %.4g" % (chi, sf(chi, 36)))
ov = [len(set(a[1]) & set(b[1])) for a, b in zip(pure, pure[1:])]
eo = {t: C(6, t) * C(31, 6 - t) / C(37, 6) for t in range(7)}; oc = collections.Counter(ov)
O = [oc[0], oc[1], sum(oc[t] for t in range(2, 7))]; E = [m * eo[0], m * eo[1], m * sum(eo[t] for t in range(2, 7))]
chi = sum((a - b) ** 2 / b for a, b in zip(O, E))
print("    overlap |x_t ∩ x_{t+1}| (0/1/>=2): O=%s E=%s chi2=%.3f df=2 p=%.4g" % (O, [round(e, 1) for e in E], chi, sf(chi, 2)))

print("\n(5) data-dependent algebra on the pure regime only:")
def rank_Q(M):
    M = [[Fr(v) for v in r] for r in M]; r = 0
    for col in range(len(M[0])):
        q = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if q is None: continue
        M[r], M[q] = M[q], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
Z = [[x[0] - 1] + [x[i + 1] - x[i] - 1 for i in range(5)] + [37 - x[5]] + [c, 1] for _, x, c in pure]
Rr = [[max(c - v, 0) for v in x] for _, x, c in pure]
def mm(x, c):
    y = sorted(x + [c]); return [y[0] - 1] + [y[t + 1] - y[t] for t in range(6)] + [37 - y[6]]
Mm = [mm(x, c) for _, x, c in pure]
print("    records with r_i > 0:", [sum(r[i] > 0 for r in Rr) for i in range(6)], "; max j =", max(js))
print("    rank[Z] = %d ; rank[Z,r] = %d ; rank[Z,m] = %d" % (rank_Q(Z), rank_Q([a + b for a, b in zip(Z, Rr)]), rank_Q([a + b for a, b in zip(Z, Mm)])))
print("    j distribution (pure):", dict(sorted(collections.Counter(js).items())))
