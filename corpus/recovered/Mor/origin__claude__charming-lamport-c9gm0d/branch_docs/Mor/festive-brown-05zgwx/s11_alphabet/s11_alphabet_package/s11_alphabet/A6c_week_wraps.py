# A6c: explains the 16 degree-3 relations of A6/A3. k = (phi + h+ - phi+)/7 is the number of week wraps of a step.
# If k is in {0,1} except on r pairs, then k(k-1) * l (l linear in the 18 variables, vanishing on those r pairs)
# vanishes on the whole graph: 19 - r independent relations of degree 3.
import openpyxl, datetime, warnings, collections
warnings.filterwarnings("ignore")
def dt(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
R = sorted(dt(r[1]) for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:])
i0 = R.index(datetime.date(2011, 3, 5)); D0 = R[i0 - 1]
d = [(r - D0).days for r in R[i0:]]; phi = [v % 7 for v in d]; h = [d[0]] + [d[i] - d[i - 1] for i in range(1, len(d))]
k = collections.Counter(); rare = []
for t in range(len(d) - 1):
    assert (phi[t] + h[t + 1] - phi[t + 1]) % 7 == 0
    kk = (phi[t] + h[t + 1] - phi[t + 1]) // 7; k[kk] += 1
    if kk not in (0, 1): rare.append((str(R[i0 + t + 1]), h[t + 1], kk))
print("k values on the graph:", dict(sorted(k.items())))
print("pairs with k not in {0,1}:", rare, "; r =", len(rare))
print("predicted degree-3 relations: 19 - r =", 19 - len(rare), "(A6 found 16) ; clock variables only: 5 - r =", 5 - len(rare), "(A6b found 2)")
print("-> all 16 relations are the clock identity phi+ = phi + h+ - 7k, not laws on s or C")
