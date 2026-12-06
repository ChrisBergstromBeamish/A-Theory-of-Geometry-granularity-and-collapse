# make_open_proofs.py: writes ..\OPEN_PROOFS.json (the Lean statements and owed derivations the page waits on;
# BUILD_WAVE_1_MESSAGE.md, "The open-proofs list") and ..\OBJECT_PROPERTIES.json (what the page needs of the
# Collapse, Granularity and the Geometry; BUILD_COMMON_v2.md, addition 3). Written 6 December 2026 (BUILD of
# space-charge-coupling, wave 3). register_id names a row of plan\OPEN_PROOFS_REGISTER.json where one exists.
# Run: python -I -B -X utf8 make_open_proofs.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
ID = "space-charge-coupling"

GEO_E = "Geometry (K_E's Form and the family U = J_Q Omega: EQP2 to EQP4, UNTRACED)"


def row(ref, statement, lean_name, state, claim_served, missing, objects, kind, general, register_id=None, note=None):
    r = {"doc": ID, "ref": ref, "statement": statement, "lean_name": lean_name, "state": state,
         "claim_served": claim_served, "missing": missing, "objects": objects, "kind": kind, "general": general,
         "register_id": register_id}
    if note:
        r["note"] = note
    return r


ROWS = [
    row("3.3, 3.5 to 3.9; card e1",
        "For every finite set of electric modes (X_m, P_m) with mu_m, omega_Qm > 0, every receiver amount (z, p) with "
        "kappa_E > 0 and any omega, every interaction U = J_Q Omega(z, lambda) of the family (Omega C^1, the same at "
        "every point of K_Q, no argument of the centre) and every C^1 setting lambda(t), along every solution of "
        "Hamilton's equations defined at every time: (i) each J_m, J_Q, H_m constant, each mode its free solution "
        "turned by Phi(t) = int_0^t Omega, at every J_Q, zero included; (ii) F_z = -J_Q d_z Omega and dH_E/dt = F_z "
        "dz/dt; (iii) d/dt(sum H_m + H_E + U) = J_Q d_lambda Omega dlambda/dt and the work over [0, T] is H(T) - H(0); "
        "(iv) J_Q = 0 gives U = 0, F_z = 0 and no response to any setting map; (v) zero derivative in the centre "
        "(X, V) in every normed space; (vi) F_z(J) = J F_z(1), reversed with J, split over shares as J_n/J_Q, and "
        "(z, J) -> (-z, -J) reverses F_z exactly when J = 0 or d_z Omega(-z, lambda) = d_z Omega(z, lambda); (vii) U "
        "through sum J_m only. The rate clauses for mu_m, kappa_E != 0, every omega_Qm, every differentiable lambda.",
        "uniform_turning_receiver; uniform_turning_receiver_rates; uniform_turning_receiver_readings",
        "proved in scratch (docs/general-batch-4/codex_draft/GeneralBatch4.lean; checked by CHECK-DRAFT-GENERAL-BATCH-4, "
        "AGREE or AGREE AFTER CORRECTION; corrections applied by FIX-DRAFTS-7, statements unchanged); not frozen",
        "claim items 2 to 5 (3.5 to 3.9); the title's family clauses; 3.14 (i), (iii); 3.15 (a)",
        "Its derivation T1 (which checks the draft against the frozen text) and T2, then the freeze, the Lean writer's "
        "placement and a review.",
        GEO_E + "; Collapse: none along solutions (A3 item 5 for a collapse, cited); observations: none",
        "DERIVABLE: mathematics on the family's form (UNTRACED) with Hamilton's equations (IMPORT)",
        "yes", "R371",
        "R371 (EQP, ALREADY) covers clauses (v) and (vi) by receiver_centre_fixed_controls; the rest is not in the register."),
    row("3.5, 3.6; card e1 (SC3)",
        "e1 along solutions defined on an interval of time only (members whose d_z Omega grows faster than linearly).",
        "uniform_turning_receiver (interval form)", "owed derivation",
        "claim item 2 at full class", "The interval form of the statement and its proof; the drafted statement needs "
        "solutions at every t.", GEO_E, "DERIVABLE (mathematics)", "yes"),
    row("3.5, 3.6; card e1 (G6 against the repair round)",
        "e1 with countably many electric modes and every summable family of receiver harmonics, so that "
        "Pilot.Closed.E_VAR_phase and E_VAR_power (the selected member, all modes) are its instances.",
        "uniform_turning_receiver (summable modes)", "owed derivation",
        "claim item 2; G6 (e1 shows at least what the statements it replaces show)",
        "The card's In takes finitely many electric modes and one receiver amount; the repair-round statements carry "
        "countable modes on the selected member, so e1 does not yet contain them.",
        GEO_E, "DERIVABLE (mathematics: summable sums of the per-mode identities)", "yes"),
    row("3.6, 3.10; card e2",
        "registered_sector: w = h_r z + w_perp with kappa_E(z'' + omega_n^2 z) = F and w_perp free, for every continuous "
        "forcing F(t) h_r; H_E[w] = H_E[h_r z] + H_E[w_perp]; w_perp leaves z, C, U, F_z unchanged; with the marks held, "
        "dJ_E,theta/dt + tau_a + tau_b = 0 and J_E,theta = 0 on w = h_r z.",
        "registered_sector", "to come; (i) to (iii) freezable now; on the selected member Pilot.Closed.E_VAR_modeeq "
        "(repair round) carries the coupled law and the free orthogonal harmonics",
        "2.6 (the marks' efforts), 2.10", "The statement frozen, then drafted and checked; (iv) waits on T1.",
        GEO_E, "DERIVABLE (mathematics)", "yes"),
    row("3.8; card e3",
        "stationary_branch_exists: for V(z, lambda) = kappa_E omega^2 z^2/2 + B_1 lambda sin(eta z) with "
        "kappa_E omega^2 != 0, a branch z_*(lambda), differentiable on a ball about 0, with z_*(0) = 0 and "
        "V_z(z_*(lambda), lambda) = 0.",
        "stationary_branch_exists", "to come (a call of Mathlib's implicit function theorem); freezable now",
        "claim item 4 (the stationary energy's second derivative without the branch as data)",
        "The call written; stationary_receiver takes the branch as data today.",
        GEO_E, "DERIVABLE (mathematics)", "yes"),
    row("3.13; card e4",
        "receiver_rows_from_forward: from the five forward equations, (i) the matrix of dlog reading/dlog constant is "
        "ecDesign (determinant 1, rank 5); (ii) on nonzero inputs R_E = C/(2 pi), c_E = R_E omega_n/n, "
        "kappa_E = 2H_E/(omega_n^2 A^2), eta = 2 pi/Delta z, g = -F_z(0)/(q q_s lambda C eta); (iii) which combinations "
        "every other reading reaches.",
        "receiver_rows_from_forward", "to come; (i), (ii) freezable now; the matrix is printed in Ranks.lean, not computed",
        "claim item 9; 2.13", "The statement frozen, drafted and checked.",
        GEO_E + "; observations: the five measurements (none on file)", "DERIVABLE (mathematics)", "yes"),
    row("3.1; card e5",
        "select_form_charge_coupling: the K_E instance of build-particle-overview c2 select_form(a): the Form, and "
        "which member of the family.",
        "select_form_charge_coupling", "to state, after build-particle-overview c2",
        "2.1; n1", "The general selector (select_form) is not derived; which member is decided by the signed force at a "
        "finite amplitude.",
        "Geometry (the Form), Granularity (an admission may select it); observation: DO-10",
        "OBSERVATION decides which member; the selector itself DERIVABLE once its general card stands", "yes (an instance of a general card)"),
    row("Section 5; task a2",
        "The review under the proof gate of the general Lean held here (patterns root), and the re-audit of the five "
        "repair-round statements Pilot.Closed.E_VAR_modeeq, E_VAR_phase, E_VAR_power, E_EXT_witness, E_IMAGE_energies.",
        "(review)", "to come (review)",
        "every PROVED citation of Sections 3 and 5", "A review of each statement under G1 to G10, with kernel replay.",
        "Geometry", "DERIVABLE (a review of proved mathematics)", "yes"),
    row("3.2", "object-geometry c6 circle_modes_general: the circle's modes with values in any complete real "
        "inner-product space, the profiles' pairings, the still points, at any phase.",
        "circle_modes_general_spectrum; circle_profiles_any_phase; circle_profile_zeros", "proved in scratch at its holder; not frozen",
        "2.2 (the 2n still points)", "The freeze round, placement and review at object-geometry.",
        "Geometry (the circle)", "DERIVABLE (mathematics)", "yes", "R119"),
    row("3.12", "object-geometry c1 (ii) modal_totals_kept (the part clock_change_canonical cites): on a clock of rate "
        "f every energy reads times f; actions, the charge and z unchanged.",
        "modal_totals_kept", "proved in scratch at its holder; not frozen",
        "claim item 8; 2.12; 3.14 (ii)", "The freeze round, placement and review at object-geometry; then its K_E "
        "instance (the claims page's E.EXTRA.792).",
        "Geometry; observation: none", "DERIVABLE (mathematics, on A3.2)", "yes", "R221"),
    row("3.2", "The K_E instance of inertia_modal_identification_goal_closed: the receiver's energy as the sum over its "
        "modes on the whole energy domain (the claims page's W.TRACE.QCFIGE.E).",
        "inertia_modal_identification_goal_closed (K_E instance)", "owed (an instance; BLOCKED on the claims page)",
        "2.2 (energy and action as sums over modes)", "The instance at kappa := kappa_E, nu := c_E/R_E; with the circle "
        "constructor's IsSpectral and ModesComplete (R273).",
        "Geometry (the circle)", "DERIVABLE (mathematics)", "yes", "R273"),
    row("3.9, 3.15; n4", "The datum of route F6a: how the coefficient of a pairing that reads J_Q changes with the other "
        "charges' places: the pairing's law of change (D3), or Omega_0(x - x_b; q_b), or a Form of K_E that changes with "
        "the place through the other charges, with a map from K_E's state to a factor on M3,1.",
        None, "owed derivation",
        "CC1b (n4); 3.14 (vi); the electric force on a centre through K_E",
        "No dependence of K_E's interaction on place is on file; every member has no argument of the centre (3.9).",
        "Geometry (a datum of the pairing or of K_E's Form); Collapse (the force on a centre is the offset of its odds); "
        "observations: DO-10, a signed force at more than one separation, DO-11 (first power of each charge)",
        "DERIVABLE if the Geometry fixes the law of change; OBSERVATION decides between the routes", "yes", "R104",
        "RETRIAGE-OVERLAP section 5: this datum would settle R101 and R104 outright, and R002 and R011's electric part where F6a carries the force."),
    row("3.15; n4", "X-m: whether a Form's metric, measure or constants change with the event (for K_E: through the other "
        "charges).", None, "owed derivation", "n4; 3.15 (c)",
        "Route F6a's K_E Form that depends on the place; not on file.", "Geometry", "DERIVABLE or OBSERVATION decides", "yes", "R101"),
    row("3.5, 3.8; n8", "Which K_E state a whole holds: its stationary point, or a state the reversal of a charge keeps "
        "(the K_E reading a collapse keeps).", None, "owed", "2.5; n8",
        "The reading a collapse keeps on K_E is not fixed (COL E-1).",
        "Collapse (what it keeps beyond A3's totals); Geometry", "JUST IS candidate or DERIVABLE: a property of the Collapse to record, its workings out of scope", "yes", "R105"),
    row("3.9", "force-electrostatic-overlap E-3 electric_local_factor: the local factor the overlap of the charges' waves "
        "sets at each wave's places on M3,1, for N waves.", "electric_local_factor", "owed derivation (cannot be frozen)",
        "CC1b through F1 (the force on a centre)", "Each route stops at a named input; route F6a's is the row above.",
        "Collapse (the odds), Geometry (the overlap)", "DERIVABLE", "yes", "R002"),
    row("3.8; n5", "CC4: a neutral whole's response to an external electric setting, in the apparatus units, for a whole "
        "whose parts keep their own waves and their own Omega_i (sum_i J_i Omega_i at sum_i J_i = 0).",
        None, "owed derivation", "CC4 (n5)",
        "n4 (the place dependence) and a composite's wave (space-charge b4); lambda identified with an external setting "
        "is UNTRACED, made by no document.",
        "Geometry; Collapse (the force through the offset); observation: alpha_n (evaluated, IMPORT), DO-10 on a tagged J_Q = 0 whole",
        "DERIVABLE once n4 stands; OBSERVATION constrains (alpha_n > 0)", "yes"),
    row("3.13; n6", "CC3: a relation from g to the measured electric strength.", None, "owed",
        "CC3 (n6)", "No relation on file; AN-6 is 'To register'; DO-18 not found.",
        "Geometry (the constant g); observation: AN-6, DO-18", "OBSERVATION decides (fixes g), then tests", "yes"),
    row("3.7; n3", "CC2: the comparison between a laboratory instrument and the internal wave (the receiver's two "
        "quadratures, the signed source and the force or the work on one clock).", None, "owed",
        "CC2 (n3)", "No conversion from tracks, traps or voltages to z is derived (pattern-charge-coupling n1).",
        "Collapse (what a registration reads); Geometry", "OBSERVATION decides, with a derivation of the reading", "yes"),
    row("3.11; n2", "The closing K-E.1 and the admission G_E (K-E.2): which waves are complete receivers; TRIP-DOMAIN.",
        None, "owed derivation", "2.11; n2; CC2's selection",
        "The K_E instance of the general admission (object-granularity c6); which waves and cycles make trips.",
        "Granularity (the admission); Collapse (what a trip is); observation: GRN K-E.1's comparison",
        "DERIVABLE (Granularity's admission), with an OBSERVATION to test", "yes", "R045",
        "Also R053 TRIP-DOMAIN and R055 TURN-5."),
    row("3.14; n9", "Where U's rest-energy equivalent sits on M3,1 (d1, back in scope for the part the overlap needs).",
        None, "owed derivation", "3.14 (vi); n9",
        "The placement across regions that cut the support of the placement is not fixed by A3.1, A3.2 and the totals "
        "of regions that hold the whole arrangement (DERIVE-OVERLAP OV-5 (6)).",
        "Geometry (curvature on M3,1); observation: curvature totals of cutting regions (defined, not yet shown performable)",
        "OBSERVATION decides", "yes", "R001"),
    row("3.15", "The pairing between two spaces (GEO-X-17), card OV-DEF: its data stated once, zero included.",
        "PairingData (OV-DEF)", "a definition to write (DERIVE-OVERLAP, checked and fixed)",
        "3.15 (b), (c)", "The card written with its first using statement; which pairing the Geometry holds is not determined.",
        "Geometry", "DERIVABLE (a definition); which pairing: OBSERVATION decides", "yes", "R107"),
    row("3.8", "RA-3 stationary_odd and stationary_interaction_even: for every member with Omega(-z) = 2 Omega(0) - Omega(z), "
        "z_s(-J) = -z_s(J) and (-J) Omega(z_s(-J)) = J Omega(z_s(J)) - 2 J Omega(0).",
        "stationary_odd; stationary_interaction_even", "frozen at force-electrostatic-overlap; proved in scratch",
        "3.8 (the stationary point across a charge reversal)", "The Lean writer's placement and a review.",
        GEO_E, "DERIVABLE (mathematics)", "yes", "R254"),
    row("Section 5.4; task a7", "One physics derivation beside each proof in the minimum set: e1, e2, e4, and the general "
        "Lean of 3.2, 3.7, 3.8, 3.11, 3.13.", None, "owed (physics derivations)",
        "every Lean-carried claim", "None written.", "Geometry, Granularity (3.11)", "DERIVABLE", "yes"),
    row("3.12; n7; task a3", "DT-5 for K_E: tau_E at one place, and the clock of a moving whole.", None,
        "owed: cited from K_Q's answer (QVET_1 SC-b5), not derived twice",
        "2.12; n7", "The citation placed; the joint check (space-flavour a2) for a moving whole.",
        "Geometry (the clock is a function of M3,1)", "DERIVABLE (as K_Q's)", "yes"),
    row("2.15; n1, n4, n5", "DO-10: an amplitude scan and a centre response on one preparation; a receiver reading on a "
        "tagged J_Q = 0 whole; the signed force at a finite amplitude.", None, "an observation, not on file",
        "n1, n4, n5; 3.15 (e)", "No such observation is on file.", "observations", "OBSERVATION decides", "yes"),
]

PROPS = [
    {"object": "Collapse", "property": "totals kept",
     "statement": "In a collapse the totals of A3 are kept: the charge J_Q among them (A3 item 5, with ROLLS-OCCUR at the input that collapses).",
     "status": "JUST IS (registry 2.1: the Collapse obeys conservation; A3 item 5 AXIOM)", "serves": ["2.5", "3.5"], "register_id": None},
    {"object": "Collapse", "property": "the K_E reading kept",
     "statement": "Which reading of K_E a collapse keeps: the comparison, unit and domain for complete receiver waves (COL E-1).",
     "status": "NOT YET UNDERSTOOD", "serves": ["2.5", "n8"], "register_id": "R105"},
    {"object": "Collapse", "property": "the force on a centre is its offset",
     "statement": "A force on a centre is the offset of the centre of the Collapse's odds from the wave's own centre, Cov_p(x, w)/E_p[w] for every factor w >= 0 (F1; F-2 frozen).",
     "status": "DERIVED as mathematics (F-2, frozen at force-gravity-overlap; offset_eq public); F1 itself HINT (the author, 30 November 2026)", "serves": ["2.9", "3.9", "n4"], "register_id": None},
    {"object": "Collapse", "property": "a factor from K_E's state",
     "statement": "A map from K_E's state (and its dependence on the other charges' places) to a local factor on M3,1 that the Collapse's odds read.",
     "status": "NOT YET UNDERSTOOD (KE-FACTOR, named with KE-PLACE)", "serves": ["n4", "3.15 (c)"], "register_id": "R104"},
    {"object": "Collapse", "property": "workings out of scope",
     "statement": "The receiver-initiated event (COL E-5) and the event map are the Collapse's workings; nothing here derives them.",
     "status": "JUST IS (registry 2.1; out of scope by the author's word of 1 December 2026)", "serves": ["7.2 d1"], "register_id": None},
    {"object": "Collapse", "property": "acts at once",
     "statement": "Every change acts at once; the receiver answers the setting at the same moment (A3.4).",
     "status": "DERIVED (gr-doc5-at-once, on its hypothesis H1) with A3.4 AXIOM", "serves": ["3.6", "E4"], "register_id": None},
    {"object": "Granularity", "property": "one unit s = hbar",
     "statement": "One trip of the cycle a complete receiver compares is whole in s = hbar, the same unit on every space (K-E.3, K-X.2).",
     "status": "JUST IS (the standing-wave axiom, on the registry) with AN-1 OBSERVED as its anchor", "serves": ["2.11", "3.11"], "register_id": None},
    {"object": "Granularity", "property": "no least positive action on free waves",
     "statement": "Every n >= 1 and every positive action occur as free K_E waves; b -> db scales (H_E, I_E) by d^2, so there is no least positive action; the return after one turn selects none.",
     "status": "DERIVED (3.2 with K-E.6; attr-standing-waves C2's instance)", "serves": ["2.11"], "register_id": None},
    {"object": "Granularity", "property": "the closing and the admission G_E",
     "statement": "Which closing makes a complete K_E receiver (K-E.1), and the admission test G_E (K-E.2); TRIP-DOMAIN.",
     "status": "NOT YET UNDERSTOOD (object-granularity c6, the general admission)", "serves": ["2.11", "n2", "CC2"], "register_id": "R045"},
    {"object": "Granularity", "property": "J_Q whole in steps of hbar",
     "statement": "The charge moment J_Q of a whole comes in whole steps of hbar, of either sign (space-charge, on the standing-wave axiom with DEF Q-1).",
     "status": "DERIVED at space-charge (cited)", "serves": ["3.3", "3.15 (d): M-3's additivity is consistent with it, not checked"], "register_id": None},
    {"object": "Geometry", "property": "K_E's Form",
     "statement": "K_E is a circle with one real, zero-mean value at each point and the action S_E (EQP2).",
     "status": "NOT YET UNDERSTOOD from the three objects: selected, no selector yet (card e5)", "serves": ["2.1", "3.1", "3.2"], "register_id": None},
    {"object": "Geometry", "property": "the interaction's family",
     "statement": "The interaction is U = J_Q Omega(z, lambda), Omega the same at every point of K_Q, with no argument of the centre; EQP4 the member Omega_E.",
     "status": "NOT YET UNDERSTOOD (EQP3, EQP4 UNTRACED); which member: an observation decides (DO-10)", "serves": ["2.3", "3.3 to 3.9"], "register_id": None},
    {"object": "Geometry", "property": "the circle's spectrum",
     "statement": "The periodic zero-mean modes are n >= 1 with omega_n = n c_E/R_E; the profiles pair as cos n(a - b) or 0.",
     "status": "DERIVED (periodic_spectrum, profile_overlap; object-geometry c6)", "serves": ["2.2", "3.2"], "register_id": "R119"},
    {"object": "Geometry", "property": "a pairing between spaces",
     "statement": "The Geometry may hold a pairing between K_E and another space (OV-0, zero included); which pairing it holds is not determined.",
     "status": "DERIVED as a definition (OV-0, DERIVE-OVERLAP, checked and fixed); allowed by the author's word (6 December 2026, HINT); which pairing: NOT YET UNDERSTOOD", "serves": ["2.15", "3.15"], "register_id": "R107"},
    {"object": "Geometry", "property": "the pairing's law of change",
     "statement": "How a pairing that reads J_Q (or Omega_0, or K_E's Form) changes with the other charges' places.",
     "status": "NOT YET UNDERSTOOD (the datum of route F6a)", "serves": ["n4", "n5", "3.14 (vi)", "3.15 (c)"], "register_id": "R104"},
    {"object": "Geometry", "property": "the apparatus clock",
     "statement": "K_E keeps the apparatus clock it shares with K_Q (EQP1); on a clock of rate f its energies read times f.",
     "status": "EQP1 UNTRACED; the clock change DERIVED at object-geometry c1 (ii) (proved in scratch)", "serves": ["2.12", "3.12"], "register_id": "R221"},
    {"object": "Geometry", "property": "the five constants",
     "statement": "R_E, c_E, kappa_E, g, eta are constants of the Geometry, each fixed by a named measurement; none is fixed on file.",
     "status": "DERIVED: not yet fixed (the Pilot's partner theorems); the values wait on observations", "serves": ["2.13", "3.13"], "register_id": None},
    {"object": "Geometry", "property": "curvature on M3,1",
     "statement": "Curvature is the mathematical curvature on M3,1, a function of M3,1 only; a potential energy enters through the curvature totals inside closed surfaces.",
     "status": "DERIVED (central insight 7; conserved_iff_clock_curvature_totals, law (T) on H-P HINT)", "serves": ["2.14", "3.14"], "register_id": None},
]


def main():
    for name, data in (("OPEN_PROOFS.json", ROWS), ("OBJECT_PROPERTIES.json", PROPS)):
        p = os.path.join(DOC, name)
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
        print("wrote", p, len(data), "rows")


if __name__ == "__main__":
    main()
