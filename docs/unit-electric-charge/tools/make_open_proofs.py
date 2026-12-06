# make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for unit-electric-charge.
# Written on 6 December 2026 (BUILD wave 4), in the form of docs\space-charge\tools\make_open_proofs.py (not copied:
# the rows are this document's). Fields as specs\BUILD_WAVE_1_MESSAGE.md ("The open-proofs list") and
# specs\BUILD_COMMON_v2.md (item 3, register_id) ask.
# Run: python -I -B -X utf8 make_open_proofs.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
D = "unit-electric-charge"
GB1 = "docs\\general-batch-1\\codex_draft\\GeneralBatch1.lean"
CHK1 = "CHECK-DRAFT-GENERAL-BATCH-1"


def row(ref, statement, lean_name, state, claim_served, missing, objects, kind, general, register_id=None):
    r = {"doc": D, "ref": ref, "statement": statement, "lean_name": lean_name, "state": state,
         "claim_served": claim_served, "missing": missing, "objects": objects, "kind": kind, "general": general}
    if register_id:
        r["register_id"] = register_id
    return r


OPEN = [
    row("3.4 (ii), 3.6 (iii); 4.4 (card C-U1)",
        "C-U1: for every μ > 0, ω > 0, 𝓘 ≥ 0 and j with |j| ≤ 𝓘 there are A, B with modeE μ ω A B = ω𝓘 and "
        "modeJ μ ω A B = j. (a) For every s > 0, n ∈ ℕ and j ∉ sℤ with |j| ≤ ns: a state with E/ω = ns that passes "
        "WholeTurn s (E/ω) and fails WholeTurn s J. (b) For every n ∈ ℕ and |m| ≤ n: a state with E = ωns and J = ms. "
        "(c) At 𝓘 > 0, J/𝓘 takes every value of [−1, 1]; at 𝓘 = 0 every state has J = 0 and the quotient is not "
        "defined; on both closings, taken as hypotheses, 𝓘 = ns, J = ms, n > 0, J/𝓘 = m/n, |m| ≤ n.",
        "Charge.fixed_action_every_circulation, Charge.different_turns, Charge.lattice, Charge.normalized, "
        "Charge.zero_action, Charge.closed_height",
        "proved in scratch (" + GB1 + "; " + CHK1 + ": 2 AGREE, 4 AGREE AFTER CORRECTION among these six, the "
        "corrections to their words applied); the main clause is already public: "
        "Patterns.Finite.Algebra.single_mode_realizable (its reverse direction, E/ω = 𝓘) and "
        "InternalWaveSpeed.electric_realization",
        "3.4: the observed whole charges select the turn over the common phase (the title's clause); 3.6 (iii): the "
        "two statements of charge in events are independent",
        "No mathematics: the freeze, placement and review in the one batch after every document is built (the "
        "author, 6 December 2026); at the merge the main clause becomes a call of single_mode_realizable, and the "
        "card's new content is (a) to (c).",
        "Geometry (the Form of K_Q); Granularity (the closings of the turn and of the common phase); observations "
        "OC-1, OC-6 (for the selection, not for the card)",
        "DERIVABLE (pure mathematics; proved in scratch; main clause ALREADY public)",
        "yes: every μ, ω > 0, 𝓘 ≥ 0, |j| ≤ 𝓘, s > 0, n ∈ ℕ, m ∈ ℤ"),
    row("3.7 (i); 4.7 (card C-U2)",
        "C-U2: for every μ > 0 and every unit direction d of the value plane: no function g : ℝ → ℝ has "
        "J(X, V) = μ ε(X, V) = g(β(X, d)) on every state with X ≠ 0; and for every t > 0 and X, V: "
        "β(tX, d) = β(X, d), J(tX, tV) = t²J(X, V), J(X, −V) = −J(X, V). (Stronger, by the check's K2: no function "
        "of X alone gives J.)",
        "Charge.registered_angle_not_charge (instance Charge.fourfold)",
        "proved in scratch (" + GB1 + "; " + CHK1 + ": AGREE)",
        "3.7: an angle alone does not read charge (the attribute check; the constraint on any reading of a tilt); "
        "force-electrostatic-overlap route (d), LF-8",
        "No mathematics: the freeze and placement in the batch; its scaling clause repeats "
        "Forces.Projection.scaled_mode (cite it at the merge).",
        "Geometry (K_Q; the angle between two spaces, GEO-X-17, is not yet defined)",
        "DERIVABLE (pure mathematics; proved in scratch)",
        "yes: every μ > 0, every unit direction d, every t > 0",
        "R100"),
    row("4.8, 5.2, 5.4 (relabel c3)",
        "Docstrings only, statement hashes unchanged: electric_cycles_differ: 'its whole-turn conjuncts are C-U1 (a) "
        "at s = n = 1, j = 1/3; its two readings are computed on thirdsMode'; tripPhase_not_implied: 'Instance of "
        "tripPhase_not_implied_general'; third_phase_multipliers: 'Instance of whole_turn_charge'; "
        "Patterns.Analysis.Electric (module docstring and whole_turn_charge): CU-P11 'UNTRACED' becomes the "
        "standing-wave axiom (AXIOM) with TURN-Q (UNTRACED, selector) and TRIP-DOMAIN (not yet understood) named "
        "apart, and P5 'UNTRACED' becomes DEFINITION (DEF Q-1).",
        "CollapseFromObservation.Trips.electric_cycles_differ, CollapseFromObservation.Trips.tripPhase_not_implied, "
        "Patterns.Analysis.Electric.third_phase_multipliers, Patterns.Analysis.Electric (docstrings)",
        "to come (docstrings only)",
        "5.2, 5.4: the Lean's labels at today's strength; the three SPECIFIC statements named as instances",
        "The Lean writer of the patterns root, after the batch's freeze (no Lean is written until every wave is "
        "built).",
        "none (labels)",
        "DERIVABLE (no mathematics: labels only)",
        "not a statement; the three statements it relabels are SPECIFIC and are named instances"),
    row("3.4 (i), 3.7 (iii), 3.8 (COMMON-READING)",
        "For every μ > 0, ω > 0 and every single-mode state with X = (A cos ωτ, B sin ωτ) and P = μẊ: the canonical "
        "coefficients b = (√(μω) X + iP/√(μω))/√2, b± = (b₁ ∓ i b₂)/√2 satisfy |b₊|² + |b₋|² = modeE μ ω A B / ω "
        "and |b₊|² − |b₋|² = modeJ μ ω A B; so on the same state the common phase's reading (commonRates) is E/ω "
        "and the turn's (electricTurnRates) is J.",
        None,
        "owed derivation (mathematics; derived on the published page, CU-E2; no Lean statement)",
        "3.4: the common phase's action is 2π𝓘 on the states of C-U1; 3.7 (iii): the sphere's height is J/𝓘",
        "No Lean statement joins the amplitudes (modeJ, modeE) to the cycles' readings on the coefficients b.",
        "Geometry (the Form of K_Q)",
        "DERIVABLE (pure mathematics; one line; for Codex)",
        "yes: every μ, ω > 0, every A, B"),
    row("3.6 (i), 3.8 (HISTORY-SUM)",
        "For every family of histories of collapses that contains, for each collapse, a history with that collapse "
        "alone, and every total that is constant between collapses: the total is kept on every history of the "
        "family exactly when it is kept at every collapse (necessity: the one-collapse histories; sufficiency: the "
        "change on a history is the sum of its changes at its collapses).",
        None,
        "owed derivation (mathematics; derived on the published page, CU-A12 and CU-E5; no Lean statement)",
        "3.6 (i): kept in every collapse ⟺ kept on every history",
        "No Lean statement; the statement is a sum over finitely many changes.",
        "Collapse (the histories of collapses; its keeping of totals)",
        "DERIVABLE (pure mathematics; one line)",
        "yes: every finite history, every total"),
    row("3.3 (iv) (the two constants)",
        "For every κ₁, κ₂ > 0, ħ > 0, m₁ ∈ ℤ, m₂ ∈ ℤ with m₂ ≠ 0 and every b: |κ₁m₁ħ + κ₂m₂ħ| ≤ b ⟺ "
        "|κ₂/κ₁ + m₁/m₂| ≤ b/(κ₁|m₂|ħ).",
        None,
        "owed (algebra shown on the page; no Lean statement)",
        "3.3 (iv): the neutrality bounds test the one κ_Q",
        "No Lean statement (division by κ₁|m₂|ħ > 0).",
        "Geometry (one K_Q for every family); observations OC-5",
        "DERIVABLE (pure mathematics; one line)",
        "yes"),
    row("3.2, 3.8 (n1)",
        "From the Geometry: one trip of action A round a closed turn of a wave's space multiplies the wave by "
        "e^(iA/ħ), the same for every trip, with no loss (the standing-wave axiom's 'Proof to write').",
        "AttrStandingWaves.phase_from_geometry (draft, a GAP)",
        "owed derivation (the axiom's file; derivation task DT-2)",
        "3.2 to 3.6: the whole steps would be DERIVED from the Geometry, not only on the AXIOM",
        "The step of the Geometry that fixes one trip's phase to its action over ħ; the action of the trip is proved "
        "(3.1).",
        "Geometry; Granularity (its admissible standing waves); observation ANCHOR-EXT",
        "DERIVABLE (the author: 'which we can prove with geometry'); until then AXIOM",
        "yes: every closed turn of every space"),
    row("3.2, 3.5, 3.8 (n2)",
        "TRIP-DOMAIN: which waves make their own trips (the whole or each mode; each space, D-SPACE, or only the "
        "whole configuration, D-JOINT).",
        None,
        "owed (an observation or a property of Granularity; the axiom's file is its home)",
        "3.5: whether a separated fraction can pass with the opposite phase on another space; 3.6 (ii): whole "
        "values at every reading",
        "Which domain is physical: the deciding data (a resolved number of whole units per part in a distinguishing "
        "preparation) is not on file.",
        "Granularity (its admission); Collapse (which outcomes leave as wholes); observations OC-6",
        "JUST IS candidate, or OBSERVATION decides (the author, 30 November 2026: 'The science can tell us')",
        "yes",
        "R053"),
    row("3.4 (iv), 3.8 (n3)",
        "Whether the common oscillator phase of the electric wave is a closed turn of the Geometry on which the "
        "standing-wave axiom acts (then 𝓘 ∈ ħℤ as well as J_Q ∈ ħℤ, and cos θ = m/n).",
        None,
        "owed (TURN-Q, the selector's; space-charge DT-1)",
        "3.4: whether the polarization angle takes only the values m/n",
        "Which cycles are closed turns of the Geometry is not settled; no observation on file reads an electric "
        "wave's energy (pattern-charge 2.10), so none named yet decides it.",
        "Geometry (the turns of K_Q); Granularity (which cycles close)",
        "OBSERVATION decides (none named yet), or DERIVABLE from the Geometry's turns",
        "yes"),
    row("3.3, 3.8 (n4)",
        "Why each tagged whole occupies its observed step (the proton +1 by QD1 and AN-8; the electron −1 by 3.3 "
        "with OC-5).",
        None,
        "owed (instances in the particle documents)",
        "the particle documents' charges, as instances of 3.2 and 3.3",
        "No construction on file gives a tagged whole's step; it is read from observation.",
        "Geometry (each particle's pattern); observations AN-8, OC-5",
        "OBSERVATION decides (read from observation)",
        "the general statement is 3.2 and 3.3; each particle is an instance in its own document"),
    row("3.8 (n5)",
        "A composite's charge when its parts overlap on one mode (DEF Q5c): how a composite's electric wave is "
        "formed from its parts' waves, and whether the cross terms ε(x, q) + ε(y, p) vanish.",
        None,
        "owed derivation (with space-charge b4)",
        "Q5c: a composite's charge as the sum of its parts'",
        "No construction on file gives a composite's joint wave; eps_add is proved.",
        "Geometry (the pairing of the parts' waves, OV-0, OV-1); Collapse (whether overlapped wholes are tested as "
        "one assembled wave: OPT-JOINT)",
        "DERIVABLE (after OPT-JOINT)",
        "yes",
        "R010"),
    row("3.5 (iii), 3.6, 3.8 (n6)",
        "Which waves leaving an event are separated wholes (make their own trips).",
        None,
        "owed (TRIP-DOMAIN with the outcome of the Collapse; how the Collapse works is out of scope)",
        "3.5 (iii): the exclusion of separated fractions on D-SPACE applies to them",
        "What the Collapse leaves as separate wholes is not recorded as a property of the Collapse.",
        "Collapse (its outcomes); Granularity (TRIP-DOMAIN)",
        "JUST IS candidate (a property of the Collapse's outcomes), or OBSERVATION decides",
        "yes"),
    row("3.8 (n7)",
        "How the effective transported charge near e/3 measured inside fractional Hall samples (Saminadayar et al. "
        "1997; de-Picciotto et al. 1997) is read from the waves: the charge-coupling response of the apparatus.",
        None,
        "owed derivation",
        "7.5: the in-sample observation as a constraint on transport inside matter, not on separated wholes",
        "The charge-coupling response is not built.",
        "Geometry (K_Q and the charge-coupling space K_E); observations (the two noise experiments, a4)",
        "DERIVABLE once the charge-coupling response is built",
        "yes"),
    row("7.5, 7.10 (a4)",
        "Each observation marked a4 in 7.5 read at its primary source at every printed digit, with its uncertainty "
        "and unit: Dylla and King 1973, Bressi et al. 2011, Baumann et al. 1988, LaRue, Fairbank and Hebard 1977, "
        "Halyo 2000, Lee et al. 2002, Kim et al. 2007, the microsphere search of 2014, Saminadayar et al. 1997, "
        "de-Picciotto et al. 1997, Anderson 1933, STAR 2011, AMS 2018, Rochester and Butler 1947.",
        None,
        "owed (sources; for Codex)",
        "3.3 (iii) and E2: the bounds at full precision; E1: the searches",
        "The files hold these at rounded or no digits.",
        "observations",
        "OBSERVATION",
        "not a statement"),
    row("3.3 (ii) (held by space-charge: b5 and the observer in motion)",
        "Which clock of M3,1 the electric space's clock τ_Q is, with CU-E1 (dτ_Q = f dt) traced; and the electric "
        "wave's readings for an observer in any motion.",
        None,
        "owed (held by space-charge)",
        "3.3 (ii): the physical reading of 'every clock rate'; E4",
        "GEO-Q-5 is MISSING; no statement reads the electric wave on a moving centre.",
        "Geometry (the clocks of M3,1)",
        "DERIVABLE once the identification is set",
        "yes"),
    row("3.1 (held by space-charge: b3)",
        "W.TRACE.QCFIGE: the data of finite energy on the line and summable modal data correspond both ways, "
        "carrying the energy and the turning.",
        None,
        "owed derivation (pure mathematics; held by space-charge)",
        "3.1 (i): the turn's action on every wave of finite energy (today on every modal wave)",
        "The Parseval identification on the domain of finite energy is not written.",
        "Geometry (the Form of K_Q)",
        "DERIVABLE (pure mathematics)",
        "yes"),
    row("3.1, 3.2, 3.5, 3.6, 3.7 (held by attr-standing-waves)",
        "The general statements of attr-standing-waves' draft that this page calls: turn_action_general, "
        "tripPhase_not_implied_general, shared_action_unit, domain_tests_general, opposite_phase, "
        "change_requires_collapse, existing_readings_carry_iff, separating_pair_iff (statements in Appendix C.2).",
        "AttrStandingWaves.* (draft)",
        "proved in scratch (CHECK-DRAFT-ATTR-STANDING-WAVES: 22 AGREE, 3 AGREE AFTER CORRECTION in all)",
        "3.1 (ii), (iv); 3.2 (iii); 3.5 (ii); 3.6 (ii); 3.7 (iv)",
        "The freeze, placement and review in the batch, at their holder.",
        "Granularity (the whole-turn test, the domains); Geometry (isometric turns); Collapse (change only at a "
        "collapse)",
        "DERIVABLE (pure mathematics; proved in scratch)",
        "yes (each over its whole class)",
        "R264"),
]

PROPS = [
    {"object": "Collapse", "property": "keeps every declared total",
     "statement": "Every collapse keeps every total the conservation axiom A3 declares kept; the electric total, so "
                  "the charge q = κ_Q J_Q, is one of them (A3, item 5).",
     "status": "DERIVED from A3 (collapse_keeps_of_conservation, Lean root, proved, review pending) on ROLLS-OCCUR",
     "serves": "2.6, 3.6 (i)", "register_id": "R132"},
    {"object": "Collapse", "property": "ROLLS-OCCUR at the input that collapses",
     "statement": "The rolls of a collapse occur at the input that collapses (RollsOccurAt passes Occurs b), and A3 is "
                  "read per roll there.",
     "status": "JUST IS candidate (its occurring; registry 2.1); UNTRACED as a formalization",
     "serves": "3.6 (i)"},
    {"object": "Collapse", "property": "a whole's charge changes only in a collapse",
     "statement": "Between collapses a whole turning is continuous with whole values, so constant; a change between "
                  "whole endpoints is a whole number of steps and needs a collapse in between.",
     "status": "DERIVED (change_requires_collapse, draft; turning_const_of_whole, placed, reviewed) on the "
               "standing-wave axiom and continuity on the Form",
     "serves": "2.6, 3.6 (ii)"},
    {"object": "Collapse", "property": "kept totals alone allow every separated pair",
     "statement": "The keeping of totals alone allows an outcome with a separated pair (q, −q) for every q; the "
                  "exclusion of separated fractions is the standing-wave axiom's, on D-SPACE.",
     "status": "DERIVED (q + (−q) = 0; 3.6 (iii))", "serves": "2.6, 3.6 (iii)"},
    {"object": "Collapse", "property": "which outcomes leave as separated wholes",
     "statement": "Which waves leaving an event make their own trips (separated wholes).",
     "status": "NOT YET UNDERSTOOD (n6); how the Collapse works is out of scope", "serves": "3.5 (iii), 3.6",
     "register_id": "R053"},
    {"object": "Collapse", "property": "every change at once",
     "statement": "Every change, a collapse's included, acts at once (A3.4).",
     "status": "AXIOM (A3.4); JUST IS candidate as a property of the Collapse (central insight 3)",
     "serves": "3.6, E3"},
    {"object": "Collapse", "property": "how overlapped wholes are tested",
     "statement": "At an option where several wholes' waves overlap, whether each is tested on its own or one "
                  "assembled wave is tested; on it rests a composite's charge.",
     "status": "NOT YET UNDERSTOOD (n5; OPT-JOINT)", "serves": "3.8 (n5)", "register_id": "R010"},
    {"object": "Granularity", "property": "whole turns (the standing-wave axiom)",
     "statement": "A wave that makes its own trips round a closed turn exists exactly when one trip's multiplier "
                  "e^(2πiJ/ħ) is 1, that is J ∈ ħℤ.",
     "status": "AXIOM (the author's 'yes', 2 December 2026); DERIVED on it (wave_exists_iff_wholeTurn, "
               "electric_whole_turn); its proof from the Geometry NOT YET UNDERSTOOD (n1)",
     "serves": "2.2, 3.2 to 3.6"},
    {"object": "Granularity", "property": "one unit for every space",
     "statement": "The unit of the whole-turn test is the same for every internal space: s = ħ.",
     "status": "JUST IS (registry 3.1: ħ, OBSERVED, used as the anchor); one unit by the axiom's wording (AN-1)",
     "serves": "2.3, 3.2 (iii), 3.3 (i)"},
    {"object": "Granularity", "property": "every whole step occupied",
     "statement": "Every whole step of either sign has a wave, and zero is occupied by waves with energy.",
     "status": "DERIVED (electric_realization, circular_witness, three_senses)", "serves": "2.2, 3.2 (v), 3.7 (iv)"},
    {"object": "Granularity", "property": "its values read the same on every clock",
     "statement": "Re-read on a clock of any rate f > 0, the turning and the charge are unchanged, so the set of "
                  "whole steps and the step are the same for every observer's clock rate.",
     "status": "DERIVED (clockChange_modal, placed, reviewed) on CU-E1 (UNTRACED)", "serves": "2.3, 3.3 (ii)"},
    {"object": "Granularity", "property": "TRIP-DOMAIN",
     "statement": "Which waves make their own trips: each space's wave (D-SPACE) or only the whole configuration "
                  "(D-JOINT).",
     "status": "JUST IS candidate, or OBSERVATION decides", "serves": "2.5, 3.5", "register_id": "R053"},
    {"object": "Granularity", "property": "which cycle closes",
     "statement": "The closing acts on the value-plane turn (selected by the observed whole charges); whether it "
                  "acts on the common oscillator phase too.",
     "status": "the turn: UNTRACED (TURN-Q), selected by observation (3.4 (iv)); the common phase: NOT YET "
               "UNDERSTOOD (n3)",
     "serves": "2.4, 3.4"},
    {"object": "Granularity", "property": "how the returns of several spaces combine",
     "statement": "The return of a whole on several spaces is the product of their returns (PRODUCT-RETURN).",
     "status": "NOT YET UNDERSTOOD (UNTRACED as physics)", "serves": "3.5 (ii)"},
    {"object": "Geometry", "property": "the Form of K_Q",
     "statement": "K_Q is the interval with held ends, two values with one sense of turning, the action S_Q and "
                  "finite energy.",
     "status": "NOT YET UNDERSTOOD why (UNTRACED, selected: sufficient, not unique)", "serves": "every point",
     "register_id": "R102"},
    {"object": "Geometry", "property": "the turn's action and return",
     "statement": "The value-plane turn has action 2πJ_Q on every modal wave and returns every wave.",
     "status": "DERIVED (signed_turn_integral, electric_turn_action, electric_turn_returns)", "serves": "2.1, 3.1"},
    {"object": "Geometry", "property": "TURN-Q",
     "statement": "The value-plane turn is the turn whose trips read the charge.",
     "status": "UNTRACED (the selector's); its reason: the observed whole charges (3.4 (iv))",
     "serves": "2.4, 3.1, 3.2, 3.4"},
    {"object": "Geometry", "property": "one space for every family",
     "statement": "Every family's charge is read on the one K_Q with one κ_Q.",
     "status": "DEFINITION (DEF Q-1) with axiom A2 (electric charge's own space; JUST IS, registry 1.1); tested by "
               "OC-5", "serves": "2.3, 3.3"},
    {"object": "Geometry", "property": "the angle between two spaces",
     "statement": "The angle between K_Q and another space, and a reading of it (a tilt).",
     "status": "NOT YET UNDERSTOOD (GEO-X-17, MISSING); the possibility is assumed to exist until it is proved not "
               "to (the author, 6 December 2026)", "serves": "2.7, 3.7, 7.4"},
    {"object": "Geometry", "property": "the clock of K_Q",
     "statement": "Which clock of M3,1 the electric space's clock τ_Q is.",
     "status": "NOT YET UNDERSTOOD (space-charge b5; GEO-Q-5 MISSING)", "serves": "3.3 (ii), (v)"},
]


def main():
    with open(os.path.join(DOC, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(OPEN, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    with open(os.path.join(DOC, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(PROPS, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("OPEN_PROOFS rows:", len(OPEN), " OBJECT_PROPERTIES rows:", len(PROPS))
    by = {}
    for p in PROPS:
        by[p["object"]] = by.get(p["object"], 0) + 1
    print(by)


if __name__ == "__main__":
    main()
