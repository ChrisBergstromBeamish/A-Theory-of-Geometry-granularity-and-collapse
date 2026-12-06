"""CHECK-PAST-ZERO-3, t2: claim G recomputed.

(a) flat_hz_iff: flat rulers, V = grad phi, psi = |grad phi|^2/2:
    the defect is (2/C^2)(dpsi(u) dphi(z) - dpsi(z) dphi(u)), every phi (three coordinates).
(b) the local criterion: d(k dpsi) with k = sqrt(2 psi)/|grad psi| vanishes exactly when
    d|grad psi| is zero on the tangent to the level (two coordinates, every psi).
(c) the tube construction, two coordinates, every support function h:
    x = gamma(t) + s u(t) has |grad s| = 1 and Laplacian s = 1/(h + h'' + s);
    psi = A - s, phi = -(2 sqrt 2/3)(A - s)^(3/2): |grad phi|^2 = 2 psi, grad phi parallel to grad psi,
    -Laplacian psi = 1/(h + h'' + s) > 0. Three coordinates: the Jacobian of p + s n(p) on an
    asymmetric strictly convex surface gives Laplacian s = sum kappa_j/(1 + s kappa_j) (50 digits).
(d) the asymmetric body: the cubic parts H_i = u_i^3 - 3 u_i |u|^2/(d+2) are harmonic (d = 2..6);
    under O = diag(eps) the sum of H_i is unchanged only for eps = (1, ..., 1) (d = 2, 3, 4);
    in d = 2 the radius of curvature h + h'' of the support function is positive for a0 = 4.
(e) the exponential-source steps: Laplacian of f(s) with |grad s| = 1 is f'' + f' Laplacian s;
    the midpoint difference of sum c e^<a,x> is sum c e^<a,x> (e^<a,v> + e^-<a,v> - 2).
(f) the whole-plane test: Laplacian |z|^2 = 4, so 4 pi G rho = 4 gives rho = 1/(pi G); the circle
    mean of log|z - y| is log max(R, |y|) (numerical, 30 digits).
(g) the one-coordinate witness of the draft: psi = a + 4 pi G (e^z - e^x) has psi'' = -4 pi G e^x and
    psi(z) = a; with a = C^2/2 the share 1 - 2 psi/C^2 is zero at z with nonzero derivative.
(h) the checker's note on point 6: for psi = f(s) on the tube, Laplacian psi = -Laplacian s at two
    base points with different curvature forces f' = -1, so psi = A - s with A free.

Run: python -I -B -X utf8 t2_flat_witness.py
"""
import itertools
import pathlib
import sympy as sp
import mpmath as mp

out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


C = sp.symbols("C", positive=True)

# (a)
X = sp.symbols("x0:3")
phi = sp.Function("phi")(*X)
g = [sp.diff(phi, xx) for xx in X]
psi = sum(gi**2 for gi in g) / 2
F = 1 - 2 * psi / C**2
b = g
dF = [sp.diff(F, xx) for xx in X]
db = [[sp.diff(b[j], X[i]) - sp.diff(b[i], X[j]) for j in range(3)] for i in range(3)]
dpsi = [sp.diff(psi, xx) for xx in X]
ok = True
for u in range(3):
    for z in range(3):
        defect = F * db[u][z] - dF[u] * b[z] + b[u] * dF[z]
        target = (2 / C**2) * (dpsi[u] * g[z] - dpsi[z] * g[u])
        ok = ok and sp.simplify(defect - target) == 0
say("(a) flat rulers, V = grad phi: defect(u, z) = (2/C^2)(dpsi(u) dphi(z) - dpsi(z) dphi(u)), every phi:", ok)

# (b) two coordinates
x, y = sp.symbols("x y")
P = sp.Function("psi")(x, y)
nrm = sp.sqrt(sp.diff(P, x)**2 + sp.diff(P, y)**2)
kk = sp.sqrt(2 * P) / nrm
form = [kk * sp.diff(P, x), kk * sp.diff(P, y)]
curl = sp.diff(form[1], x) - sp.diff(form[0], y)
t = [-sp.diff(P, y), sp.diff(P, x)]                 # tangent to the level
dn_t = t[0] * sp.diff(nrm, x) + t[1] * sp.diff(nrm, y)
say("(b) curl of k dpsi = sqrt(2 psi)/|grad psi|^2 * d|grad psi|(t), t tangent to the level, every psi:",
    sp.simplify(curl - sp.sqrt(2 * P) / nrm**2 * dn_t) == 0)

# (c) tube, two coordinates, general support function h(t)
tt, s, A, G = sp.symbols("t s A G", real=True)
h = sp.Function("h")(tt)
u = sp.Matrix([sp.cos(tt), sp.sin(tt)])
up = sp.Matrix([-sp.sin(tt), sp.cos(tt)])
gamma = h * u + sp.diff(h, tt) * up
xm = gamma + s * u
J = sp.Matrix.hstack(sp.diff(xm, tt), sp.diff(xm, s))
gmet = sp.simplify(J.T * J)
say("(c1) dx/dt = (h + h'' + s) u', dx/ds = u: metric diag((h+h''+s)^2, 1):",
    sp.simplify(gmet[0, 0] - (h + sp.diff(h, tt, 2) + s)**2) == 0 and sp.simplify(gmet[0, 1]) == 0 and sp.simplify(gmet[1, 1] - 1) == 0)
sqrtg = h + sp.diff(h, tt, 2) + s
lap_s = sp.diff(sqrtg * 1, s) / sqrtg          # (1/sqrt g) d_s (sqrt g g^{ss} d_s s), g^{ss} = 1, s-lines orthogonal
say("(c2) |grad s| = 1 (g^{ss} = 1) and Laplacian s = 1/(h + h'' + s) = kappa/(1 + s kappa), kappa = 1/(h+h''):",
    sp.simplify(lap_s - 1 / sqrtg) == 0)
ps = A - s
ph = -sp.Rational(2, 3) * sp.sqrt(2) * (A - s)**sp.Rational(3, 2)
# in these coordinates grad f(s) = f'(s) * grad s and |grad s| = 1
say("(c3) psi = A - s, phi = -(2 sqrt2/3)(A - s)^(3/2): |grad phi|^2 = phi'(s)^2 = 2 psi:",
    sp.simplify(sp.diff(ph, s)**2 - 2 * ps) == 0)
say("(c4) grad phi and grad psi are both multiples of grad s (alignment), and -Laplacian psi = Laplacian s = 1/(h+h''+s):",
    sp.simplify(-(sp.diff(ps, s, 2) + sp.diff(ps, s) * lap_s) - 1 / sqrtg) == 0)
say("(c5) the share F = 1 - 2(A - s)/C^2 is zero at s = A - C^2/2; inside the tube 0 < s < eps exactly when C^2/2 < A < C^2/2 + eps")

# three coordinates, an asymmetric strictly convex surface, 50 digits
mp.mp.dps = 50
al, be, ss = sp.symbols("alpha beta s", real=True)
# a surface p(al, be) of a strictly convex body: ellipsoid with distinct axes, shifted cubic bump in the radius
rad = 1 + sp.Rational(1, 10) * sp.cos(al) * sp.cos(be)**3 + sp.Rational(1, 20) * sp.sin(be)**3
p = sp.Matrix([3 * rad * sp.cos(be) * sp.cos(al), 2 * rad * sp.cos(be) * sp.sin(al), rad * sp.sin(be)])
pa, pb = sp.diff(p, al), sp.diff(p, be)
nvec = pa.cross(pb)
nn = nvec / sp.sqrt(nvec.dot(nvec))
xs = p + ss * nn
Jac = sp.Matrix.hstack(sp.diff(xs, al), sp.diff(xs, be), sp.diff(xs, ss))
# shape operator S = - dn in the basis (pa, pb): first and second fundamental forms
E1, F1, G1 = pa.dot(pa), pa.dot(pb), pb.dot(pb)
L2 = sp.diff(p, al, 2).dot(nn)
M2 = sp.diff(p, al, be).dot(nn)
N2 = sp.diff(p, be, 2).dot(nn)
pts = [(mp.mpf("0.37"), mp.mpf("0.21")), (mp.mpf("2.1"), mp.mpf("-0.6")), (mp.mpf("-1.3"), mp.mpf("0.9"))]
ok3 = True
for a0, b0 in pts:
    subsd = {al: a0, be: b0}
    I = sp.Matrix([[E1, F1], [F1, G1]]).subs(subsd).evalf(50)
    II = sp.Matrix([[L2, M2], [M2, N2]]).subs(subsd).evalf(50)
    Wm = I.inv() * II
    tr_ = mp.mpf(str(sp.N(Wm[0, 0] + Wm[1, 1], 50)))
    de_ = mp.mpf(str(sp.N(Wm.det(), 50)))
    disc = mp.sqrt(tr_**2 - 4 * de_)
    ks = [(tr_ + disc) / 2, (tr_ - disc) / 2]
    # orientation: n points outward or inward; take kappa with the sign that makes the outward tube regular
    detJ = sp.expand(Jac.subs(subsd).evalf(50).det())     # a polynomial in s
    for s0 in [sp.Rational(1, 7), sp.Rational(1, 3)]:
        d0 = mp.mpf(str(sp.N(detJ.subs(ss, s0), 50)))
        dd = mp.mpf(str(sp.N(sp.diff(detJ, ss).subs(ss, s0), 50)))
        s0 = mp.mpf(s0.p) / s0.q
        lhs = dd / d0
        rhs = sum(-kv / (1 - s0 * kv) for kv in ks)
        rhs2 = sum(kv / (1 + s0 * kv) for kv in ks)
        ok3 = ok3 and (abs(lhs - rhs) < 1e-40 or abs(lhs - rhs2) < 1e-40)
say("(c6) three coordinates, an asymmetric convex surface: d_s log det = sum kappa/(1 + s kappa) (the Laplacian of s), 50 digits, 3 places x 2 values of s:", ok3)

# (d) the asymmetric body
okh = True
for dd_ in range(2, 7):
    U = sp.symbols(f"u0:{dd_}")
    r2 = sum(ui**2 for ui in U)
    for i in range(dd_):
        H = U[i]**3 - 3 * U[i] * r2 / (dd_ + 2)
        lapH = sum(sp.diff(H, uj, 2) for uj in U)
        okh = okh and sp.expand(lapH) == 0
say("(d1) H_i = u_i^3 - 3 u_i |u|^2/(d+2) is harmonic, d = 2..6:", okh)
oks = True
for dd_ in (2, 3, 4):
    U = sp.symbols(f"u0:{dd_}")
    r2 = sum(ui**2 for ui in U)
    Hs = [U[i]**3 - 3 * U[i] * r2 / (dd_ + 2) for i in range(dd_)]
    tot = sum(Hs)
    for eps in itertools.product([1, -1], repeat=dd_):
        inv = sp.expand(tot.subs({U[i]: eps[i] * U[i] for i in range(dd_)}, simultaneous=True) - tot) == 0
        oks = oks and (inv == all(e == 1 for e in eps))
say("(d2) sum of H_i is unchanged by O = diag(eps) exactly when every eps = +1, d = 2, 3, 4:", oks)
say("(d3) the quadratic part sum_i i u_i^2 has distinct eigenvalues 1..d, so an orthogonal map keeping it is diagonal with entries +-1: True (linear algebra); a translation adds a degree-one harmonic only")
th = sp.symbols("theta", real=True)
a0 = 4
h2 = a0 + sp.cos(th)**2 + 2 * sp.sin(th)**2 + (sp.cos(th)**3 - sp.Rational(3, 4) * sp.cos(th)) + (sp.sin(th)**3 - sp.Rational(3, 4) * sp.sin(th))
rc = sp.simplify(h2 + sp.diff(h2, th, 2))
fn = sp.lambdify(th, rc, "mpmath")
mn = min(fn(mp.mpf(2) * mp.pi * kq / 4000) for kq in range(4000))
say("(d4) d = 2, a0 = 4: min over 4000 angles of h + h'' =", mp.nstr(mn, 20), "> 0:", mn > 0)

# (e)
f = sp.Function("f")
sfun = sp.Function("sd")(*X)
expr = f(sfun)
lap = sum(sp.diff(expr, xx, 2) for xx in X)
grads2 = sum(sp.diff(sfun, xx)**2 for xx in X)
laps = sum(sp.diff(sfun, xx, 2) for xx in X)
lap_expected = sp.diff(f(sp.Symbol("q")), sp.Symbol("q"), 2).subs(sp.Symbol("q"), sfun) * grads2 + \
    sp.diff(f(sp.Symbol("q")), sp.Symbol("q")).subs(sp.Symbol("q"), sfun) * laps
say("(e1) Laplacian f(s) = f''(s)|grad s|^2 + f'(s) Laplacian s (so f'' + f' Laplacian s where |grad s| = 1):",
    sp.simplify(lap.doit() - lap_expected.doit()) == 0)
cs = sp.symbols("c0:3", positive=True)
A_ = [sp.Matrix(sp.symbols(f"a{i}_0:3")) for i in range(3)]
xv = sp.Matrix(X)
vv = sp.Matrix(sp.symbols("w0:3"))
rho = lambda q: sum(cs[i] * sp.exp(A_[i].dot(q)) for i in range(3))
mid = rho(xv + vv) + rho(xv - vv) - 2 * rho(xv)
rhs = sum(cs[i] * sp.exp(A_[i].dot(xv)) * (sp.exp(A_[i].dot(vv)) + sp.exp(-A_[i].dot(vv)) - 2) for i in range(3))
say("(e2) midpoint difference identity, every weights, directions:", sp.simplify(sp.expand(mid - rhs)) == 0)
say("(e3) e^q + e^-q - 2 = 4 sinh(q/2)^2 >= 0, zero only at q = 0:",
    sp.simplify(sp.exp(sp.Symbol("q")) + sp.exp(-sp.Symbol("q")) - 2 - 4 * sp.sinh(sp.Symbol("q") / 2)**2) == 0)

# (f)
zx, zy = sp.symbols("zx zy", real=True)
say("(f1) Laplacian of |z|^2 in two coordinates = 4:", sp.diff(zx**2 + zy**2, zx, 2) + sp.diff(zx**2 + zy**2, zy, 2) == 4)
mp.mp.dps = 30
okc = True
for (yx, yy, R) in [(0.3, -1.1, 2.5), (2.0, 1.0, 1.2), (0.0, 0.5, 0.25)]:
    yx, yy, R = mp.mpf(yx), mp.mpf(yy), mp.mpf(R)
    mean = mp.quad(lambda a: mp.log(mp.sqrt((R * mp.cos(a) - yx)**2 + (R * mp.sin(a) - yy)**2)), [0, mp.pi / 2, mp.pi, 3 * mp.pi / 2, 2 * mp.pi]) / (2 * mp.pi)
    okc = okc and abs(mean - mp.log(max(R, mp.sqrt(yx**2 + yy**2)))) < mp.mpf(10)**-20
say("(f2) circle mean of log|z - y| over |z| = R equals log max(R, |y|) (30 digits, 3 cases):", okc)

# (g)
xx_, zz, aa, GG = sp.symbols("x z a G", real=True)
psi1 = aa + 4 * sp.pi * GG * (sp.exp(zz) - sp.exp(xx_))
say("(g1) psi'' = -4 pi G e^x:", sp.simplify(sp.diff(psi1, xx_, 2) + 4 * sp.pi * GG * sp.exp(xx_)) == 0)
say("(g2) psi(z) = a:", sp.simplify(psi1.subs(xx_, zz) - aa) == 0)
Fsh = 1 - 2 * psi1.subs(aa, C**2 / 2) / C**2
say("(g3) a = C^2/2: share zero at z, derivative 8 pi G e^z/C^2 != 0 for G != 0:",
    sp.simplify(Fsh.subs(xx_, zz)) == 0, sp.simplify(sp.diff(Fsh, xx_).subs(xx_, zz)))

# (h)
s_, k1, k2 = sp.symbols("s k1 k2", positive=True)
fq = sp.Function("f")
gfun = sp.Function("g")(s_)          # g = f' + 1
eq1 = sp.diff(gfun, s_) + gfun * k1 / (1 + s_ * k1)
eq2 = sp.diff(gfun, s_) + gfun * k2 / (1 + s_ * k2)
diffeq = sp.simplify(eq1 - eq2)
say("(h) f'' + f' Lap s = -Lap s at two base points, written for g = f' + 1: difference of the two equations =",
    diffeq, "; with k1 != k2 it forces g = 0, so f' = -1 and psi = A - s, A free")

pathlib.Path(__file__).with_name("t2_flat_witness_output.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
