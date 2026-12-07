"""DERIVE-REGISTERED-SECTOR: exact symbolic checks for R524 (HOLD-DERIVE-P, 6 December 2026).

Exact symbolic arithmetic (sympy); integrals over the circle done exactly; no floating point.
Run: python -I -B -X utf8 registered_sector.py
K_E's Form (EQP2): theta on R/2piZ, dmu = dtheta/(2 pi), action (kappa/2) int (w_t^2 - nu^2 w_theta^2), nu = c_E/R_E.
A wave of finitely many harmonics: w = sum_k sqrt2 (x_k cos k theta + y_k sin k theta).
Checks:
  1. the reading of K_E's turn J = -kappa <w_t, w_theta> = sum_k kappa k (x_k y_k' - y_k x_k');
  2. the forced response (i): under a forcing F(t) h_a, h_a = sqrt2 cos n(theta - a), the registered amount
     z = <h_a, w> obeys kappa(z'' + w_n^2 z) = F, the second profile's amount z2 = <sqrt2 sin n(theta-a), w> and
     every other harmonic are free; (ii) the energy splits with no cross term; (iii) z does not depend on the rest;
  3. the turn's reading under any forcing density f: J' = -<f, w_theta>; for f = F h_a: J' = -F z_a,
     z_a = <d_a h_a, w> = <h_a, w_theta> = n z2;
  4. the efforts at the held marks: tau_i = -dU/da_i at fixed full wave; for EVERY C^1 interaction
     U(z_1..z_N; a_1..a_N, b_1..b_M) (N registered profiles of any degrees, M marks that enter only explicitly):
     J' + sum tau = -(sum_i dU/da_i + sum_j dU/db_j)|explicit = -(d/dc) U under a common turn of every mark;
     for EQP4's U = G cos n(a-b) sin(eta z): J' + tau_a + tau_b = 0 exactly (a common turn keeps a - b);
  5. J = 0 and z_a = 0 on w = h_a z, P = h_a p (any real profile times an amount);
  6. the cone: nu |J_k| <= E_k for every harmonic pair (the identity E_k -+ (w_k/k) J_k = sum of squares),
     so |J| <= (R_E/c_E) H_E for every finite superposition.
"""
import sympy as sp

ok = True
def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)

th, t = sp.symbols('theta t', real=True)
kap, nu = sp.symbols('kappa nu', positive=True)
a, b, eta, G = sp.symbols('a b eta G', real=True)
s2 = sp.sqrt(2)

def avg(expr):
    """<.> = (1/2pi) int_0^{2pi} . dtheta, exactly."""
    return sp.simplify(sp.integrate(sp.expand(sp.expand_trig(expr)), (th, 0, 2 * sp.pi)) / (2 * sp.pi))

# a wave on three harmonics: n (forced), m and l (free); n, m, l distinct positive integers
n, m, l = 2, 3, 5
xs = {k: sp.Function(f'x{k}')(t) for k in (n, m, l)}
ys = {k: sp.Function(f'y{k}')(t) for k in (n, m, l)}
w = sum(s2 * (xs[k] * sp.cos(k * th) + ys[k] * sp.sin(k * th)) for k in (n, m, l))
wt = sp.diff(w, t)
wth = sp.diff(w, th)

# 1. the turn's reading
J = -kap * avg(wt * wth)
Jmodal = sum(kap * k * (xs[k] * sp.diff(ys[k], t) - ys[k] * sp.diff(xs[k], t)) for k in (n, m, l))
check(sp.simplify(J - Jmodal) == 0, "1: J = sum kappa k (x y' - y x')")
print("1. J_{E,theta} = -kappa <w_t, w_theta> = sum_k kappa k (x_k y_k' - y_k x_k'):", sp.simplify(J - Jmodal) == 0)

# 2. the forced response: the wave equation kappa (w_tt - nu^2 w_thth) = F(t) h_a, projected on each profile
F = sp.Function('F')(t)
ha = s2 * sp.cos(n * (th - a))
ha2 = s2 * sp.sin(n * (th - a))           # the second profile of degree n, a quarter wavelength from the mark
residual = kap * (sp.diff(w, t, 2) - nu**2 * sp.diff(w, th, 2)) - F * ha
# projections of the equation on cos k th, sin k th give the modal equations
modal_eqs = {}
for k in (n, m, l):
    ec = avg(residual * s2 * sp.cos(k * th))
    es = avg(residual * s2 * sp.sin(k * th))
    modal_eqs[(k, 'c')] = sp.simplify(ec)
    modal_eqs[(k, 's')] = sp.simplify(es)
wk = lambda k: nu * k
expected = {
    (n, 'c'): kap * (sp.diff(xs[n], t, 2) + wk(n)**2 * xs[n]) - F * sp.cos(n * a),
    (n, 's'): kap * (sp.diff(ys[n], t, 2) + wk(n)**2 * ys[n]) - F * sp.sin(n * a),
}
for k in (m, l):
    expected[(k, 'c')] = kap * (sp.diff(xs[k], t, 2) + wk(k)**2 * xs[k])
    expected[(k, 's')] = kap * (sp.diff(ys[k], t, 2) + wk(k)**2 * ys[k])
check(all(sp.simplify(modal_eqs[key] - expected[key]) == 0 for key in expected), "2: modal equations")
z = avg(ha * w)
z2 = avg(ha2 * w)
check(sp.simplify(z - (xs[n] * sp.cos(n * a) + ys[n] * sp.sin(n * a))) == 0, "2: z = x cos na + y sin na")
check(sp.simplify(z2 - (-xs[n] * sp.sin(n * a) + ys[n] * sp.cos(n * a))) == 0, "2: z2 = -x sin na + y cos na")
# on the modal equations: kappa (z'' + w_n^2 z) = F and kappa (z2'' + w_n^2 z2) = 0
sub = {sp.diff(xs[n], t, 2): (F * sp.cos(n * a)) / kap - wk(n)**2 * xs[n],
       sp.diff(ys[n], t, 2): (F * sp.sin(n * a)) / kap - wk(n)**2 * ys[n]}
zdd = sp.diff(z, t, 2).subs(sub)
z2dd = sp.diff(z2, t, 2).subs(sub)
check(sp.simplify(kap * (zdd + wk(n)**2 * z) - F) == 0, "2 (i): kappa (z'' + w_n^2 z) = F")
check(sp.simplify(kap * (z2dd + wk(n)**2 * z2)) == 0, "2 (i): the second profile is free")
# (ii) the energy H_E = <(kappa/2)(w_t^2 + nu^2 w_th^2)> splits: w = h_a z + rest, no cross term
rest = sp.simplify(w - ha * z)
HE = lambda u: avg(kap / 2 * (sp.diff(u, t)**2 + nu**2 * sp.diff(u, th)**2))
cross = sp.simplify(HE(w) - HE(ha * z) - HE(rest))
check(cross == 0, "2 (ii): H_E[w] = H_E[h_a z] + H_E[rest]")
# (iii) z does not depend on the rest: <h_a, rest> = 0 for every value of the rest's amounts
check(sp.simplify(avg(ha * rest)) == 0, "2 (iii): <h_a, rest> = 0")
print("2. forced response (i) to (iii): modal equations, z forced, z2 and every other harmonic free, no cross term:",
      ok)

# 3. the turn's reading under the forcing: J' = -F z_a, z_a = <h_a, w_theta> = n z2
sub_all = dict(sub)
for k in (m, l):
    sub_all[sp.diff(xs[k], t, 2)] = -wk(k)**2 * xs[k]
    sub_all[sp.diff(ys[k], t, 2)] = -wk(k)**2 * ys[k]
Jdot = sp.diff(Jmodal, t).subs(sub_all)
za = avg(ha * wth)
za_def = sp.simplify(avg(sp.diff(ha, a) * w))
check(sp.simplify(za - za_def) == 0, "3: <d_a h_a, w> = <h_a, w_theta>")
check(sp.simplify(za - n * z2) == 0, "3: z_a = n z2")
check(sp.simplify(Jdot + F * za) == 0, "3: J' = -F z_a")
# any forcing density on these harmonics: f = sum (f_kc cos + f_ks sin) sqrt2
fc = {k: sp.Function(f'fc{k}')(t) for k in (n, m, l)}
fs = {k: sp.Function(f'fs{k}')(t) for k in (n, m, l)}
f = sum(s2 * (fc[k] * sp.cos(k * th) + fs[k] * sp.sin(k * th)) for k in (n, m, l))
sub_f = {}
for k in (n, m, l):
    sub_f[sp.diff(xs[k], t, 2)] = fc[k] / kap - wk(k)**2 * xs[k]
    sub_f[sp.diff(ys[k], t, 2)] = fs[k] / kap - wk(k)**2 * ys[k]
Jdot_f = sp.diff(Jmodal, t).subs(sub_f)
check(sp.simplify(Jdot_f + avg(f * wth)) == 0, "3: J' = -<f, w_theta> for every forcing density")
print("3. J' = -<f, w_theta> for every forcing density; for f = F h_a: J' = -F z_a, z_a = n z2:", ok)

# 4. the efforts at the held marks
# 4a. EQP4: U = G cos n(a-b) sin(eta z), F = -dU/dz, tau_a = -dU/da|w, tau_b = -dU/db|w
U4 = G * sp.cos(n * (a - b)) * sp.sin(eta * z)
F4 = -G * sp.cos(n * (a - b)) * eta * sp.cos(eta * z)
tau_a = -sp.diff(U4, a)       # at fixed full wave: x, y held; z depends on a through h_a
tau_b = -sp.diff(U4, b)
Jdot4 = (-F4 * za)
check(sp.simplify(Jdot4 + tau_a + tau_b) == 0, "4a: EQP4 balance J' + tau_a + tau_b = 0")
# I-ec's printed forms: C_a = -n sin n(a-b) = -C_b, tau_a = -G(C_a S + C S' z_a), tau_b = -G C_b S
S = sp.sin(eta * z); Sp = eta * sp.cos(eta * z); Cc = sp.cos(n * (a - b))
Ca = sp.diff(Cc, a); Cb = sp.diff(Cc, b)
check(sp.simplify(Ca + Cb) == 0, "4a: C_a = -C_b")
check(sp.simplify(tau_a - (-G * (Ca * S + Cc * Sp * za))) == 0, "4a: tau_a as I-ec prints it")
check(sp.simplify(tau_b - (-G * Cb * S)) == 0, "4a: tau_b as I-ec prints it")
check(sp.simplify(Jdot4 - G * Cc * Sp * za) == 0, "4a: J' = G C S' z_a as I-ec prints it")
# 4b. every C^1 interaction U(z, a, b): J' + tau_a + tau_b = -(dU/da + dU/db) explicit
Ug = sp.Function('U')
zz, aa, bb = sp.symbols('zz aa bb', real=True)
Uexpr = Ug(zz, aa, bb)
Fg = -sp.diff(Uexpr, zz)
tau_a_g = -(sp.diff(Uexpr, aa) + sp.diff(Uexpr, zz) * za.subs(a, aa))  # chain rule through z(a)
tau_b_g = -sp.diff(Uexpr, bb)
lhs = (-Fg * za.subs(a, aa)) + tau_a_g + tau_b_g
check(sp.simplify(lhs + sp.diff(Uexpr, aa) + sp.diff(Uexpr, bb)) == 0, "4b: J' + tau_a + tau_b = -(dU/da + dU/db)")
# 4c. N registered profiles (two degrees n and m, plus a second profile on degree n at mark a3), one source mark b
a1, a2, a3 = sp.symbols('a1 a2 a3', real=True)
h1 = s2 * sp.cos(n * (th - a1)); h2 = s2 * sp.cos(m * (th - a2)); h3 = s2 * sp.cos(n * (th - a3))
z1, zt2, z3 = avg(h1 * w), avg(h2 * w), avg(h3 * w)
z1a, z2a, z3a = sp.diff(z1, a1), sp.diff(zt2, a2), sp.diff(z3, a3)
check(sp.simplify(z1a - avg(h1 * wth)) == 0 and sp.simplify(z2a - avg(h2 * wth)) == 0 and sp.simplify(z3a - avg(h3 * wth)) == 0,
      "4c: z_{i,a} = <h_i, w_theta>")
u1, u2, u3 = sp.symbols('u1 u2 u3', real=True)
UN = sp.Function('V')(u1, u2, u3, a1, a2, a3, b)
Fi = [-sp.diff(UN, u) for u in (u1, u2, u3)]
# J' = -<sum F_i h_i, w_theta> = -sum F_i z_{i,a}
JdotN = -sum(Fi[i] * [z1a, z2a, z3a][i] for i in range(3))
taus = [-(sp.diff(UN, ai) + sp.diff(UN, ui) * zia) for ai, ui, zia in ((a1, u1, z1a), (a2, u2, z2a), (a3, u3, z3a))]
taub = -sp.diff(UN, b)
check(sp.simplify(JdotN + sum(taus) + taub + sum(sp.diff(UN, v) for v in (a1, a2, a3, b))) == 0,
      "4c: N profiles: J' + sum tau = -(sum explicit mark derivatives)")
# a common turn of every mark: c -> U(z_i(a+c, w(.-c)), a+c, b+c) has derivative sum of explicit mark derivatives
cc = sp.symbols('c', real=True)
wsh = w.subs(th, th - cc)
z1s = avg(s2 * sp.cos(n * (th - a1 - cc)) * wsh)
check(sp.simplify(z1s - z1) == 0, "4c: a common turn of the wave and the mark keeps z_i")
print("4. efforts: EQP4 balance exact; every U: J' + sum tau = -(explicit mark derivatives) = -(d/dc)U under a common turn:", ok)

# 5. J = 0 and z_a = 0 on w = h_a z, P = h_a p
zt = sp.Function('zt')(t)
wsingle = ha * zt
check(sp.simplify(-kap * avg(sp.diff(wsingle, t) * sp.diff(wsingle, th))) == 0, "5: J = 0 on h_a z")
check(sp.simplify(avg(ha * sp.diff(wsingle, th))) == 0, "5: z_a = 0 on h_a z")
# any real profile h (finite harmonics) times an amount: <h, h'> = 0
hgen = sum(sp.Symbol(f'p{k}') * sp.cos(k * th) + sp.Symbol(f'q{k}') * sp.sin(k * th) for k in (1, 2, 3))
check(sp.simplify(avg(hgen * sp.diff(hgen, th))) == 0, "5: <h, h'> = 0 for every real profile")
print("5. J = 0 on every one-profile wave h z (P = h p):", ok)

# 6. the cone nu |J_k| <= E_k: E_k -+ (w_k/k) J_k is a sum of squares
X, Y, Xd, Yd, wv = sp.symbols('X Y Xd Yd w', real=True)
kk = sp.Symbol('k', positive=True)
Ek = kap / 2 * (Xd**2 + Yd**2 + wv**2 * (X**2 + Y**2))
Jk = kap * kk * (X * Yd - Y * Xd)
check(sp.simplify(Ek - (wv / kk) * Jk - kap / 2 * ((Xd + wv * Y)**2 + (Yd - wv * X)**2)) == 0, "6: E - (w/k) J = squares")
check(sp.simplify(Ek + (wv / kk) * Jk - kap / 2 * ((Xd - wv * Y)**2 + (Yd + wv * X)**2)) == 0, "6: E + (w/k) J = squares")
print("6. cone: (c_E/R_E)|J_k| <= E_k for every pair, so (c_E/R_E)|J_{E,theta}| <= H_E:", ok)

print("ALL CHECKS PASS" if ok else "SOME CHECKS FAILED")
