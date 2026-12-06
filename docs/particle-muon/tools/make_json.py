# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for particle-muon, from the rows below
# (each read off the page particle-muon.html and its SPEC; nothing derived). Adapted from
# TR\docs\particle-electron\tools\make_json.py by BUILD-particle-muon, 6 December 2026 (the schema kept for the
# merge, the field 'ledger' included). Run: python -I -B -X utf8 make_json.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "particle-muon"
WRITTEN = ("Sunday 6 December 2026, 14:31 PST (by date), by BUILD-particle-muon (build wave 7), from the page "
           "particle-muon.html and its SPEC; nothing derived, no proof written (the author's hold on proofs until "
           "every wave is built)")

G3 = "Geometry; Granularity; Collapse"


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("PMU01", "3.1, C0; card c1",
       "muon_instance: the substitution W = the muon's observed preparations (census row CEN-0011 as a constraint) "
       "into build_particle, exporting for each internal space its Form, the reading, the admission verdict, each "
       "constant's state, the reversal readings and the place of TM-10; steps: the electron's (1) to (8) with "
       "q = -1, j = 1/2 (on the IMPORT assignment) and the band of S004M, then poisson_epochs and rate_anchor at "
       "TM-10's anchor.",
       "muon_instance", "to come",
       "C0 and the export of every point (the muon's row and the place of TM-10, cited by particle-tau, "
       "particle-muon-neutrino, the bosons)",
       "build_particle with its gaps closed (bindings december, the joint gap X-g, the anchors' rows); the move of "
       "the general per-space statements into general files (quark-up c1); the author's yes by name (a worked "
       "example).",
       G3 + "; observations: census edition 5, CEN-0011, CEN-0012; TISHCHENKO 13",
       "DERIVABLE (a substitution into a general statement)",
       "SPECIFIC: an instance; its general form is build_particle (R441), on file as a checked draft", None),
    op("PMU02", "3.1, 7.1", "build_particle: the one general construction of which every particle document is an "
       "instance (build-particle-overview c1).", "BuildParticleOverview.build_particle",
       "to come (drafted with GAPs, checked)", "C0", "the bindings december; the joint GAP; the inventory GAP; the "
       "correction round.", G3 + "; every row of the edition", "DERIVABLE", "yes", "R441"),
    op("PMU03", "3.1, 7.1 step 4", "X-g: one common preparation of the observed whole read on every space "
       "(build_particle's joint gap), for the muon as for every whole.", None, "owed derivation (held by "
       "particle-standing-waves)", "C0, C1: the seven readings belong to one prepared muon",
       "the history set of a whole and its restriction to each space.", "Collapse (the history set); Geometry "
       "(the restriction to each space)", "OBSERVATION decides (as the register holds it)", "yes", "R436"),
    op("PMU04", "3.1, 3.5", "select_form(a) on the five spaces where no Form is selected; on the electric and "
       "colour spaces sufficient, not unique.", None, "owed derivation (build-particle-overview c2)", "C0",
       "a selector derivation for each space (a constraint-based choice).", "Geometry; observations as "
       "constraints", "DERIVABLE (constraint-based) / OBSERVATION decides", "yes", "R102"),
    op("PMU05", "3.5", "The admission G_a on the colour, flavour, inertia, gravitational-coupling and "
       "charge-coupling spaces.", None, "owed derivation (object-granularity c6)", "C0, C5", "the turn each "
       "prepared packet makes on each space and the trip domain.", "Granularity; Geometry", "DERIVABLE", "yes",
       "R045"),
    op("PMU06", "3.3", "EX-P05 to EX-P07: the wave of N identical patterns, one sign for all pairs of a kind, a "
       "direction-free isolated pair admitted (for exclusion of two muons).", None, "owed derivations "
       "(attr-exclusion)", "C3: exclusion of muons", "a construction of the joint wave of several patterns "
       "(central insight 22); one character per kind; the admission of a direction-free pair.",
       "Geometry; Granularity (the admission of joint waves of copies); Collapse (pairs made by different sources)",
       "DERIVABLE", "yes", "R431; R556"),
    op("PMU07", "3.3", "A source that reads the muon's J (the census's sought sources, Garwin, Lederman and "
       "Weinrich 1957 and Hughes et al. 1960, were not reached); until then J = 1/2 is an assignment (IMPORT).",
       None, "owed observation at its source (a2)", "C3's instance", "reading the originals at their source.",
       "observations", "OBSERVATION decides", "SPECIFIC: a reading of one whole (a constraint at its label)", None),
    op("PMU08", "3.6; card c2", "muon_spin_coefficient: k_mu as the instance of attr-magnetism's general statement of "
       "the source-dependent spin response (P8, M3 (ii)), for every arrangement of N sources, in the ring's "
       "setting; k_mu - 1 = the listing's (g-2)/2 on M3 (iii)'s pure-B case (a substitution, every term the "
       "reduction removes named IMPORT); fix on one reading, test on another of a different kind. The same "
       "statement as particle-electron's c2.", "muon_spin_coefficient", "to come (to state)", "C6",
       "P8's general response, derived at attr-magnetism first; a reading of k_mu of a kind other than a storage "
       "ring (none named on file).", "Geometry (P7, P8); Granularity (what turns a packet's axes); observations: "
       "AGUILLARD 25 with BENNETT 06, TIESINGA 21's lambda",
       "DERIVABLE (the form) / OBSERVATION fixes k_mu (an anchor)", "SPECIFIC: an instance; general form at "
       "attr-magnetism (P8)", "R107"),
    op("PMU09", "3.8", "survival_product (collapse-decay D-1): for every sequence of shares p and S with S_0 = 1 "
       "and S_k - S_(k+1) = p_k S_k: S_n = prod_(k<n)(1 - p_k), and S_n = 1 for every n iff p_k = 0 for every k.",
       "CollapseDecay.survival_product", "proved in scratch (checked: AGREE); not frozen", "C8",
       "the batch freeze and placement after the hold (minimum-chain audit).", "Collapse (the shares, the "
       "epochs)", "DERIVABLE", "yes", "R255"),
    op("PMU10", "3.8, 3.11", "poisson_epochs and rate_anchor: with one share p and a Poisson number of collapses "
       "of mean r u, survival e^(-(rp)u); the own-clock mean (rp)^(-1); (rs)(p/s) = rp for every s > 0, so the "
       "stopped mean fixes only rp (TM-10).", "CollapseDecay.poisson_epochs, CollapseDecay.rate_anchor",
       "proved in scratch (checked: AGREE; AGREE AFTER CORRECTION C3); not frozen", "C8, C11",
       "the freeze after the hold; the two premises (one share at every collapse, a Poisson number) UNTRACED.",
       "Collapse (the rate of opportunities r, the share p)", "DERIVABLE (an instance of D-1)",
       "SPECIFIC: the Poisson instance of survival_product (general form D-1 with poisson_clock)", "R691"),
    op("PMU11", "3.8", "decay_totals_of_conservation (collapse-decay D-6): for every conserved total q and every "
       "outcome a roll allows at the parent's wave, the daughters' totals add to the parent's (on A3 with "
       "ROLLS-OCCUR at the parent's wave; DAUGHTER-PARTITION and DAUGHTER-READ UNTRACED).",
       "CollapseDecay.decay_totals_of_conservation", "proved in scratch (checked: AGREE AFTER CORRECTION C1, C4)",
       "C8; E4", "the freeze after the hold; DAUGHTER-PARTITION and DAUGHTER-READ.", "Collapse (A3, ROLLS-OCCUR, "
       "the grouping of an outcome into daughters)", "DERIVABLE", "yes", "R132"),
    op("PMU12", "3.8", "channel_shares (collapse-decay D-8): for channels partitioning the separating options, "
       "Pr(first decay in f at collapse n+1) = S_n p_(f,n); the eventual shares add to sum_n S_n p_n; the shares "
       "among decays do not depend on age iff p_(f,n)/p_n is the same at every n with p_n > 0.",
       "CollapseDecay.channel_shares", "proved in scratch (checked: AGREE)", "C8", "the freeze after the hold.",
       "Collapse", "DERIVABLE", "yes", "R255"),
    op("PMU13", "3.8, 3.11; m7", "Whether the share at each collapse is the same at every collapse (what each "
       "outcome form on file gives for p_(k+1) against p_k).", None, "not yet understood (ALARM 2, X-14, already "
       "with the author; collapse-decay a1's obligation)", "C8: the exponential law as more than an instance",
       "the form of the Collapse's outcome (N5, X-14) and GEO-X-20.", "Collapse; Geometry",
       "DERIVABLE (or JUST IS candidate, said why: it may be a property of the Collapse no derivation reaches)",
       "yes", "R072"),
    op("PMU14", "3.8, 3.11; m7", "The epochs: the length of one collapse cycle on each internal space, so that r "
       "and p are fixed separately (TM-5, TM-12).", None, "not yet understood (NOT FIXED)", "C8, C11",
       "a derivation from the Collapse and Granularity (the least step, registry 2.2) or an observation that reads "
       "p on its own (central insight 36).", "Collapse; Granularity", "DERIVABLE / OBSERVATION decides", "yes",
       "R083"),
    op("PMU15", "3.9; card c4", "D-5 survival_read_by_observer: for every path with f > 0 and |u| < C, the observer "
       "at infinite distance reads S_A(t) = S(integral_0^t f/gamma dt'), each share taken at the place of its "
       "collapse; no premise that the own-clock survival is the same at every place.",
       "survival_read_by_observer", "owed derivation (collapse-decay a2; general relativity, Claude)",
       "C9", "the derivation (possibly a substitution into moving_observer_reads, then no new proof).",
       "Geometry (the clock rate f, the bridge); Collapse (the shares at each collapse's place)", "DERIVABLE", "yes",
       "R690"),
    op("PMU16", "3.6, 3.9", "Whether SR-1 replaces the change of frame at one place (special relativity at a "
       "place, IMPORT) inside moving_observer_reads' reading as the clock of a body in motion.", None,
       "owed derivation", "C9 (f/gamma as the moving muon's clock); C6", "the change of frame in every direction "
       "from the conservation laws (SR-1's gaps D-1, D-2).", "Geometry (the change of observers at an event)",
       "DERIVABLE", "yes", "R113"),
    op("PMU17", "3.9; m8", "Whether the share at each collapse changes with the muon's speed or its setting (the "
       "ring's magnetic setting, the material around a stopped mu-), through the physical volume on the "
       "separating options: its size for a named parent.", None, "not yet understood", "C9 (E2's extension)",
       "where the separating options sit on M3,1 (X-21, I-5 NOT FIXED); the local factor w at the muon's place.",
       "Collapse (the odds); Geometry (the curvature at the place)", "DERIVABLE / OBSERVATION decides (the ring's "
       "whole curve against the stopped curve at equal own-clock age)", "yes", None),
    op("PMU18", "3.9", "The ring's curves (Bailey et al. 1977: the two means, gamma and its reduction) and Rossi "
       "and Hall 1941, read at their sources with every printed digit and uncertainty.", None, "owed (a2, sources)",
       "C9's instance: the test of TM-10 with E2's premise", "the originals.", "observations",
       "OBSERVATION", "SPECIFIC: readings (constraints at their labels)", None),
    op("PMU19", "3.2; m1", "Which modal spectrum with total -1 (or +1) the muon's whole holds.", None,
       "not yet understood", "C2's instance", "how an outside probe registers an internal mode (R-PROBE); no "
       "tagged modal reading is an anchor (correction 11).", "Collapse (what a registration reads); Geometry",
       "OBSERVATION decides", "yes (for every whole)", "R710"),
    op("PMU20", "3.4; m2", "How D_mu divides among the muon's stores, each entered once, and CAP's sign on the "
       "muon's tag; I-store and CAP.", None, "not yet understood; I-store and CAP UNTRACED", "C4",
       "the ownership map of a whole's stores (R442); CAP and I-store from the Geometry.",
       "Geometry (the stores); Collapse (which modes a whole holds)", "DERIVABLE (or OBSERVATION decides)", "yes",
       "R442"),
    op("PMU21", "3.10; m6", "Which reversal reading is the physical antimuon (result 9).", None,
       "not yet understood (held by attr-antiparticle)", "C10", "an observation that separates the readings.",
       "Geometry (the decoders on continued coordinates)", "OBSERVATION decides", "yes", "R460"),
    op("PMU22", "3.10; m6", "Whether mu+ and mu- survive alike.", None, "owed derivation", "C10 (and E5): the "
       "pooled mean could then anchor", "the decay maps on the participating spaces (AS section 10).",
       "Collapse; Geometry", "DERIVABLE / OBSERVATION decides (single-sign means at their sources)", "yes", None),
    op("PMU23", "3.10", "AS-P03 to AS-P09 and AS-P14; that the observed mu+ is the C-image of mu-.", None,
       "UNTRACED", "C10", "each premise from the Geometry of its space; an observation that identifies the "
       "partner.", "Geometry", "DERIVABLE / OBSERVATION decides", "yes", None),
    op("PMU24", "3.12; card c3", "charged_family: for every electric reading m (m = 0 included) and spin j, which "
       "Form data can differ among the admitted wholes with readings (m, j), and the rest energies they admit; "
       "fix on D_e, test on D_mu and D_tau.", "charged_family", "to come (held by pattern-flavour)", "C12; m4",
       "the flavour Form; the statement at its holder.", "Geometry; Granularity; observations D_e, D_mu, D_tau",
       "DERIVABLE (the form) / OBSERVATION fixes and tests", "yes", None),
    op("PMU25", "3.11, 7.10; A7", "What small is: which vibration is registered as the third anchor, or every "
       "length a ratio for now.", None, "the author's question, already asked", "C11: absolute lengths of the "
       "muon's Forms", "the author's word, or a registered vibration.", "Geometry (lengths); Granularity "
       "(a least step)", "OBSERVATION decides (a registered vibration)", "yes", "R668"),
    op("PMU26", "3.11, 3.10", "The freeze, kernel replay and review of constants_procedure and reversal_readings "
       "(checked drafts, proved in scratch).", "constants_procedure, reversal_readings", "proved in scratch",
       "C10, C11", "the batch after the hold; the minimum-chain audit.", "Geometry", "DERIVABLE", "yes", None),
    op("PMU27", "3.2, 3.3", "TRIP-PHASE and C-LIFT from the Geometry: one trip of a wave round its internal turn "
       "multiplies it by its return times e^(i action / hbar).", None, "owed derivation", "C2, C3: the admission",
       "a derivation from the Geometry of each space.", "Geometry; Granularity", "DERIVABLE (or JUST IS "
       "candidate: it is the axiom's own clause)", "yes", "R426"),
    op("PMU28", "3.5", "pattern-colour's card C1 unrouted_no_reading: for every space with no routed reading, "
       "every row's cell is NO-READING and never an alarm.", "unrouted_no_reading", "to come (held by "
       "pattern-colour)", "C5", "the statement at its holder.", "observations (the listing's columns)",
       "DERIVABLE", "yes", None),
    op("PMU29", "3.2, 3.4, 3.6", "The bound-state reductions behind D_mu (the ratio from muonium's Zeeman "
       "frequencies), lambda and S004MEC, and the ring's reduction (g-2)/2 = R/(lambda - R): read at their sources "
       "with every input named.", None, "IMPORT (owed: a2, sources)", "C2, C4, C6: the labels of the readings",
       "the sources; a construction that contains the responses.", "observations", "IMPORT",
       "SPECIFIC: readings of one whole", None),
    op("PMU30", "3.1, 3.8", "The listing's rows read at its PDF (the family-labelled limits, the comments of the "
       "lifetime and anomaly rows, BARDIN 84's sign column), not from the extracted text.", None,
       "owed (a1, data; DATA-2 applied M7, M15, M23, M24)", "C1, C8: the constraints", "the PDF read row by row.",
       "observations", "OBSERVATION", "SPECIFIC: readings (constraints)", None),
    op("PMU31", "Section 5", "One physics derivation, short and not load bearing, beside cards c1 and c2 if they "
       "are in the minimum set.", None, "owed", "C0, C6", "the cards themselves.", "—", "DERIVABLE", "yes", None),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    pr("Collapse", "workings-out-of-scope", "The Collapse occurs; which channel a decay takes and how the daughters "
       "are assembled are out of scope.", "JUST IS (registry 2.1)", "3.8, 3.10", None, "C01"),
    pr("Collapse", "keeps-every-conserved-total", "Every total A3 declares conserved is the same before and after "
       "every collapse; in a decay the daughters' totals add to the parent's.", "DERIVED "
       "(collapse_keeps_of_conservation, reviewed, not public; decay_totals_of_conservation, proved in scratch)",
       "3.2, 3.8", "R132", "C02"),
    pr("Collapse", "rolls-occur-at-the-parent", "A roll occurs at the parent's own wave.", "JUST IS candidate "
       "(registry 2.1)", "3.8", None, "C03"),
    pr("Collapse", "acts-at-all-times", "The Collapse acts on the muon at all times, collapse after collapse, on its "
       "own clock.", "JUST IS (registry 2.3; HINT for the epochs)", "3.8", None, "C05"),
    pr("Collapse", "each-space-separately", "It acts no finer than an internal space; a decay is the Collapse "
       "acting on each internal space on its own; lifetime needs no space of its own.", "JUST IS (registry 2.2); "
       "the lifetime part DERIVED (a definition, collapse-decay 3.8)", "3.8", None, "C08"),
    pr("Collapse", "draws-among-granularity-options", "It draws only among the options Granularity passes.",
       "JUST IS (registry 2.2); DERIVED in part", "3.8", None, "C10"),
    pr("Collapse", "odds-follow-physical-volume", "The share at a collapse is the odds of the separating options, "
       "each option's share of physical volume; it is zero exactly when its flat share is.", "DERIVED on UNTRACED "
       "premises (ODDS-1; split_share_curved, proved in scratch)", "3.8, 3.9", None, "C11"),
    pr("Collapse", "one-or-several-apart", "Every outcome is one complete whole or two or more complete wholes "
       "apart; a decay is the first collapse that separates the parent.", "DERIVED (one_or_several)", "3.8",
       None, "C24"),
    pr("Collapse", "survival-product", "Survival on the parent's own clock is the product of one minus the share "
       "at each collapse; stable exactly when every share is zero.", "DERIVED in scratch (survival_product, "
       "checked)", "3.8", "R255", "C32"),
    pr("Collapse", "same-share-at-every-collapse", "Whether the share is the same at every collapse.",
       "NOT YET UNDERSTOOD (ALARM 2, X-14, with the author)", "3.8 (m7)", "R072", "C35"),
    pr("Collapse", "opportunity-rate-per-space", "The number of the Collapse's opportunities per unit of a parent's "
       "own time on each internal space (the epochs); lifetimes fix only the product rp.", "NOT YET UNDERSTOOD "
       "(TM-5, TM-12 NOT FIXED); the rp part DERIVED (rate_anchor, central insight 36)", "3.8, 3.11 (m7)", "R083",
       "C60"),
    pr("Collapse", "poisson-number-of-collapses", "The number of collapses in a stretch of own time is a Poisson "
       "number (TM-10's instance only).", "UNTRACED; JUST IS candidate only if no derivation reaches it (said "
       "why: it is a statement about how the Collapse's opportunities fall in time)", "3.8", "R691", "C60"),
    pr("Collapse", "share-in-motion-or-setting", "Whether the share at each collapse changes with the parent's "
       "speed or setting (the ring, the material around a stopped mu-).", "NOT YET UNDERSTOOD (its direction "
       "carried by collapse-decay 3.5; its size for the muon not)", "3.9 (m8)", None, "C11"),
    pr("Collapse", "equal-survival-of-partners", "Whether a whole and its reversal survive equally.",
       "NOT YET UNDERSTOOD (the decay maps, AS section 10)", "3.10 (m6)", None, "C32"),
    pr("Collapse", "what-a-registration-reads", "What an outside registration reads of an internal mode of a "
       "tagged whole (R-PROBE).", "NOT YET UNDERSTOOD", "3.2 (m1)", "R710", "C29"),
    pr("Collapse", "rest-energy-allocation", "Which modes a whole holds and how its rest energy is allocated "
       "among its stores.", "NOT YET UNDERSTOOD", "3.4 (m2)", "R442", "C30"),
    pr("Collapse", "daughter-grouping", "Each outgoing mode of a decay belongs to one daughter, whose reading is "
       "the sum over its modes (DAUGHTER-PARTITION, DAUGHTER-READ).", "NOT YET UNDERSTOOD (UNTRACED)", "3.8",
       None, "C54"),
    pr("Collapse", "action-read-in-a-decay", "Which boost action on the doublet a decay's Collapse reads "
       "(ODD-SHARE): the sign of the muon decay's asymmetry.", "NOT YET UNDERSTOOD; set aside with the weak "
       "mechanism", "3.7", "R693", "C55"),
    pr("Granularity", "whole-turns", "A wave exists on a space exactly when one trip's action is a whole number "
       "of steps s; the muon's -1, +1 and 1/2 pass.", "DERIVED on the standing-wave axiom "
       "(wave_exists_iff_wholeTurn, public)", "3.2, 3.3", None, "G01"),
    pr("Granularity", "unit-s-equals-hbar", "One unit s = hbar on every internal space.", "JUST IS / OBSERVED "
       "(registry 3.1; AN-1)", "3.2, 3.11", None, "G03"),
    pr("Granularity", "the-floor", "Every nonzero whole electric charge has least energy omega_1 s, one unit "
       "circle in the first mode.", "DERIVED (least_energy_whole_closed, electric_energy_bound, public)", "3.2",
       None, "G08"),
    pr("Granularity", "admission-on-five-spaces", "The admission on colour, flavour, inertia, gravitational "
       "coupling and charge coupling.", "NOT YET UNDERSTOOD", "3.5", "R045", "G11"),
    pr("Granularity", "joint-waves-of-copies", "The admission of the joint wave of several patterns of a kind, and "
       "of a direction-free pair (exclusion of two muons).", "NOT YET UNDERSTOOD (EX-P05, EX-P07)", "3.3", "R431",
       "G18"),
    pr("Granularity", "the-separating-options", "The options Granularity passes, among them those that separate "
       "the muon (its channels).", "NOT YET UNDERSTOOD for the muon (its complete geometry)", "3.8", None,
       None),
    pr("Granularity", "what-turns-the-axes", "What turns a moving packet's axes: the spin response P8 (k_mu).",
       "NOT YET UNDERSTOOD", "3.6", "R107", "G36"),
    pr("Granularity", "which-wholes-at-which-rest-energy", "Which whole waves are admitted, and at which rest "
       "energy: what separates the electron, the muon and the tau.", "NOT YET UNDERSTOOD (card c3)", "3.12", None,
       "G34"),
    pr("Granularity", "trip-phase", "One trip multiplies the wave by its return times e^(i action / s).",
       "UNTRACED (its derivation from the Geometry owed)", "3.2, 3.3", "R426", "G02"),
    pr("Geometry", "seven-spaces", "M3,1 and seven internal spaces, one per attribute; the angle between two "
       "spaces is not yet defined.", "JUST IS (registry 1.0 to 1.7)", "3.1", None, "Y02"),
    pr("Geometry", "forms-as-selected", "The electric and colour Forms sufficient, not unique; no Form selected on "
       "the other five.", "NOT YET UNDERSTOOD (for five spaces)", "3.1, 3.5", "R102", "Y07"),
    pr("Geometry", "the-clock-is-the-body's", "Every internal wave of the muon keeps the muon's own clock; a body "
       "moving at u at a place of clock rate f has the clock f/gamma.", "DERIVED (a definition; "
       "moving_observer_reads, public, reviewed, its reading resting on the change of frame at one place, IMPORT "
       "reduced along one line; central insight 11)", "3.8, 3.9", "R113", "Y15"),
    pr("Geometry", "internal-wave-keeps-platform-clock", "Each internal wave's clock runs at the rate of the "
       "observer on a platform at the whole's place (f/gamma in motion) on every internal space (a3, DT-5).",
       "NOT YET UNDERSTOOD (UNTRACED on six spaces)", "3.9", None, "Y16"),
    pr("Geometry", "where-separating-options-sit", "The place of each space's outcome on its external support, "
       "which sets the sign and size of the curved split share for a named parent.", "NOT YET UNDERSTOOD (X-21, "
       "I-5 NOT FIXED)", "3.9 (m8)", None, "Y63"),
    pr("Geometry", "electric-least-return", "The electric reading is a whole number of steps; -1 and +1 are one "
       "step.", "DERIVED on P1 to P6 (UNTRACED)", "3.2", None, "Y28"),
    pr("Geometry", "spin-winding-and-4pi", "On the spin space a wave on the winding k = 1 changes sign under 2 pi "
       "and returns under 4 pi.", "DERIVED on spin A1 to A3, M1 (UNTRACED)", "3.3", None, "Y46"),
    pr("Geometry", "a-whole's-stores", "The ownership map of a whole's stores, each entered once.",
       "NOT YET UNDERSTOOD", "3.4", "R442", "Y49"),
    pr("Geometry", "exact-reversal", "AS-E02's product on the seven Forms squares to one, reverses Q and keeps "
       "every store's energy.", "DERIVED on AS-P03 to AS-P09 (UNTRACED)", "3.10", None, "Y38"),
    pr("Geometry", "which-decoder-is-the-antiparticle", "Which of the six reversal readings is physical.",
       "NOT YET UNDERSTOOD", "3.10", "R460", "Y40"),
    pr("Geometry", "the-fall", "A carrier of energy let go on a platform accelerates at -C^2 grad ln f, its "
       "amount of energy not entering.", "DERIVED (Document 6, 3.5 (ii), (iv))", "E6", None, "Y25"),
    pr("Geometry", "constants-of-each-form", "The muon's row fixes no constant of any Form.", "DERIVED "
       "(free: pattern-charge 2.9, pattern-spin 2.10, pattern-inertia 2.10)", "3.11", None, "Y14"),
    pr("Geometry", "change-of-observer-at-an-event", "The change between observers at one place; exactly two "
       "boost actions on a doublet for a packet with rest energy.", "DERIVED along one line; its converse "
       "UNTRACED", "3.6, 3.7, 3.9", "R113", "Y44"),
    pr("Geometry", "internal-wave-speed", "The internal wave runs at C.", "HINT (SPEED-C)", "3.4", None, "Y36"),
]


def main():
    with open(os.path.join(ART, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"doc": DOC, "written": WRITTEN,
                   "how_to_read": ("One row per Lean statement or owed item the page waits on. 'ref' is the page's "
                                   "point. 'register_id' is the row of plan/OPEN_PROOFS_REGISTER.json where the same "
                                   "statement already stands (null where none was found; two ids where the row "
                                   "joins two). States: to come / frozen / proved in scratch / owed derivation / "
                                   "not yet understood / UNTRACED / IMPORT. Kinds: DERIVABLE / JUST IS candidate / "
                                   "OBSERVATION decides / IMPORT."),
                   "rows": OPEN}, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(ART, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"doc": DOC, "written": WRITTEN + "; what the page needs of each object, at the strength on "
                   "file. The Collapse's workings are out of scope: its rows record what is needed of it. 'ledger' "
                   "names the row of library/LEDGER_<OBJECT>.md where the same property stands (the electron's "
                   "schema, kept for the merge).",
                   "rows": PROPS}, fh, ensure_ascii=False, indent=1)
    from collections import Counter
    print("open proofs:", len(OPEN), "with a register id:", sum(1 for r in OPEN if r["register_id"]))
    print("object properties:", len(PROPS), dict(Counter(p["object"] for p in PROPS)))


if __name__ == "__main__":
    main()
