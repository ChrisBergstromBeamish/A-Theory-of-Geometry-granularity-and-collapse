# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for particle-tau-neutrino, from the rows
# below (each read off the page particle-tau-neutrino.html and its SPEC; nothing derived). Adapted from
# TR\docs\particle-electron\tools\make_json.py (the same schema, kept for the wave pass's merge) by
# BUILD-particle-tau-neutrino, 6 December 2026. Register ids checked against plan\OPEN_PROOFS_REGISTER.json as
# written by WAVE-PASS-6 (its rows' own "row" field). Run: python -I -B -X utf8 make_json.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "particle-tau-neutrino"
WRITTEN = ("Sunday 6 December 2026, 14:40 PST (by date), by BUILD-particle-tau-neutrino (build wave 7), from the page "
           "particle-tau-neutrino.html and its SPEC; nothing derived, no proof written (the author's hold on proofs "
           "until every wave is built)")

G3 = "Geometry; Granularity; Collapse"


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("PTN01", "3.1, C0; card c1",
       "tau_neutrino_instance: the substitution W = the nu_tau tag's observed preparations (production through a tau "
       "decay, tau- -> pi- nu_tau or a specified chain; detection n -> p with an outgoing tau- and its identified "
       "decay; census rows CEN-0019, CEN-0020 as constraints) into build_particle, exporting for each internal space "
       "its Form, the reading, the admission verdict, each constant's state, the reversal readings and the readings "
       "on M3 + M1; EN's card c1 at this tag, the same steps; its step (9) (the phase and E_* > 0 on MX-P05, MX-P06) "
       "holds only for the wholes read changing in flight (the OPERA wholes).",
       "tau_neutrino_instance", "to come",
       "C0 and the export of every point (the tag's row, cited by particle-w, particle-z)",
       "build_particle with its gaps closed (december, X-g, the export on M3 + M1, the anchors' rows); the author's "
       "yes by name (a worked example).",
       G3 + "; observations: census edition 5, CEN-0019, CEN-0020; III-47",
       "DERIVABLE (a substitution into a general statement)",
       "SPECIFIC: an instance; its general form is build_particle (R441), through EN's general form for the three "
       "tags", None),
    op("PTN02", "3.1, 7.1", "build_particle: the one general construction of which every particle document is an "
       "instance; its export carries the whole's readings on M3 + M1 beside the Forms'.",
       "BuildParticleOverview.build_particle", "to come (drafted with GAPs, checked)", "C0",
       "the bindings december; the joint GAP; the inventory GAP; the export on M3 + M1.",
       G3 + "; every row of the edition", "DERIVABLE", "yes", "R441"),
    op("PTN03", "3.1, 7.1 step 4", "X-g: one common preparation of the observed whole read on every space "
       "(build_particle's joint gap), for the tag as for every whole.", None, "owed derivation",
       "C0, C1: the seven readings belong to one prepared whole", "the history set of a whole and its restriction to "
       "each space.", "Collapse (the history set); Geometry (the restriction to each space)",
       "OBSERVATION decides (as the register holds it)", "yes", "R436"),
    op("PTN04", "3.1, 3.11, card c1", "december: the bindings of the construction's fixed inputs as Lean data (the "
       "eligible readings, their forward maps, the rows and anchor rows).", "BuildParticleOverview.december",
       "to come", "C0, C11", "the freeze of the bindings.", G3, "DERIVABLE", "yes", "R695"),
    op("PTN05", "7.1 step 8; card c1 step 9", "The export's readings on M3 + M1 for every whole (H, P, the path; for an "
       "observer in motion through moving_observer_reads), which the tag's phase needs.", None, "owed derivation",
       "C0, C7: the tag's phase is a reading on M3 + M1", "the export's statement on M3 + M1.",
       "Geometry (M3,1); Collapse (the history)", "DERIVABLE", "yes", "R702"),
    op("PTN06", "3.11, 7.10", "The edition's rows for every anchor: AN-1's holder, AN-2 (C), AN-3 (what small is).",
       "build_particle", "owed", "C11", "the anchors' rows; A7.", "Granularity (s = hbar); Geometry (lengths)",
       "OBSERVATION decides", "yes", "R698"),
    op("PTN07", "3.1, 3.5, 3.10", "select_form(a) on the five spaces where no Form is selected; on the electric and "
       "colour spaces sufficient, not unique.", None, "owed derivation (build-particle-overview c2)",
       "C0; the tag's complete geometry for C10", "a selector derivation for each space.",
       "Geometry; observations as constraints", "DERIVABLE (constraint-based) / OBSERVATION decides", "yes", "R102"),
    op("PTN08", "3.5", "The admission G_a on the colour, flavour, inertia, gravitational-coupling and charge-coupling "
       "spaces.", None, "owed derivation (object-granularity c6)", "C0, C5", "the turn each prepared packet makes on "
       "each space and the trip domain.", "Granularity; Geometry", "DERIVABLE", "yes", "R045"),
    op("PTN09", "3.4 (ii), 3.8, 3.10", "F.CLOCK.timelike: on the own-clock branch, a whole whose flavour reading changes "
       "in flight has positive elapsed own time over the flight, hence |V| < C and E_* > 0; at V -> C the own time "
       "goes to zero. For this tag it carries E_* > 0 for the OPERA wholes only.", "F.CLOCK.timelike",
       "owed (derived on the earlier Attributes page, a HINT until rebuilt; no Lean statement)",
       "C4 (E_* > 0 for the OPERA wholes), C8 (the chain), C10 (the fall line)",
       "the Lean statement on the branch of flight_phase (possibly one line from flight_phase's own-time formula: "
       "candidate insight 1).", "Geometry (the own clock); Granularity (the flavour store's admission); observation "
       "OPERA (S067DM1)", "DERIVABLE", "yes", "R499"),
    op("PTN10", "3.4, 3.7", "MX-P05's energy half (CS-P11, local special relativity at a place) and MX-P06 (the "
       "carried store has H_F = gamma E_F and zero momentum at rest): the joint check, whether the clock half is an "
       "instance of moving_observer_reads and whether anything on file carries H = gamma E_* for a carried store.",
       None, "owed derivation (UNTRACED premises)", "C4, C7: the tag's own clock and its phase",
       "a derivation of the carried store's clock (MX-P06) from the three objects.",
       "Geometry (M3,1 and the flavour space); Collapse (which clock a store keeps: central insight 11)",
       "DERIVABLE / JUST IS candidate (MX-P06 beside the author's hint of 30 November 2026)", "yes", "R500"),
    op("PTN11", "3.4, 3.7", "Whether SR-1 replaces the imported special relativity at a place (CS-P11) inside "
       "moving_observer_reads.", None, "owed derivation", "C4, C7", "SR-1's statements in their general form.",
       "Geometry (M3,1)", "DERIVABLE", "yes", "R113"),
    op("PTN12", "3.7; card c2", "flavour_phase_read_by_observer: for every path with f > 0 and |u| < C, every observer "
       "reads a carried blend's phase as Delta Phi_d(t) = d omega_1 tau(t), tau(t) = integral_0^t f/gamma dt'; at "
       "f = 1 and constant u, flight_phase; MX-P05 and MX-P06 as named hypotheses.",
       "flavour_phase_read_by_observer", "to come (held by space-flavour c5)", "C7",
       "the card stated at its holder after the derivation of the own time on a path.",
       "Geometry (M3,1, the clocks); observation OPERA's path", "DERIVABLE", "yes", "R468"),
    op("PTN13", "3.8; card c3", "opposite_bin_of_changing_tag: for every whole whose reading changes in flight, its "
       "opposite-helicity share on the branch s = -1 is positive at every finite H (a call chain: R499's step, then "
       "boosted_shares).", "opposite_bin_of_changing_tag", "to come (held by attr-handedness C10)", "C8",
       "card c2 and R499 first; P15(c) UNTRACED.", "Geometry (the spin doublet); Collapse (the transition's action, "
       "set aside)", "DERIVABLE", "yes", "R579"),
    op("PTN14", "3.6", "f1 tag_share_general: for every finite set S of lines and every rows s, b, the share |A_bs|^2 "
       "and when it is constant.", "tag_share_general", "to come (held by space-flavour)", "C6: a changing share "
       "needs at least two shared lines, in general form", "the card; its instances re-pointed.",
       "Geometry (the flavour space)", "DERIVABLE (pure mathematics)", "yes", "R494"),
    op("PTN15", "3.12; card c4", "charged_family (pattern-flavour c3), its class widened to every electric reading m, "
       "m = 0 included: which Form data can differ among the admitted wholes with readings (m, j), and the rest "
       "energies they admit; fixed on D_e, tested on D_mu and D_tau.", "charged_family",
       "to come (held by pattern-flavour)", "C12", "the card's derivation; at m = 0 a rest-energy reading of a "
       "neutral tag, none on file.", "Geometry (the Forms); Granularity (admission); observations (rest energies)",
       "DERIVABLE / OBSERVATION decides at m = 0", "yes", "R765"),
    op("PTN16", "3.10; card c5", "survival_read_by_observer (D-5): S_A(t) = S(integral_0^t f/gamma dt'), each share "
       "taken at the place of its collapse, for every path with f > 0 and |u| < C.", "survival_read_by_observer",
       "owed derivation (held by collapse-decay)", "C10: a survival read in motion",
       "D-5's derivation; no survival of this tag is read.", "Collapse (the share per collapse); Geometry (the clock "
       "on M3,1)", "DERIVABLE", "yes", "R690"),
    op("PTN17", "3.10", "OCCUPY: the wave is nonzero on every passing option that carries the parent's totals.", None,
       "owed (UNTRACED)", "C10: the converse of D-2", "a derivation of OCCUPY.", "Collapse; Granularity",
       "DERIVABLE or JUST IS candidate", "yes", "R099"),
    op("PTN18", "3.10; EN v8", "The tag's stability on its complete geometry: its separating options and their "
       "conserved totals, as D-2's instance.", None, "owed derivation", "C10",
       "the Forms on every space (R102) and the list of admitted wholes with their rest energies.",
       "Geometry; Granularity; Collapse (D-2)", "DERIVABLE", "SPECIFIC: an instance of D-2 (general form "
       "stable_iff_no_separating_option); the electron's like row is R788", None),
    op("PTN19", "3.9; EN v6", "What tells a neutrino tag from its partner for every observer (one pattern with two "
       "projections, or a signed reading that survives overtaking).", None, "not yet understood", "C9",
       "a sign-resolved preparation and reading; none for this tag is on file.", "Geometry (the reversal); "
       "observation (a sign-resolved tau neutrino sample)", "OBSERVATION decides", "yes", "R580"),
    op("PTN20", "7.1", "R-PROBE: how an outside probe registers an internal mode of a tagged whole.", None,
       "not yet understood", "C0 (inherited by every instance)", "the forward map from a registration to a mode.",
       "Collapse (what a registration reads); Geometry (the forward map)", "candidate (one property of the Collapse, "
       "central insight 25)", "yes", "R710"),
    op("PTN21", "3.11, 7.10", "A7 (THIRD-ANCHOR): which vibration is registered as the third anchor, or every length "
       "a comparison for now.", None, "the author's question, already asked", "C11", "the author's choice of an "
       "anchor; on file this tag gives only S066MNT, which registers no vibration.", "Granularity (what small is); "
       "observation", "OBSERVATION decides / the author's word", "yes", "R668"),
    op("PTN22", "3.2", "TRIP-PHASE: one trip of a wave round its internal turn multiplies it by its return times "
       "exp(i action / hbar).", None, "owed derivation (UNTRACED)", "C2: a wave exists exactly when the whole-turn "
       "test passes", "its derivation from the Geometry.", "Granularity (the trips' phase); Geometry (the turn)",
       "DERIVABLE", "yes", "R426"),
    op("PTN23", "3.10", "DAUGHTER-PARTITION and DAUGHTER-READ: each outgoing mode of a collapse belongs to one outgoing "
       "whole, whose reading is the sum over its modes.", None, "owed (UNTRACED)", "C10: each tau channel that "
       "produces the tag keeps the parent's totals in its daughters' readings", "a derivation of the outgoing "
       "wholes' grouping.", "Collapse (which wholes leave a collapse, central insight 46)",
       "JUST IS candidate or DERIVABLE", "yes", "R661"),
    op("PTN24", "3.2, 3.4, 3.6, 3.10 (a1, a2)", "Every S066 and S067 value used on the page read again on the listing's "
       "pages (the S066 text layer shifts columns; the S067 PDF is not on file), with DAVIDSON 1991's and BABU 1994's "
       "confidence levels, and the tau's threshold and endpoint readings at full digits for the joint constraint.",
       None, "owed (data)", "C2, C4, C6, C10 (each value at its source)", "the listing PDFs read row by row.",
       "observations", "OBSERVATION decides", "yes", None),
    op("PTN25", "3.4, E4", "The pair (D_tau, d_nu_tau) member by member: what fixes each apart from the other; on file "
       "only the joint constraint (the endpoint readings with 'Result assumes m nu = 0' and S066MNT).", None,
       "not yet understood", "C4", "the threshold readings against the endpoint readings at full digits (PTN24), and "
       "a reading of the tag's rest energy that does not take D_tau at its label.",
       "observations (S035M, S066MNT); Geometry (the inertia store)", "OBSERVATION decides", "yes", None),
    op("PTN26", "3.4, 7.3", "Whether a whole prepared through this tag at production is read to change in flight "
       "(a reading at a second distance), on which EN 3.4 (ii)'s E_* > 0, c3's chain and the fall line for those "
       "wholes depend.", None, "not yet understood", "C4, C8, C10 for the wholes this tag prepares",
       "an observation: none on file.", "observation; Geometry (the flavour space)", "OBSERVATION decides", "yes", None),
    op("PTN27", "3.8", "P15(c): the electron's response used for a neutrino (inside attr-handedness 3.8 (ii)).", None,
       "owed (UNTRACED)", "C8", "a derivation of the tag's response on the spin doublet.", "Geometry (the spin "
       "doublet); Collapse (what a decay's Collapse reads, set aside)", "DERIVABLE", "yes", None),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"doc": DOC, "object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    pr("Collapse", "workings-out-of-scope", "The Collapse occurs; which outcome a source or a detector registers, and "
       "how the daughters are assembled, is out of scope and never enters the page.", "JUST IS (registry 2.1)",
       "3.10, 7.11 d1", None, "C01"),
    pr("Collapse", "keeps-every-total", "Every collapse keeps every total A3 declares conserved (A3 item 5), at the "
       "input that collapses: each listed tau channel is one relation among its members' charges, and each keeps the "
       "parent's totals.", "DERIVED (collapse_keeps_of_conservation, with ROLLS-OCCUR)", "3.2, 3.10", None, "C02"),
    pr("Collapse", "rolls-occur", "A roll the dice allow occurs at the input that collapses.", "JUST IS candidate "
       "(registry 2.1)", "3.2, 3.10", None, "C03"),
    pr("Collapse", "kept-on-every-history", "Every conserved total is kept on every finite history of phase steps and "
       "occurring steps (the encounter n -> p tau- closed below its threshold).", "DERIVED in scratch "
       "(history_total_kept, checked)", "3.10", "R214", "C53"),
    pr("Collapse", "daughters-keep-parent", "Every grouping of an outcome into daughters keeps every conserved reading "
       "of the parent (D-6).", "DERIVED in scratch (decay_totals_of_conservation, checked), on DAUGHTER-PARTITION and "
       "DAUGHTER-READ (UNTRACED)", "3.10", "R661", "C45"),
    pr("Collapse", "outgoing-wholes", "Which wholes leave a collapse, given the input whole: under every production "
       "share of the tag (the tau's channels).", "NOT YET UNDERSTOOD (central insight 46)", "3.10", "R661", "C54"),
    pr("Collapse", "stability-by-totals", "Stable exactly when no passing separating option carries the parent's "
       "totals, on OCCUPY.", "DERIVED in scratch (stable_iff_no_separating_option, checked); OCCUPY NOT YET "
       "UNDERSTOOD", "3.10", "R099", "C32"),
    pr("Collapse", "which-flavour-reading-it-changes", "Which signed readings of the flavour space a collapse changes; "
       "free motion keeps all of them, so an observed change of a tag reading that is not a share's beat needs "
       "something other than that motion.", "NOT YET UNDERSTOOD (central insight 24)", "3.6, 7.3", "R487", "C41"),
    pr("Collapse", "what-a-registration-reads", "What a detection registers of a tagged whole (R-PROBE): which reading "
       "of the tag a registration of an outgoing tau reads.", "NOT YET UNDERSTOOD (central insight 25)", "3.1, 3.6",
       "R710", "C29"),
    pr("Collapse", "which-clock-a-store-keeps", "Whether the flavour store keeps the whole's own clock (MX-P06), on "
       "which the tag's phase and its E_* > 0 rest.", "NOT YET UNDERSTOOD (UNTRACED; the author's hint of 30 "
       "November 2026 beside it)", "3.4, 3.7", "R500", "C31"),
    pr("Collapse", "transition-action-read", "Which boost action a decay's Collapse reads (ODD-SHARE), behind the "
       "tau's decay readings and the tag's handedness.", "NOT YET UNDERSTOOD (set aside with the weak mechanism)",
       "3.8", "R693", "C55"),
    pr("Collapse", "partner-separation", "What a collapse registers that tells the tag from its partner for every "
       "observer.", "NOT YET UNDERSTOOD", "3.9", "R580", None),
    pr("Granularity", "whole-turn-test", "A reading has a wave exactly when one trip round its turn is a whole number "
       "of steps s = hbar: the charge 0 passes.", "DERIVED on the standing-wave axiom (AXIOM)", "3.2", None, "G01"),
    pr("Granularity", "one-unit-every-space", "One unit s = hbar on every internal space.", "JUST IS (registry 3.1: "
       "OBSERVED, used as an anchor)", "3.2, 3.3", None, "G03"),
    pr("Granularity", "trip-phase", "One trip multiplies the wave by its return times exp(i action / hbar).",
       "UNTRACED (DERIVABLE)", "3.2", "R426", None),
    pr("Granularity", "admission-five-spaces", "The admission on the colour, flavour, inertia, gravitational-coupling "
       "and charge-coupling spaces.", "NOT YET UNDERSTOOD (MISSING)", "3.5", "R045", "G11"),
    pr("Granularity", "what-small-is", "One registered vibration names the least length (A7); the tag's bound "
       "registers none.", "JUST IS candidate (registry 3.3, not yet registered)", "3.11", "R668", "G45"),
    pr("Granularity", "admitted-wholes-at-m0", "Which whole waves are admitted at charge 0 and spin 1/2, and at which "
       "rest energies (the family card at m = 0).", "NOT YET UNDERSTOOD", "3.12", "R765", "G34"),
    pr("Granularity", "flavour-store-floor", "The floor of a store's energy under the tag's effective bound "
       "(neutrino_effective's K/r ≤ D_i), on CAP and SPIN-TAG.", "DERIVED as mathematics (neutrino_effective); CAP, "
       "SPIN-TAG UNTRACED", "3.4", None, "G08"),
    pr("Geometry", "seven-spaces", "M3,1 and seven internal spaces, one per attribute; '+' claims no product; the "
       "angle between two spaces is not yet defined.", "JUST IS (registry 1.0 to 1.7; axiom A2)", "3.1, Section 1",
       None, "Y02"),
    pr("Geometry", "forms-selected", "A Form on each space: sufficient, not unique, on K_Q and K_C; none selected on "
       "the other five.", "NOT YET UNDERSTOOD for five spaces", "3.1, 3.5", "R102", "Y07"),
    pr("Geometry", "flavour-free-evolution", "On the flavour space every share of a free state returns at T_F, and a "
       "share on one shared line is constant: a changing share needs at least two shared lines.", "DERIVED "
       "(flavour_period_iff, single_line_constant; f1 to come)", "3.6", "R494", "Y12"),
    pr("Geometry", "clock-is-the-body's", "Each internal wave keeps the clock of the whole that carries it; an "
       "observer in any motion below C has the rate f/gamma; parts at P and Q share a clock exactly when the integral "
       "of f . dr between them is zero.", "DERIVED (moving_observer_reads, reviewed; same_clock_iff_fdr_integral_zero)",
       "3.7", None, "Y15"),
    pr("Geometry", "carried-branch", "On the carried branch g = sqrt(1 - V^2/C^2) and the beat phase is "
       "d omega_1 l E_*/(C^2 p) exactly.", "DERIVED on MX-P05 and MX-P06 (carried_flavour_clock, flight_phase)",
       "3.4", "R500", "Y16"),
    pr("Geometry", "own-time-on-a-path", "Every observer reads a carried blend's phase through the integral of f/gamma "
       "along its path.", "to state (card c2, R468)", "3.7", "R468", "Y17"),
    pr("Geometry", "empty-inertia-store", "An empty inertia store supplies no moving packet of finite energy and no "
       "rest energy: a daughter of zero rest energy lies outside the construction's class.", "DERIVED on the earlier "
       "page on P7 (cited at attr-handedness 3.8 (i))", "3.4, E4", None, "Y49"),
    pr("Geometry", "reversal", "AS-E02's reversal on the seven Forms squares to one, reverses Q and keeps every "
       "store's energy; six readings.", "DERIVED on AS-P03 to AS-P09, AS-P14 (UNTRACED)", "3.9", None, "Y38"),
    pr("Geometry", "fall", "Every carrier let go on a platform accelerates at -C^2 grad ln f, its amount of energy not "
       "entering: for this tag shown only for the OPERA wholes (E_* > 0).", "DERIVED (Document 6, 3.5 (ii), (iv))",
       "3.10", None, "Y25"),
    pr("Geometry", "forward-map", "A forward map from a wave on a space the census cannot read to an instrument "
       "reading.", "NOT YET UNDERSTOOD (central insight 41)", "3.5", "R710", "Y61"),
    pr("Geometry", "constants-of-each-form", "The tag's rows fix no constant of any Form.", "DERIVED (free: the "
       "constants procedure)", "3.11", None, "Y14"),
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
