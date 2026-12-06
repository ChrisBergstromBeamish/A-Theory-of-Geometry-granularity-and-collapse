# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for particle-tau, from the rows below
# (each read off the page particle-tau.html and its SPEC; nothing derived). BUILD-particle-tau, 6 December 2026,
# in the form of particle-electron's make_json.py (the same fields, for the merge).
# Run: python -I -B -X utf8 make_json.py
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "particle-tau"
WRITTEN = ("Sunday 6 December 2026, 14:35 PST (by date), by BUILD-particle-tau (build wave 7), from the page "
           "particle-tau.html and its SPEC; nothing derived, no proof written (the author's hold on proofs until "
           "every wave is built)")

G3 = "Geometry; Granularity; Collapse"


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("PTA01", "3.1, C0; card c1",
       "tau_instance: the substitution W = the tau's observed preparations (census rows CEN-0013, CEN-0014 as "
       "constraints) into build_particle, exporting for each internal space its Form, the reading, the admission "
       "verdict, each constant's state and the reversal readings; steps: electric_return and lattice_iff at q = -1, "
       "spin_projection at j = 1/2, pattern-inertia's band test, the four NO-READING certificates, "
       "constants_procedure, the reversal readings; lambda_tau NOT FIXED (rate_anchor called only once a "
       "single-sign mean is on file).",
       "tau_instance", "to come",
       "C0 and the export of every point (the tau's row; its channels as the nu_tau tag's production rows)",
       "build_particle with its gaps closed (bindings december, the joint gap X-g, the anchors' rows); the "
       "author's yes by name (a worked example).",
       G3 + "; observations: census edition 5, CEN-0013, CEN-0014",
       "DERIVABLE (a substitution into a general statement)",
       "SPECIFIC: an instance; its general form is build_particle (R441), on file as a checked draft", None),
    op("PTA02", "3.1, 7.1", "build_particle: the one general construction of which every particle document is an "
       "instance (build-particle-overview c1).", "BuildParticleOverview.build_particle",
       "to come (drafted with GAPs, checked)", "C0", "the bindings december; the joint GAP; the inventory GAP.",
       G3 + "; every row of the edition", "DERIVABLE", "yes", "R441"),
    op("PTA03", "3.1, 7.1 step 4", "X-g: one common preparation of the observed whole read on every space "
       "(build_particle's joint gap), for the tau as for every whole.", None, "owed derivation (held by "
       "particle-standing-waves)", "C0, C1: the seven readings belong to one prepared tau",
       "the history set of a whole and its restriction to each space.", "Collapse (the history set); Geometry "
       "(the restriction to each space)", "OBSERVATION decides (as the register holds it)", "yes", "R436"),
    op("PTA04", "3.1, 3.5", "select_form(a) on the five spaces where no Form is selected; on the electric and "
       "colour spaces sufficient, not unique.", None, "owed derivation (build-particle-overview c2)",
       "C0, C5", "a selector derivation for each space.", "Geometry; observations as constraints",
       "DERIVABLE (constraint-based) / OBSERVATION decides", "yes", "R102"),
    op("PTA05", "3.5", "The admission G_a on the colour, flavour, inertia, gravitational-coupling and "
       "charge-coupling spaces.", None, "owed derivation (object-granularity c6)", "C0, C5",
       "the turn each prepared packet makes on each space and the trip domain.", "Granularity; Geometry",
       "DERIVABLE", "yes", "R045"),
    op("PTA06", "3.3", "EX-P05 and EX-P07: the wave of N identical patterns on N copies of one pattern's arguments; "
       "a nonzero admissible direction-free isolated pair for every kind.", None,
       "owed derivation (attr-exclusion)", "C3: two taus exclude each other",
       "a construction of the joint wave of several patterns and the admission of a direction-free pair.",
       "Geometry; Granularity (the admission of joint waves of copies)", "DERIVABLE", "yes", "R431"),
    op("PTA07", "3.3", "EX-P06: all pairs of a kind, pairs made by different sources included, lie in one exchange "
       "sector.", None, "owed derivation (attr-exclusion)", "C3", "a derivation that one character holds for "
       "every pair of a kind.", "Geometry; Collapse (pairs made by different sources)", "DERIVABLE", "yes",
       "R556"),
    op("PTA08", "3.6", "P8: the source-dependent spin response of coefficient k on one doublet, for every "
       "arrangement of N sources, from a construction (k_tau its third instance).", None,
       "owed derivation (attr-magnetism)", "C6", "the response P8 from the Geometry.",
       "Geometry; Granularity (what turns a packet's axes)", "DERIVABLE", "yes", "R107"),
    op("PTA09", "3.6", "The substitution k - 1 = (g - 2)/2 on M3's case of a pure magnetic bend, so that the "
       "listing's interval for (g_tau - 2)/2 (AAD 25BB, -0.0024 to 0.0047 at 95 %) is a constraint on k_tau.",
       None, "owed derivation (particle-muon c2 names it; not shown)", "C6's instance",
       "the substitution, with every term the reduction removes named IMPORT.", "Geometry (M3)",
       "DERIVABLE", "yes", None),
    op("PTA10", "3.11; card c3", "survival_read_by_observer (D-5): for every path with f > 0 and |u| < C, "
       "S_A(t) = S(integral_0^t f/gamma dt'), each share taken at the place of its collapse; no premise that the "
       "own-clock survival is the same at every place.", "survival_read_by_observer",
       "to come (collapse-decay a2; Claude, general relativity); possibly a substitution",
       "C11: every listed tau mean life is its instance",
       "the derivation at its holder (moving_observer_reads, the integral as a definition, the event U* > u(t)).",
       "Geometry (the clock rate along the path); Collapse (the epochs on the own clock)",
       "DERIVABLE", "yes", "R690"),
    op("PTA11", "3.11", "The independent review of moving_observer_reads (lean-proofs, General/Motion.lean, "
       "gr-site-v2.26.0, line 592).", "moving_observer_reads", "proved, public; independent review owed",
       "C11: the clock rate f/gamma", "one independent review.", "Geometry (clocks and rulers)", "DERIVABLE",
       "yes", "R402"),
    op("PTA12", "3.8", "survival_product (D-1) and channel_shares (D-8): S_n = prod_{k<n}(1 - p_k), stable iff "
       "every share zero; each channel's eventual share and the age-independence criterion.",
       "CollapseDecay.survival_product, CollapseDecay.channel_shares",
       "proved in scratch (CHECK-DRAFT-COLLAPSE-DECAY: AGREE); not frozen", "C8",
       "the freeze and placement after the minimum-chain audit.", "Collapse (the shares at each collapse)",
       "DERIVABLE", "yes", None),
    op("PTA13", "3.8", "poisson_epochs and rate_anchor: with one share p and a Poisson number of collapses of mean "
       "r u, survival e^{-(rp)u}; the mean 1/(rp); (r s)(p/s) = r p for every s > 0.",
       "CollapseDecay.poisson_epochs, CollapseDecay.rate_anchor",
       "proved in scratch (rate_anchor an instance, AGREE AFTER CORRECTION C3)",
       "C8: an own-clock mean fixes only r p", "nothing for this page (instances of D-1); the premises one "
       "share at every collapse and a Poisson number are UNTRACED.", "Collapse (the epochs and the share)",
       "DERIVABLE (an instance)", "SPECIFIC: an instance of survival_product with poisson_clock", "R691"),
    op("PTA14", "3.9", "energy_closed: on A3 with ROLLS-OCCUR at the parent's own wave, every passing option whose "
       "daughters' summed reading of a conserved total exceeds the parent's total is unoccupied.",
       "CollapseDecay.energy_closed", "proved in scratch (AGREE AFTER CORRECTION C1, C8); not frozen",
       "C9: the hadronic options closed to the muon", "the freeze and placement after the minimum-chain audit.",
       "Collapse (A3, ROLLS-OCCUR, the totals)", "DERIVABLE", "yes", None),
    op("PTA15", "3.10; card c4", "decay_totals_of_conservation (D-6) with history_total_kept "
       "(geometry-baryon-constraints C1): the daughters' totals of every conserved reading add to the parent's on "
       "every outcome a roll allows; every finite history keeps every such total.",
       "CollapseDecay.decay_totals_of_conservation, GeneralBatch2.history_total_kept",
       "proved in scratch (checked); not frozen", "C10", "the freeze and placement (one file, beside each other).",
       "Collapse (A3 item 5, ROLLS-OCCUR, DAUGHTER-PARTITION)", "DERIVABLE", "yes", "R132"),
    op("PTA16", "3.9, 3.10", "DAUGHTER-PARTITION and DAUGHTER-READ: each outgoing mode belongs to one outgoing "
       "whole, and an option's reading is the sum over its daughters.", None, "UNTRACED",
       "C9, C10", "a derivation from the Collapse's outcome form.", "Collapse (the outcome grouped into wholes)",
       "DERIVABLE (or JUST IS candidate)", "yes", "R661"),
    op("PTA17", "3.9", "Each daughter's amount of energy, read in the parent's own units, is at least its rest "
       "energy (H^2 - C^2|P|^2 = E^2, so H >= E), on IP3.", None,
       "DERIVED on IP3 at space-inertia 3.6 (i); IP3's three parts labelled there",
       "C9: rest energies suffice for the energy test", "IP3's parts traced (A3-M, the store clocks).",
       "Geometry (the clocks of a moving store); Collapse and Granularity (momentum, MOMENTUM-1)",
       "DERIVABLE", "yes", "R757"),
    op("PTA18", "3.8; t7", "The epochs: the length of one collapse step on each space (TM-5, TM-12), so that r_tau "
       "and p_tau are read separately.", None, "owed derivation", "C8 (lambda_tau = r_tau p_tau)",
       "a derivation of the opportunity rate per space from the Collapse and Granularity.",
       "Collapse; Granularity (the least step)", "DERIVABLE (or OBSERVATION decides)", "yes", "R083"),
    op("PTA19", "3.8; t7", "Whether the share at each collapse is the same at every collapse (ALARM 2, X-14; the "
       "outcome's form).", None, "set aside by the author's word until N5 is defined (already with him)",
       "C8: the exponential as an instance", "the form of the Collapse's outcome.", "Collapse",
       "JUST IS candidate / DERIVABLE", "yes", "R072"),
    op("PTA20", "3.8, 3.12", "A single-sign own-clock mean life of the tau, read at its source (BELOUS 14's "
       "reduction or another), to fix lambda_tau in lib-anchors' row TAU.", None, "none on file",
       "C8, C13: lambda_tau", "an observation read at its source (owed item a2).", "observations",
       "OBSERVATION decides", "yes", None),
    op("PTA21", "3.11; t8", "Whether the share at each collapse changes with the tau's speed or its setting "
       "(collapse-decay 3.5: the share follows the physical volume on the separating options).", None,
       "not yet understood", "C11", "the place of each space's outcome on M3,1 (X-21) and the size for a named "
       "parent; readings at two momenta compared at equal own-clock age.",
       "Collapse (the odds' volume factor); Geometry (where the separating options sit on M3,1)",
       "DERIVABLE (direction) / OBSERVATION decides (size)", "yes", None),
    op("PTA22", "3.8; t9", "The size of each channel's share for the tau, and whether the shares change with age "
       "(D-8).", None, "not yet understood", "C8, C10", "the odds on the tau's separating options for a named "
       "parent (the tau's complete geometry); which channel a decay takes is the Collapse's workings, out of scope.",
       "Collapse (the odds); Granularity (the passing options); Geometry (the volumes)",
       "DERIVABLE (the odds) / OBSERVATION decides (age-resolved fractions)", "yes", None),
    op("PTA23", "3.2; t1", "Which modal spectrum with total -1 (+1) the tau's whole holds.", None,
       "not yet understood", "C2's instance", "how an outside probe registers an internal mode (R-PROBE).",
       "Collapse (what a registration reads); Geometry", "OBSERVATION decides", "yes (for every whole)", "R710"),
    op("PTA24", "3.4; t2", "How D_tau divides among the tau's stores, each entered once, and CAP's sign on the tau's "
       "tag.", None, "not yet understood", "C4", "the ownership map of a whole's stores; CAP and I-store from the "
       "Geometry.", "Geometry (the stores); Collapse (which modes a whole holds)",
       "DERIVABLE (or OBSERVATION decides)", "yes", "R442"),
    op("PTA25", "3.12; t6", "Which reversal reading is physical (result 9).", None, "not yet understood (held by "
       "attr-antiparticle)", "C12", "an observation that separates the readings.",
       "Geometry (the decoders on continued coordinates)", "OBSERVATION decides", "yes", "R460"),
    op("PTA26", "3.12; t6", "Whether tau+ and tau- survive alike.", None, "owed derivation",
       "C12 (and E5)", "the decay maps on the participating spaces (AS section 10); a mean of each sign at its "
       "source would test it.", "Collapse; Geometry", "DERIVABLE / OBSERVATION decides", "yes", None),
    op("PTA27", "3.12", "AS-P03 to AS-P09 (the reversal on each of the seven spaces), AS-P14 (the centre reading), "
       "and that the observed tau+ is the C-image of tau-.", None, "UNTRACED", "C12",
       "each premise from the Geometry of its space; an identification of the partner.", "Geometry",
       "DERIVABLE (the premises) / OBSERVATION decides (the identification)", "yes", "R790"),
    op("PTA28", "3.14; card c2", "charged_family: for every electric reading m and spin j, which Form data can "
       "differ among the admitted wholes with readings (m, j), and the rest energies they admit; fix on D_e, test "
       "on D_mu and D_tau.", "charged_family", "to come (held by pattern-flavour, its c3)", "C14; t4",
       "the flavour Form; the statement at its holder.", "Geometry; Granularity; observations D_e, D_mu, D_tau",
       "DERIVABLE (the form) / OBSERVATION fixes and tests", "yes", None),
    op("PTA29", "3.13, 7.10; A7", "What small is: which vibration is registered as the third anchor, or every "
       "length a ratio for now.", None, "the author's question, already asked", "C13: absolute lengths of the "
       "tau's Forms", "the author's word, or a registered vibration.", "Geometry (lengths); Granularity (a least "
       "step)", "OBSERVATION decides (a registered vibration)", "yes", "R668"),
    op("PTA30", "3.2, 3.3", "TRIP-PHASE and C-LIFT from the Geometry.", None, "owed derivation", "C2, C3: the "
       "admission", "a derivation from the Geometry of each space.", "Geometry; Granularity",
       "DERIVABLE (or JUST IS candidate: the axiom's own clause)", "yes", "R426"),
    op("PTA31", "3.5", "pattern-colour's card C1 (UNROUTED): for every space with no routed reading, every row's "
       "cell is NO-READING and never an alarm.", None, "to come (held by pattern-colour)", "C5",
       "the statement at its holder.", "observations (the listing's columns)", "DERIVABLE", "yes", "R745"),
    op("PTA32", "3.2", "The census's tau- charge cell reads -1 through S035.210 (Gamma112, one measurement, ALAM 96, "
       "5 events); any listed channel with read charged daughters gives the same reading on A3 (for example "
       "e- nubar_e nu_tau, (17.85 +- 0.04) %): a data item for the census's next edition.", None,
       "data item (SPEC H3)", "C2's instance", "the census's choice of channel.", "observations (census edition 5)",
       "OBSERVATION", "yes", "R746"),
    op("PTA33", "3.4, 3.8, 3.10", "a1: every tau line used here read again on the listing's PDF (the shifted "
       "document-name column in the rest-energy and mean-life tables; the decay-mode table; the violating-mode "
       "limits; S044CTT and S044CTN).", None, "owed (a data reading)", "C4, C8, C10 (the instances)",
       "a reading of the PDF, by a data reading of the census.", "observations", "OBSERVATION", "yes", None),
    op("PTA34", "3.3, 3.6, 3.8, 3.12", "a2: the sources at their sources, every printed digit with its "
       "uncertainty: BELOUS 14's reduction of flight lengths to the own clock, its momentum spectra and any mean "
       "for each sign; BELOUS 07's and AUBERT 09AK's sign-resolved rest energies; the threshold readings' "
       "cross-section models (ABLIKIM 14D, ANASHIN 23A, BAI 96); BRANDELIK 78, FELDMAN 78, KIRKBY 79; AAD 25BB's "
       "reduction.", None, "owed (a data reading)", "C3, C6, C8, C11, C12 (the instances)",
       "the sources read at their sources.", "observations", "OBSERVATION", "yes", None),
    op("PTA35", "3.14", "held_out_values uses the printed 1776.93 MeV, not the database's 1776.93246513409 MeV "
       "(+0.08491495391323055, -0.08758019173411406), and prints rounded roots and residual: recompute with every "
       "digit at the holder, or say which value the source fixes (full precision).", "held_out_values",
       "proved, public (arithmetic; relation IMPORT)", "none (C14 cites it; nothing rests on it)",
       "a recomputation at pattern-inertia Section 7.", "observations", "IMPORT (the relation)",
       "SPECIFIC: arithmetic on source numbers; held_out_roots is the general form", None),
    op("PTA36", "Section 5", "One physics derivation, short and not load bearing, beside card c1 if it is in the "
       "minimum set.", None, "owed", "C0", "card c1 itself.", "-", "DERIVABLE", "yes", None),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    pr("Collapse", "workings-out-of-scope", "The Collapse occurs; how it works, including which channel a decay "
       "takes and how hadron daughters are assembled, is out of scope.", "JUST IS (registry 2.1)",
       "3.8, 3.10", None, "C01"),
    pr("Collapse", "keeps-every-conserved-total", "Every total A3 declares conserved (the amount of energy, "
       "momentum, charge, baryon number) is the same before and after every collapse, on every branch.",
       "DERIVED (collapse_keeps_of_conservation, reviewed, not public; with ROLLS-OCCUR at the input)",
       "3.2, 3.9, 3.10", None, "C02"),
    pr("Collapse", "rolls-occur-at-the-parent", "A roll occurs at the parent's own wave.", "JUST IS candidate "
       "(registry 2.1)", "3.9, 3.10", None, "C03"),
    pr("Collapse", "groups-outcome-into-wholes", "An outcome is one complete whole or two or more complete wholes "
       "apart; each outgoing mode belongs to one outgoing whole (DAUGHTER-PARTITION).",
       "one_or_several DERIVED (GENERAL); DAUGHTER-PARTITION UNTRACED", "3.8 to 3.10", "R661", "C54"),
    pr("Collapse", "decay-totals-per-daughter", "The daughters' totals of every conserved reading add to the "
       "parent's on every outcome a roll allows; every finite history keeps every such total.",
       "DERIVED in scratch (decay_totals_of_conservation, history_total_kept, checked)", "3.10", "R132", "C53"),
    pr("Collapse", "options-in-excess-unoccupied", "A passing option whose daughters' summed amount of energy "
       "exceeds the parent's is unoccupied.", "DERIVED in scratch (energy_closed, checked)", "3.9", None, "C02"),
    pr("Collapse", "survival-product", "The share of parents still whole after n collapses is the product of one "
       "minus the split share at each; stable exactly when every share is zero.",
       "DERIVED in scratch (survival_product, checked)", "3.8", None, "C32"),
    pr("Collapse", "channel-shares", "Each channel's eventual share is the sum over collapses of the survival "
       "times its share; the shares are the same at every age exactly when each channel's fraction of the split "
       "share is the same at every collapse.", "DERIVED in scratch (channel_shares, checked)", "3.8", None,
       "C32"),
    pr("Collapse", "opportunity-rate-per-space", "The number of the Collapse's opportunities per unit of a parent's "
       "own time on each internal space; a lifetime fixes only the product r p.",
       "NOT YET UNDERSTOOD (TM-5, TM-12 NOT FIXED); rate_anchor DERIVED in scratch for the product",
       "3.8 (lambda_tau)", "R083", "C60"),
    pr("Collapse", "same-share-every-collapse", "Whether the split share is the same at every collapse (the form "
       "of the outcome).", "NOT YET UNDERSTOOD (ALARM 2, X-14, with the author)", "3.8", "R072", "C35"),
    pr("Collapse", "share-follows-physical-volume", "The share at each collapse follows the physical volume on "
       "the separating options, so it may differ in flight, at rest and with the curvature at the parent's place.",
       "DERIVED for the direction (split_share_curved, collapse-decay 3.5, checked); the size for a named parent "
       "NOT YET UNDERSTOOD", "3.11 (t8)", None, "C11"),
    pr("Collapse", "channel-odds-for-a-named-parent", "The odds of each of the tau's separating options.",
       "NOT YET UNDERSTOOD (the tau's complete geometry)", "3.8 (t9)", None, "C32"),
    pr("Collapse", "equal-survival-of-partners", "Whether a whole and its reversal survive alike.",
       "NOT YET UNDERSTOOD (the decay maps, AS section 10)", "3.12 (t6)", None, "C32"),
    pr("Collapse", "what-a-registration-reads", "What an outside registration reads of an internal mode of a "
       "tagged whole (R-PROBE).", "NOT YET UNDERSTOOD", "3.2 (t1)", "R710", "C29"),
    pr("Collapse", "rest-energy-allocation", "Which modes a whole holds and how its rest energy is allocated "
       "among its stores.", "NOT YET UNDERSTOOD", "3.4 (t2)", "R442", "C30"),
    pr("Collapse", "action-read-in-a-decay", "Which boost action on the doublet a decay's Collapse reads "
       "(ODD-SHARE).", "NOT YET UNDERSTOOD; set aside with the weak mechanism", "3.7", None, "C55"),
    pr("Collapse", "each-space-separately", "It acts no finer than an internal space; lifetime needs no internal "
       "space of its own.", "JUST IS (registry 2.2); the lifetime part DERIVED (a function of the history)",
       "3.8", None, "C08"),
    pr("Collapse", "census-reading-is-a-collapse", "Each census reading (a flight length, a threshold, an endpoint) "
       "is an observation, and an observation is a collapse.", "JUST IS candidate (the Collapse's row C63)",
       "3.4, 3.8, 3.11", None, "C63"),
    pr("Granularity", "whole-turns", "A wave exists on a space exactly when one trip's action is a whole number of "
       "steps s; the tau's -1, +1 and 1/2 pass.", "DERIVED on the standing-wave axiom "
       "(wave_exists_iff_wholeTurn, public)", "3.2, 3.3", None, "G01"),
    pr("Granularity", "unit-s-equals-hbar", "One unit s = hbar on every internal space.", "JUST IS / OBSERVED "
       "(registry 3.1; AN-1)", "3.2, 3.13", None, "G03"),
    pr("Granularity", "the-floor", "Every nonzero whole electric charge has least energy omega_1 s, one unit "
       "circle in the first mode.", "DERIVED (least_energy_whole_closed, public)", "3.2", None, "G08"),
    pr("Collapse", "draws-among-granularity-options", "The Collapse draws only among the options Granularity "
       "passes; the tau's separating options are among them.", "JUST IS (registry 2.2)", "3.8, 3.9", None, "C10"),
    pr("Granularity", "admission-on-five-spaces", "The admission on colour, flavour, inertia, gravitational "
       "coupling and charge coupling.", "NOT YET UNDERSTOOD", "3.5", "R045", "G11"),
    pr("Granularity", "joint-waves-of-copies", "The admission of the joint wave of several patterns of a kind, and "
       "of a direction-free pair.", "NOT YET UNDERSTOOD (EX-P05, EX-P07)", "3.3", "R431", "G18"),
    pr("Granularity", "which-wholes-at-which-rest-energy", "Which whole waves are admitted, and at which rest "
       "energy: what separates the electron, the muon and the tau, and why D_tau lies above the pion's and the "
       "kaon's.", "NOT YET UNDERSTOOD (card c2)", "3.14, 3.9", None, "G34"),
    pr("Granularity", "trip-phase", "One trip multiplies the wave by its return times e^(i action / s).",
       "UNTRACED (its derivation from the Geometry owed)", "3.2, 3.3", "R426", "G02"),
    pr("Geometry", "seven-spaces", "M3,1 and seven internal spaces, one per attribute; '+' claims no product, no "
       "shared metric, no coupling.", "JUST IS (registry 1.0 to 1.7)", "3.1", None, "Y02"),
    pr("Geometry", "forms-as-selected", "The electric and colour Forms sufficient, not unique; no Form selected on "
       "the other five.", "NOT YET UNDERSTOOD (for five spaces)", "3.1, 3.5", "R102", "Y07"),
    pr("Geometry", "the-clock-is-the-body's", "Every internal wave of the tau keeps the tau's clock.",
       "DERIVED (a definition; central insight 11)", "3.1, 3.11", None, "Y15"),
    pr("Geometry", "moving-clock-rate", "An observer in motion at a place of clock rate f has the clock rate "
       "f/gamma; the own time is its integral along the path.", "DERIVED from A3 (moving_observer_reads, public, "
       "review pending); D-5 to derive", "3.11", "R690", "Y15"),
    pr("Geometry", "daughter-amount-at-least-rest-energy", "H^2 - C^2|P|^2 = E^2 for a moving store, so each "
       "daughter's amount is at least its rest energy.", "DERIVED on IP3 (space-inertia 3.6 (i); three parts "
       "labelled there)", "3.9, 3.11", "R757", None),
    pr("Geometry", "where-separating-options-sit", "Where the separating options sit on M3,1 against the "
       "surviving ones.", "NOT YET UNDERSTOOD (X-21, I-5)", "3.11 (t8)", None, "Y63"),
    pr("Geometry", "a-whole's-stores", "The ownership map of a whole's stores, each entered once.",
       "NOT YET UNDERSTOOD", "3.4", "R442", "Y49"),
    pr("Geometry", "exact-reversal", "AS-E02's product on the seven Forms squares to one, reverses Q and keeps "
       "every store's energy.", "DERIVED on AS-P03 to AS-P09 (UNTRACED)", "3.12", "R790", "Y38"),
    pr("Geometry", "which-decoder-is-the-antiparticle", "Which of the six reversal readings is physical.",
       "NOT YET UNDERSTOOD", "3.12", "R460", "Y40"),
    pr("Geometry", "hadron-numbers-reading", "Which reading carries each hadron number (the classified B, I3, S "
       "of each hadron daughter).", "NOT YET UNDERSTOOD (the classifications IMPORT)", "3.10", None, "Y53"),
    pr("Geometry", "the-fall", "A carrier of energy let go on a platform accelerates at -C^2 grad ln f, its "
       "amount of energy not entering.", "DERIVED (Document 6, 3.5 (ii), (iv))", "E7", None, "Y25"),
    pr("Geometry", "constants-of-each-form", "The tau's row fixes no constant of any Form.", "DERIVED (free: "
       "pattern-charge 2.9, pattern-spin 2.10, pattern-inertia 2.10)", "3.13", None, "Y14"),
    pr("Geometry", "internal-wave-speed", "The internal wave runs at C.", "HINT (SPEED-C)", "3.4", None, "Y36"),
    pr("Granularity", "what-turns-the-axes", "What turns a moving packet's axes: the spin response P8, one "
       "coefficient per species (k_tau the third instance).", "NOT YET UNDERSTOOD", "3.6", "R107", "G36"),
]


def main():
    with open(os.path.join(ART, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"doc": DOC, "written": WRITTEN,
                   "how_to_read": ("One row per Lean statement or owed item the page waits on. 'ref' is the page's "
                                   "point. 'register_id' is the row of plan/OPEN_PROOFS_REGISTER.md where the same "
                                   "statement already stands (null where none was found). States: to come / frozen / "
                                   "proved in scratch / owed derivation / not yet understood / UNTRACED / data item. "
                                   "Kinds: DERIVABLE / JUST IS candidate / OBSERVATION decides / IMPORT."),
                   "rows": OPEN}, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(ART, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"doc": DOC, "written": WRITTEN + "; what the page needs of each object, at the strength on "
                   "file. The Collapse's workings are out of scope: its rows state what is needed of it. 'ledger' "
                   "names the row of library/LEDGER_<OBJECT>.md where the same property stands (the field name "
                   "kept from particle-electron's schema, for the merge).",
                   "rows": PROPS}, fh, ensure_ascii=False, indent=1)
    print("open proofs:", len(OPEN), "with a register id:", sum(1 for r in OPEN if r["register_id"]))
    print("object properties:", len(PROPS), dict(Counter(p["object"] for p in PROPS)))


if __name__ == "__main__":
    main()
