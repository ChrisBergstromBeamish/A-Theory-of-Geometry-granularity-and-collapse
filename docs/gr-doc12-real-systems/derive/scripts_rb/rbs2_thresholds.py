# rbs2_thresholds.py -- DERIVE-RB-SLOPE, section 5.4: the thresholds of 3.5 (iv'), recomputed
# at full precision, so that one value can be named for each (SPEC a12).
#
# Run: python -I -B -X utf8 rbs2_thresholds.py > rbs2_thresholds_output.txt
#
# The threshold of a level L is the largest K at which the least, over every slope, of the larger of
# Mercury's bound and Cassini's bound is at least L. Mercury's bound falls and Cassini's rises with
# the slope across the crossing (CHECK-RALL C-3; REV-16 MC2), so the threshold is the K at which
# Mercury's bound equals L at the slope where Cassini's bound equals L:
#   R-a:  Cassini's bound (g - 1.000021)/2.3e-5 = L at g_L = 1.000021 + L*2.3e-5 (exact, free of K);
#   R-b:  Cassini's bound (min(1+g, q_-(u*)) - 1 - Dvar(u*) - 1.000021)/2.3e-5 = L at
#         1 + g_L = max(T, (T(1 + K u*^2) + K u*)/(1 + T u*)), T = 1.000021 + L*2.3e-5 + 1 + Dvar(u*);
#   then  42.9799 - L*0.0015 = Theta0(g_L) + R_M(K, g_L), both per Julian century,
# solved for K by bisection to a bracket of relative width below 1e-45. Theta0 is the family
# member's turn by the midpoint sum (periodic, analytic integrand; N and 2N nodes compared).

import sys
from fractions import Fraction as F
import mpmath as mp
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from rbs_common import *

mp.mp.dps = 90
NQ = 96

a_ = mpF(ua); p_ = mpF(up)
REVm = mpF(REV)


def century(theta):
    return theta * REVm * 648000 / mp.pi


def dvar(u):
    s = mp.sqrt(1 - 2 * u)
    return (s / (1 - 3 * u) - 1) / (u * s) - 2


def gL_ra(L):
    return mpF(GCAS) + L * mpF(sC)


def gL_rb(L, K, u):
    T = mpF(GCAS) + L * mpF(sC) + 1 + dvar(u)
    s = max(T, (T * (1 + K * u * u) + K * u) / (1 + T * u))
    return s - 1


def mercury_gap(K, g, N=NQ):
    """42.9799 - Theta0(g) - R_M(K, g), per century (arcsec)."""
    th = century(family_turn(g, a_, p_, N))
    q = rm_parts(mp, mp.mpf(g), mp.mpf(K), a_, p_)
    assert q['ym'] > 0 and q['y0m'] > 0 and q['E1'] > q['Dbar'] and q['Pilo'] > 0
    rm = century(rm_value(mp, q, mp.mpf(K), p_))
    return mpF(MERC) - th - rm


def solve(L, reading, u=None, Klo=mp.mpf(1), Khi=mp.mpf(10) ** 8):
    target = L * mpF(sM)
    def f(K):
        g = gL_ra(L) if reading == 'a' else gL_rb(L, K, u)
        return mercury_gap(K, g) - target
    flo, fhi = f(Klo), f(Khi)
    assert flo > 0 and fhi < 0, (flo, fhi)
    for _ in range(400):
        Km = mp.sqrt(Klo * Khi)
        fm = f(Km)
        if fm >= 0:
            Klo = Km
        else:
            Khi = Km
        if (Khi - Klo) / Klo < mp.mpf(10) ** -48:
            break
    g = gL_ra(L) if reading == 'a' else gL_rb(L, Klo, u)
    return Klo, Khi, g


def main():
    print("DERIVE-RB-SLOPE, rbs2_thresholds.py: the thresholds of 3.5 (iv'), full precision")
    print(f"mpmath {mp.__version__}; dps = {mp.mp.dps}; midpoint nodes N = {NQ}, checked against 2N")
    # the quadrature, checked
    for g in (mp.mpf('1.082614'), mp.mpf('1.31')):
        t1 = family_turn(g, a_, p_, NQ)
        t2 = family_turn(g, a_, p_, 2 * NQ)
        print(f"  family turn at g = {g}: N against 2N differ by {mp.nstr(abs(t1 - t2), 3)} rad")
    print()
    stored = {
        ('a', 3591): "227.779206780845 (rall4), 227.77920680673 (CHECK-RALL), 227.779206806848 (REV-16)",
        ('a', 5): "2200150.49648127 (rall4), 2200150.49648128 (CHECK-RALL, REV-16)",
        ('a', 3): "2201377.44722929 (rall4), 2201377.44722931 (CHECK-RALL)",
        ('b16', 3591): "20.474659761776 (CHECK-RALL), 20.4746597617854 (REV-16)",
        ('b16', 5): "225186.791093158 (CHECK-RALL, REV-16)",
        ('b16', 3): "225312.371863163 (CHECK-RALL)",
        ('bR', 3591): "12.2003039695929 (rall4), 12.2003039704031 (CHECK-RALL), 12.200303970407 (REV-16)",
        ('bR', 5): "146358.085715591 (rall4), 146358.085715592 (CHECK-RALL, REV-16)",
        ('bR', 3): "146439.706401894 (rall4), 146439.706401895 (CHECK-RALL)",
    }
    for key, lab, reading, u in ((('a',), "R-a (Cassini read as the light time's coefficient)", 'a', None),
                                 (('b16',), "R-b at b_min = 1.6 R_S", 'b', mpF(us)),
                                 (('bR',), "R-b at the photosphere", 'b', mpF(uR))):
        print(lab)
        for L in (3591, 5, 3):
            Klo, Khi, g = solve(L, reading, u)
            # check: the gap at the threshold with 2N nodes
            gap2 = mercury_gap(Klo, g, 2 * NQ) - L * mpF(sM)
            print(f"  level {L}: K threshold = {mp.nstr(Klo, 40)}")
            print(f"           bracket width {mp.nstr(Khi - Klo, 3)}; slope at the crossing "
                  f"{mp.nstr(g, 30)}; gap with 2N nodes at the lower end {mp.nstr(gap2, 3)} arcsec")
            print(f"           stored: {stored[(key[0], L)]}")
        print()
    print("done")


if __name__ == "__main__":
    main()
