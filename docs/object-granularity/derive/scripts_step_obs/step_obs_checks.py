"""DERIVE-STEP-OBS checks (object-granularity a6). Run: python -I -B -X utf8 step_obs_checks.py

Checks of proved statements only; nothing here carries a result. Symbolic identities with sympy
(exact); random steps, packets and factors with mpmath at 50 digits. Every line prints True or
False; the last line prints ALL TRUE when every check holds.
"""
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
random.seed(20261206)
results = []


def report(name, ok):
    results.append(bool(ok))
    print(f"{name}: {bool(ok)}")


# ---------------------------------------------------------------- vectors (mpmath, 3 coordinates)
def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return mp.sqrt(dot(a, a))


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def scale(s, a):
    return [s * x for x in a]


def rand_vec(r=mp.mpf(3)):
    return [mp.mpf(random.uniform(-1, 1)) * r for _ in range(3)]


def rand_unit():
    v = rand_vec()
    return scale(1 / norm(v), v)


def bx(n, g, b, x, u):
    return add(x, scale((g - 1) * dot(n, x) - g * b * u, n))


def bu(n, g, b, x, u):
    return g * (u - b * dot(n, x))


# ---------------------------------------------------------------- A. the change of units (U)
okA1 = okA2 = okA3 = okA4 = True
for _ in range(2000):
    x = rand_vec()
    t = mp.mpf(random.uniform(-5, 5))
    c = mp.mpf(random.uniform(0.1, 10))
    G = mp.exp(mp.mpf(random.uniform(-6, 6)))  # Gamma = exp(-W/C^2), any W
    d = norm(x) + c * abs(t)
    dP = norm(x) + (c / G) * abs(G * t)
    okA1 &= abs(dP - d) < mp.mpf(10) ** -40
    okA2 &= abs((-(c / G) ** 2 * (G * t) ** 2 + norm(x) ** 2) - (-(c ** 2) * t ** 2 + norm(x) ** 2)) < mp.mpf(10) ** -35
    dOne = norm(x) + c * abs(G * t)
    okA3 &= (min(1, G) * d - mp.mpf(10) ** -40 <= dOne <= max(1, G) * d + mp.mpf(10) ** -40)
    okA4 &= abs(abs(G * t) - G * abs(t)) < mp.mpf(10) ** -40
report("A1 units change: d with c/Gamma is the same number (2000 steps, W in [-6C^2, 6C^2])", okA1)
report("A2 units change: the interval with c/Gamma is the same number", okA2)
report("A3 units change with one c: min(1,G) d <= d_P <= max(1,G) d", okA3)
report("A4 units change: the time part is Gamma times", okA4)

# ---------------------------------------------------------------- B. relative motion (M), symbolic
g, b, u, a1, a2, a3, n1, n2, n3 = sp.symbols("gamma beta u a1 a2 a3 n1 n2 n3", real=True)
nvec = sp.Matrix([n1, n2, n3])
xvec = sp.Matrix([a1, a2, a3])
nx = (nvec.T * xvec)[0]
nn = (nvec.T * nvec)[0]
BX = xvec + ((g - 1) * nx - g * b * u) * nvec
BU = g * (u - b * nx)
interval_diff = sp.expand((-(BU ** 2) + (BX.T * BX)[0]) - (-(u ** 2) + (xvec.T * xvec)[0]))
# reduce modulo |n|^2 = 1 and gamma^2 (1 - beta^2) = 1 (a Groebner reduction; remainder 0 = identity)
rels = [n1 ** 2 + n2 ** 2 + n3 ** 2 - 1, g ** 2 * (1 - b ** 2) - 1]
k1, k2, k3, w = sp.symbols("k1 k2 k3 w", real=True)
G1 = sp.groebner(rels, n3, g, n1, n2, b, u, a1, a2, a3, k1, k2, k3, w, order="lex")
_, rem_int = G1.reduce(interval_diff)
report("B1 boost: the interval is the same number (sympy, exact, modulo |n| = 1 and gamma^2(1-beta^2) = 1)", sp.expand(rem_int) == 0)

# phase invariance, symbolic
kvec = sp.Matrix([k1, k2, k3])
nk = (nvec.T * kvec)[0]
BK = kvec + ((g - 1) * nk - g * b * w) * nvec
BW = g * (w - b * nk)
ph = sp.expand((BK.T * BX)[0] - BW * BU - ((kvec.T * xvec)[0] - w * u))
_, rem_ph = G1.reduce(ph)
report("B2 boost: every mode's phase is the same number (sympy, exact, same reduction)", sp.expand(rem_ph) == 0)
okBn = True
for _ in range(1000):
    n_ = rand_unit()
    be = mp.mpf(random.uniform(-0.999, 0.999))
    ga = 1 / mp.sqrt(1 - be ** 2)
    x_ = rand_vec()
    u_ = mp.mpf(random.uniform(-5, 5))
    X_ = bx(n_, ga, be, x_, u_)
    U_ = bu(n_, ga, be, x_, u_)
    okBn &= abs((-(U_ ** 2) + dot(X_, X_)) - (-(u_ ** 2) + dot(x_, x_))) < mp.mpf(10) ** -35
report("B1n boost: the interval is the same number (1000 random steps, 50 digits)", okBn)

# the map is M-4's split: own time T = sqrt(F)(tau - u.xi/(C^2 F)) and own length of xi on h
C, tau, V = sp.symbols("C tau V", positive=True)
X1, X2, X3 = sp.symbols("X1 X2 X3", real=True)
# take n = e1 (rotation invariance), platform event (tau, X), observer moving at V e1
F = 1 - V ** 2 / C ** 2
gam = 1 / sp.sqrt(F)
xi = sp.Matrix([X1 - V * tau, X2, X3])
T_own = sp.sqrt(F) * (tau - V * xi[0] / (C ** 2 * F))
len_sq_h = gam ** 2 * xi[0] ** 2 + xi[1] ** 2 + xi[2] ** 2  # h = 1 + (gamma^2 - 1) n n
e1 = sp.Matrix([1, 0, 0])
Xv = sp.Matrix([X1, X2, X3])
BXs = Xv + ((gam - 1) * X1 - gam * (V / C) * (C * tau)) * e1
BUs = gam * (C * tau - (V / C) * X1)
ok_time = sp.simplify(C * T_own - BUs) == 0
ok_len = sp.simplify(len_sq_h - (BXs.T * BXs)[0]) == 0
report("B3 the map (bx, bu) is M-4's split: C*T_own = bu and |xi|_h^2 = |bx|^2 (sympy, exact)", ok_time and ok_len)

# ---------------------------------------------------------------- C. the combined length under motion
okC1 = okC2 = okC3 = okC4 = True
worst = mp.mpf(0)
for _ in range(4000):
    n = rand_unit()
    beta = mp.mpf(random.uniform(-0.999, 0.999))
    gamma = 1 / mp.sqrt(1 - beta ** 2)
    K = gamma * (1 + abs(beta))
    x = rand_vec() if random.random() < 0.8 else [mp.mpf(0)] * 3
    uu = mp.mpf(random.uniform(-5, 5))
    X = bx(n, gamma, beta, x, uu)
    U = bu(n, gamma, beta, x, uu)
    d = norm(x) + abs(uu)
    dP = norm(X) + abs(U)
    okC1 &= dP <= K * d + mp.mpf(10) ** -40
    okC2 &= d <= K * dP + mp.mpf(10) ** -40
    worst = max(worst, dP / (K * d))
    # the inverse
    Xb = bx(n, gamma, -beta, X, U)
    Ub = bu(n, gamma, -beta, X, U)
    okC3 &= norm(add(Xb, scale(-1, x))) < mp.mpf(10) ** -35 and abs(Ub - uu) < mp.mpf(10) ** -35
    okC4 &= abs(K - (gamma + mp.sqrt(gamma ** 2 - 1))) < mp.mpf(10) ** -35 and abs(K - mp.e ** mp.atanh(abs(beta))) < mp.mpf(10) ** -35
report("C1 boost: d' <= gamma(1+|beta|) d (4000 random steps and velocities)", okC1)
report("C2 boost: d <= gamma(1+|beta|) d'", okC2)
report("C3 boost: the boost with -beta returns the step", okC3)
report("C4 Doppler factor: gamma(1+|beta|) = gamma + sqrt(gamma^2 - 1) = exp(artanh |beta|)", okC4)
print(f"   largest d'/(K d) seen: {mp.nstr(worst, 20)} (<= 1)")

# sharpness: pure time and light along the motion
okS = True
for _ in range(500):
    n = rand_unit()
    beta = mp.mpf(random.uniform(0, 0.999))
    gamma = 1 / mp.sqrt(1 - beta ** 2)
    K = gamma * (1 + beta)
    uu = mp.mpf(random.uniform(-5, 5))
    # pure time, either sign of beta
    for bb in (beta, -beta):
        X = bx(n, gamma, bb, [mp.mpf(0)] * 3, uu)
        U = bu(n, gamma, bb, [mp.mpf(0)] * 3, uu)
        okS &= abs(norm(X) + abs(U) - K * abs(uu)) < mp.mpf(10) ** -35
        okS &= abs(abs(U) - gamma * abs(uu)) < mp.mpf(10) ** -35
    xl = scale(uu, n)
    X = bx(n, gamma, beta, xl, uu)
    U = bu(n, gamma, beta, xl, uu)
    okS &= abs((norm(X) + abs(U)) - (norm(xl) + abs(uu)) / K) < mp.mpf(10) ** -35
report("C5 sharp: every pure-time step reads K d; every light step along the motion reads d/K", okS)

# ---------------------------------------------------------------- D. pairings: units change and motion
def pairing(shares, ks, oms, x, t):
    return sum(p * mp.expj(dot(k, x) - o * t) for p, k, o in zip(shares, ks, oms))


okD1 = okD2 = True
for _ in range(300):
    m = random.randint(1, 7)
    raw = [mp.mpf(random.uniform(0.05, 1)) for _ in range(m)]
    tot = sum(raw)
    shares = [r / tot for r in raw]
    c = mp.mpf(random.uniform(0.5, 3))
    ks = [rand_vec(mp.mpf(2)) for _ in range(m)]
    # CB-INSIDE: omega >= c |k|
    oms = [c * norm(k) + mp.mpf(random.uniform(0, 3)) for k in ks]
    x = rand_vec()
    t = mp.mpf(random.uniform(-4, 4))
    G = mp.exp(mp.mpf(random.uniform(-4, 4)))
    A = pairing(shares, ks, oms, x, t)
    AP = pairing(shares, ks, [o / G for o in oms], x, G * t)
    okD1 &= abs(A - AP) < mp.mpf(10) ** -35
    n = rand_unit()
    beta = mp.mpf(random.uniform(-0.95, 0.95))
    gamma = 1 / mp.sqrt(1 - beta ** 2)
    ks2 = [bx(n, gamma, beta, k, o / c) for k, o in zip(ks, oms)]
    oms2 = [c * bu(n, gamma, beta, k, o / c) for k, o in zip(ks, oms)]
    X = bx(n, gamma, beta, x, c * t)
    T = bu(n, gamma, beta, x, c * t) / c
    A2 = pairing(shares, ks2, oms2, X, T)
    okD2 &= abs(A - A2) < mp.mpf(10) ** -35 and all(o >= 0 for o in oms2)
report("D1 retime: the pairing of the same two configurations is the same number (300 packets)", okD1)
report("D2 boost with SHARE-M: the same pairing at the boosted step; every boosted frequency >= 0 under CB-INSIDE", okD2)

# ---------------------------------------------------------------- E. parallel packets: zero-interval passing steps
okE = True
for _ in range(300):
    m = random.randint(1, 6)
    raw = [mp.mpf(random.uniform(0.05, 1)) for _ in range(m)]
    tot = sum(raw)
    shares = [r / tot for r in raw]
    n = rand_unit()
    ks = [scale(mp.mpf(random.uniform(-2, 2)), n) for _ in range(m)]
    oms = [mp.mpf(random.uniform(0, 4)) for _ in range(m)]
    c = mp.mpf(random.uniform(0.5, 3))
    t0 = mp.mpf(random.uniform(-3, 3))
    # a unit vector across n
    v = rand_vec()
    v = add(v, scale(-dot(v, n), n))
    e = scale(1 / norm(v), v)
    xz = scale(c * abs(t0), e)
    A0 = pairing(shares, ks, oms, [mp.mpf(0)] * 3, t0)
    Az = pairing(shares, ks, oms, xz, t0)
    okE &= abs(A0 - Az) < mp.mpf(10) ** -35
    okE &= abs(norm(xz) ** 2 - c ** 2 * t0 ** 2) < mp.mpf(10) ** -35
report("E1 parallel packets: the pure-time pairing is the pairing at a step of zero interval", okE)

# ---------------------------------------------------------------- F. a clock rate of any nonzero complex value
okF = True
for _ in range(500):
    Fneg = -mp.mpf(random.uniform(0.001, 5))
    f = mp.mpc(0, mp.sqrt(-Fneg)) * random.choice([1, -1])
    En = mp.mpf(random.uniform(0.1, 9))
    tau = mp.mpf(random.uniform(0.1, 9))
    Cc = mp.mpf(random.uniform(0.1, 9))
    okF &= abs((f * En) * (tau / f) - En * tau) < mp.mpf(10) ** -40
    okF &= abs((Cc * f) * (tau / f) - Cc * tau) < mp.mpf(10) ** -40
    okF &= abs(mp.im(tau / f)) > 0 and abs(mp.re(tau / f)) < mp.mpf(10) ** -40
report("F1 f = +-i sqrt(-F): the action and the fourth length are the same real numbers; the duration alone is imaginary", okF)

# ---------------------------------------------------------------- G. the two routes of a remote reading, and I
okG = True
for _ in range(500):
    fO = mp.mpf(random.uniform(0.01, 1))
    fP = mp.mpf(random.uniform(0.01, 1))
    gO = 1 / mp.sqrt(1 - mp.mpf(random.uniform(0, 0.99)) ** 2)
    gP = 1 / mp.sqrt(1 - mp.mpf(random.uniform(0, 0.99)) ** 2)
    W_over_C2 = mp.log(fP / fO)  # the integral of f.dr from O's place to P's, over C^2
    clock_route = (fP / gP) / (fO / gO)
    I = W_over_C2 - mp.log(gP / gO)
    okG &= abs(clock_route - mp.e ** I) < mp.mpf(10) ** -40
    # O on a platform: the carrier of P's energy factor at O's place reads O's clock at 1/gamma_car
    clock_route_platform = (fP / gP) / fO
    carrier_route_platform = (gP * fP) / fO
    okG &= abs(carrier_route_platform / clock_route_platform - gP ** 2) < mp.mpf(10) ** -35
report("G1 clock-rate route: P reads O's duration times exp(I), I = W/C^2 - ln(gamma_P/gamma_O); with O on a platform the carrier route differs by gamma_P^2", okG)

# ---------------------------------------------------------------- H. the carrier, from W
okH = True
for _ in range(500):
    W = -mp.mpf(random.uniform(0, 8))  # W <= 0: Gamma >= 1
    G = mp.e ** (-W)
    beta = mp.sqrt(1 - 1 / G ** 2)
    gamma = 1 / mp.sqrt(1 - beta ** 2)
    okH &= abs(gamma - G) < mp.mpf(10) ** -35
    okH &= abs(G * (1 + beta) - (G + mp.sqrt(G ** 2 - 1))) < mp.mpf(10) ** -35
    okH &= abs(G * (1 + beta) - mp.e ** mp.acosh(G)) < mp.mpf(10) ** -35
report("H1 carrier: gamma = Gamma = exp(-W/C^2), Doppler factor Gamma + sqrt(Gamma^2-1) = exp(arcosh Gamma)", okH)

# ---------------------------------------------------------------- I. the own length surface
okI = True
for _ in range(500):
    k2 = mp.mpf(random.uniform(0.1, 3))  # 2G/C^2
    Min = mp.mpf(random.uniform(0.1, 5))
    fP = mp.mpf(random.uniform(0.01, 1))
    fx = mp.mpf(random.uniform(0.01, 1))
    LamP = k2 * Min / fP
    Lamx = k2 * Min / fx
    R = LamP  # on P's own surface
    okI &= abs(fP / fx - Lamx / R) < mp.mpf(10) ** -40
report("I1 on P's own length surface (R = Lambda_P) P reads the tick there times f_P/f_x = Lambda_x/R, finite", okI)

# ---------------------------------------------------------------- J. chains: the transitive argument
okJ = True
for _ in range(300):
    N = random.randint(2, 9)
    Ws = [mp.mpf(random.uniform(-2, 2)) for _ in range(N)]
    prod = mp.mpf(1)
    for Wk in Ws:
        prod *= mp.e ** (-Wk)
    okJ &= abs(prod - mp.e ** (-sum(Ws))) < mp.mpf(10) ** -35
    # composite d bound over the motion links multiplies
    Ks = [mp.mpf(1) / mp.sqrt(1 - mp.mpf(random.uniform(0, 0.9)) ** 2) for _ in range(N)]
    okJ &= all(kk >= 1 for kk in Ks)
report("J1 chains of N links: the bridge factors multiply to exp(-sum W/C^2); every factor of motion is at least 1", okJ)


# ---------------------------------------------------------------- K. every reading is at least the interval's size, attained
okK = True
for _ in range(1000):
    x = rand_vec()
    uu = mp.mpf(random.uniform(-5, 5))
    s2 = dot(x, x) - uu ** 2
    okK &= (norm(x) + abs(uu)) ** 2 >= abs(s2) - mp.mpf(10) ** -40
    nx = norm(x)
    if nx == 0:
        continue
    n = scale(1 / nx, x)
    if nx < abs(uu):
        sg = 1 if uu > 0 else -1
        be = nx / uu
        ga = 1 / mp.sqrt(1 - be ** 2)
        X = bx(n, ga, be, x, uu)
        U = bu(n, ga, be, x, uu)
        okK &= norm(X) < mp.mpf(10) ** -35 and abs(abs(U) - mp.sqrt(-s2)) < mp.mpf(10) ** -35
    elif abs(uu) < nx:
        be = uu / nx
        ga = 1 / mp.sqrt(1 - be ** 2)
        X = bx(n, ga, be, x, uu)
        U = bu(n, ga, be, x, uu)
        okK &= abs(U) < mp.mpf(10) ** -35 and abs(norm(X) - mp.sqrt(s2)) < mp.mpf(10) ** -35
report("K1 every reading d >= sqrt|interval|; the observer moving along the step reads it as pure time or pure space of that size (1000 steps)", okK)


# ---------------------------------------------------------------- L. observers in motion at one place: equal speeds, other directions
okL = True
for _ in range(500):
    sp_ = mp.mpf(random.uniform(0.05, 0.95))
    n1_ = rand_unit(); n2_ = rand_unit()
    u1 = scale(sp_, n1_); u2 = scale(sp_, n2_)  # equal speeds (C = 1), two directions
    g1 = 1 / mp.sqrt(1 - sp_ ** 2); g2 = g1
    tt = mp.mpf(random.uniform(0.1, 5))
    # O1's pure-time step on the platform's clock and rods (inverse of O1's map): u = g1 t, x = g1 u1 t
    xp = scale(g1 * tt, u1); up = g1 * tt
    # read by O2 (moving at u2 relative to the platform)
    X2 = bx(n2_, g2, sp_, xp, up); U2 = bu(n2_, g2, sp_, xp, up)
    grel = g1 * g2 * (1 - dot(u1, u2))
    brel = mp.sqrt(1 - 1 / grel ** 2) if grel > 1 else mp.mpf(0)
    krel = grel * (1 + brel)
    okL &= abs(abs(U2) - grel * tt) < mp.mpf(10) ** -30
    okL &= abs((norm(X2) + abs(U2)) - krel * tt) < mp.mpf(10) ** -30
    okL &= grel >= 1
report("L1 equal speeds in other directions (I = 0): each reads the other's pure-time step with time part gamma_rel t and d = k_rel d, gamma_rel = g1 g2 (1 - u1.u2) >= 1", okL)

print("ALL TRUE" if all(results) else "SOME FALSE")
