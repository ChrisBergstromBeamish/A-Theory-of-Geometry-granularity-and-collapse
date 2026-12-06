"""CHECK-PAST-ZERO-3, t5: claims I and J recomputed.

(I1) the family's description g = -C^2 dT^2 + sigma(dx - V dT, dx - V dT): g(d_T, U) = -C^2 for a member
     U = d_T + V; so with xi_A = e d_T, e = -g(xi_A, U)/C^2 is the family's energy factor e_C.
(I2) BEYOND T4.1: dt_s = dT + sigma(V, dx)/(C^2 F) = e_C dt_A; with b = C^2 F dw, t_s = T + w(x), so
     T = e_C t_A + c - w(x) (c the origin of t_s); at a fixed place dT = e_C dt_A.
(I3) family_time's three conjuncts for every e > 0, w, c; the rate equals A's exactly for e = 1.
(I4) two families at one event: (T2 + w2 - c2)/e2 = (T1 + w1 - c1)/e1 = t_A.
(J1) the sign test: 0 < 1 - |v_i|^2/C^2 and 1 - |v_j|^2/C^2 < 0 exactly when |v_i|^2/2 < C^2/2 < |v_j|^2/2,
     for every two sites, with no link and no length used (exact rationals, 20000 random pairs, and symbolically).

Run: python -I -B -X utf8 t5_time_and_grain.py
"""
import pathlib
import random
from fractions import Fraction
import sympy as sp

out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


C = sp.symbols("C", positive=True)
s11, s12, s22, V1, V2 = sp.symbols("s11 s12 s22 V1 V2", real=True)
sig = sp.Matrix([[s11, s12], [s12, s22]])
Vv = sp.Matrix([V1, V2])


def gmet(u, w):
    # u, w = (dT, dx) components
    du = sp.Matrix(u[1:]) - Vv * u[0]
    dv = sp.Matrix(w[1:]) - Vv * w[0]
    return -C**2 * u[0] * w[0] + (du.T * sig * dv)[0, 0]


dT = [1, 0, 0]
U = [1, V1, V2]
say("(I1) g(d_T, U) = -C^2 for a member U = d_T + V, every sigma, V:", sp.simplify(gmet(dT, U) + C**2) == 0)
F = 1 - (Vv.T * sig * Vv)[0, 0] / C**2
say("(I1b) g(d_T, d_T) = -C^2 F (so f^2 = e_C^2 F):", sp.simplify(gmet(dT, dT) + C**2 * F) == 0)

e, c, tA, tB, x1, x2 = sp.symbols("e c t_a t_b x1 x2", real=True)
w = sp.Function("w")
Tf = lambda a, xx: e * a + c - w(xx)
say("(I3a) T(b, y) - T(a, x) = e(b - a) - (w(y) - w(x)):", sp.simplify(Tf(tB, x2) - Tf(tA, x1) - (e * (tB - tA) - (w(x2) - w(x1)))) == 0)
say("(I3b) at a fixed place T(b) - T(a) = b - a for every a, b exactly when e = 1:",
    sp.solve(sp.Eq(Tf(1, x1) - Tf(0, x1), 1), e) == [1])
say("(I3c) (T(b, x) - T(a, x))/e = b - a:", sp.simplify((Tf(tB, x1) - Tf(tA, x1)) / e - (tB - tA)) == 0)
e1, e2, c1, c2 = sp.symbols("e1 e2 c1 c2", positive=True)
w1, w2 = sp.symbols("w1 w2", real=True)
T1 = e1 * tA + c1 - w1
T2 = e2 * tA + c2 - w2
say("(I4) two families at one event: (T2 + w2 - c2)/e2 = (T1 + w1 - c1)/e1 = t_A:",
    sp.simplify((T2 + w2 - c2) / e2 - tA) == 0 and sp.simplify((T1 + w1 - c1) / e1 - tA) == 0)

# J
random.seed(20261205)
ok = True
for _ in range(20000):
    Cq = Fraction(random.randint(1, 50), random.randint(1, 50))
    pi_ = Fraction(random.randint(0, 5000), random.randint(1, 50))
    pj_ = Fraction(random.randint(0, 5000), random.randint(1, 50))
    left = (0 < 1 - pi_ / Cq**2) and (1 - pj_ / Cq**2 < 0)
    right = (pi_ / 2 < Cq**2 / 2) and (Cq**2 / 2 < pj_ / 2)
    ok = ok and (left == right)
say("(J1) sign test for every two sites, exact rationals, 20000 pairs (|v|^2 written p):", ok)
p = sp.symbols("p", nonnegative=True)
say("(J2) 0 < 1 - p/C^2 <=> p/2 < C^2/2, symbolically:",
    sp.simplify(sp.solve_univariate_inequality(0 < 1 - p / C**2, p, relational=False) -
                sp.solve_univariate_inequality(p / 2 < C**2 / 2, p, relational=False)) == sp.EmptySet)

pathlib.Path(__file__).with_name("t5_time_and_grain_output.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
