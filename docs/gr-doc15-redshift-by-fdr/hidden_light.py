# -*- coding: utf-8 -*-
"""The hidden part of each neutron star's light, with the telescopes' own thresholds (the author's msg_2039 and his
dialog answers, msg_2040, 15 December 2026: "Hidden part of the light" and "The telescopes' own eta").

The calculation (the author's companion, "How far can we redshift light and still see it?": a photon registers only if
what arrives is at least what the observer needs, s >= eta):
  1. Each star's amount was inferred from light recorded by one instrument, which registers nothing below its lowest
     energy eps_O.
  2. The share of the star's light that arrives below eps_O:
       - 4U 1820-30 (Guver et al. 2010, RXTE PCA, spectra taken from 2.5 to 25.0 keV, blackbody with kT from 2.7 keV
         down to 1.9 keV in the cooling tails): the blackbody's energy share below eps_O,
             h(u) = (15/pi^4) * integral_0^u t^3/(e^t - 1) dt,   u = eps_O / kT;
       - EXO 0748-676 (Diaz Trigo et al. 2011, XMM-Newton EPIC, 0.3 to 10 keV, hydrogen atmosphere model): the source
         prints both fluxes for its first observation: 0.3-10 keV unabsorbed 1.32e-12 and 0.01-100 keV bolometric
         1.35e-12 erg cm^-2 s^-1, so h = 1 - 1.32/1.35.
  3. STATED ASSUMPTION (not derived): the star's whole amount is to the amount inferred from its light as its whole
     light is to its registered light: M_whole = M / (1 - h).
  4. Ours at the whole amount, the printed radius kept: 1 + z = (1 - K M_whole / R)^(-1/2).
Both sources already add the light below their bands by their models (4U: "bolometric fluxes" from the blackbody;
EXO: the "0.01-100 keV bolometric flux" of the atmosphere model). So step 3 counts that light once more: the numbers
here are the MOST the hidden part of the light can give with these thresholds and these spectra.

Also printed: the telescopes' own eta for the two lines (lowest registrable energy / the line's energy at the star) and
the largest redshift at which each line could still register, 1 + z <= 1/eta.
Run: python -I -B -X utf8 hidden_light.py
"""
from mpmath import mp, mpf, quad, exp, pi, sqrt, nstr

mp.dps = 30
K = mpf("2.95325007610025")            # km per solar amount


def bb_share_below(u):
    return 15 / pi ** 4 * quad(lambda t: t ** 3 / (exp(t) - 1), [0, u])


def z_ours(M, R):
    return 1 / sqrt(1 - K * M / R) - 1


def needed(M, R, zp):
    return (1 - 1 / zp ** 2) * R / K - M


if __name__ == "__main__":
    print("4U 1820-30: amount 1.58, radius 9.11 km (Guver et al. 2010); RXTE PCA spectra from 2.5 keV")
    M, R = mpf("1.58"), mpf("9.11")
    print("  without the gap: z = %s; its line 1 + z = 1.72 needs %s more amount (%s %%)" % (
        nstr(z_ours(M, R), 6), nstr(needed(M, R, mpf("1.72")), 6), nstr(needed(M, R, mpf("1.72")) / M * 100, 4)))
    for eps, kT in (("2.5", "2.7"), ("2.5", "1.9"), ("2.0", "2.7"), ("2.0", "1.9")):
        h = bb_share_below(mpf(eps) / mpf(kT))
        Mw = M / (1 - h)
        print("  eps_O = %s keV, kT = %s keV: hidden share of the light %s %%; whole amount %s (more by %s %%); z = %s" % (
            eps, kT, nstr(h * 100, 4), nstr(Mw, 6), nstr((Mw / M - 1) * 100, 4), nstr(z_ours(Mw, R), 6)))
    print("EXO 0748-676: amount 1.78, radius 13.7 km (Diaz Trigo et al. 2011); XMM-Newton EPIC from 0.3 keV")
    M, R = mpf("1.78"), mpf("13.7")
    print("  without the gap: z = %s; its line z = 0.35 needs %s more amount (%s %%)" % (
        nstr(z_ours(M, R), 6), nstr(needed(M, R, mpf("1.35")), 6), nstr(needed(M, R, mpf("1.35")) / M * 100, 4)))
    h = 1 - mpf("1.32") / mpf("1.35")
    Mw = M / (1 - h)
    print("  printed fluxes 1.32 (0.3-10 keV) and 1.35 (0.01-100 keV): hidden share %s %%; whole amount %s (more by %s %%); z = %s" % (
        nstr(h * 100, 4), nstr(Mw, 6), nstr((Mw / M - 1) * 100, 4), nstr(z_ours(Mw, R), 6)))
    for kT in ("0.1201", "0.1095"):
        hb = bb_share_below(mpf("0.3") / mpf(kT))
        print("  (a plain blackbody at kT = %s keV would put %s %% below 0.3 keV; the source's atmosphere model is used instead)" % (kT, nstr(hb * 100, 4)))
    print("The telescopes' own eta for the lines (lowest registrable energy / the line's energy at the star):")
    for name, eps, e_obs, zp in (("4U 1820-30, NICER (nominal from 0.2 keV), feature at about 3.8 keV", "0.2", "3.8", "1.72"),
                                 ("4U 1820-30, NICER (the source's fit from 0.4 keV)", "0.4", "3.8", "1.72")):
        e_star = mpf(e_obs) * mpf(zp)
        eta = mpf(eps) / e_star
        print("  %s: line at the star %s keV; eta = %s; registers up to 1 + z = %s" % (name, nstr(e_star, 4), nstr(eta, 4), nstr(1 / eta, 4)))
