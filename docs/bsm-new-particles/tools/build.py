# build.py: joins ..\parts\ into ..\bsm-new-particles.html and draws Pictures A to D.
# Adapted from pattern-overview\tools\build.py (itself from build-particle-overview's and doc3's),
# 6 December 2026 (build wave 8); none of them is changed.
# The census numbers the page states (3.1: the families, the whole charges, the spin degrees) are
# tallied here from census edition 5 and checked against the values written in the page; the tallies
# are written to ..\reviews\BUILD-bsm-new-particles_work\census_numbers.txt. Every other number in a
# drawing is a drawing constant (pixels); Pictures B and C are schematic and carry no value.
# Run: python -I -B -X utf8 build.py
import csv
import os
import re
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "bsm-new-particles.html")
WORK = os.path.join(ART, "reviews", "BUILD-bsm-new-particles_work")
CENSUS = r"LEAN\patterns\quarks\evidence\census-ed5\census.csv"
ORDER = ["p00_head.html", "p01_style.html", "p02a_style.html", "p02b_style.html", "p03_open.html",
         "p04_s1.html", "p05_s2.html", "p06_s3.html", "p07_s4.html", "p08_s5.html", "p09_s6.html",
         "p10_s7.html", "p11_appx.html", "p12_tail.html"]

# What the page states (3.1, 3.6, 3.9), checked against the census file below.
PAGE_FAMILIES = {"baryon": 708, "light meson": 234, "heavy meson": 166, "exotic or candidate": 56,
                 "lepton": 12, "quark": 12, "gauge or Higgs boson": 6, "search entry": 2}
PAGE_WHOLE = {-2: 26, -1: 282, 0: 567, 1: 282, 2: 26}
PAGE_DEGREES = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15}
PAGE_ROWS = {"CEN-1117": ("3518.9+-0.9", "3518.9", "0.9486832980505138", "MeV"),
             "CEN-0003": ("<1.76 E-23", "1.76e-23", "", "eV")}

SPACES = [("Q", "electric charge", 1, "pattern-charge"), ("S", "spin", 4, "pattern-spin"),
          ("C", "colour", 2, "pattern-colour"), ("F", "flavour", 3, "pattern-flavour"),
          ("I", "inertia", 5, "pattern-inertia"), ("G", "gravitational coupling", 6, "pattern-gravitational-coupling"),
          ("E", "charge coupling", 7, "pattern-charge-coupling")]


def census():
    with open(CENSUS, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    lines = ["census edition 5: %s" % CENSUS, "rows: %d" % len(rows)]
    assert len(rows) == 1196
    fam = {}
    for r in rows:
        fam[r["family"]] = fam.get(r["family"], 0) + 1
    lines.append("families: %s" % sorted(fam.items()))
    assert fam == PAGE_FAMILIES, fam
    pi = sum(fam[k] for k in ("baryon", "light meson", "heavy meson", "exotic or candidate"))
    assert pi == 1164 and len(rows) - pi == 32
    lines.append("Pi: %d   E: %d" % (pi, len(rows) - pi))
    whole = {}
    shares = 0
    for r in rows:
        if r["family"] == "quark":
            shares += 1
            continue
        if r["charge"] == "":
            continue
        q = Fraction(r["charge"]).limit_denominator(3)
        assert q.denominator == 1, (r["census_id"], r["charge"])
        whole[int(q)] = whole.get(int(q), 0) + 1
    lines.append("whole charges (non-quark rows): %s; quark rows read as shares: %d" % (sorted(whole.items()), shares))
    assert whole == PAGE_WHOLE, whole
    neg0 = sum(1 for r in rows if r["charge"] == "-0.0")
    lines.append("rows printed -0.0: %d" % neg0)
    assert neg0 == 2
    deg = set()
    for r in rows:
        j = r["J"].strip()
        if re.fullmatch(r"\d+(/2)?", j):
            deg.add(int(2 * Fraction(j)))
    lines.append("definite spin degrees 2j: %s" % sorted(deg))
    assert deg == PAGE_DEGREES, deg
    for cid, want in PAGE_ROWS.items():
        r = next(x for x in rows if x["census_id"] == cid)
        got = (r["rest_energy_value_text"], r["rest_energy_value"], r["rest_energy_error_plus"] if want[2] else "",
               r["rest_energy_unit"])
        lines.append("%s %s: %s | label %s | %s" % (cid, r["name"], got, r["rest_energy_label"], r["rest_energy_limit_type"]))
        assert got == want, (cid, got)
        if cid == "CEN-1117":
            assert r["rest_energy_error_minus"] == want[2]
            assert r["charge_label"] == "IMPORT" and r["J_label"] == "NOT-MEASURED"
    s029 = next(x for x in rows if x["census_id"] == "CEN-0008")
    lines.append("CEN-0008 %s: charge %s (%s), J '%s' (%s), rest energy '%s' (%s)" % (
        s029["name"], s029["charge"], s029["charge_label"], s029["J"], s029["J_label"],
        s029["rest_energy_value_text"], s029["rest_energy_label"]))
    assert s029["J_label"] == "NOT-GIVEN" and s029["rest_energy_label"] == "NOT-GIVEN"
    g = next(x for x in rows if x["census_id"] == "CEN-0003")
    assert g["J"] == "2" and g["J_label"] == "IMPORT" and g["charge_label"] == "IMPORT"
    os.makedirs(WORK, exist_ok=True)
    with open(os.path.join(WORK, "census_numbers.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    return whole, deg


def sub(letter):
    return 'K<tspan baseline-shift="sub" font-size="9">%s</tspan>' % letter


def figA(whole, deg):
    o = []
    x0, x1, y0, dy = 210, 740, 36, 68
    occ_q = set(whole)
    for i, (s, name, c, doc) in enumerate(SPACES):
        y = y0 + i * dy
        o.append('<a href="../%s/%s.html"><text class="t-h" x="10" y="%d">%s · %s</text></a>' % (doc, doc, y + 4, sub(s), name))
        if s in ("Q", "S"):
            o.append('<line class="ln" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y, x1, y))
        if s == "Q":
            for m in range(-6, 7):
                x = x0 + (m + 6) * (x1 - x0) / 12
                if m in occ_q:
                    o.append('<circle class="d%d" cx="%.1f" cy="%d" r="6"/>' % (c, x, y))
                else:
                    o.append('<circle class="opn f%d" cx="%.1f" cy="%d" r="6"/>' % (c, x, y))
                o.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (x, y + 20, m))
                if m == 3:
                    o.append('<circle class="mk3" cx="%.1f" cy="%d" r="11"/>' % (x, y))
                    o.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">+3: lithium nuclei (AMS), outside the listing</text>' % (x, y + 35))
            o.append('<text class="t-s" x="%d" y="%d">whole steps m; every step has a returning wave</text>' % (x0, y - 13))
        elif s == "S":
            for l in range(0, 19):
                x = x0 + l * (x1 - x0) / 18
                if l in deg:
                    o.append('<circle class="d%d" cx="%.1f" cy="%d" r="5.5"/>' % (c, x, y))
                else:
                    o.append('<circle class="opn f%d" cx="%.1f" cy="%d" r="5.5"/>' % (c, x, y))
                o.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (x, y + 20, l))
            o.append('<text class="t-s" x="%d" y="%d">degree ℓ = 2j: odd on k = 1, even on the k = 2 return (conditional)</text>' % (x0, y - 13))
        elif s == "I":
            o.append('<line class="cont f%d" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (c, x0 + 14, y, x1, y))
            o.append('<line class="axl" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y - 8, x0, y + 8))
            for k, x in enumerate((262, 300, 341, 402, 455, 520, 588, 660)):
                o.append('<line class="occ f%d" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (c, x, y - 7, x, y + 7))
            o.append('<text class="t-s" x="%d" y="%d">every positive rest energy is allowed; ticks: listed locations (schematic)</text>' % (x0, y - 13))
            o.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">0</text>' % (x0, y + 20))
        else:
            o.append('<line class="dl" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y, x1, y))
            o.append('<text class="t-s" x="%d" y="%d">no row reads this space: the whole image is candidate</text>' % (x0, y - 13))
    yl = y0 + 7 * dy - 4
    o.append('<circle class="d1" cx="16" cy="%d" r="5.5"/>' % yl)
    o.append('<text class="t-l" x="28" y="%d">a value some row carries</text>' % (yl + 4))
    o.append('<circle class="opn f1" cx="226" cy="%d" r="5.5"/>' % yl)
    o.append('<text class="t-l" x="238" y="%d">allowed, carried by no row: a candidate cell</text>' % (yl + 4))
    return "\n".join(o)


def figB():
    o = []
    xa, xb, ya = 60, 730, 258
    o.append('<line class="axl" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (xa, ya, xb, ya))
    o.append('<path class="axl" d="M%d %d l-9 -5 v10 z"/>' % (xb + 6, ya))
    o.append('<text class="t-l" x="%d" y="%d" text-anchor="end">electric energy E</text>' % (xb, ya + 22))
    o.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">0</text>' % (xa, ya + 18))
    rays = [(130, "J¹"), (300, "J²"), (205, "J³"), (420, "J⁴"), (540, "J⁵")]
    for i, (xf, lab) in enumerate(rays):
        y = 40 + i * 40
        o.append('<line class="ray-h f1" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (xa, y, xf - 8, y))
        o.append('<line class="ray f1" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (xf, y, xb - 6, y))
        o.append('<path class="d1" d="M%d %d l-10 -6 v12 z"/>' % (xb + 4, y))
        o.append('<circle class="d1" cx="%d" cy="%d" r="6"/>' % (xf, y))
        o.append('<line class="bnd" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (xf, y + 8, xf, ya - 2))
        o.append('<text class="t-l" x="%d" y="%d">%s</text>' % (xa - 40, y + 5, lab))
        if i == 0:
            o.append('<text class="t-s" x="%d" y="%d">floor Σ ω<tspan baseline-shift="sub" font-size="8">n</tspan>|J<tspan baseline-shift="sub" font-size="8">n</tspan>|</text>' % (xf + 10, y - 10))
            o.append('<text class="t-s" x="%d" y="%d">a wave with these readings at every energy from here on</text>' % (xf + 150, y - 10))
            o.append('<text class="t-s" x="%d" y="%d">none below</text>' % (xa + 4, y - 10))
    o.append('<text class="t-l" x="%d" y="%d">⋮ and so on without end: no finite list exhausts the signed lists that return</text>' % (xa - 40, ya + 46))
    return "\n".join(o)


def figC():
    o = []
    xa, xb = 70, 720
    for row, y in ((0, 92), (1, 222)):
        o.append('<line class="axl" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (xa, y, xb, y))
        o.append('<path class="axl" d="M%d %d l-9 -5 v10 z"/>' % (xb + 6, y))
        o.append('<line class="axl" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (xa, y - 8, xa, y + 8))
        o.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">0</text>' % (xa, y + 22))
        o.append('<text class="t-s" x="%d" y="%d" text-anchor="end">detectable rate</text>' % (xb, y + 22))
    # upper line: a positive lower bound
    xr = 240
    o.append('<text class="t-h" x="%d" y="%d">A family with a positive lower bound r<tspan baseline-shift="sub" font-size="9">0</tspan></text>' % (xa, 30))
    o.append('<line class="bnd" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (xr, 50, xr, 104))
    o.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">r<tspan baseline-shift="sub" font-size="8">0</tspan> &gt; 0</text>' % (xr, 46))
    for x in (252, 300, 350, 418, 470, 545, 610, 690):
        o.append('<circle class="rt" cx="%d" cy="%d" r="5.5"/>' % (x, 92))
    o.append('<text class="t-l" x="%d" y="%d">the exposure X = s/r<tspan baseline-shift="sub" font-size="9">0</tspan> gives every member X·r ≥ s</text>' % (xr + 20, 66))
    # lower line: rates that come arbitrarily close to zero
    o.append('<text class="t-h" x="%d" y="%d">A family whose rates come as close to zero as one likes</text>' % (xa, 160))
    xs = 250
    o.append('<line class="bnd" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (xs, 180, xs, 234))
    o.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">s/X</text>' % (xs, 176))
    for k in range(0, 13):
        x = xa + 610 * (0.72 ** k)
        cls = "rt" if x >= xs else "rt0"
        o.append('<circle class="%s" cx="%.1f" cy="%d" r="5"/>' % (cls, x, 222))
    o.append('<text class="t-l" x="%d" y="%d">for every exposure X, the members left of s/X stay below s: no X reaches them all</text>' % (xa, 268))
    o.append('<circle class="rt" cx="%d" cy="%d" r="5"/>' % (xa + 6, 290))
    o.append('<text class="t-s" x="%d" y="%d">reached at that exposure</text>' % (xa + 18, 294))
    o.append('<circle class="rt0" cx="%d" cy="%d" r="5"/>' % (xa + 216, 290))
    o.append('<text class="t-s" x="%d" y="%d">not reached</text>' % (xa + 228, 294))
    return "\n".join(o)


def figD():
    o = []
    rows = [
        ("(i)", "a separated fractional whole (on D-SPACE)", ["free-fraction searches,", "each at its own reduction"]),
        ("(ii)", "an outcome with ΔQ ≠ 0 or ΔB ≠ 0", ["p → e⁺π⁰, p → ν̄K⁺, free n → n̄ (ΔB);", "e⁻ → γν (ΔQ)"]),
        ("(iii)", "free daughters with Σ d_k greater than W", ["every channel below its threshold"]),
        ("(iv)", "a light total leaving a daughter with d_k &gt; 0", ["one null total in vacuum → e⁺e⁻"]),
        ("(v)", "an electric energy below its floor", []),
        ("(vi)", "a negative colour directional energy", []),
        ("(vii)", "a spin degree ℓ below |k| on winding k", []),
    ]
    xs, xt = 372, 482
    o.append('<text class="t-h" x="20" y="22">No support</text>')
    o.append('<text class="t-h" x="%d" y="22">True signal</text>' % xs)
    o.append('<text class="t-h" x="%d" y="22">Searches on file that bear on it</text>' % xt)
    for i, (k, a, b) in enumerate(rows):
        y = 34 + i * 44
        o.append('<rect class="emp" x="14" y="%d" width="346" height="34" rx="5"/>' % y)
        a = a.replace("d_k", 'd<tspan baseline-shift="sub" font-size="8">k</tspan>')
        o.append('<text class="t-l" x="24" y="%d"><tspan font-weight="700">%s</tspan> %s</text>' % (y + 22, k, a))
        o.append('<text class="t-l z0" x="%d" y="%d">0 at every X</text>' % (xs, y + 22))
        if len(b) == 2:
            o.append('<text class="t-s" x="%d" y="%d">%s</text>' % (xt, y + 14, b[0]))
            o.append('<text class="t-s" x="%d" y="%d">%s</text>' % (xt, y + 29, b[1]))
        elif b:
            o.append('<text class="t-s" x="%d" y="%d">%s</text>' % (xt, y + 22, b[0]))
        else:
            o.append('<text class="t-s" x="%d" y="%d">no search line on file</text>' % (xt, y + 22))
    y = 34 + 7 * 44 + 8
    o.append('<rect class="kept" x="14" y="%d" width="730" height="78" rx="6"/>' % y)
    o.append('<text class="t-h" x="28" y="%d">Not empty on file (both totals kept)</text>' % (y + 24))
    o.append('<text class="t-l" x="28" y="%d">μ⁺ → e⁺γ; the neutrinoless double-beta channel. No statement on file empties them or gives them a rate;</text>' % (y + 46))
    o.append('<text class="t-l" x="28" y="%d">the searches that found none are constraints.</text>' % (y + 66))
    return "\n".join(o)


def main():
    whole, deg = census()
    page = []
    for name in ORDER:
        with open(os.path.join(PARTS, name), encoding="utf-8") as fh:
            page.append(fh.read())
    text = "".join(page)
    fills = {"FIGA": figA(whole, deg), "FIGB": figB(), "FIGC": figC(), "FIGD": figD()}
    for k, v in fills.items():
        text = text.replace("{{%s}}" % k, v)
    left = re.findall(r"\{\{[A-Z0-9_:]+\}\}", text)
    if left:
        raise SystemExit("placeholders left: %s" % sorted(set(left)))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", OUT, len(text), "characters")


if __name__ == "__main__":
    main()
