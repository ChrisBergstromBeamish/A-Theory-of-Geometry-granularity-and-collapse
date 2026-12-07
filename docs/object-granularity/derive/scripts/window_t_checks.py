# -*- coding: utf-8 -*-
"""DERIVE-WINDOW-T: checks of the window T_O.

Exact arithmetic with sympy wherever a statement is load bearing. Lines marked
CORROBORATION run on random members of a class and carry nothing.

Run: python -I -B -X utf8 window_t_checks.py
"""
import random
from fractions import Fraction

import sympy as sp

results = []


def check(tag, ok, note=""):
    results.append((tag, bool(ok), note))
    print(f"{tag}: {'PASS' if ok else 'FAIL'}  {note}")


hbar, kappa, t, T, E0, sigma, c, f, gamma, M, epsA = sp.symbols(
    "hbar kappa t T E0 sigma c f gamma M epsA", positive=True)
phi, phi_i, phi_j, T_i, T_j, h = sp.symbols("phi phi_i phi_j T_i T_j h", positive=True)

# W0. The pure number kappa: (pi/2) hbar = h/4 and (pi/4) hbar = h/8, h = 2 pi hbar.
check("W0a", sp.simplify((sp.pi / 2) * hbar - (2 * sp.pi * hbar) / 4) == 0,
      "(pi/2)*hbar = h/4 (REG-PURE, literal reading)")
check("W0b", sp.simplify((sp.pi / 4) * hbar - (2 * sp.pi * hbar) / 8) == 0,
      "(pi/4)*hbar = h/8 (REG-IN, window on time alone)")
# epsilon * T = kappa * hbar: the window fixes the floor and the floor fixes the window.
eps = kappa * hbar / T
check("W0c", sp.simplify(sp.solve(sp.Eq(sp.Symbol("e", positive=True), kappa * hbar / T), T)[0]
                         - kappa * hbar / sp.Symbol("e", positive=True)) == 0,
      "T = kappa*hbar/epsilon: one fixes the other")

# W1. A window that is a stretch of the shared ticks, read on member l's clock (SE-4: phi_l * t).
T_l = phi * t
floor_A = sp.simplify(phi * (kappa * hbar / T_l))
check("W1a", sp.simplify(floor_A - kappa * hbar / t) == 0 and sp.diff(floor_A, phi) == 0,
      "phi_l * eps_l = kappa*hbar/t for every member: one floor in A's units")
check("W1b", sp.simplify(kappa * hbar / T_l - (kappa * hbar / t) / phi) == 0,
      "own floor = (kappa*hbar/t)/phi_l: inverse to the clock rate")
# Several ticks with constant clock rate: T_l = phi_l * sum(t_k); T_l/phi_l the same for every member.
tk = sp.symbols("t1:6", positive=True)
S = sum(tk)
check("W1c", sp.simplify((phi_i * S) / phi_i - (phi_j * S) / phi_j) == 0,
      "a stretch of n shared ticks: T/phi one number for every member")

# W2. The necessary condition of registration with the share s = sigma*c/phi_P (Document 6, 6.6 (I4) (ii)).
s = sigma * c / phi
lhs = E0 * s - kappa * hbar / (phi * t)
check("W2a", sp.simplify(lhs - (E0 * sigma * c - kappa * hbar / t) / phi) == 0,
      "E0*s - eps_P = (E0*sigma*c - kappa*hbar/t)/phi_P: its sign does not hold phi_P")

# W3. The factor of the floor in each observer's own units against A3.3's amount (motion: phi = f/gamma).
eps_own = epsA / (f / gamma)
m_own = M * gamma / f          # A3.3 with moving_observer_reads: M*gamma/f
check("W3a", sp.simplify(eps_own / m_own - epsA / M) == 0,
      "under a window of shared ticks, eps_O / (amount O's law holds) = epsA/M for every observer")
check("W3b", sp.simplify(eps_own - epsA * gamma / f) == 0,
      "eps_O = epsA*gamma/f: the factor of moving_observer_reads")

# W4. One own floor and one floor in A's units exclude each other where the clock rates differ.
sol = sp.solve([sp.Eq(kappa * hbar / T_i, kappa * hbar / T_j),
                sp.Eq(phi_i * kappa * hbar / T_i, phi_j * kappa * hbar / T_j)], [T_j, phi_j], dict=True)
check("W4a", len(sol) == 1 and sp.simplify(sol[0][phi_j] - phi_i) == 0,
      "both together force phi_i = phi_j (clock_map (X) with kappa*hbar)")

# W5. Within one tick (exact rationals; CORROBORATION of the statement proved by hand in 6.4). [Fix C23]
random.seed(20261206)
ok = True
trials = 0
for _ in range(2000):
    tmin = Fraction(random.randint(1, 50), random.randint(1, 50))
    tmax = tmin * Fraction(random.randint(100, 400), 100)
    ticks = [tmin + (tmax - tmin) * Fraction(random.randint(0, 1000), 1000) for _ in range(400)]
    ph = Fraction(random.randint(1, 1000), random.randint(1, 1000))
    Tstar = Fraction(random.randint(1, 10 ** 6), 1000) * tmin * ph
    acc = Fraction(0)
    hit = None
    for x in ticks:
        acc += ph * x
        if acc >= Tstar:
            hit = acc
            break
    if hit is None:
        continue
    trials += 1
    ok = ok and (Tstar <= hit < Tstar + ph * tmax)
check("W5", ok and trials > 1000,
      f"CORROBORATION: the first stretch of whole ticks reaching T* lies in [T*, T* + phi*tmax) ({trials} cases, exact)")

# W6. The product composition at the literal reading, members of two modes (0 and W_l, equal shares):
# member l's pure-time pairing, read in A's time t, is (1 + exp(-i W_l phi_l t))/2,
# zero exactly at W_l phi_l t = pi (mod 2 pi). The joint zero comes at min_l pi/(W_l phi_l).
W = [sp.Integer(2), sp.Integer(3), sp.Integer(5)]
PH = [sp.Rational(9, 10), sp.Rational(1, 2), sp.Rational(1, 4)]
rates = [W[i] * PH[i] for i in range(3)]          # 9/5, 3/2, 5/4 in A's units
tstar = min(sp.pi / r for r in rates)
argmin = min(range(3), key=lambda i: sp.pi / rates[i])
facs = [sp.cos(rates[i] * tstar / 2) for i in range(3)]   # |pairing| = |cos(theta/2)|
check("W6a", sp.simplify(facs[argmin]) == 0, "the fastest member's pairing is zero at the joint step")
check("W6b", all(sp.simplify(facs[i]) != 0 for i in range(3) if i != argmin),
      "every other member's pairing is not zero there: on R1 it is not registered at that event")
# No earlier joint zero: each factor |cos(r t/2)| > 0 for 0 < t < pi/r.
check("W6c", all(sp.pi / rates[i] >= tstar for i in range(3)),
      "no member has a zero before the joint step")

# W7. The floor in A's units at that event, members of one unit of action (Q = hbar, E_l = hbar W_l/2 own):
# (pi/2) hbar / t* = max_l phi_l E_l.
EA = [PH[i] * hbar * W[i] / 2 for i in range(3)]
check("W7", sp.simplify((sp.pi / 2) * hbar / tstar - max(EA, key=lambda e: e / hbar)) == 0,
      "(pi/2)*hbar/t* = the largest energy in A's units among the members")

# W8. The side-by-side composition: its packet in A's units has E/Q = sum phi_l E_l / Q_U;
# zero_energy_floor on it gives t >= (pi/2) Q_U / sum(phi_l E_l), so (pi/2) hbar / t <= hbar * sum(phi_l E_l)/Q_U.
Q1, Q2, E1, E2, p1, p2 = sp.symbols("Q1 Q2 E1 E2 p1 p2", positive=True)
EU = p1 * E1 + p2 * E2
QU = Q1 + Q2
tlow = (sp.pi / 2) * QU / EU
check("W8", sp.simplify((sp.pi / 2) * hbar / tlow - hbar * EU / QU) == 0,
      "at the bound, (pi/2)*hbar/t = hbar * (sum phi_l E_l)/Q_U")

# W9. The depth: E_cap/eps = T * E_cap/(kappa*hbar) = T / tau_cap, tau_cap = kappa*hbar/E_cap.
Ecap = sp.Symbol("Ecap", positive=True)
check("W9", sp.simplify(Ecap / (kappa * hbar / T) - T / (kappa * hbar / Ecap)) == 0,
      "the window in least steps at the cap equals the depth E_cap/eps")

# W10. CORROBORATION of zero_energy_floor on random side-by-side packets of two-mode members
# that share their zero (equal W*phi): every common zero t has (E/Q) t >= pi/2 in A's units.
import mpmath as mp
mp.mp.dps = 40
ok10 = True
for _ in range(300):
    r = mp.mpf(random.randint(1, 100)) / random.randint(1, 100)
    n = random.randint(2, 6)
    shares = [mp.mpf(random.randint(1, 100)) for _ in range(n)]
    tot = sum(shares)
    # each member: modes at 0 and r (in A's units), equal halves; joint zero at pi/r
    EQ = sum(sh / tot * r / 2 for sh in shares)
    ok10 = ok10 and (EQ * mp.pi / r >= mp.pi / 2 - mp.mpf(10) ** -35)
check("W10", ok10, "CORROBORATION: (E/Q)*t >= pi/2 at the common zero (300 cases, 40 digits)")

# ---------------------------------------------------------------------------------------------
# Lines added by the fix after CHECK-WINDOW-T (each tagged [Fix Cn], n the check's correction).
# They draw from their own random generator, so W1 to W10 print exactly as before.
rng = random.Random(202612062)

# W5b [Fix C6]. The other realisation of 'within one tick': the last stretch of whole ticks not above T*,
# with the clock rate varying tick by tick (u_k = phi_O(k) t_k, any sequence in [umin, umax]).
ok5b, n5b = True, 0
for _ in range(2000):
    umin = Fraction(rng.randint(1, 50), rng.randint(1, 50))
    umax = umin * Fraction(rng.randint(101, 400), 100)
    u = [umin + (umax - umin) * Fraction(rng.randint(0, 1000), 1000) for _ in range(400)]
    Ts = umin * Fraction(rng.randint(101, 40000), 100)
    acc, passed = Fraction(0), False
    for x in u:
        if acc + x > Ts:
            passed = True
            break
        acc += x
    if not passed or acc == 0:
        continue
    n5b += 1
    ok5b = ok5b and (Ts - umax < acc <= Ts)
check("W5b", ok5b and n5b > 1000,
      f"[Fix C6] CORROBORATION: the last stretch of whole ticks not above T* lies in (T* - max u, T*], "
      f"clock rates varying tick by tick ({n5b} cases, exact)")

# W11 [Fix C2]. In J-cross at the literal reading the tick is the earliest member zero, t_k = min_l mu_l/phi_l,
# so phi_O t_k <= mu_O for every member O (mu_O its own least step on its own clock): T_O <= mu_O.
# On the member of W6 (duo(0, W_l), own least step pi/W_l on its own clock), exact:
mu = [sp.pi / W[i] for i in range(3)]
check("W11", all(sp.simplify(mu[i] - PH[i] * tstar) >= 0 for i in range(3))
      and sp.simplify(mu[argmin] - PH[argmin] * tstar) == 0,
      "[Fix C2] J-cross: phi_l * t_k <= mu_l for every member, with equality for the member whose zero makes the tick: T_O <= mu_O")

# W12 [Fix C4, C20]. W3 (EDGE-CLOCK's (P)): s * T_PB = sigma*c*tau_A with s = sigma*c/phi_P and T_PB = phi_P*tau_A:
# P's clock rate cancels; under P-ID the window on O's own clock is T_O = phi_O * tau_O.
tauA, phiP, phiO = sp.symbols("tau_A phi_P phi_O", positive=True)
prod_P = (sigma * c / phiP) * (phiP * tauA)
check("W12", sp.simplify(prod_P - sigma * c * tauA) == 0 and sp.diff(prod_P, phiP) == 0,
      "[Fix C4, C20] EDGE-CLOCK (P): s*T_PB = sigma*c*tau_A, P's clock rate cancels; under P-ID T_O = phi_O*tau_O")

# W13 [Fix C5]. K14's J-cross class: at the literal reading (eta = 0) N identical duo(0, W) have their own least step
# equal to one joint tick (the joint pairing cos(W t/2)^N is zero first where cos(W t/2) is); at eta = 1/2, N = 2,
# own over joint is 4/3, not whole: 'the class has no member' is an eta = 1/2 statement.
Wk = sp.symbols("W_k", positive=True)
Nn = sp.symbols("N", integer=True, positive=True)
own0 = sp.pi / Wk
joint_at_own = sp.cos(Wk * own0 / 2) ** Nn
own_half = 2 * sp.acos(sp.Rational(1, 2)) / Wk                # |cos(W t/2)| = 1/2
joint_half = 2 * sp.acos(1 / sp.sqrt(2)) / Wk                 # |cos(W t/2)|^2 = 1/2
check("W13", sp.simplify(joint_at_own) == 0 and sp.simplify(own_half / joint_half - sp.Rational(4, 3)) == 0,
      "[Fix C5] eta = 0: N identical duo(0, W) in J-cross, own least step pi/W = one joint tick (every N); eta = 1/2, N = 2: ratio 4/3")

# W14 [Fix C9]. One floor in A's units needs one registration reading: members of two readings
# (kappa = pi/2 and kappa = pi/4, the two on file) have phi_l*eps_l = kappa_l*hbar/t, which differ.
floor_pure = phi_i * ((sp.pi / 2) * hbar / (phi_i * t))
floor_in = phi_j * ((sp.pi / 4) * hbar / (phi_j * t))
check("W14", sp.simplify(floor_pure - floor_in - (sp.pi / 4) * hbar / t) == 0,
      "[Fix C9] members of two readings: phi_i*eps_i - phi_j*eps_j = (kappa_i - kappa_j)*hbar/t = (pi/4)*hbar/t, not zero")

# W15 [Fix C10]. The edge's sender clock rate kappa*hbar/(E0*t*c_P) holds the receiver's direction factor:
# one surface for receivers on a platform (c_P = 1) only.
sig_edge = sp.solve(sp.Eq(E0 * sigma * c, kappa * hbar / t), sigma)[0]
check("W15", sp.simplify(sig_edge - kappa * hbar / (E0 * t * c)) == 0 and sp.diff(sig_edge, c) != 0
      and sp.simplify(sig_edge.subs(c, 1) - kappa * hbar / (E0 * t)) == 0,
      "[Fix C10] sender clock rate at the edge = kappa*hbar/(E0*t*c_P): depends on c_P; kappa*hbar/(E0*t) on a platform")

# W16 [Fix C12]. QM-P in J+: A (modes 0 and 2w) and B (one frequency w), equal action. v = exp(-i w t).
# p_U = (1 + v)^2/4; A alone has its zeros at odd multiples of pi/(2w); the joint zeros are at w t = (2m+1) pi,
# where A's pairing is 1: B, never registered, moves U's tick and on R1 A is never registered.
w_ = sp.symbols("w", positive=True)
v_ = sp.symbols("v")
pA = (1 + v_ ** 2) / 2
pU = sp.Rational(1, 2) * pA + sp.Rational(1, 2) * v_
mm = sp.symbols("m", integer=True, nonnegative=True)
v_joint = sp.exp(-sp.I * (2 * mm + 1) * sp.pi)
check("W16", sp.simplify(pU - (1 + v_) ** 2 / 4) == 0
      and sp.simplify(pA.subs(v_, sp.exp(-sp.I * w_ * sp.pi / (2 * w_)))) == 0
      and sp.simplify(sp.expand_complex(pU.subs(v_, v_joint))) == 0
      and sp.simplify(sp.expand_complex(pA.subs(v_, v_joint)) - 1) == 0,
      "[Fix C12] J+: p_U = (1+v)^2/4; A ticks alone at pi/(2w); every joint zero w t = (2m+1) pi has A's pairing 1")

# W17 [Fix C14]. msg_1473 in (a): eps_O = (kappa*hbar/t)/phi_O. Over a clock of one make (one own rate nu) it varies
# with phi_O (a clock of one make is not met); eps_O times O's reading of the shared stretch (phi_O*t) is kappa*hbar.
nu = sp.symbols("nu", positive=True)
eps_a = (kappa * hbar / t) / phiO
check("W17", sp.diff(eps_a / nu, phiO) != 0 and sp.simplify(eps_a * (phiO * t) - kappa * hbar) == 0,
      "[Fix C14] (a): eps_O/nu depends on phi_O; eps_O * (phi_O*t) = kappa*hbar")

# W18 [Fix C17]. J+ of duo(a, a+W) and duo(a, a+2W) at the literal reading, pure time, split c of the action
# (0 < c < 1); u = exp(-i W t), the common factor exp(-i a t) of modulus 1 dropped (every a >= 0).
# Zero condition: (1-c)(1+u)/2 + c(1+u^2)/2 = 0. A root on |u| = 1 is either non-real (then its conjugate is the
# other root and |u|^2 = product = 1/c > 1) or u = +1 or -1 (values 1 and c, not zero): none, for every W, a, c.
cs, us = sp.symbols("c_s u_s")
polyJ = (1 - cs) * (1 + us) / 2 + cs * (1 + us ** 2) / 2
rts = sp.solve(sp.Eq(polyJ, 0), us)
check("W18", len(rts) == 2 and sp.simplify(rts[0] * rts[1] - 1 / cs) == 0
      and sp.simplify(polyJ.subs(us, 1) - 1) == 0 and sp.simplify(polyJ.subs(us, -1) - cs) == 0,
      "[Fix C17] J+ of duo(a,a+W), duo(a,a+2W): roots' product 1/c > 1, u = 1 and u = -1 not roots: J_U's pairing never zero")

# W19 [Fix C6]. A general counterexample to the strict signs at the supremum (every phi > 0, T* > 0):
# ticks in blocks of two equal ticks (T*/phi)(1 - 1/m), m = 2, 3, ...; every tick in [T*/(2 phi), T*/phi),
# t_max = T*/phi not attained. The window from the start of block m is two ticks, 2T*(1 - 1/m): each < T* + phi*t_max,
# and their supremum equals T* + phi*t_max = 2T*.
Tst, phs = sp.symbols("Tstar phi_s", positive=True)
mb = sp.symbols("m_b", integer=True, positive=True)
tick_b = (Tst / phs) * (1 - 1 / mb)
one_tick, two_ticks = phs * tick_b, 2 * phs * tick_b
tmax_b = Tst / phs
check("W19", sp.simplify(Tst - one_tick - Tst / mb) == 0
      and sp.simplify(two_ticks - Tst - Tst * (mb - 2) / mb) == 0
      and sp.simplify(Tst + phs * tmax_b - two_ticks - 2 * Tst / mb) == 0
      and sp.simplify(sp.limit(two_ticks, mb, sp.oo) - (Tst + phs * tmax_b)) == 0
      and sp.simplify(tick_b.subs(mb, 2) - Tst / (2 * phs)) == 0,
      "[Fix C6] one tick < T*, two ticks >= T* (m >= 2), each window < T* + phi*t_max, supremum = T* + phi*t_max: <= at the supremum")

# W20 [Fix C18]. A lower bound: an observed registration of energy E by O gives eps_O <= E, so
# T_O = kappa*hbar/eps_O >= kappa*hbar/E. With eps_O = E/(1 + s), s >= 0:
sb = sp.symbols("s_b", nonnegative=True)
Ebs = sp.symbols("E_b", positive=True)
gap = kappa * hbar / (Ebs / (1 + sb)) - kappa * hbar / Ebs
check("W20", sp.simplify(gap - kappa * hbar * sb / Ebs) == 0 and (kappa * hbar * sb / Ebs).is_nonnegative,
      "[Fix C18] eps_O <= E gives T_O - kappa*hbar/E = kappa*hbar*s/E >= 0: T_O >= kappa*hbar/E")

print()
n_pass = sum(1 for _, k, _ in results if k)
print(f"{n_pass} of {len(results)} PASS")
