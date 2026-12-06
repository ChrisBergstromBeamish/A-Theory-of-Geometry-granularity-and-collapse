# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for particle-electron-neutrino, from the
# rows below (each read off the page particle-electron-neutrino.html and its SPEC; nothing derived). Adapted from
# particle-electron's by BUILD-particle-electron-neutrino, 6 December 2026. Run: python -I -B -X utf8 make_json.py
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "particle-electron-neutrino"
WRITTEN = ("Sunday 6 December 2026, 14:35 PST (by date), by BUILD-particle-electron-neutrino (build wave 7), from the "
           "page particle-electron-neutrino.html and its SPEC; nothing derived, no proof written (the author's hold on "
           "proofs until every wave is built)")

G3 = "Geometry; Granularity; Collapse"


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("PEN01", "3.1, C0; card c1",
       "electron_neutrino_instance: the substitution W = the nu_e tag's observed preparations (selected at production "
       "and at detection; census rows CEN-0015, CEN-0016 as constraints) into build_particle, exporting for each "
       "internal space its Form, the reading, the admission verdict, each constant's state, the reversal readings and "
       "the readings on M3 + M1; steps: electric_return and lattice_iff at q = 0 with only_zero_under_one_step on the "
       "bounds, spin_projection at j = 1/2 (an IMPORT assignment), the inertia cell NO-READING, the five NO-READING "
       "certificates, constants_procedure, the reversal readings, flight_phase and card c2 with MX-P05 and MX-P06 as "
       "named hypotheses.",
       "electron_neutrino_instance", "to come",
       "C0 and the export of every point (the tag's row; 'For the series', cited by particle-muon-neutrino, "
       "particle-tau-neutrino, particle-w, particle-z)",
       "build_particle with its gaps closed and its export on M3 + M1 (P1); card c2; the author's yes by name (a "
       "worked example).",
       G3 + "; observations: census edition 5, CEN-0015, CEN-0016; III-47's selections",
       "DERIVABLE (a substitution into a general statement)",
       "SPECIFIC: an instance; its general form is build_particle (R441), on file as a checked draft", None),
    op("PEN02", "3.1, 7.1", "build_particle: the one general construction of which every particle document is an "
       "instance (build-particle-overview c1).", "BuildParticleOverview.build_particle",
       "to come (drafted with GAPs, checked)", "C0", "the bindings december; the joint GAP; the inventory GAP; the "
       "correction round.", G3, "DERIVABLE", "yes", "R441"),
    op("PEN03", "3.1, 7.1 step 4", "X-g: one common preparation of the observed whole read on every space "
       "(build_particle's joint gap); for the tag, that the whole selected at production and the whole selected at "
       "detection are one standing wave between the ends.", None, "owed derivation (particle-standing-waves)",
       "C0, C1", "the history set of a whole and its restriction to each space.", "Collapse (the history set); "
       "Geometry (the restriction to each space)", "OBSERVATION decides (as the register holds it)", "yes", "R436"),
    op("PEN04", "7.1 step 8; card c1 step 9", "The export's readings on M3 + M1 for every whole (SA-5's (H, P), the "
       "own clock f/gamma, the path), without which the tag's phase has no clock.", None,
       "owed derivation (build-particle-overview, queue P1)", "C0, C4, C7", "the export's M3 + M1 part.",
       "Geometry (M3,1); Collapse (momentum, MOMENTUM-1)", "DERIVABLE", "yes", "R702"),
    op("PEN05", "3.4 (ii); C4", "F.CLOCK.timelike: on the own-clock branch, a whole whose flavour reading changes in "
       "flight has positive elapsed own time over the flight, hence |V| < C and a positive rest energy E_* > 0; at "
       "V -> C the own time goes to zero. Today: conditionally constructed in III-50 and derived on the earlier "
       "Attributes page section 3.18 (hints until rebuilt); BLOCKED on the claims page.", None,
       "owed derivation (space-flavour, inside card c5)", "C4, C8, C10, C12 (every use of E_* > 0)",
       "the rebuilt derivation in the general case (every whole whose reading changes in flight) and its Lean.",
       "Geometry (the whole's clock, M3,1); Granularity (the flavour modes); observations: the changing tags",
       "DERIVABLE", "yes", "R499"),
    op("PEN06", "3.4 (ii)", "The converse of carried_flavour_clock: g(V) = sqrt(1 - V^2/C^2) gives H_F = gamma E_F "
       "and zero momentum at rest.", None, "owed derivation (space-flavour 7.6)", "C4",
       "a Lean statement of the converse.", "Geometry (the whole's clock)", "DERIVABLE", "yes", "R498"),
    op("PEN07", "3.7; card c2", "flavour_phase_read_by_observer: for every path with f > 0 and |u| < C, on the carried "
       "branch with MX-P05 and MX-P06 as named hypotheses, Delta Phi_d(t) = d omega_F tau(t), tau(t) = integral_0^t "
       "f/gamma dt'; at f = 1 and constant u, flight_phase.", "flavour_phase_read_by_observer",
       "to come (held by space-flavour, its c5)", "C7; the clock of C4 for every observer",
       "the statement at its holder; a substitution into moving_observer_reads, the own time as the integral, "
       "flight_phase (no new proof if so, G2).", "Geometry (the clock rate f on M3,1); observations: none",
       "DERIVABLE", "yes", "R468"),
    op("PEN08", "3.4, 3.7 (hypotheses)", "MX-P06 (WHOLE-CLOCK): the carried flavour store has H_F = gamma E_F and zero "
       "momentum at rest, i.e. every internal wave of a whole keeps the whole's clock (a3, DT-5 on K_F).", None,
       "owed derivation (object-geometry)", "C4, C7, C8, C10", "a derivation from the Geometry (the author's hint "
       "of 30 November 2026 beside it).", "Geometry (central insight 11)", "DERIVABLE", "yes", "R097"),
    op("PEN09", "3.4 (hypotheses)", "a2, the joint check: MX-P05's clock half is an instance of moving_observer_reads "
       "(f_O = f/gamma); and whether anything on file carries H = gamma E_* for an energy carried by the moving "
       "whole (its energy half, CS-P11 reduced).", None, "owed derivation (space-flavour, attr-mixing)", "C4",
       "the check itself; REV-12's finding 1 may already carry the energy half (attr-mixing candidate 1).",
       "Geometry (M3,1); Collapse (momentum)", "DERIVABLE", "yes", "R500"),
    op("PEN10", "3.6 (G) (i)", "f1 tag_share_general: for every finite set S of positive lines and rows s, b, "
       "|A_bs(tau)|^2 = sum over m, n in S of conj(b_m) s_m b_n conj(s_n) e^{-i(m-n) Omega_F tau}; constant exactly "
       "when every gap's sum is zero.", "tag_share_general", "to come (space-flavour)", "C6",
       "the statement for every finite S (single_line_constant gives one line only).", "Geometry (the flavour Form); "
       "Collapse (MX-P03, MX-P04: event numbers as squared comparisons)", "DERIVABLE", "yes", "R494"),
    op("PEN11", "3.6 (I)", "The re-audit of Pilot.Closed.F_PREP_neutrino (repair round): the four windows computed "
       "from the listed values; its general statement pattern-flavour 3.9.", "Pilot.Closed.F_PREP_neutrino",
       "proved, public; repair round, re-audit pending", "C6", "the re-audit (pattern-flavour a3, a10).",
       "observations: S067DM3, S067DM1", "DERIVABLE (an audit)", "SPECIFIC; general form pattern-flavour 3.9", None),
    op("PEN12", "3.8; card c3", "opposite_bin_of_changing_tag (a call chain): for every whole whose reading changes "
       "in flight, its opposite-helicity share on the branch s = -1 is positive at every finite H (3.11 (iii) gives "
       "E_* > 0; C5 (iv) boosted_shares; mirror_contrast).", "opposite_bin_of_changing_tag",
       "to come (held by attr-handedness, its C10)", "C8", "card c2 and F.CLOCK.timelike first; P15(c).",
       "Geometry (the spin doublet, M3,1's clock); Collapse (the branch a decay reads, set aside)", "DERIVABLE",
       "yes", "R579"),
    op("PEN13", "3.8 (hypotheses)", "P15(c): the electron's spin response used for a neutrino.", None,
       "UNTRACED", "C8: the opposite share is the neutrino's", "a derivation or an observation for a neutral tag.",
       "Geometry (the spin Form); Granularity (what turns a packet's axes, G36)", "DERIVABLE or OBSERVATION decides",
       "yes", None),
    op("PEN14", "3.9; v6", "What tells nu_e from nubar_e for every observer (one pattern with two projections, or a "
       "signed reading that survives overtaking).", None, "not yet understood", "C9",
       "two preparations equal in every built reading and different in a measured one.", "Geometry (the reversal, "
       "Y38, Y40); observations: the sign-specific receipts", "OBSERVATION decides", "yes", "R580"),
    op("PEN15", "3.2; v1", "R-PROBE for the tag: which neutral electric wave the tag holds (the empty wave, an occupied "
       "neutral line, or two modes (J, -J)); how an outside probe registers an internal mode of a tagged whole.", None,
       "not yet understood", "C2 (the instance's wave)", "a registration that reads a tagged whole's internal mode.",
       "Collapse (what a registration reads, C29); Geometry (the forward map, Y61)", "OBSERVATION decides", "yes",
       "R710"),
    op("PEN16", "3.12; card c4", "charged_family: for every electric reading m (m = 0 included) and spin j, which Form "
       "data can differ among the admitted wholes with readings (m, j), and the rest energies they admit.",
       "charged_family", "to come (held by pattern-flavour, its c3)", "C12", "T1 at its holder.", G3,
       "DERIVABLE", "yes", None),
    op("PEN17", "3.10; card c5", "survival_read_by_observer (D-5): a whole's survival read by every observer on the "
       "own time along its path.", "survival_read_by_observer", "to come (held by collapse-decay)", "C10; C7's own "
       "time as a definition", "the statement at its holder.", "Collapse (D-1 on the own clock); Geometry (the clock)",
       "DERIVABLE", "yes", None),
    op("PEN18", "3.10", "OCCUPY: the wave is nonzero on every passing option that carries the parent's totals (for the "
       "converse of D-2).", None, "UNTRACED (collapse-decay)", "C10", "a derivation of OCCUPY.",
       "Collapse; Granularity", "DERIVABLE or JUST IS candidate", "yes", "R099"),
    op("PEN19", "3.5, 3.6, 7.1 step 2", "select_form on the spaces where no Form is selected (K_F among them): the "
       "flavour Form P1 to P3, P6.", None, "owed derivation (build-particle-overview c2)", "C0, C6",
       "a selector derivation for each space.", "Geometry; observations as constraints",
       "DERIVABLE (constraint-based) / OBSERVATION decides", "yes", "R102"),
    op("PEN20", "3.5", "The admission G_a on the colour, flavour, inertia, gravitational-coupling and charge-coupling "
       "spaces.", None, "owed derivation (object-granularity c6)", "C0, C5", "the turn and the trip domain on each "
       "space.", "Granularity; Geometry", "DERIVABLE", "yes", "R045"),
    op("PEN21", "3.2 (hypotheses)", "TRIP-PHASE: one trip multiplies the wave by return * exp(i action / hbar).", None,
       "UNTRACED", "C2", "its derivation from the Geometry.", "Granularity (the trips' phase); Geometry (the turn)",
       "DERIVABLE", "yes", "R426"),
    op("PEN22", "3.2 (G)", "attr-mixing c1: every separable motion keeps each modal circulation; for the neutral "
       "preparation (J, -J), the reversal rate under every motion acting mode by mode is exactly zero.",
       "separable_motion_keeps_each_circulation", "to come (attr-mixing)", "C2 (the neutral preparations)",
       "the card at its holder.", "Geometry (Y55)", "DERIVABLE", "yes", "R599"),
    op("PEN23", "3.6 (G) (iii)", "attr-mixing c7: a reversed difference needs three modes in a closed table.",
       "reverse_difference_identity", "to come (attr-mixing)", "C6", "the card at its holder.",
       "Geometry (the flavour Form)", "DERIVABLE", "yes", "R606"),
    op("PEN24", "3.4; v2", "How the tag's rest energy E_* divides among its stores (the allocation), each entered once.",
       None, "not yet understood", "C4 (no value; its division)", "an ownership map and an allocation, or a "
       "reading of a store apart from the others.", "Collapse (C30); Geometry (Y49)", "OBSERVATION decides", "yes",
       "R724"),
    op("PEN25", "3.7; v5", "What matter along the path does to a tag (the day-night asymmetry; the solar rows): a "
       "drive of space-flavour 3.10's class, its profile.", None, "not yet understood", "C7 (paths through matter)",
       "the drive's profile on the flavour space.", "Geometry (the drive on K_F); observations: S067SDN, the solar rows",
       "DERIVABLE / OBSERVATION decides", "yes", None),
    op("PEN26", "3.8; v7", "ODD-SHARE and T-ACTION: which preparations and options give the hand b != 0, and how time "
       "reversal acts on the internal branch (set aside with the weak mechanism).", None,
       "not yet understood (set aside)", "C8 (the hand as a reading of the transition)", "set aside by the author's "
       "word (the weak mechanism).", "Collapse (C55); Geometry (Y54)", "JUST IS candidate", "yes", "R693"),
    op("PEN27", "3.10; v9", "A neutral whole's magnetic response (the moment bound S066MGM as a constraint on it).",
       None, "not yet understood", "C10 (the moment bound)", "a construction of a neutral whole's response.",
       "Geometry (P7, P8); Granularity (G36)", "DERIVABLE", "yes", "R528"),
    op("PEN28", "3.11; 7.10", "A7: which vibration is registered as the third anchor, or every length a ratio for now.",
       None, "the author's question (already asked)", "C11", "the author's word.", "Granularity (G45); observations",
       "OBSERVATION decides", "yes", "R668"),
    op("PEN29", "3.7 (hypotheses)", "Whether SR-1 replaces the imported special relativity at a place (CS-P11) inside "
       "moving_observer_reads.", None, "owed derivation", "C7 (f/gamma on A3 with the anchor only)",
       "the replacement in every direction (A-1e, L-1e carry the converse).", "Geometry (Y44)", "DERIVABLE", "yes",
       "R113"),
    op("PEN30", "3.2, 3.4, 3.6, 3.9 (list (a) a1, a2)", "Every listed value read again at its source with every "
       "printed digit and uncertainty: CEN-0015, CEN-0016 by script; S066, S067, S007 on the listing's PDF; AKER "
       "2025A, ALPERT 2025, ABDUL-KARIM 2025, CAPRINI 2005, GERDA 2020, Daya Bay 2012, T2K 2014, KamLAND.", None,
       "owed (a data pass; joined with attr-mixing a5)", "C2, C4, C6, C9 (the instances)", "the sources read.",
       "observations", "OBSERVATION (sources)", "yes", None),
    op("PEN31", "3.6 (hypotheses)", "MX-P03, MX-P04: registered comparisons and event numbers as squared comparisons "
       "(the general form of wf-born-rule C1, C2).", None, "UNTRACED", "C6 (the detected share)",
       "a derivation from the Collapse's odds.", "Collapse (C11, C40)", "DERIVABLE", "yes", None),
    op("PEN32", "3.6, 3.12; v3", "Which source and detector rows each tag makes on K_F, and which lines it shares "
       "(FL1b; pattern-flavour n1, n2).", None, "not yet understood", "C6, C12", "a registration of the rows, or a "
       "derivation of the admission on K_F.", "Granularity (G11); Collapse (C41); Geometry (K_F)",
       "OBSERVATION decides", "yes", None),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"doc": DOC, "object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    pr("Collapse", "workings-out-of-scope", "How the Collapse works (which outcome a source or a detector registers, "
       "how the daughters are assembled) is out of scope; only what is needed of it is recorded.",
       "JUST IS (the author, 1 December 2026; registry 2.1)", "3.1, 3.10, 7.3", None, "C01"),
    pr("Collapse", "keeps-every-total", "Every conserved total is kept on every outcome of positive odds, with "
       "ROLLS-OCCUR at the input that collapses.", "DERIVED (collapse_keeps_of_conservation, reviewed)",
       "3.10, E6", None, "C02"),
    pr("Collapse", "rolls-occur", "A roll occurs at the parent's own wave.", "JUST IS candidate (registry 2.1)",
       "3.10", None, "C03"),
    pr("Collapse", "stability-by-totals", "A whole is stable exactly when no passing separating option carries its "
       "totals (with OCCUPY).", "DERIVED in scratch (stable_iff_no_separating_option, checked draft)", "3.10",
       "R224", "C32"),
    pr("Collapse", "occupy", "The wave is nonzero on every passing option that carries the parent's totals.",
       "NOT YET UNDERSTOOD (UNTRACED)", "3.10", "R099", "C32"),
    pr("Collapse", "what-a-registration-reads", "What a detector's registration reads of a tagged whole's internal "
       "mode (R-PROBE): which neutral wave the tag holds.", "NOT YET UNDERSTOOD", "3.2 (v1), 3.9", "R710", "C29"),
    pr("Collapse", "event-numbers-from-squares", "Registered event numbers as squared comparisons of the source and "
       "detector rows (MX-P03, MX-P04).", "NOT YET UNDERSTOOD (UNTRACED; candidate: the general form of wf-born-rule "
       "C1, C2)", "3.6", None, "C40"),
    pr("Collapse", "which-flavour-readings-it-changes", "Which signed readings of the flavour space a collapse keeps "
       "and which it changes (free motion keeps them all).", "NOT YET UNDERSTOOD (central insight 24)", "3.6, 3.9, 3.12",
       "R487", "C41"),
    pr("Collapse", "a-whole-reading-changes-only-at-a-collapse", "A whole's reading changes only at a collapse; the "
       "tag's change in flight is a free beat of a blend that the source made, not a change of its modal energies.",
       "candidate (free motion keeps every modal energy: F_WAVE_modalE, repair round; single_line_constant)",
       "3.6, 3.7", None, "C23"),
    pr("Collapse", "action-read-in-a-decay", "Which boost action, and which odd share b, a decay's Collapse reads "
       "(ODD-SHARE), with T-ACTION.", "NOT YET UNDERSTOOD (set aside with the weak mechanism)", "3.8", "R693", "C55"),
    pr("Collapse", "rest-energy-allocation", "How a whole's rest energy is allocated among its stores.",
       "NOT YET UNDERSTOOD", "3.4 (v2)", "R724", "C30"),
    pr("Collapse", "momentum-from-collapse-and-granularity", "Linear and angular momentum come from the Collapse and "
       "Granularity (MOMENTUM-1); here inside MX-P05 and the Goldhaber chain.", "candidate (MOMENTUM-1; A3-M "
       "UNTRACED)", "3.3, 3.4", "R022", "C16"),
    pr("Granularity", "whole-turn-test", "A wave exists on a space exactly when one trip returns it, i.e. when the "
       "action of the turn is a whole number of steps s = hbar.", "AXIOM, with wave_exists_iff_wholeTurn (proved)",
       "3.2, 3.3", None, "G02"),
    pr("Granularity", "unit-hbar", "One unit s = hbar on every internal space.", "OBSERVATION (AN-1)", "3.2, 3.11",
       None, "G03"),
    pr("Granularity", "a-bound-below-one-step-selects-zero", "Below one step the only whole reading is 0.",
       "DERIVED (only_zero_under_one_step)", "3.2", None, "G06"),
    pr("Granularity", "admission-five-spaces", "The admission on the colour, flavour, inertia, gravitational-coupling "
       "and charge-coupling spaces.", "NOT YET UNDERSTOOD", "3.5", "R045", "G11"),
    pr("Granularity", "trip-phase", "One trip multiplies the wave by its return times exp(i action / hbar).",
       "NOT YET UNDERSTOOD (UNTRACED)", "3.2", "R426", "G09"),
    pr("Granularity", "fixes-E-over-omega-not-E", "Granularity fixes E/omega, not E: a fringe fixes d E_* omega_F, "
       "not its factors.", "DERIVED in part (flight_inverse); the statement over every space a candidate",
       "3.4 (iii), 3.11", None, "G43"),
    pr("Granularity", "what-small-is", "One registered vibration names the least length (A7).",
       "NOT YET UNDERSTOOD (the author's question)", "3.11", "R668", "G45"),
    pr("Granularity", "what-turns-a-packets-axes", "What turns a moving packet's axes (behind P15(c) and P8).",
       "NOT YET UNDERSTOOD", "3.8, 3.10", None, "G36"),
    pr("Granularity", "flavour-rows-and-shared-lines", "Which flavour lines a tag's source and detector rows "
       "occupy and share.", "NOT YET UNDERSTOOD", "3.6, 3.12 (v3)", None, "G11"),
    pr("Geometry", "the-whole's-clock", "Every internal wave of a whole keeps the whole's clock (MX-P06, DT-5 on "
       "K_F): the carried store has H_F = gamma E_F and zero momentum at rest.", "NOT YET UNDERSTOOD (UNTRACED; "
       "central insight 11's owed part)", "3.4, 3.7, 3.8, 3.10", "R097", "Y16"),
    pr("Geometry", "observer-in-motion-reads-f-over-gamma", "An observer in motion reads the clock rate f/gamma and "
       "every amount at gamma times the platform's reading.", "DERIVED (moving_observer_reads, reviewed REV-12; "
       "CS-P11 IMPORT reduced)", "3.4, 3.7", "R113", "Y44"),
    pr("Geometry", "one-clock-iff-fdr-zero", "Parts at two places run on one clock exactly when the integral of "
       "f . dr between them is zero; f = 1 at infinity or where that integral from there is zero.",
       "DERIVED (same_clock_iff_fdr_integral_zero, reviewed)", "3.7, E2", None, "Y17"),
    pr("Geometry", "own-time-vanishes-at-C", "On the carried branch the own time of a flight goes to zero as V goes "
       "to C, so a reading that changes in flight needs E_* > 0.", "the limit DERIVED (attr-mixing 3.2); the step "
       "F.CLOCK.timelike owed (hints on file)", "3.4, 3.8, 3.10, 3.12", "R499", "Y19"),
    pr("Geometry", "flavour-form", "The flavour Form: the interval with fixed ends, its modes at whole multiples of "
       "omega_F.", "NOT YET UNDERSTOOD (no Form selected on K_F; P1 to P3, P6 UNTRACED)", "3.6", "R102", "Y07"),
    pr("Geometry", "free-evolution-keeps-modal-energies", "Free evolution keeps each modal energy; one shared line "
       "gives a constant share.", "DERIVED (single_line_constant; F_WAVE_modalE in repair round)", "3.6", None,
       "Y12"),
    pr("Geometry", "separable-motions-keep-circulations", "Separable motions keep each modal circulation: the "
       "neutral pair (J, -J) never reverses under motion acting mode by mode.", "DERIVED on the earlier page; card "
       "to come (attr-mixing c1)", "3.2", "R599", "Y55"),
    pr("Geometry", "exact-reversal", "AS-E02's reversal reverses Q and keeps every store's energy; which of the six "
       "readings is physical is not yet understood.", "DERIVED on AS-P03 to AS-P09, AS-P14 (UNTRACED premises)",
       "3.9", "R460", "Y38"),
    pr("Geometry", "fall-from-the-clocks", "Every carrier of energy let go on a platform accelerates at -C^2 grad ln f.",
       "DERIVED (Document 6, 3.5 (ii), (iv))", "3.10, E7", None, "Y25"),
    pr("Geometry", "constants-of-each-form", "The tag's rows fix no constant of any Form; a fringe would fix one "
       "product only.", "DERIVED (constants_procedure; flight_inverse)", "3.11", None, "Y14"),
    pr("Geometry", "matter-drive-on-K_F", "What matter along the path does to a carried flavour blend.",
       "NOT YET UNDERSTOOD", "3.7 (v5)", None, "Y22"),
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
