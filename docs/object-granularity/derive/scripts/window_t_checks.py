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

# W5. Within one tick (exact rationals; CORROBORATION of the statement proved by hand in 6.3).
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

print()
n_pass = sum(1 for _, k, _ in results if k)
print(f"{n_pass} of {len(results)} PASS")
