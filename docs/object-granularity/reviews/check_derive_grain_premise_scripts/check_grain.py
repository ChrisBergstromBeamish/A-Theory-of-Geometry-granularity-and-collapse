# CHECK-DERIVE-GRAIN-PREMISE: the checker's own recomputation (6 December 2026).
# Run: python -I -B -X utf8 check_grain.py
# Exact arithmetic (sympy, fractions) where possible; mpmath at 50 digits elsewhere.
# No value of a physical constant is used: hbar, C, E_cap enter as symbols or as unit-free numbers.
import random
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
random.seed(20261206)
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail else ""))


def A_time(shares, freqs, t):
    """Overlap of a configuration with its delay by t: sum p_j exp(-i w_j t)."""
    return mp.fsum([p * mp.exp(-1j * w * t) for p, w in zip(shares, freqs)])


def first_distinguishable_delay(shares, freqs, eta, tmax, n=4000):
    """Least t > 0 with |A(t)| <= eta, by a fine scan then bisection (None if none below tmax)."""
    prev = mp.mpf(0)
    for i in range(1, n + 1):
        t = tmax * i / n
        if abs(A_time(shares, freqs, t)) <= eta:
            lo, hi = prev, t
            for _ in range(120):
                mid = (lo + hi) / 2
                if abs(A_time(shares, freqs, mid)) <= eta:
                    hi = mid
                else:
                    lo = mid
            return hi
        prev = t
    return None


# 1. DT-10, exact
eta, hbar, Ecap = sp.symbols('eta hbar E_cap', positive=True)
tau = (1 - eta) * hbar / Ecap
Om = Ecap / (hbar * (1 - eta**2))
check("DT-10 (pi/Omega*)/tau == pi(1+eta)", sp.simplify((sp.pi / Om) / tau - sp.pi * (1 + eta)) == 0)
check("DT-10 tau*Omega* == 1/(1+eta)", sp.simplify(tau * Om - 1 / (1 + eta)) == 0)
check("DT-10 (pi/(E_cap/hbar))/tau == pi/(1-eta)", sp.simplify((sp.pi / (Ecap / hbar)) / tau - sp.pi / (1 - eta)) == 0)
e = sp.symbols('e', real=True)
sol1 = [s for s in sp.solve(sp.Eq(sp.pi * (1 + e), 1), e) if s >= 0 and s < 1]
sol2 = [s for s in sp.solve(sp.Eq(sp.pi / (1 - e), 1), e) if s >= 0 and s < 1]
check("DT-10 never equal: pi(1+eta)=1 and pi/(1-eta)=1 have no root in [0,1)", sol1 == [] and sol2 == [],
      "roots: %s, %s" % (sp.solve(sp.Eq(sp.pi * (1 + e), 1), e), sp.solve(sp.Eq(sp.pi / (1 - e), 1), e)))

# 2. U-ii on random discrete spectra (nonnegative frequencies): chord bound and the grain
ok_chord, ok_grain, worst = True, True, mp.mpf(10)
for trial in range(300):
    m = random.randint(2, 9)
    raw = [Fr(random.randint(1, 50)) for _ in range(m)]
    tot = sum(raw)
    shares = [mp.mpf(r.numerator) / r.denominator / tot for r in raw]
    freqs = [mp.mpf(random.randint(0, 400)) / random.randint(1, 20) for _ in range(m)]
    meanw = mp.fsum([p * w for p, w in zip(shares, freqs)])
    if meanw == 0:
        continue
    for _ in range(5):
        t = mp.mpf(random.random()) * 10 / meanw
        if abs(1 - A_time(shares, freqs, t)) > meanw * abs(t) + mp.mpf(10) ** -40:
            ok_chord = False
    et = mp.mpf(random.choice([0, 0.1, 0.3, 0.5, 0.7, 0.9]))
    ts = first_distinguishable_delay(shares, freqs, et, 60 / meanw)
    if ts is not None:
        ratio = ts / ((1 - et) / meanw)
        worst = min(worst, ratio)
        if ratio < 1 - mp.mpf(10) ** -30:
            ok_grain = False
check("U-ii chord bound |1-A(t)| <= (E/Q)|t| (1500 random delays)", ok_chord)
check("U-ii first distinguishable delay >= (1-eta)Q/E (random spectra)", ok_grain, "least ratio %s" % mp.nstr(worst, 12))

# 2b. a continuous mode measure: shares uniform in [0, W]
W = mp.mpf(7)
def A_unif(t):
    return (1 - mp.exp(-1j * W * t)) / (1j * W * t) if t != 0 else mp.mpf(1)
ok = True
for et in [mp.mpf(0.2), mp.mpf(0.5), mp.mpf(0.8)]:
    lo, hi = mp.mpf(0), mp.mpf(10)
    # first t with |A| <= eta, scanning
    tt = None
    for i in range(1, 20001):
        t = hi * i / 20000
        if abs(A_unif(t)) <= et:
            tt = t
            break
    bound = (1 - et) / (W / 2)
    ok = ok and tt is not None and tt >= bound
check("U-ii on a continuous mode measure (uniform in [0,W])", ok)

# 3. The sign of the frequencies: with signed frequencies and the signed energy the bound fails;
#    with the absolute (or the median-centred) mean it holds.
w = mp.mpf(1)
p = mp.mpf('0.51')
shares = [p, 1 - p]
freqs = [w, -w]
t = mp.pi / (2 * w)
eta_here = abs(A_time(shares, freqs, t))
E_signed = p * w - (1 - p) * w
fails = (1 - eta_here) / E_signed > t
holds_abs = (1 - eta_here) / (p * w + (1 - p) * w) <= t
check("signed frequencies: (1-eta)Q/E_signed exceeds a distinguishable delay (bound fails)", fails,
      "eta=%s, delay=%s, (1-eta)/E_signed=%s" % (mp.nstr(eta_here, 6), mp.nstr(t, 8), mp.nstr((1 - eta_here) / E_signed, 8)))
check("signed frequencies: the bound with the mean of |omega| holds", holds_abs)
ok = True
for trial in range(200):
    m = random.randint(2, 7)
    raw = [random.randint(1, 30) for _ in range(m)]
    sh = [mp.mpf(r) / sum(raw) for r in raw]
    fr = [mp.mpf(random.randint(-300, 300)) / 10 for _ in range(m)]
    order = sorted(range(m), key=lambda i: fr[i])
    acc, med = mp.mpf(0), None
    for i in order:
        acc += sh[i]
        if acc >= mp.mpf(1) / 2:
            med = fr[i]
            break
    for w0 in [mp.mpf(0), med]:
        mad = mp.fsum([s * abs(f - w0) for s, f in zip(sh, fr)])
        if mad == 0:
            continue
        et = mp.mpf(random.choice([0, 0.25, 0.5, 0.75]))
        ts = first_distinguishable_delay(sh, fr, et, 40 / mad, n=1500)
        if ts is not None and ts < (1 - et) / mad - mp.mpf(10) ** -30:
            ok = False
check("any spectrum: first distinguishable delay >= (1-eta)/Int p|omega - omega0| (omega0 = 0, median)", ok)

# 4. An infinite-energy wave still has a positive least distinguishable delay (continuity at 0).
#    p_n = 6/(pi^2 n^2), omega_n = n: E/Q = sum n p_n diverges; A(t) = (6/pi^2) Li2(exp(-it)).
def A_inf(t):
    return 6 / mp.pi**2 * mp.polylog(2, mp.exp(-1j * t))
partial = [mp.fsum([n * 6 / (mp.pi**2 * n**2) for n in range(1, N + 1)]) for N in (10**2, 10**4)]
diverges = partial[1] - partial[0] > 2.7
et = mp.mpf('0.6')
ts = None
for i in range(1, 31416):
    t = mp.mpf(i) / 5000
    if abs(A_inf(t)) <= et:
        lo, hi = mp.mpf(i - 1) / 5000, t
        for _ in range(100):
            mid = (lo + hi) / 2
            if abs(A_inf(mid)) <= et:
                hi = mid
            else:
                lo = mid
        ts = hi
        break
near_one = all(abs(A_inf(mp.mpf(10) ** -k)) > et for k in range(2, 12))
check("infinite energy: mean frequency diverges (partial sums grow like (6/pi^2) ln N)", diverges,
      "sum to 1e2: %s; to 1e4: %s" % (mp.nstr(partial[0], 10), mp.nstr(partial[1], 10)))
check("infinite energy: least distinguishable delay at eta=0.6 is positive (|A| > 0.6 at t = 1e-2 .. 1e-11)", ts is not None and ts > 0 and near_one,
      "t* = %s" % (mp.nstr(ts, 20) if ts is not None else None))
r1 = abs(1 - A_inf(mp.mpf(10) ** -6)) / mp.mpf(10) ** -6
r2 = abs(1 - A_inf(mp.mpf(10) ** -9)) / mp.mpf(10) ** -9
check("infinite energy: |1-A(t)|/t grows without bound as t -> 0 (no Lipschitz grain, but A -> 1)", r2 > r1 > 1,
      "at 1e-6: %s; at 1e-9: %s" % (mp.nstr(r1, 10), mp.nstr(r2, 10)))

# 5. Class without the action floor: the time-scaled family keeps E, divides Q and the delay by lambda
sh = [mp.mpf(1) / 2, mp.mpf(1) / 2]
fr = [mp.mpf(1), mp.mpf(2)]
Q0 = mp.mpf(3)
E0 = Q0 * mp.fsum([s * f for s, f in zip(sh, fr)])
et = mp.mpf('0.3')
t0 = 2 * mp.acos(et)
ok = abs(abs(A_time(sh, fr, t0)) - et) < mp.mpf(10) ** -40
for lam in [mp.mpf(10) ** k for k in range(1, 8)]:
    fr_l = [lam * f for f in fr]
    Q_l = Q0 / lam
    E_l = Q_l * mp.fsum([s * f for s, f in zip(sh, fr_l)])
    ok = ok and abs(E_l - E0) < mp.mpf(10) ** -40 and abs(abs(A_time(sh, fr_l, t0 / lam)) - et) < mp.mpf(10) ** -35
check("no class floor without A1: E fixed, Q/lambda, distinguishable at t0/lambda (lambda = 10..1e7)", ok)

# 6. Space without CB-INSIDE: wave vectors scaled by lambda keep Q and E, divide the displacement
#    two modes, omega = 1 each, k = (+K,0,0), (-K,0,0): A(x,0) = cos(K x1)
ok = True
for lam in [mp.mpf(10) ** k for k in range(0, 8)]:
    K = lam
    x1 = mp.acos(et) / K
    Aval = mp.fsum([mp.mpf(1) / 2 * mp.exp(1j * K * x1), mp.mpf(1) / 2 * mp.exp(-1j * K * x1)])
    ok = ok and abs(abs(Aval) - et) < mp.mpf(10) ** -35
check("no spatial class floor without CB-INSIDE: displacement acos(eta)/K -> 0 at fixed Q, E", ok)

# 7. GP-3 (ii)(c) without the condition Omega >= mean: truncation from above never raises the mean
ok, below = True, 0
for trial in range(4000):
    m = random.randint(2, 10)
    sh = [Fr(random.randint(0, 20)) for _ in range(m)]
    if sum(sh) == 0:
        continue
    fr = [Fr(random.randint(0, 100), random.randint(1, 7)) for _ in range(m)]
    tot = sum(sh)
    mean = sum(s * f for s, f in zip(sh, fr)) / tot
    Omega = Fr(random.randint(0, 120), random.randint(1, 7))
    keep = [(s, f) for s, f in zip(sh, fr) if f <= Omega]
    a = sum(s for s, f in keep)
    if a == 0:
        continue
    if Omega < mean:
        below += 1
    if sum(s * f for s, f in keep) / a > mean:
        ok = False
check("GP-3 (ii)(c) holds for every Omega, Omega < mean included (exact)", ok, "%d instances with Omega < mean" % below)

# 8. GP-3 (ii)(b) and its tightness: ||P_Omega u|| > eta for Omega > K/(1-eta^2), and not below it
ok = True
for trial in range(3000):
    m = random.randint(2, 9)
    sh = [Fr(random.randint(0, 20)) for _ in range(m)]
    if sum(sh) == 0:
        continue
    tot = sum(sh)
    sh = [s / tot for s in sh]
    fr = [Fr(random.randint(0, 100), random.randint(1, 5)) for _ in range(m)]
    Kc = sum(s * f for s, f in zip(sh, fr))
    e_ = Fr(random.randint(0, 99), 100)
    Omega = Kc / (1 - e_**2) + Fr(1, random.randint(1, 1000))
    kept = sum(s for s, f in zip(sh, fr) if f <= Omega)
    if not kept > e_**2:
        ok = False
check("GP-3 (ii)(b): ||P_Omega u||^2 > eta^2 for Omega > K/(1-eta^2) (exact)", ok)
e_ = Fr(1, 2)
Kc_target = Fr(1)
Om_star = Kc_target / (1 - e_**2)
eps = Fr(1, 10**6)
Om = Om_star * (1 - eps)
s_hi = 1 - e_**2 + eps / 10
f_hi = Om * (1 + eps / 100)
mean_two = s_hi * f_hi
check("GP-3 (ii)(b) tight: a two-mode wave with mean <= K/(1-eps') has ||P_Omega u|| <= eta just below Omega*",
      (1 - s_hi) <= e_**2 and mean_two <= Kc_target, "mean = %s" % float(mean_two))

# 9. GP-3 (i)'s constants, exact
et_s = sp.symbols('eta', positive=True)
rho = sp.sqrt(2 * (1 - et_s)) / 2
check("GP-3 (i): 1 + 2/rho == 1 + 2*sqrt(2)/sqrt(1-eta)", sp.simplify(1 + 2 / rho - (1 + 2 * sp.sqrt(2) / sp.sqrt(1 - et_s))) == 0)
Ks = sp.symbols('K', positive=True)
check("GP-3 (i): sqrt(K/Omega) == sqrt(2(1-eta))/4 at Omega = 8K/(1-eta)",
      sp.simplify(sp.sqrt(Ks / (8 * Ks / (1 - et_s))) - sp.sqrt(2 * (1 - et_s)) / 4) == 0)

# 10. Packing: the identity and brute-force checks
R_, l_, D_ = sp.symbols('R l D', positive=True)
check("packing identity ((R+l/2)/(l/2))^D == (1+2R/l)^D", sp.simplify(((R_ + l_ / 2) / (l_ / 2))**D_ - (1 + 2 * R_ / l_)**D_) == 0)
ok = True
for trial in range(400):
    T = Fr(random.randint(1, 200), random.randint(1, 9))
    tau_ = Fr(random.randint(1, 60), random.randint(1, 9))
    cnt = 0
    x = Fr(0)
    while x <= T:
        cnt += 1
        x += tau_
    ok = ok and cnt == (T // tau_) + 1
check("U-ii: greedy chain in [0,T] has floor(T/tau)+1 members (exact)", ok)
# 2-D greedy packing in the norm |x| + C|t| inside a ball of radius R: count <= (1 + 2R/l)^2
ok = True
for trial in range(30):
    Cc = random.uniform(0.2, 5)
    R = random.uniform(1, 6)
    l = random.uniform(0.3, 2)
    pts = []
    for _ in range(4000):
        x = random.uniform(-R, R)
        t = random.uniform(-R / Cc, R / Cc)
        if abs(x) + Cc * abs(t) > R:
            continue
        if all(abs(x - a) + Cc * abs(t - b) > l for a, b in pts):
            pts.append((x, t))
    ok = ok and len(pts) <= (1 + 2 * R / l) ** 2
check("U-iii packing bound (1+2R/l)^(n+1) respected by greedy l-separated sets, n+1 = 2", ok)

# 11. c3's construction at 60 digits, and (ii)
mp.mp.dps = 60
def c3(omega, c, T, N=400):
    a = [mp.mpf(2) ** (-n) / ((1 + omega(n)) * (1 + c(n))) for n in range(N)]
    A = mp.fsum([c(n) * a[n] for n in range(N)])
    q = [T / A * a[n] for n in range(N)]
    return q
for name, om, cc in [("harmonic, c=1", lambda n: mp.mpf(n), lambda n: mp.mpf(1)),
                     ("cubic, c=n+1", lambda n: mp.mpf(n) ** 3, lambda n: mp.mpf(n + 1))]:
    T = mp.mpf(5)
    q = c3(om, cc, T)
    reading = mp.fsum([cc(n) * q[n] for n in range(len(q))])
    energy = mp.fsum([om(n) * q[n] for n in range(len(q))])
    check("c3 (%s): every q_n > 0, reading == T to 50 digits, energy finite" % name,
          all(x > 0 for x in q) and abs(reading - T) < mp.mpf(10) ** -50, "energy %s" % mp.nstr(energy, 20))
    n0, epsv = 3, mp.mpf(10) ** -6
    E0 = energy
    delta = min(mp.mpf(1) / 2, epsv / (E0 + 1))
    v = (1 - delta) * (T / cc(n0))
    q2 = [(v if n == n0 else 0) + delta * q[n] for n in range(len(q))]
    rd2 = mp.fsum([cc(n) * q2[n] for n in range(len(q2))])
    en2 = mp.fsum([om(n) * q2[n] for n in range(len(q2))])
    check("c3 (ii) (%s): reading == T, energy <= omega_n0 T/c_n0 + eps" % name,
          abs(rd2 - T) < mp.mpf(10) ** -50 and en2 <= om(n0) * T / cc(n0) + epsv and all(x > 0 for x in q2))
mp.mp.dps = 50

# 12. c4: every occupied frequency <= E/sigma
ok = True
for trial in range(2000):
    m = random.randint(1, 12)
    sigma = Fr(random.randint(1, 10), random.randint(1, 5))
    q = [Fr(0) if random.random() < 0.4 else sigma + Fr(random.randint(0, 30), random.randint(1, 5)) for _ in range(m)]
    w = [Fr(random.randint(0, 100), random.randint(1, 5)) for _ in range(m)]
    E_ = sum(a * b for a, b in zip(w, q))
    ok = ok and all(wi <= E_ / sigma for wi, qi in zip(w, q) if qi != 0)
check("c4: every occupied omega_i <= E/sigma (exact)", ok)

# 13. 4.7: E*dt is the same for every observer under A3.2
f, Es, dts = sp.symbols('f E dt', positive=True)
check("4.7: (f E)(dt/f) == E dt", sp.simplify((f * Es) * (dts / f) - Es * dts) == 0)

# 14. U-iii strict, with CB-INSIDE, on random 3-D packets
ok, n_dist = True, 0
Cl = mp.mpf(1)
for trial in range(150):
    m = random.randint(2, 6)
    raw = [random.randint(1, 20) for _ in range(m)]
    sh = [mp.mpf(r) / sum(raw) for r in raw]
    om = [mp.mpf(random.randint(1, 50)) / 5 for _ in range(m)]
    ks = []
    for w_ in om:
        v = [random.gauss(0, 1) for _ in range(3)]
        nv = sum(x * x for x in v) ** 0.5
        mag = random.uniform(0, 1) * w_ / Cl
        ks.append([mag * x / nv for x in v])
    meanw = mp.fsum([s * w_ for s, w_ in zip(sh, om)])
    et = mp.mpf(random.choice([0.2, 0.5, 0.8]))
    for _ in range(60):
        x = [random.uniform(-3, 3) / float(meanw) for _ in range(3)]
        t = random.uniform(-3, 3) / float(meanw)
        A = mp.fsum([s * mp.exp(1j * (sum(kk * xx for kk, xx in zip(k_, x)) - w_ * t)) for s, k_, w_ in zip(sh, ks, om)])
        if abs(A) <= et:
            n_dist += 1
            d = mp.sqrt(sum(mp.mpf(xx) ** 2 for xx in x)) + Cl * abs(t)
            if not ((1 - et) * Cl / meanw < d):
                ok = False
check("U-iii strict on random packets inside the boundary", ok and n_dist > 0, "%d distinguishable placements tested" % n_dist)

# 15. U-iv (iii): one-mode waves of energy E_cap on distinct modes are orthogonal
Kq = Fr(7, 3)
oms = [Fr(n * n + 1, 2) for n in range(1, 30)]
waves = [[(Kq / om_) if i == j else Fr(0) for j in range(len(oms))] for i, om_ in enumerate(oms)]  # actions |b|^2
energies = [sum(o * a for o, a in zip(oms, wv)) for wv in waves]
inner = [[sum((a * b) for a, b in zip(waves[i], waves[j])) for j in range(len(oms))] for i in range(len(oms))]
ok = all(en == Kq for en in energies) and all(inner[i][j] == 0 for i in range(len(oms)) for j in range(len(oms)) if i != j)
check("U-iv (iii): distinct one-mode waves have overlap 0 (orthogonal unit vectors)", ok)

n_fail = sum(1 for _, okk in results if not okk)
print("ALL PASS" if n_fail == 0 else "%d FAIL" % n_fail, "(%d checks)" % len(results))
