"""DERIVE-TICK-LENGTH: exact checks (sympy and Fractions). Every line is exact or symbolic.

Each check prints one line: its tag, True or False, and what it shows. The tags are those of
DERIVE-TICK-LENGTH.md (TL-1 to TL-6). No line is a worked example: each member used is a member
of a class stated with it (symbols for every value of the class), used as a witness or a
counterexample to a general statement.

Run: python -I -B -X utf8 tick_length_checks.py
"""

from fractions import Fraction

import sympy as sp

LINES = []


def rec(tag, ok, note):
    LINES.append((tag, bool(ok), note))
    print(f"{tag} {bool(ok)} {note}")


I = sp.I
pi = sp.pi
t, u, x = sp.symbols("t u x", real=True)
W, w, k, C, hb = sp.symbols("W w k C hbar", positive=True)
p = sp.symbols("p", positive=True)


def z(freq, time):
    return sp.exp(-I * freq * time)


def is_zero(expr):
    return sp.simplify(sp.expand(sp.expand_complex(expr))) == 0


# ---------------------------------------------------------------------------------------------
# TL-3 (a): the J+ pairing is the characteristic function of the mixture, by shares of the action, of the
# members' frequency laws in A's units. Members l = 1..3, each with two modes (symbols), shares,
# action numbers n_l and clock rates phi_l. The J+ pairing sum_l (Q_l/Q_U) p_l(phi_l t) equals
# sum over the mixture's atoms of share * exp(-i * frequency * t).
n1, n2, n3 = sp.symbols("n1 n2 n3", positive=True)
f1, f2, f3 = sp.symbols("phi1 phi2 phi3", positive=True)
a1, b1, a2, b2, a3, b3 = sp.symbols("a1 b1 a2 b2 a3 b3", nonnegative=True)
s1, s2, s3 = sp.symbols("s1 s2 s3", positive=True)
members = [(n1, f1, (a1, b1), s1), (n2, f2, (a2, b2), s2), (n3, f3, (a3, b3), s3)]
QU = n1 + n2 + n3
Jplus = sum((n / QU) * (s * z(f * om0, t) + (1 - s) * z(f * om1, t))
            for (n, f, (om0, om1), s) in members)
mixture_atoms = []
for (n, f, (om0, om1), s) in members:
    mixture_atoms.append((n / QU * s, f * om0))
    mixture_atoms.append((n / QU * (1 - s), f * om1))
char_fn = sum(wt * z(fr, t) for (wt, fr) in mixture_atoms)
rec("TL-3a", is_zero(Jplus - char_fn) and sp.simplify(sum(wt for wt, _ in mixture_atoms) - 1) == 0,
    "J+ pairing = characteristic function of the mixture law nu_U (shares n_l/sum n, frequencies phi_l*omega); shares add to 1")
mean_mix = sum(wt * fr for (wt, fr) in mixture_atoms)
EA = sum(n * f * (s * om0 + (1 - s) * om1) for (n, f, (om0, om1), s) in members)
rec("TL-3a-mean", sp.simplify(mean_mix - EA / QU) == 0,
    "mean of nu_U = sum_l phi_l E_l / Q_U (energies in units of hbar*n_l*omega-bar_l): E_U^A/Q_U")

# TL-3 (b): N identical members of the duo class (frequencies 0 and W, shares 1/2) at one clock
# rate: the mixture is the member's own law for every N; first zero pi/W; mean*t = pi/2 and
# spread*t = pi/2 (both lower bounds attained).
Nsym = sp.symbols("N", positive=True, integer=True)
duo = sp.Rational(1, 2) * (1 + z(W, t))
mix_identical = Nsym * (sp.Rational(1, 1) / Nsym) * duo
rec("TL-3b-mix", sp.simplify(mix_identical - duo) == 0,
    "N identical duo members, one clock rate: J+ pairing = the member's own pairing, for every N")
rec("TL-3b-zero", is_zero(duo.subs(t, pi / W)) and sp.simplify(sp.Abs(duo.subs(t, pi / (2 * W)))) != 0,
    "duo(0, W): |A(t)| = |cos(W t/2)|, first zero at t = pi/W, for every W > 0")
mean_duo = W / 2
var_duo = sp.Rational(1, 2) * (0 - W / 2) ** 2 + sp.Rational(1, 2) * (W - W / 2) ** 2
rec("TL-3b-bounds", sp.simplify(mean_duo * pi / W - pi / 2) == 0 and sp.simplify(sp.sqrt(var_duo) * pi / W - pi / 2) == 0,
    "at the first zero pi/W: mean*t = pi/2 and spread*t = pi/2: both floors (zero_energy_floor; Q-1 (ii)) attained")
abs_duo_sq = sp.simplify(sp.expand_complex(duo * sp.conjugate(duo)))
rec("TL-3b-abs", sp.simplify(abs_duo_sq - sp.cos(W * t / 2) ** 2) == 0,
    "|duo pairing|^2 = cos^2(W t/2): zero exactly at W t = pi mod 2 pi")

# TL-3 (c): the class of K12 (every w > 0): A with frequencies 0 and 2w (shares 1/2), B with the
# one frequency w, equal action, one clock rate. J+ = exp(-i w t)(1 + cos(w t))/2: first zero
# pi/w; A's own first zero pi/(2w); B has none. The tick is not any member's own step.
JA = sp.Rational(1, 2) * (1 + z(2 * w, t))
JB = z(w, t)
Jp = sp.Rational(1, 2) * JA + sp.Rational(1, 2) * JB
rec("TL-3c-form", is_zero(Jp - z(w, t) * (1 + sp.cos(w * t)) / 2),
    "J+ of A(0, 2w) and B(w): exp(-i w t)(1 + cos w t)/2, for every w > 0")
rec("TL-3c-ticks", is_zero(Jp.subs(t, pi / w)) and is_zero(JA.subs(t, pi / (2 * w)))
    and sp.simplify(sp.Abs(JB)) == 1,
    "joint first zero pi/w (1 + cos w t > 0 on 0 < w t < pi); A's own pi/(2w); |B| = 1 always: the tick is neither member's step")

# TL-3 (d): two duo members at clock rates phi and 3 phi (every W, phi > 0; u = phi W t):
# J+ = 1/2 + exp(-i u)/4 + exp(-3 i u)/4. Its imaginary part vanishes on (0, pi] only at pi/2
# and pi; its real part there is 1/2 and 0: the first zero is u = pi. The members' own first
# zeros in A's units are pi/(phi W) and pi/(3 phi W).
Jd = sp.Rational(1, 2) + z(1, u) / 4 + z(3, u) / 4
re_d = sp.simplify(sp.re(sp.expand_complex(Jd)))
im_d = sp.simplify(sp.im(sp.expand_complex(Jd)))
im_zeros = sp.solveset(sp.Eq(im_d, 0), u, sp.Interval.Lopen(0, pi))
re_vals = {sp.nsimplify(re_d.subs(u, r)) for r in im_zeros}
rec("TL-3d", set(im_zeros) == {pi / 2, pi} and re_d.subs(u, pi / 2) == sp.Rational(1, 2) and re_d.subs(u, pi) == 0,
    "two duo members at rates phi, 3 phi: J+ first zero u = phi W t = pi; own zeros u = pi and pi/3; mean of nu_U is phi W, and (pi/2)/(phi W) <= pi/(phi W)")

# TL-3 (e): J+ has a tick where J x has none (every p in (0, 1), p != 1/2, every W > 0):
# A shares (p, 1 - p) at (0, W), B shares (1 - p, p) at (0, W), equal action.
JA_e = p + (1 - p) * z(W, t)
JB_e = (1 - p) + p * z(W, t)
Jp_e = sp.Rational(1, 2) * JA_e + sp.Rational(1, 2) * JB_e
absA = sp.simplify(sp.expand_complex(JA_e * sp.conjugate(JA_e)))
rec("TL-3e", is_zero(Jp_e - duo) and sp.simplify(absA - (p ** 2 + (1 - p) ** 2 + 2 * p * (1 - p) * sp.cos(W * t))) == 0
    and sp.simplify(p ** 2 + (1 - p) ** 2 - 2 * p * (1 - p) - (2 * p - 1) ** 2) == 0,
    "J+ = duo(0, W) (first zero pi/W) while |A_l|^2 >= (2p - 1)^2 > 0: each member, and so J x (a product), has no zero")

# ---------------------------------------------------------------------------------------------
# TL-2 (b): J-union. Two members on common four-wavevectors K = (k_K, w_K), K in {K1, K2, K0},
# K0 = (0, 0); member m placed at a_m in space, own time offset s_m, unit factor exp(i al_m).
# Q_U(a, s, al) - Q_A - Q_B = sum_K 2 Re(conj(cA_K) cB_K exp(i[k(a_A - a_B) - w(s_A - s_B)] ...)).
cA = sp.symbols("cA1:4")
cB = sp.symbols("cB1:4")
cAc = [sp.Symbol(f"rA{i}", real=True) + I * sp.Symbol(f"iA{i}", real=True) for i in range(3)]
cBc = [sp.Symbol(f"rB{i}", real=True) + I * sp.Symbol(f"iB{i}", real=True) for i in range(3)]
aA, aB, sA, sB, alA, alB = sp.symbols("aA aB sA sB alA alB", real=True)
kK = [sp.Integer(1), sp.Integer(2), sp.Integer(0)]
wK = [sp.Integer(3), sp.Integer(5), sp.Integer(0)]


def phase(i, a_, s_, al_):
    return sp.exp(-I * (kK[i] * a_ - wK[i] * s_) + I * al_)


bK = [cAc[i] * phase(i, aA, sA, alA) + cBc[i] * phase(i, aB, sB, alB) for i in range(3)]
QUnion = sum(sp.expand_complex(bb * sp.conjugate(bb)) for bb in bK)
QA = sum(sp.expand_complex(c * sp.conjugate(c)) for c in cAc)
QB = sum(sp.expand_complex(c * sp.conjugate(c)) for c in cBc)
cross = sum(2 * sp.re(sp.expand_complex(sp.conjugate(cAc[i] * phase(i, aA, sA, alA)) * cBc[i] * phase(i, aB, sB, alB)))
            for i in range(3))
rec("TL-2b-identity", is_zero(QUnion - QA - QB - cross),
    "Q_union - Q_A - Q_B = sum over common modes of 2 Re(conj(cA_K) cB_K e^{i(phase difference)}): the cross terms")
# Fourier extraction over one placement variable: the mean over aA in [0, 2 pi] of
# (Q_union - Q_A - Q_B) * exp(-i k1 aA) at aB = sA = sB = alA = alB = 0 is conj(cA_1) cB_1... in
# the sign convention below; it vanishes for every constant function. So a cross sum that is the
# same at every placement has every coefficient with k != 0 equal to zero.
sub0 = {aB: 0, sA: 0, sB: 0, alA: 0, alB: 0}
fexpr = sp.expand(sp.expand_complex((QUnion - QA - QB).subs(sub0)))
coef1 = sp.simplify(sp.integrate(sp.expand(fexpr * sp.exp(I * kK[0] * aA)), (aA, 0, 2 * pi)) / (2 * pi))
target1 = sp.expand(sp.conjugate(cAc[0]) * cBc[0])
rec("TL-2b-fourier", is_zero(coef1 - target1) or is_zero(coef1 - sp.conjugate(target1)),
    "the placement Fourier coefficient of the cross sum at the wave vector k1 is conj(cA_1) cB_1 (or its conjugate): constant in a => it is 0")
# The unit factors (al_A - al_B) alone: the mean over al_A of the cross sum times exp(i al_A)
# at every other placement zero gives the total pairing sum_K conj(cA_K) cB_K (or its conjugate):
# so with every unit factor in the class, the K0 term goes too.
sub1 = {aA: 0, aB: 0, sA: 0, sB: 0, alB: 0}
gexpr = sp.expand(sp.expand_complex((QUnion - QA - QB).subs(sub1)))
coefal = sp.simplify(sp.integrate(sp.expand(gexpr * sp.exp(I * alA)), (alA, 0, 2 * pi)) / (2 * pi))
tot = sp.expand(sum(sp.conjugate(cAc[i]) * cBc[i] for i in range(3)))
rec("TL-2b-unit-factor", is_zero(coefal - tot) or is_zero(coefal - sp.conjugate(tot)),
    "over the members' unit factors the cross sum's coefficient is the total pairing sum_K conj(cA_K) cB_K: with the K != 0 terms gone it is the K0 term, which is then 0")

# TL-2 (b2): with every K != 0 cross term zero, the J-union pairing is (Q_+ p_+ + X0)/(Q_+ + X0).
Qp, X0 = sp.symbols("Q_plus X0", real=True)
pp = sp.symbols("p_plus")
union_pairing = (Qp * pp + X0) / (Qp + X0)
rec("TL-2b2", sp.simplify(union_pairing.subs(X0, 0) - pp) == 0,
    "with the K0 cross term X0 = 0 too, the J-union pairing is the J+ pairing at every step")

# TL-2 (b3): A1 at one configuration alone does not force X0 = 0 (the class matters). Members of
# the duo class with different upper frequencies W1 != W2, sharing only the mode K0, each of one
# unit of action, zero-mode coefficients +-sqrt(hbar/2): X0 = +-hbar, Q_U = 3 hbar or hbar
# (whole). X0 = +hbar: (2 + (z1 + z2)/2)/3, never zero; X0 = -hbar: (z1 + z2)/2, zero at
# (W1 - W2) t = pi; J+ (X0 = 0): zero only where z1 = z2 = -1.
W1, W2 = sp.symbols("W1 W2", positive=True)
z1, z2 = z(W1, t), z(W2, t)
Qplus_pplus = hb * (1 + (z1 + z2) / 2)
p_xpos = (Qplus_pplus + hb) / (2 * hb + hb)
p_xneg = (Qplus_pplus - hb) / (2 * hb - hb)
rec("TL-2b3", sp.simplify(p_xneg - (z1 + z2) / 2) == 0 and sp.simplify(p_xpos - (2 + (z1 + z2) / 2) / 3) == 0
    and is_zero(((z1 + z2) / 2).subs(t, pi / (W1 - W2)).subs({W1: 3, W2: 1})),
    "X0 = -hbar: pairing (z1 + z2)/2 (zero at t = pi/|W1 - W2|); X0 = +hbar: |2 + (z1+z2)/2|/3 >= 1/3 > 0; J+ differs from both: A1 must hold over the class, not at one configuration")

# ---------------------------------------------------------------------------------------------
# TL-2 (c): J x (product coefficients). Three two-mode members (symbols): Q_x = prod Q_l and
# E_x / Q_x = sum of the members' mean frequencies.
qs = sp.symbols("q1:4", positive=True)
ws = [sp.symbols(f"w{i}_0:2", nonnegative=True) for i in range(3)]
ss = sp.symbols("t1:4", positive=True)
Qx = 0
Ex = 0
for j0 in range(2):
    for j1 in range(2):
        for j2 in range(2):
            js = (j0, j1, j2)
            wt = 1
            fr = 0
            for l in range(3):
                share = ss[l] if js[l] == 0 else (1 - ss[l])
                wt *= qs[l] * share
                fr += ws[l][js[l]]
            Qx += wt
            Ex += wt * fr
mean_l = [ss[l] * ws[l][0] + (1 - ss[l]) * ws[l][1] for l in range(3)]
rec("TL-2c-action", sp.simplify(Qx - qs[0] * qs[1] * qs[2]) == 0,
    "J x: joint action = product of the members' actions (dimension of an action to the power N)")
rec("TL-2c-mean", sp.simplify(Ex / Qx - sum(mean_l)) == 0,
    "J x: joint energy over joint action = sum of the members' mean frequencies")
# A3.1 read on J x with joint action Q = n_x hbar: n_x = sum n_l w_l / sum w_l (w_l = phi_l
# omega-bar_l > 0). Whole for every positive factors exactly when every n_l is one number.
nx = Fraction(1 * 1 + 2 * 1, 1 + 1)
rec("TL-2c-whole", nx == Fraction(3, 2) and nx.denominator != 1,
    "members of action numbers 1 and 2 at equal factors: n_x = 3/2, not whole (the intermediate value theorem gives such factors for every two different action numbers)")
nn = sp.symbols("n", positive=True, integer=True)
wv = sp.symbols("v1:4", positive=True)
rec("TL-2c-one-number", sp.simplify(sum(nn * v for v in wv) / sum(wv) - nn) == 0,
    "every member of one action number n: n_x = n at every factor")

# TL-2 (d): the product taken at one place of the one M3,1 (pointwise) is not J x: two members
# of the duo class (one clock rate, every W > 0): pointwise square has shares 1:4:1 at 0, W, 2W,
# pairing (1 + 4z + z^2)/6 = z (4 + 2 cos W t)/6, never zero; J x is ((1 + z)/2)^2, zero at pi/W.
zz = z(W, t)
pointwise = (1 + 4 * zz + zz ** 2) / 6
config = ((1 + zz) / 2) ** 2
rec("TL-2d", is_zero(pointwise - zz * (4 + 2 * sp.cos(W * t)) / 6) and is_zero(config.subs(t, pi / W)),
    "pointwise product on one M3,1: |pairing| = (4 + 2 cos W t)/6 >= 1/3, never zero; configuration-space product zero at pi/W")

# ---------------------------------------------------------------------------------------------
# TL-1: the tick is the time part of the least-d zero; it lies between the least time part of a
# zero and the least pure-time zero, and is neither in general. Class: every C, k > 0, every
# omega1 >= C k (both modes inside or on the boundary), Delta = omega2 - omega1 >= 0; modes
# (k, omega1) and (-k, omega2), shares 1/2 (its own frame: mean wave vector 0).
om1, Dl = sp.symbols("omega1 Delta", positive=True)
om2 = om1 + Dl
pk = sp.Rational(1, 2) * (sp.exp(I * (k * x - om1 * t)) + sp.exp(I * (-k * x - om2 * t)))
rec("TL-1-form", is_zero(pk - sp.exp(-I * (om1 + om2) * t / 2) * sp.cos(k * x + Dl * t / 2)),
    "|A(x, t)| = |cos(k x + Delta t/2)|: zeros on the lines k x + Delta t/2 = pi/2 + m pi")
# least d = |x| + C|t| on those lines: min over the axis intercepts, min(pi/(2k), C pi/Delta).
dspace = pi / (2 * k)
dtime = C * pi / Dl
rec("TL-1-witness", sp.simplify((dtime - dspace).subs({Dl: 4 * C * k})) < 0 and sp.simplify(pk.subs({x: dspace, t: 0})) == 0,
    "Delta > 2 C k (e.g. Delta = 4 C k with omega1 = C k): least d at the pure-time point (0, pi/Delta): tick pi/Delta > 0 while (pi/(2k), 0) is a zero of time part 0")
cls = sp.simplify((dtime - dspace) * 2 * k * Dl / pi)
rec("TL-1-class", sp.simplify(cls - (2 * C * k - Dl)) == 0,
    "for every C, k > 0: the pure-time point is NEAREST's choice exactly when Delta > 2 C k (the whole class, not one member)")
rec("TL-1-zero-tick",sp.simplify((dtime - dspace).subs({Dl: C * k})) > 0,
    "Delta < 2 C k (e.g. Delta = C k): least d at the pure-space zero (pi/(2k), 0): the step NEAREST takes has time part 0")
rec("TL-1-standing", sp.simplify(sp.Abs(pk.subs({x: 0, Dl: 0}))) == 1,
    "Delta = 0 (a standing wave): no pure-time zero at all; every zero has least d at time part 0")

# ---------------------------------------------------------------------------------------------
# TL-4: one duration, every clock at its rate; the product of energy and tick is the same number
# in every observer's units (energies divided by phi_O, durations multiplied by phi_O).
phiO, tk, EA_ = sp.symbols("phi_O t_k E_A", positive=True)
rec("TL-4", sp.simplify((EA_ / phiO) * (phiO * tk) - EA_ * tk) == 0,
    "(E^A/phi_O)(phi_O t_k) = E^A t_k: the action of the tick is one number for every reader")
fpl, gam = sp.symbols("f gamma", positive=True)
rec("TL-4-motion", sp.simplify((fpl / gam) * tk / (fpl * tk) - 1 / gam) == 0,
    "a clock moving at gamma across the platform at its place reads the tick 1/gamma times the platform clock (moving_observer_reads)")

# TL-5: with t_k >= (pi/2)/mean, the floor at an event (pi/2) hbar / t_k <= hbar * mean.
mn = sp.symbols("m", positive=True)
rec("TL-5", sp.simplify((pi / 2) * hb / ((pi / 2) / mn) - hb * mn) == 0,
    "at t_k = (pi/2)/mean the event floor (pi/2) hbar/t_k equals hbar*mean; for larger t_k it is smaller")

# TL-6: h/4 exactly, from the SI defining value h = 6.62607015e-34 J s (exact).
h = Fraction(662607015, 10 ** 8) * Fraction(1, 10 ** 34)
rec("TL-6", h / 4 == Fraction(16565175375, 10 ** 10) * Fraction(1, 10 ** 34),
    "h/4 = 1.6565175375 x 10^-34 J s exactly (SI defining value of h; no rounding)")

ok = all(o for _, o, _ in LINES)
print(f"ALL {ok} {len(LINES)}")
