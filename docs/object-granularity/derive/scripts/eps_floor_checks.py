# DERIVE-EPSILON-FLOOR: checks of every load-bearing step (exact arithmetic with sympy;
# the one irrational comparison also at 60 digits with mpmath). Run:
#   python -I -B -X utf8 eps_floor_checks.py
# Writes nothing; prints PASS/FAIL per check. The output is kept beside this file.
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
results = []


def check(name, ok, note=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ((" | " + note) if note else ""))


# ---------------------------------------------------------------------------
# E1. The floor from the five-fourths bound (EF-2, lower bound).
# pure_time_five_fourths: E|t| >= (5/4)(1 - eta) Q.  With Q >= hbar, |t| <= T,
# eta <= eta_max < 1: E >= (5/4)(1 - eta_max) hbar / T.
# Parametrise every admissible case by nonnegative a, b, c:
#   Q = hbar (1 + a), T = |t| (1 + b), (1 - eta) = (1 - eta_max) + c.
hb, t, a, b, c, u = sp.symbols('hbar t a b c u', positive=True)   # u = 1 - eta_max > 0
lhs = sp.Rational(5, 4) * (u + c) * hb * (1 + a) / t                 # lower bound on E from the packet's own step
rhs = sp.Rational(5, 4) * u * hb / (t * (1 + b))                     # the claimed floor at the window T
diff = sp.together((lhs - rhs) * t * (1 + b) * 4 / (5 * hb))
num = sp.expand(sp.numer(diff))
poly = sp.Poly(num, a, b, c, u)
check("E1 floor algebra: (5/4)(1-eta)Q/|t| - (5/4)(1-eta_max)hbar/T is a polynomial with nonnegative coefficients in a,b,c,u",
      all(co >= 0 for co in poly.coeffs()), "numerator = " + str(num))

# ---------------------------------------------------------------------------
# E2. kappa(0) = pi/2 exactly: the two-mode packet duo(hbar, 0, Delta) (CheckTick `duo`, `duo_facts`):
# Q = hbar, E = Delta*hbar/2, pairing(0,t) = (1 + e^{-i Delta t})/2, zero at t = pi/Delta.
D, T = sp.symbols('Delta T', positive=True)
tt = sp.symbols('tt', real=True)
A = (1 + sp.exp(-sp.I * D * tt)) / 2
check("E2a duo pairing vanishes at t = pi/Delta", sp.simplify(A.subs(tt, sp.pi / D)) == 0)
E_duo = D * hb / 2
check("E2b E * t at the zero equals (pi/2) hbar", sp.simplify(E_duo * sp.pi / D - sp.pi * hb / 2) == 0)
# with the window T: Delta = pi/T gives E = (pi/2) hbar / T, and the zero sits at T exactly
check("E2c at Delta = pi/T the zero is at T and E = (pi/2) hbar/T",
      sp.simplify((sp.pi / D).subs(D, sp.pi / T) - T) == 0 and sp.simplify(E_duo.subs(D, sp.pi / T) - sp.pi * hb / (2 * T)) == 0)
# zero_energy_floor at omega_lo = 0: pi/2 <= (E/Q)|t| for every zero: the duo attains it, so kappa(0) = pi/2.

# ---------------------------------------------------------------------------
# E3. At eta in (0,1): |A(0,t)| = |cos(Delta t/2)| for the duo; at Delta = 2 arccos(eta)/T, |A(0,T)| = eta,
# and E T = hbar * arccos(eta): the upper end of kappa(eta).
eta = sp.symbols('eta', positive=True)
modA2 = sp.simplify(sp.expand(A * sp.conjugate(A)))
check("E3a |A(0,t)|^2 = cos(Delta t/2)^2 for the duo",
      sp.simplify(sp.expand_complex(modA2 - sp.cos(D * tt / 2) ** 2).rewrite(sp.cos)) == 0)
Dstar = 2 * sp.acos(eta) / T
check("E3b at Delta = 2 arccos(eta)/T: cos(Delta T/2) = eta",
      sp.simplify(sp.cos(Dstar * T / 2) - eta) == 0)
check("E3c E*T = hbar*arccos(eta) at that Delta", sp.simplify(E_duo.subs(D, Dstar) * T - hb * sp.acos(eta)) == 0)
# E3d: the lower bound never exceeds the attained value: (5/4)(1-eta) <= sqrt(2(1-eta)) <= arccos(eta) on [0,1].
# First inequality: with w = 1 - eta in [0,1]: 2w - (25/16) w^2 = w (2 - 25w/16) >= 0 for 0 <= w <= 32/25.
w = sp.symbols('w', nonnegative=True)
check("E3d (i) 2w - (25/16)w^2 = w(32 - 25w)/16, nonnegative for 0 <= w <= 32/25 (so on [0,1])",
      sp.simplify(2 * w - sp.Rational(25, 16) * w ** 2 - w * (32 - 25 * w) / 16) == 0)
# Second: cos x >= 1 - x^2/2 for every real x (Mathlib: Real.one_sub_sq_div_two_le_cos), x = arccos(eta):
# eta >= 1 - arccos(eta)^2/2, i.e. arccos(eta)^2 >= 2(1 - eta). Spot values at 60 digits (not load bearing; the
# inequality is the cited lemma):
ok = True
for k in range(0, 101):
    e = mp.mpf(k) / 100
    if not (mp.acos(e) ** 2 - 2 * (1 - e) >= -mp.mpf(10) ** -50):
        ok = False
check("E3d (ii) arccos(eta)^2 >= 2(1-eta) at eta = 0, 0.01, ..., 1 (60 digits; the general case is cos x >= 1 - x^2/2)", ok)
# E3e: kappa(eta) -> 0 as eta -> 1 (upper end arccos(eta) -> 0): no positive floor without a margin below one.
check("E3e arccos(1) = 0", sp.acos(1) == 0)
# E3f: the by-hand sharper constant of CHECK-DERIVE-TICK A-1 (1/kappa_c = 1.38005013968930094800563000321...):
y = mp.findroot(lambda yy: mp.tan(yy) - 2 * yy, 1.165)
kc = 4 * y / (1 + 4 * y ** 2)
check("E3f 1/kappa_c from tan y = 2y (60 digits) begins 1.38005013968930094800563000321",
      mp.nstr(1 / kc, 30).startswith("1.38005013968930094800563000321"), "1/kappa_c = " + mp.nstr(1 / kc, 50))
check("E3g (1/kappa_c)(1-eta) <= arccos(eta) at eta = 0 and the sharp kappa(0) = pi/2 lies above it",
      1 / kc <= mp.pi / 2, "1/kappa_c = %s, pi/2 = %s" % (mp.nstr(1 / kc, 20), mp.nstr(mp.pi / 2, 20)))

# ---------------------------------------------------------------------------
# E4. EA-2: the share s multiplies every frequency and the energy alike and keeps the action and the shares;
# the least passing time scales by 1/s (A_s(0,t) = A(0, s t), script L1 of DERIVE-TICK).
s = sp.symbols('s', positive=True)
w1, w2, q1, q2 = sp.symbols('w1 w2 q1 q2', positive=True)
Q0 = q1 + q2
E0 = q1 * w1 + q2 * w2
Es = q1 * s * w1 + q2 * s * w2
check("E4a the action Q is unchanged by the share (Q = sum |b|^2 does not involve the frequencies)", sp.simplify(Q0 - (q1 + q2)) == 0)
check("E4b the energy is multiplied by s", sp.simplify(Es - s * E0) == 0)
A0 = (q1 * sp.exp(-sp.I * w1 * tt) + q2 * sp.exp(-sp.I * w2 * tt)) / Q0
As = (q1 * sp.exp(-sp.I * s * w1 * tt) + q2 * sp.exp(-sp.I * s * w2 * tt)) / Q0
check("E4c A_s(0,t) = A(0, s t): every passing time of the shared packet is the original over s",
      sp.simplify(As - A0.subs(tt, s * tt)) == 0)
# hence E_s * (t0/s) = E0 * t0: the product energy x passing time is the same at every receiver.
t0 = sp.symbols('t0', positive=True)
check("E4d E_s * (t0/s) = E0 * t0", sp.simplify(Es * (t0 / s) - E0 * t0) == 0)

# ---------------------------------------------------------------------------
# E5. The registration with a window: the quantum of least product (E0 t0 = kappa hbar) is registered at P
# exactly when its stretched passing time t0/s fits the window T_P, i.e. exactly when E0 s >= kappa hbar / T_P.
kap, TP = sp.symbols('kappa T_P', positive=True)
cond_time = t0 / s - TP            # <= 0 means registered
cond_energy = kap * hb / TP - (kap * hb / t0) * s   # <= 0 means registered (E0 = kappa hbar / t0)
check("E5 t0/s - T_P and kappa hbar/T_P - E0 s have the same sign (their ratio is a positive factor)",
      sp.simplify(cond_energy / cond_time - kap * hb * s / (t0 * TP)) == 0, "ratio = kappa hbar s/(t0 T_P) > 0")

# ---------------------------------------------------------------------------
# E6. The conversion law between observers on platforms (A3.2 with the clock step): P reads O's floor as
# (f_O/f_P) eps_O, O's window as (f_P/f_O) T_O, O's floor frequency eps_O/hbar as (f_O/f_P) times: the product
# eps_O T_O = kappa hbar is the same number for every reader.
fO, fP, TO = sp.symbols('f_O f_P T_O', positive=True)
epsO = kap * hb / TO
check("E6a P's reading of O's floor times P's reading of O's window is kappa hbar",
      sp.simplify((fO / fP) * epsO * (fP / fO) * TO - kap * hb) == 0)
nuO = 1 / sp.Symbol('tau', positive=True)   # a clock of O ticking at own frequency nu_O
check("E6b the floor frequency eps_O/hbar converts by the same factor as O's clock frequency (f_O/f_P)",
      sp.simplify(((fO / fP) * epsO / hb) / (epsO / hb) - ((fO / fP) * nuO) / nuO) == 0)
# in A's units: f_O eps_O
# moving reader at O's place (moving_observer_reads): every amount gamma times; the floor read gamma eps_O,
# exactly as O's rest amounts are read.

# ---------------------------------------------------------------------------
# E7. The window decides: eps_i = kappa hbar / T_i (own units); eps_i in A's units = phi_i eps_i.
# one own floor <=> T_i = T_j; one floor in A's units (one edge) <=> T_i/phi_i = T_j/phi_j; both together
# force phi_i = phi_j (clock_map (X) with hbar replaced by kappa hbar).
Ti, Tj, pi_, pj = sp.symbols('T_i T_j phi_i phi_j', positive=True)
sol = sp.solve([sp.Eq(Ti, Tj), sp.Eq(Ti / pi_, Tj / pj)], [Tj, pj], dict=True)
check("E7 T_i = T_j and T_i/phi_i = T_j/phi_j together give phi_j = phi_i",
      len(sol) == 1 and sp.simplify(sol[0][pj] - pi_) == 0, str(sol))

# ---------------------------------------------------------------------------
# E8. Reading W2: the window is the observer's own time since one moment, its clock rate fixed: T_i = phi_i t_A.
# Then phi_i eps_i = kappa hbar / t_A for every i: one floor in A's units (the merge).
tA = sp.symbols('t_A', positive=True)
check("E8 with T_i = phi_i t_A: phi_i * kappa hbar / T_i = kappa hbar / t_A, free of phi_i",
      sp.simplify(pi_ * kap * hb / (pi_ * tA) - kap * hb / tA) == 0)

# ---------------------------------------------------------------------------
# E9. The edge's depth: E_cap,O / eps_O = E_cap,O T_O / (kappa hbar), a pure number; every reader multiplies both
# energies by one factor, so every reader reads the same number.
Ec, g = sp.symbols('E_cap gamma_or_ratio', positive=True)
check("E9 (g E_cap)/(g eps_O) = E_cap T_O/(kappa hbar) for every reading factor g",
      sp.simplify((g * Ec) / (g * epsO) - Ec * TO / (kap * hb)) == 0)

# ---------------------------------------------------------------------------
# E10. Pound and Rebka 1960 (PRL 4, p. 340, read at the page image): net fractional shift -(5.13 +- 0.51) x 10^-15
# against -4.92 x 10^-15 predicted for the two-way height. Model (each label in the derivation, section 7):
# a registration energy of one make reads R* f^p in A's units; the gamma ray keeps its A-energy along a still path;
# rising minus falling = -2 sinh(p X), X = ln(f_top/f_bottom); the printed prediction is the p = 1 value.
obs = sp.Rational(513, 100)
sig = sp.Rational(51, 100)
pred = sp.Rational(492, 100)
p_hat = obs / pred
s_p = sig / pred
check("E10a p = 5.13/4.92 = 171/164 exactly", p_hat == sp.Rational(171, 164), str(p_hat))
check("E10b its standard error 0.51/4.92 = 17/164 exactly", s_p == sp.Rational(17, 164), str(s_p))
check("E10c p = 1 lies (p - 1)/sigma = 7/17 standard errors away", (p_hat - 1) / s_p == sp.Rational(7, 17))
check("E10d p = 0 (one number in A's units) lies 171/17 standard errors away", p_hat / s_p == sp.Rational(171, 17))
print("    p = %s, sigma_p = %s (40 digits)" % (mp.nstr(mp.mpf(171) / 164, 40), mp.nstr(mp.mpf(17) / 164, 40)))
print("    (p-1)/sigma = 7/17 = %s; p/sigma = 171/17 = %s (40 digits)" % (mp.nstr(mp.mpf(7) / 17, 40), mp.nstr(mp.mpf(171) / 17, 40)))
# the sinh form against the linear ratio: X from the printed prediction, 2 sinh(X) = 4.92e-15
X = mp.asinh(mp.mpf('4.92e-15') / 2)
p_sinh = mp.asinh(mp.mpf('5.13e-15') / 2) / X
check("E10e the exact sinh form gives p equal to 171/164 to better than 1 part in 10^28",
      abs(p_sinh - mp.mpf(171) / 164) < mp.mpf(10) ** -28, "p_sinh - 171/164 = %s" % mp.nstr(p_sinh - mp.mpf(171) / 164, 5))
# the same with the anchors file's gh/C^2 (g = 9.796 m/s^2, h = 148 ft = 45.1104 m exactly, C exact):
Cn = mp.mpf(299792458)
pred2 = mp.mpf('9.796') * mp.mpf('45.1104') / Cn ** 2
check("E10f g h/C^2 = 4.916817047119368548472204816409396465893e-15 (the anchors file's value)",
      mp.nstr(pred2, 40).startswith("4.916817047119368548472204816409396465893"), mp.nstr(pred2, 45))
p2 = mp.mpf('5.13e-15') / pred2
s2 = mp.mpf('0.51e-15') / pred2
print("    with g h/C^2: p = %s, sigma_p = %s, (p-1)/sigma = %s, p/sigma = %s (30 digits)" % (
    mp.nstr(p2, 30), mp.nstr(s2, 30), mp.nstr((p2 - 1) / s2, 30), mp.nstr(p2 / s2, 30)))

# ---------------------------------------------------------------------------
# E11. TOY-free: the value of kappa for which eps = hbar/T exactly (msg_317's form): kappa(eta) = 1 needs
# (1/kappa_c)(1-eta) <= 1 <= arccos(eta): eta in [1 - kappa_c, cos 1] as a necessary window (bounds only).
lo = 1 - kc
hi = mp.cos(1)
check("E11 the necessary window for kappa(eta_max) = 1 is nonempty: 1 - kappa_c < cos(1)", lo < hi,
      "1 - kappa_c = %s, cos 1 = %s (30 digits)" % (mp.nstr(lo, 30), mp.nstr(hi, 30)))

# ---------------------------------------------------------------------------
# E12. The author's sentence made exact (msg_1473): every reader's reading of O's floor stands in one fixed
# proportion to its reading of a clock of one make at O's place, the proportion the same for every O.
# A reader multiplies both by one factor (A3.2: g = f_O/f_reader; in motion, gamma), so the proportion is
# eps_O/nu_O in O's own units. With nu_O = nu* for every O (ONE-RATE for the clock's make) it is one number
# exactly when eps_O is (D8). Under W2 (eps_O = kappa hbar/(phi_O t_A)) it is one number only where phi_O is.
nus = sp.symbols('nu_star', positive=True)
epsW2_i = kap * hb / (pi_ * tA)
epsW2_j = kap * hb / (pj * tA)
check("E12a the proportion read by any reader is eps_O/nu_O (the reading factor cancels)",
      sp.simplify((g * epsO) / (g * nus) - epsO / nus) == 0)
sol12 = sp.solve(sp.Eq(epsW2_i / nus, epsW2_j / nus), pj, dict=True)
check("E12b under W2 the proportion is one number for i and j exactly when phi_j = phi_i",
      len(sol12) == 1 and sp.simplify(sol12[0][pj] - pi_) == 0, str(sol12))

print()
print("SUMMARY: %d checks, %d PASS, %d FAIL" % (len(results), sum(1 for _, o in results if o), sum(1 for _, o in results if not o)))
