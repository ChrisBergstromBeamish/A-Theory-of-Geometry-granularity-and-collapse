# build.py: assemble the working page space-inertia.html ("The inertia space (K_I)") from ..\parts\.
# Adapted (BUILD-space-inertia, 6 December 2026) from collapse-velocity's copy of GR-Dec 3\doc3\tools\
# build.py; neither is changed. Changes here: the declarations of this page; a public copy in the
# repository particle-reconstruction-lean-proofs (PRL) is checked by its STATEMENT against the patterns
# root (two of its files differ from the root's in docstrings only); the working copies (WC) of the
# index repository include the checked draft GeneralBatch4.lean and DERIVE-INERTIA-A1's scratch and
# check; {{R:path#anchor|text}} checks the anchor in the file; three pictures are drawn here
# (fig2: the standing waves of degrees 1 to 3; fig3: the first frame of the animation, which the page's
# script then moves; fig4: energy against height at degrees 1 to 4, beside c1's two admitted images).
# What it does:
#   1. reads every cited Lean declaration from its own file and copies its statement (from the keyword
#      to the ":=" that opens the proof; a definition whole) character for character;
#   2. writes Appendix C (the statements, HTML-escaped; docstrings are not printed) and Section 5's
#      table of proofs with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html, or drawn here);
#   4. fills the placeholders: {{L:name}}, {{LS:name}}, {{S:name}}, {{C:name}}, {{T:name}},
#      {{D6:anchor|text}}, {{R:path[#anchor]|text}} (as in the model build);
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import json
import math
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\space-inertia
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "space-inertia.html")
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/main/"
PAT = r"LEAN\patterns"
SITE = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
        "Conserve-Energy/")
D6_URL = SITE + "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html"
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "CHECKED DRAFT": "vr", "SCRATCH, CHECKED": "fz",
        "TO COME": "tc", "MATHLIB": "ml"}

# Roots: PUB lean-proofs, general-relativity (public); PRL particle-reconstruction-lean-proofs (public,
# 0de9212); PAT the patterns root (local only); WC the index repository (TR).
# Statuses as on file on 6 December 2026: Proofs/General/README.md (REV-10, REV-13); GR_PROMPT.md
# (moving_observer_reads: proved, review pending); SR-1 and the particle-reconstruction repository:
# public, no independent review on file (plan/PROOFS.json, review: none); the patterns root's Round2
# module: plan/FROZEN.json rows 41, 42, 44, 47 (frozen, verified, placed 6 December 2026, 04:25 PST);
# GeneralBatch4.lean: object-geometry's OPEN_PROOFS.json (checked AGREE; not frozen); the scratch of
# DERIVE-INERTIA-A1 and its check: compiled exit 0, standard axioms (the derivation's section 11).
UPI = "quarks/Quarks/Up/Inertia.lean"
VAR = "Patterns/Analysis/Variation.lean"
SPE = "Patterns/Analysis/Spectra.lean"
INE = "Patterns/Analysis/Inertia.lean"
ALG = "Patterns/Finite/Algebra.lean"
CON = "Pilot/P/Constants.lean"
LEM = "Pilot/P/Lemmas.lean"
OWN = "collapse/collapse-from-observation/CollapseFromObservation/Ownership.lean"
TRC = "collapse/collapse-from-observation/CollapseFromObservation/TripsCycles.lean"
ADM = "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean"
REV = "particle-patterns/ParticlePatterns/Reversal.lean"
R2 = "Patterns/Round2/AttrAmountOfEnergy.lean"
SR = "Proofs/SR/FromConservation.lean"
FE = "Proofs/General/FieldEquations.lean"
GB4 = "docs/general-batch-4/codex_draft/GeneralBatch4.lean"
SCR = "docs/space-inertia/derive/scripts/DeriveInertiaA1Scratch.lean"
CHK = "docs/space-inertia/reviews/CHECK-DERIVE-INERTIA-A1_work/CheckInertiaA1.lean"
PRLN = "public; no independent review on file (a6)"
CASE = "public, in the up quark's case file (GENERAL in content; to a general module, a5); no independent review on file"
R2N = "frozen, verified and placed in the patterns root (Round2), 6 December 2026; not public; attr-amount-of-energy's C3"
GB4N = "object-geometry's %s; a draft checked AGREE; not frozen"
SCRN = "DERIVE-INERTIA-A1's scratch (after its fix), exit 0, standard axioms only; a step, not a library statement"
CHKN = "CHECK-DERIVE-INERTIA-A1's own statement, exit 0, standard axioms only; a step"
SRN = "SR-1, %s; public, no independent review on file"
OWNN = "OWN-1; patterns root, local only; one review (OWN-1)"
DECLS = [
    # 3.2 the standing waves
    ("inertia_variation", "PRL", VAR, "PROVED, REVIEW PENDING", PRLN, "3.2", True),
    ("inertia_euler", "PRL", VAR, "PROVED, REVIEW PENDING", PRLN, "3.2", True),
    ("euler_periodic", "PRL", VAR, "PROVED, REVIEW PENDING", PRLN, "3.2", True),
    ("periodic_spectrum", "PRL", SPE, "PROVED, REVIEW PENDING", PRLN, "3.2", True),
    ("harmonic_classification", "PRL", SPE, "PROVED, REVIEW PENDING", PRLN, "3.2", True),
    ("profile_normalization", "PRL", SPE, "PROVED, REVIEW PENDING", PRLN, "3.2", True),
    ("standing_energy", "PRL", INE, "PROVED, REVIEW PENDING", PRLN, "3.2", True),
    ("standing_action", "PRL", INE, "PROVED, REVIEW PENDING", PRLN, "3.2", True),
    ("wave_equation", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.2", True),
    ("wave_periodic", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.2", True),
    ("wave_mean_zero", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.2", True),
    ("standing_wave_on_wave", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.2", True),
    ("inertia_modal_identification_goal_closed", "PRL", "Pilot/MA/Closures.lean", "PROVED, REVIEW PENDING",
     "the pilot's closure (Parseval on C¹ data); public; whether it closes the goal is a6's", "3.2", True),
    ("circle_modes_general_spectrum", "WC", GB4, "CHECKED DRAFT", GB4N % "c6 (i)", "3.2", True),
    ("circle_profiles_any_phase", "WC", GB4, "CHECKED DRAFT", GB4N % "c6 (ii)", "3.2", True),
    ("circle_profile_zeros", "WC", GB4, "CHECKED DRAFT", GB4N % "c6 (ii)", "3.2", True),
    ("modal_energy_sum", "WC", GB4, "CHECKED DRAFT", GB4N % "c3", "3.2", True),
    # 3.3 kept
    ("inertia_energy_const", "PRL", VAR, "PROVED, REVIEW PENDING", PRLN, "3.3", True),
    ("waveEnergy_hasDerivAt", "PRL", VAR, "PROVED, REVIEW PENDING", PRLN, "3.3", True),
    ("inertia_means_persist", "PRL", VAR, "PROVED, REVIEW PENDING", PRLN, "3.3", True),
    ("zero_of_energy_zero", "PRL", VAR, "PROVED, REVIEW PENDING", PRLN, "3.3", True),
    ("inertia_zero_iff", "PRL", INE, "PROVED, REVIEW PENDING", PRLN, "3.3", True),
    # 3.4 every positive energy
    ("inertia_positive_range", "PRL", INE, "PROVED, REVIEW PENDING", PRLN, "3.4", True),
    ("inertia_positive_amplitude", "PRL", ALG, "PROVED, REVIEW PENDING", PRLN, "3.4", True),
    ("higgs_preparation_combination", "PRL", ALG, "PROVED, REVIEW PENDING",
     "public; held here (its name to change, Lean rename L6); no independent review on file", "3.4", True),
    # 3.6 inertia from the store on its centre's clock
    ("centre_deriv", "PRL", "Pilot/R/Centre.lean", "PROVED, REVIEW PENDING", PRLN, "3.6", True),
    ("own_clock_deriv", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.6", True),
    ("carried_stores_deriv", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.6", True),
    ("carried_centre_momentum", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.6", True),
    ("finite_speed_tensor", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.6", True),
    ("one_reading_fixes_the_sum", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.6", True),
    ("occupied_positive_inertia", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.6", True),
    ("mixed_response", "PRL", UPI, "PROVED, REVIEW PENDING",
     "public, case file; an instance (two stores) of C3-T (d); no independent review on file", "3.6", True),
    ("energy_function", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L12", "3.6", True),
    ("work_identity", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L14", "3.6", True),
    ("rest_energy_relation", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L15", "3.6", True),
    ("moving_clock", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L8", "3.6", True),
    ("one_clock", "PAT", OWN, "PROVED, NOT PUBLIC", OWNN, "3.6", True),
    ("one_clock_any_reading", "PAT", OWN, "PROVED, NOT PUBLIC", OWNN, "3.6", True),
    ("warped_countermodel", "PAT", OWN, "PROVED, NOT PUBLIC", OWNN + "; SPECIFIC as a counterexample class (one warp)", "3.6", True),
    ("pair_iff", "PAT", R2, "PROVED, NOT PUBLIC", R2N + " (d)", "3.6", True),
    ("invariant_signed_dichotomy", "PAT", R2, "PROVED, NOT PUBLIC", R2N + " (h)", "3.6", True),
    ("both_sides_class", "PAT", R2, "PROVED, NOT PUBLIC", R2N + "-X (a) to (d)", "3.6", True),
    ("carriage_unseen_by_the_whole_g", "PAT", R2, "PROVED, NOT PUBLIC", R2N + "-X (g)", "3.6", True),
    # 3.7 at a place of clock rate f, and the fall
    ("moving_observer_reads", "PUB", "Proofs/General/Motion.lean", "PROVED, REVIEW PENDING",
     "GR_PROMPT.md: proved, review pending (a6)", "3.7", True),
    ("clock_substitution", "WC", SCR, "SCRATCH, CHECKED", SCRN, "3.7", True),
    ("centre_clock_is_M4", "WC", SCR, "SCRATCH, CHECKED", SCRN, "3.7", True),
    ("n_wholes_n_clocks", "WC", SCR, "SCRATCH, CHECKED", SCRN, "3.7", True),
    ("clock_of_each_whole", "WC", SCR, "SCRATCH, CHECKED", SCRN, "3.7", True),
    ("readings_at_rate_f", "WC", SCR, "SCRATCH, CHECKED", SCRN, "3.7", True),
    ("transport_readings", "WC", SCR, "SCRATCH, CHECKED", SCRN, "3.7", True),
    ("clock_iff_speed", "WC", CHK, "SCRATCH, CHECKED", CHKN, "3.7", True),
    ("clock_sign_neg_f", "WC", CHK, "SCRATCH, CHECKED", CHKN, "3.7", True),
    ("root_form_negative", "WC", CHK, "SCRATCH, CHECKED", CHKN, "3.7", True),
    ("clockStep_from_conservation", "PUB", "Proofs/General/Clock.lean", "PROVED", "REV-10, its corrections applied", "3.7", True),
    ("bridge_between_two_places", "PUB", "Proofs/General/Scale.lean", "PROVED", "REV-9, REV-10, its corrections applied", "3.7", True),
    ("force_on_every_carrier", "PUB", FE, "PROVED", "REV-13, its corrections applied", "3.7", True),
    ("free_path", "PUB", FE, "PROVED", "REV-10, its corrections applied", "3.7", True),
    ("light_path", "PUB", FE, "PROVED", "REV-10, its corrections applied", "3.7", True),
    # 3.8 the standing-wave axiom on each cycle
    ("wholeTurn_iff", "PRL", ADM, "PROVED, REVIEW PENDING", PRLN, "3.8", True),
    ("circle_closings", "PRL", TRC, "PROVED, REVIEW PENDING",
     "public; the root's copy differs in docstring labels only (TRIP-PHASE now AXIOM); no independent review on file", "3.8", True),
    # 3.9 reversals
    ("stores_even", "PAT", REV, "PROVED, NOT PUBLIC", "patterns root, local only; no independent review on file", "3.9", True),
    ("rest_even", "PAT", REV, "PROVED, NOT PUBLIC", "patterns root, local only; no independent review on file", "3.9", True),
    # 3.10 the constants
    ("aI", "PRL", CON, "PROVED, REVIEW PENDING", "Pilot.Unfixed.Constants; held here; an instance of fits_shift", "3.10", True),
    ("vI", "PRL", CON, "PROVED, REVIEW PENDING", "Pilot.Unfixed.Constants; held here; an instance of fits_shift", "3.10", True),
    ("κI", "PRL", CON, "PROVED, REVIEW PENDING", "Pilot.Unfixed.Constants; held here; an instance of fits_shift", "3.10", True),
    ("aI_by_candidates", "PRL", CON, "PROVED, REVIEW PENDING", "Pilot.Fixes.Constants; held here; an instance of coord_fixed_of_combination", "3.10", True),
    ("vI_by_candidates", "PRL", CON, "PROVED, REVIEW PENDING", "Pilot.Fixes.Constants; held here; an instance of coord_fixed_of_combination", "3.10", True),
    ("κI_by_candidates", "PRL", CON, "PROVED, REVIEW PENDING", "Pilot.Fixes.Constants; held here; an instance of coord_fixed_of_combination", "3.10", True),
    ("cI_len", "PRL", CON, "PROVED, REVIEW PENDING", "Pilot.Needed.Constants; held here; an instance of row_needed", "3.10", True),
    ("cI_mode", "PRL", CON, "PROVED, REVIEW PENDING", "Pilot.Needed.Constants; held here; an instance of row_needed", "3.10", True),
    ("cI_energy", "PRL", CON, "PROVED, REVIEW PENDING", "Pilot.Needed.Constants; held here; an instance of row_needed", "3.10", True),
    ("fits_shift", "PRL", CON, "PROVED, REVIEW PENDING", "the register's general statement; its holder is lib-anchors", "3.10", True),
    ("coord_fixed_of_combination", "PRL", LEM, "PROVED, REVIEW PENDING", PRLN, "3.10", True),
    ("row_needed", "PRL", LEM, "PROVED, REVIEW PENDING", PRLN, "3.10", True),
    ("moving_family", "PRL", "internal-wave-speed/InternalWaveSpeed/SpeedFix.lean", "PROVED, REVIEW PENDING",
     "units-distance-velocity 3.7; " + PRLN, "3.10", True),
    # 3.13 the decision
    ("factors_on_fibres", "PRL", ALG, "PROVED, REVIEW PENDING",
     "public; the test attr-standing-waves C5 calls; no independent review on file", "3.13", True),
    # 3.11 the clock change
    ("clock_registration", "PRL", "quarks/Quarks/Up/Flavour.lean", "PROVED, REVIEW PENDING",
     "GENERAL per mode, in a case file; an instance of c1 (ii) (queue L2)", "3.11", True),
    ("modal_totals_kept", "WC", GB4, "CHECKED DRAFT", GB4N % "c1", "3.11", True),
    ("clock_change_canonical", "WC", GB4, "CHECKED DRAFT", GB4N % "c1's instance for every space", "3.11", True),
]

# This document's own Lean statement still to come (SPEC list (c)); c2 is a call of c6 (ii) above.
TO_COME = {"inertia_admitted_image": "c1"}

POINT_TITLES = {
    "3.2": "The standing waves", "3.3": "Kept between collapses", "3.4": "Every positive energy at every degree",
    "3.6": "The store on its centre's clock", "3.7": "At a place of clock rate f; the fall",
    "3.8": "The standing-wave axiom on each cycle", "3.9": "The reversals", "3.10": "The constants",
    "3.11": "On a clock of rate f", "3.13": "How the decision would be made",
}

E = html.escape
DECL_RE = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])"


def root_path(root, rel):
    base = {"PUB": PUB, "PRL": PRL, "PAT": PAT, "WC": TR}.get(root)
    return os.path.join(base, rel.replace("/", os.sep)) if base else None


def statement_of(lines, i, kind):
    out = []
    if kind in ("theorem", "lemma"):
        depth = 0
        for ln in lines[i:]:
            cut = None
            j = 0
            while j < len(ln):
                ch = ln[j]
                if ch in "([{⟨":
                    depth += 1
                elif ch in ")]}⟩":
                    depth -= 1
                elif ln.startswith(":=", j) and depth == 0:
                    cut = j
                    break
                j += 1
            if cut is not None:
                out.append(ln[:cut].rstrip())
                break
            out.append(ln.rstrip())
        return "\n".join(out).rstrip()
    for k, ln in enumerate(lines[i:]):
        if k > 0 and (not ln.strip() or ln.lstrip().startswith("/--") or ln.lstrip().startswith("/-!")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def find_decl(lines, name):
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    return pat, hits


def read_lines(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read().replace("\r", "").split("\n")


def load_decls(general):
    cards = {}
    for name, root, rel, word, note, point, card in DECLS:
        if name in cards:
            raise SystemExit("listed twice: " + name)
        d = {"name": name, "root": root, "file": rel, "word": word, "note": note, "point": point, "card": card}
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (name, path))
        lines = read_lines(path)
        pat, hits = find_decl(lines, name)
        if len(hits) != 1:
            raise SystemExit("not one declaration of %s in %s: %d" % (name, rel, len(hits)))
        k = hits[0]
        kind = pat.match(lines[k]).group(1)
        d["line"] = k + 1
        d["kind"] = kind
        d["statement"] = statement_of(lines, k, kind)
        if "msg_" in d["statement"]:
            raise SystemExit("a message number in the statement of " + name)
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % (k + 1)
            if name in general:
                g = general[name]
                if g["file"] != rel or g["line"] != k + 1:
                    raise SystemExit("general_links.json and the public clone differ for %s" % name)
        elif root == "PRL":
            d["url"] = PRL_URL + rel + "#L%d" % (k + 1)
            plines = read_lines(os.path.join(PAT, rel.replace("/", os.sep)))
            ppat, phits = find_decl(plines, name)
            if len(phits) != 1:
                raise SystemExit("the patterns root does not declare %s once in %s" % (name, rel))
            if statement_of(plines, phits[0], kind) != d["statement"]:
                raise SystemExit("the public statement and the patterns root's differ for " + name)
            d["same_file"] = plines == lines
        elif root == "WC":
            d["url"] = os.path.relpath(path, ART).replace(os.sep, "/")
        cards[name] = d
    return cards


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] in ("PUB", "PRL"):
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] in ("PUB", "PRL"):
        repo = "lean-proofs" if d["root"] == "PUB" else "particle-reconstruction-lean-proofs"
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a> (%s)' % (E(d["url"]), E(d["file"]),
                                                                            d["line"], repo)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)' % (
            E(d["url"]), E(d["file"]), d["line"])
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def ids_of(path):
    with open(path, encoding="utf-8") as fh:
        return set(re.findall(r'\sid="([^"]+)"', fh.read()))


# ---------------------------------------------------------------- pictures drawn here (carry nothing)
def ring(cx, cy, R, d, f, steps=144):
    s = []
    for i in range(steps + 1):
        t = 2 * math.pi * i / steps
        r = R + d * f(t)
        s.append(("M" if i == 0 else "L") + "%.1f %.1f" % (cx - r * math.sin(t), cy - r * math.cos(t)))
    return "".join(s) + "Z"


def on_ring(cx, cy, r, t):
    return cx - r * math.sin(t), cy - r * math.cos(t)


def flat(x0, y0, w, amp, f, steps=90):
    s = []
    for i in range(steps + 1):
        u = i / steps
        s.append(("M" if i == 0 else "L") + "%.1f %.1f" % (x0 + u * w, y0 - amp * f(2 * math.pi * u)))
    return "".join(s)


def fig_gallery():
    """The standing waves of degrees 1 to 3: cosine profile, sine profile, cut open and laid flat."""
    cxs, R, D, FA, SW = [200, 425, 640], 30, 9, 18, 95
    out = ['<figure class="fig" id="fig2"><svg viewBox="0 0 760 372" role="img" aria-labelledby="fig2t fig2d">',
           '<title id="fig2t">The standing waves that can occupy the circle</title>',
           '<desc id="fig2d">Nine panels. Rows: the degrees one, two and three, with two, four and six still '
           'points. Columns: the cosine profile, the sine profile turned a quarter wave, and the cosine profile '
           'cut open and laid flat.</desc>']
    cols = [("Cosine profile", "√2 cos nθ", "ring", "cos"), ("Sine profile", "√2 sin nθ, turned a quarter wave",
            "ring", "sin"), ("Laid flat", "cut at θ = 0; 0 and 2π are one point", "flat", "cos")]
    for j, (t1, t2, _k, _f) in enumerate(cols):
        out.append('<text class="t-h" x="%d" y="22" text-anchor="middle">%s</text>' % (cxs[j], t1))
        out.append('<text class="t-s" x="%d" y="39" text-anchor="middle">%s</text>' % (cxs[j], t2))
    for n in (1, 2, 3):
        y = 112 + (n - 1) * 100
        out.append('<text class="t-h" x="14" y="%d">n = %d</text>' % (y - 8, n))
        out.append('<text class="t-s" x="14" y="%d">%d still points</text>' % (y + 9, 2 * n))
        for j, (_t1, _t2, kind, fn) in enumerate(cols):
            f = (lambda t, n=n: math.cos(n * t)) if fn == "cos" else (lambda t, n=n: math.sin(n * t))
            cx = cxs[j]
            if kind == "ring":
                out.append('<circle class="ax" cx="%d" cy="%d" r="%d"/>' % (cx, y, R))
                out.append('<path class="wave" d="%s"/>' % ring(cx, y, R, D, f))
                out.append('<path class="wave-d" d="%s"/>' % ring(cx, y, R, -D, f))
                for k in range(2 * n):
                    t = (2 * k + 1) * math.pi / (2 * n) if fn == "cos" else k * math.pi / n
                    px, py = on_ring(cx, y, R, t)
                    out.append('<circle class="node" cx="%.1f" cy="%.1f" r="2.8"/>' % (px, py))
                if n == 1 and j == 0:
                    out.append('<text class="t-s" x="%d" y="%d">θ = 0</text>' % (cx + 6, y - R - D - 4))
            else:
                x0, w = cx - SW, 2 * SW
                out.append('<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y, x0 + w, y))
                out.append('<path class="wave" d="%s"/>' % flat(x0, y, w, FA, f))
                out.append('<path class="wave-d" d="%s"/>' % flat(x0, y, w, -FA, f))
                for k in range(2 * n):
                    out.append('<circle class="node" cx="%.1f" cy="%d" r="2.8"/>' % (x0 + w * (2 * k + 1) / (4 * n), y))
                out.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">0</text>' % (x0, y + 36))
                out.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">2π</text>' % (x0 + w, y + 36))
    out.append('</svg>')
    out.append(read_part("fig_p2cap.html"))
    out.append('</figure>')
    return "\n".join(out)


def fig_anim():
    """The first frame of the animation (degree 1): the page's script moves it."""
    ROWY, RX, AR, AD, TX0, TW, PX, VS = [72, 172, 272], 240, 30, 8, 340, 230, 675, 20
    rows = [("At rest", "energy E", "inertia E/C²", 1, False),
            ("Taller by λ", "energy λ²E", "inertia λ²E/C²", 2, False),
            ("Moving at V", "ticks at q of the rest rate", "H = E/q", 1, True)]
    th = [0.6, 0.6, 0.48]
    out = ['<svg id="anim" viewBox="0 0 760 345" role="img" aria-labelledby="fig3t fig3d">',
           '<title id="fig3t">How the wave moves</title>',
           '<desc id="fig3d">Three rows. In each, a circle with its standing wave, the particle\'s centre on a '
           'line of space, and the wave\'s value at one point. The top row is at rest, the middle row is taller, '
           'and in the bottom row the centre moves and the wave ticks more slowly.</desc>']
    f1 = lambda t: math.cos(t)
    for j, (h, l1, l2, s, moving) in enumerate(rows):
        y = ROWY[j]
        c = math.cos(th[j])
        amp = AD * s
        out.append('<text class="t-h" x="14" y="%d">%s</text>' % (y - 10, h))
        out.append('<text class="t-s" x="14" y="%d">%s</text>' % (y + 7, l1))
        out.append('<text class="t-s" x="14" y="%d">%s</text>' % (y + 22, l2))
        out.append('<circle class="ax" cx="%d" cy="%d" r="%d"/>' % (RX, y, AR))
        out.append('<path id="an-e1-%d" class="orbit s-acc" d="%s"/>' % (j, ring(RX, y, AR, amp, f1)))
        out.append('<path id="an-e2-%d" class="orbit s-acc" d="%s"/>' % (j, ring(RX, y, AR, -amp, f1)))
        out.append('<g id="an-nodes-%d">' % j)
        for k in range(2):
            px, py = on_ring(RX, y, AR, (2 * k + 1) * math.pi / 2)
            out.append('<circle class="node" cx="%.1f" cy="%.1f" r="2.8"/>' % (px, py))
        out.append('</g>')
        out.append('<path id="an-rope-%d" class="rope s-acc" d="%s"/>' % (j, ring(RX, y, AR, amp * c, f1)))
        out.append('<circle id="an-dot-%d" class="f-acc" r="4" cx="%d" cy="%.1f"/>' % (j, RX, y - AR - amp * c))
        out.append('<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (TX0, y, TX0 + TW, y))
        out.append('<circle id="an-c-%d" class="node" r="5" cx="%d" cy="%d"/>' % (j, TX0 + TW // 2, y))
        if moving:
            out.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">V →</text>' % (TX0 + TW // 2, y - 14))
        out.append('<line class="ax" style="opacity:.5" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (PX, y - 44, PX, y + 44))
        out.append('<line class="ax" style="opacity:.3" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (PX - 12, y, PX + 12, y))
        out.append('<circle id="an-p-%d" class="f-acc" r="4.5" cx="%d" cy="%.1f"/>' % (j, PX, y - VS * s * c))
    out.append('<text class="t-s" x="%d" y="338" text-anchor="middle">its circle, value drawn outward</text>' % RX)
    out.append('<text class="t-s" x="%d" y="338" text-anchor="middle">the centre, on a line of space</text>' % (TX0 + TW // 2))
    out.append('<text class="t-s" x="%d" y="338" text-anchor="middle">the value at θ = 0</text>' % PX)
    out.append('</svg>')
    return "\n".join(out)


def fig_energy():
    """Energy against height at degrees 1 to 4; beside it c1's two admitted images (no value of ν_I)."""
    X0, Y0, W, H = 70, 300, 330, 250        # axes origin and size, left panel
    amax = 1.0
    e_level = 0.55                           # the drawn level, in units of the plot's top
    out = ['<svg viewBox="0 0 760 360" role="img" aria-labelledby="fig4t fig4d">',
           '<title id="fig4t">Every positive energy at every degree; what the axiom would admit on each cycle</title>',
           '<desc id="fig4d">Left: the energy of a standing wave against its height, for degrees one to four; a '
           'level line meets every curve. Right: two vertical scales in units of h-bar times nu_I: on the common '
           'phase, zero and every value from one unit up; on the time return, zero and the whole units only.</desc>']
    out.append('<line class="ax" style="opacity:.9" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (X0, Y0, X0 + W, Y0))
    out.append('<line class="ax" style="opacity:.9" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (X0, Y0, X0, Y0 - H))
    out.append('<text class="t-l" x="%d" y="%d" text-anchor="middle">height |A| of the wave</text>' % (X0 + W / 2, Y0 + 30))
    out.append('<text class="t-l" x="%d" y="%d" text-anchor="middle" transform="rotate(-90 %d %d)">energy E of the mode</text>'
               % (X0 - 24, Y0 - H / 2, X0 - 24, Y0 - H / 2))
    ye = Y0 - e_level * H
    out.append('<line class="lev" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (X0, ye, X0 + W, ye))
    out.append('<text class="t-s" x="%d" y="%.1f" text-anchor="end">e</text>' % (X0 + W + 14, ye + 4))
    for n in (1, 2, 3, 4):
        pts = []
        for i in range(0, 101):
            a = amax * i / 100
            e = (n * a) ** 2 * 0.9
            if e > 1.0:
                a = math.sqrt(1.0 / 0.9) / n
                pts.append("L%.1f %.1f" % (X0 + W * a / amax, Y0 - H))
                break
            pts.append(("M" if i == 0 else "L") + "%.1f %.1f" % (X0 + W * a / amax, Y0 - H * e))
        out.append('<path class="sv-curve" d="%s"/>' % "".join(pts))
        a_n = math.sqrt(e_level / 0.9) / n
        out.append('<circle class="sv-dot2" cx="%.1f" cy="%.1f" r="4"/>' % (X0 + W * a_n / amax, ye))
        if n == 1:
            out.append('<text class="t-s" x="%.1f" y="%.1f">n = 1</text>' % (X0 + W + 6, Y0 - H * 0.9 + 4))
        else:
            lx = X0 + W * (math.sqrt(1.0 / 0.9) / n) / amax
            out.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (lx, Y0 - H - 8, n))
    out.append('<text class="t-s" x="%d" y="%d">degree n</text>' % (X0 + 6, Y0 - H - 24))
    # right panel: the two admitted images
    BX, BY, BH, U = 520, 300, 230, 55       # unit = U pixels
    nu = 'ħν<tspan dy="3" font-size="9">I</tspan>'
    out.append('<text class="t-h" x="600" y="26" text-anchor="middle">c1 (to come): on the axiom</text>')
    for j, (title, ladder) in enumerate([("common phase", False), ("time return", True)]):
        x = BX + j * 150
        out.append('<line class="ax" style="opacity:.9" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x, BY, x, BY - BH))
        out.append('<text class="t-l" x="%d" y="%d" text-anchor="middle">%s</text>' % (x, BY + 24, title))
        for k in range(5):
            out.append('<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x - 5, BY - k * U, x + 5, BY - k * U))
            if j == 0:
                out.append('<text class="t-s" x="%d" y="%d" text-anchor="end">%s</text>' % (BX - 12, BY - k * U + 4,
                           ["0", nu, "2" + nu, "3" + nu, "4" + nu][k]))
        out.append('<circle class="sv-dot2" cx="%d" cy="%d" r="5"/>' % (x, BY))
        if ladder:
            for k in range(1, 5):
                out.append('<circle class="sv-dot2" cx="%d" cy="%d" r="5"/>' % (x, BY - k * U))
            out.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">⋮</text>' % (x, BY - BH - 4))
        else:
            out.append('<line class="sv-band" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x, BY - U, x, BY - BH))
            out.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">every value</text>' % (x, BY - BH - 12))
    out.append('</svg>')
    return "\n".join(out)


def main():
    with open(os.path.join(GR, "project", "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    cards = load_decls(general)
    d6_ids = ids_of(D6_LOCAL)

    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    drawn = {"p2": fig_gallery, "p3anim": fig_anim, "p4svg": fig_energy}
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        text = text.replace("<!--FIG %s-->" % fig, drawn[fig]() if fig in drawn else read_part("fig_%s.html" % fig))

    used = Counter()
    tc_used = Counter()

    def rep_l(m):
        kind, n = m.group(1), m.group(2).strip()
        if n not in cards:
            raise SystemExit("{{%s:%s}}: not a cited declaration (DECLS)" % (kind, n))
        used[n] += 1
        s = link(cards[n])
        if kind == "LS":
            s += " " + pill(cards[n]["word"])
        return s

    def rep_s(m):
        n = m.group(1).strip()
        if n not in cards:
            raise SystemExit("{{S:%s}}: not a cited declaration" % n)
        return pill(cards[n]["word"])

    def rep_c(m):
        n = m.group(1).strip()
        if n not in cards or not cards[n]["card"]:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        return '<a href="#c-%s">its statement</a>' % E(n.replace(".", "-"))

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        return '<a class="tcl" href="#card-%s"><code>%s</code></a> %s' % (TO_COME[n], E(n), pill("TO COME"))

    def rep_d6(m):
        anchor, label = m.group(1).strip(), m.group(2).strip()
        if anchor and anchor not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor, anchor))
        href = D6_URL + ("#" + anchor if anchor else "")
        return '<a class="d6" href="%s">%s</a>' % (E(href), label)

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path_part, _, anchor = rel.partition("#")
        path = os.path.normpath(os.path.join(ART, path_part.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        if anchor and anchor not in ids_of(path):
            raise SystemExit("{{R:%s|...}}: the file has no id %s" % (rel, anchor))
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: [int(x) for x in p.split(".")]):
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(d["name"].replace(".", "-")), E(d["name"]), kindw, pill(d["word"]), note,
                             where(d), E(d["statement"])))
    appx = "\n".join(blocks)

    rows = []
    for d in cards.values():
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), E(d["note"] or "")))
    tc_rows = []
    for n, cardid in TO_COME.items():
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s"><code>%s</code></a></td><td>%s</td></tr>'
                       % (E(cardid), E(cardid), E(n), pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("public copies that differ from the root's file (statements equal):",
          [d["name"] for d in cards.values() if d["root"] == "PRL" and not d.get("same_file", True)])
    print("to come cited:", dict(tc_used))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
