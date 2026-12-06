# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for particle-electron, from the rows
# below (each read off the page particle-electron.html and its SPEC; nothing derived). BUILD-particle-electron,
# 6 December 2026. Run: python -I -B -X utf8 make_json.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "particle-electron"
WRITTEN = ("Sunday 6 December 2026, 13:51 PST (by date), by BUILD-particle-electron (build wave 6), from the page "
           "particle-electron.html and its SPEC; nothing derived, no proof written (the author's hold on proofs "
           "until every wave is built)")

G3 = "Geometry; Granularity; Collapse"


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("PEL01", "3.1, C0; card c1",
       "electron_instance: the substitution W = the electron's observed preparations (census row CEN-0009 as a "
       "constraint) into build_particle, exporting for each internal space its Form, the reading, the admission "
       "verdict, each constant's state and the reversal readings; steps: electric_return and lattice_iff at q = -1, "
       "spin_projection at j = 1/2, pattern-inertia's band test, the four NO-READING certificates, "
       "constants_procedure, the reversal readings.",
       "electron_instance", "to come",
       "C0 and the export of every point (the electron's row, cited by particle-muon, particle-tau, the bosons)",
       "build_particle with its gaps closed (bindings december, the joint gap X-g, the anchors' rows); the move of "
       "the general per-space statements into general files (quark-up c1); the author's yes by name (a worked "
       "example).",
       G3 + "; observations: census edition 5, CEN-0009, CEN-0010",
       "DERIVABLE (a substitution into a general statement)",
       "SPECIFIC: an instance; its general form is build_particle (R441), on file as a checked draft", None),
    op("PEL02", "3.1, 7.1", "build_particle: the one general construction of which every particle document is an "
       "instance (build-particle-overview c1).", "BuildParticleOverview.build_particle",
       "to come (drafted with GAPs, checked: AGREE AFTER CORRECTION C9)", "C0", "the bindings december; the joint "
       "GAP; the inventory GAP; the correction round C1 to C17.", G3 + "; every row of the edition",
       "DERIVABLE", "yes", "R441"),
    op("PEL03", "3.1, 7.1 step 4", "X-g: one common preparation of the observed whole read on every space "
       "(build_particle's joint gap), for the electron as for every whole.", None, "owed derivation (held by "
       "particle-standing-waves 3.3)", "C0, C1: the seven readings belong to one prepared electron",
       "the history set of a whole and its restriction to each space.", "Collapse (the history set); Geometry "
       "(the restriction to each space)", "OBSERVATION decides (as the register holds it)", "yes", "R436"),
    op("PEL04", "3.1, 3.5, 3.8", "select_form(a) on the five spaces where no Form is selected (flavour, spin, "
       "inertia, gravitational coupling, charge coupling); on the electric and colour spaces sufficient, not "
       "unique.", None, "owed derivation (build-particle-overview c2)", "C0; the electron's complete geometry for "
       "C8", "a selector derivation for each space (a constraint-based choice).", "Geometry; observations as "
       "constraints", "DERIVABLE (constraint-based) / OBSERVATION decides", "yes", "R102"),
    op("PEL05", "3.5", "The admission G_a on the colour, flavour, inertia, gravitational-coupling and "
       "charge-coupling spaces: which waves are complete packets there.", None, "owed derivation (object-granularity "
       "c6)", "C0, C5", "the turn each prepared packet makes on each space and the trip domain.", "Granularity; "
       "Geometry", "DERIVABLE", "yes", "R045"),
    op("PEL06", "3.2", "The move of least_energy_whole_closed and the other general per-space statements held in "
       "the up quark's case files into general files, unchanged (quark-up c1).", "least_energy_whole_closed",
       "to come (a move, no new statement)", "C2: the least electric energy of every nonzero whole charge",
       "the move itself, after the hold.", "Granularity (the floor); Geometry (the electric Form)",
       "DERIVABLE (already proved; a relocation)", "yes", None),
    op("PEL07", "3.3", "EX-P05: the wave of N identical patterns exists as a physical wave on N copies of one "
       "pattern's arguments, each internal space keeping its own Geometry.", None, "owed derivation (attr-exclusion "
       "EXC19)", "C3: exclusion of electrons", "a construction of the joint wave of several patterns (central "
       "insight 22).", "Geometry; Granularity (the admission of joint waves of copies)", "DERIVABLE", "yes",
       "R431"),
    op("PEL08", "3.3", "EX-P06: all pairs of a kind, embedded pairs and pairs made by different sources included, "
       "lie in one exchange sector.", None, "owed derivation (attr-exclusion EXC20)", "C3", "a derivation that one "
       "character holds for every pair of a kind.", "Geometry; Collapse (pairs made by different sources)",
       "DERIVABLE", "yes", "R556"),
    op("PEL09", "3.3", "EX-P07: for every kind, a nonzero admissible direction-free isolated pair exists.", None,
       "owed derivation (attr-exclusion EXC21)", "C3: the sign (-1)^(2j)", "the admission of a direction-free "
       "pair.", "Granularity; Geometry", "DERIVABLE", "yes", "R431"),
    op("PEL10", "3.6; card c2", "electron_spin_coefficient: k_e as the instance of attr-magnetism's general "
       "statement of the source-dependent spin response on one doublet, for every arrangement of N sources; then "
       "k_e fixed on MG-D03 and tested on a second electron reading.", "electron_spin_coefficient", "to come (to "
       "state)", "C6", "P8's general response, derived at attr-magnetism first; a second electron reading of k "
       "(none named on file).", "Geometry (P7, P8); Granularity (what turns a packet's axes); observation MG-D03",
       "DERIVABLE (the form) / OBSERVATION fixes k_e (an anchor)", "SPECIFIC: an instance; general form at "
       "attr-magnetism (P8)", "R107"),
    op("PEL11", "3.6", "What turns a packet's axes, and the spin's moment from the charge coupling: a construction "
       "that contains the response P8 tests, with one species' k an anchor.", None, "owed derivation "
       "(attr-magnetism AMG16)", "C6", "the response P8 from the Geometry.", "Geometry; Granularity",
       "DERIVABLE", "yes", "R107"),
    op("PEL12", "3.8", "stable_iff_no_separating_option (collapse-decay D-2 (ii)): for every event, on A3, "
       "ROLLS-OCCUR at the parent's own wave and OCCUPY, the split chance is zero iff every passing separating "
       "option carries a conserved total other than the parent's.", "CollapseDecay.stable_iff_no_separating_option",
       "proved in scratch (checked: AGREE AFTER CORRECTION C1); not frozen", "C8", "the freeze and placement after "
       "the minimum-chain audit.", "Collapse (A3, ROLLS-OCCUR, OCCUPY, the chance premises)", "DERIVABLE",
       "yes", None),
    op("PEL13", "3.8", "OCCUPY: the wave is nonzero on every passing option that carries the parent's totals.",
       None, "owed derivation", "C8's converse direction", "a derivation from the Collapse and Granularity.",
       "Collapse; Granularity", "DERIVABLE (or JUST IS candidate, if no derivation exists)", "yes", "R099"),
    op("PEL14", "3.8", "The electron's complete geometry: its separating options and their conserved totals.", None,
       "owed derivation", "C8's instance", "the Forms and admissions of PEL04 and PEL05.", "Geometry; Granularity; "
       "Collapse", "DERIVABLE", "SPECIFIC: an instance of collapse-decay 3.4", None),
    op("PEL15", "3.2; n1", "Which modal spectrum with total -1 the electron's whole holds.", None,
       "not yet understood", "C2's instance", "how an outside probe registers an internal mode (R-PROBE); no tagged "
       "modal reading is an anchor (correction 11).", "Collapse (what a registration reads); Geometry",
       "OBSERVATION decides", "yes (for every whole)", "R456"),
    op("PEL16", "3.4; n2", "How D_e divides among the electron's stores, each entered once, and CAP's sign on the "
       "electron's tag.", None, "not yet understood", "C4", "the ownership map of a whole's stores; CAP and "
       "I-store from the Geometry.", "Geometry (the stores); Collapse (which modes a whole holds)",
       "DERIVABLE (or OBSERVATION decides)", "yes", None),
    op("PEL17", "3.11; card c3", "charged_family: for every electric reading m != 0 and spin j, which Form data can "
       "differ among the admitted wholes with readings (m, j), and the rest energies they admit; fix on D_e, test "
       "on D_mu and D_tau.", "charged_family", "to come (held by pattern-flavour)", "C11; n4", "the flavour Form; "
       "the statement at its holder.", "Geometry; Granularity; observations D_e, D_mu, D_tau", "DERIVABLE (the "
       "form) / OBSERVATION fixes and tests", "yes", None),
    op("PEL18", "3.10; card c4", "kept_totals_allow_absence (object-collapse OC-2): for every n, readings q and wave "
       "b with sum_j q_j |b_j|^2 = 0, the signed total of b equals that of the empty wave; "
       "signed_total_allows_pair_absence is its two-mode instance.", "kept_totals_allow_absence",
       "proved in scratch (CHECK-DRAFT-GENERAL-BATCH-1 KB3); not frozen", "C10: the totals kept while the pair "
       "ceases", "the freeze and placement at its holder.", "Collapse (the totals)", "DERIVABLE", "yes", "R332"),
    op("PEL19", "3.10; n6", "Which reversal reading is the physical positron (result 9).", None,
       "not yet understood (held by attr-antiparticle)", "C10", "an observation that separates the readings.",
       "Geometry (the decoders on continued coordinates)", "OBSERVATION decides", "yes", "R460"),
    op("PEL20", "3.10; n6", "Whether the survival of the two signs is equal.", None, "owed derivation",
       "C10 (and E4)", "the decay maps on the participating spaces (AS section 10).", "Collapse; Geometry",
       "DERIVABLE", "yes", None),
    op("PEL21", "3.10", "That the observed positron is the C-image of the electron's pattern.", None,
       "UNTRACED", "C10's instance", "a derivation or an observation that identifies the partner.",
       "Geometry; observations", "OBSERVATION decides", "yes", None),
    op("PEL22", "3.10", "AS-P03 to AS-P09 (the reversal on each of the seven spaces) and AS-P14 (the centre "
       "reading).", None, "UNTRACED", "C10: equal store energies and equal rest energies", "each premise from the "
       "Geometry of its space.", "Geometry", "DERIVABLE", "yes", None),
    op("PEL23", "3.9, 7.10; A7", "What small is: which vibration is registered as the third anchor, or every "
       "length a ratio for now.", None, "the author's question, already asked", "C9: absolute lengths of the "
       "electron's Forms", "the author's word, or a registered vibration.", "Geometry (lengths); Granularity "
       "(a least step)", "OBSERVATION decides (a registered vibration)", "yes", "R668"),
    op("PEL24", "3.9", "The edition's rows for every anchor (AN-1's holder, AN-2, AN-3) and the joint register "
       "of the constants (lib-anchors c1).", None, "owed", "C9", "the register.", "observations",
       "OBSERVATION", "yes", None),
    op("PEL25", "3.9, 3.10", "The freeze, kernel replay and review of constants_procedure and reversal_readings "
       "(checked drafts, proved in scratch).", "constants_procedure, reversal_readings", "proved in scratch",
       "C9, C10", "the batch after the hold; the minimum-chain audit.", "Geometry", "DERIVABLE", "yes", None),
    op("PEL26", "3.2, 3.3", "TRIP-PHASE and C-LIFT from the Geometry: one trip of a wave round its internal turn "
       "multiplies it by its return times e^(i action / hbar).", None, "owed derivation", "C2, C3: the admission",
       "a derivation from the Geometry of each space.", "Geometry; Granularity", "DERIVABLE (or JUST IS "
       "candidate: it is the axiom's own clause)", "yes", "R426"),
    op("PEL27", "3.5", "pattern-colour's card C1 unrouted_no_reading: for every space with no routed reading, "
       "every row's cell is NO-READING and never an alarm.", "unrouted_no_reading", "to come (held by "
       "pattern-colour)", "C5", "the statement at its holder.", "observations (the listing's columns)",
       "DERIVABLE", "yes", None),
    op("PEL28", "3.2", "The electric Form's premises P1 to P6, and q = kappa_Q J_Q (P5).", None, "UNTRACED",
       "C2", "SEL-Q's selection traced to the Geometry, or fixed by observation.", "Geometry",
       "DERIVABLE (constraint-based)", "yes", "R102"),
    op("PEL29", "3.4", "I-store (the listed rest energy read as one store) and CAP (E <= D on a tag).", None,
       "UNTRACED", "C4", "a derivation of each from the Geometry of a whole's stores.", "Geometry; Granularity",
       "DERIVABLE", "yes", None),
    op("PEL30", "3.6", "A second electron reading of the spin coefficient, to test the value the trap fixes.", None,
       "none named on file", "C6 (card c2's test)", "an observation.", "observations", "OBSERVATION",
       "yes", None),
    op("PEL31", "Section 5", "One physics derivation, short and not load bearing, beside card c1 if it is in the "
       "minimum set.", None, "owed", "C0", "card c1 itself.", "—", "DERIVABLE", "yes", None),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    pr("Collapse", "workings-out-of-scope", "The Collapse occurs; how it works, including how a pair's content "
       "passes into light, is out of scope.", "JUST IS (registry 2.1)", "3.8, 3.10", None, "C01"),
    pr("Collapse", "keeps-every-conserved-total", "Every total A3 declares conserved is the same before and after "
       "every collapse, on every branch; charge and the signed totals are kept (A3 item 5).", "DERIVED "
       "(collapse_keeps_of_conservation, reviewed, not public; with ROLLS-OCCUR at the input)", "3.8, 3.10",
       None, "C02"),
    pr("Collapse", "rolls-occur-at-the-parent", "A roll occurs at the parent's own wave.", "JUST IS candidate "
       "(registry 2.1)", "3.8, 3.10", None, "C03"),
    pr("Collapse", "kept-total-not-each-piece", "A kept signed total does not keep each piece: a +1 and a -1 "
       "piece can cease together.", "DERIVED (kept_totals_allow_absence, proved in scratch; its two-mode instance "
       "public in the patterns root)", "3.10", "R332", "C45"),
    pr("Collapse", "draws-among-granularity-options", "It draws only among the options Granularity passes.",
       "JUST IS (registry 2.2)", "3.8", None, "C10"),
    pr("Collapse", "each-space-separately", "It acts no finer than an internal space; a decay is the Collapse "
       "acting on each internal space on its own.", "JUST IS (registry 2.2)", "3.1, 3.8", None, "C08"),
    pr("Collapse", "stability-by-totals", "A whole is stable exactly when no passing separating option carries "
       "its conserved totals, on OCCUPY.", "DERIVED in scratch (stable_iff_no_separating_option, checked)",
       "3.8", None, "C32"),
    pr("Collapse", "occupy", "The wave occupies every passing option that carries the parent's totals.",
       "NOT YET UNDERSTOOD (UNTRACED)", "3.8 (the converse)", "R099", "C32"),
    pr("Collapse", "what-a-registration-reads", "What an outside registration reads of an internal mode of a "
       "tagged whole (R-PROBE).", "NOT YET UNDERSTOOD", "3.2 (n1)", "R456", "C29"),
    pr("Collapse", "rest-energy-allocation", "Which modes a whole holds and how its rest energy is allocated "
       "among its stores.", "NOT YET UNDERSTOOD", "3.4 (n2)", None, "C30"),
    pr("Collapse", "equal-survival-of-partners", "Whether a whole and its reversal survive equally.",
       "NOT YET UNDERSTOOD (the decay maps, AS section 10)", "3.10 (n6)", None, "C32"),
    pr("Collapse", "action-read-in-a-decay", "Which boost action on the doublet a decay's Collapse reads "
       "(ODD-SHARE).", "NOT YET UNDERSTOOD; set aside with the weak mechanism", "3.7", None, None),
    pr("Granularity", "whole-turns", "A wave exists on a space exactly when one trip's action is a whole number "
       "of steps s; the electron's -1 and 1/2 pass.", "DERIVED on the standing-wave axiom "
       "(wave_exists_iff_wholeTurn, public)", "3.2, 3.3", None, "G01"),
    pr("Granularity", "unit-s-equals-hbar", "One unit s = hbar on every internal space.", "JUST IS / OBSERVED "
       "(registry 3.1; AN-1)", "3.2, 3.9", None, "G03"),
    pr("Granularity", "the-floor", "Every nonzero whole electric charge has least energy omega_1 s, one unit "
       "circle in the first mode; E_Q >= omega_1 |J_Q|.", "DERIVED (least_energy_whole_closed, "
       "electric_energy_bound, public)", "3.2", None, "G08"),
    pr("Granularity", "admission-on-five-spaces", "The admission on colour, flavour, inertia, gravitational "
       "coupling and charge coupling.", "NOT YET UNDERSTOOD", "3.5, 3.8", "R045", "G11"),
    pr("Granularity", "joint-waves-of-copies", "The admission of the joint wave of several patterns of a kind, "
       "and of a direction-free pair.", "NOT YET UNDERSTOOD (EX-P05, EX-P07)", "3.3", "R431", "G18"),
    pr("Granularity", "partner-admissible", "The reversal of an admissible wave is admissible, exactly when the "
       "whole is.", "DERIVED (conjugate_trip, attr-antiparticle C2; reviewed, not public)", "3.10", None, "G31"),
    pr("Granularity", "what-turns-the-axes", "What turns a moving packet's axes: the spin response P8.",
       "NOT YET UNDERSTOOD", "3.6", "R107", "G36"),
    pr("Granularity", "which-wholes-at-which-rest-energy", "Which whole waves are admitted, and at which rest "
       "energy: what separates the electron, the muon and the tau.", "NOT YET UNDERSTOOD (card c3)", "3.11",
       None, "G34"),
    pr("Granularity", "trip-phase", "One trip multiplies the wave by its return times e^(i action / s).",
       "UNTRACED (its derivation from the Geometry owed)", "3.2, 3.3", "R426", "G02"),
    pr("Geometry", "seven-spaces", "M3,1 and seven internal spaces, one per attribute; '+' claims no product, no "
       "shared metric, no coupling.", "JUST IS (registry 1.0 to 1.7)", "3.1", None, "Y02"),
    pr("Geometry", "forms-as-selected", "The electric and colour Forms sufficient, not unique; no Form selected "
       "on the other five.", "NOT YET UNDERSTOOD (for five spaces)", "3.1, 3.5, 3.8", "R102", "Y07"),
    pr("Geometry", "the-clock-is-the-body's", "Every internal wave of the electron keeps the electron's clock.",
       "DERIVED (a definition; central insight 11)", "3.1", None, "Y15"),
    pr("Geometry", "electric-least-return", "The electric reading is a whole number of steps; -1 is one step.",
       "DERIVED on P1 to P6 (UNTRACED)", "3.2", None, "Y28"),
    pr("Geometry", "spin-winding-and-4pi", "On the spin space a wave on the winding k = 1 changes sign under 2 pi "
       "and returns under 4 pi.", "DERIVED on spin A1 to A3, M1 (UNTRACED)", "3.3", None, "Y46"),
    pr("Geometry", "a-whole's-stores", "The ownership map of a whole's stores, each entered once.",
       "NOT YET UNDERSTOOD", "3.4", None, "Y49"),
    pr("Geometry", "exact-reversal", "AS-E02's product on the seven Forms squares to one, reverses Q and keeps "
       "every store's energy.", "DERIVED on AS-P03 to AS-P09 (UNTRACED)", "3.10", None, "Y38"),
    pr("Geometry", "which-decoder-is-the-antiparticle", "Which of the six reversal readings is physical.",
       "NOT YET UNDERSTOOD", "3.10", "R460", "Y40"),
    pr("Geometry", "identical-patterns", "The wave of N identical patterns on N copies of one pattern's "
       "arguments.", "NOT YET UNDERSTOOD (EX-P05)", "3.3", "R431", "Y52"),
    pr("Geometry", "the-fall", "A carrier of energy let go on a platform accelerates at -C^2 grad ln f, its "
       "amount of energy not entering.", "DERIVED (Document 6, 3.5 (ii), (iv))", "E5", None, "Y25"),
    pr("Geometry", "constants-of-each-form", "The electron's row fixes no constant of any Form.", "DERIVED "
       "(free: pattern-charge 2.9, pattern-spin 2.10, pattern-inertia 2.10)", "3.9", None, "Y14"),
    pr("Geometry", "change-of-observer-at-an-event", "The change between observers at one place; exactly two boost "
       "actions on a doublet for a packet with rest energy.", "DERIVED along one line; its converse UNTRACED",
       "3.6, 3.7", None, "Y44"),
    pr("Geometry", "internal-wave-speed", "The internal wave runs at C.", "HINT (SPEED-C)", "3.4", None, "Y36"),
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
    from collections import Counter
    print("open proofs:", len(OPEN), "with a register id:", sum(1 for r in OPEN if r["register_id"]))
    print("object properties:", len(PROPS), dict(Counter(p["object"] for p in PROPS)))


if __name__ == "__main__":
    main()
