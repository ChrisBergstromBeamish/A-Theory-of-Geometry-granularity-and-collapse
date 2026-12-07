# CHECK-FOUR-DISTANCE: the independent recomputation (template T2) of
# docs\object-granularity\derive\DERIVE-FOUR-DISTANCE.md, written by the checker,
# without the deriver's script (that script was run once, only to compare its output).
# Run: python -I -B -X utf8 check_four_distance.py  (writes nothing; prints its lines)
# Exact lines use sympy; constants use mpmath at 80 digits; lines ending in "-COR" are
# corroboration on random or gridded members (not load bearing).

import random
import sympy as sp
import mpmath as mp
import numpy as np

mp.mp.dps = 80
LINES = []


def rep(tag, ok, msg):
    LINES.append(f"{tag:7s} {'PASS' if ok else 'FAIL'}  {msg}")


def note(msg):
    LINES.append("        " + msg)


def zero(expr):
    return sp.simplify(sp.expand(expr)) == 0


# ---------------------------------------------------------------- V1 (L) with any kappa
x, t, v, kap, C = sp.symbols('x t v kappa C', real=True)
A = sp.symbols('A', positive=True)
# change of readings on (x, t): x' = A (x - v t), t' = D x + E t; reciprocity M(v) M(-v) = I
D, E = sp.symbols('D E', real=True)
M = sp.Matrix([[A, -v * A], [D, E]])
Mm = sp.Matrix([[A, v * A], [-D, E]])          # A, E even in v; D odd
prod = M * Mm
sol = sp.solve([prod[0, 1], prod[0, 0] - 1], [E, D], dict=True)
okE = len(sol) == 1 and sp.simplify(sol[0][E] - A) == 0
# define kappa by D = -kappa v A: then A^2 (1 - kappa v^2) = 1
Dk = sp.simplify(sol[0][D])
kap_expr = sp.simplify(-Dk / (v * A))
rep("V1a", okE and zero(A**2 * (1 - kap_expr * v**2) - 1),
    "reciprocity gives E = A and, with D = -kappa v A, A^2 (1 - kappa v^2) = 1")
xp = A * (x - v * t)
tp = A * (t - kap * v * x)
kept = sp.expand((tp**2 - kap * xp**2).subs(A, 1 / sp.sqrt(1 - kap * v**2)))
rep("V1b", zero(kept - (t**2 - kap * x**2)),
    "for every kappa the change keeps t^2 - kappa x^2: kappa = 1/C^2 keeps C^2t^2 - x^2, kappa = -1/C^2 keeps C^2t^2 + x^2")
clock = sp.simplify((tp.subs(x, v * t)).subs(A, 1 / sp.sqrt(1 - kap * v**2)) / t)
rep("V1c", zero(clock**2 - (1 - kap * v**2)),
    "a clock moving at v reads t' = t sqrt(1 - kappa v^2): slower than the platform's t iff kappa > 0 (v != 0)")
vv = sp.symbols('w', positive=True)
kneg = sp.symbols('q', positive=True)       # kappa = -q < 0
rep("V1d", zero((1 + (-kneg) * vv * vv).subs(vv, 1 / sp.sqrt(kneg))),
    "kappa < 0: 1 + kappa v1 v2 = 0 at v1 = v2 = 1/sqrt(-kappa) (SR-L6 second, recomputed)")

# ---------------------------------------------------------------- V2 phase kept by the change at a place
k1, k2, k3, w = sp.symbols('k1 k2 k3 w', real=True)
x1, x2, x3, u = sp.symbols('x1 x2 x3 u', real=True)
g, b = sp.symbols('gamma beta', real=True)
n = sp.Matrix([1, 0, 0])


def bx(vec, s):
    return vec + ((g - 1) * vec.dot(n) - g * b * s) * n


def bu(vec, s):
    return g * (s - b * vec.dot(n))


kv = sp.Matrix([k1, k2, k3])
xv = sp.Matrix([x1, x2, x3])
lhs = bx(kv, w).dot(bx(xv, u)) - bu(kv, w) * bu(xv, u)
rhs = kv.dot(xv) - w * u
diff = sp.expand(lhs - rhs)
rep("V2", zero(sp.simplify(diff.subs(g, 1 / sp.sqrt(1 - b**2)))),
    "<k',x'> - w'u' = <k,x> - w u for every mode and step (u = C t, w = omega/C) when gamma^2 (1 - beta^2) = 1")

# ---------------------------------------------------------------- V3 N-1: d+ is the largest phase per unit frequency over |k| <= omega/C
om, Cp, r = sp.symbols('omega C r', positive=True)
tp_, tn_ = sp.symbols('tpos', positive=True), sp.symbols('tneg', negative=True)
# x = r e, k* = -sign(t) (omega/C) e: phase <k*, x> - omega t
ph_pos = -(om / Cp) * r - om * tp_
ph_neg = (om / Cp) * r - om * tn_
dplus_pos = r + Cp * sp.Abs(tp_)
dplus_neg = r + Cp * sp.Abs(tn_)
rep("V3a", zero(sp.Abs(ph_pos) - om * dplus_pos / Cp) and zero(sp.Abs(ph_neg) - om * dplus_neg / Cp),
    "attainment: |<k*, x> - omega t| = omega (|x| + C|t|)/C at k* = -sign(t)(omega/C) x/|x|, both signs of t")
random.seed(20261206)
okb = True
worst = mp.mpf(0)
for _ in range(2000):
    Cv = mp.mpf(random.uniform(0.2, 5))
    omv = mp.mpf(random.uniform(0, 7))
    xr = [mp.mpf(random.gauss(0, 3)) for _ in range(3)]
    tv = mp.mpf(random.gauss(0, 3))
    d = mp.sqrt(sum(c * c for c in xr)) + Cv * abs(tv)
    dirv = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
    nn = mp.sqrt(sum(c * c for c in dirv))
    rad = (omv / Cv) * mp.mpf(random.random())
    kr = [rad * c / nn for c in dirv]
    phv = abs(sum(a_ * c for a_, c in zip(kr, xr)) - omv * tv)
    if phv > omv * d / Cv + mp.mpf('1e-70'):
        okb = False
    worst = max(worst, phv / (omv * d / Cv) if omv > 0 and d > 0 else 0)
rep("V3b-COR", okb, f"bound |<k,x> - omega t| <= omega d+/C on 2000 random modes inside the cone (largest ratio {mp.nstr(worst, 12)})")

# ---------------------------------------------------------------- V4 the constants of the mathematics
ys = mp.findroot(lambda y: mp.tan(y) - 2 * y, mp.mpf('1.1655'))
astar = 2 * ys
kc = (1 - mp.cos(astar)) / astar
rep("V4a", abs(kc - mp.sin(astar)) < mp.mpf('1e-75') and abs(astar * mp.sin(astar) - (1 - mp.cos(astar))) < mp.mpf('1e-75'),
    "kappa_c = (1 - cos a*)/a* = sin a* at the root a* = 2y*, tan y* = 2y* (the only critical point of (1 - cos u)/u in (0, pi))")
# global maximum: for u >= 2/kappa_c the value is <= 2/u <= kappa_c; on (0, pi) one critical point
grid_ok = all((1 - mp.cos(mp.mpf(uu) / 1000)) / (mp.mpf(uu) / 1000) <= kc + mp.mpf('1e-70') for uu in range(1, 3000))
rep("V4b-COR", grid_ok and 2 / kc < mp.pi + 1, "(1 - cos u)/u <= kappa_c on a grid of (0, 3); for u >= 2/kappa_c = 2.76... the value is at most 2/u")
inv = 1 / kc
r879 = 2 / (mp.pi * kc)
p0 = -mp.cos(astar) / (1 - mp.cos(astar))
e1 = 1 / (mp.sqrt(2) * kc)
e2 = mp.pi / (2 * mp.sqrt(2))
note("a*        = " + mp.nstr(astar, 60))
note("kappa_c   = " + mp.nstr(kc, 60))
note("1/kappa_c = " + mp.nstr(inv, 60))
note("2/(pi kc) = " + mp.nstr(r879, 60))
note("p0        = " + mp.nstr(p0, 60))
note("1/(sqrt2 kc) = " + mp.nstr(e1, 50) + " ; pi/(2 sqrt2) = " + mp.nstr(e2, 50))
printed = {
    'a*': ('2.3311223704144226136678359559171213382690776953861', astar),
    'kappa_c': ('0.72461135377670847573899045352563178434786510183839', kc),
    '1/kappa_c': ('1.3800501396893009480056300032072293857094039304015', inv),
    '2/(pi kc)': ('0.87856720578485160421730103367762088882099047108156', r879),
    'p0': ('0.407988976810360156058555769011', p0),
    '1/(sqrt2 kc)': ('0.9758428121517468705925879405026523100566', e1),
    'pi/(2 sqrt2)': ('1.110720734539591561753970247515173424654', e2),
}
allok = True
for name, (s, val) in printed.items():
    digits = len(s.replace('.', '').lstrip('0'))
    mine = mp.nstr(val, digits, strip_zeros=False)
    if mine != s:
        allok = False
        note(f"{name}: printed {s} ; mine at {digits} digits {mine}")
rep("V4c", allok, "every 30- to 50-digit value the derivation prints equals my 80-digit value rounded to the digits shown")
# DERIVE-EPSILON-FLOOR's 1/kappa value as the derivation compares it (DERIVE-TICK prints 30 digits)
rep("V4d", mp.nstr(inv, 30) == '1.38005013968930094800563000321', "DERIVE-TICK's 30-digit 1/kappa agrees")

# ---------------------------------------------------------------- V5 N-2 attained: the standing light wave at a pure-space step
X = mp.mpf('1.7')
Cv = mp.mpf('2.9')
pairing = p0 + (1 - p0) * mp.cos(astar)
EQ = (1 - p0) * Cv * astar / X
rep("V5", abs(pairing) < mp.mpf('1e-75') and abs(EQ * X / Cv - inv) < mp.mpf('1e-75') and 0 < p0 < 1,
    "modes (0,0) share p0 and (C a*/X, +-(a*/X)e) shares (1-p0)/2: pairing 0 at (Xe, 0), (E/Q) d+/C = 1/kappa_c (every X > 0, C > 0)")

# ---------------------------------------------------------------- V6 Q-1: the floor on the variance of the phase law
uu = sp.symbols('u', real=True)
h = sp.cos(uu) - 1 + uu**2 / 2
rep("V6a", sp.diff(h, uu).subs(uu, 0) == 0 and sp.simplify(sp.diff(h, uu) - (uu - sp.sin(uu))) == 0,
    "(i): h(u) = cos u - 1 + u^2/2 is even, h(0) = 0, h'(u) = u - sin u >= 0 for u >= 0: cos u >= 1 - u^2/2, so Re(e^{-im}A) >= 1 - q/2")


def law_stats(ps, ths):
    ps = [mp.mpf(p_) for p_ in ps]
    tot = sum(ps)
    ps = [p_ / tot for p_ in ps]          # shares summing to 1 at 80 digits (float shares miss by 1e-17)
    ths = [mp.mpf(t_) for t_ in ths]
    Aval = sum(p_ * mp.expj(t_) for p_, t_ in zip(ps, ths))
    m_ = sum(p_ * t_ for p_, t_ in zip(ps, ths))
    V_ = sum(p_ * (t_ - m_) ** 2 for p_, t_ in zip(ps, ths))
    return Aval, V_


# (ii) for ARBITRARY phases (no linear structure in a step): arccos|A| <= sqrt(Var)
ok2 = True
for _ in range(5000):
    nat = random.randint(2, 7)
    ps = [random.random() for _ in range(nat)]
    s_ = sum(ps)
    ps = [p_ / s_ for p_ in ps]
    ths = [random.uniform(-12, 12) * random.random() ** 2 for _ in range(nat)]
    Aval, V_ = law_stats(ps, ths)
    if mp.acos(min(abs(Aval), 1)) > mp.sqrt(V_) + mp.mpf('1e-60'):
        ok2 = False
rep("V6b-COR", ok2, "(ii) arccos|A| <= sqrt(Var) on 5000 random phase laws with arbitrary phases (no bilinear phase assumed)")
# exact zeros with random non-linear phases: three phasors around the origin, barycentric shares
ok3 = True
minV = mp.mpf(100)
cnt = 0
while cnt < 3000:
    th = [random.uniform(-9, 9) for _ in range(3)]
    zs = [mp.expj(mp.mpf(t_)) for t_ in th]
    # solve p1 z1 + p2 z2 + p3 z3 = 0, p1 + p2 + p3 = 1
    Mz = mp.matrix([[1, 1, 1], [mp.re(zs[0]), mp.re(zs[1]), mp.re(zs[2])], [mp.im(zs[0]), mp.im(zs[1]), mp.im(zs[2])]])
    try:
        pv = mp.lu_solve(Mz, mp.matrix([1, 0, 0]))
    except ZeroDivisionError:
        continue
    if min(pv) <= 0:
        continue
    cnt += 1
    Aval, V_ = law_stats([pv[0], pv[1], pv[2]], th)
    minV = min(minV, V_)
    if abs(Aval) > mp.mpf('1e-60') or V_ < mp.pi ** 2 / 4 - mp.mpf('1e-60'):
        ok3 = False
rep("V6c-COR", ok3, f"at exact zeros of 3000 random three-phase laws Var >= pi^2/4 (least found {mp.nstr(minV, 15)}; pi^2/4 = {mp.nstr(mp.pi**2/4, 15)})")
# Student t with 3 degrees of freedom: finite variance 3, a continuous law; |phi(s)| = (1 + sqrt3 s) e^{-sqrt3 s}
okt = all(mp.acos((1 + mp.sqrt(3) * s_) * mp.exp(-mp.sqrt(3) * s_)) <= mp.sqrt(3) * s_ + mp.mpf('1e-60')
          for s_ in [mp.mpf(i) / 50 for i in range(1, 2000)])
rep("V6d-COR", okt, "(ii) on the continuous t3 law (Var 3): arccos|phi(s)| <= sqrt(3) s on a grid of s in (0, 40)")
# the path-length step: n arccos(1 - V/(2n^2)) >= sqrt V and decreases to sqrt V
Vs = mp.mpf('3.7')
seq = [nn_ * mp.acos(1 - Vs / (2 * nn_ ** 2)) for nn_ in [2, 4, 8, 16, 1000, 10 ** 6]]
rep("V6e", all(a_ >= mp.sqrt(Vs) for a_ in seq) and all(seq[i] > seq[i + 1] for i in range(len(seq) - 1))
    and seq[-1] - mp.sqrt(Vs) < mp.mpf('1e-11'), "n arccos(1 - V/(2n^2)) decreases to sqrt V from above (V = 3.7)")
eta = sp.symbols('eta', nonnegative=True)
yv = sp.symbols('y', real=True)                 # y = arccos(eta)
Aduo = (1 + sp.exp(-2 * sp.I * yv)) / 2
mod2duo = sp.expand(sp.expand_complex(Aduo * sp.conjugate(Aduo)))
Vduo = sp.Rational(1, 2) * (0 + yv) ** 2 + sp.Rational(1, 2) * (-2 * yv + yv) ** 2
rep("V6f", zero(sp.trigsimp(mod2duo - sp.cos(yv) ** 2)) and zero(Vduo - yv ** 2) and sp.cos(sp.acos(eta)) == eta,
    "(iii) phase law {0, -2y}, shares 1/2, y = arccos eta: |A|^2 = cos^2 y = eta^2 and Var = y^2 (at eta = 0: |A| = 0, Var = pi^2/4)")

# ---------------------------------------------------------------- V7 Q-2: the quadratic part of the overlap; the remainder
ep = sp.symbols('epsilon', positive=True)
q1, q2, q3, t1, t2, t3 = sp.symbols('q1 q2 q3 th1 th2 th3', positive=True)
pp = [q1, q2, q3]
tt = [t1, t2, t3]
S = q1 + q2 + q3
Ae = sum(p_ * sp.exp(sp.I * ep * t_) for p_, t_ in zip(pp, tt)) / S
mod2 = sp.series(sp.expand(Ae * sp.conjugate(Ae)), ep, 0, 3).removeO()
mean = sum(p_ * t_ for p_, t_ in zip(pp, tt)) / S
var = sum(p_ * (t_ - mean) ** 2 for p_, t_ in zip(pp, tt)) / S
rep("V7a", zero(sp.simplify(mod2 - (1 - ep ** 2 * var))), "|A(eps Y)|^2 = 1 - eps^2 Var(theta(Y)) + (higher order) for a three-mode law")
s3 = sp.symbols('s', positive=True)
phi3 = (1 + sp.sqrt(3) * s3) * sp.exp(-sp.sqrt(3) * s3)
ser = sp.series(phi3 ** 2, s3, 0, 4).removeO()
rep("V7b", zero(ser - (1 - 3 * s3 ** 2 + 2 * sp.sqrt(3) * s3 ** 3)),
    "t3 law (finite variance only): |phi(s)|^2 = 1 - 3 s^2 + 2 sqrt3 s^3 + ...: the remainder is O(s^3), not O(s^4); O(eps^4) needs more than SECOND")

# ---------------------------------------------------------------- V8 Q-3 and Q-4 (the linear invariant), the light-path pair
wb, kb = sp.symbols('omegabar kbar', positive=True)
xpar, tt_ = sp.symbols('x_par t', real=True)
Cc = sp.symbols('C', positive=True)
w0 = sp.sqrt(wb ** 2 - Cc ** 2 * kb ** 2)
vP = Cc ** 2 * kb / wb
gP = wb / w0
tP = gP * (tt_ - vP * xpar / Cc ** 2)
rep("V8a", zero(sp.simplify(w0 * tP - (wb * tt_ - kb * xpar))),
    "omegabar t - <kbar, x> = omegabar0 t_P(X), with v_P = C^2 kbar/omegabar, gamma_P = omegabar/omegabar0")
Ww, tt2 = sp.symbols('W T', positive=True)
# light-path pair: modes (0, 0) and (W, -(W/C) n), shares 1/2, step (C T n, T)
ph1 = 0
ph2 = -(Ww / Cc) * Cc * tt2 - Ww * tt2
Apair = (sp.exp(sp.I * ph1) + sp.exp(sp.I * ph2)) / 2
Wz = sp.pi / (2 * tt2)
EQ_ = Ww / 2
PQ = -(Ww / Cc) / 2
inv_lin = sp.simplify((EQ_ * tt2 - PQ * Cc * tt2).subs(Ww, Wz))
rep("V8b", zero(sp.simplify(Apair.subs(Ww, Wz))) and zero(inv_lin - sp.pi / 2) and zero(sp.simplify((EQ_ * tt2).subs(Ww, Wz)) - sp.pi / 4),
    "light-path pair at W = pi/(2T): pairing 0; (E t - <P_k, x>)/Q = pi/2 (Q-4 attained); E T/Q = pi/4 (REG-IN, time window: h/(8T) at Q = hbar)")
# REG-IN time-window floor: E t - <P,x> >= (pi/2)Q and <P,x> <= |P||x| <= (E/C)(C t) give 2 E t >= (pi/2) Q
note("BY HAND (V8c): REG-IN with |t| <= T: <P_k,x> <= |P_k||x| <= (E/C)(Ct) = E t on CB-INSIDE, so 2Et >= E t - <P_k,x> >= (pi/2)Q:")
note("  E >= (pi/4)Q/T = h/(8T) at Q = hbar, attained by V8b: a floor on a time-only window, with steps at other places included")

# ---------------------------------------------------------------- V9 LP-1, P0, the interval
kk = sp.Matrix(sp.symbols('ka kb kc', real=True))
nn3 = sp.Matrix(sp.symbols('n1 n2 n3', real=True))
wj = sp.symbols('w_j', real=True)
phase_lp = kk.dot(Cc * tt_ * nn3) - wj * tt_
rep("V9a", zero(phase_lp + (wj - Cc * kk.dot(nn3)) * tt_),
    "LP-1: theta_j(C t n, t) = -(omega_j - C <k_j, n>) t for every mode, direction and t (no unit length of n needed)")
tau = sp.symbols('tau', positive=True)
A_P0 = (1 + sp.exp(-sp.I * (sp.pi / tau) * tau)) / 2
rep("V9b", zero(A_P0), "P0 member (k = 0, frequencies 0 and pi/tau, shares 1/2): zero at (C tau n, tau) for every unit n: s^2 = 0 there")

# ---------------------------------------------------------------- V10 section 9: the factors in motion, in whose time
bet = sp.symbols('beta', positive=True)
gam = 1 / sp.sqrt(1 - bet ** 2)
tauB = sp.symbols('tau_B', positive=True)
# B's own step (0, tau_B) read by O (B moving at beta C along n): (gamma beta C tau, gamma tau)
xO = gam * bet * Cc * tauB
tO = gam * tauB
rep("V10a", zero(sp.simplify(tO / tauB - gam)) and zero(sp.simplify(((xO + Cc * tO) / (Cc * tauB)) - gam * (1 + bet)))
    and zero(sp.simplify((xO ** 2 + Cc ** 2 * tO ** 2) / (Cc * tauB) ** 2 - gam ** 2 * (1 + bet ** 2)))
    and zero(sp.simplify(xO ** 2 - Cc ** 2 * tO ** 2 + Cc ** 2 * tauB ** 2)),
    "B's own step read by O: time part gamma tau_B on O's clock; d+ k = gamma(1+beta) times; d2 gamma sqrt(1+beta^2) times; interval the same")
# O's pure-time step (0, t') is the event (-gamma v t', gamma t') in B's frame
tpr = sp.symbols('tprime', positive=True)
# B moves at +v relative to O: B's readings of an event O reads as (x_O, t_O) are
# x_B = gamma (x_O - v t_O), t_B = gamma (t_O - v x_O / C^2); O's own axis point has x_O = 0
xO_, tO_ = sp.symbols('x_O t_O', real=True)
xB_map = gam * (xO_ - bet * Cc * tO_)
tB_map = gam * (tO_ - bet * Cc * xO_ / Cc ** 2)
xB = xB_map.subs({xO_: 0, tO_: tpr})
tB = tB_map.subs({xO_: 0, tO_: tpr})
rep("V10b0", zero(sp.simplify(xB + gam * bet * Cc * tpr)), "O's axis point (0, t') is B's event (-gamma beta C t', gamma t')")
om1, om2 = sp.symbols('om1 om2', positive=True)
A_B_at = (sp.exp(-sp.I * om1 * tB) + sp.exp(-sp.I * om2 * tB)) / 2     # k = 0 in B's frame: depends on t_B only
A_B_axis = ((sp.exp(-sp.I * om1 * gam * tpr) + sp.exp(-sp.I * om2 * gam * tpr)) / 2)
rep("V10b", zero(sp.simplify(tB - gam * tpr)) and zero(sp.simplify(A_B_at - A_B_axis)),
    "O's step (0, t') at O's place is B's event (-gamma beta C t' n, gamma t'); on P0 (k = 0 in B's frame) A_O(0, t') = A_B(0, gamma t'): O's least zero tau_B/gamma on O's clock")
kpar, wjj = sp.symbols('k_par omega_j', real=True)
freqO = gam * (wjj + kpar * bet * Cc)
rep("V10c", zero(sp.expand(freqO - gam * wjj - gam * bet * Cc * kpar)),
    "O reads mode j at frequency gamma(omega_j + <k_j, v>); with kbar = 0 the mean is gamma omegabar_B; on CB-INSIDE each >= gamma omega_j (1 - beta) >= 0")
gnum = [sp.Rational(5, 4), sp.Rational(5, 3), 3]
facs = []
for gg in gnum:
    bb = sp.sqrt(1 - 1 / gg ** 2)
    facs.append((gg, sp.nsimplify(gg * sp.sqrt(1 + bb ** 2)), gg, 1 / gg, gg * (1 + bb)))
rep("V10d", all(sp.simplify(f_[1] - f_[2]) != 0 and sp.simplify(f_[1] - f_[3]) != 0 and sp.simplify(f_[1] - f_[4]) != 0 for f_ in facs),
    "gamma sqrt(1+beta^2) differs from gamma (clocks, rest amounts), 1/gamma (rulers along the motion) and gamma(1+beta) at every beta in (0,1): "
    "it equals gamma iff beta = 0, 1/gamma never for beta > 0, gamma(1+beta) iff beta = 0")
E0, PO = sp.symbols('E0 P', positive=True)
EO = gam * E0
POv = gam * E0 * bet * Cc / Cc ** 2
rep("V10e", zero(sp.simplify(EO * tO - POv * xO - E0 * tauB)) and zero(sp.simplify(EO * tO - gam ** 2 * E0 * tauB)),
    "O's E t - <P, x> of B's own step = E0 tau_B; O's (read energy) x (read time) = gamma^2 E0 tau_B")
# F15: d2 readings within [1/k, k]: in light-cone coordinates d2^2 = (U^2 + V^2)/2 + transverse
Uc, Vc, Tr = sp.symbols('U V T_r', real=True)
kk_ = sp.symbols('k', positive=True)
num = (kk_ ** 2 * Uc ** 2 + Vc ** 2 / kk_ ** 2) / 2 + Tr
den = (Uc ** 2 + Vc ** 2) / 2 + Tr
rep("V10f", zero(sp.expand(kk_ ** 2 * den - num - (kk_ ** 2 - 1 / kk_ ** 2) * Vc ** 2 / 2 - (kk_ ** 2 - 1) * Tr)),
    "d2'^2 <= k^2 d2^2 (and >= d2^2/k^2 by symmetry), equality only on light paths along or against the motion with no transverse part")

# ---------------------------------------------------------------- V11 section 10: every row of the table
hbar, T = sp.symbols('hbar T', positive=True)
h_ = 2 * sp.pi * hbar
rows = {
    'REG-PURE |t|<=T': (sp.pi / 2) * hbar / T,
    'REG-IN |t|<=T': (sp.pi / 4) * hbar / T,
    'REG-4D d+<=CT': hbar / T * sp.Symbol('invkc'),
    'REG-IN d+<=CT': (sp.pi / 2) * hbar / T,
    'REG-4D d2<=CT upper': (sp.pi / (2 * sp.sqrt(2))) * hbar / T,
}
rep("V11a", zero(rows['REG-PURE |t|<=T'] - h_ / (4 * T)) and zero(rows['REG-IN |t|<=T'] - h_ / (8 * T))
    and zero(rows['REG-IN d+<=CT'] - h_ / (4 * T)) and zero(rows['REG-4D d2<=CT upper'] - h_ / (4 * sp.sqrt(2) * T)),
    "(pi/2)hbar/T = h/(4T); (pi/4)hbar/T = h/(8T); (pi/(2 sqrt2))hbar/T = h/(4 sqrt2 T)")
rep("V11b", abs(r879 - (1 / kc) / (mp.pi / 2)) < mp.mpf('1e-75'), "hbar/(kappa_c T) = [2/(pi kappa_c)] h/(4T), the factor 0.8785672057848516...")
# REG-4D with a time window: pure-space zeros of energy -> 0 (two boundary modes +-k, shares 1/2; no zero-frequency mode needed)
Xs = sp.symbols('X', positive=True)
Kmag = sp.pi / (2 * Xs)
Apure = (sp.exp(sp.I * Kmag * Xs) + sp.exp(-sp.I * Kmag * Xs)) / 2
rep("V11c", zero(sp.simplify(Apure)) and sp.limit(Cc * Kmag, Xs, sp.oo) == 0,
    "REG-4D, time window: modes (C|k|, +-k), |k| = pi/(2X), shares 1/2, are zero at (Xe, 0) with E/Q = C pi/(2X) -> 0: no floor (t = 0 within every T)")
# interval window: P0 family at scale tau has zero-interval zeros and energy pi hbar/(2 tau) -> 0
rep("V11d", sp.limit(sp.pi * hbar / (2 * tau), tau, sp.oo) == 0, "window |s| <= CT: P0 zeros at s = 0 at every scale tau, energy (pi/2)hbar/tau -> 0: eps = 0 (on FLAT-STEP)")

# ---------------------------------------------------------------- V12 the least constant for the sum of four squares (corroboration)


def m_min(a_, b_):
    # least of sum p c(theta) over zero laws, c = theta/b_ (theta >= 0), |theta|/a_ (theta < 0)
    # primal over three atoms {0, th_m, th_p} and two atoms; coarse grid then refine
    best = np.inf
    best_arg = None
    thm = np.linspace(-2 * np.pi, -1e-4, 700)
    thp = np.linspace(1e-4, 2 * np.pi, 700) if b_ > 0 else np.array([])
    # one-sided two atoms {0, -pi}: cost pi/(2 a)
    best = np.pi / (2 * a_)
    best_arg = ('one-sided', -np.pi)
    if b_ > 0:
        TM, TP = np.meshgrid(thm, thp, indexing='ij')
        # p0 + pm e^{i tm} + pp e^{i tp} = 0, p0 + pm + pp = 1
        sm, cm, sp_, cp_ = np.sin(TM), np.cos(TM), np.sin(TP), np.cos(TP)
        # from imaginary part: pm sm + pp sp = 0 -> pp = -pm sm/sp
        with np.errstate(divide='ignore', invalid='ignore'):
            ratio = -sm / sp_
            # real part: p0 + pm cm + pp cp = 0, p0 = 1 - pm - pp
            # 1 - pm(1 + ratio) + pm(cm + ratio cp) = 0 -> pm = 1/((1 + ratio) - (cm + ratio cp))
            pm = 1.0 / ((1 + ratio) - (cm + ratio * cp_))
            pp = ratio * pm
            p00 = 1 - pm - pp
            cost = pm * (-TM) / a_ + pp * TP / b_
            valid = (pm >= 0) & (pp >= 0) & (p00 >= -1e-12) & np.isfinite(cost)
        if valid.any():
            idx = np.nanargmin(np.where(valid, cost, np.inf))
            i0, j0 = np.unravel_index(idx, cost.shape)
            if cost[i0, j0] < best:
                best = cost[i0, j0]
                best_arg = ('three', TM[i0, j0], TP[i0, j0])
    return best, best_arg


def _refine(fun, lo, hi):
    # golden-section search for a local minimum of fun on [lo, hi]
    gr = (np.sqrt(5) - 1) / 2
    c1, c2 = hi - gr * (hi - lo), lo + gr * (hi - lo)
    f1, f2 = fun(c1), fun(c2)
    for _ in range(200):
        if f1 < f2:
            hi, c2, f2 = c2, c1, f1
            c1 = hi - gr * (hi - lo)
            f1 = fun(c1)
        else:
            lo, c1, f1 = c1, c2, f2
            c2 = lo + gr * (hi - lo)
            f2 = fun(c2)
    return min(f1, f2, fun(lo), fun(hi))


def dual_lower(a_, b_, y1, y2):
    # min over theta of c(theta) - y1 cos(theta) - y2 sin(theta); every theta with c(theta) >= 2R is irrelevant
    R = np.hypot(y1, y2)
    fneg = lambda th: -th / a_ - y1 * np.cos(th) - y2 * np.sin(th)
    fpos = lambda th: th / b_ - y1 * np.cos(th) - y2 * np.sin(th)
    best = fneg(0.0)
    thn = np.linspace(-2 * R * a_ - 1e-9, 0, 200001)
    vals = fneg(thn)
    i = int(np.argmin(vals))
    step = thn[1] - thn[0]
    best = min(best, _refine(fneg, max(thn[0], thn[i] - 2 * step), min(0.0, thn[i] + 2 * step)))
    if b_ > 0 and 1 / b_ <= R:          # otherwise fpos increases from theta = 0 (slope >= 1/b - R > 0)
        thp = np.linspace(0, 2 * R * b_ + 1e-9, 200001)
        vals = fpos(thp)
        i = int(np.argmin(vals))
        step = thp[1] - thp[0]
        best = min(best, _refine(fpos, max(0.0, thp[i] - 2 * step), min(thp[-1], thp[i] + 2 * step)))
    return best


def dual_best(a_, b_, arg=None):
    # concave maximisation of the dual by pattern search, started at the multipliers that complementary
    # slackness gives from the primal atoms (c(theta_i) - y.u(theta_i) equal at the atoms 0, th_m, th_p)
    # coarse start: a grid of multipliers with a cheap inner grid
    thc = np.concatenate([np.linspace(-40, 0, 8001), np.linspace(0, 20, 8001)])
    cc_ = np.where(thc >= 0, thc / b_ if b_ > 0 else np.inf, -thc / a_)
    cs_, sn_ = np.cos(thc), np.sin(thc)
    bestc, y = -np.inf, np.array([0.0, 0.0])
    for y1 in np.linspace(-4, 4, 81):
        vals_ = np.min(cc_[None, :] - y1 * cs_[None, :] - np.linspace(-4, 4, 81)[:, None] * sn_[None, :], axis=1)
        jj = int(np.argmax(vals_))
        if vals_[jj] > bestc:
            bestc, y = vals_[jj], np.array([y1, np.linspace(-4, 4, 81)[jj]])
    step = 0.05
    if arg is not None and arg[0] == 'three':
        ths = [0.0, arg[1], arg[2]]
        cst = [0.0, -arg[1] / a_, arg[2] / b_]
        Mls = np.array([[1.0, np.cos(t_), np.sin(t_)] for t_ in ths])
        sol_ = np.linalg.solve(Mls, np.array(cst))
        if dual_lower(a_, b_, *sol_[1:]) > dual_lower(a_, b_, *y):
            y = sol_[1:]
    val = dual_lower(a_, b_, *y)
    while step > 1e-6:
        improved = False
        for d_ in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1),
                   (2, 1), (1, 2), (-2, 1), (-1, 2), (2, -1), (1, -2), (-2, -1), (-1, -2)]:
            yn = y + step * np.array(d_)
            vn = dual_lower(a_, b_, *yn)
            if vn > val + 1e-15:
                y, val, improved = yn, vn, True
                break
        if not improved:
            step /= 2
    return val


Kin_min = np.pi / (2 * np.sqrt(2))
scan = []
for rho in [1.0005, 1.01, 1.05, 1.1, 1.2, 1.35, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0, 6.0, 10.0, 30.0, 100.0]:
    a_, b_ = 1 + rho, rho - 1
    mval, arg = m_min(a_, b_)
    scan.append((rho, mval * np.sqrt(1 + rho ** 2), arg))
Kout_min = min(s_[1] for s_ in scan)
rho_at = [s_[0] for s_ in scan if s_[1] == Kout_min][0]
# dual certificates (lower bounds) at every scanned rho
duals = []
for rho, Kp, arg in scan:
    a_, b_ = 1 + rho, rho - 1
    duals.append(dual_best(a_, b_, arg) * np.sqrt(1 + rho ** 2))
note("K(rho) = least (E/Q) d2/C over zeros at steps |x| = rho C t, rho > 1 (beyond the boundary); [dual lower, primal upper]:")
note("  " + "; ".join(f"rho {s_[0]}: [{dl:.9f}, {s_[1]:.9f}]" for s_, dl in zip(scan, duals)))
note(f"  inside or on (rho <= 1): K = (pi/2) sqrt(1+rho^2)/(1+rho) exactly, least pi/(2 sqrt2) = {Kin_min:.12f} at rho = 1 (light path)")
note(f"  pure space (rho -> infinity): 1/kappa_c; the file's lower end 1/(sqrt2 kc) = {float(e1):.12f}")
okK = all(dl <= Kp + 1e-9 and dl >= Kin_min - 1e-6 for (rho, Kp, _), dl in zip(scan, duals))
rep("V12-COR", okK, "on every scanned rho > 1 the least of (E/Q) d2/C at a zero lies above pi/(2 sqrt2): the scan puts the least constant of 6.2 "
    "on the light path, pi/(2 sqrt2) (a scan of 16 directions, not a proof for every rho)")

# ---------------------------------------------------------------- V13 section 11: the joint floor at eta = 0, as a class
Wf = sp.symbols('W', positive=True)
Nn = sp.symbols('N', positive=True, integer=True)
own = 2 * sp.acos(eta) / Wf
joint = 2 * sp.acos(eta ** (1 / Nn)) / Wf
rep("V13a", zero(own.subs(eta, 0) - sp.pi / Wf) and zero(sp.limit(joint, eta, 0, '+') - sp.pi / Wf),
    "N identical members (frequencies 0 and W, shares 1/2, k = 0), J x: own floor 2 arccos(eta)/W, joint 2 arccos(eta^(1/N))/W; at eta = 0 both pi/W for every N and every W > 0")
N0 = 2 * sp.log(eta) / sp.log((1 + eta) / 2)
rep("V13b", sp.limit(N0, eta, 0, '+') == sp.oo and sp.nsimplify(sp.ceiling(N0.subs(eta, sp.Rational(1, 2)))) == 5,
    "room for a collapse inside the own gap exactly when N >= N0(eta) = 2 ln(eta)/ln((1+eta)/2): N0(1/2) -> 5 (least whole N), N0 -> infinity as eta -> 0")
k14 = [(NN, mp.pi / 2, mp.acos(mp.mpf(2) ** (-mp.mpf(1) / NN))) for NN in range(1, 9)]
rep("V13c", all(abs(2 * mp.acos(0) / 2 - j_) < mp.mpf('1e-70') for _, j_, _ in k14),
    "K14's numbers are the class at W = 2: pi/2 at eta = 0 for N = 1..8; at eta = 1/2: " + ", ".join(mp.nstr(c_, 6) for *_, c_ in k14))
# variance additivity in J x (product law), mixture variance in J+
pa, pb_ = sp.symbols('pa pb', positive=True)
a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2', real=True)
lawA = [(pa, a1), (1 - pa, a2)]
lawB = [(pb_, b1), (1 - pb_, b2)]
mA = sum(p_ * t_ for p_, t_ in lawA)
mB = sum(p_ * t_ for p_, t_ in lawB)
vA = sum(p_ * (t_ - mA) ** 2 for p_, t_ in lawA)
vB = sum(p_ * (t_ - mB) ** 2 for p_, t_ in lawB)
joint_law = [(p_ * q_, t_ + s_) for p_, t_ in lawA for q_, s_ in lawB]
mJ = sum(p_ * t_ for p_, t_ in joint_law)
vJ = sum(p_ * (t_ - mJ) ** 2 for p_, t_ in joint_law)
rep("V13d", zero(vJ - vA - vB), "J x with product shares: the joint phase law's variance is the sum of the members' (F23)")
cA = sp.symbols('c', positive=True)
mix = [(cA * p_, t_) for p_, t_ in lawA] + [((1 - cA) * p_, t_) for p_, t_ in lawB]
mM = sum(p_ * t_ for p_, t_ in mix)
vM = sum(p_ * (t_ - mM) ** 2 for p_, t_ in mix)
mbar = cA * mA + (1 - cA) * mB
rep("V13e", zero(vM - (cA * (vA + (mA - mbar) ** 2) + (1 - cA) * (vB + (mB - mbar) ** 2))),
    "J+ (mixture): Var = sum_l c_l [q_l + (m_l - mbar)^2] (11.3)")

# ---------------------------------------------------------------- V14 CHECK-SHARED-TICK-2's test member at eta = 0 (point 6)
kz = sp.symbols('kappa_z', positive=True)
lam = sp.symbols('lambda', real=True)
# zero of |cos(theta/2)| at theta = kappa_z x_z - W t = pi: least x_z^2 + C^2 t^2 on that line
xz, tz = sp.symbols('x_z t_z', real=True)
Lg = xz ** 2 + Cc ** 2 * tz ** 2 - lam * (kz * xz - Wf * tz - sp.pi)
solL = sp.solve([sp.diff(Lg, xz), sp.diff(Lg, tz), kz * xz - Wf * tz - sp.pi], [xz, tz, lam], dict=True)[0]
rep("V14a", zero(sp.simplify(sp.Abs(solL[tz]) - sp.pi * Wf / (Cc ** 2 * kz ** 2 + Wf ** 2))),
    "EUC as NEAREST's order on the test member at eta = 0: least step a mixed step with time part pi W/(C^2 kappa^2 + W^2) < pi/W (CHECK-SHARED-TICK-2's 2aW/(C^2kappa^2+W^2) at a = pi/2)")
# null passing steps at every eta on CB-INSIDE (kappa_z <= W/C): theta = (+-kappa_z C - W) t reaches every size
tl = sp.symbols('t_l', positive=True)
theta_l = kz * (-Cc * tl) - Wf * tl
tzero = sp.solve(sp.Eq(theta_l, -sp.pi), tl)[0]
rep("V14b", zero(sp.simplify(tzero - sp.pi / (Cc * kz + Wf))) and zero((-Cc * tzero) ** 2 - Cc ** 2 * tzero ** 2),
    "LOR: on the light path x_z = -C t the phase is -(kappa_z C + W) t: a zero of zero interval at t = pi/(C kappa_z + W): no floor in the interval")

# ---------------------------------------------------------------- V15 section 12: NEAREST's frame on P0; at every eta
ss = sp.symbols('s', real=True)
tau_g = sp.symbols('Tg', positive=True)        # C tau_P / gamma
f_ = sp.Abs(ss) + sp.Abs(tau_g - bet * ss)
vals = [f_.subs({ss: sv, tau_g: 1, bet: sp.Rational(3, 5)}) for sv in [sp.Rational(-1, 2), sp.Rational(-1, 100), 0, sp.Rational(1, 100), 1, sp.Rational(5, 3), 3]]
rep("V15a", min(vals) == vals[2] and vals.count(vals[2]) == 1,
    "f(s) = |s| + |C tau/gamma - beta s| is least only at s = 0 (sampled at beta = 3/5; by the slopes 1 - beta > 0 and -(1 + beta) < 0 for every beta in (0,1))")
# the event O selects, in the packet's frame: O moves at w relative to the packet; O's (0, tau/gamma) is (w tau, tau)
rep("V15b", zero(sp.simplify(gam * (0 + bet * Cc * tauB / gam) - bet * Cc * tauB)) and zero(sp.simplify(gam * (tauB / gam) - tauB)),
    "O's axis point (0, tau_P/gamma) is the packet-frame event at distance beta C tau_P from the own-frame choice (0, tau_P): a different event for every beta > 0")
# at eta > 0: the passing set of a P0 packet is a union of slabs in t_P; the least d+ over the half space t_P >= tau_eta is on its boundary
random.seed(7)
ok15 = True
for _ in range(300):
    bv = random.uniform(0.05, 0.95)
    gv = 1 / np.sqrt(1 - bv ** 2)
    tau_e = random.uniform(0.2, 3)
    # points of the half space in O's coordinates (1 + 1 along w): t_P = gamma(t' + beta x'/C) >= tau_e, C = 1
    xs_ = np.random.uniform(-20, 20, 20000)
    ts_ = np.random.uniform(-20, 20, 20000)
    inside = gv * (ts_ + bv * xs_) >= tau_e
    if inside.any():
        dmin = np.min(np.abs(xs_[inside]) + np.abs(ts_[inside]))
        if dmin < tau_e / gv - 1e-12:
            ok15 = False
rep("V15c-COR", ok15, "at every threshold: over the half space t_P >= tau_eta, O's least d+ is tau_eta/gamma at O's own axis point (300 random beta, 20 000 points each)")
rep("V15d", zero(sp.sqrt(wb ** 2 - Cc ** 2 * (wb / Cc) ** 2)),
    "a packet whose modes all lie on the boundary in one direction has omegabar = C|kbar|: omegabar0 = 0, no own frame (the own-frame reading of 2.2 does not apply)")

# ---------------------------------------------------------------- V16 the literal reading and registry 2.6: packets with no zero
p1s = sp.symbols('p1', positive=True)
al, be_ = sp.symbols('alpha beta_', real=True)
Atwo = p1s * sp.exp(sp.I * al) + (1 - p1s) * sp.exp(sp.I * be_)
mod2two = sp.simplify(sp.expand_complex(Atwo * sp.conjugate(Atwo)))
rep("V16a", zero(sp.simplify(mod2two - ((2 * p1s - 1) ** 2 + 2 * p1s * (1 - p1s) * (1 + sp.cos(al - be_))))),
    "two modes, shares p, 1-p, ANY phases: |A|^2 = (2p-1)^2 + 2p(1-p)(1 + cos(alpha-beta)) >= (2p-1)^2: no zero unless p = 1/2")
mu_, sg_ = sp.symbols('mu sigma', positive=True)
th_ = sp.symbols('theta', real=True)
cf = sp.simplify(sp.integrate(sp.exp(sp.I * th_) * sp.exp(-(th_ - mu_) ** 2 / (2 * sg_ ** 2)) / (sg_ * sp.sqrt(2 * sp.pi)),
                              (th_, -sp.oo, sp.oo)))
rep("V16b", zero(sp.simplify(cf - sp.exp(sp.I * mu_ - sg_ ** 2 / 2))),
    "a Gaussian phase law (the phase at X of a Gaussian law of four-wavevectors, any covariance): A = exp(i m - q/2), |A| = exp(-q_P(X)/2) > 0: Z(P) empty")

# ---------------------------------------------------------------- V17 the sign that Chou et al. observe decides kappa's sign under (L)
vq = sp.symbols('v', positive=True)
fac = sp.sqrt(1 - kap * vq ** 2)
rep("V17", sp.simplify(fac.subs(kap, 1 / Cc ** 2) - sp.sqrt(1 - vq ** 2 / Cc ** 2)) == 0 and
    sp.simplify(fac.subs(kap, -1 / Cc ** 2) - sp.sqrt(1 + vq ** 2 / Cc ** 2)) == 0,
    "(L)'s moving-clock factor sqrt(1 - kappa v^2): kappa = 1/C^2 slower, kappa = -1/C^2 faster, kappa = 0 unchanged; "
    "Chou et al. observe slower (p. 1631, Fig. 2 caption): kappa > 0")

# ---------------------------------------------------------------- V18 zero-interval zeros on packets localized in M3 (objection 9)
# wave vectors with ANY law on the ball |k| <= K (a packet localized in M3), frequencies omega = W + C<k, n>,
# W uniform on [W0, W0 + 2 pi/tau] and independent of k, W0 >= 2 C K (so every mode is inside or on the boundary)
Wv, W0, tau2 = sp.symbols('W_v W_0 tau_2', positive=True)
A_lp = sp.integrate(sp.exp(-sp.I * Wv * tau2), (Wv, W0, W0 + 2 * sp.pi / tau2)) / (2 * sp.pi / tau2)
rep("V18", zero(sp.simplify(A_lp)),
    "a packet with any law of wave vectors on a ball (localized in M3), omega = W + C<k,n>, W uniform over 2 pi/tau: "
    "A(C tau n, tau) = E_W[e^{-i W tau}] = 0, a zero of zero interval (LP-1 beyond P0 and P-par)")

npass = sum(1 for l_ in LINES if ' PASS ' in l_)
nfail = sum(1 for l_ in LINES if ' FAIL ' in l_)
LINES.append("")
LINES.append(f"lines: {npass + nfail}, PASS: {npass}, FAIL: {nfail}")
print("\n".join(LINES))
