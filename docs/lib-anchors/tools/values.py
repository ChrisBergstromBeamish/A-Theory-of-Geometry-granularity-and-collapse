# values.py: the one table of the anchors page (lib-anchors.html) and of its data companion
# (lib-anchors_data.json). Written by BUILD-lib-anchors, Sunday 6 December 2026, for the first pass.
#
# What it holds:
#   1. INPUTS: every printed or defined number the page carries, as the source prints it, with its
#      uncertainty, its kind and its unit, and where it was read (a file and line on disk, or the carrier
#      that read it at its source). Exact numbers are kept as exact rationals.
#   2. EVALUATIONS: every number the page shows that is computed from the inputs, evaluated here again
#      with mpmath at 120 digits (exact rationals where the expression is rational); 40 significant
#      digits are shown, never rounded inside a calculation (the full-precision requirement).
#   3. ANCHOR_ROWS: the anchors table (SPEC T.2), one row per anchor; build.py renders it on the page and
#      main() writes it, tags removed, into the data companion. The page and the companion are built
#      from this one table.
#   4. CHECKS: each evaluation against the digits its carrier prints (the SPEC, candidate 2, DATA-1,
#      SERIES-ALIGN-5's D2 output); main() prints AGREE or DIFFERS for each.
# Run: python -I -B -X utf8 values.py   (writes ..\lib-anchors_data.json and ..\reviews\CHECKS_values.txt)
import json
import os
import re
from fractions import Fraction as Fr

import mpmath as mp

mp.mp.dps = 120
HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
SHOWN = 40


def show(x, n=SHOWN):
    """n significant digits, fixed point, trailing zeros kept (a display; the value stays full)."""
    if isinstance(x, Fr):
        x = mp.mpf(x.numerator) / x.denominator
    return mp.nstr(x, n, strip_zeros=False, min_fixed=-mp.inf, max_fixed=mp.inf)


def frac(q):
    return "%d/%d" % (q.numerator, q.denominator)


PI = mp.pi
# ---------------------------------------------------------------- 1. inputs (exact where exact)
h = Fr(662607015, 100000000)          # h in 1e-34 J s: SI defining value, exact (AN-1)
h27 = h                               # the same number in 1e-27 erg s (1 J s = 1e7 erg s)
e = Fr(1602176634, 1000000000)        # e in 1e-19 C: SI defining value, exact (AN-7, E18)
dnu_Cs = 9192631770                   # Hz, exact (the second)
C_SI = 299792458                      # m/s, exact (the metre); held in the companion, not printed
G_val = Fr(667430, 100000)            # 6.674 30 in 1e-11 m3 kg-1 s-2 (CODATA 2022 as printed)
G_u = Fr(15, 100000)                  # 0.000 15 in the same unit (standard uncertainty as printed)
# Millikan (UNI-14\cal\primary_calibrations.md, as candidate 2 read it; T.4.1)
e_1913 = Fr(4774, 1000)               # 4.774 in 1e-10 esu, published charge
S_128 = Fr(516, 125)                  # 4.128 in 1e-15 V s, printed sodium slope
S_D2 = Fr(360323, 87300)              # D2: the exact mean of 400/97 and 1859/450, in 1e-15 V s
S_fig6 = Fr(400, 97)
S_tab2 = Fr(1859, 450)
A = Fr(2098251864704591, 34323461101800)     # least-squares intercept on Table XX (DATA-1)
uA2 = Fr(10279749366164947940118049, 12959099802074554369595640000)   # its squared standard error
eta = Fr(1824, 1825)
r_oil = Fr(1, 500)                    # Millikan 1913's 0.2 per cent on e (maximum, his estimate)
r_volt = Fr(1, 200)                   # Millikan 1916's 0.5 per cent on the slope (maximum)
# The muon (TISHCHENKO 13, as the PDG RPP 2026 listing on file prints it; queue U3)
tau_mu = Fr(21969803, 10000000)       # 2.1969803 in microseconds
dtau_stat = Fr(21, 10000000)          # 0.0000021 us
dtau_syst = Fr(7, 10000000)           # 0.0000007 us
dtau_comb = Fr(22, 10000000)          # MuLan's combined 2.2 ps = 0.0000022 us
tau_avg = Fr(21969811, 10000000)      # the listing's OUR AVERAGE (both signs), a second reading
dtau_avg = Fr(22, 10000000)


def ev():
    v = {}
    hb = mp.mpf(h.numerator) / h.denominator / (2 * PI)
    v["hbar"] = hb
    # AN-7 / E18: kappa_Q = 2 pi e / h, in 1e15 C J-1 s-1 (1e-19 / 1e-34 = 1e15)
    v["kappaQ"] = 2 * PI * (mp.mpf(e.numerator) / e.denominator) / (mp.mpf(h.numerator) / h.denominator)
    he = h / e                         # h/e in 1e-15 V s (1e-34 / 1e-19 = 1e-15), exact
    v["he_frac"] = he
    v["he"] = he
    below128 = 1 - S_128 / he          # a fraction, exact
    v["below128_frac"] = below128
    v["below128_pct"] = below128 * 100
    v["below128_of_max"] = (he - S_128) / (S_128 * r_volt)     # in units of his 0.5 per cent of his slope
    belowD2 = 1 - S_D2 / he
    v["belowD2_pct"] = belowD2 * 100
    v["belowD2_of_max"] = (he - S_D2) / (S_D2 * r_volt)
    v["kappa_i_128"] = 2 * PI / (mp.mpf(S_128.numerator) / S_128.denominator)
    v["kappa_i_128_max"] = v["kappa_i_128"] * mp.mpf(1) / 200
    v["kappa_i_D2"] = 2 * PI / (mp.mpf(S_D2.numerator) / S_D2.denominator)
    v["e_i_128"] = h / S_128           # in 1e-19 C, exact
    # AN-1's published-charge route [C5]: e_1913 * S_128 / 300 / (2 pi), in 1e-27 erg s
    hP = e_1913 * S_128 / 3            # 1e-10 * 1e-15 / 300 = (1/3) * 1e-27: hP in 1e-27 erg s, exact
    v["hP"] = hP
    sP = mp.mpf(hP.numerator) / hP.denominator / (2 * PI)
    v["sP"] = sP
    v["sP_below_frac"] = (1 - hP / h27) * 100
    v["sP_hbar_minus"] = hb - sP
    v["sP_bound"] = sP / 200
    v["sP_of_bound"] = (hb - sP) / (sP / 200)
    # AN-1's sodium-slope route (DATA-1, E19; D2)
    Delta = (mp.mpf(A.numerator) / A.denominator * mp.mpf(eta.numerator) / eta.denominator) ** mp.mpf(1.5) / 100
    v["A"] = A
    v["uA"] = mp.sqrt(mp.mpf(uA2.numerator) / uA2.denominator)
    v["Delta"] = Delta
    rA = mp.mpf(3) / 2 * v["uA"] / (mp.mpf(A.numerator) / A.denominator)
    rs = mp.sqrt(rA ** 2 + (mp.mpf(1) / 500) ** 2 + (mp.mpf(1) / 200) ** 2)
    v["r_s"] = rs
    for tag, S in (("D2", S_D2), ("128", S_128)):
        Sm = mp.mpf(S.numerator) / S.denominator
        s = Delta * Sm / (300 * 2 * PI) * 100          # 1e-10 * 1e-15 = 100 * 1e-27
        us = rs * s
        v["s_" + tag] = s
        v["us_" + tag] = us
        v["pct_" + tag] = 100 * (1 - s / hb)
        v["upct_" + tag] = 100 * us / hb
        v["diff_" + tag] = hb - s
        v["ratio_" + tag] = (hb - s) / us
        v["twopi_" + tag] = 2 * PI * s
        v["utwopi_" + tag] = 2 * PI * us
    v["ratio_128_display"] = (hb - v["s_128"]) / (mp.mpf(568) / 100000)
    v["change_frac"] = S_D2 / S_128 - 1
    v["change_pct"] = (S_D2 / S_128 - 1) * 100
    v["change_of_r"] = abs(mp.mpf((S_D2 / S_128 - 1).numerator) / (S_D2 / S_128 - 1).denominator) / rs
    v["S_D2"] = S_D2
    # AN-4: G's printed relative uncertainty, exact ratio of the printed numbers
    v["G_ratio"] = G_u / G_val
    # MU: lambda_mu = 1/tau, in s-1 (tau in us: 1e6 / tau)
    lam = Fr(10 ** 6) / tau_mu
    v["lam_frac"] = lam
    v["lam"] = lam
    for tag, d in (("stat", dtau_stat), ("syst", dtau_syst), ("comb", dtau_comb)):
        v["dlam_" + tag] = Fr(10 ** 6) * d / tau_mu ** 2                      # the derivative form, as carried
        v["dlam_" + tag + "_up"] = Fr(10 ** 6) / (tau_mu - d) - lam             # exact images of tau -/+ d
        v["dlam_" + tag + "_down"] = lam - Fr(10 ** 6) / (tau_mu + d)
    v["lam_avg"] = Fr(10 ** 6) / tau_avg
    return v


V = ev()

# ---------------------------------------------------------------- 2. strings for the page ({{V:key}})
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def p10(k):
    return "10" + str(k).translate(SUP)


S = {
    "h": "6.62607015 × 10⁻³⁴ J s",
    "hbar": show(V["hbar"]) + " × 10⁻³⁴ J s",
    "e": "1.602176634 × 10⁻¹⁹ C",
    "dnu": "9 192 631 770 Hz",
    "kappaQ": show(V["kappaQ"]) + " × 10¹⁵ C J⁻¹ s⁻¹",
    "he": show(V["he"]) + " × 10⁻¹⁵ V s",
    "he_frac": frac(V["he_frac"]) + " × 10⁻¹⁵ V s",
    "below128_frac": frac(V["below128_frac"]),
    "below128_pct": show(V["below128_pct"]) + " %",
    "below128_of_max": show(V["below128_of_max"]),
    "belowD2_pct_frac": frac(V["belowD2_pct"]) + " %",
    "belowD2_pct": show(V["belowD2_pct"]) + " %",
    "belowD2_of_max": show(V["belowD2_of_max"]),
    "kappa_i_128": show(V["kappa_i_128"]) + " × 10¹⁵ C J⁻¹ s⁻¹",
    "kappa_i_128_max": show(V["kappa_i_128_max"]) + " × 10¹⁵ C J⁻¹ s⁻¹",
    "kappa_i_D2": show(V["kappa_i_D2"]) + " × 10¹⁵ C J⁻¹ s⁻¹",
    "e_i_128_frac": frac(V["e_i_128"]) + " × 10⁻¹⁹ C",
    "e_i_128": show(V["e_i_128"]) + " × 10⁻¹⁹ C",
    "hP": "6.569024 × 10⁻²⁷ erg s",
    "sP": show(V["sP"]) + " × 10⁻²⁷ erg s",
    "sP_below_frac": frac(V["sP_below_frac"]) + " %",
    "sP_below_pct": show(V["sP_below_frac"]) + " %",
    "sP_hbar_minus": show(V["sP_hbar_minus"]) + " × 10⁻²⁷ erg s",
    "sP_bound": show(V["sP_bound"]) + " × 10⁻²⁷ erg s",
    "sP_of_bound": show(V["sP_of_bound"]),
    "A_frac": frac(V["A"]),
    "A": show(V["A"]),
    "uA": show(V["uA"]),
    "Delta": show(V["Delta"]) + " × 10⁻¹⁰ statC",
    "r_s": show(V["r_s"]),
    "S_D2_frac": frac(S_D2) + " × 10⁻¹⁵ V s",
    "S_D2": show(V["S_D2"]) + " × 10⁻¹⁵ V s",
    "change_frac": "−" + frac(-V["change_frac"]),
    "change_pct": "−" + show(-V["change_pct"]) + " %",
    "change_of_r": show(V["change_of_r"]),
    "ratio_128_display": show(V["ratio_128_display"]),
    "G": "6.674 30 × 10⁻¹¹ m³ kg⁻¹ s⁻²",
    "G_u": "0.000 15 × 10⁻¹¹ m³ kg⁻¹ s⁻²",
    "G_ratio_frac": frac(V["G_ratio"]),
    "G_ratio": show(V["G_ratio"]),
    "tau_mu": "2.1969803 ± 0.0000021 ± 0.0000007 μs",
    "lam_frac": "10¹³/21969803 s⁻¹",
    "lam": show(V["lam"]) + " s⁻¹",
    "lam_avg": show(V["lam_avg"]) + " s⁻¹",
}
for tag in ("D2", "128"):
    for k in ("s", "us", "twopi", "utwopi", "diff"):
        S["%s_%s" % (k, tag)] = show(V["%s_%s" % (k, tag)]) + " × 10⁻²⁷ erg s"
    for k in ("pct", "upct"):
        S["%s_%s" % (k, tag)] = show(V["%s_%s" % (k, tag)]) + " %"
    S["ratio_%s" % tag] = show(V["ratio_%s" % tag])
for tag in ("stat", "syst", "comb"):
    for suf in ("", "_up", "_down"):
        S["dlam_%s%s" % (tag, suf)] = show(V["dlam_%s%s" % (tag, suf)]) + " s⁻¹"

# ---------------------------------------------------------------- 3. the anchors table (SPEC T.2)
# Fields: id, fixes, value, fixed_by, tested_by, state. HTML allowed; {{V:key}} filled from S;
# {{L:name}} and {{R:path|text}} filled by build.py.
ANCHOR_ROWS = [
    dict(id="AN-1", fixes="the one unit s = s* = s<sub>Q</sub> = s<sub>S</sub> = ħ of every internal space "
         "(registry 3.1)",
         value="h = {{V:h}} exactly; ħ = h/(2π), exact: {{V:hbar}} (40 significant digits shown); uncertainty "
         "zero by the SI's definition; unit J s",
         fixed_by="the unit: the standing-wave axiom (AXIOM; one unit, the author's word of 2 December 2026, "
         "“merge”); Planck's action OBSERVED, used as the anchor; the number: the SI's defining h (DEFINITION, "
         "IMPORT; BIPM, 26th CGPM 2018, Resolution 1)",
         tested_by="Millikan's two routes (<a href=\"#p3-3\">3.3</a>); DO-19, the spin action unit against ħ "
         "(none on file)",
         state="FIXED"),
    dict(id="AN-2", fixes="C, the unit of every speed (registry 3.2); κ = 1/C²",
         value="exact by the SI's definition of the metre (DEFINITION, IMPORT); read at the BIPM, NIST SP 330 "
         "and NIST CODATA (candidate 2, [C8]); carried in the data companion as Document 6's reference "
         "section 4 holds it, not printed on this page",
         fixed_by="the author's anchor; light at the one speed that composition leaves unchanged (O-LIGHT, "
         "SR-L17)",
         tested_by="Bertozzi 1964; Ives and Stilwell 1938; Alväger and others 1964 (named from memory, to "
         "read); deciding: SPEED-2 (DO-5)",
         state="FIXED"),
    dict(id="AN-3", fixes="one registered vibration, “what small is” (registry 3.3); with AN-1 and AN-2 the "
         "unit of length",
         value="NOT YET REGISTERED. Beside it, carried wherever a unit is used and not its value: "
         "Δν<sub>Cs</sub> = {{V:dnu}} exactly (the second); the metre through C (DEFINITION, IMPORT)",
         fixed_by="the author's anchor",
         tested_by="candidate: SPEED-3 (a), a same-tag size and rate pair on the rulers and clock of C (DO-12)",
         state="NOT FIXED (A7, with the author)"),
    dict(id="AN-4", fixes="G",
         value="{{V:G}}, standard uncertainty {{V:G_u}}, as printed: “6.674 30(15) x 10-11 m3 kg-1 s-2”; "
         "relative “2.2 x 10-5” as printed (the ratio of the printed numbers is {{V:G_ratio_frac}} exactly "
         "= {{V:G_ratio}})",
         fixed_by="laboratory readings OBSERVED, joined by CODATA's least-squares adjustment with an expansion "
         "factor of 3.9 (IMPORT); the author's “yes” of 3 December 2026; NIST, CODATA 2022",
         tested_by="no reading outside the adjustment on file: TWO (DO-3) not made; TOR (Lee 2020, Li 2018; "
         "not on disk): whether each lies inside the adjustment is to read; Cavendish 1798: history",
         state="FIXED; GR1 flag (<a href=\"#E1\">E1</a>)"),
    dict(id="AN-5", fixes="G𝓜 of N bodies; L = 2G𝓜/C²",
         value="none for a named arrangement",
         fixed_by="from every origin along every direction, r² · g → G𝓜 as r → ∞ (A4, OBSERVED); an orbit of "
         "finite size fixes G𝓜 only through Document 6's result 6.5, not yet derived",
         tested_by="SURF (DO-2), not made",
         state="NAMED, no value; GR1 flag"),
    dict(id="AN-6", fixes="α in K = αħC/d",
         value="none",
         fixed_by="not fixed; the reading that would fix it, DO-18: a calibrated force between registered "
         "charges, each a registered whole number of units, at a registered separation; the conventional α "
         "with the Hall value is L15 (IMPORT), not this anchor",
         tested_by="none named",
         state="NOT FIXED"),
    dict(id="AN-7", fixes="κ<sub>Q</sub>, with e = κ<sub>Q</sub> s*",
         value="2πe/h exactly: {{V:kappaQ}} (40 shown)",
         fixed_by="the SI's defining e = {{V:e}} and h (DEFINITION, IMPORT), on AN-7's relation e = "
         "κ<sub>Q</sub> s* (IMPORT) (<a href=\"#p3-7\">3.7</a>)",
         tested_by="Millikan 1916's sodium slope through L5 (<a href=\"#p3-7\">3.7</a>); DO-16",
         state="FIXED"),
    dict(id="AN-8", fixes="the unit of charge, e = q<sub>p</sub> &gt; 0, Q = q/e",
         value="a unit, by convention",
         fixed_by="charge readings against the proton's (OBSERVED; the reference UNTRACED, QS-10B; IMPORT, "
         "AS-P02)",
         tested_by="neutrality bounds (OC-5); |q(p̄)|/E(p̄) against q(p)/E(p): 1.000000000003 ± 0.000000000016 "
         "(OC-8, listing level)",
         state="FIXED"),
    dict(id="AN-9", fixes="λ<sub>G</sub> (registry 3.5)",
         value="none",
         fixed_by="not fixed",
         tested_by="DO-6: two bodies with different s<sub>G</sub> let go together in an independently measured "
         "varying tide, their difference of fall read; a receiver turned at a measured tide, "
         "(ω<sub>45°</sub>/ω<sub>⊥</sub>)² = 1 + λ<sub>G</sub>χ/2; ALPHA-g 2023 (named, not on disk)",
         state="NOT FIXED; GR1 flag"),
    dict(id="AN-10", fixes="c/a of the spin readout",
         value="LH2: 3.047653115850069760472466749395722403991 ± 0.09182380443658743698060407621892937708300 "
         "at 193.15 MeV (point errors through the full a–c covariance; 40 shown); a ratio, no unit",
         fixed_by="Pavan and others, Table VI (π⁺p elastic: 107 values in 18 sets; OBSERVED after the "
         "publication's corrections, IMPORT); the three-point quadratic of the delta-spin reduction (UNTRACED "
         "as physics)",
         tested_by="CH2: 2.952600301274255515568436530936736968201 ± 0.1162029144937880387877319152344937594830; "
         "another reduction (a quadratic through all six points of each set, each point taken with the inverse "
         "square of its point error) moves the value in the second decimal",
         state="FIXED"),
    dict(id="AN-11", fixes="the constants not yet fixed",
         value="none",
         fixed_by="each by its named reading, once read",
         tested_by="none named",
         state="the 22 of the 27 and every NOT FIXED row of the objects' constants (<a href=\"#p3-8\">3.8</a>); "
         "κ<sub>Q</sub> out"),
    dict(id="MU", fixes="λ<sub>μ</sub> (the Collapse's TM-10)",
         value="τ = {{V:tau_mu}}, TISHCHENKO 13 with the two uncertainties the PDG RPP 2026 listing on file "
         "prints, positive muons only; λ<sub>μ</sub> = {{V:lam_frac}} exactly = {{V:lam}}; δλ = δτ/τ² = "
         "{{V:dlam_stat}} and {{V:dlam_syst}} for the two printed uncertainties, and {{V:dlam_comb}} for "
         "MuLan's combined 2.2 ps (40 shown each; the exact images of τ ∓ δτ in <a href=\"#p3-8\">3.8</a>)",
         fixed_by="MuLan's evaluated mean (TISHCHENKO 13), IMPORT; the readings OBSERVED; positive muons only, "
         "so no pairing of particle and antiparticle enters; arXiv 1211.0960, Phys. Rev. D 87, 052003. Second "
         "reading, never the anchor: the listing's OUR AVERAGE, 2.1969811 ± 0.0000022 μs, pools both signs "
         "(the CPT pairing, IMPORT)",
         tested_by="the storage-ring curves (Bailey and others 1977; IMPORT, not yet read at the source) read "
         "through collapse-decay's D-5, S<sub>A</sub>(t) = S(∫₀ᵗ f/γ dt′): they test the stopped anchor "
         "together with the premise of sameness (collapse-decay E2)",
         state="FIXED; an entry the anchors file lacks"),
    dict(id="TAU", fixes="λ<sub>τ</sub> = r<sub>τ</sub> p<sub>τ</sub>, the tau's Collapse constant",
         value="none",
         fixed_by="not fixed: every listed tau rest energy and mean life pools both signs (the CPT pairing, "
         "IMPORT), so each stands as a reading, never the anchor; each mean life is read in flight through a "
         "moving-clock conversion (IMPORT; collapse-decay's D-5 is the theory's own statement)",
         tested_by="none named; the reading that would fix it: a single-sign own-clock mean read at its source",
         state="NOT FIXED"),
    dict(id="W", fixes="λ<sub>W</sub> = r<sub>W</sub> p<sub>W</sub>, the W's Collapse constant",
         value="none",
         fixed_by="not fixed: no survival reading is on file; the width is a constant of the line model "
         "(IMPORT) and bears on survival only through LT-P15 (IMPORT); one node for both signs (IMPORT)",
         tested_by="none named",
         state="NOT FIXED"),
    dict(id="Z", fixes="λ<sub>Z</sub> = r<sub>Z</sub> p<sub>Z</sub>, the Z's Collapse constant",
         value="none",
         fixed_by="not fixed: no survival reading is on file (CEN-0006: lifetime NOT-GIVEN); the width, the "
         "listing's OUR EVALUATION (IMPORT), bears on survival only through LT-P15 (IMPORT)",
         tested_by="none named",
         state="NOT FIXED"),
    dict(id="CA-1", fixes="the range of the overlap between particles",
         value="λ<sub>meas</sub> = 5.576 712 99 (99) × 10⁻¹³ m",
         fixed_by="Dewey and Kessler 2000 (GAMS4), OBSERVED through λ = 2d sin θ with the optically calibrated "
         "silicon spacing (IMPORT)",
         tested_by="NN (not on disk); a photodisintegration threshold (not on disk)",
         state="NOT PLACED"),
    dict(id="CA-2", fixes="p, the odds per attempt",
         value="none",
         fixed_by="decay-time bins of one nuclide (not on disk)",
         tested_by="another nuclide",
         state="NOT PLACED"),
]

# ---------------------------------------------------------------- 4. checks against the carriers
CARRIED = [
    ("hbar", "1.0545718176461563912624280033", "ANCHORS_v0.2.md:85 (29 digits)"),
    ("kappaQ", "1.519267447878626201250234970894513035663", "SPEC T.2 AN-7; E18"),
    ("he", "4.135667696923858646162230824294994680343", "SPEC T.4.2"),
    ("below128_pct", "0.1854040867345782628033299647453928630683", "SPEC T.4.2"),
    ("below128_of_max", "0.3714969439853995233638965259202849003436", "SPEC T.4.2"),
    ("belowD2_pct", "0.1996405869686177580540800425528400258158", "d2_slope_route_output.txt"),
    ("kappa_i_128", "1.522089463948543235689265205077278529165", "SPEC T.4.2 (i)"),
    ("kappa_i_128_max", "0.007610447319742716178446326025386392645826", "candidate 2 AN-7"),
    ("kappa_i_D2", "1.522306589689744755221225219374286969138", "d2_slope_route_output.txt"),
    ("e_i_128", "1.605152652616279069767441860465116279070", "candidate 2 AN-7"),
    ("sP", "1.045492640889294666153855894804367784549", "SPEC T.4.1"),
    ("sP_below_frac", "0.8609348936639314028391323324580256669936", "SPEC T.4.1"),
    ("sP_hbar_minus", "0.009079176756861725108572108497912960173772", "candidate 2 AN-1 [C5]"),
    ("sP_bound", "0.005227463204446473330769279474021838922745", "candidate 2 AN-1 [C5]"),
    ("sP_of_bound", "1.736822699993180113210120711996180863398", "SPEC T.4.1"),
    ("A", "61.13170983780985660248413171000195440436", "candidate 2 AN-1 [E19]"),
    ("uA", "0.02816461674033047724736815736793307217631", "candidate 2 AN-1 [E19]"),
    ("Delta", "4.775762954378436312910875832669883836801", "candidate 2 AN-1 [E19]"),
    ("s_D2", "1.045729549865021067648006014842816896437", "SPEC T.4.1 (D2)"),
    ("us_D2", "0.005677607719765726558677143516056842481571", "SPEC T.4.1 (D2)"),
    ("pct_D2", "0.8384699489572549851690060449709549546892", "SPEC T.4.1 (D2)"),
    ("upct_D2", "0.5383803762590923997901899539032738063294", "SPEC T.4.1 (D2)"),
    ("diff_D2", "0.008842267781135323614421988459463848285856", "SPEC T.4.1 (D2)"),
    ("ratio_D2", "1.557393222210882065674347774149228421696", "SPEC T.4.1 (D2)"),
    ("twopi_D2", "6.570512542995423091168329563402483977577", "SPEC T.4.1 (D2)"),
    ("utwopi_D2", "0.03567346140476140816341643916388358555396", "SPEC T.4.1 (D2)"),
    ("s_128", "1.045878722964887193548592731508594326100", "SPEC T.4.1 (printed 4.128)"),
    ("us_128", "0.005678417629310207367132657055788486927536", "SPEC T.4.1 (printed 4.128)"),
    ("pct_128", "0.8243245775970487338507102018266414001414", "SPEC T.4.1 (printed 4.128)"),
    ("upct_128", "0.5384571761062842730520944555965618514269", "SPEC T.4.1 (printed 4.128)"),
    ("diff_128", "0.008693094681269197713835271793686418622812", "SPEC T.4.1 (printed 4.128)"),
    ("ratio_128", "1.530900903871207845446124282280989936453", "SPEC T.4.1 (printed 4.128)"),
    ("ratio_128_display", "1.530474415716408048210435174944792011058", "SPEC T.4.1 (queue D3)"),
    ("twopi_128", "6.571449825224728366565365145753760159438", "SPEC T.4.1 (printed 4.128)"),
    ("utwopi_128", "0.03567855021651143449084932467208878926368", "SPEC T.4.1 (printed 4.128)"),
    ("change_of_r", "0.02627018821161396029251312654930553567527", "SPEC T.4.1"),
    ("S_D2", "4.127411225658648339060710194730813287514", "SPEC T.4.1 (D2)"),
    ("G_ratio", "0.00002247426696432584690529343901233088114109", "candidate 2 AN-4"),
    ("lam", "455170.2170474628288656024817336778122225", "SPEC T.2 MU"),
    ("dlam_stat", "0.4350778456227722845843293231353614803316", "SPEC T.2 MU"),
    ("dlam_syst", "0.1450259485409240948614431077117871601105", "SPEC T.2 MU"),
    ("dlam_comb", "0.4557958382714757267073926242370453603474", "SPEC T.2 MU; candidate 2"),
]
EXACT = [
    ("he_frac", "1104345025/267029439", "SPEC T.4.2"),
    ("below128_frac", "255937601/138043128125", "SPEC T.4.2"),
    ("sP_below_frac", "16298900/18931629", "SPEC T.4.1"),
    ("change_frac", "-257/1801872", "SPEC T.4.1"),
    ("e_i_128", "44173801/27520000", "candidate 2 AN-7"),
    ("G_ratio", "3/133486", "candidate 2 AN-4"),
    ("lam_frac", "10000000000000/21969803", "SPEC T.2 MU"),
    ("belowD2_pct", "64157377901/321364402275", "d2_slope_route_output.txt"),
]


def agree(full, carried):
    """Does the full value give the carried digits, rounded or cut at the carried length?"""
    s = carried.strip()
    neg = s.startswith("-")
    digits = re.sub(r"[^0-9]", "", s).lstrip("0")
    n = len(digits)
    x = full if isinstance(full, mp.mpf) else (mp.mpf(full.numerator) / full.denominator
                                               if isinstance(full, Fr) else mp.mpf(full))
    rounded = show(x, n)
    cut = mp.nstr(x, n + 6, strip_zeros=False, min_fixed=-mp.inf, max_fixed=mp.inf)
    rd = re.sub(r"[^0-9]", "", rounded).lstrip("0")[:n]
    cd = re.sub(r"[^0-9]", "", cut).lstrip("0")[:n]
    return digits in (rd, cd) and (x < 0) == neg


def checks():
    out = []
    bad = 0
    for key, carried, where in CARRIED:
        ok = agree(V[key], carried)
        bad += 0 if ok else 1
        out.append("%s %-18s %s  (carried %s: %s)" % ("AGREE  " if ok else "DIFFERS", key, show(V[key]), where,
                                                       carried))
    for key, carried, where in EXACT:
        x = V[key]
        mine = frac(x) if isinstance(x, Fr) else "?"
        ok = mine == carried
        bad += 0 if ok else 1
        out.append("%s %-18s %s  (carried %s: %s)" % ("AGREE  " if ok else "DIFFERS", key, mine, where, carried))
    # D2's two inputs
    ok = (S_fig6 + S_tab2) / 2 == S_D2
    bad += 0 if ok else 1
    out.append("%s D2 slope = mean of 400/97 and 1859/450: %s" % ("AGREE  " if ok else "DIFFERS", frac((S_fig6 + S_tab2) / 2)))
    ok = e_1913 * S_128 / 3 == Fr(6569024, 1000000)
    bad += 0 if ok else 1
    out.append("%s published-charge product 4.774 x 4.128 / 3 = 6.569024 exactly" % ("AGREE  " if ok else "DIFFERS"))
    return bad, out


def plain(s):
    s = re.sub(r"<sub>(.*?)</sub>", r"_\1", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\{\{V:([^}]+)\}\}", lambda m: S[m.group(1)], s)
    return s.replace("&gt;", ">").replace("&lt;", "<").replace("&amp;", "&")


def companion():
    return {
        "title": "The anchors: data companion of lib-anchors.html",
        "written": "Sunday 6 December 2026, by BUILD-lib-anchors (first pass), from tools/values.py",
        "how_to_read": ("Every number the anchors page carries, as its source prints it, with its uncertainty, "
                        "its kind and its unit; exact values as exact rationals; evaluations with mpmath at 120 "
                        "digits, 40 significant digits shown. A display is never a stored value: the value is "
                        "the exact expression or the source's printed digits. C's value is held here and not "
                        "printed on the page (the author, 3 December 2026)."),
        "defined_exact": {
            "h": {"value": "6.62607015e-34", "unit": "J s", "uncertainty": "0 (exact by definition)",
                  "source": "SI defining value; BIPM, 26th CGPM (2018), Resolution 1; Document 6 reference section 4"},
            "e": {"value": "1.602176634e-19", "unit": "C", "uncertainty": "0 (exact by definition)",
                  "source": "SI defining value; on file in Patterns/Finite/Numerics.lean q_si_values (IMPORT); "
                            "its reading at the BIPM's page owed (list (a) a1)"},
            "C": {"value": str(C_SI), "unit": "m s-1", "uncertainty": "0 (exact by definition)",
                  "source": "SI definition of the metre; NIST CODATA 2022 'speed of light in vacuum' "
                            "\"299 792 458 m s-1\" \"(exact)\"; BIPM 26th CGPM (2018) Resolution 1; Document 6 "
                            "reference section 4. Not printed on the page (the author, 3 December 2026)."},
            "delta_nu_Cs": {"value": str(dnu_Cs), "unit": "Hz", "uncertainty": "0 (exact by definition)",
                            "source": "SI definition of the second; Document 6 reference section 4"},
        },
        "observed": {
            "G": {"value": "6.67430e-11", "printed": "6.674 30(15) x 10-11 m3 kg-1 s-2",
                  "standard_uncertainty": "0.00015e-11", "relative_printed": "2.2 x 10-5",
                  "relative_exact": frac(V["G_ratio"]), "unit": "m3 kg-1 s-2",
                  "source": "NIST, CODATA 2022, https://physics.nist.gov/cgi-bin/cuu/Value?bg (read 3 December "
                            "2026, again 4 December 2026)",
                  "decision": "the author's yes of 3 December 2026: carried exactly as CODATA 2022 prints it"},
            "tau_mu_TISHCHENKO13": {"value": "2.1969803", "unit": "us", "stat": "0.0000021",
                                    "syst": "0.0000007", "combined_by_MuLan": "0.0000022",
                                    "source": "PDG RPP 2026 listing on file; MuLan, Phys. Rev. D 87, 052003"},
            "c_over_a_LH2": {"value": "3.047653115850069760472466749395722403991",
                             "uncertainty": "0.09182380443658743698060407621892937708300",
                             "kind": "point errors through the full a-c covariance", "unit": "none",
                             "source": "Pavan and others, Table VI, CSV on disk; three-point reduction (UNTRACED)"},
            "c_over_a_CH2": {"value": "2.952600301274255515568436530936736968201",
                             "uncertainty": "0.1162029144937880387877319152344937594830"},
            "CA-1_lambda_meas": {"value": "5.57671299e-13", "uncertainty": "0.00000099e-13", "unit": "m",
                                 "source": "Dewey and Kessler 2000 (GAMS4), as OBSERVATIONS_v0.1.md:132 holds it"},
            "OC-8_charge_ratio": {"value": "1.000000000003", "uncertainty": "0.000000000016",
                                  "source": "S016CMR, listing level (OBSERVATIONS_v0.1.md:152)"},
            "Millikan_1913_e": {"value": "4.774e-10", "unit": "esu", "uncertainty": "0.009e-10",
                                "kind": "maximum (2 parts in 1,000), Millikan's estimate"},
            "Millikan_1916_slopes": {"fig6": "4.124e-15 V s", "table2_mean": "4.131e-15 V s",
                                     "sodium_printed": "4.128e-15 V s",
                                     "fig6_exact_from_box": "400/97 e-15 V s",
                                     "table2_exact_mean": "1859/450 e-15 V s",
                                     "D2_mean": frac(S_D2) + " e-15 V s",
                                     "kind": "maximum, 0.5 per cent (his estimate)"},
        },
        "evaluations_40_digits": {k: S[k] for k in sorted(S)},
        "anchor_rows": [{k: plain(v) for k, v in r.items()} for r in ANCHOR_ROWS],
    }


def main():
    bad, out = checks()
    for line in out:
        print(line)
    print("DIFFERS:", bad)
    with open(os.path.join(ART, "reviews", "CHECKS_values.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("values.py: every evaluation recomputed at 120 digits against the digits its carrier prints\n")
        fh.write("\n".join(out) + "\nDIFFERS: %d\n" % bad)
    return bad


if __name__ == "__main__":
    import sys
    sys.exit(1 if main() else 0)
