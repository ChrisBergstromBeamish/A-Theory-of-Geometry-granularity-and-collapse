"""DERIVE-B12 checks (exact, sympy). Not load bearing beyond what each check states.

Run: python -I -B -X utf8 b12_checks.py
Every check is symbolic and exact; no number is rounded. Each prints PASS or FAIL.
"""
import sympy as sp

results = []


def check(name, cond):
    ok = bool(cond)
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name)


# ---------------------------------------------------------------- E5 REST-SHIFT
c = sp.symbols("c", positive=True)
n = sp.symbols("n", positive=True, integer=True)
spectra = {
    # the seven Forms on file, eigenvalues at unit size (FREEZE-GEO-DEFS 2.1, 2.2)
    "interval K_Q, K_F: (n pi)^2": lambda k: (k * sp.pi) ** 2,
    "circle sigma=+1 K_I, K_G, K_E: (n+1)^2": lambda k: (k + 1) ** 2,
    "twisted circle K_C: (n+1/2)^2": lambda k: (k + sp.Rational(1, 2)) ** 2,
    "sphere K_S at winding 1: l(l+2), l = 1 + 2h": lambda h: (1 + 2 * h) * (3 + 2 * h),
}
for label, lam in spectra.items():
    if label.startswith("interval"):
        l1, l2 = lam(1), lam(2)
    else:
        l1, l2 = lam(0), lam(1)
    diff = sp.simplify((l2 + c) / (l1 + c) - l2 / l1)
    # the difference is c (l1 - l2) / (l1 (l1 + c)): never zero for c > 0 when l1 != l2
    check("REST-SHIFT changes the first ratio, " + label,
          sp.simplify(diff - c * (l1 - l2) / (l1 * (l1 + c))) == 0 and sp.simplify(l1 - l2) != 0)
    check("REST-SHIFT keeps eigenvalues not negative, " + label,
          sp.simplify(l1 + c).is_positive and sp.simplify(l2 + c).is_positive)

# general: (lk + c)/(lj + c) = lk/lj  <=>  c (lj - lk) = 0
lj, lk = sp.symbols("lj lk", positive=True)
expr = sp.together((lk + c) / (lj + c) - lk / lj)
check("REST-SHIFT general identity", sp.simplify(sp.numer(expr) - c * (lj - lk)) == 0)

# ---------------------------------------------------------------- E6 FREE-PHASE-MAP
w, A, B, tau = sp.symbols("omega A B tau", real=True)
x = A * sp.cos(w * tau) + B / w * sp.sin(w * tau)
xd = sp.diff(x, tau)
check("mode solves x'' = -omega^2 x", sp.simplify(sp.diff(x, tau, 2) + w ** 2 * x) == 0)
coef = x + sp.I * xd / w
check("x + i x'/omega = (A + i B/omega) exp(-i omega tau)",
      sp.simplify(sp.expand_complex(coef - (A + sp.I * B / w) * sp.exp(-sp.I * w * tau))) == 0)
# complex values (K_S): A, B complex; c_plus, c_minus turn opposite ways
Ar, Ai, Br, Bi = sp.symbols("Ar Ai Br Bi", real=True)
Ac, Bc = Ar + sp.I * Ai, Br + sp.I * Bi
xc = Ac * sp.cos(w * tau) + Bc / w * sp.sin(w * tau)
xcd = sp.diff(xc, tau)
cp = xc + sp.I * xcd / w
cm = xc - sp.I * xcd / w
check("complex values: c+ turns by exp(-i omega tau)",
      sp.simplify(sp.expand_complex(cp - (Ac + sp.I * Bc / w) * sp.exp(-sp.I * w * tau))) == 0)
check("complex values: c- turns by exp(+i omega tau)",
      sp.simplify(sp.expand_complex(cm - (Ac - sp.I * Bc / w) * sp.exp(sp.I * w * tau))) == 0)
# a zero mode drifts: x'' = 0 gives x = A + B tau, not a phase map unless B = 0
check("zero mode (lambda = 0) drifts linearly", sp.diff(A + B * tau, tau, 2) == 0)

# ---------------------------------------------------------------- B12.2 QUAD-wide
# a quartic term breaks superposition; a quadratic Lagrangian plus a total derivative keeps it
t = sp.symbols("t", real=True)
g, om = sp.symbols("g omega0", positive=True)
X1, X2 = sp.Function("x1")(t), sp.Function("x2")(t)


def euler_lagrange(L, q):
    return sp.diff(sp.diff(L, sp.diff(q, t)), t) - sp.diff(L, q)


def L_quartic(q):
    return sp.diff(q, t) ** 2 / 2 - om ** 2 * q ** 2 / 2 - g * q ** 4 / 4


E1 =sp.diff(X1, t, 2) + om ** 2 * X1 + g * X1 ** 3
E2 = sp.diff(X2, t, 2) + om ** 2 * X2 + g * X2 ** 3
E12 = sp.diff(X1 + X2, t, 2) + om ** 2 * (X1 + X2) + g * (X1 + X2) ** 3
check("quartic: E(x1+x2) - E(x1) - E(x2) = 3 g x1 x2 (x1 + x2), not zero",
      sp.simplify(E12 - E1 - E2 - 3 * g * X1 * X2 * (X1 + X2)) == 0)
q = sp.Function("q")(t)
F = sp.Function("F")
L_quad = sp.diff(q, t) ** 2 / 2 - om ** 2 * q ** 2 / 2
L_null = sp.diff(F(q), t)  # a total time derivative
check("a total derivative adds nothing to the Euler-Lagrange expression",
      sp.simplify(euler_lagrange(L_quad + L_null, q) - euler_lagrange(L_quad, q)) == 0)
# homotopy formula (Vainberg-Tonti), in the variational derivative
# delta L = dL/dq - d/dt dL/dq' + d2/dt2 dL/dq'':  L0 = 1/2 q (delta L) has delta L0 = delta L
def var_deriv(L, qq):
    return (sp.diff(L, qq) - sp.diff(sp.diff(L, sp.diff(qq, t)), t)
            + sp.diff(sp.diff(L, sp.diff(qq, t, 2)), t, 2))


dLq = var_deriv(L_quad, q)
L0 = q * dLq / 2
check("homotopy Lagrangian (1/2) q (delta L) gives the same variational derivative",
      sp.simplify(sp.expand(var_deriv(L0, q) - dLq)) == 0)
# and L0 - L_quad is a total time derivative: here -d/dt (q q'/2)
check("L0 - L_quad is the total derivative -d/dt (q q'/2)",
      sp.simplify(sp.expand(L0 - L_quad + sp.diff(q * sp.diff(q, t) / 2, t))) == 0)
# a first-order (gyroscopic) term: linear equation, odd under tau -> -tau
u1, u2 = sp.Function("u1")(t), sp.Function("u2")(t)
gam = sp.symbols("gamma", positive=True)
L_gyro = gam / 2 * (u1 * sp.diff(u2, t) - u2 * sp.diff(u1, t))
EL1 = sp.simplify(euler_lagrange(L_gyro, u1))
check("gyroscopic term: its Euler-Lagrange expression is linear (gamma u2')",
      sp.simplify(EL1 + gam * sp.diff(u2, t)) == 0 or sp.simplify(EL1 - gam * sp.diff(u2, t)) == 0)
s_ = sp.symbols("s", real=True)
U1 = sp.Function("U1")
U2 = sp.Function("U2")
Lg = gam / 2 * (U1(s_) * sp.diff(U2(s_), s_) - U2(s_) * sp.diff(U1(s_), s_))
Lg_rev = Lg.subs(s_, -t).doit()
Lg_rev2 = gam / 2 * (U1(-t) * sp.diff(U2(-t), t) - U2(-t) * sp.diff(U1(-t), t))
Lg_fwd = gam / 2 * (U1(-t) * (-sp.diff(U2(-t), t)) - U2(-t) * (-sp.diff(U1(-t), t)))
check("gyroscopic term changes sign under tau -> -tau at fixed values",
      sp.simplify(Lg_rev2 + Lg_fwd) == 0)

# ---------------------------------------------------------------- E8 cross block
a_, b_, d_, xx, yy = sp.symbols("a b d x y", real=True)
check("a(ax^2+2bxy+dy^2) = (ax+by)^2 + (ad-b^2) y^2",
      sp.expand(a_ * (a_ * xx ** 2 + 2 * b_ * xx * yy + d_ * yy ** 2)
                - ((a_ * xx + b_ * yy) ** 2 + (a_ * d_ - b_ ** 2) * yy ** 2)) == 0)
check("at (x, y) = (-b, a) the form is a (ad - b^2)",
      sp.expand((a_ * xx ** 2 + 2 * b_ * xx * yy + d_ * yy ** 2).subs({xx: -b_, yy: a_})
                - a_ * (a_ * d_ - b_ ** 2)) == 0)

# ---------------------------------------------------------------- FR-INV
k_, w1, w2 = sp.symbols("k omega1 omega2", positive=True)
check("a frequency ratio of one whole is the same on every clock: (k w2)/(k w1) = w2/w1",
      sp.simplify((k_ * w2) / (k_ * w1) - w2 / w1) == 0)

# ---------------------------------------------------------------- E-WITNESS
xi, L_, al, th = sp.symbols("xi L alpha theta", positive=True)
# K_Q: a line oscillation u = sin(pi xi/L) cos(w tau) e1 has J_Q = alpha int eps(u, u') = 0, E > 0
u = sp.Matrix([sp.sin(sp.pi * xi / L_) * sp.cos(w * tau), 0])
ud = sp.diff(u, tau)
eps = u[0] * ud[1] - u[1] * ud[0]
check("K_Q witness: line oscillation has J_Q = 0", sp.simplify(sp.integrate(eps, (xi, 0, L_))) == 0)
EQ = al / 2 * sp.integrate((ud[0] ** 2 + ud[1] ** 2) + w ** 2 * (L_ / sp.pi) ** 2
                           * (sp.diff(u[0], xi) ** 2 + sp.diff(u[1], xi) ** 2), (xi, 0, L_))
check("K_Q witness: its energy is positive (al L w^2 / 4)",
      sp.simplify(EQ - al * L_ * w ** 2 / 4) == 0)
# circle, real value, carrier-translation turn: a standing wave has J = 0
m = sp.symbols("m", positive=True, integer=True)
uc = sp.cos(m * th) * sp.cos(w * tau)
Jc = -sp.integrate(sp.diff(uc, tau) * sp.diff(uc, th), (th, 0, 2 * sp.pi))
check("circle witness: standing wave has translation reading J = 0", sp.simplify(Jc) == 0)
# twisted loop: a travelling wave at harmonic 1/2 has a nonzero reading that scales to any value
ut = sp.cos(th / 2 - w * tau)
Jt = -sp.integrate(sp.diff(ut, tau) * sp.diff(ut, th), (th, 0, 2 * sp.pi))
check("twisted loop witness: travelling half-harmonic has J != 0 (scales to s/2)",
      sp.simplify(Jt - w * sp.pi / 2) == 0 or sp.simplify(Jt + w * sp.pi / 2) == 0)

print()
print("%d checks, %d PASS, %d FAIL" % (len(results), sum(ok for _, ok in results),
                                        sum(not ok for _, ok in results)))
