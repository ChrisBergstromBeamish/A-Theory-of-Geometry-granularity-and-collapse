"""CHECK-PAST-ZERO-1, script c4: stationary_source, and a member of Through (the GAP is not empty).

(a) stationary_source: sigma, V not depending on T, so L(B) := C^2 * integral_B div((J/2)Q) does not
    depend on T; L(B) = 4 pi G N_t(B) and L(B) = 4 pi G N_u(B) give N_t(B) = N_u(B) when G != 0.
(b) A member of Through, three labels, written out: sigma = identity (J = 1), V = C (1 + x1) e1,
    U = {-1 < x1 < 0}, z = 0, D = all places. Then F = 1 - (1 + x1)^2: F(0) = 0, F < 0 for 0 < x1 < 2,
    F > 0 on U; iota_V db = 0; Q = dF (sigma = 1); div((J/2)Q) = -1; so familyTotals holds at every
    moment with N_t(B) = -C^2 vol(B)/(4 pi G), the same at every t (as stationary_source requires).
    It is data chosen to meet the statement; it is not offered as physics (no source is claimed).
(c) In that member F db = dF ^ b holds on all of D (both are zero), and at Z b is along dF.
Run: python -I -B -X utf8 c4_stationary_and_through.py
"""
import sympy as sp

results = []


def rec(name, ok):
    results.append((name, bool(ok)))
    print(f"{name}: {bool(ok)}")


C, G = sp.symbols("C G", positive=True)
t, u = sp.symbols("t u", real=True)
L = sp.symbols("L_B")
Nt, Nu = sp.symbols("N_t N_u")
sol = sp.solve([sp.Eq(L, 4 * sp.pi * G * Nt), sp.Eq(L, 4 * sp.pi * G * Nu)], [Nt, Nu], dict=True)[0]
rec("(a) stationary_source: N_t(B) = N_u(B)", sp.simplify(sol[Nt] - sol[Nu]) == 0)

x1, x2, x3 = sp.symbols("x1 x2 x3", real=True)
X3 = [x1, x2, x3]
S = sp.eye(3)
V = sp.Matrix([C * (1 + x1), 0, 0])
b = S * V
F = sp.expand(1 - (V.T * S * V)[0] / C**2)
rec("(b1) F = 1 - (1 + x1)^2", sp.simplify(F - (1 - (1 + x1)**2)) == 0)
rec("(b2) F(0) = 0, F(1/2) < 0, F(-1/2) > 0", F.subs(x1, 0) == 0 and F.subs(x1, sp.Rational(1, 2)) < 0
    and F.subs(x1, -sp.Rational(1, 2)) > 0)
rec("(b3) F > 0 on U = {-1 < x1 < 0}", sp.solve_univariate_inequality(F > 0, x1, relational=False)
    .contains(-sp.Rational(1, 3)) and sp.Interval.open(-1, 0).is_subset(sp.solve_univariate_inequality(F > 0, x1, relational=False)))
rec("(b4) F < 0 for 0 < x1 < 2 (points of the negative side arbitrarily near z = 0)",
    sp.Interval.open(0, 2).is_subset(sp.solve_univariate_inequality(F < 0, x1, relational=False)))
Db = [[sp.diff(b[j], X3[i]) for j in range(3)] for i in range(3)]
iotaV = sp.Matrix([sum(V[i] * (Db[i][j] - Db[j][i]) for i in range(3)) for j in range(3)])
rec("(b5) iota_V db = 0", iotaV == sp.zeros(3, 1))
dF = sp.Matrix([sp.diff(F, q) for q in X3])
Q = S.inv() * (dF - iotaV / C**2)
J = sp.sqrt(S.det())
Y = (J / 2) * Q
divY = sp.simplify(sum(sp.diff(Y[i], X3[i]) for i in range(3)))
rec("(b6) div((J/2)Q) = -1 at every place", divY == -1)
vol = sp.symbols("vol_B", positive=True)
NB = -C**2 * vol / (4 * sp.pi * G)
rec("(b7) C^2 * integral_B div = 4 pi G N(B) with N(B) = -C^2 vol(B)/(4 pi G), the same at every t",
    sp.simplify(C**2 * divY * vol - 4 * sp.pi * G * NB) == 0)
# (c)
Fdb = [[F * (Db[i][j] - Db[j][i]) for j in range(3)] for i in range(3)]
dFb = [[dF[i] * b[j] - dF[j] * b[i] for j in range(3)] for i in range(3)]
rec("(c1) F db = dF ^ b on all of D (both zero)", all(sp.simplify(Fdb[i][j] - dFb[i][j]) == 0
                                                    for i in range(3) for j in range(3)))
rec("(c2) at z: b = (C, 0, 0) is along dF = (-2, 0, 0)",
    sp.Matrix(b).subs(x1, 0).cross(dF.subs(x1, 0)) == sp.zeros(3, 1))
print("SUMMARY all True:", all(r for _, r in results))
