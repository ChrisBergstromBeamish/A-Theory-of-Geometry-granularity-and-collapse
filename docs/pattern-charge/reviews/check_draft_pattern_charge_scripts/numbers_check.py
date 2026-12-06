"""CHECK-DRAFT-PATTERN-CHARGE: the draft's numbers, recomputed in exact arithmetic.

Square roots are carried symbolically (a*sqrt(17) with a rational) and shown with
50 significant digits by decimal; everything else is fractions.Fraction.

    python -I -B -X utf8 numbers_check.py
"""
from decimal import Decimal, getcontext
from fractions import Fraction as F

getcontext().prec = 50


def show(x):
    return str(Decimal(x.numerator) / Decimal(x.denominator))


# thirdRows / a4: the top window and extra227
c, stat, syst = F(64, 100), F(2, 100), F(8, 100)
lo, hi = c - syst, c + syst
print("top window [0.64-0.08, 0.64+0.08] =", lo, hi, "; 2/3 inside:", lo <= F(2, 3) <= hi)
var = stat ** 2 + syst ** 2                      # 17/2500
print("stat^2 + syst^2 =", var, "= 17/2500:", var == F(17, 2500), "-> width sqrt(17)/50")
w = Decimal(17).sqrt() / 50
print("sqrt(17)/50 =", w, "; the rounded 0.08246 differs by", w - Decimal("0.08246"))
r = F(2, 3) - c                                  # 2/75
print("|0.64 - 2/3| =", r)
print("residual with the quadrature width = (2/75)/(sqrt(17)/50) = 4/(3 sqrt 17) =",
      Decimal(4) / (3 * Decimal(17).sqrt()))
print("residual with the printed 0.08 =", r / syst)

# neutrals
baumann_c, baumann_s = F(-4, 10) * F(1, 10**21), F(11, 10) * F(1, 10**21)
print("Baumann 1988 (-0.4 +- 1.1)E-21: 68% interval", baumann_c - baumann_s, baumann_c + baumann_s,
      "; |q| <= ", abs(baumann_c) + baumann_s, "= 15/10^22:", abs(baumann_c) + baumann_s == F(15, 10**22))
s017 = (F(-2, 10**22) - F(8, 10**22), F(-2, 10**22) + F(8, 10**22))
print("S017Q (-2 +- 8)E-22 band:", s017, "= census (-1/10^21, 3/(5*10^21)):",
      s017 == (F(-1, 10**21), F(3, 5 * 10**21)))
for name, u in (("S000Q photon", F(1, 10**46)), ("S066CHR neutrino", F(4, 10**35)),
                ("Baumann closed", F(15, 10**22))):
    print(f"{name}: u = {u}; 0 < u <= 1: {0 < u <= 1}")

# precisionPairs
for node, u, gen in (("S003DQ", F(4, 10**8), F(1, 25000000)), ("S016DQ", F(1, 10**21), F(1, 10**21)),
                     ("S016DQ2", F(7, 10**10), F(7, 10**10))):
    print(f"{node}: draft u {u}, generated bound {gen}, equal: {u == gen}, u <= 1: {u <= 1}")
# S004MEC is a ratio: q(mu+)/q(e-) + 1 in [-1.0E-9, 3.2E-9]; with q(e-) = -1 step (IMPORT) this
# fixes m(mu+) + m(e-) = 0 as well: |(m_mu + m_e)/m_e| <= 3.2E-9 with |m_e| = 1.
lo4, hi4 = F(11, 10) * F(1, 10**9) - F(21, 10) * F(1, 10**9), F(11, 10) * F(1, 10**9) + F(21, 10) * F(1, 10**9)
print("S004MEC window", lo4, hi4, "= generated (-1/10^9, 1/312500000):", (lo4, hi4) == (F(-1, 10**9), F(1, 312500000)))

# separateTests: the library's three residuals
for a, b in ((F(4, 10), F(11, 10)), (F(11, 10), F(21, 10))):
    print("residual", a, "/", b, "=", a / b, "=", show(a / b))
print("15/22 =", show(F(15, 22)))

# a1 coverage count
print("a1 coverage: 3 editions x (1196 + 6) + 665 =", 3 * (1196 + 6) + 665, "(reply 4,271)")
print("basis sums: ed2-5", 8 + 247 + 25 + 901 + 2 + 12, "; ed1", 2 + 0 + 25 + 1154 + 2 + 12, "(1195 each)")
