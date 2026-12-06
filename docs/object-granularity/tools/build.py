# build.py: builds the page of `object-granularity`, "The complete Granularity", from ..\parts\.
# Adapted from GR-Dec 3\doc3\tools\build.py by way of docs\wf-born-rule\tools\build.py (BUILD WAVE 1): the same
# steps (join the parts, fill the placeholders, write the Lean links and the appendix of Lean statements), with
# the names of this document. Read only, except for the page and ..\reviews\BUILD-object-granularity_work\.
#
# Placeholders in the parts:
#   {{TITLE}}             the title (TITLE below), in <title> and in the h1;
#   {{L:name}}            a link to a Lean declaration in a public file (at its release tag) or in a working copy of
#                         the index repository (its clone at main): <a class="ll" href="URL#Ln"><code>name</code></a>;
#                         the line is read from the file, so the link opens the declaration;
#   {{N:name}}            a Lean name proved or built in a file that is not public: <code class="lo">name</code>;
#   {{D:key}}, {{D:key|text}}  a link to a document (DOCS below), class "dl";
#   {{FIG1BANDS}}, {{FIG1WHEELS}}, {{FIG2}}, {{FIG3}}  the drawn parts of the figures;
#   {{APPXC}}             Appendix C, the Lean statements, copied from their files character for character;
#   {{BUILT}}             the time of the build.
# Writes ..\object-granularity.html and ..\reviews\BUILD-object-granularity_work\build_log.txt.
# Run: python -I -B -X utf8 build.py
import html
import math
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
PARTS = os.path.join(DOC, "parts")
OUT = os.path.join(DOC, "object-granularity.html")
WORK = os.path.join(DOC, "reviews", "BUILD-object-granularity_work")
GH = r"SITES"
CLONE = {"lp": os.path.join(GH, "lean-proofs"),
         "pr": os.path.join(GH, "particle-reconstruction-lean-proofs"),
         "ix": os.path.join(GH, "A-Theory-of-Geometry-granularity-and-collapse")}
URL = {"lp": "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/%s",
       "pr": "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/%s/%s",
       "ix": "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse/blob/%s/%s"}
REF = {"lp": "gr-site-v2.26.0", "pr": "v1.2.0", "ix": "main"}

TITLE = ("Granularity: From the Geometry's Admissible Standing Waves, the Values a Wave May Hold in Whole Units of "
         "Planck's Action, the Options Left to the Collapse, and the Least Step in Space and in Time Between "
         "Successive Collapse Configurations")

MS = "minimum-scale/MinimumScale/"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
IWS = "internal-wave-speed/InternalWaveSpeed/WholeEnergy.lean"
GRP = "general-relativity/Proofs/"
GB4 = "docs/general-batch-4/codex_draft/GeneralBatch4.lean"
OPTC = "freeze_cores/Round3_OptCore.lean"
OPTS = "docs/object-granularity/derive/scripts_opt/DeriveOpt.lean"
TICKC = "freeze_cores/Round2_TickCore.lean"
TICKS = "docs/object-granularity/derive/scripts/DeriveTick.lean"
CHKT = "docs/object-granularity/reviews/check_derive_tick_scripts/CheckTick.lean"
SOC = "freeze_cores/Round3_StepObsCore.lean"
GRC = "freeze_cores/Round2_GrainCore.lean"
GTGC = "freeze_cores/Round2_GrainTheGrainCore.lean"
ISC = "freeze_cores/Round3_IspeedCore.lean"
ISS = "docs/object-granularity/derive/scripts_ispeed/DeriveIspeed.lean"

LEAN = {}
def put(clone, path, names):
    for n in names:
        LEAN[n] = (clone, path)
put("pr", MS + "Action.lean", ["least_sector", "action_difference", "trip_least", "trip_scale", "calibrated_packet"])
put("pr", MS + "Pairing.lean", ["pure_time", "ms26", "euclidean_step", "common_frequency"])
put("pr", MS + "Geometric.lean", ["literal_separation", "ruler_floor", "axis_separation"])
put("pr", CFO + "TripsWholeTurn.lean", ["wave_exists_iff_wholeTurn", "tripPhase_not_implied"])
put("pr", CFO + "Admission.lean", ["wholeTurn_iff", "sphere_period"])
put("pr", IWS, ["spin_whole", "ground_amplitude", "subunit_ground", "modal_minimum"])
put("pr", "Patterns/Finite/Algebra.lean", ["ordinary_action_counterexample"])
put("pr", "Patterns/Analysis/Electric.lean", ["third_phase_multipliers"])
put("lp", GRP + "General/Motion.lean", ["moving_observer_reads"])
put("lp", GRP + "General/Scale.lean", ["bridge_between_two_places"])
put("lp", GRP + "FieldEquations/SameClock.lean", ["same_clock_iff_fdr_integral_zero"])
put("lp", GRP + "General/PastZero2.lean", ["grain_sites"])
put("lp", GRP + "General/CausalBoundary.lean", ["registration_edge_of_every_observer"])
put("ix", GB4, ["granularity_two_form_period", "granularity_two_form_on_leaf", "every_line_has_a_chart",
                "lineChart_injective", "admitted_readings_differ_by_unit", "return_routes_test"])
put("ix", OPTC, ["admitted", "Options", "ofEvent", "Occupied", "Passes", "passes", "OnDice", "wholePlace", "regionOf",
                 "passShare", "partAt", "actionAt", "RegionActionOf", "region_filtered_odds", "region_odds_agree_iff",
                 "removed_yet_agree", "reading_translate", "admission_keeps_pass", "action_of_restriction",
                 "regionAction_of_option_regions", "option_regions_iff_volume_half"])
put("ix", OPTS, ["passes_iff_admitted", "passes_reindex", "packet_action_parts_differ"])
put("ix", TICKC, ["pure_time_band", "family_attains_band", "attains_only_band", "time_part_band"])
put("ix", TICKS, ["least_step_attained", "pure_time_top_strict"])
put("ix", CHKT, ["class_floor_zero", "class_tick_attained"])
put("ix", SOC, ["retime_pairing", "retime_time_floor", "units_change_step", "least_step_units", "boost_d_le",
                "boost_d_ge", "boost_pure_time", "boost_light_along", "doppler_factor", "carrier_doppler",
                "step_one_number_iff", "d_ge_sqrt_interval", "zero_interval_passing"])
put("ix", GRC, ["modes_unbounded_near_one_mode", "finite_modes_under_band_trips", "distinguishable_waves_finite"])
put("ix", GTGC, ["distinguishable_finite_action"])
put("ix", ISC, ["killing_bound", "internal_readInside", "one_direction_phase", "one_direction_pairing",
                "one_direction_least", "one_direction_attained", "pairing_norm_one_of_phases", "commensurate_return",
                "turn_return", "sphere_secant_gt"])
put("ix", ISS, ["internal_combined_floor"])

LS_LOCAL = "built in the minimum-scale Lean of the patterns root, local only; not in release v1.2.0"
NOT_PUBLIC = {}
for n in ["ms25_strict", "least_step_bound", "least_step_exists", "least_step", "Nearest", "route_not_least",
          "ms41_facts", "ms26_needs_inside"]:
    NOT_PUBLIC[n] = LS_LOCAL
for n in ["readInside_iff", "readInside_iff_real_clocks", "readInside_iff_rest_frequency", "beyond_two_values"]:
    NOT_PUBLIC[n] = "CB-INSIDE's forms, " + LS_LOCAL
for n in ["rejected_odds_zero", "positive_odds_iff", "surviving_odds_sum_one"]:
    NOT_PUBLIC[n] = "proved in DefinedOptions.lean of the collapse library, not yet public"
NOT_PUBLIC["filtered_odds"] = "proved in OddsJoin.lean of the collapse library, not yet public"
NOT_PUBLIC["projective_phase_lift"] = "the spin space document's card S4, a draft, conditional"

IXB = "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse/blob/main/"
OG = "docs/object-granularity/"
GRS = "https://chrisbergstrombeamish.github.io/general-relativity/"
REL = GRS + "Relativity/Textbook-Solution-Does-Not-Conserve-Energy/"
DOCS = {
    "SPEC": ("the specification of this document", IXB + OG + "SPEC.md"),
    "DERIVE-OPT": ("DERIVE-OPT", IXB + OG + "derive/DERIVE-OPT.md"),
    "CHECK-OPT": ("CHECK-DERIVE-OPT", IXB + OG + "reviews/CHECK-DERIVE-OPT.md"),
    "DERIVE-STEP-OBS": ("DERIVE-STEP-OBS", IXB + OG + "derive/DERIVE-STEP-OBS.md"),
    "CHECK-STEP-OBS": ("CHECK-DERIVE-STEP-OBS", IXB + OG + "reviews/CHECK-DERIVE-STEP-OBS.md"),
    "DERIVE-ISPEED": ("DERIVE-ISPEED", IXB + OG + "derive/DERIVE-ISPEED.md"),
    "CHECK-ISPEED": ("CHECK-DERIVE-ISPEED", IXB + OG + "reviews/CHECK-DERIVE-ISPEED.md"),
    "DERIVE-TICK": ("DERIVE-TICK", IXB + OG + "derive/DERIVE-TICK.md"),
    "CHECK-TICK": ("CHECK-DERIVE-TICK", IXB + OG + "reviews/CHECK-DERIVE-TICK.md"),
    "DERIVE-GRAIN": ("DERIVE-GRAIN-PREMISE", IXB + OG + "derive/DERIVE-GRAIN-PREMISE.md"),
    "CHECK-GRAIN": ("CHECK-DERIVE-GRAIN-PREMISE", IXB + OG + "reviews/CHECK-DERIVE-GRAIN-PREMISE.md"),
    "SPEC-grain": ("the specification of the grain", IXB + "docs/granularity-the-grain/SPEC.md"),
    "SPEC-cms": ("the specification of the minimum collapse step", IXB + "docs/collapse-minimum-step/SPEC.md"),
    "CHECK-GB4": ("CHECK-DRAFT-GENERAL-BATCH-4", IXB + "docs/general-batch-4/reviews/CHECK-DRAFT-GENERAL-BATCH-4.md"),
    "CORE-OPT": ("Round3_OptCore.lean", IXB + OPTC),
    "CORE-TICK": ("Round2_TickCore.lean", IXB + TICKC),
    "CORE-STEP-OBS": ("Round3_StepObsCore.lean", IXB + SOC),
    "CORE-GRAIN": ("Round2_GrainCore.lean", IXB + GRC),
    "CORE-ISPEED": ("Round3_IspeedCore.lean", IXB + ISC),
    "LEAN-OPT": ("DeriveOpt.lean", IXB + OPTS),
    "LEAN-ISPEED": ("DeriveIspeed.lean", IXB + ISS),
    "LEAN-TICK": ("DeriveTick.lean", IXB + TICKS),
    "INDEX": ("the index of the documents", "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse"),
    "G1": ("A Granularity Tensor for the Internal Spin Geometry", GRS + "Bridge/Granularity/Granularity.html"),
    "MCS": ("Minimum Collapse Step in an Accessible Region", GRS + "Bridge/Minimum-Collapse-Step/Minimum-Collapse-Step.html"),
    "AXIOMS-A32": ("A3.2", REL + "AXIOMS_GR_v0.4.html#A3-2"),
    "REQS": ("The Requirements of the Proofs", REL + "The_Requirements_of_the_Proofs.html"),
}

LOG = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


def git_show(clone, ref, path):
    r = subprocess.run(["git", "-C", CLONE[clone], "show", "%s:%s" % (ref, path)], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("git show failed: %s %s:%s %s" % (clone, ref, path, r.stderr.decode("utf-8", "replace")))
    return r.stdout.decode("utf-8").replace("\r", "")


_cache = {}


def file_text(clone, path):
    key = (clone, path)
    if key not in _cache:
        if REF[clone] == "main":
            with open(os.path.join(CLONE[clone], path.replace("/", os.sep)), encoding="utf-8") as fh:
                _cache[key] = fh.read().replace("\r", "")
        else:
            _cache[key] = git_show(clone, REF[clone], path)
    return _cache[key]


DECL = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
        r"(?:theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def decl_line(text, name):
    lines = text.split("\n")
    pat = re.compile(DECL % re.escape(name))
    hits = [k for k, ln in enumerate(lines, 1) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("declaration %s found %d times" % (name, len(hits)))
    return hits[0]


def lean_url(name):
    clone, path = LEAN[name]
    ln = decl_line(file_text(clone, path), name)
    return URL[clone] % (REF[clone], path) + "#L%d" % ln


def lean_link(name):
    if name not in LEAN:
        raise SystemExit("no file for the Lean name " + name)
    return '<a class="ll" href="%s"><code>%s</code></a>' % (html.escape(lean_url(name)), html.escape(name))


def not_public(name):
    if name not in NOT_PUBLIC:
        raise SystemExit("no status for the local Lean name " + name)
    return '<code class="lo" title="%s">%s</code>' % (html.escape(NOT_PUBLIC[name]), html.escape(name))


def doc_link(spec):
    key, _, text = spec.partition("|")
    if key not in DOCS:
        raise SystemExit("no document " + key)
    label, url = DOCS[key]
    return '<a class="dl" href="%s">%s</a>' % (html.escape(url), html.escape(text or label, quote=False))


def statement(text, name):
    """The statement of a declaration, from its keyword to the first ':=' at bracket depth 0 (for a def or a
    structure: to the end of its first paragraph)."""
    lines = text.split("\n")
    k = decl_line(text, name) - 1
    first = lines[k]
    if re.match(r"^(?:noncomputable\s+)?(?:def|abbrev|structure)\b", first):
        out = []
        for ln in lines[k:]:
            if not ln.strip():
                break
            out.append(ln)
        return "\n".join(out)
    buf = "\n".join(lines[k:k + 80])
    depth = 0
    for i, ch in enumerate(buf):
        if ch in "([{⟨":
            depth += 1
        elif ch in ")]}⟩":
            depth -= 1
        elif ch == ":" and buf[i:i + 2] == ":=" and depth == 0:
            return buf[:i].rstrip()
    raise SystemExit("no ':=' for " + name)


# --- figures -------------------------------------------------------------------------------------
def fig1_bands():
    out = []
    for deg in range(15, 166, 15):
        th = math.radians(deg)
        y = 150 - 104 * math.cos(th)
        rx = 104 * math.sin(th)
        ry = 26 * math.sin(th)
        op = 0.15 + 0.85 * math.sin(th)
        out.append('<ellipse class="c-acc" cx="160" cy="%.2f" rx="%.2f" ry="%.2f" style="opacity:%.2f;stroke-width:%.2f"/>'
                   % (y, rx, ry, op, 0.6 + 2.2 * math.sin(th)))
    return "\n".join(out)


def fig1_wheels():
    out = []
    labels = {1: "s/2", 2: "s", 3: "3s/2", 4: "2s", 5: "5s/2", 6: "3s"}
    for half in range(1, 7):
        q = half / 2.0
        x = 330 + 120 * q
        whole = half % 2 == 0
        ang = 2 * math.pi * q
        ex, ey = x + 20 * math.cos(ang), 150 - 20 * math.sin(ang)
        out.append('<circle class="%s" cx="%.1f" cy="150" r="24"/>' % ("box-a" if whole else "face-x", x))
        out.append('<line class="%s" x1="%.1f" y1="150" x2="%.2f" y2="%.2f"/>' % ("c-fix" if whole else "c-min", x, ex, ey))
        out.append('<circle class="%s" cx="%.2f" cy="%.2f" r="3.5"/>' % ("f-fix" if whole else "f-min", ex, ey))
        out.append('<line class="ax" x1="%.1f" y1="225" x2="%.1f" y2="235"/>' % (x, x))
        out.append('<text class="t-l" x="%.1f" y="252" text-anchor="middle">%s</text>' % (x, labels[half]))
    return "\n".join(out)


def fig2():
    names = ["M³", "M¹", "K<tspan baseline-shift=\"sub\" font-size=\"10\">Q</tspan>",
             "K<tspan baseline-shift=\"sub\" font-size=\"10\">S</tspan>",
             "K<tspan baseline-shift=\"sub\" font-size=\"10\">C</tspan>",
             "K<tspan baseline-shift=\"sub\" font-size=\"10\">F</tspan>",
             "K<tspan baseline-shift=\"sub\" font-size=\"10\">I</tspan>",
             "K<tspan baseline-shift=\"sub\" font-size=\"10\">G</tspan>",
             "K<tspan baseline-shift=\"sub\" font-size=\"10\">E</tspan>"]
    xs = [70 + 78 * i for i in range(9)]
    out = []
    for x, nm in zip(xs, names):
        out.append('<text class="t-h" x="%d" y="318" text-anchor="middle">%s</text>' % (x, nm))
        out.append('<line class="ax" x1="%d" y1="60" x2="%d" y2="296" stroke-dasharray="2 4"/>' % (x, x))
    # M3: the step; M1: the tick
    for x, word, sym in ((xs[0], "step", "ℓ"), (xs[1], "tick", "τ")):
        out.append('<line class="c-acc" x1="%d" y1="230" x2="%d" y2="150"/>' % (x - 12, x - 12))
        out.append('<line class="arr" x1="%d" y1="230" x2="%d" y2="230"/>' % (x - 20, x - 4))
        out.append('<line class="arr" x1="%d" y1="150" x2="%d" y2="150"/>' % (x - 20, x - 4))
        out.append('<text class="t-s" x="%d" y="194">&gt; %s</text>' % (x - 2, sym))
        out.append('<text class="t-s" x="%d" y="140" text-anchor="middle">%s</text>' % (x, word))
    # K_Q: signed rungs, the zero sector open
    xq = xs[2]
    for m, y in ((2, 90), (1, 130), (-1, 210), (-2, 250)):
        out.append('<line class="rung" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (xq - 22, y, xq + 22, y))
        out.append('<text class="t-s" x="%d" y="%d" text-anchor="end">%s</text>' % (xq - 26, y + 4, {2: "+2s", 1: "+s", -1: "−s", -2: "−2s"}[m]))
    out.append('<line class="rung-o" x1="%d" y1="170" x2="%d" y2="170"/>' % (xq - 22, xq + 22))
    out.append('<text class="t-s" x="%d" y="174" text-anchor="end">0, open</text>' % (xq - 26))
    # K_S: rungs at s, 2s, 3s, 4s
    xs_ = xs[3]
    for n, y in ((1, 250), (2, 210), (3, 170), (4, 130)):
        out.append('<line class="rung" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (xs_ - 22, y, xs_ + 22, y))
        out.append('<text class="t-s" x="%d" y="%d">%s</text>' % (xs_ + 26, y + 4, {1: "s", 2: "2s", 3: "3s", 4: "4s"}[n]))
    out.append('<line class="ax" x1="%d" y1="290" x2="%d" y2="290"/>' % (xs_ - 22, xs_ + 22))
    out.append('<text class="t-s" x="%d" y="294">0</text>' % (xs_ + 26))
    # the five spaces without an admission
    x0, x1 = xs[4] - 32, xs[8] + 32
    out.append('<rect class="box-o" x="%d" y="70" width="%d" height="220" rx="6"/>' % (x0, x1 - x0))
    cx = (x0 + x1) // 2
    out.append('<text class="t-l" x="%d" y="166" text-anchor="middle">wave domain defined;</text>' % cx)
    out.append('<text class="t-l" x="%d" y="186" text-anchor="middle">admission not yet derived (card c6)</text>' % cx)
    out.append('<text class="t-s" x="%d" y="40">whole values, in units of s = ħ, on each term of the Geometry</text>' % xs[0])
    return "\n".join(out)


F3_HIST = [(170, 290), (188, 260), (218, 244), (206, 208), (232, 188), (238, 146), (210, 128), (232, 104)]
F3_L = 38


def diamond(x, y, l):
    return "M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (x - l, y, x, y - l, x + l, y, x, y + l)


def fig3():
    out = []
    # check: every step longer than the floor in the metric |dx| + |dy|
    for (a, b), (c, d) in zip(F3_HIST, F3_HIST[1:]):
        if abs(c - a) + abs(d - b) <= F3_L:
            raise SystemExit("figure 3: a step inside the floor")
    out.append('<line class="ax" x1="60" y1="300" x2="460" y2="300"/>')
    out.append('<line class="ax" x1="60" y1="300" x2="60" y2="40"/>')
    out.append('<text class="t-l" x="300" y="324">x (one distance coordinate)</text>')
    out.append('<text class="t-l" x="66" y="48">C·t</text>')
    for i, (x, y) in enumerate(F3_HIST):
        vis = "" if i == 3 else ' style="visibility:hidden"'
        out.append('<path class="f3dia" data-k="%d" d="%s"%s/>' % (i, diamond(x, y, F3_L), vis))
    for i, ((a, b), (c, d)) in enumerate(zip(F3_HIST, F3_HIST[1:])):
        out.append('<line class="f3arr" data-k="%d" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (i, a, b, c, d))
    for i, (x, y) in enumerate(F3_HIST):
        out.append('<circle class="f3pt" data-k="%d" cx="%d" cy="%d" r="4.5"/>' % (i, x, y))
    out.append('<text class="t-s" x="290" y="250">the region ‖Δx‖ + C|Δt| ≤ ℓ around</text>')
    out.append('<text class="t-s" x="290" y="266">a configuration holds no successor</text>')
    # right panel: each observer's own floor
    out.append('<line class="ax" x1="490" y1="40" x2="490" y2="310" stroke-dasharray="2 4"/>')
    # the right panel's marks have their own classes, so the script of Figure 3 does not touch them
    out.append('<path class="f3dia-o" d="%s"/>' % diamond(580, 170, 28))
    out.append('<path class="f3dia-o" d="%s"/>' % diamond(700, 170, 46))
    out.append('<circle class="f3pt-o" cx="580" cy="170" r="3.5"/><circle class="f3pt-o" cx="700" cy="170" r="3.5"/>')
    out.append('<text class="t-h" x="580" y="232" text-anchor="middle">O</text>')
    out.append('<text class="t-s" x="580" y="250" text-anchor="middle">ℓ<tspan baseline-shift="sub" font-size="9">O</tspan>: O\'s own floor</text>')
    out.append('<text class="t-h" x="700" y="240" text-anchor="middle">P</text>')
    out.append('<text class="t-s" x="700" y="258" text-anchor="middle">ℓ<tspan baseline-shift="sub" font-size="9">P</tspan>: P\'s own floor</text>')
    out.append('<line class="arr" x1="600" y1="110" x2="672" y2="110"/>')
    out.append('<path class="arrh" d="M680,110 L670,105 L670,115 Z"/>')
    out.append('<text class="t-s" x="640" y="96" text-anchor="middle">read through ∫ f · dr and γ</text>')
    out.append('<text class="t-s" x="500" y="300">no floor is common to every observer</text>')
    return "\n".join(out)


# --- Appendix C -------------------------------------------------------------------------------------
APPXC = [
    ("C.2 Whole values (3.2)", ["wave_exists_iff_wholeTurn", "wholeTurn_iff", "least_sector", "action_difference",
                                "admitted_readings_differ_by_unit"]),
    ("C.3 The tensor (3.3)", ["granularity_two_form_on_leaf", "granularity_two_form_period"]),
    ("C.4 The options and the filter (3.4)", ["admitted", "passes", "region_filtered_odds", "region_odds_agree_iff",
                                              "admission_keeps_pass", "action_of_restriction",
                                              "option_regions_iff_volume_half"]),
    ("C.5 The least step and the least tick (3.5)", ["pure_time", "pure_time_band", "family_attains_band",
                                                     "attains_only_band", "time_part_band", "least_step_attained",
                                                     "step_one_number_iff", "zero_interval_passing"]),
    ("C.8 The grain on each internal space (3.8)", ["killing_bound", "internal_readInside", "one_direction_least",
                                                    "commensurate_return", "turn_return", "sphere_secant_gt"]),
]
WHERE = {"lp": "public, release gr-site-v2.26.0", "pr": "public, release v1.2.0"}


def where_note(name):
    clone, path = LEAN[name]
    if clone in WHERE:
        return WHERE[clone]
    if path.startswith("freeze_cores/"):
        return "frozen statement, in the freeze file of the index repository (its proof there is a placeholder)"
    return "a working copy in the index repository (scratch Lean that compiles on the three standard axioms only)"


def appxc():
    out = []
    for head, names in APPXC:
        out.append("<h3>%s</h3>" % html.escape(head))
        for name in names:
            clone, path = LEAN[name]
            st = statement(file_text(clone, path), name)
            out.append('<div class="card" id="c-%s"><h3>%s</h3><p class="note">%s</p><pre class="src"><code>%s</code></pre></div>'
                       % (html.escape(name), lean_link(name), where_note(name), html.escape(st)))
    return "\n".join(out)


def main():
    os.makedirs(WORK, exist_ok=True)
    names = sorted(n for n in os.listdir(PARTS) if n.endswith(".html"))
    page = "".join(open(os.path.join(PARTS, n), encoding="utf-8").read() for n in names)
    say("parts:", ", ".join(names))
    page = page.replace("{{TITLE}}", html.escape(TITLE, quote=False))
    page = page.replace("{{FIG1BANDS}}", fig1_bands()).replace("{{FIG1WHEELS}}", fig1_wheels())
    page = page.replace("{{FIG2}}", fig2()).replace("{{FIG3}}", fig3())
    page = page.replace("{{APPXC}}", appxc())
    lt = time.localtime()
    page = page.replace("{{BUILT}}", time.strftime("%d %B %Y, %H:%M", lt) + " PST")
    used_l = sorted(set(re.findall(r"\{\{L:([^}]+)\}\}", page)))
    used_n = sorted(set(re.findall(r"\{\{N:([^}]+)\}\}", page)))
    page = re.sub(r"\{\{L:([^}]+)\}\}", lambda m: lean_link(m.group(1)), page)
    page = re.sub(r"\{\{N:([^}]+)\}\}", lambda m: not_public(m.group(1)), page)
    page = re.sub(r"\{\{D:([^}]+)\}\}", lambda m: doc_link(m.group(1)), page)
    if "{{" in page:
        raise SystemExit("a placeholder is left: " + page[page.index("{{"):page.index("{{") + 40])
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    say("Lean links:", len(used_l), "names;", "local names:", len(used_n))
    for n in used_l:
        say("  L", n, lean_url(n))
    for n in used_n:
        say("  N", n, NOT_PUBLIC[n])
    say("written:", OUT, len(page.encode("utf-8")), "bytes")
    with open(os.path.join(WORK, "build_log.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
