"""CHECK-DERIVE-UNITS-A2: the checker's own recomputation (independent of a2_checks.py).

Run: python -I -B -X utf8 check_units_a2.py
Exact algebra with sympy (generic functions of three distance coordinates where a gradient is
used); path integrals with mpmath at 60 digits, with derivatives taken exactly by sympy and
evaluated by mpmath (no numerical differentiation); exact rationals for the cycles.
The test functions are tests of identities, not examples: they carry no claim.
Written 6 December 2026 by the checker.
"""
import random
from fractions import Fraction as Fr

import mpmath as mp
import sympy as sp

mp.mp.dps = 60
TOL = mp.mpf(10) ** -50
results = []


def check(name, ok, note=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + (("  [" + note + "]") if note else ""))


C = sp.symbols('C', positive=True)
X, Y, Z = sp.symbols('x y z', real=True)
P3 = (X, Y, Z)


def grad(expr):
    return [sp.diff(expr, v) for v in P3]


# ---------------------------------------------------------------- K1 the action unit
f, E, dt, kap, dlt, s_ = sp.symbols('f E Delta_tau kappa delta s', positive=True)
check("K1a forward: (f E)(dtau/f) = E dtau", sp.simplify((f * E) * (dt / f) - E * dt) == 0)
# converse with ONE nonzero action (Planck's, s): kappa s/f = s  <=>  kappa = f
check("K1b converse with one action s != 0: kappa*s*(1/f) = s has the one solution kappa = f",
      sp.solve(sp.Eq(kap * s_ / f, s_), kap) == [f])
# RATE is needed: with the duration factor delta free, every action is kept exactly when
# kappa*delta = 1, so kappa = 2f with delta = 1/(2f) keeps every action and kappa != f
k2, d2 = 2 * f, 1 / (2 * f)
check("K1c without RATE the converse fails: kappa = 2f, delta = 1/(2f) keeps every action",
      sp.simplify((k2 * E) * (d2 * dt) - E * dt) == 0 and sp.simplify(k2 - f) != 0)
# observer in motion: energies of bodies at rest with the platform read gamma times; its own
# durations are gamma/f of A's time; action kept exactly when its energy factor is f/gamma
g = sp.symbols('gamma', positive=True)
check("K1d in motion: (kappa gamma E)(dtau gamma/f) = gamma E dtau ... kept exactly when kappa = f/gamma",
      sp.solve(sp.Eq(kap * (g * E) * (dt * g / f), (g * E) * dt), kap) == [f / g])

# ---------------------------------------------------------------- K2 the balance of each make
F = sp.Function('F', positive=True)(*P3)
M1 = sp.Function('M1', positive=True)(*P3)
M2 = sp.Function('M2', positive=True)(*P3)
w1 = [C ** 2 * gi for gi in grad(sp.log(F * M1))]   # the work reading the balance fixes
w2 = [C ** 2 * gi for gi in grad(sp.log(F * M2))]
check("K2a the balance C^2 grad(f mu_k) = f mu_k w_k holds componentwise with these readings",
      all(sp.simplify(C ** 2 * gi - F * M1 * wi) == 0 for gi, wi in zip(grad(F * M1), w1)))
check("K2b converse: any w with C^2 grad(f mu) = f mu w is C^2 grad ln(f mu) (solve per component)",
      all(sp.simplify(sp.solve(sp.Eq(C ** 2 * gi, F * M1 * sp.Symbol('w')), sp.Symbol('w'))[0]
                      - wi) == 0 for gi, wi in zip(grad(F * M1), w1)))
check("K2c grad ln(mu1/mu2) = (w1 - w2)/C^2 componentwise, every place, three coordinates",
      all(sp.simplify(gi - (a - b) / C ** 2) == 0
          for gi, a, b in zip(grad(sp.log(M1 / M2)), w1, w2)))
M0 = sp.symbols('mu_0', positive=True)
winst = [C ** 2 * gi for gi in grad(sp.log(F * M0))]
R = sp.Function('R', positive=True)(*P3)
wk = [C ** 2 * gi for gi in grad(sp.log(F * M0 * R))]
check("K2d w_k = w_inst + C^2 grad ln rho_k with rho_k = mu_k/mu_inst",
      all(sp.simplify(a - b - C ** 2 * gr) == 0 for a, b, gr in zip(wk, winst, grad(sp.log(R)))))
check("K2e each f mu_k w_k is a gradient (curl zero), three components",
      all(sp.simplify(sp.diff(F * M1 * w1[j], P3[i]) - sp.diff(F * M1 * w1[i], P3[j])) == 0
          for i, j in [(0, 1), (0, 2), (1, 2)]))

# numerical: two different paths with the same ends, a closed loop, a chain of N links
fx = sp.exp(-(X ** 2 + Y ** 2) / 5) * (3 + sp.sin(X * Y)) / 4
m1x = 1 + X ** 2 / 3 + sp.cos(2 * Y) / 5
m2x = sp.exp(sp.sin(X - Y) / 3) * (2 + sp.cos(X) / 4)
Cn = sp.Rational(7, 3)
wd = [Cn ** 2 * (sp.diff(sp.log(fx * m1x), v) - sp.diff(sp.log(fx * m2x), v)) for v in (X, Y)]
wd_f = [sp.lambdify((X, Y), e, 'mpmath') for e in wd]
rho = sp.lambdify((X, Y), m1x / m2x, 'mpmath')


def line_int(path, dpath, a, b):
    def integrand(t):
        px, py = path(t)
        vx, vy = dpath(t)
        return (wd_f[0](px, py) * vx + wd_f[1](px, py) * vy) / mp.mpf(Cn) ** 2
    return mp.quad(integrand, [a, b])


Pp = (mp.mpf('-0.8'), mp.mpf('0.3'))
Qp = (mp.mpf('1.1'), mp.mpf('-0.6'))
path1 = lambda t: (Pp[0] + (Qp[0] - Pp[0]) * t, Pp[1] + (Qp[1] - Pp[1]) * t)
dpath1 = lambda t: (Qp[0] - Pp[0], Qp[1] - Pp[1])
path2 = lambda t: (Pp[0] + (Qp[0] - Pp[0]) * t + mp.sin(mp.pi * t) * mp.mpf('0.7'),
                   Pp[1] + (Qp[1] - Pp[1]) * t + mp.sin(2 * mp.pi * t) * mp.mpf('0.4'))
dpath2 = lambda t: (Qp[0] - Pp[0] + mp.pi * mp.cos(mp.pi * t) * mp.mpf('0.7'),
                    Qp[1] - Pp[1] + 2 * mp.pi * mp.cos(2 * mp.pi * t) * mp.mpf('0.4'))
I1 = line_int(path1, dpath1, 0, 1)
I2 = line_int(path2, dpath2, 0, 1)
L = mp.log(rho(*Qp) / rho(*Pp))
check("K2f ln(rho(Q)/rho(P)) = integral of (w1 - w2).dr/C^2 along a straight path (60 digits)",
      abs(I1 - L) < TOL, mp.nstr(abs(I1 - L), 3))
check("K2g the same along a curved path with the same ends (path independence)",
      abs(I2 - L) < TOL, mp.nstr(abs(I2 - L), 3))
loop = lambda t: (mp.cos(2 * mp.pi * t) * mp.mpf('0.9') + mp.mpf('0.2'),
                  mp.sin(2 * mp.pi * t) * mp.mpf('0.6'))
dloop = lambda t: (-2 * mp.pi * mp.sin(2 * mp.pi * t) * mp.mpf('0.9'),
                   2 * mp.pi * mp.cos(2 * mp.pi * t) * mp.mpf('0.6'))
check("K2h zero around a closed loop", abs(line_int(loop, dloop, 0, 1)) < TOL)
random.seed(20261206)
pts = [(mp.mpf(random.uniform(-1, 1)), mp.mpf(random.uniform(-1, 1))) for _ in range(9)]
tot = mp.mpf(0)
for a, b in zip(pts[:-1], pts[1:]):
    tot += line_int(lambda t, a=a, b=b: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t),
                    lambda t, a=a, b=b: (b[0] - a[0], b[1] - a[1]), 0, 1)
check("K2i chain of 8 links: the link integrals add to ln of the end ratio (product of link ratios)",
      abs(tot - mp.log(rho(*pts[-1]) / rho(*pts[0]))) < TOL)

# ---------------------------------------------------------------- K3 the general counterexample
W2 = [sp.Function('W2_%d' % i)(*P3) for i in range(3)]
# the hypothesis: make k' meets its balance, C^2 grad(F M2) = F M2 W2; build k = R*M2
bal_k = [C ** 2 * gi for gi in grad(F * R * M2)]
claimed = [F * R * M2 * (W2[i] + C ** 2 * sp.diff(sp.log(R), P3[i])) for i in range(3)]
subs = {sp.Derivative(F * M2, v): None for v in P3}
ok = True
for i in range(3):
    # expand the left side by the product rule and replace C^2 d(F M2) by F M2 W2
    lhs = C ** 2 * (sp.diff(R, P3[i]) * F * M2) + R * (F * M2 * W2[i])
    ok = ok and sp.simplify(lhs - claimed[i]) == 0
    ok = ok and sp.simplify(sp.expand(bal_k[i] - C ** 2 * sp.diff(R, P3[i]) * F * M2
                                      - R * C ** 2 * sp.diff(F * M2, P3[i]))) == 0
check("K3a every rho > 0 (three coordinates): the probe rho*mu' meets the balance with w' + C^2 grad ln rho",
      ok)
nn, om = sp.symbols('n omega', positive=True)
Rv = sp.symbols('rho', positive=True)
check("K3b the standing-wave axiom is untouched: E and omega both times rho keep J = E/omega = n s",
      sp.simplify((Rv * nn * s_ * om) / (Rv * om) - nn * s_) == 0)
# A3.4 (momentum): a total amount that depends on the places only through differences is unchanged
# by a common displacement, so the forces on the probe and on the arrangement add to zero
xp, yp = sp.symbols('x_p y_a', real=True)
G = sp.Function('G')
Etot = G(xp - yp)
check("K3c momentum: with rho read relative to the arrangement, -dE/dx_probe - dE/dy_arr = 0",
      sp.simplify(sp.diff(Etot, xp) + sp.diff(Etot, yp)) == 0)


# A closed tour through N places with conversions between makes at the places, exact rationals:
# A's-units energy of the body plus the work delivered to the holders is the same at every step
def tour(Np, Nmakes, seed):
    rnd = random.Random(seed)
    fpl = [Fr(rnd.randint(1, 97), 100) for _ in range(Np)]
    rh = [[Fr(rnd.randint(1, 50), rnd.randint(1, 50)) for _ in range(Np)] for _ in range(Nmakes)]
    order = list(range(Np)) + [0]
    make = rnd.randrange(Nmakes)
    E = Fr(rnd.randint(1, 1000), 7)          # local energy read at the first place
    E0 = E
    total_A = fpl[0] * E                     # A's units
    work_out = Fr(0)
    for a, b in zip(order[:-1], order[1:]):
        E_b = E * rh[make][b] / rh[make][a]  # carried as make 'make' from a to b (B_k)
        work_out += fpl[a] * E - fpl[b] * E_b   # delivered to the holder, A's units
        E = E_b
        make = rnd.randrange(Nmakes)         # converted at b, local energy kept
    return total_A, fpl[0] * E + work_out, E / E0


okc = True
for sd in range(200):
    a_, b_, r_ = tour(2 + sd % 9, 2 + sd % 5, sd)
    okc = okc and (a_ == b_)
check("K3d 200 closed tours (2 to 10 places, 2 to 6 makes, random rho): A3.1 holds exactly", okc)
_, _, r1 = tour(5, 4, 7)
check("K3e a closed tour can end with a different local energy (taken as work): ratio != 1",
      r1 != 1, str(r1))

# ---------------------------------------------------------------- K4 pure modes
n1, n2, o1, o2 = sp.symbols('n1 n2 omega1 omega2', positive=True)
check("K4a omega1/omega2 = (n2/n1)(E1/E2) with E = n s omega", sp.simplify(
    o1 / o2 - (n2 / n1) * ((n1 * s_ * o1) / (n2 * s_ * o2))) == 0)

# ---------------------------------------------------------------- K5 d_O and (N3)
yA, yO, phi = sp.symbols('y_A y_O phi', positive=True)
check("K5a energy channel: L = phi s C/y gives d_O = L_O/L_A = y_A/y_O",
      sp.simplify((phi * s_ * C / yO) / (phi * s_ * C / yA) - yA / yO) == 0)
vA, vO, oA, oO = sp.symbols('v_A v_O omega_A omega_O', positive=True)
check("K5b length channel a = phi v/omega: d_O(length) = d_O(period) * v_O/v_A",
      sp.simplify((phi * vO / oO) / (phi * vA / oA) - (oA / oO) * (vO / vA)) == 0)
# d_O = rho_v(A)/rho_v(O) = exp(-int (w_v - w_inst).dr/C^2): numerical along path2 with rho_v = m1x
rv = sp.lambdify((X, Y), m1x, 'mpmath')
wv_minus_inst = [Cn ** 2 * sp.diff(sp.log(m1x), v) for v in (X, Y)]
wvf = [sp.lambdify((X, Y), e, 'mpmath') for e in wv_minus_inst]


def lint(fs, path, dpath):
    return mp.quad(lambda t: (fs[0](*path(t)) * dpath(t)[0] + fs[1](*path(t)) * dpath(t)[1])
                   / mp.mpf(Cn) ** 2, [0, 1])


dO = rv(*Pp) / rv(*Qp)          # A at P, O at Q
check("K5c d_O = rho_v(A)/rho_v(O) = exp(-int_A^O (w_v - w_inst).dr/C^2) (60 digits, curved path)",
      abs(dO - mp.e ** (-lint(wvf, path2, dpath2))) < TOL)
# (N3): d_O = f_O/f_A exactly when int w_v = 0; the condition I(O,A) = 0 of (W3) is neither
# necessary nor sufficient: members built from the class of step 7
fxl = sp.lambdify((X, Y), fx, 'mpmath')
w_inst = [sp.lambdify((X, Y), Cn ** 2 * sp.diff(sp.log(fx), v), 'mpmath') for v in (X, Y)]
# member (a): rho_v = 1/f, so f rho_v constant: int w_v = 0 while I(O, A) != 0
rho_a = 1 / fx
w_va = [sp.lambdify((X, Y), Cn ** 2 * sp.diff(sp.log(fx * rho_a), v), 'mpmath') for v in (X, Y)]
Iv_a = lint(w_va, path1, dpath1)
I_a = lint(w_inst, path1, dpath1)
d_a = (1 / fxl(*Pp)) / (1 / fxl(*Qp))
check("K5d member (a): int w_v = 0 and d_O = f_O/f_A while I(O,A) != 0 (W3's condition not necessary)",
      abs(Iv_a) < TOL and abs(d_a - fxl(*Qp) / fxl(*Pp)) < TOL and abs(I_a) > mp.mpf('1e-3'),
      "I = " + mp.nstr(I_a, 8))
# member (b): a place O' with f(O') = f(A) (a level of f) and rho_v not the same there
# f depends on x^2+y^2 and on xy; take O' = (-P_x, -P_y): x^2+y^2 and xy unchanged, so f equal
Op = (-Pp[0], -Pp[1])
rho_b = 1 + X / 2                      # not the same at P and at -P
w_vb = [sp.lambdify((X, Y), Cn ** 2 * sp.diff(sp.log(fx * rho_b), v), 'mpmath') for v in (X, Y)]
pathb = lambda t: (Pp[0] + (Op[0] - Pp[0]) * t, Pp[1] + (Op[1] - Pp[1]) * t + mp.sin(mp.pi * t))
dpathb = lambda t: (Op[0] - Pp[0], Op[1] - Pp[1] + mp.pi * mp.cos(mp.pi * t))
I_b = lint(w_inst, pathb, dpathb)
Iv_b = lint(w_vb, pathb, dpathb)
check("K5e member (b): I(O,A) = 0 (equal clock rates) while int w_v != 0, so d_O != f_O/f_A "
      "(W3's condition not sufficient)", abs(I_b) < TOL and abs(Iv_b) > mp.mpf('1e-3'),
      "int w_v = " + mp.nstr(Iv_b, 8))

# ---------------------------------------------------------------- K6 finding 1, its exact class
# a body whose rest amount is NOT the same at every place, with zero gradient at x0:
x0 = (sp.Rational(1, 3), sp.Rational(-1, 2), sp.Rational(1, 5))
Mk = M0 * (1 + sum((v - c) ** 2 for v, c in zip(P3, x0)))
wkk = [C ** 2 * gi for gi in grad(sp.log(F * Mk))]
same_at_x0 = all(sp.simplify((a - b).subs(dict(zip(P3, x0)))) == 0 for a, b in zip(wkk, winst))
differs_elsewhere = any(sp.simplify((a - b).subs({X: 1, Y: 1, Z: 1})) != 0
                        for a, b in zip(wkk, winst))
check("K6a pointwise class: a body with rest amount not the same at every place needs the same "
      "holding force per unit rest amount at a place where grad ln(mu_k) = 0",
      same_at_x0 and differs_elsewhere)
check("K6b and the holding forces differ exactly by C^2 grad ln(mu_k/mu_inst) everywhere",
      all(sp.simplify(a - b - C ** 2 * gr) == 0 for a, b, gr in zip(wkk, winst, grad(sp.log(Mk / M0)))))

# ---------------------------------------------------------------- K7 the K_G receiver (S2)
lam, hx, hy, nux, nuy = sp.symbols('lambda_G h_x h_y nu_x nu_y', positive=True)
Fx_, Fy_ = 1 + lam * hx, 1 + lam * hy
ratio = (nux * sp.sqrt(Fx_)) / (nuy * sp.sqrt(Fy_))
check("K7a with nu_G the same at both places: ratio^2 - 1 = lambda_G (h_x - h_y)/F(y)",
      sp.simplify(ratio.subs(nux, nuy) ** 2 - 1 - lam * (hx - hy) / Fy_) == 0)
check("K7b with nu_G not the same (X-m open): ratio^2 = (nu_x/nu_y)^2 F(x)/F(y), so 'exactly where "
      "lambda_G (h_x - h_y) != 0' needs nu_G the same in own units",
      sp.simplify(ratio ** 2 - (nux / nuy) ** 2 * Fx_ / Fy_) == 0)

# ---------------------------------------------------------------- K8 make k's clock rate
cfun = sp.Function('c', positive=True)(*P3)
clock_rate_A = F * cfun * M1            # a clock of make k whose mode energy is c(x) mu_k(x) C^2
fk = F * M1                             # f_k up to the constant mu_k(A)
check("K8 f_k = f mu_k/mu_k(A) is the rate of a clock of make k (against the same make at A) "
      "exactly when its mode's energy is a fixed share of mu_k: grad ln(clock/f_k) = grad ln c",
      all(sp.simplify(a - b) == 0 for a, b in zip(grad(sp.log(clock_rate_A / fk)), grad(sp.log(cfun)))))

# ---------------------------------------------------------------- K9 3.4's ratio
huu, dtau = sp.symbols('h_uu Delta_tau', positive=True)
check("K9 (C dtau/sqrt(h(u,u)))/(dtau/f) = C f/sqrt(h(u,u))",
      sp.simplify((C * dtau / sp.sqrt(huu)) / (dtau / f) - C * f / sp.sqrt(huu)) == 0)

# ---------------------------------------------------------------- K10 the C3 scope cited
Xv = sp.symbols('X', real=True)
q = sp.sqrt(1 - Xv ** 2 / C ** 2)
dlt_ = sp.symbols('delta', real=True)
k = q * (1 + dlt_ * (1 - q))
lhs8f = (k - sp.diff(k, Xv) * Xv) ** 2 - C ** 2 * sp.diff(k, Xv) ** 2 - 1
rhs8f = dlt_ * (1 - q) * (2 + dlt_ * (1 - q - q ** 2 - q ** 3))
check("K10a C3's (8f) on one line: (k - k'X)^2 - C^2 k'^2 - 1 = delta(1-q)[2 + delta(1-q-q^2-q^3)]",
      sp.simplify(lhs8f - rhs8f) == 0)
e_s = sp.symbols('e_s', positive=True)
for kk, nm in [(sp.Integer(1), "laboratory clock"), (q, "centre clock")]:
    H = e_s * (kk - sp.diff(kk, Xv) * Xv)
    Pm = -e_s * sp.diff(kk, Xv)
    check("K10b (7c): an entry on the " + nm + " keeps its own invariant H^2 - C^2 P^2 = e^2",
          sp.simplify(H ** 2 - C ** 2 * Pm ** 2 - e_s ** 2) == 0)

ok = all(r for _, r in results)
print()
print("ALL CHECKS PASS" if ok else "SOME CHECKS FAIL", "(%d checks)" % len(results))
