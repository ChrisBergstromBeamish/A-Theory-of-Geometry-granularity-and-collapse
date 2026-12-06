# rbs3_ra_domain.py -- DERIVE-RB-SLOPE, section 4.4: R-a's domain (|k| <= K across Mercury's orbit
# only), where slopes up to (1 + K u_p^2)/u_p still hold rulers that are positive across the orbit.
# Under R-a, R1 carries every slope (published Lean); this script says how far Mercury's orbit ALONE
# carries it there as well, by R2 (iii) and the bound pi g (a + p).
#
# Run: python -I -B -X utf8 rbs3_ra_domain.py > rbs3_ra_domain_output.txt
#
# Result-carrying: interval arithmetic (outward rounding) over every slope of each verified range.
# Not result-carrying (EVALUATION): the bisection that locates where the four conditions of R2 (iii)
# stop holding, and the least of the family member's Pi0 over the nodes.

import sys
from fractions import Fraction as F
import mpmath as mp
from mpmath import iv
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from rbs_common import *

mp.mp.dps = 60
iv.dps = 60
a_ = mpF(ua); p_ = mpF(up)


def M(x):
    return mpF(x) if isinstance(x, F) else mp.mpf(x)


def conds(g, K):
    q = rm_parts(mp, M(g), M(K), a_, p_)
    return q['ym'] > 0 and q['y0m'] > 0 and q['E1'] > q['Dbar'] and q['Pilo'] > 0


def edge(K):
    lo, hi = mp.mpf(753780), (1 - M(K) * p_ * p_) / p_
    assert conds(lo, K) and not conds(hi * (1 - mp.mpf(10) ** -12), K)
    for _ in range(200):
        mid = (lo + hi) / 2
        if conds(mid, K):
            lo = mid
        else:
            hi = mid
    return lo


def verify(g_lo, g_hi, K, nsub):
    """interval check over [g_lo, g_hi] split geometrically; returns the least of Mercury's miss
    (bound pi g (a+p) - R_M), or None if a condition fails somewhere."""
    Ki = iv.mpf([0, ivF(K).b])
    a_i = ivF(ua); p_i = ivF(up); rev_i = ivF(REV)
    r = (F(g_hi) / F(g_lo))
    least = None
    for j in range(nsub):
        lo = M(g_lo) * (mp.mpf(r.numerator) / r.denominator) ** (mp.mpf(j) / nsub)
        hi = M(g_lo) * (mp.mpf(r.numerator) / r.denominator) ** (mp.mpf(j + 1) / nsub)
        G = iv.mpf([lo, hi])
        q = rm_parts(iv, G, Ki, a_i, p_i)
        if not (q['ym'].a > 0 and q['y0m'].a > 0 and (q['E1'] - q['Dbar']).a > 0 and q['Pilo'].a > 0):
            return None, j
        RM = rm_value(iv, q, Ki, p_i)
        th = (iv.pi * G * (a_i + p_i) - RM) * rev_i * 648000 / iv.pi
        miss = (th - ivF(MERC)) / ivF(sM)
        if least is None or mp.mpf(miss._mpi_[0]) < least:
            least = mp.mpf(miss._mpi_[0])
    return least, nsub


def main():
    print("DERIVE-RB-SLOPE, rbs3_ra_domain.py: R-a's domain, Mercury alone")
    print(f"mpmath {mp.__version__}; dps = {mp.mp.dps}")
    for lab, K in (("227 (displayed)", F(227)), ("227.779206806848688 (threshold)", F('227.779206806848688')),
                   ("2.20e6 (displayed)", F(2200000)), ("2200150.49648128 (threshold)", F('2200150.49648128'))):
        gM = edge(K)
        print(f"K = {lab}:")
        print(f"  EVALUATION: the four conditions of R2 (iii) hold up to about g = {mp.nstr(gM, 15)} "
              f"(bisection), that is (1 - g u_p) = {mp.nstr(1 - gM * p_, 10)}")
        # verified range: from 753780 to 0.99 of that edge, rounded down to a whole number
        top = F(int(mp.floor(gM * mp.mpf('0.99'))))
        least, n = verify(F(753780), top, K, 2000)
        if least is None:
            print(f"  interval check failed at sub-interval {n}")
        else:
            print(f"  RESULT (interval arithmetic, 2000 sub-intervals): for every slope from 753780 to "
                  f"{top} the four conditions hold and Mercury's miss is at least "
                  f"{mp.nstr(least, 15)} standard uncertainties")
    print()
    print("EVALUATION: the least of the family member's Pi0 over 256 nodes (its orbit with Mercury's "
          "turning points exists only where Pi0 > 0 on (u_a, u_p))")
    for g in (mp.mpf('2e6'), mp.mpf('5e6'), mp.mpf('1e7'), mp.mpf('2e7'), mp.mpf('3e7'),
              mp.mpf('3.1e7'), mp.mpf('3.11e7'), mp.mpf('3.115e7')):
        print(f"  g = {mp.nstr(g, 6)}: 1 - g u_p = {mp.nstr(1 - g * p_, 8)}, least Pi0 = "
              f"{mp.nstr(family_pi_min(g, a_, p_, 256), 10)}")
    lo, hi = mp.mpf('1e7'), mp.mpf('2e7')
    if family_pi_min(lo, a_, p_, 256) > 0 and family_pi_min(hi, a_, p_, 256) < 0:
        for _ in range(120):
            mid = (lo + hi) / 2
            if family_pi_min(mid, a_, p_, 256) > 0:
                lo = mid
            else:
                hi = mid
        print(f"  the least Pi0 over the nodes changes sign near g = {mp.nstr(lo, 15)} "
              f"(1 - g u_p = {mp.nstr(1 - lo * p_, 10)})")
    print("done")


if __name__ == "__main__":
    main()
