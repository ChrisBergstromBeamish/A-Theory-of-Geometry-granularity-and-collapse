"""CHECK-SHIFT-OVERLAP: the checker's own recomputation (independent of the deriver's script).

Run as: python -I -B -X utf8 check_shift_overlap.py
Each line prints PASS or FAIL with its label and kind:
  EXACT  a symbolic identity or an exact rational computation (sympy);
  HP     high precision (mpmath, 50 digits), corroboration of a statement proved by hand;
  COR    corroboration in one coordinate or on one family, not load bearing (the general statement
         is proved by hand in the report; the line only illustrates it).
Nothing here is a worked example of the theory; no number below is a measured value.
"""
import sys
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
results = []


def report(label, kind, ok, note=""):
    results.append(bool(ok))
    print(f"{label} [{kind}] {'PASS' if ok else 'FAIL'} {note}")


I = sp.I
x, t, s, tau, xx = sp.symbols('x t s tau xx', real=True)
k, w = sp.symbols('k w', real=True)
L, T = sp.symbols('L T', positive=True)


def mean_over(expr, var, half):
    """The mean of expr over [-half, half], exactly, then the limit half -> oo."""
    integral = sp.integrate(sp.expand(expr), (var, -half, half))
    return sp.limit(sp.simplify(integral / (2 * half)), half, sp.oo)


# ---------------------------------------------------------------------------------------------
# K1 (EXACT). Part 1 in one chart: a plane wave e_K(y) = exp(i(<k,x> - w t)) under the chart's
# translate by X = (s, tau) is multiplied by one number exp(-i(<k,s> - w tau)) of modulus one,
# the same at every place, and the numbers compose as the steps add (three distance coordinates).
k1, k2, k3, s1, s2, s3, x1, x2, x3, s1b, s2b, s3b, taub = sp.symbols(
    'k1 k2 k3 s1 s2 s3 x1 x2 x3 s1b s2b s3b taub', real=True)


def ph(kv, wv, xv, tv):
    return sum(a * b for a, b in zip(kv, xv)) - wv * tv


Kv, Xv, Sv, Sbv = (k1, k2, k3), (x1, x2, x3), (s1, s2, s3), (s1b, s2b, s3b)
eK = sp.exp(I * ph(Kv, w, Xv, t))
eK_tr = sp.exp(I * ph(Kv, w, [a - b for a, b in zip(Xv, Sv)], t - tau))
lam = sp.simplify(eK_tr / eK)
ok_a = sp.simplify(lam - sp.exp(-I * ph(Kv, w, Sv, tau))) == 0
ok_b = all(sp.simplify(sp.diff(lam, v)) == 0 for v in (x1, x2, x3, t))
ok_c = sp.simplify(lam * sp.conjugate(lam)) == 1
lam_sum = sp.exp(-I * ph(Kv, w, [a + b for a, b in zip(Sv, Sbv)], tau + taub))
ok_d = sp.simplify(lam_sum - lam * sp.exp(-I * ph(Kv, w, Sbv, taub))) == 0
report("K1", "EXACT", ok_a and ok_b and ok_c and ok_d,
       "chart translate of a plane wave: one unit number, place-independent, a character of the step")

# K2 (EXACT). M1's hypothesis "bounded" is load bearing: e(y) = exp(y) on the reals satisfies
# e(y + X) = exp(X) e(y) for every y and X, with |exp(X)| != 1 for X != 0.
Xs = sp.symbols('X', real=True)
e_unb = sp.exp(xx)
ok2 = sp.simplify(e_unb.subs(xx, xx + Xs) - sp.exp(Xs) * e_unb) == 0 and sp.exp(1) != 1
report("K2", "EXACT", ok2, "without boundedness a mode of the shifts need not have a unit number (e^y, e^X)")

# K3 (EXACT). Off SR with one factor G for the clocks (A3.2 at a fixed action) and one factor R
# for the rulers: the copy that keeps every local reading carries e_K to exp(i(k x / R - G w t))
# up to a constant; its ratio to e_K depends on t unless G w = w, and on x unless k / R = k.
G, R = sp.symbols('G R', positive=True)
copy = sp.exp(I * (k * (x - s) / R - G * w * (t - tau)))
e1 = sp.exp(I * (k * x - w * t))
rat = sp.simplify(copy / e1)
dlog_t = sp.simplify(sp.diff(rat, t) / rat)
dlog_x = sp.simplify(sp.diff(rat, x) / rat)
ok3a = sp.simplify(dlog_t + I * (G - 1) * w) == 0
ok3b = sp.simplify(dlog_x - I * k * (1 / R - 1)) == 0
# a mode with w = 0 and k = 0 is the same under every G and R: the converse of M2 needs a mode of
# positive frequency (E > 0) at the places, or a nonzero wave vector for the rulers.
ok3c = sp.simplify(copy.subs({w: 0, k: 0}) - e1.subs({w: 0, k: 0})) == 0
report("K3", "EXACT", ok3a and ok3b and ok3c,
       "off SR: d/dt log = -i(G-1)w, d/dx log = ik(1/R-1); the w = 0, k = 0 mode is unchanged by any G, R")

# K4 (COR). Off SR with ONE factor G != 1 over the places: a copy map that keeps the action
# carries the share law of the frequencies to its image under w -> G w. A law invariant under it
# would give equal share to every interval (G^n a, G^(n+1) a]; among the power densities c w^alpha
# only alpha = -1 is invariant, and its total share diverges. (The general proof is by hand.)
alpha, c0, a0 = sp.symbols('alpha c0 a0', positive=True)
Gs = sp.symbols('Gs', positive=True)
wv = sp.symbols('wv', positive=True)
dens = c0 * wv**sp.Symbol('al', real=True)
al = sp.Symbol('al', real=True)
push = sp.simplify(dens.subs(wv, wv / Gs) / Gs)
sol = sp.solve(sp.Eq(sp.log(push / dens).expand(force=True).simplify(), 0), al)
ok4a = sol == [-1]
ok4b = sp.integrate(1 / wv, (wv, 1, sp.oo)) == sp.oo
report("K4", "COR", ok4a and ok4b,
       "scale-invariant power density only c/w; its total share diverges (no finite law on w > 0)")

# K5 (EXACT). SR is "the readings at y + X are those at y". A clock rate f(x, t) = F(x - v t)
# (an arrangement moving at v in the chart) keeps SR across X = (v tau, tau) at every place, while
# it differs between (x, t) and (x + v tau, t) and between (x, t) and (x, t + tau).
# Here F = exp(-a u): the clock step C^2 f' = f w with one acceleration -a C^2 along x.
a_, v_ = sp.symbols('a v', positive=True)
fmov = sp.exp(-a_ * (x - v_ * t))
same_step = sp.simplify(fmov.subs({x: x + v_ * tau, t: t + tau}, simultaneous=True) - fmov) == 0
ratio_space = sp.simplify(fmov.subs(x, x + v_ * tau) / fmov)
ratio_time = sp.simplify(fmov.subs(t, t + tau) / fmov)
ok5 = same_step and sp.simplify(ratio_space - sp.exp(-a_ * v_ * tau)) == 0 \
    and sp.simplify(ratio_time - sp.exp(a_ * v_ * tau)) == 0
report("K5", "EXACT", ok5,
       "moving arrangement: SR holds across (v tau, tau); the clock rate differs at one moment (ratio e^{-a v tau}) and over time at a place (e^{a v tau})")

# K6 (EXACT). The frame of the step. A still arrangement F(x) of the arrangement's own chart; a
# particle moving at v relative to it; the change of readings at a place (L) with kappa = 1/C^2
# maps the particle frame's pure-time step (0, tau') to (gamma v tau', gamma tau') in the
# arrangement's chart: a step with a space part, across which F changes unless F(x + gamma v tau')
# = F(x) at every place the wave covers.
C, vv, taup = sp.symbols('C vv taup', positive=True)
gam = 1 / sp.sqrt(1 - vv**2 / C**2)
dx_arr = gam * (0 + vv * taup)
dt_arr = gam * (taup + vv * 0 / C**2)
ok6 = sp.simplify(dx_arr - gam * vv * taup) == 0 and sp.simplify(dx_arr) != 0
Fst = sp.exp(-a_ * x)  # one still profile with a nonzero acceleration
ok6b = sp.simplify(Fst.subs(x, x + dx_arr) / Fst - sp.exp(-a_ * gam * vv * taup)) == 0
report("K6", "EXACT", ok6 and ok6b,
       "the particle frame's pure-time step is (gamma v tau, gamma tau) in the arrangement's chart: SR there needs F(x + gamma v tau) = F(x)")

# K7 (EXACT). The literal cross term: |A + e^{i phi} B|^2 = |A|^2 + |B|^2 + 2 Re(e^{i phi} conj(A) B);
# and Re(e^{i phi} z) = 0 at phi = 0 and phi = pi/2 forces z = 0.
Ar, Ai, Br, Bi, phi = sp.symbols('Ar Ai Br Bi phi', real=True)
A_, B_ = Ar + I * Ai, Br + I * Bi
lhs = sp.expand((A_ + sp.exp(I * phi) * B_) * sp.conjugate(A_ + sp.exp(I * phi) * B_))
rhs = sp.expand(A_ * sp.conjugate(A_) + B_ * sp.conjugate(B_)
                + 2 * sp.re(sp.expand(sp.exp(I * phi) * sp.conjugate(A_) * B_)))
ok7a = sp.simplify((lhs - rhs).rewrite(sp.cos)) == 0
zr, zi = sp.symbols('zr zi', real=True)
re0 = sp.re(sp.expand(1 * (zr + I * zi)))
re90 = sp.re(sp.expand(sp.exp(I * sp.pi / 2) * (zr + I * zi)))
ok7b = sp.solve([re0, re90], [zr, zi], dict=True) == [{zr: 0, zi: 0}]
report("K7", "EXACT", ok7a and ok7b, "the cross term; no cross term at every relative phase <=> the pairing is zero")

# K8 (EXACT + COR). Pointwise against integrated. (a) Equal shares on k and -k at the step
# s = pi/(2k): the product conj(psi(x)) psi(x - s) = sin(2 k x) is not zero at x = pi/(4k); its
# mean over every symmetric window is zero. (b) COR, one coordinate: a wave that is zero outside
# [-Rb, Rb] has a pointwise product with its copy that is zero for every step |s| > 2 Rb: on a
# region of bounded extent the pointwise reading leaves the steps that carry the region off
# itself, and registry 2.6 is then met (the general fact: U bounded, |X| > diam U gives
# U and U + X disjoint).
kq = sp.symbols('kq', positive=True)
psi = lambda u: sp.sqrt(2) * sp.cos(kq * u)
sz = sp.pi / (2 * kq)
prod = sp.simplify(psi(xx) * psi(xx - sz))
ok8a = sp.simplify(prod - sp.sin(2 * kq * xx)) == 0 and sp.simplify(prod.subs(xx, sp.pi / (4 * kq))) == 1
ok8b = sp.simplify(sp.integrate(prod, (xx, -L, L))) == 0
Rb = sp.symbols('Rb', positive=True)
sb = sp.symbols('sb', positive=True)
# support of psi(x) is [-Rb, Rb], support of psi(x - s) is [s - Rb, s + Rb]; the overlap of the
# supports has length max(0, 2 Rb - s): zero exactly when s >= 2 Rb.
ovl = sp.Max(0, sp.Min(Rb, sb + Rb) - sp.Max(-Rb, sb - Rb))
ok8c = sp.simplify(ovl.subs(sb, 3 * Rb)) == 0 and sp.simplify(ovl.subs(sb, Rb)) == Rb
report("K8", "EXACT+COR", ok8a and ok8b and ok8c,
       "integrated cross term zero where the pointwise one is not; a bounded region leaves steps to the pointwise reading")

# K9 (EXACT). Theorem O1 both ways, on Gram matrices G (the pairing of modes) with exact entries.
# overlap(b) = sum_{j,j'} conj(b_j) b_j' lam_j' G_{j j'}; pairing(b) = sum_j |b_j|^2 lam_j G_{jj}.
def overlap(Gm, b, lm):
    n = Gm.shape[0]
    return sp.expand(sum(sp.conjugate(b[j]) * b[jp] * lm[jp] * Gm[j, jp] for j in range(n) for jp in range(n)))


def pairing(Gm, b, lm):
    n = Gm.shape[0]
    return sp.expand(sum(sp.conjugate(b[j]) * b[j] * lm[j] * Gm[j, j] for j in range(n)))


lms = sp.symbols('l0 l1 l2')
# (i) <= : diagonal Gram (pairing zero), random exact Gaussian-rational b: equality for symbolic lam
random.seed(20261206)
ok9i = True
Gd = sp.diag(sp.Rational(3, 2), 1, sp.Rational(7, 5))
for _ in range(20):
    b = [sp.Rational(random.randint(-9, 9), random.randint(1, 9)) + I * sp.Rational(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3)]
    if sp.simplify(overlap(Gd, b, lms) - pairing(Gd, b, lms)) != 0:
        ok9i = False
# (ii) => : a nonzero pairing g between modes 0 and 1; the differences at b = (1, 1, 0) and
# b = (1, i, 0) give (D11 - i D1i)/2 = lam_1 g, so equality for every b forces g = 0.
g = sp.Rational(1, 3) + I * sp.Rational(1, 7)
Gg = sp.Matrix([[1, g, 0], [sp.conjugate(g), 1, 0], [0, 0, 1]])
D11 = overlap(Gg, [1, 1, 0], lms) - pairing(Gg, [1, 1, 0], lms)
D1i = overlap(Gg, [1, I, 0], lms) - pairing(Gg, [1, I, 0], lms)
ok9ii = sp.simplify(sp.expand((D11 - I * D1i) / 2) - lms[1] * g) == 0
# (iii) ONE packet can have equality at every lam while two distinct modes do not pair to zero:
# Gram with off-diagonal entries -/+ a i (a = 1/10), Hermitian and positive definite; b = (1, 1, 1).
aa = sp.Rational(1, 10)
Gx = sp.Matrix([[1, -aa * I, aa * I], [aa * I, 1, -aa * I], [-aa * I, aa * I, 1]])
herm = sp.simplify(Gx - Gx.H) == sp.zeros(3, 3)
eigs = [sp.nsimplify(ev) for ev in Gx.eigenvals().keys()]
posdef = all(sp.N(ev, 60) > 0 for ev in eigs)
eq_one = sp.simplify(overlap(Gx, [1, 1, 1], lms) - pairing(Gx, [1, 1, 1], lms)) == 0
neq_other = sp.simplify(overlap(Gx, [1, 0, 1], lms) - pairing(Gx, [1, 0, 1], lms)) != 0
report("K9", "EXACT", ok9i and ok9ii and herm and posdef and eq_one and neq_other,
       f"O1: <= per packet; => needs every packet; one packet b=(1,1,1) equal at every lam with pairing a i != 0 (Gram eigenvalues {sorted(eigs, key=lambda e: sp.N(e))})")

# K10 (EXACT). One wave vector, two frequencies (w1 != w2): the overlap at one moment, per unit
# volume, differs from the mode pairing by a term that changes with the moment; its mean over
# time is zero.
b1, b2 = sp.symbols('b1 b2')
w1, w2 = sp.symbols('w1 w2', real=True)
psi_t = b1 * sp.exp(I * (k * x - w1 * t)) + b2 * sp.exp(I * (k * x - w2 * t))
copy_t = b1 * sp.exp(I * (k * (x - s) - w1 * (t - tau))) + b2 * sp.exp(I * (k * (x - s) - w2 * (t - tau)))
dens_ = sp.expand(sp.conjugate(psi_t) * copy_t)
# the x-dependence cancels pointwise (one wave vector), so the mean over x is the density itself
ok10a = sp.simplify(sp.diff(dens_, x)) == 0
pair_ = sp.expand(sp.conjugate(b1) * b1 * sp.exp(I * (w1 * tau - k * s)) + sp.conjugate(b2) * b2 * sp.exp(I * (w2 * tau - k * s)))
cross_ = sp.simplify(dens_ - pair_)
dcross = sp.simplify(sp.diff(cross_, t).subs({t: 0, tau: 0, s: 0, b1: 1, b2: I}))
ok10b = sp.simplify(dcross + 2 * (w1 - w2)) == 0
dw_ = sp.symbols('dw_', positive=True)
ok10c = mean_over(sp.exp(I * dw_ * t), t, T) == 0
report("K10", "EXACT", ok10a and ok10b and ok10c,
       "EVOL's need at one moment: the cross term moves with t (derivative -2(w1-w2) at b=(1,i)); its time mean is 0")

# K11 (EXACT). The unequal two-mode packet against the copy of 4.4 off SR (one clock factor G,
# wave vectors kept): shares p1 = 2/3, p2 = 1/3 on distinct wave vectors k1 != k2.
# (a) at one moment, per unit volume: the overlap is p1 e^{i a1(t)} + p2 e^{i a2(t)}, of modulus
#     at least p1 - p2 = 1/3 at every moment: the instance's conclusion survives;
# (b) with the mean over time as well (M3,1 reading): the overlap is 0 for G != 1: the instance
#     fails, so on that reading it rests on SR (the narrowing holds);
# (c) with the rulers changed (k -> k/R, R != 1, k/R not in {k1, k2}): at one moment the overlap
#     per unit volume is 0: the instance fails.
ka, kb = sp.symbols('ka kb', positive=True)
p1, p2 = sp.Rational(2, 3), sp.Rational(1, 3)
wa, wb = sp.symbols('wa wb', positive=True)
Gc = sp.Rational(3, 2)
psi2 = sp.sqrt(p1) * sp.exp(I * (ka * x - wa * t)) + sp.sqrt(p2) * sp.exp(I * (kb * x - wb * t))


def copy2(Gf, Rf):
    return (sp.sqrt(p1) * sp.exp(I * (ka * (x - s) / Rf - Gf * wa * (t - tau)))
            + sp.sqrt(p2) * sp.exp(I * (kb * (x - s) / Rf - Gf * wb * (t - tau))))


# distinct wave vectors: take kb = 2 ka (exact) so that the mean over x pairs j with j only
dens_a = sp.expand(sp.conjugate(psi2) * copy2(Gc, 1)).subs(kb, 2 * ka)
terms = sp.Add.make_args(dens_a)
mean_x = 0
for term in terms:
    # each term is c * exp(i (m ka x + ...)); keep it when its x-frequency is zero
    if sp.simplify(sp.diff(term, x)) == 0:
        mean_x += term
mean_x = sp.simplify(mean_x)
expected = p1 * sp.exp(I * (-ka * s + (1 - Gc) * wa * t + Gc * wa * tau)) * 1 \
    + p2 * sp.exp(I * (-2 * ka * s + (1 - Gc) * wb * t + Gc * wb * tau))
# the overlap per unit volume at one moment, from the terms whose x-dependence cancels
ok11a_form = sp.simplify(sp.expand(mean_x - sp.expand(expected))) == 0
# its modulus is at least p1 - p2 at every moment (triangle inequality on two unit numbers)
ok11a = ok11a_form and (p1 - p2) > 0
# (b) mean over t of each surviving term: frequencies (1 - G) wa and (1 - G) wb, both nonzero
ok11b = all(mean_over(sp.exp(I * (1 - Gc) * ww * t), t, T) == 0 for ww in (wa, wb))
# (c) rulers changed by R = 5/4: the copy's wave vectors 4/5 ka, 8/5 ka are not ka, 2 ka: no term
# of conj(psi2) * copy has zero x-frequency
Rc = sp.Rational(5, 4)
dens_c = sp.expand(sp.conjugate(psi2) * copy2(1, Rc)).subs(kb, 2 * ka)
ok11c = all(sp.simplify(sp.diff(term, x)) != 0 for term in sp.Add.make_args(dens_c))
report("K11", "EXACT/COR", ok11a and ok11b and ok11c,
       "unequal pair off SR: at one moment |overlap| >= 1/3 (survives); time mean 0 (fails); rulers changed: 0 (fails)")

# K12 (EXACT, one coordinate, COR as an illustration of the general Plancherel statement):
# int conj(psi(x)) psi(x - s) dx = (1/2pi) int |psihat(q)|^2 e^{-i q s} dq for a packet of two
# Gaussians with exact centres 1 and -2 and coefficients 1 and 1/2, computed in closed form on both
# sides (no quadrature).
q = sp.symbols('q', real=True)
c1_, c2_ = 1, -2
psiG = sp.exp(-xx**2 / 2) * (sp.exp(I * c1_ * xx) + sp.Rational(1, 2) * sp.exp(I * c2_ * xx))
lhs12 = sp.integrate(sp.expand(sp.conjugate(psiG) * psiG.subs(xx, xx - s)), (xx, -sp.oo, sp.oo))
psihat = sp.sqrt(2 * sp.pi) * (sp.exp(-(q - c1_)**2 / 2) + sp.Rational(1, 2) * sp.exp(-(q - c2_)**2 / 2))
rhs12 = sp.integrate(sp.expand(psihat**2 * sp.exp(-I * q * s)), (q, -sp.oo, sp.oo)) / (2 * sp.pi)
ok12 = sp.simplify(sp.expand(lhs12 - rhs12)) == 0
report("K12", "EXACT/COR", ok12, "translate overlap = mode pairing of |psihat|^2 in closed form (Plancherel)")

# K13 (EXACT). The boundary of SR is not the curvature on M3,1. Scalar curvature of
# -F(x) dt^2 + F(x)^e dx^2 (+ dy^2 + dz^2), e = -1 or +1, by direct computation:
# (a) F = 1 + b x with e = -1, and F = exp(2 c x) with e = +1, give curvature 0 while F changes
#     along x (the clock rate is not the same at x and x + s: SR fails for space steps);
# (b) F = 1 - 2 m / x with e = -1 gives nonzero curvature while F does not depend on t (every
#     pure-time step keeps SR).
def ricci_scalar(gmat, coords):
    n = len(coords)
    ginv = gmat.inv()
    Gam = [[[sp.simplify(sum(ginv[i, l] * (sp.diff(gmat[l, j], coords[kk]) + sp.diff(gmat[l, kk], coords[j])
                                              - sp.diff(gmat[j, kk], coords[l])) for l in range(n)) / 2)
             for kk in range(n)] for j in range(n)] for i in range(n)]
    Ric = sp.zeros(n, n)
    for j in range(n):
        for kk in range(n):
            val = 0
            for i in range(n):
                val += sp.diff(Gam[i][j][kk], coords[i]) - sp.diff(Gam[i][j][i], coords[kk])
                for l in range(n):
                    val += Gam[i][i][l] * Gam[l][j][kk] - Gam[i][kk][l] * Gam[l][j][i]
            Ric[j, kk] = sp.simplify(val)
    return sp.simplify(sum(ginv[i, j] * Ric[i, j] for i in range(n) for j in range(n)))


bb, cc, mm = sp.symbols('bb cc mm', positive=True)
yv, zv = sp.symbols('yv zv', real=True)
crd = [t, x, yv, zv]
F1 = 1 + bb * x
g1 = sp.diag(-F1, 1 / F1, 1, 1)
F2 = sp.exp(2 * cc * x)
g2 = sp.diag(-F2, F2, 1, 1)
F3 = 1 - 2 * mm / x
g3 = sp.diag(-F3, 1 / F3, 1, 1)
R1, R2, R3 = ricci_scalar(g1, crd), ricci_scalar(g2, crd), ricci_scalar(g3, crd)
ok13 = R1 == 0 and R2 == 0 and sp.simplify(R3) != 0 and sp.diff(F1, x) != 0 and sp.diff(F2, x) != 0 \
    and sp.diff(F3, t) == 0
report("K13", "EXACT", ok13,
       f"zero curvature with a changing clock rate (R = {R1}, {R2}); nonzero curvature (R = {sp.simplify(R3)}) with every pure-time step keeping SR")

# K13b (EXACT, general F). For every F(x) > 0: the form -F dt^2 + dx^2/F has scalar curvature
# -F''; the form -F dt^2 + F dx^2 has -(ln F)''/F. So the whole class F linear (first form) and
# F exponential (second form) has zero curvature on M3,1 while the clock rate changes along x.
Ff = sp.Function('F', positive=True)(x)
Rg1 = ricci_scalar(sp.diag(-Ff, 1 / Ff, 1, 1), crd)
Rg2 = ricci_scalar(sp.diag(-Ff, Ff, 1, 1), crd)
ok13b = sp.simplify(Rg1 + sp.diff(Ff, x, 2)) == 0 and \
    sp.simplify(Rg2 + sp.diff(sp.log(Ff), x, 2) / Ff) == 0
report("K13b", "EXACT", ok13b, "general F: R = -F'' (first form), R = -(ln F)''/F (second form)")

# K14 (HP, 50 digits). C-still's Part 2: a group of maps that keeps the inner product (U = exp(-iH tau),
# H Hermitian, 6 x 6, random) gives <psi, U psi> = sum_j p_j exp(-i w_j tau) over its frequencies,
# with p_j the shares on its modes (modes of distinct frequency have pairing zero).
random.seed(1206)
n = 6
Hm = mp.matrix(n, n)
for i in range(n):
    for j in range(i, n):
        if i == j:
            Hm[i, j] = mp.mpf(random.uniform(-3, 3))
        else:
            val = mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))
            Hm[i, j] = val
            Hm[j, i] = mp.conj(val)
evals, evecs = mp.eighe(Hm)
psi_v = mp.matrix([mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(n)])
nrm = mp.sqrt(sum(abs(psi_v[i])**2 for i in range(n)))
psi_v = psi_v / nrm
ok14 = True
for tv in (mp.mpf('0.37'), mp.mpf('1.9'), mp.mpf('-4.2')):
    Um = evecs * mp.diag([mp.expj(-evals[i] * tv) for i in range(n)]) * evecs.H
    lhs14 = sum(mp.conj(psi_v[i]) * (Um * psi_v)[i] for i in range(n))
    shares = [abs(sum(mp.conj(evecs[i, j]) * psi_v[i] for i in range(n)))**2 for j in range(n)]
    rhs14 = sum(shares[j] * mp.expj(-evals[j] * tv) for j in range(n))
    if abs(lhs14 - rhs14) > mp.mpf('1e-40'):
        ok14 = False
report("K14", "HP", ok14, "pure-time overlap = sum p_j e^{-i w_j tau} for a group that keeps the comparison (three tau)")

# K15 (EXACT). On HW-1 (a wave turns at one own frequency w0 on each place's own clock, UNTRACED on
# file), the pure-time pairing at one moment is sum over places of share * exp(i w0 f(z) tau):
# with two clock rates f1 != f2 carrying shares qq and 1 - qq (0 < qq < 1), at
# tau = pi / (w0 (f2 - f1)) its modulus is |2 qq - 1| < 1: one common chart frequency needs one
# clock rate over the places the wave covers. (The general fact: a share law whose pairing has
# modulus one at every tau is concentrated at one frequency.)
w0, f1_, df_, qq = sp.symbols('w0 f1 df qq', positive=True)
f2_ = f1_ + df_  # f2 != f1: df > 0
tau_star = sp.pi / (w0 * df_)
A15 = qq * sp.exp(I * w0 * f1_ * tau_star) + (1 - qq) * sp.exp(I * w0 * f2_ * tau_star)
A15s = sp.simplify(sp.expand(A15 * sp.exp(-I * w0 * f1_ * tau_star)))
ok15 = sp.simplify(A15s - (2 * qq - 1)) == 0
report("K15", "EXACT", ok15, "two clock rates under one own frequency: pairing modulus |2q - 1| < 1 at tau*")

# K16 (EXACT). Corollary M3's step: f constant along the ray and f -> 1 along it give f = 1;
# with f = exp(-W/C^2), f = 1 exactly when W = 0 (C^2 > 0).
Wsym, C2 = sp.symbols('W C2', real=True)
ok16 = sp.solve(sp.Eq(sp.exp(-Wsym / 4), 1), Wsym) == [0]
report("K16", "EXACT", ok16, "exp(-W/C^2) = 1 exactly when W = 0 (checked at C^2 = 4; the solution set does not depend on C^2 > 0)")

print(f"{sum(results)} PASS of {len(results)}")
sys.exit(0 if all(results) else 1)
