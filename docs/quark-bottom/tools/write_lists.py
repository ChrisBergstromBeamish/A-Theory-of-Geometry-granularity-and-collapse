# write_lists.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for quark-bottom (the brief's open-proofs
# list and BUILD_COMMON_v2's object properties). Written by BUILD-quark-bottom, 6 December 2026. Rows are data
# kept here so that the JSON is valid by construction.
# Run: python -I -B -X utf8 write_lists.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "quark-bottom"


def row(ref, register_id, statement, lean_name, state, claim_served, missing, objects, kind, general):
    return {"doc": DOC, "ref": ref, "register_id": register_id, "statement": statement, "lean_name": lean_name,
            "state": state, "claim_served": claim_served, "missing": missing, "objects": objects, "kind": kind,
            "general": general}


OPEN = [
    row("Section 4 card c1; 3.2, 3.5 to 3.7, 3.9, 3.10", None,
        "GENERAL-MOVE: the bottom's files call the general statements: the six second proofs (persistence, reflection, "
        "pure_mode, standing_wave, tidal, signs) call the general files the up's c1 makes; the eight calls of the up's "
        "and the down's case files (edition_one, identified, freedom, necessary_row, inverse_return, real_clock, "
        "joint_clock, hermitian_clock) cite the general statements; reflected_index, reflected_band call the down's; "
        "both_columns, column_twice, signed_pair, reading_S4, extra_projection call the down's theta-general statements "
        "at theta = 0; quarter_velocity, work_inverse, work_axis call the up's probe_inverse_closed; and a check of "
        "whether each of the up's other 3.5 statements covers the fifth-mode share.",
        None, "to come",
        "C1 to C5: every particular statement of the page is an instance of a general one (the proof gate); "
        "Quarks/Bottom/* imports only general files and Mathlib",
        "The up's c1 (the general per-space files) is not yet written; the bottom's re-pointing waits on it.",
        "Geometry (the seven Forms' general statements); no observation",
        "DERIVABLE (re-pointing of statements already proved; no new statement)", "yes"),
    row("Section 4 card c2; 3.4", None,
        "RELABEL: the whole-turn clause of CU-P11 and C-LIFT to AXIOM in the docstring of Quarks.Bottom.Wholes.Lemma."
        "separated and in a new edition of claims.json; e = kappa_Q s_* stays UNTRACED.",
        "Quarks.Bottom.Wholes.Lemma.separated", "proved in scratch",
        "C3: the label of the axiom under the lone share's failure",
        "Nothing mathematical: a docstring edit and a claims edition, held with every proof until all waves are built.",
        "Granularity (the standing-wave axiom)", "DERIVABLE (labels only)", "yes"),
    row("Section 4 card c3", None,
        "KERNEL: the kernel checker on Quarks.Bottom again after c1 and c2 (it passed on 1 December 2026, 0 rejected).",
        None, "to come", "C1 to C5: the bottom's statements replayed in the kernel after the re-pointing",
        "Waits on c1 and c2.", "none", "DERIVABLE (a check)", "yes"),
    row("Section 4 card c6; 3.3", None,
        "WIDEN-CODING: for every N classified columns coded onto N modes, every set of wholes and every real N x N "
        "coding matrix whose column sums are 1/2: the modal sum equals Q on every whole with 2Q = sum of its columns; "
        "the codings with those column sums form an affine family of dimension N(N - 1); a coding is invertible "
        "exactly when its determinant is nonzero; the fifth share is the fifth row applied to r. Equation (1) is the "
        "instance with determinant rho^2/8; sum_encode, inverse, family, roster, the Pilot closure and "
        "five_column_sums_freedoms follow by substitution.",
        None, "to come",
        "C2 at every coding: that the whole charges leave the modal spectrum free is a statement about every coding "
        "with column sums 1/2, not about one family",
        "The general statement is not stated or frozen; a derivation (the column-sum map and rank-nullity over R) "
        "comes first. Its physical reading (which modes carry which labels, AS-P11) stays UNTRACED.",
        "Geometry (the electric space's modes); observations: the roster's whole charges and its classifications "
        "(IMPORT)",
        "DERIVABLE (linear algebra; the coding's physical reading AS-P11 is UNTRACED)",
        "yes (it replaces the SPECIFIC family and the 5 x 5 rank over Q)"),
    row("Section 4 card c8; 7.1", "R441",
        "THE INSTANCE: Quarks.Bottom.Export restated as the bottom's substitution into build_particle "
        "(build-particle-overview c1) for every 0 < rho < 1: the observed wholes holding a fifth-mode share, the "
        "electric share J5 = -rho s_e, rho a constant with its form and no anchor, the reversal readings; every "
        "docstring 'Instance of'.",
        None, "to come",
        "C1 and C5: B-V1 and B-V2 as instances of the general construction (the proof gate)",
        "build_particle (build-particle-overview c1) is not on file; its joint GAP is X-g.",
        "Geometry, Granularity, the Collapse (the general construction uses all three); observations: the tagged wholes",
        "DERIVABLE (ONE-LINE once build_particle stands)", "yes"),
    row("Section 4 card c7 (the up's c8); 3.9", "R461",
        "Quarks.All.Constants and Quarks.All.Table: each flavour's readings on the seven spaces, one row per flavour; "
        "rho enters as the bottom's constant with its form and no anchor.",
        "Quarks.All.Table", "to come",
        "the bottom's row of the table of six flavours by seven spaces (the page's export)",
        "Waits on c1 to c5 of all six flavours and on A7 (lengths kept as ratios until then).",
        "Geometry (the seven Forms' constants); observations: the anchors",
        "DERIVABLE (held by quark-up, card c8; SPECIFIC in the register's verdict)", "SPECIFIC with the general form owed "
        "(one row per flavour as instances of build_particle)"),
    row("3.9; 7.3; list (a) a9", None,
        "The anchor of rho: an observation on whole systems whose value depends on rho, to fix it, and a second named "
        "observation to test it (correction 12). The form rho = |J5|/s_e with J5 = mu det(W, W')/(omega g^2), "
        "g = F0 L/2, is DERIVED; a tagged reading of a whole's internal fifth or second mode is not an anchor "
        "(correction 11).",
        None, "owed derivation",
        "C4: the value of the bottom's share; C2 says the whole charges cannot give it",
        "No observation on whole systems is named whose value depends on rho; the tagged energies 1 + 4rho, 6rho, 7rho "
        "are floors of the circular preparation only (central insight 12; III-09's factor cosh(2a)).",
        "Geometry (the share as a constant of the electric space); the Collapse (what a tagging registers); "
        "observations: whole systems with B or Lambda_b content",
        "OBSERVATION decides (fix on one, test on a second)", "yes"),
    row("3.9; 7.5 item 2", None,
        "R-PROBE: how an outside probe registers an internal mode of a whole (a registered force on the fifth sine and "
        "its two value-plane directions), so whether a reading of J5 on a tagged whole exists at all.",
        None, "owed derivation",
        "C4: whether the derived form of rho can ever be read",
        "No physical registration of an external probe to an internal mode is on file (III-26: the working apparatus "
        "lacks it; EQP4 measures only the total charge).",
        "the Collapse (what a tagging registers of a share; ledger entry C29); Geometry (the electric Form); "
        "observations: none on file",
        "JUST IS candidate or DERIVABLE (a property of the Collapse's registration; not audited yet)", "yes"),
    row("3.1; 7.5 item 3", "R436",
        "X-g at the bottom's wholes: the assembly equation (2) of III-09, D pi_a(P) Pdot = s_a'(tau_a) dtau_a/dT on one "
        "support X_P(T): that the seven readings belong to one freely moving bottom particle; the history set and the "
        "restriction a named whole realizes.",
        None, "owed derivation",
        "C1 and C5 as physical identifications (the verdicts stop at (2))",
        "X_P, Pdot, pi_a and the disjoint store inventory are not derived; no joint measurement on a tagged "
        "preparation is on file.",
        "Geometry (the restriction rho_a, GEO-X-11); the Collapse (the history set H_W); observations: persistence, "
        "recoil and internal readings on one tagged preparation",
        "DERIVABLE or OBSERVATION decides (held by particle-standing-waves)", "yes"),
    row("3.4; 7.5 item 4", "R053",
        "TRIP-DOMAIN: whether the whole-turn test applies to the electric space's wave on its own (D-SPACE) or only to "
        "a whole's joint wave across the seven spaces (D-JOINT); on D-JOINT, whether another space supplies the "
        "missing phase of a lone fifth-mode share.",
        None, "owed derivation",
        "C3: the lone share's failure is stated on D-SPACE",
        "Which domain holds is not derived; EP-12 (a found fractional charge whose opposite phase another space "
        "carries) would decide.",
        "Granularity (the domain of the whole-turn test); the Collapse (whether it acts on each space separately, "
        "registry 2.2); observation EP-12",
        "JUST IS candidate, or OBSERVATION decides", "yes"),
    row("3.4; 7.5 item 5", "R454",
        "Which m: the number of least electric returns in the proton's charge (e = m kappa_Q s_*); the bottom's lone "
        "share closes on its own space exactly when m rho is whole (a substitution into wholeTurn_iff), so the "
        "statement of C3 is the case m = 1.",
        None, "owed derivation",
        "C3 beyond m = 1",
        "The electric space's least return is not derived from its Form; Q-READ (m = 1) is UNTRACED.",
        "Geometry (the electric Form's least return); Granularity (the whole-turn unit); observations: the charge step",
        "DERIVABLE", "yes"),
    row("3.10; 7.4; 7.5 item 6", "R460",
        "Which reading of the reversal is the physical antibottom: (1) S4, (2) x -> ix with the real clock, (3) the "
        "jointly continued clock, (4) a Hermitian energy, (5) one extra negative direction, (6) an extra direction "
        "with its own data.",
        None, "owed derivation",
        "C5: B-V2 as the physical antibottom",
        "No relation from the Geometry to the measured signed response and energy of each prepared conjugate is on "
        "file; reading (6) also needs an occupation and a readout.",
        "Geometry (the reversal of the Forms); observations: conjugate spectra with charge-dependent efficiencies; "
        "an internal-interval reading on a tagged antiparticle beside a matter reference (not yet made)",
        "OBSERVATION decides", "yes"),
    row("3.3; 7.5 item 7", "R456",
        "AS-P11 and SHARES: the physical identification of the classified columns with particular modal circulations, "
        "and of a tagged part with a coherent share of one whole wave.",
        None, "owed derivation",
        "C1 and C2 as statements about a bottom (not only about a coding)",
        "Not derived from the three objects; no function of the whole reads the share coefficients.",
        "the Collapse (what a tagging registers); Granularity (which shares a whole admits); Geometry",
        "JUST IS candidate (held by quark-attributes and pattern-spin)", "yes"),
    row("3.5; card c1", None,
        "Whether each of the up's other 3.5 statements (colour m in Z + 1/2, the directional bound, the flavour "
        "transition and port transfer, the spin packet statements) covers the fifth-mode share.",
        None, "to come",
        "3.5: the bottom's colour, flavour and spin readings beyond the three statements restated",
        "Not checked statement by statement; c1's check.",
        "Geometry (the colour, flavour and spin Forms)", "DERIVABLE (a check by substitution)", "yes"),
    row("3.6, 3.7; 7.5 item 10", None,
        "The receiver's F_z and III-10's torque rederived through the offset of the centre of the density (F1; EP-15), "
        "and the momentum P = E0 V/(C^2 k) (IP3) traced to the Collapse and Granularity (A3-M).",
        None, "owed derivation",
        "3.6 and 3.7 at their carriers' strength without the IMPORT of a force as a gradient of an energy",
        "F1's route for an internal receiver and A3-M (gap D-2) are not on file.",
        "the Collapse and Granularity (momentum and the offset of the odds' centre); Geometry",
        "DERIVABLE (held by the forces documents and space-inertia; A3-M is R022)", "yes"),
]

PROPS = [
    {"object": "Geometry", "property": "the electric Form and its modes",
     "statement": "K_Q is an interval held at both ends with real two-component values; its modes are sine profiles with "
                  "omega_n = n pi v_Q / L_Q, signed circulations J_n = det(X_n, P_n) that add and persist between "
                  "collapses, and energies E_n.",
     "status": "DERIVED on electric P1 to P6 (UNTRACED; sufficient, not unique): the up's 3.2 (signed_cosine_readout, "
               "modal_additivity_closed, modal_persistence_closed)",
     "serves": "C1, C2; 3.1, 3.2", "register_id": None},
    {"object": "Geometry", "property": "the fifth-mode share rho as a constant",
     "statement": "The share of the fifth electric mode, rho in (0, 1), is a constant of the electric space: every whole "
                  "charge on file is the same at every rho; its form rho = |J5|/s_e is derived; its value has no anchor.",
     "status": "NOT YET UNDERSTOOD (the value); DERIVED (the form, work_inverse; the freedom, roster and the Pilot "
               "family)",
     "serves": "C2, C4; 3.3, 3.9", "register_id": None},
    {"object": "Geometry", "property": "the coding of classified labels onto modes",
     "statement": "Which modes of a whole's electric wave carry which classified labels (2I3, B, S, C, B'): equation (1) "
                  "is one member of the codings whose column sums are 1/2.",
     "status": "NOT YET UNDERSTOOD as physics (AS-P11, UNTRACED); the mathematics of the family DERIVED for (1), the "
               "general form owed (card c6)",
     "serves": "C2; 3.3", "register_id": "R456"},
    {"object": "Geometry", "property": "the electric space's least return m",
     "statement": "The number m of least electric returns in the proton's charge; a lone fifth-mode share closes on its "
                  "own space exactly when m rho is whole.",
     "status": "NOT YET UNDERSTOOD (Q-READ takes m = 1, UNTRACED)",
     "serves": "C3; 3.4", "register_id": "R454"},
    {"object": "Geometry", "property": "the reversing involutions of a value plane",
     "statement": "For every theta the reflection D_theta reverses every modal circulation, keeps every modal energy and "
                  "returns the data on a second application; the published AS-E02 states these are exactly the "
                  "energy-keeping involutions commuting with free evolution that reverse J on every state.",
     "status": "DERIVED (the down's both_columns, signed_pair, reading_S4, every theta); AS-E02's 'exactly' is a "
               "source until rebuilt",
     "serves": "C5; 3.10", "register_id": None},
    {"object": "Geometry", "property": "every internal wave keeps the whole's clock",
     "statement": "No Form holds a clock: each internal wave of a whole keeps the clock of the whole that carries it.",
     "status": "DERIVED as a definition (central insight 11; FREEZE-GEO-DEFS correction C3)",
     "serves": "3.1", "register_id": None},
    {"object": "Granularity", "property": "whole turns on the electric space",
     "statement": "A wave exists exactly when one trip round its turn multiplies it by e^(2 pi i J/s) = 1, J = n s; a "
                  "separated fifth-mode share of either sign, J = -/+ rho s_*, fails at every rho in (0, 1) on m = 1.",
     "status": "DERIVED on the standing-wave axiom (AXIOM, the author's yes of 2 December 2026): wholeTurn_iff, "
               "wave_exists_iff_wholeTurn, separated",
     "serves": "C3; 3.4", "register_id": None},
    {"object": "Granularity", "property": "the domain of the whole-turn test (TRIP-DOMAIN)",
     "statement": "Whether the test applies to the electric space's wave alone (D-SPACE) or only to the whole's joint "
                  "wave across the seven spaces (D-JOINT).",
     "status": "JUST IS candidate, or an observation decides (EP-12)",
     "serves": "C3; 3.4", "register_id": "R053"},
    {"object": "Granularity", "property": "the energy floor of the electric readings",
     "statement": "On K_Q the readings set only a floor for the electric energy, and every energy above it occurs with "
                  "the same readings; so the tagged energies 1 + 4 rho, 6 rho, 7 rho are floors, not values.",
     "status": "DERIVED on K_Q (central insight 12; electric_energy_bound, electric_equality_case)",
     "serves": "C4; 3.9, 7.3", "register_id": None},
    {"object": "Collapse", "property": "keeps charge and the signed baryon number",
     "statement": "Every collapse keeps the electric charge and the signed baryon number (A3 item 5); so the totals on "
                  "both branches of a decay line are kept whatever outcome is chosen.",
     "status": "DERIVED form on file (collapse_keeps_of_conservation from the conservation axiom; registry 2.1)",
     "serves": "3.8, 7.9", "register_id": None},
    {"object": "Collapse", "property": "what a tagging registers of a share (R-PROBE)",
     "statement": "How an outside probe registers an internal mode of a whole: whether any instrument can read the "
                  "fifth mode's circulation of a tagged B, and so whether the derived form of rho can be read.",
     "status": "NOT YET UNDERSTOOD (ledger C29; a tagged internal-mode reading is not an anchor by correction 11)",
     "serves": "C4; 3.9", "register_id": None},
    {"object": "Collapse", "property": "acts on each internal space separately",
     "statement": "The Collapse acts no finer than an internal space and on each internal space separately; with "
                  "Granularity this decides whether a share is tested on its own space (D-SPACE).",
     "status": "JUST IS candidate (registry 2.2, its second clause; the author, 28 November 2026)",
     "serves": "C3; 3.4", "register_id": "R053"},
    {"object": "Collapse", "property": "the history set of a whole",
     "statement": "For an identified whole, the set of histories the Collapse can leave it with; needed for the "
                  "assembly equation (2): that the seven readings belong to one bottom particle.",
     "status": "NOT YET UNDERSTOOD (X-g; ledger C25)",
     "serves": "C1, C5 as identifications; 3.1", "register_id": "R436"},
    {"object": "Collapse", "property": "the outcome of the bottom's decays",
     "statement": "Which outcome a decay line takes (B- to D0 K-, B+ to anti-D0 K+, Lambda_b0 to J/psi p K- and their "
                  "conjugates) and the channel shares.",
     "status": "NOT YET UNDERSTOOD; the workings are out of scope (the author, 1 December 2026); the shares read "
               "against odds_eq_share_of_physical_volume, moved to collapse-decay",
     "serves": "3.8, 7.9", "register_id": None},
]


def main():
    with open(os.path.join(ART, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(OPEN, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    with open(os.path.join(ART, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(PROPS, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("OPEN_PROOFS rows", len(OPEN), "OBJECT_PROPERTIES rows", len(PROPS))
    from collections import Counter
    print(Counter(p["object"] for p in PROPS))


if __name__ == "__main__":
    main()
