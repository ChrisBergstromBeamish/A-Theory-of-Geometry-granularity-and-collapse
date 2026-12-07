# CHECK-TURNING-BODY, script 3: does the tilt enter the time-time curvature that law (T) reads? (exact, sympy)
# A description -C^2 (dT - w.dx)^2 + delta with the clock rate f = 1 and flat rulers, and a tilt w with a uniform curl b z.
# If law (T)'s stationary form, (1/4 pi G) int R_00/f dV_h = amount inside, were applied to it, the tilt would enter
# through R_00. Not load bearing: it shows only whether R_00 holds the tilt, and whether it is even in it.
# Run: python -I -B -X utf8 check_turning_ricci.py > check_turning_ricci_output.txt
import sys

import sympy as sp

T, x, y, z = sp.symbols("T x y z", real=True)
b, C = sp.symbols("b C", positive=True)
X = [T, x, y, z]


def ricci_TT(w):
    g = sp.zeros(4, 4)
    g[0, 0] = -C ** 2
    for i in range(3):
        g[0, i + 1] = g[i + 1, 0] = C ** 2 * w[i]
        for j in range(3):
            g[i + 1, j + 1] = (1 if i == j else 0) - C ** 2 * w[i] * w[j]
    gi = sp.simplify(g.inv())
    Gam = [[[sp.simplify(sum(gi[m, l] * (sp.diff(g[l, i], X[j]) + sp.diff(g[l, j], X[i]) - sp.diff(g[i, j], X[l])) for l in range(4)) / 2)
             for j in range(4)] for i in range(4)] for m in range(4)]

    def Ric(i, j):
        s = 0
        for m in range(4):
            s += sp.diff(Gam[m][i][j], X[m]) - sp.diff(Gam[m][i][m], X[j])
            for l in range(4):
                s += Gam[m][m][l] * Gam[l][i][j] - Gam[m][j][l] * Gam[l][i][m]
        return sp.simplify(s)

    return Ric(0, 0)


w_plus = [-b * y / 2, b * x / 2, 0]
w_minus = [b * y / 2, -b * x / 2, 0]
Rp = ricci_TT(w_plus)
Rm = ricci_TT(w_minus)
print("CHECK-TURNING-BODY script 3; sympy", sp.__version__, "; Python", sys.version.split()[0])
print("R_TT with f = 1, flat rulers, tilt of uniform curl b z:", sp.factor(Rp))
print("the same with the tilt reversed:", sp.factor(Rm))
print("[R1 R_TT is not zero although f = 1: the tilt enters the time-time curvature]", sp.simplify(Rp) != 0)
print("[R2 it is even in the tilt (unchanged when the tilt is reversed)]", sp.simplify(Rp - Rm) == 0)
