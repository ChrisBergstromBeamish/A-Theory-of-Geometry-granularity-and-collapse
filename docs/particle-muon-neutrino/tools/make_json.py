# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for particle-muon-neutrino, from the rows
# below (each read off the page particle-muon-neutrino.html and its SPEC; nothing derived). Written in the form of
# TR\docs\particle-electron\tools\make_json.py (same fields) by BUILD-particle-muon-neutrino, 6 December 2026.
# Run: python -I -B -X utf8 make_json.py
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "particle-muon-neutrino"
WRITTEN = ("Sunday 6 December 2026, 14:37 PST (by date), by BUILD-particle-muon-neutrino (build wave 7), from the page "
           "particle-muon-neutrino.html and its SPEC; nothing derived, no proof written (the author's hold on proofs "
           "until every wave is built)")

G3 = "Geometry; Granularity; Collapse"


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("PMN01", "3.1, C0; card c1",
       "muon_neutrino_instance: the substitution W = the nu_mu tag's observed preparations (production pi+ -> mu+ "
       "nu_mu at rest and in flight, mu- -> e- nubar_e nu_mu; detection n -> p with an outgoing mu-; census row "
       "CEN-0017 as a constraint) into build_particle, exporting for each internal space its Form, the reading, the "
       "admission verdict, each constant's state, the reversal readings and the readings on M3 + M1; steps: "
       "electric_return and lattice_iff at q = 0 with only_zero_under_one_step, spin_projection at j = 1/2 (IMPORT "
       "assignment), the inertia cell NO-READING, the five NO-READING certificates, constants_procedure, the reversal "
       "readings, flight_phase and card c2 under MX-P05 and MX-P06 as named hypotheses.",
       "muon_neutrino_instance", "to come",
       "C0 and the export of every point (the tag's row, cited by particle-w and particle-z)",
       "build_particle with its gaps closed (december, X-g, the anchors' rows) and its export on M3 + M1 (queue P1); "
       "the author's yes by name (a worked example).",
       G3 + "; observations: census edition 5, CEN-0017, CEN-0018",
       "DERIVABLE (a substitution into a general statement)",
       "SPECIFIC: an instance; its general form is build_particle (R441); on file it adds no statement", None),
    op("PMN02", "3.1, 7.1", "build_particle: the one general construction of which every particle document is an "
       "instance (build-particle-overview c1); its export carries the whole's readings on M3 + M1.",
       "BuildParticleOverview.build_particle", "to come (drafted with GAPs, checked)", "C0",
       "the bindings december; the joint gap X-g; the inventory of the anchors' rows; the readings on M3 + M1.",
       G3, "DERIVABLE", "yes", "R441"),
    op("PMN03", "3.1, 7.1", "december: the bindings of the construction's fixed inputs as Lean data.", None,
       "owed (a statement to freeze)", "C0", "the statement itself (a sorry in the draft).", "Geometry",
       "DERIVABLE", "yes", "R695"),
    op("PMN04", "3.1 hypotheses; n10", "X-g: for a named whole W, its histories and the realized restriction on each "
       "internal space; at the observed whole, one common preparation on sufficient Forms read on every space.",
       None, "owed derivation", "C0, C1 (the seven readings belong to one prepared whole)",
       "the restrictions, shared trajectory, clock changes and owned energy terms of one prepared whole.",
       G3, "DERIVABLE; an OBSERVATION decides the instance", "yes", "R436"),
    op("PMN05", "3.4 (ii); C4", "F.CLOCK.timelike: on the own-clock branch, a whole whose flavour reading changes in "
       "flight has positive elapsed own time over the flight, hence |V| < C and a positive rest energy E_* > 0; at "
       "V -> C the own time goes to zero.", None,
       "owed derivation (derived on the earlier Attributes page, section 3.18, a hint until rebuilt; no Lean)",
       "C4 (E_* > 0 for the tag), C8 (via c3), E5 (the tag a carrier)",
       "the earlier derivation rebuilt in the general case, and its Lean inside card c2's derivation.",
       "Geometry (the flavour Form's clock); Collapse (the reading that changes); observations: the event numbers "
       "of 3.6 through their models", "DERIVABLE", "yes", "R499"),
    op("PMN06", "3.4 (ii)", "The converse of carried_flavour_clock: for every carried action with E_F != 0 on "
       "|V| < C, g(V) = sqrt(1 - V^2/C^2) implies H_F = gamma E_F and p_F(0) = 0.", None, "owed derivation",
       "C4, C7 (the branch both ways)", "the substitution of g into momentum_hamiltonian's two formulas (likely "
       "ONE-LINE).", "Geometry", "DERIVABLE", "yes", "R498"),
    op("PMN07", "3.4 hypotheses; n4", "a2, the joint check: MX-P05's clock half is an instance of "
       "moving_observer_reads (f_O = f/gamma); and whether anything on file carries H = gamma E_* for an energy "
       "carried by the moving whole (MX-P06).", None, "owed derivation", "C4, C7",
       "the check itself (Claude; Part I).", "Geometry; observations: none", "DERIVABLE", "yes", "R500"),
    op("PMN08", "3.7 hypotheses; n4", "WHOLE-CLOCK (a3): an internal wave of a whole on a platform keeps time on the "
       "clock of the observer on a platform at its place; of a whole in motion, f/gamma, on every internal space.",
       None, "owed derivation", "C7 (f in the own time is the internal waves' rate)",
       "the identification of the whole's clock with the readings of M3,1 (A3.2 with moving_observer_reads).",
       "Geometry", "DERIVABLE", "yes", "R097"),
    op("PMN09", "3.7; card c2", "c2 flavour_phase_read_by_observer (held by space-flavour, its c5): for every path "
       "with f > 0 and |u| < C, on the carried branch with MX-P05 and MX-P06 as named hypotheses, Delta Phi_d(t) = "
       "d omega_1 tau(t), tau(t) = integral_0^t f/gamma dt'; at f = 1 and constant u, flight_phase.",
       "flavour_phase_read_by_observer", "to come (held by space-flavour)", "C7; C4's readings on M3 + M1",
       "its derivation (Claude: the clock along a path), with PMN05 and PMN06 inside it; G2 if a substitution.",
       "Geometry; observations: matched tags on paths through different f (none on file)", "DERIVABLE", "yes",
       "R468"),
    op("PMN10", "3.6", "f1 tag_share_general: for every finite set S of positive lines and every rows s, b: |A_bs|^2 "
       "is the sum over m, n in S of conj(b_m) s_m b_n conj(s_n) e^{-i(m-n) Omega_F tau}; constant exactly when every "
       "gap's sum is zero; so a changing reading needs two shared lines, every rate a whole multiple of Omega_F.",
       "tag_share_general", "to come (held by space-flavour)", "C6",
       "T1 and the draft; on file only one line (single_line_constant) and two named lines (SPECIFIC).",
       "Geometry (the flavour Form); Collapse (the event numbers as shares, MX-P03/P04)", "DERIVABLE", "yes",
       "R494"),
    op("PMN11", "3.8; card c3", "c3 opposite_bin_of_changing_tag (a call chain, held by attr-handedness, its C10): "
       "for every whole whose reading changes in flight, its opposite-helicity share on the s = -1 branch is > 0 at "
       "every finite H.", "opposite_bin_of_changing_tag", "to come (held by attr-handedness)", "C8",
       "card c2 (and PMN05); P15(c) UNTRACED.", "Geometry; Collapse (the bins)", "DERIVABLE (a call chain)", "yes",
       "R579"),
    op("PMN12", "3.12; card c4", "c4 charged_family (held by pattern-flavour, its c3, widened to every electric "
       "reading m, m = 0 included): which Form data can differ among the admitted wholes with readings (m, j), and "
       "the rest energies they admit; fix on D_e, test on D_mu and D_tau.", "charged_family",
       "to state (held by pattern-flavour)", "C12 (what separates the three tags)",
       "T1 at its holder; at m = 0 no neutral rest energy is read to fix or test it.",
       G3 + "; observations: the charged leptons' rest energies", "DERIVABLE; an OBSERVATION decides", "yes", None),
    op("PMN13", "3.10; card c5", "c5 survival_read_by_observer (collapse-decay D-5): S_A(t) = S(integral_0^t "
       "f/gamma dt'), each share taken at the place of its collapse.", "survival_read_by_observer",
       "to come (held by collapse-decay)", "C10 (should a decay of the tag be read)",
       "collapse-decay's a2 (possibly a substitution into moving_observer_reads); the epochs on each space.",
       "Collapse; Geometry", "DERIVABLE", "yes", "R690"),
    op("PMN14", "3.10 hypotheses; n8", "OCCUPY: the wave is nonzero on every passing option that carries the parent's "
       "totals.", None, "owed derivation (UNTRACED)", "C10 (the converse of stability)",
       "a premise: the Collapse object's C2 (every wave nonzero everywhere) is prose only.", "Collapse",
       "DERIVABLE or JUST IS candidate", "yes", "R099"),
    op("PMN15", "3.10", "history_total_kept (geometry-baryon-constraints C1): every history of phase steps and "
       "occurring steps keeps every conserved total.", "History.history_total_kept",
       "proved in scratch (checked); not frozen", "C10 (detection closed below the threshold)",
       "its holder's freeze and placement, after the hold.", "Collapse", "DERIVABLE (done in scratch)", "yes",
       "R214"),
    op("PMN16", "3.9; n6", "What tells a neutrino from an antineutrino for every observer (one pattern with two "
       "projections, or a signed reading that survives overtaking), at the nu_mu tag.", None, "owed derivation",
       "C9", "which reading of the tag carries the difference; the built electric receiver reads the total.",
       G3 + "; observations: the sign-separated readings (constraints)", "DERIVABLE; an OBSERVATION decides",
       "yes", "R580"),
    op("PMN17", "3.2; n1", "R-PROBE: how an outside probe registers an internal mode of a tagged whole; for this tag, "
       "which neutral electric wave it holds (the empty wave, an occupied neutral line, or two modes (J, -J)).",
       None, "owed derivation", "C2 (which wave carries 0)",
       "a physical coupling that addresses the internal profiles; the moment bound is a constraint on it.",
       "Collapse; Geometry (K_Q)", "OBSERVATION decides", "yes", "R710"),
    op("PMN18", "3.7 hypotheses", "Whether SR-1 replaces the imported special relativity at a place (CS-P11) inside "
       "moving_observer_reads.", None, "owed derivation", "C7 (the rate f/gamma resting on A3 alone)",
       "the derivation that SR-1's change of frame at one place gives the readings moving_observer_reads takes "
       "from CS-P11.", "Geometry", "DERIVABLE", "yes", "R113"),
    op("PMN19", "3.11; 7.10", "A7: which vibration is registered as the third anchor, or every length a ratio for "
       "now.", None, "owed (a registration; the author's question, already asked)", "C11 (absolute lengths)",
       "the author's answer and an observation.", "Granularity; observations", "OBSERVATION decides", "yes",
       "R668"),
    op("PMN20", "7.10 (a1)", "a1: CEN-0017, CEN-0018 at their edition-5 labels by script; every S066, S067 and S008 "
       "value used on the page read again at the frozen extraction and on its PDF page (the S066 text layer "
       "misplaces rows; the S067 PDF is not on file); DAUM 2019's assumed nu_mu value read on its page.", None,
       "owed (data)", "every instance (3.1 to 3.10)", "the reading itself (a data task, joined with the series' a1).",
       "observations", "OBSERVATION (data)", "yes", None),
    op("PMN21", "7.10 (a2)", "a2: ASSAMAGAN 1996, DAUM 2019, JECKELMANN 1994, MICHAEL 2006, AHN 2006A, ASHIE 2005, "
       "ABE 2023D, ADAMSON 2012B, AUERBACH 2001, RAFFELT 1999 read at their sources, every printed digit and "
       "uncertainty.", None, "owed (sources)", "3.2, 3.4, 3.6, 3.9, 3.10",
       "the sources at their sources (joined with the series' a2).", "observations", "OBSERVATION (sources)",
       "yes", None),
    op("PMN22", "3.4 (the joint constraint, held here)", "The joint constraint on (D_pi, d_numu): the pion's rest "
       "energy and the tag's missing square at the registered mu+ momentum are read together (the pion listing "
       "keeps Solution B because only it gives a positive squared value; DAUM 2019 reads D_pi from the same decay "
       "with an assumed nu_mu value; ASSAMAGAN 1996 takes it as zero); neither fixes the other alone.", None,
       "stated here as a constraint; no Lean proposed", "C4; particle-tau 3.9 cites it",
       "a reading of D_pi with no nu_mu assumption used alone (the pionic-atom readings through their atomic "
       "model), or a line-resolved mu+ momentum.", "observations; Geometry (one whole, one E_*)",
       "OBSERVATION decides", "yes (every parent at rest with one registered daughter)", None),
    op("PMN23", "3.4 (v)", "III-53's missing square for one fully measured invisible daughter, in the general case: "
       "d_miss^2 = (E_in - E_visible)^2 - C^2 |P_in - P_visible|^2 on A3.1, A3.4 and each store's invariant; at "
       "a parent at rest, (D - sqrt(D'^2 + C^2 p^2))^2 - C^2 p^2.", None,
       "owed derivation (conditionally constructed in the agreed appendix; its rebuild owed)", "C4",
       "the rebuild on A3.1, A3.4 and INV-STORE (R504); likely ONE-LINE.", "Geometry; Collapse (the totals kept)",
       "DERIVABLE", "yes", None),
    op("PMN24", "3.10", "III-52's threshold (6) for every free target at rest: H_nu >= max(d_nu, ((D_l + D_t')^2 - "
       "D_t^2 - d_nu^2)/(2 D_t)).", None, "owed derivation (conditionally constructed in the agreed appendix)",
       "C10 (detection closed below threshold)", "the rebuild on A3.1, A3.4 and INV-STORE; a bound target needs its "
       "nuclear energies.", "Geometry; Collapse", "DERIVABLE", "yes (every free target)", None),
    op("PMN25", "n5", "What matter along the path does to a tag: a drive of space-flavour 3.10's class along the "
       "up-going path through the Earth.", None, "owed derivation (its profile not on file)", "C6, C7",
       "the drive's profile; no reading isolates it on file.", "Geometry; observations",
       "DERIVABLE; an OBSERVATION decides", "yes", None),
    op("PMN26", "n9", "A neutral whole's magnetic response: what the moment bound constrains.", None,
       "not yet understood", "C10 (the moment bound as a constraint)", "no construction gives it.",
       "Geometry (K_Q, K_S)", "DERIVABLE; an OBSERVATION decides", "yes", None),
    op("PMN27", "3.8 hypotheses", "P15(c): the electron response used for a neutrino, under the opposite share.",
       None, "UNTRACED", "C8", "a derivation of the response on the tag's doublet.", "Geometry; Collapse",
       "DERIVABLE", "yes", None),
    op("PMN28", "n7", "ODD-SHARE and T-ACTION: which preparations and separated options give b != 0 in a decay's "
       "odds over the helicity bins; how time reversal acts on the internal branch.", None,
       "owed derivation, SET ASIDE with the weak mechanism", "C8 (the sign of the transition)",
       "the weak mechanism (set aside by the author).", "Collapse", "DERIVABLE", "yes", "R693"),
    op("PMN29", "3.2", "Census correction (queue NU1): the charge labels of CEN-0011 (mu-) and CEN-0033 (pi+) rest on "
       "the nu_mu's 0 at its IMPORT label and on the bounds of 3.2; no channel on file reads the nu_mu's 0 without "
       "taking it.", None, "listed (a data correction)", "C2", "the census note itself.", "observations",
       "IMPORT", "yes", None),
    op("PMN30", "3.6 hypotheses", "MX-P03, MX-P04: registered event numbers follow the squared comparison |A_bs|^2.",
       None, "UNTRACED", "C6 (event numbers read as shares)", "a derivation against the settled odds (wf-born-rule "
       "C1, C2).", "Collapse (C40)", "DERIVABLE or JUST IS candidate", "yes", None),
    op("PMN31", "3.4 (i), (v); 3.10", "INV-STORE: each entry of nonzero energy keeps its own invariant H_i^2 - "
       "C^2|P_i|^2 = e_i^2 (A3-M for each store).", None, "owed derivation", "C4, C10 (each daughter's energy)",
       "A3-M (one momentum step under every store).", "Geometry; Granularity; Collapse (momentum, MOMENTUM-1)",
       "DERIVABLE", "yes", "R504"),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    # the Collapse
    pr("Collapse", "workings-out-of-scope", "The Collapse occurs; how it works, which outcome a source or a detector "
       "registers and how the daughters are assembled, is out of scope.", "JUST IS (registry 2.1)",
       "3.1, 3.10; 7.11 d1", None, "C01"),
    pr("Collapse", "keeps-every-total", "Every collapse keeps every conserved total (A3, item 5 among them): each "
       "listed channel of the tag gives one relation among its members' charges and keeps its parent's totals.",
       "DERIVED (collapse_keeps_of_conservation, reviewed, not public)", "3.2, 3.10", None, "C02"),
    pr("Collapse", "rolls-occur", "A roll occurs at the input that collapses, and A3 is read per roll there.",
       "JUST IS candidate", "3.10", None, "C03"),
    pr("Collapse", "kept-on-every-history", "Every history of phase steps and occurring steps keeps every conserved "
       "total.", "DERIVED in scratch (history_total_kept, checked)", "3.10", "R214", None),
    pr("Collapse", "stability-by-totals", "Stable exactly when no passing separating option carries the parent's "
       "totals (the direction from the totals; the converse on OCCUPY).",
       "DERIVED in scratch (stable_iff_no_separating_option)", "3.10", "R224", "C32"),
    pr("Collapse", "occupy", "The wave is nonzero on every passing option that carries the parent's totals.",
       "NOT YET UNDERSTOOD (UNTRACED); JUST IS candidate beside C2", "3.10", "R099", "C26"),
    pr("Collapse", "event-numbers-as-shares", "Registered event numbers follow the squared comparison (MX-P03, "
       "MX-P04).", "JUST IS candidate or DERIVABLE (UNTRACED)", "3.6", None, "C40"),
    pr("Collapse", "flavour-reading-changed", "Which signed readings of the flavour space a collapse changes; free "
       "motion keeps every circulation, so a tag's change at detection is the Collapse's or Granularity's.",
       "NOT YET UNDERSTOOD (the free-motion half DERIVED)", "3.6, 3.9", None, "C41"),
    pr("Collapse", "what-a-tagging-registers", "What a registration reads of an internal mode (R-PROBE): which neutral "
       "electric wave the tag holds.", "NOT YET UNDERSTOOD", "3.2 (n1)", "R710", "C29"),
    pr("Collapse", "odd-share", "What a decay's Collapse reads of the moving doublet (the sign of the transition).",
       "NOT YET UNDERSTOOD, set aside with the weak mechanism", "3.8", "R693", "C55"),
    pr("Collapse", "angular-momentum-kept", "Angular momentum kept in pi+ -> mu+ nu_mu, so the mu+ polarization "
       "reads the transition: momentum, linear and angular, from the Collapse and Granularity, never a law.",
       "at its holder's state (MOMENTUM-1; reviews owed, R400)", "3.8", None, "C16"),
    pr("Collapse", "rest-energy-allocation", "How a whole's rest energy E_* divides among its stores.",
       "NOT YET UNDERSTOOD", "3.4 (n2)", None, "C30"),
    # Granularity
    pr("Granularity", "whole-turn-test", "A wave exists exactly when one trip multiplies it by a whole turn; the "
       "tag's 0 and its 1/2 pass.", "DERIVED on the standing-wave axiom (AXIOM)", "3.2, 3.3", None, "G01"),
    pr("Granularity", "one-unit", "The unit of the whole-turn test is s = hbar on every internal space.",
       "JUST IS (registry 3.1; OBSERVED, used as an anchor)", "3.2, 3.11", None, "G03"),
    pr("Granularity", "neutral-alone-under-one-step", "Under every bound below one step only the whole reading 0 "
       "passes.", "DERIVED (only_zero_under_one_step, not public)", "3.2", None, None),
    pr("Granularity", "admission-on-five-spaces", "The admission on colour, flavour, inertia and the two couplings, "
       "where the tag has no reading.", "NOT YET UNDERSTOOD (MISSING)", "3.5", "R045", "G11"),
    pr("Granularity", "partner-admissible", "The partner of an admissible wave is admissible (nubar_mu's readings).",
       "at the strength of its row G31 (not restated here)", "3.9", None, "G31"),
    pr("Granularity", "what-turns-a-moving-packet", "What turns a moving packet's axes (the helicity response, "
       "P15(c)).", "NOT YET UNDERSTOOD", "3.8", None, "G36"),
    pr("Granularity", "third-anchor", "What small is: one registered vibration, or every length a ratio (A7).",
       "OBSERVATION decides (the author's question)", "3.11", "R668", None),
    # the Geometry
    pr("Geometry", "flavour-clock-branch", "On the carried branch the flavour store's clock runs at sqrt(1 - V^2/C^2) "
       "of the laboratory clock, and the beat phase goes exactly as l/p (MX-P05, MX-P06).",
       "DERIVED in its direction (carried_flavour_clock, flight_phase, VERIFIED, public); MX-P06 UNTRACED",
       "3.4, 3.7", "R498", "Y19"),
    pr("Geometry", "changing-reading-needs-rest-energy", "On the branch the own time goes to zero as V goes to C, so a "
       "reading that changes in flight needs E_* > 0.",
       "DERIVED on the earlier Attributes page (a hint until rebuilt); Lean owed", "3.4", "R499", None),
    pr("Geometry", "clock-is-the-body's", "The clock is the body's; an internal wave keeps the clock of the observer "
       "on a platform at its place (in motion, f/gamma).", "DERIVED as a definition; a3 NOT YET UNDERSTOOD",
       "3.7", "R097", "Y16"),
    pr("Geometry", "own-time-on-a-path", "The own time along a path is the integral of f/gamma; one clock exactly "
       "where the integral of f . dr is zero.", "DERIVED (moving_observer_reads, reviewed; "
       "same_clock_iff_fdr_integral_zero)", "3.7", "R468", "Y17"),
    pr("Geometry", "store-invariant", "Each store keeps H^2 - C^2|P|^2 = E^2 on its centre's clock (IP3; INV-STORE).",
       "IP3 in three parts, labelled at space-inertia 3.6; INV-STORE owed", "3.4, 3.10", "R504", None),
    pr("Geometry", "two-shared-lines", "A changing share needs two shared lines; every rate a whole multiple of "
       "Omega_F; three consecutive lines on one clock and one E_* cannot carry both evaluated scales.",
       "DERIVED in part (single_line_constant, flavour_period_iff); f1 to come", "3.6", "R494", "Y12"),
    pr("Geometry", "exact-reversal", "AS-E02's product on the seven Forms squares to one, reverses Q and keeps every "
       "store's energy.", "DERIVED on AS-P03 to AS-P09 (UNTRACED)", "3.9", None, "Y38"),
    pr("Geometry", "which-decoder-is-the-partner", "Which of the six reversal readings is physical; what tells nu_mu "
       "from nubar_mu for every observer.", "NOT YET UNDERSTOOD", "3.9", "R580", "Y40"),
    pr("Geometry", "time-reversal-on-branch", "How time reversal acts on the internal branch (T-ACTION).",
       "NOT YET UNDERSTOOD", "3.8", "R578", "Y54"),
    pr("Geometry", "the-fall", "A carrier of energy let go on a platform accelerates at -C^2 grad ln f, its amount of "
       "energy not entering; the tag is a carrier on 3.4's premises.", "DERIVED (Document 6, 3.5 (ii), (iv))",
       "3.10, E5", None, "Y25"),
    pr("Geometry", "neutral-response", "A neutral whole's electric and magnetic response (what the moment bound "
       "constrains).", "NOT YET UNDERSTOOD", "3.10 (n9)", None, "Y64"),
    pr("Geometry", "constants-of-each-form", "The tag's rows fix no constant of any Form.",
       "DERIVED that they are not fixed by these rows", "3.11", None, "Y14"),
    pr("Geometry", "forms-on-five-spaces", "The Forms of the spaces where none is selected (the tag's five empty "
       "cells).", "NOT YET UNDERSTOOD", "3.5", "R102", "Y07"),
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
                   "names the row of library/LEDGER_<OBJECT>.md where the same property stands (the model's field "
                   "name, kept for the merge).",
                   "rows": PROPS}, fh, ensure_ascii=False, indent=1)
    print("open proofs:", len(OPEN), "with a register id:", sum(1 for r in OPEN if r["register_id"]))
    print("object properties:", len(PROPS), dict(Counter(p["object"] for p in PROPS)))


if __name__ == "__main__":
    main()
