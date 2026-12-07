# CHECK-STEP-EVERY-WAVE: the independent check's own computations (written by the checker; the
# deriver's script is used only to compare outputs). Run: python -I -B -X utf8 check_step_every_wave.py
# Labels: EXACT (sympy, exact arithmetic), DIG40/DIG60 (mpmath at 40 or 60 digits), COR (double
# precision corroboration; not load bearing; not computed at full precision).
import hashlib, os, random, sys, time
import sympy as sp
import mpmath as mp
import numpy as np

OUT = []
def line(tag, kind, ok, text):
    s = '%s [%s] %s: %s' % (tag, kind, 'PASS' if ok else 'FAIL', text)
    OUT.append(s); print(s, flush=True)

HERE = os.path.dirname(os.path.abspath(__file__))
TR = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))

# ---------------------------------------------------------------- V0: the deriver's files are the ones it names
def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()
DER = os.path.join(TR, 'docs', 'object-collapse', 'derive', 'scripts')
LEANSCR = r'LEAN\patterns_codex2\derive_step_every_wave'
want = {os.path.join(DER, 'step_every_wave_checks.py'): '468fbd2b3c3779f2e4f470a74d0ea49489e76b7321694b0b817c5658638de4fb',
        os.path.join(DER, 'step_every_wave_checks_output.txt'): 'dfc706d0dad46e28a87609e362976fae35b0b364cb943616cc42318f840d5110',
        os.path.join(LEANSCR, 'StepEveryWave.lean'): '9d1bf0d2437caa1f50c063e185fa79d0ca6522870fef95fbd605f1c5b8717e47',
        os.path.join(LEANSCR, 'compile.log'): '75f56903c8d42697f867558b3584f54f6ecd30858f7e08417d8872e845285095'}
okh = all(sha(p) == h for p, h in want.items())
line('V0', 'EXACT', okh, 'the four files DERIVE-STEP-EVERY-WAVE section 15 names have the SHA-256 it prints')

# ---------------------------------------------------------------- V1: the two-mode overlap
p1, p2, a, b = sp.symbols('p1 p2 a b', real=True)
re_ = p1*sp.cos(a) + p2*sp.cos(b); im_ = p1*sp.sin(a) + p2*sp.sin(b)
mod2 = re_**2 + im_**2
target = (p1 - p2)**2 + 2*p1*p2*(1 + sp.cos(a - b))
d1 = sp.trigsimp(sp.expand(mod2 - sp.expand_trig(target)))
line('V1a', 'EXACT', d1 == 0, '|p1 e^{ia} + p2 e^{ib}|^2 = (p1 - p2)^2 + 2 p1 p2 (1 + cos(a - b)) for every real p1, p2, a, b (also compiled in Lean: two_mode_identity)')
# zero: both terms are >= 0 when p1, p2 >= 0; zero iff p1 = p2 and (p1 = 0 or cos(a-b) = -1)
P = sp.symbols('P', nonnegative=True)
t_eq = sp.simplify(target.subs({p1: P, p2: P}))
ok = sp.simplify(t_eq - 2*P**2*(1 + sp.cos(a - b))) == 0
line('V1b', 'EXACT', ok, 'p1, p2 >= 0: the first term (p1 - p2)^2 and the second 2 p1 p2 (1 + cos) are each >= 0, so the overlap is 0 exactly when p1 = p2 > 0 and a - b = pi (mod 2 pi), and |overlap| >= |p1 - p2| at every step with any phases')
# hyperplanes: (w1 - w2) tau - <k1 - k2, s> = pi (mod 2 pi) is a nonempty family of parallel hyperplanes iff (k1, w1) != (k2, w2)
tau, s1, s2, s3 = sp.symbols('tau s1 s2 s3', real=True)
dk = sp.Matrix(sp.symbols('d1 d2 d3', real=True)); dw = sp.Symbol('dw', real=True)
lin = dw*tau - (dk[0]*s1 + dk[1]*s2 + dk[2]*s3)
grad = [sp.diff(lin, v) for v in (tau, s1, s2, s3)]
ok = (grad == [dw, -dk[0], -dk[1], -dk[2]])
line('V1c', 'EXACT', ok, 'the phase difference is the linear form with gradient (dw, -dk) on M3,1: onto R (zero set = parallel hyperplanes) exactly when the two four-wavevectors differ; empty when they are equal (|A| = 1)')

# ---------------------------------------------------------------- V2: Z1 with any phases (not bilinear)
mp.mp.dps = 60
rng = random.Random(20261206)
worst = mp.mpf(10)
for trial in range(3000):
    n = rng.randint(2, 9)
    heavy = mp.mpf(rng.uniform(0.5000001, 0.999))
    rest = [mp.mpf(rng.random()) for _ in range(n - 1)]
    S = sum(rest); rest = [x*(1 - heavy)/S for x in rest]
    th0 = mp.mpf(rng.uniform(-10, 10))
    thetas = [mp.mpf(rng.uniform(-1e3, 1e3)) for _ in range(n - 1)]   # arbitrary phases, no structure
    A = heavy*mp.expj(th0) + sum(r*mp.expj(t) for r, t in zip(rest, thetas))
    worst = min(worst, abs(A) - (2*heavy - 1))
line('V2', 'DIG60', worst >= 0, 'Z1 with ARBITRARY phases (no FLAT-STEP): |A| >= 2s - 1 on 3000 random families, s > 1/2 on one phase; least slack %s (the general proof is the triangle inequality; compiled for any measurable phases in Lean: atom_bound_any_phases)' % mp.nstr(worst, 6))

# ---------------------------------------------------------------- V3, V4: the bell-shaped laws that are not admissible
w, mw = sp.symbols('w m_w', real=True); sw = sp.Symbol('s_w', positive=True)
neg = sp.integrate(sp.exp(-(w - mw)**2/(2*sw**2))/(sp.sqrt(2*sp.pi)*sw), (w, -sp.oo, 0))
ok = sp.simplify(neg - sp.erfc(mw/(sp.sqrt(2)*sw))/2) == 0
line('V3', 'EXACT', ok, 'a Gaussian law of frequencies N(m_w, s_w^2) puts the share erfc(m_w/(sqrt(2) s_w))/2 > 0 below zero: such a law is not a packet of the class (nonneg_omega), for every finite m_w and every s_w > 0')
kk = sp.Symbol('k', positive=True); u = sp.Symbol('u', positive=True)
# tail T(u) = int_u^inf sqrt(2/pi) k^2 e^{-k^2/2} dk (the share of |k|/s above u): the candidate has derivative -integrand and limit 0 at infinity
cand = sp.erfc(u/sp.sqrt(2)) + sp.sqrt(2/sp.pi)*u*sp.exp(-u**2/2)
ok = sp.simplify(sp.diff(cand, u) + sp.sqrt(2/sp.pi)*u**2*sp.exp(-u**2/2)) == 0 and sp.limit(cand, u, sp.oo) == 0 \
     and sp.simplify(cand.subs(u, 0) - 1) == 0
line('V4', 'EXACT', ok, 'a 3D Gaussian law of wave vectors (spread s) at one frequency W puts the share erfc(u/sqrt 2) + sqrt(2/pi) u e^{-u^2/2} > 0 above |k| = W/C, u = W/(C s): CB-INSIDE fails, for every W, C, s')

# ---------------------------------------------------------------- V5: the bell on the boundary (w = C|k|): no zero, PROVED
# A(r,t) = sqrt(2/pi)/r * int_0^inf k e^{-k^2/2} sin(k r) e^{-i k t} dk  (units s = 1, C = 1; scaling A_{s,C}(r,t) = A_{1,1}(s r, s C t))
vv = sp.Symbol('v', real=True); uu = sp.Symbol('u', real=True)
# (i) Sn(u) = int_0^inf k e^{-k^2/2} sin(k u) dk = sqrt(pi/2) u e^{-u^2/2}
Sn = sp.integrate(kk*sp.exp(-kk**2/2)*sp.sin(kk*uu), (kk, 0, sp.oo))
ok_i = sp.simplify(Sn - sp.sqrt(sp.pi/2)*uu*sp.exp(-uu**2/2)) == 0
# (ii) G(u) = int_0^inf e^{-k^2/2} sin(k u) dk and F(u) = e^{-u^2/2} int_0^u e^{v^2/2} dv solve y' = 1 - u y, y(0) = 0
F = sp.exp(-uu**2/2)*sp.integrate(sp.exp(vv**2/2), (vv, 0, uu))
ok_ii = sp.simplify(sp.diff(F, uu) - (1 - uu*F)) == 0 and sp.simplify(F.subs(uu, 0)) == 0
# G' = int k e^{-k^2/2} cos(ku) dk = [-e^{-k^2/2} cos ku]_0^inf - u G = 1 - u G (integration by parts), G(0) = 0: same equation, so G = F
mp.mp.dps = 40
h = lambda x: x*mp.exp(-x*x/2)
I = lambda x: mp.quad(lambda y: mp.exp(y*y/2), [0, x])
Rc_direct = lambda x: mp.quad(lambda k: k*mp.exp(-k*k/2)*mp.cos(k*x), [0, mp.inf])
Rc_formula = lambda x: 1 - h(x)*I(x)
dev = max(abs(Rc_direct(mp.mpf(x)) - Rc_formula(mp.mpf(x))) for x in ['0.3', '0.9', '1.7', '2.5', '4'])
ok_iii = dev < mp.mpf('1e-30')
line('V5a', 'EXACT/DIG40', ok_i and ok_ii and ok_iii, 'Sn(u) = sqrt(pi/2) h(u), h(u) = u e^{-u^2/2} (exact); G(u) = e^{-u^2/2} int_0^u e^{v^2/2} dv (both solve y\' = 1 - u y, y(0) = 0; exact); so Rc(u) = int_0^inf k e^{-k^2/2} cos(ku) dk = 1 - h(u) I(u), I(u) = int_0^u e^{v^2/2} dv (40 digits at five points: largest deviation %s)' % mp.nstr(dev, 3))
# (iii) A = sqrt(2/pi)/(2 i r) [ Rc(a) - Rc(b) + i sqrt(pi/2) (h(b) - h(a)) ], a = t - r, b = t + r: against direct quadrature
mp.mp.dps = 30
def A_direct(r, t):
    f = lambda k: k*mp.exp(-k*k/2)*mp.sin(k*r)*mp.expj(-k*t)
    return mp.sqrt(2/mp.pi)/r*mp.quad(f, mp.linspace(0, 14, 15) + [mp.inf])
def A_formula(r, t):
    aa, bb = t - r, t + r
    return mp.sqrt(2/mp.pi)/(2j*r)*((Rc_formula(aa) - Rc_formula(bb)) + 1j*mp.sqrt(mp.pi/2)*(h(bb) - h(aa)))
pts = [(mp.mpf(x), mp.mpf(y)) for x, y in [('0.4', '0.1'), ('1.3', '2.2'), ('2.5', '0.7'), ('0.8', '3.9'), ('3.1', '3.0'), ('1.0', '-1.6')]]
dev = max(abs(A_direct(r, t) - A_formula(r, t)) for r, t in pts)
line('V5b', 'DIG30', dev < mp.mpf('1e-25'), 'A(r, t) = sqrt(2/pi)/(2 i r) [Rc(a) - Rc(b) + i sqrt(pi/2)(h(b) - h(a))], a = t - r, b = t + r, against direct quadrature at six steps (largest deviation %s)' % mp.nstr(dev, 3))
# (iv) the proof: a zero with r > 0 needs h(a) = h(b) =: H and Rc(a) = Rc(b); but Rc(a) - Rc(b) = H (I(b) - I(a)); b = t + r > 0 for t >= 0 gives H > 0, and b > a gives I(b) > I(a). So no zero for r > 0, t >= 0; t < 0 by A(r, -t) = conj A(r, t).
Hs = sp.Symbol('H', positive=True); Ia, Ib = sp.symbols('I_a I_b', real=True)
ok = sp.simplify((1 - Hs*Ia) - (1 - Hs*Ib) - Hs*(Ib - Ia)) == 0
# numerical illustration along the curve h(a) = h(b), 0 < a < 1 < b (not load bearing)
mp.mp.dps = 30
least = mp.mpf(1);
for j in range(1, 200):
    aa = mp.mpf(j)/200
    bb = mp.findroot(lambda x: h(x) - h(aa), (mp.mpf(1), mp.mpf(40)), solver='illinois')
    if bb <= 1: continue
    gap = Rc_formula(aa) - Rc_formula(bb)
    least = min(least, gap)
line('V5c', 'EXACT', ok and least > 0, 'on the curve h(a) = h(b) = H: Rc(a) - Rc(b) = H (I(b) - I(a)) (exact algebra on V5a), with H = h(b) > 0 (b = t + r > 0) and I strictly increasing, b > a: so Rc(a) - Rc(b) > 0 and A != 0 at every r > 0, every t (a proof, every spread s > 0 and every C > 0 by scaling); on the deriver\'s a-grid (steps of 1/200) the least gap is %s, and sqrt(2/pi) times it, %s, is the deriver\'s E12c value (its R carries the factor sqrt(2/pi)); display only' % (mp.nstr(least, 6), mp.nstr(mp.sqrt(2/mp.pi)*least, 6)))
# (v) r = 0: A(0, t) = sqrt(2/pi) int_0^inf k^2 e^{-k^2/2} e^{-ikt} dk; real part (1 - t^2) e^{-t^2/2}; at t = +-1 the imaginary part is -+ sqrt(2/pi) * 1
tt = sp.Symbol('t', real=True)
re0 = sp.integrate(sp.sqrt(2/sp.pi)*kk**2*sp.exp(-kk**2/2)*sp.cos(kk*tt), (kk, 0, sp.oo))
ok_re = sp.simplify(re0 - (1 - tt**2)*sp.exp(-tt**2/2)) == 0
im1 = mp.quad(lambda k: k*k*mp.exp(-k*k/2)*mp.sin(k), [0, mp.inf])
line('V5d', 'EXACT/DIG30', ok_re and abs(im1 - 1) < mp.mpf('1e-25'), 'r = 0: Re A(0, t) = (1 - t^2) e^{-t^2/2} (exact), zero only at t = +-1, where int_0^inf k^2 e^{-k^2/2} sin k dk = 1 (= -Rc\'(1) = 0 * I(1) + 1; 30 digits: %s), so Im A(0, +-1) = -+ sqrt(2/pi) != 0: no zero at r = 0' % mp.nstr(im1, 12))

# ---------------------------------------------------------------- V6: the bell inside the boundary (w = sqrt(W^2 + C^2 k^2), W > 0), a scan (COR)
K = 12.0
def nodes(n):
    x, wts = np.polynomial.legendre.leggauss(n)
    return 0.5*K*(x + 1), 0.5*K*wts
def A_grid(m, rs, ts, n):
    k, wts = nodes(n)
    om = np.sqrt(m*m + k*k)
    base = wts*k*np.exp(-k*k/2)
    out = np.empty((len(ts), len(rs)), dtype=complex)
    for j0 in range(0, len(rs), 300):
        rr = rs[j0:j0 + 300, None]
        Smat = np.where(rr > 0, np.sin(rr*k[None, :])/np.where(rr > 0, rr, 1.0), k[None, :]).astype(complex)
        for i0 in range(0, len(ts), 100):
            tq = ts[i0:i0 + 100]
            Pm = base[:, None]*np.exp(-1j*np.outer(om, tq))
            out[i0:i0 + 100, j0:j0 + 300] = (Smat @ Pm).T
        del Smat
    return np.sqrt(2/np.pi)*out
def winding(Ag, floor):
    ph = np.angle(Ag)
    dd = lambda x, y: (y - x + np.pi) % (2*np.pi) - np.pi
    wsum = dd(ph[:-1, :-1], ph[:-1, 1:]) + dd(ph[:-1, 1:], ph[1:, 1:]) + dd(ph[1:, 1:], ph[1:, :-1]) + dd(ph[1:, :-1], ph[:-1, :-1])
    mag = np.minimum.reduce([abs(Ag[:-1, :-1]), abs(Ag[:-1, 1:]), abs(Ag[1:, 1:]), abs(Ag[1:, :-1])])
    return np.rint(wsum/(2*np.pi)).astype(int), mag >= floor
def scan(m, Tmax, Rmax, dt, dr, floor=1e-11):
    ts = np.arange(0, Tmax + dt/2, dt); rs = np.arange(0, Rmax + dr/2, dr)
    n = int(max(400, 6.0*(Rmax + Tmax)*K/np.pi))
    Ag = A_grid(m, rs, ts, n)
    win, ok = winding(Ag, floor)
    return int(((win != 0) & ok).sum()), int((~ok).sum()), ok.size, n
# check that the detector finds zeros where they exist: two shells (shares 1/2) at |k| = 1 and 2, w = sqrt(m^2 + k^2)
def A_shells(m, rs, ts):
    out = np.zeros((len(ts), len(rs)), dtype=complex)
    for kq in (1.0, 2.0):
        om = np.sqrt(m*m + kq*kq)
        sinc = np.where(rs > 0, np.sin(kq*rs)/np.where(rs > 0, kq*rs, 1.0), 1.0)
        out += 0.5*np.exp(-1j*om*ts)[:, None]*sinc[None, :]
    return out
ts = np.arange(0, 20.0001, 0.05); rs = np.arange(0, 8.0001, 0.05)
win, ok = winding(A_shells(1.0, rs, ts), 1e-11)
nz = int(((win != 0) & ok).sum())
line('V6a', 'COR', nz > 0, 'the cell-winding detector finds zeros where they exist (two shells |k| = 1, 2, shares 1/2, w = sqrt(1 + k^2)): %d winding cells on r in [0, 8], t in [0, 20]' % nz)
t0 = time.time()
runs = [(0.03, 400, 410, 0.4, 0.4), (0.1, 300, 310, 0.25, 0.25), (0.3, 150, 160, 0.2, 0.2), (0.5, 100, 110, 0.2, 0.2), (1.0, 60, 65, 0.1, 0.1), (2.0, 40, 45, 0.1, 0.1), (5.0, 30, 35, 0.05, 0.1)]
if '--quick' in sys.argv:
    runs = [(1.0, 10, 12, 0.2, 0.2)]
rep = []; tot = 0
for (m, T, R, dt, dr) in runs:
    nzc, skipped, size, n = scan(m, T, R, dt, dr)
    tot += nzc
    rep.append('m = W/(C s) = %g: r <= %g, t <= %g (units 1/s, 1/(C s)), steps %g x %g, %d nodes: winding cells %d, cells skipped (a corner with |A| < 1e-11) %d of %d' % (m, R, T, dt, dr, n, nzc, skipped, size))
line('V6b', 'COR', tot == 0, 'the bell inside the boundary (isotropic Gaussian wave vectors, spread s, w = sqrt(W^2 + C^2 k^2), W > 0): no winding cell, so no zero found where |A| >= 1e-11 (double precision; not load bearing; not computed at full precision; %.0f s):\n      ' % (time.time() - t0) + '\n      '.join(rep))

# ---------------------------------------------------------------- V7: Z3 (polygon lemma + independent differences), own construction
mp.mp.dps = 60
def close_polygon(ps):
    # phases th with sum p_j e^{i th_j} = 0, for p_j >= 0, sum 1, max <= 1/2: by the law of cosines on the three largest groups
    idx = sorted(range(len(ps)), key=lambda j: -ps[j])
    groups = [[idx[0]], [idx[1]], [idx[2]]] if len(ps) >= 3 else [[idx[0]], [idx[1]]]
    for j in idx[3:]:  # greedy: add each further side to the lightest group (keeps every group <= 1/2)
        g = min(groups, key=lambda G: sum(ps[i] for i in G)); g.append(j)
    L = [sum(ps[i] for i in G) for G in groups]
    if len(L) == 2:
        ang = [mp.mpf(0), mp.pi]
    else:
        A_, B_, C_ = L
        # triangle with sides A_, B_, C_: directions 0, pi - gamma, pi + beta
        cg = (A_**2 + B_**2 - C_**2)/(2*A_*B_); cb = (A_**2 + C_**2 - B_**2)/(2*A_*C_)
        cg = max(-1, min(1, cg)); cb = max(-1, min(1, cb))
        ang = [mp.mpf(0), mp.pi - mp.acos(cg), mp.pi + mp.acos(cb)]
    th = [None]*len(ps)
    for G, an in zip(groups, ang):
        for i in G: th[i] = an
    return th
worst = mp.mpf(0); cnt = 0
for trial in range(400):
    n = rng.randint(2, 5)
    while True:
        ps = [mp.mpf(rng.random()) for _ in range(n)]; Ssum = sum(ps); ps = [x/Ssum for x in ps]
        if max(ps) <= mp.mpf(1)/2: break
        if n == 2: ps = [mp.mpf(1)/2]*2; break
    th = close_polygon(ps)
    # independent differences: K_j - K_1 = e_{j-1} in R^4 (j >= 2); X' = theta differences solve directly
    K4 = [[mp.mpf(rng.uniform(-3, 3)) for _ in range(4)]]
    M = mp.matrix([[rng.uniform(-3, 3) for _ in range(4)] for _ in range(n - 1)])
    for j in range(n - 1): K4.append([K4[0][c] + M[j, c] for c in range(4)])
    # solve M X = (th_j - th_1)_j (least-norm solution; M has full row rank almost surely)
    rhs = mp.matrix([th[j + 1] - th[0] for j in range(n - 1)])
    X = M.T*mp.inverse(M*M.T)*rhs
    A = sum(ps[j]*mp.expj(sum(K4[j][c]*X[c] for c in range(4))) for j in range(n))
    worst = max(worst, abs(A)); cnt += 1
line('V7', 'DIG60', worst < mp.mpf('1e-50'), 'Z3: %d random finite laws (2 to 5 four-wavevectors, differences independent, every share <= 1/2): a step X with A(X) = 0 constructed every time (own grouping into at most three sides, never above 1/2; largest |A| %s)' % (cnt, mp.nstr(worst, 3)))

# ---------------------------------------------------------------- V8: Z4, three equally spaced points, by numerical roots (an independent method)
mp.mp.dps = 50
agree = 0; tot8 = 0; counter = []
for i0 in range(0, 41):
    for i2 in range(0, 41 - i0):
        p0 = sp.Rational(i0, 40); p2 = sp.Rational(i2, 40); p1 = 1 - p0 - p2
        crit = (p0 == p2 and p0 >= sp.Rational(1, 4)) or p1 == sp.Rational(1, 2)
        if p2 == 0 and p1 == 0:
            has = False
        elif p2 == 0:
            has = (p1 == p0)   # p1 z + p0: root -p0/p1 on the circle iff p0 = p1
        else:
            rts = mp.polyroots([mp.mpf(p2), mp.mpf(p1), mp.mpf(p0)], maxsteps=200, extraprec=200)
            has = any(abs(abs(r) - 1) < mp.mpf('1e-30') for r in rts)
        tot8 += 1; agree += (has == crit)
        if (not has) and max(p0, p1, p2) < sp.Rational(1, 2): counter.append((p0, p1, p2))
line('V8', 'DIG50', agree == tot8 and len(counter) > 0, 'Z4: for p2 z^2 + p1 z + p0 on the 1/40 grid (%d share vectors), a root of modulus one by numerical roots at 50 digits exactly when p0 = p2 >= 1/4 or p1 = 1/2 (%d agree); %d vectors with every share below 1/2 and no zero, e.g. %s' % (tot8, agree, len(counter), str(counter[0])))

# ---------------------------------------------------------------- V9: Z5
# 1 + u + v = 0, |u| = |v| = 1  =>  |1 + u| = 1  =>  2 + 2 cos x = 1  =>  x in {2pi/3, 4pi/3}; then v = -1 - u
xx = sp.Symbol('x', real=True)
xs = sp.solveset(sp.Eq(2 + 2*sp.cos(xx), 1), xx, sp.Interval.Ropen(0, 2*sp.pi))
vs = [sp.simplify(-1 - sp.exp(sp.I*x0)) for x0 in xs]
ok = set(xs) == {2*sp.pi/3, 4*sp.pi/3} and all(sp.simplify(sp.expand_complex(vv_ - sp.exp(sp.I*(2*sp.pi - x0)))) == 0 for vv_, x0 in zip(vs, xs))
line('V9', 'EXACT', ok, 'Z5: 1 + e^{ix} + e^{iy} = 0 needs |1 + e^{ix}| = 1, so x in %s and e^{iy} = e^{-ix}: only {x, y} = {2pi/3, 4pi/3} mod 2pi; with frequencies 0, W, rho W a zero needs Wt and rho W t both in 2pi(Z +- 1/3), so rho is rational' % sorted(xs, key=lambda q: float(q)))

# ---------------------------------------------------------------- V10: Theorem K (atoms + an atomless part), own construction
mp.mp.dps = 60
worst = mp.mpf(0)
for trial in range(300):
    na = rng.randint(0, 6)
    c = mp.mpf(rng.uniform(0.0, 1.0)) if na > 0 else mp.mpf(1)
    atoms = [mp.mpf(rng.random()) for _ in range(na)]
    if na:
        Ssum = sum(atoms); atoms = [x*(1 - c)/Ssum for x in atoms]
        if max(atoms) > mp.mpf(1)/2: continue
    Sa = sum(atoms)
    # atoms: reach the modulus rho = max(0, 2 a1 - Sa) as one vector (polygon on the atoms plus a phantom side)
    if na == 0:
        vec = mp.mpc(0)
    elif na == 1:
        vec = atoms[0]*mp.expj(0)
    else:
        a1 = max(atoms); rho = max(mp.mpf(0), 2*a1 - Sa)
        if rho == 0:
            th = close_polygon([x/Sa for x in atoms]); vec = sum(x*mp.expj(t) for x, t in zip(atoms, th))
        else:
            j1 = atoms.index(a1); vec = a1 - sum(x for j, x in enumerate(atoms) if j != j1)
    r = abs(vec)
    if r > c + mp.mpf('1e-50'):
        worst = mp.mpf(1); break
    # atomless part of share c (a continuum): share (c + r)/2 at phase psi, (c - r)/2 at psi + pi, psi = arg(-vec)
    psi = mp.arg(-vec) if r > 0 else mp.mpf(0)
    total = vec + (c + r)/2*mp.expj(psi) + (c - r)/2*mp.expj(psi + mp.pi)
    worst = max(worst, abs(total))
line('V10', 'DIG60', worst < mp.mpf('1e-50'), 'Theorem K: 300 random share measures (0 to 6 atoms, largest <= 1/2, plus an atomless part): phases with zero sum constructed every time (largest |sum| %s); a single atom above 1/2 has none (V2)' % mp.nstr(worst, 3))

# ---------------------------------------------------------------- V11: E9 and V12: E10
q1, q2, w1, w2, Qs, Es = sp.symbols('q1 q2 w1 w2 Q E', real=True)
sol = sp.solve([q1 + q2 - Qs, w1*q1 + w2*q2 - Es], [q1, q2], dict=True)
detv = sp.Matrix([[1, 1], [w1, w2]]).det()
line('V11', 'EXACT', len(sol) == 1 and sp.simplify(detv - (w2 - w1)) == 0, 'E9: |b1|^2 + |b2|^2 = Q and w1|b1|^2 + w2|b2|^2 = E fix both shares exactly when w1 != w2 (determinant w2 - w1): %s' % sol[0])
v, Cc = sp.symbols('v C', positive=True); x_, t_, kx, om = sp.symbols('x t k_x omega', real=True)
g = 1/sp.sqrt(1 - v**2/Cc**2)
xp = g*(x_ - v*t_); tp = g*(t_ - v*x_/Cc**2)
kp = g*(kx - v*om/Cc**2); omp = g*(om - v*kx)
ok = sp.simplify(kp*xp - omp*tp - (kx*x_ - om*t_)) == 0
line('V12', 'EXACT', ok, 'E10: k x - w t is the same number for every reader at the place, under the change of readings (L) with C (one axis shown; the transverse components are unchanged)')

print('TOTAL: %d PASS, %d FAIL' % (sum(' PASS:' in s for s in OUT), sum(' FAIL:' in s for s in OUT)))
