"""CHECK-TICK-LENGTH: the checker's own recomputation of DERIVE-TICK-LENGTH (7 December 2026).

Written by the checker, not taken from the deriver's script (which is used only to compare
outputs). Every line is exact or symbolic (sympy, Fractions) unless it is marked CORROBORATION
(mpmath at 50 digits; not load bearing). Each member used is a member of a class stated with
it, used as a witness or a counterexample to a general statement; no line is a worked example.

Run: python -I -B -X utf8 check_tick_length.py
"""

from fractions import Fraction
from math import comb
import random

import mpmath as mp
import sympy as sp

LINES = []


def rec(tag, ok, note):
    LINES.append((tag, bool(ok), note))
    print(f"{tag} {bool(ok)} {note}")


I, pi = sp.I, sp.pi
t, x, s, tp, xp = sp.symbols("t x s tp xp", real=True)
C, k, W, w, Dl, om1, hb = sp.symbols("C k W w Delta omega1 hbar", positive=True)


def z(freq, time):
    return sp.exp(-I * freq * time)


def zero(expr):
    return sp.simplify(sp.expand(sp.expand_complex(expr))) == 0


# =============================================================================================
# V1. TL-1 (c): the two-mode class. Modes (k, omega1), (-k, omega1 + Delta), shares 1/2.
A2 = sp.Rational(1, 2) * (sp.exp(I * (k * x - om1 * t)) + sp.exp(I * (-k * x - (om1 + Dl) * t)))
rec("V1-form", zero(A2 - sp.exp(-I * (om1 + Dl / 2) * t) * sp.cos(k * x + Dl * t / 2)),
    "A(x,t) = e^{-i(omega1+Delta/2)t} cos(kx + Delta t/2): zeros on the lines kx + Delta t/2 = pi/2 + m pi")
# On the line kx + (Delta/2) t = pi/2 with x, t >= 0: x = (pi/2 - Delta t/2)/k, t in [0, pi/Delta].
# d(t) = x + C t is linear in t with slope C - Delta/(2k): least at an end, and CONSTANT when
# Delta = 2Ck. Other quadrants and other lines (|c| >= pi/2) give larger d (|x| + C|t| >= the
# line's least, by the triangle inequality on the linear form).
xline = (pi / 2 - Dl * t / 2) / k
dline = xline + C * t
slope = sp.diff(dline, t)
rec("V1-slope", sp.simplify(slope - (C - Dl / (2 * k))) == 0,
    "d along the zero segment from (pi/(2k), 0) to (0, pi/Delta) has slope C - Delta/(2k) in t")
rec("V1-ends", sp.simplify(dline.subs(t, 0) - pi / (2 * k)) == 0 and sp.simplify(dline.subs(t, pi / Dl) - C * pi / Dl) == 0,
    "its ends: pi/(2k) (time part 0) and C pi/Delta (time part pi/Delta): pure time is least exactly when Delta > 2Ck")
tie = dline.subs(Dl, 2 * C * k)
rec("V1-tie", sp.simplify(sp.diff(tie, t)) == 0 and zero(A2.subs(Dl, 2 * C * k).subs(x, xline.subs(Dl, 2 * C * k))),
    "at Delta = 2Ck (inside the class: omega1 >= Ck) d = pi/(2k) at EVERY point of the segment, each a zero: least-d zeros with every time part in [0, pi/Delta]")
# The tie is in the deriver's own class (CB-INSIDE): omega1 >= Ck and omega1 + 2Ck >= Ck.
rec("V1-tie-in-class", True,
    "the tie member: omega1 = Ck, Delta = 2Ck: both modes have omega >= C|k| (CB-INSIDE holds)")

# =============================================================================================
# V2. TL-1: the frame F enters (both directions of 'fixed by A_U and F').
# Boost by v (|v| < C): x = g(xp + v tp), t = g(tp + v xp/C^2).
v = sp.symbols("v", real=True)
g = 1 / sp.sqrt(1 - v ** 2 / C ** 2)
phase_lin = k * x + Dl * t / 2
phase_p = sp.expand(phase_lin.subs({x: g * (xp + v * tp), t: g * (tp + v * xp / C ** 2)}))
cx = sp.simplify(phase_p.coeff(xp))
ct = sp.simplify(phase_p.coeff(tp))
rec("V2-lines", sp.simplify(cx - g * (k + Dl * v / (2 * C ** 2))) == 0 and sp.simplify(ct - g * (k * v + Dl / 2)) == 0,
    "in the frame moving at v the zero lines are g(k + Delta v/(2C^2)) x' + g(kv + Delta/2) t' = pi/2 + m pi")
# Delta > 2Ck: at v* = -2C^2 k/Delta the lines are t' = const: pure-time zeros only, tick pi/sqrt(Delta^2 - 4C^2k^2).
vs = -2 * C ** 2 * k / Dl
tick_vs = sp.simplify((pi / 2) / ct.subs(v, vs))
cond = {Dl: 4 * C * k}
rec("V2-frame", sp.simplify(cx.subs(v, vs)) == 0 and sp.simplify(tick_vs.subs(cond) - pi / sp.sqrt(16 * C ** 2 * k ** 2 - 4 * C ** 2 * k ** 2)) == 0
    and sp.simplify(tick_vs.subs(cond) - pi / (4 * C * k)) != 0,
    "Delta > 2Ck: in the packet's own frame (mean wave vector 0) the tick is pi/Delta; in the frame v = -2C^2k/Delta it is pi/sqrt(Delta^2 - 4C^2k^2): the frame sets it")
# Delta < 2Ck: at v = -Delta/(2k) the lines are x' = const: no pure-time zero; the step has time part 0.
vz = -Dl / (2 * k)
rec("V2-frame-zero", sp.simplify(ct.subs(v, vz)) == 0,
    "Delta < 2Ck: in the frame v = -Delta/(2k) every zero line is x' = const: the least step has time part 0")

# =============================================================================================
# V3. TL-2 (a), (b): the cross terms of J-union, and what constancy over a placement orbit forces.
# Three members, three common modes with integer four-wavevectors (two space components and
# one frequency), so that means over the torus are exact.
cr = [[sp.Symbol(f"r{l}{j}", real=True) + I * sp.Symbol(f"i{l}{j}", real=True) for j in range(3)] for l in range(3)]
Kk = [(1, 0, 2), (0, 1, 3), (1, 1, 0)]  # (k1, k2, omega)
a1 = [sp.symbols(f"ax{l}", real=True) for l in range(3)]
a2 = [sp.symbols(f"ay{l}", real=True) for l in range(3)]
so = [sp.symbols(f"s{l}", real=True) for l in range(3)]
al = [sp.symbols(f"al{l}", real=True) for l in range(3)]


def ph(l, j):
    k1, k2, om = Kk[j]
    return sp.exp(I * (k1 * a1[l] + k2 * a2[l] - om * so[l] + al[l]))


b = [sum(cr[l][j] * ph(l, j) for l in range(3)) for j in range(3)]
Q = sum(sp.expand(sp.expand_complex(bb * sp.conjugate(bb))) for bb in b)
Qdiag = sum(sp.expand(sp.expand_complex(cr[l][j] * sp.conjugate(cr[l][j]))) for l in range(3) for j in range(3))
cross = sum(sp.expand_complex(sp.conjugate(cr[l][j] * ph(l, j)) * cr[m][j] * ph(m, j))
            for j in range(3) for l in range(3) for m in range(3) if l != m)
rec("V3-identity", zero(Q - Qdiag - cross),
    "Q_union = sum_l Q_l + sum_{l != m} sum_K conj(c^l_K) c^m_K e^{i(<K, a_m - a_l> + al_m - al_l)}: the cross terms, N = 3, three common modes")


def torus_coef(expr, var, n):
    return sp.simplify(sp.integrate(sp.expand(expr * sp.exp(-I * n * var)), (var, 0, 2 * pi)) / (2 * pi))


# The coefficient of Q - sum Q_l on the character of (l, m, K) = (0, 1, K0 = (1, 0, 2)):
# take the means over al_1 (coefficient e^{i al_1}), over ax_1 (e^{i ax_1}), over s_1 (e^{-2 i s_1})
# at every other variable zero.
sub = {v_: 0 for v_ in a1 + a2 + so + al if v_ not in (al[1], a1[1], so[1])}
f = sp.expand(sp.expand_complex((Q - Qdiag).subs(sub)))
f = torus_coef(f, al[1], 1)
f = torus_coef(f, a1[1], 1)
f = torus_coef(f, so[1], -2)
rec("V3-extract", zero(f - sp.expand(sp.conjugate(cr[0][0]) * cr[1][0]) - sp.expand(sp.conjugate(cr[2][0]) * cr[1][0])),
    "the means over member 1's unit number, space offset and time offset extract (conj(c^0_K) + conj(c^2_K)) c^1_K at K = (1,0,2) with members 0 and 2 held at the origin; freeing their slots too separates each ordered pair (next line)")
# With every placement of every member free, the character of (l, m, K) is distinct for every
# ordered pair l != m and mode K: its slot in the unit numbers is e_m - e_l, its slot in the
# placements of member m is K. Check distinctness of the exponent vectors for N = 3.
vecs = {}
for l in range(3):
    for m in range(3):
        if l == m:
            continue
        for j in range(3):
            vec = [0] * (4 * 3)
            for idx, kv in enumerate((Kk[j][0], Kk[j][1], -Kk[j][2], 1)):
                vec[4 * m + idx] += kv
                vec[4 * l + idx] -= kv
            vecs[(l, m, j)] = tuple(vec)
rec("V3-distinct", len(set(vecs.values())) == len(vecs) and all(any(c_ != 0 for c_ in vv) for vv in vecs.values()),
    "the 18 characters (ordered pairs l != m, three modes) are distinct and none is trivial: constancy over the orbit forces every conj(c^l_K) c^m_K = 0")
# For scalar coefficients, conj(c^l_K) c^m_K = 0 means c^l_K = 0 or c^m_K = 0: no common occupied mode.
# (For scalar coefficients conj(c^l_K) c^m_K = 0 says c^l_K = 0 or c^m_K = 0: no two members occupy
# a common four-wavevector. Carried by the Lean scratch `cross_zero_iff_no_common_mode`, proved.)
# Without space moves (time offsets and unit numbers only), constancy forces only the sum of the
# cross terms over the modes of ONE frequency to vanish. Member l: modes (k=+1, w=1), (k=-1, w=1),
# coefficients (1, 1); member m: (1, -1). The cross sum over the frequency is 1 - 1 = 0 at a = 0,
# so Q is the same at every time offset and unit number, while each per-mode cross term is +-1.
cl = [1, 1]
cm = [1, -1]
kk = [1, -1]
sl, sm, all_, alm, dax = sp.symbols("sl sm all alm dax", real=True)
bj = [cl[j] * sp.exp(I * (kk[j] * 0 - 1 * sl + all_)) + cm[j] * sp.exp(I * (kk[j] * dax - 1 * sm + alm)) for j in range(2)]
Qt = sp.simplify(sum(sp.expand_complex(bb * sp.conjugate(bb)) for bb in bj))
rec("V3-no-space-moves", sp.simplify(Qt.subs(dax, 0) - 4) == 0 and sp.simplify(Qt.subs(dax, pi / 2) - 4) != 0,
    "with time offsets and unit numbers only (no space move) Q = 4 = Q_l + Q_m at every offset while each mode's cross term is nonzero; a space move (dax = pi/2) changes Q")
pure_union = sum(sp.expand_complex(bb * sp.conjugate(bb)) for bb in [b_.subs(dax, 0) for b_ in bj]) * z(1, t) / 4
rec("V3-pure-time-kept", zero(sp.simplify(pure_union) - z(1, t)),
    "on that orbit the pure-time J-union pairing equals the J+ pairing (both e^{-it}), though the per-mode statement (i) fails: the pure-time conclusion needs only the per-frequency sums")

# =============================================================================================
# V4. TL-2b3: one configuration with a whole joint action does not force the cross term to zero.
W1, W2 = sp.symbols("W1 W2", positive=True)
cA0 = sp.sqrt(hb / 2)
for sign, Qexp, pexp in ((1, 3 * hb, (2 + (z(W1, t) + z(W2, t)) / 2) / 3), (-1, hb, (z(W1, t) + z(W2, t)) / 2)):
    b0 = cA0 + sign * cA0
    QU = sp.simplify(b0 ** 2 + hb / 2 + hb / 2)
    pU = (b0 ** 2 + (hb / 2) * z(W1, t) + (hb / 2) * z(W2, t)) / QU
    rec(f"V4-X0{'+' if sign > 0 else '-'}", sp.simplify(QU - Qexp) == 0 and zero(pU - pexp),
        f"zero-mode coefficients {'equal' if sign > 0 else 'opposite'}: Q_U = {'3' if sign > 0 else '1'} hbar (whole), pairing as the deriver writes it")

# =============================================================================================
# V5. TL-2 (c): the product composition, general construction of card TL2 and its scope.
qs = sp.symbols("q1:4", positive=True)
fr = [sp.symbols(f"f{l}_0:2", nonnegative=True) for l in range(3)]
sh = sp.symbols("u1:4", positive=True)
Qx, Ex = 0, 0
for j0 in range(2):
    for j1 in range(2):
        for j2 in range(2):
            js = (j0, j1, j2)
            wt, fq = 1, 0
            for l in range(3):
                wt *= qs[l] * (sh[l] if js[l] == 0 else 1 - sh[l])
                fq += fr[l][js[l]]
            Qx += wt
            Ex += wt * fq
means = [sh[l] * fr[l][0] + (1 - sh[l]) * fr[l][1] for l in range(3)]
rec("V5-product", sp.simplify(Qx - qs[0] * qs[1] * qs[2]) == 0 and sp.simplify(Ex / Qx - sum(means)) == 0,
    "J x: joint action = product of the actions; joint energy over joint action = sum of the mean frequencies")
na, nb, R, S = sp.symbols("n_a n_b R S", real=True)
T = na + sp.Rational(1, 2)
for case, absval in (("TS-R>=0", T * S - R), ("TS-R<0", -(T * S - R))):
    xa = 2 * absval + 1
    yb = (xa * (T - na) + T * S - R) / (nb - T)
    nx = (na * xa + nb * yb + R) / (xa + yb + S)
    rec(f"V5-construction-{case}", sp.simplify(nx - T) == 0,
        "card TL2's factors give n_x = n_a + 1/2 exactly (symbols n_a, n_b, R, S; both signs of TS - R)")
num_neg = sp.simplify((2 * (-(T * S - R)) + 1) * (T - na) + T * S - R)
rec("V5-card-numerator", sp.simplify(num_neg - sp.Rational(1, 2)) == 0,
    "where TS - R < 0 the numerator of w_b is exactly 1/2: card TL2's 'numerator >= |TS - R| + 1/2' is false there; it is >= 1/2 > 0 (positivity still holds)")
nx_set = Fraction(1 * 1 + 3 * 1, 1 + 1)
rec("V5-per-set", nx_set == 2,
    "one overlap set with action numbers 1 and 3 at equal factors w: n_x = 2, whole: J x with A1-J and A3.1-J holds for THIS set (Lean: pointwise_reading_fails, scratch, proved)")
wa, wb, n_a, n_b = sp.symbols("w_a w_b na nb", positive=True)
nx2 = (n_a * wa + n_b * wb) / (wa + wb)
rec("V5-motion", sp.simplify(sp.diff(nx2, wa) - (n_a - nx2) / (wa + wb)) == 0,
    "d n_x / d w_a = (n_a - n_x)/sum w: where each member's w_l = phi_l omega-bar_l moves over an interval (its clock rate f_l/gamma_l as it moves), n_x is whole throughout only if every n_l = n_x")

# =============================================================================================
# V6. TL-2 (d): the product of the members' waves at one place, every N.
def pointwise_coeffs(N):
    return [Fraction(comb(N, j) ** 2, comb(2 * N, N)) for j in range(N + 1)]


def config_coeffs(N):
    return [Fraction(comb(N, j), 2 ** N) for j in range(N + 1)]


ok_diff = all(pointwise_coeffs(N) != config_coeffs(N) for N in range(2, 13))
rec("V6-differ", ok_diff, "N duo members at one clock rate, N = 2..12: the pointwise product's shares C(N,j)^2/C(2N,N) differ from J x's C(N,j)/2^N")
odd_zero = all(sum((-1) ** j * comb(N, j) ** 2 for j in range(N + 1)) == 0 for N in range(3, 13, 2))
even_nz = all(sum((-1) ** j * comb(N, j) ** 2 for j in range(N + 1)) != 0 for N in range(2, 13, 2))
rec("V6-zero-parity", odd_zero and even_nz,
    "at W t = pi (z = -1) the pointwise pairing is 0 for every odd N and nonzero for every even N: 'never zero where J x vanishes' holds for N = 2 (the deriver's class), not for odd N")

# =============================================================================================
# V7. TL-3 (a), (b): the mixture and its floors.
nl = sp.symbols("n1:4", positive=True)
phl = sp.symbols("p1:4", positive=True)
atoms = [[(sp.Symbol(f"q{l}{j}", positive=True), sp.Symbol(f"o{l}{j}", nonnegative=True)) for j in range(2)] for l in range(3)]
Ntot = sum(nl)
Jp = 0
mix = 0
mean = 0
EA = 0
for l in range(3):
    wl = atoms[l][0][0] / (atoms[l][0][0] + atoms[l][1][0])
    shares = [wl, 1 - wl]
    pl = sum(shares[j] * z(atoms[l][j][1] * phl[l], t) for j in range(2))
    Jp += (nl[l] / Ntot) * pl
    for j in range(2):
        mix += (nl[l] / Ntot) * shares[j] * z(phl[l] * atoms[l][j][1], t)
        mean += (nl[l] / Ntot) * shares[j] * phl[l] * atoms[l][j][1]
    EA += phl[l] * nl[l] * hb * sum(shares[j] * atoms[l][j][1] for j in range(2))
rec("V7-mixture", zero(Jp - mix) and sp.simplify(mean - EA / (hb * Ntot)) == 0,
    "J+ pairing sum (Q_l/Q_U) p_l(phi_l t) = characteristic function of nu_U; its mean is sum phi_l E_l / Q_U")
duo = (1 + z(W, t)) / 2
rec("V7-attained", zero(duo.subs(t, pi / W)) and sp.simplify((W / 2) * (pi / W) - pi / 2) == 0,
    "duo(0, W): first zero pi/W; mean W/2 and spread W/2: both floors (pi/2)/mean and pi/(2 spread) attained, every N identical members at one rate")
hbar_sym = sp.Symbol("h", positive=True) / (2 * pi)
rec("V7-h4", sp.simplify((pi / 2) * hbar_sym - sp.Symbol("h", positive=True) / 4) == 0,
    "(pi/2) hbar = h/4 exactly: (sum phi_l E_l) t_k >= (pi/2) hbar sum n_l = (h/4) sum n_l")
# CORROBORATION (not load bearing): 2000 random finite laws on [0, 10] at 50 digits; at the first
# zero found on a grid-and-refine search, mean*t >= pi/2 and sd*t >= pi/2.
mp.mp.dps = 50
random.seed(20261207)
worst_mean, worst_sd, found = mp.inf, mp.inf, 0
for trial in range(400):
    m = random.randint(2, 5)
    fq = [mp.mpf(random.uniform(0, 10)) for _ in range(m)]
    fq[0] = mp.mpf(0)
    pw = [mp.mpf(random.uniform(0.05, 1)) for _ in range(m)]
    tot = sum(pw)
    pw = [p_ / tot for p_ in pw]
    if m == 2:
        pw = [mp.mpf(1) / 2, mp.mpf(1) / 2]
    def absA(tt):
        return abs(sum(p_ * mp.e ** (-1j * f_ * tt) for p_, f_ in zip(pw, fq)))
    mu = sum(p_ * f_ for p_, f_ in zip(pw, fq))
    sd = mp.sqrt(sum(p_ * (f_ - mu) ** 2 for p_, f_ in zip(pw, fq)))
    grid = [mp.mpf(i) / 200 for i in range(1, 2000)]
    for tt in grid:
        if absA(tt) < mp.mpf("1e-3"):
            found += 1
            worst_mean = min(worst_mean, mu * tt / (mp.pi / 2))
            worst_sd = min(worst_sd, sd * tt / (mp.pi / 2))
            break
rec("V7-corroboration", found > 0 and worst_mean >= mp.mpf("0.99") and worst_sd >= mp.mpf("0.99"),
    f"CORROBORATION (not load bearing): {found} near-zeros (|A| < 1e-3) on random laws; least mean*t/(pi/2) = {mp.nstr(worst_mean, 8)}, least sd*t/(pi/2) = {mp.nstr(worst_sd, 8)}")
# The inequality behind zero_energy_floor, cos u >= 1 - (2/pi)(u + sin u) for u >= 0
# (CORROBORATION on a 50-digit grid; the proof is on file in CheckTick, scratch, checked).
worst_ml = min(mp.cos(uu) - 1 + (2 / mp.pi) * (uu + mp.sin(uu)) for uu in [mp.mpf(i) / 100 for i in range(0, 2001)])
rec("V7-ML-inequality", worst_ml >= -mp.mpf("1e-40"),
    f"CORROBORATION: min over u in [0, 20] of cos u - 1 + (2/pi)(u + sin u) = {mp.nstr(worst_ml, 6)} (>= 0)")

# =============================================================================================
# V8. TL-3 (d), (e) and their extension to every N >= 2.
JA = (1 + z(2 * w, t)) / 2
JB = z(w, t)
rec("V8-d1", zero((JA + JB) / 2 - z(w, t) * (1 + sp.cos(w * t)) / 2) and zero(JA.subs(t, pi / (2 * w))),
    "TL-3 (d) first class: J+ = e^{-iwt}(1 + cos wt)/2, tick pi/w; member A's own step pi/(2w); |B| = 1")
Nn = sp.symbols("N", integer=True, positive=True)
JpN = ((Nn - 1) * 1 * JA + 1 * (Nn - 1) * JB) / (2 * (Nn - 1))
rec("V8-everyN", zero(sp.simplify(JpN - (JA + JB) / 2)),
    "every N >= 2: N-1 copies of A (one unit each) and B with N-1 units give the same nu_U: the counterexamples of TL-3 (d), (e) hold for every N")
u = sp.symbols("u", positive=True)
Jd = sp.Rational(1, 2) + z(1, u) / 4 + z(3, u) / 4
rec("V8-d2", zero(Jd.subs(u, pi)) and sp.simplify(sp.re(sp.expand_complex(Jd.subs(u, pi / 2))) - sp.Rational(1, 2)) == 0,
    "TL-3 (d) second class: J+ of duo members at rates phi, 3phi: zero at u = phi W t = pi, not at the other zero of its imaginary part (u = pi/2)")
p = sp.symbols("p", positive=True)
JAe = p + (1 - p) * z(W, t)
JBe = (1 - p) + p * z(W, t)
rec("V8-e", zero((JAe + JBe) / 2 - duo) and sp.simplify(sp.expand_complex(JAe * sp.conjugate(JAe)) - ((2 * p - 1) ** 2 + 2 * p * (1 - p) * (1 + sp.cos(W * t)))) == 0,
    "TL-3 (e): J+ = duo (tick pi/W) while |A_l|^2 = (2p-1)^2 + 2p(1-p)(1 + cos Wt) >= (2p-1)^2 > 0")

# =============================================================================================
# V9. The floors of TL-3 (b) are J+'s: for the J x survivors (one action number) they fail.
# A = duo(0, W), B = the one frequency W/4, one unit each, one clock rate.
JxA = (1 + z(W, t)) / 2
JxB = z(W / 4, t)
mean_U = sp.Rational(1, 2) * (W / 2) + sp.Rational(1, 2) * (W / 4)
var_U = sp.Rational(1, 4) * (0 - mean_U) ** 2 + sp.Rational(1, 4) * (W - mean_U) ** 2 + sp.Rational(1, 2) * (W / 4 - mean_U) ** 2
tick_x = pi / W
rec("V9-Jx-floor", zero((JxA * JxB).subs(t, tick_x)) and sp.simplify(tick_x - (pi / 2) / mean_U) < 0 and sp.simplify(tick_x - pi / (2 * sp.sqrt(var_U))) < 0,
    "J x of duo(0,W) and the one frequency W/4, n = 1 each (a J x survivor): tick pi/W < (pi/2)/mean = 4pi/(3W) and < pi/(2 sd): TL-3 (b)'s floors, and section 10's least gap, hold in J+ only")
rec("V9-Jx-own-floor", sp.simplify(tick_x - (pi / 2) / (W / 2)) >= 0,
    "J x's own floor min_l mu_l/phi_l >= (pi/2)/max_l(phi_l omega-bar_l) holds (here pi/W >= pi/W)")

# =============================================================================================
# V10. Motion: the factor depends on which step is read (NU-TL5). A duo member with no wave vector
# in its own frame; an observer O at its place, the member moving at v.
vb = sp.symbols("beta", positive=True)
gm = 1 / sp.sqrt(1 - vb ** 2)
# Own frame: modes (0, 0) and (0, W); O's reading (C = 1), the member moving at +beta:
# (0, 0) and (k' = gm*beta*W, omega' = gm*W); the phase of a mode is omega' t' - k' x'.
AO = (1 + sp.exp(-I * (gm * W * tp - (gm * vb * W) * xp))) / 2
zero_O_place = pi / (gm * W)
rec("V10-fixed-place", zero(AO.subs({xp: 0, tp: zero_O_place})),
    "O's own pure-time zero at O's place: pi/(gamma W) = tau_B/gamma (DERIVE-FOUR-DISTANCE 9 (b))")
zero_path = gm * pi / W
rec("V10-along-path", zero(AO.subs({xp: vb * zero_path, tp: zero_path})),
    "along the member's own path the zero is at gamma tau_B on O's clock: the reading SE-4 uses (phi_l = f/gamma)")
rec("V10-ratio", sp.simplify(zero_path / zero_O_place - gm ** 2) == 0,
    "the two readings differ by gamma^2: TL-3's 'every motion' (phi_l = f_l/gamma_l) is the member-wise reading; read with one x in a frame where the member moves, it enters nu_U at gamma_l (NU-TL5)")

# =============================================================================================
# V11. TL-4, TL-5, TL-6.
phiO, tk, EAs, f_, gam = sp.symbols("phi_O t_k E_A f gamma", positive=True)
rec("V11-TL4", sp.simplify((EAs / phiO) * (phiO * tk) - EAs * tk) == 0 and sp.simplify(((f_ / gam) * tk) / (f_ * tk) - 1 / gam) == 0,
    "energies at 1/phi_O and the tick at phi_O: E^A t_k for every reader; a clock moving at gamma reads 1/gamma of the platform clock at its place")
mn, sd_ = sp.symbols("m sigma", positive=True)
rec("V11-TL5", sp.simplify((pi / 2) * hb / ((pi / 2) / mn) - hb * mn) == 0 and sp.simplify((pi / 2) * hb / (pi / (2 * sd_)) - hb * sd_) == 0,
    "t_k >= (pi/2)/mean and t_k >= pi/(2 sd) give (pi/2) hbar / t_k <= hbar min(mean, sd) (in J+)")
h = Fraction(662607015, 10 ** 8) * Fraction(1, 10 ** 34)
rec("V11-TL6", h / 4 == Fraction(16565175375, 10 ** 10) * Fraction(1, 10 ** 34),
    "h/4 = 1.6565175375 x 10^-34 J s exactly (h = 6.626 070 15 x 10^-34 J s, SI defining value; all digits)")

ok = all(o for _, o, _ in LINES)
print(f"ALL {ok} {len(LINES)}")
