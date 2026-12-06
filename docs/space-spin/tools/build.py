# build.py: builds the page of `space-spin`, "The spin space (K_S)", from ..\parts\.
# Adapted from GR-Dec 3\doc3\tools\build.py by way of docs\object-granularity\tools\build.py (BUILD WAVE 1; wave 3
# of the full sequence): the same steps (join the parts, fill the placeholders, write the Lean links and the
# appendix of Lean statements), with the names of this document. Two changes: a Lean name may be shown with its
# namespace (Pilot.Split.x), and its declaration is then found under the full name or under its last part; and
# the figures are this page's. Read only, except for the page and ..\reviews\BUILD-space-spin_work\.
#
# Placeholders in the parts:
#   {{TITLE}}             the title (TITLE below), in <title> and in the h1;
#   {{L:name}}            a link to a Lean declaration in a public file (at its release tag) or in a working copy of
#                         the index repository (its clone at main): <a class="ll" href="URL#Ln"><code>name</code></a>;
#                         the line is read from the file, so the link opens the declaration;
#   {{N:name}}            a Lean name that is not public: <code class="lo">name</code>, with its status as a title;
#   {{D:key}}, {{D:key|text}}  a link to a document (DOCS below), class "dl";
#   {{FIG1}}, {{FIG2}}, {{FIG4}}  the drawn parts of the figures (Figure 3 is drawn by the page's script);
#   {{APPXC}}             Appendix C, the Lean statements, copied from their files character for character;
#   {{BUILT}}             the time of the build.
# Writes ..\space-spin.html and ..\reviews\BUILD-space-spin_work\build_log.txt.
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
OUT = os.path.join(DOC, "space-spin.html")
WORK = os.path.join(DOC, "reviews", "BUILD-space-spin_work")
GH = r"SITES"
CLONE = {"lp": os.path.join(GH, "lean-proofs"),
         "pr": os.path.join(GH, "particle-reconstruction-lean-proofs"),
         "ix": os.path.join(GH, "A-Theory-of-Geometry-granularity-and-collapse")}
URL = {"lp": "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/%s",
       "pr": "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/%s/%s",
       "ix": "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse/blob/%s/%s"}
REF = {"lp": "gr-site-v2.26.0", "pr": "v1.2.0", "ix": "main"}

TITLE = ("The Spin Space (K_S): On Its Selected Form, the Round Three-Sphere, the Standing Waves of Winding k Have "
         "Exactly the Eigenvalues ℓ(ℓ + 2), ℓ = |k| + 2h, and Spin Is Read From the Degree, j = ℓ/2, So the "
         "Occupied Winding Carries Only Half-Odd Spins and Its Doublet Returns After Two Full Turns; and, on the "
         "Standing-Wave Axiom, a Complete Packet Carries Its Action Only in Whole Steps n ħ")

FA = "Patterns/Finite/Algebra.lean"
AS = "Patterns/Analysis/Spin.lean"
FT = "Patterns/Finite/Targets.lean"
AT = "Patterns/Analysis/Targets.lean"
IWS = "internal-wave-speed/InternalWaveSpeed/WholeEnergy.lean"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
SPL = "Pilot/MF/Splits.lean"
UNK = "Pilot/MF/Unknowns.lean"
CON = "Pilot/P/Constants.lean"
DRAFT = "docs/space-spin/codex_draft/SpinS1.lean"
GB4 = "docs/general-batch-4/codex_draft/GeneralBatch4.lean"
GRP = "general-relativity/Proofs/"

# display name -> (clone, path); the declaration is the display name, or its last part with any namespace
LEAN = {}


def put(clone, path, names):
    for n in names:
        LEAN[n] = (clone, path)


put("pr", FA, ["spin_degree_lattice", "spin_bidegree_count", "spin_character_parity", "spin_weight_count",
               "spin_witness_rows", "spin_three_halves_normalization", "bloch_identity", "doublet_vector_square",
               "doublet_operator_square", "doublet_allocations"])
put("pr", AS, ["hopfIntegral", "hopfIntegral_radial", "hopf_normalization", "beta_integral", "spin_highest_norm",
               "doublet_fringe", "doublet_fringe_values", "invariant_is_constant", "bounded_scalar_velocity",
               "bounded_scalar", "chart_connection_forms", "chart_curvature_integral", "complete_action_return",
               "three_halves_orbit", "three_halves_weaker", "spin_witness_values", "spin_clock_energy_derivative"])
put("pr", "Patterns/Analysis/Inertia.lean", ["inertia_zero_iff"])
put("pr", IWS, ["modal_minimum", "whole_action_minimum", "spin_whole", "spin_lowest"])
put("pr", CFO + "Admission.lean", ["wholeTurn_iff"])
put("pr", CFO + "TripsWholeTurn.lean", ["wave_exists_iff_wholeTurn"])
put("pr", "minimum-scale/MinimumScale/Forms.lean", ["amplitude_symmetry"])
put("pr", FT, ["round_character_spectrum_goal", "round_character_multiplicity_goal", "round_character_complete_goal",
               "projective_phase_lift_goal", "spin_metric_family_goal"])
put("pr", AT, ["spin_axis_witness_goal"])
put("pr", "Pilot/MA/Closures.lean", ["Pilot.Closed.spin_axis_witness_goal_closed"])
put("pr", "Pilot/R/SpinScalar.lean", ["Pilot.Closed.S_CHART_scalar"])
put("pr", SPL, ["Pilot.Split.round_character_spectrum_goal_split", "Pilot.Split.round_character_multiplicity_goal_split",
                "Pilot.Split.round_character_complete_goal_split", "Pilot.Split.projective_phase_lift_goal_split",
                "Pilot.Split.spin_metric_family_goal_split", "Pilot.ForAll.projective_phase_lift_physical",
                "Pilot.ForAll.projective_phase_lift_needs_C_LIFT", "SmoothRightChar", "negRoundLap", "harmonicPiece",
                "round_carrier_closed", "rcs_existence", "rcs_exhaustion", "rcm_polynomial_dimension",
                "rcm_identification", "smf_dispersion", "ppl_integrality", "ppl_tensor_power"])
put("pr", UNK, ["Pilot.ForAll.spin_shape_every_member", "Pilot.Fixes.SpinShape.both", "Pilot.Unfixed.SpinShape.D",
                "Pilot.Unfixed.SpinShape.lamInvSq"])
put("pr", CON, ["Pilot.Unfixed.Constants.ΩS", "Pilot.Unfixed.Constants.sS", "Pilot.Needed.Constants.cS_beat",
                "Pilot.Needed.Constants.cS_flip"])
put("ix", DRAFT, [
    # S1: the Form, the Laplacian, the polynomials
    "S3", "roundLaplacian", "turnFrame_orthonormal", "greatCircle_S3", "roundLaplacian_polyFun", "harmonicPiece_eigen",
    "highestHarmonic_mem", "round_character_existence", "round_character_spectrum_smooth_existence",
    "character_integer", "rightTurn", "hopf_chart_metric", "highestMonomial_eq",
    # S1: the turns
    "leftTurn", "turnMat", "roundLaplacian_leftTurn", "leftTurn_eigen", "full_turn_sign_character", "full_turn_sign",
    "turnMat_two_pi", "turnMat_four_pi", "turnFrame_eq_right_translation", "greatCircle_eq_right_translation",
    # S1: exhaustion, multiplicity
    "round_character_exhaustion_poly", "polynomial_dimension", "finrank_bideg_W", "harmOp_onto",
    "round_character_multiplicity_of_identification", "harmonic_total_dimension",
    # S1: the bridge
    "roundLaplacian_eq_ambient", "roundLaplacian_eq_negRoundLap", "negRoundLap_eigen_iff",
    "pilot_round_character_existence", "smoothExhaustion_iff_pilot", "B3a_turn_in_carrier",
    "B5d_round_carrier_closed", "B6a_existence", "B6c_goal_iff_gap1", "B6d_goal_iff_draft_gap", "PCar", "PL",
    "SmoothExhaustion",
    # S1 (ii): GAP 1 closed
    "roundLaplacian_eq_vd", "integral_vd_eq_zero", "integral_vd_mul", "integral_roundLaplacian_symm",
    "integral_char_orth", "integral_lapT", "integral_poly", "exists_poly_near", "smoothExhaustion_complex",
    # instances
    "full_turn_sign_winding", "full_turn_sign_harmonicPiece", "round_character_spectrum_poly",
    "pilot_leftTurn_eigen", "B3b_pilot_turn_eigen", "turn_invariant_is_constant", "smoothExhaustion_proved",
    "round_character_exhaustion_poly_of_smooth", "pilotSmoothExhaustion_proved",
    "round_character_spectrum_goal_pilot", "rcs_exhaustion_pilot", "round_character_spectrum_smooth_exhaustion",
    # S2
    "spinFreq", "spinFreq_strictMono", "spinFreq_pos", "spin_mode_relations", "separated_wave",
    "spin_energy_zero_iff", "spin_modal_minimum", "spin_inertia_zero_iff", "spin_energy_zero_winding",
])
put("ix", GB4, ["modal_totals_kept", "clock_change_canonical", "modal_energy_sum"])
put("lp", GRP + "General/Motion.lean", ["moving_observer_reads"])
put("lp", GRP + "General/Scale.lean", ["bridge_between_two_places"])
put("lp", GRP + "General/DoesNotImply.lean", ["conservedOn_fixed_iff"])

PLACED = ("placed by LEAN-WRITER-3 as a module of Patterns.Spaces.Spin in the patterns root (local, not yet public); "
          "the same statement is linked in the merged draft")
NOT_PUBLIC = {
    "axial_projection": "Flagged.lean of the patterns root: SPECIFIC in the axis, waiting for the author's yes by name",
    "axial_weight_range": "Flagged.lean of the patterns root: SPECIFIC in the axis, waiting for the author's yes by name",
    "doublet_test": "Flagged.lean of the patterns root: a worked example, waiting for the author's yes by name",
    "constant_test": "Flagged.lean of the patterns root: a worked example, waiting for the author's yes by name",
    "turn_signs_agree": "card S7, held here: frozen statement to write (pure mathematics), not yet in Lean",
}

IXB = "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse/blob/main/"
SS = "docs/space-spin/"
GRS = "https://chrisbergstrombeamish.github.io/general-relativity/"
REL = GRS + "Relativity/Textbook-Solution-Does-Not-Conserve-Energy/"
ISP = GRS + "Internal-Spaces/Spin-from-Internal-Geometry/"


def spec(i):
    return IXB + "docs/%s/SPEC.md" % i


DOCS = {
    "SPEC": ("the specification of this document", IXB + SS + "SPEC.md"),
    "DRAFT": ("the merged draft, SpinS1.lean", IXB + DRAFT),
    "REPLY": ("the draft's reply", IXB + SS + "codex_draft/DRAFT_REPLY.md"),
    "CHECK-DRAFT": ("CHECK-DRAFT-SPACE-SPIN", IXB + SS + "reviews/CHECK-DRAFT-SPACE-SPIN.md"),
    "CHECK-BRIDGE": ("CHECK-SPIN-BRIDGE", IXB + SS + "reviews/CHECK-SPIN-BRIDGE.md"),
    "CHECK-GAP1": ("CHECK-SPIN-GAP1", IXB + SS + "reviews/CHECK-SPIN-GAP1.md"),
    "HUNT-GAP1": ("HUNT-SPIN-GAP1", IXB + SS + "reviews/HUNT-SPIN-GAP1.md"),
    "GB4": ("GeneralBatch4.lean", IXB + GB4),
    "OG": ("the complete Geometry", IXB + "docs/object-geometry/object-geometry.html"),
    "OGR": ("the complete Granularity", IXB + "docs/object-granularity/object-granularity.html"),
    "SPEC-og": ("the specification of the complete Geometry", spec("object-geometry")),
    "SPEC-ps": ("the pattern of the spin space", spec("pattern-spin")),
    "SPEC-asw": ("the standing waves as an attribute", spec("attr-standing-waves")),
    "SPEC-aae": ("the amount of energy as an attribute", spec("attr-amount-of-energy")),
    "SPEC-mag": ("magnetism", spec("attr-magnetism")),
    "SPEC-exc": ("exclusion", spec("attr-exclusion")),
    "SPEC-hand": ("handedness", spec("attr-handedness")),
    "SPEC-anch": ("the anchors", spec("lib-anchors")),
    "SPEC-mom": ("momentum", spec("momentum")),
    "SPEC-bpo": ("the overview of the particle build", spec("build-particle-overview")),
    "SPEC-higgs": ("the Higgs particle", spec("particle-higgs")),
    "SPEC-decay": ("the decay", spec("collapse-decay")),
    "SPEC-charge": ("the electric charge space", spec("space-charge")),
    "SPEC-up": ("the up quark", spec("quark-up")),
    "INDEX": ("the index of the documents", "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse"),
    "SUMMARY": ("Spin at a Glance", ISP + "Summary.html"),
    "CONSTRUCTION": ("Spin from a Specified Internal Geometry", ISP + "Spin-from-Internal-Geometry.html"),
    "PATTERNS": ("The pattern of the spin space", ISP + "Patterns.html"),
    "G1": ("A Granularity Tensor for the Internal Spin Geometry", GRS + "Bridge/Granularity/Granularity.html"),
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


KW = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
      r"(?:theorem|lemma|def|abbrev|structure)\s+")
DECL = KW + r"%s(?=[\s:({\[])"
DECL_NS = KW + r"(?:[\w.']+\.)?%s(?=[\s:({\[])"


def declares(line, name):
    """Does this line declare `name` (under its full name, or under its last part inside a namespace)?"""
    if re.match(DECL % re.escape(name), line):
        return True
    return bool(re.match(DECL_NS % re.escape(name.split(".")[-1]), line))


def decl_line(text, name):
    lines = text.split("\n")
    full = [k for k, ln in enumerate(lines, 1) if re.match(DECL % re.escape(name), ln)]
    if len(full) == 1:
        return full[0]
    last = name.split(".")[-1]
    hits = [k for k, ln in enumerate(lines, 1) if re.match(DECL_NS % re.escape(last), ln)]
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


def doc_link(specx):
    key, _, text = specx.partition("|")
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
def fig1():
    """The spin space at one place of space (the summary's first figure, with its own gradient id)."""
    return """<defs>
    <linearGradient id="f1-up" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" style="stop-color:var(--accent);stop-opacity:.85"/>
      <stop offset="1" style="stop-color:var(--accent);stop-opacity:.04"/>
    </linearGradient>
  </defs>
  <polygon class="plane" points="60,262 470,262 600,178 190,178"/>
  <g class="grid">
    <line x1="142" y1="262" x2="272" y2="178"/><line x1="224" y1="262" x2="354" y2="178"/>
    <line x1="306" y1="262" x2="436" y2="178"/><line x1="388" y1="262" x2="518" y2="178"/>
    <line x1="92.5" y1="241" x2="502.5" y2="241"/><line x1="125" y1="220" x2="535" y2="220"/>
    <line x1="157.5" y1="199" x2="567.5" y2="199"/>
  </g>
  <circle cx="330" cy="154" r="66" fill="url(#f1-up)"/>
  <ellipse class="ax" cx="330" cy="154" rx="66" ry="17" style="opacity:.4"/>
  <circle class="sph" cx="330" cy="154" r="66"/>
  <line class="ax" x1="330" y1="74" x2="330" y2="214" stroke-dasharray="3 3"/>
  <circle class="loop" cx="330" cy="79" r="9"/>
  <circle class="loop" cx="400.5" cy="128.4" r="9"/>
  <circle class="loop" cx="397.6" cy="190" r="9"/>
  <circle class="loop" cx="264.3" cy="194" r="9"/>
  <ellipse class="loop" cx="306" cy="132" rx="9" ry="4"/>
  <ellipse class="loop" cx="356" cy="170" rx="9" ry="4"/>
  <circle class="loop-hi" cx="259.5" cy="128.4" r="9.5"/>
  <path d="M259.5 118.9 l5 -3 l-1 5.6 z" style="fill:var(--accent);stroke:none"/>
  <text class="t-l" x="245" y="124" text-anchor="end">a right circle h<tspan baseline-shift="sub" font-size="9">ξ</tspan>:</text>
  <text class="t-s" x="245" y="140" text-anchor="end">once round turns the phase k times</text>
  <circle class="node" cx="330" cy="220" r="4.5"/>
  <line x1="386" y1="104" x2="432" y2="76" class="ax" style="opacity:.8"/>
  <text class="t-h" x="438" y="52">The spin space K<tspan baseline-shift="sub" font-size="10">S</tspan></text>
  <text class="t-l" x="438" y="70">a round three-sphere,</text>
  <text class="t-l" x="438" y="86">closed, with no ends; drawn as a sphere</text>
  <text class="t-l" x="438" y="102">of orientations with a circle at each point</text>
  <text class="t-l" x="438" y="122">spin is read here, from the degree of</text>
  <text class="t-l" x="438" y="138">the standing wave and how it answers a turn</text>
  <text class="t-s" x="200" y="286">space (two of its three directions drawn)</text>
  <text class="t-s" x="342" y="238">a place</text>"""


G_PQ = {0: (0, 0), 1: (0, 1), 2: (0, 2), 3: (1, 2), 5: (2, 3)}


def g_intensity(l, th):
    p, q = G_PQ[l]
    s2, c2 = math.sin(th / 2) ** 2, math.cos(th / 2) ** 2
    return (s2 ** p) * (c2 ** q)


def g_peak(l):
    p, q = G_PQ[l]
    if p + q == 0:
        return 1.0
    t = q / (p + q)
    return ((1 - t) ** p) * (t ** q)


def g_half(m2):
    s = "+" if m2 > 0 else ("−" if m2 < 0 else "")
    a = abs(m2)
    if a == 0:
        return "0"
    if a % 2 == 0:
        return s + str(a // 2)
    return s + ("½" if a == 1 else "%d/2" % a)


def fig2():
    """The standing waves by degree: intensity of the top projection on the sphere of orientations, the projections
    along one axis, the frequency and the factor after a full turn (the summary's second figure, drawn statically;
    the rows of the particle list are left to the pattern of the spin space)."""
    rows = [
        (0, "j = 0", "ℓ = 0, k = 0", "1 projection", "frequency 0: no action, no energy, no spin",
         "every turn: × 1", "the constant wave"),
        (1, "j = ½", "ℓ = 1, |k| = 1", "2 projections", "frequency √3 Ω_S",
         "one full turn: × (−1); two full turns: × 1", "the lowest degree on |k| = 1"),
        (2, "j = 1", "ℓ = 2, |k| = 2", "3 projections", "frequency √8 Ω_S",
         "one full turn: × 1", "the second winding, k = 2: conditional"),
        (3, "j = 3/2", "ℓ = 3, |k| = 1", "4 projections", "frequency √15 Ω_S",
         "one full turn: × (−1); two full turns: × 1", "the next degree on |k| = 1"),
        (5, "j = 5/2", "ℓ = 5, |k| = 1", "6 projections", "frequency √35 Ω_S",
         "one full turn: × (−1); two full turns: × 1", "and so on: every odd ℓ on |k| = 1"),
    ]

    def sub_s(t):
        return html.escape(t).replace("Ω_S", 'Ω<tspan baseline-shift="sub" font-size="9">S</tspan>')

    out = ['<defs>']
    for l, *_ in rows:
        out.append('<linearGradient id="f2-g%d" x1="0" y1="0" x2="0" y2="1">' % l)
        pk = g_peak(l)
        for i in range(33):
            o = i / 32
            th = math.acos(max(-1.0, min(1.0, 1 - 2 * o)))
            b = 0.42 if l == 0 else g_intensity(l, th) / pk
            out.append('<stop offset="%.4f" style="stop-color:var(--accent);stop-opacity:%.3f"/>' % (o, 0.04 + 0.84 * b))
        out.append('</linearGradient>')
    out.append('</defs>')
    out.append('<text class="t-h" x="14" y="22">Degree and winding</text>')
    out.append('<text class="t-h" x="190" y="22" text-anchor="middle">Intensity</text>')
    out.append('<text class="t-s" x="190" y="37" text-anchor="middle">(top projection)</text>')
    out.append('<text class="t-h" x="306" y="22" text-anchor="middle">Projections</text>')
    out.append('<text class="t-s" x="306" y="37" text-anchor="middle">m, read × n s</text>')
    out.append('<text class="t-h" x="400" y="22">Frequency, the full turn, the winding</text>')
    out.append('<line x1="10" y1="46" x2="750" y2="46" class="ax" style="opacity:.3"/>')
    for i, (l, j, lk, ch, t1, t2, t3) in enumerate(rows):
        y = 94 + i * 90
        out.append('<text class="t-h" x="14" y="%d" style="font-size:15px">%s</text>' % (y - 8, j))
        out.append('<text class="t-l" x="14" y="%d">%s</text>' % (y + 10, lk))
        out.append('<text class="t-s" x="14" y="%d">%s</text>' % (y + 26, ch))
        out.append('<circle cx="190" cy="%d" r="30" fill="url(#f2-g%d)"/>' % (y, l))
        out.append('<ellipse cx="190" cy="%d" rx="30" ry="7.8" class="ax" style="opacity:.35"/>' % y)
        out.append('<circle cx="190" cy="%d" r="30" class="sph"/>' % y)
        out.append('<line x1="190" y1="%d" x2="190" y2="%d" class="ax" stroke-dasharray="3 3"/>' % (y - 37, y + 37))
        top = l * 7
        out.append('<line x1="290" y1="%d" x2="290" y2="%d" class="ax"/>' % (y - top - 7, y + top + 7))
        for m2 in range(l, -l - 1, -2):
            yy = y - m2 * 7
            kind = "plus" if m2 > 0 else ("minus" if m2 < 0 else "zero")
            out.append('<line x1="284" y1="%d" x2="296" y2="%d" class="s-%s" stroke-width="1.4"/>' % (yy, yy, kind))
            r = 4.8 if (m2 == l and l > 0) else 3.4
            out.append('<circle cx="290" cy="%d" r="%.1f" class="f-%s"/>' % (yy, r, kind))
            out.append('<text class="t-s" x="304" y="%d">%s</text>' % (yy + 4, g_half(m2)))
        out.append('<text class="t-l" x="400" y="%d">%s</text>' % (y - 16, sub_s(t1)))
        out.append('<text class="t-l%s" x="400" y="%d">%s</text>' % ("" if "×" not in t2 or "(−1)" not in t2 else "", y + 2, html.escape(t2)))
        out.append('<text class="t-s" x="400" y="%d">%s</text>' % (y + 20, html.escape(t3)))
        if i < len(rows) - 1:
            out.append('<line x1="10" y1="%d" x2="750" y2="%d" class="ax" style="opacity:.22"/>' % (y + 45, y + 45))
    out.append('<text class="t-s" x="14" y="516">Every degree of winding k is ℓ = |k| + 2h, h = 0, 1, 2, …:</text>')
    out.append('<text class="t-s" x="14" y="534">odd degrees (half-odd spins) on every odd winding, even degrees '
               '(whole spins) on every even winding.</text>')
    return "\n".join(out)


def fig4():
    """On the clock of an observer on a platform, of rate f: energies and frequencies read times f; the action and
    the readings of spin unchanged."""
    x0, x1, y0, y1 = 90, 470, 270, 50
    out = []
    out.append('<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y0, x1 + 10, y0))
    out.append('<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y0, x0, y1 - 10))
    out.append('<text class="t-l" x="%d" y="%d" text-anchor="middle">f, the clock rate at the packet\'s place (f &gt; 0)</text>'
               % ((x0 + x1) // 2, y0 + 34))
    out.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">0</text>' % (x0, y0 + 16))
    out.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">1</text>' % (x1, y0 + 16))
    out.append('<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x1, y0 - 5, x1, y0 + 5))
    out.append('<text class="t-s" x="%d" y="%d" text-anchor="end">the reading at f = 1</text>' % (x0 - 6, y1 + 4))
    out.append('<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0 - 4, y1, x0 + 4, y1))
    out.append('<line class="c-acc" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y0, x1, y1))
    out.append('<text class="t-l" x="%d" y="%d">E′ = f E,  ω′ = f ω</text>' % (x0 + 200, y0 - 60))
    out.append('<text class="t-s" x="%d" y="%d">energies and frequencies, read times f</text>' % (x0 + 200, y0 - 44))
    out.append('<line class="c-fix" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y1 + 10, x1, y1 + 10))
    out.append('<text class="t-l" x="%d" y="%d">Q′ = Q;  n, j, m and S read unchanged</text>' % (x0 + 150, y1 + 2))
    out.append('<text class="t-s" x="510" y="80">on every such clock, a complete</text>')
    out.append('<text class="t-s" x="510" y="96">packet of one frequency keeps</text>')
    out.append('<text class="t-l" x="510" y="120">E′ = n s ω′</text>')
    out.append('<text class="t-s" x="510" y="150">of several frequencies, E/Q is the</text>')
    out.append('<text class="t-s" x="510" y="166">mean of the frequencies in proportion</text>')
    out.append('<text class="t-s" x="510" y="182">to the shares, not one ω</text>')
    return "\n".join(out)


# --- Appendix C -------------------------------------------------------------------------------------
APPXC = [
    ("C.1 The Form and its Laplacian (3.1)", ["roundLaplacian", "turnFrame_orthonormal", "hopf_chart_metric",
                                             "character_integer", "roundLaplacian_eq_negRoundLap",
                                             "roundLaplacian_eq_ambient", "separated_wave"]),
    ("C.2 The standing waves (3.2)", ["smoothExhaustion_complex", "round_character_spectrum_goal",
                                      "round_character_spectrum_goal_pilot", "round_character_existence",
                                      "round_character_spectrum_smooth_existence", "harmonicPiece_eigen",
                                      "polynomial_dimension", "round_character_multiplicity_of_identification",
                                      "integral_char_orth", "integral_roundLaplacian_symm", "spin_degree_lattice"]),
    ("C.3 and C.4 The modal action and energy, the floor and the kernel (3.3, 3.4)",
     ["spin_mode_relations", "spin_modal_minimum", "spin_energy_zero_winding", "spin_inertia_zero_iff",
      "bounded_scalar", "turn_invariant_is_constant"]),
    ("C.5 The reading (3.5)", ["doublet_vector_square"]),
    ("C.6 A turn (3.6)", ["roundLaplacian_leftTurn", "leftTurn_eigen", "full_turn_sign_character",
                          "full_turn_sign_harmonicPiece", "doublet_fringe"]),
    ("C.7 Whole steps (3.7)", ["wholeTurn_iff", "wave_exists_iff_wholeTurn", "spin_witness_values", "spin_whole"]),
    ("C.8 The clock (3.8)", ["modal_totals_kept"]),
    ("C.9 The constants (3.9)", ["amplitude_symmetry", "Pilot.Unfixed.Constants.ΩS", "spin_metric_family_goal"]),
]
WHERE = {"lp": "public, release gr-site-v2.26.0", "pr": "public, release v1.2.0"}


def where_note(name):
    clone, path = LEAN[name]
    if clone in WHERE:
        return WHERE[clone]
    if path == DRAFT:
        return ("the merged draft in the index repository (compiles on the three standard axioms only, no "
                "sorry; checked); " + PLACED.split(";")[0])
    return "a working copy in the index repository (scratch Lean that compiles on the three standard axioms only)"


def appxc():
    out = []
    for head, names in APPXC:
        out.append("<h3>%s</h3>" % html.escape(head))
        for name in names:
            clone, path = LEAN[name]
            st = statement(file_text(clone, path), name)
            out.append('<div class="card" id="c-%s"><h3>%s</h3><p class="note">%s</p><pre class="src"><code>%s</code></pre></div>'
                       % (html.escape(name.replace(".", "-")), lean_link(name), where_note(name), html.escape(st)))
    return "\n".join(out)


def main():
    os.makedirs(WORK, exist_ok=True)
    names = sorted(n for n in os.listdir(PARTS) if n.endswith(".html"))
    page = "".join(open(os.path.join(PARTS, n), encoding="utf-8").read() for n in names)
    say("parts:", ", ".join(names))
    page = page.replace("{{TITLE}}", html.escape(TITLE, quote=False))
    page = page.replace("{{FIG1}}", fig1()).replace("{{FIG2}}", fig2()).replace("{{FIG4}}", fig4())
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
