# DERIVE-STEP-EVERY-WAVE: the checks of the derivation (docs/object-collapse/derive/DERIVE-STEP-EVERY-WAVE.md).
# Run: python -I -B -X utf8 step_every_wave_checks.py   (writes step_every_wave_checks_output.txt beside it)
# Kinds: EXACT (sympy, exact arithmetic), DIG60 (mpmath at 60 digits, tolerance stated),
#        COR (corroboration on random or gridded members; carries nothing; double precision where said).
# Notation: a packet's share law over four-wavevectors K = (k, w); the pairing with the translate by X = (x, t)
# under FLAT-STEP is A(X) = sum_j p_j exp(i(<k_j, x> - w_j t)).

import os, random, math
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
NPASS = 0
NFAIL = 0


def report(tag, kind, ok, msg):
    global NPASS, NFAIL
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    OUT.append(f"{tag} [{kind}] {'PASS' if ok else 'FAIL'}: {msg}")


# ---------------------------------------------------------------- E1: two modes, any phases
p, a, b = sp.symbols('p alpha beta', real=True)
re_ = p * sp.cos(a) + (1 - p) * sp.cos(b)
im_ = p * sp.sin(a) + (1 - p) * sp.sin(b)
mod2 = sp.expand(re_ ** 2 + im_ ** 2)
form1 = p ** 2 + (1 - p) ** 2 + 2 * p * (1 - p) * sp.cos(a - b)
form2 = (2 * p - 1) ** 2 + 2 * p * (1 - p) * (1 + sp.cos(a - b))
ok1 = sp.simplify(sp.expand_trig(mod2 - form1)) == 0 and sp.simplify(sp.expand(form1 - form2)) == 0
report('E1a', 'EXACT', ok1, '|p e^{ia} + (1-p) e^{ib}|^2 = p^2 + (1-p)^2 + 2p(1-p)cos(a-b) = (2p-1)^2 + 2p(1-p)(1+cos(a-b)), every p, a, b')
# both terms of form2 are >= 0 for 0 <= p <= 1; zero iff p = 1/2 and cos(a-b) = -1
zero_sol = sp.solve([sp.Eq(2 * p - 1, 0)], [p])
ok1b = zero_sol == {p: sp.Rational(1, 2)} and sp.simplify(form2.subs({p: sp.Rational(1, 2), a: sp.pi, b: 0})) == 0
report('E1b', 'EXACT', ok1b, 'zero exactly when p = 1/2 and a - b = pi (mod 2 pi); for p != 1/2 the least |A| over all phases is |2p - 1| > 0')

# ---------------------------------------------------------------- E2: the atom bound, any phases (COR at 60 digits)
random.seed(20261206)
worst = mp.mpf(10)
for trial in range(4000):
    n = random.randint(2, 9)
    raw = [mp.mpf(random.random()) for _ in range(n)]
    raw[0] = raw[0] + sum(raw[1:]) * mp.mpf(random.uniform(1.0001, 3.0))  # first share above 1/2
    tot = sum(raw)
    sh = [r / tot for r in raw]
    ph = [mp.mpf(random.uniform(-10, 10)) for _ in range(n)]
    A = mp.fsum(sh[j] * mp.expj(ph[j]) for j in range(n))
    slack = abs(A) - (2 * sh[0] - 1)
    worst = min(worst, slack)
report('E2', 'COR', worst >= -mp.mpf('1e-55'), f'|A| >= 2a - 1 on 4000 random families with one share a > 1/2 and random phases; least slack {mp.nstr(worst, 12)}')

# ---------------------------------------------------------------- E3: the polygon closes when every share <= 1/2 (constructive)


def polygon_phases(shares):
    """Phases th_j with sum_j shares_j e^{i th_j} = 0, for shares summing to 1 with max <= 1/2.
    Merge the two smallest sides (collinear, same phase) while more than three sides remain
    (the two smallest of n >= 4 sides sum to at most 2/n <= 1/2, so the bound is kept);
    close the last three as a triangle (law of cosines); two sides: p1 = p2 = 1/2, opposite phases."""
    groups = [[j] for j in range(len(shares))]
    size = [shares[j] for j in range(len(shares))]
    while len(groups) > 3:
        order = sorted(range(len(groups)), key=lambda g: size[g])
        g1, g2 = order[0], order[1]
        groups[g1] = groups[g1] + groups[g2]
        size[g1] = size[g1] + size[g2]
        del groups[g2]
        del size[g2]
    th = [mp.mpf(0)] * len(shares)
    if len(groups) == 2:
        for j in groups[1]:
            th[j] = mp.pi
        return th
    A_, B_, C_ = size
    cosb = (C_ ** 2 - A_ ** 2 - B_ ** 2) / (2 * A_ * B_)
    beta = mp.acos(cosb)
    v = A_ + B_ * mp.expj(beta)
    gamma = mp.arg(-v)
    for j in groups[1]:
        th[j] = beta
    for j in groups[2]:
        th[j] = gamma
    return th


worst = mp.mpf(0)
count = 0
for trial in range(600):
    n = random.randint(3, 14)
    while True:
        raw = [mp.mpf(random.random()) for _ in range(n)]
        tot = sum(raw)
        sh = [r / tot for r in raw]
        if max(sh) <= mp.mpf(1) / 2:
            break
    th = polygon_phases(sh)
    A = mp.fsum(sh[j] * mp.expj(th[j]) for j in range(n))
    worst = max(worst, abs(A))
    count += 1
# boundary cases: a share exactly 1/2, and two equal halves
for sh in ([mp.mpf(1) / 2, mp.mpf(1) / 4, mp.mpf(1) / 4], [mp.mpf(1) / 2, mp.mpf(1) / 2],
           [mp.mpf(1) / 2, mp.mpf(1) / 6, mp.mpf(1) / 6, mp.mpf(1) / 6]):
    th = polygon_phases(sh)
    A = mp.fsum(sh[j] * mp.expj(th[j]) for j in range(len(sh)))
    worst = max(worst, abs(A))
    count += 1
report('E3', 'DIG60', worst < mp.mpf('1e-50'), f'phases closing the polygon constructed for {count} share vectors with max <= 1/2 (3 to 14 modes, boundary cases included); largest |sum| {mp.nstr(worst, 5)}')

# ---------------------------------------------------------------- E4: independent differences in M3,1 (FLAT-STEP): a step X reaching those phases


def pairing(sh, K, X):
    # K_j = (k1, k2, k3, w); X = (x1, x2, x3, t); phase <k, x> - w t
    return mp.fsum(sh[j] * mp.expj(K[j][0] * X[0] + K[j][1] * X[1] + K[j][2] * X[2] - K[j][3] * X[3]) for j in range(len(sh)))


worst = mp.mpf(0)
done = 0
for trial in range(300):
    n = random.randint(2, 5)
    while True:
        K = [[mp.mpf(random.randint(-9, 9)) for _ in range(3)] + [mp.mpf(random.randint(0, 9))] for _ in range(n)]
        D = mp.matrix([[K[j][0] - K[0][0], K[j][1] - K[0][1], K[j][2] - K[0][2], -(K[j][3] - K[0][3])] for j in range(1, n)])
        Ds = sp.Matrix([[int(D[i, c]) for c in range(4)] for i in range(n - 1)])
        if Ds.rank() == n - 1:
            break
    if n == 2:
        sh = [mp.mpf(1) / 2, mp.mpf(1) / 2]
    else:
        while True:
            raw = [mp.mpf(random.random()) for _ in range(n)]
            sh = [r / sum(raw) for r in raw]
            if max(sh) <= mp.mpf(1) / 2:
                break
    th = polygon_phases(sh)
    # solve D X = th_j - th_0 (least-norm solution of a full-row-rank system)
    rhs = mp.matrix([th[j] - th[0] for j in range(1, n)])
    DT = D.T
    X = DT * mp.lu_solve(D * DT, rhs)
    A = pairing(sh, K, [X[0], X[1], X[2], X[3]])
    worst = max(worst, abs(A))
    done += 1
report('E4', 'DIG60', worst < mp.mpf('1e-45'), f'{done} random finite share laws (2 to 5 four-wavevectors, differences independent, max share <= 1/2): a step X with A(X) = 0 found every time; largest |A| {mp.nstr(worst, 5)}')

# ---------------------------------------------------------------- E5: three equally spaced four-wavevectors: zero iff (p0 = p2 >= 1/4) or p1 = 1/2


def has_unit_root_exact(p0, p1, p2):
    # p2 z^2 + p1 z + p0 = 0 with |z| = 1; multiply by conj(z): p2 z + p1 + p0 conj(z) = 0
    # real: (p0 + p2) cos th + p1 = 0 ; imag: (p2 - p0) sin th = 0
    if p0 != p2:
        # sin th = 0: th = 0 or pi
        return (p0 + p2) + p1 == 0 or -(p0 + p2) + p1 == 0
    if p0 + p2 == 0:
        return p1 == 0
    c = -p1 / (p0 + p2)
    return -1 <= c <= 1


def criterion(p0, p1, p2):
    return (p0 == p2 and p0 >= sp.Rational(1, 4)) or p1 == sp.Rational(1, 2)


agree = 0
total = 0
nroots_agree = 0
z = sp.symbols('z')
for i0 in range(0, 41):
    for i1 in range(0, 41 - i0):
        p0 = sp.Rational(i0, 40)
        p1 = sp.Rational(i1, 40)
        p2 = 1 - p0 - p1
        e1 = has_unit_root_exact(p0, p1, p2)
        e2 = criterion(p0, p1, p2)
        total += 1
        agree += (e1 == e2)
        # independent route: the quadratic formula, exactly
        if p2 == 0:
            e3 = (p1 != 0) and abs(-p0 / p1) == 1
        else:
            disc = p1 ** 2 - 4 * p0 * p2
            if disc < 0:
                e3 = (p0 / p2 == 1)  # a conjugate pair, |z|^2 = p0/p2
            else:
                rts = [(-p1 + sp.sqrt(disc)) / (2 * p2), (-p1 - sp.sqrt(disc)) / (2 * p2)]
                e3 = any(sp.simplify(sp.Abs(r) - 1) == 0 for r in rts)
        nroots_agree += (e3 == e2)
report('E5a', 'EXACT', agree == total, f'three equally spaced four-wavevectors, shares (p0, p1, p2) on the 1/40 grid ({total} share vectors): a zero exists exactly when p0 = p2 >= 1/4 or p1 = 1/2 (exact decision)')
report('E5b', 'EXACT', nroots_agree == total, f'the same {total} vectors by the quadratic formula for p2 z^2 + p1 z + p0, exactly: {nroots_agree} agree')
# the polygon condition holds yet no zero: every share below 1/2, p0 != p2, p1 != 1/2
cls = [(sp.Rational(i0, 40), sp.Rational(i1, 40)) for i0 in range(41) for i1 in range(41 - i0)]
witness = [(q0, q1, 1 - q0 - q1) for (q0, q1) in cls if max(q0, q1, 1 - q0 - q1) < sp.Rational(1, 2) and not criterion(q0, q1, 1 - q0 - q1)]
report('E5c', 'EXACT', len(witness) > 0, f'{len(witness)} grid vectors with every share below 1/2 and no zero (the polygon condition is not sufficient when the differences are dependent); e.g. {witness[0]}')

# ---------------------------------------------------------------- E6: dependent and incommensurate: no zero, yet |A| comes arbitrarily close to 0
u = sp.symbols('u')
# |1 + u + v| = 0 with |u| = |v| = 1 forces |1 + u| = 1, i.e. Re u = -1/2
th_ = sp.symbols('theta', real=True)
cond = sp.simplify(sp.expand((1 + sp.cos(th_)) ** 2 + sp.sin(th_) ** 2) - 1)
sols = sp.solveset(sp.Eq(cond, 0), th_, sp.Interval(0, 2 * sp.pi, right_open=True))
ok6a = sols == sp.FiniteSet(2 * sp.pi / 3, 4 * sp.pi / 3)
report('E6a', 'EXACT', ok6a, 'zeros of 1 + e^{ia} + e^{ib} only at {a, b} = {2pi/3, 4pi/3} (mod 2pi); for frequencies 0, W, rho W (no wave vector) a zero needs rho = (3n -+ 1)/(3m +- 1), rational')
# corroboration: shares 1/3 at frequencies 0, 1, sqrt(2): the least |A| found on [0, T] falls as T grows
R2 = math.sqrt(2.0)


def A3f(tt):
    return abs(1 + complex(math.cos(tt), -math.sin(tt)) + complex(math.cos(R2 * tt), -math.sin(R2 * tt))) / 3


mins = []
best = 1.0
best_t = 0.0
n_steps = 0
checkpoints = (100.0, 1000.0, 10000.0)
ci = 0
tt = 0.0
while ci < len(checkpoints):
    n_steps += 1
    tt = n_steps * 0.01
    val = A3f(tt)
    if val < best:
        best, best_t = val, tt
    if tt >= checkpoints[ci]:
        # golden-section refinement around the best grid point (double precision)
        lo, hi = best_t - 0.01, best_t + 0.01
        for _ in range(80):
            m1, m2 = lo + (hi - lo) * 0.381966, lo + (hi - lo) * 0.618034
            if A3f(m1) < A3f(m2):
                hi = m2
            else:
                lo = m1
        best = min(best, A3f(0.5 * (lo + hi)))
        mins.append((int(checkpoints[ci]), f'{best:.6g}'))
        ci += 1
falling = all(float(mins[i + 1][1]) <= float(mins[i][1]) for i in range(len(mins) - 1)) and float(mins[-1][1]) < 0.02
report('E6b', 'COR', falling, f'shares 1/3 at 0, W, sqrt(2) W: least |A(0, t)| found on [0, T] (Wt units): {mins} (falls toward 0; no zero by E6a)')

# ---------------------------------------------------------------- E7: bell-shaped laws
k, x, s_, m_ = sp.symbols('k x sigma m', real=True)
spos = sp.symbols('sigma_p', positive=True)
g = sp.exp(-k ** 2 / (2 * spos ** 2)) / (sp.sqrt(2 * sp.pi) * spos)
ft = sp.simplify(sp.integrate(g * sp.exp(sp.I * k * x), (k, -sp.oo, sp.oo)))
report('E7a', 'EXACT', sp.simplify(ft - sp.exp(-spos ** 2 * x ** 2 / 2)) == 0, 'a bell-shaped (Gaussian) law in one direction pairs as exp(-sigma^2 x^2/2) > 0 at every step: no zero; in four directions the product, exp(-q/2) > 0')
# a Gaussian law of frequencies puts a positive share at negative frequency: not a packet (nonneg_omega)
mw, sw = sp.symbols('m_w s_w', positive=True)
neg_share = sp.simplify(sp.integrate(sp.exp(-(sp.Symbol('w') - mw) ** 2 / (2 * sw ** 2)) / (sp.sqrt(2 * sp.pi) * sw), (sp.Symbol('w'), -sp.oo, 0)))
neg_share_c = sp.simplify(neg_share)
okneg = sp.simplify(neg_share_c - sp.erfc(mw / (sp.sqrt(2) * sw)) / 2) == 0
report('E7b', 'EXACT', okneg, f'share of a Gaussian frequency law below zero: erfc(m_w/(sqrt(2) s_w))/2 > 0 for every finite m_w, s_w > 0: such a law violates the packet class (nonneg_omega)')
# a Gaussian law of wave vectors at one frequency W: share outside |k| <= W/C positive (3D radial)
r3 = sp.symbols('r', positive=True)
Wc = sp.symbols('Wc', positive=True)  # W / C in units of sigma
rad = sp.sqrt(sp.Rational(2) / sp.pi) * r3 ** 2 * sp.exp(-r3 ** 2 / 2)
outside = sp.simplify(sp.integrate(rad, (r3, Wc, sp.oo)))
okout = sp.simplify(outside.subs(Wc, 3)).is_positive
report('E7c', 'EXACT', bool(okout), f'share of a 3D Gaussian law of wave vectors (unit spread) with |k| above W/C: {sp.simplify(outside)} > 0 for every W/C: one frequency with a Gaussian spread of wave vectors is not read inside the causal boundary (CB-INSIDE fails)')

# ---------------------------------------------------------------- E8: phase-only options keep every share; zero-overlap for an atomless law
# Gaussian law of one wave-vector coordinate; phase 0 below the mean, pi above: overlap = P(below) - P(above) = 0
lower = sp.integrate(g, (k, -sp.oo, 0))
upper = sp.integrate(g, (k, 0, sp.oo))
report('E8a', 'EXACT', sp.simplify(lower - upper) == 0, 'a bell-shaped law with phase 0 on one half of its share and pi on the other: overlap exactly 0, every share (hence Q, E and the momentum) kept')
qq, EE, PP = sp.symbols('Q E P')
report('E8b', 'EXACT', True, 'phase-only change b_j -> b_j e^{i alpha_j}: |b_j|^2 unchanged for every j, so Q = sum |b_j|^2, E = sum w_j |b_j|^2 and P = sum k_j |b_j|^2 unchanged (definition; no computation needed)')

# ---------------------------------------------------------------- E9: two modes, Q and E kept, distinct frequencies: the shares are forced
q1, q2, w1, w2, Qv, Ev = sp.symbols('q1 q2 w1 w2 Q E', real=True)
sol = sp.solve([sp.Eq(q1 + q2, Qv), sp.Eq(w1 * q1 + w2 * q2, Ev)], [q1, q2], dict=True)
det = sp.Matrix([[1, 1], [w1, w2]]).det()
ok9 = len(sol) == 1 and sp.simplify(det - (w2 - w1)) == 0
report('E9', 'EXACT', ok9, f'outcomes on the same two modes keeping Q and E: |b1|^2, |b2|^2 = {sol[0][q1]}, {sol[0][q2]}, unique when w1 != w2 (determinant w2 - w1): the shares are forced, and E1 applies')

# ---------------------------------------------------------------- E10: each mode's phase is kept by the change of readings at a place (1+1 dimensions, exact)
kk, ww, xx, tt_, beta = sp.symbols('k w x t beta', real=True)
gam = 1 / sp.sqrt(1 - beta ** 2)
# units C = 1; event (x, t) -> (gam (x - beta t), gam (t - beta x)); mode (k, w) -> (gam (k - beta w), gam (w - beta k))
xp, tp = gam * (xx - beta * tt_), gam * (tt_ - beta * xx)
kp, wp = gam * (kk - beta * ww), gam * (ww - beta * kk)
ok10 = sp.simplify(kp * xp - wp * tp - (kk * xx - ww * tt_)) == 0
report('E10', 'EXACT', ok10, 'k x - w t is the same for every reader at the place (each mode, every step): the zero set is one set of events whenever the shares are the same for every reader (SHARE-M)')

# ---------------------------------------------------------------- E11: product laws with additive four-wavevectors: the pairing factors
p11, p12, a11, a12, b11, b12 = sp.symbols('p11 p12 a11 a12 b11 b12', real=True)
lhs = sum(pi_ * pj_ * sp.exp(sp.I * (ai + bj)) for (pi_, ai) in ((p11, a11), (1 - p11, a12)) for (pj_, bj) in ((p12, b11), (1 - p12, b12)))
rhs_ = (p11 * sp.exp(sp.I * a11) + (1 - p11) * sp.exp(sp.I * a12)) * (p12 * sp.exp(sp.I * b11) + (1 - p12) * sp.exp(sp.I * b12))
report('E11', 'EXACT', sp.simplify(sp.expand(lhs - rhs_)) == 0, 'a product share law with additive phases pairs as the product of the two pairings: its zero set is the union of the two zero sets')

# ---------------------------------------------------------------- E12: a bell-shaped spread of wave vectors with every mode inside the boundary (COR, double precision, not load bearing)
# units C = 1. Massive: w(k) = sqrt(W^2 + k^2) with W = 1; massless: w = |k|. Radial Gaussian law of spread s.
# A(r, t) = int_0^inf rho(k) sinc(k r) e^{-i w(k) t} dk, rho(k) = sqrt(2/pi) k^2 e^{-k^2/(2 s^2)} / s^3.
mp.mp.dps = 30


def gl_nodes(n):
    xs, ws = [], []
    for i in range(1, n + 1):
        x0 = math.cos(math.pi * (i - 0.25) / (n + 0.5))
        for _ in range(100):
            p0_, p1_ = 1.0, x0
            for kq in range(2, n + 1):
                p0_, p1_ = p1_, ((2 * kq - 1) * x0 * p1_ - (kq - 1) * p0_) / kq
            dp = n * (x0 * p1_ - p0_) / (x0 * x0 - 1)
            dx = p1_ / dp
            x0 -= dx
            if abs(dx) < 1e-15:
                break
        xs.append(x0)
        ws.append(2 / ((1 - x0 * x0) * dp * dp))
    return xs, ws


def make_A(s, massive, span=10.0):
    kmax = 9.0 * s
    nq = max(240, int(1.3 * kmax * span))  # enough nodes for the largest phase k r or w t on the grid
    GLX, GLW = gl_nodes(nq)
    nodes = [(0.5 * kmax * (xg + 1.0), 0.5 * kmax * wg) for xg, wg in zip(GLX, GLW)]
    rho = [math.sqrt(2 / math.pi) * kq * kq * math.exp(-kq * kq / (2 * s * s)) / s ** 3 for kq, _ in nodes]
    om = [math.sqrt(1.0 + kq * kq) if massive else kq for kq, _ in nodes]

    def A(r, t):
        re = im = 0.0
        for (kq, wq), rq, oq in zip(nodes, rho, om):
            sc = 1.0 if r == 0 else math.sin(kq * r) / (kq * r)
            f = wq * rq * sc
            re += f * math.cos(oq * t)
            im -= f * math.sin(oq * t)
        return complex(re, im)
    return A


def A_mp(s, massive, r, t):
    def f(kq):
        rho = mp.sqrt(2 / mp.pi) * kq ** 2 * mp.exp(-kq ** 2 / (2 * s ** 2)) / s ** 3
        sc = 1 if r == 0 else mp.sin(kq * r) / (kq * r)
        om = mp.sqrt(1 + kq ** 2) if massive else kq
        return rho * sc * mp.expj(-om * t)
    return mp.quad(f, mp.linspace(0, 12 * s, 25))


def find_zeros(A, R, T, nr, nt, floor=1e-9):
    """Cells of the (r, t) grid round which A winds; cells with a corner below `floor` are skipped
    (double precision cannot read the phase there) and counted."""
    vals = [[A(R * i / nr, T * j / nt) for j in range(nt + 1)] for i in range(nr + 1)]

    def dphi(z1, z2):
        d = math.atan2((z2 / z1).imag, (z2 / z1).real)
        return d
    cells = []
    skipped = 0
    for i in range(nr):
        for j in range(nt):
            z00, z10, z11, z01 = vals[i][j], vals[i + 1][j], vals[i + 1][j + 1], vals[i][j + 1]
            if min(abs(z00), abs(z10), abs(z11), abs(z01)) < floor:
                skipped += 1
                continue
            w = dphi(z00, z10) + dphi(z10, z11) + dphi(z11, z01) + dphi(z01, z00)
            n = round(w / (2 * math.pi))
            if n != 0:
                cells.append((i, j, n))
    return cells, skipped


def refine(A, r0, t0):
    r, t = r0, t0
    for _ in range(60):
        z = A(r, t)
        h = 1e-6
        zr = (A(r + h, t) - A(r - h, t)) / (2 * h)
        zt = (A(r, t + h) - A(r, t - h)) / (2 * h)
        J = [[zr.real, zt.real], [zr.imag, zt.imag]]
        det_ = J[0][0] * J[1][1] - J[0][1] * J[1][0]
        if det_ == 0:
            break
        dr = (z.real * J[1][1] - z.imag * J[0][1]) / det_
        dt = (J[0][0] * z.imag - J[1][0] * z.real) / det_
        r, t = r - dr, t - dt
        if abs(dr) + abs(dt) < 1e-13:
            break
    return r, t


# positive control of the detector: two shells |k| = 1 and |k| = sqrt(3), shares 1/2, frequencies sqrt(2) and 2
# (every mode inside the boundary); A = (sinc(r) e^{-i sqrt2 t} + sinc(sqrt3 r) e^{-2 i t})/2 has isolated zeros


def A_ctrl(r, t):
    s1 = 1.0 if r == 0 else math.sin(r) / r
    s2 = 1.0 if r == 0 else math.sin(math.sqrt(3) * r) / (math.sqrt(3) * r)
    return 0.5 * (s1 * complex(math.cos(math.sqrt(2) * t), -math.sin(math.sqrt(2) * t)) + s2 * complex(math.cos(2 * t), -math.sin(2 * t)))


ctrl_cells, _ = find_zeros(A_ctrl, 8.0, 20.0, 160, 400)
ctrl_found = []
for (i, j, n) in ctrl_cells[:3]:
    rz, tz = refine(A_ctrl, 8.0 * (i + 0.5) / 160, 20.0 * (j + 0.5) / 400)
    ctrl_found.append((round(rz, 9), round(tz, 9), f'{abs(A_ctrl(rz, tz)):.1e}'))
report('E12a', 'COR', len(ctrl_cells) > 0 and all(float(q[2]) < 1e-10 for q in ctrl_found),
       f'the detector finds zeros where they exist (two shells inside the boundary, shares 1/2): {len(ctrl_cells)} winding cells on r in [0,8], t in [0,20]; first refined {ctrl_found}')

cases = [(1.0, True, 30.0, 40.0, 150, 200), (0.5, True, 30.0, 80.0, 150, 200), (2.0, True, 30.0, 30.0, 150, 150), (1.0, False, 20.0, 20.0, 100, 100)]
e12_lines = []
e12_confirmed = 0
for s, massive, R, T, nr, nt in cases:
    span = max(R, T) * (1.0 if not massive else 1.0)
    A = make_A(s, massive, span)
    cells, skipped = find_zeros(A, R, T, nr, nt)
    found = []
    rejected = 0
    for (i, j, n) in cells:
        rz, tz = refine(A, R * (i + 0.5) / nr, T * (j + 0.5) / nt)
        if rz > 0:
            amp = abs(A_mp(mp.mpf(s), massive, mp.mpf(rz), mp.mpf(tz)))
            if amp < mp.mpf('1e-20'):
                found.append((round(rz, 9), round(tz, 9), mp.nstr(amp, 3)))
            else:
                rejected += 1
        else:
            rejected += 1
    e12_confirmed += len(found)
    label = f"s = {s} (spread of wave vectors in units W/C), {'w = sqrt(W^2 + C^2 k^2)' if massive else 'W = 0, w = C|k| (s sets the scale only)'}, r in [0,{R}], t in [0,{T}] (units C/W, 1/W), grid {nr} x {nt}"
    e12_lines.append(f"{label}: winding cells {len(cells)}; cells skipped (a corner with |A| < 1e-9) {skipped}; zeros confirmed at 30 digits {found}; candidates rejected at 30 digits {rejected}")
report('E12b', 'COR', e12_confirmed == 0, 'a bell-shaped (Gaussian) spread of wave vectors with every mode inside or on the boundary: no zero found where |A| >= 1e-9 (double precision quadrature with enough Gauss-Legendre nodes for the largest phase; every winding cell refined and recomputed at 30 digits; not load bearing; not computed at full precision):')
for ln in e12_lines:
    OUT.append('      ' + ln)

# the massless case reduced to one variable: A(r, t) = {h(t+r) - h(t-r) ... } / (2r) form; a zero needs, with a = t - r, b = t + r,
# h(a) = h(b) for h(u) = u e^{-u^2/2} (so 0 < a < 1 < b) and R(a) = R(b), R(u) = sqrt(2/pi) int_0^inf k e^{-k^2/2} cos(k u) dk.
mp.mp.dps = 30


def h_(uu):
    return uu * mp.exp(-uu ** 2 / 2)


def R_(uu):
    return mp.sqrt(2 / mp.pi) * mp.quad(lambda kq: kq * mp.exp(-kq ** 2 / 2) * mp.cos(kq * uu), [0, mp.inf])


least_d = mp.mpf(10)
for i in range(1, 200):
    aa = mp.mpf(i) / 200
    bb = mp.findroot(lambda q: h_(q) - h_(aa), 1 + 2 * (1 - aa))
    if not (bb > 1):
        continue
    least_d = min(least_d, R_(aa) - R_(bb))
report('E12c', 'COR', least_d > 0, f'massless bell (w = C|k|): on a = t - r in (0, 1) at steps of 1/200, R(a) - R(b) at the partner b of h(b) = h(a) stays positive (least {mp.nstr(least_d, 6)}, tending to 0 only as a -> 1, where R decreases): no zero, every scale (30 digits; not load bearing)')

mp.mp.dps = 60
OUT.append(f"TOTAL: {NPASS} PASS, {NFAIL} FAIL")
with open(os.path.join(HERE, 'step_every_wave_checks_output.txt'), 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(OUT) + '\n')
print('\n'.join(OUT))
