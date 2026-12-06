"""DERIVE-GC checks (collapse-minimum-step a2). Run: python -I -B -X utf8 gc_checks.py

Exact algebra with sympy; numbers with mpmath at 50 significant digits (rule 11: nothing rounded
before display; every displayed value says its digits). These checks carry nothing: every result
of DERIVE-GC is carried by the scratch Lean (DeriveGC.lean) or by the mathematics written in the
derivation. They recompute the substitutions of section 4 and the thresholds of GC-2 (b).
"""
import random

import mpmath as mp
import sympy as sp

mp.mp.dps = 50
results = []


def check(label, ok):
    results.append((label, bool(ok)))
    print(f"{label}: {bool(ok)}")


eta = sp.symbols("eta", real=True)

# C1. GC-2 (b): 1 - 2 eta^2 - eta = (1 - 2 eta)(1 + eta), so 1 - 2 eta^2 > eta exactly for -1 < eta < 1/2.
check("C1 factor 1-2eta^2-eta = (1-2eta)(1+eta)",
      sp.expand((1 - 2 * eta) * (1 + eta) - (1 - 2 * eta**2 - eta)) == 0)

# C2. Sharpness at every eta >= 1/2: L values pi/3 and 2pi/3 and their difference pi/3 all have |cos| = 1/2.
c13 = sp.Abs(sp.cos(sp.pi / 3))
c23 = sp.Abs(sp.cos(2 * sp.pi / 3))
check("C2 |cos(pi/3)| = |cos(2pi/3)| = |cos(2pi/3 - pi/3)| = 1/2",
      sp.simplify(c13 - sp.Rational(1, 2)) == 0 and sp.simplify(c23 - sp.Rational(1, 2)) == 0)

# C3. Random check of between_of_cos for eta < 1/2 (sampled L values with |cos L| <= eta).
random.seed(20261206)
ok = True
for _ in range(20000):
    e = mp.mpf(random.random()) * mp.mpf("0.4999999")
    a = mp.acos(e)
    # L in [a, pi - a] modulo pi gives |cos L| <= e
    L1 = a + mp.mpf(random.random()) * (mp.pi - 2 * a) + mp.pi * random.randint(-5, 5)
    L2 = a + mp.mpf(random.random()) * (mp.pi - 2 * a) + mp.pi * random.randint(-5, 5)
    if not (abs(mp.cos(L1)) <= e + mp.mpf("1e-45") and abs(mp.cos(L2)) <= e + mp.mpf("1e-45")):
        ok = False
    if not abs(mp.cos(L2 - L1)) > e:
        ok = False
check("C3 |cos(L2-L1)| > eta for 20000 sampled pairs with |cos L1|, |cos L2| <= eta < 1/2", ok)

# C4. MS (37) to (40) as GC-4 (ii)'s instance: omega_n = c n pi / L, modes n and 3n, half the action each.
c, n, Lr, hbar, t = sp.symbols("c n L hbar t", positive=True)
w_n = c * n * sp.pi / Lr
w_3n = c * 3 * n * sp.pi / Lr
Delta = w_3n - w_n
t_star = 2 * sp.acos(0) / Delta          # the band floor at eta = 0, attained (TK-2)
check("C4a t* = 2 arccos(0)/(omega_3n - omega_n) = pi/(2 omega_n) = L/(2 n c)  [MS (40)]",
      sp.simplify(t_star - sp.pi / (2 * w_n)) == 0 and sp.simplify(t_star - Lr / (2 * n * c)) == 0)
E_n = hbar * (w_n + w_3n) / 2
check("C4b E_n = hbar (omega_n + omega_3n)/2 = 2 n pi hbar c / L  [MS (38)]",
      sp.simplify(E_n - 2 * n * sp.pi * hbar * c / Lr) == 0)
A_n = (sp.exp(-sp.I * w_n * t) + sp.exp(-sp.I * w_3n * t)) / 2
check("C4c A_n(t) = e^{-2 i omega_n t} cos(omega_n t)  [MS (39)]",
      sp.simplify(sp.expand_complex(A_n - sp.exp(-2 * sp.I * w_n * t) * sp.cos(w_n * t))) == 0)

# C5. ms26_needs_inside as GC-1's instance: P1 (k_true = e0, omega = 1, b = 1), x0 = pi e0, l = 8, s = 2, c = 1, cap = 2, eta = 0.
pi50 = +mp.pi
Q1, E1 = 2, 2
floor = (1 - 0) * 2 * 1 / mp.mpf(2)
check("C5a P1's mode true on the boundary: omega^2 - c^2 |k|^2 = 1 - 1 = 0", 1 - 1 * 1 == 0)
check("C5b d(x0/8, 0) = pi/8 < 1 = floor (pi/8 = " + mp.nstr(pi50 / 8, 50) + ", 50 digits shown)",
      pi50 / 8 < floor)
check("C5c |x0|/8 = pi/8 <= (1 - eta) Q c / E = 1, so the scaled packet fails CB-INSIDE",
      pi50 / 8 <= (1 - 0) * Q1 * 1 / mp.mpf(E1))
check("C5d phases at (pi e0, 0): pi and 0, pairing (e^{i pi} + 1)/2 = 0",
      abs((mp.expjpi(1) + 1) / 2) < mp.mpf("1e-45"))

# C6. route_not_least as an instance: band [Omega, 3 Omega], eta = 0.
Om = sp.symbols("Omega", positive=True)
check("C6a 2 arccos(0)/(3 Omega - Omega) = pi/(2 Omega)",
      sp.simplify(2 * sp.acos(0) / (3 * Om - Om) - sp.pi / (2 * Om)) == 0)
check("C6b cos(Omega * 3 pi/(2 Omega)) = 0 and cos(Omega * pi/(2 Omega)) = 0",
      sp.cos(Om * 3 * sp.pi / (2 * Om)) == 0 and sp.cos(Om * sp.pi / (2 * Om)) == 0)
check("C6c d(0, 3pi/(2 Omega)) = 3 d(0, pi/(2 Omega))",
      sp.simplify(c * 3 * sp.pi / (2 * Om) - 3 * (c * sp.pi / (2 * Om))) == 0)
check("C6d L(x,t) = Omega t: eta = 0 < 1/2, so GC-2 (b) gives conjunct (5)", 0 < sp.Rational(1, 2))

# C7. GC-4 (ii): the duo packet passes exactly at 2 arccos(eta)/Delta, for random eta and Delta (50 digits).
ok = True
for _ in range(2000):
    e = mp.mpf(random.random()) * mp.mpf("0.999999")
    D = mp.mpf(random.random()) * 1000 + mp.mpf("1e-3")
    tt = 2 * mp.acos(e) / D
    if abs(abs(mp.cos(D * tt / 2)) - e) > mp.mpf("1e-45"):
        ok = False
check("C7 |cos(Delta t/2)| = eta at t = 2 arccos(eta)/Delta (2000 samples, 50 digits)", ok)

# C8. GC-4 (ii): c|t| < l once Delta > 2 c arccos(eta)/l (the choice in bounded_form_no_floor).
ok = True
for _ in range(2000):
    e = mp.mpf(random.random()) * mp.mpf("0.999999")
    cc = mp.mpf(random.random()) * 10 + mp.mpf("1e-3")
    ll = mp.mpf(random.random()) * 10 + mp.mpf("1e-6")
    D = 2 * cc * mp.acos(e) / ll * (1 + mp.mpf(random.random())) + mp.mpf("1e-30")
    if not cc * 2 * mp.acos(e) / D < ll:
        ok = False
check("C8 c * 2 arccos(eta)/Delta < l when Delta > 2 c arccos(eta)/l (2000 samples)", ok)

# C9. The converse of (16) on disjoint mode functions: B = 1 and A = sum |c_j|^2 u_j, random packet.
ok = True
for _ in range(500):
    N = random.randint(2, 9)
    w = [mp.mpf(random.random()) + mp.mpf("1e-3") for _ in range(N)]
    Qw = sum(w)
    p = [wi / Qw for wi in w]                      # shares
    th = [mp.mpf(random.random()) * 2 * mp.pi for _ in range(N)]
    u = [mp.expj(x) for x in th]
    # chi_j = indicator of an interval of length len_j, divided by sqrt(len_j): unit norm, disjoint supports
    lens = [mp.mpf(random.random()) + mp.mpf("1e-2") for _ in range(N)]
    # |psi| = sqrt(p_j)/sqrt(len_j) on interval j, |psi_a| the same: B = sum len_j * p_j / len_j = 1
    B = sum(lens[j] * (mp.sqrt(p[j]) / mp.sqrt(lens[j])) ** 2 for j in range(N))
    A = sum(p[j] * u[j] for j in range(N))
    if abs(B - 1) > mp.mpf("1e-45") or abs(A) > B + mp.mpf("1e-45"):
        ok = False
check("C9 disjoint unit modes: B = 1 >= |A| = |sum p_j e^{i theta_j}| (500 random packets)", ok)

all_true = all(r[1] for r in results)
print("ALL TRUE" if all_true else "NOT ALL TRUE")
