"""DERIVE-FOUR-DISTANCE: checks of every computed line (exact with sympy where possible,
mpmath at 60 digits otherwise). Run: python -I -B -X utf8 four_distance_checks.py

Each check prints its id, PASS or FAIL, and what it checks. Lines marked CORROBORATION are
random tests of a statement proved in the text; they are not load bearing.
"""
import random

import mpmath as mp
import sympy as sp

mp.mp.dps = 60
RESULTS = []


def check(cid, ok, what):
    RESULTS.append((cid, bool(ok)))
    print("%-5s %s  %s" % (cid, "PASS" if ok else "FAIL", what))


# ---------------------------------------------------------------------------------------
# F1. The change of readings (L) at one event: M(v) = [[A, -vA], [D, A]] on (x, t), with
# D = -kappa v A and A^2 (1 - kappa v^2) = 1 (SR-L2 to SR-L5). kappa = 1/C^2 keeps
# C^2 t^2 - x^2; kappa = -1/C^2 keeps C^2 t^2 + x^2 (the sum of squares).
v, x, t = sp.symbols("v x t", real=True)
C = sp.symbols("C", positive=True)
for name, kap, form in [("F1a", 1 / C**2, lambda X, T: C**2 * T**2 - X**2),
                        ("F1b", -1 / C**2, lambda X, T: C**2 * T**2 + X**2)]:
    A = 1 / sp.sqrt(1 - kap * v**2)
    D = -kap * v * A
    xp = A * x - v * A * t
    tp = D * x + A * t
    diff = sp.simplify(form(xp, tp) - form(x, t))
    check(name, diff == 0, "(L) with kappa = %s keeps %s" % (kap, form(x, t)))

# F2. The moving clock (x = v t): kappa = 1/C^2 gives t' = t sqrt(1 - v^2/C^2) (slower);
# kappa = -1/C^2 gives t' = t sqrt(1 + v^2/C^2) (faster).
for name, kap, expect in [("F2a", 1 / C**2, t * sp.sqrt(1 - v**2 / C**2)),
                          ("F2b", -1 / C**2, t * sp.sqrt(1 + v**2 / C**2))]:
    A = 1 / sp.sqrt(1 - kap * v**2)
    tp = (-kap * v * A) * (v * t) + A * t
    check(name, sp.simplify(tp - expect) == 0, "moving clock reads %s" % expect)

# F3. The phase is the polarisation of the interval: with K = (w/C, k) and X = (C t, x),
# eta = diag(-1, 1, 1, 1): eta(K, X) = <k, x> - w t.
w = sp.symbols("w", real=True)
k1, k2, k3, x1, x2, x3 = sp.symbols("k1 k2 k3 x1 x2 x3", real=True)
eta = sp.diag(-1, 1, 1, 1)
K = sp.Matrix([w / C, k1, k2, k3])
X = sp.Matrix([C * t, x1, x2, x3])
check("F3", sp.simplify((K.T * eta * X)[0] - (k1 * x1 + k2 * x2 + k3 * x3 - w * t)) == 0,
      "phase <k,x> - w t = eta(K, X), the bilinear form of the interval")

# F4. Phases are kept by a change of readings at a place (boost along x1), every mode and
# every step (boost_phase on file; here in 1+1, symbolic).
g, b = sp.symbols("gamma beta", positive=True)
gsub = {g: 1 / sp.sqrt(1 - b**2)}
xb = g * (x1 - b * C * t)
tb = g * (t - b * x1 / C)
wb = g * (w - b * C * k1)
kb = g * (k1 - b * w / C)
check("F4", sp.simplify((kb * xb - wb * tb - (k1 * x1 - w * t)).subs(gsub)) == 0,
      "k'x' - w't' = kx - wt under the change at a place")

# F5. d+ is the dual of the mode cone: max over |u| <= 1/C of |<u, x> - t| = |x|/C + |t|.
# Proof: |<u,x> - t| <= |u||x| + |t| <= |x|/C + |t|; attained at u = -sign(t) x/(C|x|).
random.seed(5)
ok = True
for _ in range(2000):
    xv = [mp.mpf(random.uniform(-3, 3)) for _ in range(3)]
    tv = mp.mpf(random.uniform(-3, 3))
    Cv = mp.mpf(random.uniform(0.2, 4))
    nx = mp.sqrt(sum(c * c for c in xv))
    sgn = 1 if tv >= 0 else -1
    u = [-sgn * c / (Cv * nx) for c in xv]
    val = abs(sum(a * c for a, c in zip(u, xv)) - tv)
    target = nx / Cv + abs(tv)
    if abs(val - target) > mp.mpf(10) ** -50:
        ok = False
    for _ in range(5):  # no sampled mode inside the cone exceeds it
        r = mp.mpf(random.uniform(0, 1)) / Cv
        d = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
        nd = mp.sqrt(sum(c * c for c in d))
        uu = [r * c / nd for c in d]
        if abs(sum(a * c for a, c in zip(uu, xv)) - tv) > target + mp.mpf(10) ** -50:
            ok = False
check("F5", ok, "d+/C is the largest phase per unit frequency over modes with |k| <= w/C (attained)")

# F6. Steps inside or on the causal boundary (|x| <= C t, t > 0) give every mode with
# |k| <= w/C a phase w t - <k,x> >= 0 (one-sided), and w t - <k,x> <= w d+(X)/C.
ok = True
for _ in range(2000):
    Cv = mp.mpf(random.uniform(0.2, 4))
    tv = mp.mpf(random.uniform(0.01, 3))
    d = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
    nd = mp.sqrt(sum(c * c for c in d))
    rx = mp.mpf(random.uniform(0, 1)) * Cv * tv
    xv = [rx * c / nd for c in d]
    wv = mp.mpf(random.uniform(0, 5))
    e = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
    ne = mp.sqrt(sum(c * c for c in e))
    rk = mp.mpf(random.uniform(0, 1)) * wv / Cv
    kv = [rk * c / ne for c in e]
    th = wv * tv - sum(a * c for a, c in zip(kv, xv))
    dplus = rx + Cv * tv
    if th < -mp.mpf(10) ** -50 or th > wv * dplus / Cv + mp.mpf(10) ** -50:
        ok = False
check("F6", ok, "CORROBORATION: one-sided phases inside or on the boundary, bounded by w d+/C")

# F7. kappa_c and 1/kappa_c: kappa_c = max_{x>0} (1 - cos x)/x, attained where
# tan(x/2) = x, i.e. y = x/2 solves tan y = 2 y. 1/kappa_c = a/(1 - cos a), a = 2 y.
y = mp.findroot(lambda s: mp.tan(s) - 2 * s, mp.mpf("1.1655"))
a_star = 2 * y
inv_kc = a_star / (1 - mp.cos(a_star))
# [Fix C21] (CHECK-FOUR-DISTANCE correction 21): the 50-digit display is compared as a string with
# the value this file prints (section 2) and with DERIVE-EPSILON-FLOOR's value (its line 126).
file_value_str = "1.3800501396893009480056300032072293857094039304015"
eps_floor_value_str = "1.3800501396893009480056300032072293857094039304015"
check("F7a", mp.nstr(inv_kc, 50) == file_value_str == eps_floor_value_str,
      "[Fix C21] 1/kappa_c = %s (50 digits shown): equal in all 50 digits shown to this file's and "
      "DERIVE-EPSILON-FLOOR's value (its line 126)" % mp.nstr(inv_kc, 50))
grid_ok = all((1 - mp.cos(mp.mpf(s) / 100)) / (mp.mpf(s) / 100) <= 1 / inv_kc + mp.mpf(10) ** -50
              for s in range(1, 2000))
check("F7b", grid_ok, "CORROBORATION: (1 - cos x)/x <= kappa_c on a grid of (0, 20)")
print("      a* = %s" % mp.nstr(a_star, 50))
print("      kappa_c = %s" % mp.nstr(1 / inv_kc, 50))

# F8. The three-point packet at a pure-space step (x, 0), |x| = Xs: a zero mode with share p0
# and two modes k = +-(a*/Xs) e with w = C a*/Xs (on the boundary), shares (1 - p0)/2 each.
# Its pairing at (x, 0) is p0 + (1 - p0) cos a*; zero for 1 - p0 = 1/(1 - cos a*).
p0 = 1 - 1 / (1 - mp.cos(a_star))
pair = p0 + (1 - p0) * mp.cos(a_star)
EQ_d_over_C = (1 - p0) * a_star  # (E/Q) * d+ / C with E/Q = (1 - p0) C a*/Xs, d+ = Xs
check("F8a", 0 <= p0 <= 1 and abs(pair) < mp.mpf(10) ** -55,
      "three-point packet: p0 = %s in [0,1], pairing 0 at the step" % mp.nstr(p0, 30))
check("F8b", abs(EQ_d_over_C - inv_kc) < mp.mpf(10) ** -55,
      "(E/Q) d+/C = 1/kappa_c exactly at that zero (the 4D window floor attained)")
ratio = 2 / (mp.pi * (1 / inv_kc))  # (1/kappa_c) / (pi/2)
print("      (1/kappa_c)/(pi/2) = 2/(pi kappa_c) = %s" % mp.nstr(ratio, 50))
check("F8c", ratio < 1, "1/kappa_c < pi/2: the 4D window floor lies below h/(4T)")

# F9. Two-sided phases: 1 - cos u <= kappa_c |u| for every real u (even), so at every zero
# <|theta|> >= 1/kappa_c. Random three-atom phase laws with a zero of the pairing.
ok = True
cnt = 0
for _ in range(3000):
    th = [mp.mpf(random.uniform(-6, 6)) for _ in range(3)]
    M = mp.matrix([[1, 1, 1], [mp.cos(th[0]), mp.cos(th[1]), mp.cos(th[2])],
                   [mp.sin(th[0]), mp.sin(th[1]), mp.sin(th[2])]])
    try:
        p = mp.lu_solve(M, mp.matrix([1, 0, 0]))
    except ZeroDivisionError:
        continue
    if min(p) < 0:
        continue
    cnt += 1
    mabs = sum(p[i] * abs(th[i]) for i in range(3))
    mean = sum(p[i] * th[i] for i in range(3))
    var = sum(p[i] * (th[i] - mean) ** 2 for i in range(3))
    if mabs < inv_kc - mp.mpf(10) ** -40 or var < mp.pi**2 / 4 - mp.mpf(10) ** -40:
        ok = False
check("F9", ok and cnt > 100,
      "CORROBORATION: %d random zero-pairing phase laws: <|theta|> >= 1/kappa_c and Var >= pi^2/4" % cnt)

# F10. One-sided phases (steps inside or on the boundary): at a zero <theta> >= pi/2
# (zero_energy_floor on file); attained by the two-point law {0, pi}, equal shares.
ok = True
cnt = 0
for _ in range(3000):
    th = [mp.mpf(random.uniform(0, 7)) for _ in range(3)]
    M = mp.matrix([[1, 1, 1], [mp.cos(th[0]), mp.cos(th[1]), mp.cos(th[2])],
                   [mp.sin(th[0]), mp.sin(th[1]), mp.sin(th[2])]])
    try:
        p = mp.lu_solve(M, mp.matrix([1, 0, 0]))
    except ZeroDivisionError:
        continue
    if min(p) < 0:
        continue
    cnt += 1
    if sum(p[i] * th[i] for i in range(3)) < mp.pi / 2 - mp.mpf(10) ** -40:
        ok = False
check("F10", ok and cnt > 50, "CORROBORATION: %d one-sided zero laws have <theta> >= pi/2" % cnt)

# F11. The quadratic form floor (Mandelstam-Tamm on the phase law): at threshold eta,
# |A| <= eta forces Var(theta) >= arccos(eta)^2; attained by {0, 2 arccos eta}, equal shares.
ok = True
for e in [mp.mpf(0), mp.mpf(1) / 4, mp.mpf(1) / 2, mp.mpf(9) / 10]:
    s = 2 * mp.acos(e)
    A2 = abs((1 + mp.expjpi(s / mp.pi)) / 2)
    var = (s / 2) ** 2
    if abs(A2 - e) > mp.mpf(10) ** -50 or abs(var - mp.acos(e) ** 2) > mp.mpf(10) ** -50:
        ok = False
check("F11a", ok, "two-point law {0, 2 arccos eta}: |A| = eta and Var = arccos(eta)^2 (attained)")
ok = True
for _ in range(5000):
    n = random.choice([2, 3, 4, 5])
    th = [mp.mpf(random.uniform(-4, 4)) for _ in range(n)]
    p = [mp.mpf(random.random()) for _ in range(n)]
    sp_ = sum(p)
    p = [q / sp_ for q in p]
    A = sum(q * mp.expj(h) for q, h in zip(p, th))
    mean = sum(q * h for q, h in zip(p, th))
    sig = mp.sqrt(sum(q * (h - mean) ** 2 for q, h in zip(p, th)))
    if mp.acos(min(abs(A), 1)) > sig + mp.mpf(10) ** -40:
        ok = False
    if 1 - abs(A) > sig**2 / 2 + mp.mpf(10) ** -40:  # the elementary form
        ok = False
check("F11b", ok, "CORROBORATION: arccos|A| <= sigma and 1 - |A| <= sigma^2/2 on 5000 random laws")

# F12. The quadratic form is the curvature of the overlap at the zero step:
# |A(eps Y)|^2 = 1 - eps^2 Var(theta(Y)) + O(eps^4), symbolic for three modes.
eps = sp.symbols("epsilon", real=True)
q1, q2 = sp.symbols("q1 q2", positive=True)
q3 = 1 - q1 - q2
a1, a2, a3 = sp.symbols("a1 a2 a3", real=True)  # phases theta_j(Y)
Ae = q1 * sp.exp(sp.I * eps * a1) + q2 * sp.exp(sp.I * eps * a2) + q3 * sp.exp(sp.I * eps * a3)
mod2 = sp.expand(Ae * sp.conjugate(Ae))
ser = sp.series(mod2, eps, 0, 4).removeO()
mean_ = q1 * a1 + q2 * a2 + q3 * a3
var_ = q1 * a1**2 + q2 * a2**2 + q3 * a3**2 - mean_**2
check("F12", sp.simplify(sp.expand(ser - (1 - eps**2 * var_))) == 0,
      "|A(eps Y)|^2 = 1 - eps^2 Var(theta(Y)) + O(eps^4)")

# F13. The quadratic form is one number for every observer: each phase is kept (F4) and the
# shares are kept (SHARE-M), so Var of the phases is kept. Symbolic: two modes, 1+1.
w1, w2, kk1, kk2, s1 = sp.symbols("w1 w2 kk1 kk2 s1", real=True)
th1 = kk1 * x1 - w1 * t
th2 = kk2 * x1 - w2 * t
th1b = (g * (kk1 - b * w1 / C)) * xb - (g * (w1 - b * C * kk1)) * tb
th2b = (g * (kk2 - b * w2 / C)) * xb - (g * (w2 - b * C * kk2)) * tb
vr = s1 * (1 - s1) * (th1 - th2) ** 2
vrb = s1 * (1 - s1) * (th1b - th2b) ** 2
check("F13", sp.simplify((vrb - vr).subs(gsub)) == 0, "X^T Sigma X kept by the change at a place (with SHARE-M)")

# F14. The speed factors. A packet with no wave vector in its own frame, modes (w_j, 0):
# read by an observer moving at -beta C (the packet moves at +beta C): modes (g w_j, g w_j beta/C).
# At the observer's place (x' = 0): phase -g w_j t', so A'(0, t') = A_B(0, g t'): every own
# pure-time zero tau is read at tau/g. The packet's own step (0, tau) is read (g beta C tau, g tau).
tau = sp.symbols("tau", positive=True)
ph_obs = (g * w * b / C) * 0 - (g * w) * t
check("F14a", sp.simplify(ph_obs - (-w * (g * t))) == 0, "A'(0, t') = A_B(0, gamma t'): own zero tau read at tau/gamma")
xr, tr = g * b * C * tau, g * tau
dplus_r = xr + C * tr
d2_r = sp.sqrt(xr**2 + C**2 * tr**2)
s2_r = xr**2 - C**2 * tr**2
check("F14b", sp.simplify((dplus_r - g * (1 + b) * C * tau)) == 0, "d+ of the own step read k = gamma(1+beta) times")
check("F14c", sp.simplify(d2_r - g * sp.sqrt(1 + b**2) * C * tau) == 0, "d2 of the own step read gamma sqrt(1+beta^2) times")
check("F14d", sp.simplify((s2_r + C**2 * tau**2).subs(gsub)) == 0, "interval of the own step: the same number")
# F14e. Every packet with no mean wave vector in its own frame: the mean frequency read on the
# observer's axis is gamma times its own (the ML floor on that axis is 1/gamma times).
wbar, kbar = sp.symbols("wbar kbar", real=True)
mean_read = g * (wbar - b * C * kbar)
check("F14e", sp.simplify(mean_read.subs(kbar, 0) - g * wbar) == 0, "mean frequency on the observer's axis = gamma * own (kbar = 0)")

# F15. The sum of four squares under a change at a place: the (x_par, C t) block is
# gamma [[1, -beta], [-beta, 1]], eigenvalues gamma (1 -+ beta) = 1/k, k: d2' in [d2/k, k d2],
# both ends on steps of zero interval (eigenvectors x_par = +-C t).
Mb = g * sp.Matrix([[1, -b], [-b, 1]])
ev = sorted([sp.simplify(e) for e in Mb.eigenvals().keys()], key=lambda e: str(e))
check("F15", set(sp.simplify(e) for e in ev) == {sp.simplify(g * (1 - b)), sp.simplify(g * (1 + b))},
      "four squares read within [1/k, k], ends on steps of zero interval")

# F16. Light-path steps (|x| = C t): the duo with a zero mode and a mode against the step,
# k = -(w/C) n, shares 1/2: phase -2 w t, zero at t = pi/(2w); E/Q = w/2.
wv_ = sp.symbols("wv", positive=True)
t0 = sp.pi / (2 * wv_)
EQ = wv_ / 2
check("F16a", sp.simplify(EQ * (2 * C * t0) / C - sp.pi / 2) == 0, "light-path zero: (E/Q) d+/C = pi/2 (attained)")
check("F16b", sp.simplify(EQ * (sp.sqrt(2) * C * t0) / C - sp.pi / (2 * sp.sqrt(2))) == 0,
      "light-path zero: (E/Q) d2/C = pi/(2 sqrt 2) (attained): the four-squares window floor is at most this")
print("      pi/(2 sqrt 2) = %s ; 1/(sqrt2 kappa_c) = %s" % (mp.nstr(mp.pi / (2 * mp.sqrt(2)), 40),
                                                         mp.nstr(inv_kc / mp.sqrt(2), 40)))
check("F16c", inv_kc / mp.sqrt(2) < mp.pi / (2 * mp.sqrt(2)) < inv_kc < mp.pi / 2,
      "order: 1/(sqrt2 kc) < pi/(2 sqrt2) < 1/kc < pi/2")

# F17. Zero-interval zeros for every packet with no wave vector: A(C t n, t) = A(0, t), every
# unit n; and for every packet the light-path pairing is the pure-time pairing of the packet
# with frequencies w_j - C <k_j, n> (>= 0 when |k_j| <= w_j/C).
kn = sp.symbols("kn", real=True)
ph_lp = kn * C * t - w * t
check("F17", sp.simplify(ph_lp - (-(w - C * kn) * t)) == 0, "light-path phase = -(w - C<k,n>) t (Doppler packet)")

# F18. The product composition J x at threshold zero: the joint pairing is zero exactly when one
# member's is; K14 (modes 0 and 2, equal shares): |p| = |cos t|; own zero pi/2; joint zero pi/2
# for every N; at eta = 1/2 the joint least step arccos(2^(-1/N)) (on file) falls with N.
ok = True
for N in range(1, 9):
    if abs(mp.cos(mp.pi / 2) ** N) > mp.mpf(10) ** -50:
        ok = False
    tn = mp.acos(mp.mpf(2) ** (-mp.mpf(1) / N))
    if abs(abs(mp.cos(tn)) ** N - mp.mpf(1) / 2) > mp.mpf(10) ** -50:
        ok = False
check("F18", ok, "Jx: joint zero at pi/2 for N = 1..8 (eta = 0); arccos(2^(-1/N)) at eta = 1/2 (members of the class)")

# F19. NEAREST read in another observer's frame selects another event: a packet with no wave
# vector has zeros on the surfaces t_B = tau; an observer moving at speed beta C along n reads
# d+ on that surface as f(s) = |s| + |C tau/g + beta s| (s the coordinate along n), least
# uniquely at s = 0: the event (x' = 0, t' = tau/g), which is (x_B, t_B) = (-beta C tau n, tau).
s_ = sp.symbols("s", real=True)
vals_ok = True
for bv in [sp.Rational(1, 10), sp.Rational(1, 2), sp.Rational(9, 10)]:
    gv = 1 / sp.sqrt(1 - bv**2)
    f = lambda sv: abs(sv) + abs(C * tau / gv + bv * sv)
    base = f(0)
    for sv in [sp.Rational(k, 7) * C * tau for k in range(-30, 31) if k != 0]:
        if not sp.simplify(f(sv) - base) > 0:
            vals_ok = False
    xB = gv * (0 - bv * C * (tau / gv))
    if sp.simplify(xB + bv * C * tau) != 0:
        vals_ok = False
check("F19", vals_ok, "observer's least d+ on t_B = tau is at its own place: event (-beta C tau n, tau) in the packet's frame")

# F20. The invariant mean floor on steps inside or on the boundary: E t - <P, x> >= (pi/2) Q.
# The light-path duo (zero mode; mode w with k = -(w/C) n; shares 1/2; Q = 1) at its zero
# t = pi/(2w), x = C t n: E t - <P, x> = pi/2 exactly, and E t = pi/4 (so a window on the
# observer's clock alone, |t| <= T, over every step inside or on the boundary gives h/(8T)).
Et = (wv_ / 2) * t0
Px = (-(wv_ / C) / 2) * (C * t0)
check("F20a", sp.simplify(Et - Px - sp.pi / 2) == 0, "light-path duo: E t - <P,x> = pi/2 (Q = 1): the invariant floor attained")
check("F20b", sp.simplify(Et - sp.pi / 4) == 0, "light-path duo: E t = pi/4: the time-window floor h/(8T) attained")

# F21. With pure-space zeros counted and a window on time alone, no floor: the three-point
# packet of F8 at the step (x, 0), |x| = Xs, has E = Q C/(kappa_c Xs) -> 0 as Xs grows, t = 0.
Es = [inv_kc / mp.mpf(Xs) for Xs in (1, 10, 10**3, 10**6)]  # Q = C = 1
check("F21", all(Es[i + 1] < Es[i] for i in range(3)) and Es[-1] < mp.mpf(10) ** -5,
      "pure-space zeros at t = 0 with energy Q C/(kappa_c |x|): no floor in a time-only window")

# F22. In relative motion the kept number of a step is E t - <P, x>, not E t: a body of own
# energy E0 and own step (0, tau) is read with energy g E0, momentum g E0 v/C^2 and step
# (g v tau, g tau); E t - P x = E0 tau, while the product of the read energy and read time
# is g^2 E0 tau.
E0 = sp.symbols("E0", positive=True)
vv = b * C
Er, Pr, xr2, tr2 = g * E0, g * E0 * vv / C**2, g * vv * tau, g * tau
check("F22a", sp.simplify((Er * tr2 - Pr * xr2).subs(gsub) - E0 * tau) == 0, "E t - <P,x> of the own step: E0 tau for every reader")
check("F22b", sp.simplify(Er * tr2 - g**2 * E0 * tau) == 0, "read energy times read time: gamma^2 E0 tau")

# F23. The product composition: for independent member phase laws the joint phase is the sum,
# and its variance is the sum of the members' variances (two members, two atoms each).
pa, pb = sp.symbols("pa pb", positive=True)
u1, u2, z1, z2 = sp.symbols("u1 u2 z1 z2", real=True)
lawA = [(pa, u1), (1 - pa, u2)]
lawB = [(pb, z1), (1 - pb, z2)]
mA = sum(p * h for p, h in lawA)
mB = sum(p * h for p, h in lawB)
vA = sum(p * (h - mA) ** 2 for p, h in lawA)
vB = sum(p * (h - mB) ** 2 for p, h in lawB)
mJ = sum(p * q * (h + z) for p, h in lawA for q, z in lawB)
vJ = sum(p * q * (h + z - mJ) ** 2 for p, h in lawA for q, z in lawB)
check("F23", sp.simplify(sp.expand(vJ - vA - vB)) == 0, "J x: the joint quadratic form is the sum of the members' forms")

# =======================================================================================
# Lines added by the fix of CHECK-FOUR-DISTANCE (each tagged [Fix Cn], n the check's
# correction). Lines F1 to F23 above are unchanged except F7a ([Fix C21]).
# =======================================================================================

# F24 [Fix C2] (corrections 1 to 3). REG-IN with a window on time alone: on CB-INSIDE every
# step inside or on the boundary (t > 0) has <k_j, x> <= |k_j||x| <= (w_j/C)(C t) = w_j t, so
# <P, x> <= E t and 2 E t >= E t - <P, x> >= (pi/2) Q (Q-4): E t >= (pi/4) Q, the floor h/(8T)
# at Q = hbar (attained: F20b). CORROBORATION on random three-mode packets that have a zero at a
# random step inside or on the boundary (shares solved for the zero, kept where nonnegative).
ok = True
cnt = 0
for _ in range(4000):
    Cv = mp.mpf(random.uniform(0.2, 4))
    tv = mp.mpf(random.uniform(0.05, 3))
    d = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
    nd = mp.sqrt(sum(c * c for c in d))
    rx = mp.mpf(random.uniform(0, 1)) * Cv * tv
    xv = [rx * c / nd for c in d]
    modes = []
    for _j in range(3):
        wv = mp.mpf(random.uniform(0, 4))
        e = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
        ne = mp.sqrt(sum(c * c for c in e))
        rk = mp.mpf(random.uniform(0, 1)) * wv / Cv
        modes.append((wv, [rk * c / ne for c in e]))
    th = [wv * tv - sum(a * c for a, c in zip(kv, xv)) for wv, kv in modes]
    M = mp.matrix([[1, 1, 1], [mp.cos(th[0]), mp.cos(th[1]), mp.cos(th[2])],
                   [mp.sin(th[0]), mp.sin(th[1]), mp.sin(th[2])]])
    try:
        p = mp.lu_solve(M, mp.matrix([1, 0, 0]))
    except ZeroDivisionError:
        continue
    if min(p) < 0:
        continue
    cnt += 1
    Et = sum(p[i] * modes[i][0] for i in range(3)) * tv
    if Et < mp.pi / 4 - mp.mpf(10) ** -40:
        ok = False
check("F24", ok and cnt > 50,
      "[Fix C2] CORROBORATION: %d random zeros at steps inside or on the boundary (CB-INSIDE): E t >= (pi/4) Q, "
      "the REG-IN time-window floor h/(8T) (attained: F20b)" % cnt)

# F25 [Fix C6]. Q-1 (ii) without FLAT-STEP: the proof applies (i) to the phase law scaled by 1/n
# (variance V/n^2), so |c(1/n)| >= 1 - V/(2 n^2), and the path bound n arccos(1 - V/(2 n^2))
# decreases to sqrt(V). Exact limit (sympy); monotone decrease at 60 digits for several V.
nn_, VV = sp.symbols("n V", positive=True)
lim_ok = sp.simplify(sp.limit(nn_ * sp.acos(1 - VV / (2 * nn_**2)), nn_, sp.oo) - sp.sqrt(VV)) == 0
mono_ok = True
for Vv in [mp.mpf(1) / 2, mp.pi**2 / 4, mp.mpf("3.7"), mp.mpf(10)]:
    n0 = int(mp.ceil(mp.sqrt(Vv))) + 1
    vals = [n * mp.acos(1 - Vv / (2 * n * n)) for n in range(n0, n0 + 200)]
    if not all(vals[i + 1] < vals[i] for i in range(len(vals) - 1)) or not all(v > mp.sqrt(Vv) for v in vals):
        mono_ok = False
check("F25", lim_ok and mono_ok,
      "[Fix C6] n arccos(1 - V/(2n^2)) decreases to sqrt(V) (exact limit; 200 terms at 60 digits for 4 values of V): "
      "(ii) needs only the phase law scaled by 1/n, no step X/n")

# F26 [Fix C7]. Q-2's remainder: on the phase law of Student's t with 3 degrees of freedom
# (density 2/(pi sqrt3) (1 + u^2/3)^-2: variance 3, no fourth moment), the pairing at scale s
# is phi(s) = (1 + sqrt3 s) e^{-sqrt3 s} (s >= 0), and |phi(s)|^2 = 1 - 3 s^2 + 2 sqrt3 s^3 + O(s^4):
# the remainder after 1 - Var s^2 is O(s^3), not O(s^4).
uu, ss = sp.symbols("u s", positive=True)
dens = 2 / (sp.pi * sp.sqrt(3)) * (1 + uu**2 / 3) ** -2
norm_ok = sp.simplify(2 * sp.integrate(dens, (uu, 0, sp.oo)) - 1) == 0
var_ok = sp.simplify(2 * sp.integrate(uu**2 * dens, (uu, 0, sp.oo)) - 3) == 0
fourth_inf = sp.integrate(uu**4 * dens, (uu, 0, sp.oo)) == sp.oo
phi = (1 + sp.sqrt(3) * ss) * sp.exp(-sp.sqrt(3) * ss)
cf_ok = True
for sv in ["0.5", "1", "2.5"]:
    s_m = mp.mpf(sv)
    num = 2 * mp.quadosc(lambda u_: 2 / (mp.pi * mp.sqrt(3)) * (1 + u_**2 / 3) ** -2 * mp.cos(s_m * u_), [0, mp.inf],
                         omega=s_m)
    if abs(num - (1 + mp.sqrt(3) * s_m) * mp.exp(-mp.sqrt(3) * s_m)) > mp.mpf(10) ** -40:
        cf_ok = False
ser3 = sp.series(phi**2, ss, 0, 4).removeO()
rem_ok = sp.simplify(sp.expand(ser3 - (1 - 3 * ss**2 + 2 * sp.sqrt(3) * ss**3))) == 0
check("F26", norm_ok and var_ok and fourth_inf and cf_ok and rem_ok,
      "[Fix C7] t3 phase law (variance 3, fourth moment infinite): |A(s)|^2 = 1 - 3 s^2 + 2 sqrt3 s^3 + ...: "
      "o(eps^2) under SECOND; O(eps^4) needs finite fourth moments")

# F27 [Fix C11]. The ALERT at every threshold: on P0 the pairing depends on t_P alone, so the passing
# set at threshold eta is a union of slabs in t_P, and the next step lies in the half space
# t_P >= tau_eta. In O's reading (O moving at beta C along n), t_P = gamma (t' - beta s / C).
# Least of d+ = |x'| + C|t'| (|x'| >= |s|) over that half space: C tau_eta/gamma, only at O's axis
# point (0, tau_eta/gamma). By hand: t' >= 0 gives |s| + C t' >= C tau_eta/gamma + (|s| + beta s),
# zero excess only at s = 0; t' < 0 needs |s| > C tau_eta/(gamma beta) > C tau_eta/gamma.
# Exact check on a rational grid (C = tau_eta = 1 by homogeneity of d+ and the half space).
grid_ok = True
for bv in [sp.Rational(1, 10), sp.Rational(1, 2), sp.Rational(9, 10)]:
    gv = 1 / sp.sqrt(1 - bv**2)
    base = 1 / gv
    for ks in range(-21, 22):
        sv = sp.Rational(ks, 7)
        tmin = 1 / gv + bv * sv  # the boundary t_P = tau_eta in O's reading
        for m in range(0, 6):
            tv_ = tmin + sp.Rational(m, 3)
            dp = abs(sv) + abs(tv_)
            excess = dp - base
            if ks == 0 and m == 0:
                if sp.simplify(excess) != 0:
                    grid_ok = False
            elif not (sp.N(excess, 50) > 0):
                grid_ok = False
check("F27", grid_ok,
      "[Fix C11] at every threshold: over the half space t_P >= tau_eta, O's least d+ is C tau_eta/gamma, "
      "only at O's own axis point (3 speeds, 258 exact points each)")

# F28 [Fix C12]. A packet whose modes all lie on the boundary in one direction n (k_j = (w_j/C) n,
# any shares) has wbar = C |kbar|: wbar0 = 0, no own frame.
pp1, pp2 = sp.symbols("pp1 pp2", positive=True)
ww1, ww2, ww3 = sp.symbols("ww1 ww2 ww3", positive=True)
pp3 = 1 - pp1 - pp2
wbar_ = pp1 * ww1 + pp2 * ww2 + pp3 * ww3
kbar_ = (pp1 * ww1 + pp2 * ww2 + pp3 * ww3) / C  # |kbar| along n
check("F28", sp.simplify(wbar_**2 - C**2 * kbar_**2) == 0,
      "[Fix C12] modes all on the boundary in one direction: wbar^2 - C^2 |kbar|^2 = 0, so wbar0 = 0 (no own frame)")

# F29 [Fix C15]. The J x class of N identical members (frequencies 0 and W, shares 1/2, no wave
# vector, every W > 0): a member's pure-time pairing has |p(t)| = |cos(W t/2)|; the joint |p|^N <= eta
# first at t = 2 arccos(eta^(1/N))/W; at eta = 0 this is pi/W for every N. Room inside the own gap
# (2 x joint floor <= own floor 2 arccos(eta)/W) exactly when eta^(1/N) >= cos(arccos(eta)/2)
# = sqrt((1 + eta)/2), i.e. N >= N0(eta) = 2 ln eta / ln((1 + eta)/2): N0(1/2) has least whole 5;
# N0 -> infinity as eta -> 0. K14 is the member W = 2, eta = 1/2 (F18).
Wc = sp.symbols("W", positive=True)
Nc = sp.symbols("N", positive=True, integer=True)
etac = sp.symbols("eta", positive=True)
tt_ = sp.symbols("t", positive=True)
pt = (1 + sp.exp(-sp.I * Wc * tt_)) / 2
modp_ok = sp.simplify(sp.expand(pt * sp.conjugate(pt)) - sp.cos(Wc * tt_ / 2) ** 2) == 0
tj = 2 * sp.acos(etac ** (1 / Nc)) / Wc
hit_ok = sp.simplify(sp.cos(Wc * tj / 2) - etac ** (1 / Nc)) == 0
zero_ok = sp.simplify(sp.limit(tj, etac, 0, "+") - sp.pi / Wc) == 0
half_ok = sp.simplify(sp.cos(sp.acos(etac) / 2) ** 2 - (1 + etac) / 2) == 0
N0c = 2 * sp.log(etac) / sp.log((1 + etac) / 2)
n0_half = mp.mpf(2) * mp.log(mp.mpf(1) / 2) / mp.log(mp.mpf(3) / 4)
room = lambda N_, e_: 2 * (2 * mp.acos(e_ ** (mp.mpf(1) / N_))) <= 2 * mp.acos(e_)
n0_ok = (4 < n0_half < 5) and (not room(4, mp.mpf(1) / 2)) and room(5, mp.mpf(1) / 2)
grow_ok = sp.limit(N0c, etac, 0, "+") == sp.oo
check("F29", modp_ok and hit_ok and zero_ok and half_ok and n0_ok and grow_ok,
      "[Fix C15] J x class: joint pure-time floor 2 arccos(eta^(1/N))/W, pi/W at eta = 0 for every N; room exactly when "
      "N >= 2 ln eta/ln((1+eta)/2) (at eta = 1/2: %s, least whole 5); no bound as eta -> 0" % mp.nstr(n0_half, 30))

# F30 [Fix C18]. A packet localized in M3: any law of wave vectors on a ball |k| <= K, frequencies
# w = W + C<k, n> with W >= 2 C K (so w >= W - C K >= C K >= C|k|: every mode inside or on the
# boundary), W spread evenly over an interval of length 2 pi/tau, independent of k. At the step
# (C tau n, tau): each phase is <k, C tau n> - (W + C<k, n>) tau = -W tau, so A = E_W[e^{-i W tau}] = 0.
ka, kb, kc_, na, nb, nc = sp.symbols("ka kb kc na nb nc", real=True)
W0, Wv = sp.symbols("W0 Wv", positive=True)
kn_ = ka * na + kb * nb + kc_ * nc
phase_lp = ka * (C * tau * na) + kb * (C * tau * nb) + kc_ * (C * tau * nc) - (Wv + C * kn_) * tau
ph_ok = sp.simplify(phase_lp - (-Wv * tau)) == 0
avg = sp.integrate(sp.exp(-sp.I * Wv * tau), (Wv, W0, W0 + 2 * sp.pi / tau)) * tau / (2 * sp.pi)
avg_ok = sp.simplify(sp.expand(avg, complex=True)) == 0
check("F30", ph_ok and avg_ok,
      "[Fix C18] packet localized in M3 (wave vectors on a ball, w = W + C<k,n>, W even over 2 pi/tau): "
      "A(C tau n, tau) = 0, a zero of zero interval")

# F31 [Fix C19]. Packets with no zero. (a) Two modes, shares p and 1 - p, ANY phases a, b:
# |A|^2 = (2p - 1)^2 + 2p(1 - p)(1 + cos(a - b)) >= (2p - 1)^2 > 0 unless p = 1/2.
# (b) A Gaussian law of four-wavevectors gives a Gaussian phase law at X, mean m, variance
# q = q_P(X): A = exp(i m - q/2), |A| = exp(-q/2) > 0.
pq = sp.symbols("p", positive=True)
al_, be_ = sp.symbols("alpha beta_", real=True)
A2m = pq * sp.exp(sp.I * al_) + (1 - pq) * sp.exp(sp.I * be_)
two_ok = sp.simplify(sp.expand(A2m * sp.conjugate(A2m), complex=True)
                     - ((2 * pq - 1) ** 2 + 2 * pq * (1 - pq) * (1 + sp.cos(al_ - be_)))) == 0
thg = sp.symbols("theta", real=True)
mg = sp.symbols("m", real=True)
qg = sp.symbols("q", positive=True)
gauss = sp.exp(-(thg - mg) ** 2 / (2 * qg)) / sp.sqrt(2 * sp.pi * qg)
Ag = sp.integrate(sp.exp(sp.I * thg) * gauss, (thg, -sp.oo, sp.oo))
g_ok = sp.simplify(Ag - sp.exp(sp.I * mg - qg / 2)) == 0
check("F31", two_ok and g_ok,
      "[Fix C19] no zero: two modes of unequal shares at any phases (|A|^2 >= (2p-1)^2); a Gaussian law "
      "(|A| = exp(-q_P/2) > 0)")

print()
npass = sum(1 for _, o in RESULTS if o)
print("checks: %d, PASS: %d, FAIL: %d" % (len(RESULTS), npass, len(RESULTS) - npass))
