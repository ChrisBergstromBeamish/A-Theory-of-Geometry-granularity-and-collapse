"""Build ANCHORS_candidate.json and ANCHORS_candidate.md from the files on file (LIB-ANCHORS, 4 December 2026).

Read only on every source. Writes only the two outputs beside this script.
Every quoted string is checked, character for character, against the line it is cited at.
Every value of a fixed row is copied from its line by this script, never retyped.
Run: python -I -B -X utf8 ANCHORS_candidate_build.py
"""
import json
import os
import re
import sys
from decimal import Decimal, getcontext, ROUND_HALF_EVEN, ROUND_DOWN
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
AX = r"LEAN\patterns\reports\unified\axioms_premises"
GRD = r"GR"
SITE = r"SITES\general-relativity"
SP = SITE + r"\Internal-Spaces"

SRC = {
    "AN2": (AX + r"\ANCHORS_v0.2.md", "whole"),
    "OBS": (AX + r"\OBSERVATIONS_v0.1.md", "whole"),
    "GEO": (AX + r"\OBJECT_GEOMETRY_v0.1.md", "Layer 3 (lines 429 to 637)"),
    "GRN": (AX + r"\OBJECT_GRANULARITY_v0.1.md", "Layer 3 (lines 258 to 461)"),
    "COL": (AX + r"\OBJECT_COLLAPSE_v0.1.md", "Layer 3 (lines 298 to 498)"),
    "AXGR": (GRD + r"\AXIOMS_GR_v0.4.html", "section 5 (lines 93 to 99)"),
    "CONST6": (GRD + r"\doc6\reference\CONSTANTS.md", "whole"),
    "SUM-Q": (SP + r"\Electric-Charge\Summary.html", "section 4 (lines 188 to 200)"),
    "SUM-S": (SP + r"\Spin-from-Internal-Geometry\Summary.html", "section 4 (lines 216 to 226)"),
    "SUM-C": (SP + r"\Color\Summary.html", "section 4 (lines 198 to 208)"),
    "SUM-F": (SP + r"\Flavor\Summary.html", "section 4 (lines 191 to 201)"),
    "SUM-I": (SP + r"\Inertia\Summary.html", "section 4 (lines 199 to 210)"),
    "SUM-G": (SP + r"\Gravitational-Coupling\Summary.html", "section 4 (lines 196 to 209)"),
    "SUM-E": (SP + r"\Charge-Coupling\Summary.html", "section 4 (lines 194 to 206)"),
    "PAT-Q": (SP + r"\Electric-Charge\Patterns.html", "section A (line 109)"),
    "PAT-S": (SP + r"\Spin-from-Internal-Geometry\Patterns.html", "section A (line 114)"),
    "PAT-C": (SP + r"\Color\Patterns.html", "section A (line 128)"),
    "PAT-F": (SP + r"\Flavor\Patterns.html", "section A (line 108)"),
    "PAT-I": (SP + r"\Inertia\Patterns.html", "section A (lines 93 to 96)"),
    "PAT-G": (SP + r"\Gravitational-Coupling\Patterns.html", "section A (lines 113 to 116)"),
    "PAT-E": (SP + r"\Charge-Coupling\Patterns.html", "section A (line 113)"),
    "FU": (SITE + r"\Relativity\The-Fundamental-Units-of-Distance-and-Velocity\The-Fundamental-Units-of-Distance-and-Velocity.html", "whole (its index.html is the same file, byte for byte)"),
    "MCS": (SITE + r"\Bridge\Minimum-Collapse-Step\Minimum-Collapse-Step.html", "section 3.1 and section 6.1 (lines 78 to 88, 278 to 287); the rest by search (its index.html is the same file, byte for byte)"),
}

SHORT = {
    "AN2": "ANCHORS_v0.2.md", "OBS": "OBSERVATIONS_v0.1.md", "GEO": "OBJECT_GEOMETRY_v0.1.md",
    "GRN": "OBJECT_GRANULARITY_v0.1.md", "COL": "OBJECT_COLLAPSE_v0.1.md", "AXGR": "AXIOMS_GR_v0.4.html",
    "CONST6": "doc6\\reference\\CONSTANTS.md",
    "SUM-Q": "Electric-Charge\\Summary.html", "SUM-S": "Spin-from-Internal-Geometry\\Summary.html",
    "SUM-C": "Color\\Summary.html", "SUM-F": "Flavor\\Summary.html", "SUM-I": "Inertia\\Summary.html",
    "SUM-G": "Gravitational-Coupling\\Summary.html", "SUM-E": "Charge-Coupling\\Summary.html",
    "PAT-Q": "Electric-Charge\\Patterns.html", "PAT-S": "Spin-from-Internal-Geometry\\Patterns.html",
    "PAT-C": "Color\\Patterns.html", "PAT-F": "Flavor\\Patterns.html", "PAT-I": "Inertia\\Patterns.html",
    "PAT-G": "Gravitational-Coupling\\Patterns.html", "PAT-E": "Charge-Coupling\\Patterns.html",
    "FU": "The-Fundamental-Units-of-Distance-and-Velocity.html", "MCS": "Minimum-Collapse-Step.html",
}

FAILS = []


# ---------------------------------------------------------------- reading
class _Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        if tag == "sub":
            self.parts.append("_")
        elif tag == "sup":
            self.parts.append("^")
        elif tag in ("br", "p", "li", "tr", "td", "th", "div", "h2", "h3", "table"):
            self.parts.append(" ")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip -= 1

    def handle_data(self, d):
        if not self.skip:
            self.parts.append(d)


def html_text(s):
    p = _Text()
    p.feed(s)
    return re.sub(r"\s+", " ", "".join(p.parts)).strip()


_CACHE = {}


def lines(key):
    if key not in _CACHE:
        with open(SRC[key][0], encoding="utf-8") as fh:
            _CACHE[key] = fh.read().split("\n")
    return _CACHE[key]


def text(key, n):
    raw = lines(key)[n - 1]
    return html_text(raw) if SRC[key][0].endswith(".html") else raw


def Q(key, n, quote):
    """A quotation, checked against its line."""
    if quote not in text(key, n):
        FAILS.append(f"QUOTE NOT FOUND {key}:{n}: {quote[:90]}")
    return {"quote": quote, "at": f"{SHORT[key]}:{n}"}


def at(key, n):
    return f"{SHORT[key]}:{n}"


def split_md_row(ln):
    s = ln.strip()
    assert s.startswith("|") and s.endswith("|"), ln[:60]
    return [c.strip() for c in re.split(r"(?<= )\|(?= )", s[1:-1])]


# ---------------------------------------------------------------- Layer 3
SPACES = [("M3", "M³"), ("time (1)", "M¹"), ("electric charge", "K_Q"), ("spin", "K_S"), ("colour", "K_C"),
          ("flavour", "K_F"), ("inertia", "K_I"), ("gravitational coupling", "K_G"), ("charge coupling", "K_E"),
          ("no single space", "no single space (K-X)")]
OBJECTS = [("GEO", "the Geometry"), ("GRN", "Granularity"), ("COL", "the Collapse")]


def norm_state(s):
    t = s.strip()
    if t.startswith("a pointer") or t.startswith("held by"):
        return "POINTER"
    if t.startswith("NOT FIXED"):
        return "NOT FIXED"
    if t.startswith("FREE BY RESULT"):
        return "FREE BY RESULT"
    if t.startswith("FIXED") or "counted FIXED" in t:
        return "FIXED"
    raise ValueError(t)


KIND_WORDS = ("choice", "number", "function", "convention", "discrete", "zero", "law", "relation", "identification",
              "list", "definition", "existence", "preparation data", "normalization")


def kind_of(item):
    """The kind the row names: the first group in parentheses that holds a kind word."""
    for g in re.findall(r"\(([^()]*)\)", item):
        if any(k in g for k in KIND_WORDS):
            return g
    return ""


def parse_layer3():
    rows = []
    for key, objname in OBJECTS:
        sec = None
        for n, ln in enumerate(lines(key), 1):
            m = re.match(r"## Layer 3\. Constants of (.*)$", ln)
            if m:
                sec = m.group(1)
                continue
            if ln.startswith("## ") or ln.startswith("---"):
                sec = None
                continue
            if sec and ln.startswith("| ") and not ln.startswith("|---"):
                c = split_md_row(ln)
                if c[0] in ("Row", "ID"):
                    continue
                if len(c) != 5:
                    FAILS.append(f"ROW WITH {len(c)} CELLS {key}:{n}")
                    continue
                sym = dict(SPACES)[sec]
                rows.append({
                    "id": f"{key}:{c[0]}", "object": objname, "object_key": key, "space": sym,
                    "space_heading_on_file": f"Layer 3. Constants of {sec}", "row": c[0],
                    "symbol_and_name": c[1], "kind": kind_of(c[1]), "state_on_file": c[2],
                    "state": norm_state(c[2]), "file": SHORT[key], "line": n,
                    "column_4": c[3], "column_5": c[4],
                })
    return rows


# ---------------------------------------------------------------- the fixed rows: values, anchors
# Each entry: value / uncertainty / unit / anchor. A dict with "quote" is the file's words (checked);
# a plain string is this file's words. Rows not listed here are fixed rows that are not numbers.
def L3(rid):
    for r in ROWS:
        if r["id"] == rid:
            return r["object_key"], r["line"]
    raise KeyError(rid)


def q(rid, s):
    k, n = L3(rid)
    return Q(k, n, s)


FIXED_DETAIL = {}


def fd(rid, **kw):
    FIXED_DETAIL[rid] = kw


def build_fixed_detail():
    fd("GEO:M3-a", value=q("GEO:M3-a", "3, exact"), uncertainty="exact (a whole number)", unit="none (a number of dimensions)",
       anchor="none: no observation; the row names the axiom A1", fixed_by=q("GEO:M3-a", "A1; CB-0's ℝ³"))
    fd("GEO:M3-f", value=q("GEO:M3-f", "B(r) = 1/√(1 − L/r), r > L; sideways rulers A's (premise 4). The local factor: w = 1/f, f = √(1 − L/r) for r > L"),
       uncertainty="not a number (a function); L per named body is row 1-k, NOT FIXED on file",
       unit="none stated in the row", anchor="none for the function's form; L per body: AN-5",
       fixed_by=q("GEO:M3-f", "(L per body: row 1-k)"))
    fd("GEO:1-a", value=q("GEO:1-a", "1, exact"), uncertainty="exact (a whole number)", unit="none (a number of dimensions)",
       anchor="none: no observation; the row names the axiom A1", fixed_by=q("GEO:1-a", "A1; CB-0's t ∈ ℝ"))
    fd("GEO:1-c", value=q("GEO:1-c", "κ = 1/C² > 0"), uncertainty="none stated in the row; exact once C is (C is exact by the SI definition, AN-2)",
       unit="not stated in the row", anchor="AN-2 (C), by the row's citation of registry 3.2; the sign κ > 0 from O-MOTION",
       fixed_by=q("GEO:1-c", "SR-L5, SR-L6, SR-L11 with O-MOTION, OBSERVED; registry 3.2, `hκc`"),
       anchor_source=[Q("AN2", 86, "**C, the unit of every speed** (registry 3.2)"),
                      Q("AN2", 108, "O-MOTION: the energy of motion is not zero. It fixes the sign κ > 0, not its value;")])
    fd("GEO:1-h", value=q("GEO:1-h", "λ = 1"), uncertainty="exact", unit="none (a scale factor)",
       anchor="none: no observation; derived", fixed_by=q("GEO:1-h", "by L-7 with L-4 (`scale_closed_by_unmarked`)"))
    fd("GEO:1-i", value=q("GEO:1-i", "n = 1"), uncertainty="exact", unit="none (a power)",
       anchor="none: no observation fixes it on file; the row names A3, and the observation that would fix n alone, SURF, not yet made",
       fixed_by=q("GEO:1-i", "n = 1, by A3 (`update_power_forces_one`, `countCloses_power_iff`)"),
       test=q("GEO:1-i", "The observation that would fix n alone: SURF, \"at L/R = 0.3445 the surface redshift is 20.8% for n = 0 and 23.5% for n = 1\" (the source gives these digits); not yet made"))
    fd("GEO:1-j", value=q("GEO:1-j", "f(r) = √(1 − L/r), r > L (OB-6)"), uncertainty="not a number (a function); L per named body is row 1-k, NOT FIXED on file",
       unit="none stated in the row", anchor="none for the function's form; L per body: AN-5",
       fixed_by=q("GEO:1-j", "f(r) = √(1 − L/r), r > L (OB-6)"),
       test=q("GEO:1-j", "Tested at first order by clocks at two heights (OBS AN-5): Pound and Rebka 1960, −(5.13 ± 0.51) × 10⁻¹⁵ over two-way 45.11 m; Chou 2010, (4.1 ± 1.6) × 10⁻¹⁷ over 33 cm; Bothwell 2022, −9.8 (2.3) × 10⁻²⁰ per mm; against g/C² = 1.09 × 10⁻¹⁶ per metre with g = 9.796 m/s² (the sources give two to four digits)."),
       anchor_source=[Q("OBS", 70, "Pound and Rebka 1960, PRL 4, 337"), Q("OBS", 71, "Chou et al. 2010, Science 329, 1630"),
                      Q("OBS", 72, "Bothwell et al. 2022, Nature 602, 420"),
                      Q("OBS", 74, "Take the survey value on disk, g = 9.796 m/s² (Bothwell, USGS).")])
    fd("GEO:Q-d", value=q("GEO:Q-d", "κ_Q = 2π/S_V"),
       value_inputs=q("GEO:Q-d", "Millikan 1916 (OBS AN-1): 4.124 × 10⁻¹⁵ V s (Fig. 6), 4.131 × 10⁻¹⁵ V s (Table II), sodium printed 4.128 × 10⁻¹⁵ V s; lithium 4.141 and 4.134 × 10⁻¹⁵ V s."),
       value_note="No value of κ_Q itself is written on file: the row gives the relation and the slopes S_V, and does not say which slope fixes it.",
       uncertainty=q("GEO:Q-d", "The source gives four digits and prints no uncertainty for the slopes (\"perhaps as much as 1 per cent\" for lithium)."),
       uncertainty_decision=q("GEO:Q-d", "An explicit decision on this uncertainty (RL-148, RL-151) is not on file."),
       unit="V s for the slopes S_V; κ_Q is charge/action (the row's kind)",
       anchor="AN-7: Millikan 1916's stopping potentials, through the reductions L5 and L8 (IMPORT)",
       fixed_by=q("GEO:Q-d", "Through L5 (photoelectric relation, IMPORT) and a volt conversion with 3 × 10¹⁰ (L8; QS-14)."),
       test=q("GEO:Q-d", "Held out: lithium, 0.23% above sodium."),
       anchor_source=[Q("AN2", 91, "The 1916 reading fixes κ_Q, through L5."),
                      Q("OBS", 31, "Millikan 1916, Phys. Rev. 7, 355: stopping potentials against the frequencies of spectral lines on sodium and lithium surfaces."),
                      Q("OBS", 31, "DISK: `LEAN\\patterns\\evidence\\UNI-14\\cal\\primary_calibrations.md`, section 2")])
    fd("GEO:Q-k", value=q("GEO:Q-k", "e = q_p > 0, Q = q/e"), uncertainty="a unit by convention; its test carries one",
       unit="the proton's charge", anchor="AN-8: charge readings against the proton's charge (the reference UNTRACED, IMPORT)",
       fixed_by=q("GEO:Q-k", "(AN-8; the reference UNTRACED, QS-10B, IMPORT, AS-P02)"),
       test=q("GEO:Q-k", "Tested: S016CMR, 1.000000000003 ± 0.000000000016 (OBS AN-8)"),
       anchor_source=[Q("AN2", 92, "charge readings against the proton's charge"),
                      Q("OBS", 100, "PDG 2026 S016CMR compares the antiproton's charge per rest energy with the proton's: 1.000000000003 ± 0.000000000016 (OC-8; DISK-L).")])
    fd("GEO:S-f", value=q("GEO:S-f", "3.05 ± 0.09 (LH2) and 2.95 ± 0.12 (CH2) at 193.15 MeV; c > 0 in all 18 sets"),
       uncertainty=q("GEO:S-f", "The source gives three digits"), unit="none stated (a ratio of the readout's coefficients)",
       anchor="AN-10: Pavan and others, π⁺p elastic cross sections; fix on the LH2 sets, test on the CH2 sets",
       fixed_by=q("GEO:S-f", "(OBS AN-10; Pavan and others, `LEAN\\patterns\\evidence\\UNI-41\\del\\III-delta\\pavan2001_TRIUMF_piplus_p_dsdo.csv`; through Bethe–Bloch and GEANT corrections, IMPORT)"),
       anchor_source=[Q("AN2", 94, "Pavan and others, π⁺p elastic cross sections: 107 values in 18 sets at seven energies"),
                      Q("AN2", 94, "Both on file: fix on the LH2 sets and test on the CH2 sets, which agree within their bands.")])
    fd("GEO:S-i", value=q("GEO:S-i", "g = −1 at 2π, +1 at 4π"), uncertainty="exact", unit="none (a sign)",
       anchor="none: no observation; derived", fixed_by=q("GEO:S-i", "(on M1; DERIVED)"))
    fd("GEO:I-h", value=q("GEO:I-h", "E₀/c² at rest"), uncertainty="not stated in the row (derived)", unit="not stated in the row",
       anchor="none: no observation; derived", fixed_by=q("GEO:I-h", "(IIG line 326; `rest_derivative`); not a new constant"))
    fd("GEO:X-h", value=q("GEO:X-h", "One unit: s = s* = s_Q = ħ"), uncertainty="its number is AN-1's (h exact by the SI definition)",
       unit="J s (AN-1)", anchor="AN-1 for the number; the choice of one unit by the standing-wave axiom",
       fixed_by=q("GEO:X-h", "by the standing-wave axiom (\"s is the unit fixed by Planck's action\", AXIOM_STANDING_WAVES_v0.5 line 18"),
       test=q("GEO:X-h", "Millikan's s_Q is a test of the unit, with its numbers at Q-e."))
    fd("GRN:K-1.6", value=q("GRN:K-1.6", "FIXED: none"), uncertainty="not applicable: the row fixes that there is no floor",
       unit="none", anchor="none: no observation; derived", fixed_by=q("GRN:K-1.6", "\"At fixed complete action, T_ℓ → 0 through odd ℓ → ∞.\" (G35)"))
    fd("GRN:K-Q.4", value=q("GRN:K-Q.4", "the sector set m ∈ ℤ"), uncertainty="exact (whole numbers)", unit="none",
       anchor="none: no observation; derived", fixed_by=q("GRN:K-Q.4", "\"Every nonzero integer is realized at every n by the circle of sense sgn(m) and radius r² = |m|s_q/(μ_qω_n).\" (II-gran (8))"))
    for rid in ("GRN:K-Q.6",):
        fd(rid, value=q(rid, "FIXED: s_q = s = ħ"), uncertainty="its number is AN-1's (h exact by the SI definition)", unit="J s (AN-1)",
           anchor="AN-1 for the number; one unit by the standing-wave axiom", fixed_by=q(rid, "(one unit, by the axiom; AXIOM; AN-1; GRN-5)"),
           test=q(rid, "ħ fixes, by the axiom; Millikan's two routes test it."))
    for rid in ("GRN:K-C.4", "GRN:K-F.4", "GRN:K-I.4", "GRN:K-G.3", "GRN:K-E.3"):
        fd(rid, value=q(rid, "FIXED: s = ħ"), uncertainty="its number is AN-1's (h exact by the SI definition)", unit="J s (AN-1)",
           anchor="AN-1 for the number; one unit by the standing-wave axiom", fixed_by=q(rid, "(one unit, by the axiom, K-X.2)"))
    fd("GRN:K-X.2", value=q("GRN:K-X.2", "FIXED: one unit, s = s* = ħ"), uncertainty="its number is AN-1's (h exact by the SI definition)",
       unit="J s (AN-1)", anchor="AN-1 for the number; one unit by the standing-wave axiom",
       fixed_by=q("GRN:K-X.2", "by the axiom (AXIOM; AN-1; GRN-5)"),
       test=q("GRN:K-X.2", "A direct comparison of the spin step with the electric step is not on file."))
    fd("GRN:K-Q.10", value=q("GRN:K-Q.10", "e^{2πi/3} = −1/2 + i√3/2, e^{4πi/3} = −1/2 − i√3/2 (`El` 405); √3/2 = 0.8660254037844386467637232"),
       uncertainty=q("GRN:K-Q.10", "exact surd, 40-digit evaluation, 25 significant digits shown"), unit="none (numbers)",
       anchor="none: no observation; exact mathematics", fixed_by=q("GRN:K-Q.10", "(`El` 405)"))
    fd("GRN:K-S.11", value=q("GRN:K-S.11", "√3 = 1.732050807568877293527446; ω₃/ω₀ = √5 = 2.236067977499789696409174; √15 − √3 = 2.140932538638539591651819"),
       uncertainty=q("GRN:K-S.11", "the exact surds on file, 40-digit evaluations, 25 significant digits shown"), unit="none (numbers)",
       anchor="none: no observation; exact mathematics", fixed_by=q("GRN:K-S.11", "G22–G24, G29–G33"))
    fd("GRN:K-S.13", value=q("GRN:K-S.13", "E/(QΩ) = (3√3 + √15)/4 exactly = 2.2672839422285121914"),
       value_more=q("GRN:K-S.13", "S_z/Q = 3/4"),
       uncertainty=q("GRN:K-S.13", "40-digit evaluation, 20 significant digits shown; G1's results data 2.267283942228512; II-gran gives 2.2672839422"),
       unit="none (ratios)", anchor="none: no observation; exact mathematics", fixed_by=q("GRN:K-S.13", "the higher-mode test"))
    fd("GRN:K-C.6", value=q("GRN:K-C.6", "the band set m ∈ ℤ + 1/2"), uncertainty="exact (half-whole numbers)", unit="none",
       anchor="none: no observation; derived", fixed_by=q("GRN:K-C.6", "the sign seam, e^{2πik} = −1"))
    fd("GRN:K-I.2", value=q("GRN:K-I.2", "(I₁, I₂) = (s/2, s/4): common phase 3s/4, full time I₁ + 2I₂ = s"),
       uncertainty="exact (on the example)", unit="the unit s", anchor="none: no observation; a worked example",
       fixed_by=q("GRN:K-I.2", "the two cycle actions (numbers on the example)"))
    for rid in ("GRN:K-C.8", "GRN:K-F.8", "GRN:K-I.7", "GRN:K-G.7", "GRN:K-E.6"):
        fd(rid, value=q(rid, "FIXED: 0"), uncertainty="exact", unit="none stated (an action)", anchor="none: no observation; by rescaling",
           fixed_by=q(rid, "rescaling"))
    fd("COL:TM-10", value=q("COL:TM-10", "mean 2.1969803(22) μs"), value_more=q("COL:TM-10", "λ_μ = 455170.22(46) s⁻¹ with δλ = δτ/τ²"),
       uncertainty="(22) on the last two digits of the mean, μs; (46) on the last two digits of λ_μ, s⁻¹ (as the row writes them)",
       unit="μs for the mean; s⁻¹ for λ_μ", anchor="MuLan, an evaluated value (IMPORT); no entry of ANCHORS_v0.2.md or OBSERVATIONS_v0.1.md holds it",
       fixed_by=q("COL:TM-10", "(MuLan, an evaluated value, IMPORT)"),
       anchor_source=[q("COL:TM-10", "(II-C, C-decay); DY's numerical anchor")])
    fd("COL:S-1", value=q("COL:S-1", "𝒜_c = s*"), uncertainty="its number is AN-1's", unit="J s (AN-1)",
       anchor="AN-1 for the number; the threshold by C-TRIG (UNTRACED)",
       fixed_by=q("COL:S-1", "s* = ħ = h/(2π), the one unit, held by anchor AN-1, `ANCHORS_v0.2.md` (who holds what, row 3), which carries h (the SI defining value, exact, IMPORT), ħ at every digit with II-M's 17-digit value, and CAL's label (OBSERVED, used as the anchor, msg_874)"))
    fd("COL:S-5", value=q("COL:S-5", "results τ* = 4/(19Γ), (p₊, p₋) = (3/4, 1/4), W = 19ΓQ/4, n* = (√3(1 − cos α*)/4, sin α*/2, (3 + cos α*)/4), α* = √3Γτ* = 4√3/19"),
       value_more=q("COL:S-5", "C1 (40) displays (0.0284699828, 0.1783075562, 0.9835628477), its results data give (0.02846998283709777, 0.17830755624104105, 0.9835628477451775), and a 30-digit evaluation gives (0.028469982837097795836, 0.17830755624104105342, 0.98356284774517756213) (20 significant digits shown)"),
       uncertainty="exact for the stated preparation; the decimals are displays and evaluations, with their digits as the row states",
       unit="the preparation's own units (Γ, Q)", anchor="none: no observation; derived for the stated preparation",
       fixed_by=q("COL:S-5", "preparation ω₀ = 10Γ, ε = 9/20, ω̄ = 11Γ/2, 𝒥 = Q/(2Γ), B = ΓQ, E_R = ΓQ/4, b(0) = √Q(√3/2, 1/2)ᵀ"))
    fd("COL:F-3", value=q("COL:F-3", "A_F = 0; ∫\\|φ₁φ₂\\| dμ = 8/(3π)"), uncertainty="exact", unit="none",
       anchor="none: no observation; derived", fixed_by=q("COL:F-3", "(II-C, C-seven)"))
    fd("COL:E-3", value=q("COL:E-3", "the higher pure endpoint at shares 3/4, 1/4 on ω, 2ω needs 3ωQ_E/4 from an actual source; trial overlaps √3/2 and 1/2"),
       uncertainty="exact", unit="the preparation's own units", anchor="none: no observation; derived on EQP1 to EQP6 (UNTRACED)",
       fixed_by=q("COL:E-3", "(EQP1 to EQP6 UNTRACED)"))
    fd("COL:X-1", value=q("COL:X-1", "It occurs; Σ odds = 1"), uncertainty="exact", unit="none",
       anchor="none: no observation; registry 2.1 and the author's word", fixed_by=q("COL:X-1", "registry 2.1; msg_933"))
    fd("COL:M-9", value=q("COL:M-9", "The reach of one cycle, r < CΔt"), uncertainty="not a number (a relation)", unit="none",
       anchor="none: no observation; on an IMPORT (the IP3 clock)", fixed_by=q("COL:M-9", "on the IP3 clock q² = 1 − V²/C² (IMPORT)"),
       test=q("COL:M-9", "its test: \"the internal clock rate of an identified moving piece compared with √(1 − V²/C²), with V read by time of flight\" (COLLAPSE-DEF Appendix C)"))
    fd("COL:I-4", value=q("COL:I-4", "`one_clock`, `every_store_on_clock`"), uncertainty="not a number (a function)", unit="none",
       anchor="none: no observation; on its premises (UNTRACED)", fixed_by=q("COL:I-4", "on CoLocation, CurvM31, EXT-CLOCK (UNTRACED; EXT-CLOCK has general relativity's clock form, AUDIT_B B-5)"),
       test=q("COL:I-4", "its test named: \"OWN-1's small-effect test\""))


# ---------------------------------------------------------------- the anchors AN-1 to AN-11
ANCHOR_LINES = {f"AN-{i}": 84 + i for i in range(1, 12)}
OBS_LINES = {"AN-1": (29, 35), "AN-2": (37, 43), "AN-3": (45, 51), "AN-4": (53, 59), "AN-5": (61, 77), "AN-6": (79, 85),
             "AN-7": (87, 93), "AN-8": (95, 101), "AN-9": (103, 109), "AN-10": (111, 117), "AN-11": (119, 124)}


def build_anchors():
    out = []
    for an, n in ANCHOR_LINES.items():
        c = split_md_row(lines("AN2")[n - 1])
        assert c[0] == an, (an, c[0])
        out.append({"id": an, "file": SHORT["AN2"], "line": n, "anchor_on_file": c[1], "observation_that_fixes_it": c[2],
                    "number_it_fixes": c[3], "label": c[4], "where_used": c[5], "second_observation_that_tests_it": c[6],
                    "observations_file_entry": f"{SHORT['OBS']}:{OBS_LINES[an][0]}-{OBS_LINES[an][1]}"})
    A = {a["id"]: a for a in out}
    A["AN-1"]["summary"] = dict(
        state="FIXED", symbol="ħ (s* = s = s_Q, the one unit)",
        value=[Q("AN2", 85, "h = 6.62607015 × 10⁻³⁴ J s exactly"),
               Q("AN2", 85, "ħ = h/(2π) = 1.0545718176461563912624280033 × 10⁻³⁴ J s (40-digit evaluation, 29 significant digits shown")],
        uncertainty=Q("AN2", 85, "its uncertainty is zero by the SI definition"), unit="J s (also erg s on the same line)",
        anchor=Q("AN2", 85, "Planck's action: OBSERVED, used as the anchor (msg_874); its number is SI's defining value of h (I2, IMPORT)."),
        how_the_unit_is_fixed=Q("AN2", 85, "**One unit, s = ħ, by the standing-wave axiom:**"),
        source=Q("AN2", 85, "SI defining value, IMPORT"),
        tests=[Q("AN2", 85, "the two routes for s_Q are the published-charge route, 1.04549264 × 10⁻²⁷ erg s, and drops 1–57 with the sodium slope, 1.04587872 × 10⁻²⁷ erg s, \"with propagated uncertainty 0.00568 × 10⁻²⁷ erg s under the stated apparatus assumptions\"; no uncertainty for the published-charge route is given in the source quoted"),
               Q("AN2", 85, "They lie 0.86093497799148987475% and 0.82432485874311616493% below ħ")])
    A["AN-2"]["summary"] = dict(
        state="FIXED", symbol="C",
        value=[Q("AN2", 86, "In m/s, 299 792 458, SI's defining value (I2, IMPORT)")],
        uncertainty=Q("AN2", 86, "299 792 458 m s⁻¹, exact"), unit="m/s",
        anchor=Q("AN2", 86, "The author's anchor (msg_872). Its number: that light moves at the one speed K that composition leaves unchanged (O-LIGHT; SR-L17), read as the measured speed of light."),
        label_of_the_number=Q("AN2", 86, "The number: OBSERVED, named from memory, sources not read in (gap D-5;"),
        source=Q("AN2", 86, "\"299 792 458 m s⁻¹, exact (SI defining value; II-M, NIST SP 330 §2, IMPORT for the number)\""),
        tests=[Q("AN2", 86, "SR-1 4.3, named from memory: a body's speed against its energy near C (Bertozzi 1964, through H = γE₀); a moving clock's rate (Ives and Stilwell 1938, through q = √(1 − v²/C²)); light from fast sources (Alväger and others 1964).")])
    A["AN-3"]["summary"] = dict(state="NOT FIXED", symbol="one registered vibration (the size)",
                                data_that_would_fix_it=[Q("AN2", 87, "NOT YET REGISTERED"),
                                                        Q("AN2", 87, "A candidate: an internal speed registered on the same rulers and clock as C (SPEED-3 A-MEASURE). Question 10 is with the author.")])
    A["AN-4"]["summary"] = dict(
        state="NAMED, NO VALUE ON FILE in the AX files (the Geometry's row X-j: NOT FIXED on file)", symbol="G",
        anchor=Q("AN2", 88, "Cavendish 1798 torsion readings: a calibrated torsion contrast, G = κ_tor Δθ/ΔS, through the reductions L7 and L8 (IMPORT)"),
        source=Q("OBS", 55, "Cavendish 1798, Phil. Trans. 88, 469"),
        readings_on_file=Q("OBS", 55, "the printed mean density of the Earth is 5.48 times that of water (p. 521). Poynting 1894 (p. 45) corrects Cavendish's addition: 5.448 ± 0.033."),
        value_elsewhere=Q("CONST6", 174, "\"6.674 30 x 10-11 m3 kg-1 s-2\" | \"0.000 15 x 10-11 m3 kg-1 s-2\""),
        established_physics=Q("AN2", 88, "**Flag (rule 8):** inside its reduction, one universal G sets the response of every energy. That is GR1, equal fall"))
    A["AN-5"]["summary"] = dict(
        state="NAMED, NO VALUE FOR A NAMED BODY ON FILE (the Geometry's row 1-k: NOT FIXED on file)", symbol="L = 2G𝓜/C²",
        anchor=Q("AN2", 89, "Newton's law far from the body (L1): orbits far away. Named from memory: the period and radius of an orbit give G𝓜."),
        general_form_elsewhere=Q("AXGR", 98, "From every origin and along every direction, r² · g → G𝓜 as r → ∞ (A4, OBSERVED)"),
        established_physics=Q("AN2", 89, "L1's one universal G is GR1 (flag as AN-4)."),
        tests=[Q("AN2", 89, "SURF: a surface spectral line of a compact body with L/R measured without general relativity.")])
    A["AN-6"]["summary"] = dict(state="NOT FIXED", symbol="α",
                                data_that_would_fix_it=[Q("AN2", 90, "To register: a calibrated force between registered charge counts at a registered separation")])
    A["AN-7"]["summary"] = dict(
        state="FIXED through IMPORT reductions (no value of κ_Q itself on file)", symbol="κ_Q and e",
        anchor=Q("AN2", 91, "The 1916 reading fixes κ_Q, through L5."),
        value_inputs=[Q("OBS", 31, "The printed slopes are dV/dν = 4.124 × 10⁻¹⁵ V s (Fig. 6) and 4.131 × 10⁻¹⁵ (Table II, the mean of the line pairs). The sodium slope is printed as 4.128 × 10⁻¹⁵"),
                      Q("OBS", 89, "Printed result: e = 4.774 ± 0.009 × 10⁻¹⁰ esu.")],
        source=Q("OBS", 89, "Millikan 1913, Phys. Rev. 2, 109"),
        label=Q("AN2", 91, "OBSERVED raw readings, fixed only through the reductions L5 and L6 (IMPORT) and the primitive-step identification (inventory 4.5)"))
    A["AN-8"]["summary"] = dict(state="FIXED (a unit by convention)", symbol="e = q_p > 0, Q = q/e",
                                anchor=Q("AN2", 92, "charge readings against the proton's charge"),
                                tests=[Q("OBS", 100, "1.000000000003 ± 0.000000000016 (OC-8; DISK-L)")])
    A["AN-9"]["summary"] = dict(state="NOT FIXED", symbol="λ_G",
                                data_that_would_fix_it=[Q("AN2", 93, "Named: a differential release of two bodies with different s_G in an independently measured varying tide (cG_tide, PILOT-P P7); a rotated held receiver, 1 + λ_Gχ/2. One fixes, another tests.")],
                                established_physics=Q("AN2", 93, "General relativity's premise is λ_G = 0 (GR1), and the burden is on it."))
    A["AN-10"]["summary"] = dict(state="FIXED", symbol="c/a of the spin readout",
                                 value=[Q("AN2", 94, "c/a = 3.05 ± 0.09 (LH2) and 2.95 ± 0.12 (CH2) at 193.15 MeV; c > 0 in all 18 sets")],
                                 uncertainty=Q("AN2", 94, "3.05 ± 0.09 (LH2)"), unit="none stated",
                                 anchor=Q("AN2", 94, "Pavan and others, π⁺p elastic cross sections: 107 values in 18 sets at seven energies"),
                                 source=Q("OBS", 113, "DISK: `LEAN\\patterns\\evidence\\UNI-41\\del\\III-delta\\pavan2001_TRIUMF_piplus_p_dsdo.csv`."))
    A["AN-11"]["summary"] = dict(state="NOT FIXED (a list)", symbol="the constants not yet fixed",
                                 data_that_would_fix_it=[Q("AN2", 95, "each by its named observation, once read (FUND-1 `NotForced.<name>`; T506 to T512)")],
                                 note=Q("AN2", 95, "the 24 of the Pilot and the rest of the 27 (κ_Q, λ_G and the Forms' constants among them)"))
    cand = [
        {"id": "CA-1", "file": SHORT["OBS"], "line": 132, "state": "NOT PLACED (a candidate anchor)",
         "constant": Q("OBS", 132, "The range of the between-particle overlap"),
         "value": Q("OBS", 132, "λ_meas = 5.576 712 99 (99) × 10⁻¹³ m"),
         "source": Q("OBS", 132, "Dewey and Kessler 2000 (GAMS4)"),
         "label": Q("OBS", 132, "OBSERVED through λ = 2d sin θ with the optically calibrated silicon spacing (IMPORT)")},
        {"id": "CA-2", "file": SHORT["OBS"], "line": 133, "state": "NOT PLACED (a candidate anchor; OUTSIDE)",
         "constant": Q("OBS", 133, "p, the odds per attempt"), "value": "none on file",
         "source": Q("OBS", 133, "**DT.** Decay-time bins of one nuclide.")},
    ]
    return out, cand


# ---------------------------------------------------------------- the pages
class _Rows(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows, self.cur, self.cell, self.incell = [], None, None, False

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.cur = []
        elif tag in ("td", "th"):
            self.cell, self.incell = [], True
        elif self.incell and tag == "sub":
            self.cell.append("_")
        elif self.incell and tag == "sup":
            self.cell.append("^")
        elif self.incell and tag == "br":
            self.cell.append(" ¦ ")

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cur is not None:
            self.cur.append(re.sub(r"\s+", " ", "".join(self.cell)).strip())
            self.incell = False
        elif tag == "tr" and self.cur is not None:
            self.rows.append(self.cur)
            self.cur = None

    def handle_data(self, d):
        if self.incell:
            self.cell.append(d)


def html_rows(key, n):
    p = _Rows()
    p.feed(lines(key)[n - 1])
    return p.rows


SUMMARY_RANGES = {"SUM-Q": (188, 200), "SUM-S": (216, 226), "SUM-C": (198, 208), "SUM-F": (191, 201),
                  "SUM-I": (199, 210), "SUM-G": (196, 209), "SUM-E": (194, 206)}

# the constant on the page -> the rows of the three files (or the anchors) that hold it; this file's match, by symbol and name
MATCH = {
    ("SUM-Q", "κ_Q"): ["GEO:Q-d", "AN-7"], ("SUM-Q", "s_Q"): ["GEO:Q-e", "GRN:K-Q.6", "AN-1"],
    ("SUM-Q", "L_Q"): ["GEO:Q-a"], ("SUM-Q", "v_Q"): ["GEO:Q-b"], ("SUM-Q", "α_Q"): ["GEO:Q-c"],
    ("SUM-S", "Ω_S"): ["GEO:S-a", "GRN:K-S.8"], ("SUM-S", "s_S"): ["GEO:S-c", "GEO:X-h", "GRN:K-X.2", "AN-1"],
    ("SUM-S", "I_S"): ["GEO:S-b", "GRN:K-S.9"],
    ("SUM-C", "a_C"): ["GEO:C-a"], ("SUM-C", "ν_C"): ["GRN:K-C.7", "GEO:C-b"], ("SUM-C", "M_C"): ["GEO:C-c"],
    ("SUM-F", "L_F"): ["GEO:F-a"], ("SUM-F", "v_F"): ["GEO:F-b", "GRN:K-F.7"], ("SUM-F", "ℐ_F"): ["GEO:F-c"],
    ("SUM-I", "a_I"): ["GEO:I-a"], ("SUM-I", "v_I"): ["GEO:I-b"], ("SUM-I", "κ_I"): ["GEO:I-c"],
    ("SUM-I", "C"): ["AN-2", "GEO:1-d"],
    ("SUM-G", "a_G"): ["GEO:G-a"], ("SUM-G", "v_G"): ["GEO:G-b"], ("SUM-G", "κ_G"): ["GEO:G-c"],
    ("SUM-G", "λ_G"): ["GEO:G-d", "GRN:K-G.5", "AN-9"], ("SUM-G", "G"): ["GEO:X-j", "AN-4"],
    ("SUM-E", "R_E"): ["GEO:E-a"], ("SUM-E", "c_E"): ["GEO:E-b"], ("SUM-E", "κ_E"): ["GEO:E-c"],
    ("SUM-E", "η"): ["GEO:E-e"], ("SUM-E", "g"): ["GEO:E-d"],
}
# page rows whose state differs from the rows they match: -> flag id
PAGE_FLAG = {("SUM-Q", "s_Q"): "F2.1", ("SUM-S", "s_S"): "F2.2", ("SUM-S", "I_S"): "F2.6",
             ("SUM-I", "C"): "F2.4", ("SUM-G", "G"): "F2.3"}


def build_pages():
    pages = {"summaries": [], "fundamental_units": {}, "minimum_collapse_step": [], "constants_doc6": [], "axioms_gr": [],
             "patterns_A": []}
    for key, (a, b) in SUMMARY_RANGES.items():
        for n in range(a, b + 1):
            for r in html_rows(key, n):
                if len(r) == 3 and r[0] != "Constant":
                    state, _, how = r[2].partition(" ¦ ")
                    m = MATCH.get((key, r[0]))
                    if m is None:
                        FAILS.append(f"NO MATCH FOR {key} {r[0]}")
                    pages["summaries"].append({"page": SHORT[key], "line": n, "constant": r[0], "what_it_is": r[1],
                                               "state_on_page": state, "how_it_is_fixed": how, "matches": m,
                                               "flag": PAGE_FLAG.get((key, r[0]))})
        # the note under the table
    # Fundamental Units: the 24 and the three
    fu_rows = [r for r in html_rows("FU", 64) if len(r) == 3]
    assert fu_rows[0] == ["Space", "Constants", "Readings that would fix them, in order"], fu_rows[0]
    pages["fundamental_units"] = {
        "the_three_fixed": Q("FU", 64, "The seven waves carry 27 constants. The historical readings fix three: two constants of the electric space, \\(\\kappa_Q\\) and \\(s_Q\\), and \\(G\\), the gravitational constant, read by the torsion reading."),
        "the_24_not_forced": [{"space": r[0], "constants": r[1], "readings_that_would_fix_them": r[2], "at": at("FU", 64)} for r in fu_rows[1:]],
        "C_on_the_list": Q("FU", 64, "Even \\(C\\) is on the list: the observations on file do not force its value."),
        "C_reading": Q("FU", 60, "The value of \\(C\\) is a reading like the other two. Taking it to be the speed of light timed with lamps and mirrors is an imported premise, not yet derived here."),
        "h": Q("FU", 60, "fix \\(h=6.62607015\\times10^{-34}\\) joule-seconds; the anchor is \\(\\hbar=h/2\\pi\\)"),
        "routes": Q("FU", 60, "which, combined by two routes, give values 0.86% and 0.82% below today's"),
        "units_from_the_vibration": Q("FU", 61, "L_0=\\text{size},\\qquad T_0=\\frac{\\text{size}}{C},\\qquad E_0=\\frac{\\hbar\\,C}{\\text{size}} ."),
        "SI_comparison": Q("FU", 60, "A comparison that decides nothing: the international system of units also rests on an action, \\(h\\), a speed, \\(c\\), and one vibration, of the caesium-133 atom. Here the vibration is the particle's own."),
        "the_vibration": Q("FU", 60, "Which vibration serves, with its factor, is a premise not yet traced to the three objects until such a reading is made. None is on file yet."),
    }
    pages["minimum_collapse_step"] = [
        {"what": "h", **Q("MCS", 79, "h=6.62607015\\times10^{-34}\\ {\\rm J\\,s}")},
        {"what": "ħ (a rounded display)", **Q("MCS", 83, "\\approx1.0545718176461564\\times10^{-34}\\ {\\rm J\\,s}.")},
        {"what": "the page's own words on the display", **Q("MCS", 85, "The value of \\(h\\) is exact in the present SI. The displayed decimal for \\(\\hbar\\) is rounded.")},
        {"what": "c", **Q("MCS", 86, "c=299792458\\ {\\rm m\\,s^{-1}}.")},
        {"what": "source", **Q("MCS", 88, "Source: NIST, SI defining constants, checked 28 November 2026.")},
        {"what": "CAL", **Q("MCS", 88, "identifying the packet-action scale \\(s_*\\) with \\(\\hbar\\) is the retained CAL premise")},
        {"what": "ħc (a display)", **Q("MCS", 282, "\\hbar c\\approx3.16152677350\\times10^{-26}\\ {\\rm J\\,m},")},
        {"what": "ħc/√2 (a display)", **Q("MCS", 285, "\\approx2.23553702044\\times10^{-26}\\ {\\rm J\\,m}.")},
        {"what": "no number for the cap", **Q("MCS", 281, "No numerical observable-universe energy budget has been supplied or inferred here.")},
    ]
    for n in range(170, 179):
        c = split_md_row(lines("CONST6")[n - 1])
        pages["constants_doc6"].append({"line": n, "symbol": c[0], "value_as_printed": c[1], "standard_uncertainty_as_printed": c[2],
                                        "unit": c[3], "anchor": c[4], "source_and_address": c[5]})
    pages["constants_doc6_decision_on_G"] = Q("CONST6", 184, "The decision (the author, 3 December 2026, msg_1225: \"yes\"): G is carried exactly as CODATA 2022 prints it, with its printed standard uncertainty. No digit is cut and none is padded.")
    pages["constants_doc6_G_step"] = Q("CONST6", 136, "This step is not yet understood. Until it is, N1 holds for G only as \"G is the laboratory's reading\".")
    pages["constants_doc6_second"] = Q("CONST6", 95, "the unperturbed ground-state hyperfine transition frequency of the caesium-133 atom, to be 9 192 631 770")
    for n in (96, 97, 98):
        r = html_rows("AXGR", n)[0]
        pages["axioms_gr"].append({"line": n, "id": r[0], "in_words": r[1], "in_mathematics": r[2]})
    pat = [
        ("PAT-Q", 109, "Anchor for the product on the identified step count. Millikan 1913’s individual transits, mobility and plate calibrations, uncertainties and selection are absent."),
        ("PAT-Q", 109, "Anchor for the action conversion on its premises. Millikan 1916’s paired voltages and frequencies, contact-potential correction, calibrations and covariance are absent."),
        ("PAT-S", 114, "Anchors. The eligible primary anchor set for \\((I,\\Omega,s_*)\\) is empty. The agreed spin calibration is \\(s_*=\\hbar\\), OPL-0381 UNTRACED as a physical identification, OPL-0405 IMPORT as received, OPL-0382 IMPORT for the SI definition."),
        ("PAT-C", 128, "Anchors used. The set is empty for \\(a,\\nu,M\\), and empty for every frozen particle’s colour preparation."),
        ("PAT-F", 108, "Eligible numerical anchors for a constant of the flavour space in this document: none."),
        ("PAT-F", 108, "The 2026 summaries give numerical evaluations of meson rate combinations."),
        ("PAT-I", 93, "No entry supplies an eligible numerical anchor for an independent inertia-space constant."),
        ("PAT-G", 113, "Anchors. The set of eligible, numerically supplied receiver anchors is empty."),
        ("PAT-G", 113, "There is one independently specified source anchor."),
        ("PAT-G", 116, "The frozen package gives no Cavendish deflection series, full source geometry and stiffness calibration on which to evaluate the inverse."),
        ("PAT-E", 113, "Anchors. The eligible set for the five receiver constants is empty."),
        ("PAT-E", 113, "A dimensionless electric-strength comparison near \\(1/137\\), evaluated, IMPORT under CU-P13."),
    ]
    for k, n, s in pat:
        pages["patterns_A"].append({"page": SHORT[k], **Q(k, n, s)})
    return pages


# ---------------------------------------------------------------- flags
def build_flags():
    F = []

    def flag(fid, kind, title, items, note=""):
        F.append({"id": fid, "kind": kind, "title": title, "places": items, "note": note})

    K1, K2, K3, K4, K5 = ("a value on file with no source named", "a value, state or anchor that two files give differently",
                          "a constant that a document uses and no table lists",
                          "a constant with fewer than about ten significant digits whose uncertainty no file states",
                          "also found")
    flag("F1.1", K1, "The Higgs combination on the inertia page", [
        Q("SUM-I", 209, "The Higgs peak fixes one combination of the Higgs wave itself, n_H ν_I √κ_I |A_H| = 15.8196(70) GeV^1/2 evaluated, IMPORT, on the two-store branch UNTRACED. That is not a constant of the space")],
        "The section read names no data set or reference for the value it gives. The page says it is not a constant of the space; it is listed because it is a value on file.")
    flag("F1.2", K1, "The four meson windows behind the flavour bound", [
        Q("GEO", 540, "conditional lower bound: π·c_ns/(5087/960) ≤ L_F, with c_ns = C in length per ns, on SPEED-C (HINT) and the four evaluated windows (MX-P05, IMPORT)"),
        Q("SUM-F", 196, "On file, the four meson windows give only the bound v_F / L_F ≤ 508.7 / (96π) ≈ 1.687 ns^−1, which fixes no value."),
        Q("PAT-F", 108, "The 2026 summaries give numerical evaluations of meson rate combinations.")],
        "The number 508.7 (5087/960 = 508.7/96) is named only as coming from “the four evaluated windows” or “The 2026 summaries”: no listing or reference that holds 508.7 is named in the sections read.")
    flag("F1.3", K1, "The electric-strength comparison near 1/137", [
        Q("PAT-E", 113, "Hall voltage plateaus at measured current A dimensionless electric-strength comparison near \\(1/137\\), evaluated, IMPORT under CU-P13.")],
        "No data set and no digits are given: the page gives the comparison only as near one over 137, which is not a value at any stated precision.")

    flag("F2.1", K2, "s_Q: fixed by the standing-wave axiom (library) or by Millikan's readings (site)", [
        Q("AN2", 85, "**One unit, s = ħ, by the standing-wave axiom:**"),
        Q("AN2", 85, "\"ħ fixes, by the axiom; Millikan's two routes test it\""),
        Q("GEO", 481, "s_Q = s_* = s = ħ by the standing-wave axiom (GEO-X-6; X-h)"),
        Q("GRN", 309, "FIXED: s_q = s = ħ (one unit, by the axiom; AXIOM; AN-1; GRN-5)"),
        Q("SUM-Q", 193, "By Millikan's oil-drop charge step together with κ_Q: s_Q = Δ / κ_Q. It comes out at h/2π."),
        Q("FU", 64, "The historical readings fix three: two constants of the electric space, \\(\\kappa_Q\\) and \\(s_Q\\), and \\(G\\)")],
        "The value is the same (ħ = h/2π); the anchor differs. The library files are of 2 December and follow the author's word of that day (msg_1090, “merge”, to “one unit, by the axiom”, as AN-1 quotes it); the site pages are of 28 to 30 November.")
    flag("F2.2", K2, "s_S: fixed by the standing-wave axiom (library) or not yet fixed (site)", [
        Q("GEO", 502, "s_* = ħ: its value, at every digit and with its label, is held by anchor AN-1"),
        Q("GRN", 442, "FIXED: one unit, s = s* = ħ, by the axiom (AXIOM; AN-1; GRN-5)"),
        Q("SUM-S", 221, "The received value s_S = ħ is IMPORT, its physical identification UNTRACED; it is not an observation, and no theorem uses it."),
        Q("PAT-S", 114, "The eligible primary anchor set for \\((I,\\Omega,s_*)\\) is empty."),
        Q("FU", 64, "the beat between degrees three and one; the angular impulse of a complete flip of a one-action doublet")],
        "The spin page lists s_S as “Not yet fixed” and the Fundamental Units page lists it among the 24 constants not forced; the library holds it FIXED as the one unit (AN-1).")
    flag("F2.3", K2, "G: no value and NOT FIXED on file (library), FIXED by Cavendish (site, axioms page), CODATA 2022's value (Document 6)", [
        Q("GEO", 626, "no value of G is written in OBS or ANCHORS"),
        Q("AN2", 88, "Cavendish 1798 torsion readings: a calibrated torsion contrast, G = κ_tor Δθ/ΔS, through the reductions L7 and L8 (IMPORT)"),
        Q("AXGR", 97, "Fixed by torsion-balance readings (Cavendish 1798)."),
        Q("SUM-G", 204, "By Cavendish's 1798 torsion balance, on file in the closing document: G = K_tor(θ_2 − θ_1) / (S_2 − S_1)."),
        Q("PAT-G", 116, "The frozen package gives no Cavendish deflection series, full source geometry and stiffness calibration on which to evaluate the inverse."),
        Q("CONST6", 174, "\"6.674 30 x 10-11 m3 kg-1 s-2\" | \"0.000 15 x 10-11 m3 kg-1 s-2\" | m³ kg⁻¹ s⁻² | OBSERVED: laboratory readings (section 3.2), joined by CODATA's adjustment"),
        Q("CONST6", 184, "The decision (the author, 3 December 2026, msg_1225: \"yes\"): G is carried exactly as CODATA 2022 prints it"),
        Q("CONST6", 136, "This step is not yet understood. Until it is, N1 holds for G only as \"G is the laboratory's reading\".")],
        "A value of G is on file in Document 6's reference file and nowhere else read (CODATA 2022, with its printed uncertainty and the author's decision). The anchors file names a different observation (Cavendish 1798) and writes no value; the Geometry's table says NOT FIXED on file; the site and the axioms page say fixed by Cavendish, with no value. Two anchors for one constant: Cavendish 1798 and CODATA 2022's adjustment of 16 laboratory values.")
    flag("F2.4", K2, "C: the same value everywhere; its label and, for the inertia space, its state differ", [
        Q("AN2", 86, "In m/s, 299 792 458, SI's defining value (I2, IMPORT)"),
        Q("AN2", 86, "The number: OBSERVED, named from memory, sources not read in (gap D-5;"),
        Q("CONST6", 170, "| C | \"299 792 458 m s-1\" | \"(exact)\" | m s⁻¹ | DEFINITION: the metre"),
        Q("AXGR", 96, "C = 299 792 458 m/s, exact (the SI's defining value)."),
        Q("MCS", 86, "c=299792458\\ {\\rm m\\,s^{-1}}."),
        Q("SUM-I", 206, "C the clock-comparison speed: it sets how much slower the centre's clock runs at a given speed Not yet fixed"),
        Q("SUM-I", 206, "Identifying C with the measured speed of light rests on RP premise 2 IMPORT."),
        Q("FU", 64, "Even \\(C\\) is on the list: the observations on file do not force its value.")],
        "The label of C's number is IMPORT and “named from memory, sources not read in” in the anchors file (2 December), DEFINITION with the BIPM pages read in Document 6's reference file (3 December). The inertia page and the Fundamental Units page list a C of the inertia space as not yet fixed; the anchors file holds C fixed (the author's anchor).")
    flag("F2.5", K2, "κ_Q: fixed (AN-7, the Geometry's Q-d) and listed among the constants not yet fixed (AN-11)", [
        Q("AN2", 91, "The 1916 reading fixes κ_Q, through L5."),
        Q("GEO", 480, "FIXED, through IMPORT reductions"),
        Q("AN2", 95, "the 24 of the Pilot and the rest of the 27 (κ_Q, λ_G and the Forms' constants among them)"),
        Q("OBS", 121, "the 24 of the Pilot and the rest of the 27, κ_Q and λ_G among them.")],
        "Inside one file (ANCHORS_v0.2.md) AN-7 and AN-11 disagree on κ_Q. The Fundamental Units page places κ_Q among the three fixed, outside the 24.")
    flag("F2.6", K2, "I (the spin storage coefficient): NOT FIXED (library) or a convention (site)", [
        Q("GEO", 501, "| S-b | I, energy·time² (number) | NOT FIXED |"),
        Q("GRN", 335, "| K-S.9 | I_s (number) | NOT FIXED |"),
        Q("SUM-S", 222, "Declaring that unit fixes it, so it is a convention and not a physical stop, and it is not a constant of the Lean register.")])
    flag("F2.7", K2, "Which Millikan route fixes: settled (AN-1, 2 December) or still the author's call (OBSERVATIONS, 1 December)", [
        Q("AN2", 67, "v0.1's open choice, \"Fixing on one and testing on the other is open as a named pair, and which fixes is the author's call\", is settled by his words (msg_1089, msg_1090)"),
        Q("OBS", 34, "Which route fixes and which tests is the author's call"),
        Q("OBS", 294, "ANCHORS calls the pair open; which one fixes is still the author's call.")],
        "OBSERVATIONS_v0.1.md predates ANCHORS_v0.2.md and was not updated; the later file leads.")
    flag("F2.8", K2, "AN-5 in two forms: each body at a finite distance (anchors file) and N bodies at infinite distance (axioms page)", [
        Q("AN2", 89, "**Each body's L = 2G𝓜/C²** | Newton's law far from the body (L1): orbits far away."),
        Q("AXGR", 98, "Fixed by Newton's law at infinite distance (A4): orbits, in the limit of infinite distance, give G𝓜, with 𝓜 the total amount of energy of the N bodies."),
        Q("CONST6", 156, "So, until 6.5 is derived, an orbit of finite size fixes G𝓜 only through that pending relation.")],
        "The specification already notes that the published axioms page is ahead of the v0.6 files on AN-5's general form; the anchors file v0.2 still carries the older form.")
    flag("F2.9", K2, "The readings behind AN-1, AN-4 and AN-7: absent (site pages of 28 to 30 November) or on disk (OBSERVATIONS, 1 December)", [
        Q("PAT-Q", 109, "Millikan 1913’s individual transits, mobility and plate calibrations, uncertainties and selection are absent."),
        Q("PAT-Q", 109, "Millikan 1916’s paired voltages and frequencies, contact-potential correction, calibrations and covariance are absent."),
        Q("PAT-G", 116, "The frozen package gives no Cavendish deflection series, full source geometry and stiffness calibration on which to evaluate the inverse."),
        Q("OBS", 89, "Table XX holds all 58 drops."),
        Q("OBS", 31, "Raw readings: sodium Table I (six line groups, volts and electrometer deflections in mm)."),
        Q("OBS", 55, "Twenty-nine results; the printed mean density of the Earth is 5.48 times that of water (p. 521).")],
        "Not a value: what is on file for the anchoring readings. The pages describe their own frozen packages.")
    flag("F2.10", K2, "The units of length and time: NOT FIXED, waiting on one registered internal vibration (library), or the SI second and metre (Document 6)", [
        Q("GEO", 439, "AN-3, \"one registered vibration\": NOT YET REGISTERED (OBS AN-3); with AN-1 and AN-2 it fixes every unit (`three_fundamental`). The SI metre through C (its value is held by AN-2, `ANCHORS_v0.2.md`) is a defining value (IMPORT)"),
        Q("GEO", 459, "| 1-f | time unit (convention or number) | NOT FIXED |"),
        Q("CONST6", 172, "\"the unperturbed ground state hyperfine transition frequency of the caesium 133 atom ΔνCs is 9 192 631 770 Hz,\""),
        Q("FU", 60, "Here the vibration is the particle's own.")])

    flag("F3.1", K3, "Δν_Cs, the caesium frequency that fixes the second in Document 6", [
        Q("CONST6", 172, "| Δν_Cs (unit of time) |"), Q("CONST6", 100, "C = N_C m s⁻¹,       so   1 m = (N_C)⁻¹ · C · 1 s = (N_Cs / N_C) · C / Δν_Cs.")],
        "No Layer 3 row and no anchor (AN-1 to AN-11) holds it; the Geometry's row 1-f holds the time unit NOT FIXED.")
    flag("F3.2", K3, "C as a constant of the inertia space", [
        Q("SUM-I", 206, "An external baseline, speed and clock ratio give C = V / √(1 − (dτ/dt)^2). A reading at rest gives no value."),
        Q("FU", 64, "Inertia \\(a_I,\\ v_I,\\ \\kappa_I,\\ C\\)"), Q("GEO", 566, "E₀/c² at rest (IIG line 326; `rest_derivative`); not a new constant")],
        "The Geometry's inertia table (rows I-a to I-h) has no row for C; C is held by AN-2 (the Geometry's pointer row 1-d).")
    flag("F3.3", K3, "Ω_F, the four gaps and the eight mode numbers of the flavour space", [
        Q("SUM-F", 200, "Beside the three constants, the common spacing Ω_F on the four beats, the four gaps and the eight mode numbers are proved not yet fixed as well.")],
        "No Layer 3 row of the flavour space holds them.")
    flag("F3.4", K3, "α, the electric strength (AN-6)", [
        Q("AN2", 90, "α in K = αħC/d, with F = αħC n_A n_B/d²"),
        Q("GEO", 441, "For the other forces (GEO-X-19): electric, AN-6, to register")],
        "No Layer 3 row holds α as a constant; the Geometry's row M3-g names AN-6 only as data for the odds' factor of the electric force.")
    flag("F3.5", K3, "The range of the between-particle overlap (candidate anchor CA-1)", [
        Q("OBS", 132, "\"the range is fixed at UNI-44\" (UNI-38)")], "No Layer 3 row holds the range.")

    flag("F4.1", K4, "Millikan 1916's slopes, through which κ_Q is fixed", [
        Q("GEO", 480, "The source gives four digits and prints no uncertainty for the slopes (\"perhaps as much as 1 per cent\" for lithium)."),
        Q("GEO", 480, "An explicit decision on this uncertainty (RL-148, RL-151) is not on file.")],
        "Item 11 of the physics working notes: an anchor that cannot give about ten significant digits needs an explicit decision on its uncertainty. None is on file. No value of κ_Q itself is on file.")
    flag("F4.2", K4, "The volt conversion with 3 × 10¹⁰ inside κ_Q's reduction", [
        Q("GEO", 480, "a volt conversion with 3 × 10¹⁰ (L8; QS-14)"),
        Q("OBS", 33, "the volt conversion with 3 × 10¹⁰ (L8; whether that is C is QS-14)"),
        Q("AN2", 86, "Not yet understood: whether the 3 × 10¹⁰ cm/s inside the volt conversion is C (QS-14).")],
        "One significant digit, no uncertainty, carried into the reduction that fixes κ_Q. Item 11 of the physics working notes: a rounded number carried into a calculation is an error to report. Whether it is C is QS-14.")
    flag("F4.3", K4, "Millikan 1913's values read from the graph, in the test of the unit", [
        Q("GEO", 481, "e^(2/3) = 61.13 × 10⁻⁸ and b = 0.0006254 from the graph (four digits)")], "No uncertainty stated for either.")
    flag("F4.4", K4, "The published-charge route for s_Q", [
        Q("AN2", 85, "no uncertainty for the published-charge route is given in the source quoted")],
        "A test value of nine significant digits, not the anchor.")
    flag("F4.5", K4, "Millikan 1916's printed h values", [
        Q("AN2", 85, "Millikan 1916's printed h values, 6.569 × 10⁻²⁷ erg s (sodium) and 6.584 × 10⁻²⁷ erg s (lithium), four digits, are printed values, not the routes"),
        Q("OBS", 34, "inside the \"perhaps as much as 1 per cent\" Millikan gives for lithium")],
        "No uncertainty printed for sodium; for lithium only Millikan's “perhaps as much as 1 per cent”. Test values, not the anchor.")
    flag("F4.6", K4, "g = 9.796 m/s² and g/C² = 1.09 × 10⁻¹⁶ per metre in the test of the one-body clock", [
        Q("GEO", 463, "against g/C² = 1.09 × 10⁻¹⁶ per metre with g = 9.796 m/s² (the sources give two to four digits)"),
        Q("OBS", 74, "Then g/C² = 1.09 × 10⁻¹⁶ per metre, and the three readings lie within 0.2, 0.3 and 0.5 of their standard errors of it.")],
        "g has no stated uncertainty; g/C² is a computed value shown at three digits. Section 5 evaluates g/C² from the file's own inputs without rounding, and finds that one of the three distances the file states does not come out of the file's own numbers (Pound and Rebka's).")
    flag("F4.7", K4, "The flavour bound on v_F/L_F from the four meson windows", [
        Q("SUM-F", 196, "v_F / L_F ≤ 508.7 / (96π) ≈ 1.687 ns^−1")],
        "No uncertainty is stated for 508.7. The exact form is 5087/(960π) ns⁻¹; section 5 evaluates it.")
    flag("F4.8", K4, "The electric-strength comparison (as F1.3)", [Q("PAT-E", 113, "near \\(1/137\\)")])
    flag("F4.9", K4, "Cavendish's printed mean density 5.48, the reading behind AN-4", [
        Q("GEO", 626, "the printed mean density of the Earth 5.48 and Poynting 1894's correction 5.448 ± 0.033 (water = 1; OBS AN-4)")],
        "No uncertainty is printed for 5.48; Poynting's corrected value carries one. A reading, not a constant of the objects.")
    flag("F4.10", K4, "SURF's predicted redshifts, shown at three digits", [
        Q("GEO", 462, "\"at L/R = 0.3445 the surface redshift is 20.8% for n = 0 and 23.5% for n = 1\" (the source gives these digits)")],
        "Computed predictions, not constants; their values beyond the digits shown are not in the files read.")

    flag("F5.1", K5, "Items held, and added into the totals, in two files", [
        Q("GEO", 500, "| S-a | Ω, angular distance/time (number) | NOT FIXED |"), Q("GRN", 334, "| K-S.8 | Ω (number) | NOT FIXED |"),
        Q("GEO", 581, "| G-d | λ_G, time² (number) | NOT FIXED |"), Q("GRN", 410, "| K-G.5 | λ_G (number) | NOT FIXED |"),
        Q("COL", 433, "λ_G (F_G = 1 + λ_G eᵀ𝒯e) is the Geometry's constant, counted in its file"),
        Q("GRN", 292, "| K-1.7 | the tick's size (number) | NOT FIXED |"), Q("GRN", 292, "Home of the tick: TM-5, the Collapse file"),
        Q("COL", 331, "| TM-5 | The collapse tick τ (number) | NOT FIXED |"),
        Q("GRN", 266, "| K-M3.3 | A3, the old/new pairing and its phase law (function) | NOT FIXED (UNTRACED) |"),
        Q("COL", 487, "| X-20 | The physical pairing of the old and new wave (function) | NOT FIXED |"),
        Q("GEO", 624, "Shared with Granularity."), Q("GRN", 442, "| K-X.2 | one unit s for every space, or one per space (choice) | FIXED"),
        Q("GRN", 453, "the Geometry and Collapse files point here"),
        Q("COL", 407, "| F-5 | The spectral cutoff ω_max of an admitted flavour class (number) | NOT FIXED |"),
        Q("COL", 425, "| I-6 | The spectral cutoff of an admitted inertia class (number) | NOT FIXED |"),
        Q("GEO", 636, "One item is counted in two rows: AN-3 (M3-e and X-k)."),
        Q("GRN", 290, "| K-1.5 | η and E in the pure-time bound (numbers) | NOT FIXED | as K-M3.5, K-M3.6 |")],
        "Also: Granularity holds six ratios of the Geometry's NOT FIXED constants as rows of its own (K-Q.8 ω₁ = πv_q/L_q, K-C.7 ν_C, K-F.7 v_F/L_F, K-I.6 ν_I, K-G.6 v_G/a_G, K-E.5 c_E/R_E). Adding the three files' NOT FIXED totals takes each of these twice. Known state (THEORY_COMMON section 2): “the same item is held by two files at 24 places”; these are the ones met in the Layer 3 tables.")
    flag("F5.2", K5, "Fixed values whose anchor the anchors file does not hold", [
        Q("COL", 336, "mean 2.1969803(22) μs (MuLan, an evaluated value, IMPORT)"),
        Q("CONST6", 174, "NIST, CODATA \"Newtonian constant of gravitation\", \"Source: 2022 CODATA\""),
        Q("CONST6", 172, "DEFINITION: the second")])
    flag("F5.3", K5, "The one unit stands FIXED in eight rows of two files; its number is AN-1's", [
        Q("GEO", 624, "DEFINED (one unit; AXIOM; AN-1), counted FIXED"), Q("GRN", 309, "FIXED: s_q = s = ħ"),
        Q("GRN", 355, "FIXED: s = ħ (one unit, by the axiom, K-X.2)"), Q("GRN", 372, "FIXED: s = ħ (one unit, by the axiom, K-X.2)"),
        Q("GRN", 391, "FIXED: s = ħ (one unit, by the axiom, K-X.2)"), Q("GRN", 408, "FIXED: s = ħ (one unit, by the axiom, K-X.2)"),
        Q("GRN", 426, "FIXED: s = ħ (one unit, by the axiom, K-X.2)"), Q("GRN", 442, "FIXED: one unit, s = s* = ħ, by the axiom")],
        "Each row fixes the unit of its own space; the totals of FIXED rows include all eight.")
    flag("F5.4", K5, "Symbols with more than one meaning across these files", [
        Q("SUM-E", 202, "g = −F_z(0) / (q q_s λ C η)"), Q("GEO", 600, "g = −F_z(0)/(q_Qq_sλC_rsη)"),
        Q("COL", 371, "S*/Q = C/Q − n*/2 with C = Q(√3/4, 0, 3/4)"),
        Q("FU", 64, "(This \\(\\eta\\) is a charge-coupling constant, not the overlap limit of the minimum step.)"),
        Q("GRN", 267, "what fixes MIN-1's c against C beyond RP premise 2"),
        Q("OBS", 33, "the volt conversion with 3 × 10¹⁰ (L8; whether that is C is QS-14)"),
        Q("AN2", 88, "The reduction also holds the shell step (L8)."),
        Q("OBS", 74, "L1 with the shell step L8, IMPORT")],
        "C: the unit of every speed (AN-2); the inertia page's clock-comparison speed; the C in g's formula on the charge-coupling page, where the Geometry's row E-d writes C_rs; a vector in the Collapse's row S-5. L8, a label of an imported law: the volt conversion inside κ_Q's reduction (the Geometry's row Q-d; the observations file's line 33) and the shell step inside G's reduction (AN-4; the observations file's line 74). η: the charge-coupling dial (E-e) and the separation margin (K-M3.5). c: C, and MIN-1's c. g: the charge-coupling energy per charge squared (E-d), the local acceleration (1-j) and the sign of a 2π turn (S-i).")
    return F


# ---------------------------------------------------------------- the digit check (rule 11)
getcontext().prec = 80


def dpi():
    getcontext().prec += 5
    three = Decimal(3)
    lasts, t, s, n, na, d, da = 0, three, 3, 1, 0, 0, 24
    while s != lasts:
        lasts = s
        n, na = n + na, na + 8
        d, da = d + da, da + 32
        t = (t * n) / d
        s += t
    getcontext().prec -= 5
    return +s


def dcos(x):
    getcontext().prec += 5
    i, lasts, s, fact, num, sign = 0, 0, Decimal(1), 1, 1, 1
    while s != lasts:
        lasts = s
        i += 2
        fact *= i * (i - 1)
        num *= x * x
        sign *= -1
        s += num / fact * sign
    getcontext().prec -= 5
    return +s


def dsin(x):
    getcontext().prec += 5
    i, lasts, s, fact, num, sign = 1, 0, x, 1, x, 1
    while s != lasts:
        lasts = s
        i += 2
        fact *= i * (i - 1)
        num *= x * x
        sign *= -1
        s += num / fact * sign
    getcontext().prec -= 5
    return +s


def num(s):
    """A digit string as the file prints it, read as a number (a Unicode minus, spaces, and "x 10-5" handled)."""
    t = s.replace("−", "-").replace(" ", "")
    m = re.fullmatch(r"(-?[0-9.]+)x10(-?[0-9]+)", t)
    return f"{m.group(1)}e{m.group(2)}" if m else t


def sig(s):
    t = num(s).split("e")[0].lstrip("-").lstrip("0").replace(".", "").lstrip("0")
    return len(t)


def agree(shown, exact):
    """Does the digit string `shown` equal `exact` correctly rounded, or cut, at its own last place?"""
    d = Decimal(num(shown))
    q = Decimal(1).scaleb(d.as_tuple().exponent)
    r = exact.quantize(q, rounding=ROUND_HALF_EVEN)
    c = exact.quantize(q, rounding=ROUND_DOWN)
    if d == r and d == c:
        return "AGREES (rounded and cut give the same digits)"
    if d == r:
        return "AGREES (correctly rounded)"
    if d == c:
        return "AGREES ONLY AS CUT (not rounded)"
    rel = abs(d - exact) / abs(exact)
    if rel < Decimal("2e-16") * 8:
        return f"AGREES TO DOUBLE PRECISION ONLY: correctly rounded it is {r}; relative difference {rel:.2e}, the size of a binary floating-point rounding"
    return f"DOES NOT AGREE: correctly rounded it is {r}"


def digit_checks():
    out = []
    PI = dpi()
    h = Decimal("6.62607015")
    hbar = h / (2 * PI)
    C = Decimal(299792458)
    r1, r2 = Decimal("1.04549264"), Decimal("1.04587872")
    s3, s5, s15 = Decimal(3).sqrt(), Decimal(5).sqrt(), Decimal(15).sqrt()

    def add(where, what, shown, exact, note=""):
        out.append({"at": where, "what": what, "shown": shown, "significant_digits_shown": sig(shown),
                    "evaluated_here": f"{exact:.40g}" if isinstance(exact, Decimal) else str(exact), "verdict": agree(shown, exact), "note": note})

    add(at("AN2", 85), "ħ = h/(2π), in units of 10⁻³⁴ J s", "1.0545718176461563912624280033", hbar)
    add(at("AN2", 85), "ħ as II-gran gives it", "1.05457181764616", hbar)
    add(at("MCS", 83), "ħ as the minimum-step page displays it (II-M)", "1.0545718176461564", hbar, "the page says the display is rounded")
    add(at("AN2", 85), "ħc = hC/(2π), in units of 10⁻²⁶ J m", "3.16152677349668998788973014158", hbar * C / Decimal(10) ** 8)
    add(at("MCS", 282), "ħc as the minimum-step page displays it", "3.16152677350", hbar * C / Decimal(10) ** 8)
    add(at("AN2", 85), "ħc/√2, in units of 10⁻²⁶ J m", "2.23553702044233556441443258561", hbar * C / Decimal(10) ** 8 / Decimal(2).sqrt())
    add(at("MCS", 285), "ħc/√2 as the minimum-step page displays it", "2.23553702044", hbar * C / Decimal(10) ** 8 / Decimal(2).sqrt())
    add(at("AN2", 85), "100 × (1 − 1.04549264/ħ), ħ in 10⁻²⁷ erg s (percent)", "0.86093497799148987475", 100 * (1 - r1 / hbar))
    add(at("AN2", 85), "100 × (1 − 1.04587872/ħ) (percent)", "0.82432485874311616493", 100 * (1 - r2 / hbar))
    add(at("AN2", 85), "ħ − 1.04549264, in 10⁻²⁷ erg s", "0.0090791776461563912624", hbar - r1)
    add(at("AN2", 85), "ħ − 1.04587872, in 10⁻²⁷ erg s", "0.0086930976461563912624", hbar - r2)
    add(at("AN2", 85), "(ħ − 1.04587872)/0.00568", "1.5304749377035900110", (hbar - r2) / Decimal("0.00568"))
    add(at("AN2", 85), "2π × 1.04549264", "6.5690239944123968199", 2 * PI * r1)
    add(at("AN2", 85), "2π × 1.04587872", "6.5714498065957927146", 2 * PI * r2)
    add(at("AN2", 85), "100 × (1 − 6.569/6.62607015) (percent)", "0.86129709930704551928", 100 * (1 - Decimal("6.569") / h))
    add(at("AN2", 85), "100 × (1 − 6.584/6.62607015) (percent)", "0.63491857236072274303", 100 * (1 - Decimal("6.584") / h))
    add(at("GRN", 313), "√3/2", "0.8660254037844386467637232", s3 / 2)
    add(at("GRN", 337), "√3", "1.732050807568877293527446", s3)
    add(at("GRN", 337), "√5", "2.236067977499789696409174", s5)
    add(at("GRN", 337), "√15 − √3", "2.140932538638539591651819", s15 - s3)
    add(at("GRN", 339), "(3√3 + √15)/4", "2.2672839422285121914", (3 * s3 + s15) / 4)
    add(at("GRN", 339), "(3√3 + √15)/4, G1's results data", "2.267283942228512", (3 * s3 + s15) / 4)
    add(at("GRN", 339), "(3√3 + √15)/4, as II-gran gives it", "2.2672839422", (3 * s3 + s15) / 4)
    a = 4 * s3 / 19
    ca, sa = dcos(a), dsin(a)
    n = [s3 * (1 - ca) / 4, sa / 2, (3 + ca) / 4]
    for i, (s30, s17, s10) in enumerate(zip(("0.028469982837097795836", "0.17830755624104105342", "0.98356284774517756213"),
                                            ("0.02846998283709777", "0.17830755624104105", "0.9835628477451775"),
                                            ("0.0284699828", "0.1783075562", "0.9835628477"))):
        add(at("COL", 371), f"n*[{i + 1}], 30-digit evaluation (20 shown)", s30, n[i])
        add(at("COL", 371), f"n*[{i + 1}], C1's results data", s17, n[i])
        add(at("COL", 371), f"n*[{i + 1}], C1 (40) display", s10, n[i])
    S = [s3 / 4 - n[0] / 2, -n[1] / 2, Decimal(3) / 4 - n[2] / 2]
    for i, sh in enumerate(("0.4187777105", "−0.0891537781", "0.2582185761")):
        add(at("COL", 371), f"S*/Q[{i + 1}] = C/Q − n*/2, displayed", sh, S[i])
    add(at("COL", 371), "−√3/4, displayed", "−0.4330127019", -s3 / 4)
    tau = Decimal("2.1969803")
    add(at("COL", 336), "λ_μ = 1/τ in s⁻¹, τ = 2.1969803 μs", "455170.22", Decimal(10) ** 6 / tau)
    add(at("COL", 336), "δλ = δτ/τ² in s⁻¹, δτ = 0.0000022 μs", "0.46", Decimal("0.0000022") * Decimal(10) ** 6 / tau ** 2)
    add(at("SUM-F", 196), "508.7/(96π) = 5087/(960π), ns⁻¹ (a display on the page)", "1.687", Decimal(5087) / (960 * PI),
        "a display; 508.7/96 = 5087/960 exactly, so the page and the Geometry's row F-a give the same bound")
    gC2 = Decimal("9.796") / C ** 2
    add(at("GEO", 463), "g/C² with g = 9.796 m/s², per metre, in units of 10⁻¹⁶", "1.09", gC2 * Decimal(10) ** 16, "a display at three digits")
    add(at("OBS", 34), "100 × (6.584/6.569 − 1) (percent)", "0.23", 100 * (Decimal("6.584") / Decimal("6.569") - 1), "a display")
    # the comparison of OBS line 74, from the file's own numbers
    pr, prs, chou, chous, bw, bws = (Decimal("5.13e-15") / Decimal("45.11"), Decimal("0.51e-15") / Decimal("45.11"),
                                     Decimal("4.1e-17") / Decimal("0.33"), Decimal("1.6e-17") / Decimal("0.33"),
                                     Decimal("9.8e-17"), Decimal("2.3e-17"))
    add(at("OBS", 70), "Pound and Rebka per metre, 5.13 × 10⁻¹⁵/45.11 m, in units of 10⁻¹⁶", "1.14", pr * Decimal(10) ** 16)
    add(at("OBS", 71), "Chou per metre, 4.1 × 10⁻¹⁷/0.33 m, in units of 10⁻¹⁶", "1.24", chou * Decimal(10) ** 16)
    dist = [abs(pr - gC2) / prs, abs(chou - gC2) / chous, abs(bw - gC2) / bws]
    out.append({"at": at("OBS", 74), "what": "the three readings' distances from g/C², in standard errors, from the file's own numbers",
                "shown": "0.2, 0.3 and 0.5", "significant_digits_shown": 1,
                "evaluated_here": ", ".join(f"{x:.6f}" for x in dist) + " (six decimals shown)",
                "verdict": "DOES NOT AGREE: none of the three evaluates to 0.2 (Pound and Rebka 0.42, Chou 0.31, Bothwell 0.48, at two digits); \"within 0.3 and 0.5\" hold for Chou and Bothwell"
                if not any(abs(x - Decimal("0.2")) < Decimal("0.05") for x in dist) else "AGREES",
                "note": "per metre: Pound and Rebka 5.13/0.51 × 10⁻¹⁵ over 45.11 m; Chou 4.1/1.6 × 10⁻¹⁷ over 0.33 m; Bothwell 9.8/2.3 × 10⁻²⁰ per mm; g/C² from g = 9.796 m/s² and C = 299 792 458 m/s, unrounded"})
    dmu, p = Decimal("105.6583745"), Decimal("29.79200")
    d0 = (dmu ** 2 + p ** 2).sqrt() + p
    d2 = (dmu ** 2 + p ** 2).sqrt() + (4 + p ** 2).sqrt()
    add(at("PAT-I", 95), "D_π with D_ν = 0, MeV", "139.57020989", d0)
    add(at("PAT-I", 95), "D_π with D_ν = 2 MeV", "139.63726654", d2)
    add(at("PAT-I", 96), "the shift, MeV", "0.06705665", d2 - d0)
    add(at("CONST6", 175), "G's relative standard uncertainty, 0.000 15/6.674 30", "2.2 x 10-5", Decimal("0.00015") / Decimal("6.67430"), "a display")
    for c in out:
        if c["verdict"].startswith("DOES NOT"):
            pass
    return out


# ---------------------------------------------------------------- the page
def esc(s):
    """Make text safe inside a Markdown table cell: escape every bar not already escaped."""
    return re.sub(r"(?<!\\)\|", r"\\|", s)


def qt(x):
    """Render a quotation object, or this file's own words."""
    if isinstance(x, dict) and "quote" in x:
        return f"“{esc(x['quote'])}” ({x['at']})"
    if isinstance(x, list):
        return "; ".join(qt(i) for i in x)
    return esc(str(x))


def cell_for(v):
    st = v["state"]
    if st == "NOT FIXED":
        s = f"**Would fix it:** “{esc(v['data_that_would_fix_it'])}”"
        if v.get("on_file_now"):
            s += f" **On file now:** “{esc(v['on_file_now'])}”"
        return s
    if st == "FREE BY RESULT":
        return f"**Free by:** “{esc(v['what_leaves_it_free'])}”"
    if st == "POINTER":
        return f"**Held by:** “{esc(v['held_by'])}” **The row keeps:** “{esc(v['what_the_row_keeps'])}”"
    f = v["fixed"]
    parts = ["**Value:** " + (("“" + esc(f["value"]["quote"]) + "”") if isinstance(f["value"], dict) else esc(f["value"]))]
    for k, lab in (("value_inputs", "Inputs on file"), ("value_more", "Also"), ("value_note", "Note")):
        if k in f:
            parts.append(f"**{lab}:** " + (("“" + esc(f[k]['quote']) + "”") if isinstance(f[k], dict) else esc(f[k])))
    for k, lab in (("uncertainty", "Uncertainty"), ("uncertainty_decision", "Decision on it"), ("unit", "Unit"), ("anchor", "Anchor")):
        if k in f:
            parts.append(f"**{lab}:** " + (("“" + esc(f[k]['quote']) + "”") if isinstance(f[k], dict) else esc(f[k])))
    if "fixed_by" in f:
        parts.append("**Fixed by, in the row's words:** “" + esc(f["fixed_by"]["quote"]) + "”")
    if "anchor_source" in f:
        parts.append("**The anchor's source, as the files name it:** " + qt(f["anchor_source"]))
    if "test" in f:
        parts.append("**Test:** “" + esc(f["test"]["quote"]) + "”")
    if v["object_key"] == "GRN" and v.get("rests_on_it_or_source"):
        parts.append("**Source; what rests on it (the row's last column):** “" + esc(v["rests_on_it_or_source"]) + "”")
    return " ".join(parts)


def write_md(data, path):
    D = data
    o = []
    w = o.append
    stamp = os.environ.get("LIB_ANCHORS_STAMP", "4 December 2026")
    c = D["counts"]
    t = c["all three"]
    w(f"STATE (LIB-ANCHORS, {stamp}): DONE, a candidate. THEORY_COMMON read, with the physics instructions handed to this task and the words file; GR_PROMPT.md not read (this file derives nothing: it copies rows and flags where files differ). Read only on every source; three new files under `library\\`: this page, `ANCHORS_candidate.json` (the same content, for machines) and `ANCHORS_candidate_build.py` (builds both; every quotation and every value is checked by it against the line it cites). Next: the controlling session's review; the questions of section 9.")
    w("")
    w("# The anchors: a candidate")
    w("")
    w("**What the index promises.** “The anchors. The observations that fix each constant of the Geometry, Granularity and the Collapse, each with its full value, its uncertainty, its unit and its source.” The author (2 December 2026): “Each section should also have a list of all constants in the space, and what is required for it to be unique. We'll show what constants are fixed, and which aren't. For the ones that aren't fixed, we'll show what data would be needed to fix them.”")
    w("")
    w("**What this file is.** A list of what is ON FILE, and only that: the anchors file (`ANCHORS_v0.2.md`), the observations file (`OBSERVATIONS_v0.1.md`), the constants tables (Layer 3) of the three object files, section 5 of the published axioms page, Document 6's reference file of constants, and, on the site, section 4 of the seven “at a Glance” pages, section A of the seven Patterns pages, the Fundamental Units page and the minimum-step page. No value here is new. Each value is copied by the build script from the line it cites, character for character; nothing is rounded and nothing is padded. Where this file adds an evaluation (section 5 only), it says so and shows every digit it computed.")
    w("")
    w("**How to read a row.** Text between “ and ” is the file's own, checked against the line given as `file:line`. Everything else is this file's words. For an `.html` source the line is the page's source line, and the quoted text is that line with its tags removed (a subscript is written with _, a superscript with ^). States are the files' own, read from the first words of each row's State column: FIXED; NOT FIXED; FREE BY RESULT (a constant that a proved result leaves free, so no reading can fix it alone); and POINTER (a row held elsewhere, which its file leaves out of its totals). A fixed row gives its value, uncertainty, unit and anchor; where the row names no observation, the anchor says so, and the row's own words say what fixes it (an axiom, a derivation, a selection, a convention). A row that is not fixed gives the data that would fix it, in the file's words. Rows are grouped by object (the Geometry, Granularity, the Collapse), then by space in the order of the Geometry's line, **M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E**, then what belongs to no single space. The matches between a page's constant and a table's row (section 4) are this file's, by symbol and name; no file states them.")
    w("")
    w("## 0. Sources read, and how much")
    w("")
    w("| Key | File | Read |")
    w("|---|---|---|")
    for k, v in D["sources"].items():
        w(f"| {k} | `{v['path']}` | {v['read']} |")
    w("")
    w("## 1. How many rows, in each state")
    w("")
    w("| Object | Rows | FIXED | NOT FIXED | FREE BY RESULT | POINTER (left out of the file's totals) |")
    w("|---|---|---|---|---|---|")
    for obj in ("the Geometry", "Granularity", "the Collapse", "all three"):
        x = c[obj]
        rows = sum(x.values())
        w(f"| {obj} | {rows} | {x.get('FIXED', 0)} | {x.get('NOT FIXED', 0)} | {x.get('FREE BY RESULT', 0)} | {x.get('POINTER', 0)} |")
    w("")
    nobs = [v for v in D["constants"] if v["state"] == "FIXED" and isinstance(v["fixed"].get("anchor"), str) and not v["fixed"]["anchor"].startswith("none")]
    w(f"These are the files' own totals, row for row: the Geometry's “91 items · 35 FIXED · 51 NOT FIXED · 5 FREE BY RESULT”, Granularity's “items 87, fixed 46, not fixed 39, free by result 2” and the Collapse's “77 items; FIXED 37; NOT FIXED 38; FREE BY RESULT 2” all come out again when the build script reads the State column of every row. Of the {t.get('FIXED', 0)} FIXED rows, {len(nobs)} are fixed by an observation or carry a number that an anchor holds: " + ", ".join(v["id"] for v in nobs) + f". Nine of these carry AN-1's number: the eight rows of the one unit s = ħ (GEO:X-h; GRN:K-Q.6, K-C.4, K-F.4, K-I.4, K-G.3, K-E.3, K-X.2) and the Collapse's trigger threshold 𝒜_c = s* (COL:S-1). Every other FIXED row is a choice, a function, a zero or an identity, fixed by an axiom, a derivation, a selection or a convention, as its row says. The anchors (section 2): AN-1, AN-2, AN-8 and AN-10 carry a fixed value or unit; AN-4, AN-5 and AN-7 name the observation and hold no value for the constant itself in the AX files; AN-3, AN-6, AN-9 and AN-11 are not fixed. Flags (section 8): {c['flags']['all']} in all ({c['flags']['F1']} values with no source named; {c['flags']['F2']} values, states or anchors that two files give differently; {c['flags']['F3']} constants used that no table lists; {c['flags']['F4']} values under about ten significant digits with no stated uncertainty; {c['flags']['F5']} other findings), touching {c['constants with at least one flag']} table rows. Digit checks (section 5): {c['digit checks']['run']} run; {c['digit checks']['do not agree']} does not agree; the rest agree as section 5 says.")
    w("")
    w("## 2. The anchors, AN-1 to AN-11 (`ANCHORS_v0.2.md`), the homes of the fixed values")
    w("")
    w("Every entry gives the anchors file's line, its entry in the observations file, and the anchors file's own columns, word for word, in the JSON. Here: the state, the value, its uncertainty, its unit, the anchor, its source, and the tests, quoted.")
    w("")
    for a in D["anchors"]:
        s = a["summary"]
        w(f"### {a['id']}. {esc(s['symbol'])} · {s['state']}")
        w("")
        w(f"- **On file:** `{a['file']}:{a['line']}`; `{a['observations_file_entry']}`.")
        for k, lab in (("value", "Value"), ("value_inputs", "Readings on file"),
                       ("uncertainty", "Uncertainty"), ("unit", "Unit"), ("anchor", "Anchor"),
                       ("how_the_unit_is_fixed", "How the unit is fixed"), ("label", "Label"),
                       ("label_of_the_number", "Label of the number"), ("source", "Source, as the file names it"),
                       ("readings_on_file", "Readings on file"),
                       ("value_elsewhere", "A value in another file"), ("general_form_elsewhere", "The general form in another file"),
                       ("data_that_would_fix_it", "Data that would fix it"), ("tests", "Tests"), ("note", "Note"),
                       ("established_physics", "Established physics, in the file's words")):
            if k in s:
                w(f"- **{lab}:** {qt(s[k])}")
        if a["flags"]:
            w(f"- **Flags:** {', '.join(a['flags'])}.")
        w("")
    w("**Candidate anchors that no document has placed** (`OBSERVATIONS_v0.1.md`, “Candidate anchors that the packets name for a number but no document has placed”):")
    w("")
    for ca in D["candidate_anchors"]:
        w(f"- **{ca['id']}** ({ca['state']}): constant {qt(ca['constant'])}; value {qt(ca['value'])}; source {qt(ca['source'])}" + (f"; label {qt(ca['label'])}" if "label" in ca else "") + ".")
    w("")
    w("## 3. The constants, by object and space (the Layer 3 tables)")
    w("")
    for key, objname in OBJECTS:
        w(f"### 3.{[k for k, _ in OBJECTS].index(key) + 1} {objname[0].upper() + objname[1:]} (`{SHORT[key]}`)")
        w("")
        for heading, sym in SPACES:
            rows = [v for v in D["constants"] if v["object_key"] == key and v["space"] == sym]
            if not rows:
                continue
            x = {}
            for v in rows:
                x[v["state"]] = x.get(v["state"], 0) + 1
            w(f"#### {objname[0].upper() + objname[1:]} · {sym} (“{rows[0]['space_heading_on_file']}”) · FIXED {x.get('FIXED', 0)}, NOT FIXED {x.get('NOT FIXED', 0)}, FREE BY RESULT {x.get('FREE BY RESULT', 0)}, POINTER {x.get('POINTER', 0)}")
            w("")
            w("| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |")
            w("|---|---|---|---|---|---|")
            for v in rows:
                pages = "; ".join(f"{p['page']}:{p['line']} ({p['constant']}, “{p['state_on_page']}”)" for p in v["also_on_pages"])
                extra = f" **On the site:** {pages}." if pages else ""
                w(f"| {v['row']} | “{esc(v['symbol_and_name'])}” | {v['state']} | {cell_for(v)}{extra} | {v['line']} | {', '.join(v['flags'])} |")
            w("")
    w("## 4. The same constants on the other pages")
    w("")
    w("### 4.1 Section 4 of the seven “at a Glance” pages (site, 28 to 30 November)")
    w("")
    w("| Page | Line | Constant | What it is, in the page's words | State on the page | How it is fixed, in the page's words | The rows that hold it (this file's match) | Flag |")
    w("|---|---|---|---|---|---|---|---|")
    for s in D["pages"]["summaries"]:
        w(f"| {s['page']} | {s['line']} | {esc(s['constant'])} | “{esc(s['what_it_is'])}” | “{esc(s['state_on_page'])}” | “{esc(s['how_it_is_fixed'])}” | {', '.join(s['matches'] or [])} | {s['flag'] or 'agrees with the rows'} |")
    w("")
    w("### 4.2 Section A of the seven Patterns pages: what each says of its anchors")
    w("")
    for p in D["pages"]["patterns_A"]:
        w(f"- {qt(p)}")
    w("")
    w("The electric page names two anchors, a drop's charge step for the product κs* and the stopping-potential slope for the action conversion (s* = eS_V/(2π), κ = 2π/S_V), and says their raw readings are absent from its package; the gravitational-coupling page names one source anchor, G, with no series to evaluate it on; the other five pages name no eligible numerical anchor for a constant of their space.")
    w("")
    fu = D["pages"]["fundamental_units"]
    w("### 4.3 The Fundamental Units page")
    w("")
    w(f"- **The three it gives as fixed:** {qt(fu['the_three_fixed'])}")
    w(f"- **Planck's constant:** {qt(fu['h'])}; {qt(fu['routes'])}")
    w(f"- **C:** {qt(fu['C_reading'])} {qt(fu['C_on_the_list'])}")
    w(f"- **The vibration:** {qt(fu['the_vibration'])}; {qt(fu['units_from_the_vibration'])}; {qt(fu['SI_comparison'])}")
    w("- **The 24 constants it proves not forced, and the readings that would fix them** (the page's table, row for row):")
    w("")
    w("| Space | Constants | Readings that would fix them, in order | At |")
    w("|---|---|---|---|")
    for r in fu["the_24_not_forced"]:
        w(f"| {esc(r['space'])} | {esc(r['constants'])} | “{esc(r['readings_that_would_fix_them'])}” | {r['at']} |")
    w("")
    w("Against the tables: every one of the 24 is NOT FIXED or a pointer in the Layer 3 rows, except s_S, which the library holds FIXED as the one unit (flag F2.2), and C of the inertia space, which no table holds (flags F2.4, F3.2). The tables hold more open items than the 24, among them the spin storage coefficient I and length per radian, ε, the inertia spring, the tide 𝒯, the flavour drive and the charge-coupling marks.")
    w("")
    w("### 4.4 The minimum-step page")
    w("")
    for p in D["pages"]["minimum_collapse_step"]:
        w(f"- **{p['what']}:** “{esc(p['quote'])}” ({p['at']})")
    w("")
    w("Every digit here agrees with AN-1 and AN-2 (section 5); the page says its ħ is a rounded display, and AN-1 holds the full value.")
    w("")
    w("### 4.5 Document 6's reference file, section 4 (3 December)")
    w("")
    w("| Line | Symbol | Value, as printed | Standard uncertainty, as printed | Unit | Anchor | Source and address |")
    w("|---|---|---|---|---|---|---|")
    for r in D["pages"]["constants_doc6"]:
        w(f"| {r['line']} | {esc(r['symbol'])} | {esc(r['value_as_printed'])} | {esc(r['standard_uncertainty_as_printed'])} | {esc(r['unit'])} | {esc(r['anchor'])} | {esc(r['source_and_address'])} |")
    w("")
    w(f"- **The author's decision on G:** {qt(D['pages']['constants_doc6_decision_on_G'])}")
    w(f"- **What is not yet understood about G:** {qt(D['pages']['constants_doc6_G_step'])}")
    w(f"- **The second:** {qt(D['pages']['constants_doc6_second'])}")
    w("")
    w("### 4.6 The published axioms page, section 5 “Numbers fixed by observation”")
    w("")
    w("| Line | Id | In words (not load bearing) | In mathematics (load bearing) |")
    w("|---|---|---|---|")
    for r in D["pages"]["axioms_gr"]:
        w(f"| {r['line']} | {r['id']} | “{esc(r['in_words'])}” | “{esc(r['in_mathematics'])}” |")
    w("")
    w("## 5. The digit check (item 11 of the physics working notes: full precision)")
    w("")
    w("Every digit string in the column **Shown on file** is the file's; the column **Evaluated here** is this file's evaluation of the same exact expression from the file's own inputs, in decimal arithmetic at 80 digits (π by series; 40 significant digits shown). A string agrees when it equals the exact value correctly rounded, or cut, at its own last digit. This adds no value to the library: it checks the files' arithmetic.")
    w("")
    w("| At | What | Shown on file | Digits shown | Evaluated here | Verdict | Note |")
    w("|---|---|---|---|---|---|---|")
    for ck in D["digit_check"]:
        w(f"| {ck['at']} | {esc(ck['what'])} | “{ck['shown']}” | {ck['significant_digits_shown']} | {ck['evaluated_here']} | {esc(ck['verdict'])} | {esc(ck['note'])} |")
    w("")
    w("**What the check finds.** Every value the anchors file holds at full precision (ħ, ħC, ħC/√2, the route percentages, the differences, the ratio, the routes times 2π, the printed h values' distances) agrees at every digit shown, and so do the shorter strings of the sources it names (II-gran, II-M, the minimum-step page). The surds of Granularity's rows agree at every digit. The Collapse's worked event agrees at every digit of its 30-digit evaluation and of its displays; of its results data, which are double-precision outputs and not exact values, one string differs from the exact value in its last two digits by the size of a binary rounding and one is cut rather than rounded. The muon's rate and its uncertainty agree. The flavour bound and g/C² are correctly rounded displays of the values evaluated in the table. One computed statement does not come out of the file's own numbers: `OBSERVATIONS_v0.1.md` line 74 says the three clock readings lie “within 0.2, 0.3 and 0.5 of their standard errors” of g/C²; from its own numbers they lie 0.42 (Pound and Rebka), 0.31 (Chou) and 0.48 (Bothwell) of their standard errors from it (two digits shown; the table shows six decimals). The conclusion drawn there (line 76), that these readings do not decide between the two accounts, does not change.")
    w("")
    w("## 6. What fixes no number")
    w("")
    w("The constraints, which help choose the Geometry and fix no number, and the observations that decide, which are not anchors, stand in `ANCHORS_v0.2.md` lines 99 to 123 and in `OBSERVATIONS_v0.1.md` Parts 2 to 4 (lines 137 to 286). This file does not copy them. Also on file and not copied: the far normalization f → 1, which the anchors file calls “a choice of unit” and not an anchor (`ANCHORS_v0.2.md`:97); the spin page's magnetic entries, which it keeps “as signed response constraints” (`Spin-from-Internal-Geometry\\Patterns.html`:114); and the inertia page's three close cases of energy against inertia (`Inertia\\Patterns.html`:93 to 96), whose computed values section 5 checks.")
    w("")
    w("## 7. Premises, laws, established physics, watering down")
    w("")
    w("- **Premises of this file.** None of its own. It copies rows and quotes; its only calculations are the evaluations of section 5, which are arithmetic on the files' digits (DERIVED).")
    w("- **Laws and imports the fixed values rest on, as the files label them, all IMPORT:** L5 (the photoelectric relation) and L8 (the volt conversion; QS-14) under κ_Q; L6 (Stokes's drag with the slip correction) under Millikan's test of the unit; L7 and L8 (the torsion reduction, the shell step) under G; L15 (the conventional α); I2 (SI defining values; evaluated values); I3 (s_S = ħ as received); the Bethe–Bloch and GEANT corrections under c/a; MuLan's evaluated mean under λ_μ; the IP3 clock and RP premise 2 under the reach of one cycle and the inertia page's C; CODATA's adjustment under Document 6's G. Unreviewed laws and imports: these; none added here.")
    w("- **Established physics, in the files' words.** The premise the files name at the anchors is general relativity's GR1, one universal G that sets the response of every energy, equal fall, λ_G = 0: at AN-4 (“inside its reduction, one universal G sets the response of every energy. That is GR1”), at AN-5 (“L1's one universal G is GR1”) and at AN-9 (“General relativity's premise is λ_G = 0 (GR1), and the burden is on it”). The observations that would decide, as named there: “a differential release of two bodies with different s_G in an independently measured varying tide” and “a rotated held receiver” (AN-9); SURF (AN-5); TWO (AN-4). The clocks at two heights decide nothing between the two accounts, in the observations file's words: “At first order both our account and general relativity's give gΔh/C², so these readings do not decide between the two accounts, or between n = 0 and n = 1.” (`OBSERVATIONS_v0.1.md`:76). Agreement is not a result.")
    w("- **Watering down: none.** Every NOT FIXED, “not on file” and “not yet understood” here is the file's own state, quoted. Where two files differ, both are given (section 8) and neither is chosen.")
    w("")
    w("## 8. Flags")
    w("")
    kinds = []
    for f in D["flags"]:
        if f["kind"] not in kinds:
            kinds.append(f["kind"])
    for i, kd in enumerate(kinds, 1):
        w(f"### 8.{i} {kd[0].upper() + kd[1:]}")
        w("")
        for f in [f for f in D["flags"] if f["kind"] == kd]:
            w(f"**{f['id']}. {esc(f['title'])}.** " + (esc(f["note"]) if f["note"] else ""))
            w("")
            for p in f["places"]:
                w(f"- {qt(p)}")
            w("")
    w("## 9. For the author")
    w("")
    w("1. **G.** Two files give G two different anchors. The anchors file of 2 December (AN-4) names Cavendish's torsion readings of 1798 as the observation that fixes G and writes no value, and the Geometry's table says G is NOT FIXED on file; Document 6's reference file of 3 December carries CODATA 2022's value, “6.674 30(15) x 10-11 m3 kg-1 s-2”, which you approved for Document 6 on 3 December. Which observation should the anchors file name as the one that fixes G: Cavendish's 1798 readings, CODATA 2022's adjusted value of 16 laboratory readings, or one of them to fix G and the other to test it?")
    w("2. **The units of length and time.** The anchors file keeps the unit of length open until one internal vibration is registered (AN-3, “NOT YET REGISTERED”; your question 10 is still open there), and the Geometry's table keeps the unit of time open with it. Document 6's reference file uses the SI second, fixed by the caesium-133 frequency 9 192 631 770 Hz, and the SI metre, fixed through C. Should the anchors file list the SI second and metre as imported definitions of units beside AN-3 until an internal vibration is registered, or keep both units open, as AN-3 and the Geometry's rows say now?")
    w("3. **The uncertainty of κ_Q.** κ_Q is fixed through Millikan's 1916 stopping-potential slopes, printed at four digits with no uncertainty (only “perhaps as much as 1 per cent” for lithium), and no decision on their uncertainty is on file, which item 11 of the physics working notes asks for. Should κ_Q's anchor carry Millikan's “perhaps as much as 1 per cent” as its uncertainty, or carry the slopes with no uncertainty, marked as undecided, until a reading with a stated uncertainty is on file?")
    w("")
    w("## 10. For the controlling session")
    w("")
    w("- F2.5: AN-11 lists κ_Q among the constants not yet fixed while AN-7 and the Geometry's row Q-d hold it FIXED; the next version of the anchors file would settle which line stands.")
    w("- F2.7 and the digit check of `OBSERVATIONS_v0.1.md` line 74: the observations file predates the anchors file of 2 December and was not updated; its line 74 states distances that its own numbers do not give.")
    w("- F2.1, F2.2, F2.4, F2.6: the site's constant tables (28 to 30 November) are behind the library on s_Q, s_S, C of the inertia space and I; they are the pages to rebuild from the library, not sources for it.")
    w("- F2.3: the axioms page and the site say G is fixed by Cavendish's readings; the only value on file is Document 6's CODATA value (question 1).")
    w("- F5.1: items held, and added into the totals, in two object files (Ω, I, λ_G, the tick, the old/new pairing, the one unit, the per-class cutoffs) and the six ratios Granularity holds as its own rows: for the fix round of the object files. A total of constants for the index should not add the three files' totals without removing these.")
    w("- This candidate rests on `ANCHORS_v0.2.md`, whose header links the v0.5 core, and on `OBSERVATIONS_v0.1.md`, whose header links v0.4; the v0.6 axiom files were not read for this task, so whether they change an anchor is not checked here.")
    w("")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(o) + "\n")


# ---------------------------------------------------------------- assemble
def rowview(r):
    v = dict(r)
    k = r["object_key"]
    if r["state"] == "NOT FIXED":
        v["on_file_now"] = r["column_4"] if k == "GEO" else ""
        v["data_that_would_fix_it"] = r["column_5"] if k == "GEO" else r["column_4"]
    elif r["state"] == "FREE BY RESULT":
        v["what_leaves_it_free"] = r["column_4"]
    elif r["state"] == "POINTER":
        v["held_by"] = r["state_on_file"]
        v["what_the_row_keeps"] = r["column_4"]
    else:
        det = FIXED_DETAIL.get(r["id"])
        if det:
            v["fixed"] = det
        else:
            v["fixed"] = {"value": {"quote": r["column_4"], "at": f"{r['file']}:{r['line']}"},
                          "uncertainty": "none stated in the row (the row's kind: " + (r["kind"] or "none named") + ")",
                          "unit": "none stated in the row", "anchor": "none named in the row: no observation fixes it on file"}
            if r["state_on_file"].strip() != "FIXED":
                v["fixed"]["fixed_by"] = {"quote": r["state_on_file"], "at": f"{r['file']}:{r['line']}"}
    v["rests_on_it_or_source"] = r["column_5"] if k != "GEO" else ""
    return v


def main():
    global ROWS
    ROWS = parse_layer3()
    build_fixed_detail()
    for rid in FIXED_DETAIL:
        st = [r for r in ROWS if r["id"] == rid][0]["state"]
        if st != "FIXED":
            FAILS.append(f"DETAIL FOR A ROW THAT IS NOT FIXED: {rid}")
    for r in ROWS:
        if r["state"] == "FIXED" and re.search(r"number|discrete", r["kind"]) and r["id"] not in FIXED_DETAIL:
            FAILS.append(f"NUMBER ROW WITHOUT DETAIL: {r['id']} ({r['kind']})")
    anchors, cands = build_anchors()
    pages = build_pages()
    flags = build_flags()
    checks = digit_checks()
    # which flags touch which rows
    touch = {}
    for f in flags:
        for p in f["places"]:
            m = re.match(r"(OBJECT_\w+)_v0\.1\.md:(\d+)", p["at"])
            if m:
                key = {"OBJECT_GEOMETRY": "GEO", "OBJECT_GRANULARITY": "GRN", "OBJECT_COLLAPSE": "COL"}[m.group(1)]
                for r in ROWS:
                    if r["object_key"] == key and r["line"] == int(m.group(2)):
                        touch.setdefault(r["id"], set()).add(f["id"])
    for s in pages["summaries"]:
        for rid in s["matches"] or []:
            if s["flag"]:
                touch.setdefault(rid, set()).add(s["flag"])
    constants = []
    for r in ROWS:
        v = rowview(r)
        v["also_on_pages"] = [{"page": s["page"], "line": s["line"], "constant": s["constant"], "state_on_page": s["state_on_page"],
                               "flag": s["flag"]} for s in pages["summaries"] if r["id"] in (s["matches"] or [])]
        v["flags"] = sorted(touch.get(r["id"], []))
        constants.append(v)
    for a in anchors:
        a["flags"] = sorted({f["id"] for f in flags for p in f["places"] if p["at"] == f"{SHORT['AN2']}:{a['line']}"})
    counts = {}
    for key, objname in OBJECTS:
        c = {}
        for r in ROWS:
            if r["object_key"] == key:
                c[r["state"]] = c.get(r["state"], 0) + 1
        counts[objname] = c
    tot = {}
    for c in counts.values():
        for k, v in c.items():
            tot[k] = tot.get(k, 0) + v
    counts["all three"] = tot
    counts["flags"] = {k: sum(1 for f in flags if f["id"].startswith(k)) for k in ("F1", "F2", "F3", "F4", "F5")}
    counts["flags"]["all"] = len(flags)
    counts["constants with at least one flag"] = sum(1 for v in constants if v["flags"])
    counts["digit checks"] = {"run": len(checks), "do not agree": sum(1 for c in checks if c["verdict"].startswith("DOES NOT")),
                              "agree only as cut": sum(1 for c in checks if "ONLY AS CUT" in c["verdict"])}
    data = {
        "title": "The anchors: a candidate",
        "file": "ANCHORS_candidate.json", "companion": "ANCHORS_candidate.md", "built_by": "ANCHORS_candidate_build.py",
        "written": "4 December 2026", "status": "candidate; nothing here is a new value: every value is copied from the file and line it cites",
        "sources": {k: {"path": v[0], "read": v[1]} for k, v in SRC.items()},
        "conventions": {
            "quote": "an object {quote, at} is the file's words, character for character, checked by the build script against the line it cites",
            "html": "for an .html source the line is the source line of the page, and the quoted text is that line with its tags removed (<sub> written _, <sup> written ^)",
            "states": "FIXED, NOT FIXED and FREE BY RESULT as the row's State column begins; POINTER for a row held elsewhere, which its file leaves out of its totals",
            "order": "by object (the Geometry, Granularity, the Collapse), then by space in the order of the Geometry's line M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E, then what belongs to no single space",
            "matches": "the matches between a page's constant and a table's row are this file's, by symbol and name; no file states them",
        },
        "counts": counts, "anchors": anchors, "candidate_anchors": cands, "constants": constants, "pages": pages,
        "flags": flags, "digit_check": checks, "build_failures": FAILS,
    }
    with open(os.path.join(HERE, "ANCHORS_candidate.json"), "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    if "write_md" in globals():
        write_md(data, os.path.join(HERE, "ANCHORS_candidate.md"))
        # every quotation on the page, wherever it stands, must be found word for word in a source
        corpus = []
        for k in SRC:
            corpus.append("\n".join(text(k, i) for i in range(1, len(lines(k)) + 1)))
        for extra in ("WAVE1_MESSAGES.md", "THEORY_COMMON.md"):
            with open(os.path.join(os.path.dirname(HERE), "specs", extra), encoding="utf-8") as fh:
                corpus.append(fh.read())
        corpus = "\n".join(corpus)
        page = open(os.path.join(HERE, "ANCHORS_candidate.md"), encoding="utf-8").read()
        spans = re.findall(r"“([^”]*)”", page)
        corpus_n = corpus.replace("\\|", "|")
        missing = [s for s in spans if s.strip() and s != " and " and s.replace("\\|", "|") not in corpus_n]
        print("quotations on the page:", len(spans), "not found in a source:", len(missing))
        for s in missing:
            print("   NOT FOUND:", s[:120])
            FAILS.append("PAGE QUOTE NOT FOUND: " + s[:80])
        data["page_quotation_check"] = {"quotations_on_the_page": len(spans), "not_found_in_a_source": len(missing)}
        data["build_failures"] = FAILS
        with open(os.path.join(HERE, "ANCHORS_candidate.json"), "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=1)
    print(json.dumps(counts, ensure_ascii=False))
    print("FAILURES:", len(FAILS))
    for f in FAILS:
        print("  ", f)
    for c in checks:
        if not c["verdict"].startswith("AGREES ("):
            print("CHECK:", c["at"], c["what"], c["shown"], "->", c["verdict"])


if __name__ == "__main__":
    sys.path.insert(0, HERE)
    main()
