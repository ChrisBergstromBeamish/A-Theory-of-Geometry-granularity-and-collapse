# make_open_proofs.py: writes ..\OPEN_PROOFS.json (the Lean statements and owed derivations the page waits on;
# BUILD_WAVE_1_MESSAGE.md, "The open-proofs list") and ..\OBJECT_PROPERTIES.json (what the page needs of the
# Collapse, the Granularity and the Geometry; BUILD_COMMON_v2.md, addition 3).
# Written on 6 December 2026 (BUILD wave 3, space-charge). Run: python -I -B -X utf8 make_open_proofs.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
D = "space-charge"


def row(ref, statement, lean_name, state, claim, missing, objects, kind, general, register_id=None, lean=None):
    r = {"doc": D, "ref": ref, "statement": statement}
    if lean:
        r["lean"] = lean
    r.update({"lean_name": lean_name, "state": state, "claim_served": claim, "missing": missing,
              "objects": objects, "kind": kind, "general": general})
    if register_id:
        r["register_id"] = register_id
    return r


OPEN = [
    row("3.6, 4.6 (card c6)",
        "For every index type with decidable equality, every finite nonempty set S of electric modes, every μ > 0, "
        "every ω with ω_n > 0 for every n, every signed reading J : ι → ℝ and every E: (i) there are displacements "
        "and velocities X, V with modeJ μ (X n) (V n) = J n for every n ∈ S and Σ_{n∈S} modeEnergy μ (ω n) (X n) (V n) "
        "= E exactly when Σ_{n∈S} ω_n |J_n| ≤ E; (ii) for a finite nonempty index, no finite set of integer signatures "
        "contains every signature with an even sum.",
        "Patterns.Finite.Modal.modal_spectrum_realizable", "to come (to state; freeze now)",
        "3.6 for many modes at once; bsm-new-particles 2.5 and 3.5; quark-up 3.3 (held here for the series)",
        "Nothing mathematical: the two halves per mode (mode_bound, single_mode_realizable) and the summed bound are "
        "on file; the joint statement is not written, frozen or proved.",
        "Geometry (the Form of K_Q, its modal coordinates); no observation",
        "DERIVABLE (pure mathematics on modal coordinates; writer Codex)", "yes: every finite set of modes, every "
        "spectrum, every reading"),
    row("3.1, 3.13 (b1)",
        "Premises P1 to P4 and P6 of the Form of K_Q (the interval with held ends, two values with one sense of turning, "
        "the action S_Q, finite energy) derived from the Geometry, Granularity and Collapse; or a constraint, beyond the "
        "selector's targets T1 to T9, that tells the Form from every other spectrum with a positive least lowest "
        "frequency (candidate 5 among them).",
        None, "owed derivation",
        "2.1 and 3.1 (why the space has this Form); the title's 'selected'",
        "No source: the three objects' mathematics for this space is not on file, and the author's constraint (his "
        "words of 2 December 2026, 'using a consraint based approach') is not written in the selector's list.",
        "Geometry (the Form); Granularity and Collapse (not yet named); observations: the selector's deciding "
        "observations (ω_n/ω_1 = n, nodal profiles, frequencies at different amplitudes)",
        "OBSERVATION decides between the Forms, or DERIVABLE once the author's constraint is written",
        "yes: every Form of the class", register_id="R102"),
    row("3.8, 3.13 (b2)",
        "From the Geometry: one trip of action A round a closed turn of the wave's space multiplies the wave by "
        "e^(iA/s), with no loss, s the one unit of Planck's action.",
        None, "owed derivation (the standing-wave axiom's 'Proof to write')",
        "2.8 and 3.8: the whole steps rest on the axiom; its proof would make them DERIVED from the Geometry",
        "The step of the Geometry that sets one trip's phase to A/s; the Granularity's tensor reaches whole values on "
        "its own premise (C-LIFT), not from the Geometry alone.",
        "Geometry; Granularity (the admissible standing waves); observation: ANCHOR-EXT (OBSERVED)",
        "DERIVABLE (the author: 'which we can prove with geometry'); until then AXIOM", "yes: every space, every turn"),
    row("3.9, 3.13",
        "TRIP-DOMAIN: which waves make their own trips; whether the waves that exist are those of D-SPACE (each "
        "space's return is 1) or of D-JOINT (only the product of the seven returns is 1).",
        None, "owed (an observation or a property of Granularity)",
        "2.9 and 3.9 (whether a lone part whose turning is not whole can pass with another space carrying the phase)",
        "Which domain is physical: a property the three objects do not yet settle; the deciding data named on file "
        "(a resolved number of whole units per part through a distinguishing preparation) is not on file.",
        "Granularity (its admission of wholes); Collapse (its filter's domain); observations: OC-6 does not decide",
        "JUST IS candidate, or OBSERVATION decides (the author: 'The science can tell us')", "yes",
        register_id="R053"),
    row("3.9 (the general form of D-JOINT against D-SPACE)",
        "For every finite index of spaces and every reading x: DSpace x implies DJoint x; DJoint x and not DSpace x "
        "exactly when Σx ∈ ℤ and some x_i ∉ ℤ.",
        "domain_tests_general (C3-DOMAIN, held by force-strong-overlap)", "to come",
        "3.9: the general statement whose instance joint_support is",
        "Written as a card at force-strong-overlap; not frozen or proved.",
        "Granularity (the test of a whole on several spaces)", "DERIVABLE (pure mathematics)", "yes: every finite index",
        register_id="R264"),
    row("3.2, 3.3, 3.13 (b3, the identification)",
        "The data of finite energy on the line, H¹₀ × L² for the two values, and summable modal data correspond both "
        "ways, carrying the energy, the turning, the signed moments and the free evolution; in particular P_n = μẊ_n, "
        "J_Q = ΣJ_n and E_Q = ΣE_n from the interval integrals (the gap W.TRACE.QCFIGE; gaps 32 to 34).",
        None, "owed derivation (pure mathematics)",
        "2.2, 2.3 and 3.2, 3.3 on every wave of finite energy (today on every modal wave and on smooth waves)",
        "The Parseval identification on the domain of finite energy is not written; the selector's targets are read "
        "on modal data until it is.",
        "Geometry (the Form of K_Q)", "DERIVABLE (pure mathematics; for Codex)", "yes"),
    row("3.13 (b3, what 'granular' fixes)",
        "What the Granularity fixes on the electric line: a largest frequency, a least length, a finite number of "
        "modes in a whole, or another; with it, whether every physical electric wave is a finite sum of modes.",
        None, "owed (the author's premise, then a derivation)",
        "2.13 (b3): every physical wave as a sum of modes",
        "The Granularity's top frequency (GRN-U) is not fixed; the author asked for 'the PREMISE and proof that the "
        "universe if fundamentally granular' (2 December 2026).",
        "Granularity", "JUST IS candidate (the register's TOP-FREQ)", "yes", register_id="R064"),
    row("3.1 (candidate 5's equation)",
        "The Euler-Lagrange equation of S = (α/2)∫∫(|u̇|² − v²|u′|² − Ω₀²|u|²) on [0, L] with fixed ends is "
        "ü = v²u″ − Ω₀²u, and its separated solutions on sin(nπξ/L) have ω̃_n² = v²(nπ/L)² + Ω₀².",
        None, "owed derivation (pure mathematics)",
        "3.1 (ii): candidate 5 as an action, not only as a spectrum (c2 states its spectrum by definition)",
        "Not written in Lean; c2 carries the spectrum as the definition restSpectrum.",
        "Geometry (a Form of K_Q)", "DERIVABLE (pure mathematics; for Codex)", "yes: every Ω₀ > 0, L, α, v > 0"),
    row("3.10, 3.13 (b4)",
        "How the electric wave of a whole made of particles (an atom, a nucleus, a hadron) is formed from its parts' "
        "waves; with it, whether the cross terms ε(x, q) + ε(y, p) vanish, so that the whole's charge is the sum of "
        "the parts'.",
        None, "owed derivation (after the author's setup)",
        "Q5c of the definition: charge adds over parts",
        "No construction on file gives a composite's joint wave; the identity eps_add is proved.",
        "Geometry (the pairing of the parts' waves, OV-0, OV-1); Collapse (whether overlapped wholes are tested as one "
        "assembled wave: the register's OPT-JOINT)",
        "DERIVABLE once the setup is given", "yes: N parts", register_id="R010"),
    row("3.12, 3.14 (b5)",
        "Which clock of M3,1 the electric space's clock τ_Q is (the observer on a platform at the particle's place, "
        "the particle's own clock when it moves, or another); with it, CU-E1 (dτ_Q = f dt) traced.",
        None, "owed (the author's answer, then a derivation)",
        "2.12 and 2.14 (ii): the physical reading of c1; A3 item 2 applied to the electric energy",
        "GEO-Q-5 is MISSING: no file identifies τ_Q with a clock of M3,1.",
        "Geometry (the fibre over each event, the clocks of M3,1)", "DERIVABLE once the identification is set", "yes"),
    row("3.12 (the moving observer)",
        "The electric wave's readings (energy, turning, charge) for an observer in any motion relative to the wave's "
        "place.",
        None, "owed derivation",
        "2.12: the reading on a moving centre (DEF QB1)",
        "No statement on file reads the electric wave on a moving centre; moving_observer_reads (Part I) gives what an "
        "observer in motion reads of an amount, and b5 must say which clock τ_Q is first.",
        "Geometry (clocks and rulers of M3,1)", "DERIVABLE (after b5)", "yes: every motion"),
    row("3.12 (c1 as a call)",
        "For every internal space, every clock rate f > 0 and every modal wave: the totals read on the other clock "
        "(energy times f, turning and charge kept) - object-geometry's card c1 (ii), modal_totals_kept, of which "
        "clockChange_modal is the K_Q instance.",
        "modal_totals_kept (object-geometry c1 (ii))", "to come (held by object-geometry)",
        "2.12: c1 becomes a one-line call of the general statement",
        "Not frozen or proved at its holder; clockChange_modal is placed and general on K_Q meanwhile.",
        "Geometry (every internal space)", "DERIVABLE (mathematics)", "yes: every internal space",
        register_id="R221"),
    row("7.2 (the general class of a specific statement)",
        "For every s ≠ 0 and every pair of circular actions a, b of opposite sense in one mode: the ordinary action is "
        "a + b and the signed action a − b; every pair with a + b ∈ sℤ and a − b ∉ sℤ passes a test on the ordinary "
        "action and fails the whole-turn test on the signed one.",
        None, "owed statement (gate point 5a)",
        "3.9: why the turning tested must be the signed one (the selector's reason for TURN-Q)",
        "ordinary_action_counterexample on file is one pair (2s/3, s/3), SPECIFIC; the general class is not stated.",
        "Granularity (the whole-turn test); Geometry (the value-plane turn)", "DERIVABLE (pure mathematics)",
        "yes (replaces a SPECIFIC statement)"),
    row("7.2 (the general form of a specific statement)",
        "For every s ≠ 0 and every J ∉ sℤ: route families that add only what the turn returns leave a wave while the "
        "whole-turn test fails; so the turn's return does not imply the whole-turn test.",
        None, "owed statement (gate point 5a)",
        "3.7: without the axiom the derivation stops (the turn selects no value)",
        "tripPhase_not_implied on file is one value (J = 1/2, s = 1), SPECIFIC.",
        "Granularity; Geometry", "DERIVABLE (pure mathematics)", "yes (replaces a SPECIFIC statement)"),
    row("3.3, 3.11 (reviews owed: list (a))",
        "The independent reviews of the 47 cards of the electric page marked 'PROVED, review pending' (the twelve "
        "constants cards, the round r1 proofs, the pilot closures) and the re-audit of the repair-round statements "
        "Q_VAR_euler, Q_VAR_Jdot and Q_SCALE_family_general.",
        None, "proved; review pending",
        "3.2, 3.3, 3.11 at REVIEWED strength (today PROVED, review pending)",
        "A review receipt for each; no mathematics is missing.",
        "Geometry (the Form of K_Q); observations: Millikan's rows (OBSERVED, through IMPORT reductions)",
        "DERIVABLE (proved; review only)", "yes, each as its card states"),
    row("3.8, 3.11 (the step relation)",
        "The step relation Δ = κ_Q s_Q traced: that the charge step an observation resolves (Millikan's drop "
        "differences) is one unit of turning times κ_Q.",
        None, "owed (UNTRACED premise)",
        "3.11: the test of s_Q by the 1913 drops",
        "By the definition and the axiom, q = mκ_Q s for a wave making its own trips; that the observed step is m = 1 "
        "of a whole is the untraced link.",
        "Granularity (whole steps); observations (Millikan 1913, through Stokes's drag, IMPORT)",
        "OBSERVATION decides, with the derivation on the axiom", "yes"),
    row("2.14, 3.14 (b7)",
        "The sentence the index asks for: how the electric charge space sharpens the account of gravity of Part I.",
        None, "owed (the author's word)",
        "2.14: the index's sentence for K_Q",
        "On file: the electric energy is an entry of the complete amount that q does not set; it converts by f while q "
        "does not (on b5); Document 6's roadmap of charged particles moving outwards is a stub. The sentence is the "
        "author's question b7.",
        "Geometry; Collapse (A3 item 5); observations: DO-8", "HINT first (the author's), then DERIVABLE", "yes"),
]

PROPS = [
    {"object": "Collapse", "property": "keeps every declared total",
     "statement": "Every collapse keeps every total that the conservation axiom A3 declares conserved; the electric "
                  "total J_Q, so the charge q = κ_Q J_Q, is one of them (A3 item 5).",
     "status": "DERIVED from A3 (collapse_keeps_of_conservation, Lean root, proved, review pending), on ROLLS-OCCUR "
               "at the input that collapses (UNTRACED as a formalization)",
     "serves": "2.3, 3.3", "register_id": "R132"},
    {"object": "Collapse", "property": "ROLLS-OCCUR at the input that collapses",
     "statement": "A roll of the Collapse occurs at the input that collapses (RollsOccurAt passes Occurs b), and A3 "
                  "is read per roll there; over every input vector the same reading would force every conserved "
                  "reading to zero, so only the form at the input that collapses can hold.",
     "status": "JUST IS candidate: a property of the Collapse's occurring, not a statement about how it works "
               "(registry 2.1); UNTRACED as a formalization; for the audit of the Collapse",
     "serves": "3.3"},
    {"object": "Collapse", "property": "a whole's charge changes only in a collapse",
     "statement": "Between collapses a whole turning is a continuous function of the clock reading with values in "
                  "sℤ, so it is constant; a change of a whole's charge is made only in a collapse, by a whole number of "
                  "steps.",
     "status": "DERIVED: turning_const_of_whole (c4, placed, reviewed) with free_evolution_conserves (reviewed) and "
               "the standing-wave axiom",
     "serves": "2.8, 3.8 (Q1d)"},
    {"object": "Collapse", "property": "how overlapped wholes are tested",
     "statement": "At an option where several wholes' waves overlap, whether each whole is tested on its own or one "
                  "assembled wave is tested; on it rests how a composite's electric wave is formed and whether its "
                  "charge is the sum of the parts'.",
     "status": "NOT YET UNDERSTOOD (b4; the register's OPT-JOINT)",
     "serves": "3.10, 3.13 (b4)", "register_id": "R010"},
    {"object": "Granularity", "property": "whole turns (the standing-wave axiom)",
     "statement": "A wave that makes its own trips round a closed turn exists exactly when one trip's multiplier "
                  "e^(2πiJ/s) is 1, that is J ∈ sℤ.",
     "status": "DERIVED on the axiom (wave_exists_iff_wholeTurn, signed_return_iff); the axiom: AXIOM, its proof from "
               "the Geometry NOT YET UNDERSTOOD (b2)",
     "serves": "2.8, 2.9, 3.8, 3.9"},
    {"object": "Granularity", "property": "one unit for every space",
     "statement": "The unit of the whole-turn test is the same for every internal space, s = ħ.",
     "status": "JUST IS (registry 3.1: ħ, OBSERVED, used as the anchor); one unit: DEFINED by the axiom (AN-1)",
     "serves": "2.8, 2.11, 3.8, 3.11"},
    {"object": "Granularity", "property": "TRIP-DOMAIN",
     "statement": "Which waves make their own trips: each space's wave (D-SPACE) or only the whole configuration of "
                  "the seven spaces (D-JOINT).",
     "status": "JUST IS candidate, or OBSERVATION decides (the author, 30 November 2026: 'The science can tell us')",
     "serves": "2.9, 3.9", "register_id": "R053"},
    {"object": "Granularity", "property": "how the returns of several spaces combine",
     "statement": "The return of a whole is the product of its spaces' returns (PRODUCT-RETURN).",
     "status": "NOT YET UNDERSTOOD (UNTRACED as physics)",
     "serves": "3.9"},
    {"object": "Granularity", "property": "a physical wave as a finite sum of modes",
     "statement": "What 'granular' fixes on the electric line (a largest frequency, a least length, a finite number of "
                  "modes, or another), so that every physical electric wave is a sum of modes.",
     "status": "JUST IS candidate (the register's TOP-FREQ); NOT YET UNDERSTOOD (b3)",
     "serves": "2.2, 2.3, 3.13 (b3)", "register_id": "R064"},
    {"object": "Granularity", "property": "the action budget bounds the shares",
     "statement": "Inside one whole, a part's share j of the turning J satisfies (J − I)/2 ≤ j ≤ (J + I)/2 with "
                  "I = Σ E_n/ω_n, and every such share occurs.",
     "status": "DERIVED (signed_shares, share_realization, reviewed; the budget, actionBudget_proof, proved, review "
               "pending); GRN K-Q.11 holds it",
     "serves": "2.10, 3.10"},
    {"object": "Geometry", "property": "the Form of K_Q",
     "statement": "K_Q is the interval [0, L_Q] with held ends, two values with one sense of turning at each point, the "
                  "action S_Q and finite energy.",
     "status": "NOT YET UNDERSTOOD why (b1): UNTRACED, selected (sufficient, not unique: select_form_electric, "
               "electric_form_not_unique, placed, reviewed)",
     "serves": "2.1, 3.1 and every result", "register_id": "R102"},
    {"object": "Geometry", "property": "TURN-Q",
     "statement": "The value-plane turn is the turn whose trips read the charge.",
     "status": "UNTRACED; selected (unique among the two closed turns on file, on D-SPACE)",
     "serves": "2.7, 2.8, 3.7, 3.8"},
    {"object": "Geometry", "property": "K_Q over every event",
     "statement": "Every event of M3,1 carries its own copy of K_Q (the fibre over the event).",
     "status": "DEFINED (GEO-X-3); its premise GEO-P01 UNTRACED",
     "serves": "Section 1; 2.12"},
    {"object": "Geometry", "property": "the pairing of K_Q with other spaces",
     "statement": "Whether K_Q pairs with M3,1 or with another internal space through a nonzero cross block of the "
                  "pairing (OV-0); the angle between two spaces.",
     "status": "NOT YET UNDERSTOOD: the pairing is proposed as a type (OV-0, DERIVE-OVERLAP, checked and fixed); the "
               "author, 6 December 2026: 'We haven't determined the answer.' and the possibility is assumed to exist "
               "until it is proved not to",
     "serves": "Section 1 (note); force-electrostatic-overlap's routes"},
    {"object": "Geometry", "property": "the clock of K_Q",
     "statement": "Which clock of M3,1 the electric space's clock τ_Q is.",
     "status": "NOT YET UNDERSTOOD (b5; GEO-Q-5 MISSING)",
     "serves": "2.12, 2.14, 3.12, 3.14"},
    {"object": "Geometry", "property": "the constants L_Q, v_Q, α_Q",
     "statement": "The length, the wave speed and the storage constant of K_Q.",
     "status": "NOT FIXED (each proved not fixed by the observations on file; each needs its named measurement): "
               "OBSERVATION decides",
     "serves": "2.11, 3.11"},
]


def main():
    with open(os.path.join(DOC, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(OPEN, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    with open(os.path.join(DOC, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(PROPS, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("OPEN_PROOFS rows:", len(OPEN), "OBJECT_PROPERTIES rows:", len(PROPS))


if __name__ == "__main__":
    main()
