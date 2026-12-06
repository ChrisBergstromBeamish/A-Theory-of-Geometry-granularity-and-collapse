# make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for pattern-inertia
# (BUILD-pattern-inertia, 6 December 2026; BUILD_WAVE_1_MESSAGE "The open-proofs list" and BUILD_COMMON_v2
# addition 3). Adapted from space-inertia's copy; the rows are written by hand below; this program only
# checks the fields and writes JSON.
# register_id: the row of plan\OPEN_PROOFS_REGISTER.json that holds the same statement, where one exists;
# "related" names rows that bear on it without being the same statement; "ledger" names the row of the
# library's ledgers (C.., G.., Y..) that holds the same property.
# Run: python -I -B -X utf8 make_open_proofs.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "pattern-inertia"
WRITTEN = "Sun 6 Dec 2026 (BUILD-pattern-inertia)"

KINDS = {"DERIVABLE", "JUST IS candidate", "OBSERVATION decides", "IMPORT"}
STATES = {"to come", "frozen", "proved in scratch", "owed derivation", "proved, review pending", "placed, not public"}

P = []


def row(ref, statement, lean_name, state, claim_served, missing, objects, kind, general, register_id=None,
        related=None, why=None):
    assert state in STATES, state
    assert kind.split(":")[0] in KINDS, kind
    r = {"doc": DOC, "ref": ref, "statement": statement, "lean_name": lean_name, "state": state,
         "claim_served": claim_served, "missing": missing, "objects": objects, "kind": kind, "general": general,
         "register_id": register_id}
    if related:
        r["related"] = related
    if why:
        r["kind_why"] = why
    P.append(r)


row("3.6; 4.6; 5.6; Appendix D card c2",
    "c2 census_on_admitted_image: on each image of c1 (common phase {0} u [s nu_I, inf); time return s nu_I N), "
    "under I-store and with nu_I > 0 free, the set N of nu_I at which every census reading meets the image, written "
    "exactly (on the common phase the interval (0, min_r hi_r / s], hi_r = e_r for a location, upper limits "
    "excluded); N is nonempty, so the census raises no alarm on the axiom under I-store, and N is the census's "
    "constraint on K-I.6.",
    "census_on_admitted_image", "to come", "C6",
    "c1 first (space-inertia's T1 and freeze); then this card's own derivation T1, which must give N's exact form "
    "on the time return; then the freeze, a draft and one check.",
    "Granularity (the standing-wave axiom, the unit s = hbar); Geometry (K_I's Form, E_I = nu_I sum n_j |b_j|^2); "
    "observations: the census's 1,034 readings (edition 5) and hbar (AN-1)",
    "DERIVABLE", "yes", None, ["R501 INERTIA-ADMITTED (c1, which it calls)", "R513 INERTIA-CONSTANTS (nu_I)"])
row("3.11; 4.11; 5.11; Appendix D card c3",
    "c3 nuisance_rank_any: for every m, k and every M in Q^(m x k), rank[M | 2 Id_m] = m and rank[M | 2 Id_m] - "
    "rank(2 Id_m) = 0.",
    "nuisance_rank_any", "to come", "C10",
    "The writing only: the proof of nuisance_amplitude_rank with Fin 4 replaced by Fin k (pure mathematics; "
    "frozen-now by the SPEC, not yet in FROZEN.json).",
    "Geometry (the constants of the Form); observations: none (each row its own amplitude)",
    "DERIVABLE", "yes (replaces the SPECIFIC four-column statement)", None,
    ["nuisance_amplitude_rank and nuisance_marginal_rank (k = 4) and nuisance_marginal_rank_39 become instances"])
row("3.6 (cited; held by space-inertia)",
    "c1 inertia_admitted_image (space-inertia's): on D-SPACE, s = hbar: (i) common phase, image {0} u [hbar nu_I, inf); "
    "(ii) time return, image hbar nu_I N; (iii) the readings differ by sum (n_j - 1)|b_j|^2 >= 0; (iv) by its T1.",
    "inertia_admitted_image", "to come", "C6 (through c2)",
    "space-inertia's T1 (a3), stating (iv); then the freeze.",
    "Granularity; Geometry; observation: hbar", "DERIVABLE", "yes", "R501")
row("3.8; 4.8; 5.8",
    "For every finite family of readings X_j with standard errors sigma_j and every real g_j: the standard error of "
    "sum g_j X_j is at most sum |g_j| sigma_j, from |Cov(X_j, X_k)| <= sigma_j sigma_k (the claims page's I.DIFF.bound).",
    None, "owed derivation", "C8 (2.8: a direct difference against its endpoints)",
    "A Lean statement (search Mathlib's variance and covariance lemmas first); pure mathematics.",
    "none of the three objects: mathematics; observations: the listing's printed errors",
    "DERIVABLE", "yes", None, None)
row("3.4; 3.2; 5.2 to 5.5 (a6)",
    "Close by citation the claims page's I.OWNER.binding (every real D = e + (D - e) with any e > 0, one line) and "
    "I.MODE.image's positive part (standing_wave_on_wave, wave_equation, wave_periodic, wave_mean_zero).",
    None, "owed derivation", "C2, C4",
    "A citation pass on the claims page; no new proof.",
    "Geometry (K_I's Form)", "DERIVABLE", "yes", None, ["R508 INERTIA-REVIEW (space-inertia's a6)"])
row("3.3; 5.3 (a1)",
    "The 1,196 inertia certificates of each census edition with Lean carry docstrings beginning 'Instance of "
    "Certifies (pattern-overview 3.2), given meaning by 3.2 through admitted_every_value'.",
    "Certifies", "placed, not public", "C3",
    "The generator regenerates the docstrings (gen_reconcile.py); no proof change.",
    "observations: the census", "DERIVABLE", "yes (the certificates are instances by observation)", None, None)
row("3.2; 3.5; 5.2, 5.5 (a2)",
    "The general statements held in the up quark's case file (wave_equation, wave_periodic, wave_mean_zero, "
    "standing_wave_on_wave, allocation_freedom, redistributions_rank, ownership_data_fixes) moved or re-exported to a "
    "general module; inertia_image to call inertia_positive_range directly.",
    None, "proved, review pending", "C2, C5", "A move by the Lean writer; no proof change.",
    "Geometry", "DERIVABLE", "yes", "R509", ["build-particle-overview candidate 5 (one move, three rows)"])
row("3.1; 3.3; 5.1 (a3)",
    "The twelve quark rows on K_I read as NO-READING with the relationship ownership_map (labels unchanged); the "
    "tallies become 1,022 / 0 / 174 with bases 296 / 724 / 0 / 2.",
    None, "owed derivation", "C3 (the tallies)", "The generator's run (R3); the numbers are to be confirmed by it.",
    "observations: the census's quark rows", "DERIVABLE", "yes", None, None)
row("3.3; 5.1, 5.3",
    "The census Lean (ParticlePatterns: CensusRow.inertiaReadings, Reading.Admitted, Certifies, alarm_iff, "
    "admitted_every_value, admitted_every_observed, observed_alarm_iff, inertia_image, energy_band, energy_limit, "
    "energyUpper_admitted, Candidate) published, with its review on file.",
    None, "placed, not public", "C1, C2, C3, C9",
    "Publication: where ParticlePatterns lives (the author's question on file, 04 B10 = D-H1).",
    "observations: the census", "DERIVABLE", "yes", None, None)
row("3.4; 3.5; 5.4",
    "sum_fixes_no_part (bsm-pattern's c1): over every finite index with two distinct members and every additive "
    "commutative group with a nonzero element, a sum fixes no part; allocation_freedom becomes its call at the merge.",
    "sum_fixes_no_part", "proved in scratch", "C4, C5",
    "The freeze and the placement (a checked draft of general-batch-1, AGREE); the merge (D11).",
    "none of the three objects: mathematics", "DERIVABLE", "yes", None, None)
row("3.5; 5.5",
    "pair_iff (C3 (d)): publication and an independent review of its placement.",
    "pair_iff", "placed, not public", "C5 (iv)", "Publication and review with attr-amount-of-energy.",
    "Collapse (the stores' clocks); mathematics", "DERIVABLE", "yes", "R506")
row("3.7; 5.7",
    "stores_even, rest_even: publication and review.",
    "stores_even", "proved, review pending", "C7", "Publication with attr-antiparticle.",
    "Geometry (the reversal on the seven Forms)", "DERIVABLE", "yes", "R514")
row("3.5 (iii); 3.13 n3; 7.5",
    "For a named whole: the ownership data, which stores it carries, how its binding enters, which ride its centre's "
    "clock (ownership_map; DEF I-1 IN1b); this is what replaces I-store.",
    "ownership_map", "owed derivation", "C4, C5",
    "Which physical operation changes one store of a tagged whole alone; each store's unit conversion; no derivation "
    "or apparatus on file. The author (3 December 2026): 'For now, we don't know how the universe encodes the rest "
    "energy.'",
    "Collapse (which modes a whole holds, how its rest energy is allocated); Granularity (values on every dimension); "
    "observation: a single-store change read at the centre",
    "OBSERVATION decides", "SPECIFIC per named whole; the general form owed: the map for every whole", "R512",
    ["R442 OWNERSHIP (the general map)"])
row("3.6; 3.13 n1",
    "K-I.1: which cycle a complete inertia wave closes (the common phase or the time return), and with it the "
    "admission G_I (K-I.3).",
    None, "owed derivation", "C6",
    "The operation a reference can compare on an independently complete inertia wave.",
    "Granularity (READ-TURN); observation: K-I.1's two-mode comparison",
    "DERIVABLE", "yes", "R045", ["R055 TURN-5", "R501"])
row("3.6; 3.13 n2",
    "TRIP-DOMAIN: which waves make their own trips, D-SPACE or D-JOINT.",
    None, "owed derivation", "C6 (D-SPACE is c1's hypothesis)",
    "A derivation or EP-12; the author (30 November 2026): 'The science can tell us'.",
    "Granularity; Collapse (whether it acts on each internal space separately)",
    "JUST IS candidate", "yes", "R053", None,
    "the register's kind; an observation (EP-12) can decide")
row("3.11; 3.13 n4",
    "The values of a_I, v_I, kappa_I and nu_I, with their uncertainties and units.",
    None, "owed derivation", "C10 (not fixed)", "The three observations space-inertia names; none on file.",
    "Geometry; observations", "OBSERVATION decides", "yes", "R513")
row("3.12; 3.13 n5",
    "A measured quartet (e, W, C, I) on one prepared store, testing 2eW + W^2 - C^2 I^2 = 0.",
    "impulse_residual", "owed derivation", "C11",
    "The observation; DAUM 2019's input unit, TRASSINELLI 2016's budget, the Rainville tables.",
    "Collapse (preparation and work at an event); observations", "OBSERVATION decides", "yes", None)
row("3.13 n6; 7.7",
    "The neutrinos' absolute rest energies (only effective bounds on file).",
    None, "owed derivation", "C3 (the six neutrino rows are blank)", "An absolute reading.",
    "observations", "OBSERVATION decides", "yes", None)
row("3.5 (iv); E1",
    "A3-M: the momentum of an energy H moving at V is HV/C^2, for every body and every store; under SA-5's energy.",
    None, "owed derivation", "C5 (iv)'s reading as SA-5's pair; C11's centre relation",
    "Gap D-2: A3's balances do not give it; the trace to the Collapse and Granularity.",
    "Collapse; Granularity (momentum is derived from them)", "DERIVABLE", "yes", "R022", ["R504 INV-STORE"])
row("3.5; 3.12",
    "IP3's coupling, part (gamma): a store's action is written in its own time, on its centre's clock.",
    None, "owed derivation", "C5 (which entries ride the clock), C11",
    "A derivation; the author's hint of 30 November 2026 on the clock of a created pair.",
    "Collapse (what clock a created store gets)", "DERIVABLE", "yes", "R502")
row("3.2",
    "The selection of K_I's Form (IP1, IP2, IP4): a selector's output for K_I.",
    None, "owed derivation", "C2", "No selector for K_I is written.",
    "Geometry; Granularity could constrain it", "OBSERVATION decides", "yes", "R102", None,
    "the register's kind: a constraint or an observation read through a forward map selects")
row("3.7",
    "Which reversal is the physical antiparticle (AS-P11 or G4).",
    None, "owed derivation", "C7 (the named pairs)", "Not yet understood which reading is physical.",
    "Geometry", "OBSERVATION decides", "yes", "R460")
row("7.1 (a8)",
    "One physics derivation beside each proof of the minimum set: 3.3, 3.4, 3.8, c2, c3.",
    None, "owed derivation", "C3, C4, C8, C6, C10", "None written.",
    "as each statement", "DERIVABLE", "yes", "R432")
row("3.8; 3.9; 3.12; 7.6 (a5)",
    "The arithmetic of the published page (the 24 differences, the four relation families, the pair residuals, the "
    "pion computations, the Higgs boson's combination) recomputed at the database's digits, both carried.",
    None, "owed derivation", "C8 (comparisons only)",
    "A computation on the census files (rule 11: the printed inputs are rounded).",
    "observations: the census at full precision", "DERIVABLE", "SPECIFIC: arithmetic on observations (instances)", None)
row("3.1 (a4)",
    "A row of the library's observations file for the census rest-energy column, as for its charges and its J.",
    None, "owed derivation", "C1", "The library edition.", "observations", "OBSERVATION decides", "yes", None)

O = []


def prop(obj, name, statement, status, serves, register_id=None, ledger=None):
    assert obj in ("Collapse", "Granularity", "Geometry")
    r = {"doc": DOC, "object": obj, "property": name, "statement": statement, "status": status, "serves": serves,
         "register_id": register_id}
    if ledger:
        r["ledger"] = ledger
    O.append(r)


prop("Collapse", "keeps every conserved total",
     "In every collapse the complete amount of energy, the momentum and the other conserved totals are the same "
     "before and after; how the collapse works is out of scope.",
     "DERIVED: axiom A3 (A3.1); registry 2.1", "C5 (a whole's total is one number)", None, "C02")
prop("Collapse", "the listed values are outcomes",
     "Every listed rest energy is read from collapses in an apparatus, through the listing's reductions; the census "
     "treats each as a constraint.",
     "JUST IS (registry 2.1: the collapse occurs) with the reductions IMPORT", "C1, C3", None, None)
prop("Collapse", "allocation of a whole's rest energy",
     "How a whole's rest energy is shared among its stores and its binding, and which modes it holds through a "
     "decay.",
     "NOT YET UNDERSTOOD (n3); the census reads it as one store (I-store, a choice)", "C4, C5", "R512", "C30")
prop("Collapse", "the clock a store keeps",
     "After a collapse the clock each store keeps is set by the conservation laws (the author's hint of 30 November "
     "2026); whether a collapse can leave an entry off its centre's clock; the body's motion does not decide it.",
     "NOT YET UNDERSTOOD (part (gamma), UNTRACED); the motion's part DERIVED (pair_iff: only V != 0 separates)",
     "C5 (iv)", "R502", "C31")
prop("Collapse", "A3-M",
     "The momentum of an energy H moving at V is HV/C^2 for every body and every store.",
     "NOT YET UNDERSTOOD (gap D-2)", "C5 (iv)'s reading; C11", "R022", "C17")
prop("Collapse", "acts on each internal space separately",
     "Whether the Collapse acts on each internal space's wave on its own (registry 2.2's second clause), the same "
     "question as D-SPACE against D-JOINT.",
     "JUST IS candidate (the register's TRIP-WHOLE); OBSERVATION can decide (EP-12)", "C6", "R054", None)
prop("Granularity", "the standing-wave axiom",
     "A wave exists exactly when one trip of its comparison cycle returns it with a whole turn.",
     "JUST IS (axiom, the author's yes)", "C6", None, "G02")
prop("Granularity", "one unit s = hbar",
     "The unit of the whole-turn test is hbar on every internal space.",
     "JUST IS (registry 3.1), OBSERVATION as the anchor (AN-1)", "C6, C10", None, "G03")
prop("Granularity", "the energy floor of a reading",
     "On K_I, E_I >= nu_I I_I; every energy above the floor occurs (the attribute sets a floor, not the energy).",
     "DERIVED (GRN-60; central insight 12)", "C6 (c1 (i))", None, "G08")
prop("Granularity", "which waves make their own trips",
     "D-SPACE or D-JOINT.", "JUST IS candidate (TRIP-DOMAIN); OBSERVATION can decide (EP-12)", "C6", "R053", "G09")
prop("Granularity", "which cycle the axiom compares on K_I",
     "The common phase or the time return (K-I.1; READ-TURN).", "NOT YET UNDERSTOOD", "C6", "R045", "G10")
prop("Granularity", "the admission on K_I",
     "Which inertia waves are complete packets (G_I, K-I.3).", "NOT YET UNDERSTOOD (MISSING)", "C6, C9", "R045", "G11")
prop("Granularity", "one amplitude per species",
     "Each species' rest energy fixes one amplitude of its store; none is predicted; so each census row brings its own "
     "amplitude.", "JUST IS candidate (anchors)", "C10", None, "G37")
prop("Geometry", "K_I's Form",
     "The circle with its quadratic action and finite-energy mean-zero data (IP1, IP2, IP4).",
     "JUST IS candidate (selected; UNTRACED; no selector for K_I)", "C2", "R102", "Y07")
prop("Geometry", "the circle's spectrum",
     "lambda = n^2 at every phase, 2n still points, omega_n = n nu_I.", "DERIVED (space-inertia C2)", "C2", None, "Y09")
prop("Geometry", "every positive energy at every degree",
     "For every kappa, nu > 0, n >= 1, e > 0 there is a standing wave of energy e.",
     "DERIVED (inertia_positive_range)", "C2, C9", None, "Y13")
prop("Geometry", "the constants not fixed",
     "a_I, v_I, kappa_I are not fixed by any observation on file; the census fixes no combination of them.",
     "DERIVED (rank zero: nuisance_amplitude_rank, four columns; c3 for every number); the values NOT YET UNDERSTOOD",
     "C10", "R513", "Y14")
prop("Geometry", "the clock is the body's",
     "No Form holds a clock; each store keeps the clock of the whole that carries it, or another; a clock belongs to "
     "a body, not to an event.", "DERIVED (central insight 11)", "C5 (iv)", None, "Y15")
prop("Geometry", "an exact reversal at equal energy",
     "Every reversal on the seven Forms keeps every store's energy.", "DERIVED (stores_even, rest_even)", "C7",
     "R514", "Y38")
prop("Geometry", "'+' claims no product",
     "The seven internal spaces are listed with '+', claiming no product, no shared metric, no coupling: each "
     "space's census test reads that space's readings only.", "JUST IS (approved compact line)", "C3", None, "Y02")


def main():
    with open(os.path.join(ART, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"doc": DOC, "written": WRITTEN, "rows": P}, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    with open(os.path.join(ART, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"doc": DOC, "written": WRITTEN, "rows": O}, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    by = {}
    for r in O:
        by[r["object"]] = by.get(r["object"], 0) + 1
    print("OPEN_PROOFS rows:", len(P), "with a register id:", sum(1 for r in P if r["register_id"]))
    print("OBJECT_PROPERTIES rows:", len(O), by)


if __name__ == "__main__":
    main()
