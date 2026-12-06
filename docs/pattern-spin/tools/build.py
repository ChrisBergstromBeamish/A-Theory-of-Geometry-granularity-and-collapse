# build.py: assemble the working page pattern-spin.html ("The pattern in the spin space (K_S)") from ..\parts\.
# Written by BUILD-pattern-spin, 6 December 2026, on the plan of TR\docs\quark-down\tools\build.py (the sources are
# not changed). What it does:
#   1. reads every cited Lean declaration from its own file: the public repository particle-reconstruction-lean-proofs
#      at its release tag v1.2.0 (read with "git show v1.2.0:<path>", so the line is the tag's line), or the patterns
#      root LEAN\patterns (local only, not public); finds its line; copies its statement character for
#      character (a theorem to the ":=" that opens its proof; a definition to the first blank line);
#   2. writes Appendix C (the statements, HTML-escaped) and Section 5's table;
#   3. recomputes the census tallies the page states from census edition 5 (census.csv) and stops if a stated
#      number differs (EXPECT below);
#   4. draws the four figures from those tallies and from the anchors' numbers (<!--FIG name-->);
#   5. carries the earlier page's approved prose word for word ({{PORT:a-b}}: lines a to b of Patterns.md), with
#      its TeX turned into Unicode and its links kept as text; listed sentences are marked (LIST_MARKS);
#   6. fills the placeholders: {{L:key}} a cited declaration (a public one links to its line at v1.2.0; one of the
#      patterns root is printed as code with a dashed frame, not public); {{C:key}} a link to its statement in
#      Appendix C; {{D:id}} or {{D:id|text}} a link to another document of the index (its page if built, else its
#      SPEC); {{TITLE}}; {{BUILT}};
#   7. joins the parts into the one HTML file.
# A key that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import csv
import html
import os
import re
import subprocess
import time
from collections import Counter
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\pattern-spin
TRD = os.path.dirname(ART)                       # TR\docs
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "pattern-spin.html")
WORK = os.path.join(ART, "reviews", "BUILD-pattern-spin_work")
PUB = r"SITES\particle-reconstruction-lean-proofs"
TAG = "v1.2.0"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"
CENSUS = os.path.join(PAT, "quarks", "evidence", "census-ed5", "census.csv")
SITE_MD = (r"SITES\general-relativity\Internal-Spaces"
           r"\Spin-from-Internal-Geometry\Patterns.md")

TITLE = ("The Pattern in the Spin Space (K_S): Every Spin in the Particle Census Lies on the Form's Lattice "
         "j = ℓ/2, ℓ = |k| + 2h, With No Alarm, and Every Listed Degree Has a Standing Wave of Eigenvalue "
         "ℓ(ℓ + 2) on Each Winding of Its Parity; Half-Odd Spins Lie on the Occupied Winding k = 1 and Whole "
         "Spins on Even Windings; Every Higher Degree Is Available and Unoccupied; the Listing Fixes No Constant "
         "of K_S")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

IM = "particle-patterns/ParticlePatterns/Images.lean"
RC = "particle-patterns/ParticlePatterns/Reconciliation.lean"
SC = "particle-patterns/ParticlePatterns/SpinComposition.lean"
CE3 = "particle-patterns/ParticlePatterns/CensusEd3/Batch01.lean"
SS = "Patterns/Spaces/Spin/"
FA, FC, FR, FK = ("Patterns/Finite/Algebra.lean", "Patterns/Finite/Census.lean", "Patterns/Finite/Roster.lean",
                  "Patterns/Finite/Ranks.lean")
AS, AT, FT = "Patterns/Analysis/Spin.lean", "Patterns/Analysis/Targets.lean", "Patterns/Finite/Targets.lean"
DS = "delta-spin/DeltaSpin/"
IWS = "internal-wave-speed/InternalWaveSpeed/WholeEnergy.lean"
ADM = "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean"

# key, Lean name (as declared; a namespace is matched on its last part), root ("pub" or "pat"), path,
# status word, gate verdict (G general / I instance / R read-back of listed data / D definition / Q goal / T toy),
# where the page uses it
DECLS = [
    # 3.1 the readings (definitions; not public)
    ("spinReadings", "CensusRow.spinReadings", "pat", RC, "DEFINITION, NOT PUBLIC", "D", "3.1"),
    ("Reading", "Reading", "pat", RC, "DEFINITION, NOT PUBLIC", "D", "3.1; 6"),
    ("Admitted", "Reading.Admitted", "pat", RC, "DEFINITION, NOT PUBLIC", "D", "3.1 to 3.3; 6"),
    ("SpinAt", "SpinAt", "pat", RC, "DEFINITION, NOT PUBLIC", "D", "3.2; 6"),
    ("OnWinding", "OnWinding", "pat", RC, "DEFINITION, NOT PUBLIC", "D", "3.2; 6"),
    ("turnSign", "turnSign", "pat", RC, "DEFINITION, NOT PUBLIC", "D", "3.2; 6"),
    ("Certifies", "Certifies", "pat", RC, "DEFINITION, NOT PUBLIC", "D", "3.5; 6"),
    ("SectorCertifies", "SectorCertifies", "pat", RC, "DEFINITION, NOT PUBLIC", "D", "3.7; 6"),
    ("sectorReadings", "CensusRow.sectorReadings", "pat", RC, "DEFINITION, NOT PUBLIC", "D", "3.7"),
    ("Candidate", "Candidate", "pat", RC, "DEFINITION, NOT PUBLIC", "D", "3.6; 6"),
    # 3.2, 3.3 the test of one reading (general; not public)
    ("spin_projection", "spin_projection", "pat", IM, "PROVED, NOT PUBLIC", "G", "3.2"),
    ("winding_iff", "winding_iff", "pat", IM, "PROVED, NOT PUBLIC", "G", "3.2"),
    ("full_turn", "full_turn", "pat", IM, "PROVED, NOT PUBLIC", "G", "3.2"),
    ("k1_branch", "k1_branch", "pat", IM, "PROVED, NOT PUBLIC", "I", "3.2 (I)"),
    ("k2_branch", "k2_branch", "pat", IM, "PROVED, NOT PUBLIC", "I", "3.2 (I)"),
    ("scalar_branch", "scalar_branch", "pat", IM, "PROVED, NOT PUBLIC", "I", "3.2 (I)"),
    ("spinLower_admitted", "spinLower_admitted", "pat", IM, "PROVED, NOT PUBLIC", "G", "3.3"),
    ("lower_bound_reading", "lower_bound_reading", "pat", IM, "PROVED, NOT PUBLIC", "G", "3.3"),
    ("compatible_character", "compatible_character", "pat", IM, "PROVED, NOT PUBLIC", "G", "3.7"),
    # 3.5 the census statement (pattern-overview 3.2's, cited)
    ("admitted_every_value", "admitted_every_value", "pat", RC, "PROVED, NOT PUBLIC", "G", "3.5 (cited)"),
    ("admitted_every_observed", "admitted_every_observed", "pat", RC, "PROVED, NOT PUBLIC", "G", "3.5 (cited)"),
    ("alarm_iff", "alarm_iff", "pat", RC, "PROVED, NOT PUBLIC", "G", "3.5 (cited)"),
    ("observed_alarm_iff", "observed_alarm_iff", "pat", RC, "PROVED, NOT PUBLIC", "G", "3.5 (cited)"),
    ("r0001_spin", "r0001_spin", "pat", CE3, "PROVED, NOT PUBLIC", "I", "3.5 (I)"),
    # public general spin theorems
    ("spin_degree_lattice", "spin_degree_lattice", "pub", FA, "PROVED, PUBLIC", "G", "3.2"),
    ("spin_character_parity", "spin_character_parity", "pub", FA, "PROVED, PUBLIC", "G", "3.7"),
    ("whole_difference_split", "whole_difference_split", "pub", FA, "PROVED, PUBLIC", "G", "3.9"),
    ("degree_one_no_square", "degree_one_no_square", "pub", DS + "Response.lean", "PROVED, PUBLIC", "G", "3.8"),
    # public instances and read-backs
    ("spin_witness_rows", "spin_witness_rows", "pub", FA, "PROVED, PUBLIC", "I", "3.2 (I)"),
    ("spin_store_difference", "spin_store_difference", "pub", FA, "PROVED, PUBLIC", "I", "3.9 (I)"),
    ("spin_owner_differences", "spin_owner_differences", "pub", FA, "PROVED, PUBLIC", "R", "3.9 (I)"),
    ("block_norm", "block_norm", "pub", DS + "Harmonics.lean", "PROVED, PUBLIC", "I", "3.8; card c1"),
    ("cubic_weights", "cubic_weights", "pub", DS + "Harmonics.lean", "PROVED, PUBLIC", "I", "3.8 (I)"),
    ("quintic_weights", "quintic_weights", "pub", DS + "Quintic.lean", "PROVED, PUBLIC", "I", "3.8 (I)"),
    ("distinct_bin_shares", "distinct_bin_shares", "pub", DS + "Histories.lean", "PROVED, PUBLIC", "T", "7.8 (d2)"),
    ("spin_vacancies", "spin_vacancies", "pub", FC, "PROVED, PUBLIC", "R", "3.6 (I)"),
    ("frozen_spin_counts", "frozen_spin_counts", "pub", FC, "PROVED, PUBLIC", "R", "7.7"),
    ("wide_spin_counts", "wide_spin_counts", "pub", FC, "PROVED, PUBLIC", "R", "7.7"),
    ("roster_spin_parity", "roster_spin_parity", "pub", FR, "PROVED, PUBLIC", "R", "3.7 (I)"),
    ("s_ranks", "s_ranks", "pub", FK, "PROVED, PUBLIC", "R", "3.10"),
    ("sCal", "sCal", "pub", FK, "DEFINITION, PUBLIC", "D", "3.10"),
    # space-spin's, cited in 3.4 and 3.10
    ("spin_witness_values", "spin_witness_values", "pub", AS, "PROVED, PUBLIC", "G", "3.4 (space-spin 3.7)"),
    ("complete_action_return", "complete_action_return", "pub", AS, "PROVED, PUBLIC", "I", "3.4 (space-spin 3.7)"),
    ("spin_whole", "spin_whole", "pub", IWS, "PROVED, PUBLIC", "G", "3.4 (space-spin 3.7)"),
    ("wholeTurn_iff", "wholeTurn_iff", "pub", ADM, "PROVED, PUBLIC", "G", "3.4 (space-spin 3.7)"),
    ("spin_axis_witness_goal", "spin_axis_witness_goal", "pub", AT, "GOAL, PUBLIC", "Q", "3.4"),
    ("spin_axis_witness_goal_closed", "Pilot.Closed.spin_axis_witness_goal_closed", "pub", "Pilot/MA/Closures.lean",
     "PROVED, PUBLIC", "G", "3.4"),
    ("doublet_fringe", "doublet_fringe", "pub", AS, "PROVED, PUBLIC", "G", "3.7 (space-spin 3.6)"),
    ("OmegaS", "Pilot.Unfixed.Constants.ΩS", "pub", "Pilot/P/Constants.lean", "PROVED, PUBLIC", "G", "3.10"),
    ("smoothExhaustion_complex", "smoothExhaustion_complex", "pat", SS + "Exhaustion.lean", "PROVED, NOT PUBLIC",
     "G", "3.4 (space-spin 3.2)"),
    ("round_character_spectrum_smooth_existence", "round_character_spectrum_smooth_existence", "pat",
     SS + "Laplacian.lean", "PROVED, NOT PUBLIC", "G", "3.4 (space-spin 3.2)"),
    ("harmonicPiece_eigen", "harmonicPiece_eigen", "pat", SS + "Laplacian.lean", "PROVED, NOT PUBLIC", "G",
     "3.4 (space-spin 3.2)"),
    ("full_turn_sign_character", "full_turn_sign_character", "pat", SS + "Laplacian.lean", "PROVED, NOT PUBLIC",
     "G", "3.7 (space-spin 3.6)"),
    ("round_character_multiplicity_goal", "round_character_multiplicity_goal", "pub", FT, "GOAL, PUBLIC", "Q",
     "3.4 (space-spin GAP 2)"),
    # quark-attributes' (A5), cited
    ("whole_wave_no_separate_up_spin", "whole_wave_no_separate_up_spin", "pub", "quarks/Quarks/Up/Spin.lean",
     "PROVED, PUBLIC", "G", "7.11 (A5)"),
    ("share_carries_iff", "share_carries_iff", "pat", SC, "PROVED, NOT PUBLIC", "G", "7.11 (A5)"),
]

DECL = {d[0]: d for d in DECLS}
GATE_WORD = {"G": "GENERAL", "I": "INSTANCE (a substitution)", "R": "READ-BACK of listed data (SPECIFIC by the "
             "number test: an observation used as a constraint)", "D": "DEFINITION", "Q": "GOAL (a frozen "
             "statement)", "T": "TOY (set aside, d2)"}
PILL = {"PROVED, PUBLIC": "fixed", "PROVED, NOT PUBLIC": "np", "DEFINITION, NOT PUBLIC": "df",
        "DEFINITION, PUBLIC": "df", "GOAL, PUBLIC": "tc"}
E = html.escape
DECL_RE = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*(theorem|lemma|def|abbrev|structure|inductive)\s+(\S+)"
LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


_FILES = {}


def read_file(root, path):
    k = (root, path)
    if k not in _FILES:
        if root == "pub":
            r = subprocess.run(["git", "-C", PUB, "show", "%s:%s" % (TAG, path)], capture_output=True)
            if r.returncode != 0:
                raise SystemExit("not at %s: %s" % (TAG, path))
            _FILES[k] = r.stdout.decode("utf-8").split("\n")
        else:
            with open(os.path.join(PAT, path.replace("/", os.sep)), encoding="utf-8") as fh:
                _FILES[k] = fh.read().split("\n")
    return _FILES[k]


def find_decl(lines, name):
    last = name.split(".")[-1]
    hits = []
    for i, ln in enumerate(lines):
        m = re.match(DECL_RE, ln)
        if m and (m.group(2) == last or m.group(2) == name or m.group(2).endswith("." + last)):
            hits.append((i, m.group(1)))
    if not hits:
        raise SystemExit("declaration not found: " + name)
    return hits[0]


def statement(lines, i, kind):
    out = []
    for j in range(i, min(i + 60, len(lines))):
        ln = lines[j]
        if kind in ("theorem", "lemma"):
            if ":=" in ln:
                out.append(ln[:ln.index(":=") + 2])
                break
            out.append(ln)
        else:
            if j > i and not ln.strip():
                break
            out.append(ln)
    return "\n".join(out).rstrip()


INFO = {}


def load():
    for key, name, root, path, status, gate, use in DECLS:
        lines = read_file(root, path)
        i, kind = find_decl(lines, name)
        INFO[key] = {"line": i + 1, "kind": kind, "stmt": statement(lines, i, kind)}
    log("declarations resolved:", len(INFO))


def cid(key):
    return "c-" + re.sub(r"[^A-Za-z0-9_-]", "_", key)


def lean(key):
    if key not in DECL:
        raise SystemExit("unknown Lean key " + key)
    _k, name, root, path, status, _g, _u = DECL[key]
    n = INFO[key]["line"]
    if root == "pub":
        return '<a class="ll" href="%s%s#L%d"><code>%s</code></a>' % (PUB_URL, path, n, E(name))
    return '<code class="lo" title="not public: the patterns root, %s, line %d">%s</code>' % (E(path), n, E(name))


# ---------------------------------------------------------------- the census, edition 5
def census():
    with open(CENSUS, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    t = Counter()
    for r in rows:
        J, lab, flag = r["J"], r["J_label"], r["family_db_flag"]
        t["rows"] += 1
        if flag == "Q":
            t["none_part"] += 1
            continue
        if J == "?":
            t["none_q"] += 1
            continue
        if J == "":
            t["none_blank"] += 1
            continue
        t["cells"] += 1
        obs = lab.startswith("OBSERVED")
        t["lab:" + lab] += 1
        if J.startswith(">="):
            t["bound"] += 1
            t["bound_obs" if obs else "bound_imp"] += 1
            continue
        js = [F(x) for x in J.replace("2++ or 4", "2,4").split(",")]
        if len(js) > 1:
            t["two_choice_cells"] += 1
        for j in js:
            k = "zero" if j == 0 else ("half" if j.denominator == 2 else "whole")
            t[k] += 1
            t["J:" + str(j)] += 1
            if obs:
                t[k + "_obs"] += 1
    # the sector comparison (BN-E03) on hadron rows with a definite J and a classified B
    for r in rows:
        if r["family_db_flag"] not in ("M", "B") or r["J"] in ("?", "") or r["baryon_number"] == "":
            continue
        B = int(r["baryon_number"])
        t["sector_rows"] += 1
        if r["J"].startswith(">="):
            t["sector_bound"] += 1
            continue
        for j in [F(x) for x in r["J"].replace("2++ or 4", "2,4").split(",")]:
            t["sec:%d%d" % (B % 2, int(2 * j) % 2)] += 1
            if r["J_label"].startswith("OBSERVED"):
                t["secobs:%d%d" % (B % 2, int(2 * j) % 2)] += 1
    t["none"] = t["none_part"] + t["none_q"] + t["none_blank"]
    t["readings"] = t["half"] + t["zero"] + t["whole"] + t["bound"]
    t["imp"] = t["lab:IMPORT"]
    return t


EXPECT = {"rows": 1196, "cells": 980, "none": 216, "none_q": 186, "none_blank": 18, "none_part": 12,
          "half": 578, "zero": 106, "whole": 293, "bound": 4, "readings": 981, "two_choice_cells": 1,
          "lab:OBSERVED": 82, "lab:OBSERVED through a QED model": 24, "lab:OBSERVED through an electroweak model": 3,
          "imp": 871, "half_obs": 33, "zero_obs": 15, "whole_obs": 59, "bound_obs": 2, "sector_rows": 961,
          "sec:11": 566, "sec:00": 392, "sec:10": 0, "sec:01": 0, "sector_bound": 4, "secobs:00": 68,
          "secobs:11": 30}


def check_census(t):
    bad = [(k, v, t.get(k, 0)) for k, v in EXPECT.items() if t.get(k, 0) != v]
    for k, v, got in bad:
        log("CENSUS MISMATCH", k, "stated", v, "computed", got)
    if bad:
        raise SystemExit("census numbers differ from the page")
    log("census edition 5: every stated number recomputed and equal (%d numbers)" % len(EXPECT))


# ---------------------------------------------------------------- figures (inline SVG, currentColor)
def fig_cells(t):
    """Figure A: listed definite J against the degree l = 2J, by winding parity; open circles at vacancies."""
    W, H, x0, y0 = 860, 300, 60, 240
    js = [F(n, 2) for n in range(0, 22)]
    vals = {j: t.get("J:" + str(j), 0) for j in js}
    top = max(vals.values())
    bw = (W - x0 - 20) / len(js)
    s = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="figA-t">' % (W, H),
         '<title id="figA-t">Listed definite spins of the census by degree, half-odd and whole</title>']
    s.append('<line x1="%d" y1="%d" x2="%d" y2="%d" class="ax"/>' % (x0, y0, W - 10, y0))
    for i, j in enumerate(js):
        x = x0 + i * bw + bw * 0.15
        v = vals[j]
        cls = "half" if j.denominator == 2 else ("zero" if j == 0 else "whole")
        lab = str(j.numerator) if j.denominator == 1 else "%d/2" % j.numerator
        if v:
            h = (y0 - 40) * v / top
            s.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" class="%s"><title>J = %s: %d readings'
                     '</title></rect>' % (x, y0 - h, bw * 0.7, h, cls, lab, v))
            s.append('<text x="%.1f" y="%.1f" class="num" text-anchor="middle">%d</text>' % (
                x + bw * 0.35, y0 - h - 4, v))
        else:
            s.append('<circle cx="%.1f" cy="%.1f" r="6" class="vac %s"><title>J = %s: no definite entry</title>'
                     '</circle>' % (x + bw * 0.35, y0 - 10, cls, lab))
        s.append('<text x="%.1f" y="%d" class="tick" text-anchor="middle">%s</text>' % (x + bw * 0.35, y0 + 16, lab))
        s.append('<text x="%.1f" y="%d" class="tick2" text-anchor="middle">ℓ=%d</text>' % (
            x + bw * 0.35, y0 + 30, 2 * j))
    s.append('<text x="%d" y="22" class="lg"><tspan class="half-t">■ half-odd J: odd ℓ, odd winding (k = 1 '
             'occupied)</tspan>   <tspan class="whole-t">■ whole J ≥ 1: even ℓ, even winding</tspan>   '
             '<tspan class="zero-t">■ J = 0: k = 0</tspan>   ○ no definite entry</text>' % x0)
    s.append("</svg>")
    return "\n".join(s)


def fig_labels(t):
    """Figure B: the 1,196 cells as one bar, by label."""
    parts = [("OBSERVED", t["lab:OBSERVED"], "b1"), ("through a QED model", t["lab:OBSERVED through a QED model"],
             "b2"), ("through an electroweak model", t["lab:OBSERVED through an electroweak model"], "b3"),
             ("IMPORT", t["imp"], "b4"), ("no reading", t["none"], "b5")]
    W, x0, y0, h = 860, 20, 40, 44
    tot = sum(p[1] for p in parts)
    s = ['<svg viewBox="0 0 %d 180" role="img" aria-labelledby="figB-t">' % W,
         '<title id="figB-t">The 1,196 spin cells of census edition 5 by label</title>']
    x = x0
    small = 0
    for i, (lab, n, cls) in enumerate(parts):
        w = (W - 2 * x0) * n / tot
        s.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" class="%s"><title>%s: %d</title></rect>' % (
            x, y0, w, h, cls, lab, n))
        if w >= 90:
            s.append('<text x="%.1f" y="%.1f" text-anchor="middle" class="in">%d %s</text>' % (
                x + w / 2, y0 + h / 2 + 5, n, lab))
        else:
            ly = y0 + h + 20 + small * 20
            s.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%.1f" class="ax"/>' % (x + w / 2, y0 + h, x + w / 2, ly - 12))
            s.append('<text x="%.1f" y="%.1f" class="num">%d %s</text>' % (x + w / 2 - 2, ly, n, lab))
            small += 1
        x += w
    s.append('<text x="%d" y="24" class="lg">980 readable cells (passing: 980; alarms: 0) and 216 cells with no '
             'reading; total %d</text>' % (x0, tot))
    s.append("</svg>")
    return "\n".join(s)


A_LH2, B_LH2, C_LH2 = F("7.56"), F("3.37"), F("23.04")   # DELTA-1, 193.15 MeV, LH2 set A (mb/sr), AN-10


def fig_delta():
    """Figure C: the three pure sectors and the measured shape at 193.15 MeV, each divided by its value at x = 0."""
    W, H, x0, y0, xs, ys = 860, 330, 70, 290, 360, 40.0
    cx = x0 + xs
    def X(x):
        return cx + x * xs
    def Y(v):
        return y0 - v * ys
    curves = [("1", lambda x: 1.0, "d1"), ("1 + 3x²", lambda x: 1 + 3 * x * x, "d3"),
              ("1 − 2x² + 5x⁴", lambda x: 1 - 2 * x * x + 5 * x ** 4, "d5"),
              ("measured: 1 + (b/a)x + (c/a)x²", lambda x: 1 + float(B_LH2 / A_LH2) * x + float(C_LH2 / A_LH2) * x * x,
               "dm")]
    s = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="figC-t">' % (W, H),
         '<title id="figC-t">The angular shapes of the pure sectors one, three and five beside the measured '
         'elastic yield</title>']
    s.append('<line x1="%d" y1="%d" x2="%d" y2="%d" class="ax"/>' % (x0, y0, x0 + 2 * xs, y0))
    s.append('<line x1="%d" y1="%d" x2="%d" y2="%d" class="ax"/>' % (cx, y0, cx, 20))
    for v in range(0, 7):
        s.append('<text x="%d" y="%.1f" class="tick" text-anchor="end">%d</text>' % (x0 - 6, Y(v) + 4, v))
    for x in (-1, -0.5, 0, 0.5, 1):
        s.append('<text x="%.1f" y="%d" class="tick" text-anchor="middle">%g</text>' % (X(x), y0 + 16, x))
    s.append('<text x="%.1f" y="%d" class="tick" text-anchor="middle">x = cos θ</text>' % (X(0.75), y0 + 34))
    for lab, f, cls in curves:
        pts = " ".join("%.1f,%.1f" % (X(i / 50 - 1), Y(min(f(i / 50 - 1), 6.9))) for i in range(101))
        s.append('<polyline points="%s" class="cv %s"><title>%s</title></polyline>' % (pts, cls, lab))
    s.append('<text x="%d" y="30" class="lg"><tspan class="d1-t">— degree 1: 1</tspan>  '
             '<tspan class="d3-t">— degree 3: 1 + 3x²</tspan>  <tspan class="d5-t">— degree 5: 1 − 2x² + 5x⁴'
             '</tspan>  <tspan class="dm-t">— measured, LH₂, 193.15 MeV</tspan></text>' % (x0 + 10))
    s.append("</svg>")
    return "\n".join(s)


def fig_parity(t):
    """Figure D: hadron rows by the parity of B and of 2J (census edition 5)."""
    cells = [("B even", "2J even", t["sec:00"]), ("B even", "2J odd", t["sec:01"]),
             ("B odd", "2J even", t["sec:10"]), ("B odd", "2J odd", t["sec:11"])]
    s = ['<svg viewBox="0 0 560 250" role="img" aria-labelledby="figD-t">',
         '<title id="figD-t">Hadron readings of census edition 5 by the parity of B and of 2J</title>',
         '<text x="200" y="24" class="lg" text-anchor="middle">2J even</text>',
         '<text x="360" y="24" class="lg" text-anchor="middle">2J odd</text>',
         '<text x="110" y="95" class="lg" text-anchor="end">B even</text>',
         '<text x="110" y="185" class="lg" text-anchor="end">B odd</text>']
    for i, (b, j, n) in enumerate(cells):
        x = 130 + (i % 2) * 160
        y = 40 + (i // 2) * 90
        cls = "on" if n else "off"
        s.append('<rect x="%d" y="%d" width="140" height="80" class="cell %s"><title>%s, %s: %d</title></rect>'
                 % (x, y, cls, b, j, n))
        s.append('<text x="%d" y="%d" class="big" text-anchor="middle">%d</text>' % (x + 70, y + 50, n))
    s.append('<text x="290" y="240" class="tick" text-anchor="middle">plus %d lower bounds "≥ 5/2" on B odd rows '
             '(no test); %d hadron rows in all</text>' % (t["sector_bound"], t["sector_rows"]))
    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- the earlier page, carried word for word
GREEK = {"ell": "ℓ", "pi": "π", "theta": "θ", "omega": "ω", "Omega": "Ω", "Delta": "Δ", "Phi": "Φ", "Xi": "Ξ",
         "Lambda": "Λ", "Sigma": "Σ", "sigma": "σ", "lambda": "λ", "mu": "μ", "nu": "ν", "tau": "τ", "xi": "ξ",
         "eta": "η", "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "varepsilon": "ε", "epsilon": "ε",
         "chi": "χ", "varphi": "φ", "phi": "φ", "Pi": "Π", "psi": "ψ", "rho": "ρ", "kappa": "κ", "Gamma": "Γ",
         "hbar": "ħ", "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "times": "×", "cdot": "·", "ldots": "…",
         "dots": "…", "cdots": "⋯", "pm": "±", "in": "∈", "notin": "∉", "setminus": "∖", "cup": "∪", "cap": "∩",
         "subseteq": "⊆", "varnothing": "∅", "emptyset": "∅", "infty": "∞", "to": "→", "mapsto": "↦",
         "Longleftrightarrow": "⟺", "Leftrightarrow": "⟺", "Rightarrow": "⇒", "langle": "⟨", "rangle": "⟩",
         "lvert": "|", "rvert": "|", "vert": "|", "dagger": "†", "sum": "Σ", "int": "∫", "partial": "∂",
         "nabla": "∇", "simeq": "≃", "ne": "≠", "neq": "≠", "prime": "′", "quad": " ", "qquad": "  ", ",": " ",
         "!": "", ";": " ", " ": " ", "left": "", "right": "", "displaystyle": "", "{": "{", "}": "}", "|": "‖",
         "ast": "*", "star": "⋆", "approx": "≈", "equiv": "≡", "circ": "∘", "perp": "⊥", "wedge": "∧",
         "otimes": "⊗", "oplus": "⊕"}
BB = {"C": "ℂ", "Z": "ℤ", "R": "ℝ", "N": "ℕ", "Q": "ℚ"}


def tex(s):
    """TeX of the earlier page to Unicode and HTML; the words are kept."""
    out = []
    i = 0
    n = len(s)

    def group(k):
        # read one argument at k: {...} or one token; return (html, next index)
        while k < n and s[k] == " ":
            k += 1
        if k >= n:
            return "", k
        if s[k] == "{":
            d, j = 1, k + 1
            while j < n and d:
                if s[j] == "{":
                    d += 1
                elif s[j] == "}":
                    d -= 1
                j += 1
            return tex(s[k + 1:j - 1]), j
        if s[k] == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", s[k:])
            return tex(m.group(0)), k + len(m.group(0))
        return E(s[k]), k + 1

    while i < n:
        c = s[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", s[i:])
            name = m.group(1)
            i += len(m.group(0))
            if name in ("tfrac", "frac", "dfrac"):
                a, i = group(i)
                b, i = group(i)
                if name == "tfrac" and a == "1" and b == "2":
                    out.append("½")
                else:
                    wrap = (lambda z: z if re.fullmatch(r"[\w.′]+", re.sub(r"<[^>]+>", "", z)) else "(" + z + ")")
                    out.append(wrap(a) + "/" + wrap(b))
            elif name == "sqrt":
                a, i = group(i)
                plain = re.sub(r"<[^>]+>", "", a)
                out.append("√" + (a if re.fullmatch(r"[\w.]+", plain) else "(" + a + ")"))
            elif name == "bar":
                a, i = group(i)
                out.append(a + "\u0304")
            elif name == "hat":
                a, i = group(i)
                out.append(a + "\u0302")
            elif name in ("mathbb",):
                a, i = group(i)
                out.append(BB.get(re.sub(r"<[^>]+>", "", a).strip(), a))
            elif name in ("mathbf", "boldsymbol", "bf"):
                a, i = group(i)
                out.append("<b>" + a + "</b>")
            elif name in ("mathrm", "rm", "text", "operatorname", "mathcal", "textrm", "mathit"):
                if name == "rm":
                    continue
                a, i = group(i)
                out.append(a)
            elif name == "tag":
                a, i = group(i)
                out.append('<span class="tag">(' + a + ")</span>")
            elif name == "pmod":
                a, i = group(i)
                out.append(" (mod " + a + ")")
            elif name in GREEK:
                out.append(GREEK[name])
            elif name == "\\":
                out.append("<br>")
            else:
                out.append(name)
        elif c in "^_":
            a, i = group(i + 1)
            out.append(("<sup>%s</sup>" if c == "^" else "<sub>%s</sub>") % a)
        elif c in "{}":
            i += 1
        elif c == "~":
            out.append(" ")
            i += 1
        else:
            out.append(E(c))
            i += 1
    return "".join(out)


def inline(s):
    """Markdown inline: math, code, bold, italic, links (kept as text)."""
    parts = re.split(r"(\\\(.*?\\\)|`[^`]*`)", s)
    out = []
    for p in parts:
        if p.startswith("\\(") and p.endswith("\\)"):
            out.append('<span class="m">' + tex(p[2:-2]) + "</span>")
        elif p.startswith("`") and p.endswith("`") and len(p) > 1:
            out.append("<code>" + E(p[1:-1]) + "</code>")
        else:
            q = E(p, quote=False)
            q = re.sub(r"\[([^\]]+)\]\((?:[^()]|\([^()]*\))*\)", r'<span class="olink">\1</span>', q)
            q = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", q)
            q = re.sub(r"(?<![\w*])\*([^*]+?)\*(?![\w*])", r"<em>\1</em>", q)
            out.append(q)
    return "".join(out)


def md_block(lines):
    """Markdown of the earlier page to HTML: paragraphs, tables, lists, display math, details."""
    out = []
    i = 0
    para = []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()
    while i < len(lines):
        ln = lines[i].rstrip()
        st = ln.strip()
        if not st or st.startswith("<a id=") or st.startswith("<details") or st.startswith("</details"):
            flush()
            i += 1
            continue
        if st == "\\[":
            flush()
            j = i + 1
            body = []
            while lines[j].strip() != "\\]":
                body.append(lines[j].strip())
                j += 1
            out.append('<div class="eq">' + tex(" ".join(body)) + "</div>")
            i = j + 1
            continue
        if st.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            cells = [re.split(r"(?<!\\)\|", r.strip("|")) for r in rows]
            h = ["<table class=\"carried-t\"><thead><tr>"] + ["<th>%s</th>" % inline(c.strip()) for c in cells[0]]
            h.append("</tr></thead><tbody>")
            for r in cells[2:]:
                h.append("<tr>" + "".join("<td>%s</td>" % inline(c.strip()) for c in r) + "</tr>")
            h.append("</tbody></table>")
            out.append("".join(h))
            continue
        m = re.match(r"^(\d+)\.\s+(.*)$", st)
        if m:
            flush()
            item = [m.group(2)]
            j = i + 1
            while j < len(lines) and lines[j].strip() and not re.match(r"^\d+\.\s", lines[j].strip()):
                if lines[j].strip() == "\\[":
                    k = j + 1
                    body = []
                    while lines[k].strip() != "\\]":
                        body.append(lines[k].strip())
                        k += 1
                    item.append("\x00" + " ".join(body))
                    j = k + 1
                    continue
                item.append(lines[j].strip())
                j += 1
            # a blank line may separate an item's paragraphs (indented); join them
            while j + 1 < len(lines) and not lines[j].strip() and lines[j + 1].startswith("   "):
                j += 1
                while j < len(lines) and lines[j].strip():
                    item.append("\x01" + lines[j].strip())
                    j += 1
            html_item = []
            for piece in item:
                if piece.startswith("\x00"):
                    html_item.append('<div class="eq">' + tex(piece[1:]) + "</div>")
                elif piece.startswith("\x01"):
                    html_item.append("<p>" + inline(piece[1:]) + "</p>")
                else:
                    html_item.append(inline(piece))
            out.append('<p class="pitem"><strong>%s.</strong> %s</p>' % (m.group(1), " ".join(html_item)))
            i = j
            continue
        if st.startswith("#"):
            flush()
            out.append("<h4>" + inline(st.lstrip("#").strip()) + "</h4>")
            i += 1
            continue
        para.append(st)
        i += 1
    flush()
    return "\n".join(out)


# phrase as it stands after conversion -> the listed item (SPEC: L1 to L13); each must be found
LIST_MARKS = [
    ("The eligible observations have rank <strong>zero for the three registered constants</strong>.", "L1"),
    ("The published identification <span class=\"m\">s<sub>*</sub>=ħ</span> retains its separate status as a "
     "received physical calibration.", "L1"),
    ("<strong>Not numerically defined.</strong>", "L1"),
    ("The published <span class=\"m\">s<sub>*</sub>=ħ</span> calibration retains its conditional SI value.", "L1"),
    ("Of 109 frozen particle rows", "L9"),
    ("The wider listing has 327 rows definitely outside the four-label set.", "L9"),
    ("the rest-frame identity is", "L4"),
    ("Its use for every particle decay is an additional physical premise.", "L8"),
    ("No conclusion uses paper 1.", "L11"),
    ("A1–A3, M1, positive-frequency preparation, C-LIFT and C-DOMAIN <strong>UNTRACED</strong>.", "L2"),
    ("Of 1,170 rows", "L9"),
]


def port(a, b):
    with open(SITE_MD, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    return md_block(lines[a - 1:b])


def mark_listed(text, used):
    for phrase, tag in LIST_MARKS:
        if phrase in text:
            text = text.replace(phrase, '<mark class="listed" title="listed for the author, %s">%s</mark>'
                                '<sup class="lt"><a href="#s7-6">%s</a></sup>' % (tag, phrase, tag), 1)
            used.add(phrase)
    return text


# ---------------------------------------------------------------- the page
def doc_link(spec):
    did, _, text = spec.partition("|")
    page = os.path.join(TRD, did, did + ".html")
    if os.path.exists(page):
        href = "../%s/%s.html" % (did, did)
    elif os.path.exists(os.path.join(TRD, did, "SPEC.md")):
        href = "../%s/SPEC.md" % did
    else:
        raise SystemExit("no document " + did)
    return '<a class="dl" href="%s"><code>%s</code></a>' % (href, E(text or did))


def appx_c():
    out = []
    groups = [("C.1 Definitions", "D"), ("C.2 General statements", "G"), ("C.3 Goals (frozen statements)", "Q"),
              ("C.4 Instances, read-backs and the toy", "IRT")]
    for title, gs in groups:
        out.append("<h3>%s</h3>" % title)
        for key, name, root, path, status, gate, use in DECLS:
            if gate not in gs:
                continue
            inf = INFO[key]
            where = ("public, release v1.2.0, <code>%s</code>, line %d" % (E(path), inf["line"]) if root == "pub"
                     else "not public: the patterns root, <code>%s</code>, line %d" % (E(path), inf["line"]))
            out.append('<div class="lc" id="%s"><p class="lch">%s · <span class="pill %s">%s</span> · %s · used in '
                       '%s · %s</p><pre>%s</pre></div>' % (cid(key), lean(key), PILL.get(status, "df"), E(status),
                                                          GATE_WORD[gate], E(use), where, E(inf["stmt"])))
    return "\n".join(out)


def s5_table():
    rows = ['<table class="st"><thead><tr><th>Lean</th><th>Status</th><th>Gate</th><th>Used in</th><th>Statement'
            '</th></tr></thead><tbody>']
    for key, name, root, path, status, gate, use in DECLS:
        rows.append('<tr><td>%s</td><td><span class="pill %s">%s</span></td><td>%s</td><td>%s</td><td><a href="#%s">'
                    'Appendix C</a></td></tr>' % (lean(key), PILL.get(status, "df"), E(status), GATE_WORD[gate],
                                                  E(use), cid(key)))
    rows.append("</tbody></table>")
    return "\n".join(rows)


def main():
    os.makedirs(WORK, exist_ok=True)
    load()
    t = census()
    check_census(t)
    figs = {"cells": fig_cells(t), "labels": fig_labels(t), "delta": fig_delta(), "parity": fig_parity(t)}
    used = set()
    cited = Counter()
    page = []
    for name in ORDER:
        with open(os.path.join(PARTS, name), encoding="utf-8") as fh:
            page.append(fh.read())
    text = "\n".join(page)

    def port_sub(m):
        return mark_listed(port(int(m.group(1)), int(m.group(2))), used)
    text = re.sub(r"\{\{PORT:(\d+)-(\d+)\}\}", port_sub, text)
    for k, v in figs.items():
        text = text.replace("<!--FIG %s-->" % k, v)
    text = text.replace("{{APPXC}}", appx_c()).replace("{{S5TABLE}}", s5_table())
    text = text.replace("{{TITLE}}", E(TITLE))
    text = text.replace("{{BUILT}}", time.strftime("%Y-%m-%d %H:%M %Z"))

    def lsub(m):
        cited[m.group(1)] += 1
        return lean(m.group(1))
    text = re.sub(r"\{\{L:([^}]+)\}\}", lsub, text)
    text = re.sub(r"\{\{C:([^}]+)\}\}", lambda m: '<a href="#%s">statement</a>' % cid(m.group(1))
                  if m.group(1) in DECL else (_ for _ in ()).throw(SystemExit("C key " + m.group(1))), text)
    text = re.sub(r"\{\{D:([^}]+)\}\}", lambda m: doc_link(m.group(1)), text)
    left = re.findall(r"\{\{[^}]*\}\}|<!--FIG [a-z]+-->", text)
    if left:
        raise SystemExit("placeholders left: %s" % left[:10])
    missing = [p for p, _t in LIST_MARKS if p not in used]
    for p in missing:
        log("LIST MARK NOT FOUND:", p[:80])
    uncited = [k for k in DECL if not cited[k]]
    log("Lean keys never cited in the text (only in Section 5 and Appendix C):", ", ".join(uncited) or "none")
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    log("wrote", OUT, len(text), "characters;", sum(cited.values()), "Lean citations")
    with open(os.path.join(WORK, "build_log.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(LOG) + "\n")
    if missing:
        raise SystemExit("list marks not found: %d" % len(missing))


if __name__ == "__main__":
    main()
