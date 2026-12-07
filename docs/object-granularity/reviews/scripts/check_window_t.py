# -*- coding: utf-8 -*-
"""CHECK-WINDOW-T: independent recomputation of DERIVE-WINDOW-T (WT-0 to WT-7).

Written by the checker, not copied from the deriver's script. Exact arithmetic
(sympy, Python fractions) for every line that carries a verdict; lines marked
CORROBORATION run on random members of a class and carry nothing; one line at
50 digits (mpmath) is marked CORROBORATION.

Run: python -I -B -X utf8 check_window_t.py
"""
import random
from fractions import Fraction as Fr

import sympy as sp
import mpmath as mp

out = []


def check(tag, ok, note=""):
    out.append((tag, bool(ok)))
    print(f"{tag}: {'PASS' if ok else 'FAIL'}  {note}")


def info(tag, note):
    print(f"{tag}: INFO  {note}")


hbar, h, kap, t, T, E0, sig, c, f, g, M, tA = sp.symbols(
    "hbar h kappa t T E0 sigma c f gamma M tA", positive=True)
phi, phiP, phiO, phi_i, phi_j, k_i, k_j = sp.symbols(
    "phi phi_P phi_O phi_i phi_j kappa_i kappa_j", positive=True)

# ---------------------------------------------------------------- WT-0
check("V0a", sp.simplify(sp.pi / 2 * hbar - (2 * sp.pi * hbar) / 4) == 0, "(pi/2) hbar = h/4")
check("V0b", sp.simplify(sp.pi / 4 * hbar - (2 * sp.pi * hbar) / 8) == 0, "(pi/4) hbar = h/8")
# duo(Q, a, a + D): equal shares at a and a + D; |A(0,t)| = |cos(D t/2)|, first zero pi/D; E = Q (a + D/2)
Q, a, D = sp.symbols("Q a D", positive=True)
tz = sp.pi / D
check("V0c", sp.simplify(sp.cos(D * tz / 2)) == 0, "duo's pairing vanishes at pi/D")
check("V0d", sp.simplify(Q * (0 + D / 2) * tz - sp.pi / 2 * Q) == 0,
      "duo(Q, 0, D): E*t = (pi/2) Q exactly (the floor attained, lower frequency 0)")
check("V0e", sp.simplify(Q * (a + D / 2) * tz - sp.pi / 2 * Q - Q * a * sp.pi / D) == 0,
      "duo(Q, a, a+D), a > 0: E*t = (pi/2)Q + pi Q a/D > (pi/2) Q (strict above the floor)")
# REG-IN: light-path pair, modes (0, 0) and (W, W/C) on one axis, step x = -C t (on the boundary):
# phase of the second mode W t - (W/C) x = 2 W t; zero at 2 W t = pi; E = Q W/2; E t = (pi/4) Q.
W, C = sp.symbols("W C", positive=True)
tin = sp.pi / (2 * W)
check("V0f", sp.simplify(Q * W / 2 * tin - sp.pi / 4 * Q) == 0,
      "REG-IN attained: the light-path pair has E*t = (pi/4) Q at its zero (kappa = pi/4)")
# lower end of REG-IN: theta_j = w_j t - k_j.x in [0, 2 w_j t] inside or on the boundary;
# a zero needs mean(theta) >= pi/2 (the pi/2 lemma), mean(theta) <= 2 (E/Q) t, so E t >= (pi/4) Q.
mp.mp.dps = 50
okml = all(mp.cos(x) >= 1 - (2 / mp.pi) * (x + mp.sin(x)) - mp.mpf(10) ** -45
           for x in [mp.mpf(i) / 97 for i in range(0, 3000)])
check("V0g", okml, "CORROBORATION (50 digits, 3000 points on [0, 30.9]): cos x >= 1 - (2/pi)(x + sin x), the lemma behind kappa")

# ---------------------------------------------------------------- WT-2, WT-3
tk = sp.symbols("t1:6", positive=True)
ph = sp.symbols("p1:6", positive=True)
Twin = sum(ph[i] * tk[i] for i in range(5))
check("V1a", sp.simplify(Twin.subs({ph[i]: phi for i in range(5)}) - phi * sum(tk)) == 0,
      "a stretch of whole ticks on O's clock: sum_k phi_O(k) t_k; phi * sum t_k at a constant rate")
info("V1b", "phi_O(k) must be O's MEAN rate over tick k when the rate changes inside a tick "
     "(the reading on O's clock of tick k is the integral of phi over it): DERIVE-SHARED-TICK-2 7.1 (a)'s rho-bar")

# ---------------------------------------------------------------- WT-4 (a)
epsA = kap * hbar / t                     # one floor in A's units, one kappa
eps_own = epsA / phi
check("V2a", sp.simplify(phi * (kap * hbar / (phi * t)) - kap * hbar / t) == 0 and
      sp.diff(phi * (kap * hbar / (phi * t)), phi) == 0,
      "(a): phi_l * eps_l = kappa*hbar/t, the same for every member of one kappa")
check("V2b", sp.simplify(eps_own.subs(phi, f / g) - kap * hbar / t * g / f) == 0,
      "(a): own floor = (kappa*hbar/t) * gamma/f, the factor of moving_observer_reads")
check("V2c", sp.simplify(eps_own.subs(phi, f / g) / (M * g / f) - kap * hbar / (t * M)) == 0,
      "(a): eps_O over the amount O's law holds (A3.3, M*gamma/f) is one number, kappa*hbar/(t*M)")
check("V2d", sp.simplify((phiO / phiP) * (epsA / phiO) - epsA / phiP) == 0,
      "(a): P reads O's floor as (phi_O/phi_P) eps_O = eps_P")
# two registration readings among the members: one floor in A's units fails unless kappa_i = kappa_j
check("V2e", sp.simplify(k_i * hbar / t - k_j * hbar / t) != 0,
      "(a) with members of two readings (kappa_i != kappa_j): phi_i eps_i - phi_j eps_j = (kappa_i - kappa_j) hbar/t != 0; "
      "'one floor in A's units' needs one kappa (the condition EA-1's Fix C7 carries)")
# the edge
lhs = E0 * sig * c / phiP - kap * hbar / (phiP * t)
check("V3a", sp.simplify(lhs - (E0 * sig * c - kap * hbar / t) / phiP) == 0,
      "the edge E0*sigma*c >= kappa*hbar/t holds no receiver clock rate")
sig_edge = sp.solve(sp.Eq(E0 * sig * c, kap * hbar / t), sig)[0]
check("V3b", sp.simplify(sig_edge - kap * hbar / (E0 * t * c)) == 0 and sp.diff(sig_edge, c) != 0,
      "the edge's sender clock rate kappa*hbar/(E0 t c_P) holds the receiver's direction factor: "
      "one surface for receivers on a platform (c_P = 1) only; a receiver in motion has its own")
check("V3c", sp.diff(sig_edge, E0) != 0, "the edge depends on E0: 'for light of every frequency' stops holding")

# ---------------------------------------------------------------- WT-4 (c) exclusion
e_i, e_j = sp.symbols("e_i e_j", positive=True)
sol = sp.solve([sp.Eq(e_i, e_j), sp.Eq(phi_i * e_i, phi_j * e_j)], [e_j, phi_j], dict=True)
check("V4a", len(sol) == 1 and sp.simplify(sol[0][phi_j] - phi_i) == 0,
      "one own floor and one floor in A's units together force phi_i = phi_j (any kappa)")

# ---------------------------------------------------------------- WT-5 (i): within one tick
random.seed(6122026)
ok5, n5 = True, 0
for _ in range(3000):
    umin = Fr(random.randint(1, 30), random.randint(1, 30))
    umax = umin * Fr(random.randint(101, 900), 100)
    # varying clock rates as an instance: u_k = phi_O(k) t_k, any sequence in [umin, umax]
    u = [umin + (umax - umin) * Fr(random.randint(0, 997), 997) for _ in range(300)]
    Ts = umin * Fr(random.randint(1, 20000), 100)
    s, hit = Fr(0), None
    for x in u:
        s += x
        if s >= Ts:
            hit = s
            break
    if hit is None:
        continue
    n5 += 1
    ok5 = ok5 and Ts <= hit < Ts + umax
check("V5a", ok5 and n5 > 2000,
      f"CORROBORATION ({n5} cases, exact): the first stretch of increments u_k = phi_O(k) t_k reaching T* lies in [T*, T* + max u)")
# the stretch just below T*: T* - umax < s_{n-1} < T* (the other realisation of 'within one tick')
ok5b, n5b = True, 0
for _ in range(3000):
    umin = Fr(random.randint(1, 30), random.randint(1, 30))
    umax = umin * Fr(random.randint(101, 900), 100)
    u = [umin + (umax - umin) * Fr(random.randint(0, 997), 997) for _ in range(300)]
    Ts = umin * Fr(random.randint(101, 20000), 100)
    s, prev = Fr(0), Fr(0)
    for x in u:
        if s + x > Ts:
            break
        s += x
    else:
        continue
    n5b += 1
    ok5b = ok5b and (Ts - umax < s <= Ts)
check("V5b", ok5b and n5b > 2000,
      f"CORROBORATION ({n5b} cases, exact): the last stretch not above T* lies in (T* - max u, T*]: "
      "the one-sided bracket T* <= T_O is a reading (the first stretch reaching T*), not forced")

# ---------------------------------------------------------------- WT-5: the supremum is not strict (a general counterexample)
Ts_, ph_ = sp.symbols("Tstar phi", positive=True)
m = sp.symbols("m", integer=True, positive=True)
tick_m = (Ts_ / ph_) * (1 - sp.Integer(1) / m)          # blocks of two equal ticks, m = 2, 3, ...
s1 = ph_ * tick_m
s2 = 2 * ph_ * tick_m
tmax_ = Ts_ / ph_                                        # sup of the ticks, not attained
tmin_ = Ts_ / (2 * ph_)                                  # every tick >= tmin (m >= 2)
cond = sp.simplify(Ts_ - s1) > 0                         # s1 < T*
check("V6a", sp.simplify(Ts_ - s1 - Ts_ / m) == 0 and sp.simplify(s2 - Ts_ - Ts_ * (m - 2) / m) == 0,
      "block m: s1 = T*(1 - 1/m) < T*, s2 = T* + T*(m-2)/m >= T* (m >= 2): the window from block m is s2")
lim = sp.limit(s2, m, sp.oo)
check("V6b", sp.simplify(lim - (Ts_ + ph_ * tmax_)) == 0 and sp.simplify(Ts_ + ph_ * tmax_ - s2 - 2 * Ts_ / m) == 0,
      "every window is < T* + phi*tmax, and their supremum EQUALS T* + phi*tmax: "
      "T_O < T* + phi*tmax and kappa*hbar/(T* + phi*tmax) < eps_O fail at the supremum (each holds with <=)")
check("V6c", sp.simplify(tick_m.subs(m, 2) - tmin_) == 0 and sp.simplify(tmax_ - tick_m - Ts_ / (ph_ * m)) == 0,
      "the class meets the card's hypotheses: tmin = T*/(2 phi) <= t_k < tmax = T*/phi, for every phi, T* > 0")

# ---------------------------------------------------------------- WT-6: J-cross (product) at the literal reading
# members duo(Q_l, a_l, a_l + W_l) at clock rates phi_l (A's units): own first zero (A's time) pi/(W_l phi_l)
mem = [(sp.Rational(3, 2), sp.Rational(7, 3), sp.Rational(2, 3)),    # (a_l, W_l, phi_l)
       (sp.Integer(0), sp.Rational(5, 2), sp.Rational(1, 2)),
       (sp.Rational(1, 5), sp.Integer(4), sp.Rational(1, 3)),
       (sp.Integer(2), sp.Rational(9, 7), sp.Rational(5, 4))]
zeros = [sp.pi / (Wl * pl) for (al, Wl, pl) in mem]
tk_ = min(zeros, key=lambda z: float(z))
i0 = zeros.index(tk_)
mods = [sp.Abs(sp.cos(Wl * pl * tk_ / 2)) for (al, Wl, pl) in mem]
check("V7a", sp.simplify(mods[i0]) == 0 and all(sp.simplify(mods[i]) != 0 for i in range(4) if i != i0),
      "J-cross: the joint pure-time zero is the earliest member zero, min_l pi/(W_l phi_l); every other member's pairing is not zero there")
EA = [pl * (al + Wl / 2) * hbar for (al, Wl, pl) in mem]        # phi_l E_l, Q_l = hbar
floor_ev = sp.pi / 2 * hbar / tk_
check("V7b", sp.simplify(EA[i0] - floor_ev) > 0,
      "the registered member here has lower frequency a > 0: its energy in A's units is strictly above (pi/2)hbar/t_k; "
      "'the largest energy among them' needs members at their floors (lower frequency 0), as WT-6 states")
# in J-cross the tick is at most every member's own least step in A's units, O's own included
check("V7c", all(sp.simplify(z - tk_) >= 0 for z in zeros),
      "J-cross: t_k <= mu_l/phi_l for every member; with O a member with a zero, phi_O t_k <= mu_O: T_O <= mu_O on O's own clock")

# ---------------------------------------------------------------- J-plus: a general class with no joint zero (2.6 on J_U at eta = 0)
cB = sp.symbols("c_B", positive=True)
u = sp.symbols("u")
poly = sp.expand((1 - cB) * (1 + u) / 2 + cB * (1 + u ** 2) / 2)      # common factor e^{-i a t} dropped
roots = sp.solve(sp.Eq(poly, 0), u)
check("V8a", sp.simplify(sp.prod(roots) - 1 / cB) == 0,
      "J+ of duo(a, a+W) and duo(a, a+2W), shares 1-c and c: the zero condition c u^2 + (1-c) u + 1 = 0, roots' product 1/c > 1")
# complex roots: modulus sqrt(1/c) != 1; real roots: u = -1 and u = 1 are not roots for 0 < c < 1
check("V8b", sp.simplify(poly.subs(u, -1) - cB) == 0 and sp.simplify(poly.subs(u, 1) - 1) == 0,
      "u = -1 gives c != 0, u = 1 gives 1 != 0: no root on |u| = 1 for any 0 < c < 1")
th = sp.symbols("theta", real=True)
for cv in [sp.Rational(1, 2), sp.Rational(1, 7), sp.Rational(9, 10)]:
    expr = sp.simplify(sp.expand(sp.Abs(poly.subs(cB, cv).subs(u, sp.exp(sp.I * th))) ** 2).rewrite(sp.cos))
    mn = min(float(expr.subs(th, sp.Rational(j, 1000) * 2 * sp.pi)) for j in range(1000))
    check(f"V8c[{cv}]", mn > 1e-3, f"CORROBORATION: min over a grid of |p_U|^2 = {mn:.6g} > 0 (c = {cv}): J+ never zero")
info("V8d", "so, at the literal reading, J+ with zero wavenumbers holds overlap sets with no passing joint step: "
     "registry 2.6 read on J_U is there a constraint on which bodies share an overlap set, not a consequence")

# ---------------------------------------------------------------- QM-P in J+: a member that never registers moves the tick and decides who registers
w = sp.symbols("w", positive=True)
v = sp.exp(-sp.I * w * t)
pA = (1 + v ** 2) / 2                       # A: modes 0 and 2w
pB = v                                      # B: one frequency w (pairing modulus 1: never zero)
pU = sp.Rational(1, 2) * pA + sp.Rational(1, 2) * pB
check("V9a", sp.simplify(pU - (1 + v) ** 2 / 4) == 0, "J+ of A (0, 2w) and B (w), equal action: p_U = (1 + v)^2/4")
check("V9b", sp.simplify(pA.subs(t, sp.pi / (2 * w))) == 0 and sp.simplify(pU.subs(t, sp.pi / w)) == 0
      and sp.simplify(pA.subs(t, sp.pi / w) - 1) == 0,
      "A alone ticks at pi/(2w); with B the joint zero is at pi/w (v = -1), where A's pairing is 1: "
      "B, never registered, moves U's tick and on R1 A is never registered (A's zeros are odd multiples of pi/(2w), the joint zeros odd multiples of pi/w)")
info("V9c", "so QM-P (timing untouched by systems not coupled) stops in (a) in J+ as in J-cross: the event times are J_U's in every composition")

# ---------------------------------------------------------------- K14 at the literal reading (eta = 0) against eta = 1/2
Wk = sp.symbols("W_k", positive=True)
own0 = sp.pi / Wk
joint0 = sp.pi / Wk                                     # J-cross of N identical duo(0, W): min of equal zeros
check("V10a", sp.simplify(own0 / joint0 - 1) == 0,
      "eta = 0: N identical duo(0, W) in J-cross: own least step = one joint tick: NEAREST on J_U and on own waves coexist")
own_h = 2 * sp.acos(sp.Rational(1, 2)) / Wk
joint_h2 = 2 * sp.acos(2 ** sp.Rational(-1, 2)) / Wk
check("V10b", sp.simplify(own_h / joint_h2 - sp.Rational(4, 3)) == 0,
      "eta = 1/2, N = 2: own/joint = 4/3, not whole (DERIVE-SHARED-TICK-2 Fix C6's statement): it is an eta = 1/2 statement")

# ---------------------------------------------------------------- msg_1473's senses
nu = sp.symbols("nu", positive=True)        # a clock of one make, one own rate (ONE-RATE)
check("V11a", sp.diff((epsA / phi) / nu, phi) != 0,
      "(a): eps_O / nu_O (a clock of one make) depends on phi_O: (a) does not meet DERIVE-EPSILON-FLOOR 7.4's sense")
check("V11b", sp.simplify((epsA / phi) * (phi * t) - kap * hbar) == 0,
      "(a): eps_O times O's clock reading of the shared stretch is kappa*hbar: eps varies as the inverse of that reading")

# ---------------------------------------------------------------- W3 (EDGE-CLOCK's P-ID) on OE-2
tauA = sp.symbols("tau_A", positive=True)
TPB = phiP * tauA
s_share = sig * c / phiP
check("V12a", sp.simplify(s_share * TPB - sig * c * tauA) == 0,
      "EDGE-CLOCK (P): s * T_PB = sigma*c*tau_A: P's clock rate cancels (recomputed); under P-ID T_O = phi_O tau_A")
info("V12b", "on OE-1 and OE-2, WT-5 (i) applies with T* := phi_O tau_A: W3's window holds within one tick as (b)'s does")

# ---------------------------------------------------------------- point 8 (msg_1489): (a) and (b) together
# (b) read as a second comparison, the registered wave against the actual earlier configuration when that is a
# different wave: the two-wave pairing A_AB(X) = sum_j conj(cB_j) cA_j e^{-i phase_j(X)} / sqrt(Q_A Q_B)
# (COLLAPSE-DOMAIN C-c, R4.3). Waves on disjoint modes have A_AB = 0 at every step, the zero step included:
# that comparison alone asks no time at all.
x_, t_ = sp.symbols("x t_", real=True)
cA = {1: sp.Rational(1, 2), 2: sp.Rational(1, 2)}            # wave before: modes 1 and 2
cBw = {3: sp.Rational(1, 2), 4: sp.Rational(1, 2)}           # wave after: modes 3 and 4
AAB = sum(sp.conjugate(cBw.get(j, 0)) * cA.get(j, 0) * sp.exp(-sp.I * j * t_) for j in range(1, 5))
check("V13a", sp.simplify(AAB) == 0,
      "two different waves on disjoint modes: the two-wave pairing is zero at every step, zero time included: "
      "(b) alone, where the wave changed, gives no floor; (a) ('It is (a)') keeps the self-pairing and WT-0's floor")
# with (a) in force beside (b), the set of registrations is the intersection of the two passing sets:
# the floor (an infimum over a smaller set) can only rise.
S_a = {Fr(1), Fr(2), Fr(5)}          # toy energies passing (a) within T (illustration of the set relation only)
S_ab = {Fr(2), Fr(5)}                # those that also pass (b)
check("V13b", S_ab <= S_a and min(S_ab) >= min(S_a),
      "a second condition removes registrations, never adds: inf over the smaller set >= inf over the larger (eps_O can only rise)")

print()
n_ok = sum(1 for _, k in out if k)
print(f"{n_ok} of {len(out)} PASS")
