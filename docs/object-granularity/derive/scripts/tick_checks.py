# DERIVE-TICK checks (object-granularity a12; FIX_LOG_2 T-2).
# Run: python -I -B -X utf8 tick_checks.py  (output: tick_checks_output.txt beside it)
# Exact checks with sympy; numerical checks with mpmath at 40 digits.
# The random packets are CHECKS of general statements proved by hand in DERIVE-TICK.md;
# they carry nothing (no load-bearing step rests on a sampled case).

import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
random.seed(20261206)
OUT = []


def say(tag, ok, note=""):
    OUT.append(f"{tag}: {'True' if ok else 'FALSE'}{('  ' + note) if note else ''}")


# ---------------------------------------------------------------- helpers
def pairing_t(shares, freqs, t):
    """Pure-time pairing A(0,t) = sum_j p_j exp(-i w_j t)."""
    return mp.fsum([p * mp.expj(-w * t) for p, w in zip(shares, freqs)])


def tau_min(shares, freqs, eta, T, steps):
    """Least t >= 0 with |A(0,t)| <= eta on [0,T]: scan, then bisect. None if not reached."""
    prev_t = mp.mpf(0)
    prev_v = abs(pairing_t(shares, freqs, prev_t)) - eta
    if prev_v <= 0:
        return mp.mpf(0)
    for k in range(1, steps + 1):
        t = T * k / steps
        v = abs(pairing_t(shares, freqs, t)) - eta
        if v <= 0:
            a, b = prev_t, t
            for _ in range(140):
                c = (a + b) / 2
                if abs(pairing_t(shares, freqs, c)) - eta <= 0:
                    b = c
                else:
                    a = c
            return b
        prev_t, prev_v = t, v
    return None


def rand_shares(n):
    raw = [mp.mpf(random.random()) + mp.mpf('1e-3') for _ in range(n)]
    s = mp.fsum(raw)
    return [r / s for r in raw]


# ---------------------------------------------------------------- A. the phase-interval lemma
# If every phase lies in [m - L/2, m + L/2] with 0 <= L <= pi, then |sum p e^{i theta}| >= cos(L/2).
worst = mp.mpf(10)
for _ in range(20000):
    n = random.randint(1, 14)
    p = rand_shares(n)
    L = mp.pi * mp.mpf(random.random())
    m = 2 * mp.pi * mp.mpf(random.random())
    th = [m - L / 2 + L * mp.mpf(random.random()) for _ in range(n)]
    A = mp.fsum([pj * mp.expj(t) for pj, t in zip(p, th)])
    worst = min(worst, abs(A) - mp.cos(L / 2))
say("A1 lemma |A| >= cos(L/2) on 20000 random phase sets (min margin)", worst >= -mp.mpf('1e-35'),
    f"min margin {mp.nstr(worst, 12)}")
Ls, ms = sp.symbols('L m', real=True)
A2 = sp.Rational(1, 2) * sp.exp(sp.I * (ms - Ls / 2)) + sp.Rational(1, 2) * sp.exp(sp.I * (ms + Ls / 2))
say("A2 equality at the two ends with equal shares: |A| = cos(L/2) exactly",
    sp.simplify(sp.expand_complex(A2 * sp.exp(-sp.I * ms)) - sp.cos(Ls / 2)) == 0)

# ---------------------------------------------------------------- B. T1 on random packets
# tau_min(P, eta) >= (2/W) arccos(eta) >= (2/w_max) arccos(eta), W = w_hi - w_lo.
viol = 0
cnt = 0
min_ratio = mp.mpf(100)
for _ in range(600):
    n = random.randint(2, 9)
    p = rand_shares(n)
    w_hi = mp.mpf(1)
    w_lo = mp.mpf(random.random()) * mp.mpf('0.6') if random.random() < 0.5 else mp.mpf(0)
    f = [w_lo, w_hi] + [w_lo + (w_hi - w_lo) * mp.mpf(random.random()) for _ in range(n - 2)]
    eta = mp.mpf(random.choice(['0.05', '0.2', '0.4', '0.6', '0.8', '0.95']))
    W = w_hi - w_lo
    T = 60 * mp.pi / W
    tm = tau_min(p, f, eta, T, 6000)
    if tm is None:
        continue
    cnt += 1
    bound = 2 * mp.acos(eta) / W
    if tm < bound - mp.mpf('1e-25'):
        viol += 1
    min_ratio = min(min_ratio, tm / bound)
say("B1 T1: tau_min >= (2/W) arccos(eta) on random packets that pass (count, violations)",
    viol == 0 and cnt > 50, f"{cnt} packets reached eta; violations {viol}; least tau_min/bound {mp.nstr(min_ratio, 15)}")

# ---------------------------------------------------------------- C. the equality family, exactly
t, w, eta_s = sp.symbols('t omega eta', positive=True)
A_fam = sp.Rational(1, 2) + sp.Rational(1, 2) * sp.exp(-sp.I * w * t)
say("C1 family 1/2 at 0, 1/2 at w: A(0,t) = exp(-i w t/2) cos(w t/2)",
    sp.simplify(sp.expand((A_fam - sp.exp(-sp.I * w * t / 2) * sp.cos(w * t / 2)).rewrite(sp.exp))) == 0)
# split each half over several modes (any number of modes): the same A
a1, a2, a3, b1, b2 = sp.symbols('a1 a2 a3 b1 b2', positive=True)
A_split = (a1 + a2 + a3) + (b1 + b2) * sp.exp(-sp.I * w * t)
A_split = A_split.subs({a3: sp.Rational(1, 2) - a1 - a2, b2: sp.Rational(1, 2) - b1})
say("C2 shares split over any number of modes at 0 and at w: the same pairing", sp.simplify(A_split - A_fam) == 0)
tstar = 2 * sp.acos(eta_s) / w
say("C3 family: |A(0, (2/w) arccos eta)| = eta (eta in [0,1])",
    sp.simplify(sp.cos(w * tstar / 2) - eta_s) == 0)
# below t*, |cos(w t/2)| > eta: cos is decreasing on [0, pi/2]; numerical spot check on a grid
okC4 = True
for e in ['0', '0.1', '0.5', '0.9']:
    e = mp.mpf(e)
    ts = 2 * mp.acos(e)
    for k in range(1, 400):
        tt = ts * k / 400
        if abs(pairing_t([mp.mpf(1) / 2, mp.mpf(1) / 2], [0, 1], tt)) <= e:
            okC4 = False
say("C4 family: |A(0,t)| > eta for 0 <= t < (2/w) arccos eta (grid, w = 1 by scaling)", okC4)

# ---------------------------------------------------------------- D. strictness off the family
viol = 0
cnt = 0
for _ in range(400):
    kind = random.choice(['unequal', 'inner', 'lifted'])
    eta = mp.mpf(random.choice(['0', '0.1', '0.3', '0.6']))
    if kind == 'unequal':
        q = mp.mpf('0.5') + (mp.mpf(random.random()) - mp.mpf('0.5')) * mp.mpf('0.3')
        if abs(q - mp.mpf('0.5')) < mp.mpf('1e-3'):
            continue
        p, f = [q, 1 - q], [mp.mpf(0), mp.mpf(1)]
    elif kind == 'inner':
        r = mp.mpf(random.random()) * mp.mpf('0.2') + mp.mpf('1e-3')
        p, f = [(1 - r) / 2, (1 - r) / 2, r], [mp.mpf(0), mp.mpf(1), mp.mpf(random.random())]
    else:
        lo = mp.mpf(random.random()) * mp.mpf('0.5') + mp.mpf('1e-2')
        p, f = [mp.mpf(1) / 2, mp.mpf(1) / 2], [lo, mp.mpf(1)]
    tm = tau_min(p, f, eta, 80 * mp.pi, 8000)
    if tm is None:
        continue
    cnt += 1
    if not tm > 2 * mp.acos(eta) + mp.mpf('1e-20'):
        viol += 1
say("D1 off the family (w_max = 1): tau_min > (2/w_max) arccos eta strictly", viol == 0 and cnt > 50,
    f"{cnt} packets reached eta; non-strict {viol}")

# ---------------------------------------------------------------- E. not an upper bound
eps = sp.symbols('epsilon', positive=True)
A_narrow = sp.Rational(1, 2) * sp.exp(-sp.I * (1 - eps) * w * t) + sp.Rational(1, 2) * sp.exp(-sp.I * w * t)
mod2 = sp.simplify(sp.expand_complex(A_narrow * sp.conjugate(A_narrow)))
say("E1 equal shares at (1-eps)w and w: |A|^2 = cos^2(eps w t/2), first zero pi/(eps w)",
    sp.simplify(mod2 - sp.cos(eps * w * t / 2) ** 2) == 0)
say("E2 pi/(eps w) / (pi/w) = 1/eps grows without bound as eps -> 0",
    sp.limit(1 / eps, eps, 0, '+') == sp.oo)

# ---------------------------------------------------------------- F. eta > 0: pi/w_max is not a lower bound
okF = all(2 * mp.acos(mp.mpf(e)) < mp.pi for e in ['1e-30', '0.01', '0.5', '0.999'])
say("F1 for eta in (0,1): (2/w) arccos eta < pi/w, attained by the family", okF)

# ---------------------------------------------------------------- G. the pi/2 lemma (LS section 4), with its equality cases
x = sp.symbols('x', real=True)
fx = sp.cos(x) - 1 + 2 / sp.pi * (x + sp.sin(x))
u = sp.symbols('u', real=True)
hu = 2 / sp.pi * (u + sp.sin(u) * sp.cos(u)) - sp.sin(u) ** 2
say("G1 f(2u) = 2 h(u)", sp.simplify(sp.expand_trig(fx.subs(x, 2 * u) - 2 * hu)) == 0)
say("G2 h'(u) = 2 cos u ((2/pi) cos u - sin u)",
    sp.simplify(sp.diff(hu, u) - 2 * sp.cos(u) * (2 / sp.pi * sp.cos(u) - sp.sin(u))) == 0)
say("G3 f(0) = f(pi) = 0", sp.simplify(fx.subs(x, 0)) == 0 and sp.simplify(fx.subs(x, sp.pi)) == 0)
fm = lambda z: mp.cos(z) - 1 + 2 / mp.pi * (z + mp.sin(z))
grid_min = min(fm(mp.mpf(k) / 1000) for k in range(1, 50001) if abs(mp.mpf(k) / 1000 - mp.pi) > mp.mpf('1e-3'))
say("G4 f(x) > 0 on (0, 50] away from pi (grid step 1/1000)", grid_min > 0, f"least grid value {mp.nstr(grid_min, 12)}")

# ---------------------------------------------------------------- H. the two-sided energy bound at eta = 0
# Packets with an exact zero: a random packet R convolved with an equal-share pair {0, a};
# the pairing is R(t) (1 + e^{-iat})/2, zero at t0 = pi/a. The first zero is t0 unless R
# vanishes earlier: checked by the least |A| on a grid of [0, t0) staying away from 0.
viol = 0
cnt = 0
for _ in range(300):
    n = random.randint(1, 5)
    r = rand_shares(n)
    v = [mp.mpf(random.random()) * mp.mpf('0.6') for _ in range(n)]
    a = mp.mpf(random.random()) * mp.mpf('0.8') + mp.mpf('0.2')
    p = [ri / 2 for ri in r] + [ri / 2 for ri in r]
    f = v + [vi + a for vi in v]
    t0 = mp.pi / a
    if abs(pairing_t(p, f, t0)) > mp.mpf('1e-30'):
        viol += 1
        continue
    # A = R(t) (1 + e^{-iat})/2; the second factor's first zero is t0. R itself must not vanish on [0, t0]:
    least_R = min(abs(pairing_t(r, v, t0 * k / 2000)) for k in range(0, 2001))
    if least_R < mp.mpf('1e-2'):
        continue  # R may vanish earlier: not used
    cnt += 1
    wbar = mp.fsum([x1 * x2 for x1, x2 in zip(p, f)])
    dbar = min(wbar - min(f), max(f) - wbar)
    b_energy = mp.pi / (2 * dbar)
    b_width = mp.pi / (max(f) - min(f))
    if t0 < b_energy - mp.mpf('1e-30') or b_energy < b_width - mp.mpf('1e-30'):
        viol += 1
say("H1 eta = 0: first zero >= pi/(2 min(wbar - w_lo, w_hi - wbar)) >= pi/W (packets with an exact zero)",
    viol == 0 and cnt > 50, f"{cnt} packets; violations {viol}")

# ---------------------------------------------------------------- I. the joint class at eta = 0
wm, Ec, hb = sp.symbols('omega_max E_cap hbar', positive=True)
# lower bounds: pi/w_max and (pi/2) Q/E >= (pi/2) hbar/E_cap; attained case by case (I3)
say("I1 (pi/2) hbar/E_cap = pi/(2 E_cap/hbar): the energy floor at eta = 0 is pi over the frequency 2 E_cap/hbar",
    sp.simplify(sp.pi * hb / (2 * Ec) - sp.pi / (2 * Ec / hb)) == 0)
okI = True
for a in [mp.mpf('0.3'), mp.mpf(1), mp.mpf(7)]:
    for b in [mp.mpf('0.2'), mp.mpf(1), mp.mpf(9)]:
        okI = okI and abs(max(mp.pi / a, mp.pi / b) - mp.pi / min(a, b)) < mp.mpf('1e-35')
say("I2 max(pi/a, pi/b) = pi/min(a, b) on a grid", okI)
# attainment: family with Q = hbar at frequency w: E = hbar w/2; pick w = min(w_max, 2Ec/hbar)
wsym = sp.symbols('w', positive=True)
E_f = hb * wsym / 2
say("I3 family with Q = hbar at w: E = hbar w/2 <= E_cap iff w <= 2 E_cap/hbar; tau = pi/w",
    sp.simplify(E_f.subs(wsym, 2 * Ec / hb) - Ec) == 0)

# ---------------------------------------------------------------- J. energy side at eta > 0: equal shares do not minimise E tau/Q
pp, et = sp.symbols('p eta', positive=True)
g = 2 * (1 - pp) * sp.asin(sp.sqrt((1 - et ** 2) / (4 * pp * (1 - pp))))
dg = sp.diff(g, pp).subs(pp, sp.Rational(1, 2))
say("J1 d/dp [E tau/Q] at p = 1/2 equals -2 arcsin(sqrt(1 - eta^2)) = -2 arccos(eta) < 0 for eta in [0,1)",
    sp.simplify(dg + 2 * sp.asin(sp.sqrt(1 - et ** 2))) == 0)

# ---------------------------------------------------------------- K. mixed steps under CB-INSIDE
def pairing_xt(shares, ks, freqs, xv, tt):
    return mp.fsum([pj * mp.expj(sum(kc * xc for kc, xc in zip(k, xv)) - wj * tt)
                    for pj, k, wj in zip(shares, ks, freqs)])


c = mp.mpf(1)
worst = mp.mpf(10)
tested = 0
for _ in range(6000):
    n = random.randint(1, 8)
    p = rand_shares(n)
    f = [mp.mpf(random.random()) for _ in range(n)]           # w_max = 1
    ks = []
    for wj in f:
        v = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
        nv = mp.sqrt(sum(a * a for a in v))
        r = wj / c * mp.mpf(random.random())                    # |k| <= w/c
        ks.append([a / nv * r for a in v])
    xv = [mp.mpf(random.gauss(0, 1)) * mp.mpf('0.6') for _ in range(3)]
    tt = mp.mpf(random.gauss(0, 1)) * mp.mpf('1.2')
    rx = mp.sqrt(sum(a * a for a in xv))
    L = max(2 * rx / c, rx / c + abs(tt))                        # times w_max = 1
    if L > mp.pi:
        continue
    tested += 1
    worst = min(worst, abs(pairing_xt(p, ks, f, xv, tt)) - mp.cos(L / 2))
say("K1 CB-INSIDE, w <= w_max: |A(x,t)| >= cos(L/2), L = w_max max(2|x|/c, |x|/c + |t|)",
    worst >= -mp.mpf('1e-35') and tested > 1000, f"{tested} steps; min margin {mp.nstr(worst, 12)}")
kk = sp.symbols('k', positive=True)
xs = sp.symbols('x', real=True)
A_pm = sp.Rational(1, 2) * sp.exp(sp.I * kk * xs) + sp.Rational(1, 2) * sp.exp(-sp.I * kk * xs)
say("K2 equal shares at +k and -k, one frequency w = c k: A(x,0) = cos(k x); first |A| <= eta at |x| = arccos(eta)/k",
    sp.simplify(sp.expand_complex(A_pm) - sp.cos(kk * xs)) == 0)

# ---------------------------------------------------------------- L. a change of clock: frequencies x lam, durations / lam
lam = sp.symbols('lambda', positive=True)
w1, w2, p1 = sp.symbols('w1 w2 p1', positive=True)
A0 = p1 * sp.exp(-sp.I * w1 * t) + (1 - p1) * sp.exp(-sp.I * w2 * t)
A_l = A0.subs({w1: lam * w1, w2: lam * w2}, simultaneous=True)
say("L1 A_lam(0, t) = A(0, lam t): every pure-time step scales by 1/lam, w_max by lam; w_max * tau_min unchanged",
    sp.simplify(A_l - A0.subs(t, lam * t)) == 0)

# ---------------------------------------------------------------- M. against the published (32)
say("M1 family at eta = 0: tau_min / (Q/E) = (pi/w)/(2/w) = pi/2",
    sp.simplify((sp.pi / w) / (2 / w) - sp.pi / 2) == 0)
okM = True
for e in [mp.mpf(k) / 100 for k in range(0, 100)]:
    okM = okM and (mp.acos(e) >= (1 - e))
say("M2 arccos(eta) >= 1 - eta on [0, 0.99] (grid; the frequency floor never falls below 2(1-eta)/w_max)", okM)

with open(__file__.replace('tick_checks.py', 'tick_checks_output.txt'), 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(OUT) + '\n')
print('\n'.join(OUT))
print('ALL TRUE' if all(': True' in line for line in OUT) else 'SOME FALSE')
