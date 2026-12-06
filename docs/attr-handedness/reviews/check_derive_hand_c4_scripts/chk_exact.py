# chk_exact.py: CHECK-DERIVE-HAND-C4, the checker's own exact checks (written independently of
# the deriver's c4_checks.py; that file is used only to compare outputs).
#
# Exact rational arithmetic throughout (sympy Rational / Matrix, plus sympy symbols where an identity
# is checked symbolically). Rational velocities with rational gamma: kappa = q^2 (q rational > 0),
# beta = 2 tau/(1 + tau^2), gamma = (1 + tau^2)/(1 - tau^2), direction = inverse stereographic image
# of a rational point, u = (beta/q) n. kappa = 0 is checked separately (gamma = 1).
# Every random draw tests an identity; no number enters any statement.
import random
import sys
import sympy as sp
from sympy import Rational as R, Matrix, eye, zeros

random.seed(6122026)
results = []


def check(name, ok):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name)


def rq(lo=-3, hi=3, den=7):
    return R(random.randint(lo * den, hi * den), den)


def unit_rational(n):
    """A rational unit vector in n coordinates (inverse stereographic projection)."""
    if n == 1:
        return Matrix([random.choice([1, -1])])
    p = [rq() for _ in range(n - 1)]
    s = sum(x * x for x in p)
    v = [2 * x / (s + 1) for x in p] + [(s - 1) / (s + 1)]
    return Matrix(v)


def rand_tau():
    while True:
        t = R(random.randint(-29, 29), 31)
        if t != 0:
            return t


def velocity(n, q):
    """(u, gamma, tau, nhat) with kappa = q^2, kappa|u|^2 = beta^2 < 1, gamma rational."""
    t = rand_tau()
    beta = 2 * t / (1 + t * t)
    gam = (1 + t * t) / (1 - t * t)
    nh = unit_rational(n)
    return (beta / q) * nh, gam, t, nh


def dot(a, b):
    return (a.T * b)[0, 0]


def B(kappa, u, gam):
    """The change along the line of u (passive, O -> O_u), as the derivation's Section 3 writes it:
    t' = gam (t - kappa u.x), x' = x + (kappa gam^2/(1+gam)) (u.x) u - gam t u."""
    n = u.shape[0]
    k = kappa * gam ** 2 / (1 + gam)
    M = zeros(n + 1, n + 1)
    M[0, 0] = gam
    for j in range(n):
        M[0, j + 1] = -gam * kappa * u[j]
        M[j + 1, 0] = -gam * u[j]
        for l in range(n):
            M[j + 1, l + 1] = (1 if j == l else 0) + k * u[j] * u[l]
    return M


def Rt(Q):
    n = Q.shape[0]
    M = eye(n + 1)
    M[1:, 1:] = Q
    return M


def Gform(kappa, n):
    return sp.diag(1, *([-kappa] * n))


def gamma_of(kappa, w):
    """gamma(w) when it is rational: from 1/(1 - kappa|w|^2) being a rational square."""
    g2 = 1 / (1 - kappa * dot(w, w))
    g = sp.sqrt(g2)
    return sp.nsimplify(g)


def cayley_orth(n, det_minus=False):
    """A rational orthogonal matrix (Cayley transform of a rational skew matrix); with det_minus,
    composed with a rational reflection (det -1)."""
    S = zeros(n, n)
    for i in range(n):
        for j in range(i + 1, n):
            a = rq(-2, 2, 5)
            S[i, j] = a
            S[j, i] = -a
    Q = (eye(n) - S) * (eye(n) + S).inv()
    if det_minus:
        v = Matrix([rq() for _ in range(n)])
        while dot(v, v) == 0:
            v = Matrix([rq() for _ in range(n)])
        H = eye(n) - 2 * v * v.T / dot(v, v)
        Q = H * Q
    return Q


def is_turn_block(M):
    n = M.shape[0] - 1
    ok = all(M[0, j] == (1 if j == 0 else 0) for j in range(n + 1))
    ok = ok and all(M[j, 0] == (1 if j == 0 else 0) for j in range(n + 1))
    Q = M[1:, 1:]
    return ok and (Q.T * Q == eye(n)), Q


# ------------------------------------------------------------------------------------------
# X1. The change along a line: keeps F, det 1, inverse is the change at -u (every n, every kappa)
# ------------------------------------------------------------------------------------------
ok_keep = ok_det = ok_inv = True
for n in range(1, 9):
    for _ in range(6):
        q = R(random.randint(1, 40), random.randint(1, 13))
        kappa = q * q
        u, g, _, _ = velocity(n, q)
        Bu = B(kappa, u, g)
        G = Gform(kappa, n)
        ok_keep &= (Bu.T * G * Bu == G)
        ok_det &= (Bu.det() == 1)
        ok_inv &= (B(kappa, -u, g) * Bu == eye(n + 1))
    # kappa = 0 (gamma = 1)
    u0 = Matrix([rq() for _ in range(n)])
    B0 = B(0, u0, 1)
    ok_keep &= (B0.T * Gform(0, n) * B0 == Gform(0, n))
    ok_det &= (B0.det() == 1)
    ok_inv &= (B(0, -u0, 1) * B0 == eye(n + 1))
check("X1 B(u) keeps t^2 - kappa|x|^2, det B(u) = 1, B(-u)B(u) = 1; n = 1..8, kappa = 0 and kappa = q^2", ok_keep and ok_det and ok_inv)

# ------------------------------------------------------------------------------------------
# X2. Turn covariance (1.1) for every Q in O(n), reflections included; the reflection of Step 1
# that takes e to u-hat, and (1.2)
# ------------------------------------------------------------------------------------------
ok_cov = ok_refl = True
for n in range(2, 7):
    for trial in range(4):
        q = R(random.randint(1, 30), random.randint(1, 9))
        kappa = q * q
        u, g, _, nh = velocity(n, q)
        Q = cayley_orth(n, det_minus=bool(trial % 2))
        ok_cov &= (Rt(Q) * B(kappa, u, g) * Rt(Q).inv() == B(kappa, Q * u, g))
        e = unit_rational(n)
        speed = sp.sqrt(dot(u, u))
        ok_refl &= bool(speed.is_rational)
        uh = u / speed
        if e != uh:
            d = e - uh
            H = eye(n) - 2 * d * d.T / dot(d, d)
            ok_refl &= (H * e == uh) and (H.T * H == eye(n))
            ok_refl &= (B(kappa, u, g) == Rt(H) * B(kappa, speed * e, g) * Rt(H).inv())
check("X2 R(Q)B(u)R(Q)^-1 = B(Qu) for rational Q in O(n), det +-1, n = 2..6 (1.1)", ok_cov)
check("X2 Step 1's reflection takes e to u-hat, is orthogonal, and B(u) = R(H)B(|u|e)R(H)^-1 (1.2)", ok_refl)

# ------------------------------------------------------------------------------------------
# X3. Theorem 2: B(u2)B(u1) = R(Q)B(w), w by (2.2), gamma(w) by (2.3), Q in SO(n), Q = 1 off the
# plane, the angle (2.4) and its sense; the other order; every n = 1..7, kappa = q^2
# ------------------------------------------------------------------------------------------
ok_w = ok_gw = ok_Q = ok_det = ok_off = ok_cos = ok_sense = ok_order = ok_ceiling = True
count_planar = 0
for n in range(1, 8):
    for _ in range(8):
        q = R(random.randint(1, 30), random.randint(1, 9))
        kappa = q * q
        u1, g1, t1, n1 = velocity(n, q)
        u2, g2, t2, n2 = velocity(n, q)
        L = B(kappa, u2, g2) * B(kappa, u1, g1)
        # (2.2) and (2.3)
        dot12 = dot(u1, u2)
        w = (u1 + u2 / g1 + (kappa * g1 / (1 + g1)) * dot12 * u1) / (1 + kappa * dot12)
        gw = g1 * g2 * (1 + kappa * dot12)
        ok_ceiling &= (kappa * dot(w, w) < 1) and (gw > 0)
        ok_gw &= (gw ** 2 * (1 - kappa * dot(w, w)) == 1)
        # w is the velocity O reads for O2: L^-1 (1,0) = gw (1, w)
        h = L.inv() * Matrix([1] + [0] * n)
        ok_w &= (h[0] == gw) and all(h[j + 1] == gw * w[j] for j in range(n))
        M = L * B(kappa, -w, gw)
        okb, Q = is_turn_block(M)
        ok_Q &= okb
        ok_det &= (Q.det() == 1)
        # identity off the plane of u1, u2
        if n >= 3:
            z = Matrix([rq() for _ in range(n)])
            e1 = u1
            z = z - dot(z, e1) / dot(e1, e1) * e1
            p2 = u2 - dot(u2, e1) / dot(e1, e1) * e1
            if dot(p2, p2) != 0:
                z = z - dot(z, p2) / dot(p2, p2) * p2
            ok_off &= (Q * z == z) and (dot(z, u1) == 0) and (dot(z, u2) == 0)
        # angle and sense, in the plane (n >= 2, lines different)
        if n >= 2:
            # tau_i carry the sign of the speed; put the sign into the direction instead
            tau1, d1 = (t1, n1) if t1 > 0 else (-t1, -n1)
            tau2, d2 = (t2, n2) if t2 > 0 else (-t2, -n2)
            ca = dot(d1, d2)
            s2a = 1 - ca * ca
            if s2a != 0:
                count_planar += 1
                T2 = tau1 ** 2 * tau2 ** 2 * s2a / (1 + tau1 * tau2 * ca) ** 2
                cth = (1 - T2) / (1 + T2)
                # sin(theta) sin(alpha) = 2 T sin(alpha)/(1 + T^2), rational
                sth_sa = 2 * tau1 * tau2 * s2a / ((1 + tau1 * tau2 * ca) * (1 + T2))
                ok_cos &= (Q.trace() == (n - 2) + 2 * cth)
                ok_cos &= (dot(Q * d1, d1) == cth)
                # sense: Q d1 = cos(theta) d1 + sin(theta) e_perp, e_perp the unit in the plane
                # toward d2; so (Q d1).d2 = cos(theta) cos(alpha) + sin(theta) sin(alpha)
                ok_sense &= (dot(Q * d1, d2) == cth * ca + sth_sa)
        # the other order: B(u1)B(u2) gives u2 (+) u1 = Q (u1 (+) u2), same gamma
        L21 = B(kappa, u1, g1) * B(kappa, u2, g2)
        h21 = L21.inv() * Matrix([1] + [0] * n)
        w21 = Matrix([h21[j + 1] / h21[0] for j in range(n)])
        ok_order &= (h21[0] == gw) and (w21 == Q * w)
check("X3 (2.2): L^-1(1,0) = gamma(w)(1, w) with w = [u1 + u2/g1 + (kappa g1/(1+g1))(u1.u2)u1]/(1 + kappa u1.u2), n = 1..7", ok_w)
check("X3 (2.3): gamma(w) = g1 g2 (1 + kappa u1.u2) and gamma(w)^2 (1 - kappa|w|^2) = 1; kappa|w|^2 < 1", ok_gw and ok_ceiling)
check("X3 (2.1): L B(w)^-1 = R(Q) with Q orthogonal, det Q = 1, every n = 1..7", ok_Q and ok_det)
check("X3 Theorem 2 (c): Q z = z for every z orthogonal to u1 and u2 (n >= 3)", ok_off)
check(f"X3 (2.4): trace Q = n - 2 + 2 cos(theta), cos(theta) = (1 - T^2)/(1 + T^2), T = tau1 tau2 sin a/(1 + tau1 tau2 cos a) ({count_planar} draws)", ok_cos)
check("X3 (2.4) sense: Q turns u1 toward u2 by +theta: (Q u1-hat).u2-hat = cos(theta)cos(a) + sin(theta)sin(a)", ok_sense)
check("X3 Theorem 2 (f): B(u1)B(u2) has the same gamma and the velocity Q(u1 (+) u2)", ok_order)

# ------------------------------------------------------------------------------------------
# X4. kappa = 0 and collinear changes: Q = 1; the one-line instance (addVel_line)
# ------------------------------------------------------------------------------------------
ok0 = ok_col = ok_line = True
for n in range(1, 7):
    a1 = Matrix([rq() for _ in range(n)])
    a2 = Matrix([rq() for _ in range(n)])
    ok0 &= (B(0, a2, 1) * B(0, a1, 1) == B(0, a1 + a2, 1))
    w0 = (a1 + a2 / 1 + (0 * 1 / (1 + 1)) * dot(a1, a2) * a1) / (1 + 0)
    ok0 &= (w0 == a1 + a2)
    q = R(random.randint(1, 30), random.randint(1, 9))
    kappa = q * q
    u1, g1, t1, n1 = velocity(n, q)
    # u2 on the same line (either sense), rational gamma
    t2 = rand_tau()
    beta2 = 2 * t2 / (1 + t2 * t2)
    g2 = (1 + t2 * t2) / (1 - t2 * t2)
    u2 = (beta2 / q) * n1
    L = B(kappa, u2, g2) * B(kappa, u1, g1)
    d12 = dot(u1, u2)
    w = (u1 + u2 / g1 + (kappa * g1 / (1 + g1)) * d12 * u1) / (1 + kappa * d12)
    gw = g1 * g2 * (1 + kappa * d12)
    ok_col &= (L == B(kappa, w, gw))
    v1 = dot(u1, n1)
    v2 = dot(u2, n1)
    ok_line &= (w == ((v1 + v2) / (1 + kappa * v1 * v2)) * n1)
check("X4 kappa = 0: B(u2)B(u1) = B(u1 + u2) and (2.2) gives u1 + u2 (no turn)", ok0)
check("X4 collinear (either sense): B(u2)B(u1) = B(w) exactly, Q = 1", ok_col)
check("X4 one line: w = ((v1 + v2)/(1 + kappa v1 v2)) e (SR-L7's composition; addVel_line)", ok_line)

# ------------------------------------------------------------------------------------------
# X5. The transitive argument: a chain of N changes and turns is one change along one line and a
# turn, with (Q, w) read from Lambda^-1 (1, 0)
# ------------------------------------------------------------------------------------------
ok_chain = True
for n in (2, 3, 4, 5):
    for _ in range(3):
        q = R(random.randint(1, 20), random.randint(1, 7))
        kappa = q * q
        Lam = eye(n + 1)
        for k in range(7):
            if k % 3 == 2:
                Lam = Rt(cayley_orth(n, det_minus=bool(random.randint(0, 1)))) * Lam
            else:
                u, g, _, _ = velocity(n, q)
                Lam = B(kappa, u, g) * Lam
        h = Lam.inv() * Matrix([1] + [0] * n)
        a = h[0]
        w = Matrix([h[j + 1] / a for j in range(n)])
        ok_chain &= (a > 0) and (a ** 2 * (1 - kappa * dot(w, w)) == 1)
        okb, Q = is_turn_block(Lam * B(kappa, -w, a))
        ok_chain &= okb
check("X5 every chain of 7 changes and turns (reversals included) is R(Q)B(w), n = 2..5", ok_chain)

# ------------------------------------------------------------------------------------------
# X6. The converse (3.3), tested on form keepers that are NOT built from changes along lines:
# Cayley transforms of kappa-skew matrices. And what fails without kappa > 0 or without linearity.
# ------------------------------------------------------------------------------------------
ok_conv = True
tested = 0
for n in (1, 2, 3, 4, 5):
    for _ in range(6):
        q = R(random.randint(1, 20), random.randint(1, 7))
        kappa = q * q
        G = Gform(kappa, n)
        S = zeros(n + 1, n + 1)
        for i in range(n + 1):
            for j in range(i + 1, n + 1):
                a = rq(-1, 1, 6)
                S[i, j] = a
                S[j, i] = -a
        K = G.inv() * S                       # G K is skew, so the Cayley transform keeps G
        if (eye(n + 1) - K).det() == 0:
            continue
        Lam = (eye(n + 1) - K).inv() * (eye(n + 1) + K)
        assert Lam.T * G * Lam == G
        if Lam[0, 0] <= 0:
            continue
        tested += 1
        h = Lam.inv() * Matrix([1] + [0] * n)
        a = h[0]
        w = Matrix([h[j + 1] / a for j in range(n)])
        ok_conv &= (a > 0) and (kappa * dot(w, w) < 1) and (a ** 2 * (1 - kappa * dot(w, w)) == 1)
        okb, Q = is_turn_block(Lam * B(kappa, -w, a))
        ok_conv &= okb
check(f"X6 (3.3): every linear form keeper with positive time part (Cayley-built, {tested} draws, n = 1..5) is R(Q)B(w)", ok_conv and tested > 10)

# kappa = 0: the linear maps that keep t^2 and the direction of time include (t, x) -> (t, M x)
# with M not orthogonal; such a map is not R(Q)B(w)
n = 3
M = Matrix([[2, 1, 0], [0, 1, 0], [0, 0, 3]])
Lam = sp.diag(1, 1, 1, 1)
Lam[1:, 1:] = M
keeps0 = all(sp.expand((Lam * Matrix(sp.symbols('t x y z')))[0] ** 2 - sp.symbols('t') ** 2) == 0 for _ in [0])
h = Lam.inv() * Matrix([1, 0, 0, 0])
w = Matrix([h[j + 1] / h[0] for j in range(3)])
okb, Q = is_turn_block(Lam * B(0, -w, 1))
check("X6 kappa = 0: (t, x) -> (t, Mx) with M not orthogonal keeps t^2 and the time direction and is NOT R(Q)B(w): the converse needs kappa > 0", keeps0 and not okb)

# Without linearity: N(X) = B(phi(X)) X with phi continuous keeps F at every X and keeps the time
# direction of (1,0), but is not additive. So "exactly the maps that keep F" needs linearity.
q = R(1)
kappa = q * q
n = 2
def phi_change(X):
    # tau(X) = x1^2/(2(1 + x1^2)) is continuous and rational at rational points; |tau| < 1/2
    x1 = X[1]
    tau = x1 ** 2 / (2 * (1 + x1 ** 2))
    beta = 2 * tau / (1 + tau ** 2)
    gam = (1 + tau ** 2) / (1 - tau ** 2)
    u = Matrix([beta, 0])
    return B(kappa, u, gam) * X
Xs = [Matrix([rq(), rq(), rq()]) for _ in range(12)]
keepsF = all(sp.simplify(((phi_change(X)).T * Gform(kappa, 2) * phi_change(X))[0, 0]
                         - (X.T * Gform(kappa, 2) * X)[0, 0]) == 0 for X in Xs)
X, Y = Matrix([1, 1, 0]), Matrix([0, 2, 1])
nonadd = (phi_change(X + Y) != phi_change(X) + phi_change(Y))
timefwd = phi_change(Matrix([1, 0, 0]))[0] > 0
check("X6 without linearity: X -> B(phi(X))X (phi continuous) keeps F at every X and the time direction, and is not additive", keepsF and nonadd and timefwd)

# ------------------------------------------------------------------------------------------
# X7. The equivalence found by the check: given hSR1, hturn, hcomp (which give G inside C),
# (hrest and hvel) hold exactly when C lies inside G. Witnesses that each excluded map is excluded
# by hrest or hvel alone, and not by hSR1, hturn, hcomp: the set of ALL invertible linear maps meets
# hSR1, hturn, hcomp and contains them.
# ------------------------------------------------------------------------------------------
q = R(1, 2)
kappa = q * q
G = Gform(kappa, 3)
t, x, y, z = sp.symbols('t x y z')
Xv = Matrix([t, x, y, z])
F = lambda V: sp.expand(V[0] ** 2 - kappa * (V[1] ** 2 + V[2] ** 2 + V[3] ** 2))
c_scale = sp.diag(2, 1, 1, 1)                                 # a clock of another rate
c_sync = eye(4); c_sync[0, 1] = R(1, 3)                       # another synchronization
c_ruler = sp.diag(1, 2, 1, 1)                                 # a ruler of another length
c_swap = Matrix([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
def hrest_holds(c):
    v = c * Matrix([1, 0, 0, 0])
    if any(v[j] != 0 for j in (1, 2, 3)):
        return True                                           # hypothesis of hrest not met
    okb, _ = is_turn_block(c)
    return okb
def hvel_holds(c):
    h = c.inv() * Matrix([1, 0, 0, 0])
    if h[0] <= 0:
        return False
    w = Matrix([h[j] / h[0] for j in (1, 2, 3)])
    return kappa * dot(w, w) < 1
witness = []
for name, c in (("clock rate", c_scale), ("synchronization", c_sync), ("ruler", c_ruler), ("swap of t and x", c_swap)):
    keeps = (F(c * Xv) == F(Xv))
    witness.append((name, keeps, hrest_holds(c), hvel_holds(c)))
    print(f"   {name}: keeps F {keeps}; hrest {hrest_holds(c)}; hvel {hvel_holds(c)}")
check("X7 each map that breaks F is excluded by hrest or by hvel (clock rate, synchronization, ruler: hrest; swap: hvel)",
      all((not k) and (not (hr and hv)) for _, k, hr, hv in witness)
      and witness[1][2] is False and witness[3][3] is False)

# ------------------------------------------------------------------------------------------
# X8. The brackets (3.6), (3.7), from the derivatives of the changes themselves, kappa symbolic;
# n = 3 with epsilon, and n = 4 in the plane form [k_i, k_j] = -kappa r_ij
# ------------------------------------------------------------------------------------------
kap = sp.symbols('kappa', positive=True)
v = sp.symbols('v', real=True)
def Bsym(n, i, vv):
    """B(vv e_i) with kappa symbolic."""
    g = 1 / sp.sqrt(1 - kap * vv ** 2)
    u = Matrix([vv if j == i else 0 for j in range(n)])
    return B(kap, u, g)
def rot_gen(n, i, j):
    """Active turn generator in the plane (i, j): e_i -> e_j."""
    M = zeros(n + 1, n + 1)
    M[j + 1, i + 1] = 1
    M[i + 1, j + 1] = -1
    return M
def comm(A, Bm):
    return sp.simplify(A * Bm - Bm * A)
ok3 = True
n = 3
k = [sp.simplify(sp.diff(Bsym(n, i, -v), v).subs(v, 0)) for i in range(3)]   # active sense
r = [rot_gen(n, 1, 2), rot_gen(n, 2, 0), rot_gen(n, 0, 1)]                     # right-hand about i
eps = sp.LeviCivita
for i in range(3):
    for j in range(3):
        ok3 &= comm(r[i], r[j]) == sum((eps(i, j, l) * r[l] for l in range(3)), zeros(4, 4))
        ok3 &= comm(r[i], k[j]) == sum((eps(i, j, l) * k[l] for l in range(3)), zeros(4, 4))
        ok3 &= comm(k[i], k[j]) == sp.simplify(-kap * sum((eps(i, j, l) * r[l] for l in range(3)), zeros(4, 4)))
check("X8 (3.6) from the derivatives of B: [r_i,r_j] = e r_k, [r_i,k_j] = e k_k, [k_i,k_j] = -kappa e r_k (n = 3, kappa symbolic)", ok3)
J = [sp.I * x for x in r]
Kk = [sp.I * x / sp.sqrt(kap) for x in k]
ok37 = True
for i in range(3):
    for j in range(3):
        ok37 &= comm(J[i], J[j]) == sp.simplify(sp.I * sum((eps(i, j, l) * J[l] for l in range(3)), zeros(4, 4)))
        ok37 &= comm(J[i], Kk[j]) == sp.simplify(sp.I * sum((eps(i, j, l) * Kk[l] for l in range(3)), zeros(4, 4)))
        ok37 &= comm(Kk[i], Kk[j]) == sp.simplify(-sp.I * sum((eps(i, j, l) * J[l] for l in range(3)), zeros(4, 4)))
check("X8 (3.7) with J = i r, K = i k/sqrt(kappa)", ok37)
n = 4
k4 = [sp.simplify(sp.diff(Bsym(n, i, -v), v).subs(v, 0)) for i in range(4)]
ok4 = all(comm(k4[i], k4[j]) == sp.simplify(-kap * rot_gen(n, i, j)) for i in range(4) for j in range(4) if i != j)
check("X8 n = 4: [k_i, k_j] = -kappa r_ij (r_ij the turn from e_i toward e_j): the bracket for every n", ok4)
# the doublet's matrices satisfy (3.7) for s = +1 and s = -1
sx = Matrix([[0, 1], [1, 0]]); sy = Matrix([[0, -sp.I], [sp.I, 0]]); sz = Matrix([[1, 0], [0, -1]])
sig = [sx, sy, sz]
okd = True
for s in (1, -1):
    Jd = [x / 2 for x in sig]
    Kd = [s * sp.I * x / 2 for x in sig]
    for i in range(3):
        for j in range(3):
            okd &= sp.simplify(Jd[i] * Kd[j] - Kd[j] * Jd[i] - sp.I * sum((eps(i, j, l) * Kd[l] for l in range(3)), zeros(2, 2))) == zeros(2, 2)
            okd &= sp.simplify(Kd[i] * Kd[j] - Kd[j] * Kd[i] + sp.I * sum((eps(i, j, l) * Jd[l] for l in range(3)), zeros(2, 2))) == zeros(2, 2)
check("X8 J = sigma/2, K = s(i/2)sigma obey (3.7) for s = +1 and s = -1", okd)

# ------------------------------------------------------------------------------------------
# X9. The mirror: P B(u) P = B(-u); every mirror R = -Q (det -1) carries the change generators to
# minus the turned ones and keeps the turn generators up to the same turn
# ------------------------------------------------------------------------------------------
okm = True
q = R(3, 2); kappa = q * q
for _ in range(5):
    u, g, _, _ = velocity(3, q)
    P = sp.diag(1, -1, -1, -1)
    okm &= (P * B(kappa, u, g) * P == B(kappa, -u, g))
    Q = cayley_orth(3)
    Rm = -Q
    for i in range(3):
        # Ad_R(k_i) = -sum_j Q_ji k_j (k evaluated at kappa) ; Ad_R(r_i) = + sum_j Q_ji r_j
        ki = [kk.subs(kap, kappa) for kk in k]
        lhs = Rt(Rm) * ki[i] * Rt(Rm).inv()
        rhs = -sum((Q[j, i] * ki[j] for j in range(3)), zeros(4, 4))
        okm &= (sp.simplify(lhs - rhs) == zeros(4, 4))
        lhs = Rt(Rm) * r[i] * Rt(Rm).inv()
        rhs = sum((Q[j, i] * r[j] for j in range(3)), zeros(4, 4))
        okm &= (sp.simplify(lhs - rhs) == zeros(4, 4))
check("X9 P B(u) P = B(-u); every mirror -Q reverses the change generators and keeps the turn generators, each up to the turn Q", okm)

# ------------------------------------------------------------------------------------------
# X10. Step 6 (6c): D = diag(a, lam O) carries B_kappa(u) to B_kappa'(u'), kappa' = kappa a^2/lam^2,
# u' = (lam/a) O u; with a = 1/f, kappa' = kappa/(f^2 lam^2), so C' = C f lam. Invariant quadratic
# forms of the conjugated changes: only multiples of F o D^-1 (n = 1..4); isotropic exactly when
# D's space part is a multiple of an isometry.
# ------------------------------------------------------------------------------------------
okD = True
for _ in range(6):
    q = R(random.randint(1, 20), random.randint(1, 7)); kappa = q * q
    u, g, _, _ = velocity(3, q)
    f = R(random.randint(1, 30), random.randint(1, 30)); a = 1 / f
    lam = R(random.randint(1, 30), random.randint(1, 30))
    O = cayley_orth(3, det_minus=bool(random.randint(0, 1)))
    D = sp.diag(a, 1, 1, 1); D[1:, 1:] = lam * O
    kp = kappa * a ** 2 / lam ** 2
    up = (lam / a) * (O * u)
    okD &= (D * B(kappa, u, g) * D.inv() == B(kp, up, g))
    okD &= (kp == kappa / (f ** 2 * lam ** 2))
check("X10 D B_kappa(u) D^-1 = B_kappa'(u'), kappa' = kappa a^2/lam^2 = kappa/(f^2 lam^2) with a = 1/f", okD)

def invariant_forms(gens, n):
    syms = sp.symbols(f'm0:{(n + 1) * (n + 1)}')
    Msym = Matrix(n + 1, n + 1, syms)
    Msym = (Msym + Msym.T) / 2
    eqs = []
    for X in gens:
        eqs += list(X.T * Msym + Msym * X)
    sol = sp.linsolve(eqs, syms)
    sol = list(sol)[0]
    Msol = Matrix(n + 1, n + 1, list(sol))
    Msol = (Msol + Msol.T) / 2
    free = sorted(Msol.free_symbols, key=str)
    return Msol, free
okI = True
for n in (1, 2, 3, 4):
    kv = R(4, 9)
    gens = [k_.subs(kap, kv) for k_ in [sp.simplify(sp.diff(Bsym(n, i, -v), v).subs(v, 0)) for i in range(n)]]
    gens += [rot_gen(n, i, j) for i in range(n) for j in range(i + 1, n)]
    Msol, free = invariant_forms(gens, n)
    okI &= (len(free) == 1)
    # proportional to G
    c0 = Msol[0, 0]
    okI &= all(sp.simplify(Msol[i, j] - c0 * Gform(kv, n)[i, j]) == 0 for i in range(n + 1) for j in range(n + 1))
check("X10 the changes and turns keep, up to a factor, only t^2 - kappa|x|^2 (invariant symmetric forms: one dimension; n = 1..4)", okI)
# conjugated by D with an anisotropic space part: the only kept form is F o D^-1, not isotropic
n = 3; kv = R(1)
gens = [k_.subs(kap, kv) for k_ in k] + [r[0], r[1], r[2]]
D = sp.diag(1, 1, 2, 1)
gD = [D * X * D.inv() for X in gens]
Msol, free = invariant_forms(gD, n)
c0 = Msol[0, 0]
FD = D.inv().T * Gform(kv, 3) * D.inv()
prop = all(sp.simplify(Msol[i, j] - c0 * FD[i, j]) == 0 for i in range(4) for j in range(4))
iso = sp.simplify(Msol[1, 1] - Msol[2, 2]) == 0 and sp.simplify(Msol[1, 1] - Msol[3, 3]) == 0
check("X10 rulers converted differently by direction (diag(1,1,2,1)): the conjugated changes keep only F o D^-1, which is not of the form t^2 - k|x|^2", len(free) == 1 and prop and not iso)
# a time-space mixing D (not block diagonal) with isotropic rulers: the kept form has cross terms
D = sp.diag(1, 1, 1, 1); D[0, 1] = R(1, 2)
gD = [D * X * D.inv() for X in gens]
Msol, free = invariant_forms(gD, n)
check("X10 a conversion that mixes time and distance (block not diagonal) leaves no form t^2 - k|x|^2 even with isotropic rulers: (6c) needs D block diagonal",
      len(free) == 1 and sp.simplify(Msol[0, 1]) != 0)

# ------------------------------------------------------------------------------------------
# X11. The two-by-two form, exactly, over the Gaussian rationals: Lambda_A keeps F, positive time,
# det Lambda_A = |det A|^4 (= 1 on SL(2,C)), A and -A give one change, composition, and the polar
# decomposition of Lambda_A in rationals
# ------------------------------------------------------------------------------------------
I = sp.I
def herm(C, X):
    t_, x_, y_, z_ = X
    return Matrix([[C * t_ + z_, x_ - I * y_], [x_ + I * y_, C * t_ - z_]])
def read(C, H):
    t_ = sp.re(sp.simplify((H[0, 0] + H[1, 1]) / 2)) / C
    z_ = sp.re(sp.simplify((H[0, 0] - H[1, 1]) / 2))
    x_ = sp.re(sp.simplify((H[0, 1] + H[1, 0]) / 2))
    y_ = sp.re(sp.simplify((H[1, 0] - H[0, 1]) / (2 * I)))
    return Matrix([t_, x_, y_, z_])
def Lam_of(C, A):
    cols = []
    for j in range(4):
        e = [0, 0, 0, 0]; e[j] = 1
        cols.append(read(C, sp.expand(A * herm(C, e) * A.H)))
    return Matrix.hstack(*cols)
def gauss():
    return rq(-2, 2, 3) + I * rq(-2, 2, 3)
okA = True
C = R(3, 2); kappa = 1 / C ** 2
for _ in range(8):
    while True:
        a_, b_, c_ = gauss(), gauss(), gauss()
        if a_ != 0:
            break
    d_ = sp.expand((1 + b_ * c_) / a_)
    A = Matrix([[a_, b_], [c_, d_]])
    assert sp.simplify(A.det()) == 1
    LA = Lam_of(C, A)
    G = Gform(kappa, 3)
    okA &= (sp.simplify(LA.T * G * LA - G) == zeros(4, 4))
    okA &= (LA[0, 0] > 0) and (sp.simplify(LA.det()) == 1)
    okA &= (Lam_of(C, -A) == LA)
    h = LA.inv() * Matrix([1, 0, 0, 0])
    gw = h[0]; w = Matrix([h[j] / gw for j in (1, 2, 3)])
    okA &= gw > 0 and (gw ** 2 * (1 - kappa * dot(w, w)) == 1)
    okb, Q = is_turn_block(sp.simplify(LA * B(kappa, -w, gw)))
    okA &= okb and (Q.det() == 1)
    # composition
    while True:
        a2, b2, c2 = gauss(), gauss(), gauss()
        if a2 != 0:
            break
    A2 = Matrix([[a2, b2], [c2, sp.expand((1 + b2 * c2) / a2)]])
    okA &= (sp.simplify(Lam_of(C, A2 * A) - Lam_of(C, A2) * LA) == zeros(4, 4))
# det for A in GL(2): |det A|^4
A = Matrix([[2 + I, 1], [R(1, 3), 1 - I]])
okA &= sp.simplify(Lam_of(C, A).det() - sp.Abs(A.det()) ** 4) == 0
check("X11 X -> A X A^dag over the Gaussian rationals: keeps F, time part > 0, det = 1 (= |det A|^4), -A gives the same change, composes, and is R(Q)B(w) with Q in SO(3), exactly", okA)

print()
print(f"{sum(o for _, o in results)} of {len(results)} checks PASS")
sys.exit(0 if all(o for _, o in results) else 1)
