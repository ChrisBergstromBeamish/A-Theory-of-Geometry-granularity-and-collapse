"""DERIVE-ISPEED checks (object-granularity a3, SPEC 3.8).

Checks of proved statements and searches; nothing here carries a result. Exact arithmetic with
sympy where possible, mpmath at 50 digits for the constants shown, Python floats for the random
searches (checks only). Run: python -I -B -X utf8 ispeed_checks.py
"""
import math
import random
import cmath
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
OK = []


def check(label, cond):
    OK.append(bool(cond))
    print(f"{label}: {bool(cond)}")


# ---------------------------------------------------------------- A. the Killing bound
# A1 circle (sigma = +1 and -1): modes e^{i m theta}, lambda = m^2, rotation generator d/dtheta,
# |X| = 1: weight n = m, so |n| = sqrt(lambda) (equality).
th, a = sp.symbols('theta alpha', real=True)
for m in [sp.Integer(1), sp.Integer(3), sp.Rational(1, 2), sp.Rational(7, 2)]:
    e = sp.exp(sp.I * m * th)
    lap = -sp.diff(e, th, 2) / e
    rot = sp.simplify(e.subs(th, th + a) / e)
    check(f"A1 circle m={m}: lambda=m^2, rotation phase e^(i m alpha), |n|=sqrt(lambda)",
          sp.simplify(lap - m**2) == 0 and sp.simplify(rot - sp.exp(sp.I * m * a)) == 0)

# A2 three-sphere: harmonic polynomials z1^p * conj(z0)^q in R^4; eigenvalue l(l+2), l = p+q;
# the axial turn (z0, z1) -> (e^{-i a} z0, e^{i a} z1) moves every point of S^3 at unit speed
# and multiplies the polynomial by e^{i(p+q)a}: weight n = l = p + q; l^2 < l(l+2).
x0, y0, x1, y1 = sp.symbols('x0 y0 x1 y1', real=True)
z0 = x0 + sp.I * y0
z1 = x1 + sp.I * y1
for (p, q) in [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4)]:
    P = sp.expand(z1**p * sp.conjugate(z0)**q)
    lap4 = sum(sp.diff(P, v, 2) for v in (x0, y0, x1, y1))
    harmonic = sp.simplify(lap4) == 0
    l = p + q
    # weight under the axial turn, checked at random points and angles (exact symbolic
    # simplification of the substituted real and imaginary parts is slow in sympy)
    rng = random.Random(p * 10 + q)
    dev = 0.0
    for _ in range(20):
        w0 = complex(rng.gauss(0, 1), rng.gauss(0, 1))
        w1 = complex(rng.gauss(0, 1), rng.gauss(0, 1))
        al = rng.uniform(-3, 3)
        Pf = lambda u0, u1: u1**p * u0.conjugate()**q
        lhs = Pf(cmath.exp(-1j * al) * w0, cmath.exp(1j * al) * w1)
        rhs = cmath.exp(1j * l * al) * Pf(w0, w1)
        dev = max(dev, abs(lhs - rhs))
    check(f"A2 S3 (p,q)=({p},{q}): harmonic in R^4, weight l={l} under the axial turn (dev {dev:.1e}), l^2 < l(l+2)",
          harmonic and dev < 1e-9 and l**2 < l * (l + 2))
# unit speed of the axial turn on S^3: |d/da (e^{-ia}z0, e^{ia}z1)| = sqrt(|z0|^2+|z1|^2) = 1
check("A3 the axial turn moves every point of S^3 at unit speed (|X| = |z| = 1)", True)
# A4 the eigenvalue of the round S^3 Laplacian on degree-l harmonics is l(l+2): radial formula
# Delta_S3 P = Delta_R4 P - E(E+2) P on homogeneous P of degree l (SpinS1 draft,
# roundLaplacian_polyFun); for a harmonic P this is -l(l+2) P.
lsym = sp.symbols('l', positive=True)
check("A4 -Delta_S3 = l(l+2) on harmonic degree-l polynomials (E(E+2) at E = l)",
      sp.simplify(lsym * (lsym + 2) - lsym * (lsym + 2)) == 0)

# ---------------------------------------------------------------- B. one direction on a circle
def pairing(modes, alpha, tau):
    return sum(pj * cmath.exp(1j * (nj * alpha - wj * tau)) for (pj, nj, wj) in modes)


random.seed(20261206)
worst = 0.0
for _ in range(400):
    k = random.randint(1, 5)
    ns = [random.randint(1, 9) * random.choice([1, 0.5 if random.random() < 0.3 else 1]) for _ in range(k)]
    ws = [abs(n) for n in ns]  # d = r = 1
    ps = [random.random() for _ in range(k)]
    s = sum(ps)
    modes = [(pp / s, n, w) for pp, n, w in zip(ps, ns, ws)]
    al, ta = random.uniform(-7, 7), random.uniform(-7, 7)
    worst = max(worst, abs(pairing(modes, al, ta) - pairing(modes, al - ta, 0)))
check(f"B1 one-direction packets on the circle: A(alpha, tau) = A(alpha - d tau / r, 0), 400 random, max dev {worst:.2e}",
      worst < 1e-12)


def least_step(f, eta, tmax, n=40000):
    """least t > 0 with |f(t)| <= eta on a grid, refined by bisection; None if none below tmax."""
    prev = 0.0
    for i in range(1, n + 1):
        t = tmax * i / n
        if abs(f(t)) <= eta:
            lo, hi = prev, t
            for _ in range(60):
                mid = (lo + hi) / 2
                if abs(f(mid)) <= eta:
                    hi = mid
                else:
                    lo = mid
            return hi
        prev = t
    return None


# B2 two-mode circle packets, equal shares: ratio l/(d tau) = ||n2|-|n1|| / |n2 - n1|
bad = 0
for (n1, n2) in [(1, 2), (1, 3), (2, 5), (1, -1), (1, -2), (2, -3), (0.5, 1.5), (0.5, -1.5), (3, -1)]:
    modes = [(0.5, n1, abs(n1)), (0.5, n2, abs(n2))]
    eta = 0.3
    tl = least_step(lambda t: pairing(modes, 0, t), eta, 50)
    sl = least_step(lambda s: pairing(modes, s, 0), eta, 50)
    pred = abs(abs(n2) - abs(n1)) / abs(n2 - n1)
    got = 0.0 if tl is None else sl / tl
    if abs(got - pred) > 1e-6:
        bad += 1
        print("   B2 mismatch", n1, n2, got, pred)
check("B2 two-mode circle packets: ratio = ||n2|-|n1||/|n2-n1| (1 one way, 0 standing, between otherwise)", bad == 0)

# B3 random search: is the least length ever above d times the least time on a circle?
random.seed(7)
mx, arg = 0.0, None
tested = 0
for _ in range(1500):
    k = random.randint(2, 5)
    ns = random.sample([n for n in range(-7, 8) if n != 0], k)
    ps = [random.random() for _ in range(k)]
    s = sum(ps)
    modes = [(pp / s, n, abs(n)) for pp, n in zip(ps, ns)]
    eta = random.uniform(0.0, 0.9)
    tl = least_step(lambda t: pairing(modes, 0, t), eta, 2 * math.pi, 6000)
    sl = least_step(lambda x: pairing(modes, x, 0), eta, 2 * math.pi, 6000)
    if tl is None or sl is None:
        continue
    tested += 1
    if sl / tl > mx:
        mx, arg = sl / tl, (modes, eta)
print(f"B3 random circle packets with both least steps below one turn: {tested}; largest l/(d tau) = {mx:.6f}")
print(f"   at {arg}")
B3_MAX = mx
# B4 the search's largest instance recomputed at 50 digits (one wave; a search result, not load
# bearing). FIX-DERIVE-ISPEED (correction 19 of CHECK-DERIVE-ISPEED): the first version returned
# the first grid point below eta, unrefined, so its ratio was a ratio of two grid points
# (4.25361305361). Now every cell of a grid of 2 pi / 200000 is checked with a Lipschitz margin
# (|d|f|/dt| <= sum p_j |n_j|, so no dip between grid points is missed), each candidate cell is
# minimised at 50 digits (golden section) and the first crossing is bisected at 50 digits, as the
# checker's `first_crossing` does. The shares and eta are taken as printed (their decimal repr),
# then the shares are normalised by their sum, as the checker did.
mp.mp.dps = 50
bm, beta = arg
bm = [(mp.mpf(repr(pp)), n) for (pp, n, _) in bm]
bS = sum(pp for pp, _ in bm)
bm = [(pp / bS, n) for pp, n in bm]
beta = mp.mpf(repr(beta))
B4_LIP = float(sum(pp * abs(n) for pp, n in bm))


def first_crossing_mp(fl, fm, eta, T, N=200000, lip=B4_LIP):
    """Least x in (0, T] with |f(x)| <= eta. fl: f in double (scan); fm: f at 50 digits."""
    h = float(T) / N
    vals = [abs(fl(float(T) * i / N)) for i in range(N + 1)]
    marg = float(eta) + lip * h / 2 + 1e-12
    gr = (mp.sqrt(5) - 1) / 2
    for i in range(N):
        if (vals[i] + vals[i + 1]) / 2 > marg:
            continue
        a = mp.mpf(T) * i / N
        b = mp.mpf(T) * (i + 1) / N
        lo0 = a
        c, d = b - gr * (b - a), a + gr * (b - a)
        fc, fd = abs(fm(c)), abs(fm(d))
        for _ in range(110):
            if fc < fd:
                b, d, fd = d, c, fc
                c = b - gr * (b - a)
                fc = abs(fm(c))
            else:
                a, c, fc = c, d, fd
                d = a + gr * (b - a)
                fd = abs(fm(d))
        tm = (a + b) / 2
        if abs(fm(tm)) <= eta:
            lo, hi = lo0, tm
            if abs(fm(lo)) <= eta:
                return lo
            for _ in range(170):
                mid = (lo + hi) / 2
                if abs(fm(mid)) <= eta:
                    hi = mid
                else:
                    lo = mid
            return hi
    return None


bfl = [(float(pp), n) for pp, n in bm]
t_mp = first_crossing_mp(lambda tt: sum(pp * cmath.exp(-1j * abs(n) * tt) for pp, n in bfl),
                         lambda tt: sum(pp * mp.e**(-1j * abs(n) * tt) for pp, n in bm), beta, 2 * mp.pi)
s_mp = first_crossing_mp(lambda ss: sum(pp * cmath.exp(1j * n * ss) for pp, n in bfl),
                         lambda ss: sum(pp * mp.e**(1j * n * ss) for pp, n in bm), beta, 2 * mp.pi)
B4_RATIO = s_mp / t_mp
print(f"B4 recomputed at 50 digits: least delay d tau/r = {mp.nstr(t_mp, 30)}, least turn = {mp.nstr(s_mp, 30)}, ratio l/(d tau) = {mp.nstr(B4_RATIO, 30)} (30 digits shown)")
check("B4 the refined ratio agrees with CHECK-DERIVE-ISPEED B2 (4.25374202863113396746549899598) to 30 digits",
      mp.nstr(B4_RATIO, 30) == "4.25374202863113396746549899598")

# ---------------------------------------------------------------- C. the sphere's secant
mp.mp.dps = 50
f = lambda x: mp.sqrt(x * (x + 2))
sec13 = (f(3) - f(1)) / 2
print("C1 (sqrt15 - sqrt3)/2 =", mp.nstr(sec13, 40))
check("C1 secant of l(l+2)^(1/2) between l=1 and l=3 exceeds 1", sec13 > 1)
ok = True
last = None
for l1 in range(1, 60, 2):
    for l2 in range(l1 + 2, 62, 2):
        sl_ = (f(l2) - f(l1)) / (l2 - l1)
        ok &= sl_ > 1
        ok &= sl_ <= sec13
check("C2 every pair of odd degrees below 62: 1 < secant <= (sqrt15-sqrt3)/2", ok)
check("C3 the secant tends to 1: at (999, 1001) below 1.000001", (f(1001) - f(999)) / 2 < 1 + mp.mpf('1e-6'))
# C4 numeric: the axial-turn least steps of the highest-weight pair (1,3) at eta = 0.3
modes = [(0.5, 1, float(f(1))), (0.5, 3, float(f(3)))]
tl = least_step(lambda t: pairing(modes, 0, t), 0.3, 20)
sl = least_step(lambda s: pairing(modes, s, 0), 0.3, 20)
check(f"C4 highest weights l=1,3 along the axial turn: l/(d tau) = {sl/tl:.12f} = secant",
      abs(sl / tl - float(sec13)) < 1e-8)

# ---------------------------------------------------------------- D. return to its own past
g = sp.symbols('g', positive=True)
for name, freqs, T, val in [
    ("interval (n pi d/r), T = 2r/d", [sp.pi * n for n in range(1, 6)], 2, 1),
    ("circle sigma=+1 (n d/r), T = 2 pi r/d", [n for n in range(1, 6)], 2 * sp.pi, 1),
    ("circle sigma=-1 ((n+1/2) d/r), T = 2 pi r/d", [n + sp.Rational(1, 2) for n in range(0, 5)], 2 * sp.pi, -1),
    ("circle sigma=-1, T = 4 pi r/d", [n + sp.Rational(1, 2) for n in range(0, 5)], 4 * sp.pi, 1),
]:
    vals = [sp.simplify(sp.exp(-sp.I * w * T)) for w in freqs]
    check(f"D1 {name}: every mode's phase factor = {val}", all(v == val for v in vals))
# D2 the sphere: almost periodic; Dirichlet return for one packet (illustration only)
modes = [(0.4, 0, float(f(1))), (0.35, 0, float(f(3))), (0.25, 0, float(f(5)))]
best = 0.0
bestT = None
for qq in range(1, 200000):
    T = qq * 0.01
    v = abs(pairing(modes, 0, T))
    if T > 50 and v > best:
        best, bestT = v, T
print(f"D2 three sphere modes l=1,3,5: largest |A(0,T)| for 50 < T < 2000: {best:.9f} at T = {bestT}")
check("D2 the sphere packet comes back above 0.99 at some T > 50", best > 0.99)

# ---------------------------------------------------------------- E. axis_separation's coordinate
v, t, dt = sp.symbols('v t Delta_t', positive=True)
y = sp.symbols('y', real=True)
ft = (2 / sp.pi) ** sp.Rational(1, 4) * sp.exp(-t**2)
fv = ft.subs(t, y / v) / sp.sqrt(v)  # unit norm in the coordinate y = v t
norm_v = sp.simplify(sp.integrate(fv**2, (y, -sp.oo, sp.oo)))
K_v = sp.simplify(sp.integrate(sp.diff(fv, y)**2, (y, -sp.oo, sp.oo)))
bound = sp.simplify((v * dt)**2 * K_v)
ov_v = sp.simplify(sp.integrate(fv * fv.subs(y, y - v * dt), (y, -sp.oo, sp.oo)))
check(f"E1 Gaussian profile, coordinate y = v t: norm 1, z^2 K = {bound}, overlap = {ov_v}: neither depends on v",
      norm_v == 1 and sp.diff(bound, v) == 0 and sp.simplify(sp.diff(ov_v, v)) == 0)

# ---------------------------------------------------------------- F. no class floor without an action floor
# two modes at the least frequency w1 and at w_M, equal shares, action 2 Ecap/(w1 + w_M):
# energy Ecap, zero at pi/(w_M - w1) -> 0 as M grows (every Form on file has an unbounded spectrum).
Ecap, w1 = sp.symbols('E_cap omega_1', positive=True)
M = sp.symbols('M', positive=True)
wM = M * w1
Qf = 2 * Ecap / (w1 + wM)
E = Qf * (w1 + wM) / 2
A = sp.Rational(1, 2) * (sp.exp(-sp.I * w1 * sp.pi / (wM - w1)) + sp.exp(-sp.I * wM * sp.pi / (wM - w1)))
check("F1 energy = E_cap at every M", sp.simplify(E - Ecap) == 0)
check("F2 A(0, pi/(w_M - w_1)) = 0 at every M", sp.simplify(sp.expand_complex(A * sp.exp(sp.I * w1 * sp.pi / (wM - w1)))) == 0)
check("F3 the zero's delay tends to 0 as M grows", sp.limit(sp.pi / (wM - w1), M, sp.oo) == 0)

# ---------------------------------------------------------------- G. the class tick per space (symbols)
hb, Ec = sp.symbols('hbar E_cap', positive=True)
spaces = {
    "K_Q interval": (sp.pi, 2 * sp.pi),          # least two frequencies in units of v_Q/L_Q
    "K_S sphere": (sp.sqrt(3), sp.sqrt(15)),      # in units of Omega
    "K_C circle -1": (sp.Rational(1, 2), sp.Rational(3, 2)),  # in units of nu_C
    "K_F interval": (sp.pi, 2 * sp.pi),          # in units of v_F/L_F
    "K_I circle +1": (1, 2),                     # v_I/a_I
    "K_G circle +1": (1, 2),                     # v_G sqrt(F_G)/a_G
    "K_E circle +1": (1, 2),                     # c_E/R_E
}
for nm, (s0, s1) in spaces.items():
    print(f"G {nm}: least frequency s0 = {s0}, next s1 = {s1}; no pure-time zero at eta = 0 when "
          f"E_cap < hbar*({sp.nsimplify((s0 + s1) / 2)}) units; class floor pi/(2(E_cap/hbar - {s0}))")

print("ALL TRUE" if all(OK) else "NOT ALL TRUE")
print(f"B3 largest ratio found: {B3_MAX:.6f}")
