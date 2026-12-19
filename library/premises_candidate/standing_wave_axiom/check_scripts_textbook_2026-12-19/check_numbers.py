# Second check of Codex's textbook comparison, standing-wave axiom v0.5.
# Numbers: N5c (hbar from the SI's h) and B14 (h/e from the SI's h and e).
# Exact arithmetic where possible; mpmath at 80 digits for pi.
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 80

# N5c: h = 662607015 * 10^-42 J s exactly (SI). hbar = h / (2 pi).
h = Fraction(662607015, 10**42)
hbar = mp.mpf(662607015) / (2 * mp.pi * mp.mpf(10) ** 42)
print("N5c: h =", h, "J s (exact fraction)")
print("N5c: hbar at 60 significant digits:", mp.nstr(hbar, 60), "J s")

shown = "1.0545718176461563912624280033"
digits = shown.replace(".", "")
print("N5c: the document's display has", len(digits), "significant digits")
r29 = mp.nstr(hbar * mp.mpf(10) ** 34, 29)
print("N5c: hbar * 10^34 rounded to 29 significant digits:", r29)
print("N5c: display equals the 29-digit rounding:", r29 == shown)
# next digits after the 29th, to see whether the display is rounded or cut
print("N5c: hbar * 10^34 at 40 digits:", mp.nstr(hbar * mp.mpf(10) ** 34, 40))

# B14: e = 1602176634 * 10^-28 C exactly (SI). h/e in V s.
e = Fraction(1602176634, 10**28)
h_over_e = h / e
print("B14: h/e =", h_over_e, "V s (exact fraction, lowest terms)")
num, den = h_over_e.numerator, h_over_e.denominator
print("B14: h/e at 40 significant digits:", mp.nstr(mp.mpf(num) / mp.mpf(den), 40), "V s")
from math import gcd
print("B14: gcd(662607015, 1602176634) =", gcd(662607015, 1602176634))

# N5d: Millikan's printed numbers (OBSERVATIONS_ON_FILE_v0.1.md, O-158, O-161, and
# premise.json) beside the SI's values. Exact fractions; the textbook's relation
# slope = h/e (IMPORT on file, "L5") is what makes the slope a test.
slope = Fraction(4128, 1000) * Fraction(1, 10**15)        # V s, printed "4.128 x 10^-15"
print("N5d: printed slope / (h/e of the SI) =", mp.nstr(mp.mpf(slope.numerator) / slope.denominator / (mp.mpf(num) / den), 30))
h_from_slope_SI_e = slope * e
print("N5d: printed slope x the SI's e =", h_from_slope_SI_e, "J s =",
      mp.nstr(mp.mpf(h_from_slope_SI_e.numerator) / h_from_slope_SI_e.denominator, 30), "J s")
print("N5d: (printed slope x SI e) / SI h =", mp.nstr(mp.mpf((h_from_slope_SI_e / h).numerator) / (h_from_slope_SI_e / h).denominator, 30))
hM = Fraction(6569, 1000) * Fraction(1, 10**34)            # J s, from the printed "6.569 x 10^-27 erg sec"
print("N5d: printed h (6.569e-27 erg s) / SI h =", mp.nstr(mp.mpf((hM / h).numerator) / (hM / h).denominator, 30))
hM2 = Fraction(657, 100) * Fraction(1, 10**34)             # the paper's final "6.57 x 10^-27"
print("N5d: printed final h (6.57e-27 erg s) / SI h =", mp.nstr(mp.mpf((hM2 / h).numerator) / (hM2 / h).denominator, 30))
# Millikan's e in esu against the SI's e in esu (1 C = 2997924580 statC exactly)
e_esu_SI = e * 2997924580
print("N5d: SI e in esu =", mp.nstr(mp.mpf(e_esu_SI.numerator) / e_esu_SI.denominator, 30))
eM = Fraction(4774, 1000) * Fraction(1, 10**10)
print("N5d: Millikan's e (4.774e-10 esu) / SI e =", mp.nstr(mp.mpf((eM / e_esu_SI).numerator) / (eM / e_esu_SI).denominator, 30))
# Millikan's own reduction: h = e x slope / 300 (volts to statvolts with 300)
hM_recomputed = eM * slope / 300 * Fraction(10**0)      # erg s, esu x V s / (V per statV)
print("N5d: 4.774e-10 x 4.128e-15 / 300 =", mp.nstr(mp.mpf(hM_recomputed.numerator) / hM_recomputed.denominator, 30), "erg s")
