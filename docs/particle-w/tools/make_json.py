# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for particle-w, from the rows below (each
# read off the page particle-w.html and its SPEC; nothing derived). BUILD-particle-w, 6 December 2026, in the form of
# TR\docs\particle-electron\tools\make_json.py (the field names kept for the wave pass's merge).
# Run: python -I -B -X utf8 make_json.py
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "particle-w"
WRITTEN = ("Sunday 6 December 2026, 14:38 PST (by date), by BUILD-particle-w (build wave 7), from the page "
           "particle-w.html and its SPEC; nothing derived, no proof written (the author's hold on proofs until every "
           "wave is built)")

G3 = "Geometry; Granularity; Collapse"
CEN = "observations: census edition 5, CEN-0004, CEN-0005"


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("PW01", "3.1, C0; card c1",
       "w_instance: the substitution W = the W's observed preparations in each sign (census rows CEN-0004 and "
       "CEN-0005 as constraints; the hypothesis of one unseen daughter IMPORT) into build_particle, exporting the "
       "W's Forms, readings, verdicts, the constants' state, the reversal reading and the separating options; steps: "
       "electric_return and lattice_iff at q = +1 and -1, spin_projection at j = 1, unrouted_no_reading for the four "
       "unrouted cells, the band test, D-6 and 3.7 on the options, constants_procedure, the reversal for the pair.",
       "w_instance", "to come",
       "C0 and the export of every point (the W's row, cited by particle-z, particle-higgs, unify-weak)",
       "build_particle with its gaps closed; the sign-resolved candidate data and responses (step 2); the author's "
       "yes by name (a worked example).", G3 + "; " + CEN,
       "DERIVABLE (a substitution into a general statement)",
       "SPECIFIC: an instance; its general form is build_particle (R441), on file as a checked draft", None),
    op("PW02", "WZ-3; card c2",
       "wz_rest_energies: D_W, D_Z and D_W/D_Z as functions of the Forms' constants, from the stores the W and the Z "
       "occupy, each space's Form, the Granularity of each store (IN1) and the strengths (CC3); or the exact "
       "statement that is not yet understood (NYC-6).", "wz_rest_energies", "to come (a stub; every step a GAP)",
       "WZ-3; w1 (held here for the W and the Z; particle-z, pattern-inertia, space-inertia, unify-weak cite it)",
       "the Forms on the spaces the two occupy (select_form); IN1; the strengths CC3, NOT YET SHOWN; a construction "
       "of each whole's stores.", "Granularity (the stores' floors); Geometry (the Forms); observations: CEN-0004 "
       "and the Z's row as constraints", "DERIVABLE (from the Forms, IN1 and CC3) or OBSERVATION decides (NYC-6's "
       "Test 2)", "SPECIFIC: two named wholes; the general form owed is the rest energy of every whole from its "
       "stores (build_particle's export; pattern-inertia's allocation)", None),
    op("PW03", "3.1, 3.4, 3.5, 3.6; a1",
       "a1: the listing read on the PDF itself (its text layer shifts the decay-mode table): the 28 rest-energy and "
       "15 width measurements, every mode with its printed uncertainty and confidence level, the lepton ratios, the "
       "coupling section (IMPORT), whether any sign-resolved width or W- mode is printed; and the sign-resolved "
       "candidate data and responses at the primary experiments.", None,
       "owed (data and sources, not a derivation)", "3.1's instance (card c1's step 2); 3.5's rare lines; 3.6's "
       "sign-resolved width", "the reading itself (a data task).", "observations: the PDG 2026 W listing; UA1, UA2, "
       "ATLAS, CMS, LHCb, D0, CDF, LEP-2", "OBSERVATION decides", "yes", None),
    op("PW04", "3.1, 7.1", "build_particle: the one general construction of which every particle document is an "
       "instance (build-particle-overview c1); its export carries the whole's readings on M3 + M1.",
       "BuildParticleOverview.build_particle", "to come (drafted with GAPs, checked)", "C0",
       "the bindings december; the joint GAP; the inventory GAP; the correction round.", G3,
       "DERIVABLE", "yes", "R441"),
    op("PW05", "3.1, 7.1", "december: the bindings of the construction's fixed inputs as Lean data.", "december",
       "owed (a statement to freeze)", "C0", "the freeze, after the hold.", "Geometry (the Forms' selectors)",
       "DERIVABLE", "yes", "R695"),
    op("PW06", "3.1, 7.1 step 4", "X-g: one common preparation of the observed whole read on every space "
       "(build_particle's joint gap), for the W as for every whole.", None, "owed derivation (held by "
       "particle-standing-waves 3.3)", "C0, C1: the seven readings belong to one prepared W",
       "the history set of a whole and its restriction to each space.", "Collapse (the history set); Geometry "
       "(the restriction to each space)", "OBSERVATION decides (as the register holds it)", "yes", "R436"),
    op("PW07", "3.1, 3.3, 3.4", "select_form(a) on the five spaces where no Form is selected; on the electric and "
       "colour spaces sufficient, not unique.", None, "owed derivation (build-particle-overview c2)",
       "C0; w1; w2", "a selector derivation for each space (a constraint-based choice).", "Geometry; observations as "
       "constraints", "DERIVABLE (constraint-based) / OBSERVATION decides", "yes", "R102"),
    op("PW08", "3.1", "The admission G_a on the colour, flavour, inertia, gravitational-coupling and charge-coupling "
       "spaces.", None, "owed derivation (object-granularity c6)", "C0, C1", "the turn each prepared packet makes "
       "on each space and the trip domain.", "Granularity; Geometry", "DERIVABLE", "yes", "R045"),
    op("PW09", "3.2, 3.3", "TRIP-PHASE and C-LIFT from the Geometry: one trip of a wave round its internal turn "
       "multiplies it by its return and by exp(i action / hbar).", None, "owed derivation", "C2, C3",
       "the derivation from the Geometry's trip.", "Geometry; Granularity", "DERIVABLE (C-LIFT labelled AXIOM today)",
       "yes", "R426"),
    op("PW10", "3.2", "The electric Form's premises P1 to P6, and q = kappa_Q J_Q (P5).", None, "UNTRACED",
       "C2", "a derivation or a selection of the electric Form.", "Geometry; Granularity (the least return)",
       "DERIVABLE candidate", "yes", "R102"),
    op("PW11", "3.3", "The spin Form's premises A1 to A3 and M1 (the round three-sphere and the lift of a turn).",
       None, "UNTRACED", "C3", "a derivation of the spin Form.", "Geometry; Granularity (the closing on the spin "
       "Form)", "DERIVABLE candidate", "yes", None),
    op("PW12", "3.3; w2", "Which spin sector carries the W's J = 1: k = 0 (r = 1) or |k| = 2 (r = 0) on the spin "
       "space, or whether J lies on M3,1.", None, "not yet understood", "C3; WZ-7",
       "a construction of the W's spin store, or a reading that distinguishes the sectors.", "Geometry (the spin "
       "Form); Granularity (the admitted sectors); observations", "OBSERVATION decides / DERIVABLE",
       "yes (the question is the same for every whole spin reading)", None),
    op("PW13", "3.3; E3", "A reading of the W's J free of the V-A polarisation premise.", None, "none named on file",
       "C3 (the label of J)", "an observation whose reading of J does not take the polarisation as an input.",
       "observations", "OBSERVATION decides", "yes", None),
    op("PW14", "3.4", "I-store: the listed rest energy read as one store.", None, "UNTRACED", "C4",
       "a derivation of which stores a whole holds.", "Granularity (the floor of each store); Collapse (which modes "
       "a whole holds)", "DERIVABLE candidate", "yes", None),
    op("PW15", "3.4", "A3-M: the momentum of a moving energy, P = H V / C^2, under SA-5's readings of the whole on "
       "M3,1.", None, "owed derivation (UNTRACED)", "C4 (SA-5 and the speed below C)", "a derivation from the "
       "Collapse and Granularity.", "Collapse; Granularity", "DERIVABLE", "yes", "R022"),
    op("PW16", "3.4", "D-1 survival_product: for every real sequence of shares p_k and every S with S_0 = 1 and "
       "S_k - S_(k+1) = p_k S_k, S_n = prod_(k<n)(1 - p_k), and S_n = 1 for every n iff every p_k = 0.",
       "CollapseDecay.survival_product", "proved in scratch (collapse-decay's checked draft; not frozen)", "C4",
       "the freeze and placement after the hold.", "Collapse", "DERIVABLE", "yes", "R255"),
    op("PW17", "3.4", "D-5: the survival the observer at infinite distance reads of a moving parent, S_A(t) = "
       "S(integral of f/gamma dt').", None, "to come (collapse-decay's a2)", "C4", "the derivation.",
       "Collapse; Geometry (the clock rate)", "DERIVABLE", "yes", None),
    op("PW18", "3.4", "rate_anchor: with one share p at every collapse and a Poisson number of collapses of mean r u, "
       "survival e^(-(rp)u), the mean (rp)^-1, and (r s)(p/s) = r p for every s > 0: a lifetime fixes r p only.",
       "CollapseDecay.rate_anchor", "proved in scratch (collapse-decay's checked draft)", "C4; WZ-2",
       "the freeze after the hold; the two premises (one share, a Poisson number) UNTRACED.", "Collapse",
       "DERIVABLE", "SPECIFIC: the Poisson instance of poisson_epochs and survival_product", "R691"),
    op("PW19", "3.4; w6", "RATE: the opportunity rate of the Collapse on each internal space, and with it the W's "
       "r p (NOT FIXED: no survival of the W is read).", None, "owed derivation (not on file)", "C4; w6",
       "a derivation from the Collapse and Granularity, or an observation that reads p apart from r.",
       "Collapse; Granularity", "DERIVABLE / OBSERVATION decides", "yes", "R083"),
    op("PW20", "3.5", "D-6 decay_totals_of_conservation: for every grouping of a parent's modes into daughters, "
       "every reading A3 keeps and every outcome the roll allows from the parent's own wave, the daughters' totals "
       "add to the parent's.", "CollapseDecay.decay_totals_of_conservation", "proved in scratch (checked: AGREE "
       "AFTER CORRECTION C1, applied)", "C5", "the freeze after the hold; ROLLS-OCCUR's formal reading and "
       "DAUGHTER-PARTITION (UNTRACED).", "Collapse", "DERIVABLE", "yes", "R132"),
    op("PW21", "3.5", "energy_closed (collapse-decay 3.7): a passing option whose daughters' summed reading of a kept "
       "total exceeds the parent's total is unoccupied; with the amount of energy on the closed account, a channel "
       "whose daughters' rest energies add to more than the parent's is closed.", "CollapseDecay.energy_closed",
       "proved in scratch (checked: AGREE AFTER CORRECTION C1, C8, applied)", "C5", "the freeze after the hold.",
       "Collapse; Geometry (the rest invariant, attr-amount-of-energy C1 (ii))", "DERIVABLE", "yes", None),
    op("PW22", "3.5", "D-8 channel_shares: each channel's eventual share is the sum over collapses of S_n q_(f,n); "
       "the ratio q_f/p is constant iff q_f = theta_f p.", "CollapseDecay.channel_shares",
       "proved in scratch (collapse-decay's checked draft)", "C5", "the freeze after the hold.", "Collapse",
       "DERIVABLE", "yes", "R255"),
    op("PW23", "3.5", "ROLLS-OCCUR at the wave that collapses, read formally.", None, "owed derivation (formal "
       "reading UNTRACED)", "C5", "the formal reading of registry 2.1.", "Collapse",
       "JUST IS candidate (registry 2.1)", "yes", "R692"),
    op("PW24", "3.5", "DAUGHTER-PARTITION and DAUGHTER-READ: each outgoing mode belongs to one daughter, and a "
       "daughter's reading is the sum over its modes.", None, "owed derivation (UNTRACED)", "C5",
       "a derivation of the Collapse's grouping of its outcome.", "Collapse", "DERIVABLE or JUST IS candidate",
       "yes", "R661"),
    op("PW25", "3.5; w5", "What gives each of the W's channels its share (D-8's q_f), and the hand in its decays "
       "(ODD-SHARE).", None, "owed derivation, SET ASIDE (the weak mechanism)", "C5; WZ-8",
       "the decay map on the participating spaces; the weak mechanism, set aside on the author's word.",
       "Collapse; Granularity", "DERIVABLE (set aside)", "yes", "R693"),
    op("PW26", "3.6", "AS-P03 to AS-P09: the reversal on each of the seven spaces.", None, "UNTRACED", "C6",
       "derivations on each space.", "Geometry", "DERIVABLE", "yes", None),
    op("PW27", "3.6", "AS-P11: the observed W- is the C-image of the W+.", None, "UNTRACED", "C6",
       "a reading of the W-'s own readings, or a derivation.", "Geometry; observations",
       "OBSERVATION decides", "yes", None),
    op("PW28", "3.6; w7", "Which reversal reading is physical (the principles' central result 9), for the pair.",
       None, "not yet understood (held by attr-antiparticle)", "C6", "an observation that decides between the "
       "readings.", "Geometry", "OBSERVATION decides", "yes", "R460"),
    op("PW29", "3.6; w6", "Whether the two signs' survival is equal.", None, "owed derivation", "C6; E4",
       "the decay maps on the participating spaces; a sign-resolved width or lifetime.", "Collapse; observations",
       "DERIVABLE / OBSERVATION decides", "yes", None),
    op("PW30", "3.7", "X-1 emission_outcome_admitted: an emitted whole passes iff it makes whole turns on every "
       "space where it has a wave.", "emission_outcome_admitted", "to come (force-carrying-excitation)",
       "C7 (reading (ii))", "the freeze at its holder after the hold.", "Granularity; Collapse", "DERIVABLE",
       "yes", "R030"),
    op("PW31", "3.7", "X-2 holders_inventory_across_collapses: on HOLD, every kept quantity balanced across the "
       "holders at each collapse.", "holders_inventory_across_collapses", "to come (force-carrying-excitation)",
       "C7", "HOLD (a HYPOTHESIS); the derivation.", "Collapse", "DERIVABLE (on HOLD)", "yes", "R108"),
    op("PW32", "3.7; w3", "Whether the weak overlaps, or the Collapse on separate internal spaces, emit any whole, "
       "and whether a W is one.", None, "owed derivation, SET ASIDE (force-carrying-excitation n4)", "C7; WZ-5",
       "the weak mechanism, set aside on the author's word.", "Collapse; Granularity; Geometry (the overlap)",
       "DERIVABLE (set aside)", "yes", "R694"),
    op("PW33", "w8", "The relation of the W's rest energy to the strength of slow decays (the comparison theory's "
       "Fermi constant).", None, "not yet understood (nothing on file carries one)", "E2",
       "a statement on file of any such relation; a lifetime fixes r p, not a coupling.",
       "Collapse; Granularity", "OBSERVATION decides / DERIVABLE", "yes", None),
    op("PW34", "w4", "The production map from a collision's content to a W and its daughters: the totals and the "
       "odds (its inner workings out of scope).", None, "owed (totals and odds only)", "3.1; 3.5",
       "the W opportunity, the daughter support and the complete map for each sign.", "Collapse",
       "DERIVABLE (the totals and odds); the workings JUST IS (registry 2.1)", "yes", None),
    op("PW35", "3.2; H-2", "The census's next edition reads the W-'s charge through its own daughters, or states "
       "that the listing lists no mode of the W-.", None, "owed (a census task)", "C2 (the W-'s label)",
       "the census's next edition.", CEN, "OBSERVATION decides", "yes", None),
    op("PW36", "3.3; H-4", "The census's J premise for the W: the conservation of J labelled as a law in an "
       "observation's model, and the exclusion of spins 0 and 2 labelled as the census's own step (UNTRACED).",
       None, "owed (a census task)", "C3 (the label of J)", "the census's next edition.", CEN, "IMPORT", "yes",
       None),
    op("PW37", "3.1", "pattern-colour's card C1, unrouted_no_reading_of_empty and unrouted_no_reading.",
       "unrouted_no_reading", "proved in scratch (held by pattern-colour)", "C1",
       "the freeze when the hold is lifted.", "Granularity (no reading is no verdict)", "DERIVABLE",
       "yes (unrouted_no_reading_of_empty); unrouted_no_reading is its instance at four spaces", None),
    op("PW38", "3.8", "constants_procedure and existing_readings_carry_iff: freeze, kernel replay and review.",
       "constants_procedure; existing_readings_carry_iff", "proved in scratch", "C8",
       "the freeze after the hold.", "Geometry (the Forms' constants); Granularity", "DERIVABLE", "yes", None),
    op("PW39", "7.1", "R-PROBE: how an outside probe registers an internal mode of a tagged whole.", None,
       "owed derivation", "C0 (what a reading of the W registers)", "the laboratory-to-mode registration.",
       "Collapse; Granularity", "DERIVABLE / OBSERVATION decides", "yes", "R710"),
    op("PW40", "card c1", "One physics derivation, short and not load bearing, beside card c1 if it is in the "
       "minimum set.", None, "owed", "C0", "the minimum-chain audit's verdict on c1.", G3, "DERIVABLE", "yes",
       None),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    pr("Collapse", "workings-out-of-scope", "The Collapse occurs; how it works, including how a collision's content "
       "passes into a W and its daughters and which outcome occurs, is out of scope; the totals kept and the odds "
       "are not.", "JUST IS (registry 2.1)", "3.5; 7.3 d1; w4", None, "C01"),
    pr("Collapse", "keeps-every-conserved-total", "Every total A3 keeps is the same before and after every "
       "collapse, on every branch; electric charge is kept (A3 item 5), so the W+'s +1 is read from its daughters "
       "through it.", "DERIVED (collapse_keeps_of_conservation, reviewed, not public)", "3.2, 3.5", None, "C02"),
    pr("Collapse", "rolls-occur-at-the-parent", "A roll occurs at the parent's own wave: every outcome the roll "
       "allows from that wave is one its collapse can have.", "JUST IS candidate (registry 2.1); formal reading "
       "UNTRACED", "3.5", "R692", "C03"),
    pr("Collapse", "daughters-sum-to-parent", "In every outcome the roll allows from the parent's own wave, each "
       "kept total is the sum over the daughters.", "DERIVED in scratch (decay_totals_of_conservation, checked)",
       "3.5", "R132", "C24"),
    pr("Collapse", "groups-outcome-into-daughters", "Each outgoing mode belongs to one daughter, and a daughter's "
       "reading is the sum over its modes (DAUGHTER-PARTITION, DAUGHTER-READ).", "NOT YET UNDERSTOOD (UNTRACED)",
       "3.5", "R661", "C54"),
    pr("Collapse", "channel-closed-by-rest-energies", "A passing option whose daughters' summed reading of a kept "
       "total exceeds the parent's is unoccupied; with the amount of energy, a channel whose daughters' rest "
       "energies add to more than the parent's is closed.", "DERIVED in scratch (energy_closed, checked)", "3.5",
       None, "C32"),
    pr("Collapse", "each-space-separately", "It acts no finer than an internal space; a decay is the Collapse "
       "acting on each internal space on its own, not a force.", "JUST IS (registry 2.2)", "3.5, 3.7", None,
       "C08"),
    pr("Collapse", "draws-among-granularity-options", "It draws only among the options Granularity passes; the "
       "split share comes from the settled odds (ODDS-1).", "JUST IS (registry 2.2); the odds DERIVED on UNTRACED "
       "premises", "3.5", None, "C10"),
    pr("Collapse", "every-change-at-once", "What acts just after a change is fixed by the arrangement at that "
       "moment; a delayed law breaks the amount of energy wherever its condition holds.", "DERIVED on H1 "
       "(at_once_from_energy, delayed_law_breaks_energy, reviewed, public)", "3.7", None, "C06"),
    pr("Collapse", "survival-on-own-clock", "Survival after n collapses is the product of (1 - p_k); a lifetime "
       "fixes the product r p only.", "DERIVED in scratch (survival_product; rate_anchor, the Poisson instance)",
       "3.4", "R255", "C32"),
    pr("Collapse", "opportunity-rate-per-space", "The opportunity rate of the Collapse on each internal space; the "
       "W's r p.", "NOT YET UNDERSTOOD (no survival of the W is read)", "3.4 (w6)", "R083", "C60"),
    pr("Collapse", "channel-shares", "What gives each channel its share, q_f of D-8, and the hand in a decay.",
       "NOT YET UNDERSTOOD; the hand set aside (ODD-SHARE)", "3.5 (w5)", "R693", "C55"),
    pr("Collapse", "equal-survival-of-the-signs", "Whether a whole and its reversal survive equally.",
       "NOT YET UNDERSTOOD", "3.6 (w6)", None, "C32"),
    pr("Collapse", "emits-a-whole", "Whether the Collapse on separate spaces, or a weak overlap, emits any whole.",
       "NOT YET UNDERSTOOD; set aside with the weak mechanism", "3.7 (w3)", "R694", "C22"),
    pr("Collapse", "what-a-registration-reads", "What an outside registration reads of an internal mode of a "
       "tagged whole (R-PROBE).", "NOT YET UNDERSTOOD", "7.1", "R710", "C29"),
    pr("Collapse", "rest-energy-allocation", "Which modes a whole holds and how its rest energy is allocated among "
       "its stores.", "NOT YET UNDERSTOOD", "3.4 (w1)", None, "C30"),
    pr("Granularity", "the-axiom", "The standing-wave axiom: a wave exists on a space exactly when one trip's "
       "action is a whole number of steps.", "JUST IS as it stands (AXIOM)", "3.2, 3.3", None, "G02"),
    pr("Granularity", "whole-turns", "A wave exists exactly when the whole-turn test passes; the W's +1, -1 and "
       "j = 1 pass.", "DERIVED on the standing-wave axiom (wave_exists_iff_wholeTurn, public; lattice_iff, "
       "electric_return, spin_projection)", "3.2, 3.3", None, "G01"),
    pr("Granularity", "unit-s-equals-hbar", "One unit s = hbar on every internal space.", "JUST IS / OBSERVED "
       "(registry 3.1; AN-1)", "3.2", None, "G03"),
    pr("Granularity", "the-floor", "Every finite-energy electric state has E_Q >= omega_1 |J_Q|; each sign of the W "
       "holds at least the least electric energy of one step; a nonzero spin reading has positive spin energy.",
       "DERIVED per space (electric_energy_bound, public; space-spin 3.4)", "3.2, 3.3", None, "G08"),
    pr("Granularity", "admission-on-five-spaces", "The admission on the colour, flavour, inertia, "
       "gravitational-coupling and charge-coupling spaces.", "NOT YET UNDERSTOOD (MISSING)", "3.1", "R045",
       "G11"),
    pr("Granularity", "admitted-wholes-and-rest-energies", "Which whole waves are admitted, and at which rest "
       "energy: D_W, D_Z and their ratio from the Granularity of the stores they occupy (NYC-6).",
       "NOT YET UNDERSTOOD", "3.4 (w1), WZ-3", None, "G34"),
    pr("Granularity", "which-spin-sector", "Which admitted sector of the spin space carries a whole J = 1 (k = 0 or "
       "|k| = 2).", "NOT YET UNDERSTOOD", "3.3 (w2)", None, "G34"),
    pr("Granularity", "emission-as-a-whole", "An emitted whole passes exactly when it makes whole turns on every "
       "space where it has a wave (X-1).", "DERIVABLE (to come at force-carrying-excitation)", "3.7", "R030",
       "G01"),
    pr("Geometry", "seven-spaces", "M3,1 and seven internal spaces, one per attribute; the '+' of the Geometry's "
       "line claims no product; the angle between two spaces is not yet defined.", "JUST IS (registry 1.0 to 1.7)",
       "3.1", None, "Y02"),
    pr("Geometry", "separate-free-actions", "On separate free actions no pattern's rest energy depends on another "
       "pattern's variable (GEO-X-9).", "DERIVED as mathematics (zero_mixed_derivative, public); GEO-X-9 as "
       "labelled at object-geometry 3.5", "3.4, WZ-4", None, "Y21"),
    pr("Geometry", "room-on-the-charge-space", "Both signs +1 and -1 have room on the electric space at equal "
       "energy; the reflection reverses J_Q at equal E_Q.", "DERIVED (space-charge 3.5, 3.6)", "3.2", None, "Y42"),
    pr("Geometry", "exact-reversal", "AS-E02's product on the seven Forms squares to one, reverses Q and keeps "
       "every store's energy.", "DERIVED on AS-P03 to AS-P09 (UNTRACED)", "3.6", None, "Y38"),
    pr("Geometry", "which-decoder-is-the-antiparticle", "Which reversal reading is physical; that the observed W- "
       "is the image of the W+ (AS-P11).", "NOT YET UNDERSTOOD", "3.6 (w7)", "R460", "Y40"),
    pr("Geometry", "forms-on-five-spaces", "The Forms on the spaces where none is selected.", "NOT YET UNDERSTOOD "
       "from the three objects", "3.1, 3.3, 3.4", "R102", "Y07"),
    pr("Geometry", "constants-of-each-form", "The W's rows fix no constant of any Form.", "DERIVED "
       "(constants_procedure, proved in scratch)", "3.8", None, "Y14"),
    pr("Geometry", "a-whole's-stores", "The ownership map of a whole's stores, each entered once.",
       "NOT YET UNDERSTOOD", "3.4 (w1)", None, "Y49"),
    pr("Geometry", "readings-on-m31", "The whole's readings on M3,1: H^2 - C^2 |P|^2 = E0^2, and a speed below C "
       "for E0 > 0.", "FOLLOWS (SA-5 on A3 with A3-M UNTRACED)", "3.4", "R022", "Y44"),
    pr("Geometry", "the-fall", "A carrier of energy let go on a platform accelerates at -C^2 grad ln f, its amount "
       "of energy not entering.", "DERIVED (Document 6, 3.5 (ii))", "WZ-9", None, "Y25"),
    pr("Geometry", "the-trip-multiplier", "One trip of a wave round its internal turn multiplies it by its return "
       "and by exp(i action / hbar) (TRIP-PHASE).", "NOT YET UNDERSTOOD (UNTRACED)", "3.2", "R426", "Y01"),
    pr("Geometry", "the-daughters-geometry", "The daughters' Geometry and where the separating options sit on "
       "M3,1.", "NOT YET UNDERSTOOD", "3.5", None, "Y51"),
]


def main():
    with open(os.path.join(ART, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"doc": DOC, "written": WRITTEN,
                   "how_to_read": ("One row per Lean statement or owed item the page waits on. 'ref' is the page's "
                                   "point. 'register_id' is the row of plan/OPEN_PROOFS_REGISTER.json where the same "
                                   "statement already stands (null where none was found). States: to come / frozen / "
                                   "proved in scratch / owed derivation / not yet understood / UNTRACED. Kinds: "
                                   "DERIVABLE / JUST IS candidate / OBSERVATION decides / IMPORT."),
                   "rows": OPEN}, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(ART, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"doc": DOC, "written": WRITTEN + "; what the page needs of each object, at the strength on "
                   "file. The Collapse's workings are out of scope: its rows record what is needed of it. 'ledger' "
                   "names the row of library/LEDGER_<OBJECT>.md where the same property stands.",
                   "rows": PROPS}, fh, ensure_ascii=False, indent=1)
    print("open proofs:", len(OPEN), "with a register id:", sum(1 for r in OPEN if r["register_id"]))
    print("object properties:", len(PROPS), dict(Counter(p["object"] for p in PROPS)))


if __name__ == "__main__":
    main()
