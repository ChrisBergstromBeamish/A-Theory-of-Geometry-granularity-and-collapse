"""hpm2_every_observer.py -- DERIVE-HP-MOTION, HPM-4: no curvature in empty regions for every observer, at a moment of
motion, on the class of DERIVE-ACTION-AT-ONCE-RULERS AAR-3 (the same construction as hpm1_readings.py).

Run: python -I -B -X utf8 hpm2_every_observer.py   (writes hpm2_every_observer_output.txt beside itself)
Sympy, exact. The script carries nothing: each statement is carried by its argument in DERIVE-HP-MOTION.md.

(E1) With Phi free (al, be), rods zeta, tilt b, b', b'', D (five constants): all of R_mu nu zero away from the part at
     degrees 1 and 2 in v (R_ti degree 1, R_tt degree 2, R_ij degree 2), D's degree-4 condition left out: solutions
     exist, each with D != 0.
(E2) With D = 0 (the degree-4 condition R_ij = 1/2 (v.grad)^2 (m D_ij/r) = 0 kept), Phi free: no solution.
(E3) With A3.4's balance (al = 1 - zeta, be = zeta) and D = 0: no solution; R_ij at degree 2 alone has none.
(E4) The term joining the time and a place is linear in the velocity under A3.4 with P15: the two entries of a pair,
     f(z, v).w and f(-z, w).v, are one function only if f is linear in v (checked on a cubic trial term).
"""
import os
import sympy as sp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hpm2_every_observer_output.txt")
lines, res = [], []


def check(label, ok):
    ok = bool(ok)
    res.append(ok)
    lines.append(f"{label}: {ok}")


t = sp.Symbol("t", real=True)
X = sp.symbols("x1:4", real=True)
co = (t,) + X
m, zt, al, be, b, bp, bpp = sp.symbols("m zeta alpha beta_Phi b bprime bsecond", real=True)
d1, d2, d3, d4, d6 = sp.symbols("d1 d2 d3 d4 d6", real=True)
DS = [d1, d2, d3, d4, d6]
V = sp.Symbol("V", positive=True)
v = sp.Matrix([0, 0, V])
xv = sp.Matrix(X)
zz = xv - v * t
r = sp.sqrt((zz.T * zz)[0])
n = zz / r
nv = (n.T * v)[0]
vv = V**2
I3 = sp.eye(3)
Phi = 1 + al * vv + be * nv**2
F = -m * Phi / r
beta = (m / r) * (b * v + bp * nv * n + bpp * v.cross(n))
H0 = 2 * ((1 - zt) * I3 + zt * n * n.T)
Dm = d1 * vv * I3 + d2 * v * v.T + d3 * nv * (n * v.T + v * n.T) + d4 * (nv**2 * I3 + vv * n * n.T) + d6 * nv**2 * n * n.T
k = (m / r) * (H0 + Dm)
h = sp.zeros(4, 4)
h[0, 0] = -2 * F
for i in range(3):
    h[0, i + 1] = h[i + 1, 0] = beta[i]
    for j in range(3):
        h[i + 1, j + 1] = k[i, j]
eta_inv = sp.diag(-1, 1, 1, 1)


def Gam(a, b_, c_):
    return sp.Rational(1, 2) * eta_inv[a, a] * (sp.diff(h[a, c_], co[b_]) + sp.diff(h[a, b_], co[c_]) - sp.diff(h[b_, c_], co[a]))


G = [[[Gam(a, b_, c_) for c_ in range(4)] for b_ in range(4)] for a in range(4)]
Gtr = [sum(G[a][a][b_] for a in range(4)) for b_ in range(4)]
at0 = {t: 0}


def ricci(b_, d_):
    return sum(sp.diff(G[a][b_][d_], co[a]) for a in range(4)) - sp.diff(Gtr[b_], co[d_])


s = sp.Symbol("s", real=True)


def deg(expr, p):
    return sp.expand(expr.subs(V, s * V)).coeff(s, p)


PTS = [(1, 2, 2), (2, 3, 6), (1, 4, 8), (4, 4, 7), (2, 6, 9), (6, 6, 7), (3, 4, 12), (2, 10, 11), (6, 2, 9), (8, 4, 1),
       (12, 4, 3), (2, 1, 2), (6, 3, 2), (8, 1, 4), (9, 6, 2), (-1, 2, 2), (2, -3, 6), (4, 7, -4)]


def at_points(expr):
    e0 = expr.subs(at0)
    return [sp.nsimplify(sp.simplify(e0.subs({X[0]: p[0], X[1]: p[1], X[2]: p[2]}))) for p in PTS]


Rtt = ricci(0, 0)
Rti = [ricci(0, i + 1) for i in range(3)]
Rij = [ricci(i + 1, j + 1) for i in range(3) for j in range(i, 3)]

base = []
for i in range(3):
    base += at_points(deg(Rti[i], 1))
base += at_points(deg(Rtt, 2))
eq_ij2 = []
for e in Rij:
    eq_ij2 += at_points(deg(e, 2))
unk = [al, be, zt, b, bp, bpp] + DS

# (E1) Phi free, D free, degree-4 condition left out
s1 = sp.solve(base + eq_ij2, unk, dict=True)
lines.append(f"  [(E1) Phi free, D free (no degree-4 condition): {s1}]")
check("(E1) solutions exist with Phi free and D free when the degree-4 condition is left out", len(s1) > 0)
# (E2) D = 0
NOD = {dd: 0 for dd in DS}
s2 = sp.solve([sp.nsimplify(e.subs(NOD)) for e in base + eq_ij2], [al, be, zt, b, bp, bpp], dict=True)
lines.append(f"  [(E2) Phi free, D = 0: {s2}]")
check("(E2) with D = 0 (the degree-4 condition) and Phi free (A3.4's balance not used): no solution", s2 == [])
# (E3) with A3.4
A34 = {al: 1 - zt, be: zt}
s3 = sp.solve([sp.nsimplify(e.subs(A34)) for e in base + eq_ij2], [zt, b, bp, bpp] + DS, dict=True)
lines.append(f"  [(E3) A3.4, D free (degree-4 condition left out): {s3}]")
s3b = sp.solve([sp.nsimplify(e.subs(A34).subs(NOD)) for e in base + eq_ij2], [zt, b, bp, bpp], dict=True)
check(f"(E3) A3.4 and D = 0: no solution ({s3b})", s3b == [])
eq_ij2_only = [sp.nsimplify(e.subs(A34).subs(NOD)) for e in eq_ij2]
check("(E3) A3.4 and D = 0: R_ij = 0 at degree 2 alone has no solution",
      sp.solve(eq_ij2_only, [zt, b, bp, bpp], dict=True) == [])
eq4 = []
for e in Rij:
    eq4 += at_points(deg(e, 4))
check("(E3) R_ij = 0 at degree 4 forces D = 0 (for every Phi, zeta, b, b', b'')",
      sp.solve(eq4, DS, dict=True) == [{dd: 0 for dd in DS}])

# (E4) a cubic trial term in the entry: f(z, v).w = c |v|^2 (v.w) against f(-z, w).v = c |w|^2 (v.w)
cc = sp.Symbol("c", real=True)
vs = sp.symbols("v1:4", real=True)
ws = sp.symbols("w1:4", real=True)
vw = sum(vs[i] * ws[i] for i in range(3))
e_a = cc * sum(x**2 for x in vs) * vw
e_p = cc * sum(x**2 for x in ws) * vw
check("(E4) a term of degree three in v gives two entries that are not one function unless its constant is zero",
      sp.solve(sp.Poly(sp.expand(e_a - e_p), *vs, *ws).coeffs(), cc, dict=True) == [{cc: 0}])

lines.append("")
lines.append(f"SUMMARY: {sum(res)} of {len(res)} True; all True: {all(res)}")
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
