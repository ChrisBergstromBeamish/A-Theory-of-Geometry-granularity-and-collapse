"""CHECK-DRAFT-BUILD-OVERVIEW, script 5.
Exact arithmetic for the constants GAP of `build_particle` ("Keep both s_Q holders"; revised G).

Sources, read at their files (values as printed there; no digit added or cut):
- Quarks/Up/Constants.lean, Fixes.electric_action: exp(sQ) = 4.774e-10 * 4.128e-15 / (600*pi) erg s
  (Millikan 1913 primitive drop step 4.774e-10 statC; Millikan 1916 sodium slope 4.128e-15 V s;
  Millikan's volt conversion 1/300, VOLT-CONVERSION, IMPORT).
- Fixes.torsion: exp(G) = 6.73858e-11 m^3/(kg s^2) (Cavendish 1798, mean of 29 results).
- K-Q.6 / GRN-31: s_Q = s = hbar (the other holder). hbar = h/(2 pi), h = 6.62607015e-34 J s exactly
  (SI definition), 1 J = 1e7 erg exactly.
- G as settled (THEORY_COMMON 2a, CONSTANTS.md section 4): 6.674 30(15) x 10^-11 m^3 kg^-1 s^-2, CODATA 2022.

Lemma.oil_voltage_torsion: oil = kQ + sQ, voltage = -kQ, torsion = G (logarithms). So in ONE edition the
rows fix sQ = oil + voltage; a second row sQ = log(hbar) is compatible with them only if Millikan's
reduction equals hbar exactly. The ratio below is exact (pi cancels).
Run: python -I -B -X utf8 s5_constants_editions_exact.py
"""
from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec = 40

e_step = F("4.774e-10")      # statC
slope = F("4.128e-15")       # V s
h_erg = F("6.62607015e-34") * F(10) ** 7   # erg s, exact
# s_Q(Millikan) = e_step*slope/(600*pi);  hbar = h/(2*pi);  ratio = e_step*slope*2/(600*h)
ratio = e_step * slope * 2 / (600 * h_erg)
print("s_Q(Millikan)/hbar = ", ratio, "exactly")
print("                   = ", Decimal(ratio.numerator) / Decimal(ratio.denominator), "(40 digits shown)")
print("difference         = ", (Decimal(ratio.numerator) / Decimal(ratio.denominator) - 1) * 100, "%")
print("=> an edition with both s_Q rows has no agreeing point (ratio != 1): each holder is its own edition.")

# Volt conversion alone: 1 statV = 299.792458 V exactly; Millikan used 300.
print("volt-conversion factor 299.792458/300 =", Decimal("299.792458") / Decimal(300))

G_cav = Decimal("6.73858e-11")
G_codata = Decimal("6.67430e-11")
print("G CODATA 2022 / G Cavendish (QS-10B torsion row) =", G_codata / G_cav,
      "; the CODATA standard uncertainty 0.00015e-11 is carried beside the edition, not in the Lean real.")
