# CHECK-TURNING-BODY, script 1: the general statements of DERIVE-TURNING-BODY, recomputed independently.
# Written by the checker (Claude), 7 December 2026. sympy exact arithmetic where possible; mpmath at 40 digits otherwise;
# one numerical integration (part B2) in double precision, marked. Not load bearing: it checks the mathematics.
# Run: python -I -B -X utf8 check_turning_general.py > check_turning_general_output.txt
import itertools
import math
import random
import sys

import mpmath as mp
import sympy as sp

mp.mp.dps = 40
random.seed(20261207)
RESULTS = []


def report(tag, ok, note=""):
    RESULTS.append((tag, bool(ok)))
    print(f"[{tag}] {bool(ok)}" + (f"  {note}" if note else ""), flush=True)


print("CHECK-TURNING-BODY script 1; sympy", sp.__version__, "; mpmath", mp.__version__, "; Python", sys.version.split()[0])

# ---------------------------------------------------------------------------------------------
# Part A. TB-3 and TB-3b: the algebra of the odd pair force (exact, sympy)
# ---------------------------------------------------------------------------------------------
vp = sp.Matrix(sp.symbols("p1 p2 p3", real=True))
vk = sp.Matrix(sp.symbols("k1 k2 k3", real=True))
r = sp.Matrix(sp.symbols("r1 r2 r3", real=True))


def dot(a, b):
    return (a.T * b)[0]


def cross(a, b):
    return a.cross(b)


# A1. R* (even under the joint reversal) makes "odd in v_p" the same as "odd in v_k", for a generic polynomial law.
monos = []
for e in itertools.product(range(3), repeat=6):
    if sum(e) <= 4:
        monos.append(e)
F = sp.zeros(3, 1)
for i in range(3):
    for e in random.sample(monos, 25):
        c = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
        F[i] += c * vp[0] ** e[0] * vp[1] ** e[1] * vp[2] ** e[2] * vk[0] ** e[3] * vk[1] ** e[4] * vk[2] ** e[5]


def sub(expr, a, b):
    return expr.subs({vp[0]: a[0], vp[1]: a[1], vp[2]: a[2], vk[0]: b[0], vk[1]: b[1], vk[2]: b[2]}, simultaneous=True)


FR = (F + sub(F, -vp, -vk)) / 2
odd_p = (FR - sub(FR, -vp, vk)) / 2
odd_k = (FR - sub(FR, vp, -vk)) / 2
report("A1 on R*, the part of a pair law odd in v_p equals its part odd in v_k (generic polynomial law, exact)",
       sp.expand(odd_p - odd_k) == sp.zeros(3, 1))

# A2. A vector at right angles to two independent velocities lies along their cross product.
al, be, ga = sp.symbols("alpha beta gamma")
G = al * vp + be * vk + ga * cross(vp, vk)
sol = sp.solve([sp.expand(dot(G, vp)), sp.expand(dot(G, vk))], [al, be], dict=True)
gram = sp.expand(dot(vp, vp) * dot(vk, vk) - dot(vp, vk) ** 2)
ok = len(sol) == 1 and sol[0][al] == 0 and sol[0][be] == 0 and sp.expand(gram - dot(cross(vp, vk), cross(vp, vk))) == 0
report("A2 G.v_p = 0 and G.v_k = 0 with v_p x v_k != 0 give G = c (v_p x v_k) (the Gram determinant is |v_p x v_k|^2)", ok)

# A3. Degree one in each velocity, built from r with every isotropic rank-3 tensor (true and handed):
#     impose (i) no work on p and (ii) the pair's balance at once, F(-r, v_k, v_p) = -F(r, v_p, v_k).
a, b, c, d, e0, f1, f2, f3 = sp.symbols("a b c d e0 f1 f2 f3")  # numbers at a given |r| (|r| is the same for r and -r)
eps = sp.LeviCivita


def law(rr, u, w):
    out = sp.zeros(3, 1)
    for i in range(3):
        s = 0
        for j in range(3):
            for k in range(3):
                T = (a * rr[i] * rr[j] * rr[k] + b * rr[i] * (1 if j == k else 0) + c * rr[j] * (1 if i == k else 0)
                     + d * rr[k] * (1 if i == j else 0) + e0 * eps(i, j, k)
                     + f1 * sum(eps(i, j, l) * rr[l] for l in range(3)) * rr[k]
                     + f2 * sum(eps(i, k, l) * rr[l] for l in range(3)) * rr[j]
                     + f3 * sum(eps(j, k, l) * rr[l] for l in range(3)) * rr[i])
                s += T * u[j] * w[k]
        out[i] = s
    return out


Gpk = law(r, vp, vk)
Gkp = law(-r, vk, vp)
eqs = []
for ex in [dot(Gpk, vp)] + list(Gkp + Gpk):
    poly = sp.Poly(sp.expand(ex), *vp, *vk, *r)
    eqs += poly.coeffs()
sol = sp.solve(eqs, [a, b, c, d, e0, f1, f2, f3], dict=True)
Gsol = sp.expand(Gpk.subs(sol[0]))
true_part_zero = all(sol[0].get(x, x) == 0 for x in (a, b, c, d))
# what is left must be a number times (v_p x v_k): G x (v_p x v_k) = 0, and it does no work on k either
crs = cross(vp, vk)
left = sp.expand(Gsol.cross(crs))
coef = sp.cancel(sp.expand(Gsol.dot(crs)) / sp.expand(dot(crs, crs)))
report("A3a degree one in each velocity, no handedness (true tensors), no work on p, balance at once: only zero is left",
       true_part_zero, f"solution {sol[0]}")
report("A3b what is left (handed) is c(|r|)(v_p x v_k) and does no work on k", left == sp.zeros(3, 1)
       and sp.expand(dot(Gsol, vk)) == 0, f"G = c (v_p x v_k), c = {sp.factor(coef)}")

# A4. TB-3b's degree-three member: [r.(v_p x v_k)](v_p.v_k)(v_p x v_k)
G3 = dot(r, cross(vp, vk)) * dot(vp, vk) * cross(vp, vk)
G3kp = (dot(-r, cross(vk, vp)) * dot(vk, vp) * cross(vk, vp))
inv = G3.subs({**{r[i]: -r[i] for i in range(3)}, **{vp[i]: -vp[i] for i in range(3)}, **{vk[i]: -vk[i] for i in range(3)}}, simultaneous=True)
report("A4 [r.(v_p x v_k)](v_p.v_k)(v_p x v_k): no work on either part, balanced at once, no handedness, odd in each velocity",
       sp.expand(dot(G3, vp)) == 0 and sp.expand(dot(G3, vk)) == 0 and sp.expand(G3kp + G3) == sp.zeros(3, 1)
       and sp.expand(inv + G3) == sp.zeros(3, 1))

# ---------------------------------------------------------------------------------------------
# Part B. TB-3c / TB-5: the reversing mirror plane (numerical, mpmath 40 digits)
# ---------------------------------------------------------------------------------------------
SIG = mp.diag([1, -1, 1])  # reflection through the plane y = 0 (the plane Pi), normal n = y
n_hat = mp.matrix([0, 1, 0])


def mv(v):
    return mp.matrix(v)


def mdot(x, y):
    return x[0] * y[0] + x[1] * y[1] + x[2] * y[2]


def mcross(x, y):
    return mp.matrix([x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0]])


def mnorm(x):
    return mp.sqrt(mdot(x, x))


def rand_vec(s=1):
    return mp.matrix([mp.mpf(random.uniform(-s, s)) for _ in range(3)])


# an arrangement with a reversing mirror plane: each part k and its image k' = (sigma x_k, -sigma v_k)
parts = []
for _ in range(9):
    x = rand_vec(3)
    x[1] = abs(x[1]) + mp.mpf("0.4")
    v = rand_vec(1)
    parts.append((x, v))
    parts.append((SIG * x, -(SIG * v)))


def ctilde(rr, v):  # any function of r and v_k unchanged by turns and reflections, even in v_k
    q = mdot(rr, rr)
    return mp.exp(-q / 7) + mdot(rr, v) ** 2 / (1 + q) ** 2 + mdot(v, v) * mp.cos(q) / (2 + q)


def B_S(x):  # TB-5 step 1: B = sum_k ctilde(x - x_k, v_k) v_k
    s = mp.matrix([0, 0, 0])
    for xk, vk_ in parts:
        s += ctilde(x - xk, vk_) * vk_
    return s


def B_dip(x):  # contrast: the curl of sum v_k/|x - x_k| = sum (v_k x r)/|r|^3 (general relativity's parity)
    s = mp.matrix([0, 0, 0])
    for xk, vk_ in parts:
        rr = x - xk
        s += mcross(vk_, rr) / mnorm(rr) ** 3
    return s


worst_on, worst_off, size = mp.mpf(0), mp.mpf(0), mp.mpf(0)
for _ in range(6):
    x = rand_vec(2)
    x[1] = 0
    Bv = B_S(x)
    worst_on = max(worst_on, abs(Bv[0]), abs(Bv[2]))
    size = max(size, abs(Bv[1]))
    y = rand_vec(2)
    worst_off = max(worst_off, mnorm(B_S(SIG * y) + SIG * B_S(y)))
report("B1a on S with FREE-T: B on the reversing mirror plane lies along its normal (in-plane parts / normal part)",
       worst_on < mp.mpf(10) ** -35 * size, f"{mp.nstr(worst_on, 3)} against {mp.nstr(size, 6)}")
report("B1b off the plane B(sigma x) = -sigma B(x)", worst_off < mp.mpf(10) ** -35, mp.nstr(worst_off, 3))
x = mp.matrix([mp.mpf("0.7"), 0, mp.mpf("-1.1")])
Bd = B_dip(x)
report("B1c contrast: general relativity's parity (curl of sum v/r) lies IN the plane on the plane", abs(Bd[1]) < mp.mpf(10) ** -35
       and abs(Bd[0]) + abs(Bd[2]) > mp.mpf("1e-3"), f"B_dip = {[mp.nstr(t, 6) for t in Bd]}")

# B2. The Levi-Civita carriage on a sigma-symmetric description keeps a spin in the plane (double precision RK4).
X, Y, Z, T = sp.symbols("X Y Z T", real=True)
Csym = sp.Integer(1)


def christoffel(gmat, coords):
    ginv = gmat.inv()
    n = len(coords)
    Gam = [[[0] * n for _ in range(n)] for _ in range(n)]
    for m in range(n):
        for i in range(n):
            for j in range(n):
                Gam[m][i][j] = sum(ginv[m, l] * (sp.diff(gmat[l, i], coords[j]) + sp.diff(gmat[l, j], coords[i])
                                                 - sp.diff(gmat[i, j], coords[l])) for l in range(n)) / 2
    return Gam


def description(fexpr, wvec, hmat):
    g = sp.zeros(4, 4)
    g[0, 0] = -Csym ** 2 * fexpr ** 2
    for i in range(3):
        g[0, i + 1] = g[i + 1, 0] = Csym ** 2 * fexpr ** 2 * wvec[i]
        for j in range(3):
            g[i + 1, j + 1] = hmat[i, j] - Csym ** 2 * fexpr ** 2 * wvec[i] * wvec[j]
    return g


f_e = 1 - sp.Rational(3, 10) / sp.sqrt(1 + X ** 2 + Y ** 2 + Z ** 2) + sp.Rational(1, 50) * Y ** 2 * Z
h_e = sp.Matrix([[1 + sp.Rational(1, 10) * X ** 2 / (1 + Z ** 2), sp.Rational(1, 20) * X * Y, sp.Rational(1, 30) * Z],
                 [sp.Rational(1, 20) * X * Y, 1 + sp.Rational(1, 15) * Y ** 2, sp.Rational(1, 25) * Y * Z],
                 [sp.Rational(1, 30) * Z, sp.Rational(1, 25) * Y * Z, 1 + sp.Rational(1, 12) * X * Z / (1 + X ** 2)]])
# sigma-symmetric tilt: omega_x, omega_z even in Y, omega_y odd in Y  (sigma* omega = omega)
w_sym = [sp.Rational(1, 5) * Z / (1 + X ** 2 + Y ** 2), sp.Rational(1, 4) * X * Y, sp.Rational(1, 6) * X * Z / (2 + Y ** 2)]
# general relativity's parity for the contrast (sigma* omega = -omega): omega_x, omega_z odd in Y, omega_y even
w_gr = [sp.Rational(1, 5) * Y * Z / (1 + X ** 2), sp.Rational(1, 4) * X, sp.Rational(1, 6) * X * Y / (2 + Z ** 2)]


def inv4(Mx):  # Gauss-Jordan inverse of a 4x4 list matrix (double precision)
    n = 4
    A = [list(row) + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(Mx)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r_: abs(A[r_][col]))
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [t / pv for t in A[col]]
        for r_ in range(n):
            if r_ != col:
                fac = A[r_][col]
                A[r_] = [t - fac * s for t, s in zip(A[r_], A[col])]
    return [row[n:] for row in A]


def carry(wvec, steps=3000, tau_end=6.0):
    g = description(f_e, wvec, h_e)
    gf = sp.lambdify((X, Y, Z), g.tolist(), "math")
    dgf = [sp.lambdify((X, Y, Z), g.diff(q).tolist(), "math") for q in (X, Y, Z)]  # derivatives in x, y, z (none in T)

    def gamma_at(xyz):
        gm = gf(*xyz)
        gi = inv4(gm)
        d = [[[0.0] * 4 for _ in range(4)] for _ in range(4)]  # d[k][i][j] = d_k g_ij, k = 0 (T) zero
        for kq in range(3):
            dk = dgf[kq](*xyz)
            for i in range(4):
                for j in range(4):
                    d[kq + 1][i][j] = dk[i][j]
        return [[[0.5 * sum(gi[m][l] * (d[j][l][i] + d[i][l][j] - d[l][i][j]) for l in range(4)) for j in range(4)]
                 for i in range(4)] for m in range(4)]

    def rhs(state):
        xyz = state[1:4]
        G_ = gamma_at(xyz)
        u = state[4:8]
        S = state[8:12]
        du = [-sum(G_[m][i][j] * u[i] * u[j] for i in range(4) for j in range(4)) for m in range(4)]
        dS = [-sum(G_[m][i][j] * S[i] * u[j] for i in range(4) for j in range(4)) for m in range(4)]
        return list(u) + du + dS

    x0 = [0.0, 1.6, 0.0, 0.3]
    ui = [0.05, 0.0, 0.35]
    gg = gf(*x0[1:])
    # u^T from g(u,u) = -1 (C = 1)
    A_ = gg[0][0]
    B_ = 2 * sum(gg[0][i + 1] * ui[i] for i in range(3))
    C_ = sum(gg[i + 1][j + 1] * ui[i] * ui[j] for i in range(3) for j in range(3)) + 1
    uT = (-B_ - math.sqrt(B_ * B_ - 4 * A_ * C_)) / (2 * A_)
    u0 = [uT] + ui
    S_sp = [0.3, 0.0, 0.8]  # a spin in the plane (no y part), made orthogonal to u
    S0 = [0.0] + S_sp
    gu_S = sum(gg[m][nn] * u0[m] * S0[nn] for m in range(4) for nn in range(4))
    gu_u = sum(gg[m][nn] * u0[m] * u0[nn] for m in range(4) for nn in range(4))
    S0 = [S0[m] - gu_S / gu_u * u0[m] for m in range(4)]
    state = x0 + u0 + S0
    hstep = tau_end / steps
    maxy, maxSy = 0.0, 0.0
    for _ in range(steps):
        k1 = rhs(state)
        k2 = rhs([s + hstep / 2 * k for s, k in zip(state, k1)])
        k3 = rhs([s + hstep / 2 * k for s, k in zip(state, k2)])
        k4 = rhs([s + hstep * k for s, k in zip(state, k3)])
        state = [s + hstep / 6 * (q1 + 2 * q2 + 2 * q3 + q4) for s, q1, q2, q3, q4 in zip(state, k1, k2, k3, k4)]
        maxy = max(maxy, abs(state[2]))
        maxSy = max(maxSy, abs(state[10]))
    return maxy, maxSy, state


my, mSy, st = carry(w_sym)
report("B2a (double precision) sigma-symmetric description with a tilt: the path stays in Pi and the carried spin keeps no normal part",
       my < 1e-12 and mSy < 1e-12, f"max|y| = {my:.2e}, max|S^y| = {mSy:.2e}, final S = {[round(t, 6) for t in st[8:12]]}")
my2, mSy2, st2 = carry(w_gr)
report("B2b contrast, general relativity's parity of the tilt: the spin gets a normal part (a WE turn)", mSy2 > 1e-4,
       f"max|y| = {my2:.3e}, max|S^y| = {mSy2:.3e}")

# ---------------------------------------------------------------------------------------------
# Part C. TB-4: the force an observer on a platform reads in a description with a tilt; the momentum A reads (exact)
# ---------------------------------------------------------------------------------------------
xs = sp.symbols("x1 x2 x3", real=True)
R = lambda: sp.Rational(random.randint(-40, 40), random.randint(7, 23))
Cc = sp.Rational(3, 1)
mu = sp.Rational(5, 2)
f0 = sp.Rational(7, 10)
fC = f0 + sum(R() / 3 * xs[i] for i in range(3))
wC = [R() / 5 + sum(R() / 4 * xs[j] for j in range(3)) for i in range(3)]
h0 = sp.Matrix(3, 3, lambda i, j: (sp.Rational(3, 2) if i == j else 0) + (sp.Rational(1, 9) * (i + j + 1) if i != j else 0))
hC = sp.Matrix(3, 3, lambda i, j: 0)
for i in range(3):
    for j in range(i, 3):
        val = h0[i, j] + sum(R() / 6 * xs[k] for k in range(3))
        hC[i, j] = val
        hC[j, i] = val
gC = sp.zeros(4, 4)
gC[0, 0] = -Cc ** 2 * fC ** 2
for i in range(3):
    gC[0, i + 1] = gC[i + 1, 0] = Cc ** 2 * fC ** 2 * wC[i]
    for j in range(3):
        gC[i + 1, j + 1] = hC[i, j] - Cc ** 2 * fC ** 2 * wC[i] * wC[j]
coords = [sp.Symbol("t")] + list(xs)
at0 = {xs[0]: 0, xs[1]: 0, xs[2]: 0}
g0 = gC.subs(at0)
dg = [[[sp.diff(gC[i, j], coords[k]).subs(at0) for k in range(4)] for j in range(4)] for i in range(4)]
g0inv = g0.inv()
Gam = [[[sum(g0inv[m, l] * (dg[l][i][j] + dg[l][j][i] - dg[i][j][l]) for l in range(4)) / 2 for j in range(4)] for i in range(4)] for m in range(4)]
hinv = h0inv = hC.subs(at0).inv()
dh = [[[sp.diff(hC[i, j], xs[k]).subs(at0) for k in range(3)] for j in range(3)] for i in range(3)]
Gh = [[[sum(h0inv[m, l] * (dh[l][i][j] + dh[l][j][i] - dh[i][j][l]) for l in range(3)) / 2 for j in range(3)] for i in range(3)] for m in range(3)]
fval = fC.subs(at0)
wval = [w.subs(at0) for w in wC]
hval = hC.subs(at0)
a_vec = [Cc ** 2 * sp.diff(fC, xs[i]).subs(at0) / fval for i in range(3)]
dw = [[sp.diff(wC[n_], xs[m]).subs(at0) for m in range(3)] for n_ in range(3)]  # dw[n][m] = d_m w_n
# (v x B)_i = sqrt(h) eps_ijk v^j B^k with B^k = C^2 f (1/sqrt h) eps^{kmn} d_m w_n: the sqrt(h) cancel
curl_dens = [sum(sp.LeviCivita(k, m, n_) * dw[n_][m] for m in range(3) for n_ in range(3)) for k in range(3)]

worst = {+1: 0, -1: 0}
conv_ok = True
contra_differs = False
for trial in range(5):
    ui = [R() / 7 for _ in range(3)]
    uT = sp.Rational(2, 1) + R() / 50  # any scale: the identity is of degree one in u (normalisation not needed)
    u = [uT] + ui
    du = [-sum(Gam[m][i][j] * u[i] * u[j] for i in range(4) for j in range(4)) for m in range(4)]
    gam = fval * (uT - sum(wval[i] * ui[i] for i in range(3)))  # d tau_obs / d tau
    P = [mu * sum(hval[i, j] * ui[j] for j in range(3)) for i in range(3)]
    dPdtau = [mu * (sum(dh[i][j][k] * ui[k] * ui[j] for j in range(3) for k in range(3)) + sum(hval[i, j] * du[j + 1] for j in range(3)))
              for i in range(3)]
    DP = [(dPdtau[i] - sum(Gh[k][i][j] * ui[j] * P[k] for j in range(3) for k in range(3))) / gam for i in range(3)]
    for sgn in (+1, -1):
        target = [-mu * gam * a_vec[i] + sgn * mu * sum(sp.LeviCivita(i, j, k) * ui[j] * Cc ** 2 * fval * curl_dens[k]
                                                         for j in range(3) for k in range(3)) for i in range(3)]
        res = max(abs(sp.nsimplify(DP[i] - target[i])) for i in range(3))
        worst[sgn] = max(worst[sgn], res)
    # the four-momentum's covariant components in A's grid
    p_cov = [mu * sum(gC.subs(at0)[m, nn] * u[nn] for nn in range(4)) for m in range(4)]
    E_loc = mu * Cc ** 2 * gam  # the energy the observer on the platform reads (gamma mu C^2)
    E_A = fval * E_loc  # A3.2
    conv_ok = conv_ok and sp.simplify(-p_cov[0] - E_A) == 0
    conv_ok = conv_ok and all(sp.simplify(p_cov[i + 1] - (P[i] + E_A * wval[i])) == 0 for i in range(3))
    contra_differs = contra_differs or sp.simplify(mu * Cc ** 2 * uT - E_A) != 0
report("C1 DP/dtau = -(H/C^2) a + (H/C^2) v x B, B = C^2 f curl_h w: exact for the sign +1 (residual 0), not for -1",
       worst[+1] == 0 and worst[-1] != 0, f"residual +1: {worst[+1]}, residual -1: {sp.N(worst[-1], 6)}")
report("C2 A3.2's energy is the covariant time component: -p_T = f E (exact, 5 velocities)", conv_ok)
report("C3 the same four-momentum's grid components: p_i = P_i + E_A w_i, P the platform observer's momentum, E_A = f E (exact)", conv_ok)
report("C4 the contravariant reading mu C^2 u^T is not A3.2's energy (so the covariant one is the conversion that agrees with A3.2)", contra_differs)

# ---------------------------------------------------------------------------------------------
# Part D. Section 6: the class with entries that depend on the velocities (mpmath)
# ---------------------------------------------------------------------------------------------
# D1. exterior of a turning shell (radius s, surface density 1, turning Om about z): sum mu v/|x - x'| = (J x x)/(2|x|^3)
s_sh = mp.mpf("0.8")
Om = mp.mpf("1.3")
xp = mp.matrix([mp.mpf("1.1"), mp.mpf("-0.4"), mp.mpf("0.9")])


def shell_A(comp):
    def integrand(th, ph):
        xs_ = mp.matrix([s_sh * mp.sin(th) * mp.cos(ph), s_sh * mp.sin(th) * mp.sin(ph), s_sh * mp.cos(th)])
        v = mp.matrix([-Om * xs_[1], Om * xs_[0], 0])
        return v[comp] / mnorm(xp - xs_) * s_sh ** 2 * mp.sin(th)
    return mp.quad(integrand, [0, mp.pi], [0, 2 * mp.pi])


mp.mp.dps = 20
A_num = mp.matrix([shell_A(0), shell_A(1), shell_A(2)])
J = mp.matrix([0, 0, 8 * mp.pi * s_sh ** 4 * Om / 3])
A_th = mcross(J, xp) / (2 * mnorm(xp) ** 3)
report("D1 outside a turning shell, sum mu v/|x - x'| = (J x x)/(2|x|^3) with J = (8 pi s^4/3) Om (quadrature)",
       mnorm(A_num - A_th) < mp.mpf(10) ** -15, mp.nstr(mnorm(A_num - A_th), 3))
mp.mp.dps = 40

# D2. the average of [3 (J.x^)x^ - J]/r^3 over a Kepler path in a plane holding J, by the time, every eccentricity tested
def kepler_avg(e_, varpi, a_=mp.mpf(1)):
    Jd = mp.matrix([0, 0, 1])  # J along z; the orbit in the x-z plane

    def at_M(M):
        E = mp.findroot(lambda E_: E_ - e_ * mp.sin(E_) - M, M)
        nu = 2 * mp.atan2(mp.sqrt(1 + e_) * mp.sin(E / 2), mp.sqrt(1 - e_) * mp.cos(E / 2))
        rr = a_ * (1 - e_ * mp.cos(E))
        th = nu + varpi
        xh = mp.matrix([mp.cos(th), 0, mp.sin(th)])
        return (3 * mdot(Jd, xh) * xh - Jd) / rr ** 3

    comps = [mp.quad(lambda M: at_M(M)[k], [0, mp.pi, 2 * mp.pi]) / (2 * mp.pi) for k in range(3)]
    return mp.matrix(comps)


mp.mp.dps = 25
okD2 = True
for e_, vpi in ((mp.mpf("0.0014"), mp.mpf("0.7")), (mp.mpf("0.3"), mp.mpf("2.1"))):
    avg = kepler_avg(e_, vpi)
    th_ = mp.matrix([0, 0, 1 / (2 * (1 - e_ ** 2) ** mp.mpf(1.5))])
    okD2 = okD2 and mnorm(avg - th_) < mp.mpf(10) ** -15
report("D2 <[3(J.x^)x^ - J]/r^3> over a Kepler path in a plane holding J = J/(2 a^3 (1 - e^2)^(3/2)) (e = 0.0014 and 0.3)", okD2)
mp.mp.dps = 40

# D3. a spherical rotor under the force density mu v x B (B uniform) turns about -B/2: torque = (1/2) S x B
rho_s, w_r = mp.mpf("0.37"), mp.matrix([mp.mpf("0.2"), mp.mpf("-0.5"), mp.mpf("0.9")])
Bu = mp.matrix([mp.mpf("0.3"), mp.mpf("0.8"), mp.mpf("-0.25")])


def shell_int(fun, comp):
    def integrand(th, ph):
        q = mp.matrix([rho_s * mp.sin(th) * mp.cos(ph), rho_s * mp.sin(th) * mp.sin(ph), rho_s * mp.cos(th)])
        return fun(q)[comp] * mp.sin(th)
    return mp.quad(integrand, [0, mp.pi], [0, 2 * mp.pi])


mp.mp.dps = 20
tau = mp.matrix([shell_int(lambda q: mcross(q, mcross(mcross(w_r, q), Bu)), k) for k in range(3)])
S = mp.matrix([shell_int(lambda q: mcross(q, mcross(w_r, q)), k) for k in range(3)])
report("D3 torque on a spherical rotor = (1/2) S x B (quadrature)", mnorm(tau - mcross(S, Bu) / 2) < mp.mpf(10) ** -14)
mp.mp.dps = 40

# D4. the handed term of degree one allowed by turns: L = k3 r^.(v_p x v_k)/|r|; its B is along the normal on Pi
k3 = sp.Symbol("k3")
xsym = sp.Matrix(sp.symbols("y1 y2 y3", real=True))
vks = sp.Matrix(sp.symbols("q1 q2 q3", real=True))
rn = sp.sqrt(dot(xsym, xsym))
A_h = k3 * cross(vks, xsym) / rn ** 2  # dL/dv_p for L = k3 r.(v_p x v_k)/|r|^2 = k3 v_p.(v_k x r)/|r|^2
curlA = sp.Matrix([sp.diff(A_h[2], xsym[1]) - sp.diff(A_h[1], xsym[2]), sp.diff(A_h[0], xsym[2]) - sp.diff(A_h[2], xsym[0]),
                   sp.diff(A_h[1], xsym[0]) - sp.diff(A_h[0], xsym[1])])
closed = 2 * k3 * xsym * dot(xsym, vks) / rn ** 4
report("D4a curl of k3 (v_k x r)/|r|^2 = 2 k3 r^ (r^.v_k)/|r|^2 (exact)", sp.simplify(curlA - closed) == sp.zeros(3, 1))


def B_h(x):
    s = mp.matrix([0, 0, 0])
    for xk, vk_ in parts:
        rr = x - xk
        s += 2 * rr * mdot(rr, vk_) / mnorm(rr) ** 4
    return s


w_on = mp.mpf(0)
sz = mp.mpf(0)
for _ in range(5):
    x = rand_vec(2)
    x[1] = 0
    Bv = B_h(x)
    w_on = max(w_on, abs(Bv[0]), abs(Bv[2]))
    sz = max(sz, abs(Bv[1]))
report("D4b for an arrangement with a reversing mirror plane, that B lies along the normal on the plane: no WE turn from it",
       w_on < mp.mpf(10) ** -35 * sz, f"{mp.nstr(w_on, 3)} against {mp.nstr(sz, 6)}")

# ---------------------------------------------------------------------------------------------
# Part E. Dropping one member at a time (each a member of the class; not load bearing)
# ---------------------------------------------------------------------------------------------
def force_on(x, v, law_fn):
    s = mp.matrix([0, 0, 0])
    for xk, vk_ in parts:
        s += law_fn(x - xk, v, vk_)
    return s


def oe_true(rr, v, w):  # R* dropped, no handedness: h(|r|)(r.w) v x (r x w); odd in v, even in w
    return mp.exp(-mdot(rr, rr) / 5) * mdot(rr, w) * mcross(v, mcross(rr, w))


def oe_handed(rr, v, w):  # R* dropped, a handedness: h(|r|)(r.w)(v x w)
    return mp.exp(-mdot(rr, rr) / 5) * mdot(rr, w) * mcross(v, w)


x = mp.matrix([mp.mpf("0.6"), 0, mp.mpf("1.3")])
v = mp.matrix([mp.mpf("0.4"), 0, mp.mpf("-0.7")])
F1 = force_on(x, v, oe_true)
F2 = force_on(x, v, oe_handed)
report("E1 R* dropped, no handedness: the new term (odd in the part's velocity, even in the others') keeps the force of a part moving in Pi in Pi",
       abs(F1[1]) < mp.mpf(10) ** -35 * (abs(F1[0]) + abs(F1[2])), f"normal {mp.nstr(F1[1], 3)}, in plane {mp.nstr(abs(F1[0]) + abs(F1[2]), 6)}")
report("E2 R* dropped, with a handedness: a force out of Pi, even in the turning (a WE turn that does not reverse with the turning)",
       abs(F2[1]) > mp.mpf("1e-3") and abs(F2[0]) + abs(F2[2]) < mp.mpf(10) ** -35, f"normal {mp.nstr(F2[1], 6)}")


def ctilde_dir(rr, v):  # H-ISO dropped: a fixed direction d (here the normal n) enters
    return mp.exp(-mdot(rr, rr) / 6) * mdot(n_hat, rr)


Bdir = mp.matrix([0, 0, 0])
for xk, vk_ in parts:
    Bdir += ctilde_dir(x - xk, vk_) * vk_
report("E3 H-ISO dropped (a direction singled out): B on Pi has parts in Pi, so a WE turn is not excluded",
       abs(Bdir[0]) + abs(Bdir[2]) > mp.mpf("1e-3") and abs(Bdir[1]) < mp.mpf(10) ** -35, f"B = {[mp.nstr(t, 5) for t in Bdir]}")

# E4. H-PAIR dropped: a force of general relativity's parity on the gyroscope's part, v_p x B_dip, with its reaction spread
#     over the arrangement's parts, each at right angles to that part's own velocity (A3.4's total, no work, R*, no handedness)
G_p = mcross(v, B_dip(x))
Psum = mp.zeros(3, 3)
projs = []
for xk, vk_ in parts:
    vh = vk_ / mnorm(vk_)
    Pk = mp.eye(3) - vh * vh.T
    projs.append(Pk)
    Psum += Pk
M = mp.inverse(Psum)
reac = [-(Pk * (M * G_p)) for Pk in projs]
tot = G_p + sum(reac[1:], reac[0])
perp = max(abs(mdot(Rk, vk_)) for Rk, (xk, vk_) in zip(reac, parts))
report("E4 H-PAIR dropped: G_p = v_p x B of GR's parity (out of Pi: a WE turn) with the reaction on the parts, each at right angles to its own velocity, total zero at once",
       mnorm(tot) < mp.mpf(10) ** -35 and perp < mp.mpf(10) ** -35 and abs(G_p[1]) > mp.mpf("1e-3"),
       f"|sum| = {mp.nstr(mnorm(tot), 3)}, max work rate = {mp.nstr(perp, 3)}, normal part of G_p = {mp.nstr(G_p[1], 6)}")

# E5. The rotor reading on FREE-T: b = (H_p/C^2) B(x_p) depends on the part's speed through H_p = gamma mu C^2.
#     A member of the class (C = 1, speeds exaggerated): B with B(sigma x) = -sigma B(x); a sigma-symmetric spherical shell rotor,
#     centre moving round a closed circle in Pi, spin axis in Pi. The closed-path integral of the torque's normal part is zero
#     with gamma replaced by 1 (TB-3c: a derivative along the path) and not zero with gamma (a secular turn out of Pi).
mp.mp.dps = 20


def B_test(x):
    xx, yy, zz = x[0], x[1], x[2]
    return mp.matrix([yy * (1 + zz) / (1 + xx ** 2), mp.mpf("0.6") + xx * zz / 3 + yy ** 2 / 4, yy * xx / (2 + zz ** 2)])


rho_r = mp.mpf("0.3")
spin = mp.mpf("1.5")  # angular speed of the rotor
nth, nph = 10, 16
nodes, wts = [], []
xs_gl, ws_gl = [], []
# Gauss-Legendre nodes on [-1,1] by mpmath's legendre roots
for k in range(1, nth // 2 + 1):  # the positive roots, then their mirror images (an exactly symmetric quadrature)
    x0 = mp.cos(mp.pi * (k - mp.mpf(1) / 4) / (nth + mp.mpf(1) / 2))
    root = mp.findroot(lambda t: mp.legendre(nth, t), x0)
    w = 2 / ((1 - root ** 2) * mp.diff(lambda t: mp.legendre(nth, t), root) ** 2)
    for sgn_ in (1, -1):
        xs_gl.append(sgn_ * root)
        ws_gl.append(w)
assert len(set(mp.nstr(t, 12) for t in xs_gl)) == nth and abs(sum(ws_gl) - 2) < mp.mpf(10) ** -15
for ct, wt in zip(xs_gl, ws_gl):
    st_ = mp.sqrt(1 - ct ** 2)
    for j in range(nph):
        ph = 2 * mp.pi * (j + mp.mpf(1) / 2) / nph  # symmetric under ph -> -ph: the rotor is sigma-symmetric
        nodes.append(rho_r * mp.matrix([st_ * mp.cos(ph), st_ * mp.sin(ph), ct]))
        wts.append(wt * 2 * mp.pi / nph / (4 * mp.pi))


def normal_torque(Xc, Vc, axis, use_gamma):
    tot = mp.mpf(0)
    for q, wq in zip(nodes, wts):
        u = Vc + spin * mcross(axis, q)
        gm = 1 / mp.sqrt(1 - mdot(u, u)) if use_gamma else mp.mpf(1)
        Fq = gm * mcross(u, B_test(Xc + q))
        tot += wq * mcross(q, Fq)[1]
    return tot


def loop_integral(use_gamma, npts=48):
    Rl, Vs = mp.mpf("1.2"), mp.mpf("0.5")
    axis = mp.matrix([mp.mpf("0.6"), 0, mp.mpf("0.8")])
    s = mp.mpf(0)
    for kk in range(npts):
        th = 2 * mp.pi * kk / npts
        Xc = mp.matrix([Rl * mp.cos(th), 0, Rl * mp.sin(th)])
        Vc = Vs * mp.matrix([-mp.sin(th), 0, mp.cos(th)])
        s += normal_torque(Xc, Vc, axis, use_gamma)
    return s / npts


I0 = loop_integral(False)
I1 = loop_integral(True)
report("E5 rotor reading on FREE-T (member of the class): closed-path mean of the normal torque ~0 without the factor H_p, not zero with it",
       abs(I0) < mp.mpf("1e-6") * abs(I1) or (abs(I0) < mp.mpf("1e-12") and abs(I1) > mp.mpf("1e-6")),
       f"without H_p: {mp.nstr(I0, 4)}, with H_p: {mp.nstr(I1, 6)}")

print()
print(f"SUMMARY: {sum(ok for _, ok in RESULTS)} of {len(RESULTS)} True")
