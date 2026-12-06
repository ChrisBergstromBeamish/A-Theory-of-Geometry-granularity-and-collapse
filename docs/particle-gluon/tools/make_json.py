# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for particle-gluon, from the rows below
# (each read off the page particle-gluon.html and its SPEC; nothing derived). Adapted from particle-electron's by
# BUILD-particle-gluon, 6 December 2026. Run: python -I -B -X utf8 make_json.py
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "particle-gluon"
WRITTEN = ("Sunday 6 December 2026, 14:33 PST (by date), by BUILD-particle-gluon (build wave 7), from the page "
           "particle-gluon.html and its SPEC; nothing derived, no proof written (the author's hold on proofs until "
           "every wave is built)")

G3 = "Geometry; Granularity; Collapse"


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("PGL01", "3.1, C0; card c1",
       "gluon_instance: the substitution W = the gluon's observed preparations (census row CEN-0002 as a constraint) "
       "into build_particle, exporting for each internal space its Form, the reading, the admission verdict, each "
       "constant's state and the reversal reading; steps: electric_return and lattice_iff at q = 0, spin_projection "
       "at j = 1, unrouted_no_reading for the four unrouted cells, r0002_inertia for the inertia cell, C2 and the "
       "kernels on the hypothesis that names the gluon's rest energy, constants_procedure, the reversal reading.",
       "gluon_instance", "to come",
       "C0 and the export of every point (the gluon's row, cited by unify-strong and pattern-gravitational-coupling)",
       "a W to substitute: no tagged gluon preparation is on file (CB1) and the whole the colour overlaps would emit "
       "is not derived (g1); build_particle with its gaps closed; the author's yes by name (a worked example).",
       G3 + "; observations: census edition 5, CEN-0002; the planar three-jet events through their models",
       "DERIVABLE (a substitution into a general statement), once W exists",
       "SPECIFIC: an instance; its general form is build_particle (R441), on file as a checked draft", None),
    op("PGL02", "3.1, 7.1", "build_particle: the one general construction of which every particle document is an "
       "instance (build-particle-overview c1), with the readings on M3 + M1 in its export.",
       "BuildParticleOverview.build_particle", "to come (drafted with GAPs, checked)", "C0",
       "the bindings december; the joint GAP (X-g); the inventory GAP; the correction round.",
       G3 + "; every row of the edition", "DERIVABLE", "yes", "R441"),
    op("PGL03", "3.1, 7.1 step 4", "X-g: one common preparation of the observed whole read on every space "
       "(build_particle's joint gap), for the gluon as for every whole.", None,
       "owed derivation (held by particle-standing-waves)", "C0, C1",
       "the history set of a whole and its restriction to each space; for the gluon, a tagged preparation too.",
       "Collapse (the history set); Geometry (the restriction to each space)",
       "OBSERVATION decides (as the register holds it)", "yes", "R436"),
    op("PGL04", "3.1, 7.1 step 2", "select_form(a) on the five spaces where no Form is selected; on the electric "
       "and colour spaces sufficient, not unique.", None, "owed derivation (build-particle-overview c2)", "C0",
       "a selector derivation for each space (constraint-based).", "Geometry; observations as constraints",
       "DERIVABLE (constraint-based) / OBSERVATION decides", "yes", "R102"),
    op("PGL05", "3.1, 3.6", "The admission G_a on the colour, flavour, inertia, gravitational-coupling and "
       "charge-coupling spaces: which waves are complete packets there.", None,
       "owed derivation (object-granularity c6)", "C0, C6",
       "the turn each prepared packet makes on each space and the trip domain.", "Granularity; Geometry",
       "DERIVABLE", "yes", "R045"),
    op("PGL06", "3.1 (I); g2", "A tagged gluon preparation: an observation that identifies a gluon independently "
       "of the comparison theory's model (CB1: a signed colour reading of an independently tagged whole).", None,
       "not yet understood (an observation)", "C0 step (2); C5's instance; C10's test",
       "an instrument that reads a colour value, or any independent tag of a gluon; none on file.",
       "Collapse (what a registration reads, R-PROBE); observations", "OBSERVATION decides", "yes", None),
    op("PGL07", "3.8 (ii); g1", "Whether the colour overlaps emit any whole at all, and if they do, on which spaces "
       "it has a wave: the colour instance of force-carrying-excitation n4 (whether a force whose overlaps admit "
       "no whole acts at all).", None, "not yet understood", "C8 (ii); C0's W",
       "a statement joining the offset of the odds (FCE 3.4) to the admission of emitted wholes (FCE 3.1) on the "
       "colour cycle; it needs the overlap's local factor (FCE n1) and colour's cycle (g2).",
       "Collapse (which outcomes an overlap's collapse has); Granularity (the admission); Geometry (K_C)",
       "DERIVABLE", "yes", "R008"),
    op("PGL08", "3.8", "X-1 emission_outcome_admitted: for every collapse with finite options, an emitted whole "
       "passes exactly when its action is a whole number of steps on every space where it has a wave; an emission "
       "whose outcome is not a whole has zero odds (force-carrying-excitation 3.1); its colour instance waits on "
       "the colour cycle.", "emission_outcome_admitted", "to come (a call chain at force-carrying-excitation)",
       "C8", "the call chain; FILTER-ODDS; on the colour space, which cycle reads colour (g2).",
       "Granularity; Collapse", "DERIVABLE", "yes", "R030"),
    op("PGL09", "3.8", "X-2 holders_inventory_across_collapses: on HOLD, the totals of the holders are the same at "
       "every moment; the source gives exactly what the excitation takes and the receiver gains exactly what it "
       "held.", "holders_inventory_across_collapses", "to come (on HOLD, a HYPOTHESIS)", "C8 (ii)",
       "the derivation (T1); the step that puts an excitation in flight into H1's sum.",
       "Collapse (H1: what holds energy after a change)", "DERIVABLE on HOLD", "yes", "R108"),
    op("PGL10", "3.4; card c4", "C2 co_moving_stores_empty: for C > 0, a total (H, P) with H = C|P| > 0, a moving "
       "part with C|P_0| <= H_0 and finite stores a with H_a >= 0, H_a^2 - C^2|P_a|^2 = e_a^2, e_a >= 0 and no "
       "other entry: every e_a = 0, and each store whose modal frequencies are all positive is empty.",
       "co_moving_stores_empty", "to come (held by attr-amount-of-energy; photon_empty public)", "C4",
       "the statement as one theorem; its step for the spin store (the spin Form's kernel, on GAP 5).",
       "Geometry (M3,1; each Form's kernel)", "DERIVABLE", "yes", "R628"),
    op("PGL11", "3.4", "C1 rest_invariant_superadditive (attr-amount-of-energy): the sum of the members' rest "
       "invariants is at most the total's, for every real inner-product space and every finite family.",
       "rest_invariant_superadditive", "proved in scratch (checked draft of general-batch-1); not frozen", "C4",
       "the freeze and placement, after the hold.", "Geometry (M3,1)", "DERIVABLE (pure mathematics)", "yes",
       "R627"),
    op("PGL12", "3.4", "NONNEG-BIND: no entry of a body is negative (for the gluon: no negative entry among its "
       "stores).", None, "UNTRACED (on the author's review list)", "C4; the title's rest-energy clause",
       "a criterion: A3.1 makes the binding of every bound arrangement negative, so the premise needs its domain.",
       "Collapse (which entries a whole holds); Granularity (the floor of each store); Geometry (the ownership map)",
       "JUST IS candidate or DERIVABLE (no criterion on file)", "yes", "R505"),
    op("PGL13", "3.4", "A3-M for each store: each entry of nonzero energy keeps its own invariant "
       "H_i^2 - C^2|P_i|^2 = e_i^2 (INV-STORE).", None, "UNTRACED", "C4",
       "A3-M traced to the Collapse and Granularity (central insight 14), or an observation of single stores.",
       "Collapse and Granularity (A3-M); Geometry (M3,1)", "DERIVABLE (candidate)", "yes", "R504"),
    op("PGL14", "3.3, 3.4", "GAP 5 of space-spin: the modal sum is the spin wave's action, so that zero spin "
       "energy gives zero action and a spin wave of nonzero action has E_S > 0.", None,
       "owed derivation (a GAP of space-spin)", "C3, C4 (the spin clause)",
       "the reading S_a on modal data beyond the doublet; the constant wave's S = 0 stated in Lean.",
       "Geometry (K_S's Form)", "DERIVABLE", "yes", None),
    op("PGL15", "3.3", "Which winding a whole's spin wave occupies (j = 1 needs an even winding).", None,
       "not yet understood", "C3's instance",
       "a derivation of k from the whole's preparation.", "Granularity (the winding); Geometry (K_S)",
       "DERIVABLE / OBSERVATION decides", "yes", "R477"),
    op("PGL16", "3.3; g8", "Whether the gluon's J lies on K_S or across its motion on M3,1.", None,
       "not yet understood", "C3, C4 (iii)",
       "a tagged gluon; the export's readings on M3 + M1 (particle-photon H-1) make room for the second.",
       "Geometry (K_S; M3,1)", "OBSERVATION decides", "yes", None),
    op("PGL17", "3.5; g3; card c3", "B-6: a definition of an independent colour exchange tied to an observation, "
       "and the number of independent colour exchanges the colour Form and the overlap admit (three definitions "
       "written at space-colour 3.13: on C0 0, 4 (3) and 1; never eight on the isotropic Forms with the approved "
       "row).", "colour_exchanges", "to come (a stub at unify-strong)", "C5",
       "a definition tied to an observation of the kind CB2; none on file.",
       "Geometry (K_C's Form); observations (independent registered responses)", "OBSERVATION decides", "yes",
       "R491"),
    op("PGL18", "3.6, 3.7; g2", "Which closed cycle of the colour Form is colour's turn (READ-TURN; K-C.1), and "
       "with it the gluon's colour lattice.", None, "not yet understood", "C6, C7",
       "READ-TURN from the Geometry (which turn reads each attribute).", "Granularity; Geometry",
       "DERIVABLE / OBSERVATION decides", "yes", "R055"),
    op("PGL19", "3.6; g4", "TRIP-DOMAIN: whether the whole-turn test applies to each space on its own (D-SPACE) or "
       "only to the joint sum (D-JOINT); for the gluon, whether a lone neutral colour carrier stands alone.", None,
       "not yet understood", "C6", "the axiom's home; EP-12's observation.", "Granularity",
       "JUST IS candidate, or OBSERVATION decides", "yes", "R053"),
    op("PGL20", "3.6", "The C-loop premise under free_separation_work (colour wholes prepared apart do no "
       "separation work).", None, "UNTRACED", "C6",
       "its trace to the Geometry and the Collapse.", "Geometry; Collapse", "DERIVABLE (candidate)", "yes", None),
    op("PGL21", "3.9; g6", "A forward map from a colour wave to an observed quantity: the production map from a "
       "collision to its outgoing wholes, from waves to the planar events' momenta.", None, "not yet understood",
       "C9", "the production and detection equation from the colour loop's wave; its inner workings are out of "
       "scope, its totals and odds are not.", "Collapse (production; the odds); Geometry (K_C)",
       "DERIVABLE (candidate: ODDS-1 on the joint set)", "yes", "R486"),
    op("PGL22", "3.9; g7", "How a whole's momentum divides among its spaces (against the parton model's share).",
       None, "not yet understood", "C9 (c); E4",
       "a statement of the export's readings on M3 + M1 and of A3-M for the stores.",
       "Collapse and Granularity (momentum); Geometry", "DERIVABLE", "yes", "R702"),
    op("PGL23", "3.7", "That the physical reversal on colour is the marked reflection (CC-P04's candidate; "
       "AS-P11).", None, "UNTRACED", "C7",
       "a derivation of the antiparticle operation from the Geometry, or an observation.",
       "Geometry (K_C)", "OBSERVATION decides", "yes", "R460"),
    op("PGL24", "3.6, 3.7", "The move of the general statements held in the up quark's colour file "
       "(reflection, free_separation_work) into general files, unchanged (quark-up c1).",
       "reflection; free_separation_work", "to come (a move, no new statement)", "C6, C7",
       "the move itself, after the hold.", "Geometry (K_C)", "DERIVABLE (no new statement)", "yes", "R701"),
    op("PGL25", "3.4; g5", "The gluon's rest energy: positive if it carries a colour wave or a spin wave of "
       "nonzero action (on NONNEG-BIND); its value.", None, "not yet understood (an observation)", "C4",
       "a rest-energy reading of a tagged colour carrier; none on file.", "observations",
       "OBSERVATION decides", "yes", None),
    op("PGL26", "3.3, 3.9; a1, a3", "The sources at full precision: TASSO's quoted sentence checked against the "
       "paper (the census: not checked by script); the four other spin analyses (DELPHI, OPAL, CELLO, PLUTO) read "
       "at their sources with their models named; the planar events' selected tracks or binned distributions "
       "(III-36).", None, "owed (data and sources)", "C3, C9",
       "the primary sources read with every printed digit; the selected tracks are not on disk.",
       "observations", "IMPORT (the models) / OBSERVATION", "yes", None),
    op("PGL27", "3.1; H-3", "The census's next edition names both groups of the spin's premise (the "
       "electromagnetic vertex and the quark-gluon coupling) instead of 'QED proper'.", None,
       "owed (a data task)", "C1's labels", "an edit of the census generator's relabelling table.",
       "observations (labels)", "IMPORT (a label)", "yes", None),
    op("PGL28", "7.1", "december: the bindings of the construction's fixed inputs as Lean data.",
       "BuildParticleOverview.december", "to come", "C0", "the statement-writing step.", G3, "DERIVABLE",
       "yes", "R695"),
    op("PGL29", "7.1", "The edition's rows for every anchor: AN-1's holder, AN-2 and AN-3 (what small is).", None,
       "to come", "C0, C10", "AN-3 is not registered (the author's A7).", "Granularity (s = hbar); observations",
       "OBSERVATION decides", "yes", "R698"),
    op("PGL30", "3.4 to 3.8", "The physics derivations (one short proof beside each Lean proof) of the gluon's "
       "card c1, after the freeze.", None, "to come (T6, after the hold)", "every claim's companion text",
       "card c1 itself.", G3, "DERIVABLE", "SPECIFIC: an instance, as c1", None),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    pr("Collapse", "workings-out-of-scope", "The Collapse occurs; how it works, including how a collision's content "
       "passes into outgoing hadrons and which outcome occurs, is out of scope.", "JUST IS (registry 2.1)",
       "3.8, 3.9", None, "C01"),
    pr("Collapse", "keeps-every-total", "Every collapse keeps every conserved total; for the gluon B = 0 and Q = 0 "
       "are kept in every collapse it enters.", "DERIVED (collapse_keeps_of_conservation, reviewed; "
       "history_total_kept, proved in scratch)", "3.8", None, "C02"),
    pr("Collapse", "rolls-occur", "A roll occurs at the input that collapses.", "JUST IS candidate (registry 2.1)",
       "3.8", None, "C03"),
    pr("Collapse", "acts-at-once", "What acts on a holder at a moment is what the arrangement then gives it; a "
       "delayed law breaks the conservation of the amount of energy wherever Theorem B's condition holds.",
       "DERIVED on H1 (Document 5)", "3.8; E2", None, "C06"),
    pr("Collapse", "what-holds-energy-after-a-change", "Only bodies and light hold energy and momentum after a "
       "change (H1, HOLD): needed for the inventory across emission and taking up.",
       "NOT YET UNDERSTOOD (a HYPOTHESIS)", "3.8", "R108", "C38"),
    pr("Collapse", "zero-odds-for-a-failing-option", "An option whose outcome fails Granularity's test has zero "
       "odds; an emission whose outcome is not a whole has zero odds.",
       "DERIVED (positive_odds_iff; the emission form X-1 to come)", "3.6, 3.8", "R030", "C33"),
    pr("Collapse", "receiver-cone-in-a-colour-exchange", "A colour exchange leaves each receiver inside its cone, "
       "|J_R- - dJ_A| <= E_R+/nu_C.", "DERIVED (the Collapse's C-3, FIXED: the cone with A3 item 5)", "3.8", None,
       None),
    pr("Collapse", "does-an-overlap-emit-a-whole", "Whether a collapse on the colour overlaps has outcomes with a "
       "separate emitted whole at all (g1), and on which spaces that whole has a wave.",
       "NOT YET UNDERSTOOD", "3.8 (ii); C0's W", "R008", None),
    pr("Collapse", "production-map", "Which wholes leave a collision and with what odds, given the prepared input "
       "and the apparatus: from colour waves to the planar events' outgoing momenta (g6).",
       "NOT YET UNDERSTOOD; candidate: the odds (ODDS-1) on the joint set", "3.9", "R486", "C62"),
    pr("Collapse", "groups-outcomes-into-wholes", "Each outgoing mode of a collapse belongs to one outgoing whole "
       "(the hadrons of a jet).", "NOT YET UNDERSTOOD; JUST IS candidate", "3.9", "R661", "C54"),
    pr("Collapse", "what-a-registration-reads", "What a registration reads of an internal wave: what a tag of a "
       "gluon would need (CB1).", "NOT YET UNDERSTOOD", "3.1; g2", "R710", "C29"),
    pr("Collapse", "a3-m", "A3-M: one momentum step P = HV/C^2 under every store and every body; needed for C2 on "
       "the gluon's stores.", "NOT YET UNDERSTOOD", "3.4", "R504", "C17"),
    pr("Collapse", "which-colour-reading-it-keeps", "Which reading a collapse keeps as the attribute on K_C.",
       "NOT YET UNDERSTOOD; JUST IS candidate", "3.5, 3.7", None, "C20"),
    pr("Granularity", "whole-values", "A wave exists on a space exactly when one trip round its turn is a whole "
       "number of steps; the gluon's electric 0 and spin 1 pass.", "DERIVED on the standing-wave axiom",
       "3.2, 3.3", None, "G01"),
    pr("Granularity", "one-unit", "One unit s = hbar on every internal space.", "JUST IS (registry 3.1)",
       "3.2, 3.6", None, "G03"),
    pr("Granularity", "trip-domain", "Whether the test reads each space on its own (D-SPACE) or the joint sum "
       "(D-JOINT): decides whether a lone neutral colour carrier stands alone (g4).",
       "JUST IS candidate, or OBSERVATION decides", "3.6", "R053", "G09"),
    pr("Granularity", "which-cycle-reads-colour", "Which closed cycle of the colour Form the axiom compares "
       "(READ-TURN); on the circuit with its sign, J_C = 0 does not close.", "NOT YET UNDERSTOOD", "3.6, 3.7",
       "R055", "G10"),
    pr("Granularity", "admission-on-five-spaces", "Which waves are complete packets on colour and the four other "
       "spaces with no selected Form.", "NOT YET UNDERSTOOD (MISSING)", "3.1, 3.6", "R045", "G11"),
    pr("Granularity", "product-return", "The whole's return is the product of the spaces' returns.",
       "NOT YET UNDERSTOOD as physics", "3.6", None, "G13"),
    pr("Granularity", "which-winding", "Which winding a whole's spin wave occupies; j = 1 needs an even winding.",
       "NOT YET UNDERSTOOD", "3.3", "R477", "G50"),
    pr("Granularity", "emitted-whole-admitted-only-as-a-whole", "An emitted whole passes exactly when its action "
       "is a whole number of steps on every space where it has a wave.",
       "DERIVABLE (force-carrying-excitation X-1, a call chain to come)", "3.8", "R030", None),
    pr("Geometry", "seven-spaces", "Geometry = M3 + M1 + K_Q + K_S + K_C + K_F + K_I + K_G + K_E; the angle between "
       "two spaces is not yet defined.", "JUST IS (registry 1.0 to 1.7; A2)", "Section 1; 3.10", None, "Y02"),
    pr("Geometry", "each-form", "Each Form as its selector outputs it: K_C's C0 sufficient, not unique; five spaces "
       "with none selected.", "NOT YET UNDERSTOOD from the three objects (selected where a selector exists)",
       "3.1, 3.5", "R102", "Y07"),
    pr("Geometry", "colour-kernel", "On C0 every frequency is nu_C|m| >= nu_C/2 > 0, and E_C = 0 exactly for the "
       "empty wave.", "DERIVED (harmonic_frequency public; colour_wave_cone proved in scratch)", "3.4", None, "Y09"),
    pr("Geometry", "spin-kernel", "On every winding k != 0 zero spin energy holds only for the zero wave; on k = 0 "
       "only for the constant wave at rest; zero energy gives every modal action zero.",
       "DERIVED (spin_energy_zero_winding, proved in scratch); its whole-action step a GAP (GAP 5)", "3.3, 3.4",
       None, "Y09"),
    pr("Geometry", "rest-invariant-superadditive", "On M3,1 the members' rest invariants add to at most the "
       "total's; a total like light leaves every store with a rest invariant empty (C1, C2).",
       "DERIVED (C1 proved in scratch; photon_empty public; C2 as one statement to come)", "3.4", "R628", None),
    pr("Geometry", "stores-and-nonneg-bind", "Which local energies are a whole's distinct stores, and whether any "
       "entry is negative (NONNEG-BIND).", "NOT YET UNDERSTOOD", "3.4", "R505", "Y49"),
    pr("Geometry", "number-of-colour-exchanges", "How many independent colour exchanges the colour Form carries, "
       "with a definition tied to an observation; under the three definitions on file, never eight on the "
       "isotropic Forms with the approved row.", "NOT YET UNDERSTOOD (no definition tied to an observation); the "
       "three definitions' numbers DERIVED (space-colour 3.13, checked)", "3.5", "R491", "Y62"),
    pr("Geometry", "exact-reversal", "The marked reflection on K_C reverses J_C at equal E_C; the reversal on the "
       "seven Forms squares to one and keeps every store.", "DERIVED (reflection public; reverse, twice, "
       "stores_even reviewed, not public)", "3.7", None, "Y38"),
    pr("Geometry", "constants-of-each-form", "The gluon's row fixes no constant of any Form.",
       "DERIVED (free: pattern-colour 2.9, pattern-spin 2.10)", "3.10", None, "Y14"),
    pr("Geometry", "readings-on-M31", "A whole's readings on M3 + M1 in the export; whether the gluon's J lies "
       "there or on K_S (g8).", "NOT YET UNDERSTOOD for the gluon (no tag)", "3.3; g8", "R702", None),
    pr("Geometry", "forward-map-from-a-colour-wave", "A map from a colour wave to what an instrument reads (jets, "
       "rates).", "NOT YET UNDERSTOOD (insight 13)", "3.9", "R486", "Y61"),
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
                   "names the row of library/LEDGER_<OBJECT>.md where the same property stands (the field name is "
                   "the model's, kept for the merge).",
                   "rows": PROPS}, fh, ensure_ascii=False, indent=1)
    print("open proofs:", len(OPEN), "with a register id:", sum(1 for r in OPEN if r["register_id"]))
    print("object properties:", len(PROPS), dict(Counter(p["object"] for p in PROPS)))


if __name__ == "__main__":
    main()
