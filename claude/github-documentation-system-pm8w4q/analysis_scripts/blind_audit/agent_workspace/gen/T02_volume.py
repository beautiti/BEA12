from fractions import Fraction
from decimal import Decimal, getcontext
def main():
    print("T02 -- Vol = 31^6 / 6!")
    a = 31 ** 6; b = math.factorial(6)
    print("31^6 =", a)
    print("6! =", b)
    f = Fraction(a, b)
    print("exact fraction (reduced) =", f"{f.numerator}/{f.denominator}")
    getcontext().prec = 50
    d = Decimal(a) / Decimal(b)
    print("decimal (12 places) =", format(d.quantize(Decimal('1.000000000000')), 'f'))
