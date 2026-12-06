# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for particle-photon, from the rows below
# (each read off the page particle-photon.html and its SPEC; nothing derived). Form of
# TR\docs\particle-electron\tools\make_json.py. BUILD-particle-photon, 6 December 2026.
# Run: python -I -B -X utf8 make_json.py
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "particle-photon"
WRITTEN = ("Sunday 6 December 2026, 14:33 PST (by date), by BUILD-particle-photon (build wave 7), from the page "
           "particle-photon.html and its SPEC; nothing derived, no proof written (the author's hold on proofs until "
           "every wave is built)")

G3 = "Geometry; Granularity; Collapse"


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("PPH01", "3.1, C0; card c1",
       "photon_instance: the substitution W = every light preparation (H = C|P| > 0; census row CEN-0001 as a "
       "constraint) into build_particle, exporting seven empty cells, the readings on M3 + M1 (H, P with |P| = H/C; "
       "the plane across the ray; the ray and its conversions), the constants' state (no Form constant fixed) and "
       "the reversal reading (light itself). Steps: C2 and the zero kernel per space; photon_momentum; c2 at the "
       "ray's direction; light_path; constants_procedure; the reversal at the empty tuple.",
       "photon_instance", "to come",
       "C0 and the export of every point (the photon's row, cited by particle-gluon, particle-z, particle-higgs, "
       "unify-electrostatics Q2.6, attr-exclusion 3.6, attr-handedness 3.8)",
       "build_particle with its gaps closed and its export on M3 + M1 (R702); C2 proved; c2 frozen and proved; the "
       "author's yes by name (a worked example).",
       G3 + "; observations: census edition 5, CEN-0001",
       "DERIVABLE (a substitution into a general statement)",
       "SPECIFIC: an instance; its general form is build_particle (R441), on file as a checked draft", None),
    op("PPH02", "3.4, C4; card c2",
       "transverse_plane: for every unit n in a three-dimensional real inner-product space, a right-handed pair e1, e2 "
       "across n, every alpha and sigma = +-1: Pi_n = I - n n^T is symmetric, idempotent, kills n and has rank 2; "
       "R_n(alpha) e_sigma = exp(-i sigma alpha) e_sigma with e_sigma = (e1 + i sigma e2)/sqrt 2; R_n(2 pi) is the "
       "identity on the plane; (b+, b-) -> b+ e+ + b- e- is one to one onto the complexified plane.",
       "transverse_plane", "to come (to freeze; pure mathematics)",
       "C4 (two directions across the ray); the export on M3 + M1 for every whole",
       "the freeze, then the Lean (after the hold on proofs); nothing physical is missing.",
       "Geometry (M3,1, its rulers' form at a place)", "DERIVABLE (pure mathematics)", "yes", "R702"),
    op("PPH03", "3.10, C10; card c3",
       "direction_free_pair_even: for every T on the unit vectors of R^3 with values in 3x3 complex arrays, "
       "T(n) n = 0 = n^T T(n), and T(Rn) = R T(n) R^T for every R in SO(3): T(n) = a (I - n n^T) + d [n]_x with a, d "
       "constants, and T(-n)^T = T(n) (exchange sign +1); without transversality c n n^T is added, still even.",
       "direction_free_pair_even", "to come (to freeze; pure mathematics)",
       "C10 (two alike beams even under exchange); attr-exclusion 3.6's routing of moving patterns of whole-number "
       "spin",
       "the freeze, then the Lean (after the hold); its reading as the pair's sign needs EX-P05 and EX-P06.",
       "Geometry (turns of M3,1); observations: Hong, Ou and Mandel (a test)", "DERIVABLE (pure mathematics)",
       "yes", "R560"),
    op("PPH04", "3.4, 3.10; list (a) a9",
       "The physics derivations of cards c2 and c3, one short proof in physics beside each Lean proof (not load "
       "bearing).", None, "owed derivation", "C4, C10 (the supports of the page)",
       "the writing itself, after the cards are frozen.", "Geometry", "DERIVABLE", "yes", None),
    op("PPH05", "3.2, 3.11; C1",
       "rest_invariant_superadditive (attr-amount-of-energy C1): for every real inner-product space, C > 0 and finite "
       "family with C|P_k| <= H_k: (i) C|sum P| <= sum H; (ii) sum sqrt(H_k^2 - C^2 |P_k|^2) <= sqrt((sum H)^2 - "
       "C^2 |sum P|^2); (iii) equality of (sum H)^2 and C^2 |sum P|^2 exactly when every member is like light and all "
       "point one way.", "rest_invariant_superadditive",
       "proved in scratch (general-batch-1's checked draft, AGREE; not frozen)", "C2, C3 (held light), C11",
       "the freeze and placement (after the hold).", "Geometry (M3,1); none of the other objects",
       "DERIVABLE (pure mathematics)", "yes", "R627"),
    op("PPH06", "3.2, C2; card c4",
       "co_moving_stores_empty (attr-amount-of-energy C2): in every preparation whose total has H = C|P| > 0, made of a "
       "moving part and stores a with H_a^2 - C^2|P_a|^2 = e_a^2, e_a >= 0, every e_a = 0; and a store of zero "
       "energy on a Form with every frequency positive is the empty wave.", "co_moving_stores_empty",
       "to come (at its holder: statement can be frozen; step (4) a GAP)",
       "C2 (seven empty cells), and through it C4, C8 and the export",
       "step (4): the spin Form's modal energy with every frequency positive on its spin-carrying branch; candidate "
       "space-spin S2 (iv).",
       "Geometry (each Form); Granularity (the spin branch's positive frequencies)",
       "DERIVABLE", "yes", "R628"),
    op("PPH07", "3.2; title", "NONNEG-BIND: no entry among a whole's stores is negative (for light, among the stores "
       "that move with it).", None, "owed derivation (UNTRACED)", "C2; the title's first clause",
       "a derivation from the three objects, or the author's word placing it on the registry of things that just are; "
       "no criterion on file; signed_binding shows C2 fails without it.",
       "Geometry (the ownership map of a whole's stores, Y49); Collapse (what a collapse leaves in each store)",
       "JUST IS candidate (as the register holds it) / DERIVABLE", "yes", "R505"),
    op("PPH08", "3.2, 3.3, 3.11", "A3-M: SA-5's invariant for each store, that is, the momentum of a moving energy "
       "P = H V / C^2 for every store and every body (central insight 14).", None, "owed derivation (UNTRACED)",
       "C2, C3, C11", "a derivation from A3 and the Collapse's momentum (C16, C17); A3M-X shows A3's balances at a "
       "meeting do not give it.", "Collapse (momentum from Collapse and Granularity); Granularity",
       "DERIVABLE (candidate)", "yes", None),
    op("PPH09", "3.1, 7.1", "build_particle (build-particle-overview c1), with its export of the whole's readings on "
       "M3 + M1 for every whole.", "BuildParticleOverview.build_particle",
       "to come (drafted with GAPs, checked; the export on M3 + M1 not yet in the draft)", "C0",
       "the bindings december; the joint GAP (X-g); the inventory of the anchors' rows; the export on M3 + M1 (R702).",
       G3 + "; every row of the edition", "DERIVABLE", "yes", "R441"),
    op("PPH10", "3.1", "X-g: one common preparation of the observed whole read on every space (build_particle's "
       "joint gap); for light the seven cells are empty, so its part is trivial, and the gap stands for the series.",
       None, "owed derivation (held by particle-standing-waves)", "C0, C1",
       "the history set of a whole and its restriction to each space.", "Collapse (the history set); Geometry",
       "OBSERVATION decides (as the register holds it)", "yes", "R436"),
    op("PPH11", "3.4, 3.7; n1", "Light's own Form on M3,1: its wave law and the relation omega = C|k| (gap 33; N9), "
       "why exactly two values across the ray, and how an observer in motion reads the value.", None,
       "not yet understood (owed derivation or anchoring: the author's question A4)", "C4, C7; E1, E5",
       "a derivation from the Geometry on M3,1, or the decision A4 asks for (derived or anchored on observations); "
       "today the comparison is Maxwell's law without charges (IMPORT).",
       "Geometry (M3,1); observations: one speed at every colour, no third state (Fresnel and Arago), Fermi's "
       "GRB 090510 (constraints)", "OBSERVATION decides (A4) / DERIVABLE", "yes", "R681"),
    op("PPH12", "3.7; n2", "Light's whole unit: what makes each emitted amount of light whole, and why its unit is "
       "the spin unit s = hbar (the origin of E = h nu).", None, "not yet understood (owed derivation)", "C7; E6",
       "Granularity's admission for a pattern with no internal wave (PH-P09 UNTRACED); object-granularity's 3.6 is "
       "for spin only.", "Granularity (G38); Geometry (M3 and M1 carry the least step); observations: Millikan's "
       "slope (a test of AN-1)", "DERIVABLE", "yes", "R050"),
    op("PPH13", "3.9; n3", "Light's Collapse: its absorber classes (X-24), M-10's zero pairing, and whether one whole "
       "amount registers in one arm with chance Q_lambda/Q (the form of the Collapse page's (55), (56)).", None,
       "not yet understood (what is needed of it; its workings out of scope)", "C9",
       "the Collapse's form for a pattern on M3,1; X-24 NOT FIXED.",
       "Collapse; observations: Grangier, Roger and Aspect (a constraint)",
       "JUST IS candidate (a property of the Collapse) / OBSERVATION decides", "yes", None),
    op("PPH14", "3.8, 3.9, 3.11; n4", "The overlap of light with charge: emission, capture, the sign of light's "
       "vector under the reversal, the encounters with hadrons (the overlap's local factor; Part II).", None,
       "not yet understood (owed derivation)", "C8, C9, C11",
       "the overlap's data (Y23) and the pairing between spaces (Y21).",
       "Geometry (the overlap); Collapse; observations: light on hydrogen", "DERIVABLE", "yes", "R107"),
    op("PPH15", "3.10; n5", "EX-P05: the wave of N patterns on N copies of one pattern's arguments.", None,
       "not yet understood", "C10", "the construction of the joint wave (central insight 22).",
       "Geometry (Y52); Granularity (G18)", "DERIVABLE", "yes", "R431"),
    op("PPH16", "3.10; n5", "EX-P06: every pair of a kind lies in one exchange sector (one sign per kind).", None,
       "owed derivation (UNTRACED)", "C10", "its origin; a label-blind collapse keeps an empty sector empty (C52).",
       "Collapse (C52); Granularity (G18)", "DERIVABLE", "yes", "R556"),
    op("PPH17", "3.5; n6", "Light's amount and path through an arrangement that changes in time.", None,
       "owed derivation (Part I: NU-15; force-carrying-excitation X-3 (ii))", "C5 beyond its class",
       "the derivation for arrangements that change in time.", "Geometry (M3,1's clocks and rulers)", "DERIVABLE",
       "yes", None),
    op("PPH18", "3.6; n7", "How each observer's own surface and its registration edge are one statement (Document 10, "
       "NU-1); the mathematics of where two threshold surfaces meet is JOIN-1.",
       "join_of_own_surface_and_registration_edge", "frozen (JOIN-1), proved in scratch; the physics owed",
       "C6", "the physics that would supply Lambda_x/R(x) = E_cap/eps: the floor eps and the caps.",
       "Granularity and Collapse (eps, C58, G44); Geometry (the own surface)", "DERIVABLE", "yes", "R168"),
    op("PPH19", "3.6", "The registration floor eps: one number in each observer's own units (D8), held by "
       "Granularity and the Collapse together, anchored by Planck's constant; its statement in mathematics.", None,
       "not yet understood", "C6 (the registration edge)", "a statement of eps in mathematics as a property of the "
       "two objects.", "Granularity (G44); Collapse (C58); observation: Planck's constant",
       "JUST IS candidate (as central insight 29 holds it)", "yes", "R675"),
    op("PPH20", "3.11; n8", "Whether a collinear option of several light preparations from one isolated photon "
       "passes (C1 (iii) allows only members like light, all pointing one way).", None, "owed derivation", "C11",
       "Granularity's admission and the Collapse's form for collinear light outcomes.", "Granularity; Collapse",
       "DERIVABLE", "yes", None),
    op("PPH21", "3.9; card c5", "holders_inventory_across_collapses (force-carrying-excitation X-2): for N holders "
       "and any finite number of collapses, on HOLD, each kept total is the same at every moment and over each "
       "collapse's support the changes add to zero.", "holders_inventory_across_collapses",
       "to come (at its holder)", "C9", "DERIVE-INVENTORY, then its Lean; HOLD is a HYPOTHESIS (C38).",
       "Collapse (C02, C38)", "DERIVABLE", "yes", "R108"),
    op("PPH22", "3.9", "Q-6 for light: the inventory of energy and momentum across emission, flight and taking up, "
       "each amount in a named observer's units, stopping at registry entry 2.1 (an instance of X-2).", None,
       "to come (unify-electrostatics)", "C9", "X-2 first.", "Collapse", "DERIVABLE",
       "SPECIFIC: an instance of X-2", "R679"),
    op("PPH23", "3.11", "stable_iff_no_separating_option (collapse-decay D-2): for every event, on A3, ROLLS-OCCUR at "
       "the parent's own wave and OCCUPY, the split chance is zero exactly when every passing separating option "
       "carries a conserved total other than the parent's.", "stable_iff_no_separating_option",
       "proved in scratch (collapse-decay's checked draft)", "C11", "the freeze and placement; OCCUPY.",
       "Collapse (C03, C32)", "DERIVABLE", "yes", "R224"),
    op("PPH24", "3.11", "OCCUPY: the wave is nonzero on every passing option that carries the parent's totals.", None,
       "owed derivation (UNTRACED)", "C11 (the converse)", "a derivation from the Collapse and Granularity.",
       "Collapse; Granularity", "DERIVABLE", "yes", "R099"),
    op("PPH25", "3.5", "L10: the walls of a held box (Document 6's premise for the even part of the force).", None,
       "owed derivation (UNTRACED)", "C5 (the path; not the energy line)", "a derivation in Part I.",
       "Geometry (M3,1)", "DERIVABLE", "yes", None),
    op("PPH26", "3.5", "R: a free path reversed is a free path (the author's hint; it carries the ray's path, not the "
       "energy and frequency along it).", None, "not yet understood (HINT)", "C5 (the path)",
       "a derivation of the reversal of free paths from the three objects.", "Geometry; Collapse (C05, every change at "
       "once)", "DERIVABLE / JUST IS candidate", "yes", None),
    op("PPH27", "3.7", "S-I: turning or reversing the axes of a frame at an event gives a frame; it carries "
       "scale_closed_by_unmarked's lambda = 1.", None, "registry 1.0 as read, unconfirmed", "C7 (iii)",
       "the author's confirmation of the registry's reading, or its derivation.", "Geometry (Y45)",
       "JUST IS candidate", "yes", "R577"),
    op("PPH28", "3.1", "The routing of the photon's J = 1 to a reading on M3,1 at census edition 5 (pattern-spin a3, "
       "R2): K_S then holds no reading for light, and r0001_spin is re-decided.", None, "to come (data and its "
       "certificate)", "C1", "the census edition's routing and its new certificate.", "Geometry (M3,1); observation: "
       "Beth 1936", "DERIVABLE (a routing decided on file)", "yes", None),
    op("PPH29", "7.6; list (a) a4", "The observations named on the page read at their sources with every printed "
       "digit and uncertainty, each labelled constraint or anchor (C is AN-2's, exact; Millikan tests AN-1).", None,
       "owed (sources and data)", "C3, C4, C7, C9, C10, C11 (as constraints)", "the reading at the sources.",
       "observations", "OBSERVATION", "yes", None),
    op("PPH30", "3.11", "Light's encounters with matter: hadron production on hydrogen at a small, nearly constant "
       "share of the proton's rate; no weak channel of light alone found; read at their sources.", None,
       "owed (observations; attr-amount-of-energy a3)", "C11 (constraints on the overlap)",
       "the values at full precision.", "observations; Geometry (the overlap)", "OBSERVATION", "yes", "R635"),
    op("PPH31", "3.2", "The move of photonZeroWave (Pilot E1) to space-charge as the electric instance of G-c's zero "
       "kernel, with 'photon' out of its name (queue P2).", "photonZeroWave", "to come (a move, no new statement)",
       "C2", "the move itself.", "Geometry (K_Q's Form)", "DERIVABLE (no new statement)", "yes", None),
    op("PPH32", "3.3, 3.2", "Docstrings 'Instance of' for light_box_momentum, light_box_inertia (instances of C1 with "
       "SR-L12, SR-L14) and photon_excludes_internal_spin (an instance of C2).", None, "to come (docstrings)",
       "C3, C2", "the edit, after the hold.", "none", "DERIVABLE (no new statement)",
       "SPECIFIC: instances, each with its general form named", None),
    op("PPH33", "7.10", "A4, the author's question: is the wave's motion in M3,1 between collapses to be derived, or "
       "anchored on observations? For light it decides n1.", None, "with the author (already asked)", "C4, C7",
       "the author's answer.", "Geometry; observations", "OBSERVATION decides", "yes", "R037"),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    pr("Collapse", "workings-out-of-scope", "The Collapse occurs; how it works, including how an emitter's or a "
       "pair's content passes into light and which arm of a splitter is taken, is out of scope.",
       "JUST IS (registry 2.1)", "3.9", None, "C01"),
    pr("Collapse", "keeps-every-total", "Every collapse keeps the totals of the readings, emission and capture of "
       "light included.", "DERIVED (A3 item 5 with ROLLS-OCCUR: collapse_keeps_of_conservation)", "3.9, 3.11",
       None, "C02"),
    pr("Collapse", "rolls-occur", "A roll occurs at the input that collapses (at the parent's own wave).",
       "JUST IS candidate (registry 2.1)", "3.9, 3.11", None, "C03"),
    pr("Collapse", "light-label-every-frame", "A light-only outcome needs the incoming amplitude empty in that block, "
       "in every frame.", "DERIVED (light_label_every_frame; reviewed, not public)", "3.8", None, "C46"),
    pr("Collapse", "light's-absorber-classes", "Which absorber classes light's Collapse has, and whether one whole "
       "amount registers in one arm with chance Q_lambda/Q (the form of (55), (56)).",
       "NOT YET UNDERSTOOD (X-24 NOT FIXED; what is needed of the Collapse, never its workings)", "3.9", None,
       "C35"),
    pr("Collapse", "hold", "Only the bodies and light hold energy and momentum after a change.",
       "NOT YET UNDERSTOOD (a HYPOTHESIS)", "3.9", "R108", "C38"),
    pr("Collapse", "stability-by-totals", "A whole is stable exactly when no passing separating option carries its "
       "conserved totals (on OCCUPY); a light total has no daughter with positive rest energy.",
       "DERIVED in scratch (D-2; C1 (iii))", "3.11", "R224", "C32"),
    pr("Collapse", "occupy", "The wave occupies every passing option that carries the parent's totals.",
       "NOT YET UNDERSTOOD (UNTRACED)", "3.11", "R099", "C10"),
    pr("Collapse", "one-sector-per-kind", "A collapse keeps each exchange sector, so pairs of a kind made by different "
       "sources share one sign only if every collapse keeps the kind's character (EX-P06).",
       "NOT YET UNDERSTOOD (DERIVED in part: a label-blind collapse keeps an empty sector empty)", "3.10", "R556",
       "C52"),
    pr("Collapse", "registration-floor", "Each observer registers no energy below eps, one number in its own units, "
       "held with Granularity, anchored by Planck's constant: the edge W/C^2 = ln(E0/eps) for light of own energy E0.",
       "JUST IS candidate (central insight 29)", "3.6", "R675", "C58"),
    pr("Collapse", "a3m-momentum", "The momentum of a moving energy, P = H V / C^2, for every store (A3-M), used "
       "through SA-5 for each store.", "NOT YET UNDERSTOOD (candidate; central insight 14)", "3.2, 3.3", None,
       "C17"),
    pr("Granularity", "one-unit", "One unit s = hbar on every internal space; h exact (AN-1).",
       "OBSERVATION (anchor) with the standing-wave axiom", "3.7", None, "G03"),
    pr("Granularity", "empty-wave-passes", "The empty wave passes every whole-turn test, at zero action.",
       "DERIVED (wave_exists_iff_int at J = 0, on TRIP-PHASE UNTRACED)", "3.2", None, "G01"),
    pr("Granularity", "light-whole-unit", "What makes each amount of light taken up or given out whole, and why its "
       "unit is the spin unit (the origin of E = h nu).", "NOT YET UNDERSTOOD", "3.7", "R050", "G38"),
    pr("Granularity", "fixes-ratio", "Granularity fixes E/omega, not E; for a spin packet of one frequency E = n s "
       "omega on its own clock and every platform's.", "DERIVED (object-granularity 3.6; G43)", "3.7", None, "G43"),
    pr("Granularity", "no-least-free-action", "On every quadratic Form every positive action occurs; whole units come "
       "only from the axiom's test.", "DERIVED", "3.7", None, "G07"),
    pr("Granularity", "spin-branch-positive", "On the spin space every spin-carrying sector has positive energy, "
       "E >= omega_|k| Q > 0 for k /= 0 (C2's step (4)).",
       "DERIVED on spin A1 to A3 and S-POS (UNTRACED); a GAP in C2", "3.2, 3.4", "R628", "G19"),
    pr("Granularity", "joint-waves-of-copies", "The admission of joint waves of copies (EX-P05).",
       "NOT YET UNDERSTOOD", "3.10", "R431", "G18"),
    pr("Granularity", "registration-floor", "As the Collapse's row: the floor eps held with the Collapse.",
       "JUST IS candidate", "3.6", "R675", "G44"),
    pr("Granularity", "zero-own-energy-stores", "Stores of zero own energy are the empty wave where every frequency "
       "is positive.", "DERIVED where every frequency is positive (G-c's zero kernel; C2); where a frequency is zero "
       "(the spin space's constant mode of winding 0), whether a store of zero own energy is admitted is NOT YET "
       "UNDERSTOOD (R637 ZERO-STORE)", "3.2", "R628", "G39"),
    pr("Geometry", "seven-spaces", "M3,1 and seven internal spaces, one per attribute; '+' claims no product, no "
       "shared metric, no coupling; the angle between two spaces is not yet defined.",
       "JUST IS (registry 1.0 to 1.7)", "3.1, 3.2", None, "Y02"),
    pr("Geometry", "zero-kernel", "On every Form of the quadratic class E = sum omega_j |b_j|^2, so where every "
       "omega_j > 0 the energy is zero exactly when the wave is empty.", "DERIVED (G-c, card c3 drafted, checked)",
       "3.2", None, "Y11"),
    pr("Geometry", "stores-nonneg-bind", "No negative entry among a whole's stores (for light, those that move with "
       "it).", "NOT YET UNDERSTOOD (UNTRACED)", "3.2", "R505", "Y49"),
    pr("Geometry", "plane-across-the-ray", "Across every direction n of M3,1 exactly two directions; a circular value "
       "returns after one turn.", "DERIVED as mathematics (card c2, to freeze)", "3.4", "R702", "Y45"),
    pr("Geometry", "light's-form", "Light's own Form on M3,1: wave law, omega = C|k|, exactly two values, the reading "
       "of an observer in motion.", "NOT YET UNDERSTOOD (gap 33; A4)", "3.4, 3.7", "R681", "Y08"),
    pr("Geometry", "c-at-each-place", "Each observer, at its own place, on its own clock and rulers, reads light "
       "at C.", "JUST IS candidate (SA-6 with O-LIGHT)", "3.3, 3.5", None, "Y58"),
    pr("Geometry", "ray-in-A's-units", "In every arrangement that does not change in time, along a ray f H and f nu "
       "are the same at every place; nu_Q/nu_P = Gamma(P, Q); A's time int dl/(C f).",
       "DERIVED (Document 6, 3.5 (iii); light_signal_time, ray_frequency_from_crests)", "3.5", None, "Y17"),
    pr("Geometry", "null-straightest-path", "With R, the ray is a null straightest path of -C^2 f^2 dT^2 + h.",
       "DERIVED on R (HINT) and L10 (UNTRACED)", "3.5", None, "Y25"),
    pr("Geometry", "own-causal-boundary", "Each observer's own surface at a finite value of the integral of f . dr; "
       "one surface exactly where that integral between observers is zero; light's energy enters none.",
       "DERIVED (Document 10)", "3.6", None, "Y37"),
    pr("Geometry", "action-same-on-every-clock", "Action readings are the same on every clock, so an edge in whole "
       "units of hbar is one edge for every observer.", "DERIVED (central insight 30)", "3.6, 3.7", None, "Y18"),
    pr("Geometry", "frame-turns", "Turning or reversing the axes of a frame at an event gives a frame (S-I).",
       "JUST IS candidate (registry 1.0 as read, unconfirmed)", "3.7", "R577", "Y45"),
    pr("Geometry", "exact-reversal", "AS-E02's product on the seven Forms squares to one, reverses every signed "
       "reading and keeps every store's energy; at the empty tuple it is the identity.",
       "DERIVED on AS-P03 to AS-P09 (UNTRACED)", "3.8", None, "Y38"),
    pr("Geometry", "overlap-with-charge", "The overlap of light with charge (emission, capture, the vector's sign "
       "under the reversal).", "NOT YET UNDERSTOOD", "3.8, 3.9", "R107", "Y23"),
    pr("Geometry", "identical-patterns", "The wave of N identical patterns on N copies of one pattern's arguments.",
       "NOT YET UNDERSTOOD (EX-P05)", "3.10", "R431", "Y52"),
    pr("Geometry", "changing-arrangements", "Light's amount and path through an arrangement that changes in time.",
       "NOT YET UNDERSTOOD", "3.5", None, "Y20"),
]


def main():
    with open(os.path.join(ART, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"doc": DOC, "written": WRITTEN,
                   "how_to_read": ("One row per Lean statement or owed item the page waits on. 'ref' is the page's "
                                   "point. 'register_id' is the row of plan/OPEN_PROOFS_REGISTER where the same "
                                   "statement already stands (null where none was found). States: to come / frozen / "
                                   "proved in scratch / owed derivation / not yet understood / UNTRACED. Kinds: "
                                   "DERIVABLE / JUST IS candidate / OBSERVATION decides / IMPORT."),
                   "rows": OPEN}, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(ART, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"doc": DOC, "written": WRITTEN + "; what the page needs of each object, at the strength on "
                   "file. The Collapse's workings are out of scope: its rows record what is needed of it. 'ledger' "
                   "names the row of library/LEDGER_<OBJECT>.md where the same property stands (the field name is "
                   "the model's, kept for the merge).",
                   "rows": PROPS}, fh, ensure_ascii=False, indent=1)
    print("open proofs:", len(OPEN), "with a register id:", sum(1 for r in OPEN if r["register_id"]))
    print("object properties:", len(PROPS), dict(Counter(p["object"] for p in PROPS)))


if __name__ == "__main__":
    main()
