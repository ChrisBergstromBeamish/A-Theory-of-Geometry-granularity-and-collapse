# rbs1_band.py -- DERIVE-RB-SLOPE, section 4: the slopes at and above the class limit of R-b.
#
# Run: python -I -B -X utf8 rbs1_band.py > rbs1_band_output.txt
#
# What carries a result here: exact rational arithmetic (the band edges, Cassini under R-a) and
# mpmath interval arithmetic with outward rounding (the four conditions of R2 (iii), R_M, and the
# lower bound of Mercury's turn over every slope of each band). What carries none: the family's
# turn by the midpoint sum at the band's ends, shown so that the reader sees how far above the
# bound the turn itself lies (labelled EVALUATION).

import sys
from fractions import Fraction as F
import mpmath as mp
from mpmath import iv
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from rbs_common import *

mp.mp.dps = 80
iv.dps = 80

ARCSEC = F(648000)   # arcseconds per pi radians: 648000/pi per radian


def LO(x):
    """the lower end of an interval, as an mpf (display and comparison)"""
    return mp.mpf(x._mpi_[0])


def HI(x):
    return mp.mpf(x._mpi_[1])


def century_iv(theta_iv, rev_iv):
    """radians per revolution -> arcseconds per Julian century (interval)."""
    return theta_iv * rev_iv * ivF(ARCSEC) / iv.pi


def mercury_band_bound(g_lo, g_hi, K_hi, m_int, A_int, E_int, rev_int, nsub, label):
    """Interval bound, over every slope g in [g_lo, g_hi], every K in [0, K_hi] and every datum in
    the given intervals, of: the four conditions of R2 (iii); R_M; the family's turn from below,
    by (a) pi g (a + p) and (b) 2 pi (1/sqrt((1 - g a)(1 - g p)) - 1); Mercury's miss from below."""
    Ki = iv.mpf([0, ivF(K_hi).b])
    # a, p, a + p, p - a from their own formulas (no loss of correlation)
    a_i = m_int / (A_int * (1 + E_int))
    p_i = m_int / (A_int * (1 - E_int))
    worst = None
    cond_ok = True
    edges = [g_lo + (g_hi - g_lo) * F(j, nsub) for j in range(nsub + 1)]
    for j in range(nsub):
        G = ivRange(edges[j], edges[j + 1])
        q = rm_parts(iv, G, Ki, a_i, p_i)
        ok = (q['ym'].a > 0 and q['y0m'].a > 0 and (q['E1'] - q['Dbar']).a > 0
              and q['Pilo'].a > 0 and q['Pi0lo'].b <= 1)
        cond_ok = cond_ok and ok
        RM = rm_value(iv, q, Ki, p_i)
        th_lin = iv.pi * G * (a_i + p_i)
        th_cf = 2 * iv.pi * (1 / iv.sqrt((1 - G * a_i) * (1 - G * p_i)) - 1)
        lb_lin = century_iv(th_lin - RM, rev_int)
        lb_cf = century_iv(th_cf - RM, rev_int)
        miss_lin = (lb_lin - ivF(MERC)) / ivF(sM)
        miss_cf = (lb_cf - ivF(MERC)) / ivF(sM)
        rec = dict(G=G, ym=q['ym'], y0m=q['y0m'], E1mD=q['E1'] - q['Dbar'], Pilo=q['Pilo'],
                   Pi0lo=q['Pi0lo'], RMc=century_iv(RM, rev_int), miss_lin=LO(miss_lin),
                   miss_cf=LO(miss_cf))
        if worst is None or rec['miss_lin'] < worst['miss_lin']:
            worst = dict(rec)
        if j == 0:
            first = dict(rec)
    print(f"  [{label}] slopes {fmt(g_lo, 22)} to {fmt(g_hi, 22)}, K in [0, {fmt(K_hi, 16)}], "
          f"{nsub} sub-intervals")
    print(f"    four conditions of R2 (iii) hold on every sub-interval, and Pi0,lo <= 1: {cond_ok}")
    print(f"    at the lowest sub-interval: y_m >= {mp.nstr(LO(first['ym']), 15)}, "
          f"y0m >= {mp.nstr(LO(first['y0m']), 15)}, E1 - Dbar >= {mp.nstr(LO(first['E1mD']), 15)}, "
          f"Pi_lo >= {mp.nstr(LO(first['Pilo']), 15)}")
    print(f"    R_M per century at most {mp.nstr(HI(worst['RMc']), 15)} arcsec (at the sub-interval "
          f"of the least miss)")
    print(f"    Mercury's miss, every slope of the band, at least: "
          f"{mp.nstr(worst['miss_lin'], 15)} (bound pi g (a+p)); "
          f"{mp.nstr(worst['miss_cf'], 15)} (bound 2 pi (1/sqrt(Y0(a) Y0(p)) - 1)) standard "
          f"uncertainties of 0.0015 arcsec")
    print(f"    with the GE row's own 0.0009 arcsec: at least "
          f"{mp.nstr(worst['miss_lin'] * mpF(sM) / mpF(sGE), 15)} (pi g (a+p))")
    th_lb = mpF(MERC) + worst['miss_lin'] * mpF(sM)
    print(f"    the turn itself, every slope of the band, at least {mp.nstr(th_lb, 15)} arcsec per "
          f"century; against the source's TOTAL rate 575.3100 +- 0.0015 arcsec (V11, every row of "
          f"Table 3 together): at least {mp.nstr((th_lb - mp.mpf('575.3100')) / mpF(sM), 15)} "
          f"standard uncertainties")
    return cond_ok, worst


def main():
    print("DERIVE-RB-SLOPE, rbs1_band.py: the slopes at and above the class limit of R-b")
    print(f"mpmath {mp.__version__}; mp.dps = {mp.mp.dps}; iv.dps = {iv.dps}")
    print()
    print("1. The data in the setting's terms (exact rationals, shown at 30 significant digits)")
    print(f"  m = G M/C^2 = {fmt(m, 30)} m")
    print(f"  u_p = {fmt(up, 30)}")
    print(f"  u_a = {fmt(ua, 30)}")
    print(f"  u_* (1.6 R_S) = {fmt(us, 30)};  1/u_* = {fmt(1 / us, 30)}")
    print(f"  u_R (photosphere) = {fmt(uR, 30)};  1/u_R = {fmt(1 / uR, 30)}")
    print(f"  1/u_p = {fmt(1 / up, 30)}")
    print(f"  revolutions per Julian century 36525/87.969 = {fmt(REV, 30)}")
    print(f"  a + p = {fmt(ua + up, 30)}, p - a = {fmt(up - ua, 30)}")
    print()

    print("2. The band edges (exact; shown at 22 significant digits)")
    print("   gamma_b = (1 - u - K u^2)/u: the Lean's class |g|u + Ku^2 + u < 1 fails from here (g > 0)")
    print("   gamma_c = (1 - u + K u^2)/u: from here no k with |k(u)| <= K gives Y(u) > u")
    print("   gamma_e = (1 + K u^2)/u:     from here no k with |k(u)| <= K gives Y(u) > 0")
    Ks_16 = [("20.4 (displayed; Lean 204/10)", F(204, 10)),
             ("20.474659761776 (stored, CHECK-RALL)", F('20.474659761776')),
             ("20.4746597617854 (stored, REV-16)", F('20.4746597617854')),
             ("2.25e5 (displayed; Lean 225000)", F(225000)),
             ("225186.791093158 (stored, CHECK-RALL and REV-16)", F('225186.791093158'))]
    Ks_R = [("12.2 (displayed)", F(122, 10)),
            ("12.2003039695929 (stored, rall4)", F('12.2003039695929')),
            ("12.2003039704031 (CHECK-RALL)", F('12.2003039704031')),
            ("12.200303970407 (REV-16)", F('12.200303970407')),
            ("1.46e5 (displayed)", F(146000)),
            ("146358.085715591 (stored, rall4)", F('146358.085715591')),
            ("146358.085715592 (CHECK-RALL, REV-16)", F('146358.085715592'))]
    for name, u, Ks in (("1.6 R_S", us, Ks_16), ("photosphere", uR, Ks_R)):
        print(f"  at {name}:")
        for lab, K in Ks:
            gb, gc, ge = band(K, u)
            print(f"    K = {lab}: gamma_b = {fmt(gb, 22)}, gamma_c = {fmt(gc, 22)}, "
                  f"gamma_e = {fmt(ge, 22)}")
    print("  across Mercury's orbit (R-a's domain): every k with |k| <= K keeps Y(u_p) > 0 below "
          "(1 - K u_p^2)/u_p; none does from (1 + K u_p^2)/u_p")
    for lab, K in (("227", F(227)), ("2.20e6", F(2200000)), ("227.77920680673", F('227.77920680673')),
                   ("2200150.49648128", F('2200150.49648128'))):
        print(f"    K = {lab}: (1 - K u_p^2)/u_p = {fmt((1 - K * up * up) / up, 22)}, "
              f"(1 + K u_p^2)/u_p = {fmt((1 + K * up * up) / up, 22)}")
    print()

    print("3. Mercury alone over each band (interval arithmetic; the result)")
    m_i = ivF(m); A_i = ivF(A); E_i = ivF(E); rev_i = ivF(REV)
    res = {}
    # 1.6 R_S, nominal data: the band from gamma_b at the largest stored K to gamma_e there
    Kb = F('225186.791093158')
    gb, gc, ge = band(Kb, us)
    res['b16'] = mercury_band_bound(gb, ge, Kb, m_i, A_i, E_i, rev_i, 64, "1.6 R_S, nominal")
    # photosphere, nominal
    KR = F('146358.085715592')
    gbR, gcR, geR = band(KR, uR)
    res['R'] = mercury_band_bound(gbR, geR, KR, m_i, A_i, E_i, rev_i, 64, "photosphere, nominal")
    # the worst case of the page (GM + 1e8, R_S - 140 km, b_min 1.55 R_S, period 87.9685 d,
    # a - 5e-9 au, e +- 5e-9), taken as a box: every datum anywhere in its interval
    m_box = ivRange((GM - dGM) / C**2, (GM + dGM) / C**2)
    A_box = ivRange((A_AU - F(5, 10**9)) * AU, (A_AU + F(5, 10**9)) * AU)
    E_box = ivRange(E - F(5, 10**9), E + F(5, 10**9))
    rev_box = ivRange(CENT / (PER + F(5, 10**4)), CENT / (PER - F(5, 10**4)))
    # u_* over the box: b_min from 1.55 to 1.65 R_S, R_S +- 140 km
    us_lo = ((GM - dGM) / C**2) / (F(165, 100) * (RS + dRS))
    us_hi = ((GM + dGM) / C**2) / (F(155, 100) * (RS - dRS))
    Kw = F('225186.791093158')
    g_lo_box = (1 - us_hi - Kw * us_hi * us_hi) / us_hi
    g_hi_box = (1 + Kw * us_lo * us_lo) / us_lo
    print(f"  the box of the data: u_* from {fmt(us_lo, 20)} to {fmt(us_hi, 20)}")
    res['box'] = mercury_band_bound(g_lo_box, g_hi_box, Kw, m_box, A_box, E_box, rev_box, 256,
                                    "1.6 R_S read anywhere from 1.55 to 1.65 R_S, every datum in its box")
    # the photosphere over the box: R_S +- 140 km, every datum in its box
    uR_lo = ((GM - dGM) / C**2) / (RS + dRS)
    uR_hi = ((GM + dGM) / C**2) / (RS - dRS)
    KwR = F('146358.085715592')
    gR_lo_box = (1 - uR_hi - KwR * uR_hi * uR_hi) / uR_hi
    gR_hi_box = (1 + KwR * uR_lo * uR_lo) / uR_lo
    print(f"  the box of the data at the photosphere: u_R from {fmt(uR_lo, 20)} to {fmt(uR_hi, 20)}")
    res['boxR'] = mercury_band_bound(gR_lo_box, gR_hi_box, KwR, m_box, A_box, E_box, rev_box, 64,
                                     "photosphere, R_S +- 140 km, every datum in its box")
    print()

    print("4. Cassini read as the light time's coefficient (R-a; R1, exact): the miss at gamma_b")
    for lab, g in (("1.6 R_S, K = 225186.791093158", gb), ("photosphere, K = 146358.085715592", gbR),
                   ("the box", g_lo_box), ("the box at the photosphere", gR_lo_box)):
        print(f"  {lab}: (gamma_b - 1.000021)/2.3e-5 = {fmt((g - GCAS) / sC, 20)}")
    print()

    print("5. EVALUATION (carries no result): the family member's own turn at the band's ends")
    a_ = mpF(ua); p_ = mpF(up)
    for lab, g in (("1.6 R_S, gamma_b", gb), ("1.6 R_S, gamma_e", ge), ("photosphere, gamma_b", gbR)):
        t64 = family_turn(mpF(g), a_, p_, 64)
        t128 = family_turn(mpF(g), a_, p_, 128)
        tc = t128 * mpF(REV) * 648000 / mp.pi
        print(f"  {lab} = {fmt(g, 16)}: turn {mp.nstr(t128, 20)} rad per revolution "
              f"(64 against 128 nodes: {mp.nstr(abs(t64 - t128), 3)}), {mp.nstr(tc, 15)} arcsec per "
              f"century; miss {mp.nstr((tc - mpF(MERC)) / mpF(sM), 15)}; the bound pi g (a+p) is "
              f"{mp.nstr(mp.pi * mpF(g) * (a_ + p_) / t128, 10)} of it")
    print()
    print("done")


if __name__ == "__main__":
    main()
