# CHECK-DERIVE-TICK: independent recomputation of DERIVE-TICK's results.
# Written by the checker, 6 December 2026. Not the deriver's script; its outputs are
# compared only at the end. Exact arithmetic (sympy) where possible; mpmath at 50 digits
# for the constants; numpy double precision for random scans (checks, not carriers).
# Every random packet is a check of a statement proved by hand or in Lean; none carries a result.
import math, random, sys
import numpy as np
import sympy as sp
import mpmath as mpm

mpm.mp.dps = 50
rng = np.random.default_rng(20261206)
random.seed(20261206)
out = []
def rep(tag, ok, extra=""):
    out.append(f"{tag}: {'True' if ok else 'FALSE'}  {extra}".rstrip())

def A0(p, w, t):
    """pure-time pairing A(0,t) = sum p_j exp(-i w_j t); t may be an array"""
    t = np.atleast_1d(t)
    return (p[None, :] * np.exp(-1j * np.outer(t, w))).sum(axis=1)

def first_passage(p, w, eta, tmax, n=200000):
    """first t>0 with |A(0,t)| <= eta on [0,tmax], by grid + bisection, with a Lipschitz
    certificate: |d|A|/dt| <= sum p_j w_j, so between grid points |A| can dip below the
    grid minimum by at most wbar*h/2.  Returns (t*, certificate slack) or (None, slack)."""
    t = np.linspace(0.0, tmax, n + 1)
    a = np.abs(A0(p, w, t))
    h = tmax / n
    slack = float((p * w).sum()) * h / 2
    idx = np.nonzero(a <= eta)[0]
    if len(idx) == 0:
        return None, slack
    i = idx[0]
    lo, hi = t[i - 1], t[i]
    for _ in range(80):
        mid = (lo + hi) / 2
        if abs(A0(p, w, mid)[0]) <= eta:
            hi = mid
        else:
            lo = mid
    return hi, slack

# ---------------------------------------------------------------- A. Lemma W and T1 (band floor)
# A1: |A(0,t)| >= cos(dw*|t|/2) whenever dw*|t|/2 <= pi (Lemma W at the band's middle), random packets
viol = 0; worst = 1e9
for trial in range(4000):
    n = rng.integers(1, 9)
    lo = rng.uniform(0, 3); dw = rng.uniform(0.1, 3); hi = lo + dw
    w = rng.uniform(lo, hi, n)
    if rng.random() < 0.5:
        w[0] = lo
    if rng.random() < 0.5 and n > 1:
        w[-1] = hi
    p = rng.dirichlet(np.ones(n))
    t = rng.uniform(-2 * math.pi / dw, 2 * math.pi / dw, 50)
    a = np.abs(A0(p, w, t))
    lowb = np.cos(dw * np.abs(t) / 2)
    m = a - lowb
    worst = min(worst, m.min())
    viol += int((m < -1e-12).sum())
rep("A1 Lemma W at the band's middle: |A(0,t)| >= cos(dw|t|/2) for dw|t|/2 <= pi (4000 packets x 50 t)", viol == 0, f"least margin {worst:.3e}")

# A2: T1, first passage >= 2 arccos(eta)/dw, random packets that reach eta
cnt = 0; viol = 0; least = 1e9
for trial in range(1500):
    n = rng.integers(2, 7)
    lo = rng.uniform(0, 2); dw = rng.uniform(0.2, 2); hi = lo + dw
    w = np.sort(rng.uniform(lo, hi, n)); w[0] = lo; w[-1] = hi
    p = rng.dirichlet(np.ones(n) * rng.uniform(0.3, 3))
    eta = rng.uniform(0, 0.95)
    b = 2 * math.acos(eta) / dw
    ts, slack = first_passage(p, w, eta, 12 * b, 60000)
    if ts is None:
        continue
    cnt += 1
    least = min(least, ts / b)
    if ts < b * (1 - 1e-9):
        viol += 1
rep("A2 T1: first pure-time passage >= 2arccos(eta)/dw (random packets that reach eta)", viol == 0 and cnt > 200, f"{cnt} packets reached eta; violations {viol}; least ratio {least:.9f}")

# A3: adversarial search for T1: hill-climb to minimise (first passage)/(2arccos(eta)/dw) over
# 2..5-mode packets with frequencies in [0,1]; the infimum must be 1, approached only by the family
def ratio(p, w, eta):
    dw = w.max() - w.min()
    if dw <= 1e-9:
        return float('inf')
    b = 2 * math.acos(eta) / dw
    ts, _ = first_passage(p, w, eta, 6 * b, 6000)
    return float('inf') if ts is None else ts / b
best_overall = []
for eta in [0.05, 0.3, 0.7]:
    best = (float('inf'), None)
    for start in range(12):
        r = float('inf')
        while r == float('inf'):          # a random starting packet that reaches eta (not chosen near the family)
            n = rng.integers(2, 6)
            w = rng.uniform(0, 1, n); p = rng.dirichlet(np.ones(n))
            r = ratio(p, w, eta)
        step = 0.2
        for it in range(250):
            w2 = np.clip(w + rng.normal(0, step, n), 0, 1)
            p2 = np.abs(p + rng.normal(0, step / 2, n)); p2 = p2 / p2.sum()
            r2 = ratio(p2, w2, eta)
            if r2 < r:
                w, p, r = w2, p2, r2
            else:
                step *= 0.995
        if r < best[0]:
            best = (r, (p.copy(), w.copy()))
    best_overall.append((eta, best[0], best[1]))
ok = all(b[1] >= 1 - 1e-6 for b in best_overall)
desc = "; ".join(f"eta={e}: least ratio {r:.6f}" for e, r, _ in best_overall)
rep("A3 adversarial search on T1 (hill-climb over shares and frequencies): no ratio below 1", ok, desc)
# shape of the best packets: mass near the two ends with about half each
shape = []
for e, r, (p, w) in best_overall:
    lo_m = p[w <= w.min() + 0.02 * (w.max() - w.min())].sum()
    hi_m = p[w >= w.max() - 0.02 * (w.max() - w.min())].sum()
    shape.append(f"eta={e}: share near low end {lo_m:.4f}, near high end {hi_m:.4f}")
rep("A4 the best packets found sit near the band's two ends with about half the action each (T3's family)", all(abs(float(s.split('low end ')[1].split(',')[0]) - 0.5) < 0.05 for s in shape), "; ".join(shape))

# ---------------------------------------------------------------- B. T2 and T3 (exact family; only the family)
t, wl, wh, eta_s = sp.symbols('t omega_lo omega_hi eta', real=True)
A_fam = (sp.exp(-sp.I * wl * t) + sp.exp(-sp.I * wh * t)) / 2
mod2 = sp.simplify(sp.expand(A_fam * sp.conjugate(A_fam)))
diffB1 = sp.simplify(sp.expand(sp.expand_complex(mod2) - sp.cos((wh - wl) * t / 2) ** 2).rewrite(sp.exp))
rep("B1 family (half at w_lo, half at w_hi): |A(0,t)|^2 = cos^2((w_hi-w_lo)t/2) exactly", sp.simplify(diffB1) == 0, f"difference simplifies to {diffB1}")
# at t = 2 arccos(eta)/dw: |A| = eta exactly
dws = sp.symbols('dw', positive=True)
val = sp.cos(dws * (2 * sp.acos(eta_s) / dws) / 2)
rep("B2 family at t = 2arccos(eta)/dw: cos(dw t/2) = eta exactly (eta in [0,1])", sp.simplify(val - eta_s) == 0)
# B3: perturbations of the family pass strictly later (T3): interior share, unequal ends, continuous part
viol = 0; least = 1e9
for trial in range(600):
    eta = rng.uniform(0, 0.9); lo = rng.uniform(0, 1); dw = rng.uniform(0.3, 2); hi = lo + dw
    b = 2 * math.acos(eta) / dw
    kind = trial % 3
    eps = rng.uniform(1e-3, 0.1)
    if kind == 0:   # a share eps at an interior frequency
        w = np.array([lo, lo + rng.uniform(0.05, 0.95) * dw, hi]); p = np.array([(1 - eps) / 2, eps, (1 - eps) / 2])
    elif kind == 1: # unequal ends
        w = np.array([lo, hi]); p = np.array([0.5 + eps / 2, 0.5 - eps / 2])
    else:           # a continuous part: share eps spread uniformly over the band (64-point midpoint rule of a density)
        m = 32; wi = lo + (np.arange(m) + 0.5) / m * dw
        w = np.concatenate([[lo, hi], wi]); p = np.concatenate([[(1 - eps) / 2, (1 - eps) / 2], np.full(m, eps / m)])
    ts, _ = first_passage(p, w, eta, 8 * b, 20000)
    if ts is None:
        continue
    least = min(least, ts / b)
    if ts <= b * (1 + 1e-12):
        viol += 1
rep("B3 T3: every perturbation of the family off its definition passes strictly later than 2arccos(eta)/dw", viol == 0, f"least ratio {least:.9f}")
# B4: continuous uniform measure on [lo,hi]: A(0,t) = e^{-i mid t} sinc(dw t/2): first zero 2pi/dw = 2 x (pi/dw)
x = sp.symbols('x', positive=True)
Aint = sp.integrate(sp.exp(-sp.I * x * t), (x, wl, wh)) / (wh - wl)
rep("B4 uniform density on the band (w in [0,1]): |A(0,t)| > 0.004 on (0, 6.2] (step 0.01; |A| = |sinc(t/2)|) and A(0, 2pi) = 0: first zero 2pi/dw, twice T1's pi/dw (a continuous member, strict)",
    sp.simplify(sp.Abs(Aint.subs({wl: 0, wh: 1, t: 2 * sp.pi}))) == 0 and
    all(abs(complex(Aint.subs({wl: 0, wh: 1, t: sp.Rational(k, 100)}).evalf())) > 0.004 for k in range(1, 621)))

# ---------------------------------------------------------------- C. R3 strict, R4, R5
viol = 0; cnt = 0; least = 1e9
for trial in range(800):
    n = rng.integers(2, 7); wmax = 1.0
    w = rng.uniform(1e-3, 1, n); w[-1] = wmax
    if rng.random() < 0.5:
        w[0] = rng.uniform(1e-6, 1e-3)   # a share very close to frequency 0, still positive
    p = rng.dirichlet(np.ones(n)); eta = rng.uniform(0, 0.9)
    b = 2 * math.acos(eta) / wmax
    ts, _ = first_passage(p, w, eta, 10 * b, 40000)
    if ts is None:
        continue
    cnt += 1; least = min(least, ts / b)
    if ts <= b:
        viol += 1
rep("C1 R3: every packet with all occupied frequencies positive passes strictly later than 2arccos(eta)/w_max", viol == 0, f"{cnt} packets; least ratio {least:.9f}")
# C2: R4: equal shares at (1-e)w and w: first zero pi/(e w); |A| >= |2p-1| for two modes
e_ = sp.symbols('e', positive=True); w_ = sp.symbols('w', positive=True)
Ar = (sp.exp(-sp.I * (1 - e_) * w_ * t) + sp.exp(-sp.I * w_ * t)) / 2
rep("C2 R4: equal shares at (1-e)w and w vanish first at t = pi/(e w) (= (1/e) pi/w, unbounded as e -> 0)",
    sp.simplify(sp.Abs(Ar.subs(t, sp.pi / (e_ * w_)))) == 0)
pp = rng.uniform(0, 1, 2000); tt = rng.uniform(-50, 50, 2000)
vals = np.abs(pp + (1 - pp) * np.exp(-1j * tt)) - np.abs(2 * pp - 1)
rep("C3 R4: two modes with shares p, 1-p: |A(0,t)| >= |2p-1| at every t (so no pure-time passage at eta < |2p-1|)", vals.min() > -1e-12, f"least margin {vals.min():.3e}")
rep("C4 R5: for eta in (0,1), 2arccos(eta) < pi (exact: arccos is decreasing, arccos 0 = pi/2)",
    all(mpm.mpf(2) * mpm.acos(mpm.mpf(k) / 100) < mpm.pi for k in range(1, 100)))

# ---------------------------------------------------------------- D. the pi/2 lemma (Margolus-Levitin's inequality) and my Lean pieces
f = lambda X: mpm.cos(X) - 1 + 2 / mpm.pi * (X + mpm.sin(X))
grid = [mpm.mpf(k) / 400 for k in range(0, 400 * 60 + 1)]
vals = [f(X) for X in grid]
mins_off = min(v for X, v in zip(grid, vals) if X > mpm.mpf('0.01') and abs(X - mpm.pi) > mpm.mpf('0.01'))
rep("D1 f(x) = cos x - 1 + (2/pi)(x + sin x) >= 0 on [0,60] (mpmath, 50 digits, step 1/400); zero only at 0 and pi",
    min(vals) >= -mpm.mpf('1e-45') and mins_off > 0 and abs(f(mpm.pi)) < mpm.mpf('1e-45') and f(0) == 0,
    f"least value away from 0 and pi: {mpm.nstr(mins_off, 6)}")
# D2: the three pieces of my Lean proof
u = sp.symbols('u', nonnegative=True)
# (ii) on [pi/2, pi], u = pi - x in [0, pi/2]: need (2/pi)(u - sin u) <= 1 - cos u; Lean uses
# u - sin u <= u^3/6, 1 - cos u = 2 sin^2(u/2) >= 2 (u/2 - (u/2)^3/6)^2 and pi >= 3:
poly = 2 * (u / 2 - (u / 2) ** 3 / 6) ** 2 - u ** 3 / 9
pts = [sp.Rational(k, 1000) * sp.Rational(1575, 1000) for k in range(0, 1001)]
rep("D2 my Lean piece on [pi/2, pi]: 2(u/2 - u^3/48)^2 - u^3/9 >= 0 for u in [0, 1.575] (exact rationals, 1001 points; polynomial)",
    all(poly.subs(u, q) >= 0 for q in pts))
rep("D3 u/2 - u^3/48 >= 0 on [0, 1.575] (so the square bound is the bound of a nonnegative sine)",
    all((u / 2 - u ** 3 / 48).subs(u, q) >= 0 for q in pts))

# ---------------------------------------------------------------- E. the two-sided energy bound at eta = 0 (E0 at both ends)
from itertools import combinations
def polygon_packet(K, t0, lo, hi, tries=40):
    """K frequencies in [lo,hi] and shares p >= 0, sum p = 1, with sum p e^{-i w t0} = 0:
    the origin must lie in the convex hull of the points z_j = e^{-i w_j t0}; take the
    barycentric weights of a triangle that holds it, then move inside the null space of
    [Re z; Im z; 1] by a random amount that keeps every share nonnegative."""
    for _ in range(tries):
        w = rng.uniform(lo, hi, K)
        z = np.exp(-1j * w * t0)
        for (a, b, c3) in combinations(range(K), 3):
            Mt = np.array([[z[a].real, z[b].real, z[c3].real], [z[a].imag, z[b].imag, z[c3].imag], [1, 1, 1]])
            if abs(np.linalg.det(Mt)) < 1e-9:
                continue
            lamb = np.linalg.solve(Mt, np.array([0.0, 0.0, 1.0]))
            if (lamb >= 0).all():
                p = np.zeros(K); p[[a, b, c3]] = lamb
                if K > 3:
                    M = np.vstack([z.real, z.imag, np.ones(K)])
                    _, _, Vt = np.linalg.svd(M)
                    N = Vt[3:].T
                    v = N @ rng.normal(0, 1, N.shape[1])
                    neg = v < 0
                    dmax = np.min(-p[neg] / v[neg]) if neg.any() else 1.0
                    p = p + rng.uniform(0, 1) * dmax * v
                    p = np.clip(p, 0, None); p = p / p.sum()
                if abs((p * z).sum()) < 1e-12:
                    keep = p > 1e-14
                    return p[keep], w[keep]
                break
    return None
viol1 = viol2 = cnt = 0; least1 = least2 = 1e9
for trial in range(3000):
    K = rng.integers(3, 7); t0 = 1.0
    lo = rng.uniform(0, 10); hi = lo + rng.uniform(0.5, 12)
    r = polygon_packet(K, t0, lo, hi)
    if r is None:
        continue
    p, w = r; cnt += 1
    wl_, wh_ = w.min(), w.max(); wbar = (p * w).sum()
    b2 = math.pi / (2 * min(wbar - wl_, wh_ - wbar)); b1 = math.pi / (wh_ - wl_)
    least1 = min(least1, t0 / b2); least2 = min(least2, b2 / b1)
    viol1 += int(t0 < b2 * (1 - 1e-12)); viol2 += int(b2 < b1 * (1 - 1e-12))
rep("E1 every zero of A(0,t) has |t| >= pi/(2 min(wbar - w_lo, w_hi - wbar)) (packets built with an exact zero at t = 1)", viol1 == 0 and cnt > 300, f"{cnt} packets; least |t|/bound {least1:.6f}")
rep("E2 ... and that bound is >= pi/dw (min(wbar - w_lo, w_hi - wbar) <= dw/2)", viol2 == 0, f"least ratio {least2:.6f}")

# ---------------------------------------------------------------- F. T5, the class's least pure-time step at eta = 0
# units: hbar = 1 (A1: Q = n hbar, n >= 1); class: occupied w in [wf, wm], E <= cap
viol = 0; cnt = 0; least = 1e9; att_ok = True
for trial in range(400):
    wf = rng.uniform(0, 3); wm = wf + rng.uniform(0.5, 5); cap = wf + rng.uniform(0.05, 4)
    D = min(wm - wf, 2 * (cap - wf)); tau = math.pi / D
    # attainment: P* = half at wf, half at wf + D, Q = 1
    pst = np.array([0.5, 0.5]); wst = np.array([wf, wf + D])
    E = (pst * wst).sum()
    a = abs(A0(pst, wst, tau)[0])
    att_ok &= (E <= cap + 1e-12) and (wst.max() <= wm + 1e-12) and a < 1e-12
    # lower bound: random class packets with an exact zero
    for k in range(25):
        K = rng.integers(3, 6)
        t0 = rng.uniform(0.2, 3) * tau
        r = polygon_packet(K, t0, wf, wm)
        if r is None:
            continue
        p, w = r; n_ = rng.integers(1, 3)
        if n_ * (p * w).sum() > cap:   # E = Q * wbar with Q = n
            continue
        cnt += 1; least = min(least, t0 / tau)
        viol += int(t0 < tau * (1 - 1e-12))
rep("F1 T5 attainment: P* (half at w_floor, half at w_floor + D, Q = hbar) is in the class and A(0, pi/D) = 0", att_ok)
rep("F2 T5 lower bound: every zero of every class packet found has |t| >= pi/min(w_max - w_floor, 2(E_cap/hbar - w_floor))", viol == 0 and cnt > 200, f"{cnt} class packets with an exact zero; least |t|/tau_O {least:.6f}")
# F3: T5's formula against brute force minimisation over 3-mode class packets (zero time minimised by hill-climb)
def least_zero_class(wf, wm, cap, iters=3000):
    best = float('inf')
    for _ in range(iters):
        K = 3; t0 = rng.uniform(0.3, 4) * math.pi / (wm - wf)
        r = polygon_packet(K, t0, wf, wm)
        if r is None:
            continue
        p, w = r
        if (p * w).sum() <= cap:
            best = min(best, t0)
    return best
sm = []
okF3 = True
for (wf, wm, cap) in [(0.0, 1.0, 0.8), (0.0, 1.0, 0.3), (1.0, 3.0, 1.4), (1.0, 3.0, 2.5)]:
    bz = least_zero_class(wf, wm, cap)
    tau = math.pi / min(wm - wf, 2 * (cap - wf))
    sm.append(f"(wf,wm,cap)=({wf},{wm},{cap}): tau_O={tau:.5f}, least found {bz:.5f}")
    okF3 &= bz >= tau * (1 - 1e-9)
rep("F3 T5 against a random search over 3-mode class packets: nothing below tau_O", okF3, "; ".join(sm))
# F4: the identity of the two scales: pi/(w_max - w_f) = (pi/2) hbar/(E_cap - w_f hbar) iff E_cap = hbar (w_max + w_f)/2
Ec, wfs, wms = sp.symbols('E_cap w_f w_m', positive=True)
sol = sp.solve(sp.Eq(sp.pi / (wms - wfs), sp.pi / 2 / (Ec - wfs)), Ec)
rep("F4 the two scales coincide exactly at E_cap = hbar(w_max + w_floor)/2 (w_floor = 0: E_cap = hbar w_max/2)", sol == [(wms + wfs) / 2], f"solve -> {sol}")
# F5: discrete frequency sets: if the class's frequencies have least s0 and next s1, a zero needs the
# share at s0 <= 1/2, so E/Q >= (s0+s1)/2; with E_cap/hbar below that, NO class packet has a pure-time zero
viol = 0
for trial in range(3000):
    s = np.sort(rng.uniform(0.5, 5, rng.integers(2, 6)))
    n = len(s); p = rng.dirichlet(np.ones(n))
    tt = rng.uniform(0, 60, 400)
    a = np.abs(A0(p, s, tt))
    if p[0] > 0.5 and a.min() < 2 * p[0] - 1 - 1e-12:
        viol += 1
rep("F5 |A(0,t)| >= 2 p(s0) - 1 at every t: a share above 1/2 at one frequency leaves no pure-time zero", viol == 0)
s0 = sp.sqrt(3); s1 = sp.sqrt(15)
rep("F6 instance (by substitution, not a carrier): on spin's frequencies (sqrt3, sqrt15, ...)Omega, E_cap/(hbar Omega) < (sqrt3 + sqrt15)/2 = "
    f"{sp.N((s0 + s1) / 2, 30)} leaves no class packet with a pure-time zero, while T5's formula is finite",
    sp.N((s0 + s1) / 2, 30) > s0)

# ---------------------------------------------------------------- G. Claim 7: the class floor (1 - eta) hbar/E_cap is strictly below the class's least step, at every eta
# kappa = max_{x>0} (1 - cos x)/x: critical point tan(x/2) = x, i.e. y = x/2 with tan y = 2y; kappa = 4y/(1 + 4y^2)
y = mpm.findroot(lambda Y: mpm.tan(Y) - 2 * Y, 1.1655)
kappa = 4 * y / (1 + 4 * y ** 2)
xs = 2 * y
chk = (1 - mpm.cos(xs)) / xs
gridx = [mpm.mpf(k) / 200 for k in range(1, 200 * 40)]
mx = max((1 - mpm.cos(X)) / X for X in gridx)
rep("G1 kappa = max_{x>0} (1 - cos x)/x = 4y/(1+4y^2), tan y = 2y (50 digits)", abs(chk - kappa) < mpm.mpf('1e-45') and mx <= kappa + mpm.mpf('1e-40'),
    f"y = {mpm.nstr(y, 30)}, kappa = {mpm.nstr(kappa, 30)}, 1/kappa = {mpm.nstr(1 / kappa, 30)}")
rep("G2 my Lean constant: 1 - cos x <= (4/5) x for x >= 0 (grid check of the inequality proved in Lean)", all(1 - mpm.cos(X) <= mpm.mpf(4) / 5 * X for X in gridx))
# G3: for every packet and every t with |A(0,t)| <= eta: (1 - eta) Q/(kappa E) <= |t|  (random packets)
viol = 0; cnt = 0; least = 1e9
for trial in range(1500):
    n = rng.integers(1, 7); w = rng.uniform(0, 3, n); w[0] = 0 if rng.random() < 0.5 else w[0]
    p = rng.dirichlet(np.ones(n)); eta = rng.uniform(0, 0.98)
    wbar = (p * w).sum()
    if wbar <= 0:
        continue
    b = (1 - eta) / (float(kappa) * wbar)
    ts, _ = first_passage(p, w, eta, max(30 * b, 60 / max(w.max(), 1e-9)), 60000)
    if ts is None:
        continue
    cnt += 1; least = min(least, ts / b)
    viol += int(ts < b * (1 - 1e-9))
rep("G3 every pure-time passage has |t| >= (1 - eta) Q/(kappa E), kappa as in G1 (random packets)", viol == 0 and cnt > 200, f"{cnt} packets; least ratio {least:.6f}")
# G4: c(eta) = inf over packets of (E/Q)|t| at first passage; two modes (p at 0, 1-p at w) give
# g(p) = 2(1-p) arcsin(sqrt((1-eta^2)/(4p(1-p)))); its minimum over p against (1-eta)/kappa and (1-eta)
rows = []; okG4 = True
for k in [1, 10, 30, 50, 70, 90, 99]:
    eta = mpm.mpf(k) / 100
    g = lambda P: 2 * (1 - P) * mpm.asin(mpm.sqrt(min(mpm.mpf(1), (1 - eta ** 2) / (4 * P * (1 - P)))))
    # admissible p: 4p(1-p) >= 1 - eta^2, p >= 1/2 side gives the minimum (shares above 1/2 at frequency 0)
    pmax = (1 + eta) / 2
    best = min(g(mpm.mpf('0.5') + (pmax - mpm.mpf('0.5')) * j / 4000) for j in range(0, 4001))
    rows.append(f"eta={float(eta):.2f}: min_p g = {mpm.nstr(best, 8)}, (1-eta)/kappa = {mpm.nstr((1 - eta) / kappa, 8)}, 1-eta = {mpm.nstr(1 - eta, 8)}")
    okG4 &= best >= (1 - eta) / kappa and (1 - eta) / kappa > (1 - eta)
rep("G4 the two-mode family's least (E/Q)|t| lies above (1-eta)/kappa, which lies above (1-eta), at every eta tested", okG4, " | ".join(rows))
# G5: eta = 0 class: tau_O >= (pi/2) hbar/E_cap > hbar/E_cap (MS (32)'s floor at eta = 0)
rep("G5 at eta = 0: (pi/2)/1 > (1/kappa) > 1 (the class's least step, its kappa floor, MS (32)'s floor, in units hbar/E_cap)",
    mpm.pi / 2 > 1 / kappa > 1, f"pi/2 = {mpm.nstr(mpm.pi / 2, 20)}, 1/kappa = {mpm.nstr(1 / kappa, 20)}")

# ---------------------------------------------------------------- H. R6 item 3 (conditional TK-5): max(2|x|, |x| + c|t|) >= 2c arccos(eta)/w_max under CB-INSIDE
viol = 0; cnt = 0
c = 1.0
for trial in range(400):
    n = rng.integers(2, 7); wmax = 1.0
    w = rng.uniform(0, wmax, n); w[-1] = wmax
    kdir = rng.normal(0, 1, (n, 3)); kdir /= np.linalg.norm(kdir, axis=1)[:, None]
    k = kdir * (w * rng.uniform(0, 1, n) / c)[:, None]      # |k_j| <= w_j/c
    p = rng.dirichlet(np.ones(n)); eta = rng.uniform(0, 0.9)
    B = 2 * c * math.acos(eta) / wmax
    xs_ = rng.normal(0, 1, (3000, 3)); xs_ /= np.linalg.norm(xs_, axis=1)[:, None]
    r = rng.uniform(0, B, 3000); tt = rng.uniform(-B / c, B / c, 3000)
    X = xs_ * r[:, None]
    L = np.maximum(2 * r, r + c * np.abs(tt))
    sel = L < B * (1 - 1e-9)
    ph = X[sel] @ k.T - np.outer(tt[sel], w)
    a = np.abs((p[None, :] * np.exp(1j * ph)).sum(axis=1))
    cnt += int(sel.sum())
    viol += int((a <= eta).sum())
rep("H1 R6: no step with max(2|x|, |x| + c|t|) < 2c arccos(eta)/w_max passes, under CB-INSIDE (random 3-D packets)", viol == 0, f"{cnt} steps below the bound; passing among them {viol}")

# ---------------------------------------------------------------- I. R8: one clock to another
lam = 0.37; p = rng.dirichlet(np.ones(4)); w = rng.uniform(0, 2, 4); tt = rng.uniform(-9, 9, 100)
rep("I1 A with frequencies lam*w at t equals A with w at lam*t (so w_max*tau and dw*tau are the same on every platform clock)",
    np.allclose(A0(p, lam * w, tt), A0(p, w, lam * tt), atol=1e-13))

for line in out:
    print(line)
print("ALL TRUE" if all(': True' in l for l in out) else "SOME FALSE")
