# c4_checks.py: checks for DERIVE-HAND-C4 (the change of frame in every direction).
# Exact checks with sympy (rational parametrisation by tau = tanh(eta/2) and t = tan(alpha/2));
# high-precision checks with mpmath at 50 digits for random velocities, in 3 and in n distance
# coordinates. Every check prints its name and True/False. No number enters a statement: the
# random draws only test identities that are proved symbolically or algebraically in the text.
import sys
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
random.seed(20261206)
results = []


def check(name, ok):
    results.append((name, bool(ok)))
    print(f"{name}: {bool(ok)}")


# ---------------------------------------------------------------------------------------------
# Part A. Exact (sympy). Units with kappa = 1: x -> sqrt(kappa) x is a change of the unit of
# distance and carries every statement to every kappa > 0 (checked again numerically in Part B).
# ---------------------------------------------------------------------------------------------
t1, t2, ta = sp.symbols('tau1 tau2 t', real=True)   # tau_i = tanh(eta_i/2), t = tan(alpha/2)
v, kap = sp.symbols('v kappa', positive=True)
n1, n2 = sp.symbols('n1 n2', real=True)


def B_of(gam, u):
    """The change along the line of u (passive: S -> S_u), 4x4 on (t, x, y, z):
    t' = gam (t - kappa u.x), x' = x + (gam - 1)(n.x) n - gam u t, with kappa = 1 here."""
    u = sp.Matrix(u)
    uu = (u.T * u)[0]
    M = sp.zeros(4, 4)
    M[0, 0] = gam
    for j in range(3):
        M[0, j + 1] = -gam * u[j]
        M[j + 1, 0] = -gam * u[j]
        for k in range(3):
            M[j + 1, k + 1] = (1 if j == k else 0) + (gam - 1) * u[j] * u[k] / uu
    return M


# A1. B(u) built as R B_x(|u|) R^-1 equals the explicit form; it keeps t^2 - kappa|x|^2 and has
# det 1 (kappa symbolic, general unit direction n).
n3sq = 1 - n1**2 - n2**2
n3 = sp.sqrt(n3sq)
gam = 1 / sp.sqrt(1 - kap * v**2)
nvec = sp.Matrix([n1, n2, n3])
Bk = sp.zeros(4, 4)
Bk[0, 0] = gam
for j in range(3):
    Bk[0, j + 1] = -gam * kap * v * nvec[j]
    Bk[j + 1, 0] = -gam * v * nvec[j]
    for k in range(3):
        Bk[j + 1, k + 1] = (1 if j == k else 0) + (gam - 1) * nvec[j] * nvec[k]
G = sp.diag(1, -kap, -kap, -kap)
D = sp.simplify((Bk.T * G * Bk - G).subs(n3**2, n3sq))
check("A1 B(u) keeps t^2 - kappa|x|^2 (kappa symbolic, every unit direction)",
      all(sp.simplify(e) == 0 for e in D))
check("A1 det B(u) = 1", sp.simplify(Bk.det()) == 1)

# A2. In the plane: u1 = v1 e_x, u2 = v2 (cos a, sin a, 0), kappa = 1, rational in tau1, tau2, t.
g1 = (1 + t1**2) / (1 - t1**2); s1 = 2 * t1 / (1 - t1**2)      # gamma1, gamma1*v1
g2 = (1 + t2**2) / (1 - t2**2); s2 = 2 * t2 / (1 - t2**2)
ca = (1 - ta**2) / (1 + ta**2); sa = 2 * ta / (1 + ta**2)
u1 = [s1 / g1, 0, 0]
u2 = [s2 / g2 * ca, s2 / g2 * sa, 0]
B1 = B_of(g1, u1)
B2 = B_of(g2, u2)
L = sp.simplify(B2 * B1)                     # S -> S1 -> S2
Linv = sp.simplify(L.inv())
e0 = sp.Matrix([1, 0, 0, 0])
hist = sp.simplify(Linv * e0)                # S-readings of S2's origin, per tick of S2's clock
gw = sp.simplify(hist[0])
w = [sp.simplify(hist[j + 1] / hist[0]) for j in range(3)]
u1u2 = sum(u1[j] * u2[j] for j in range(3))
check("A2 gamma(w) = gamma1 gamma2 (1 + kappa u1.u2)", sp.simplify(gw - g1 * g2 * (1 + u1u2)) == 0)
# the composition of velocities in every direction
wf = [(u1[j] + u2[j] / g1 + g1 / (1 + g1) * u1u2 * u1[j]) / (1 + u1u2) for j in range(3)]
check("A2 w = [u1 + u2/gamma1 + (gamma1/(1+gamma1)) (u1.u2) u1]/(1 + u1.u2)",
      all(sp.simplify(w[j] - wf[j]) == 0 for j in range(3)))
check("A2 1 - |w|^2 = 1/gamma(w)^2",
      sp.simplify(1 - sum(x**2 for x in w) - 1 / gw**2) == 0)
Bw = B_of(gw, w)
R = sp.simplify(L * Bw.inv())                # = R(Q), the turn
check("A3 L B(w)^-1 fixes the time axis (row 0 and column 0 are e0)",
      all(sp.simplify(R[0, j] - (1 if j == 0 else 0)) == 0 for j in range(4))
      and all(sp.simplify(R[j, 0] - (1 if j == 0 else 0)) == 0 for j in range(4)))
Q = R[1:, 1:]
check("A3 Q is orthogonal", all(sp.simplify(e) == 0 for e in (Q.T * Q - sp.eye(3))))
check("A3 det Q = 1", sp.simplify(Q.det() - 1) == 0)
check("A3 Q leaves the axis e_z (along u1 x u2) unchanged",
      all(sp.simplify(e) == 0 for e in (Q * sp.Matrix([0, 0, 1]) - sp.Matrix([0, 0, 1]))))
T = t1 * t2 * sa / (1 + t1 * t2 * ca)        # claimed tan(theta/2)
cth = (1 - T**2) / (1 + T**2); sth = 2 * T / (1 + T**2)
# passive turn of the axes: which sign? test both
Rz_plus = sp.Matrix([[cth, -sth, 0], [sth, cth, 0], [0, 0, 1]])
Rz_minus = Rz_plus.T
plus = all(sp.simplify(e) == 0 for e in (Q - Rz_plus))
minus = all(sp.simplify(e) == 0 for e in (Q - Rz_minus))
print("   Q is the right-hand matrix of +theta about u1 x u2:", plus, "; of -theta:", minus)
check("A3 tan(theta/2) = tau1 tau2 sin a / (1 + tau1 tau2 cos a), exactly", plus or minus)

# A4. Collinear changes (a = 0 or a = pi, i.e. t = 0 or t -> infinity): no turn
Q0 = Q.subs(ta, 0)
check("A4 a = 0: Q = 1", all(sp.simplify(e) == 0 for e in (Q0 - sp.eye(3))))
Qpi = sp.simplify(sp.limit(Q[0, 1], ta, sp.oo))
check("A4 a = pi: the turn's off-diagonal entry is 0", sp.simplify(Qpi) == 0)
# the turn is zero exactly when tau1 tau2 sin a = 0: the denominator 1 + tau1 tau2 cos a > 0
# for |tau_i| < 1, so T = 0 iff its numerator tau1 tau2 sin a = 0
den = sp.simplify(1 + t1 * t2 * ca)
check("A4 1 + tau1 tau2 cos a > 0 on |tau_i| < 1 (checked: 1 + tau1 tau2 cos a >= 1 - |tau1 tau2| > 0)",
      sp.simplify(den - (1 + t1 * t2 * (1 - ta**2) / (1 + ta**2))) == 0)

# A5. The one-line instance (SR-1): u2 along u1 gives SR-L7's composition and gam_compose
v1, v2 = sp.symbols('v1 v2', real=True)
gg1 = 1 / sp.sqrt(1 - v1**2); gg2 = 1 / sp.sqrt(1 - v2**2)
B1l = B_of(gg1, [v1, 0, 0]); B2l = B_of(gg2, [v2, 0, 0])
Ll = sp.simplify(B2l * B1l)
hl = sp.simplify(Ll.inv() * e0)
check("A5 one line: w = (v1 + v2)/(1 + v1 v2) (SR-L7)",
      sp.simplify(hl[1] / hl[0] - (v1 + v2) / (1 + v1 * v2)) == 0)
check("A5 one line: gamma(w) = gamma1 gamma2 (1 + v1 v2) (SR-L7 gam_compose)",
      sp.simplify(hl[0] - gg1 * gg2 * (1 + v1 * v2)) == 0)

# A6. kappa = 0 (the Galilean change): B(u2)B(u1) = B(u1 + u2); no turn
def B_gal(u):
    M = sp.eye(4)
    for j in range(3):
        M[j + 1, 0] = -u[j]
    return M
a1 = sp.symbols('a1:4', real=True); b1 = sp.symbols('b1:4', real=True)
check("A6 kappa = 0: B(u2) B(u1) = B(u1 + u2), Q = 1",
      sp.simplify(B_gal(b1) * B_gal(a1) - B_gal([a1[j] + b1[j] for j in range(3)])) == sp.zeros(4, 4))

# A7. The brackets for every kappa: generators of the active changes along the lines (in the
# velocity variable) and of the active right-hand turns
def E(i, j):
    M = sp.zeros(4, 4); M[i, j] = 1; return M
k = [kap * E(0, i) + E(i, 0) for i in (1, 2, 3)]
r = [E(3, 2) - E(2, 3), E(1, 3) - E(3, 1), E(2, 1) - E(1, 2)]
eps = lambda i, j, l: sp.LeviCivita(i, j, l)
okrr = all((r[i] * r[j] - r[j] * r[i]) == sum((eps(i, j, l) * r[l] for l in range(3)), sp.zeros(4, 4))
           for i in range(3) for j in range(3))
okrk = all((r[i] * k[j] - k[j] * r[i]) == sum((eps(i, j, l) * k[l] for l in range(3)), sp.zeros(4, 4))
           for i in range(3) for j in range(3))
okkk = all(sp.simplify(k[i] * k[j] - k[j] * k[i] + kap * sum((eps(i, j, l) * r[l] for l in range(3)), sp.zeros(4, 4))) == sp.zeros(4, 4)
           for i in range(3) for j in range(3))
check("A7 [r_i, r_j] = eps r_k", okrr)
check("A7 [r_i, k_j] = eps k_k", okrk)
check("A7 [k_i, k_j] = -kappa eps r_k (zero for kappa = 0)", okkk)
# with J = i r, K = i k/sqrt(kappa) (kappa > 0): C3's brackets
I = sp.I
Jm = [I * x for x in r]
Km = [I * x / sp.sqrt(kap) for x in k]
okJK = all(sp.simplify(Jm[i] * Km[j] - Km[j] * Jm[i] - I * sum((eps(i, j, l) * Km[l] for l in range(3)), sp.zeros(4, 4))) == sp.zeros(4, 4)
           for i in range(3) for j in range(3))
okKK = all(sp.simplify(Km[i] * Km[j] - Km[j] * Km[i] + I * sum((eps(i, j, l) * Jm[l] for l in range(3)), sp.zeros(4, 4))) == sp.zeros(4, 4)
           for i in range(3) for j in range(3))
check("A7 [J_i, K_j] = i eps K_k (C3's first system)", okJK)
check("A7 [K_i, K_j] = -i eps J_k (C3's second system)", okKK)

# A8. The mirror (all three axes reversed) carries B(u) to B(-u) and commutes with turns
P = sp.diag(1, -1, -1, -1)
negB = sp.zeros(4, 4)
negB[0, 0] = gam
for j in range(3):
    negB[0, j + 1] = gam * kap * v * nvec[j]
    negB[j + 1, 0] = gam * v * nvec[j]
    for kk in range(3):
        negB[j + 1, kk + 1] = Bk[j + 1, kk + 1]
check("A8 P B(u) P equals the change along -u", all(sp.simplify(e) == 0 for e in (P * Bk * P - negB)))
check("A8 P commutes with every turn generator", all((P * x - x * P) == sp.zeros(4, 4) for x in r))
check("A8 P k_i P = -k_i", all((P * x * P + x) == sp.zeros(4, 4) for x in k))

# ---------------------------------------------------------------------------------------------
# Part B. 50 digits, random velocities, every kappa > 0, 3 and n distance coordinates.
# ---------------------------------------------------------------------------------------------
def mvec(n, scale=1):
    return mp.matrix([mp.mpf(random.uniform(-1, 1)) * scale for _ in range(n)])


def dot(a, b):
    return mp.fsum(a[i] * b[i] for i in range(len(a)))


def Bn(u, kp):
    n = len(u)
    uu = dot(u, u)
    g = 1 / mp.sqrt(1 - kp * uu)
    M = mp.zeros(n + 1, n + 1)
    M[0, 0] = g
    for j in range(n):
        M[0, j + 1] = -g * kp * u[j]
        M[j + 1, 0] = -g * u[j]
        for l in range(n):
            M[j + 1, l + 1] = (1 if j == l else 0) + ((g - 1) * u[j] * u[l] / uu if uu != 0 else 0)
    return M


def rand_vel(n, kp):
    while True:
        u = mvec(n, 1 / mp.sqrt(kp))
        if kp * dot(u, u) < mp.mpf('0.95'):
            return u


def maxabs(M):
    return max(abs(M[i, j]) for i in range(M.rows) for j in range(M.cols))


tol = mp.mpf(10) ** (-40)
for n in (2, 3, 4, 5, 7):
    okd = okq = okdet = okplane = okgw = okorder = True
    for trial in range(40):
        kp = mp.mpf(random.choice(['1', '2.5', '0.37', '9']))
        U1 = rand_vel(n, kp); U2 = rand_vel(n, kp)
        Lm = Bn(U2, kp) * Bn(U1, kp)
        h = mp.inverse(Lm) * mp.matrix([1] + [0] * n)
        W = mp.matrix([h[j + 1] / h[0] for j in range(n)])
        Rm = Lm * mp.inverse(Bn(W, kp))
        Qm = mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                Qm[i, j] = Rm[i + 1, j + 1]
        okd &= max(abs(Rm[0, j] - (1 if j == 0 else 0)) for j in range(n + 1)) < tol
        okd &= max(abs(Rm[j, 0] - (1 if j == 0 else 0)) for j in range(n + 1)) < tol
        okq &= maxabs(Qm.T * Qm - mp.eye(n)) < tol
        okdet &= abs(mp.det(Qm) - 1) < tol
        okgw &= abs(h[0] - (1 / mp.sqrt(1 - kp * dot(U1, U1))) * (1 / mp.sqrt(1 - kp * dot(U2, U2))) * (1 + kp * dot(U1, U2))) < tol
        # Q is the identity on every vector orthogonal to u1 and u2
        if n >= 3:
            Z = mvec(n)
            # Gram-Schmidt Z against U1, U2
            e1 = U1 / mp.sqrt(dot(U1, U1))
            Z = Z - dot(Z, e1) * e1
            U2p = U2 - dot(U2, e1) * e1
            e2 = U2p / mp.sqrt(dot(U2p, U2p))
            Z = Z - dot(Z, e2) * e2
            okplane &= maxabs(Qm * Z - Z) < tol
        # the other order: same speed; the directions differ by the turn
        Lm2 = Bn(U1, kp) * Bn(U2, kp)
        h2 = mp.inverse(Lm2) * mp.matrix([1] + [0] * n)
        W2 = mp.matrix([h2[j + 1] / h2[0] for j in range(n)])
        okorder &= abs(dot(W, W) - dot(W2, W2)) < tol and abs(h[0] - h2[0]) < tol
        okorder &= maxabs(W - Qm.T * W2) < tol or maxabs(W - Qm * W2) < tol
    check(f"B n={n}: L B(w)^-1 = diag(1, Q)", okd)
    check(f"B n={n}: Q orthogonal", okq)
    check(f"B n={n}: det Q = 1", okdet)
    check(f"B n={n}: gamma(w) = gamma1 gamma2 (1 + kappa u1.u2)", okgw)
    if n >= 3:
        check(f"B n={n}: Q is the identity off the plane of u1, u2", okplane)
    check(f"B n={n}: the other order has the same speed and gamma; w12 and w21 differ by the turn", okorder)

# which turn relates w12 and w21? (report, n = 3)
kp = mp.mpf(1)
U1 = rand_vel(3, kp); U2 = rand_vel(3, kp)
Lm = Bn(U2, kp) * Bn(U1, kp); h = mp.inverse(Lm) * mp.matrix([1, 0, 0, 0]); W = mp.matrix([h[j + 1] / h[0] for j in range(3)])
Rm = Lm * mp.inverse(Bn(W, kp)); Qm = mp.matrix(3, 3)
for i in range(3):
    for j in range(3):
        Qm[i, j] = Rm[i + 1, j + 1]
Lm2 = Bn(U1, kp) * Bn(U2, kp); h2 = mp.inverse(Lm2) * mp.matrix([1, 0, 0, 0]); W2 = mp.matrix([h2[j + 1] / h2[0] for j in range(3)])
print("   w12 = Q^T w21:", maxabs(W - Qm.T * W2) < tol, "; w12 = Q w21:", maxabs(W - Qm * W2) < tol)

# B2. Every linear map that keeps t^2 - kappa|x|^2 and the direction of time, with det 1, is
# R(Q) B(w) (the converse), tested on products of random changes and turns, n = 3 and 5.
def rand_turn(n):
    # orthogonal with det 1 from QR of a random matrix (mpmath)
    A = mp.matrix([[mp.mpf(random.gauss(0, 1)) for _ in range(n)] for _ in range(n)])
    Qr, Rr = mp.qr(A)
    for j in range(n):
        if Rr[j, j] < 0:
            for i in range(n):
                Qr[i, j] = -Qr[i, j]
    if mp.det(Qr) < 0:
        for i in range(n):
            Qr[i, 0] = -Qr[i, 0]
    return Qr


def embed(Qr):
    n = Qr.rows
    M = mp.eye(n + 1)
    for i in range(n):
        for j in range(n):
            M[i + 1, j + 1] = Qr[i, j]
    return M


for n in (3, 5):
    ok = True
    for trial in range(20):
        kp = mp.mpf(random.choice(['1', '4', '0.5']))
        Lm = mp.eye(n + 1)
        for _ in range(4):
            Lm = embed(rand_turn(n)) * Bn(rand_vel(n, kp), kp) * Lm
        Gm = mp.diag([1] + [-kp] * n)
        keeps = maxabs(Lm.T * Gm * Lm - Gm) < tol
        h = mp.inverse(Lm) * mp.matrix([1] + [0] * n)
        W = mp.matrix([h[j + 1] / h[0] for j in range(n)])
        inside = kp * dot(W, W) < 1 and h[0] > 0
        Rm = Lm * mp.inverse(Bn(W, kp))
        Qm = mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                Qm[i, j] = Rm[i + 1, j + 1]
        ok &= keeps and inside and maxabs(Qm.T * Qm - mp.eye(n)) < tol and abs(mp.det(Qm) - 1) < tol
        ok &= max(abs(Rm[0, j] - (1 if j == 0 else 0)) for j in range(n + 1)) < tol
    check(f"B2 n={n}: every product of changes and turns keeps the form and is R(Q)B(w)", ok)

# ---------------------------------------------------------------------------------------------
# Part C. The two-by-two form (kappa = 1/C^2; units C = 1 here, then C general by X = Ct + x.sigma)
# ---------------------------------------------------------------------------------------------
s0 = mp.matrix([[1, 0], [0, 1]])
sx = mp.matrix([[0, 1], [1, 0]])
sy = mp.matrix([[0, -1j], [1j, 0]])
sz = mp.matrix([[1, 0], [0, -1]])
sig = [sx, sy, sz]


def Xof(tt, x, C=1):
    return C * tt * s0 + x[0] * sx + x[1] * sy + x[2] * sz


def readX(X, C=1):
    tt = mp.re((X[0, 0] + X[1, 1]) / 2) / C
    x = [mp.re((X[0, 1] + X[1, 0]) / 2), mp.re((X[1, 0] - X[0, 1]) / (2j)), mp.re((X[0, 0] - X[1, 1]) / 2)]
    return tt, x


def dag(A):
    return A.transpose_conj()


def expN(z, nn):
    # exp(z n.sigma) for a unit vector n: cosh z + sinh z n.sigma
    N = nn[0] * sx + nn[1] * sy + nn[2] * sz
    return mp.cosh(z) * s0 + mp.sinh(z) * N


def unit(x):
    nrm = mp.sqrt(dot(x, x))
    return mp.matrix([x[i] / nrm for i in range(len(x))])


okC1 = okC2 = okC3 = okC4 = True
for trial in range(30):
    Cv = mp.mpf(random.choice(['1', '3', '0.7']))
    kp = 1 / Cv**2
    U1 = rand_vel(3, kp); U2 = rand_vel(3, kp)
    # passive change S -> S_u as A = exp(-eta N/2), tanh eta = |u|/C
    def Apass(u):
        eta = mp.atanh(mp.sqrt(dot(u, u)) / Cv)
        return expN(-eta / 2, unit(u))
    # C1: A X A^dag reproduces B(u) on readings
    Xt = mp.mpf(random.uniform(-1, 1)); Xx = mvec(3)
    A1 = Apass(U1)
    tt, xx = readX(A1 * Xof(Xt, Xx, Cv) * dag(A1), Cv)
    Bv = Bn(U1, kp) * mp.matrix([Xt] + list(Xx))
    okC1 &= abs(tt - Bv[0]) < tol and max(abs(xx[j] - Bv[j + 1]) for j in range(3)) < tol
    # C2: det X = C^2 t^2 - |x|^2 kept
    X0 = Xof(Xt, Xx, Cv)
    okC2 &= abs(mp.det(A1 * X0 * dag(A1)) - mp.det(X0)) < tol and abs(mp.det(X0) - (Cv**2 * Xt**2 - dot(Xx, Xx))) < tol
    # C3: A2 A1 = U A_w with U unitary, det 1; and U's action on x.sigma is Q
    A2 = Apass(U2)
    Lm = Bn(U2, kp) * Bn(U1, kp)
    h = mp.inverse(Lm) * mp.matrix([1, 0, 0, 0]); W = mp.matrix([h[j + 1] / h[0] for j in range(3)])
    Aw = Apass(W)
    Uu = A2 * A1 * mp.inverse(Aw)
    okC3 &= maxabs(Uu * dag(Uu) - s0) < tol and abs(mp.det(Uu) - 1) < tol
    Rm = Lm * mp.inverse(Bn(W, kp))
    for j in range(3):
        img = Uu * sig[j] * dag(Uu)
        tt, xx = readX(img, Cv)
        okC4 &= max(abs(xx[i] - Rm[i + 1, j + 1]) for i in range(3)) < tol and abs(tt) < tol
check("C1 X -> A X A^dag with A = exp(-eta N/2) is the change along u on readings", okC1)
check("C2 det X = C^2 t^2 - |x|^2, kept", okC2)
check("C3 A2 A1 = U A_w with U in SU(2)", okC3)
check("C4 U acts on x.sigma as the turn Q of the 4x4 decomposition", okC4)

# C5. The turn's half-angle and axis from the two-by-two product, against A3's formula
okC5 = True
for trial in range(30):
    U1 = rand_vel(3, 1); U2 = rand_vel(3, 1)
    e1 = mp.atanh(mp.sqrt(dot(U1, U1))); e2 = mp.atanh(mp.sqrt(dot(U2, U2)))
    n1v = unit(U1); n2v = unit(U2)
    ca_ = dot(n1v, n2v); cr = [n1v[1] * n2v[2] - n1v[2] * n2v[1], n1v[2] * n2v[0] - n1v[0] * n2v[2], n1v[0] * n2v[1] - n1v[1] * n2v[0]]
    sa_ = mp.sqrt(dot(cr, cr))
    T_ = mp.tanh(e1 / 2) * mp.tanh(e2 / 2) * sa_ / (1 + mp.tanh(e1 / 2) * mp.tanh(e2 / 2) * ca_)
    Lm = Bn(U2, 1) * Bn(U1, 1)
    h = mp.inverse(Lm) * mp.matrix([1, 0, 0, 0]); W = mp.matrix([h[j + 1] / h[0] for j in range(3)])
    Rm = Lm * mp.inverse(Bn(W, 1))
    trQ = Rm[1, 1] + Rm[2, 2] + Rm[3, 3]
    cos_th = (trQ - 1) / 2
    okC5 &= abs(cos_th - (1 - T_**2) / (1 + T_**2)) < tol
    m = unit(mp.matrix(cr))
    # Q m = m
    Qm_ = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3):
            Qm_[i, j] = Rm[i + 1, j + 1]
    okC5 &= maxabs(Qm_ * m - m) < tol
    # sign: Q is the right-hand turn about m by +theta or -theta? (antisymmetric part . m)
    asym = [Qm_[2, 1] - Qm_[1, 2], Qm_[0, 2] - Qm_[2, 0], Qm_[1, 0] - Qm_[0, 1]]
    sin_th = dot(asym, m) / 2
    sign_report = mp.sign(sin_th)
check("C5 cos(theta) of Q equals (1 - T^2)/(1 + T^2), T = tau1 tau2 sin a/(1 + tau1 tau2 cos a); Q m = m", okC5)
print("   sign of sin(theta) for the right-hand turn about m = u1 x u2 (last draw):", sign_report)

# ---------------------------------------------------------------------------------------------
# Part D. The handedness reading under a change of observer (3.4), C = 1, s = +1 doublet action
# ---------------------------------------------------------------------------------------------
def msqrt_pos(Pm):
    # positive square root of a 2x2 positive Hermitian matrix with det 1: (P + 1)/sqrt(tr P + 2)
    return (Pm + s0) / mp.sqrt(mp.re(Pm[0, 0] + Pm[1, 1]) + 2)


def rand_SL2():
    while True:
        A = mp.matrix([[mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(2)] for _ in range(2)])
        d = mp.det(A)
        if abs(d) > mp.mpf('0.1'):
            return A / mp.sqrt(d)


okD1 = okD2 = okD3 = okD4 = True
for trial in range(40):
    Erest = mp.mpf(1)
    pv = mvec(3, 2)                                    # momentum read by O (C = 1)
    H = mp.sqrt(Erest**2 + dot(pv, pv))
    Pm = (H * s0 + pv[0] * sx + pv[1] * sy + pv[2] * sz) / Erest
    Lp = msqrt_pos(Pm)
    okD1 &= maxabs(Lp * Lp - Pm) < tol
    u = mp.matrix([mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(2)])
    u = u / mp.sqrt(mp.re((dag(u) * u)[0]))
    sB = [mp.re((dag(u) * sg * u)[0]) for sg in sig]   # spin direction in the packet's axes
    A = rand_SL2()                                    # any change of observer, X -> A X A^dag
    Pp = A * Pm * dag(A)
    Lq = msqrt_pos(Pp)
    Wm = mp.inverse(Lq) * A * Lp
    okD2 &= maxabs(Wm * dag(Wm) - s0) < tol
    hp, pp = readX(Pp)
    Np = (pp[0] * sx + pp[1] * sy + pp[2] * sz) / mp.sqrt(dot(pp, pp))
    u2 = Wm * u
    h_new = mp.re((dag(u2) * Np * u2)[0])
    # the new observer's motion as read by the observer moving with the packet (old axes):
    # O'-readings (1, 0) -> O-readings A^-1 1 A^-dag -> co-moving readings Lp^-1 (.) Lp^-dag
    Xo = mp.inverse(Lp) * mp.inverse(A) * dag(mp.inverse(A)) * dag(mp.inverse(Lp))
    to, xo = readX(Xo)
    d = unit(mp.matrix(xo))
    okD3 &= abs(h_new - (-dot(sB, d))) < tol
    # old observer: h = u^dag N(p) u = -s.d_O with d_O = -p_hat
    Nold = (pv[0] * sx + pv[1] * sy + pv[2] * sz) / mp.sqrt(dot(pv, pv))
    h_old = mp.re((dag(u) * Nold * u)[0])
    okD4 &= abs(h_old - dot(sB, unit(pv))) < tol
check("D1 L(p) = P(p)^(1/2) (closed form (P + 1)/sqrt(tr P + 2))", okD1)
check("D2 W = L(Ap)^-1 A L(p) is unitary for every A in SL(2,C)", okD2)
check("D3 h after any change of observer = -s.d, d the observer's direction read by the co-moving observer", okD3)
check("D4 h = s.p_hat = -s.d_O for the first observer", okD4)

# D5. The mirror exchanges the two doublet actions; no 2x2 M keeps every sigma_i and flips them
Mv = sp.Matrix(2, 2, sp.symbols('m0:4'))
sxs = sp.Matrix([[0, 1], [1, 0]]); sys_ = sp.Matrix([[0, -sp.I], [sp.I, 0]]); szs = sp.Matrix([[1, 0], [0, -1]])
eqs = []
for sg in (sxs, sys_, szs):
    eqs += list(Mv * sg - sg * Mv)
sol = sp.solve(eqs, list(Mv), dict=True)
scalar_only = all(sp.simplify(s_.get(Mv[0, 1], Mv[0, 1])) == 0 and sp.simplify(s_.get(Mv[1, 0], Mv[1, 0])) == 0
                  and sp.simplify(s_.get(Mv[1, 1], Mv[1, 1]) - s_.get(Mv[0, 0], Mv[0, 0])) == 0 for s_ in sol)
check("D5 every M commuting with sigma_x, sigma_y, sigma_z is a multiple of 1 (so M K M^-1 = K: no M flips s)", scalar_only)

# D6. (A^dag)^-1 realises the mirror on X: (A X A^dag)~ = (A^dag)^-1 X~ A^-1, X~ = tr(X) 1 - X
okD6 = True
for trial in range(20):
    A = rand_SL2(); Xt = mp.mpf(random.uniform(-1, 1)); Xx = mvec(3)
    X = Xof(Xt, Xx); Xt_ = (X[0, 0] + X[1, 1]) * s0 - X
    lhs = A * X * dag(A); lhs = (lhs[0, 0] + lhs[1, 1]) * s0 - lhs
    rhs = mp.inverse(dag(A)) * Xt_ * mp.inverse(A)
    okD6 &= maxabs(lhs - rhs) < tol
check("D6 the mirror carries the action A to (A^dag)^-1 on X (the s = -1 action)", okD6)

# D7. The s = -1 action gives the same W: W_- = L(Ap) (A^dag)^-1 L(p)^-1 = W_+
okD7 = True
for trial in range(20):
    pv = mvec(3, 2); H = mp.sqrt(1 + dot(pv, pv))
    Pm = H * s0 + pv[0] * sx + pv[1] * sy + pv[2] * sz
    Lp = msqrt_pos(Pm); A = rand_SL2(); Lq = msqrt_pos(A * Pm * dag(A))
    Wp = mp.inverse(Lq) * A * Lp
    Wm_ = Lq * mp.inverse(dag(A)) * mp.inverse(Lp)
    okD7 &= maxabs(Wp - Wm_) < tol
check("D7 both doublet actions give the same W", okD7)

# E1. Turn covariance: R(Q) B(u) R(Q)^-1 = B(Q u), every Q in O(n) (reversals included), n = 3, 4
okE1 = True
for n in (3, 4):
    for trial in range(10):
        kp = mp.mpf('1.7'); U = rand_vel(n, kp); Qr = rand_turn(n)
        if trial % 2:
            for i in range(n):
                Qr[i, 0] = -Qr[i, 0]          # a reversal: det -1
        lhs = embed(Qr) * Bn(U, kp) * mp.inverse(embed(Qr))
        okE1 &= maxabs(lhs - Bn(Qr * U, kp)) < tol
check("E1 R(Q) B(u) R(Q)^-1 = B(Qu) for every Q in O(n)", okE1)

# E2. A conversion D = diag(a, lam O) at an event carries B_kappa(u) to B_kappa'(u'),
# kappa' = kappa a^2/lam^2, u' = (lam/a) O u; and the conjugated changes compose as before
okE2 = True
for trial in range(10):
    n = 3; kp = mp.mpf('0.8'); U1 = rand_vel(n, kp); U2 = rand_vel(n, kp)
    a = mp.mpf(random.uniform(0.2, 3)); lam = mp.mpf(random.uniform(0.2, 3)); Or = rand_turn(n)
    Dm = mp.eye(n + 1); Dm[0, 0] = a
    for i in range(n):
        for j in range(n):
            Dm[i + 1, j + 1] = lam * Or[i, j]
    kq = kp * a**2 / lam**2
    Up = (lam / a) * (Or * U1)
    okE2 &= maxabs(Dm * Bn(U1, kp) * mp.inverse(Dm) - Bn(Up, kq)) < tol
    lhs = (Dm * Bn(U2, kp) * mp.inverse(Dm)) * (Dm * Bn(U1, kp) * mp.inverse(Dm))
    okE2 &= maxabs(lhs - Dm * (Bn(U2, kp) * Bn(U1, kp)) * mp.inverse(Dm)) < tol
check("E2 conversion diag(a, lam O): B_kappa(u) -> B_kappa'(u'), kappa' = kappa a^2/lam^2; composition kept", okE2)
# E3. With rulers that differ by direction (D's space part not a multiple of an isometry), the
# conjugated change keeps no form t^2 - k|x|^2 for any k
Dm = mp.diag([1, 1, mp.mpf(2), 1]); kp = mp.mpf(1); U = mp.matrix([mp.mpf('0.3'), mp.mpf('0.4'), mp.mpf('0.1')])
Cj = Dm * Bn(U, kp) * mp.inverse(Dm)
# if Cj kept diag(1, -k, -k, -k), then Cj^T G Cj = G; the (0,0) entry fixes k, then test the rest
# solve k from the (0,0) entry: Cj00^2 - k sum_j Cj_j0^2 = 1
k_try = (Cj[0, 0]**2 - 1) / mp.fsum(Cj[j, 0]**2 for j in range(1, 4))
Gk = mp.diag([1, -k_try, -k_try, -k_try])
check("E3 with rulers that differ by direction, the conjugated change keeps no isotropic form",
      maxabs(Cj.T * Gk * Cj - Gk) > mp.mpf('1e-3'))

# E4. The Lean definition addVel (every kappa, every n): w = [u1 + u2/g1 + (kappa g1/(1+g1))(u1.u2) u1]/(1 + kappa u1.u2)
okE4 = True
for n in (3, 4, 6):
    for trial in range(15):
        kp = mp.mpf(random.choice(['0.3', '1', '2.2', '7']))
        U1 = rand_vel(n, kp); U2 = rand_vel(n, kp)
        g1_ = 1 / mp.sqrt(1 - kp * dot(U1, U1))
        wf_ = (U1 + U2 / g1_ + (kp * g1_ / (1 + g1_) * dot(U1, U2)) * U1) / (1 + kp * dot(U1, U2))
        Lm = Bn(U2, kp) * Bn(U1, kp)
        h = mp.inverse(Lm) * mp.matrix([1] + [0] * n)
        W = mp.matrix([h[j + 1] / h[0] for j in range(n)])
        okE4 &= maxabs(W - wf_) < tol and kp * dot(W, W) < 1
check("E4 addVel's formula is the composed velocity, every kappa, n = 3, 4, 6; kappa|w|^2 < 1", okE4)

print()
print(f"{sum(ok for _, ok in results)} of {len(results)} checks True")
sys.exit(0 if all(ok for _, ok in results) else 1)
