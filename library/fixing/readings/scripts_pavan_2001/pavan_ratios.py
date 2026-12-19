"""CH2/LH2 ratios of the printed pi+ p values, Pavan et al. 2001, at the energies where
both targets were measured at the same c.m. angles. Exact rational arithmetic; the display
is 25 significant digits. Values typed from Tables III, V, VI, VII of the TeX source
(they match the CSV and the PDF text layer, checked separately).
Usage: python -I -B -X utf8 pavan_ratios.py
"""
from fractions import Fraction as F
from decimal import Decimal, getcontext

getcontext().prec = 60

def dec(fr, sig=25):
    d = Decimal(fr.numerator) / Decimal(fr.denominator)
    return format(d, "." + str(sig) + "g")

sets = {
    "141.15 MeV, Table III (LH2 two-arm 72.9-160.7 vs 2 mm CH2)": [
        ("72.9", "7.22", "0.10", "7.19", "0.11"),
        ("89.1", "6.69", "0.08", "6.69", "0.11"),
        ("109.2", "9.37", "0.11", "9.31", "0.14"),
        ("127.6", "14.59", "0.15", "14.53", "0.19"),
        ("144.6", "19.71", "0.19", "19.50", "0.24"),
        ("160.7", "23.26", "0.23", "23.87", "0.28"),
    ],
    "168.8 MeV, Table V (LH2 two-arm 73.9-161.0 vs 2 mm CH2)": [
        ("73.9", "10.19", "0.12", "10.13", "0.15"),
        ("90.2", "8.46", "0.08", "8.57", "0.14"),
        ("110.1", "11.15", "0.10", "11.21", "0.18"),
        ("128.4", "17.26", "0.14", "17.78", "0.25"),
        ("145.2", "23.90", "0.19", "23.83", "0.32"),
        ("161.0", "28.82", "0.23", "28.93", "0.37"),
    ],
    "193.15 MeV, Table VI (LH2 two-arm vs 2 mm CH2)": [
        ("74.8", "10.03", "0.12", "10.36", "0.14"),
        ("91.0", "7.52", "0.09", "7.91", "0.13"),
        ("110.9", "9.29", "0.11", "9.86", "0.15"),
        ("129.0", "14.82", "0.16", "15.51", "0.22"),
        ("145.7", "20.43", "0.21", "21.73", "0.28"),
        ("161.3", "25.04", "0.25", "26.15", "0.33"),
    ],
    "218.1 MeV, Table VII (LH2 two-arm 69.9-154.0 vs 3.2 mm CH2)": [
        ("69.9", "9.49", "0.13", "9.61", "0.12"),
        ("81.2", "6.78", "0.10", "6.886", "0.095"),
        ("102.1", "5.60", "0.08", "5.621", "0.090"),
        ("121.0", "8.62", "0.11", "8.40", "0.13"),
        ("138.1", "12.86", "0.16", "12.87", "0.18"),
        ("154.0", "16.98", "0.20", "16.81", "0.22"),
    ],
}

for name, rows in sets.items():
    print(name)
    rs = []
    for ang, l, le, c, ce in rows:
        r = F(c) / F(l)
        rs.append(r)
        # difference in units of the two angle-dependent uncertainties in quadrature
        diff = F(c) - F(l)
        var = F(le) ** 2 + F(ce) ** 2
        z = Decimal(diff.numerator) / Decimal(diff.denominator) / (Decimal(var.numerator) / Decimal(var.denominator)).sqrt()
        print("  ", ang, "CH2/LH2 =", c, "/", l, "=", dec(r), " (CH2-LH2)/sqrt(dL^2+dC^2) =", format(z, ".25g"))
    print("   min", dec(min(rs)), "max", dec(max(rs)))

print("Point uncertainty / value, in percent, Table VI pi+ p (193.15 MeV)")
pc = []
for ang, l, le, c, ce in sets["193.15 MeV, Table VI (LH2 two-arm vs 2 mm CH2)"]:
    a = F(le) / F(l) * 100
    b = F(ce) / F(c) * 100
    pc += [a, b]
    print("  ", ang, "LH2", le, "/", l, "=", dec(a), "%   CH2", ce, "/", c, "=", dec(b), "%")
print("   min", dec(min(pc)), "% max", dec(max(pc)), "%")
