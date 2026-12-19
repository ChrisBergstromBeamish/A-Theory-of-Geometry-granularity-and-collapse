# Second check of Codex's textbook comparison of the Geometry (v0.6), 19 December 2026.
# The group H, the quotient G/H, the returns, the kernel of the left action, the textbook's
# common kernel, the textbook's Z/6 element, and the construction of N9h(c). Exact arithmetic.
# Run: python -I -B -X utf8 check_group_H.py
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from itertools import product
from cyc12 import (C, ZETA, I_, ONE, ZERO, WPOW, mat, mmul, eye, diag, dagger, meq, scal, det,
                   kron, trace)

z = ZETA
out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)


# --- zeta
say("zeta^3 == 1:", z ** 3 == ONE, "| zeta != 1:", not (z == ONE),
    "| zeta^-2 == zeta:", z ** -2 == z, "| 1+zeta+zeta^2 == 0:", (ONE + z + z ** 2).is_zero())

# --- elements of G as triples (S 2x2, U 3x3, u 1x1)
Delta = diag(z, z ** -1)


def gmul(g, h):
    return (mmul(g[0], h[0]), mmul(g[1], h[1]), mmul(g[2], h[2]))


def ginv(g):
    return (dagger(g[0]), dagger(g[1]), dagger(g[2]))


def geq(g, h):
    return meq(g[0], h[0]) and meq(g[1], h[1]) and meq(g[2], h[2])


def gpow(g, n):
    r = (eye(2), eye(3), eye(1))
    base = g if n >= 0 else ginv(g)
    for _ in range(abs(n)):
        r = gmul(r, base)
    return r


def in_G(g):
    ok = True
    for k, M in enumerate(g):
        ok &= meq(mmul(dagger(M), M), eye(len(M)))
        if k < 2:
            ok &= det(M) == ONE
    return ok


e = (eye(2), eye(3), eye(1))
h1 = (Delta, scal(z, eye(3)), eye(1))
h2 = (eye(2), scal(z, eye(3)), [[z]])
say("N9b: h1 in G:", in_G(h1), "| h2 in G:", in_G(h2))
say("N9c: h1 h2 == h2 h1:", geq(gmul(h1, h2), gmul(h2, h1)),
    "| h1^3 == e:", geq(gpow(h1, 3), e), "| h2^3 == e:", geq(gpow(h2, 3), e))

H = {}
for a, b in product(range(3), range(3)):
    H[(a, b)] = gmul(gpow(h1, a), gpow(h2, b))
# formula of N9c
okf = all(geq(H[(a, b)], (diag(z ** a, z ** -a), scal(z ** (a + b), eye(3)), [[z ** b]])) for a, b in H)
say("N9c formula h1^a h2^b = (diag(z^a,z^-a), z^(a+b) I3, z^b) for a,b in 0..2:", okf)
# negative exponents too
okneg = all(geq(gmul(gpow(h1, a), gpow(h2, b)), (diag(z ** a, z ** -a), scal(z ** (a + b), eye(3)), [[z ** b]]))
            for a, b in product(range(-4, 5), range(-4, 5)))
say("N9c formula for a,b in -4..4:", okneg)
elts = list(H.values())
distinct = all(not geq(elts[i], elts[j]) for i in range(9) for j in range(i + 1, 9))
closed = all(any(geq(gmul(x, y), w) for w in elts) for x in elts for y in elts)
say("N9d: nine distinct:", distinct, "| closed under products:", closed)


def inH(g):
    return any(geq(g, w) for w in elts)


# --- N9h: not a product of subgroups of the factors
projS = []
projC = []
projU = []
for w in elts:
    if not any(meq(w[0], x) for x in projS):
        projS.append(w[0])
    if not any(meq(w[1], x) for x in projC):
        projC.append(w[1])
    if not any(meq(w[2], x) for x in projU):
        projU.append(w[2])
say("N9h: sizes of the three projections of H:", len(projS), len(projC), len(projU),
    "| product of sizes:", len(projS) * len(projC) * len(projU), "| |H| =", len(elts))
say("N9h: (Delta, I3, 1) in H:", inH((Delta, eye(3), eye(1))))

# --- N9i: H not normal; the core of H (kernel of the left action)
isig2 = mat([[0, 1], [-1, 0]])
isig1 = [[ZERO, I_], [I_, ZERO]]
k2 = (isig2, eye(3), eye(1))
k1 = (isig1, eye(3), eye(1))
c = gmul(gmul(k2, h1), ginv(k2))
say("N9i: k h1 k^-1 == (Delta^-1, zeta I3, 1):", geq(c, (diag(z ** -1, z), scal(z, eye(3)), eye(1))),
    "| in H:", inH(c))
# a further element of SU(2) with entries in Q(i): S = [[a, -conj b],[b, conj a]], a = (1+i)/2, b = (1+i)/2
half = C([Fr(1, 2)])
a_ = half * (ONE + I_)
b_ = half * (ONE + I_)
S3 = [[a_, -(b_.conj())], [b_, a_.conj()]]
U3 = mat([[0, 0, 1], [1, 0, 0], [0, 1, 0]])  # a permutation matrix with det 1
k3 = (S3, U3, [[C([Fr(3, 5), Fr(0), Fr(0), Fr(4, 5)])]])  # u = (3 + 4i)/5
say("test element k3 in G:", in_G(k3))
core = []
for (a, b), w in H.items():
    stays = all(inH(gmul(gmul(k, w), ginv(k))) for k in (k1, k2, k3))
    if stays:
        core.append((a, b))
say("core test (h kept in H under conjugation by three test elements):", core)
central = all(geq(gmul(k, H[(0, b)]), gmul(H[(0, b)], k)) for b in range(3) for k in (k1, k2, k3))
say("h2^b commute with the test elements:", central)

# --- N11c, N11d: which factors each return needs
table = {}
for (a, b), w in H.items():
    if (a, b) == (0, 0):
        continue
    need = []
    if not meq(w[0], eye(2)):
        need.append("spin")
    if not meq(w[1], eye(3)):
        need.append("colour")
    if not meq(w[2], eye(1)):
        need.append("electric")
    table.setdefault(tuple(need), []).append((a, b))
for k_, v in table.items():
    say("N11d: needs", k_, ":", v)
# the path of N11c ends at h: colour factor diag(e^{2pi i r/3}, e^{2pi i r/3}, e^{-4 pi i r/3}) at t=1 equals zeta^r I3
say("N11c endpoint: zeta^(-2r) == zeta^r for r=0,1,2:", all(z ** (-2 * r) == z ** r for r in range(3)))

# --- B16: pi_1(G/H): elements (a, B) of p^{-1}(H) map to h1^a h2^(B mod 3)
okp = all(geq((diag(z ** a, z ** -a), scal(z ** (a + B), eye(3)), [[z ** B]]), H[(a % 3, B % 3)])
          for a in range(3) for B in range(-7, 8))
say("B16: (Delta^a, zeta^(a+B) I3, exp(2 pi i B/3)) = h1^a h2^(B mod 3):", okp)

# --- N26b / N15a: Ad(h1^a h2^b) on the spin plane: w -> zeta^(2a) w
okad = True
for (a, b), w in H.items():
    Sa = w[0]
    for (x, ww) in [(C([1]), C([0, 1])), (C([0, 0, 1]), C([2, 0, 0, 1]))]:
        Y = [[I_ * x, ww], [-(ww.conj()), -(I_ * x)]]
        Z = mmul(mmul(Sa, Y), dagger(Sa))
        okad &= (Z[0][0] == I_ * x) and (Z[0][1] == (z ** (2 * a)) * ww)
say("N26b: Ad(h1^a h2^b) keeps x and multiplies w by zeta^(2a):", okad,
    "| zeta^(2a) for a=0,1,2 equals 1, zeta^2, zeta:", [z ** (2 * a) for a in range(3)] == [ONE, z ** 2, z])

# --- N9h(c): Lambda and Theta
def Lam(S):
    A = [[S[0][0], S[0][1], ZERO], [S[1][0], S[1][1], ZERO], [ZERO, ZERO, ONE]]
    Si = dagger(S)
    B = [[ONE, ZERO, ZERO], [ZERO, Si[0][0], Si[0][1]], [ZERO, Si[1][0], Si[1][1]]]
    return mmul(A, B)


def Theta(u):
    return diag(u ** -1, u ** -1, u ** 2)


ok_DD = meq(mmul(diag(z, z ** -1, 1), diag(1, z ** -1, z)), scal(z, eye(3)))
say("N9h(c): diag(Delta,1) diag(1,Delta^-1) == zeta I3:", ok_DD)
okL = True
okT = True
okf = True
u0 = C([Fr(3, 5), Fr(0), Fr(0), Fr(4, 5)])
tests_S = [S3, mat([[Fr(3, 5), Fr(-4, 5)], [Fr(4, 5), Fr(3, 5)]]), isig2]
tests_U = [U3, eye(3), mat([[0, 1, 0], [-1, 0, 0], [0, 0, 1]])]
for S in tests_S:
    okL &= meq(Lam(mmul(S, Delta)), scal(z, Lam(S)))
    okL &= det(Lam(S)) == ONE and meq(mmul(dagger(Lam(S)), Lam(S)), eye(3))
okT &= meq(Theta(z * u0), scal(z ** -1, Theta(u0))) and det(Theta(u0)) == ONE


def fmid(g):
    S, U, u = g
    return mmul(mmul(U, dagger(Lam(S))), Theta(u[0][0]))


for S in tests_S:
    for U in tests_U:
        g = (S, U, [[u0]])
        base = fmid(g)
        for w in elts:
            gw = gmul(g, w)
            okf &= meq(fmid(gw), base) and (gw[2][0][0] ** 3 == u0 ** 3)
say("N9h(c): Lambda(S Delta) == zeta Lambda(S), Lambda(S) in SU(3):", okL,
    "| Theta(zeta u) == zeta^-1 Theta(u), det 1:", okT,
    "| f unchanged on all nine representatives:", okf)
# the inverse: with u' = zeta^b u and S' = S Delta^a the representative changes by h1^a h2^b
okinv = True
for S in tests_S:
    for U in tests_U:
        V = fmid((S, U, [[u0]]))
        for a, b in product(range(3), range(3)):
            Sp = mmul(S, gpow(h1, a)[0])
            up = (z ** b) * u0
            rep = (Sp, mmul(mmul(V, dagger(Theta(up))), Lam(Sp)), [[up]])
            okinv &= inH(gmul(ginv((S, U, [[u0]])), rep))
say("N9h(c): every choice in the inverse gives the same point of G/H:", okinv)

# --- textbook: the common kernel of rho_{-3}, rho_2, rho_{-1} (B13), inside the 27-element group
#     generated by (Delta,1,1), (1, zeta I3, 1), (1,1,zeta); and two further elements
def rho(n, g, colour):
    S, U, u = g
    m = kron(S, U) if colour else S
    return scal(u[0][0] ** n, m)


ker = []
for a, cc, b in product(range(3), range(3), range(3)):
    g = (diag(z ** a, z ** -a), scal(z ** cc, eye(3)), [[z ** b]])
    if meq(rho(-3, g, False), eye(2)) and meq(rho(2, g, True), eye(6)) and meq(rho(-1, g, True), eye(6)):
        ker.append((a, cc, b))
say("B13: common kernel inside the 27-element test group (a, colour exponent, b):", ker)
mI = (scal(-1, eye(2)), eye(3), eye(1))
say("B13: (-I2, I3, 1) in the common kernel:", meq(rho(-3, mI, False), eye(2)))
say("rho_-3(h1) == Delta:", meq(rho(-3, h1, False), Delta),
    "| rho_2(h1) == diag(zeta^2,1) x I3:", meq(rho(2, h1, True), kron(diag(z ** 2, 1), eye(3))))

# --- the textbook's Z/6 element z = (zeta I3, -I2, exp(i pi/3)) with integer hypercharge Yhat = 6Y
w2 = WPOW[2]  # exp(i pi / 3)
fields = {"Q_L": (1, 1, 1), "u_R": (1, 0, 4), "d_R": (1, 0, -2), "L_L": (0, 1, -3), "e_R": (0, 0, -6),
          "Higgs": (0, 1, 3), "nu_R (if present)": (0, 0, 0)}
okz = True
for name, (trip, doub, Yh) in fields.items():
    phase = (z if trip else ONE) * (C([-1]) if doub else ONE) * (w2 ** Yh)
    okz &= phase == ONE
    say("  Z/6 element on", name, ": acts as 1:", phase == ONE)
orders = [k for k in range(1, 7) if (z ** k == ONE) and ((-1) ** k == 1) and (w2 ** k == ONE)]
say("B12: order of (zeta I3, -I2, exp(i pi/3)):", orders[0] if orders else None)

# --- U(3) = (SU(3) x U(1)) / <(zeta I3, zeta)>: phi(U, u) = u^-1 U; kernel elements
say("U(3) map: phi(zeta^b I3, zeta^b) == I3 for b = 0,1,2:",
    all(meq(scal(z ** -b, scal(z ** b, eye(3))), eye(3)) for b in range(3)))
# U(3) is SU(3) x U(1) as a manifold: V -> (V diag(1,1,det V^-1), det V); test on V = u0 * U3
V = scal(u0, U3)
dV = det(V)
A = mmul(V, diag(1, 1, dV ** -1))
say("U(3) -> SU(3) x U(1): det of first part == 1:", det(A) == ONE, "| back:", meq(mmul(A, diag(1, 1, dV)), V))
