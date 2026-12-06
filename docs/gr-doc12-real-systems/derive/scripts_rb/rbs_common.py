# rbs_common.py -- DERIVE-RB-SLOPE (item a3 of gr-doc12-real-systems): the data and the formulas.
#
# Every datum is carried at every digit its source prints (SPEC T.2), as an exact rational.
# C is exact by the definition of the metre. Nothing here is rounded.
#
# The formulas are those of the published general statements (Document 12, 3.5 (iv'), 7.1;
# Proofs/General/RulersAll.lean): the turn per revolution
#   Theta = 2 int_0^pi [1/(Y(u) sqrt(Pi(u))) - 1] dchi,  u = (a+p)/2 - ((p-a)/2) cos chi,
#   Pi = 1 - (a+p) E[a,p,u]/E[a,p],  E = exp(2 int_a^u dt/Y)   (orbitTurn, orbitPi, orbitE),
# and R_M (remainderRM) with its quantities rmYm ... rmPilo, word for word.

from fractions import Fraction as F
import mpmath as mp
from mpmath import iv

# ---- the data, as printed ----
GM = F(1327124400418) * 10**8        # V4: 1.327 124 400 418 x 10^20 m^3 s^-2 [TDB]
dGM = F(10**8)                       # V4: its printed uncertainty, 1.0 x 10^8 m^3 s^-2
C = F(299792458)                     # m/s, exact (SI definition of the metre)
AU = F(149597870700)                 # V5: m, exact
A_AU = F(38709927, 10**8)            # V9: a = 0.38709927 au (no uncertainty printed)
E = F(20563593, 10**8)               # V9: e = 0.20563593 (no uncertainty printed)
RS = F(695658000)                    # V3: photospheric radius 695 658 km, in m
dRS = F(140000)                      # V3: +- 140 km
BF = F(16, 10)                       # V12: b_min = 1.6 R_S (Figure 1)
PER = F(87969, 1000)                 # V10: sidereal period 87.969 d (five digits)
CENT = F(36525)                      # Julian century, days (DEFINITION)
MERC = F(429799, 10**4)              # V11: 42.9799 arcsec per century (GE row)
sM = F(15, 10**4)                    # V11: 0.0015 arcsec, root-sum-square of Table 3
sGE = F(9, 10**4)                    # V11: the GE row's own 0.0009 arcsec
GCAS = 1 + F(21, 10**6)              # V12: gamma = 1 + 2.1e-5
sC = F(23, 10**6)                    # V12: 2.3e-5

# ---- exact derived values (nominal) ----
m = GM / C**2                        # G M / C^2, m
A = A_AU * AU                        # m
up = m / (A * (1 - E))               # u at the perihelion (P12: a(1-e) read as area radius)
ua = m / (A * (1 + E))               # u at the aphelion
us = m / (BF * RS)                   # u* at b_min = 1.6 R_S
uR = m / RS                          # u at the photosphere
REV = CENT / PER                     # revolutions per Julian century (exact rational)


def fmt(x, n=25):
    """Display only: an exact rational or an mpf shown at n significant digits."""
    if isinstance(x, F):
        with mp.workdps(n + 30):
            return mp.nstr(mp.mpf(x.numerator) / x.denominator, n)
    return mp.nstr(x, n)


def mpF(x):
    return mp.mpf(x.numerator) / mp.mpf(x.denominator)


def ivF(x):
    return iv.mpf(x.numerator) / iv.mpf(x.denominator)


def ivRange(lo, hi):
    """An interval holding every rational between lo and hi (outward)."""
    a = ivF(lo)
    b = ivF(hi)
    return iv.mpf([a.a, b.b])


# ---- band edges (exact rationals) ----
def band(K, u):
    """gamma_b: the class condition 1 - g u - K u^2 > u fails from here (Lean's |g|u + Ku^2 + u < 1);
    gamma_c: from here no k with |k| <= K at u gives Y(u) > u;
    gamma_e: from here no k with |k| <= K at u gives Y(u) > 0."""
    gb = (1 - u - K * u * u) / u
    gc = (1 - u + K * u * u) / u
    ge = (1 + K * u * u) / u
    return gb, gc, ge


# ---- the family member's turn by the midpoint sum (an evaluation; it carries no result) ----
def family_E(g, a, u):
    if g == 0:
        return mp.exp(2 * (u - a))
    return mp.exp(-2 / g * mp.log((1 - g * u) / (1 - g * a)))


def family_turn(g, a, p, N):
    """2 int_0^pi [1/(Y0 sqrt(Pi0)) - 1] dchi by the midpoint sum with N nodes (periodic,
    analytic integrand). Radians per revolution."""
    g = mp.mpf(g); a = mp.mpf(a); p = mp.mpf(p)
    Ep = family_E(g, a, p)
    d1ap = (Ep - 1) / (p - a)
    s = mp.mpf(0)
    for j in range(N):
        chi = (j + mp.mpf(1) / 2) * mp.pi / N
        u = (a + p) / 2 - (p - a) / 2 * mp.cos(chi)
        Eu = family_E(g, a, u)
        d2 = ((Ep - Eu) / (p - u) - (Eu - 1) / (u - a)) / (p - a)
        Pi = 1 - (a + p) * d2 / d1ap
        s += 1 / ((1 - g * u) * mp.sqrt(Pi)) - 1
    return 2 * s * mp.pi / N


def family_pi_min(g, a, p, N):
    """The least of Pi0 over the nodes (an evaluation; it carries no result)."""
    g = mp.mpf(g); a = mp.mpf(a); p = mp.mpf(p)
    Ep = family_E(g, a, p)
    d1ap = (Ep - 1) / (p - a)
    best = None
    for j in range(N):
        chi = (j + mp.mpf(1) / 2) * mp.pi / N
        u = (a + p) / 2 - (p - a) / 2 * mp.cos(chi)
        Eu = family_E(g, a, u)
        d2 = ((Ep - Eu) / (p - u) - (Eu - 1) / (u - a)) / (p - a)
        Pi = 1 - (a + p) * d2 / d1ap
        best = Pi if best is None or Pi < best else best
    return best


# ---- R_M and its four conditions, word for word as Proofs/General/RulersAll.lean defines them ----
def rm_parts(ctx, g, K, a, p):
    """Works in mp (points) and in iv (intervals). Returns the quantities of R_M.
    For g >= 0 and a < p: y0m = 1 - g p and ym = 1 - g p - K p^2 (the smaller end), which is how
    they are evaluated here (the minimum is at p: g p >= g a and K p^2 >= K a^2)."""
    y0m = 1 - g * p
    ym = 1 - g * p - K * p * p
    if ctx is iv:
        lr = iv.log((1 - g * p) / (1 - g * a))
        E0p = iv.exp(-2 / g * lr)
    else:
        E0p = family_E(g, a, p)
    ell = K * (p ** 3 - a ** 3) / (3 * ym * y0m)
    ex = ctx.exp(2 * ell)
    Dbar = 2 * E0p * ex * K * p * p / (ym * y0m) + 2 * E0p * (ex - 1) / y0m
    E1 = (E0p - 1) / (p - a)
    E2 = (2 + g) * E0p / (1 - g * p) ** 2
    eta = 2 * Dbar / ((p - a) * (E1 - Dbar)) + E2 * Dbar / ((E1 - Dbar) * E1)
    dPi = (a + p) * eta
    Pi0lo = 1 - (a + p) * E2 / E1
    Pilo = Pi0lo - dPi
    return dict(y0m=y0m, ym=ym, E0p=E0p, ell=ell, Dbar=Dbar, E1=E1, E2=E2, eta=eta, dPi=dPi,
                Pi0lo=Pi0lo, Pilo=Pilo)


def rm_value(ctx, q, K, p):
    sPl = ctx.sqrt(q['Pilo'])
    sP0 = ctx.sqrt(q['Pi0lo'])
    return 2 * ctx.pi * (K * p * p / (q['ym'] * q['y0m'] * sPl)
                         + q['dPi'] / (q['y0m'] * sPl * sP0 * (sPl + sP0)))
