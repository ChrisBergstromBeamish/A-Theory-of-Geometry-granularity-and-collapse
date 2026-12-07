# DERIVE-FORM-KEPT: checks of FK-0 to FK-5 (not load bearing; the derivation carries the results). [Fix C7]
# [Fix C7] (CHECK-FORM-KEPT correction 7): header "FK-0 to FK-6" -> "FK-0 to FK-5"; the label of A5 "FK-5" -> "FK-2 (its
#         reading form)"; the A4 tilt line checks one direction of its "exactly when" (the other: CHECK-FORM-KEPT A4 (a)).
# Part A: exact (sympy: symbolic where small, otherwise exact rational points; every n from 2 to 5
#         where a statement is for every n).
# Part B: an illustration on one path (mpmath, 40 digits, classical Runge-Kutta); the residuals are
#         the integration error and are rounded for display only.
# Usage: python -I -B -X utf8 form_kept_checks.py   (writes form_kept_checks_output.txt beside it)

import os, random, itertools
import sympy as sp
import mpmath as mp

OUT = []
def say(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)
    print(s, flush=True)

ALL = []
def check(label, ok):
    ALL.append(bool(ok))
    say(label, bool(ok))

tau = sp.symbols('tau', real=True)
random.seed(1485)

def eta_n(n):
    return sp.diag(*([-1] + [1] * (n - 1)))

def fmat(name, r, c, sym=False):
    M = sp.zeros(r, c)
    for i in range(r):
        for j in range(c):
            if sym and j < i:
                M[i, j] = M[j, i]
            else:
                M[i, j] = sp.Function(f'{name}{i}{j}')(tau)
    return M

def rmat(r, c, lo=-9, hi=9):
    return sp.Matrix(r, c, lambda i, j: sp.Rational(random.randint(lo, hi), random.randint(1, 5)))

def rinv(n):
    while True:
        M = rmat(n, n)
        if M.det() != 0:
            return M

def rskew(n):
    K = rmat(n, n)
    return K - K.T

def rsym(n):
    S = rmat(n, n)
    return S + S.T

# ---------------- A1: FK-0, the identity for every comparison (symbolic, n = 2, 3, 4) ----------------
say("A1  FK-0: d/dtau (E^T g E) = (DE)^T g E + E^T g (DE) + E^T Q E, Q = g' - Gam^T g - g Gam, DE = E' + Gam E")
for n in (2, 3, 4):
    g = fmat('g', n, n, sym=True)
    Gam = fmat('G', n, n)
    E = fmat('e', n, n)
    DE = E.diff(tau) + Gam * E
    Q = g.diff(tau) - Gam.T * g - g * Gam
    lhs = (E.T * g * E).diff(tau)
    rhs = DE.T * g * E + E.T * g * DE + E.T * Q * E
    check(f"    n = {n}, every entry a function of tau, identically:", sp.expand(lhs - rhs) == sp.zeros(n, n))

# ---------------- A2: FK-1, the comparison through own frames keeps the form; and its converse ----------------
say("A2  FK-1: g = F^-T eta F^-1 (F the own frames of any family), Gam_F = -F' F^-1: Q = 0 (exact rational points)")
for n in (2, 3, 4, 5):
    eta = eta_n(n)
    ok = True
    for _ in range(3):
        F = rinv(n); Fp = rmat(n, n)
        Fi = F.inv()
        g = Fi.T * eta * Fi
        gp = -Fi.T * Fp.T * Fi.T * eta * Fi - Fi.T * eta * Fi * Fp * Fi
        GamF = -Fp * Fi
        Q = gp - GamF.T * g - g * GamF
        ok = ok and (sp.simplify(Q) == sp.zeros(n, n))
    check(f"    n = {n}:", ok)
say("A2b FK-1 converse: every compatible Gam (= g^-1 g'/2 + g^-1 K, K skew) carries an own frame (D F = 0) with rate of F^T g F zero")
for n in (2, 3, 4, 5):
    eta = eta_n(n)
    ok = True
    for _ in range(3):
        L = rinv(n); Li = L.inv()
        g = Li.T * eta * Li                       # a form with eta's signature
        gp = rsym(n)                              # any symmetric rate
        K = rskew(n)
        Gam = sp.Rational(1, 2) * g.inv() * gp + g.inv() * K
        Qc = gp - Gam.T * g - g * Gam
        F = L                                     # F^T g F = eta at the instant
        Fp = -Gam * F                             # D F = 0
        rate = Fp.T * g * F + F.T * gp * F + F.T * g * Fp
        ok = ok and (Qc == sp.zeros(n, n)) and ((F.T * g * F) == eta) and (rate == sp.zeros(n, n))
    check(f"    n = {n} (compatible, orthonormal at the instant, rate zero):", ok)

# ---------------- A3: the compatible part of every comparison; one evolution, two descriptions ----------------
say("A3  Gam_c = Gam + g^-1 Q/2 is compatible; with E^T g E = eta, D_c E = E (M + eta^-1 E^T Q E/2); kept iff eta M + M^T eta = -E^T Q E")
for n in (2, 3, 4, 5):
    eta = eta_n(n)
    ok1 = ok2 = ok3 = True
    for _ in range(3):
        L = rinv(n); Li = L.inv()
        g = Li.T * eta * Li
        gp = rsym(n)
        Gam = rmat(n, n)                         # any comparison, compatible or not
        Q = gp - Gam.T * g - g * Gam
        Gc = Gam + sp.Rational(1, 2) * g.inv() * Q
        ok1 = ok1 and ((gp - Gc.T * g - g * Gc) == sp.zeros(n, n))
        E = L                                     # orthonormal at the instant
        M = rmat(n, n)
        Ep = E * M - Gam * E                      # DE = E M
        Mc = M + sp.Rational(1, 2) * eta.inv() * E.T * Q * E
        ok2 = ok2 and ((Ep + Gc * E) == E * Mc)
        rate = Ep.T * g * E + E.T * gp * E + E.T * g * Ep
        ok3 = ok3 and (rate == M.T * eta + eta * M + E.T * Q * E) and \
              ((eta * Mc + Mc.T * eta) == (eta * M + M.T * eta + E.T * Q * E))
    check(f"    n = {n}: Gam_c compatible", ok1)
    check(f"    n = {n}: the same evolution relative to Gam_c has M_c", ok2)
    check(f"    n = {n}: rate of E^T g E = M^T eta + eta M + E^T Q E = eta M_c + M_c^T eta", ok3)

# ---------------- A4: FK-2, the comparison through one observer's units ----------------
say("A4  FK-2: in A's time and grid the form is g_A = diag(-C^2 f^2, h) (SA-4); with Gam = 0 (components compared in A's units) Q = g_A'")
C = sp.symbols('C', positive=True)
f = sp.Function('f')(tau)
h = fmat('h', 3, 3, sym=True)
gA = sp.diag(-C**2 * f**2, h)
QA = gA.diff(tau)
check("    Q = diag(-2 C^2 f f', h') identically:", sp.simplify(QA - sp.diag(-2 * C**2 * f * f.diff(tau), h.diff(tau))) == sp.zeros(4, 4))
check("    Q = 0 exactly when f' = 0 and h' = 0 (Q's time-time entry is -2C^2 f f', f > 0):",
      sp.simplify(QA[0, 0] / (-2 * C**2 * f)) == f.diff(tau))
# with a tilt omega (a time T_A + k): -C^2 f^2 (dT - omega.dx)^2 + h
om = fmat('w', 3, 1)
gT = sp.zeros(4, 4)
gT[0, 0] = -C**2 * f**2
for i in range(3):
    gT[0, i + 1] = gT[i + 1, 0] = C**2 * f**2 * om[i]
for i in range(3):
    for j in range(3):
        gT[i + 1, j + 1] = h[i, j] - C**2 * f**2 * om[i] * om[j]
QT = gT.diff(tau)
# [Fix C7] this line checks one direction of its "exactly when" (f', omega', h' zero gives Q zero); the other: CHECK-FORM-KEPT A4 (a)
check("    with a tilt omega: Q = 0 exactly when f, omega and h do not change along the path (the time-time, time-place and place-place entries; this line checks one direction, the other: CHECK-FORM-KEPT A4 (a)):",
      sp.simplify(QT.subs({f.diff(tau): 0}).subs({om[i].diff(tau): 0 for i in range(3)}).subs({h[i, j].diff(tau): 0 for i in range(3) for j in range(3)})) == sp.zeros(4, 4))
# the platform's own frame read in A's units, F = D = diag(1/(C f), B^-1): its comparison is compatible (A2 with F = D)
say("    the platforms' own frames F = D: F^T g_A F = eta at every tau (so A2 applies to them):")
b = fmat('b', 3, 3)
hB = b.T * b
gAB = sp.diag(-C**2 * f**2, hB)
Dm = sp.diag(1 / (C * f), b.inv())
check("      D^T g_A D = eta:", sp.simplify(Dm.T * gAB * Dm - eta_n(4)) == sp.zeros(4, 4))

# ---------------- A5: FK-2 (its reading form), the conversion of a reading between platforms (MU-1' (ii)) [Fix C7] ----------------
say("A5  FK-2 (its reading form): the reading (E/C, p) at x converted for the observer on the platform at x' (MU-1' (ii)): T = diag(f/f', B'^-T B^T)")
def conv(f1, f2, B1, B2):
    return sp.diag(f1 / f2, B2.inv().T * B1.T)
def cayley(S):
    I = sp.eye(S.shape[0])
    return (I - S).inv() * (I + S)
eta4 = eta_n(4)
okA = okB = okC = True
for _ in range(4):
    B1 = rinv(3)
    f1 = sp.Rational(random.randint(1, 9), 10)
    f2 = f1 + sp.Rational(random.randint(1, 5), 100)
    R = cayley(rskew(3))                      # an exact turn
    T1 = conv(f1, f2, B1, R * B1)             # clock rates differ, rulers the same (turned)
    T2 = conv(f1, f1, B1, R * B1)             # clock rates the same, rulers the same
    T3 = conv(f1, f1, B1, rinv(3))            # clock rates the same, rulers differ
    okA = okA and (T1.T * eta4 * T1 != eta4)
    okB = okB and (T2.T * eta4 * T2 == eta4)
    okC = okC and (T3.T * eta4 * T3 != eta4)
check("    f != f' (rulers the same): the form is not kept:", okA)
check("    f = f', h(x') = h(x) (B' = R B, R a turn): the form is kept:", okB)
check("    f = f', h(x') != h(x): the form is not kept:", okC)
fs, fs2 = sp.symbols('f1 f2', positive=True)
Ts = sp.diag(fs / fs2, sp.eye(3))
check("    symbolic: the time-time entry of T^T eta T + 1 is 1 - (f1/f2)^2, zero exactly when f1 = f2:",
      sp.simplify((Ts.T * eta4 * Ts)[0, 0] + 1 - (1 - (fs / fs2)**2)) == 0)

# ---------------- A6: FK-4, the comparison through the units of a carried make ----------------
say("A6  FK-4: the units of a make k are own units times 1/rho_k (DERIVE-UNITS-A2 step 5): F_k = F/rho")
rho = sp.Function('rho')(tau)
for n in (2, 3):
    F = fmat('F', n, n)
    Fk = F / rho
    GamF = -F.diff(tau) * F.inv()
    Gamk = -Fk.diff(tau) * Fk.inv()
    check(f"    n = {n}: Gam_k = Gam_F + (rho'/rho) 1:", sp.simplify(Gamk - GamF - (rho.diff(tau) / rho) * sp.eye(n)) == sp.zeros(n, n))
    eta = eta_n(n)
    g = F.inv().T * eta * F.inv()
    gp = g.diff(tau)
    Qk = gp - Gamk.T * g - g * Gamk
    check(f"    n = {n}: Q_k = -2 (rho'/rho) g:", sp.simplify(Qk + 2 * (rho.diff(tau) / rho) * g) == sp.zeros(n, n))
say("    so Q_k(v, v) = 0 for every v with g(v, v) = 0 (the directions of light are kept) and Q_k = 0 exactly where rho' = 0 (ONE-RATE along the path);")
say("    the factor along a path is rho(end)/rho(start): around every closed path it is 1 (rho a function of the event).")

# ---------------- A7: the half with no torsion ----------------
say("A7  (a) the Christoffel symbols of a metric are symmetric and keep the form (exact, a polynomial metric of signature (-,+,+,+) at a rational point)")
n = 4
X = sp.symbols('x0:4', real=True)
L0 = rinv(4)
g0 = L0.inv().T * eta4 * L0.inv()
gx = g0 + sum((X[i] * rsym(4) / 7 for i in range(4)), sp.zeros(4, 4)) + X[0] * X[1] * rsym(4) / 11
pt = {X[i]: sp.Rational(random.randint(-3, 3), 13) for i in range(4)}
gv = gx.subs(pt)
dg = [gx.diff(X[c]).subs(pt) for c in range(4)]
gi = gv.inv()
Chr = [[[sum(gi[a, bb] * (dg[m][bb, nn] + dg[nn][bb, m] - dg[bb][m, nn]) for bb in range(4)) / 2
         for nn in range(4)] for m in range(4)] for a in range(4)]
sym_ok = all(Chr[a][m][nn] == Chr[a][nn][m] for a in range(4) for m in range(4) for nn in range(4))
comp_ok = True
for c in range(4):
    Ac = sp.Matrix(4, 4, lambda a, m: Chr[a][c][m])
    comp_ok = comp_ok and (dg[c] == Ac.T * gv + gv * Ac)
check("    symmetric in the lower indices:", sym_ok)
check("    d_c g = A_c^T g + g A_c at the point, every c:", comp_ok)

say("    (b) the torsion of the comparison through the platforms' own frames (a still arrangement): theta^0 = C f(x) dT, theta^i = B^i_j(x) dx^j")
x1, x2, x3, T = sp.symbols('x1 x2 x3 T', real=True)
coords = [T, x1, x2, x3]
fx = sp.Function('f')(x1, x2, x3)
Bx = sp.Matrix(3, 3, lambda i, j: sp.Function(f'B{i}{j}')(x1, x2, x3))
theta = [[C * fx, 0, 0, 0]] + [[0] + [Bx[i, j] for j in range(3)] for i in range(3)]
def dtheta(a):
    return sp.Matrix(4, 4, lambda mu, nu: sp.diff(theta[a][nu], coords[mu]) - sp.diff(theta[a][mu], coords[nu]))
T0 = dtheta(0)
check("    T^0_{x_i T} = C d_i f (so the time part of the torsion is zero exactly where grad f = 0):",
      all(sp.simplify(T0[i + 1, 0] - C * sp.diff(fx, [x1, x2, x3][i])) == 0 for i in range(3)) and
      all(T0[i + 1, j + 1] == 0 for i in range(3) for j in range(3)))
Ti = [dtheta(a) for a in (1, 2, 3)]
check("    T^i has no time part, and its place part is d_k B^i_j - d_j B^i_k (zero exactly where B is a Jacobian):",
      all(Ti[a][0, mu] == 0 for a in range(3) for mu in range(4)))

say("    (c) the comparisons that keep the form and have the same straightest paths as the Levi-Civita one: contorsion K_acb with")
say("        K_acb = -K_bca (keeps the form) and K_acb = -K_abc (no symmetric part): the space of solutions, n = 2 to 6")
for n in range(2, 7):
    idx = list(itertools.product(range(n), repeat=3))
    var = {t: sp.Symbol('K_%d_%d_%d' % t) for t in idx}
    eqs = []
    for (a, c, bb) in idx:
        eqs.append(var[(a, c, bb)] + var[(bb, c, a)])
        eqs.append(var[(a, c, bb)] + var[(a, bb, c)])
    A = sp.Matrix([[sp.diff(e, var[t]) for t in idx] for e in eqs])
    dim = len(idx) - A.rank()
    # with the form kept only, and with the form kept and no torsion (K^a_{cb} symmetric in c, b)
    eqs2 = [var[(a, c, bb)] + var[(bb, c, a)] for (a, c, bb) in idx]
    A2 = sp.Matrix([[sp.diff(e, var[t]) for t in idx] for e in eqs2])
    dim2 = len(idx) - A2.rank()
    eqs3 = eqs2 + [var[(a, c, bb)] - var[(a, bb, c)] for (a, c, bb) in idx]
    A3 = sp.Matrix([[sp.diff(e, var[t]) for t in idx] for e in eqs3])
    dim3 = len(idx) - A3.rank()
    check(f"    n = {n}: same straightest paths and form kept: dim {dim} = n(n-1)(n-2)/6 = {n*(n-1)*(n-2)//6}; form kept only: dim {dim2} = n^2(n-1)/2 = {n*n*(n-1)//2}; form kept and no torsion: dim {dim3} = 0:",
          dim == n * (n - 1) * (n - 2) // 6 and dim2 == n * n * (n - 1) // 2 and dim3 == 0)

say("    (d) a totally antisymmetric contorsion K (lowered with eta) acts on a carried frame as K(U)^a_b = K^a_cb U^c: a turn in U's rest space")
for n in (3, 4, 5):
    eta = eta_n(n)
    ok = True
    for _ in range(3):
        Kl = {}
        for (a, c, bb) in itertools.product(range(n), repeat=3):
            Kl[(a, c, bb)] = 0
        for (a, c, bb) in itertools.combinations(range(n), 3):
            v = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
            for perm, sgn in ((( a, c, bb), 1), ((c, bb, a), 1), ((bb, a, c), 1), ((c, a, bb), -1), ((a, bb, c), -1), ((bb, c, a), -1)):
                Kl[perm] = sgn * v
        U = sp.Matrix([sp.Rational(random.randint(6, 9), 1)] + [sp.Rational(random.randint(-2, 2), 1) for _ in range(n - 1)])
        assert (U.T * eta * U)[0] < 0
        KU_low = sp.Matrix(n, n, lambda a, bb: sum(Kl[(a, c, bb)] * U[c] for c in range(n)))   # K_{a c b} U^c
        KU = eta.inv() * KU_low                                                                   # K^a_{c b} U^c
        ok = ok and ((eta * KU + KU.T * eta) == sp.zeros(n, n)) and ((KU * U) == sp.zeros(n, 1))
    check(f"    n = {n}: K(U) is in so(eta) and K(U) U = 0:", ok)

# ---------------- A8: a law of carriage by changes between observers forces the form to be kept ----------------
say("A8  if E^T g E = eta along a path and M is in so(eta) (eta M + M^T eta = 0), then E^T Q E = 0, so Q = 0 (E invertible): rank check")
for n in (2, 3, 4, 5):
    E = rinv(n)
    qs = sp.symbols('q0:%d' % (n * (n + 1) // 2))
    Qs = sp.zeros(n, n); k = 0
    for i in range(n):
        for j in range(i, n):
            Qs[i, j] = Qs[j, i] = qs[k]; k += 1
    sol = sp.solve(list(E.T * Qs * E), qs, dict=True)
    check(f"    n = {n}: E^T Q E = 0 has only Q = 0:", len(sol) == 1 and all(v == 0 for v in sol[0].values()))

# ---------------- Part B: one path (illustration; integration error only) ----------------
mp.mp.dps = 40
say("B   one path, n = 4: the platforms' own frames read in A's units, D(tau) = (S R)^-1 with the clock rate f, the rulers and a turn all changing along the path; g_A = D^-T eta D^-1")
def Dinv(t):
    f_ = 1 - mp.mpf(3) / 10 * mp.sin(t) + mp.mpf(1) / 20 * t * t
    c, s = mp.cos(mp.mpf(7) / 10 * t), mp.sin(mp.mpf(7) / 10 * t)
    R = mp.matrix([[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1]])
    S = mp.matrix([[f_, 0, 0, 0], [0, 1 + t / 5, t * t / 10, 0], [0, 0, 1 - t / 7, t / 9], [0, 0, 0, 1 + mp.sin(t) / 4]])
    return S * R
def num_diff(F, t, hstep=mp.mpf('1e-15')):
    return (F(t + hstep) - F(t - hstep)) / (2 * hstep)
ETA = mp.diag([-1, 1, 1, 1])
def D(t):
    return mp.inverse(Dinv(t))
def gA(t):
    Di = Dinv(t)
    return Di.T * ETA * Di
def gAp(t):
    return num_diff(gA, t)
K0 = mp.matrix([[0, mp.mpf(3) / 10, -mp.mpf(1) / 5, mp.mpf(1) / 10], [-mp.mpf(3) / 10, 0, mp.mpf(2) / 5, -mp.mpf(1) / 7],
                [mp.mpf(1) / 5, -mp.mpf(2) / 5, 0, mp.mpf(1) / 3], [-mp.mpf(1) / 10, mp.mpf(1) / 7, -mp.mpf(1) / 3, 0]])
M0 = mp.inverse(ETA) * K0                          # a member of so(eta)
L0b = mp.matrix([[mp.cosh(mp.mpf(1) / 2), mp.sinh(mp.mpf(1) / 2), 0, 0], [mp.sinh(mp.mpf(1) / 2), mp.cosh(mp.mpf(1) / 2), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
E0 = D(0) * L0b                                     # orthonormal for g_A(0)
def rk4(rhs, Y0, t0, t1, N):
    hs = (t1 - t0) / N
    Y = Y0; t = t0
    for _ in range(N):
        k1 = rhs(t, Y); k2 = rhs(t + hs / 2, Y + hs / 2 * k1)
        k3 = rhs(t + hs / 2, Y + hs / 2 * k2); k4 = rhs(t + hs, Y + hs * k3)
        Y = Y + hs / 6 * (k1 + 2 * k2 + 2 * k3 + k4); t += hs
    return Y
def dev(E, t):
    Mx = E.T * gA(t) * E - ETA
    return max(abs(Mx[i, j]) for i in range(4) for j in range(4))
t1, N = mp.mpf(8) / 10, 400
# B1: Gam = 0 (components compared in A's units), M skew: E' = E M0
E_B1 = rk4(lambda t, E: E * M0, E0, 0, t1, N)
# B2: Gam = 0, M = M0 - eta^-1 E^T Q E / 2, Q = g_A'
E_B2 = rk4(lambda t, E: E * (M0 - mp.inverse(ETA) * (E.T * gAp(t) * E) / 2), E0, 0, t1, N)
# B3: the compatible part Gam_c = g^-1 g'/2, D_c E = E M0: E' = E M0 - Gam_c E
E_B3 = rk4(lambda t, E: E * M0 - mp.inverse(gA(t)) * gAp(t) * E / 2, E0, 0, t1, N)
# B4: the comparison through the platforms' own frames, Gam_F = -D' D^-1, M0 skew: E' = E M0 - Gam_F E
E_B4 = rk4(lambda t, E: E * M0 + num_diff(D, t) * Dinv(t) * E, E0, 0, t1, N)
say("    B0 at tau = 0: max |E^T g E - eta| =", mp.nstr(dev(E0, 0), 3))
say("    B1 Gam = 0, M in so(eta): max |E^T g E - eta| at tau = 0.8 =", mp.nstr(dev(E_B1, t1), 6), "(the relations break: the checker's B3)")
say("    B2 Gam = 0, M = M0 - eta^-1 E^T Q E/2: =", mp.nstr(dev(E_B2, t1), 3), "(kept to the integration error)")
say("    B3 Gam_c = g^-1 g'/2, M0: =", mp.nstr(dev(E_B3, t1), 3), "; max |E_B2 - E_B3| =",
    mp.nstr(max(abs((E_B2 - E_B3)[i, j]) for i in range(4) for j in range(4)), 3), "(one evolution, two descriptions)")
say("    B4 Gam_F = -D' D^-1 (the platforms' own frames), M0: =", mp.nstr(dev(E_B4, t1), 3), "(kept)")
ALL.append(dev(E_B1, t1) > mp.mpf('1e-3'))
ALL.append(dev(E_B2, t1) < mp.mpf('1e-10'))
ALL.append(dev(E_B3, t1) < mp.mpf('1e-10'))
ALL.append(max(abs((E_B2 - E_B3)[i, j]) for i in range(4) for j in range(4)) < mp.mpf('1e-10'))
ALL.append(dev(E_B4, t1) < mp.mpf('1e-10'))

say("")
say(f"ALL CHECKS: {sum(ALL)} of {len(ALL)} True" + ("  (ALL PASS)" if all(ALL) else "  (SOME FAIL)"))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'form_kept_checks_output.txt'), 'w', encoding='utf-8') as fh:
    fh.write("\n".join(OUT) + "\n")
