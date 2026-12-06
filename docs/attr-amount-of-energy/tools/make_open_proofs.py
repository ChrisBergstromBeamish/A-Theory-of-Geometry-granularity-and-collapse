# make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for attr-amount-of-energy
# (BUILD-attr-amount-of-energy, 6 December 2026; BUILD_WAVE_1_MESSAGE "The open-proofs list" and
# BUILD_COMMON_v2 addition 3). Adapted from space-inertia's program of the same name. The rows are written by
# hand below; this program only checks the fields and writes JSON.
# register_id: the row of plan\OPEN_PROOFS_REGISTER.json that holds the same statement, where one exists;
# "related" names rows that bear on it without being the same statement.
# Run: python -I -B -X utf8 make_open_proofs.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "attr-amount-of-energy"

KINDS = {"DERIVABLE", "JUST IS candidate", "OBSERVATION decides", "IMPORT"}
STATES = {"to come", "frozen", "proved in scratch", "owed derivation", "proved, review pending", "placed, not public"}

P = []


def row(ref, statement, lean_name, state, claim_served, missing, objects, kind, general, register_id=None,
        related=None, lean_text=None, why=None):
    assert state in STATES, state
    assert kind.split(":")[0] in KINDS, kind
    r = {"doc": DOC, "ref": ref, "statement": statement, "lean_name": lean_name, "state": state,
         "claim_served": claim_served, "missing": missing, "objects": objects, "kind": kind, "general": general,
         "register_id": register_id}
    if related:
        r["related"] = related
    if lean_text:
        r["lean_text"] = lean_text
    if why:
        r["kind_why"] = why
    P.append(r)


row("3.8 (b); 4.8; Appendix D card C1",
    "C1 rest_invariant_superadditive: for every real inner-product space E, C > 0, finite index and H, P with "
    "C|P_k| <= H_k for every k: (i) C|sum P| <= sum H; (ii) sum_k sqrt(H_k^2 - C^2|P_k|^2) <= "
    "sqrt((sum H)^2 - C^2|sum P|^2); (iii) (sum H)^2 = C^2|sum P|^2 iff every H_k = C|P_k| and every "
    "<P_j, P_k> = |P_j||P_k|.",
    "rest_invariant_superadditive", "proved in scratch", "C8 (light's stores; held light)",
    "The freeze (pure mathematics), held with every proof until all waves are built; then placement.",
    "none (mathematics); its reading uses light's H = C|P| (OBSERVED through IMPORT conversions)",
    "DERIVABLE", "yes",
    lean_text="docs/general-batch-1/codex_draft/GeneralBatch1.lean, theorem rest_invariant_superadditive (checked AGREE)")

row("3.8 (c); 4.8; Appendix D card C2",
    "C2 co_moving_stores_empty: for C > 0, a total (H, P) with H = C|P| > 0, a moving part with C|P_0| <= H_0 and "
    "finite stores a with H_a >= 0, H_a^2 - C^2|P_a|^2 = e_a^2, e_a >= 0, the total the sum of the members: every "
    "e_a = 0; and a store whose energy is sum_j (kappa/2)(r_j^2 + omega_j^2 x_j^2) with every omega_j > 0 has every "
    "x_j = r_j = 0.",
    "co_moving_stores_empty", "to come", "C8 (every store that moves with light has zero rest energy; empty)",
    "Step (4): the spin Form's modal energy with every frequency positive on its spin-carrying branch (a candidate "
    "in space-spin 3.4 and S2 (iv), not drafted); then T1, the freeze and a draft.",
    "Geometry (each space's Form; the spin Form); observation: light's H = C|P|; premises A3-M per store and "
    "NONNEG-BIND (UNTRACED)",
    "DERIVABLE", "yes", related=["R275 MEMBER-SPHERE (the spin sphere's spectrum)", "R102 FORM-SELECT",
                                 "R220 MODAL-ENERGY"])

row("3.3 (b), (d), (e), (f); 4.3; Appendix D card C3",
    "C3 every_store_on_the_centre_clock, parts (a) P = -dK(V), (b) H = K(V) - dK(V)(V), (c) the derivative of q, "
    "(e) the ratio dichotomy, (f) both sides of the centre's clock, (g) the signed one-sided statement, for N "
    "entries in their own normed spaces, N clocks, every direction, every velocity below C, entries of any sign.",
    "every_store_on_the_centre_clock", "proved in scratch", "C3",
    "Not proposed at the second freeze; the minimum-chain audit, then the freeze with this document as holder.",
    "Geometry (the clocks of moving centres in M3,1; each store's action); observations: the merge and motion "
    "observations behind SA-5",
    "DERIVABLE", "yes",
    lean_text="centre_momentum_every_clock, whole_energy, cq_hasFDerivAt (DeriveEnergyC3Scratch.lean); "
              "ratio_dichotomy, signed_one_sided (CheckEnergyC3.lean); positive_first_order, positive_one_sided', "
              "same_derivative_at_touch' (DeriveEnergyC3Scratch.lean)")

row("3.3; Appendix D card C3 (b'), (g')",
    "C3 (b'): for every entry, HasFDerivAt L0_i D_i w_i implies HasFDerivAt (y -> k_i(V) L0_i(y/k_i(V))) D_i ydot_i "
    "(the step dL/dydot_i = D_i); (g'): every negative entry at q0, every non-negative entry no faster than q0, "
    "sum e_i kv_i = (sum e_i) q0 implies every positive entry at q0.",
    None, "to come", "C3 (the energy step; (g) on its other side)",
    "In no scratch: the writer proves them with the freeze (each a few lines: the chain rule with a linear map; "
    "(g)'s argument with every inequality reversed).",
    "none beyond C3's", "DERIVABLE", "yes")

row("3.3 (c); Appendix D card C3-T",
    "C3-T every_store_on_the_centre_clock_two_clocks: on k_i = chi_i q + (1 - chi_i), at every V != 0: the energy, "
    "the momentum and A3-M for the whole each hold iff S_off = 0; the invariant iff S_on S_off = 0; at every V the "
    "inertia iff S_off = 0; with every e_i > 0 and chi_i in {0, 1}, S_off = 0 iff every chi_i = 1.",
    "every_store_on_the_centre_clock_two_clocks", "proved in scratch", "C3 (the specification's 3.3 (iv), (v))",
    "The minimum-chain audit (an instance of C3 by substitution with its algebra: a candidate for ONE-LINE), then "
    "the freeze if a claim still needs its own statement.",
    "Geometry (clocks); observations as C3", "DERIVABLE", "yes",
    lean_text="two_clock_readings, inertia_reading_iff, two_clock_positive (DeriveEnergyC3Scratch.lean)")

row("3.3 (h); Appendix D card A3M-X; 7.5 L1",
    "A3M-X inertia_clause_not_given: a body with a part S0 off the centre's clock keeps A3's balance of energy and "
    "of momentum at a meeting, with the merge observation, in every frame along the line, and its momentum "
    "kappa S1 gamma w equals kappa (S1 gamma + S0) w at w != 0 iff S0 = 0.",
    "inertia_clause_not_given", "proved in scratch", "the law list's label of A3-M (L1); Appendix A item 6",
    "The every-direction form of (b) is to write (variable_every_direction plus the off total); then the freeze.",
    "Geometry (moving centres); observations: the merge and motion observations", "DERIVABLE", "yes",
    lean_text="merge_balances_without_A3M, off_part_every_frame, inertia_clause_iff (InertiaClauseScratch.lean)")

row("3.3 (g); Appendix D card C3-X (f'')",
    "c3x_invariant_kept_iff: for every C > 0, every delta, every X below C in every real inner-product space: some "
    "c keeps (kx - <c, X>)^2 - C^2|c|^2 = 1 iff cq C X <= |kx C delta X|.",
    "c3x_invariant_kept_iff", "frozen", "C3 (C3-X: where a store's own invariant can hold)",
    "Placement by the patterns root's Lean writer (frozen 6 December 2026, 06:38 PST; proved in "
    "CHECK-FREEZE-ROUND3-A's scratch).",
    "none (mathematics on the class C3-X)", "DERIVABLE", "yes", register_id="R156")

row("3.3 (g); Appendix D card C3-X",
    "A63-EXIST: for every delta < -2 and every unit vector, there is X != 0 below C with q(X) <= 1 + 2/delta, so "
    "some c keeps the store's invariant (the existence clause left out of c3x_invariant_kept_iff).",
    "c3x_f_fails_every_below", "proved in scratch", "none on this page (no claim states the existence for every "
    "delta < -2 beyond 3.3 (g)'s bound_needed)",
    "A claim that needs it; until then a NOT NEEDED candidate for the minimum-chain audit.",
    "none (mathematics)", "DERIVABLE", "yes", register_id="R261")

row("3.3; 5.3",
    "The nine placed statements of C3 and C3-X (pair_iff, invariant_signed_dichotomy, identity_8f, "
    "both_sides_class, nonempty_any_two_nonzero, c3x_f_sharp, carriage_unseen_by_the_whole_g, bound_needed, "
    "c3x_f_fails_below): publication and one independent review.",
    "pair_iff", "placed, not public", "C3; E2",
    "Publication in a release and one review against G1 to G10 (with space-inertia, which cites them).",
    "as C3", "DERIVABLE", "yes")

row("3.3 (h); 7.3 n4; 7.5 L1",
    "A3-M: the momentum of an energy H moving at V is P = HV/C^2 for every body (gap D-2), so that SA-5 holds for "
    "every whole and every store.",
    None, "owed derivation", "C3 read as physics; C8 (c) through each store's invariant",
    "A carrier from the three objects: on the store model it waits on gamma-STORE and EXT-CLOCK; on the Collapse's "
    "route (the centre of the complete amount moving uniformly) on four statements not on file; A3's balances at "
    "a meeting do not give it (A3M-X).",
    "Collapse (the centre of the complete amount between collapses); Granularity (momentum from the filter, "
    "central insight 4); Geometry (moving centres in M3,1); observations: the merge and motion observations",
    "DERIVABLE", "yes", related=["R386 MOM-FILTER-T (momentum of the centres across one event, ALREADY)"])

row("3.3 (c), (d); 3.8 (c); 7.3 n5; 7.5 L2",
    "NONNEG-BIND: every entry of a whole is positive; in particular, no light preparation carries a negative entry "
    "among its stores.",
    None, "owed derivation", "C3's positive clauses (every entry positive); C8 (c)",
    "Whether any whole has no negative entry: A3.1 makes the binding of every bound whole negative; for an "
    "unbound whole and for a light preparation the files hold no statement.",
    "Geometry (the whole pattern, its binding); the Collapse (whether a preparation is one whole); observation: "
    "no positive rest energy of light resolved",
    "DERIVABLE", "yes")

row("3.3 (a), (b); 7.3 n3; 7.5 L3",
    "gamma-STORE: each store's action is written in a time of its own, k_i L0_i(ydot_i/k_i), k_i its clock against "
    "the laboratory's.",
    None, "owed derivation", "C3 (all of 3.3 read as physics)",
    "Why a store's action has a time of its own at all: no carrier from the three objects on file.",
    "Geometry (the store's wave on its space, its time); Granularity (the standing-wave axiom's trips)",
    "DERIVABLE", "yes", related=["R097 WHOLE-CLOCK (an internal wave keeps the platform's clock at its place)"])

row("3.3 (f); 7.5 L5",
    "INV-STORE: each entry of nonzero energy keeps its own invariant H_i^2 - C^2|P_i|^2 = e_i^2 on a forward clock "
    "(A3-M for each store).",
    None, "owed derivation", "C3 (h) read as physics; C8 (c)",
    "A3-M for each store; nothing on file derives it from the three objects.",
    "Geometry; the Collapse (as A3-M)", "DERIVABLE", "yes")

row("7.3 n2",
    "EXT-CLOCK (OWN-1): a store's clock is the external metric along its own path, so every point of a store keeps "
    "its centre's clock.",
    None, "owed derivation", "C3 (which clock each store keeps where the invariants do not decide)",
    "What carries EXT-CLOCK from the three objects is not yet understood; OWN-1 derives the one clock on it with two "
    "formal readings of the author's hints.",
    "Geometry (curvature a function of M3,1 only, central insight 7)", "DERIVABLE", "yes",
    related=["R097 WHOLE-CLOCK"])

row("3.2; 7.3 n1",
    "The ownership map of a whole: which local energies of one whole are its distinct stores, and how its binding "
    "enters (DEF IN1b).",
    None, "owed derivation", "C2 (the stores of E0 = sum e + B)",
    "The Geometry of the whole pattern relating its stores and their interactions to one centre.",
    "Geometry (the whole pattern); Granularity (which joint waves are admitted)", "DERIVABLE", "yes")

row("3.8 (c); 5.8 (list a4)",
    "For each of the six spaces other than K_I: a store of zero energy on that space's Form is the empty wave (an "
    "instance of inertia_zero_iff with that Form's modal energy, every frequency positive).",
    None, "to come", "C8 (c): emptiness on every space",
    "Each Form frozen by its selector (no selector for the six on file); then each kernel written as an instance.",
    "Geometry (each space's Form)", "DERIVABLE", "yes",
    related=["R102 FORM-SELECT", "R220 MODAL-ENERGY", "R275 MEMBER-SPHERE"])

row("all points; 5.8 (list a2)",
    "One short physics derivation (not load bearing) beside each of C1, C2, C3 and LI-1 photon_momentum.",
    None, "owed derivation", "G9 for C1, C2, C3; C8 (a)",
    "Written after the review of each Lean statement.",
    "as each statement's", "DERIVABLE", "yes")

row("3.2, 3.3, 3.8; 5.8",
    "One independent review each of SR-1 (FromConservation.lean), the light-inertia module (LightInertia.lean), "
    "moving_observer_reads, and the general statements in the up quark's case file (with their move to a general "
    "module, docstrings 'Instance of', a5).",
    "photon_momentum", "proved, review pending", "C2, C3, C8",
    "No independent review on file; the case file's statements wait on the move (pattern-inertia a2).",
    "as each statement's", "DERIVABLE", "yes")

row("3.9",
    "existing_readings_carry_iff (attr-standing-waves C5): on the realized readings, Y is carried by R iff Y "
    "factors through R; for a total b, with a nonempty target.",
    "existing_readings_carry_iff", "proved in scratch", "C9",
    "The freeze with attr-standing-waves (its holder), in the batch.",
    "none (mathematics); the existing readings of every preparation are observations", "DERIVABLE", "yes")

row("3.9; 7.3 n13",
    "The pairing between two internal spaces (the tilt): its data and the response it gives, so that whether "
    "inertia or the response to gravity is a tilt between spaces can be decided by 3.9's test.",
    None, "owed derivation", "C9 (the tilt reading)",
    "The pairing between spaces is not yet defined.",
    "Geometry (the angle between spaces)", "DERIVABLE", "yes", register_id="R107")

row("3.4; 7.3 n8",
    "The force on every carrier, and its path, in arrangements whose entries move.",
    None, "owed derivation", "C4 beyond the arrangements that do not change in time",
    "Document 6's own statement: not yet understood where entries of the arrangement move (its holder: Part I).",
    "Geometry (clocks and rulers at every moment); central insight 3 (changes act at once)", "DERIVABLE", "yes")

row("3.5; 7.3 n10",
    "How the universe encodes the rest energy: where a potential energy's rest-energy equivalent sits.",
    None, "owed derivation", "C5 (the source, beyond the totals region by region)",
    "Set aside by the author (3 December 2026), a manuscript foreshadowed.",
    "Geometry; the Collapse (the overlap's energy)", "DERIVABLE", "yes", related=["R001 D1-REST"])

row("3.7; 7.3 n9",
    "The value of the gravitational-coupling space's constant lambda_G, the receiver's residual beyond its shares.",
    None, "owed derivation", "C7",
    "No observation on file measures it (AN-9); a held receiver turned in an independently measured tide (DO-6).",
    "Geometry (K_G's receiver Form, GP2 UNTRACED); observation DO-6", "OBSERVATION decides", "yes")

row("3.3 (f); E2 part 5; 7.3 n2",
    "Which clock each store of a moving whole keeps, read store by store (its own energy and momentum at a known "
    "speed, or its laboratory phase rate).",
    None, "owed derivation", "C3 where a positive and a negative entry both ride off the centre's clock; E2",
    "DO-7: no reading of single stores of a moving whole is on file.",
    "Geometry (clocks); observation DO-7", "OBSERVATION decides", "yes")

row("3.8 (e); 5.8 (list a3)",
    "Light's encounters with matter (hadrons on hydrogen at a small, nearly constant share of the proton's rate; no "
    "weak process of light by itself found), read at their sources with every digit and printed uncertainty.",
    None, "owed derivation", "C8 (e): the constraint on the overlap",
    "The rows are on file rounded or recalled; each value is to be read at its source (rule 11).",
    "the overlap (Part II); observations A1 to B5 of the earlier page's observation file", "OBSERVATION decides",
    "yes")

row("3.8; 7.3 n11",
    "Light's own Geometry and Granularity as a moving pattern, and the origin of E = h nu.",
    None, "owed derivation", "C8 (the moving part of a light preparation)",
    "particle-photon's: no carrier on file; E = h nu is IMPORT, h the anchor AN-1.",
    "Geometry (the moving pattern in M3,1); Granularity (its elementary action unit)", "DERIVABLE", "yes")

row("3.3 (f); 7.3 n6",
    "Whether the store model has stores of zero own energy (their clocks are read by no reading of energy and "
    "momentum).",
    None, "owed derivation", "C3 (h): the scope 'every entry of nonzero energy'",
    "A3.1 gives each entry a sign; nothing on file excludes zero.",
    "Granularity (whether such a wave is admitted); Geometry", "DERIVABLE", "yes")

O = []


def prop(obj, name, statement, status, serves, register_id=None):
    assert obj in ("Collapse", "Granularity", "Geometry"), obj
    O.append({"doc": DOC, "object": obj, "property": name, "statement": statement, "status": status,
              "serves": serves, "register_id": register_id})


prop("Collapse", "keeps the complete amount",
     "In every collapse the complete amount of energy is the same before and after; how the collapse works is out "
     "of scope.", "DERIVED: from the conservation axiom (registry entry 2.1; A3.1)", "C2, C5")
prop("Collapse", "the balance of every particle split",
     "Energy and momentum balance for every split of a particle, with the boundary transfers of each outcome.",
     "NOT YET UNDERSTOOD: set aside by the author (1 December 2026: how the Collapse works is out of scope)",
     "C8 (e)")
prop("Collapse", "the centre of the complete amount between collapses",
     "The centre of the complete amount moves uniformly between collapses, which would carry A3-M for every body.",
     "NOT YET UNDERSTOOD (the derivation's route 5.5: four statements not on file)", "C3 (L1)")
prop("Collapse", "the outgoing channels of light's encounters",
     "Which outcomes an encounter of light with matter leaves, at which odds.",
     "NOT YET UNDERSTOOD (with Granularity; the overlap, Part II)", "C8 (e)")
prop("Collapse", "momentum from the odds and the filter",
     "Momentum, linear and angular, comes from the Collapse and Granularity (central insight 4); whether that route "
     "gives A3-M for a whole is not yet shown.",
     "DERIVED on labelled hypotheses for the filter (MOMENTUM-1); its link to A3-M NOT YET UNDERSTOOD", "C3 (L1)")
prop("Granularity", "the unit of action",
     "s = hbar, the unit of every whole turn (AN-1).", "JUST IS (registry 3.1; an anchor)", "C6 (comparison only)")
prop("Granularity", "one amplitude per species",
     "Each species' rest energy fixes one amplitude of its store; none is predicted.",
     "JUST IS candidate: anchors (the November check of the Higgs page: assigned from the observation)", "C2")
prop("Granularity", "light's elementary action unit",
     "What makes each amount of light taken up or given out whole; the origin of E = h nu.",
     "NOT YET UNDERSTOOD (particle-photon; collapse-minimum-step)", "C8")
prop("Granularity", "stores of zero own energy",
     "Whether a store of zero own energy is an admitted wave.", "NOT YET UNDERSTOOD", "C3 (h)")
prop("Geometry", "the fall from the clocks and rulers of M3,1",
     "In every arrangement that does not change in time, every carrier of energy at rest beside an observer on a "
     "platform has the acceleration -a, a = C^2 grad ln f; with R its path is a straightest path of "
     "-C^2 f^2 dT^2 + h, null for light.", "DERIVED (Document 6, 3.5 (ii); force_on_every_carrier, free_path, "
     "light_path)", "C4")
prop("Geometry", "the curvature totals and the complete amount",
     "Conservation through every box is the equality of the time-time curvature totals with the amount totals, "
     "region by region; one G for every observer.", "DERIVED (LAW-2; LAW-1 on H-P, HINT)", "C5")
prop("Geometry", "each store's action in its own time",
     "A store's action is written in a time of its own, k L0(ydot/k).", "NOT YET UNDERSTOOD (gamma-STORE, UNTRACED)",
     "C3")
prop("Geometry", "every point of a store on one clock",
     "Every point of a store's wave keeps its centre's clock (all at one place in M3,1; curvature a function of "
     "M3,1 only).", "DERIVED on formal readings of the author's hints (OWN-1); EXT-CLOCK UNTRACED", "C3")
prop("Geometry", "the ownership map of a whole",
     "Which local energies of one whole are its distinct stores and how its binding enters.",
     "NOT YET UNDERSTOOD (DEF IN1b)", "C2")
prop("Geometry", "no negative entry among light's stores",
     "A light preparation carries no negative entry (NONNEG-BIND for light).", "NOT YET UNDERSTOOD (UNTRACED)", "C8")
prop("Geometry", "each Form's zero-energy kernel",
     "On each space's Form, zero energy forces the empty wave (every modal frequency positive).",
     "DERIVED on K_I's Form (inertia_zero_iff; the Form itself selected, UNTRACED); the spin Form a GAP; the five "
     "others owed", "C8", "R102")
prop("Geometry", "K_G's constant lambda_G",
     "The receiver's tidal residual beyond its shares at their places.",
     "NOT YET UNDERSTOOD; OBSERVATION decides (AN-9, DO-6)", "C7")
prop("Geometry", "the pairing between spaces",
     "The pairing (tilt) between two internal spaces; the angle between two spaces.",
     "NOT YET UNDERSTOOD (not yet defined)", "C9", "R107")
prop("Geometry", "A3-M for every body",
     "The momentum of an energy H moving at V is P = HV/C^2.",
     "NOT YET UNDERSTOOD (UNTRACED, gap D-2; not given by A3's balances at a meeting, A3M-X)", "C3, C8")
prop("Geometry", "light's own moving pattern",
     "The Geometry of a light preparation's moving part in M3,1.", "NOT YET UNDERSTOOD (particle-photon)", "C8")

with open(os.path.join(ART, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
    json.dump({"doc": DOC, "written": "Sun 6 Dec 2026 (BUILD-attr-amount-of-energy)", "rows": P}, fh,
              ensure_ascii=False, indent=1)
with open(os.path.join(ART, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
    json.dump({"doc": DOC, "written": "Sun 6 Dec 2026 (BUILD-attr-amount-of-energy)", "rows": O}, fh,
              ensure_ascii=False, indent=1)
print("open proofs:", len(P), "object properties:", len(O),
      {k: sum(1 for r in O if r["object"] == k) for k in ("Collapse", "Granularity", "Geometry")})
