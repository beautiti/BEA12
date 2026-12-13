from decimal import Decimal, getcontext
def main():
    print("T15 -- entropy / coding (Decimal, 60 digits precision)")
    getcontext().prec = 60
    ln2 = Decimal(2).ln()
    L = lambda n: Decimal(n).ln() / ln2
    q = Decimal('1.' + '0' * 20)
    nD = comb(37, 6); tot = 7 * nD
    a = L(nD); b = L(7); c = L(tot); d = 6 * L(37); e = d + b
    print("C(37,6) =", nD, "; |D| =", tot)
    print("log2 C(37,6)       =", a.quantize(q))
    print("log2 7             =", b.quantize(q))
    print("log2 |D|           =", c.quantize(q))
    print("6*log2 37          =", d.quantize(q))
    print("6*log2 37 + log2 7 =", e.quantize(q))
    print("difference (6log2 37 + log2 7) - log2|D| =", (e - c).quantize(q))
    print("difference 6log2 37 - log2 C(37,6)         =", (d - a).quantize(q))
    print("ratio log2|D| / (6log2 37 + log2 7) =", (c / e).quantize(q))
    print("ratio (6log2 37 + log2 7) / log2|D| =", (e / c).quantize(q))
    print("ratio log2 C(37,6) / (6 log2 37)    =", (a / d).quantize(q))
    print("ratio 6 log2 37 / log2 C(37,6)      =", (d / a).quantize(q))
    print("check: log2|D| - (log2 C(37,6) + log2 7) =", (c - a - b).quantize(q))
    print("log2(6!) (reference value) =", L(720).quantize(q))
