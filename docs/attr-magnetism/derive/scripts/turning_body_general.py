# DERIVE-TURNING-BODY, script 1: the general statements TB-2 to TB-4, exact (sympy).
# Run: python -I -B -X utf8 turning_body_general.py   (writes turning_body_general_output.txt beside it)
# Every check prints True or False; the last line adds them up. Nothing here is load bearing by itself:
# each part checks one step of the derivation (sections 4.1 to 4.6 of DERIVE-TURNING-BODY.md).
import os, sys, random
import sympy as sp

OUT = []
def say(*a):
    s = ' '.join(str(x) for x in a)
    OUT.append(s); print(s, flush=True)
RESULTS = []
def check(label, ok):
    ok = bool(ok); RESULTS.append(ok); say(f'[{label}] {ok}')

def cross(a, b):
    return sp.Matrix([a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]])
def dot(a, b):
    return sum(a[i]*b[i] for i in range(3))

say('DERIVE-TURNING-BODY script 1, sympy', sp.__version__, ', Python', sys.version.split()[0])

# ---------------------------------------------------------------------------------------------
# (a) TB-3, step 4: a vector across two velocities that are not parallel lies along their cross product.
vp = sp.Matrix(sp.symbols('vp1:4', real=True)); vk = sp.Matrix(sp.symbols('vk1:4', real=True))
G = sp.Matrix(sp.symbols('G1:4', real=True))
sol = sp.solve([dot(G, vp), dot(G, vk)], [G[0], G[1]], dict=True)
ok = len(sol) == 1
if ok:
    Gs = G.subs(sol[0])
    w = cross(vp, vk)
    # Gs must be (G3 / w3) * w
    ok = sp.simplify(Gs - (G[2]/w[2])*w) == sp.zeros(3, 1)
check('a0 G.vp = 0 and G.vk = 0 give G = c (vp x vk) where vp x vk is not zero', ok)
# the symmetry c_kp = c_pk from G_kp = -G_pk:
c1, c2 = sp.symbols('c_pk c_kp')
check('a1 G_kp = c_kp (vk x vp) = -G_pk = -c_pk (vp x vk) gives c_kp = c_pk',
      sp.solve(list(c2*cross(vk, vp) + c1*cross(vp, vk)), c2) == {c2: c1} or
      sp.simplify(c2*cross(vk, vp) + c1*cross(vp, vk)).subs(c2, c1) == sp.zeros(3, 1))

# (a2) TB-3 steps 1 to 3 on a pair law: the odd part in v_p of F_kp equals the odd part in v_k (R*).
# Model: a general polynomial pair force of degree <= 2 in each velocity component, with R* imposed.
# Check on a random polynomial: if F(x, -vp, -vk) = F(x, vp, vk), then odd_vp(F) = odd_vk(F).
random.seed(7)
mons = []
for i in range(3):
    for j in range(3):
        mons += [vp[i]*vk[j], vp[i]*vp[j], vk[i]*vk[j]]
mons += [1]
Fk = sp.Matrix([sum(sp.Rational(random.randint(-9, 9), random.randint(1, 5))*m for m in mons) for _ in range(3)])
# R*: F is even under the joint reversal, so it holds only monomials of even total degree (true for this F)
neg_p = {vp[i]: -vp[i] for i in range(3)}; neg_k = {vk[i]: -vk[i] for i in range(3)}
both = {**neg_p, **neg_k}
check('a2 the model F obeys R* (even under the joint reversal)', sp.expand(Fk.subs(both, simultaneous=True) - Fk) == sp.zeros(3, 1))
odd_p = (Fk - Fk.subs(neg_p, simultaneous=True))/2
odd_k = (Fk - Fk.subs(neg_k, simultaneous=True))/2
check('a3 under R*, the part odd in v_p equals the part odd in v_k', sp.expand(odd_p - odd_k) == sp.zeros(3, 1))

# ---------------------------------------------------------------------------------------------
# (b) TB-3b and TB-3c at the first degree in each velocity: the most general bilinear pair force
#     G_i = T_ijk(r) vp_j vk_k built from r alone, true tensors (no handedness) and pseudotensors (a handedness).
r = sp.Matrix(sp.symbols('r1:4', real=True))
a = sp.symbols('a1:5'); e = sp.symbols('e1:5')
d = lambda i, j: 1 if i == j else 0
eps = lambda i, j, k: sp.LeviCivita(i, j, k)
def T(i, j, k):
    true = a[0]*d(i, j)*r[k] + a[1]*d(i, k)*r[j] + a[2]*d(j, k)*r[i] + a[3]*r[i]*r[j]*r[k]
    pseudo = (e[0]*eps(i, j, k) + e[1]*sum(eps(i, j, l)*r[l] for l in range(3))*r[k]
              + e[2]*sum(eps(i, k, l)*r[l] for l in range(3))*r[j]
              + e[3]*sum(eps(j, k, l)*r[l] for l in range(3))*r[i])
    return true + pseudo
Gb = sp.Matrix([sum(T(i, j, k)*vp[j]*vk[k] for j in range(3) for k in range(3)) for i in range(3)])
eqs = []
for expr in (dot(Gb, vp), dot(Gb, vk)):
    poly = sp.Poly(sp.expand(expr), *list(vp), *list(vk), *list(r))
    eqs += list(poly.coeffs())
solb = sp.solve(eqs, list(a) + list(e), dict=True)
say('(b) the coefficients left by G.vp = 0 and G.vk = 0 for every vp, vk, r:', solb)
ok = len(solb) == 1 and all(solb[0].get(x, x) == 0 for x in a)
check('b0 every bilinear pair force without a handedness (true tensor) that does no work on either part is zero', ok)
Gleft = sp.simplify(Gb.subs(solb[0]))
# what is left must be a multiple of vp x vk (the handed form c0 vp x vk)
ratio = sp.simplify(Gleft[2]/cross(vp, vk)[2])
check('b1 what is left is c (vp x vk), c a function of r only (a handedness)', sp.simplify(Gleft - ratio*cross(vp, vk)) == sp.zeros(3, 1) and not any(s in ratio.free_symbols for s in list(vp) + list(vk)))
say('    c =', ratio)

# (b2) the reflection test of handedness: under x -> -x for every vector, a true vector law obeys F(-r,-vp,-vk) = -F;
#      c (vp x vk) obeys F(-r,-vp,-vk) = +F(r,vp,vk) when c is even in r: it is a pseudovector law.
Gh = ratio*cross(vp, vk)
neg_all = {**{r[i]: -r[i] for i in range(3)}, **neg_p, **neg_k}
check('b2 c (vp x vk) is not mirror symmetric: under inversion of every vector it keeps its sign', sp.simplify(Gh.subs(neg_all, simultaneous=True) - Gh) == sp.zeros(3, 1))

# (b3) TB-3b: with no handedness, the lowest pair force across both velocities: c = [r.(vp x vk)] s, s odd in each velocity.
#      The example s = (vp.vk): G = [r.(vp x vk)](vp.vk)(vp x vk) is a true vector law, does no work, odd in each velocity, degree 3.
G3 = dot(r, cross(vp, vk))*dot(vp, vk)*cross(vp, vk)
check('b3a [r.(vp x vk)](vp.vk)(vp x vk) does no work on either part', sp.simplify(dot(G3, vp)) == 0 and sp.simplify(dot(G3, vk)) == 0)
check('b3b it is a true vector law (changes sign under inversion of every vector)', sp.simplify(G3.subs(neg_all, simultaneous=True) + G3) == sp.zeros(3, 1))
check('b3c it is odd in vp and odd in vk', sp.simplify(G3.subs(neg_p, simultaneous=True) + G3) == sp.zeros(3, 1) and sp.simplify(G3.subs(neg_k, simultaneous=True) + G3) == sp.zeros(3, 1))
deg_p = sp.Poly(sp.expand(G3[0]), *list(vp)).total_degree(); deg_k = sp.Poly(sp.expand(G3[0]), *list(vk)).total_degree()
check('b3d its degree is 3 in vp and 3 in vk', deg_p == 3 and deg_k == 3)
# (b4) no true vector law of degree 1 in vp and odd degree <= 3 in vk does no work on both parts (first degree in the probe's velocity):
#      the general pseudoscalar c of degree 0 in vp must come from r and vk alone: none exists but zero.
#      Check: the triple product needs three independent vectors; with vp absent every pseudoscalar polynomial in (r, vk) is zero.
x1, x2 = sp.symbols('x1 x2')
check('b4 a pseudoscalar built from two vectors only vanishes (det of [r, vk, r] and [r, vk, vk])',
      sp.Matrix.hstack(r, vk, r).det() == 0 and sp.Matrix.hstack(r, vk, vk).det() == 0)

# ---------------------------------------------------------------------------------------------
# (c) TB-3c: an arrangement with a reversing mirror plane (y -> -y maps every part (x, v) to a part (sigma x, -sigma v)).
#     b(x) = sum_k c(|x - x_k|, |v_k|, ((x - x_k).v_k)^2) v_k, with c even and invariant (no handedness in c itself).
#     On the plane, b lies along the normal. A rotor symmetric under the reflection, centred on the plane, spinning about an
#     axis in the plane and moving in the plane: the part of its torque odd in the spin lies in the plane; the part even in the
#     spin lies along the normal (sigma tau(om) = -tau(-om)). For b depending on the place only, the even part is the
#     spin-independent torque; for a spherically symmetric rotor it is the derivative along the path of a function of the
#     place (W(X) = <rho b_n(X + rho)> has no curl), so its integral along the path is a difference of end values.
random.seed(11)
sig = sp.diag(1, -1, 1)
parts = []
for _ in range(6):
    xk = sp.Matrix([sp.Rational(random.randint(-40, 40), 10), sp.Rational(random.randint(1, 40), 10), sp.Rational(random.randint(-40, 40), 10)])
    vk_ = sp.Matrix([sp.Rational(random.randint(-30, 30), 10) for _ in range(3)])
    mu = sp.Rational(random.randint(1, 9), 3)
    parts.append((xk, vk_, mu)); parts.append((sig*xk, -(sig*vk_), mu))
def cplus(rr, vv):
    R2 = dot(rr, rr); return 1/(1 + R2)**sp.Rational(3, 2) + dot(rr, vv)**2/(2 + R2)**2 + dot(vv, vv)/7
def b_at(x):
    return sum((m*cplus(x - xk, vk_)*vk_ for xk, vk_, m in parts), sp.zeros(3, 1))
Xc = sp.Matrix([sp.Rational(23, 10), 0, sp.Rational(-17, 10)])
bX = b_at(Xc)
check('c0 on the mirror plane b has no part in the plane (b_x = b_z = 0)', sp.simplify(bX[0]) == 0 and sp.simplify(bX[2]) == 0 and sp.simplify(bX[1]) != 0)
# rotor: points rho on a small sphere (an exact symmetric set: the 6 axis points and 8 cube corners), spin omega in the plane, centre velocity V in the plane.
h_ = sp.Rational(1, 50)
rhos = [sp.Matrix(p)*h_ for p in ([1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1])]
rhos += [sp.Matrix([sx, sy, sz])*h_/sp.sqrt(3) for sx in (1,-1) for sy in (1,-1) for sz in (1,-1)]
om = sp.Matrix([sp.Rational(3, 1), 0, sp.Rational(5, 1)]); V = sp.Matrix([sp.Rational(-7, 10), 0, sp.Rational(4, 10)])
def torque_force(force, omv):
    tq = sp.zeros(3, 1)
    for rho in rhos:
        x = Xc + rho; v = V + cross(omv, rho)
        tq += cross(rho, force(x, v))
    return tq
def nval(e):
    return sp.N(e, 60)
def split_check(force, label):
    tp = torque_force(force, om); tm = torque_force(force, -om)
    odd = [nval((tp[i] - tm[i])/2) for i in range(3)]; even = [nval((tp[i] + tm[i])/2) for i in range(3)]
    so = max(abs(x) for x in odd); se = max(abs(x) for x in even)
    say(f'    {label}: spin-odd part {[sp.N(x, 6) for x in odd]}, spin-even part {[sp.N(x, 6) for x in even]}')
    return odd, even, so, se
law_b = lambda x, v: cross(v, b_at(x))
odd1, even1, so1, se1 = split_check(law_b, 'b depending on the place only')
check('c1 the part of the torque odd in the spin lies in the plane (normal part zero to 60 digits): the axis is not turned out of the plane by it',
      abs(odd1[1]) < sp.Float('1e-50')*so1 and so1 > 0)
check('c1b the part even in the spin lies along the normal (its parts in the plane zero to 60 digits)',
      abs(even1[0]) < sp.Float('1e-50')*se1 and abs(even1[2]) < sp.Float('1e-50')*se1 and se1 > 0)
# with c depending also evenly on the rotor part's velocity: the same split holds (the even part now has spin-squared terms, along the normal)
def b_at_v(x, v):
    return sum((m*(cplus(x - xk, vk_) + dot(v, vk_)**2/5 + dot(v, v)/3)*vk_ for xk, vk_, m in parts), sp.zeros(3, 1))
law_bv = lambda x, v: cross(v, b_at_v(x, v))
odd2, even2, so2, se2 = split_check(law_bv, 'c also depending evenly on the rotor part\'s velocity')
check('c2 with c depending evenly on the rotor part\'s velocity: spin-odd part in the plane, spin-even part along the normal',
      abs(odd2[1]) < sp.Float('1e-50')*so2 and abs(even2[0]) < sp.Float('1e-50')*se2 and abs(even2[2]) < sp.Float('1e-50')*se2)
# (c2b) a spherically symmetric rotor (a shell of radius rho0): W(X) = <rho b_n(X + rho)> over the shell has no curl, so the
#       normal spin-independent torque -sum (rho.V) b_n(X + rho) = -V.W(X) is the derivative along the path of a function of X.
import mpmath as _mpc
_mpc.mp.dps = 25
xs_ = sp.symbols('X1:4', real=True)
bn_expr = b_at(sp.Matrix(xs_))[1]
grad_bn = [sp.lambdify(xs_, sp.diff(bn_expr, xs_[j]), modules='mpmath') for j in range(3)]
rho0 = _mpc.mpf(1)/50
Xn = [_mpc.mpf(23)/10, _mpc.mpf(0), _mpc.mpf(-17)/10]
def curlW(k):
    i_, j_ = [(1, 2), (2, 0), (0, 1)][k]  # (curl W)_k = d_i W_j - d_j W_i with (i, j) cyclic after k
    def f(th, ph):
        rr_ = [rho0*_mpc.sin(th)*_mpc.cos(ph), rho0*_mpc.sin(th)*_mpc.sin(ph), rho0*_mpc.cos(th)]
        pt = [Xn[q] + rr_[q] for q in range(3)]
        return (rr_[j_]*grad_bn[i_](*pt) - rr_[i_]*grad_bn[j_](*pt))*_mpc.sin(th)
    return _mpc.quad(f, [0, _mpc.pi], [0, 2*_mpc.pi])
def scaleW(k):
    i_ = [(1, 2), (2, 0), (0, 1)][k][0]
    def f(th, ph):
        rr_ = [rho0*_mpc.sin(th)*_mpc.cos(ph), rho0*_mpc.sin(th)*_mpc.sin(ph), rho0*_mpc.cos(th)]
        pt = [Xn[q] + rr_[q] for q in range(3)]
        return abs(rr_[i_]*grad_bn[i_](*pt))*_mpc.sin(th)
    return _mpc.quad(f, [0, _mpc.pi], [0, 2*_mpc.pi])
cw = [curlW(k) for k in range(3)]; sc = max(scaleW(k) for k in range(3))
say('    spherical shell rotor: curl W =', [_mpc.nstr(x, 5) for x in cw], ' against the size of its terms', _mpc.nstr(sc, 5))
check('c2b for a spherically symmetric rotor, W = <rho b_n(X + rho)> has no curl (quadrature, 25 digits)', max(abs(x) for x in cw) < _mpc.mpf(10)**-18*sc)
# (c3) contrast: a law without handedness (c a pseudoscalar, degree 3) turns the axis out of the plane through its spin-odd part
def G_minus(x, v):
    g = sp.zeros(3, 1)
    for xk, vk_, m in parts:
        rr = x - xk
        g += m*dot(rr, cross(v, vk_))*dot(v, vk_)*cross(v, vk_)/(1 + dot(rr, rr))**2
    return g
odd3, even3, so3, se3 = split_check(G_minus, 'contrast, mirror symmetric law of degree 3')
check('c3 contrast: the mirror symmetric law of degree 3 has a spin-odd torque with a part out of the plane (not excluded)', abs(odd3[1]) > sp.Float('1e-6')*so3)

# ---------------------------------------------------------------------------------------------
# (d) TB-4: the description -C^2 f^2 (dT - w.dx)^2 + h. The odd part of the force on a free path read by the observer on the
#     platform is (H/C^2) v x B with B = C^2 f curl w (rulers flat at the place: h = delta + first derivatives), exactly.
C, mu = sp.symbols('C mu', positive=True)
X = sp.symbols('x1:4', real=True)
f0 = sp.symbols('f0', positive=True); fd = sp.symbols('fd1:4', real=True)
w0 = sp.symbols('w01:4', real=True); wd = [[sp.Symbol(f'wd{i}{j}', real=True) for j in range(1, 4)] for i in range(1, 4)]
hd = [[[sp.Symbol(f'hd{i}{j}{k}', real=True) for k in range(1, 4)] for j in range(1, 4)] for i in range(1, 4)]
# symmetric in (i, j)
def hdij(i, j, k):
    return hd[min(i, j)][max(i, j)][k]
fX = f0 + sum(fd[i]*X[i] for i in range(3))
wX = [w0[i] + sum(wd[i][j]*X[j] for j in range(3)) for i in range(3)]
hX = sp.Matrix(3, 3, lambda i, j: d(i, j) + sum(hdij(i, j, k)*X[k] for k in range(3)))
Tt = sp.Symbol('T')
co = [Tt] + list(X)
g = sp.zeros(4, 4)
g[0, 0] = -C**2*fX**2
for i in range(3):
    g[0, i+1] = g[i+1, 0] = C**2*fX**2*wX[i]
    for j in range(3):
        g[i+1, j+1] = hX[i, j] - C**2*fX**2*wX[i]*wX[j]
at0 = {x: 0 for x in X}
g0 = g.subs(at0); gi0 = g0.inv()
dg = [g.diff(c).subs(at0) for c in co]
Gam = [[[sum(gi0[a_, l]*(dg[b_][l, c_] + dg[c_][l, b_] - dg[l][b_, c_]) for l in range(4))/2 for c_ in range(4)] for b_ in range(4)] for a_ in range(4)]
xd = sp.symbols('u1:4', real=True)  # dx/dT at the place
U = [1] + list(xd)
acc = [-sum(Gam[k+1][m][n]*U[m]*U[n] for m in range(4) for n in range(4)) + xd[k]*sum(Gam[0][m][n]*U[m]*U[n] for m in range(4) for n in range(4)) for k in range(3)]
# readings of the observer on the platform: its own time d tau = f (dT - w.dx), its rulers h; v = dx/d tau
s_ = sp.Symbol('s')  # parameter along the path, dT/ds = 1
# along the path: x(T) = xd*T + acc*T^2/2 near T = 0
path = {X[i]: xd[i]*s_ + acc[i]*s_**2/2 for i in range(3)}
dtau = (fX*(1 - sum(wX[i]*sp.Symbol(f'xdot{i}') for i in range(3)))).subs(path)
xdot = [xd[i] + acc[i]*s_ for i in range(3)]
dtau = dtau.subs({sp.Symbol(f'xdot{i}'): xdot[i] for i in range(3)})
v = [xdot[i]/dtau for i in range(3)]
hP = hX.subs(path)
vh2 = sum(hP[i, j]*v[i]*v[j] for i in range(3) for j in range(3))
gam = 1/sp.sqrt(1 - vh2/C**2)
p_low = [mu*gam*sum(hP[i, j]*v[j] for j in range(3)) for i in range(3)]
dp = [sp.diff(p_low[i], s_).subs(s_, 0) for i in range(3)]
# rate in the observer's own time, with the rulers' own comparison (Christoffel of h at the place)
dtau0 = dtau.subs(s_, 0)
v0 = [vi.subs(s_, 0) for vi in v]; gam0 = gam.subs(s_, 0); p0 = [pi_.subs(s_, 0) for pi_ in p_low]
Gh = [[[ (hdij(k, i, j) + hdij(k, j, i) - hdij(i, j, k))/2 for j in range(3)] for i in range(3)] for k in range(3)]  # Gamma^k_ij of h at the place (h = delta there)
Dp = [ (dp[i] - sum(Gh[k][i][j]*v0[j]*p0[k]*dtau0 for j in range(3) for k in range(3)))/dtau0 for i in range(3)]
H = mu*gam0*C**2
a_h = [C**2*fd[i]/f0 for i in range(3)]
curlw = [wd[2][1] - wd[1][2], wd[0][2] - wd[2][0], wd[1][0] - wd[0][1]]  # (curl w)_i = eps_ijk d_j w_k
Bv = [C**2*f0*cw for cw in curlw]
vxB = [v0[1]*Bv[2] - v0[2]*Bv[1], v0[2]*Bv[0] - v0[0]*Bv[2], v0[0]*Bv[1] - v0[1]*Bv[0]]
# The identity is tested at independent random rational values of every jet (f, grad f, w, grad w, grad h, the velocity, C, mu),
# evaluated to 60 digits: a nonzero algebraic expression vanishes at such points only by accident (the test of pa2 in Document 6).
import mpmath as _mp
_mp.mp.dps = 60
syms = [C, mu, f0] + list(fd) + list(w0) + [wd[i][j] for i in range(3) for j in range(3)] + \
       sorted({hdij(i, j, k) for i in range(3) for j in range(3) for k in range(3)}, key=str) + list(xd)
best = None
for sgn in (1, -1):
    exprs = [Dp[i] + (H/C**2)*a_h[i] - sgn*(H/C**2)*vxB[i] for i in range(3)]
    fn = sp.lambdify(syms, exprs, modules='mpmath')
    worst = 0
    rng = random.Random(2026)
    for trial in range(6):
        vals = [_mp.mpf(rng.randint(5, 9))] + [_mp.mpf(rng.randint(1, 9))/3] + [_mp.mpf(rng.randint(3, 9))/10]
        vals += [_mp.mpf(rng.randint(-9, 9))/17 for _ in range(len(syms) - 3 - 3)]
        vals += [_mp.mpf(rng.randint(-9, 9))/23 for _ in range(3)]  # grid velocity small against C f
        res = fn(*vals)
        worst = max(worst, max(abs(x) for x in res))
    say(f'    sign {sgn:+d}: largest residual over 6 random points = {_mp.nstr(worst, 5)}')
    if worst < _mp.mpf(10)**-40:
        best = sgn
check('d0 Dp/dtau = -(H/C^2) a + sigma (H/C^2) v x B, B = C^2 f curl w, at every tested point, for one sign sigma', best is not None)
say('    sigma =', best, ' (a = C^2 grad ln f; v and tau the platform observer\'s readings; rulers h with any first derivatives at the place)')

# (d1) the description's geometry depends on w only through curl w: w -> w + grad chi is the relabelling T -> T + chi(x)
chi = sp.Function('chi')(*X)
Tn = sp.Symbol('Tn')
dT_old = sp.Symbol('dTn') - sum(sp.diff(chi, X[i])*sp.Symbol(f'dx{i}') for i in range(3))  # T = Tn - chi
wsym = [sp.Function(f'w{i}')(*X) for i in range(3)]
form_old = dT_old - sum(wsym[i]*sp.Symbol(f'dx{i}') for i in range(3))
form_new = sp.Symbol('dTn') - sum((wsym[i] + sp.diff(chi, X[i]))*sp.Symbol(f'dx{i}') for i in range(3))
check('d1 dT - w.dx with T = T\' - chi(x) is dT\' - (w + grad chi).dx: the same geometry, w changed by an exact part', sp.simplify(form_old - form_new) == 0)

# ---------------------------------------------------------------------------------------------
# (e) The class the conservation laws leave once H-POT and H-BODIES are dropped (section 6): a pair entry of degree one
#     in each velocity, L = sum (G mu_p mu_k / (C^2 r)) [alpha v_p.v_k + beta (v_p.rhat)(v_k.rhat)].
#  (e0) (v.rhat) rhat / r = v / r - grad_x ((x - x').v / |x - x'|): the beta part differs from the alpha part by a gradient.
xs = sp.Matrix(X); xp_ = sp.Matrix(sp.symbols('y1:4', real=True)); vv = sp.Matrix(sp.symbols('q1:4', real=True))
rr = xs - xp_; R = sp.sqrt(dot(rr, rr))
lhs = dot(vv, rr)*rr/R**3
phi = dot(rr, vv)/R
rhs = vv/R - sp.Matrix([sp.diff(phi, X[i]) for i in range(3)])
check('e0 (v.rhat) rhat / r = v/r - grad((r.v)/r)', sp.simplify(lhs - rhs) == sp.zeros(3, 1))
#  (e1) exterior of a turning round shell: the integral over a sphere of radius s of (Om x x')/|x - x'| dA' = (4 pi s^4/3)(Om x x)/|x|^3, |x| > s.
#       Checked by the Legendre expansion: 1/|x - x'| = sum_l s^l/|x|^(l+1) P_l(cos); only l = 1 survives against x'.
th, ph = sp.symbols('theta phi', real=True)
sR, Xr = sp.symbols('s Xr', positive=True)
xprime = sR*sp.Matrix([sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th)])
xpt = sp.Matrix([0, 0, Xr])  # field point on the z axis (any direction by turning); Om a general vector
Om = sp.Matrix(sp.symbols('O1:4', real=True))
integrand_l1 = cross(Om, xprime)*(sR/Xr**2)*(dot(xprime, xpt)/(sR*Xr))
I1 = (integrand_l1*sR**2*sp.sin(th)).applyfunc(lambda z: sp.integrate(sp.integrate(z, (ph, 0, 2*sp.pi)), (th, 0, sp.pi)))
target = (4*sp.pi*sR**4/3)*cross(Om, xpt)/Xr**3
check('e1 the l = 1 term of a turning shell gives (4 pi s^4/3)(Om x x)/|x|^3', sp.simplify(I1 - target) == sp.zeros(3, 1))
ok_other = True
for l in (0, 2, 3):
    Pl = sp.legendre(l, dot(xprime, xpt)/(sR*Xr))
    Il = (cross(Om, xprime)*Pl*sR**2*sp.sin(th)).applyfunc(lambda z: sp.integrate(sp.integrate(sp.expand(z), (ph, 0, 2*sp.pi)), (th, 0, sp.pi)))
    ok_other = ok_other and sp.simplify(Il) == sp.zeros(3, 1)
check('e2 the terms l = 0, 2, 3 vanish (the exterior is exactly the l = 1 term, for every shell; l > 3 by the same orthogonality)', ok_other)
#      and J of the shell: sum mu x' x (Om x x') over the shell (surface density 1) = (8 pi s^4/3) Om, so the exterior is (J x x)/(2|x|^3)
Jsh = (cross(xprime, cross(Om, xprime))*sR**2*sp.sin(th)).applyfunc(lambda z: sp.integrate(sp.integrate(sp.expand(z), (ph, 0, 2*sp.pi)), (th, 0, sp.pi)))
check('e3 the shell\'s J = (8 pi s^4/3) Om, so sum mu v/|x - x\'| = (J x x)/(2|x|^3) outside it (and outside every round turning body, shell by shell)', sp.simplify(Jsh - (8*sp.pi*sR**4/3)*Om) == sp.zeros(3, 1))
#  (e4) curl of (J x x)/|x|^3 = [3 (J.xhat) xhat - J]/|x|^3 for x not 0.
Jv = sp.Matrix(sp.symbols('J1:4', real=True))
Avec = cross(Jv, xs)/(dot(xs, xs))**sp.Rational(3, 2)
curlA = sp.Matrix([sp.diff(Avec[2], X[1]) - sp.diff(Avec[1], X[2]), sp.diff(Avec[0], X[2]) - sp.diff(Avec[2], X[0]), sp.diff(Avec[1], X[0]) - sp.diff(Avec[0], X[1])])
rn = sp.sqrt(dot(xs, xs))
check('e4 curl[(J x x)/|x|^3] = [3 (J.xhat) xhat - J]/|x|^3', sp.simplify(curlA - (3*dot(Jv, xs)*xs/rn**2 - Jv)/rn**3) == sp.zeros(3, 1))
#  (e5) the Euler-Lagrange force of L_p = mu v.A(x) (A not changing in time) is mu v x curl A.
t = sp.Symbol('t')
xf = [sp.Function(f'X{i}')(t) for i in range(3)]
Af = [sp.Function(f'A{i}')(*xf) for i in range(3)]
Lp = sum(sp.diff(xf[i], t)*Af[i] for i in range(3))
EL = [sp.diff(Lp, xf[i]) - sp.diff(sp.diff(Lp, sp.diff(xf[i], t)), t) for i in range(3)]
Asym = [sp.Function(f'A{i}') for i in range(3)]
def dA(i, j):
    return sp.diff(Af[i], xf[j])
curl_f = [dA(2, 1) - dA(1, 2), dA(0, 2) - dA(2, 0), dA(1, 0) - dA(0, 1)]
vdot = [sp.diff(xf[i], t) for i in range(3)]
vxc = [vdot[1]*curl_f[2] - vdot[2]*curl_f[1], vdot[2]*curl_f[0] - vdot[0]*curl_f[2], vdot[0]*curl_f[1] - vdot[1]*curl_f[0]]
check('e5 the force from L = mu v.A(x) is mu v x curl A (A steady)', all(sp.simplify(EL[i] - vxc[i]) == 0 for i in range(3)))
#  (e6) a rigid rotor with sum mu rho rho = k 1 under force density mu v x B (B uniform over it): dS/dt = (1/2) S x B, the precession vector -B/2.
kk = sp.Symbol('k', positive=True)
omr = sp.Matrix(sp.symbols('om1:4', real=True)); Bc = sp.Matrix(sp.symbols('B1:4', real=True))
# sum over rho of rho x ((om x rho) x B) with second moments k delta: use the identity with symbolic sums through the moment tensor
Mmom = kk*sp.eye(3)
tau = sp.zeros(3, 1)
# rho x ((om x rho) x B) = (om x rho)(rho.B) - B (rho.(om x rho)) = (om x rho)(rho.B); sum = om x (M B)
tau = cross(omr, Mmom*Bc)
Sspin = 2*kk*omr  # sum mu rho x (om x rho) = (tr M) om - M om = 2 k om
check('e6 torque = (1/2) S x B: the axis precesses about -B/2', sp.simplify(tau - cross(Sspin, Bc)/2) == sp.zeros(3, 1))
#  (e7) the average over a bound Kepler path in a plane holding J: <[3 (J.xhat) xhat - J]/r^3> = J/(2 a^3 (1 - e^2)^(3/2)).
aa, ee = sp.symbols('a e', positive=True); nu, om_p = sp.symbols('nu omega_p', real=True)
pp = aa*(1 - ee**2)
rr_n = pp/(1 + ee*sp.cos(nu - om_p))
xhat = sp.Matrix([sp.cos(nu), 0, sp.sin(nu)])  # the plane x-z holds J = J3 z
Jz = sp.Matrix([0, 0, sp.Symbol('J3')])
# dt = r^2 dnu / hh, hh = sqrt(G M p); period = 2 pi a^2 sqrt(1-e^2)/hh: the average is (1/(2 pi a^2 sqrt(1-e^2))) int r^2 (..)/r^3 dnu
integrand = (3*dot(Jz, xhat)*xhat - Jz)/rr_n
avg = integrand.applyfunc(lambda z: sp.integrate(sp.expand(z), (nu, 0, 2*sp.pi)))/(2*sp.pi*aa**2*sp.sqrt(1 - ee**2))
check('e7 <[3 (J.xhat) xhat - J]/r^3> over a Kepler path in a plane holding J = J/(2 a^3 (1-e^2)^(3/2)), every argument of the nearest point',
      sp.simplify(avg - Jz/(2*aa**3*(1 - ee**2)**sp.Rational(3, 2))) == sp.zeros(3, 1))

say('')
say(f'SUMMARY: {sum(RESULTS)} of {len(RESULTS)} True')
here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, 'turning_body_general_output.txt'), 'w', encoding='utf-8').write('\n'.join(OUT) + '\n')
