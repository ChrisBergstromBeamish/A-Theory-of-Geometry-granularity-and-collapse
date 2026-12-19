# Second check of Codex's textbook comparison of the Geometry (v0.6), 19 December 2026.
# Multiplicities on G/H (N17e, N18b, Codex B18, B19), the invariant metrics (N13a, N15a), the numbers of N15b,
# the Casimir values (Codex B21), the centre action of SU(3) (Codex B9), N13a', N21c, N22, N27b', N27c.
# Exact arithmetic throughout (sympy, Fraction, Python integers).
# Run: python -I -B -X utf8 check_metric_reps_numbers.py
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from itertools import product
from math import isqrt
import sympy as sp
from cyc12 import C, ZETA, ONE, ZERO, I_, mat, mmul, eye, diag, dagger, meq, scal, kron

z = ZETA


def say(*a):
    print(" ".join(str(x) for x in a))


# ---------------------------------------------------------------------------------------------
# 1. Multiplicities: dim {w : rho(h) w = conj(chi(h)) w for all h in H} = (1/9) sum_h chi(h) tr rho(h)
#    rho = D^j (x) C_(p,q) (x) u^n ; tr rho(h1^a h2^b) = (sum_m zeta^(2 m a)) * dimC * zeta^(tau (a+b)) * zeta^(n b)
def dimC(p, q):
    return (p + 1) * (q + 1) * (p + q + 2) // 2


def mult(twoj, p, q, n, r, s):
    tau = (p + 2 * q) % 3
    tot = ZERO
    for a, b in product(range(3), range(3)):
        chi = z ** (r * a + s * b)
        spin = ZERO
        for twom in range(-twoj, twoj + 1, 2):
            spin = spin + z ** (twom * a)
        tot = tot + chi * spin * C([dimC(p, q)]) * z ** (tau * (a + b)) * z ** (n * b)
    val = tot * C([Fr(1, 9)])
    assert val.c[1:] == (0, 0, 0), val
    return val.c[0]


def b18(twoj, p, q, n, r, s):
    tau = (p + 2 * q) % 3
    if (tau + n + s) % 3 != 0:
        return 0
    return dimC(p, q) * sum(1 for twom in range(-twoj, twoj + 1, 2) if (twom + tau + r) % 3 == 0)


allok = True
for twoj, (p, q), n, r, s in product(range(0, 5), [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (3, 0)],
                                     range(-6, 7), range(3), range(3)):
    allok &= (mult(twoj, p, q, n, r, s) == b18(twoj, p, q, n, r, s))
say("B18 formula (with chi(h1)=zeta^r, chi(h2)=zeta^s) equals the character average, all cases tested:", allok)
say("N18b: spin 1/2, colour triplet, ordinary (chi = 1): n = -3..3 ->",
    [(n, mult(1, 1, 0, n, 0, 0)) for n in range(-3, 4)])
say("N17e: spin 1/2, colour singlet, ordinary: n = -3..3 ->", [(n, mult(1, 0, 0, n, 0, 0)) for n in range(-3, 4)])
say("N17e: spin 1/2, colour singlet, twisted chi(h1)=zeta^-1 (r=2), chi(h2)=1 (s=0): n = -3..3 ->",
    [(n, mult(1, 0, 0, n, 2, 0)) for n in range(-3, 4)])
say("copies equal dim of colour rep times number of spin weights: sextet (2,0), spin 1/2, n=1:",
    mult(1, 2, 0, 1, 0, 0), "| octet (1,1), spin 1, n=0:", mult(2, 1, 1, 0, 0, 0),
    "| octet, spin 1/2, n=0:", mult(1, 1, 1, 0, 0, 0), "| antitriplet (0,1), spin 1/2, n=-2:", mult(1, 0, 1, -2, 0, 0))
# explicit fixed space of N18b: rho_n(h1) = diag(zeta^2,1) x I3 ; rho_n(h2) = zeta^(n+1) I6
for n in (2, -1, 5, 0, 1):
    r1 = scal(ONE, kron(diag(z, z ** -1), scal(z, eye(3))))
    r2 = scal(z ** n, kron(eye(2), scal(z, eye(3))))
    say("  n =", n, ": rho_n(h1) == diag(zeta^2,1) x I3:", meq(r1, kron(diag(z ** 2, 1), eye(3))),
        "| rho_n(h2) == zeta^(n+1) I6:", meq(r2, scal(z ** (n + 1), eye(6))),
        "| zeta^(n+1) == 1:", z ** (n + 1) == ONE)

# B9: centre action zeta^(p+2q) and zeta^(p-q) agree; dimensions
say("B9: p+2q == p-q (mod 3) for 0<=p,q<=6:", all((p + 2 * q - (p - q)) % 3 == 0 for p in range(7) for q in range(7)),
    "| dims (0,0),(1,0),(1,1),(2,0),(3,0):", [dimC(*x) for x in [(0, 0), (1, 0), (1, 1), (2, 0), (3, 0)]])

# ---------------------------------------------------------------------------------------------
# 2. Lie algebra basis, Casimirs, Ad(h1), invariant forms
I = sp.I
s1 = sp.Matrix([[0, 1], [1, 0]]); s2 = sp.Matrix([[0, -I], [I, 0]]); s3 = sp.Matrix([[1, 0], [0, -1]])
L = [None] * 9
L[1] = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
L[2] = sp.Matrix([[0, -I, 0], [I, 0, 0], [0, 0, 0]])
L[3] = sp.Matrix([[1, 0, 0], [0, -1, 0], [0, 0, 0]])
L[4] = sp.Matrix([[0, 0, 1], [0, 0, 0], [1, 0, 0]])
L[5] = sp.Matrix([[0, 0, -I], [0, 0, 0], [I, 0, 0]])
L[6] = sp.Matrix([[0, 0, 0], [0, 0, 1], [0, 1, 0]])
L[7] = sp.Matrix([[0, 0, 0], [0, 0, -I], [0, I, 0]])
L[8] = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, -2]]) / sp.sqrt(3)
T = [s / 2 for s in (s1, s2, s3)]
Tp = [L[a] / 2 for a in range(1, 9)]
say("normalization 2 tr(T_j T_k) = delta:",
    all(sp.simplify(2 * (T[j] * T[k]).trace() - (1 if j == k else 0)) == 0 for j in range(3) for k in range(3)),
    "| 2 tr(T'_a T'_b) = delta:",
    all(sp.simplify(2 * (Tp[a] * Tp[b]).trace() - (1 if a == b else 0)) == 0 for a in range(8) for b in range(8)))
cas2 = sp.simplify(sum((t * t for t in T), sp.zeros(2)))
cas3 = sp.simplify(sum((t * t for t in Tp), sp.zeros(3)))
say("B21: sum (sigma/2)^2 =", cas2.tolist(), "| sum (lambda/2)^2 =", cas3.tolist())
C2 = lambda p, q: sp.Rational(p * p + q * q + p * q + 3 * p + 3 * q, 3)
say("B21: C2(1,0) =", C2(1, 0), "| C2(1,1) =", C2(1, 1), "| j(j+1) at j=1/2:", sp.Rational(1, 2) * sp.Rational(3, 2))

# real basis of g = su(2) + su(3) + iR as 12 block matrices acting on C^2 + C^3 + C^1
def block(S2, S3, u):
    M = sp.zeros(6)
    M[0:2, 0:2] = S2
    M[2:5, 2:5] = S3
    M[5, 5] = u
    return M


basis = [block(I * t, sp.zeros(3), 0) for t in T] + [block(sp.zeros(2), I * t, 0) for t in Tp] + \
        [block(sp.zeros(2), sp.zeros(3), I)]


def coords(Y):
    # Y = (i sum s_j T_j, i sum c_a T'_a, i phi); s_j = 2 tr(-i Y_S T_j), c_a likewise, phi = -i Y_U
    YS, YC, YU = Y[0:2, 0:2], Y[2:5, 2:5], Y[5, 5]
    v = [sp.simplify(2 * (-I * YS * t).trace()) for t in T] + [sp.simplify(2 * (-I * YC * t).trace()) for t in Tp] + \
        [sp.simplify(-I * YU)]
    return sp.Matrix(v)


zs = sp.Rational(-1, 2) + I * sp.sqrt(3) / 2
H1 = block(sp.diag(zs, sp.conjugate(zs)), zs * sp.eye(3), 1)
H1i = block(sp.diag(sp.conjugate(zs), zs), sp.conjugate(zs) * sp.eye(3), 1)
Ad1 = sp.Matrix.hstack(*[coords(sp.expand(H1 * X * H1i)) for X in basis])
Ad1 = sp.simplify(Ad1)
say("Ad(h1) on the spin plane (rows/cols 1,2):", Ad1[0:2, 0:2].tolist(), "| on the rest is the identity:",
    sp.simplify(Ad1[2:, 2:] - sp.eye(10)) == sp.zeros(10) and Ad1[0:2, 2:] == sp.zeros(2, 10) and Ad1[2:, 0:2] == sp.zeros(10, 2))
R = Ad1[0:2, 0:2]
rot = lambda ang: sp.Matrix([[sp.cos(ang), -sp.sin(ang)], [sp.sin(ang), sp.cos(ang)]])
say("  in the order (s1, s2) the plane is turned by 2 pi/3:", sp.simplify(R - rot(2 * sp.pi / 3)) == sp.zeros(2))
# the document's coordinate: the entry above the diagonal is w = (s2 + i s1)/2, so (Re w, Im w) = (s2, s1)/2
swap = sp.Matrix([[0, 1], [1, 0]])
say("  in the order (Re w, Im w) = (s2, s1)/2 it is turned by 4 pi/3 (w -> zeta^2 w):",
    sp.simplify(swap * R * swap - rot(4 * sp.pi / 3)) == sp.zeros(2))


def invariant_forms_dim(mats, n, infinitesimal=False):
    syms = sp.symbols("m0:%d" % (n * (n + 1) // 2))
    M = sp.zeros(n)
    k = 0
    for i in range(n):
        for j in range(i, n):
            M[i, j] = syms[k]
            M[j, i] = syms[k]
            k += 1
    eqs = []
    for A in mats:
        E = (A.T * M + M * A) if infinitesimal else (A.T * M * A - M)
        eqs += [sp.expand(x) for x in E if sp.expand(x) != 0]
    if not eqs:
        return len(syms)
    Aeq, _ = sp.linear_eq_to_matrix(eqs, syms)
    return len(syms) - Aeq.rank(simplify=True)


say("N15a: dimension of the Ad(H)-invariant symmetric forms on g (Ad(h2) = identity):",
    invariant_forms_dim([Ad1], 12))
# Ad(G)-invariant forms: ad(X)^T M + M ad(X) = 0 for every basis X
ads = []
for X in basis:
    ads.append(sp.simplify(sp.Matrix.hstack(*[coords(sp.expand(X * Y - Y * X)) for Y in basis])))
say("Ad(G)-invariant symmetric forms on g (the family of N13a): dimension", invariant_forms_dim(ads, 12, True))
# N13b(i) and N15a(iii) on a sample: B(Y,Y) = -2 R_S^2 tr(Y_S^2) - 2 R_C^2 tr(Y_C^2) + R_E^2 phi^2
RS, RC, RE, x, wr, wi = sp.symbols("R_S R_C R_E x wr wi", real=True)
w = wr + I * wi
YS = sp.Matrix([[0, w], [-sp.conjugate(w), 0]])
say("N15a(iii): for Y_S in P, -2 R_S^2 tr(Y_S^2) =", sp.factor(sp.simplify(-2 * RS ** 2 * (YS * YS).trace())))
# the rigid symmetric top: Ad of a rotation by 2 pi/3 about z on so(3), invariant inertia forms
c3 = sp.Matrix([[sp.cos(2 * sp.pi / 3), -sp.sin(2 * sp.pi / 3), 0], [sp.sin(2 * sp.pi / 3), sp.cos(2 * sp.pi / 3), 0], [0, 0, 1]])
say("rigid body with a three-fold axis: invariant symmetric forms on so(3):", invariant_forms_dim([c3], 3))

# ---------------------------------------------------------------------------------------------
# 3. N13a': T = +-1/sqrt(2); squared length; eigenvalue
Tsym = sp.symbols("T", real=True)
say("N13a': solutions of 2 T^2 = 1:", sp.solve(sp.Eq(2 * Tsym ** 2, 1), Tsym))
th, nn, aa = sp.symbols("theta n a", real=True)
f = sp.exp(I * nn * th)
say("N13a': -(1/R^2) d^2/dtheta^2 e^{i n theta} / e^{i n theta} =", sp.simplify(-sp.diff(f, th, 2) / RE ** 2 / f),
    "| with da^2 = 2 dtheta^2:", sp.simplify(-sp.diff(f, th, 2) / (2 * RE ** 2) / f))

# ---------------------------------------------------------------------------------------------
# 4. N15b: the exact numbers
p2 = 506 ** 2 - 1
q2 = 140098 ** 2 - 1
s_ = p2 + q2
P = p2 * q2
say("N15b: p^2 =", p2, "| q^2 =", q2, "| p^2 + q^2 =", s_, "| p^2 q^2 =", P, "| 49 (p^2+q^2) =", 49 * s_)
# Y^T Y = (49 (p^2+q^2) - 46 sqrt(P)) / 36 ; check 26624907266 < Y^T Y < 26624907267 with integers only
lo, hi = 26624907266, 26624907267
# lo < (49 s - 46 r)/36  <=>  46 r < 49 s - 36 lo  <=>  2116 P < (49 s - 36 lo)^2  (both sides positive)
A_ = 49 * s_ - 36 * lo
B_ = 49 * s_ - 36 * hi
say("  49 s - 36*lo =", A_, "| 49 s - 36*hi =", B_)
say("  lower bound holds (2116 P < (49 s - 36 lo)^2):", A_ > 0 and 2116 * P < A_ * A_,
    "| upper bound holds ((49 s - 36 hi)^2 < 2116 P):", B_ > 0 and B_ * B_ < 2116 * P)
r_ = isqrt(P)
say("  isqrt(p^2 q^2) =", r_, "| p^2 q^2 is a perfect square:", r_ * r_ == P)
# Y^T Y formula: 2 tr(D^2) + m^2/4 with D = diag(-m, p-m, q-m), m = (p+q)/3
pp, qq = sp.symbols("p q", positive=True)
m = (pp + qq) / 3
D2 = m ** 2 + (pp - m) ** 2 + (qq - m) ** 2
say("  2 tr(D^2) + m^2/4 - (49(p^2+q^2) - 46 p q)/36 =", sp.simplify(2 * D2 + m ** 2 / 4 - (49 * (pp ** 2 + qq ** 2) - 46 * pp * qq) / 36),
    "| tr D =", sp.simplify(-m + (pp - m) + (qq - m)))
# rank-one inverse, exact rational test in dimension 12
import random
random.seed(20261219)
Yv = sp.Matrix([sp.Rational(random.randint(-9, 9), random.randint(1, 7)) for _ in range(12)])
al = sp.Rational(12, 73)
Mm = al * sp.eye(12) + Yv * Yv.T
Minv = (sp.eye(12) - Yv * Yv.T / (al + (Yv.T * Yv)[0])) / al
say("N15b: (alpha I + Y Y^T)(1/alpha)(I - Y Y^T/(alpha + Y^T Y)) == I for a rational Y, alpha = 12/73:",
    sp.simplify(Mm * Minv - sp.eye(12)) == sp.zeros(12))

# ---------------------------------------------------------------------------------------------
# 5. N21c: periods
t = sp.symbols("t", real=True)
say("N21c: lambda_8/2 exponents at t = 4 sqrt(3) pi:", sp.simplify((4 * sp.sqrt(3) * sp.pi) / (2 * sp.sqrt(3))),
    sp.simplify(-(4 * sp.sqrt(3) * sp.pi) / sp.sqrt(3)), "| eigenvalues of lambda_a/2, a<=7:",
    sorted(set(sum([list((L[a] / 2).eigenvals().keys()) for a in range(1, 8)], []))),
    "| eigenvalues of lambda_8/2:", list((L[8] / 2).eigenvals().keys()))
# N22
is1, is2, is3 = I * s1, I * s2, I * s3
say("N22: (i s1)(i s2) == -i s3:", (is1 * is2) == -I * s3, "| (i s2)(i s1) == i s3:", (is2 * is1) == I * s3,
    "| det(i s1), det(i s2):", is1.det(), is2.det())

# ---------------------------------------------------------------------------------------------
# 6. N27b'(ii), (iii)
say("N27b'(ii): multiplier exponent a - (a+b) - n b == -(n+1) b; with n = 2 (mod 3) it is 0 mod 3:",
    all(((a - (a + b) - n * b) - (-(n + 1) * b)) == 0 and ((-(n + 1) * b) % 3 == 0)
        for a in range(3) for b in range(3) for n in range(-7, 8) if n % 3 == 2))
say("  cos^3 at t = pi/3:", sp.cos(sp.pi / 3) ** 3, "| A cos t + B sin t with A = 1, B = 0 at pi/3:", sp.cos(sp.pi / 3),
    "| identity cos^3 t = (3 cos t + cos 3t)/4:", sp.simplify(sp.cos(t) ** 3 - (3 * sp.cos(t) + sp.cos(3 * t)) / 4) == 0)
say("N27b'(iii): -n b + k (a+b) + j a == 0 (mod 3) whenever k = n, j = -n (mod 3):",
    all((-n * b + k * (a + b) + j * a) % 3 == 0
        for a in range(3) for b in range(3) for n in range(-6, 7) for k in range(0, 9) for j in range(0, 9)
        if (k - n) % 3 == 0 and (j + n) % 3 == 0))

# ---------------------------------------------------------------------------------------------
# 7. N27c: (conj M)^-1 = M^T for a unitary M with entries in Q(i); the same wave in two bases
def cyc_from(a, b=0):
    return C([Fr(a), 0, 0, Fr(b)])  # a + b i


R12 = [[cyc_from(Fr(3, 5)), cyc_from(Fr(-4, 5)), ZERO], [cyc_from(Fr(4, 5)), cyc_from(Fr(3, 5)), ZERO], [ZERO, ZERO, ONE]]
Dph = diag(ONE, I_, cyc_from(0, -1))
R23 = [[ONE, ZERO, ZERO], [ZERO, cyc_from(Fr(5, 13)), cyc_from(0, Fr(-12, 13))], [ZERO, cyc_from(0, Fr(-12, 13)), cyc_from(Fr(5, 13))]]
M3 = mmul(mmul(R12, Dph), R23)
unit = meq(mmul(dagger(M3), M3), eye(3))
conjM = [[x.conj() for x in r] for r in M3]
MT = [[M3[j][i] for j in range(3)] for i in range(3)]
say("N27c(iii): M unitary:", unit, "| conj(M) M^T == I3:", meq(mmul(conjM, MT), eye(3)))
# the same wave: f(g) = sum_k w'_k^dag A v'_k with w'_k = sum_j M_jk w_j, v'_k = sum_j ((conj M)^-1)_kj v_j
random.seed(7)
def rvec(n):
    return [C([Fr(random.randint(-5, 5)), 0, 0, Fr(random.randint(-5, 5))]) for _ in range(n)]
ws = [rvec(6) for _ in range(3)]
vs = [rvec(6) for _ in range(3)]
Amat = [rvec(6) for _ in range(6)]  # any 6 x 6 matrix stands for rho_n(g^-1)
def bil(wv, A, vv):
    Av = [sum((A[i][k] * vv[k] for k in range(6)), ZERO) for i in range(6)]
    return sum((wv[i].conj() * Av[i] for i in range(6)), ZERO)
f1 = sum((bil(ws[j], Amat, vs[j]) for j in range(3)), ZERO)
wp = [[sum((M3[j][k] * ws[j][i] for j in range(3)), ZERO) for i in range(6)] for k in range(3)]
cMinv = MT  # (conj M)^-1 = M^T for unitary M
vp = [[sum((cMinv[k][j] * vs[j][i] for j in range(3)), ZERO) for i in range(6)] for k in range(3)]
f2 = sum((bil(wp[k], Amat, vp[k]) for k in range(3)), ZERO)
say("N27c(i): the same wave in the two bases:", f1 == f2)
