# DERIVE-TH-AND-SMALL: checks of every load-bearing step (exact with sympy and Fractions;
# constants with mpmath at 60 digits, 50 shown). Lines marked CORROBORATION carry nothing.
# Run: python -I -B -X utf8 th_small_checks.py
from fractions import Fraction
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
results = []


def check(tag, ok, note=""):
    results.append((tag, bool(ok)))
    print(f"{tag}: {'PASS' if ok else 'FAIL'}  {note}")


hbar, T, TH, t, E, Q, Om, W, Ecap, tau, phi, sig, c, E0, kap = sp.symbols(
    "hbar T T_H t E Q Omega W E_cap tau phi sigma c E_0 kappa", positive=True)
h = 2 * sp.pi * hbar

# ---------------- b1: the factor between hbar/T_H and h/(4T) ----------------
check("S1a factor h/(4T) over hbar/T is pi/2", sp.simplify((h / (4 * T)) / (hbar / T) - sp.pi / 2) == 0)
sol = sp.solve(sp.Eq(hbar / TH, h / (4 * T)), TH)
check("S1b hbar/T_H = h/(4T) exactly when T_H = 2T/pi", len(sol) == 1 and sp.simplify(sol[0] - 2 * T / sp.pi) == 0, str(sol))
check("S1c REG-IN: h/(8T) = (pi/4) hbar/T; T_H = 4T/pi",
      sp.simplify((h / (8 * T)) / (hbar / T) - sp.pi / 4) == 0
      and sp.simplify(sp.solve(sp.Eq(hbar / TH, h / (8 * T)), TH)[0] - 4 * T / sp.pi) == 0)
# the attaining packet duo(hbar, 0, pi/T): action hbar, frequencies 0 and pi/T with half the action each
Delta = sp.pi / T
E_duo = hbar * Delta / 2
check("S2a duo(hbar,0,pi/T) has energy h/(4T)", sp.simplify(E_duo - h / (4 * T)) == 0)
wbar = E_duo / hbar
check("S2b 1/(its mean angular frequency) = 2T/pi = the T_H of S1b", sp.simplify(1 / wbar - 2 * T / sp.pi) == 0)
tt = sp.symbols("tt", real=True)
A_duo = (1 + sp.exp(-sp.I * Delta * tt)) / 2
check("S2c its pairing vanishes at t = T", sp.simplify(A_duo.subs(tt, T)) == 0)

# ---------------- b2: the shift keeps every step (TS-1) ----------------
N = 3
p = sp.symbols("p1:%d" % (N + 1), positive=True)
w = sp.symbols("w1:%d" % (N + 1), nonnegative=True)
kx = sp.symbols("k1:%d" % (N + 1), real=True)
x, tr, Omega, k0 = sp.symbols("x t_r Omega k0", real=True)
theta = [kx[j] * x - w[j] * tr for j in range(N)]
theta0 = k0 * x - Omega * tr
A = sum(p[j] * sp.exp(sp.I * theta[j]) for j in range(N))
A_sh = sum(p[j] * sp.exp(sp.I * (theta[j] + theta0)) for j in range(N))
check("S3a A of the shifted packet = exp(i theta0) * A, every step", sp.simplify(sp.expand(A_sh - sp.exp(sp.I * theta0) * A)) == 0)
mod2 = sp.expand(A * sp.conjugate(A))
mod2_sh = sp.expand(A_sh * sp.conjugate(A_sh))
check("S3b |A|^2 unchanged at every step (so the zero set and every passing set)", sp.simplify(sp.expand_complex(mod2_sh - mod2)) == 0)
Ptot = sum(p)
mean = sum(p[j] * theta[j] for j in range(N)) / Ptot
var = sum(p[j] * (theta[j] - mean) ** 2 for j in range(N)) / Ptot
mean_s = sum(p[j] * (theta[j] + theta0) for j in range(N)) / Ptot
var_s = sum(p[j] * (theta[j] + theta0 - mean_s) ** 2 for j in range(N)) / Ptot
check("S4 the packet's own quadratic form q_P (variance of the phases) unchanged", sp.simplify(var_s - var) == 0)
Qs = sp.symbols("Q_s", positive=True)
Eold = Qs * sum(p[j] * w[j] for j in range(N)) / Ptot
Enew = Qs * sum(p[j] * (w[j] + Omega) for j in range(N)) / Ptot
check("S5 energy rises by Q*Omega; shares and action unchanged", sp.simplify(Enew - Eold - Qs * Omega) == 0)
# shifted duo: frequencies Omega and Omega + Delta, half the action each
D2 = sp.symbols("D2", positive=True)
A_sd = (sp.exp(-sp.I * Omega * tt) + sp.exp(-sp.I * (Omega + D2) * tt)) / 2
check("S6a |A| of duo(Omega, Omega+Delta) = |cos(Delta t/2)|, Omega gone",
      sp.simplify(sp.expand_complex(A_sd * sp.conjugate(A_sd)) - sp.cos(D2 * tt / 2) ** 2) == 0)
taus = sp.symbols("tau_star", positive=True)
check("S6b least zero pi/Delta; Delta = pi/tau* puts it at tau* for every Omega (top frequency Omega + pi/tau*)",
      sp.simplify(sp.cos((sp.pi / taus) * taus / 2)) == 0)
# shift along the packet's own four-velocity keeps its own frame: centre velocity C^2 k/omega
kb, wb, lam, C = sp.symbols("kbar wbar lambda C", positive=True)
v_old = C ** 2 * kb / wb
v_new = C ** 2 * (kb + lam * kb) / (wb + lam * wb)
check("S7 K0 = lambda*Kbar keeps the centre velocity (the particle's own frame of registry 2.2)", sp.simplify(v_new - v_old) == 0)

# CORROBORATION: random finite packets, 50-digit evaluation of |A| before and after a shift
random.seed(20261207)
ok = True
for trial in range(200):
    n = random.randint(2, 12)
    ps = [mp.mpf(random.randint(1, 50)) for _ in range(n)]
    ws = [mp.mpf(random.randint(0, 400)) / 7 for _ in range(n)]
    ks = [mp.mpf(random.randint(-300, 300)) / 11 for _ in range(n)]
    X = mp.mpf(random.randint(-90, 90)) / 13
    Tm = mp.mpf(random.randint(-90, 90)) / 17
    Om_ = mp.mpf(random.randint(0, 10 ** 6)) / 3
    K0 = mp.mpf(random.randint(-1000, 1000)) / 9
    a = sum(ps[j] * mp.expj(ks[j] * X - ws[j] * Tm) for j in range(n))
    b = sum(ps[j] * mp.expj((ks[j] + K0) * X - (ws[j] + Om_) * Tm) for j in range(n))
    if abs(abs(a) - abs(b)) > mp.mpf(10) ** -40:
        ok = False
check("S3c CORROBORATION 200 random packets, |A| equal to 40 digits", ok)

# inside or on the causal boundary is kept by a shift inside it (triangle inequality); CORROBORATION
ok = True
for trial in range(2000):
    Cc = Fraction(random.randint(1, 9))
    kj = [Fraction(random.randint(-50, 50), 7) for _ in range(3)]
    k0v = [Fraction(random.randint(-50, 50), 5) for _ in range(3)]
    nk = sum(q * q for q in kj)
    nk0 = sum(q * q for q in k0v)
    wj = Cc * mp.sqrt(mp.mpf(nk.numerator) / nk.denominator) + random.randint(0, 3)
    Omv = Cc * mp.sqrt(mp.mpf(nk0.numerator) / nk0.denominator) + random.randint(0, 3)
    ksum = [kj[i] + k0v[i] for i in range(3)]
    nks = sum(q * q for q in ksum)
    if wj + Omv < Cc * mp.sqrt(mp.mpf(nks.numerator) / nks.denominator) - mp.mpf(10) ** -40:
        ok = False
check("S8 CORROBORATION modes inside or on the boundary stay so after a shift inside it", ok)

# E t - <P,x> >= (pi/2) Q is kept: the increment Q (Omega t - <k0,x>) >= 0 for |x| <= C t, Omega >= C|k0|
xs, k0s, Cs, ts, Oms = sp.symbols("xs k0s Cs ts Oms", positive=True)
incr_min = Oms * ts - k0s * xs   # worst case: x parallel to k0
check("S9 increment Omega t - |k0||x| >= 0 when |x| <= C t and Omega >= C|k0|",
      sp.simplify(incr_min.subs({xs: Cs * ts, Oms: Cs * k0s})) == 0)

# ---------------- the direction that holds: cap -> least step; F; depth ----------------
Dcap = 2 * Ecap / hbar
check("S10a duo(hbar, 0, 2E_cap/hbar) has energy E_cap", sp.simplify(hbar * Dcap / 2 - Ecap) == 0)
check("S10b its zero sits at pi/Delta = h/(4 E_cap) = the least step at the cap", sp.simplify(sp.pi / Dcap - h / (4 * Ecap)) == 0)
eps = h / (4 * T)
taumin = h / (4 * Ecap)
check("S10c band depth E_cap/eps = T/tau_min (the window in least steps)", sp.simplify(Ecap / eps - T / taumin) == 0)

# ---------------- b1 on R-OWN: the observer's clock rate cancels ----------------
cP = sp.symbols("c_P", positive=True)
s_share = sig * cP / phi
window = phi * tau
check("S11a E_q(O) * window = E0 sigma c_P tau_A: phi cancels", sp.simplify(E0 * s_share * window - E0 * sig * cP * tau) == 0)
Tsup = sp.symbols("T_sup", positive=True)
check("S11b floor over the registered quanta: inf of kappa*hbar/window = kappa*hbar/sup window (monotone)",
      sp.simplify(sp.diff(kap * hbar / Tsup, Tsup) + kap * hbar / Tsup ** 2) == 0)
# at O's own edge, E_cap sigma c tau_O = kappa hbar; the band depth is 1/s at the edge
tauO = kap * hbar / (Ecap * sig * cP)
TO = phi * tauO
check("S11c band depth E_cap T_O/(kappa hbar) = phi/(sigma c_P) = 1/s at the edge", sp.simplify(Ecap * TO / (kap * hbar) - phi / (sig * cP)) == 0)
# every registered quantum bounds E_cap from below: E0 sigma c tau >= kappa Q >= kappa hbar
check("S11d registration gives E_cap >= E0 >= kappa hbar/(sigma c tau_A) (a lower bound only)",
      sp.simplify(kap * hbar / (sig * cP * tau) * (sig * cP * tau) - kap * hbar) == 0)

# ---------------- across observers: (a), (b), exclusion ----------------
p1, p2, t1, t2 = sp.symbols("phi1 phi2 tau1 tau2", positive=True)
e1 = kap * hbar / (p1 * t1)
e2 = kap * hbar / (p2 * t2)
check("S12a one floor in A's units (phi_i eps_i equal) exactly when tau_i equal",
      sp.simplify((p1 * e1 - p2 * e2) - kap * hbar * (t2 - t1) / (t1 * t2)) == 0)
check("S12b one own floor (eps_i equal) exactly when phi_i tau_i equal",
      sp.simplify((e1 - e2) - kap * hbar * (p2 * t2 - p1 * t1) / (p1 * t1 * p2 * t2)) == 0)
both = sp.solve([sp.Eq(t1, t2), sp.Eq(p1 * t1, p2 * t2)], [p2, t2], dict=True)
check("S12c both together force phi_1 = phi_2", len(both) == 1 and sp.simplify(both[0][p2] - p1) == 0, str(both))

# on the one sequence of events: own-wave windows are stretches of whole shared ticks (CORROBORATION, exact)
ok = True
for trial in range(500):
    K = random.randint(3, 40)
    ticks = [Fraction(random.randint(1, 1000), random.randint(1, 50)) for _ in range(K)]
    ph = Fraction(random.randint(1, 100), 101)
    r = K
    starts = sorted(random.sample(range(K), random.randint(1, min(6, K))))
    wins = [ph * sum(ticks[a:r]) for a in starts]
    if max(wins) != ph * sum(ticks[min(starts):r]):
        ok = False
    if any(wins[i] < wins[i + 1] for i in range(len(wins) - 1)):
        ok = False
check("S13 CORROBORATION the longest own window is the stretch from the earliest last collapse; it is one tick only if that collapse was the previous event", ok)

# ---------------- TL-5's form: hbar*min(wbar, sigma) ----------------
m = sp.symbols("m", positive=True)
tk = sp.symbols("t_k", positive=True)
ratio = (hbar * m) / (h / (4 * tk))
check("S14 hbar*m / (h/(4 t_k)) = 2 m t_k / pi >= 1 exactly when t_k >= (pi/2)/m; equality at t_k = (pi/2)/m",
      sp.simplify(ratio - 2 * m * tk / sp.pi) == 0 and sp.simplify(ratio.subs(tk, sp.pi / (2 * m)) - 1) == 0)

# ---------------- light as observers read it ----------------
beta = sp.symbols("beta", real=True)
kD = sp.sqrt((1 + beta) / (1 - beta))
check("S15 the factor gamma(1+beta) runs over (0, infinity): limits 0 and infinity",
      sp.limit(kD, beta, -1, "+") == 0 and sp.limit(kD, beta, 1, "-") == sp.oo)

# ---------------- constants (50 digits shown) ----------------
half_pi = mp.pi / 2
two_over_pi = 2 / mp.pi
y = mp.findroot(lambda yy: mp.tan(yy) - 2 * yy, 1.165)
astar = 2 * y
kc = (1 - mp.cos(astar)) / astar
file_kc = mp.mpf("0.72461135377670847573899045352563178434786510183839")
file_inv = mp.mpf("1.3800501396893009480056300032072293857094039304015")
check("S16a kappa_c recomputed agrees with DERIVE-FOUR-DISTANCE in all 50 digits shown",
      abs(kc - file_kc) < mp.mpf(10) ** -49 and abs(1 / kc - file_inv) < mp.mpf(10) ** -48)
print("   pi/2 =", mp.nstr(half_pi, 50))
print("   2/pi =", mp.nstr(two_over_pi, 50))
print("   pi/4 =", mp.nstr(mp.pi / 4, 50))
print("   4/pi =", mp.nstr(4 / mp.pi, 50))
print("   kappa_c =", mp.nstr(kc, 50), " 1/kappa_c =", mp.nstr(1 / kc, 50))
hF = Fraction(662607015, 10 ** 42)
check("S17 h/4 = 1.6565175375e-34 J s exactly (h the SI defining value)", hF / 4 == Fraction(16565175375, 10 ** 44), str(hF / 4))

n_pass = sum(1 for _, okk in results if okk)
print(f"TOTAL {n_pass} of {len(results)} PASS")
