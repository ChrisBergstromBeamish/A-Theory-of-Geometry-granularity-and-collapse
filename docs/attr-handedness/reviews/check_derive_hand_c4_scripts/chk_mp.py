# chk_mp.py: CHECK-DERIVE-HAND-C4, the checker's own high-precision checks (80 digits, mpmath),
# written independently of the deriver's c4_checks.py. The two-by-two form (Step 5), the turn's
# half angle from the product in SL(2,C) (5.4), the handedness reading (7d), (7e), (7f), and the
# antilinear exchange of the two doublet actions. Tolerance 1e-60 on 80-digit arithmetic.
import random
import sys
import mpmath as mp

mp.mp.dps = 80
random.seed(612202601)
tol = mp.mpf(10) ** (-60)
results = []


def check(name, ok):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name)


one = mp.matrix([[1, 0], [0, 1]])
sx = mp.matrix([[0, 1], [1, 0]])
sy = mp.matrix([[0, mp.mpc(0, -1)], [mp.mpc(0, 1), 0]])
sz = mp.matrix([[1, 0], [0, -1]])
sig = [sx, sy, sz]


def H(A):
    return A.transpose_conj()


def conjm(A):
    return mp.matrix([[mp.conj(A[i, j]) for j in range(A.cols)] for i in range(A.rows)])


def mabs(M):
    return max(abs(M[i, j]) for i in range(M.rows) for j in range(M.cols))


def vdot(a, b):
    return mp.fsum(a[i] * b[i] for i in range(len(a)))


def herm(C, X):
    t, x, y, z = X
    return C * t * one + x * sx + y * sy + z * sz


def read(C, Hm):
    t = mp.re(Hm[0, 0] + Hm[1, 1]) / (2 * C)
    z = mp.re(Hm[0, 0] - Hm[1, 1]) / 2
    x = mp.re(Hm[0, 1] + Hm[1, 0]) / 2
    y = mp.im(Hm[1, 0] - Hm[0, 1]) / 2
    return [t, x, y, z]


def Lam(C, A):
    M = mp.matrix(4, 4)
    for j in range(4):
        e = [0, 0, 0, 0]
        e[j] = 1
        col = read(C, A * herm(C, e) * H(A))
        for i in range(4):
            M[i, j] = col[i]
    return M


def Bm(kappa, u):
    n = len(u)
    uu = vdot(u, u)
    g = 1 / mp.sqrt(1 - kappa * uu)
    k = kappa * g ** 2 / (1 + g)
    M = mp.zeros(n + 1, n + 1)
    M[0, 0] = g
    for j in range(n):
        M[0, j + 1] = -g * kappa * u[j]
        M[j + 1, 0] = -g * u[j]
        for l in range(n):
            M[j + 1, l + 1] = (1 if j == l else 0) + k * u[j] * u[l]
    return M


def rand_vel(C):
    while True:
        u = [mp.mpf(random.uniform(-1, 1)) * C for _ in range(3)]
        if vdot(u, u) < mp.mpf('0.9') * C ** 2:
            return u


def rand_SL2():
    while True:
        A = mp.matrix([[mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(2)] for _ in range(2)])
        d = mp.det(A)
        if abs(d) > mp.mpf('0.2'):
            return A / mp.sqrt(d)


def dotsig(v):
    return v[0] * sx + v[1] * sy + v[2] * sz


def polar(C, LA):
    """Lambda = R(Q) B(w): w from Lambda^-1 (1,0); Q the space block of Lambda B(w)^-1."""
    kappa = 1 / C ** 2
    h = mp.inverse(LA) * mp.matrix([1, 0, 0, 0])
    w = [h[j] / h[0] for j in (1, 2, 3)]
    Rm = LA * Bm(kappa, [-x for x in w])
    Q = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3):
            Q[i, j] = Rm[i + 1, j + 1]
    return w, Q, Rm


def A_change(C, w):
    """(5.2): A_w = sqrt((g+1)/2) 1 - sqrt((g-1)/2) w-hat.sigma."""
    g = 1 / mp.sqrt(1 - vdot(w, w) / C ** 2)
    nw = mp.sqrt(vdot(w, w))
    if nw == 0:
        return one
    wh = [x / nw for x in w]
    return mp.sqrt((g + 1) / 2) * one - mp.sqrt((g - 1) / 2) * dotsig(wh)


def U_from_Q(Q):
    """The derivation's construction: 1 + sum_j (Q e_j . sigma) sigma_j = 2 conj(tr U) U."""
    M = one.copy()
    for j in range(3):
        col = [Q[0, j], Q[1, j], Q[2, j]]
        M = M + dotsig(col) * sig[j]
    # conj(tr U)^2 = det M / 4; choose a root, then U = M / (2 conj(tr U))
    ctr = mp.sqrt(mp.det(M) / 4)
    if abs(ctr) < mp.mpf('1e-30'):
        return None
    return M / (2 * ctr)


# ------------------------------------------------------------------------------------------
# M1. A_w acts as B(w); U acts as Q; every A in SL(2,C) is +-U A_w (Step 5, both directions)
# ------------------------------------------------------------------------------------------
ok1 = ok2 = ok3 = True
for _ in range(40):
    C = mp.mpf(random.choice(['1', '3', '0.7', '2.5']))
    kappa = 1 / C ** 2
    w = rand_vel(C)
    ok1 &= mabs(Lam(C, A_change(C, w)) - Bm(kappa, w)) < tol
    A = rand_SL2()
    LA = Lam(C, A)
    wA, Q, Rm = polar(C, LA)
    U = U_from_Q(Q)
    if U is None:
        continue
    ok2 &= mabs(U * H(U) - one) < tol and abs(mp.det(U) - 1) < tol
    for j in range(3):
        col = read(C, U * sig[j] * H(U))
        ok2 &= max(abs(col[i + 1] - Q[i, j]) for i in range(3)) < tol and abs(col[0]) < tol
    Arec = U * A_change(C, wA)
    ok3 &= min(mabs(Arec - A), mabs(Arec + A)) < tol
check("M1 (5.2) A_w = sqrt((g+1)/2) - sqrt((g-1)/2) w.sigma acts on X as the change B(w) (kappa = 1/C^2)", ok1)
check("M1 (5.2) the derivation's construction 1 + sum (Qe_j.sigma)sigma_j = 2 conj(tr U) U gives U in SU(2) acting as Q", ok2)
check("M1 (5.2)-(5.3) every random A in SL(2,C) equals +-U A_w, with (Q, w) its polar decomposition", ok3)

# ------------------------------------------------------------------------------------------
# M2. (5.4): A_{u2} A_{u1} = U A_w with U = cos(th/2) - i sin(th/2) m.sigma, tan(th/2) by (2.4),
# m along u1 x u2 (passive changes: A_u = exp(-eta u-hat.sigma/2))
# ------------------------------------------------------------------------------------------
ok = True
for _ in range(40):
    C = mp.mpf(1)
    u1 = rand_vel(C); u2 = rand_vel(C)
    A1 = A_change(C, u1); A2 = A_change(C, u2)
    L = Bm(1, u2) * Bm(1, u1)
    h = mp.inverse(L) * mp.matrix([1, 0, 0, 0])
    w = [h[j] / h[0] for j in (1, 2, 3)]
    U = A2 * A1 * mp.inverse(A_change(C, w))
    # read U = cos(th/2) - i sin(th/2) m.sigma: scalar part and the i sigma part
    c_half = mp.re(U[0, 0] + U[1, 1]) / 2
    v = [-mp.im((U * s_)[0, 0] + (U * s_)[1, 1]) / 2 for s_ in sig]     # sin(th/2) m
    g1 = 1 / mp.sqrt(1 - vdot(u1, u1)); g2 = 1 / mp.sqrt(1 - vdot(u2, u2))
    t1 = g1 * mp.sqrt(vdot(u1, u1)) / (1 + g1); t2 = g2 * mp.sqrt(vdot(u2, u2)) / (1 + g2)
    n1 = [x / mp.sqrt(vdot(u1, u1)) for x in u1]; n2 = [x / mp.sqrt(vdot(u2, u2)) for x in u2]
    ca = vdot(n1, n2)
    cr = [n1[1] * n2[2] - n1[2] * n2[1], n1[2] * n2[0] - n1[0] * n2[2], n1[0] * n2[1] - n1[1] * n2[0]]
    sa = mp.sqrt(vdot(cr, cr))
    T = t1 * t2 * sa / (1 + t1 * t2 * ca)
    if c_half < 0:
        c_half = -c_half; v = [-x for x in v]
    s_half = mp.sqrt(vdot(v, v))
    ok &= abs(s_half / c_half - T) < tol
    # axis along +u1 x u2
    ok &= max(abs(v[i] - s_half * cr[i] / sa) for i in range(3)) < tol
check("M2 (5.4): in SL(2,C), A_{u2}A_{u1} = U A_w with tan(theta/2) = tau1 tau2 sin a/(1 + tau1 tau2 cos a), axis along +u1 x u2", ok)

# ------------------------------------------------------------------------------------------
# M3. The handedness reading (7d), (7e)
# ------------------------------------------------------------------------------------------
def Lp_of(Pm):
    # the positive square root of a positive Hermitian 2x2 matrix of det 1
    return (Pm + one) / mp.sqrt(mp.re(Pm[0, 0] + Pm[1, 1]) + 2)


ok_W = ok_h = ok_hO = ok_W1 = ok_D7 = True
for _ in range(60):
    C = mp.mpf(1)
    Erest = mp.mpf(random.uniform(0.3, 3))
    p = [mp.mpf(random.uniform(-2, 2)) for _ in range(3)]
    Hh = mp.sqrt(Erest ** 2 + vdot(p, p))
    Pm = (Hh * one + dotsig(p)) / Erest
    Lp = Lp_of(Pm)
    uvec = mp.matrix([mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(2)])
    uvec = uvec / mp.sqrt(mp.re((H(uvec) * uvec)[0]))
    s = [mp.re((H(uvec) * s_ * uvec)[0]) for s_ in sig]        # spin direction, packet's axes
    A = rand_SL2()
    Pq = A * Pm * H(A)
    Lq = Lp_of(Pq)
    W = mp.inverse(Lq) * A * Lp
    ok_W &= mabs(W * H(W) - one) < tol and abs(mp.det(W) - 1) < tol
    q_ = read(C, Pq * Erest)
    pq = q_[1:]
    Nq = dotsig([x / mp.sqrt(vdot(pq, pq)) for x in pq])
    Wu = W * uvec
    h_new = mp.re((H(Wu) * Nq * Wu)[0])
    # the direction in which the packet's own observer (axes set from O by L(p)) reads O' moving:
    # O' readings of its own clock tick (C, 0) -> O readings A^-1 X A^-dag -> packet's L^-1 X L^-dag
    X = mp.inverse(Lp) * mp.inverse(A) * herm(C, [1, 0, 0, 0]) * H(mp.inverse(A)) * H(mp.inverse(Lp))
    r_ = read(C, X)
    d = [x / mp.sqrt(vdot(r_[1:], r_[1:])) for x in r_[1:]]
    ok_h &= abs(h_new + vdot(s, d)) < tol
    # the first observer: h = s . p-hat = -s . d_O with d_O = -p-hat
    ph = [x / mp.sqrt(vdot(p, p)) for x in p]
    h_old = mp.re((H(uvec) * dotsig(ph) * uvec)[0])
    ok_hO &= abs(h_old - vdot(s, ph)) < tol
    # (7d) W(A_w, p) = 1 when w is along p (either sense)
    r = mp.mpf(random.uniform(-0.9, 0.9))
    Aw = A_change(C, [r * x for x in ph])
    Ww = mp.inverse(Lp_of(Aw * Pm * H(Aw))) * Aw * Lp
    ok_W1 &= mabs(Ww - one) < tol
    # D7: the s = -1 action gives the same W
    Wm = Lq * mp.inverse(H(A)) * mp.inverse(Lp)
    ok_D7 &= mabs(W - Wm) < tol
check("M3 W = L(Ap)^-1 A L(p) is in SU(2) for every A in SL(2,C)", ok_W)
check("M3 (7.1): h after any change A = -s.d, d the direction in which the packet's own observer reads the new observer moving", ok_h)
check("M3 h_O = s.p-hat for the first observer (d_O = -p-hat)", ok_hO)
check("M3 (7d) W(A_w, p) = 1 for w along p, either sense", ok_W1)
check("M3 both doublet actions give the same W", ok_D7)
# W(A_w, p) != 1 when w is not along p (a generic draw)
p = [mp.mpf('0.3'), mp.mpf('-0.8'), mp.mpf('0.5')]
Pm = (mp.sqrt(1 + vdot(p, p)) * one + dotsig(p))
Aw = A_change(1, [mp.mpf('0.2'), mp.mpf('0.4'), mp.mpf('0.1')])
Ww = mp.inverse(Lp_of(Aw * Pm * H(Aw))) * Aw * Lp_of(Pm)
check("M3 (7d) W(A_w, p) differs from 1 when w is off p's line", mabs(Ww - one) > mp.mpf('1e-3'))

# overtaking: an observer the packet reads moving opposite to O reads -h
ok_ov = True
for _ in range(20):
    p = [mp.mpf(random.uniform(-2, 2)) for _ in range(3)]
    Pm = mp.sqrt(1 + vdot(p, p)) * one + dotsig(p)
    ph = [x / mp.sqrt(vdot(p, p)) for x in p]
    uvec = mp.matrix([mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(2)])
    uvec = uvec / mp.sqrt(mp.re((H(uvec) * uvec)[0]))
    h0 = mp.re((H(uvec) * dotsig(ph) * uvec)[0])
    # change along p's line with rapidity beyond the packet's: A = exp(r N/2) with eta + r < 0
    eta = mp.asinh(mp.sqrt(vdot(p, p)))
    r = -eta - mp.mpf(random.uniform(0.1, 2))
    A = mp.cosh(r / 2) * one + mp.sinh(r / 2) * dotsig(ph)
    Pq = A * Pm * H(A)
    W = mp.inverse(Lp_of(Pq)) * A * Lp_of(Pm)
    pq = read(1, Pq)[1:]
    Nq = dotsig([x / mp.sqrt(vdot(pq, pq)) for x in pq])
    h1 = mp.re((H(W * uvec) * Nq * (W * uvec))[0])
    ok_ov &= abs(h1 + h0) < tol and mabs(W - one) < tol
check("M3 overtaking along p's line (eta + r < 0): W = 1 and h' = -h (an instance of (7.1))", ok_ov)

# ------------------------------------------------------------------------------------------
# M4. (7f) the two doublet actions: the mirror exchanges them; no complex-LINEAR map does;
# an ANTILINEAR map u -> sigma_y u* does, and it keeps every turn
# ------------------------------------------------------------------------------------------
ok_anti = ok_turns = True
for _ in range(40):
    A = rand_SL2()
    # s = +1 action: u -> A u ; s = -1 action: u -> (A^dag)^-1 u
    lhs = sy * conjm(A) * sy           # sigma_y A* sigma_y (sigma_y^-1 = sigma_y)
    rhs = mp.inverse(H(A))
    ok_anti &= mabs(lhs - rhs) < tol
    # a turn U in SU(2): sigma_y U* sigma_y = U
    th = mp.mpf(random.uniform(0, 6)); m = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
    nm = mp.sqrt(vdot(m, m)); m = [x / nm for x in m]
    Ut = mp.cos(th / 2) * one - mp.mpc(0, 1) * mp.sin(th / 2) * dotsig(m)
    ok_turns &= mabs(sy * conjm(Ut) * sy - Ut) < tol
check("M4 the antilinear map u -> sigma_y u* carries the s = +1 action of every A in SL(2,C) to the s = -1 action: sigma_y A* sigma_y = (A^dag)^-1", ok_anti)
check("M4 ... and keeps every turn U in SU(2): sigma_y U* sigma_y = U", ok_turns)
# the generators: K_i = s(i/2)sigma_i; under u -> sigma_y u*, the generator X acts as sigma_y X* sigma_y
ok_gen = True
for i in range(3):
    Ji = sig[i] / 2
    Ki = mp.mpc(0, 1) * sig[i] / 2
    # for an antilinear K, K (exp(-i th J)) K^-1 = exp(conj(-i th) KJK^-1) = exp(i th sigma_y J* sigma_y)
    ok_gen &= mabs(sy * conjm(Ji) * sy + Ji) < tol           # sigma_y J* sigma_y = -J
    ok_gen &= mabs(sy * conjm(Ki) * sy - Ki) < tol           # sigma_y (i sigma/2)* sigma_y = +i sigma/2
check("M4 on generators: sigma_y J* sigma_y = -J and sigma_y K* sigma_y = K (with the antilinear conj of i this keeps exp(-i th J) and sends exp(eta K) to exp(-eta K))", ok_gen)

# a linear M that commutes with every sigma_i is a multiple of 1 (so keeps every K_i)
Ms = [mp.matrix([[mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(2)] for _ in range(2)]) for _ in range(3)]
# solve M sigma_i = sigma_i M as a linear system in the 4 entries: nullity 1
rows = []
for s_ in sig:
    for a in range(2):
        for b in range(2):
            row = [mp.mpc(0)] * 4
            for c in range(2):
                # (M s)_{ab} = sum_c M_{ac} s_{cb};  (s M)_{ab} = sum_c s_{ac} M_{cb}
                row[2 * a + c] += s_[c, b]
                row[2 * c + b] -= s_[a, c]
            rows.append(row)
Amat = mp.matrix(rows)
sv = mp.svd_c(Amat, compute_uv=False)
nullity = sum(1 for i in range(len(sv)) if abs(sv[i]) < tol)
check("M4 the complex-linear maps commuting with sigma_x, sigma_y, sigma_z form a space of dimension 1 (multiples of 1)", nullity == 1)

print()
print(f"{sum(o for _, o in results)} of {len(results)} checks PASS")
sys.exit(0 if all(o for _, o in results) else 1)
