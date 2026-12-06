"""COSMO-CLOSURE part A: re-run of the SOURCE'S OWN arithmetic (adds no physics).

Source: "The Observable Record Horizon - Record Cosmology Derivation" (ChatGPT, revised 10 August 2026),
file observable_record_horizon_complete_derivation_v2.html, SHA-256 1fdb8360...a1ba1af, in
HOME\\projects\\geometric-reconstruction\\inputs\\2026-10-16_cosmology_notes\\ (called ORH below),
and the 16 to 17 October 2026 steps (management's calc file; ChatGPT's Prompt 13r2 ball report).

Every check below either verifies an identity the source states (sympy) or recomputes a number the
source prints, from the inputs the source names. Where the source does not name an input, the script
says which value it tries and prints both. Nothing here is load bearing.

Run: python -I -B -X utf8 source_checks.py
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 50

# Exact SI constants (CODATA 2022, Rev. Mod. Phys. 97, 025002, Table XXXII: "Exact")
h = mp.mpf('6.62607015e-34')          # J s, exact
hbar = h / (2 * mp.pi)                 # J s, exact by definition (computed to 50 digits)
c = mp.mpf(299792458)                  # m/s, exact
eV = mp.mpf('1.602176634e-19')         # J, exact (elementary charge times 1 V)
MeV = eV * 10**6
GeV = eV * 10**9

def show(label, x, digits=12):
    print(f"{label}: {mp.nstr(x, digits)}")

print("=" * 78)
print("A. ORH sections 06 to 08: the wavepacket spreading toy and the shadow test")
print("=" * 78)
# ORH 06: sigma(tau) = sigma0 sqrt(1+(tau/t_d)^2), t_d = 2 m sigma0^2 / hbar
# ORH 07: T_x = t_d sqrt((d/(2 sigma0 Phi^-1(1/2+eps)))^2 - 1), inputs m = 1 GeV/c^2,
#         sigma0 = 1 fm, d = 10 fm, eps = 0.01 ; printed result "about 6.743e-21 s"
m = GeV / c**2
sigma0 = mp.mpf('1e-15')
d = mp.mpf('10e-15')
eps = mp.mpf('0.01')
t_d = 2 * m * sigma0**2 / hbar
phi_inv = mp.sqrt(2) * mp.erfinv(2 * (mp.mpf('0.5') + eps) - 1)   # standard normal quantile
T_x = t_d * mp.sqrt((d / (2 * sigma0 * phi_inv))**2 - 1)
show("t_d (s)", t_d)
show("Phi^-1(0.51)", phi_inv)
show("T_x (s)   [ORH prints 'about 6.743e-21 s']", T_x)
# ORH 08: I_q = (1/2) sqrt(1 - exp(-d^2/(4 sigma0^2))), d/sigma0 = 10 ; printed "essentially 1/2"
I_q = mp.sqrt(1 - mp.exp(-(d / sigma0)**2 / 4)) / 2
show("I_q at d/sigma0 = 10   [ORH: 'essentially 1/2']", I_q, 20)

print()
print("=" * 78)
print("B. ORH sections 10 to 13, 18 to 20, 53: identities (sympy, exact)")
print("=" * 78)
cs, TH, u, L, eta, chi, g, hb, alpha = sp.symbols('c T_H u L eta chi g hbar alpha', positive=True)
rR = cs * sp.sqrt(2 * TH * u - u**2)
# 11: from D^2 = r_R^2 + (cL)^2, D = c T_H, u = T_H - L
print("11  r_R^2 - (c^2 T_H^2 - c^2 L^2) at L = T_H - u :",
      sp.simplify(rR**2 - (cs**2 * TH**2 - cs**2 * (TH - u)**2)))
# 12: derivative and the threshold dr/du > c
drdu = sp.simplify(sp.diff(rR, u))
print("12  dr_R/du =", drdu, " ; minus source form:",
      sp.simplify(drdu - cs * (TH - u) / sp.sqrt(2 * TH * u - u**2)))
x = sp.symbols('x', positive=True)
sol = sp.solve(sp.Eq((1 - x)**2, 2 * x - x**2), x)
print("12  dr_R/du = c where u/T_H =", sol, " -> root in [0,1]:", [sp.nsimplify(s) for s in sol if s.is_real and 0 < s < 1])
# 13: area
A_R = 4 * sp.pi * rR**2
print("13  A_R - 4 pi c^2 (2 T_H u - u^2) =", sp.simplify(A_R - 4 * sp.pi * cs**2 * (2 * TH * u - u**2)),
      "; leading term:", sp.series(A_R, u, 0, 2).removeO())
# 53: H_R = d ln r_R / du
H_R = sp.simplify(sp.diff(sp.log(rR), u))
print("53  H_R - (T_H-u)/(u(2T_H-u)) =", sp.simplify(H_R - (TH - u) / (u * (2 * TH - u))))
ser = sp.series(sp.sqrt(1 - u / (2 * TH)), u, 0, 3).removeO()
print("53  series factor of r_R / (c sqrt(2 T_H u)) :", sp.expand(ser))
# 18-19: equate chi hbar c / l^4 = (pi^2/30) g (kT)^4/(hbar^3 c^3), l = eta r_R
X4 = sp.symbols('X4', positive=True)   # X4 stands for (k_B T_obs)^4; the positive fourth root is taken
lrec = eta * rR
sol_X4 = sp.solve(sp.Eq(chi * hb * cs / lrec**4, sp.pi**2 / 30 * g * X4 / (hb**3 * cs**3)), X4)
kT_exact = sp.powdenest(sol_X4[0]**sp.Rational(1, 4), force=True)
Acal = (30 * chi / sp.pi**2)**sp.Rational(1, 4) / eta
diff18 = kT_exact - Acal * g**sp.Rational(-1, 4) * hb / sp.sqrt(2 * TH * u - u**2)
q = sp.symbols('q', positive=True)        # q = 2 T_H - u > 0 on 0 < u < 2 T_H; T_H = (q + u)/2
print("18  kT_obs - Acal g^-1/4 hbar / sqrt(2T_H u - u^2), for every u with 0 < u < 2T_H :",
      sp.simplify(diff18.subs(TH, (q + u) / 2)))
K = Acal * hb / sp.sqrt(2 * TH)
print("19  leading form: kT_obs / (K g^-1/4 u^-1/2) as u -> 0 :",
      sp.limit(sp.simplify(kT_exact / (K * g**sp.Rational(-1, 4) * u**sp.Rational(-1, 2))), u, 0))
# 20: J = E^2 u held fixed -> E proportional to u^-1/2
E, Js = sp.symbols('E J_star', positive=True)
print("20  E from E^2 u = J* :", sp.solve(sp.Eq(E**2 * u, Js), E))

print()
print("=" * 78)
print("C. ORH section 24: the printed normalization numbers")
print("=" * 78)
# Inputs the source names: K = 1.554261056 MeV sqrt(s) (section 26), T_H = 13.797 Gyr ("illustratively").
# Not named by the source: the length of a year, and chi. Both years are tried; chi is taken so that
# (30 chi / pi^2)^(1/4) = 1, i.e. chi = pi^2/30, which is what the printed eta = 1/Acal requires.
Kval = mp.mpf('1.554261056') * MeV          # J sqrt(s)
for yr_name, yr_days in [("Julian year 365.25 d", mp.mpf('365.25')), ("tropical-type year 365.2422 d", mp.mpf('365.2422'))]:
    yr = yr_days * 86400
    T_H = mp.mpf('13.797e9') * yr
    Acal_v = Kval * mp.sqrt(2 * T_H) / hbar
    eta_v = 1 / Acal_v
    r1 = c * mp.sqrt(2 * T_H * 1 - 1)
    l1 = eta_v * r1
    print(f"[{yr_name}]  T_H = {mp.nstr(T_H, 12)} s")
    show("   Acal            [ORH: 2.204e+30]", Acal_v)
    show("   eta = 1/Acal    [ORH: 4.538e-31]", eta_v)
    show("   r_R(u = 1 s) m  [ORH: 2.798e+17]", r1)
    show("   l_rec(u = 1 s) m [ORH: 1.270e-13]", l1)
show("hbar c / (K sqrt(1 s)) in m (T_H cancels)", hbar * c / Kval)

print()
print("=" * 78)
print("D. ORH sections 26 to 31: the one-constant fix on Appendix B's 29 printed rows")
print("=" * 78)
rows = [  # (time s, g*e, benchmark MeV) as printed in ORH Appendix B (3 significant digits in time)
    ('2.32e-15', '106.75', '1e7'), ('9.29e-15', '106.75', '5e6'), ('5.81e-14', '106.74', '2e6'),
    ('2.32e-13', '106.72', '1e6'), ('9.3e-13', '106.61', '500000'), ('5.83e-12', '105.90', '200000'),
    ('2.36e-11', '103.53', '100000'), ('9.73e-11', '97.40', '50000'), ('6.4e-10', '88.45', '20000'),
    ('2.58e-09', '86.22', '10000'), ('1.04e-08', '85.60', '5000'), ('6.61e-08', '82.50', '2000'),
    ('2.75e-07', '76.34', '1000'), ('1.15e-06', '69.26', '500'), ('2.51e-05', '23.77', '140'),
    ('3.04e-05', '21.76', '130'), ('5.66e-05', '18.00', '100'), ('0.000251', '14.63', '50'),
    ('0.00178', '11.33', '20'), ('0.00732', '10.76', '10'), ('0.0293', '10.74', '5'),
    ('0.18', '10.71', '2'), ('0.74', '10.60', '1'), ('3.11', '10.16', '0.5'), ('23.9', '7.66', '0.2'),
    ('122', '4.46', '0.1'), ('524', '3.39', '0.05'), ('3270', '3.36', '0.02'), ('1.31e+04', '3.36', '0.01')]
rows = [(mp.mpf(t), mp.mpf(gg), mp.mpf(T)) for t, gg, T in rows]
def fixK(rr):
    return mp.exp(sum(mp.log(T * gg**mp.mpf('0.25') * mp.sqrt(t)) for t, gg, T in rr) / len(rr))
def resid(Kx, rr, beta=mp.mpf('0.25')):
    res = [Kx * gg**(-beta) / mp.sqrt(t) / T - 1 for t, gg, T in rr]
    logs = [mp.log(1 + r) for r in res]
    rms = mp.exp(mp.sqrt(sum(l**2 for l in logs) / len(logs))) - 1
    return rms, max(abs(r) for r in res)
K_all = fixK(rows)
rms, mx = resid(K_all, rows)
show("K from 29 printed rows (MeV sqrt s)  [ORH: 1.554261056]", K_all)
show("RMS multiplicative, exp(RMS log)-1   [ORH: 1.13%]", rms)
show("max absolute residual                [ORH: 4.45%]", mx)
# free beta: ln T = ln K_b - beta ln g - (1/2) ln t  (least squares in ln g)
ys = [mp.log(T * mp.sqrt(t)) for t, gg, T in rows]
xs = [mp.log(gg) for t, gg, T in rows]
n = len(rows); xm = sum(xs) / n; ym = sum(ys) / n
beta = -sum((xi - xm) * (yi - ym) for xi, yi in zip(xs, ys)) / sum((xi - xm)**2 for xi in xs)
Kb = mp.exp(ym + beta * xm)
show("free beta                            [ORH: 0.253116]", beta)
show("K_beta (MeV sqrt s)                  [ORH: 1.570518]", Kb)
K0 = mp.exp(sum(mp.log(T * mp.sqrt(t)) for t, gg, T in rows) / n)
res0 = [K0 / mp.sqrt(t) / T - 1 for t, gg, T in rows]
rms0 = mp.exp(mp.sqrt(sum(mp.log(1 + r)**2 for r in res0) / n)) - 1
show("K_0 without g (MeV sqrt s)           [ORH: 0.674515]", K0)
show("RMS without g                        [ORH: about 37.4%]", rms0)
show("max without g                        [ORH: about 41.1%]", max(abs(r) for r in res0))
Ktr = fixK(rows[:14])
rms_h, mx_h = resid(Ktr, rows[14:])
show("K_train, first 14 rows               [ORH: 1.549249374]", Ktr)
show("hold-out RMS, last 15 rows           [ORH: 1.64%]", rms_h)
show("hold-out max                         [ORH: 4.76%]", mx_h)

print()
print("=" * 78)
print("E. 16 to 17 October 2026: management's calc and ChatGPT's Prompt 13r2 ball report")
print("=" * 78)
# management (calc_2026-10-16): the circle r_R meets r = c (T_H - u) at u* = T_H (1 - 1/sqrt 2),
# where dr_R/du = c ; and r_R^2 - (c u)^2 = 2 c^2 u (T_H - u)
us = TH * (1 - 1 / sp.sqrt(2))
print("E1 r_R(u*) - c (T_H - u*) =", sp.simplify(rR.subs(u, us) - cs * (TH - us)),
      "; dr_R/du at u* minus c =", sp.simplify(drdu.subs(u, us) - cs))
print("E2 r_R^2 - (c u)^2 - 2 c^2 u (T_H - u) =", sp.simplify(rR**2 - (cs * u)**2 - 2 * cs**2 * u * (TH - u)))
# ChatGPT P2-1: E_rec = alpha hbar c/(eta r_R) = E  ->  L_max = sqrt(T_H^2 - b^2), b = alpha hbar/(eta E)
Ls = sp.symbols('L', positive=True)
b = alpha * hb / (eta * E)
r_of_L = cs * sp.sqrt(TH**2 - Ls**2)
solL = sp.solve(sp.Eq(alpha * hb * cs / (eta * r_of_L), E), Ls)
print("E3 L_max from E_rec = E :", [sp.simplify(s) for s in solL], " ; source: sqrt(T_H^2 - b^2), b =", b)
# ChatGPT P2-1 thermal proxy: Theta = K g^-1/4 sqrt(2T_H)/sqrt(2T_H u - u^2) -> u_Theta
Th = sp.symbols('Theta', positive=True)
Kk = sp.symbols('K', positive=True)
solu = sp.solve(sp.Eq(Kk * g**sp.Rational(-1, 4) * sp.sqrt(2 * TH) / sp.sqrt(2 * TH * u - u**2), Th), u)
print("E4 u_Theta roots:", [sp.simplify(s) for s in solu])
# General check of the source's u_Theta = T_H - R, R = sqrt(T_H^2 - X), X = 2 T_H K^2/(sqrt(g) Theta^2):
# 2 T_H u - u^2 = T_H^2 - R^2 identically, so with R^2 = T_H^2 - X it equals X, which is the defining
# equation Theta = K g^-1/4 sqrt(2 T_H)/sqrt(2 T_H u - u^2) solved for 2 T_H u - u^2.
Rr, Xx = sp.symbols('R X', positive=True)
uu = TH - Rr
print("E4 (2T_H u - u^2) - (T_H^2 - R^2) at u = T_H - R :", sp.expand(2 * TH * uu - uu**2 - (TH**2 - Rr**2)))
print("E4 defining equation solved for 2T_H u - u^2 :",
      sp.solve(sp.Eq(Kk * g**sp.Rational(-1, 4) * sp.sqrt(2 * TH) / sp.sqrt(Xx), Th), Xx),
      " ; source's X = 2 T_H K^2/(sqrt(g) Theta^2)")
# W-0051 / D13: hbar / T_H in eV, T_H = 13.797 Gyr (management's input; Julian year)
T_H_jul = mp.mpf('13.797e9') * mp.mpf('365.25') * 86400
show("E5 hbar/T_H in eV (T_H = 13.797 Gyr, Julian)  [D13: 1.5e-33; W-0051: 'about 10^-33']", hbar / T_H_jul / eV)
show("E5 c T_H in m", c * T_H_jul)
print("\nEND source_checks.py")
