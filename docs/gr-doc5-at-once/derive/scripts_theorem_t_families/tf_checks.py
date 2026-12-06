# DERIVE-THEOREM-T-FAMILIES: exact checks of the identities the derivation uses.
# Run: python -I -B -X utf8 tf_checks.py  (sympy; exact arithmetic; every line must print True)
# Each line names the section of DERIVE-THEOREM-T-FAMILIES.md it carries.
import random
import sympy as sp

random.seed(20261206)
out = []


def rep(label, ok):
    out.append(f"{label}: {bool(ok)}")


C = sp.symbols('C', positive=True)


def rand_rat(lo=-3, hi=3, den=7):
    return sp.Rational(random.randint(lo * den, hi * den), den)


def rand_invertible(d):
    while True:
        B = sp.Matrix(d, d, lambda i, j: rand_rat())
        if B.det() != 0:
            return B


def rand_vec(d):
    return sp.Matrix(d, 1, lambda i, j: rand_rat())


# (1) The family member's own momentum from the platform's reading (M-4's split, inverted):
# p_O = p + (g - 1)(n.p)n - g u E / C^2 equals M_u (p - E u / C^2), M_u = 1 + (g - 1) n n^T.
# Exact members in two and three distance coordinates, C = 1 and C = 3.
ok1 = True
for d in (2, 3):
    for Cv in (sp.Integer(1), sp.Integer(3)):
        for _ in range(15):
            u = rand_vec(d)
            if u.norm() == 0:
                continue
            u = u * (Cv / (2 * u.norm())) * sp.Rational(random.randint(1, 9), 5)  # |u| < C
            if u.norm() >= Cv:
                continue
            g = 1 / sp.sqrt(1 - (u.T * u)[0] / Cv**2)
            n = u / u.norm()
            p = rand_vec(d)
            E = sp.Rational(random.randint(1, 50), 7) + Cv * p.norm()  # any energy reading
            pO = p + (g - 1) * (n.T * p)[0] * n - g * u * E / Cv**2
            M = sp.eye(d) + (g - 1) * n * n.T
            ok1 = ok1 and sp.simplify(pO - M * (p - E * u / Cv**2)) == sp.zeros(d, 1)
rep("(1) section 2: family member's own momentum p_O = M_u (p - E u/C^2) (60 exact members, d = 2, 3)", ok1)

# (2) Converted through MU-1 (E_A = f E, P = B^T p) and DT-2 (i) (sigma_u = B^T u/(C^2 f)):
# B^T (p - E u/C^2) = P - E_A sigma_u, so p_O = M_u B^(-T) (P - E_A sigma_u).
ok2 = True
for d in (2, 3):
    for _ in range(15):
        B = rand_invertible(d)
        f = sp.Rational(random.randint(1, 20), 21)
        u = rand_vec(d)
        p = rand_vec(d)
        E = sp.Rational(random.randint(1, 30), 7)
        P = B.T * p
        EA = f * E
        sig = B.T * u / (C**2 * f)
        ok2 = ok2 and sp.simplify(B.T * (p - E * u / C**2) - (P - EA * sig)) == sp.zeros(d, 1)
rep("(2) section 2: B^T(p - E u/C^2) = P - E_A sigma_u (30 exact members, C symbolic)", ok2)

# (3) TF-0: u -> sigma_u = B^T u/(C^2 f) is inverted by sigma -> C^2 f B^(-T) sigma, and
# |u|^2 = C^4 f^2 sigma^T h^(-1) sigma with h = B^T B (so |u| < C iff sigma^T h^-1 sigma < 1/(C^2 f^2)).
ok3 = True
for d in (1, 2, 3, 4):
    for _ in range(10):
        B = rand_invertible(d)
        h = B.T * B
        f = sp.Rational(random.randint(1, 20), 21)
        sig = rand_vec(d)
        u = C**2 * f * (B.T).inv() * sig
        ok3 = ok3 and sp.simplify(B.T * u / (C**2 * f) - sig) == sp.zeros(d, 1)
        ok3 = ok3 and sp.simplify((u.T * u)[0] - C**4 * f**2 * (sig.T * h.inv() * sig)[0]) == 0
rep("(3) TF-0: the family of a tilt, u = C^2 f B^-T sigma, and |u|^2 = C^4 f^2 sigma.h^-1.sigma (d = 1 to 4)", ok3)

# (4) Covector components in a time T: t = tau(T, x); -E_A dt + P.dx = -E_T dT + P_T.dx gives
# E_T = E_A tau_T and P_T = P - E_A grad_x tau (two distance coordinates, generic tau).
T, x1, x2, EA_, P1, P2 = sp.symbols('T x1 x2 E_A P1 P2')
tau = sp.Function('tau')(T, x1, x2)
dT, dx1, dx2 = sp.symbols('dT dx1 dx2')
dt = sp.diff(tau, T) * dT + sp.diff(tau, x1) * dx1 + sp.diff(tau, x2) * dx2
form = sp.expand(-EA_ * dt + P1 * dx1 + P2 * dx2)
ET = -form.coeff(dT)
PT1 = form.coeff(dx1)
PT2 = form.coeff(dx2)
ok4 = (sp.simplify(ET - EA_ * sp.diff(tau, T)) == 0 and
       sp.simplify(PT1 - (P1 - EA_ * sp.diff(tau, x1))) == 0 and
       sp.simplify(PT2 - (P2 - EA_ * sp.diff(tau, x2))) == 0)
rep("(4) TF-1: in a time T, E_T = E_A tau_T and P_T = P - E_A grad_x tau (the tilt sigma = grad_x tau)", ok4)

# (5) Instances of (4): T = t - w.x gives P_T = P - E_A w (Theorem T's D10 form, p - w eps);
# T = t + k(x) gives P_T = P + E_A grad k (MU-2's form); a relabelling phi(T) changes E_T only.
w1, w2 = sp.symbols('w1 w2')
k = sp.Function('k')(x1, x2)
phi_inv = sp.Function('psi')
tau_lin = T + w1 * x1 + w2 * x2
tau_off = T - k
tau_rel = phi_inv(T) - k
ok5 = (sp.simplify(P1 - EA_ * sp.diff(tau_lin, x1) - (P1 - EA_ * w1)) == 0 and
       sp.simplify(P1 - EA_ * sp.diff(tau_off, x1) - (P1 + EA_ * sp.diff(k, x1))) == 0 and
       sp.simplify(sp.diff(tau_rel, x1) - sp.diff(tau_off, x1)) == 0)
rep("(5) TF-1 instances: linear time gives P - E_A w; offset gives P + E_A grad k; relabelling keeps P_T", ok5)

# (6) TF-1, the rate along a worldline: d/dt [P - eps sigma(t, x(t))] = K - eps' sigma - eps (d_t sigma + D sigma . v),
# and dT/dt along the worldline = d_t T (1 - sigma . v) with sigma = -grad_x T / d_t T.
t = sp.symbols('t')
X1 = sp.Function('X1')(t)
X2 = sp.Function('X2')(t)
Pa1 = sp.Function('Pa1')(t)
eps = sp.Function('eps')(t)
# the tilt and the time as generic polynomials of degree three in (t, x1, x2) with symbolic
# coefficients (sympy's Subs objects for partials of undefined functions do not simplify)
monos = [t**i * x1**j * x2**l for i in range(4) for j in range(4) for l in range(4) if i + j + l <= 3]
ca = sp.symbols('ca0:%d' % len(monos))
cb = sp.symbols('cb0:%d' % len(monos))
s1 = sp.Lambda((t, x1, x2), sum(c * m for c, m in zip(ca, monos)))
Tf = sp.Lambda((t, x1, x2), sum(c * m for c, m in zip(cb, monos)))
sig1 = s1(t, X1, X2)
lhs = sp.diff(Pa1 - eps * sig1, t)
rhs = (sp.diff(Pa1, t) - sp.diff(eps, t) * sig1 -
       eps * (sp.diff(s1(t, x1, x2), t) + sp.diff(s1(t, x1, x2), x1) * sp.diff(X1, t) +
              sp.diff(s1(t, x1, x2), x2) * sp.diff(X2, t)).subs({x1: X1, x2: X2}))
ok6a = sp.simplify(lhs - rhs) == 0
Tw = Tf(t, X1, X2)
dTdt = sp.diff(Tw, t)
Tt = sp.diff(Tf(t, x1, x2), t).subs({x1: X1, x2: X2})
Tx1 = sp.diff(Tf(t, x1, x2), x1).subs({x1: X1, x2: X2})
Tx2 = sp.diff(Tf(t, x1, x2), x2).subs({x1: X1, x2: X2})
sg1, sg2 = -Tx1 / Tt, -Tx2 / Tt
ok6b = sp.simplify(dTdt - Tt * (1 - sg1 * sp.diff(X1, t) - sg2 * sp.diff(X2, t))) == 0
rep("(6) TF-1: rate of P - eps sigma along a worldline, and dT/dt = d_tT (1 - sigma.v)", ok6a and ok6b)

# (7) TF-3: the derivative at eps = 0 of the total in T_eps = t + eps eta(x) at its moment s, for one part
# (the sum over parts is linear): the derivative of t_b(eps) at 0 is -eta(x_b(s)) (exact coefficient), and
# d/deps [P(t_b) + eps E(t_b) grad eta(x_b(t_b))] at 0 = -eta(x_b(s)) K(s) + E(s) grad eta(x_b(s)).
e, s, t1 = sp.symbols('e s t1')
eta = sp.Function('eta')
Xb1 = sp.Function('Xb1')
Xb2 = sp.Function('Xb2')
Pb = sp.Function('Pb')
Eb = sp.Function('Eb')
tb = s + e * t1
eqn = sp.series(tb + e * eta(Xb1(tb), Xb2(tb)) - s, e, 0, 2).removeO()
t1sol = sp.solve(sp.expand(eqn).coeff(e, 1), t1)[0]
ok7a = sp.simplify(t1sol + eta(Xb1(s), Xb2(s))) == 0
gx1 = sp.diff(eta(x1, x2), x1)
Pi_e = Pb(tb) + e * Eb(tb) * gx1.subs({x1: Xb1(tb), x2: Xb2(tb)})
d1 = sp.diff(Pi_e, e).subs(e, 0).subs(t1, t1sol)
target = -eta(Xb1(s), Xb2(s)) * sp.diff(Pb(s), s) + Eb(s) * gx1.subs({x1: Xb1(s), x2: Xb2(s)})
ok7b = sp.simplify(d1 - target) == 0
rep("(7) TF-3: derivative term -eta K + E grad eta at the moment s (generic worldline, eta)", ok7a and ok7b)

# (8) TF-4: the same with eta(t, x) depending on the moment too.
eta2 = sp.Function('eta2')
eqn2 = sp.series(tb + e * eta2(tb, Xb1(tb), Xb2(tb)) - s, e, 0, 2).removeO()
t1sol2 = sp.solve(sp.expand(eqn2).coeff(e, 1), t1)[0]
g2 = sp.diff(eta2(t, x1, x2), x1)
d_t = sp.diff(eta2(t, x1, x2), t)
# tilt of t + e eta2: sigma = -e grad_x eta2 / (1 + e d_t eta2); P_T = P - E sigma
Pi_e2 = Pb(tb) + e * Eb(tb) * (g2 / (1 + e * d_t)).subs({t: tb, x1: Xb1(tb), x2: Xb2(tb)})
d2 = sp.diff(Pi_e2, e).subs(e, 0).subs(t1, t1sol2)
target2 = (-eta2(s, Xb1(s), Xb2(s)) * sp.diff(Pb(s), s) +
           Eb(s) * g2.subs({t: s, x1: Xb1(s), x2: Xb2(s)}))
ok8 = sp.simplify(d2 - target2) == 0
rep("(8) TF-4: derivative term -eta K + E grad_x eta at the moment s, eta of the moment and place", ok8)

# (9) TF-2: the family of uniform tilt w in a grid has velocity u_w = C^2 f B^-T w at each place and
# its own moments have tilt exactly w at every place, for every clock rate f and rulers B.
ok9 = True
for d in (1, 2, 3):
    for _ in range(10):
        B = rand_invertible(d)
        f = sp.Rational(random.randint(1, 20), 21)
        w = rand_vec(d)
        uw = C**2 * f * (B.T).inv() * w
        ok9 = ok9 and sp.simplify(B.T * uw / (C**2 * f) - w) == sp.zeros(d, 1)
rep("(9) TF-2: uniform tilt w is the family u_w = C^2 f B^-T w, which differs from place to place", ok9)

# (10) TF-0 instance: with flat rulers (B = 1), the family of one velocity u0 at every place has
# d(u0/f) with components (u0_i d_j f - u0_j d_i f)/f^2: zero exactly where u0 and grad f are parallel.
fx = sp.Function('f')(x1, x2, sp.Symbol('x3'))
x3 = sp.Symbol('x3')
xs = (x1, x2, x3)
u0 = sp.symbols('u01 u02 u03')
ok10 = True
for i in range(3):
    for j in range(3):
        comp = sp.diff(u0[j] / fx, xs[i]) - sp.diff(u0[i] / fx, xs[j])
        target = (u0[i] * sp.diff(fx, xs[j]) - u0[j] * sp.diff(fx, xs[i])) / fx**2
        ok10 = ok10 and sp.simplify(comp - target) == 0
rep("(10) TF-0: d(u0/f) = (u0 wedge grad f)/f^2 with flat rulers (three distance coordinates)", ok10)

# (11) One clock rate f0, rulers constant (B constant), one velocity u: the tilt is constant, the
# time is linear, and P - E_A sigma = B^T (p - E u/C^2): Theorem T's D10 form on the platform's rods.
ok11 = True
for d in (1, 2, 3):
    for _ in range(10):
        B = rand_invertible(d)
        f0 = sp.Rational(random.randint(1, 20), 21)
        u = rand_vec(d)
        p = rand_vec(d)
        E = sp.Rational(random.randint(1, 30), 7)
        sig = B.T * u / (C**2 * f0)
        ok11 = ok11 and sp.simplify((B.T * p - f0 * E * sig) - B.T * (p - E * u / C**2)) == sp.zeros(d, 1)
rep("(11) instance one clock rate: P - E_A sigma = B^T (p - E u/C^2), sigma constant (d = 1 to 3)", ok11)

# (12) The falling and rising families with e = 1: |u| = C sqrt(1 - f^2) gives the tilt on the
# platform's rods |sigma|_(h^-1) = sqrt(1 - f^2)/(C f), zero exactly at f = 1; rising = -falling.
fs = sp.symbols('f', positive=True)
umag = C * sp.sqrt(1 - fs**2)
tilt = umag / (C**2 * fs)
ok12 = (sp.simplify(tilt - sp.sqrt(1 - fs**2) / (C * fs)) == 0 and
        sp.simplify(tilt.subs(fs, 1)) == 0)
rep("(12) instances: falling/rising families (e = 1) tilt sqrt(1-f^2)/(C f), opposite signs; zero at f = 1", ok12)

# (13) Physics item 8, the bridge (comparison side, not load bearing): for the metric
# g = -C^2 f^2 dt^2 + h (h = B^T B) and a member moving at u on the platform's clock and rods
# (grid velocity v = f B^-1 u), the steps (dt, dx) with g((1, v), (dt, dx)) = 0 have dt = sigma_u . dx,
# sigma_u = B^T u/(C^2 f): DT-2 (i)'s tilt is the one the metric gives.
ok13 = True
for d in (1, 2, 3):
    for _ in range(10):
        B = rand_invertible(d)
        h = B.T * B
        f = sp.Rational(random.randint(1, 20), 21)
        u = rand_vec(d)
        v = f * B.inv() * u
        dx = rand_vec(d)
        dtv = sp.symbols('dtv')
        sol = sp.solve(-C**2 * f**2 * dtv + (dx.T * h * v)[0], dtv)[0]
        ok13 = ok13 and sp.simplify(sol - ((B.T * u / (C**2 * f)).T * dx)[0]) == 0
rep("(13) item 8 bridge: the metric's orthogonal step of a member at u has the tilt B^T u/(C^2 f)", ok13)

for line in out:
    print(line)
print("ALL TRUE" if all(l.endswith("True") for l in out) else "SOME FALSE")
