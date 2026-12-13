"""aar3_rods_A.py -- DERIVE-ACTION-AT-ONCE-RULERS, sections 4 to 6: what A3.4 gives for A, the tests, and the worked
example (sympy exact; mpmath at 60 working digits for the printed values, 50 significant digits shown).

Run: python -I -B -X utf8 aar3_rods_A.py   (writes aar3_rods_A_output.txt beside itself)

The script carries nothing: each statement is carried by its proof in DERIVE-ACTION-AT-ONCE-RULERS.md.

(C1) R4's rods outside a round amount on a grid round about it, with area radius s = R + (1 - c) m at the order of m:
     h = 1 + (2m/R)[(1 - c) 1 + c n n] at that order (c = 0: the grid on which they are e^phi times 1 at that order).
(C2) S at every place a part reaches with every velocity: d_i h(w,w) the same for every w of one h-length gives
     d_i h = c_i h, c_i = (1/3) d_i ln det h, h = e^phi H0 (recomputed; CHECK-RULERS-ACROSS crax2 (M3), (M4)).
(C3) For h = e^phi 1: the across part of the Hessian of f on h is the flat one plus a multiple of the flat rods across;
     the trace-free part across is the flat one; |df|_h = e^{-phi/2}|grad f|; so the shear (as a form) is e^{phi/2} times
     the flat shear of the clock surface on the grid, and the unimodular class across is the flat grid's.
(C4) The rods' part linear in the amounts on the grid of the sum: (1 - c) tr(Q) 1 + c Q, Q = sum_k (2 m_k / r_k) n_k n_k.
     Inside an empty round shell Q is a multiple of 1 at every place (mean of n n/|x - y| over the sphere = 1/(3 R0)).
(C5) The worked example (not load bearing): two equal point amounts at z = +D and z = -D. The derivative at zero amount,
     in m/D, of the ratio of the own lengths across the force per grid length, the meridian direction across against the
     azimuth: (c/2)(Q(e_m, e_m) - Q(e_az, e_az)) D/m, at (rho, z) = (D, 0) and (D, D/2); printed for c = 3/4.
"""
import os
import sympy as sp
import mpmath as mp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "aar3_rods_A_output.txt")
lines, results = [], []


def check(label, ok):
    ok = bool(ok)
    results.append(ok)
    lines.append(f"{label}: {ok}")


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


# (C1) R4 on a round grid: h = (ds/dR)^2/Y^2 dR^2 + s^2 dOmega^2, s = R + (1 - c) m, Y^2 = 1 - 2m/s
m, c, R = sp.symbols("m c R", positive=True)
eps = sp.Symbol("epsilon")
s = R + (1 - c) * eps * m
Y2 = 1 - 2 * eps * m / s
hrr = sp.diff(s, R)**2 / Y2            # radial coefficient per grid step
htt = s**2 / R**2                      # tangential coefficient per grid step (R^2 dOmega^2 is the flat one)
hrr1 = sp.diff(sp.series(hrr, eps, 0, 2).removeO(), eps)
htt1 = sp.diff(sp.series(htt, eps, 0, 2).removeO(), eps)
check("(C1) radial coefficient of m: 2/R (every c)", zero(hrr1 - 2 * m / R))
check("(C1) tangential coefficient of m: 2(1 - c)/R; so h1 = (2m/R)[(1 - c) 1 + c n n]", zero(htt1 - 2 * (1 - c) * m / R))
check("(C1) radial minus tangential = 2 c m/R: isotropic at that order exactly when c = 0", zero(hrr1 - htt1 - 2 * c * m / R))

# (C2) S gives conformal flatness (polarization, integrability)
Bs = sp.Matrix(3, 3, lambda j, k: sp.Symbol(f"B{min(j,k)}{max(j,k)}"))
cs = sp.Symbol("cs")
tests = [sp.Matrix(u) for u in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, 0, 1], [0, 1, 1])]
solS = sp.solve([(u.T * Bs * u)[0] - cs * (u.T * u)[0] for u in tests], list(Bs.free_symbols), dict=True)
check("(C2) a symmetric form with one value on every vector of one length is cs times the rods",
      len(solS) == 1 and all(zero((Bs.subs(solS[0]) - cs * sp.eye(3))[i, j]) for i in range(3) for j in range(3)))
Hm = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"H{min(i,j)}{max(i,j)}"))
cv = sp.Matrix(sp.symbols("c1:4"))
check("(C2) d_i h = c_i h gives tr(h^-1 d_i h) = 3 c_i: c is the gradient of (1/3) ln det h",
      all(zero((Hm.inv() * (cv[i] * Hm)).trace() - 3 * cv[i]) for i in range(3)))

# (C3) conformal factor: jets at a point (the origin); grad f along the first axis
x = sp.symbols("x1:4", real=True)
g0 = sp.Symbol("g0", positive=True)
fh = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"F{min(i,j)}{max(i,j)}"))
p1 = sp.Matrix(sp.symbols("p1:4", real=True))      # grad phi at the point
phi0 = sp.Symbol("phi0", real=True)
f_jet = g0 * x[0] + sum(fh[i, j] * x[i] * x[j] for i in range(3) for j in range(3)) / 2
phi_jet = phi0 + sum(p1[i] * x[i] for i in range(3))
h = sp.exp(phi_jet) * sp.eye(3)
hinv = h.inv()
Gam = [[[sp.Rational(1, 2) * sum(hinv[k, l] * (sp.diff(h[l, i], x[j]) + sp.diff(h[l, j], x[i]) - sp.diff(h[i, j], x[l]))
                                  for l in range(3)) for j in range(3)] for i in range(3)] for k in range(3)]
at = {x[0]: 0, x[1]: 0, x[2]: 0}
Hess_h = sp.Matrix(3, 3, lambda i, j: (sp.diff(f_jet, x[i], x[j]) - sum(Gam[k][i][j] * sp.diff(f_jet, x[k]) for k in range(3))).subs(at))
Hess_flat = sp.Matrix(3, 3, lambda i, j: sp.diff(f_jet, x[i], x[j]).subs(at))
acr = [1, 2]                                         # the directions across the force (grad f along the first axis)
Bh = sp.Matrix(2, 2, lambda a, b_: Hess_h[acr[a], acr[b_]])
Bd = sp.Matrix(2, 2, lambda a, b_: Hess_flat[acr[a], acr[b_]])
diffB = sp.simplify(Bh - Bd)
check("(C3) across the force, Hess_h f = flat Hessian + (1/2)(grad phi . grad f) times the flat rods across",
      zero(diffB[0, 1]) and zero(diffB[0, 0] - diffB[1, 1]) and zero(diffB[0, 0] - p1[0] * g0 / 2))
tf = lambda B: B - (B.trace() / 2) * sp.eye(2)
check("(C3) the trace-free part across is the flat one (the rods across are e^phi times the flat ones there)",
      all(zero(x_) for x_ in (tf(Bh) - tf(Bd))))
dfh = sp.sqrt((sp.Matrix([g0, 0, 0]).T * hinv.subs(at) * sp.Matrix([g0, 0, 0]))[0])
check("(C3) |df|_h = e^{-phi/2} |grad f|: the shear form is e^{phi/2} times the flat shear of the clock surface",
      zero(sp.simplify(dfh - sp.exp(-phi0 / 2) * g0)))
gam_h = sp.exp(phi0) * sp.eye(2)
check("(C3) the unimodular class across of e^phi times the flat rods is the flat one", zero((gam_h / sp.sqrt(gam_h.det()) - sp.eye(2)).norm()))

# (C4) linear rods of content, and the inside of an empty round shell
q = sp.Symbol("q", positive=True)
Q = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"Q{min(i,j)}{max(i,j)}"))
h1 = (1 - c) * Q.trace() * sp.eye(3) + c * Q
nn = sp.Matrix(sp.symbols("n1:4", real=True))
one_el = q * nn * nn.T
h1_one = ((1 - c) * one_el.trace() * sp.eye(3) + c * one_el).subs({nn[0]**2 + nn[1]**2 + nn[2]**2: 1})
check("(C4) for one element (Q = q n n, |n| = 1) the linear rods are q[(1 - c) 1 + c n n], as (C1)",
      zero((h1_one - q * ((1 - c) * (nn.T * nn)[0] * sp.eye(3) + c * nn * nn.T)).norm()))
# (C4b) the same linear rods as a conformal part and a change of grid: for point elements, with V = sum m_k / r_k and
# chi = sum m_k r_k: (1 - c) tr(Q) 1 + c Q = 2 V 1 - 2 c Hess(chi)  (the Hessian of r is (1 - n n)/r)
# every term is a sum over the elements, so the identity for one element at a general place is the identity for all
xs3 = sp.Matrix(sp.symbols("y1:4", real=True))
mk = sp.Symbol("mk", positive=True)
rk = sp.sqrt((xs3.T * xs3)[0])                       # the element at the origin of the labels (a step of the labels)
nk = xs3 / rk
Hr = sp.Matrix(3, 3, lambda i, j: sp.diff(rk, xs3[i], xs3[j]))
check("(C4b) Hess |x - y| = (1 - n n)/|x - y|", all(zero(sp.simplify(Hr[i, j] - (sp.eye(3) - nk * nk.T)[i, j] / rk)) for i in range(3) for j in range(3)))
Qk = (2 * mk / rk) * nk * nk.T
lhs = (1 - c) * sp.simplify(Qk.trace()) * sp.eye(3) + c * Qk
rhs = 2 * (mk / rk) * sp.eye(3) - 2 * c * mk * Hr
check("(C4b) (1 - c) tr(Q) 1 + c Q = 2 V 1 - 2 c Hess(chi) for every element, so for every sum: the conformal part -2 f1 1 and a change of grid xi = -c grad chi",
      all(zero(sp.simplify(lhs[i, j] - rhs[i, j])) for i in range(3) for j in range(3)))
# inside an empty round shell of radius R0, at the distance a < R0 from its centre: n n/|x - y| = 1/|x - y| - Hess_x |x - y|;
# the means over the sphere: <1/|x - y|> = 1/R0 and <|x - y|> = g(a); Hess g(|x|) = g'' e e + (g'/a)(1 - e e)
R0, a, u = sp.symbols("R0 a u", positive=True)
dist_u = sp.sqrt(R0**2 + a**2 - 2 * a * R0 * u)       # u = cos of the angle at the centre
P1 = -(R0**2 + a**2 - 2 * a * R0 * u)**sp.Rational(3, 2) / (3 * a * R0)   # antiderivatives in u, checked by derivative
P2 = -sp.sqrt(R0**2 + a**2 - 2 * a * R0 * u) / (a * R0)
check("(C4) the antiderivatives in u of |x - y| and 1/|x - y| over the sphere",
      zero(sp.diff(P1, u) - dist_u) and zero(sp.diff(P2, u) - 1 / dist_u))
# at u = 1 the distance is R0 - a (a < R0), at u = -1 it is R0 + a
g_in = sp.simplify((-(R0 - a)**3 / (3 * a * R0) + (R0 + a)**3 / (3 * a * R0)) / 2)
inv_in = sp.simplify((-(R0 - a) / (a * R0) + (R0 + a) / (a * R0)) / 2)
gp, gpp = sp.diff(g_in, a), sp.diff(g_in, a, 2)
check("(C4) inside an empty round shell: <|x - y|> = R0 + a^2/(3 R0), <1/|x - y|> = 1/R0",
      zero(g_in - (R0 + a**2 / (3 * R0))) and zero(inv_in - 1 / R0))
check("(C4) so <n n/|x - y|> = (1/R0 - g'') e e + (1/R0 - g'/a)(1 - e e) = (1/(3 R0)) 1: a multiple of 1 (every c gives flat rods inside)",
      zero(1 / R0 - gpp - 1 / (3 * R0)) and zero(1 / R0 - gp / a - 1 / (3 * R0)))

# (C5) the worked example (not load bearing)
mp.mp.dps = 60
Dd = sp.Symbol("D", positive=True)


def example(rho, zc, cval):
    plc = sp.Matrix([rho, 0, zc])
    Qm = sp.zeros(3, 3)
    gradf = sp.zeros(3, 1)
    for zk in (Dd, -Dd):
        dv = plc - sp.Matrix([0, 0, zk])
        rk = sp.sqrt((dv.T * dv)[0])
        nk = dv / rk
        Qm += (2 * m / rk) * nk * nk.T
        gradf += m * nk / rk**2
    e_az = sp.Matrix([0, 1, 0])
    gpl = sp.Matrix([gradf[0], 0, gradf[2]])
    e_m = sp.Matrix([-gpl[2], 0, gpl[0]]) / sp.sqrt(gpl[0]**2 + gpl[2]**2)   # in the meridian plane, across the force
    coeff = sp.nsimplify(sp.simplify((cval / 2) * ((e_m.T * Qm * e_m)[0] - (e_az.T * Qm * e_az)[0]) * Dd / m))
    return sp.simplify(coeff)


c34 = sp.Rational(3, 4)
k_mid = example(Dd, 0, c34)
k_off = example(Dd, Dd / 2, c34)
check("(C5) at (D, 0), c = 3/4: the coefficient is 3 sqrt(2)/8 (c/sqrt(2))", zero(k_mid - 3 * sp.sqrt(2) / 8))
k_mid_c = example(Dd, 0, c)
check("(C5) at (D, 0), every c: c/sqrt(2); zero exactly when c = 0 (S)", zero(k_mid_c - c / sp.sqrt(2)))
lines.append("")
lines.append("WORKED EXAMPLE (not load bearing): derivative at zero amount, in m/D, of the ratio of own lengths across the force")
lines.append("per grid length, meridian across against azimuth, on the grid of the sum with c = 3/4 (50 significant digits):")
lines.append(f"  at (rho, z) = (D, 0):   exact {k_mid}  = {mp.nstr(mp.mpf(str(sp.N(k_mid, 70))), 50, strip_zeros=False)}")
lines.append(f"  at (rho, z) = (D, D/2): exact {sp.simplify(k_off)}  = {mp.nstr(mp.mpf(str(sp.N(k_off, 70))), 50, strip_zeros=False)}")
k_off_c = example(Dd, Dd / 2, c)
lines.append(f"  at (D, D/2) for every c: {sp.simplify(k_off_c)} (zero exactly when c = 0)")
lines.append("  under S (c = 0, at every order: rods e^phi times 1 on the grid of the sum): the ratio is 1 at every amount.")
lines.append("ACTION OF A MOVING PART at the order of its amount, c = 3/4, speed |xdot| = C/2 (exact rationals):")
for lab, nv2 in (("along its velocity", sp.Rational(1, 4)), ("across its velocity", 0)):
    val = 1 + (1 - c34) * sp.Rational(1, 4) + c34 * nv2
    lines.append(f"  Phi {lab}: {val} = {mp.nstr(mp.mpf(str(sp.N(val, 70))), 50, strip_zeros=False)}")
check("(C5) the off-midplane coefficient is not zero for c = 3/4", not zero(k_off))

lines.append("")
lines.append(f"SUMMARY: {sum(results)} of {len(results)} True; all True: {all(results)}")
with open(OUT, "w", encoding="utf-8") as fh_:
    fh_.write("\n".join(lines) + "\n")
print("\n".join(lines))
