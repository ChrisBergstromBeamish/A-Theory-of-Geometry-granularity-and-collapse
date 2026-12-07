# CHECK-EPSILON-FLOOR: the checker's own recomputation of DERIVE-EPSILON-FLOOR.
# Written by the independent checker, 6 December 2026. Exact arithmetic with sympy wherever possible;
# mpmath at 60 digits where an irrational number is compared; numpy only in part E, which is marked
# NOT LOAD BEARING (an exploration of kappa(eta) between its proved ends).
# Run:  python -I -B -X utf8 check_eps_floor.py
# Prints PASS/FAIL per check and the numbers the report quotes. Writes nothing.
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
RES = []


def check(name, ok, note=""):
    RES.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ((" | " + note) if note else ""))


def zero(expr):
    return sp.simplify(sp.expand(expr)) == 0


# ---------------------------------------------------------------------------------------------
# A. EF-1: the smallest transition alone sets no energy floor. A packet with N modes (N = 5 here,
# every symbol free; the identity is term by term, so it holds for every mode measure).
N = 5
q = sp.symbols('q0:%d' % N, positive=True)       # |b_j|^2
w = sp.symbols('w0:%d' % N, nonnegative=True)    # omega_j
lam, t = sp.symbols('lambda t', positive=True)
Q = sum(q)
E = sum(q[j] * w[j] for j in range(N))
A = sum(q[j] * sp.exp(-sp.I * w[j] * t) for j in range(N)) / Q
Q_l = sum(q)
E_l = sum(q[j] * lam * w[j] for j in range(N))
A_l = sum(q[j] * sp.exp(-sp.I * lam * w[j] * t) for j in range(N)) / Q_l
check("A1 scaled packet: same action", zero(Q_l - Q))
check("A2 scaled packet: energy lambda*E", zero(E_l - lam * E))
check("A3 scaled packet: A_lambda(0,t) = A(0, lambda t)", zero(A_l - A.subs(t, lam * t)))
check("A4 scaled packet: same shares q_j/Q", all(zero(q[j] / Q_l - q[j] / Q) for j in range(N)))

# ---------------------------------------------------------------------------------------------
# B. EF-2: E|t| >= (5/4)(1-eta)Q (pure_time_five_fourths) with Q >= hbar, |t| <= T, eta <= eta_max
# gives E >= (5/4)(1-eta_max) hbar/T. Written as a sum of three nonnegative terms (my own split).
hb, T, tt, eta, em, QQ = sp.symbols('hbar T tabs eta eta_max Q', positive=True)
lhs = (1 - eta) * QQ / tt - (1 - em) * hb / T
split = (em - eta) * QQ / tt + (1 - em) * (QQ - hb) / tt + (1 - em) * hb * (1 / tt - 1 / T)
check("B1 (1-eta)Q/|t| - (1-eta_max)hbar/T = (eta_max-eta)Q/|t| + (1-eta_max)(Q-hbar)/|t| + (1-eta_max)hbar(1/|t|-1/T),"
      " each term >= 0 under eta<=eta_max<1, Q>=hbar, |t|<=T", zero(lhs - split))

# ---------------------------------------------------------------------------------------------
# C. kappa(0) = pi/2: the two-mode packet with equal shares at 0 and pi/T.
x = sp.symbols('x', real=True)
D = sp.pi / T
A_duo = (1 + sp.exp(-sp.I * D * x)) / 2
check("C1 duo(hbar,0,pi/T): pairing zero at t = T", zero(A_duo.subs(x, T)))
check("C2 duo(hbar,0,pi/T): E*T = (pi/2) hbar", zero((D * hb / 2) * T - sp.pi * hb / 2))
check("C3 (pi/2) hbar/T = h/(4T) with h = 2 pi hbar", zero(sp.pi * hb / (2 * T) - (2 * sp.pi * hb) / (4 * T)))

# ---------------------------------------------------------------------------------------------
# D. The ends of kappa(eta) for 0 < eta < 1.
# D1 the derivation's upper end: equal shares at 0 and 2 arccos(eta)/T: |A(0,T)| = eta, E T = hbar arccos(eta).
e = sp.symbols('e', positive=True)
th = sp.symbols('theta', real=True)
Ath = (1 + sp.exp(-sp.I * th)) / 2
check("D1 |(1 + e^{-i theta})/2|^2 = cos(theta/2)^2, and at theta = Delta T = 2 arccos(eta): cos(arccos eta)^2 = eta^2",
      zero(sp.expand_complex(Ath * sp.conjugate(Ath)) - (2 + 2 * sp.cos(th)) / 4)
      and zero(sp.expand_trig((2 + 2 * sp.cos(2 * sp.acos(e))) / 4) - e ** 2))
# a second, separate route for the duo: the derivation's E3c (E T = hbar arccos eta) is D * hbar/2 * T
check("D1b duo at Delta = 2 arccos(eta)/T: E T = hbar arccos(eta)", zero((2 * sp.acos(e) / T) * hb / 2 * T - hb * sp.acos(e)))
# D2 a SHARPER upper end, attained: shares (1+eta)/2 at frequency 0 and (1-eta)/2 at pi/T.
p0 = (1 + e) / 2
p1 = (1 - e) / 2
Aw = p0 + p1 * sp.exp(-sp.I * sp.pi * x / T)
mod2 = sp.simplify(sp.expand_complex(Aw * sp.conjugate(Aw)))
check("D2a unequal-share pair: |A(0,t)|^2 = p0^2 + p1^2 + 2 p0 p1 cos(pi t/T)",
      zero(mod2 - (p0 ** 2 + p1 ** 2 + 2 * p0 * p1 * sp.cos(sp.pi * x / T))))
check("D2b unequal-share pair: |A(0,T)| = eta exactly (A(0,T) = p0 - p1 = eta)", zero(Aw.subs(x, T) - e))
check("D2c unequal-share pair: |A(0,t)|^2 is decreasing on [0,T] (derivative = -2 p0 p1 (pi/T) sin(pi t/T) <= 0),"
      " so T is its least passing delay", zero(sp.diff(mod2, x) + 2 * p0 * p1 * (sp.pi / T) * sp.sin(sp.pi * x / T)))
E_w = hb * p1 * sp.pi / T
check("D2d unequal-share pair: Q = hbar, E = (pi/2)(1-eta) hbar/T", zero(E_w - sp.pi * (1 - e) * hb / (2 * T)))
# D3 (pi/2)(1-eta) <= arccos(eta) on [0,1]: arccos is concave on [0,1] (second derivative -eta/(1-eta^2)^(3/2) <= 0),
# and (pi/2)(1-eta) is its chord from (0, pi/2) to (1, 0).
check("D3a arccos'' = -eta/(1-eta^2)^(3/2)", zero(sp.diff(sp.acos(e), e, 2) + e / (1 - e ** 2) ** sp.Rational(3, 2)))
check("D3b chord ends: arccos(0) = pi/2, arccos(1) = 0", sp.acos(0) == sp.pi / 2 and sp.acos(1) == 0)
ok = all(mp.acos(mp.mpf(k) / 1000) - (mp.pi / 2) * (1 - mp.mpf(k) / 1000) >= 0 for k in range(0, 1001))
check("D3c spot values eta = 0, 0.001, ..., 1 (60 digits; the proof is D3a-D3b)", ok)
# D4 the lower end (1-eta)/kappa_c by a short proof: kappa_c := max_{x>0} (1-cos x)/x, so 1 - cos x <= kappa_c x for
# x >= 0; then Re A(0,t) = sum p_j cos(w_j|t|) >= 1 - kappa_c E|t|/Q, and |A| <= eta gives E|t|/Q >= (1-eta)/kappa_c.
# The maximum: d/dx[(1-cos x)/x] = 0  <=>  x sin x = 1 - cos x  <=>  tan(x/2) = x (x in (0, pi)).
Y = mp.findroot(lambda y: mp.tan(y / 2) - y, 2.33)
kc = (1 - mp.cos(Y)) / Y
z = Y / 2
check("D4a the maximiser Y solves tan(Y/2) = Y; with z = Y/2, tan z = 2z (the derivation's equation)",
      abs(mp.tan(z) - 2 * z) < mp.mpf(10) ** -50, "Y = %s" % mp.nstr(Y, 40))
check("D4b 1/kappa_c = Y/(1-cos Y) = (1+4z^2)/(4z) = 1.38005013968930094800563000320722938570940393040...",
      mp.nstr(1 / kc, 48).startswith("1.3800501396893009480056300032072293857094039304")
      and abs(1 / kc - (1 + 4 * z ** 2) / (4 * z)) < mp.mpf(10) ** -50,
      "1/kappa_c = %s ; kappa_c = %s" % (mp.nstr(1 / kc, 50), mp.nstr(kc, 50)))
# (1-cos x)/x <= kappa_c on x > 0: on (0, 2/kappa_c] by a fine grid at 60 digits (the only critical point there is Y);
# beyond 2/kappa_c, (1-cos x)/x <= 2/x < kappa_c.
okg = True
xmax = 2 / kc
for k in range(1, 4001):
    xx = xmax * k / 4000
    if (1 - mp.cos(xx)) / xx > kc + mp.mpf(10) ** -50:
        okg = False
check("D4c (1-cos x)/x <= kappa_c on (0, 2/kappa_c] (grid of 4000 at 60 digits) and < kappa_c beyond (2/x bound)", okg,
      "2/kappa_c = %s" % mp.nstr(xmax, 20))
check("D4d the three lower constants in order: 5/4 < 1/kappa_c < pi/2",
      mp.mpf(5) / 4 < 1 / kc < mp.pi / 2)
# D5 the lower end is asymptotically sharp as eta -> 1: two-mode packet, share p at frequency Y/T, 1-p at 0,
# with |A(0,T)| = eta: p(1-p) = (1-eta^2)/(2(1-cos Y)); least delay T (|A| decreasing on [0,T] since Y < pi);
# E T/Q = p Y. Ratio to (1-eta)/kappa_c tends to 1.
def two_mode_at(xv, ev):
    u = 2 * (1 - ev ** 2) / (1 - mp.cos(xv))
    if u > 1:
        return None
    pp = (1 - mp.sqrt(1 - u)) / 2
    return pp * xv
rat = []
for ev in [mp.mpf('0.9'), mp.mpf('0.99'), mp.mpf('0.999999'), mp.mpf(1) - mp.mpf(10) ** -12]:
    rat.append(two_mode_at(Y, ev) / ((1 - ev) / kc))
check("D5 two-mode packet at 0 and Y/T: (E T/Q)/((1-eta)/kappa_c) -> 1 as eta -> 1",
      abs(rat[-1] - 1) < mp.mpf(10) ** -11 and rat[0] > rat[1] > rat[2] > rat[3] >= 1,
      "ratios at eta = 0.9, 0.99, 1-1e-6, 1-1e-12: " + ", ".join(mp.nstr(r, 15) for r in rat))

# ---------------------------------------------------------------------------------------------
# E. NOT LOAD BEARING: where kappa(eta) lies between the ends. m2(eta) = least E T/Q over two-mode packets
# (a mode at 0 is optimal: a common shift of both modes keeps |A| and raises E). Dual lower bound
# Dl(eta) = max_{r>0, psi} [ min_{x>=0} (x + r cos(x + psi)) - r eta ] (weak duality: for every packet with
# |A| <= eta, E|t|/Q >= E[x + Re(conj(lambda) e^{-ix})] - |lambda| eta).
import numpy as np


def m2(ev):
    xs = mp.linspace(2 * mp.acos(ev), mp.pi, 2001)
    best = None
    for xv in xs:
        v = two_mode_at(xv, ev)
        if v is not None and (best is None or v < best[0]):
            best = (v, xv)
    # refine around the best grid point
    lo = max(2 * mp.acos(ev), best[1] - (mp.pi - 2 * mp.acos(ev)) / 1000)
    hi = min(mp.pi, best[1] + (mp.pi - 2 * mp.acos(ev)) / 1000)
    for _ in range(80):
        a1 = lo + (hi - lo) / 3
        a2 = hi - (hi - lo) / 3
        f1 = two_mode_at(a1, ev)
        f2 = two_mode_at(a2, ev)
        if f1 is None:
            lo = a1
            continue
        if f2 is None or f1 < f2:
            hi = a2
        else:
            lo = a1
    xv = (lo + hi) / 2
    return two_mode_at(xv, ev), xv


def dual_lower(ev):
    # min over x >= 0 of x + r cos(x + psi) needs x <= 2r only (beyond, the value exceeds its value at x = 0);
    # a grid in x makes the inner minimum an upper estimate; it is corrected below by the grid step (|d/dx| <= 1 + r).
    xg = np.linspace(0.0, 7.0, 14001)
    dx = xg[1] - xg[0]
    psis = np.linspace(-np.pi, np.pi, 721)
    best = -1e9
    for r in np.linspace(0.02, 3.0, 150):
        M = xg[None, :] + r * np.cos(xg[None, :] + psis[:, None])
        inner = M.min(axis=1) - (1 + r) * dx / 2
        val = inner.max() - r * ev
        if val > best:
            best = val
    return best


print("    E (NOT LOAD BEARING; numpy for the dual, mpmath for m2): kappa(eta) bracket")
for ev in ['0.1', '0.25', '0.5', '0.75', '0.9']:
    evm = mp.mpf(ev)
    mv, xv = m2(evm)
    dl = dual_lower(float(ev))
    print("    eta=%s  lower (1-eta)/kappa_c=%s  dual>=%s  kappa<=m2=%s (at x=%s)  (pi/2)(1-eta)=%s  arccos=%s" % (
        ev, mp.nstr((1 - evm) / kc, 12), "%.9f" % dl, mp.nstr(mv, 12), mp.nstr(xv, 8),
        mp.nstr(mp.pi / 2 * (1 - evm), 12), mp.nstr(mp.acos(evm), 12)))

# ---------------------------------------------------------------------------------------------
# F. Section 4.4: the necessary range of eta_max for kappa(eta_max) = 1 (msg_317's form with kappa = 1).
lo44 = 1 - kc
hi_arccos = mp.cos(1)
hi_pi2 = 1 - 2 / mp.pi
check("F1 the derivation's range [1-kappa_c, cos 1] narrows with the sharper upper end to [1-kappa_c, 1-2/pi]",
      lo44 < hi_pi2 < hi_arccos,
      "1-kappa_c = %s ; 1-2/pi = %s ; cos 1 = %s (30 digits)" % (mp.nstr(lo44, 30), mp.nstr(hi_pi2, 30), mp.nstr(hi_arccos, 30)))
# with m2 (two-mode minimum) the upper limit is where m2(eta) = 1
etas = mp.findroot(lambda ev: m2(ev)[0] - 1, mp.mpf('0.33'))
print("    F2 (two-mode minimum) m2(eta) = 1 at eta = %s (20 digits; grid-and-ternary minimum, NOT LOAD BEARING)" % mp.nstr(etas, 20))

# ---------------------------------------------------------------------------------------------
# G. EA-2 to EA-4, the conversion law, W2, the author's sentence (all symbolic).
s, t0, kap, TP, E0 = sp.symbols('s t0 kappa T_P E0', positive=True)
check("G1 EA-3: t0/s <= T_P  <=>  E0 s >= kappa hbar/T_P when E0 t0 = kappa hbar (ratio of the two margins positive)",
      zero((kap * hb / TP - (kap * hb / t0) * s) - (kap * hb * s / (t0 * TP)) * (t0 / s - TP)))
fO, fP, TO, g = sp.symbols('f_O f_P T_O g', positive=True)
epsO = kap * hb / TO
check("G2 conversion: (f_O/f_P) eps_O times (f_P/f_O) T_O = kappa hbar", zero((fO / fP) * epsO * (fP / fO) * TO - kap * hb))
Ti, Tj, ph_i, ph_j, tA = sp.symbols('T_i T_j phi_i phi_j t_A', positive=True)
sol = sp.solve([sp.Eq(kap * hb / Ti, kap * hb / Tj), sp.Eq(ph_i * kap * hb / Ti, ph_j * kap * hb / Tj)], [Tj, ph_j], dict=True)
check("G3 one own floor and one edge together force phi_i = phi_j", len(sol) == 1 and zero(sol[0][ph_j] - ph_i), str(sol))
check("G4 W2: T_i = phi_i t_A gives phi_i eps_i = kappa hbar/t_A for every i",
      zero(ph_i * kap * hb / (ph_i * tA) - kap * hb / tA))
check("G5 W2: P reads O's floor (f_O/f_P) eps_O = eps_P", zero((ph_i / ph_j) * kap * hb / (ph_i * tA) - kap * hb / (ph_j * tA)))
nus = sp.symbols('nu_star', positive=True)
check("G6 the author's sentence: any reader's proportion (g eps_O)/(g nu_O) = eps_O/nu_O (reading factor cancels)",
      zero((g * epsO) / (g * nus) - epsO / nus))
# floors of observers with different thresholds: eps_i/eps_j = (kappa_i/kappa_j)(T_j/T_i)
ki, kj = sp.symbols('kappa_i kappa_j', positive=True)
check("G7 eps_i/eps_j = (kappa_i/kappa_j)(T_j/T_i): a difference of floors is a difference of windows only at one kappa",
      zero((ki * hb / Ti) / (kj * hb / Tj) - (ki / kj) * (Tj / Ti)))

# ---------------------------------------------------------------------------------------------
# H. Pound and Rebka 1960 (PRL 4, 337), read at the page images on disk (page 340; top of page 341).
# Printed: net fractional shift -(5.13 +- 0.51) x 10^-15, "The error assigned is the rms statistical deviation
# including that of independent sensitivity calibrations ..."; predicted -4.92 x 10^-15 for the "two-way" height;
# "Expressed in this unit, the result is (dnu)exp/(dnu)theor = +1.05 +- 0.10".
fS, fT_, p_, q_ = sp.symbols('f_S f_T p q', positive=True)
# Model with two exponents: a registration energy of a make reads R* f^p in A's units; the gamma ray's energy in A's
# units along its still path goes as f^q (P14 is q = 0). Received over resonant, rising: (f_b/f_t)^(p-q).
Xs = sp.symbols('X', positive=True)
rise = sp.exp(-(p_ - q_) * Xs) - 1
fall = sp.exp((p_ - q_) * Xs) - 1
check("H1 rising minus falling = -2 sinh((p - q) X): the observation fixes p - q, and p only with q = 0 (P14)",
      zero((rise - fall + 2 * sp.sinh((p_ - q_) * Xs)).rewrite(sp.exp)))
obs, sig, pred = sp.Rational(513, 100), sp.Rational(51, 100), sp.Rational(492, 100)
ph = obs / pred
sph = sig / pred
check("H2 quotient of printed values: p = 171/164, error 17/164", ph == sp.Rational(171, 164) and sph == sp.Rational(17, 164))
check("H3 p = 1 at 7/17, p = 0 at 171/17 of that error", (ph - 1) / sph == sp.Rational(7, 17) and ph / sph == sp.Rational(171, 17))
rp, rs = sp.Rational(105, 100), sp.Rational(10, 100)
check("H4 the source's own printed ratio +1.05 +- 0.10: p = 1 at 1/2, p = 0 at 21/2 of its error",
      (rp - 1) / rs == sp.Rational(1, 2) and rp / rs == sp.Rational(21, 2))
check("H5 5.13/4.92 = 1.0426829... does not round to the printed 1.05 at two decimals (it rounds to 1.04)",
      sp.Rational(1035, 1000) <= ph < sp.Rational(1045, 1000) and not (sp.Rational(1045, 1000) <= ph < sp.Rational(1055, 1000)),
      "5.13/4.92 = %s" % mp.nstr(mp.mpf(513) / 492, 40))
Xp = mp.asinh(mp.mpf('4.92e-15') / 2)
psinh = mp.asinh(mp.mpf('5.13e-15') / 2) / Xp
print("    H6 sinh form: p_sinh - 171/164 = %s" % mp.nstr(psinh - mp.mpf(171) / 164, 6))
print("    p = 171/164 = %s ; error 17/164 = %s ; 7/17 = %s ; 171/17 = %s (40 digits shown)" % (
    mp.nstr(mp.mpf(171) / 164, 40), mp.nstr(mp.mpf(17) / 164, 40), mp.nstr(mp.mpf(7) / 17, 40), mp.nstr(mp.mpf(171) / 17, 40)))
# the derivation's secondary value uses g = 9.796 m/s^2 (the survey value in Bothwell's laboratory, rounded to 4 digits
# by its source) and h = 148 ft: shown only to say what it is.
gh = mp.mpf('9.796') * mp.mpf('45.1104') / mp.mpf(299792458) ** 2
print("    with g = 9.796 (another laboratory's g, rounded at its source): g h/C^2 = %s" % mp.nstr(gh, 25))

# ---------------------------------------------------------------------------------------------
# I. Registry 2.7 ("does not interfere with its own past and its own future"), read in mathematics: the interference
# term of a superposition of the configuration with its translate, at every relative phase phi, is 2 Re(e^{i phi} A).
ar, ai, phi = sp.symbols('a_r a_i phi', real=True)
term = 2 * sp.re(sp.exp(sp.I * phi) * (ar + sp.I * ai))
check("I1 interference term = 2(a_r cos phi - a_i sin phi): zero at every phi exactly when a_r = a_i = 0 (A = 0)",
      zero(sp.expand_complex(term) - 2 * (ar * sp.cos(phi) - ai * sp.sin(phi)))
      and zero(term.subs(phi, 0) - 2 * ar) and zero(sp.expand_complex(term.subs(phi, sp.pi / 2)) + 2 * ai))

print()
print("SUMMARY: %d checks, %d PASS, %d FAIL" % (len(RES), sum(1 for _, o in RES if o), sum(1 for _, o in RES if not o)))
