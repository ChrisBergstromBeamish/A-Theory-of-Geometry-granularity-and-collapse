# make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for space-inertia
# (BUILD-space-inertia, 6 December 2026; BUILD_WAVE_1_MESSAGE "The open-proofs list" and BUILD_COMMON_v2
# addition 3). The rows are written by hand below; this program only checks the fields and writes JSON.
# register_id: the row of plan\OPEN_PROOFS_REGISTER.json that holds the same statement, where one exists;
# "related" names rows that bear on it without being the same statement.
# Run: python -I -B -X utf8 make_open_proofs.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "space-inertia"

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


row("3.8; 4.8; 5.8; Appendix D card c1",
    "c1 inertia_admitted_image: on D-SPACE, for every modal datum b of K_I with the standing-wave axiom and s = hbar: "
    "(i) on the common phase, the wave exists and b != 0 implies E_I >= s nu_I, image {0} u [s nu_I, inf); (ii) on the "
    "time return, E_I in s nu_I N; (iii) the two readings differ by sum_j (n_j - 1)|b_j|^2 >= 0, zero exactly when only "
    "degree 1 is occupied; (iv) what the translation cycle and D-JOINT give, to be stated by T1.",
    "inertia_admitted_image", "to come", "C7 (3.8); exported to pattern-inertia c2",
    "Its derivation T1 (a3), which must state (iv); then the freeze, a draft and one check.",
    "Granularity (the standing-wave axiom, the unit s); Geometry (K_I's Form, its modal readings K-I.5); observation: hbar (AN-1)",
    "DERIVABLE", "yes", None, ["R045 ADMISSION-5 (the admission G_I needs the cycle)", "R055 TURN-5 (the turn J on K_I)"])
row("3.2 (iii); Appendix D card c2",
    "c2: the K_I instance of object-geometry c6 (ii) with values in R: for n, m >= 1 and every theta0, the profiles "
    "sqrt2 cos n(theta - theta0) and their sine partners orthonormal in dtheta/2pi, zero between the kinds, zero means, "
    "zero angular current, zeros exactly at theta0 + (2j + 1)pi/(2n), j = 0..2n-1 in one turn.",
    "circle_profiles_any_phase; circle_profile_zeros (object-geometry c6 (ii), GeneralBatch4.lean)",
    "proved in scratch", "C2 (3.2), C4 (3.5: no cross term between distinct modes)",
    "The freeze of c6 with c2 as its instance (object-geometry, queue R1); the zero angular current is a one-line "
    "consequence of periodicity, not in c6's printed output.", "Geometry (the circle Form)", "DERIVABLE", "yes", "R119")
row("3.2 (v); 3.3; 5.2",
    "c6 (iii'), (v) of object-geometry: every finite-energy datum on the circle is the energy-norm limit of its modal "
    "truncations, so the circle Form is a member of the quadratic class and c3 applies to it.",
    None, "owed derivation", "C2 (v) on finite-energy data; C3 on the completion H1 x L2 (not claimed here)",
    "A step of object-geometry's derivation (a GAP in its draft).", "Geometry", "DERIVABLE", "yes", "R265",
    ["R273 MEMBER-CIRCLE"])
row("3.2 (v)",
    "c3 modal_energy_sum (object-geometry): for every Form whose action is quadratic (Hilbert basis of modes, any index, "
    "lambda >= 0, a closable symmetric nonnegative form), E = sum_j E_j.",
    "modal_energy_sum", "proved in scratch", "C2 (v)", "Freeze, placement, review (object-geometry).", "Geometry",
    "DERIVABLE", "yes", "R220")
row("3.11; 4.11",
    "c1 (ii) of object-geometry, modal_totals_kept: for every index type and |b'_j| = |b_j|, sum (c q_j)|b'_j|^2 = "
    "c sum q_j|b_j|^2 with no summability; at c = f: E_I -> f E_I, every action unchanged.",
    "modal_totals_kept; clock_change_canonical", "proved in scratch", "C10 (3.11)",
    "Freeze, placement, review (object-geometry).", "Geometry (the modes); A3.2", "DERIVABLE", "yes", "R221")
row("3.11; 5.11",
    "Queue L2: clock_registration (one mode, in the up quark's case file) moved to a general file as an instance of "
    "c1 (ii).", "clock_registration", "proved, review pending", "C10 (3.11)",
    "A move by the Lean writer, docstring 'Instance of'; no new proof.", "Geometry", "DERIVABLE",
    "SPECIFIC with the general form owed: modal_totals_kept (ii)", "R296")
row("3.7; 5.7",
    "One independent review of moving_observer_reads (Proofs/General/Motion.lean), with a docstring line naming the "
    "class with no term joining the time and a place (K-CLASS), in which its reading of f/gamma as the moving "
    "observer's clock in A's units holds (CHECK-DERIVE-INERTIA-A1, CI-4).",
    "moving_observer_reads", "proved, review pending", "C6 (3.7 (i) to (iii))", "The review (a6).",
    "Geometry (clock rates); A3.2, A3.3", "DERIVABLE", "yes", "R402")
row("3.7; 7.5 n10",
    "Whether SR-1 (SR-L8, SR-L9 with SR-L19) replaces the imported special relativity at a place (CS-P11) inside "
    "moving_observer_reads, so that f/gamma rests on A3 with the anchor only.",
    None, "owed derivation", "C6 (the label of the clock at rate f); C5 (alpha)",
    "The join, with LOCAL (UNTRACED) and BRIDGE (HINT) where f changes from place to place.",
    "Geometry (clocks and rulers); A3", "DERIVABLE", "yes", "R113")
row("3.6 (alpha); 3.7 (iii); 7.5 n10",
    "A3-M: the momentum of an energy H moving at V is P = HV/C^2 for every body (gap D-2), under SA-5's energy.",
    None, "owed derivation", "C5 (alpha), C6 (iii)",
    "A derivation from the three objects; DERIVE-ENERGY-C3 section 5 shows A3's balances at a meeting with (L), A-2, "
    "O-MERGE, O-MOTION do not give it; the Collapse's route waits on four statements not on file.",
    "Collapse (momentum is derived from the Collapse and Granularity, the author's standing word); Granularity",
    "DERIVABLE", "yes")
row("3.6 (v) (gamma); 7.5 n3",
    "Part (gamma): a store's action is written in its own time, L_t = k L0(ydot/k), with k the clock of the observer "
    "moving with the centre (gamma-STORE).", None, "owed derivation", "C5 (the coefficient E/C^2 from the store)",
    "A derivation from the three objects; inside the two-clock and one-sided families C3's results carry it for "
    "positive stores, and C3 (h) for stores keeping their own invariants.",
    "Collapse (what sets a store's clock: the author's hint of 30 November 2026, the clock from the conservation laws); "
    "Geometry (the store's time as the centre's own clock)", "DERIVABLE",
    "yes", None, None, None, "a premise not yet traced; no step on file reduces it to the objects")
row("3.6 (v) (beta)",
    "EXT-CLOCK: a store's clock is the external metric's rate on its projected path (under OWN-1's one_clock, with "
    "CoLocation and CURV-M31 read formally).", "one_clock", "owed derivation", "C5 (beta)",
    "A derivation of EXT-CLOCK; CURV-M31 is central insight 7 (curvature is a function of M3,1 only).",
    "Geometry (curvature on M3,1); Collapse", "DERIVABLE", "yes")
row("3.6 (iii)",
    "INV-STORE: each entry of nonzero energy keeps its own invariant H_i^2 - C^2|P_i|^2 = e_i^2 (A3-M for each store).",
    None, "owed derivation", "C5 (iii), with invariant_signed_dichotomy",
    "A3-M for each store (the row above), or an observation of single stores.", "Collapse; Granularity",
    "DERIVABLE", "yes", None, None, None, "OBSERVATION also decides it: DO-7, a store's own pair")
row("3.6; 7.8",
    "NONNEG-BIND: no entry of a body is negative. Needed by C3's positive results (6a) to (6d) and by "
    "attr-amount-of-energy C2; not needed by C3 (h) in its signed form.", None, "owed derivation",
    "C3's positive results quoted in 3.6; L9", "No criterion on file; A3.1 makes the binding of every bound "
    "arrangement negative, so it excludes bound wholes that carry their binding as an entry.",
    "Collapse (which entries a body carries); Geometry", "JUST IS candidate: listed for the author's review, not adopted",
    "yes", None, None, None, "on the author's review list of laws; the page does not rest on it for (h)")
row("3.6 (ii) to (iv); 5.6",
    "C3 (d) pair_iff, C3 (h) invariant_signed_dichotomy, C3-X both_sides_class and carriage_unseen_by_the_whole_g: "
    "publication and an independent review of the placement.",
    "pair_iff; invariant_signed_dichotomy; both_sides_class; carriage_unseen_by_the_whole_g", "placed, not public",
    "C5 (ii) to (iv); E1, E2", "Publication with attr-amount-of-energy; a review.", "Geometry (clocks); A3",
    "DERIVABLE", "yes", None, ["plan/FROZEN.json rows 41, 42, 44, 47"])
row("3.6 (ii)",
    "C3-T every_store_on_the_centre_clock_two_clocks (a) to (d): on the two-clock family at V != 0, H = gamma E0, "
    "P = gamma E0 V/C^2 and A3-M for the whole each hold exactly when the off-clock entries add to zero; the invariant "
    "exactly when S_on S_off = 0.", "every_store_on_the_centre_clock_two_clocks (scratch: two_clock_readings)",
    "proved in scratch", "C5 (ii); E1", "The freeze (DERIVE-ENERGY-C3 section 7 says yes); not in FROZEN.json.",
    "Geometry (clocks)", "DERIVABLE", "SPECIFIC with the general form on file: C3 (d) pair_iff (its instance by "
    "k_i = chi_i q + (1 - chi_i))")
row("3.2 to 3.4; 5.2",
    "a6: one independent review of the space's public Lean against the gate (variation, spectrum, energy, action, "
    "range, kept energy), the re-audits I.MODE.cycles, I.OWNER.coherent, I.OWNER.carriage, and whether the pilot's "
    "Parseval closure closes the modal goal and full_energy_transform_goal.",
    "inertia_variation; periodic_spectrum; standing_energy; standing_action; inertia_positive_range; "
    "inertia_energy_const; inertia_zero_iff; inertia_modal_identification_goal_closed", "proved, review pending",
    "C2 to C4", "The reviews.", "Geometry", "DERIVABLE", "yes")
row("3.2; 3.6; 5.2; 5.6",
    "a5: the general statements held in the up quark's case file (wave_equation, wave_periodic, wave_mean_zero, "
    "standing_wave_on_wave, own_clock_deriv, carried_stores_deriv, carried_centre_momentum, finite_speed_tensor, "
    "occupied_positive_inertia) to a general module; docstrings 'Instance of' on the instances; the space's Lean "
    "header to name SA-5 and A3-M.", None, "proved, review pending", "C2, C5",
    "A move by the Lean writer; no proof change.", "Geometry", "DERIVABLE", "yes")
row("3.8; 7.5 n2",
    "TRIP-DOMAIN: which waves and cycles make their own trips; D-SPACE or D-JOINT.", None, "owed derivation",
    "C7 (D-SPACE is its hypothesis)", "A derivation (the author, 30 November 2026: 'The science can tell us').",
    "Granularity; Collapse", "DERIVABLE", "yes", "R053")
row("3.8; 7.5 n1",
    "K-I.1: which cycle a complete inertia wave closes (common phase or time return), and so the admission G_I (K-I.3).",
    None, "owed derivation", "C7", "Derive which operation a reference can compare on an independently complete "
    "inertia wave; measure that comparison on a two-mode preparation with its centre energy and frequencies.",
    "Granularity; Geometry", "OBSERVATION decides", "yes", "R045", ["R055 TURN-5"])
row("3.1; 7.5 n4",
    "SEL-I: the selector of K_I's Form (targets IN1 to IN3 and I-1's reading); its verdict at its strength, with any "
    "other Form that meets every target.", None, "owed derivation", "C1 (the Form's label)", "a4.",
    "Geometry", "DERIVABLE", "yes", "R102")
row("3.13; L1",
    "GEO-X-17: the pairing between two spaces (a tilt), with its data and the response calculated from it; the angle "
    "between K_I and another space.", None, "owed derivation", "3.13 (the third reading of K_I)",
    "Its definition; the author (6 December 2026) keeps it a possibility unless proved impossible.", "Geometry",
    "DERIVABLE", "yes", "R107")
row("3.13",
    "existing_readings_carry_iff (attr-standing-waves C5): a measured rest energy or inertia is carried by the existing "
    "readings exactly when it is constant on their fibres (a call of factors_on_fibres).",
    "existing_readings_carry_iff", "to come", "3.13", "attr-standing-waves' card C5.", "Geometry",
    "DERIVABLE", "yes")
row("3.12; 7.10 a2",
    "DERIVE-I-SHARPEN (DT-7 on K_I): how K_I sharpens the account of gravity, as one derivation of 3.12 (i) to (vi).",
    None, "owed derivation", "2.12 / 3.12", "a2's T1 and T2.", "Geometry; Collapse (A3.1's entries)", "DERIVABLE",
    "yes")
row("3.7 (iv); 7.5 n9",
    "The clock of a body where the readings join the time and a place (a distribution in motion, M-3, M-5): the "
    "platform's route f/gamma_rel against a metric with a joining term (f/gamma_rel)(1 - beta/(C^2 f^2)).", None,
    "owed derivation", "C6 outside K-CLASS; E3", "The clocks and rulers of a distribution in motion (Part I), not yet "
    "writable; CIRC_I_GENERAL J2.", "Geometry", "DERIVABLE", "yes", None, None, None,
    "an observation also decides: clocks at equal speeds with b.V of opposite signs, compared in A's time")
row("3.7 (iv); 7.5 n8",
    "The clock a body keeps where f at its place is not a positive real number or the rulers are not an inner product.",
    None, "owed derivation", "C6 outside POS", "object-geometry a3 (G-g).", "Geometry", "DERIVABLE", "yes")
row("3.12 (i); 7.5 n6",
    "The ownership map of a named whole: which stores it carries and how its binding enters (DEF IN1b; I.EXTRA.713).",
    None, "owed derivation", "3.12 (i); IN1b", "pattern-inertia n3.", "Collapse; Geometry", "DERIVABLE",
    "SPECIFIC with the general form owed: the map for every whole")
row("3.10; 7.5 n5",
    "The values of a_I, v_I, kappa_I (and nu_I), with their uncertainties and units.", None, "owed derivation",
    "C9", "The three named observations (the circumference, a timed mode, an energy at a known height); none on file.",
    "Geometry; observations", "OBSERVATION decides", "yes")
row("3.9; 5.9",
    "The reversal statements stores_even and rest_even: publication and review; which reversal is the physical "
    "antiparticle (AS-P11 or G4).", "stores_even; rest_even", "proved, review pending", "C8",
    "Publication with attr-antiparticle; the antiparticle operation derived from the Geometry.", "Geometry",
    "DERIVABLE", "yes")
row("Section 4; 7.10 a8",
    "a8: one physics derivation each for c1, c2 and the general Lean of 3.2 to 3.4.", None, "owed derivation",
    "C2, C4, C7", "To write (none exists).", "Geometry; Granularity", "DERIVABLE", "yes")

# ---------------------------------------------------------------- object properties
O = []


def prop(obj, name, statement, status, serves, register_id=None):
    assert obj in ("Collapse", "Granularity", "Geometry")
    O.append({"doc": DOC, "object": obj, "property": name, "statement": statement, "status": status,
              "serves": serves, "register_id": register_id})


prop("Collapse", "keeps the complete amount",
     "In every collapse the complete amount of energy is the same before and after; how the collapse works is out of scope.",
     "DERIVED: from the conservation axiom (ConservationAxiom.collapse_keeps_of_conservation; registry entry 2.1)",
     "C3")
prop("Collapse", "moves energy between stores",
     "A collapse may change the energy of a K_I store while the complete amount is kept; what it does to each store "
     "is not described.", "NOT YET UNDERSTOOD (out of scope: d1, registry entry 2.1)", "C3; 3.12 (i)")
prop("Collapse", "sets a store's clock",
     "After a collapse (a created pair, for one), the clock each store keeps is set by the conservation laws (the "
     "author's hint of 30 November 2026); that the store's action is written in its own time is part (gamma).",
     "NOT YET UNDERSTOOD (part (gamma) UNTRACED)", "C5 (gamma); C6")
prop("Collapse", "momentum of a moving energy (A3-M)",
     "P = HV/C^2 for every body; momentum is derived from the Collapse and Granularity, never added as a law.",
     "NOT YET UNDERSTOOD (gap D-2; DERIVE-ENERGY-C3 section 5: A3's balances do not give it)", "C5 (alpha); C6 (iii)")
prop("Collapse", "carriage of stores",
     "Whether a collapse can leave an entry of a body off its centre's clock: the body's motion does not decide it "
     "(C3-X); each entry's own invariant does, unless a positive and a negative entry both run off it.",
     "NOT YET UNDERSTOOD as a property of the Collapse; the mathematics of the readings DERIVED (C3)", "C5 (iii), (iv); E2")
prop("Collapse", "changes act at once",
     "Every change acts at once (A3.4), used through Document 6 for the fall.",
     "DERIVED (Document 5, on its hypothesis H1)", "C6 (v)")
prop("Granularity", "the standing-wave axiom",
     "A wave exists exactly when one trip round its turn multiplies it by a whole turn, J = n s.",
     "AXIOM (the author's yes, 2 December 2026); its proof from the Geometry a HINT", "C7")
prop("Granularity", "one unit for every space",
     "s = hbar on every internal space (K-I.4, K-X.2).", "DERIVED as Q = n s* with s* fixed by hbar (OBSERVED anchor, AN-1)",
     "C7; C9")
prop("Granularity", "the cycle of a complete inertia wave",
     "Which cycle a complete K_I wave closes: common phase or time return (K-I.1); hence the admission G_I.",
     "NOT YET UNDERSTOOD", "C7", "R045")
prop("Granularity", "which waves make their own trips",
     "TRIP-DOMAIN: D-SPACE or D-JOINT.", "NOT YET UNDERSTOOD", "C7", "R053")
prop("Granularity", "the floor of the readings",
     "E_I >= nu_I I_I on every modal datum, equality exactly when only degree 1 is occupied (K-I.5).",
     "DERIVED (GRN-60; c1 (iii) to come)", "C7 (iii)")
prop("Geometry", "K_I's Form",
     "An oriented circle with a quadratic action and real, periodic, mean-zero data of finite energy.",
     "JUST IS candidate: selected (IP1, IP2, IP4 UNTRACED); no selector for K_I on file; registry entry 1.5 holds that "
     "inertia just is, with its space", "C1 to C5", "R102")
prop("Geometry", "the circle's spectrum at every phase",
     "lambda = n^2, the profiles orthonormal at every phase with 2n fixed zeros.",
     "DERIVED (public Lean; object-geometry c6 a checked draft)", "C2", "R119")
prop("Geometry", "the energy as a sum over modes",
     "E = sum of modal energies for every smooth datum; for finite-energy data, the completion of the Form.",
     "DERIVED on C1 data and for every quadratic Form (c3, checked draft); the completion NOT YET UNDERSTOOD (a gap)",
     "C2 (v)", "R220")
prop("Geometry", "the clock of a moving body at a place of rate f",
     "k = f/gamma(V/f) = sqrt(f^2 - h(V,V)/C^2), each body its own, on K-CLASS with POS.",
     "DERIVED (DERIVE-INERTIA-A1, a substitution into moving_observer_reads, at its labels)", "C6")
prop("Geometry", "every point of a store on one clock",
     "Every point of a store's wave keeps the clock of its centre (all at one place in M3,1; curvature a function of "
     "M3,1 only).", "DERIVED on formal readings of the author's hints (OWN-1); EXT-CLOCK UNTRACED", "C5 (beta)")
prop("Geometry", "the angle between spaces",
     "The pairing (tilt) between K_I and another space; the angle between two spaces.",
     "NOT YET UNDERSTOOD (a possibility the Geometry may hold: the author, 6 December 2026)", "3.13; L1", "R107")
prop("Geometry", "the constants of K_I",
     "a_I, v_I, kappa_I are not fixed by the observations on file; three named observations fix them together, each "
     "needed.", "DERIVED (the Pilot's statements); their values: OBSERVATION decides", "C9")
prop("Geometry", "clocks where time and place are joined",
     "The clock of a body where the readings have a term joining the time and a place.",
     "NOT YET UNDERSTOOD", "C6 outside K-CLASS")

with open(os.path.join(ART, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
    json.dump({"doc": DOC, "written": "Sun 6 Dec 2026 (BUILD-space-inertia)", "rows": P}, fh, ensure_ascii=False, indent=1)
with open(os.path.join(ART, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
    json.dump({"doc": DOC, "written": "Sun 6 Dec 2026 (BUILD-space-inertia)", "rows": O}, fh, ensure_ascii=False, indent=1)
print("open proofs:", len(P), "object properties:", len(O),
      {k: sum(1 for r in O if r["object"] == k) for k in ("Collapse", "Granularity", "Geometry")})
