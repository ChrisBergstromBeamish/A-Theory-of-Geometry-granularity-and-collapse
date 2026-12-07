# rest_axes_checks.py: the checks of DERIVE-REST-AXES (row R585, attr-magnetism C4, the a2 clause).
# Not load bearing: the derivation is algebra; this script recomputes it.
#   Part A (sympy, exact): the compatibility identity; the Thomas generator of pure changes along
#           every line; the planar-bend instance r_B, r_E from the general turn law (TA-5).
#   Part B (mpmath, 40 digits, classical Runge-Kutta, 4000 steps): on paths whose form g(tau) and
#           comparison Gamma(tau) vary (clock rates and rulers that differ along the path): the
#           relations are kept for a skew Omega and not for a non-skew one; s.U and s.s are kept; the
#           general turn law (TA-5) agrees with the transported spin.
# Run: python -I -B -X utf8 rest_axes_checks.py   (output: rest_axes_checks_output.txt beside it)
import os
import sympy as sp
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "rest_axes_checks_output.txt")
LINES = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LINES.append(s)


say("DERIVE-REST-AXES checks")

# ---------------- Part A: exact ----------------
n = 4
gs = sp.Matrix(n, n, lambda i, j: sp.Symbol("g%d%d" % (min(i, j), max(i, j))))
Gm = sp.Matrix(n, n, lambda i, j: sp.Symbol("G%d%d" % (i, j)))
X = sp.Matrix(n, 1, lambda i, j: sp.Symbol("x%d" % i))
Y = sp.Matrix(n, 1, lambda i, j: sp.Symbol("y%d" % i))
DX = sp.Matrix(n, 1, lambda i, j: sp.Symbol("dx%d" % i))
DY = sp.Matrix(n, 1, lambda i, j: sp.Symbol("dy%d" % i))
gprime = Gm.T * gs + gs * Gm                        # compatibility: g' = G^T g + g G
Xp = DX - Gm * X                                     # X' = DX - G X
Yp = DY - Gm * Y
lhs = (Xp.T * gs * Y + X.T * gprime * Y + X.T * gs * Yp)[0]
rhs = (DX.T * gs * Y + X.T * gs * DY)[0]
say("A1. d/dtau g(X, Y) = g(DX, Y) + g(X, DY) for every symmetric g, every G with g' = G^T g + g G:",
    sp.expand(lhs - rhs) == 0)

# A2. the Thomas generator: for the pure change B(V) along V (x0 = C t), the spatial block of
#     B(V)^{-1} dB(V) is the turn generator [w]x with w = (gamma^2/(gamma+1)) (V x dV)/C^2 (sign below)
C = sp.symbols("C", positive=True)
v1, v2, v3, d1, d2, d3 = sp.symbols("v1 v2 v3 d1 d2 d3", real=True)
Vv = sp.Matrix([v1, v2, v3])
dV = sp.Matrix([d1, d2, d3])
eps_ = sp.symbols("eps_", real=True)


def boost(V):
    v2_ = (V.T * V)[0]
    gam = 1 / sp.sqrt(1 - v2_ / C ** 2)
    Bm = sp.zeros(4, 4)
    Bm[0, 0] = gam
    for i in range(3):
        Bm[0, i + 1] = gam * V[i] / C
        Bm[i + 1, 0] = gam * V[i] / C
        for j in range(3):
            Bm[i + 1, j + 1] = (1 if i == j else 0) + (gam - 1) * V[i] * V[j] / v2_
    return Bm, gam


Bm, gam = boost(Vv)
eta = sp.diag(-1, 1, 1, 1)
say("A2a. B(V) keeps eta (B^T eta B = eta):", sp.simplify(Bm.T * eta * Bm - eta) == sp.zeros(4, 4))
# derivative along dV: d/de B(V + e dV) at e = 0
Bd = sp.Matrix(4, 4, lambda i, j: sp.diff(boost(Vv + eps_ * dV)[0][i, j], eps_).subs(eps_, 0))
Binv = eta * Bm.T * eta
Mgen = sp.simplify(Binv * Bd)
ss = Mgen[1:, 1:]
wvec = sp.Matrix([ss[2, 1], ss[0, 2], ss[1, 0]])     # ss = [w]x  <=>  ss[2,1] = w_x, ...
cross = Vv.cross(dV)
pred = gam ** 2 / (gam + 1) * cross / C ** 2
diffw = sp.simplify(wvec - pred)
diffw2 = sp.simplify(wvec + pred)
say("A2b. spatial block of B(V)^{-1} dB(V) is skew:", sp.simplify(ss + ss.T) == sp.zeros(3, 3))
say("A2c. its turn vector equals +(gamma^2/(gamma+1)) (V x dV)/C^2:", diffw == sp.zeros(3, 1),
    "; equals the negative:", diffw2 == sp.zeros(3, 1))

# A3. the planar-bend instance of the general turn law TA-5 with g = eta, Gamma = 0, Lambda = B(V):
#     sigma' = W sigma, W = -(B^{-1} dB/dtau)_ss + k (q/M) (B^{-1} F B)_ss  (per own time tau)
k, qM, Bz, En, V0, phi, phid = sp.symbols("k qM B_z E_n V0 phi phidot", real=True)
Vp = sp.Matrix([V0 * sp.cos(phi), V0 * sp.sin(phi), 0])
dVp = sp.Matrix([-V0 * sp.sin(phi), V0 * sp.cos(phi), 0]) * phid   # dV/dt
Bp, gp = boost(Vp)
Bpd = sp.Matrix(4, 4, lambda i, j: sp.diff(boost(Vp + eps_ * dVp)[0][i, j], eps_).subs(eps_, 0))  # dB/dt
Bpinv = eta * Bp.T * eta


def setting(E, Bv):
    """F acting on (x0, x): (E.x/C, x0 E/C + x x B)."""
    F = sp.zeros(4, 4)
    for i in range(3):
        F[0, i + 1] = E[i] / C
        F[i + 1, 0] = E[i] / C
    # x x B = -B x x = -[B]x x
    Bx = sp.Matrix([[0, -Bv[2], Bv[1]], [Bv[2], 0, -Bv[0]], [-Bv[1], Bv[0], 0]])
    F[1:, 1:] = -Bx
    return F


nhat = sp.Matrix([-sp.sin(phi), sp.cos(phi), 0])
for name, E, Bv in (("magnetic", sp.zeros(3, 1), sp.Matrix([0, 0, Bz])),
                    ("electric", En * nhat, sp.zeros(3, 1))):
    F = setting(E, Bv)
    U = Bp * sp.Matrix([C, 0, 0, 0])
    # the centre's bend from dU/dtau = (q/M) F U (P7 with IP3): solve for phidot (= dphi/dt)
    dUdt = sp.Matrix(4, 1, lambda i, j: sp.diff((boost(Vp + eps_ * dVp)[0] * sp.Matrix([C, 0, 0, 0]))[i], eps_).subs(eps_, 0))
    # dU/dtau = gamma dU/dt
    eqs = (gp * dUdt - qM * F * U)
    sol = sp.solve(sp.simplify(eqs[1] * sp.cos(phi) + eqs[2] * sp.sin(phi)), phid) or None
    sol2 = sp.solve(sp.simplify(-eqs[1] * sp.sin(phi) + eqs[2] * sp.cos(phi)), phid)
    phid_val = sp.simplify(sol2[0])
    Wthomas = -(Bpinv * Bpd)[1:, 1:] * gp            # per own time: d/dtau = gamma d/dt
    Wset = k * qM * (Bpinv * F * Bp)[1:, 1:]
    W = sp.simplify((Wthomas + Wset).subs(phid, phid_val))
    rate_lab = sp.simplify(W[1, 0] / gp)             # d phi_s / dt
    r = sp.simplify(rate_lab / phid_val)
    if name == "magnetic":
        target = 1 + gp * (k - 1)
    else:
        target = 1 - gp + k * gp * V0 ** 2 / C ** 2
    say("A3. planar %s bend: dphi/dt = %s ; r = d phi_s / d phi = %s ; equals the page's %s: %s" % (
        name, phid_val, r, "1 + gamma(k - 1)" if name == "magnetic" else "1 - gamma + k gamma beta^2",
        sp.simplify(r - target) == 0))

# ---------------- Part B: numerical, 40 digits ----------------
mp.mp.dps = 40
Cn = mp.mpf(3)
qMn = mp.mpf("0.7")
kn = mp.mpf("0.37")


def mat(rows):
    return mp.matrix(rows)


ETA = mp.diag([-1, 1, 1, 1])


def Lam(t):
    """an invertible path: the conversion of the platform's readings into another observer's units
    (time and distances converted differently at each tau, and mixed): g = Lam^{-T} eta Lam^{-1}."""
    return mat([[1 + mp.mpf("0.3") * t, mp.mpf("0.1") * t ** 2, 0, mp.mpf("0.05") * t],
                [mp.mpf("0.02") * t, 1 - mp.mpf("0.2") * t, mp.mpf("0.1") * mp.sin(t), 0],
                [0, mp.mpf("0.07") * t, 1 + mp.mpf("0.25") * t ** 2, mp.mpf("0.03")],
                [mp.mpf("0.04") * t, 0, mp.mpf("-0.06") * t, 1 + mp.mpf("0.1") * mp.cos(t) - mp.mpf("0.1")]])


def dLam(t):
    return mat([[mp.mpf("0.3"), mp.mpf("0.2") * t, 0, mp.mpf("0.05")],
                [mp.mpf("0.02"), mp.mpf("-0.2"), mp.mpf("0.1") * mp.cos(t), 0],
                [0, mp.mpf("0.07"), mp.mpf("0.5") * t, 0],
                [mp.mpf("0.04"), 0, mp.mpf("-0.06"), mp.mpf("-0.1") * mp.sin(t)]])


def omega(t):
    """an eta-skew path: the comparison between the platform observers along the path."""
    K = mat([[0, mp.mpf("0.2") * t, mp.mpf("-0.1"), mp.mpf("0.05") * t ** 2],
             [mp.mpf("-0.2") * t, 0, mp.mpf("0.3") * mp.cos(t), mp.mpf("0.1")],
             [mp.mpf("0.1"), mp.mpf("-0.3") * mp.cos(t), 0, mp.mpf("0.2") * t],
             [mp.mpf("-0.05") * t ** 2, mp.mpf("-0.1"), mp.mpf("-0.2") * t, 0]])
    return ETA * K


def Vel(t):
    return mat([mp.mpf("0.9") * mp.cos(t), mp.mpf("0.6") * mp.sin(2 * t), mp.mpf("0.5") * t])


def boostN(V):
    v2_ = (V.T * V)[0]
    gam = 1 / mp.sqrt(1 - v2_ / Cn ** 2)
    Bm = mp.eye(4)
    Bm[0, 0] = gam
    for i in range(3):
        Bm[0, i + 1] = gam * V[i] / Cn
        Bm[i + 1, 0] = gam * V[i] / Cn
        for j in range(3):
            Bm[i + 1, j + 1] = (1 if i == j else 0) + (gam - 1) * V[i] * V[j] / v2_
    return Bm


def frameP(t):
    """the packet's frame in the platform's readings: x0 = C t, U_P = B(V)(C,0,0,0)."""
    return boostN(Vel(t))


def dmat(f, t):
    h = mp.mpf(10) ** -12
    return (f(t + h) - f(t - h)) / (2 * h)


def g_of(t):
    Li = Lam(t) ** -1
    return Li.T * ETA * Li


def Gam(t):
    L = Lam(t)
    Li = L ** -1
    return -dLam(t) * Li + L * omega(t) * Li


def U_of(t):
    return Lam(t) * frameP(t) * mat([Cn, 0, 0, 0])


def dU_of(t):
    return dmat(U_of, t)


def A_of(t):
    return dU_of(t) + Gam(t) * U_of(t)


def F_of(t):
    """a g-skew setting: F = g^{-1} K with K antisymmetric (any setting, varying along the path)."""
    K = mat([[0, mp.mpf("0.4"), mp.mpf("-0.2") * t, mp.mpf("0.1")],
             [mp.mpf("-0.4"), 0, mp.mpf("0.5"), mp.mpf("-0.3") * mp.sin(t)],
             [mp.mpf("0.2") * t, mp.mpf("-0.5"), 0, mp.mpf("0.25")],
             [mp.mpf("-0.1"), mp.mpf("0.3") * mp.sin(t), mp.mpf("-0.25"), 0]])
    return g_of(t) ** -1 * K


def gdot(t, X, Y):
    return (X.T * g_of(t) * Y)[0]


def rhs_triad(t, es, Om):
    U = U_of(t)
    A = A_of(t)
    G = Gam(t)
    out = []
    for i in range(3):
        v = (gdot(t, A, es[i]) / Cn ** 2) * U - G * es[i]
        for j in range(3):
            v = v + Om(t)[i, j] * es[j]
        out.append(v)
    return out


def rhs_spin(t, s):
    U = U_of(t)
    A = A_of(t)
    F = F_of(t)
    G = Gam(t)
    Fs = F * s
    return (gdot(t, A, s) / Cn ** 2) * U + kn * qMn * (Fs + (gdot(t, U, Fs) / Cn ** 2) * U) - G * s


def rk4(f, y0, t0, t1, nsteps):
    h = (t1 - t0) / nsteps
    y, t = y0, t0
    for _ in range(nsteps):
        k1 = f(t, y)
        k2 = f(t + h / 2, [a + (h / 2) * b for a, b in zip(y, k1)] if isinstance(y, list) else y + (h / 2) * k1)
        k3 = f(t + h / 2, [a + (h / 2) * b for a, b in zip(y, k2)] if isinstance(y, list) else y + (h / 2) * k2)
        k4 = f(t + h, [a + h * b for a, b in zip(y, k3)] if isinstance(y, list) else y + h * k3)
        if isinstance(y, list):
            y = [a + (h / 6) * (b1 + 2 * b2 + 2 * b3 + b4) for a, b1, b2, b3, b4 in zip(y, k1, k2, k3, k4)]
        else:
            y = y + (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4)
        t = t + h
    return y


def relations(t, es):
    U = U_of(t)
    worst = mp.mpf(0)
    for i in range(3):
        worst = max(worst, abs(gdot(t, U, es[i])))
        for j in range(3):
            worst = max(worst, abs(gdot(t, es[i], es[j]) - (1 if i == j else 0)))
    return worst


t0, t1, NS = mp.mpf(0), mp.mpf("0.8"), 400
L0 = Lam(t0) * frameP(t0)
e0 = [L0 * mat([0, 1 if i == 0 else 0, 1 if i == 1 else 0, 1 if i == 2 else 0]) for i in range(3)]
say("B0. at tau = 0: g(U,U) + C^2 =", mp.nstr(gdot(t0, U_of(t0), U_of(t0)) + Cn ** 2, 5),
    "; relations' largest error", mp.nstr(relations(t0, e0), 5))
say("B0'. along the path g(U,U) + C^2 at tau = 0.4, 0.8:",
    mp.nstr(gdot(mp.mpf("0.4"), U_of(mp.mpf("0.4")), U_of(mp.mpf("0.4"))) + Cn ** 2, 5),
    mp.nstr(gdot(t1, U_of(t1), U_of(t1)) + Cn ** 2, 5))
Om_skew = lambda t: mat([[0, mp.mpf("0.6") + t, mp.mpf("-0.2")], [-(mp.mpf("0.6") + t), 0, mp.mpf("0.9") * t],
                         [mp.mpf("0.2"), mp.mpf("-0.9") * t, 0]])
Om_not = lambda t: mat([[mp.mpf("0.1"), mp.mpf("0.6") + t, mp.mpf("-0.2")], [-(mp.mpf("0.6") + t), 0, mp.mpf("0.9") * t],
                        [mp.mpf("0.2"), mp.mpf("-0.9") * t, 0]])
e_sk = rk4(lambda t, y: rhs_triad(t, y, Om_skew), e0, t0, t1, NS)
e_no = rk4(lambda t, y: rhs_triad(t, y, Om_not), e0, t0, t1, NS)
say("B1. g and Gamma varying along the path; skew Omega: relations' largest error at tau = 0.8:",
    mp.nstr(relations(t1, e_sk), 5))
say("B2. same path; Omega with Omega_00 = 0.1 (not skew): relations' largest error at tau = 0.8:",
    mp.nstr(relations(t1, e_no), 5))
s0 = L0 * mat([0, mp.mpf("0.6"), mp.mpf("0.8"), 0])
s1 = rk4(rhs_spin, s0, t0, t1, NS)
say("B3. projected-generator transport (P8 form, any F g-skew): g(s,U) at 0.8:", mp.nstr(gdot(t1, s1, U_of(t1)), 5),
    "; g(s,s) - 1 at 0.8:", mp.nstr(gdot(t1, s1, s1) - 1, 5))


# B4. the general turn law TA-5 against the transported spin: sigma = spatial part of Lf^{-1} s,
#     sigma' = W sigma, W = -(Lf^{-1}(Lf' + Gamma Lf))_ss + k (q/M) (Lf^{-1} F Lf)_ss, Lf = Lam B(V)
def Lf(t):
    return Lam(t) * frameP(t)


def Wgen(t):
    L = Lf(t)
    Li = L ** -1
    a1 = Li * (dmat(Lf, t) + Gam(t) * L)
    a2 = Li * F_of(t) * L
    W = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3):
            W[i, j] = -a1[i + 1, j + 1] + kn * qMn * a2[i + 1, j + 1]
    return W


sig0 = mat([mp.mpf("0.6"), mp.mpf("0.8"), 0])
sig1 = rk4(lambda t, y: Wgen(t) * y, sig0, t0, t1, NS)
sig_from_s = (Lf(t1) ** -1 * s1)
d = max(abs(sig_from_s[i + 1] - sig1[i]) for i in range(3))
skewW = max(abs(Wgen(mp.mpf("0.3"))[i, j] + Wgen(mp.mpf("0.3"))[j, i]) for i in range(3) for j in range(3))
say("B4. TA-5: W skew at tau = 0.3 (largest |W_ij + W_ji|):", mp.nstr(skewW, 5),
    "; sigma from TA-5 against Lf^{-1} s at 0.8, largest difference:", mp.nstr(d, 5),
    "; time part of Lf^{-1} s:", mp.nstr(sig_from_s[0], 5))
say("   (Part B: classical Runge-Kutta with 400 steps on [0, 0.8], numerical derivatives with step 1e-12 at 40"
    " digits; the residuals show the integration error; a residual of order 1e-1 is a relation that fails)")

with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(LINES) + "\n")
