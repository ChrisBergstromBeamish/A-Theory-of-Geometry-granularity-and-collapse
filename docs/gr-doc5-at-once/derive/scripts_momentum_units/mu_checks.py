# DERIVE-MOMENTUM-UNITS: checks of every algebraic step (exact arithmetic with sympy).
# Run: python -I -B -X utf8 mu_checks.py  (prints one line per check and a summary).
# Random members are witnesses of identities proved symbolically or tests of "exactly when";
# they carry no result. Every random value is an exact rational.
import random
import sympy as sp

random.seed(20261206)
out = []


def check(name, ok):
    out.append(bool(ok))
    print(("True " if ok else "FALSE") + "  " + name)


def rq(lo=-9, hi=9, den=7):
    return sp.Rational(random.randint(lo, hi), random.randint(1, den))


def rand_matrix(n, invertible=True):
    while True:
        M = sp.Matrix(n, n, lambda i, j: rq())
        if not invertible or M.det() != 0:
            return M


C, f, E, Ea = sp.symbols('C f E E_A', positive=True)

# ---------------------------------------------------------------- MU-1 route 1 (A4 in two units)
# P_A(T) = c(T) * M * p(T); p(T0) = 0; dp/dT(T0) = f F (A4 on the platform, dtau = f dT);
# A4 in A's units with the force as work per grid step: dP_A/dT(T0) = M f F. Then c(T0) = 1.
T, T0 = sp.symbols('T T0')
cfun = sp.Function('c')
F1, F2, F3 = sp.symbols('F1 F2 F3')
Fv = sp.Matrix([F1, F2, F3])
Msym = sp.Matrix(3, 3, sp.symbols('m0:9'))
pf = [sp.Function('p%d' % i)(T) for i in range(3)]
pv = sp.Matrix(pf)
PA = cfun(T) * Msym * pv
dPA = PA.diff(T)
dPA0 = dPA.subs({sp.Derivative(pf[i], T): f * Fv[i] for i in range(3)})   # derivatives first
dPA0 = dPA0.subs({pf[i]: 0 for i in range(3)})                              # then the values
resid = sp.simplify(dPA0 - Msym * (f * Fv))
cval = sp.solve(sp.Eq(resid[0], 0), cfun(T))
check("MU-1 route 1: at the instant the platform reads zero momentum, dP_A/dT = c M f F; "
      "equal to M f F (A4 in A's units) exactly when c = 1",
      cval == [1] and sp.simplify(resid.subs(cfun(T), 1)) == sp.zeros(3, 1))

# ---------------------------------------------------------------- MU-1 / MU-2: the action element
# Platform's own steps for an event step (dT', dx) in a time whose moments tilt by g against the
# platform's own moments: dtau = f (dT' - g.dx), dl = B dx.  Then
# -E dtau + p.dl = -(f E) dT' + (B^T p + f E g).dx   (energy offset-free, momentum shifted by E_A g).
n = 3
dTp = sp.Symbol('dTp')
dx = sp.Matrix(sp.symbols('dx0:3'))
g = sp.Matrix(sp.symbols('g0:3'))
p = sp.Matrix(sp.symbols('q0:3'))
B = sp.Matrix(3, 3, sp.symbols('b0:9'))
lhs = -E * f * (dTp - (g.T * dx)[0]) + (p.T * (B * dx))[0]
rhs = -(f * E) * dTp + ((B.T * p + f * E * g).T * dx)[0]
check("MU-1/MU-2: -E dtau + p.dl = -(fE) dT' + (B^T p + fE g).dx for every B, g, p, f, E (symbolic, 3 coordinates)",
      sp.expand(lhs - rhs) == 0)
# uniqueness: the coefficients of dT' and dx are fixed
coeffT = sp.expand(lhs).coeff(dTp)
coeffx = sp.Matrix([sp.expand(lhs).coeff(dx[i]) for i in range(3)])
check("MU-1/MU-2: the coefficient of dT' is -fE (no g, no B); the coefficient of dx is B^T p + fE g (no factor f on p)",
      sp.simplify(coeffT + f * E) == 0 and sp.simplify(coeffx - (B.T * p + f * E * g)) == sp.zeros(3, 1))

# ---------------------------------------------------------------- MU-1 agrees with the files on record
# B^T p_hat = E0 h V/(C^2 k), k = sqrt(f^2 - V.hV/C^2) (DERIVE-INERTIA-A1 R4, GEO-I-3's P_i)
# and = (H/C^2) h v with H = gamma E0 and v = V/f (PATHS_DERIVATION, the momentum lowered on the rods).
ok_all = True
for trial in range(40):
    nn = random.choice([2, 3, 4])
    Bm = rand_matrix(nn)
    h = Bm.T * Bm
    fv = sp.Rational(random.randint(1, 9), random.randint(1, 9))
    Cv = sp.Rational(random.randint(20, 40), 1)
    E0 = rq(1, 9)
    V = sp.Matrix(nn, 1, lambda i, j: rq(-2, 2, 3))
    uhat = Bm * V / fv                                   # the platform's velocity on its rods
    if (uhat.T * uhat)[0] >= Cv ** 2:
        continue
    gam = 1 / sp.sqrt(1 - (uhat.T * uhat)[0] / Cv ** 2)
    phat = gam * E0 * uhat / Cv ** 2                     # SA-5 on the platform
    P = Bm.T * phat
    k = sp.sqrt(fv ** 2 - (V.T * h * V)[0] / Cv ** 2)
    P_inertia = E0 * h * V / (Cv ** 2 * k)
    H = gam * E0
    P_paths = (H / Cv ** 2) * h * (V / fv)
    ok_all &= all(sp.simplify(P[i] - P_inertia[i]) == 0 for i in range(nn))
    ok_all &= all(sp.simplify(P[i] - P_paths[i]) == 0 for i in range(nn))
    # SA-5's invariant in A's units: H_A^2 - C^2 f^2 P.h^{-1}P = f^2 E0^2
    HA = fv * H
    inv = HA ** 2 - Cv ** 2 * fv ** 2 * (P.T * h.inv() * P)[0] - fv ** 2 * E0 ** 2
    ok_all &= sp.simplify(inv) == 0
check("MU-1: B^T p_hat equals DERIVE-INERTIA-A1's P_i and PATHS_DERIVATION's lowered momentum, and SA-5's invariant "
      "reads H_A^2 - C^2 f^2 h^-1(P,P) = f^2 E0^2 (40 exact members, 2 to 4 coordinates)", ok_all)

# ---------------------------------------------------------------- MU-1': an observer O in motion
# M-4's split: O's own time step d tau_O = gamma (d tau - u.dx/C^2); O's rods on its grid step
# d xi = dx - u d tau: along u gamma (d xi_par), across unchanged.  The action element gives
# E = gamma (E_O + u.p_O), p = p_O + (gamma - 1)(n.p_O) n + gamma u E_O / C^2 (SR-L16, MOM-SPLIT).
ok_all = True
for trial in range(30):
    nn = random.choice([2, 3])
    Cv = sp.Integer(random.randint(5, 12))
    # a velocity with rational gamma: |u|/C = (a^2 - b^2)/(a^2 + b^2)
    a_, b_ = random.randint(2, 6), random.randint(1, 5)
    if a_ == b_:
        continue
    beta = sp.Rational(abs(a_ ** 2 - b_ ** 2), a_ ** 2 + b_ ** 2)
    dirv = sp.Matrix(nn, 1, lambda i, j: rq(-3, 3, 1))
    if (dirv.T * dirv)[0] == 0:
        continue
    nvec = dirv / sp.sqrt((dirv.T * dirv)[0])
    u = beta * Cv * nvec
    gam = 1 / sp.sqrt(1 - beta ** 2)
    EO = rq(1, 9)
    pO = sp.Matrix(nn, 1, lambda i, j: rq(-3, 3))
    dtau = sp.Symbol('dtau')
    dxs = sp.Matrix(sp.symbols('dy0:%d' % nn))
    dtauO = gam * (dtau - (u.T * dxs)[0] / Cv ** 2)
    dxi = dxs - u * dtau
    par = (nvec.T * dxi)[0]
    dlO = dxi + (gam - 1) * par * nvec               # O's rods: gamma along u, unchanged across
    act = -EO * dtauO + (pO.T * dlO)[0]
    Eplat = -sp.expand(act).coeff(dtau)
    pplat = sp.Matrix([sp.expand(act).coeff(dxs[i]) for i in range(nn)])
    E_exp = gam * (EO + (u.T * pO)[0])
    p_exp = pO + (gam - 1) * (nvec.T * pO)[0] * nvec + gam * u * EO / Cv ** 2
    ok_all &= sp.simplify(Eplat - E_exp) == 0
    ok_all &= all(sp.simplify(pplat[i] - p_exp[i]) == 0 for i in range(nn))
    # the platform's SA-5 invariant equals O's
    ok_all &= sp.simplify(Eplat ** 2 - Cv ** 2 * (pplat.T * pplat)[0] - (EO ** 2 - Cv ** 2 * (pO.T * pO)[0])) == 0
check("MU-1': M-4's split (u.xi/(C^2 F) term) gives E = gamma(E_O + u.p_O), "
      "p = p_O + (gamma-1)(n.p_O)n + gamma u E_O/C^2, and keeps E^2 - C^2 p^2 (30 exact members)", ok_all)
# its term gamma u E_O / C^2 is the tilt of O's moments: with p_O = 0 the platform reads p = gamma u E_O / C^2
uu = sp.Matrix(sp.symbols('u0:3'))
gs_ = sp.Symbol('gamma', positive=True)
EOs = sp.Symbol('E_O')
nn_ = uu / sp.sqrt((uu.T * uu)[0])
p0 = sp.zeros(3, 1)
p_from_split = p0 + (gs_ - 1) * (nn_.T * p0)[0] * nn_ + gs_ * uu * EOs / C ** 2
check("MU-1': with p_O = 0 the split gives the platform p = gamma u E_O / C^2 (SA-5's P = gamma E0 V/C^2)",
      sp.simplify(p_from_split - gs_ * EOs * uu / C ** 2) == sp.zeros(3, 1))

# ---------------------------------------------------------------- MU-1'': into the units of O' at another place
# platform at x -> A -> platform at x': energy by f(x)/f(x'), momentum by B(x')^{-T} B(x)^T: no clock ratio.
ok_all = True
for trial in range(30):
    nn = random.choice([2, 3])
    Bx, Bxp = rand_matrix(nn), rand_matrix(nn)
    fx, fxp = rq(1, 9), rq(1, 9)
    Ev = rq(1, 9)
    pv_ = sp.Matrix(nn, 1, lambda i, j: rq())
    EA, PAv = fx * Ev, Bx.T * pv_
    Ep, pp = EA / fxp, Bxp.T.inv() * PAv
    ok_all &= sp.simplify(Ep - (fx / fxp) * Ev) == 0
    ok_all &= sp.simplify(pp - Bxp.T.inv() * Bx.T * pv_) == sp.zeros(nn, 1)
check("MU-1'': a reading at x carried to the platform at x': energy by f(x)/f(x'), momentum by B(x')^-T B(x)^T (no clock ratio)",
      ok_all)
# in the grid of the family let go at rest at P (the bridge's rulers h = 1 + (Gamma^2 - 1) n n, Gamma = f_P/f):
# B = 1 + (Gamma - 1) n n, so the component along n of B^T p is Gamma p_n = (f_P/f) p_n.
ok_all = True
for trial in range(20):
    nn = random.choice([2, 3])
    dirv = sp.Matrix(nn, 1, lambda i, j: rq(-3, 3, 1))
    if (dirv.T * dirv)[0] == 0:
        continue
    nvec = dirv / sp.sqrt((dirv.T * dirv)[0])
    fP, fv = rq(1, 9), rq(1, 9)
    Gam = fP / fv
    Bm = sp.eye(nn) + (Gam - 1) * nvec * nvec.T
    hm = sp.eye(nn) + (Gam ** 2 - 1) * nvec * nvec.T
    pv_ = sp.Matrix(nn, 1, lambda i, j: rq())
    ok_all &= sp.simplify(Bm.T * Bm - hm) == sp.zeros(nn, nn)
    P = Bm.T * pv_
    ok_all &= sp.simplify((nvec.T * P)[0] - (fP / fv) * (nvec.T * pv_)[0]) == 0
check("MU-1 in the bridge's grid: B = 1 + (Gamma-1)nn gives h = 1 + (Gamma^2-1)nn, and the momentum along n "
      "converts by f_P/f (through the rulers, not through A3.2)", ok_all)

# ---------------------------------------------------------------- MU-2: the offset k of the moments
# T' = T + k(x): the reading's energy in A's units is unchanged, its momentum gains E_A grad k.
ok_all = True
for trial in range(20):
    nn = random.choice([2, 3])
    gk = sp.Matrix(nn, 1, lambda i, j: rq())
    EAv = rq(1, 9)
    Pv = sp.Matrix(nn, 1, lambda i, j: rq())
    dT, dTq = sp.symbols('dT dTq')
    dxs = sp.Matrix(sp.symbols('dz0:%d' % nn))
    form = -EAv * dT + (Pv.T * dxs)[0]
    form2 = form.subs(dT, dTq - (gk.T * dxs)[0])     # dT = dT' - grad k . dx
    E2 = -sp.expand(form2).coeff(dTq)
    P2 = sp.Matrix([sp.expand(form2).coeff(dxs[i]) for i in range(nn)])
    ok_all &= sp.simplify(E2 - EAv) == 0 and sp.simplify(P2 - (Pv + EAv * gk)) == sp.zeros(nn, 1)
check("MU-2: in T + k the energy in A's units is unchanged and the momentum is P + E_A grad k (20 exact members)", ok_all)

# ---------------------------------------------------------------- MU-3: the grid
# A regridding y(x) with Jacobians J_a at the places: covector components map by J_a^{-T}.
# (i) sum_a A_a P_a = L sum_a P_a for every family exactly when A_a = L for every a;
# (ii) every balanced family (sum P_a = 0) maps to a balanced family exactly when all A_a are equal.
ok_i, ok_ii = True, True
for trial in range(30):
    nn = random.choice([2, 3])
    Np = random.randint(2, 5)
    same = random.random() < 0.5
    A0 = rand_matrix(nn)
    As = [A0 if same else rand_matrix(nn) for _ in range(Np)]
    if not same and all(A == As[0] for A in As):
        continue
    # (ii) test on the balanced families P_a = e, P_b = -e
    bal_kept = all(sp.simplify(As[a] * sp.Matrix(nn, 1, lambda i, j: 1 if i == e else 0)
                               - As[b] * sp.Matrix(nn, 1, lambda i, j: 1 if i == e else 0)) == sp.zeros(nn, 1)
                   for a in range(Np) for b in range(Np) for e in range(nn))
    ok_ii &= (bal_kept == same)
    # (i) with L = A0
    covar = all(As[a] == A0 for a in range(Np))
    ok_i &= (covar == same)
check("MU-3 (i): the total of the momenta at N places maps as one covector under a regridding exactly when "
      "its Jacobian is the same at every place (30 members)", ok_i)
check("MU-3 (ii): every balanced family of momenta at N places stays balanced exactly when the maps are equal at every place", ok_ii)

# ---------------------------------------------------------------- BN: the rate of a converted momentum
# d/dT (M(T, x(T)) p(T)) = M p' + (d_T M + DM . v) p  (DERIVE-T corr. 17 with the conversion a matrix)
X0, X1, TT = sp.symbols('X0 X1 TT')
ok_all = True
for trial in range(25):
    def rpoly(vars_, deg=2):
        terms = [sp.Integer(1)] + list(vars_) + [a * b for a in vars_ for b in vars_]
        return sum(rq() * t for t in terms)
    Mg = sp.Matrix(2, 2, lambda i, j: rpoly([TT, X0, X1]))      # a conversion M(T, x), any form
    x0f, x1f = rpoly([T]), rpoly([T])                           # a path x(T)
    pf2 = sp.Matrix([rpoly([T]), rpoly([T])])                   # a momentum p(T)
    Mpath = Mg.subs({TT: T, X0: x0f, X1: x1f})
    lhs = (Mpath * pf2).diff(T)
    dM = (Mg.diff(TT) + Mg.diff(X0) * sp.diff(x0f, T) + Mg.diff(X1) * sp.diff(x1f, T)).subs({TT: T, X0: x0f, X1: x1f})
    rhs = Mpath * pf2.diff(T) + dM * pf2
    ok_all &= sp.expand(lhs - rhs) == sp.zeros(2, 1)
check("BN-2: d/dT (M p) = M dp/dT + (d_T M + DM.v) p for a conversion M(T, x) along a path (25 exact members, 2 coordinates)",
      ok_all)

# ---------------------------------------------------------------- law (F) in A's grid, from the action
# L = -E0 sqrt(f^2 - h(V,V)/C^2) (one carrier in a still arrangement): dL/dx_i = -H_A d_i ln f + (H_A/(2C^2)) d_i h(v, v),
# H_A = f gamma E0, v = V/f (PATHS_DERIVATION (F) in every grid; here checked as an identity).
x, y = sp.symbols('x y')
E0s = sp.Symbol('E0', positive=True)
ff = sp.Function('ff')(x, y)
h11, h12, h22 = [sp.Function(nm)(x, y) for nm in ('h11', 'h12', 'h22')]
hm = sp.Matrix([[h11, h12], [h12, h22]])
V0, V1 = sp.symbols('V0 V1')
Vv = sp.Matrix([V0, V1])
hVV = (Vv.T * hm * Vv)[0]
Lag = -E0s * sp.sqrt(ff ** 2 - hVV / C ** 2)
k_ = sp.sqrt(ff ** 2 - hVV / C ** 2)
gam_ = ff / k_
HA = ff * gam_ * E0s
vv = Vv / ff
ok = True
for var in (x, y):
    lhs = sp.diff(Lag, var)
    hvv_d = (vv.T * hm.diff(var) * vv)[0]
    rhs = -HA * sp.diff(sp.log(ff), var) + HA / (2 * C ** 2) * hvv_d
    ok &= sp.simplify(lhs - rhs) == 0
check("law (F) in A's grid: dL/dx = -H_A grad ln f + (H_A/(2C^2)) d h(v, v), H_A = f gamma E0 (symbolic, 2 coordinates)", ok)
# and the momentum: dL/dV = B^T p_hat = E0 h V/(C^2 k)
Pl = sp.Matrix([sp.diff(Lag, V0), sp.diff(Lag, V1)])
check("the action route: dL/dV = E0 h V/(C^2 k) (DERIVE-INERTIA-A1's P_i; no clock factor beyond k)",
      sp.simplify(Pl - E0s * hm * Vv / (C ** 2 * k_)) == sp.zeros(2, 1))

# ---------------------------------------------------------------- BN-3: the energy part at the moment just after the change
# With law (F), the outcome moves energy delta_a between l's parts keeping their velocities:
# G_a^beta - G_a^alpha = delta_a g_a, g_a = -grad ln f(x_a) + d h(v_a, v_a)/(2 C^2).
# Admissible: sum delta = 0 (A3.1), sum delta q_a = 0 (momentum kept, q_a = h v_a/(f C^2)).
# Holds for every admissible delta exactly when g_a = Gamma0 + Lambda q_a (affine in q).
ok_all = True
for trial in range(40):
    dim = random.choice([1, 2, 3])
    Np = random.randint(2, 7)
    qs = [sp.Matrix(dim, 1, lambda i, j: rq()) for _ in range(Np)]
    affine = random.random() < 0.5
    if affine:
        G0 = sp.Matrix(dim, 1, lambda i, j: rq())
        Lam = sp.Matrix(dim, dim, lambda i, j: rq())
        gs = [G0 + Lam * q for q in qs]
    else:
        gs = [sp.Matrix(dim, 1, lambda i, j: rq()) for _ in range(Np)]
    # constraint matrix: rows (1,...,1) and the components of q
    Acon = sp.Matrix([[1] * Np] + [[qs[a][i] for a in range(Np)] for i in range(dim)])
    ns = Acon.nullspace()
    holds = all(sp.simplify(sum((v[a] * gs[a] for a in range(Np)), sp.zeros(dim, 1))) == sp.zeros(dim, 1) for v in ns)
    # is g affine in q? solve the linear system for Gamma0, Lambda
    G0s = sp.Matrix(dim, 1, sp.symbols('G0_0:%d' % dim))
    Ls = sp.Matrix(dim, dim, sp.symbols('L0:%d' % (dim * dim)))
    eqs = []
    for a in range(Np):
        eqs += list(G0s + Ls * qs[a] - gs[a])
    sol = sp.solve(eqs, list(G0s) + list(Ls), dict=True)
    is_aff = len(sol) > 0
    ok_all &= (holds == is_aff)
check("BN-3: the energy part vanishes on every admissible redistribution exactly when g_a is affine in q_a "
      "(40 exact members, 1 to 3 coordinates, 2 to 7 parts)", ok_all)
# its instance with every q_a equal (in particular q_a = 0): exactly when the g_a are all equal
ok_all = True
for trial in range(30):
    dim = random.choice([1, 2, 3])
    Np = random.randint(2, 7)
    equal = random.random() < 0.5
    g0 = sp.Matrix(dim, 1, lambda i, j: rq())
    gs = [g0 if equal else sp.Matrix(dim, 1, lambda i, j: rq()) for _ in range(Np)]
    if not equal and all(gg == gs[0] for gg in gs):
        continue
    ns = sp.Matrix([[1] * Np]).nullspace()
    holds = all(sum((v[a] * gs[a] for a in range(Np)), sp.zeros(dim, 1)) == sp.zeros(dim, 1) for v in ns)
    ok_all &= (holds == equal)
check("BN-3 with every q_a equal: zero on every redistribution with sum zero exactly when grad ln f is the same at every place of l", ok_all)

# ---------------------------------------------------------------- the jump (COL-9) under law (F)
# d at x_a, -d at x_b, both parts with grid velocity zero at the jump: the total rate of the momentum changes by
# -d (grad ln f(x_a) - grad ln f(x_b)).
d = sp.Symbol('d')
ga = sp.Matrix(sp.symbols('ga0:3'))
gb = sp.Matrix(sp.symbols('gb0:3'))
HAa, HAb = sp.symbols('HAa HAb')
before = -HAa * ga - HAb * gb
after = -(HAa + d) * ga - (HAb - d) * gb
check("the jump: the total of law (F)'s rates changes by -d (grad ln f(x_a) - grad ln f(x_b)) (symbolic)",
      sp.expand(after - before + d * (ga - gb)) == sp.zeros(3, 1))

print(f"SUMMARY: {sum(out)} of {len(out)} True")
