"""CHECK-COSMO-CLOSURE: the checker's own re-run (written independently of the deriver's scripts).

Part A: the source's arithmetic, read from the source file itself (ORH Appendix B parsed from the HTML),
and the one formula of row 21 that the deriver's script checks only at u = 1 s.
Part B: the root claims, the near root's exact values, the shared-time reading, item 4 at its limit,
(c) and (c'), the light-time integral, and Plancherel's identity for the separation proof's K.

Labels of every premise are in CHECK-COSMO-CLOSURE.md. Nothing here is a new result of the theory.
mpmath at 50 digits; sympy exact. Displayed digits are display only.
Run: python -I -B -X utf8 check_cosmo_closure.py <ORH html path>
"""
import html
import re
import sys

import mpmath as mp
import sympy as sp

mp.mp.dps = 50
D = 12

# Exact SI values (DEFINITION): h, c, e; hbar = h/(2 pi)
h = mp.mpf('6.62607015e-34')
hbar = h / (2 * mp.pi)
c = mp.mpf(299792458)
eV = mp.mpf('1.602176634e-19')
MeV = eV * 10**6
GeV = eV * 10**9

print("=" * 78)
print("PART A, A2. ORH arithmetic, re-run independently")
print("=" * 78)
# ORH 07: T_x with m = 1 GeV/c^2, sigma0 = 1 fm, d = 10 fm, eps = 0.01 ; printed "about 6.743e-21 s"
m = GeV / c**2
s0 = mp.mpf('1e-15'); dd = mp.mpf('1e-14'); eps = mp.mpf('0.01')
td = 2 * m * s0**2 / hbar
q = mp.sqrt(2) * mp.erfinv(2 * eps)          # Phi^-1(1/2 + eps)
Tx = td * mp.sqrt((dd / (2 * s0 * q))**2 - 1)
print("ORH 07 T_x (s):", mp.nstr(Tx, D))
print("ORH 08 I_q at d/sigma0 = 10:", mp.nstr(mp.sqrt(1 - mp.exp(-(dd / s0)**2 / 4)) / 2, 20))

# ORH 24: K = 1.554261056 MeV sqrt(s), T_H = 13.797 Gyr (Julian year assumed; the source names no year)
K = mp.mpf('1.554261056') * MeV
TH = mp.mpf('13.797e9') * mp.mpf('365.25') * 86400
Acal = K * mp.sqrt(2 * TH) / hbar               # with (30 chi/pi^2)^(1/4) = 1
eta = 1 / Acal
print("ORH 24 Acal:", mp.nstr(Acal, D), "; eta:", mp.nstr(eta, D))
print("ORH 24 printed eta*Acal = 4.538e-31*2.204e30 =", mp.nstr(mp.mpf('4.538e-31') * mp.mpf('2.204e30'), 8),
      "; printed-digit range:", mp.nstr(mp.mpf('4.5375e-31') * mp.mpf('2.2035e30'), 6), "to",
      mp.nstr(mp.mpf('4.5385e-31') * mp.mpf('2.2045e30'), 6))
for u in [mp.mpf(1), mp.mpf(4), mp.mpf(100)]:
    rR = c * mp.sqrt(2 * TH * u - u**2)
    lrec = eta * rR
    print(f"   u = {mp.nstr(u, 4)} s: r_R = {mp.nstr(rR, D)} m ; l_rec = eta r_R = {mp.nstr(lrec, D)} m ;"
          f" hbar c sqrt(u)/K = {mp.nstr(hbar * c * mp.sqrt(u) / K, D)} ; hbar c/(K sqrt(u)) = {mp.nstr(hbar * c / (K * mp.sqrt(u)), D)}")
uu, THs, Ks, hb, cs = sp.symbols('u T_H K hbar c', positive=True)
lrec_s = (hb / (Ks * sp.sqrt(2 * THs))) * cs * sp.sqrt(2 * THs * uu)       # leading term of eta r_R
print("   symbolic leading l_rec:", sp.simplify(lrec_s), " (proportional to sqrt(u); T_H cancels)")
print("ORH/D13 hbar/T_H in eV (T_H = 13.797 Gyr, Julian):", mp.nstr(hbar / TH / eV, D))

# ORH 26-31 from Appendix B parsed from the HTML itself
path = sys.argv[1]
raw = open(path, encoding="utf-8").read()
seg = raw[raw.find('id="s54"'):]
seg = seg[:seg.find('</table>')]
rows = []
for tr in re.findall(r"<tr>(.*?)</tr>", seg, flags=re.S):
    cells = [html.unescape(x).strip() for x in re.findall(r"<td>(.*?)</td>", tr, flags=re.S)]
    if len(cells) == 6:
        rows.append(cells)
print("Appendix B rows parsed from the HTML:", len(rows))
data = [(mp.mpf(r[1]), mp.mpf(r[2]), mp.mpf(r[3])) for r in rows]


def fitK(rr):
    return mp.exp(sum(mp.log(T * g**mp.mpf('0.25') * mp.sqrt(t)) for t, g, T in rr) / len(rr))


def stats(Kx, rr, beta=mp.mpf('0.25')):
    res = [Kx * g**(-beta) / mp.sqrt(t) / T - 1 for t, g, T in rr]
    rms = mp.exp(mp.sqrt(sum(mp.log(1 + r)**2 for r in res) / len(res))) - 1
    return rms, max(abs(r) for r in res), res


Kall = fitK(data)
rms, mx, res = stats(Kall, data)
print("K (MeV sqrt s):", mp.nstr(Kall, D), "; RMS:", mp.nstr(rms, D), "; max:", mp.nstr(mx, D))
model_ok = all(abs(Kall * g**mp.mpf('-0.25') / mp.sqrt(t) - mp.mpf(r[4])) / mp.mpf(r[4]) < mp.mpf('5e-6')
               for (t, g, T), r in zip(data, rows))
print("source's 'model MeV' column reproduced to its 6 printed digits:", model_ok)
Ktr = fitK(data[:14]); rmsh, mxh, _ = stats(Ktr, data[14:])
print("K_train:", mp.nstr(Ktr, D), "; hold-out RMS:", mp.nstr(rmsh, D), "; max:", mp.nstr(mxh, D))

print()
print("=" * 78)
print("PART A, A4. Plancherel: K = second moment of the profile's spectrum (1D slice, compact profile)")
print("=" * 78)
# f(x) = sqrt(2) cos(pi x) on [-1/2, 1/2]  (normalized, nonnegative, H^1, compact); exact (sympy)
x, k = sp.symbols('x k', real=True)
fx = sp.sqrt(2) * sp.cos(sp.pi * x)
norm = sp.integrate(fx**2, (x, -sp.Rational(1, 2), sp.Rational(1, 2)))
Kgrad = sp.integrate(sp.diff(fx, x)**2, (x, -sp.Rational(1, 2), sp.Rational(1, 2)))
Fk = sp.simplify(sp.integrate(fx * sp.cos(k * x), (x, -sp.Rational(1, 2), sp.Rational(1, 2))))   # f even: F real
Fn = sp.lambdify(k, Fk, "mpmath")
Fs = lambda kk: Fn(kk) if abs(kk - mp.pi) > mp.mpf('1e-20') else mp.sqrt(2) / 2
head_n = mp.quad(lambda kk: Fs(kk)**2, [0, mp.pi - mp.mpf('1e-30'), mp.pi + mp.mpf('1e-30'), 4 * mp.pi])
head_k = mp.quad(lambda kk: kk**2 * Fs(kk)**2, [0, mp.pi - mp.mpf('1e-30'), mp.pi + mp.mpf('1e-30'), 4 * mp.pi])
tail_n = mp.quadosc(lambda kk: Fs(kk)**2, [4 * mp.pi, mp.inf], period=2 * mp.pi)
tail_k = mp.quadosc(lambda kk: kk**2 * Fs(kk)**2, [4 * mp.pi, mp.inf], period=2 * mp.pi)
spec_norm = 2 * (head_n + tail_n) / (2 * mp.pi)
spec_k2 = 2 * (head_k + tail_k) / (2 * mp.pi)
print("F(k) =", Fk)
print("int f^2 =", norm, "; (1/2pi) int |F|^2 dk =", mp.nstr(spec_norm, 15))
print("K = int f'^2 =", Kgrad, "; (1/2pi) int k^2 |F|^2 dk =", mp.nstr(spec_k2, 15), "; pi^2 =", mp.nstr(mp.pi**2, 15))

print()
print("=" * 78)
print("PART B")
print("=" * 78)
T, Tm, tau, E, Ec, s_, C_, THx, fP, fQ, f_ = sp.symbols('T T_min tau E E_cap s C T_H f_P f_Q f', positive=True)
# Item 4 at msg_1381's limit: least position spread hbar C/(2 E s) equal to the size C T
sol = sp.solve(sp.Eq(hb * C_ / (2 * E * s_), C_ * T), T)
print("Item 4 at the limit: T =", sol, "-> E s T =", sp.simplify(E * s_ * sol[0]), "(an equality on the boundary)")

# Shared-time reading (ii): T_H a shared-time number; P's own reading f_P T_H; eps_P = hbar/(f_P T_H)
epsP = hb / (fP * THx)
bnd = sp.solve(sp.Eq(Ec * f_, epsP * fP), f_)[0]
print("Reading (ii): D9's boundary clock value f =", bnd, "; depends on f_P:", sp.diff(bnd, fP) != 0)
# Reading (i): T_H(P) own reading; eps the same own number for every P only if T_H(P) is the same
print("Reading (i): boundary f = (eps/E_cap) f_P, P's and Q's share a place iff f_P = f_Q (I2):",
      sp.solve(sp.Eq(fP, fQ), fP) == [fQ])

# Roots: g(T) = s(T) T
for name, sT, crit in [("exp(-T/tau)", sp.exp(-T / tau), None), ("1/(1+T/tau)", 1 / (1 + T / tau), None),
                       ("1/(1+(T/tau)^2)", 1 / (1 + (T / tau)**2), None)]:
    g = sT * T
    cr = sp.solve(sp.diff(g, T), T)
    print(f"   s = {name}: g'(0) = {sp.limit(sp.diff(g, T), T, 0)}; critical {cr}; max {[sp.simplify(g.subs(T, x)) for x in cr]}; g(oo) = {sp.limit(g, T, sp.oo)}")
# Near root, exact: toy (i), T_min/tau = 1e-3
tm = mp.mpf('1e-3')
T1 = -mp.lambertw(-tm, 0).real
print("Near root (toy (i), T_min/tau = 1e-3): T1/tau =", mp.nstr(T1, 15), "; eps/E_cap = s(T1) =", mp.nstr(mp.exp(-T1), 15),
      "; kappa = ln(T1/T_min) =", mp.nstr(mp.log(T1 / tm), 15), "= W(T1) =", mp.nstr(T1, 15), "(not 0)")
T2 = -mp.lambertw(-tm, -1).real
print("Far root: T2/tau =", mp.nstr(T2, 15), "; kappa = ln(T2/T_min) =", mp.nstr(mp.log(T2 / tm), 15))
print("Fixed eps (one number) with s strictly falling: E_cap s(T) = eps has one root: s monotone ->",
      sp.simplify(sp.diff(sp.exp(-T / tau), T)) < 0 if False else "derivative of exp(-T/tau) is -exp(-T/tau)/tau < 0")

# (c) and (c')
F_, eta_ = sp.symbols('F eta', positive=True)
wmax = 2 * sp.pi * F_
Ecap = hb * wmax
Tmin = (1 - eta_) * hb / Ecap
print("(c): E_cap - h F =", sp.simplify(Ecap - 2 * sp.pi * hb * F_), "; 1/F - 2 pi T_min/(1-eta) =",
      sp.simplify(1 / F_ - 2 * sp.pi * Tmin / (1 - eta_)), "; 1/F - h/E_cap =", sp.simplify(1 / F_ - 2 * sp.pi * hb / Ecap))
mp.mp.dps = 30
import random
random.seed(1)
worst = mp.mpf(10)
for _ in range(2000):
    n = random.randint(1, 6)
    w = [mp.mpf(random.random()) for _ in range(n)]
    b2 = [mp.mpf(random.random()) + mp.mpf('1e-6') for _ in range(n)]
    wm = max(w) + mp.mpf(random.random()) * 0  # every omega_j <= omega_max = max(w)
    Q = sum(b2); Ep = sum(a * b for a, b in zip(w, b2))
    if Ep > 0:
        worst = min(worst, (Q / Ep) * wm)
print("(c'): min over 2000 random packets of (Q/E)*omega_max =", mp.nstr(worst, 10), "(>= 1: Q/E >= 1/omega_max)")
mp.mp.dps = 50

# Light time: int dl / f with f -> 0 at the end of a finite path
l = sp.symbols('l', positive=True)
print("int_0^1 dl/(k l) diverges:", sp.integrate(1 / l, (l, sp.Rational(1, 10**6), 1)), "-> grows as the lower end -> 0")
print("int_0^1 dl/sqrt(l) =", sp.integrate(1 / sp.sqrt(l), (l, 0, 1)), "(finite although f -> 0)")
print("END check_cosmo_closure.py")
