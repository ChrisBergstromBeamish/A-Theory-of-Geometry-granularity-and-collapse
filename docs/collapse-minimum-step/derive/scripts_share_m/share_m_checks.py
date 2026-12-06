"""DERIVE-SHARE-M checks (collapse-minimum-step a8). Exact algebra with sympy; quadrature with
mpmath at 50 digits. Each line prints its label and True or False; the last line prints ALL TRUE
only if every check holds. The checks recompute statements proved in Lean or by hand in
DERIVE-SHARE-M.md; the numbers used here are a check's choices and carry no result.

Run: python -I -B -X utf8 share_m_checks.py
"""
import itertools
import random

import mpmath
import sympy as sp

results = []


def check(label, ok):
    results.append(bool(ok))
    print(f"{label}: {bool(ok)}")


# Symbols. n is a unit direction written by two angles, so no constraint is needed.
th, ph = sp.symbols("theta phi", real=True)
g, b, a = sp.symbols("gamma beta a", real=True)
k1, k2, k3, p1, p2, p3 = sp.symbols("k1 k2 k3 p1 p2 p3", real=True)
w = sp.symbols("w", positive=True)
n = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
k = sp.Matrix([k1, k2, k3])
p = sp.Matrix([p1, p2, p3])


def dot(x, y):
    return (x.T * y)[0]


def bx(nv, gam, bet, x, u):
    return x + ((gam - 1) * dot(nv, x) - gam * bet * u) * nv


def bu(nv, gam, bet, x, u):
    return gam * (u - bet * dot(nv, x))


# S1: the identity of SM-1 (i): bu(p, e) - a*bu(k, w) = -g*b*<n, p - a k>, with e = a*w.
e = a * w
lhs = bu(n, g, b, p, e) - a * bu(n, g, b, k, w)
rhs = -(g * b * dot(n, p - a * k))
check("S1 identity bu(p,e) - a bu(k,w) = -gamma beta <n, p - a k>", sp.simplify(lhs - rhs) == 0)

# S2: DB is kept by the change at a place (linearity of bx, bu).
ok = sp.simplify(bx(n, g, b, a * k, a * w) - a * bx(n, g, b, k, w)) == sp.zeros(3, 1)
ok = ok and sp.simplify(bu(n, g, b, a * k, a * w) - a * bu(n, g, b, k, w)) == 0
check("S2 DB kept: bx(a k, a w) = a bx(k, w), bu(a k, a w) = a bu(k, w)", ok)

# S3: the rest reader of a mode strictly inside. n = k/|k|, beta = |k|/w, gamma = w/sqrt(w^2-|k|^2).
kk = sp.symbols("kk", positive=True)  # |k|
w3 = sp.symbols("w3", positive=True)
kv = sp.Matrix([kk, 0, 0])
nk = sp.Matrix([1, 0, 0])
betR = kk / w3
gamR = w3 / sp.sqrt(w3**2 - kk**2)
kR = sp.simplify(bx(nk, gamR, betR, kv, w3))
wR = sp.simplify(bu(nk, gamR, betR, kv, w3))
ok = kR == sp.zeros(3, 1) and sp.simplify(wR - sp.sqrt(w3**2 - kk**2)) == 0
ok = ok and sp.simplify(gamR**2 * (1 - betR**2) - 1) == 0
check("S3 the rest reader reads k = 0 and the rest frequency sqrt(w^2 - |k|^2)", ok)
e3 = sp.symbols("e3", real=True)
pv = (e3 / w3) * kv
check("S3b DB p = (e/w) k gives the rest reader's momentum zero",
      sp.simplify(bx(nk, gamR, betR, pv, e3)) == sp.zeros(3, 1))
# Conversely: momentum zero at the rest reader, read back by the inverse map, is (e/w) k.
eR = sp.symbols("eR", real=True)
p_back = bx(nk, gamR, -betR, sp.zeros(3, 1), eR)
e_back = bu(nk, gamR, -betR, sp.zeros(3, 1), eR)
k_back = bx(nk, gamR, -betR, sp.zeros(3, 1), wR)
w_back = bu(nk, gamR, -betR, sp.zeros(3, 1), wR)
ok = sp.simplify(k_back - kv) == sp.zeros(3, 1) and sp.simplify(w_back - w3) == 0
ok = ok and sp.simplify(p_back - (e_back / w_back) * k_back) == sp.zeros(3, 1)
check("S3c MODE-REST read back gives p = (e/w) k (the inverse map)", ok)

# S4: with MODE-REST, every reader reads the same action: (gamma eR)/(gamma wR) for every motion of
# the reader relative to the rest reader (moving_observer_reads with boost_pure_time on the wave).
gg, bb = sp.symbols("gg bb", real=True)
e_any = bu(n, gg, bb, sp.zeros(3, 1), eR)
w_any = bu(n, gg, bb, sp.zeros(3, 1), wR)
check("S4 at rest with the reader: energy and frequency both gamma times", sp.simplify(e_any / w_any - eR / wR) == 0)

# S5: every reader reads a nonnegative frequency exactly when |k| <= w (CB-INSIDE).
# Along n = k/|k|: bu = gamma (w - beta |k|); its sign for beta in (-1, 1).
bt = sp.symbols("bt", real=True)
ws, ks = sp.symbols("ws ks", positive=True)
expr = ws - bt * ks
ok = sp.simplify(expr.subs(bt, ws / ks) ) == 0  # zero exactly at beta = w/|k|, inside (-1,1) iff w < |k|
random.seed(20261206)
for _ in range(200):
    wv = sp.Rational(random.randint(1, 50), random.randint(1, 50))
    kvv = sp.Rational(random.randint(1, 50), random.randint(1, 50))
    inside = kvv <= wv
    # minimum over beta in (-1,1) of (w - beta |k|) is approached at beta -> 1: w - |k|
    worst = wv - kvv
    neg_reader = (not inside)  # then beta = (w/|k| + 1)/2 gives a negative reading
    if neg_reader:
        betv = (wv / kvv + 1) / 2
        ok = ok and (betv < 1) and (wv - betv * kvv < 0)
    else:
        ok = ok and worst >= 0
check("S5 every reader nonnegative iff CB-INSIDE (200 random modes, exact)", ok)

# S6: one motion. a' = bu(p,e)/bu(k,w) equals a exactly when beta <n, p - a k> = 0 (random exact).
ok = True
for _ in range(300):
    kvr = sp.Matrix([sp.Rational(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3)])
    nrm = sp.sqrt(dot(kvr, kvr))
    wv = nrm + sp.Rational(random.randint(1, 9), random.randint(1, 9))  # strictly inside
    av = sp.Rational(random.randint(1, 9), random.randint(1, 9))
    pvr = sp.Matrix([sp.Rational(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3)])
    nv = sp.Matrix([sp.Rational(3, 5), sp.Rational(4, 5), 0]) if random.random() < 0.5 else sp.Matrix([0, sp.Rational(5, 13), sp.Rational(12, 13)])
    betv = sp.Rational(random.randint(-9, 9), 10)
    gamv = 1 / sp.sqrt(1 - betv**2)
    ap = bu(nv, gamv, betv, pvr, av * wv) / bu(nv, gamv, betv, kvr, wv)
    cond = sp.simplify(betv * dot(nv, pvr - av * kvr)) == 0
    ok = ok and ((sp.simplify(ap - av) == 0) == cond)
check("S6 one motion: a' = a iff beta <n, p - a k> = 0 (300 random exact cases)", ok)

# S7: SR-L26 as an instance: light along n with momentum (E/C) along n: energy and frequency both
# change by gamma (1 - beta).
Ec, Cc, om = sp.symbols("E C omega", positive=True)
nn = sp.Matrix([1, 0, 0])
kl = (om / Cc) * nn
pl = (Ec / Cc) * nn
Ep = Cc * bu(nn, g, b, pl, Ec / Cc)
omp = Cc * bu(nn, g, b, kl, om / Cc)
check("S7 SR-L26: light along the motion, energy and frequency both gamma(1 - beta)",
      sp.simplify(Ep - g * (1 - b) * Ec) == 0 and sp.simplify(omp - g * (1 - b) * om) == 0)

# S8: light in every direction m (unit), momentum (E/C) m: the same factor gamma(1 - beta<n,m>).
m = sp.Matrix([sp.sin(sp.Symbol("t2")) , sp.cos(sp.Symbol("t2")), 0])
kl2 = (om / Cc) * m
pl2 = (Ec / Cc) * m
Ep2 = Cc * bu(n, g, b, pl2, Ec / Cc)
omp2 = Cc * bu(n, g, b, kl2, om / Cc)
check("S8 light in every direction: energy and frequency by one factor",
      sp.simplify(Ep2 / Ec - omp2 / om) == 0)

# S9: GRN-26's moving-centre clause is consistent: for a mode at rest with a reader R (k = 0 there),
# a reader seeing it move at V reads E' = gamma E0, omega' = gamma omega0, k' = gamma omega0 V / C^2;
# the phase rate along the centre's path, omega' - <k', V>, is omega0/gamma, so E'/(phase rate)
# = gamma^2 E0/omega0, while E'/omega' = E0/omega0.
V, E0, w0 = sp.symbols("V E0 omega0", positive=True)
gV = 1 / sp.sqrt(1 - V**2 / Cc**2)
Epr = gV * E0
ompr = gV * w0
kpr = gV * w0 * V / Cc**2
rate = sp.simplify(ompr - kpr * V)
ok = sp.simplify(rate - w0 / gV) == 0 and sp.simplify(Epr / ompr - E0 / w0) == 0
ok = ok and sp.simplify(Epr / rate - gV**2 * E0 / w0) == 0
check("S9 GRN-26 moving centre: phase rate omega0/gamma, E'/omega' = E0/omega0", ok)

# S10: motion across every wave vector (k ⟂ n) with momentum along the wave vector: SHARE-M holds
# for that motion whatever the size of the momentum.
lam = sp.symbols("lam", real=True)
kperp = sp.Matrix([0, kk, 0])
pperp = lam * kperp
nx = sp.Matrix([1, 0, 0])
ap = bu(nx, g, b, pperp, a * w) / bu(nx, g, b, kperp, w)
check("S10 motion across the wave vectors, momentum along them: a' = a", sp.simplify(ap - a) == 0)

# S11: SM-3, finite. For N modes the identity sum_j c_j/(1 - s t_j) = 0 near s = 0 forces each
# grouped coefficient to zero when the t_j are distinct: the map from c to the series coefficients
# (moments sum_j c_j t_j^m, m = 0..N-1) is the Vandermonde matrix, with determinant
# prod_{i<j}(t_j - t_i). Checked for N = 1 to 6 symbolically.
ok = True
for N in range(1, 7):
    ts = sp.symbols(f"t0:{N}")
    Vm = sp.Matrix(N, N, lambda mm, j: ts[j] ** mm)
    det = sp.factor(Vm.det())
    target = sp.prod([ts[j] - ts[i] for i in range(N) for j in range(i + 1, N)])
    ok = ok and sp.simplify(det - target) == 0
check("S11 SM-3: the moment map is Vandermonde, nonzero exactly for distinct read speeds (N = 1..6)", ok)

# S11b: the series identity itself: sum_j c_j/(1 - s t_j) = sum_m s^m sum_j c_j t_j^m.
s = sp.symbols("s")
ts = sp.symbols("t0:4")
cs = sp.symbols("c0:4")
F = sum(cs[j] / (1 - s * ts[j]) for j in range(4))
ser = sp.series(F, s, 0, 6).removeO()
target = sum(s**mm * sum(cs[j] * ts[j] ** mm for j in range(4)) for mm in range(6))
check("S11b the series of sum c_j/(1 - s t_j) has the moments as coefficients", sp.expand(ser - target) == 0)

# S12: SM-3's shared read speed: two modes with one read speed u and c1 = -c2 keep the whole
# exactly while each mode's action changes: Q'(v) - Q = sum_j <v, c_j>/(1 - <v, u_j>).
v1, v2, v3, u1, u2, u3 = sp.symbols("v1 v2 v3 u1 u2 u3", real=True)
vv = sp.Matrix([v1, v2, v3])
uu = sp.Matrix([u1, u2, u3])
c1 = sp.Matrix(sp.symbols("q1 q2 q3", real=True))
term1 = dot(vv, c1) / (1 - dot(vv, uu))
term2 = dot(vv, -c1) / (1 - dot(vv, uu))
check("S12 shared read speed, opposite coefficients: the whole is kept exactly", sp.simplify(term1 + term2) == 0)

# S13: SM-3's general counterexample (continuous mode measure, two or more distance coordinates).
# With D = (psi_y, -psi_x) (divergence free), the integrand <v, D>/(1 - <v, u>) is the divergence of
# Phi_v D, Phi_v = -log(1 - <v, u>); psi = (r^2 - |u|^2)^3 vanishes with its gradient on |u| = r.
x, y, r, vx, vy = sp.symbols("x y r vx vy", real=True)
psi = (r**2 - x**2 - y**2) ** 3
D = sp.Matrix([sp.diff(psi, y), -sp.diff(psi, x)])
divD = sp.simplify(sp.diff(D[0], x) + sp.diff(D[1], y))
Phi = -sp.log(1 - vx * x - vy * y)
integrand = (vx * D[0] + vy * D[1]) / (1 - vx * x - vy * y)
div_PhiD = sp.diff(Phi * D[0], x) + sp.diff(Phi * D[1], y)
ok = divD == 0 and sp.simplify(integrand - div_PhiD) == 0
grad_on_boundary = [sp.simplify(sp.diff(psi, var).subs(y, sp.sqrt(r**2 - x**2))) for var in (x, y)]
ok = ok and all(gb == 0 for gb in grad_on_boundary)
check("S13 the integrand is a divergence of a field that vanishes on the boundary", ok)

# S13b: the same at 50 digits by quadrature over the disk of radius r = 1/2 (C = 1, |v| < 1):
# the integral is zero while D is not zero.
mpmath.mp.dps = 50
rr = mpmath.mpf(1) / 2
fD0 = sp.lambdify((x, y), D[0].subs(r, sp.Rational(1, 2)), "mpmath")
fD1 = sp.lambdify((x, y), D[1].subs(r, sp.Rational(1, 2)), "mpmath")
ok = True
for (vxv, vyv) in [(mpmath.mpf("0.3"), mpmath.mpf("0.4")), (mpmath.mpf("-0.7"), mpmath.mpf("0.1")),
                   (mpmath.mpf("0.05"), mpmath.mpf("-0.9"))]:
    def f(rho, tht):
        xx = rho * mpmath.cos(tht)
        yy = rho * mpmath.sin(tht)
        return rho * (vxv * fD0(xx, yy) + vyv * fD1(xx, yy)) / (1 - vxv * xx - vyv * yy)
    val = mpmath.quad(f, [0, rr], [0, mpmath.pi, 2 * mpmath.pi])
    ok = ok and abs(val) < mpmath.mpf("1e-40")
Dsize = abs(fD0(mpmath.mpf("0.1"), mpmath.mpf("0.2")))
ok = ok and Dsize > mpmath.mpf("1e-3")
check("S13b the whole is kept (integral zero to 1e-40) while D is not zero (50 digits)", ok)

# S14: one distance coordinate: a field D on an interval with D' = 0 and compact support is zero
# (the divergence-free class is empty there); and the moments argument: int D(u) u^m du = 0 for all m
# with compact support forces D = 0 (Weierstrass). Checked: the moment matrix of a polynomial D of
# degree d on [-r, r] (Hilbert-type Gram matrix) is nonsingular for d = 0..6.
ok = True
uu1 = sp.symbols("uu1", real=True)
for d in range(0, 7):
    G = sp.Matrix(d + 1, d + 1, lambda i, j: sp.integrate(uu1 ** (i + j), (uu1, -1, 1)))
    ok = ok and G.det() != 0
check("S14 one distance coordinate: the moments of D vanish only for D = 0 (Gram matrices, d = 0..6)", ok)

# S15: a packet on DB: the reader's whole energy is gamma(E - <v, P>) with P = sum a_j k_j, the
# packet's momentum (consistent with SR-L16 for the packet), exact random check.
ok = True
for _ in range(50):
    Nm = random.randint(1, 6)
    ks = [sp.Matrix([sp.Rational(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3)]) for _ in range(Nm)]
    ws_ = [sp.sqrt(dot(kq, kq)) + sp.Rational(random.randint(1, 9), random.randint(1, 9)) for kq in ks]
    as_ = [sp.Rational(random.randint(1, 9), random.randint(1, 9)) for _ in range(Nm)]
    nv = sp.Matrix([sp.Rational(2, 7), sp.Rational(3, 7), sp.Rational(6, 7)])
    betv = sp.Rational(random.randint(-9, 9), 10)
    gamv = 1 / sp.sqrt(1 - betv**2)
    Eprime = sum(bu(nv, gamv, betv, as_[j] * ks[j], as_[j] * ws_[j]) for j in range(Nm))
    Etot = sum(as_[j] * ws_[j] for j in range(Nm))
    Ptot = sum((as_[j] * ks[j] for j in range(Nm)), sp.zeros(3, 1))
    ok = ok and sp.simplify(Eprime - gamv * (Etot - betv * dot(nv, Ptot))) == 0
check("S15 a packet on DB: the reader's energy is gamma(E - beta <n, P>), P = sum a_j k_j", ok)

print("ALL TRUE" if all(results) else "NOT ALL TRUE")
