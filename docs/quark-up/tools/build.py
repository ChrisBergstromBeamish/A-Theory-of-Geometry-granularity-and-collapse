# build.py: assemble the working page quark-up.html ("The up quark") from ..\parts\.
# Adapted from TR\docs\quark-attributes\tools\build.py (itself from force-gravity-overlap's and GR-Dec 3\doc3's)
# by BUILD-quark-up, 6 December 2026; the sources are not changed. What it does:
#   1. reads every cited Lean declaration from its own file, in one of three roots: the local clone of the public
#      repository particle-reconstruction-lean-proofs (its HEAD is v1.2.0), the patterns root
#      LEAN\patterns (local only, not public), or the checked draft of this document
#      (docs\quark-up\codex_draft\QuarkUp.lean, a working copy in the index repository, proved in scratch, not
#      frozen); finds its line; copies its statement (from the keyword to the ":=" that opens the proof, or a
#      definition whole) character for character; for a frozen target it also copies the goal it closes (the
#      goal is the statement; the closure only names it); a public declaration is compared with its copy in the
#      patterns root (drift is reported);
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration: a public one links to its line in the public repository at v1.2.0;
#                    one of the patterns root or of the draft is printed as code with a dashed frame;
#        {{LS:key}}  the same, followed by its status word;   {{S:key}} the status word alone;
#        {{C:key}}   a link to its statement in Appendix C;
#        {{T:cN}}    a card of this document still to come (its card in Section 4);
#        {{F:path|line|text}}  a link to a line of a public file (a namespace or a declaration there);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\quark-up
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "quark-up.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"
DRAFT_REL = "codex_draft/QuarkUp.lean"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
SC, GAP = "PROVED IN SCRATCH, CHECKED", "GAP: AN OPEN LEAF"
PILL = {DF: "df", PP: "fixed", NP: "np", "TO COME": "tc", SC: "sc", GAP: "tc"}

UP = "quarks/Quarks/Up/"
TG = "quarks/Quarks/Up/Targets/"
CF = "particle-patterns/ParticlePatterns/Confinement.lean"
QR = "particle-patterns/ParticlePatterns/QuarkReading.lean"
CP = "particle-patterns/ParticlePatterns/Composition.lean"
ADM = "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean"
TWT = "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"
CAX = "collapse/collapse-from-observation/CollapseFromObservation/ConservationAxiom.lean"


def T(space, name, root, word, note, point, cls, key=None):
    """A frozen target's closure in quarks/Quarks/Up/<space>.lean with its goal in Targets/<space>.lean."""
    goal = name[:-len("_closed")] if name.endswith("_closed") else name
    return (key or name, name, root, UP + space + ".lean", word, note, point, cls, (TG + space + ".lean", goal + "_goal"))


def D(name, note, point, cls, key=None):
    """A declaration of the checked draft (proved in scratch)."""
    return (key or ("draft:" + name), name, "DRAFT", DRAFT_REL, SC, note, point, cls, None)


def X(key, name, root, rel, word, note, point, cls):
    return (key, name, root, rel, word, note, point, cls, None)


# key, name, root, file, status, note, point, class, goal (file in the public clone, goal name) or None
#   class: G general held here; G' a second copy of a statement held elsewhere; S specific; I instance (a worked
#   example); C constraint check; V a verdict (a bundle of the others); call: called, held elsewhere.
DECLS = [
    # 3.2 the electric transform
    X("signed_cosine_readout", "signed_cosine_readout", "PUB", "Patterns/Analysis/Spectra.lean", PP,
      "the library's; the frozen goal below is its restatement", "3.2", "call"),
    T("Electric", "signed_cosine_readout_closed", "PUB", PP, "UP-E1, every finite superposition", "3.2", "G"),
    T("Electric", "signed_cosine_readout_finite_energy_closed", "PUB", PP,
      "UP-E1, every finite-energy datum; closed through the library's provisional closure", "3.2", "G"),
    T("Electric", "modal_additivity_closed", "PUB", PP, "shares in distinct modes add without cross terms", "3.2", "G"),
    T("Electric", "modal_persistence_closed", "PUB", PP, "each mode's circulation and energy kept in free evolution",
      "3.2", "G"),
    T("Electric", "circle_readings_closed", "PUB", PP, "every mode n, every circulation J", "3.2", "G"),
    T("Electric", "share_family_closed", "PUB", PP,
      "first conjunct the family (2/3 + δ, 2/3, −1/3 − δ); second conjunct general", "3.2", "G"),
    T("Electric", "thirds_proton_closed", "PUB", PP, "an instance: the thirds proton", "3.2", "I"),
    T("Electric", "proton_spectra_closed", "PUB", PP, "an instance: three spectra of the proton's charge", "3.2", "I"),
    T("Electric", "wholes_spectra_closed", "PUB", PP, "an instance: neutron, Δ⁺⁺, antiproton", "3.2", "I"),
    T("Electric", "same_mode_closed", "PUB", PP, "an instance: coherent shares in one mode at the value 2/3", "3.2", "I"),
    D("sameMode", "every finite set of coherent amplitudes in one mode (widens same_mode)", "3.2", "G"),
    # 3.3 least energy, the three spectra, the thirds
    T("Electric", "mode_energy_bound_closed", "PUB", PP, "E_n ≥ ω_n|J_n| on every mode", "3.3", "G"),
    T("Electric", "least_energy_whole_closed", "PUB", PP,
      "every share list with a nonzero integer total", "3.3", "G"),
    T("Electric", "least_energies_closed", "PUB", PP, "an instance: seven share lists", "3.3", "I"),
    D("placement", "every injective placement in positive modes", "3.3", "G"),
    D("redistribution", "every zero-sum change of circulations keeps the total", "3.3", "G"),
    D("disjointMinimum", "every two share lists with attained least energies", "3.3", "G"),
    X("two_and_one", "two_and_one", "PAT", "quarks/Quarks/Down/Wholes.lean", NP,
      "route A, general in p, n; held for the series at quark-attributes 3.4", "3.3", "call"),
    X("charge_at_position", "charge_at_position", "PAT", CP, NP,
      "route B, every N, k ≤ N, on H-ADD; held at quark-attributes 3.4", "3.3", "call"),
    X("real_delta_inverse", "real_delta_inverse", "PAT", CP, NP,
      "fixed to the Δ quartet's charges (SPECIFIC; its general form is quark-down's c2)", "3.3", "call"),
    D("deltaInverse", "every N, on H-ADD and DELTA-EXHAUST, at the quartet's classified charges", "3.3", "G"),
    D("contentInverse", "two linear readings, two unknowns (general form: an invertible k-by-k matrix, C6)", "3.3", "G"),
    # 3.4 the lone share
    X("WholeTurn", "WholeTurn", "PUB", ADM, DF, "the whole-turn test of the standing-wave axiom", "3.4", "call"),
    X("wholeTurn_iff", "wholeTurn_iff", "PUB", ADM, PP, "", "3.4", "call"),
    X("wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "PUB", TWT, PP,
      "a wave on the trips exists exactly when the whole-turn test passes", "3.4", "call"),
    X("electric_thirds", "electric_thirds", "PAT", CF, NP, "CONFINE-1; the case m = 1", "3.4", "call"),
    X("unit_ratio_turns", "unit_ratio_turns", "PAT", CF, NP, "CONFINE-1; every m", "3.4", "call"),
    X("separated_electric", "separated_electric", "PAT", CF, NP, "CONFINE-1; D-SPACE", "3.4", "call"),
    X("joint_support", "joint_support", "PAT", CF, NP, "CONFINE-1; D-JOINT", "3.4", "call"),
    X("lone_share_iff", "lone_share_iff", "PAT", QR, NP, "every m; held at quark-attributes 3.5", "3.4", "call"),
    T("Electric", "separated_return_closed", "PUB", PP, "an instance: the multipliers at ±2/3 and at 1", "3.4", "I"),
    T("Electric", "fractional_product_excluded_closed", "PUB", PP,
      "the thirds' case of the closing (on CU-P11)", "3.4", "I"),
    D("admission", "every J, every s > 0, on TRIP-PHASE and CU-P11", "3.4", "G"),
    D("unitRatio", "every m and all u, d (widens electric_thirds)", "3.4", "G"),
    D("jointSupport", "every set of phase vectors on the seven spaces", "3.4", "G"),
    D("spaceTest", "every phase vector whose electric entry is q", "3.4", "G"),
    D("freeSearch", "set logic: a window disjoint from a target set", "3.4", "G"),
    # 3.5 colour, flavour, spin
    T("Colour", "twisted_return_closed", "PUB", PP, "the band spectrum m ∈ ℤ + 1/2", "3.5", "G"),
    T("Colour", "directional_bound_closed", "PUB", PP, "ν|J_C| ≤ E_C", "3.5", "G"),
    T("Colour", "free_separation_closed", "PUB", PP,
      "the energy has no separation argument; reading its derivative as a force is IMPORT", "3.5", "G"),
    T("Colour", "three_line_closed", "PUB", PP, "an instance: the proton's three lines", "3.5", "I"),
    T("Colour", "occupied_zero_closed", "PUB", PP, "an instance: the occupied zero", "3.5", "I"),
    T("Flavour", "transition_energy_closed", "PUB", PP, "(n_u − n_d)ω₁Q_F/3, every pair of indices", "3.5", "G"),
    T("Flavour", "port_transfer_closed", "PUB", PP, "the driven port transfer, every mode j ≥ 1", "3.5", "G"),
    T("Flavour", "example_shares_closed", "PUB", PP, "an instance: indices 1 and 2", "3.5", "I"),
    T("Flavour", "port_example_closed", "PUB", PP, "an instance: the worked port numbers", "3.5", "I"),
    T("Flavour", "bijection_count_closed", "PUB", PP, "an instance: six indices, six names", "3.5", "I"),
    T("Spin", "complete_packet_closed", "PUB", PP, "the complete-packet test (C-LIFT)", "3.5", "G"),
    T("Spin", "doublet_closed", "PUB", PP, "an instance: the prepared doublet", "3.5", "I"),
    T("Spin", "coherent_shares_closed", "PUB", PP, "an instance: three coherent thirds", "3.5", "I"),
    T("Spin", "turn_closed", "PUB", PP, "an instance: the 2π and 4π turns", "3.5", "I"),
    T("Spin", "degree_three_closed", "PUB", PP, "an instance: the degree-three sector", "3.5", "I"),
    X("whole_wave_no_separate_up_spin", "whole_wave_no_separate_up_spin", "PUB", UP + "Spin.lean", PP,
      "QS-06", "3.5", "G"),
    X("coherent_thirds", "coherent_thirds", "PUB", UP + "Spin.lean", PP, "QS-06", "3.5", "G"),
    X("positive_subdivisions", "positive_subdivisions", "PUB", UP + "Spin.lean", PP, "QS-06", "3.5", "G"),
    D("freeColour", "every finite family of free colour waves (correction C4: the force reading is IMPORT)",
      "3.5", "G"),
    D("flavour", "every ω, A, u, d", "3.5", "G"),
    D("spin", "every Q, s > 0, on C-LIFT", "3.5", "G"),
    D("noPartReading", "every subdivision of the whole into parts (widens whole_wave_no_separate_up_spin)", "3.5", "G"),
    D("coherent", "every number N of equal coherent parts (widens coherent_thirds)", "3.5", "G"),
    # 3.6 inertia and gravitational coupling
    T("Inertia", "standing_wave_closed", "PUB", PP, "every positive store energy", "3.6", "G"),
    T("Inertia", "own_clock_closed", "PUB", PP, "∂_k of the own-clock action is −E₀", "3.6", "G"),
    T("Inertia", "centre_closed", "PUB", PP, "on IP3 (IMPORT): P = E₀V/(C²k)", "3.6", "G"),
    T("Inertia", "one_sum_closed", "PUB", PP, "one centre reading fixes one sum", "3.6", "G"),
    T("GravCoupling", "tidal_reading_closed", "PAT", NP, "δE_G = 𝒬^{ij}δ𝒯_ij", "3.6", "G"),
    T("GravCoupling", "actuator_work_closed", "PAT", NP, "on GP2, GP3, GP5", "3.6", "G"),
    T("GravCoupling", "tidal_release_closed", "PAT", NP, "δa = −C²λ s_G ∇𝒯_ee", "3.6", "G"),
    T("GravCoupling", "monopole_release_closed", "PAT", NP,
      "the own-clock route; the fall is cited from Document 6 in its place", "3.6", "G"),
    T("GravCoupling", "own_clock_motion_closed", "PAT", NP,
      "on a supplied N and h (c4); the fall is cited from Document 6 in its place", "3.6", "G"),
    T("GravCoupling", "frequency_ratio_closed", "PAT", NP, "an instance: 7/5", "3.6", "I"),
    T("GravCoupling", "tidal_stroke_closed", "PAT", NP, "an instance: the GP6 stroke, an enclosure", "3.6", "I"),
    # 3.7 charge coupling
    X("force_split", "force_split", "PAT", UP + "ChargeCoupling.lean", NP, "UP-T07", "3.7", "G"),
    X("share_persistence", "share_persistence", "PAT", UP + "ChargeCoupling.lean", NP, "UP-T07", "3.7", "G"),
    X("neutral", "neutral", "PAT", UP + "ChargeCoupling.lean", NP, "UP-T07", "3.7", "G"),
    X("no_centre_force", "no_centre_force", "PAT", UP + "ChargeCoupling.lean", NP, "UP-T08", "3.7", "G"),
    X("signs", "signs", "PAT", UP + "ChargeCoupling.lean", NP, "", "3.7", "G"),
    X("pulse_work", "pulse_work", "PAT", UP + "ChargeCoupling.lean", NP, "the work account, every solution", "3.7", "G"),
    X("pulse_endpoint", "pulse_endpoint", "PAT", UP + "ChargeCoupling.lean", GAP,
      "an instance, proved on the open leaf Pilot.Leaf.MA.pulse_approx", "3.7", "I"),
    D("response", "every gain, coordinate and finite modal support", "3.7", "G"),
    # 3.8 the tests on observed wholes
    X("roster_residual", "roster_residual", "PAT", UP + "Wholes.lean", NP, "D_h = 0 on the 41 classified wholes", "3.8", "C"),
    X("triality", "triality", "PAT", UP + "Wholes.lean", NP,
      "an instance of quark-attributes' net_count_integrality on natural numbers of shares", "3.8", "G'"),
    X("multiplet", "multiplet", "PAT", UP + "Wholes.lean", NP, "", "3.8", "C"),
    X("encounter_counts", "encounter_counts", "PAT", UP + "Wholes.lean", NP, "", "3.8", "C"),
    X("capture_balances", "capture_balances", "PAT", UP + "Wholes.lean", NP, "", "3.8", "C"),
    X("branch_residual", "branch_residual", "PAT", UP + "Wholes.lean", NP, "", "3.8", "C"),
    X("comparison_residual", "comparison_residual", "PAT", UP + "Wholes.lean", NP, "comparison only", "3.8", "C"),
    X("decisive_predictions", "decisive_predictions", "PAT", UP + "Wholes.lean", NP,
      "the three spectra against the reported charges", "3.8", "I"),
    X("line_assignment", "line_assignment", "PAT", UP + "Wholes.lean", NP, "on CC-P05 and UP-N1", "3.8", "I"),
    X("proton_endpoint", "proton_endpoint", "PAT", UP + "Wholes.lean", NP,
      "every finite set of wholes; on BN-P05 with OPL-0102", "3.8", "G"),
    X("ce_spectator", "ce_spectator", "PAT", UP + "Wholes.lean", NP, "on OPL-0007's identity", "3.8", "G"),
    X("capacity", "capacity", "PAT", UP + "Wholes.lean", NP, "parent charge 1, N_Q ≤ 3 (SPECIFIC; widened by the draft)",
      "3.8", "S"),
    X("annihilation_count", "annihilation_count", "PAT", UP + "Wholes.lean", NP,
      "two evaluated rest energies (SPECIFIC; widened by the draft)", "3.8", "S"),
    X("ce_event", "ce_event", "PAT", UP + "Wholes.lean", NP, "the CE event's branch numbers (list (d))", "3.8", "S"),
    X("owner_totals", "owner_totals", "PAT", UP + "Wholes.lean", NP, "the CE owners' totals (list (d))", "3.8", "S"),
    X("classified_residual", "classified_residual", "PUB", "Patterns/Finite/Roster.lean", PP,
      "the library's; the one holder of the residual's check", "3.8", "C"),
    X("net_count_integrality", "net_count_integrality", "PAT", CP, NP,
      "the series' one holder of the triality statement (quark-attributes c2)", "3.8", "call"),
    X("collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "PAT", CAX, NP,
      "A3 with ROLLS-OCCUR at the input that collapses", "3.8", "call"),
    D("capacity", "every parent charge q and every capacity C", "3.8", "G"),
    D("countBound", "every charge, number of charged products, budget and unit cost", "3.8", "G"),
    D("endpoint", "every finite set of wholes, either sign of the parent's baryon number", "3.8", "G"),
    D("branchTotals", "every state type, total and family of branches, on A3 and ROLLS-OCCUR at the input", "3.8", "G"),
    D("residual", "every family of tags from the 41 registered wholes", "3.8", "C"),
    # 3.9 the constants
    X("baseline", "baseline", "PAT", UP + "Constants.lean", NP,
      "for every data d: the three historical anchors fix κ_Q, s_Q, G; the other 24 free", "3.9", "G"),
    X("full_rank", "full_rank", "PAT", UP + "Constants.lean", NP,
      "a second copy of the register; its one holder is lib-anchors c1", "3.9", "G'"),
    X("torsion", "torsion", "PAT", UP + "Constants.lean", NP, "G on the Cavendish torsion inverse: history only", "3.9", "S"),
    X("electric_action", "electric_action", "PAT", UP + "Constants.lean", NP,
      "s_Q on a Millikan reduction: history only", "3.9", "S"),
    D("anchorCoordinates", "every data edition and every three anchor values", "3.9", "G"),
    D("constants", "every data edition", "3.9", "G"),
    D("smallest", "every subset of the registered readings, every constant", "3.9", "G"),
    D("registry", "an instance at the central CODATA 2022 G (correction C8)", "3.9", "I"),
    D("calibration", "CU-P02/P13 rearranged", "3.9", "G"),
    # 3.10 the reversal
    X("involution", "involution", "PAT", UP + "Anti.lean", NP, "every factor of 𝒞 squares to the identity", "3.10", "G"),
    X("reversal_readings", "reversal_readings", "PAT", UP + "Anti.lean", NP, "", "3.10", "G"),
    X("spin_factor", "spin_factor", "PAT", UP + "Anti.lean", NP, "", "3.10", "G"),
    X("antiproton_endpoint", "antiproton_endpoint", "PAT", UP + "Anti.lean", NP, "on AS-P11, BN-P05, OPL-0102", "3.10", "G"),
    X("self_conjugacy", "self_conjugacy", "PAT", UP + "Anti.lean", NP, "", "3.10", "I"),
    X("reversed_family", "reversed_family", "PAT", UP + "Anti.lean", NP, "an instance: the reversed share family", "3.10", "I"),
    X("colour_choice", "colour_choice", "PAT", UP + "Anti.lean", NP, "an instance: 𝒞 against 𝒞′ on the line assignment",
      "3.10", "I"),
    T("Electric", "reflection_closed", "PUB", PP, "D: every circulation reversed, every energy kept", "3.10", "G",
      key="reflection_closed"),
    T("Colour", "reflection_closed", "PUB", PP, "the marked reflection", "3.10", "G", key="colour_reflection_closed"),
    D("reversals", "readings 2 to 5, each on its decoder (correction C3)", "3.10", "G"),
    D("reverseShift", "algebra", "3.10", "G"),
    D("upAnti", "an instance at 2/3 (correction C2)", "3.10", "I"),
    # the verdicts
    X("up_verdict", "up_verdict", "PAT", UP + "Export.lean", NP, "UP-V1, a bundle of seventeen goals", "3.11", "V"),
    X("anti_up_verdict", "anti_up_verdict", "PAT", UP + "Export.lean", NP, "UP-V2, a bundle of ten goals", "3.11", "V"),
]

TO_COME = {
    "c1": ("GENERAL-MOVE", ""), "c2": ("RELABEL", ""), "c3": ("KERNEL", ""), "c4": ("PART-I CLOCKS", ""),
    "c5": ("ANCHORS", ""), "c6": ("WIDEN", ""), "c7": ("THE INSTANCE", ""), "c8": ("THE JOIN", ""),
    "c9": ("THIRDS", ""),
}

POINT_TITLES = {
    "3.2": "The electric transform of the whole",
    "3.3": "Least energy, several spectra of the same whole charge, and the thirds",
    "3.4": "The lone share and its whole-turn test",
    "3.5": "Colour, flavour and spin",
    "3.6": "Inertia and gravitational coupling",
    "3.7": "Charge coupling",
    "3.8": "The tests on the observed wholes",
    "3.9": "The constants",
    "3.10": "The reversal readings",
    "3.11": "The two verdicts",
}
GATE_WORD = {"G": "GENERAL, held here", "G'": "GENERAL, a second copy (cites its holder)", "S": "SPECIFIC",
             "I": "INSTANCE (worked example)", "C": "CONSTRAINT CHECK", "V": "VERDICT (a bundle; worked example)",
             "call": "called (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def root_path(root, rel):
    if root == "DRAFT":
        return os.path.join(ART, rel.replace("/", os.sep))
    base = PUB if root == "PUB" else PAT
    return os.path.join(base, rel.replace("/", os.sep))


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0; a definition
    to the first blank line or docstring after it."""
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
                    if re.match(r"\s*let\s", ln) and ":=" not in ln[:j]:
                        j += 2          # the ":=" of a "let" inside the statement, not the proof's
                        continue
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


def find_decl(path, name):
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().replace("\r", "").split("\n")
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("not one declaration of %s in %s: %d" % (name, path, len(hits)))
    k = hits[0]
    kind = pat.match(lines[k]).group(1)
    return k + 1, kind, statement_of(lines, k, kind)


def load_decls():
    cards, drift = {}, []
    for key, name, root, rel, word, note, point, cls, goal in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (key, path))
        line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + key)
        d = {"key": key, "name": name, "root": root, "file": rel, "word": word, "note": note, "point": point,
             "cls": cls, "line": line, "kind": kind, "statement": st, "goal": None}
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % line
            local = os.path.join(PAT, rel.replace("/", os.sep))
            if os.path.isfile(local) and find_decl(local, name)[2] != st:
                drift.append(key)
        if goal:
            grel, gname = goal
            gline, gkind, gst = find_decl(os.path.join(PUB, grel.replace("/", os.sep)), gname)
            if find_decl(os.path.join(PAT, grel.replace("/", os.sep)), gname)[2] != gst:
                drift.append(gname)
            d["goal"] = {"name": gname, "file": grel, "line": gline, "statement": gst,
                         "url": PUB_URL + grel + "#L%d" % gline}
        cards[key] = d
    return cards, drift


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a>' % (E(d["url"]), E(d["file"]), d["line"])
    if d["root"] == "DRAFT":
        return ('<a class="wc" href="%s"><code>%s</code></a>, line %d (the checked draft, proved in scratch, '
                'not frozen)' % (E(DRAFT_REL), E(DRAFT_REL), d["line"]))
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    cards, drift = load_decls()
    with open(D6_LOCAL, encoding="utf-8") as fh:
        d6_ids = set(re.findall(r'\sid="([^"]+)"', fh.read()))

    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        text = text.replace("<!--FIG %s-->" % fig, read_part("fig_%s.html" % fig))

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
        if n not in cards:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        used[n] += 1
        return '<a href="#c-%s">its statement</a>' % E(n.replace(":", "-"))

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        short, lean = TO_COME[n]
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        return '<a class="tcl" href="#card-%s">%s (%s)</a> %s' % (n, lab, n, pill("TO COME"))

    def rep_f(m):
        rel, line, label = m.group(1).strip(), int(m.group(2)), m.group(3).strip()
        path = os.path.join(PUB, rel.replace("/", os.sep))
        if not os.path.isfile(path):
            raise SystemExit("{{F:%s}}: not in the public clone" % rel)
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().replace("\r", "").split("\n")
        if not re.match(r"(?:namespace|theorem|lemma|def|abbrev|structure)\s", lines[line - 1]):
            raise SystemExit("{{F:%s|%d}}: no namespace or declaration on that line" % (rel, line))
        return '<a class="ll" href="%s">%s</a>' % (E(PUB_URL + rel + "#L%d" % line), label)

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    def rep_d6(m):
        anchor, label = m.group(1).strip(), m.group(2).strip()
        if anchor and anchor not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor, anchor))
        return '<a class="d6" href="%s">%s</a>' % (E(D6_URL + ("#" + anchor if anchor else "")), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{F:([^}|]+)\|(\d+)\|([^}]+)\}\}", rep_f, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: int(p.split(".")[1])):
        ds = [d for d in cards.values() if d["point"] == point]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            body = '<pre class="src">%s</pre>' % E(d["statement"])
            if d["goal"]:
                g = d["goal"]
                body += ('<p class="gl">The goal it closes, frozen: <a class="ll" href="%s"><code>%s</code>, line %d</a>'
                         '</p><pre class="src">%s</pre>' % (E(g["url"]), E(g["file"]), g["line"], E(g["statement"])))
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s · class: %s%s · %s</p>%s</div>'
                          % (E(d["key"].replace(":", "-")), E(d["name"]), kindw, pill(d["word"]),
                             E(GATE_WORD[d["cls"]]), note, where(d), body))
    appx = "\n".join(blocks)

    rows = []
    for d in cards.values():
        if d["kind"] in ("def", "abbrev", "structure"):
            continue
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), E(GATE_WORD[d["cls"]]),
                       E(d["note"]) if d["note"] else ""))
    tc_rows = []
    for n, (short, lean) in TO_COME.items():
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s">%s</a></td><td>%s</td></tr>'
                       % (E(n), E(n), lab, pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    classes = Counter(d["cls"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("cards to come cited:", dict(tc_used))
    print("statements or goals that differ between the public clone and the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
