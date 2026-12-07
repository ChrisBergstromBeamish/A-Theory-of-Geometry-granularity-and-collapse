"""DERIVE-SPAN (R281), checks of the general statement SPAN-G and its steps.

Not load bearing: every result of DERIVE-SPAN is carried by its derivation (sections 3 and 4);
these are checks of steps, by exact algebra (sympy) and by 50-digit numerics (mpmath).
C = 1 in the numerics (C only sets the unit of speed; part (A) keeps C symbolic).

(A) exact: the boost of the two-part shell; the transverse step; the Moebius determinant; the
    pole step; the confined annihilator at zero momentum.
(B) 50 digits: the span of the differences between outcomes, for d = 1..4 distance coordinates,
    n = 2..4 parts, total momentum zero or not, against SPAN-G's prediction.
(C) 50 digits: the span from outcomes in a small open patch of the shell only (step 5, analyticity).
(D) 50 digits: with one distance coordinate and three parts, the annihilator found by the
    derivation's section 5 (lambda_a = c mu_a), tested on instances.
"""
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
random.seed(20261206)
ok = True
out = []


def say(s):
    out.append(s)
    print(s)


# ---------------------------------------------------------------- (A) exact algebra
C, q, V, e1s, e2s, s = sp.symbols('C q V e1s e2s s', positive=True)
g = 1 / sp.sqrt(1 - V**2 / C**2)
# CM frame: p1* = q n, p2* = -q n; n = (s, sqrt(1-s^2)) in the plane of V and one transverse unit m.
# lab (boost with speed V along the first axis): parallel and transverse components.
p1par = g * (q * s + V * e1s / C**2)
p2par = g * (-q * s + V * e2s / C**2)
p1perp = q * sp.sqrt(1 - s**2)
p2perp = -q * sp.sqrt(1 - s**2)
E1 = g * (e1s + q * V * s)
E2 = g * (e2s - q * V * s)
tot_par = sp.simplify(p1par + p2par)
tot_E = sp.simplify(E1 + E2)
say('(A1) the shell: total parallel momentum = %s, total energy = %s (no s: True/False) -> %s'
    % (tot_par, tot_E, (sp.diff(tot_par, s) == 0) and (sp.simplify(sp.diff(tot_E, s)) == 0)))
ok &= (sp.diff(tot_par, s) == 0) and (sp.simplify(sp.diff(tot_E, s)) == 0)
# mass shell of each part in the lab: E^2 - C^2 p^2 = (CM energy)^2 - C^2 q^2
m1 = sp.simplify(E1**2 - C**2 * (p1par**2 + p1perp**2) - (e1s**2 - C**2 * q**2))
m2 = sp.simplify(E2**2 - C**2 * (p2par**2 + p2perp**2) - (e2s**2 - C**2 * q**2))
say('(A2) each part keeps its own rest amount under the boost: %s, %s' % (m1, m2))
ok &= (m1 == 0) and (m2 == 0)
# velocities v = C^2 p / E
v1par, v2par = C**2 * p1par / E1, C**2 * p2par / E2
v1perp, v2perp = C**2 * p1perp / E1, C**2 * p2perp / E2
# (A3) transverse step: F constant in m -> l1perp/E1(s) = l2perp/E2(s) for all s -> l = 0
a1, a2 = sp.symbols('l1perp l2perp')
expr = sp.expand(a1 * E2 / g - a2 * E1 / g)   # a1 E2 - a2 E1 = 0 for every s
sol = sp.solve([sp.Poly(expr, s).coeff_monomial(1), sp.Poly(expr, s).coeff_monomial(s)], [a1, a2], dict=True)
say('(A3) transverse: l1perp E2(s) = l2perp E1(s) for every s has only the solution %s' % sol)
ok &= sol == [{a1: 0, a2: 0}]
# (A4) Moebius determinants of the parallel velocities as functions of s (nonzero: not constant)
f1 = sp.simplify(v1par)
f2 = sp.simplify(v2par)
num1, den1 = sp.fraction(sp.together(f1))
num2, den2 = sp.fraction(sp.together(f2))
det1 = sp.simplify(sp.Poly(num1, s).coeff_monomial(s) * sp.Poly(den1, s).coeff_monomial(1)
                   - sp.Poly(num1, s).coeff_monomial(1) * sp.Poly(den1, s).coeff_monomial(s))
say('(A4) part 1: v_par(s) = %s; its Moebius determinant = %s (zero only at q = 0 or V = C)' % (f1, sp.factor(det1)))
ok &= sp.simplify(det1) != 0
# (A5) pole step: l1 f1 + l2 f2 - k = 0 for every s in [-1, 1] -> l1 = l2 = k = 0
b1, b2, kk = sp.symbols('l1par l2par k')
numer = sp.expand(sp.numer(sp.together(b1 * f1 + b2 * f2 - kk)))
coeffs = sp.Poly(numer, s).all_coeffs()
sol5 = sp.solve(coeffs, [b1, b2, kk], dict=True)
say('(A5) parallel: l1 v1par(s) + l2 v2par(s) = k for every s has only the solution %s' % sol5)
ok &= sol5 == [{b1: 0, b2: 0, kk: 0}]
# (A6) zero momentum (V = 0): the annihilator l = (e1 w, e2 w): e1 v1 + e2 v2 = C^2 (p1 + p2) = 0
w = sp.symbols('w')
ann = sp.simplify((e1s * (C**2 * q / e1s) + e2s * (-C**2 * q / e2s)) * w)
say('(A6) zero momentum: e1 v1 + e2 v2 along any w = %s (the confined relation)' % ann)
ok &= ann == 0


# ---------------------------------------------------------------- numerics helpers
def rnd(lo, hi):
    return mp.mpf(random.uniform(lo, hi))


def unit(d):
    while True:
        x = [mp.mpf(random.gauss(0, 1)) for _ in range(d)]
        nn = mp.sqrt(sum(t * t for t in x))
        if nn > mp.mpf('0.1'):
            return [t / nn for t in x]


def energy(p, mu):
    return mp.sqrt(sum(t * t for t in p) + mu * mu)


def cm_outcome(mus, Ecm, d, patch=None):
    """A random point of the shell in the zero-momentum frame: momenta summing to zero, energies
    summing to Ecm (found by scaling a random zero-sum configuration)."""
    n = len(mus)
    while True:
        if patch is None:
            base = [[mp.mpf(random.gauss(0, 1)) for _ in range(d)] for _ in range(n - 1)]
        else:
            base = [[patch[a][i] + mp.mpf(random.uniform(-1, 1)) * mp.mpf('0.01') for i in range(d)]
                    for a in range(n - 1)]
        last = [-sum(base[a][i] for a in range(n - 1)) for i in range(d)]
        conf = base + [last]
        if sum(sum(t * t for t in p) for p in conf) < mp.mpf('1e-6'):
            continue
        f = lambda lam: sum(energy([lam * t for t in p], mu) for p, mu in zip(conf, mus)) - Ecm
        lam = mp.findroot(f, (mp.mpf(0), mp.mpf(100)), solver='bisect')
        lam = mp.findroot(f, lam)  # polish to the working precision (bisection stops near 1e-29)
        assert abs(f(lam)) < mp.mpf('1e-45')
        return [[lam * t for t in p] for p in conf], base


def boost(p, E, V):
    """Boost along the first axis with speed V (C = 1): returns lab momentum and energy."""
    gg = 1 / mp.sqrt(1 - V * V)
    pl = list(p)
    pl[0] = gg * (p[0] + V * E)
    return pl, gg * (E + V * p[0])


def velocities(conf, mus, V):
    vs = []
    for p, mu in zip(conf, mus):
        E = energy(p, mu)
        pl, El = boost(p, E, V) if V != 0 else (p, E)
        vs.extend([t / El for t in pl])
    return vs


def rank_of(rows):
    M = mp.matrix(rows)
    sv = mp.svd_r(M, compute_uv=False)
    big = max(abs(sv[i]) for i in range(len(sv)))
    return sum(1 for i in range(len(sv)) if abs(sv[i]) > big * mp.mpf('1e-35')), \
        min(abs(sv[i]) for i in range(min(M.rows, M.cols)))


# ---------------------------------------------------------------- (B) the span, by cases
say('(B) span of the differences between outcomes (50 digits; rank counted above 1e-35 of the largest)')
for d in (1, 2, 3, 4):
    for n in (2, 3, 4):
        for moving in (False, True):
            mus = [rnd(0.5, 3) for _ in range(n)]
            Ecm = sum(mus) + rnd(0.5, 2)
            V = rnd(0.1, 0.7) if moving else mp.mpf(0)
            pts = []
            npts = n * d + 6
            for _ in range(npts):
                conf, _b = cm_outcome(mus, Ecm, d)
                pts.append(velocities(conf, mus, V))
            diffs = [[pts[i][j] - pts[0][j] for j in range(n * d)] for i in range(1, npts)]
            r, smin = rank_of(diffs)
            if d >= 2:
                expected = d if (n == 2 and not moving) else n * d
            else:
                expected = None
            tag = ''
            if expected is not None:
                good = (r == expected)
                ok &= good
                tag = 'expected %d: %s' % (expected, 'PASS' if good else 'FAIL')
            else:
                tag = 'one distance coordinate: reported, not predicted by SPAN-G'
            say('    d = %d, n = %d, momentum %s: rank %d of %d; %s'
                % (d, n, 'not zero' if moving else 'zero', r, n * d, tag))

# ---------------------------------------------------------------- (C) an open patch only
say('(C) outcomes from a small open patch of the shell only (d = 3)')
for n, moving in ((2, True), (3, False), (3, True)):
    d = 3
    mus = [rnd(0.5, 3) for _ in range(n)]
    Ecm = sum(mus) + rnd(0.5, 2)
    V = rnd(0.1, 0.7) if moving else mp.mpf(0)
    _c, centre = cm_outcome(mus, Ecm, d)
    pts = []
    for _ in range(n * d + 6):
        conf, _b = cm_outcome(mus, Ecm, d, patch=centre)
        pts.append(velocities(conf, mus, V))
    diffs = [[pts[i][j] - pts[0][j] for j in range(n * d)] for i in range(1, len(pts))]
    r, smin = rank_of(diffs)
    good = r == n * d
    ok &= good
    say('    n = %d, momentum %s, patch of width 0.01: rank %d of %d (%s); smallest singular value %s'
        % (n, 'not zero' if moving else 'zero', r, n * d, 'PASS' if good else 'FAIL', mp.nstr(smin, 6)))

# ---------------------------------------------------------------- (D) one distance coordinate, three parts
say('(D) d = 1, n = 3: the one candidate annihilator lambda_a = c mu_a (section 5), tested')
for trial in range(4):
    n, d = 3, 1
    mus = [rnd(0.5, 3) for _ in range(n)]
    Ecm = sum(mus) + rnd(0.5, 2)
    V = rnd(0.1, 0.7) if trial % 2 else mp.mpf(0)
    vals = []
    for _ in range(12):
        conf, _b = cm_outcome(mus, Ecm, d)
        vs = velocities(conf, mus, V)
        vals.append(sum(mu * v for mu, v in zip(mus, vs)))
    spread = max(vals) - min(vals)
    say('    instance %d (momentum %s): sum mu_a v_a over 12 outcomes varies by %s (not constant: %s)'
        % (trial, 'not zero' if V != 0 else 'zero', mp.nstr(spread, 8), spread > mp.mpf('1e-30')))

say('span_checks: all predicted checks pass' if ok else 'span_checks: A CHECK FAILED')
