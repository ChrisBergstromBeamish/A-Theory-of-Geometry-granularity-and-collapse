# build.py: builds the page of `collapse-minimum-step`, "The minimum collapse step in an accessible region",
# from ..\parts\ (BUILD wave 4: a rebuild in the new form).
# Adapted from docs\object-granularity\tools\build.py (itself from GR-Dec 3\doc3\tools\build.py by way of
# docs\wf-born-rule\tools\build.py): the same steps (join the parts, fill the placeholders, write the Lean links and
# the appendix of Lean statements), with the names and the figures of this document. Read only, except for the page
# and ..\reviews\BUILD-collapse-minimum-step_work\.
#
# Placeholders in the parts:
#   {{TITLE}}             the title (TITLE below), in <title> and in the h1;
#   {{L:name}}            a link to a Lean declaration in a public file (at its release tag) or in a working copy of
#                         the index repository (its clone at main): <a class="ll" href="URL#Ln"><code>name</code></a>;
#                         the line is read from the file, so the link opens the declaration;
#   {{N:name}}            a Lean name proved or built in a file that is not public: <code class="lo">name</code>;
#   {{D:key}}, {{D:key|text}}  a link to a document (DOCS below), class "dl";
#   {{FIG1}} to {{FIG4}}  the drawn parts of the figures (each checked against the statement it pictures);
#   {{APPXC}}             Appendix C, the Lean statements, copied from their files character for character;
#   {{BUILT}}             the time of the build.
# Writes ..\collapse-minimum-step.html and ..\reviews\BUILD-collapse-minimum-step_work\build_log.txt.
# Run: python -I -B -X utf8 build.py
import html
import math
import os
import re
import subprocess
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
PARTS = os.path.join(DOC, "parts")
OUT = os.path.join(DOC, "collapse-minimum-step.html")
WORK = os.path.join(DOC, "reviews", "BUILD-collapse-minimum-step_work")
GH = r"SITES"
CLONE = {"lp": os.path.join(GH, "lean-proofs"),
         "pr": os.path.join(GH, "particle-reconstruction-lean-proofs"),
         "ix": os.path.join(GH, "A-Theory-of-Geometry-granularity-and-collapse")}
URL = {"lp": "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/%s",
       "pr": "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/%s/%s",
       "ix": "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse/blob/%s/%s"}
REF = {"lp": "gr-site-v2.26.0", "pr": "v1.2.0", "ix": "main"}

# The SPEC's F.1 working title, unchanged (the title is the author's to change).
TITLE = ("The Minimum Collapse Step in an Accessible Region: On Each Observer's Own Clock and Rulers, Every Step "
         "Between Successive Collapse Configurations of Its Class Is Strictly Longer Than (1 − η_max)ħC/E_cap; "
         "Every Other Observer Reads It Through the Integral of f · dr and γ; and No Least Step Is Common to Every "
         "Observer")

MS = "minimum-scale/MinimumScale/"
GRP = "general-relativity/Proofs/"
SOC = "freeze_cores/Round3_StepObsCore.lean"
SMC = "freeze_cores/Round3_ShareMCore.lean"
GCC = "freeze_cores/Round3_GCCore.lean"
GTGC = "freeze_cores/Round2_GrainTheGrainCore.lean"
TICKC = "freeze_cores/Round2_TickCore.lean"
GCS = "docs/collapse-minimum-step/derive/scripts_gc/DeriveGC.lean"
SMS = "docs/collapse-minimum-step/derive/scripts_share_m/ShareM.lean"
SOS = "docs/object-granularity/derive/scripts_step_obs/StepObs.lean"
CHKT = "docs/object-granularity/reviews/check_derive_tick_scripts/CheckTick.lean"
CHKG = "docs/object-granularity/reviews/check_derive_grain_premise_scripts/CheckGrain.lean"

LEAN = {}


def put(clone, path, names):
    for n in names:
        LEAN[n] = (clone, path)


put("pr", MS + "Pairing.lean", ["weighted_frequency", "canonical_pairing", "counting_pairing", "chord_bound",
                                "phase_estimate", "spatial_phase", "admission_gap", "packet_step", "action_floor",
                                "uniform_floor", "ms26", "common_frequency", "euclidean_step", "pure_time"])
put("pr", MS + "Bridge.lean", ["observer_class"])
put("pr", MS + "Geometric.lean", ["literal_separation", "ruler_floor", "axis_separation"])
put("pr", MS + "Action.lean", ["calibrated_packet"])
put("lp", GRP + "General/Motion.lean", ["moving_observer_reads"])
put("lp", GRP + "General/Scale.lean", ["bridge_between_two_places"])
put("lp", GRP + "General/Clock.lean", ["clockStep_from_conservation"])
put("lp", GRP + "FieldEquations/SameClock.lean", ["same_clock_iff_fdr_integral_zero"])
put("lp", GRP + "General/Circumstances.lean", ["fixed_amount_conserved_iff_fdr_zero", "conservedAmong_fixed_iff"])
put("lp", GRP + "General/CausalBoundary.lean", ["own_length_surface_of_every_observer"])
put("lp", GRP + "SR/FromConservation.lean", ["planck_fixes_scale", "scale_closed_by_unmarked"])
put("ix", SOC, ["retime_pairing", "retime_readInside", "retime_floor", "retime_time_floor", "units_change_step",
                "least_step_units", "boost_interval", "boost_inverse", "boost_d_le", "boost_d_ge", "boost_pure_time",
                "boost_light_along", "doppler_factor", "boost_phase", "read_step_motion", "pairing_boost",
                "boostStep_back", "least_step_motion", "carrier_doppler", "step_one_number_iff",
                "d_ge_sqrt_interval", "boost_to_pure_time", "boost_to_pure_space", "parallel_pairing_shift",
                "zero_interval_passing"])
put("ix", SMC, ["share_split_identity", "share_one_motion_iff", "reader_freq_pos", "every_reader_nonneg_iff_inside",
                "share_every_motion_iff", "db_preserved", "share_quotient_form", "boundary_group_db",
                "whole_kept_per_read_velocity"])
put("ix", GCC, ["route_hypotheses_not_nearest", "nearest_consistent", "not_nearest_iff", "nearest_forced_iff",
                "two_lengths_of_interior", "two_lengths_of_unbounded", "two_lengths_of_flat", "translate_pairing",
                "between_of_cos", "between_iff_of_cos", "between_not_nearest"])
# Round 3 did not freeze these (CHECK-FREEZE-ROUND3-A: G2 or G7); they are linked in their scratch files, never in
# the freeze file, so that no link presents them as frozen.
put("ix", "docs/space-charge/freeze/SpaceChargeMath.lean", ["eq_of_isPreconnected_of_mem_zmultiples"])
put("ix", GTGC, ["packet_scaling"])
put("ix", TICKC, ["pure_time_band", "family_attains_band", "attains_only_band", "time_part_band"])
put("ix", GCS, ["space_floor_needs_inside", "space_floor_needs_inside_class", "space_part_needs_inside",
                "no_floor_without_cap", "no_floor_without_cap_class", "short_step_energy", "bounded_form_no_floor",
                "form_floor_iff", "form_top_floor", "form_cap_iff", "form_energy_bound", "converse_16_fails",
                "disjoint_modes_pairing", "disjoint_modes_overlap_one", "finite_link", "ms26_needs_inside_instance",
                "route_not_least_instance", "independence_models_instance", "w_A8_needed", "w_route"])
put("ix", SMS, ["whole_action_two_readers", "least_step_motion_on_db", "db_iff_rest_momentum_zero",
                "shares_of_actions", "whole_action_same", "whole_action_same_ball"])
put("ix", SOS, ["own_step_every_observer", "own_time_every_observer", "complex_clock_products",
                "durations_one_number_iff", "exists_unit_across", "least_under_comparison"])
put("ix", CHKT, ["class_floor_strict", "pure_time_five_fourths", "class_floor_zero"])
put("ix", CHKG, ["no_space_floor_without_inside", "no_class_floor_without_action_floor"])

LS_LOCAL = "built in the minimum-scale Lean of the patterns root, local only; not in release v1.2.0"
NOT_PUBLIC = {}
for n in ["ms25_strict", "least_step_bound", "least_step_exists", "least_step", "Nearest"]:
    NOT_PUBLIC[n] = LS_LOCAL
for n in ["readInside_iff", "readInside_of_real_clocks", "readInside_iff_real_clocks", "readInside_iff_rest_frequency",
          "beyond_two_values"]:
    NOT_PUBLIC[n] = "CB-INSIDE's forms, " + LS_LOCAL
for n in ["ms26_needs_inside", "route_not_least", "ms41_facts"]:
    NOT_PUBLIC[n] = "SPECIFIC (one packet or one mode pattern); " + LS_LOCAL + "; retired as a carrier here"

IXB = "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse/blob/main/"
CMS = "docs/collapse-minimum-step/"
OG = "docs/object-granularity/"
GRS = "https://chrisbergstrombeamish.github.io/general-relativity/"
REL = GRS + "Relativity/Textbook-Solution-Does-Not-Conserve-Energy/"
DOCS = {
    "SPEC": ("the specification of this document", IXB + CMS + "SPEC.md"),
    "DERIVE-GC": ("DERIVE-GC", IXB + CMS + "derive/DERIVE-GC.md"),
    "CHECK-GC": ("CHECK-DERIVE-GC", IXB + CMS + "reviews/CHECK-DERIVE-GC.md"),
    "DERIVE-SHARE-M": ("DERIVE-SHARE-M", IXB + CMS + "derive/DERIVE-SHARE-M.md"),
    "CHECK-SHARE-M": ("CHECK-DERIVE-SHARE-M", IXB + CMS + "reviews/CHECK-DERIVE-SHARE-M.md"),
    "DERIVE-STEP-OBS": ("DERIVE-STEP-OBS", IXB + OG + "derive/DERIVE-STEP-OBS.md"),
    "CHECK-STEP-OBS": ("CHECK-DERIVE-STEP-OBS", IXB + OG + "reviews/CHECK-DERIVE-STEP-OBS.md"),
    "DERIVE-TICK": ("DERIVE-TICK", IXB + OG + "derive/DERIVE-TICK.md"),
    "CHECK-TICK": ("CHECK-DERIVE-TICK", IXB + OG + "reviews/CHECK-DERIVE-TICK.md"),
    "DERIVE-GRAIN": ("DERIVE-GRAIN-PREMISE", IXB + OG + "derive/DERIVE-GRAIN-PREMISE.md"),
    "SPEC-og": ("the specification of the complete Granularity", IXB + OG + "SPEC.md"),
    "PAGE-og": ("the complete Granularity", IXB + OG + "object-granularity.html"),
    "PAGE-grain": ("the grain", IXB + "docs/granularity-the-grain/granularity-the-grain.html"),
    "PAGE-collapse": ("the complete Collapse", IXB + "docs/object-collapse/object-collapse.html"),
    "CORE-STEP-OBS": ("Round3_StepObsCore.lean", IXB + SOC),
    "CORE-SHARE-M": ("Round3_ShareMCore.lean", IXB + SMC),
    "CORE-GC": ("Round3_GCCore.lean", IXB + GCC),
    "LEAN-GC": ("DeriveGC.lean", IXB + GCS),
    "LEAN-SHARE-M": ("ShareM.lean", IXB + SMS),
    "LEAN-STEP-OBS": ("StepObs.lean", IXB + SOS),
    "INDEX": ("the index of the documents", "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse"),
    "MCS": ("Minimum Collapse Step in an Accessible Region, version 1.0",
            GRS + "Bridge/Minimum-Collapse-Step/Minimum-Collapse-Step.html"),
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


# --- figures ---------------------------------------------------------------------------------------
# Figure 1: one observer O's step plane (the step's length on O's rulers against C times its time on O's clock).
F1_O = (80, 310)
F1_L = 150.0                     # the floor ℓ_O, in pixels
F1_STEPS = [(190, 0), (215, 40), (130, 95), (60, 160), (300, 120), (430, 60), (250, 205), (330, 232), (520, 150)]
F1_PURE = [200, 246]             # pure-time passing steps (C|t| in pixels)


def fig1():
    ox, oy = F1_O
    L = F1_L
    for dx, dy in F1_STEPS:
        if not dx + dy > L:
            raise SystemExit("figure 1: a passing step at or below the floor")
    for dy in F1_PURE:
        if not dy >= 1.25 * L:
            raise SystemExit("figure 1: a pure-time step below (5/4) of the floor")
    r2 = L / math.sqrt(2)
    out = []
    out.append('<path class="tri" d="M%d,%d L%.1f,%d L%d,%.1f Z"/>' % (ox, oy, ox + L, oy, ox, oy - L))
    out.append('<line class="c-acc" x1="%.1f" y1="%d" x2="%d" y2="%.1f"/>' % (ox + L, oy, ox, oy - L))
    out.append('<path class="c-mut" d="M%.2f,%d A%.2f,%.2f 0 0 0 %d,%.2f"/>' % (ox + r2, oy, r2, r2, ox, oy - r2))
    out.append('<line class="ax" x1="%d" y1="%d" x2="720" y2="%d"/>' % (ox, oy, oy))
    out.append('<line class="ax" x1="%d" y1="%d" x2="%d" y2="28"/>' % (ox, oy, ox))
    out.append('<text class="t-l" x="470" y="336">‖x‖, the step on O\'s own rulers</text>')
    out.append('<text class="t-l" x="%d" y="22">C|t|, on O\'s own clock</text>' % (ox - 40))
    # the floor line and its labels
    out.append('<text class="t-s" x="%.1f" y="%d">ℓ<tspan baseline-shift="sub" font-size="9">O</tspan></text>' % (ox + L - 4, oy + 16))
    out.append('<text class="t-s" x="%d" y="%.1f" text-anchor="end">C·τ<tspan baseline-shift="sub" font-size="9">O</tspan></text>' % (ox - 6, oy - L + 4))
    out.append('<line class="ax" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (ox - 4, oy - L, ox + 4, oy - L))
    y54 = oy - 1.25 * L
    out.append('<line class="c-fix" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (ox - 8, y54, ox + 8, y54))
    out.append('<text class="t-s" x="%d" y="%.1f" text-anchor="end">(5/4)·C·τ<tspan baseline-shift="sub" font-size="9">O</tspan></text>' % (ox - 10, y54 + 4))
    out.append('<text class="t-s" x="%d" y="%d">d ≤ ℓ<tspan baseline-shift="sub" font-size="9">O</tspan>:</text>' % (ox + 10, oy - 34))
    out.append('<text class="t-s" x="%d" y="%d">no step of the class</text>' % (ox + 10, oy - 20))
    out.append('<text class="t-s" x="%.1f" y="%.1f">d₂ = ℓ<tspan baseline-shift="sub" font-size="9">O</tspan>/√2</text>' % (ox + r2 * 0.72 + 6, oy - r2 * 0.72 - 50))
    for dx, dy in F1_STEPS:
        out.append('<circle class="f-acc" cx="%.1f" cy="%.1f" r="5"/>' % (ox + dx, oy - dy))
    for dy in F1_PURE:
        out.append('<circle class="f-fix" cx="%d" cy="%.1f" r="5.5"/>' % (ox, oy - dy))
    out.append('<text class="t-s" x="%d" y="%d">pure-time steps: at least (5/4)·τ<tspan baseline-shift="sub" font-size="9">O</tspan>,</text>' % (ox + 14, oy - 236))
    out.append('<text class="t-s" x="%d" y="%d">with no premise on the wave vectors</text>' % (ox + 14, oy - 222))
    out.append('<text class="t-s" x="430" y="120">every step between successive collapse</text>')
    out.append('<text class="t-s" x="430" y="136">configurations of O\'s class lies</text>')
    out.append('<text class="t-s" x="430" y="152">strictly beyond the line d = ℓ<tspan baseline-shift="sub" font-size="9">O</tspan></text>')
    return "\n".join(out)


# Figure 2: observers in relative motion at the step's place, reading a pure-time step and a step of light along
# the motion. The frame drawn here is the reading at rapidity F2_PHI0; the script moves the rapidity.
F2_O = (230, 320)
F2_U0 = 80.0
F2_A = 70.0
F2_PHI0 = 0.55
F2_PHIMAX = 0.9
F2_G = (600.0, 130.0)            # the gauge's centre (ratio 1) and its half width (at ratio exp(F2_PHIMAX))


def f2_points(phi):
    ox, oy = F2_O
    tx, ty = ox - F2_U0 * math.sinh(phi), oy - F2_U0 * math.cosh(phi)
    lx = ly = F2_A * math.exp(-phi)
    return (tx, ty), (ox + lx, oy - ly)


def f2_x(logratio):
    c, w = F2_G
    return c + w * logratio / F2_PHIMAX


def fig2():
    ox, oy = F2_O
    out = []
    # check: the boost keeps the interval of both readings (to rounding of the drawing), and d' = k d, d' = d/k
    for phi in (-0.8, -0.3, 0.0, 0.4, 0.9):
        (tx, ty), (lx, ly) = f2_points(phi)
        s_t = (oy - ty) ** 2 - (tx - ox) ** 2
        if abs(s_t - F2_U0 ** 2) > 1e-6:
            raise SystemExit("figure 2: the pure-time reading leaves its interval curve")
        d_t = abs(tx - ox) + (oy - ty)
        if abs(d_t - math.exp(abs(phi)) * F2_U0) > 1e-6:
            raise SystemExit("figure 2: the pure-time reading is not k times d")
        d_l = (lx - ox) + (oy - ly)
        if abs(d_l - 2 * F2_A * math.exp(-phi)) > 1e-6:
            raise SystemExit("figure 2: the light reading is not exp(-phi) times d")
    out.append('<line class="ax" x1="40" y1="%d" x2="430" y2="%d"/>' % (oy, oy))
    out.append('<line class="ax" x1="%d" y1="%d" x2="%d" y2="20"/>' % (ox, oy, ox))
    out.append('<text class="t-l" x="300" y="342">x along the motion</text>')
    out.append('<text class="t-l" x="%d" y="16">C·t</text>' % (ox + 6))
    pts = []
    for i in range(-60, 61):
        x = 1.15 * F2_U0 * i / 60.0
        pts.append("%.2f,%.2f" % (ox + x, oy - math.sqrt(F2_U0 ** 2 + x ** 2)))
    out.append('<polyline class="c-mut" points="%s"/>' % " ".join(pts))
    out.append('<line class="c-mut" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (ox, oy, ox + 200, oy - 200))
    out.append('<text class="t-s" x="%d" y="%d">the interval curve of the</text>' % (ox - 205, oy - 158))
    out.append('<text class="t-s" x="%d" y="%d">pure-time step (s² fixed)</text>' % (ox - 205, oy - 144))
    out.append('<text class="t-s" x="%d" y="%d">steps of light along</text>' % (ox + 92, oy - 226))
    out.append('<text class="t-s" x="%d" y="%d">the motion (s² = 0)</text>' % (ox + 92, oy - 212))
    (tx0, ty0), (lx0, ly0) = f2_points(0.0)
    out.append('<circle class="ghost" cx="%.2f" cy="%.2f" r="6"/>' % (tx0, ty0))
    out.append('<circle class="ghost" cx="%.2f" cy="%.2f" r="6"/>' % (lx0, ly0))
    (tx, ty), (lx, ly) = f2_points(F2_PHI0)
    out.append('<circle id="f2-T" class="f-fix" cx="%.2f" cy="%.2f" r="6"/>' % (tx, ty))
    out.append('<circle id="f2-L" class="f-acc" cx="%.2f" cy="%.2f" r="6"/>' % (lx, ly))
    out.append('<text class="t-s" x="%.1f" y="338">hollow: the platform\'s readings; filled: a reader in motion</text>' % (F2_G[0] - F2_G[1] - 10))
    # the gauges, on a scale of the ratio d'/d (logarithmic)
    c, w = F2_G
    for row, (y, name, val, cls) in enumerate(((140, "pure-time step", F2_PHI0, "f-fix"),
                                               (250, "light along the motion", -F2_PHI0, "f-acc"))):
        key = "T" if row == 0 else "L"
        out.append('<line class="ax" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (c - w - 10, y, c + w + 10, y))
        out.append('<line class="ax" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (c, y - 8, c, y + 8))
        out.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">d</text>' % (c, y + 24))
        k = abs(F2_PHI0)
        out.append('<rect id="f2-b%s" class="band" x="%.2f" y="%d" width="%.2f" height="14"/>' % (key, f2_x(-k), y - 7, f2_x(k) - f2_x(-k)))
        out.append('<text id="f2-lo%s" class="t-s" x="%.2f" y="%d" text-anchor="middle">d/k</text>' % (key, f2_x(-k), y - 14))
        out.append('<text id="f2-hi%s" class="t-s" x="%.2f" y="%d" text-anchor="middle">k·d</text>' % (key, f2_x(k), y - 14))
        out.append('<circle id="f2-m%s" class="%s" cx="%.2f" cy="%d" r="6.5"/>' % (key, cls, f2_x(val), y))
        out.append('<text class="t-l" x="%.1f" y="%d">%s</text>' % (c - w - 10, y - 34, name))
    out.append('<text class="t-s" x="%.1f" y="300">the reading d′ lies between d/k and k·d,</text>' % (c - w - 10))
    out.append('<text class="t-s" x="%.1f" y="316">k = γ(1 + |β|); both ends are reached</text>' % (c - w - 10))
    return "\n".join(out)


F2_JS = ("var O=[%d,%d],U0=%r,A=%r,PHIMAX=%r,GC=%r,GW=%r;"
         % (F2_O[0], F2_O[1], F2_U0, F2_A, F2_PHIMAX, F2_G[0], F2_G[1]))


# Figure 3: observers on platforms at different places, and the carrier of P's make at O's place.
def fig3():
    out = []
    out.append('<rect class="box-a" x="30" y="60" width="160" height="70" rx="6"/>')
    out.append('<text class="t-h" x="110" y="90" text-anchor="middle">O on its platform</text>')
    out.append('<text class="t-s" x="110" y="110" text-anchor="middle">clock rate f<tspan baseline-shift="sub" font-size="9">O</tspan>; its own floor ℓ<tspan baseline-shift="sub" font-size="9">O</tspan></text>')
    out.append('<rect class="box-a" x="30" y="200" width="160" height="70" rx="6"/>')
    out.append('<text class="t-h" x="110" y="230" text-anchor="middle">P on its platform</text>')
    out.append('<text class="t-s" x="110" y="250" text-anchor="middle">clock rate f<tspan baseline-shift="sub" font-size="9">P</tspan></text>')
    out.append('<path class="c-acc" d="M110,200 C150,170 70,160 110,130"/>')
    out.append('<text class="t-s" x="128" y="170">W = ∫ f · dr</text>')
    out.append('<text class="t-h" x="240" y="56">A3.2\'s account</text>')
    rows = ["lengths: on O's rods, no factor", "time part: Γ times, Γ = exp(−W/C²)",
            "comparison speed C/Γ: d, s² and every", "floor (1 − η)QC/E the same numbers",
            "with C held: d between min(1, Γ)·d", "and max(1, Γ)·d; Γ = 1 exactly when W = 0"]
    for i, t in enumerate(rows):
        out.append('<text class="t-s" x="240" y="%d">%s</text>' % (80 + 18 * i, html.escape(t, quote=False)))
    out.append('<text class="t-h" x="510" y="56">P\'s own rods and clock at O</text>')
    sub_w = '<tspan baseline-shift="sub" font-size="9">W</tspan>'
    rows2 = ["(the carrier of P's make)", "the interval s²: the same number",
             "d within k" + sub_w + " either way, both ends reached:",
             "k" + sub_w + " = exp(|W|/C²) + √(exp(2|W|/C²) − 1)",
             "time part of a step at rest on O's platform:", "Γ times where W(P → O) ≤ 0,",
             "exp(|W|/C²) times where W(P → O) &gt; 0"]
    for i, t in enumerate(rows2):
        out.append('<text class="t-s" x="510" y="%d">%s</text>' % (80 + 18 * i, t))
    out.append('<line class="arr" x1="196" y1="95" x2="232" y2="95"/>')
    out.append('<path class="arrh" d="M238,95 L228,90 L228,100 Z"/>')
    out.append('<text class="t-s" x="240" y="230">any observers: a chain of these links and of motion at a place;</text>')
    out.append('<text class="t-s" x="240" y="248">d within K, the product of the links\' factors; the interval the same;</text>')
    out.append('<text class="t-s" x="240" y="266">a duration at rest with O, through the clock rates in A\'s units: exp(I) times</text>')
    return "\n".join(out)


# Figure 4: a passing step of zero interval on the class P∥ (wave vectors along one direction n).
F4_O = (90, 300)
F4_L = 110.0
F4_T0 = 160.0


def fig4():
    ox, oy = F4_O
    L, t0 = F4_L, F4_T0
    if not t0 >= 1.25 * L or not 2 * t0 > L:
        raise SystemExit("figure 4: a drawn step at or below a floor")
    out = []
    out.append('<path class="tri" d="M%d,%d L%.1f,%d L%d,%.1f Z"/>' % (ox, oy, ox + L, oy, ox, oy - L))
    out.append('<line class="ax" x1="%d" y1="%d" x2="460" y2="%d"/>' % (ox, oy, oy))
    out.append('<line class="ax" x1="%d" y1="%d" x2="%d" y2="30"/>' % (ox, oy, ox))
    out.append('<text class="t-l" x="230" y="326">y, a displacement across n</text>')
    out.append('<text class="t-l" x="%d" y="24">C·t</text>' % (ox + 6))
    out.append('<line class="c-mut" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (ox, oy, ox + 230, oy - 230))
    out.append('<text class="t-s" x="%d" y="%d">s² = 0</text>' % (ox + 232, oy - 232))
    out.append('<text class="t-s" x="%d" y="%d">ℓ<tspan baseline-shift="sub" font-size="9">O</tspan></text>' % (ox + L - 4, oy + 16))
    ax, ay = ox, oy - t0
    bx, by = ox + t0, oy - t0
    out.append('<line class="arr" x1="%d" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (ax + 8, ay, bx - 10, by))
    out.append('<path class="arrh" d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z"/>' % (bx - 8, by, bx - 18, by - 5, bx - 18, by + 5))
    out.append('<circle class="f-fix" cx="%d" cy="%.1f" r="6"/>' % (ax, ay))
    out.append('<circle class="f-acc" cx="%.1f" cy="%.1f" r="6"/>' % (bx, by))
    out.append('<text class="t-s" x="%d" y="%.1f">(0, t₀): a pure-time passing step</text>' % (ax + 10, ay - 14))
    out.append('<text class="t-s" x="%.1f" y="%.1f">(y, t₀), ‖y‖ = C|t₀|: zero interval,</text>' % (bx + 12, by + 4))
    out.append('<text class="t-s" x="%.1f" y="%.1f">d = 2C|t₀|, above both floors</text>' % (bx + 12, by + 20))
    for k, phi in enumerate((0.5, 1.0, 1.6)):
        r = t0 * math.exp(-phi)
        out.append('<circle class="ghost" cx="%.1f" cy="%.1f" r="5"/>' % (ox + r, oy - r))
    out.append('<text class="t-s" x="%.1f" y="%.1f">readers moving along it: d/k,</text>' % (ox + 92, oy - 40))
    out.append('<text class="t-s" x="%.1f" y="%.1f">below every positive length</text>' % (ox + 92, oy - 26))
    out.append('<text class="t-h" x="500" y="70">On the class P∥</text>')
    rows = ["every packet whose wave vectors lie along one", "direction n (zero included), with a pure-time",
            "passing step (0, t₀): a shift across n leaves", "the pairing the same, so (y, t₀) passes too.",
            "", "Every reading of a step is at least √|s²|;", "the interval, the size every reader shares,",
            "has passing steps of size zero here, while", "each observer's own floor on d stays positive."]
    for i, t in enumerate(rows):
        if t:
            out.append('<text class="t-s" x="500" y="%d">%s</text>' % (96 + 17 * i, html.escape(t, quote=False)))
    return "\n".join(out)


# --- Appendix C -------------------------------------------------------------------------------------
APPXC = [
    ("C.1 Each observer's own step (3.1; cited, held by the complete Granularity, with the public Lean of release v1.2.0)",
     ["pure_time", "ms26", "observer_class", "common_frequency", "class_floor_strict"]),
    ("C.2 How every other observer reads the step (3.2; SO-READ, frozen)",
     ["retime_pairing", "retime_floor", "retime_time_floor", "read_step_motion", "boost_pure_time",
      "boost_light_along", "carrier_doppler", "least_step_motion"]),
    ("C.3 Each mode's action for every reader at a place (3.3; SM-1 and SM-3a frozen; SM-2 an instance of a placed "
     "statement; the call chain in scratch)",
     ["share_quotient_form", "share_every_motion_iff", "every_reader_nonneg_iff_inside", "db_preserved",
      "whole_action_same_ball", "whole_kept_per_read_velocity", "boundary_group_db", "least_step_motion_on_db"]),
    ("C.4 One step for many observers (3.4; SO-MERGE and SO-INTERVAL, frozen)",
     ["step_one_number_iff", "d_ge_sqrt_interval", "boost_to_pure_time", "zero_interval_passing"]),
    ("C.5 Where F < 0 (3.5)", ["complex_clock_products"]),
    ("C.6 The general counterexamples (3.6; c4 and c4b frozen; c5, GC-4 and c6 in scratch)",
     ["space_floor_needs_inside_class", "route_hypotheses_not_nearest", "not_nearest_iff", "nearest_forced_iff",
      "nearest_consistent", "between_iff_of_cos", "no_floor_without_cap_class", "form_floor_iff", "form_cap_iff"]),
]
# Left out of Appendix C, each linked where the page cites it: units_change_step (its statement holds the condition
# "Γ = 1 ∨ t = 0", which the project's number check reads as a value) and bounded_form_no_floor (its statement names
# Lean's counting measure, which the project's word check reads as a listed word).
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
        out.append("<h3>%s</h3>" % html.escape(head, quote=False))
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
    page = page.replace("{{FIG1}}", fig1()).replace("{{FIG2}}", fig2()).replace("{{FIG3}}", fig3())
    page = page.replace("{{FIG4}}", fig4()).replace("{{F2JS}}", F2_JS)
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
