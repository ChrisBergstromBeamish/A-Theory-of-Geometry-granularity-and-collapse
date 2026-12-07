# CHECK-TURNING-BODY, script 2: the numbers of sections 5 and 6 of DERIVE-TURNING-BODY, recomputed independently.
# Written by the checker (Claude), 7 December 2026. Exact fractions where the inputs are decimals; mpmath at 50 digits otherwise.
# Inputs read at source by the checker (sources\fetched_turning_check\): GP-B PRL source (arXiv 1105.3456v1, its .tex);
# IERS Conventions (2010) chapter 1, Table 1.1 and 1.2 (icc1.pdf, text extracted by check_turning_pdf_text.py).
# Inputs taken as the derivation reads them (not re-read here): the orbit's a and e (E9), IM Pegasi's declination (E6),
# the leakage bound (DA I) and this work's round still Sun member (DERIVE-GYRO-TURN).
# Run: python -I -B -X utf8 check_turning_gpb.py > check_turning_gpb_output.txt
import sys
from fractions import Fraction as Fr

import mpmath as mp

mp.mp.dps = 50


def F(x):  # an exact fraction as an mpf at the working precision
    x = Fr(x)
    return mp.mpf(x.numerator) / x.denominator


print("CHECK-TURNING-BODY script 2; mpmath", mp.__version__, "; Python", sys.version.split()[0], "; 50 digits; display rounded and said so")

# --- GP-B (PRL tex, Table II and the paragraph under it) ---
WE = Fr("-37.2")
sWE = Fr("7.2")
GRpred = Fr("-39.2")
solar_WE = Fr("-16.2")  # removed by GP-B: "the solar geodetic contribution of ... -16.2 +- 0.6 mas/yr WE"
pm_WE = Fr("-20.0")  # removed by GP-B: guide star proper motion -20.0 +- 0.1 WE
sun_member = Fr("-16.2127819288157")  # DERIVE-GYRO-TURN's round still Sun member (on SUP); not recomputed here

print("\n(1) WE-1 against a WE turn of zero")
print("    |WE|/sigma =", abs(WE) / sWE, "=", mp.nstr(F(abs(WE) / sWE), 15), "(exact fraction; 15 digits shown)")
lo, hi = (abs(WE) - 1) / sWE, (abs(WE) + 1) / sWE
print("    with a leakage of at most 1 mas/yr either way:", lo, "to", hi, "=", mp.nstr(F(lo), 15), "to", mp.nstr(F(hi), 15))
restored = WE + solar_WE
print("    solar part restored:", restored, "; against the round still Sun member:",
      mp.nstr(F(abs(restored - sun_member) / sWE), 15), "sigma")
print("    general relativity's printed prediction:", (WE - GRpred) / sWE, "=", mp.nstr(F((WE - GRpred) / sWE), 15), "sigma")
# the uncertainty of WE-1 without the solar term's own 0.6 (if the solar term is restored, its 0.6 is not part of the reading)
s_wo = mp.sqrt(F(sWE) ** 2 - mp.mpf("0.6") ** 2)
print("    (not load bearing) 7.2 with the solar term's 0.6 taken out in quadrature:", mp.nstr(s_wo, 15),
      "; the restored comparison is then", mp.nstr(abs(F(restored - sun_member)) / s_wo, 15), "sigma")

# --- IERS Conventions (2010), Table 1.1 (TCG-compatible unless stated) ---
GM = Fr("3.986004418e14")  # m^3 s^-2
sGM = Fr(8 * 10 ** 5)
aE = Fr("6378136.6")
saE = Fr("0.1")
J2 = Fr("1.0826359e-3")
sJ2 = Fr("1e-10")
H = Fr(3273795, 10 ** 9)
sH = Fr(1, 10 ** 9)
ERA = Fr("1.00273781191135448")  # rev per UT1 day, defining
LG = Fr("6.969290134e-10")  # 1 - d(TT)/d(TCG), defining
omega_GRS80 = Fr("7.292115e-5")
C = 299792458
yr = 31557600  # Julian year (H-YR)
mas = mp.pi / 648000000
a_orb = Fr(7027400)
e_orb = Fr("0.0014")
delta_deg = Fr("16.84126106")

print("\n(2) the Earth's turning, from IERS Table 1.1")
k = J2 / H
print("    J2/H =", k, "=", mp.nstr(mp.mpf(k.numerator) / k.denominator, 20), "(20 digits shown)")
relk = mp.sqrt((F(sJ2) / F(J2)) ** 2 + (F(sH) / F(H)) ** 2)
print("    relative uncertainty of J2/H:", mp.nstr(relk, 6))
GI = k * GM * aE ** 2
relGI = mp.sqrt(relk ** 2 + (F(sGM) / F(GM)) ** 2 + (2 * F(saE) / F(aE)) ** 2)
print("    G I_pol = (J2/H) GM a_E^2 =", mp.nstr(mp.mpf(GI.numerator) / GI.denominator, 20), "m^5 s^-2 ; relative uncertainty", mp.nstr(relGI, 6))
omega = 2 * mp.pi * mp.mpf(ERA.numerator) / ERA.denominator / 86400
print("    omega = 2 pi x ERA rate / 86400 s =", mp.nstr(omega, 20), "rad/s (per UT1 second)")
print("    against the GRS80 nominal 7.292115e-5: relative", mp.nstr((omega - mp.mpf(omega_GRS80.numerator) / omega_GRS80.denominator) / omega, 6))
GJ = mp.mpf(GI.numerator) / GI.denominator * omega
print("    G J = G I_pol omega =", mp.nstr(GJ, 20), "m^5 s^-3")

print("\n(3) section 6's class: r_we = kappa X1, X1 = G J cos(delta)/(8 C^2 a^3 (1-e^2)^(3/2))")
cosd = mp.cos(mp.mpf(delta_deg.numerator) / delta_deg.denominator * mp.pi / 180)
print("    cos(delta) =", mp.nstr(cosd, 20))
a = F(a_orb)
e = mp.mpf(e_orb.numerator) / e_orb.denominator


def X1_of(GJ_, a_, e_):
    return GJ_ * cosd / (8 * mp.mpf(C) ** 2 * a_ ** 3 * (1 - e_ ** 2) ** mp.mpf(1.5)) * yr / mas


X1 = X1_of(GJ, a, e)
print("    X1 =", mp.nstr(X1, 20), "mas/yr per unit kappa (20 digits shown)")
kappa = mp.mpf(WE.numerator) / WE.denominator / X1
skappa = mp.mpf(sWE.numerator) / sWE.denominator / X1
print("    kappa = WE-1/X1 =", mp.nstr(kappa, 15), "+-", mp.nstr(skappa, 15), "(15 digits shown; the +- is WE-1's 7.2 alone)")
print("    comparison side (IMPORT): Schiff's form averaged on the same round Earth and Kepler path = -4 X1 =", mp.nstr(-4 * X1, 15))
print("    printed -39.2 in this class: kappa =", mp.nstr(mp.mpf(-392) / 10 / X1, 15))
print("    distance of kappa from -4 in its own sigma:", mp.nstr(abs(kappa + 4) / skappa, 6), "; from -39.2/X1:",
      mp.nstr(abs(kappa - mp.mpf(-392) / 10 / X1) / skappa, 6))

print("\n(4) what the derivation's X1 uncertainty leaves out (physics instruction 11), and msg_1499's conversions (not load bearing for kappa)")
rel_a = (mp.mpf(50) / a) * 3  # 0.05 km = 50 m
rel_e = 3 * e * mp.mpf("0.00005") / (1 - e ** 2)
print("    a printed as 7027.4 km (half a unit of the last digit, 0.05 km): relative on X1", mp.nstr(rel_a, 6))
print("    e printed as 0.0014 (half a unit, 0.00005): relative on X1", mp.nstr(rel_e, 6))
print("    IERS inputs (E1 to E3): relative on X1", mp.nstr(relGI, 6))
X1_alt = X1_of(GJ, mp.mpf(aE.numerator) / aE.denominator + 642000, mp.mpf(0))
print("    (not load bearing) X1 with a = a_E + 642 km and e = 0:", mp.nstr(X1_alt, 12), "; relative", mp.nstr(X1_alt / X1 - 1, 6))
LGm = mp.mpf(LG.numerator) / LG.denominator
GM_TT = GM * (1 - LG)
print("    IERS: x_TT = x_TCG (1 - L_G); GM_TT =", mp.nstr(mp.mpf(GM_TT.numerator) / GM_TT.denominator, 20), "(IERS prints 3.986004415e14)")
print("    GM is TCG-compatible (the geocentric observer at infinite distance), omega is per UT1 second (the Earth's clocks):")
print("    converting omega by d(TT)/d(TCG) = 1 - L_G changes X1 by the relative size L_G =", mp.nstr(LGm, 12),
      "; X1 with omega per TCG second =", mp.nstr(X1 * (1 - LGm), 20))
print("    against X1's stated relative uncertainty 3.21e-7 the mix is", mp.nstr(LGm / mp.mpf("3.21e-7"), 6), "of it; against the orbit's", mp.nstr(LGm / rel_a, 6))
print("    kappa with that X1:", mp.nstr(mp.mpf(-372) / 10 / (X1 * (1 - LGm)), 15), "; without:", mp.nstr(kappa, 15))
print("\nDone.")
