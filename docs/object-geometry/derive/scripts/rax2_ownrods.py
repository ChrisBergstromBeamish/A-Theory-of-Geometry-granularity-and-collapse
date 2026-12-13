"""rax2_ownrods.py -- DERIVE-RULERS-ACROSS, route (b): the exact form on the arrangement's own rods (sympy, exact).

Run: python -I -B -X utf8 rax2_ownrods.py   (writes rax2_ownrods_output.txt beside itself)

Every symbol is general. No number picks a case, except the one rational place in (b4d), which only shows
that a polynomial expression is not identically zero (a witness, not a case). The script carries nothing:
each result is carried by its proof in DERIVE-RULERS-ACROSS.md, section 3.2.

(b1) The family h_A keeps law (T)'s readings vector sqrt(det h) h^-1 df and the force reading, for every rods h,
     every df and every A (re-derived in the frame of h-orthonormal columns P, nine free entries, as
     CHECK-RULERS-GENERAL-RULE crgr2 (K2) does). So f solves law (T) on h_A whenever it solves it on h, and D0-K's
     representation, read on h_A's own kernel, holds for every A: the circle closes identically.
(b2) One point amount on its own rods h = dr^2/f^2 + r^2 dOmega^2, f^2 = 1 - 2m/r (m = G M/C^2): the kernel of
     law (T)'s operator with its pole at the point amount is (1 - f)/(4 pi m); its distance s = 1/(4 pi kernel) is
     r(1 + f)/2; the element's own relation with that s gives Gamma^-2 = 2f - 1, where the point amount's own rods
     give f^2: they differ by (1 - f)^2. The build-up form (an amount d mu added at the centre, lending along its
     line by its own relation with the kernel distance) gives d ln Gamma/d mu = (1 - f)/mu, where the point
     amount's own rods at fixed area radius give G/(C^2 r f^2).
(b3) Law (T)'s left side to the order epsilon^2 in h = 1 + eps Phi1 + eps^2 Phi2, f = 1 + eps f1 + eps^2 f2:
     the readings vector's eps^2 part is grad f2 + ((tr Phi1)/2 - Phi1) grad f1. Phi2 does not enter.
(b4) Two elements a, b with linear part Q = sum_k (2 m_k/r_k) n_k n_k^T (the elements' own lendings in the flat
     grid) and the flat-grid clock f^2 = 1 - tr Q (so f2 = -f1^2/2): the residual of law (T) at the order m_a m_b
     away from both is not zero; one element alone gives zero; in the plane through a across the line it is
     the formula on file (r3_9 (a)) times m_a m_b. By (b3) the same residual holds for every composition whose
     linear part is Q (C1, the limit of C2, every R(Q) of rax1 (a5)): it belongs to the flat-grid clock.
(b5) C1's rods with the clock read on them by law (T) (C1'), outside a thin round shell of radius R and amount
     eps (in m-units): Q = a n n^T + b (1 - n n^T) with a = 2 eps/rho - 2 b, b = 2 eps R^2/(3 rho^3);
     R4's line Y^2 + 2 s g Y/C^2 - 1 with g from law (T): zero at the order eps, not zero at the order eps^2.
     Also: Q is a change of labels away from the isotropic linear form (2m/r) 1 for one element (xi = -m x/r),
     and R4's line holds at the linear order for every round content in the isotropic form, so the potential
     energy's rest-energy equivalent, at its own linear order, meets R4 wherever (round) it sits.
"""
import os
import sympy as sp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rax2_ownrods_output.txt")
lines, results = [], []


def check(label, ok):
    ok = bool(ok)
    results.append(ok)
    lines.append(f"{label}: {ok}")


def zero(e):
    return sp.simplify(sp.together(sp.expand(e))) == 0


def nzero(e):
    return sp.expand(sp.numer(sp.together(e))) == 0


# ---------------- (b1) h_A keeps law (T) ----------------
ps = sp.symbols("p0:9", real=True)
P = sp.Matrix(3, 3, ps)
k = sp.Symbol("k", nonzero=True, real=True)
detP = P.det()
Pinv = P.adjugate() / detP
h = Pinv.T * Pinv
df = Pinv.T * sp.Matrix([0, 0, k])
y = (P * P.T) * df                      # h^-1 df
pa, qa = sp.symbols("pA qA", real=True)
A2 = sp.Matrix([[pa, qa], [qa, (1 + qa**2) / pa]])
D = sp.diag(A2, sp.Matrix([[1]]))
hA = Pinv.T * D * Pinv
check("(b1a) det A = 1 and P^T h_A P = diag(A, 1): det h_A = det h", nzero(A2.det() - 1) and all(nzero(x) for x in (P.T * hA * P - D)))
check("(b1b) h_A (h^-1 df) = df: h_A^-1 df = h^-1 df, so sqrt(det h_A) h_A^-1 df = sqrt(det h) h^-1 df", all(nzero(x) for x in (hA * y - df)))
check("(b1c) df.h_A^-1.df = df.h^-1.df: the force reading g = C^2 |df|/f is kept", nzero((df.T * y)[0] - k**2))

# ---------------- (b2) one point amount on its own rods ----------------
r, m, mu, G, C = sp.symbols("r m mu G C", positive=True)
f = sp.sqrt(1 - 2 * m / r)
u = 1 - f
flux_density = r**2 * f * sp.diff(u, r)          # sqrt(det h) h^rr du/dr without sin(theta)
check("(b2a) L_h(1 - f) = 0 off the pole: r^2 f d(1-f)/dr is constant (= -m)", zero(sp.diff(flux_density, r)) and zero(flux_density + m))
kernel = u / (4 * sp.pi * m)
check("(b2b) the outward flux of -grad(kernel) through every sphere is 1: kernel = (1 - f)/(4 pi m)",
      zero(-4 * sp.pi * r**2 * f * sp.diff(kernel, r) - 1))
s_k = 1 / (4 * sp.pi * kernel)
check("(b2c) the kernel distance is s = m/(1 - f) = r(1 + f)/2", zero(s_k - r * (1 + f) / 2))
Gm2 = 1 - 2 * m / s_k
check("(b2d) the element's own relation with the kernel distance: Gamma^-2 = 1 - 2m/s = 2f - 1", zero(Gm2 - (2 * f - 1)))
check("(b2e) the point amount's own rods: Gamma^-2 = f^2; f^2 - (2f - 1) = (1 - f)^2, nonzero for f < 1",
      zero(f**2 - (2 * f - 1) - (1 - f)**2))
# build-up flow: amount mu at the centre, m = G mu / C^2
fm = sp.sqrt(1 - 2 * G * mu / (C**2 * r))
lend_kernel = (G / C**2) * 4 * sp.pi * ((1 - fm) / (4 * sp.pi * G * mu / C**2))     # d ln Gamma / d mu by the kernel
exact = sp.diff(-sp.log(fm), mu)                                                  # d(-ln f)/d mu at fixed area radius
check("(b2f) the kernel build-up lends (1 - f)/mu per unit amount", zero(lend_kernel - (1 - fm) / mu))
check("(b2g) the point amount's own rods need G/(C^2 r f^2) per unit amount", zero(exact - G / (C**2 * r * fm**2)))
check("(b2h) they are not equal: their difference is not identically zero in (r, mu)", not zero(lend_kernel - exact))

# ---------------- (b3) law (T) to the order eps^2 ----------------
eps = sp.Symbol("epsilon")
F1 = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"P1_{min(i, j)}{max(i, j)}"))
F2 = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"P2_{min(i, j)}{max(i, j)}"))
g1 = sp.Matrix(sp.symbols("a1:4"))   # grad f1
g2 = sp.Matrix(sp.symbols("c1:4"))   # grad f2
hh = sp.eye(3) + eps * F1 + eps**2 * F2
detser = sp.series(hh.det(), eps, 0, 3).removeO()
sqrtdet = sp.series(sp.sqrt(detser), eps, 0, 3).removeO()
hinv = sp.eye(3) - eps * F1 + eps**2 * (F1 * F1 - F2)
J = (sqrtdet * hinv * (eps * g1 + eps**2 * g2)).applyfunc(lambda e: sp.expand(e))
J2 = J.applyfunc(lambda e: e.coeff(eps, 2))
H1 = (F1.trace() / 2) * sp.eye(3) - F1
check("(b3a) the eps^2 part of sqrt(det h) h^-1 grad f is grad f2 + (tr Phi1/2 - Phi1) grad f1",
      all(zero(x) for x in (J2 - (g2 + H1 * g1))))
check("(b3b) no entry of Phi2 enters it", all(not (J2[i].free_symbols & set(F2)) for i in range(3)))
J1 = J.applyfunc(lambda e: e.coeff(eps, 1))
check("(b3c) the eps part is grad f1 (law (T) at the linear order is the flat equation for f1)", all(zero(x) for x in (J1 - g1)))

# ---------------- (b4) two elements, the flat-grid clock ----------------
X, Y, Z, dd = sp.symbols("X Y Z d", real=True)
ma, mb = sp.symbols("m_a m_b", positive=True)
xs = sp.Matrix([X, Y, Z])
ya, yb = sp.Matrix([0, 0, 0]), sp.Matrix([0, 0, dd])
ra = sp.sqrt((xs - ya).dot(xs - ya))
rb = sp.sqrt((xs - yb).dot(xs - yb))
na, nb = (xs - ya) / ra, (xs - yb) / rb
f1 = -ma / ra - mb / rb
Qm = 2 * ma / ra * na * na.T + 2 * mb / rb * nb * nb.T
f2 = -f1**2 / 2
grad = lambda s: sp.Matrix([sp.diff(s, v) for v in (X, Y, Z)])
div = lambda V: sum(sp.diff(V[i], v) for i, v in enumerate((X, Y, Z)))
H1m = (Qm.trace() / 2) * sp.eye(3) - Qm
res = div(grad(f2)) + div(H1m * grad(f1))
check("(b4a) tr Q = -2 f1 (the flat-grid clock is f^2 = 1 - tr Q = 1 + 2 f1)", zero(Qm.trace() + 2 * f1))
res_single = res.subs(mb, 0)
pt = {X: sp.Rational(3, 7), Y: sp.Rational(2, 5), Z: sp.Rational(1, 3), dd: 1}
check("(b4b) one element alone: the residual is zero (checked exactly at a witness place and as an expression)",
      zero(res_single.subs(pt)) and zero(sp.simplify(res_single)))
cross = sp.diff(res, ma, mb)
cross_at = sp.nsimplify(sp.simplify(cross.subs(pt)))
check("(b4c) the residual at the order m_a m_b is not identically zero (an exact witness value is nonzero)", cross_at != 0)
lines.append(f"      witness value of d^2 residual/dm_a dm_b at (3/7, 2/5, 1/3), d = 1: {sp.simplify(cross.subs(pt))}")
pp = sp.Symbol("p", positive=True)
cross_plane = sp.simplify(cross.subs({Z: 0}).subs({X: pp, Y: 0}))
dpos = sp.Symbol("dpos", positive=True)
file_formula = -dpos**2 * (dpos**2 + 4 * pp**2) / (2 * pp**3 * (dpos**2 + pp**2)**sp.Rational(5, 2))
check("(b4d) in the plane through a across the line (Z = 0, distance p from a): the m_a m_b part equals the formula on file "
      "-d^2(d^2 + 4p^2)/(2 p^3 (d^2 + p^2)^(5/2)) (r3_9 (a)), up to one constant factor",
      zero(sp.simplify(cross_plane.subs(dd, dpos) / file_formula) - sp.simplify(cross_plane.subs(dd, dpos) / file_formula).subs({pp: 1, dpos: 1})))
lines.append(f"      the constant factor (m_a m_b part / file formula): {sp.simplify(cross_plane.subs(dd, dpos) / file_formula)}")

# ---------------- (b5) C1' outside a round shell ----------------
rho, R, e_ = sp.symbols("rho R epsilon", positive=True)
uu = sp.Symbol("u", real=True)
Dsh = sp.sqrt(rho**2 + R**2 - 2 * rho * R * uu)
# Q_zz (radial) and Q_xx (across) at x = rho e_z from a shell of amount eps (m-units), surface density eps/(4 pi R^2)
# outside the shell: rho = R + t, t > 0; sqrt((2R + t)^2) = 2R + t for positive R, t
t = sp.Symbol("t", positive=True)


def sqfix(e):
    return e.replace(lambda w: w.is_Pow and w.exp.is_Rational and w.exp.q == 2,
                     lambda w: sp.factor(sp.expand(w.base))**w.exp)


a_int = sqfix(sp.integrate(((rho - R * uu)**2 / Dsh**3).subs(rho, R + t), (uu, -1, 1)))
b_int = sqfix(sp.integrate((R**2 * (1 - uu**2) / Dsh**3).subs(rho, R + t), (uu, -1, 1)))
at = sp.simplify(e_ * a_int)
bt = sp.simplify(e_ / 2 * b_int)
check("(b5a) outside the shell: b = 2 eps R^2/(3 rho^3)", zero(bt - 2 * e_ * R**2 / (3 * (R + t)**3)))
check("(b5b) outside the shell: a + 2b = 2 eps/rho (the trace, the flat clock's 1 - f^2)", zero(at + 2 * bt - 2 * e_ / (R + t)))
b_ = 2 * e_ * R**2 / (3 * rho**3)
a_ = 2 * e_ / rho - 2 * b_
s_ar = rho / sp.sqrt(1 - b_)                         # area radius (h = n n/(1-a) + (1 - n n)/(1-b))
Yv = sp.sqrt(1 - a_) * sp.diff(s_ar, rho)            # ds/dl, dl = d rho / sqrt(1 - a)
fprime = e_ * (1 - b_) / (rho**2 * sp.sqrt(1 - a_))  # law (T) through the sphere: 4 pi rho^2 sqrt(1-a)/(1-b) f' = 4 pi m
fp_ser = sp.expand(sp.series(fprime, e_, 0, 3).removeO())
rr = sp.Symbol("rr", positive=True)
f_ser = 1 - sp.integrate(fp_ser.subs(rho, rr), (rr, rho, sp.oo))
gC2 = sp.sqrt(1 - a_) * fprime / f_ser               # g/C^2 = |df|_h / f
resR4 = Yv**2 + 2 * s_ar * gC2 * Yv - 1
ser = sp.expand(sp.series(resR4, e_, 0, 3).removeO())
c1 = sp.simplify(ser.coeff(e_, 1))
c2 = sp.simplify(ser.coeff(e_, 2))
check("(b5c) R4's line with the clock from law (T) holds at the order eps", zero(c1))
check("(b5d) and fails at the order eps^2 (the coefficient is not identically zero)", not zero(c2))
lines.append(f"      the eps^2 coefficient of R4's residual: {sp.factor(c2)}")
check("(b5e) the eps^2 coefficient is not of the form k/rho (no change of the shell's amount absorbs it)",
      not zero(sp.diff(sp.simplify(c2 * rho), rho)))
# the change of labels and the linear R4 for every round content
x1, x2, x3, mm = sp.symbols("x1 x2 x3 mm", real=True)
xv = sp.Matrix([x1, x2, x3])
rv = sp.sqrt(x1**2 + x2**2 + x3**2)
nv = xv / rv
xi = -mm * xv / rv
Lxi = sp.Matrix(3, 3, lambda i, j: sp.diff(xi[j], xv[i]) + sp.diff(xi[i], xv[j]))
check("(b5f) one element: (2m/r) n n^T - (2m/r) 1 = d_i xi_j + d_j xi_i with xi = -m x/r (a change of labels at the linear order)",
      all(zero(x) for x in (2 * mm / rv * nv * nv.T - 2 * mm / rv * sp.eye(3) - Lxi)))
F1r = sp.Function("f1")(rho)
# isotropic linear rods (1 - 2 f1) 1: area radius rho (1 - f1), own radial step (1 - f1) d rho, g/C^2 = f1' at the linear order
Ylin = sp.diff(rho * (1 - F1r), rho) / (1 - F1r)
resLin = sp.series((Ylin**2 + 2 * rho * (1 - F1r) * sp.diff(F1r, rho) * Ylin - 1).subs(F1r, e_ * sp.Function("w")(rho)).doit(), e_, 0, 2).removeO()
check("(b5g) R4's line at the linear order holds for every round content in the isotropic form (every f1(rho))", zero(resLin))

lines.append("")
lines.append(f"SUMMARY: {sum(results)} of {len(results)} True; all True: {all(results)}")
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
