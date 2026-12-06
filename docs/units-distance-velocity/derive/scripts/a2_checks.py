"""DERIVE-UNITS-A2: checks of every identity the derivation uses.

Run: python -I -B -X utf8 a2_checks.py
Exact algebra with sympy; the integral identity along a path also numerically with mpmath at
50 digits (a test of the identity, not a claim: the functions chosen are test functions).
Written 6 December 2026. Every check prints PASS or FAIL; the last line says ALL CHECKS PASS.
"""
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
results = []


def check(name, ok):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name)


s = sp.symbols('s', real=True)
C = sp.symbols('C', positive=True)

# ---------------------------------------------------------------- (A) the action unit
f, E, dtau, gam = sp.symbols('f E Delta_tau gamma', positive=True)
check("A1 (f E)(dtau/f) = E dtau (A3.2 with the clock rate)",
      sp.simplify((f * E) * (dtau / f) - E * dtau) == 0)
kappa = sp.symbols('kappa', positive=True)
sol = sp.solve(sp.Eq((kappa * 1) * (f / f), 1 * f), kappa)
check("A2 conversely: every action shared with durations by 1/f forces the energy factor f",
      sol == [f])
# SR-L26's algebra: (Dop eps)/(Dop nu/lam) = lam eps/nu; one constant in both frames iff lam = 1
Dop, eps, nu, lam = sp.symbols('Dop epsilon nu lambda', positive=True)
check("A3 SR-L26: (Dop eps)/(Dop nu/lam) = lam (eps/nu)",
      sp.simplify((Dop * eps) / (Dop * nu / lam) - lam * eps / nu) == 0)

# ---------------------------------------------------------------- (B) the make ratio
fF = sp.Function('f')(s)
m1 = sp.Function('mu1')(s)
m2 = sp.Function('mu2')(s)
# Balance of each probe (A3.1, A3.2, the moment): d(f mu)/ds = f mu w / C^2, so
# w = C^2 d/ds ln(f mu). Define the work readings from the balance and check the difference.
w1 = C**2 * sp.diff(sp.log(fF * m1), s)
w2 = C**2 * sp.diff(sp.log(fF * m2), s)
lhs = sp.diff(sp.log(m1 / m2), s)
check("B1 d/ds ln(mu1/mu2) = (w1 - w2)/C^2 exactly",
      sp.simplify(lhs - (w1 - w2) / C**2) == 0)
check("B2 the balance holds with these readings: d(f mu1)/ds = f mu1 w1/C^2",
      sp.simplify(sp.diff(fF * m1, s) - fF * m1 * w1 / C**2) == 0)
# Instrument make (P3 for one make: mu constant) gives the clock step C^2 d ln f = w
mu0 = sp.symbols('mu0', positive=True)
w0 = C**2 * sp.diff(sp.log(fF * mu0), s)
check("B3 for the make that fixes the own units (mu constant): w = C^2 d ln f (the clock step)",
      sp.simplify(w0 - C**2 * sp.diff(sp.log(fF), s)) == 0)
# so every other make: w_k = w_inst + C^2 d ln rho_k
rho = sp.Function('rho')(s)
wk = C**2 * sp.diff(sp.log(fF * mu0 * rho), s)
check("B4 w_k = w_inst + C^2 d ln rho_k, rho_k = mu_k/mu_inst",
      sp.simplify(wk - (w0 + C**2 * sp.diff(sp.log(rho), s))) == 0)

# Numerical: integral identity along a path, at 50 digits, with test functions
ftest = lambda t: mp.e**(-(t**2) / 3) * (2 + mp.sin(t)) / 2
r1 = lambda t: 1 + t**2 / 5 + mp.cos(3 * t) / 7
r2 = lambda t: mp.e**(mp.sin(t) / 4)
Cn = mp.mpf(3)


def wnum(fun, r, t):
    g = lambda u: mp.log(fun(u) * r(u))
    return Cn**2 * mp.diff(g, t)


a, b = mp.mpf('-0.7'), mp.mpf('1.9')
I = mp.quad(lambda t: (wnum(ftest, r1, t) - wnum(ftest, r2, t)) / Cn**2, [a, b])
L = mp.log((r1(b) / r2(b)) / (r1(a) / r2(a)))
check("B5 ln((mu1/mu2)(b)/(mu1/mu2)(a)) = integral of (w1 - w2)/C^2 (50 digits): diff = %s"
      % mp.nstr(abs(I - L), 5), abs(I - L) < mp.mpf('1e-40'))

# The chain of N observers: ratios multiply, integrals add (transitive argument)
P, Q, R = mp.mpf('-0.7'), mp.mpf('0.4'), mp.mpf('1.9')
IPQ = mp.quad(lambda t: (wnum(ftest, r1, t) - wnum(ftest, r2, t)) / Cn**2, [P, Q])
IQR = mp.quad(lambda t: (wnum(ftest, r1, t) - wnum(ftest, r2, t)) / Cn**2, [Q, R])
check("B6 chain: integral P->Q plus Q->R equals P->R (50 digits)",
      abs(IPQ + IQR - I) < mp.mpf('1e-40'))

# Closed loop in two dimensions: each make's converted work f mu w has no curl, so no energy from
# carrying either make around a loop (the entries are single valued functions of the place).
x, y = sp.symbols('x y', real=True)
F2 = sp.Function('F')(x, y)
M2 = sp.Function('M')(x, y)
wx = C**2 * sp.diff(sp.log(F2 * M2), x)
wy = C**2 * sp.diff(sp.log(F2 * M2), y)
curl = sp.diff(F2 * M2 * wy, x) - sp.diff(F2 * M2 * wx, y)
check("B7 f mu w has no curl for every make: no energy from a closed loop",
      sp.simplify(curl) == 0)

# ---------------------------------------------------------------- (C) the general counterexample
rp = sp.Function('rho')(s)
w2s = sp.Function('w2')(s)
# Probe 2 meets the balance with w2; probe 1 = rho * probe 2; check its balance with w2 + C^2 rho'/rho
mu2s = sp.Function('mu2')(s)
bal2 = sp.Eq(sp.diff(fF * mu2s, s), fF * mu2s * w2s / C**2)
expr = sp.diff(fF * rp * mu2s, s) - fF * rp * mu2s * (w2s + C**2 * sp.diff(rp, s) / rp) / C**2
expr = expr.subs(sp.diff(fF * mu2s, s), fF * mu2s * w2s / C**2)
expr_expanded = sp.expand(sp.diff(fF * rp * mu2s, s))
# substitute the product rule pieces explicitly
lhs_full = sp.diff(rp, s) * fF * mu2s + rp * (fF * mu2s * w2s / C**2)
rhs_full = fF * rp * mu2s * (w2s + C**2 * sp.diff(rp, s) / rp) / C**2
check("C1 every ratio rho: the probe rho*mu2 meets the balance with w2 + C^2 rho'/rho",
      sp.simplify(lhs_full - rhs_full) == 0)

# The cycle that converts one make into the other at two places creates no energy (A3.1 holds
# for every pair of ratio functions): lower make k from T to B, convert at B keeping the local
# energy, raise make k', convert back at T.
fT, fB, EkT, rkT, rkB, rqT, rqB = sp.symbols('f_T f_B E_kT rho_kT rho_kB rho_qT rho_qB',
                                             positive=True)
EkB = EkT * rkB / rkT              # make k carried from T to B
W1 = fT * EkT - fB * EkB            # work delivered to the holder, A's units
EqB = EkB                           # converted at B, local energy kept
EqT = EqB * rqT / rqB               # make k' carried from B to T
W2 = fT * EqT - fB * EqB            # work the holder spends
Efinal = EqT                        # converted at T, local energy kept
check("C2 the two-place conversion cycle: work out minus work in plus the final entry equals the"
      " initial entry, for every ratio functions",
      sp.simplify(W1 - W2 + fT * Efinal - fT * EkT) == 0)
net_energy_change = sp.simplify(fT * Efinal - fT * EkT)
check("C3 the body ends with a different energy exactly when the ratio changed between the"
      " places (net change f_T E_kT (rho_kB rho_qT/(rho_kT rho_qB) - 1))",
      sp.simplify(net_energy_change - fT * EkT * (rkB * rqT / (rkT * rqB) - 1)) == 0)

# ---------------------------------------------------------------- (D) pure modes
n1, n2, sS, w_1, w_2 = sp.symbols('n1 n2 s omega1 omega2', positive=True)
E1 = n1 * sS * w_1
E2 = n2 * sS * w_2
check("D1 omega1/omega2 = (n2/n1)(E1/E2), s cancels",
      sp.simplify(w_1 / w_2 - (n2 / n1) * (E1 / E2)) == 0)

# ---------------------------------------------------------------- (E) the anchor units
# Reading.size of MinimumScale.Units: length y/phi, time C y/phi, energy phi s C / y.
phi, yA, yO, sA, CA = sp.symbols('phi y_A y_O s C_', positive=True)
size = {
    'length': lambda yy: yy / phi,
    'time': lambda yy: CA * yy / phi,
    'energy': lambda yy: phi * sA * CA / yy,
}
# d_O = L_O / L_A for each channel
dlen = sp.simplify(size['length'](yO) / size['length'](yA))
dtim = sp.simplify(size['time'](yO) / size['time'](yA))
dene = sp.simplify(size['energy'](yO) / size['energy'](yA))
check("E1 length channel: d_O = y_O/y_A", sp.simplify(dlen - yO / yA) == 0)
check("E2 period channel: d_O = y_O/y_A (the period ratio)", sp.simplify(dtim - yO / yA) == 0)
check("E3 energy channel: d_O = y_A/y_O (the inverse energy ratio)",
      sp.simplify(dene - yA / yO) == 0)
# For a pure mode with whole action: energy y = n s omega, period y' = 2 pi/omega * k: the two
# channels give the same d_O.
om_A, om_O, nn = sp.symbols('omega_A omega_O n', positive=True)
d_from_energy = (nn * sA * om_A) / (nn * sA * om_O)
d_from_period = (2 * sp.pi / om_O) / (2 * sp.pi / om_A)
check("E4 pure mode with whole action: energy and period channels give one d_O",
      sp.simplify(d_from_energy - d_from_period) == 0)
# Triple (dL, dT, E/d) keeps s and C (scale_orbit)
Lq, Tq, Eq_, dd = sp.symbols('L T E d', positive=True)
check("E5 (dL, dT, E/d) keeps E T and L/T",
      sp.simplify((Eq_ / dd) * (dd * Tq) - Eq_ * Tq) == 0 and
      sp.simplify((dd * Lq) / (dd * Tq) - Lq / Tq) == 0)
# d_O from the work readings: d_O = 1/rho_v = exp(-integral (w_v - w_inst)/C^2) (numerical test)
rv = r1
d_num = 1 / (rv(b) / rv(a))
d_int = mp.e**(-mp.quad(lambda t: (wnum(ftest, rv, t) - wnum(ftest, lambda u: 1, t)) / Cn**2,
                        [a, b]))
check("E6 d_O = exp(-integral (w_v - w_inst)/C^2) from A's place to O's (50 digits)",
      abs(d_num - d_int) < mp.mpf('1e-40'))
# d_O = f_O exactly when the vibration needs no work along the path (integral of w_v zero)
fA_ = ftest(a)
d_eq_f = mp.e**(-mp.quad(lambda t: (wnum(ftest, rv, t) - wnum(ftest, lambda u: 1, t)) / Cn**2,
                         [a, b]))
lhs6 = mp.log(d_eq_f) - mp.log(ftest(b) / fA_)
rhs6 = -mp.quad(lambda t: wnum(ftest, rv, t) / Cn**2, [a, b])
check("E7 ln d_O - ln(f_O/f_A) = -integral of w_v/C^2 (so d_O = f_O/f_A exactly when the"
      " vibration's work integral is zero)", abs(lhs6 - rhs6) < mp.mpf('1e-40'))

# ---------------------------------------------------------------- (F) the speed in A's units (3.4)
h_uu = sp.symbols('h_uu', positive=True)
ell = C * dtau                      # the length C dtau on the observer's own rulers along u
grid_len = ell / sp.sqrt(h_uu)       # own length of a coordinate step v is sqrt(h(v, v))
dt_A = dtau / f                      # the duration on A's clock
check("F1 the ratio of C dtau along u to dtau in A's units is C f/sqrt(h(u,u))",
      sp.simplify(grid_len / dt_A - C * f / sp.sqrt(h_uu)) == 0)

# ---------------------------------------------------------------- (G) the K_G instance (c1)
# At a frozen tide, Omega_n = n (v/a) sqrt(F); whole action n s fixed: E_G = n s Omega_1 ~ sqrt(F).
lamG, h1, h2, nu = sp.symbols('lambda_G h_x h_y nu', positive=True)
Fx = 1 + lamG * h1
Fy = 1 + lamG * h2
ratio_sq = (nu**2 * Fx) / (nu**2 * Fy)
check("G1 c1 (i): the squared frequency ratio of one receiver at two places is F(x)/F(y)",
      sp.simplify(ratio_sq - Fx / Fy) == 0)
check("G2 c1 (ii): it is 1 exactly when lambda_G (h_x - h_y) = 0",
      sp.simplify((Fx - Fy) - lamG * (h1 - h2)) == 0)

ok = all(r for _, r in results)
print()
print("ALL CHECKS PASS" if ok else "SOME CHECKS FAIL", "(%d checks)" % len(results))
