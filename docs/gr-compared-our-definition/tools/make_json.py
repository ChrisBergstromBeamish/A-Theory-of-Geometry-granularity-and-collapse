# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for gr-compared-our-definition, from the
# rows below (each read off the page gr-compared-our-definition.html, its SPEC and the carriers it cites; nothing
# derived). Form of TR\docs\particle-photon\tools\make_json.py. BUILD-gr-compared-our-definition, 6 December 2026.
# Run: python -I -B -X utf8 make_json.py
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "gr-compared-our-definition"
WRITTEN = ("Sunday 6 December 2026, 15:13 PST (by date), by BUILD-gr-compared-our-definition (build wave 8), from "
           "the page gr-compared-our-definition.html, its SPEC and the published Documents 3, 6, 7, 8 and 10; nothing "
           "derived, no proof written (the author's hold on proofs until every wave is built)")


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("GCO01", "3.1 (iii); card c1; SPEC T.2.1 (Document 7, 7.3 item 1)",
       "For every arrangement of N bodies that holds whole groupings and every region V that holds every member of "
       "each grouping, on a solution of Einstein's equations for that arrangement: whether (1/C^2) int_V f "
       "(eps_pl + tr_h S) dV_h = M_inside(V) - sum_V f m, that is, whether his placed stresses and other placed "
       "energies, converted by the clock rate and added, equal the total of the potential energies (with lambda_E = "
       "1, the reading P11); equivalently, whether his printed source is the complete amount for that arrangement.",
       "placed_stresses_against_potential_energies (a working name; no card text yet)",
       "owed derivation (not freezable: a derivation first)",
       "C1 (3.1 (iii)): whether the identity of 3.1 (ii) holds for a given arrangement; E1, part 5",
       "The values of the potential-energy entries of N bodies past what the premises on file fix (Document 6, "
       "NU-10; register R092, held by gr-field-equations) and a solution of his equations for the arrangement "
       "(comparison side, IMPORT).",
       "Geometry (the curvature on M3,1); Granularity and Collapse through the entries (Document 6: 'the entries "
       "from the Geometry, Granularity and Collapse'); observations: orbits fix the totals inside regions",
       "DERIVABLE (our side, from the three objects and observations) with IMPORT (his solution, comparison side)",
       "yes in its statement (every arrangement holding whole groupings); deciding it for one chosen arrangement "
       "would be SPECIFIC, and the general comparison is what is owed", None),
    op("GCO02", "3.1 (iii); card c2; SPEC T.2.2 (Document 7, 7.3 item 2)",
       "Inside every round body every part of which is still: the amount inside each ball smaller than the body, "
       "that is, the share of a grouping's potential energy that the curvature reads inside a ball, so that law (T) "
       "on the balls closes the clock rate inside from the entries. Its general form: where a potential energy's "
       "rest-energy equivalent sits, for every region that cuts a grouping (Document 6, NU-3).",
       "amount_inside_ball_inside_round_body (a working name)",
       "owed derivation; its general form set aside by the author's word",
       "C1 (3.1 (iii), a region that cuts a grouping); C3 (3.3 (iv): the values of Y inside the content); 7.1, the "
       "row 'Inside the content'",
       "NU-3, set aside: the author (3 December 2026): 'For now, we don't know how the universe encodes the rest "
       "energy.' (register R001).",
       "Geometry (where an entry sits on M3,1; library row Y48); Granularity and Collapse (how the rest energy is "
       "encoded: nothing on file)",
       "DERIVABLE in the author's word (R001: 'The full proof will require several hundred pages and additional "
       "physics.'); set aside",
       "SPECIFIC (a ball inside a round body); its general form is R001 (NU-3), for every region that cuts a "
       "grouping", "R001"),
    op("GCO03", "7.1, the row 'Inside the content'; card c3; SPEC T.2.3 (Document 8, 7.3 item 1)",
       "The inside of round content against a printed inside solution: each row of the comparison inside the "
       "content, beside Document 8's row 6 (the two equations for the rulers differ by exactly kappa r^2 T^r_r; the "
       "values of Y themselves not computed).",
       "inside_against_printed_inside (a working name)",
       "owed: the exhibit first (a source task), then the derivation",
       "C3 (3.3 (iv)); 7.1, the row 'Inside the content'",
       "An exhibit of a printed inside solution (the exhibits hold the point-source paper only); NU-10's values "
       "(R092); card c2 (R001).",
       "Geometry; the exhibit is a printed line (IMPORT, comparison side); no observation named",
       "IMPORT (the exhibit) then DERIVABLE",
       "SPECIFIC (the round inside); the general form owed is the inside comparison for every arrangement, which "
       "waits on R093", None),
    op("GCO04", "4.8, card c4; 7.3 n4; SPEC T.2.4 (Document 8, B.2)",
       "A general file that holds the structure Setting (today in Proofs/HiddenStaticConstant/Basic.lean, namespace "
       "Proofs.KnownFalse.HiddenStaticConstant, which the general files open), and the same for DoesNotImply.lean's "
       "import of GRConservation.lean, so that the general and instance files reach no file of that folder: a move, "
       "no new statement, no published name changed.",
       "Setting", "to come (a move; waits on the block LO-17 stopped on and on the author's decision D-H2)",
       "the instance form of 3.5 and 3.6 (instance files import general files only, and those reach only general "
       "files)",
       "The author's decision on the older public Lean (his question 7 of 3 December 2026, D-H2), and the block "
       "LO-17 stopped on.",
       "none (the organisation of the Lean)", "DERIVABLE (no physics: a move)", "yes", None),
    op("GCO05", "3.4; 7.3 (b); B.2 GO-3",
       "Document 3, 3.5 (iv), in Lean for every closed surface around the whole source: for every still solution of "
       "his equation for empty space outside a source of bounded extent, read with its own clock, every observer on "
       "a platform holds M/f in its law for every closed surface around the whole source (in Lean today for every "
       "box of labels whose interior holds the source, with (N) a hypothesis: still_solution_amount_over_clock).",
       "still_solution_amount_over_clock (boxes, proved and public); the closed-surface form to come",
       "derived and independently checked for every closed surface; the closed-surface Lean to come (GO-3, held by "
       "gr-definition, its c1)",
       "C4 (3.4), and through it C5 and C6 (a)",
       "The divergence theorem on a region bounded by a curved surface, in Mathlib or in the library (held by "
       "gr-compared-einsteins-definition, its c1).",
       "Geometry (M3,1); observation: the law of gravity at infinite distance",
       "DERIVABLE (the missing step is pure mathematics)", "yes", None),
    op("GCO06", "3.3 (vi); 7.3 (a); A.3; B.2 R093",
       "The lengths the platforms' rulers read between places for every arrangement, round or not, by the integral "
       "of f . dr taken step by step with the arrangement modelled as point amounts whose setup changes at each step "
       "(the author's method); with them, the comparison of Einstein's six space-space equations with ours outside "
       "the round class.",
       None, "owed derivation (held by gr-field-equations, CU1)",
       "C3 outside the round class; 7.1, the row 'Space-space'",
       "The computation of the lengths for an arrangement that is not round; the bridge already carries the change "
       "of the rulers between all observers (bridge_between_two_places).",
       "Geometry (M3,1, its rulers; the integral of f . dr)", "DERIVABLE", "yes", "R093"),
    op("GCO07", "3.2 (iv); 7.3 n5; B.2 n5",
       "Our description for arrangements that change in time and for steady motion: the metric and the paths at "
       "every moment, the rate of change of the clock rate, the term joining the time and a place, and the part of "
       "the force odd in the velocity, so that his equations can be set beside ours there.",
       None, "owed derivation (held by gr-field-equations, CO3 and CU1's NU-4)",
       "C2 beyond the still class; 7.1, the row 'Change in time'",
       "Document 6's NU-4 and NU-5, and the rate of change of the clock rate (proof to come with Document 5); "
       "related: register R510 (the clock where the time and a place are joined).",
       "Geometry (clocks where the time and a place are joined; library row Y20); Collapse (every change at once, A3.4, "
       "library row C06; H1, library row C38)", "DERIVABLE", "yes", None),
    op("GCO08", "7.3 n5; A.10",
       "Whether Einstein's entry t^lambda_sigma (his (8) and (8a) of 1915), evaluated on a solution of his equations "
       "through a change that the earlier state does not fix, takes up exactly the amount that Theorem B finds "
       "missing.",
       None, "owed computation (held by gr-definition; Document 3, 3.5 (vi))",
       "7.1, the row 'Change in time'; A.10",
       "A solution of his for an arrangement that changes, and the computation of his t on it (comparison side).",
       "Collapse (A3.4; H1, library row C38); Granularity (only wholes hold an amount, library row G26)",
       "IMPORT (his solution and his t, comparison side) with DERIVABLE (Theorem B's amount)", "yes", None),
    op("GCO09", "E4; 3.6 (d); 7.3 n6",
       "What the conservation laws give at places where no observer can be on a platform: whether an observer in "
       "free motion there keeps the energy factor it carried (Document 6, NU-8).",
       None, "not yet understood (held by gr-field-equations)",
       "E4 (the places beyond the zero of his clock rate); 7.1, the row 'Places 0 < R < alpha'",
       "A3.2's conversion for an observer in free motion at such a place; related: register R112 (the description "
       "past the zero of the clock rate, held by gr-doc11-beyond).",
       "Geometry (M3,1 where no observer can be on a platform)", "DERIVABLE", "yes", None),
    op("GCO10", "7.3 n7; A.3",
       "Every distribution of bounded density has a positive clock rate at every place (Document 6, NU-7); "
       "uniqueness for given rulers is derived.",
       None, "owed derivation (held by gr-field-equations)",
       "every statement of this page of the form 'the system closes' (3.3 (vi); A.3)",
       "An existence proof for law (T) with the bridge.", "Geometry", "DERIVABLE", "yes", "R266"),
    op("GCO11", "3.1; 3.5; 7.3 n8",
       "H-P: the curvature inside a region is determined by the complete amount inside it, by one function for every "
       "arrangement and every bounded region, derived from the matter's waves on M3,1, so that law (T) no longer "
       "rests on a HINT.",
       None, "owed derivation (register R005: gr-field-equations or unify-gravity, on the author's answer b3)",
       "C1's reading of F6.12 as the law each observer writes; C5 (c'' is law (T))",
       "The derivation from the matter's waves.", "Geometry (M3,1); Granularity (the matter's standing waves)",
       "DERIVABLE", "yes", "R005"),
    op("GCO12", "3.3 (iv); 7.3 (c); B.2 W7",
       "round_radial_identity: for every round still metric, r^2 G^r_r = Y^2 + 2 r g Y / C^2 - 1, as an instance of "
       "einstein_along_direction (Document 7's W7).",
       "round_radial_identity", "to come (held by gr-compared-einsteins-definition, its c2 and a3)",
       "C3 (3.3 (iv)): the round difference kappa r^2 T^r_r",
       "The calculus of the case: the Christoffel symbols of the round rulers near a place and their first "
       "derivatives; no general statement is missing.",
       "Geometry", "DERIVABLE (an instance)",
       "SPECIFIC (an instance; its general form einstein_along_direction is proved and public)", None),
    op("GCO13", "3.3 (iv) to (vi); 7.3 (c)",
       "General statements over Document 7's statements of the round class (3.1 (iv), 3.4 (iii) to (v), 3.5 (iii), "
       "(v)): the comparison of the rulers and of the space-space equations for every arrangement.",
       None, "owed derivation (held by gr-compared-einsteins-definition, its c4)",
       "C3's round part, flagged; 7.1",
       "R093 first (the rulers' lengths for an arrangement that is not round).", "Geometry", "DERIVABLE",
       "the general form itself", None),
    op("GCO14", "3.4; 7.3 (d)",
       "N-1: which clocks and rulers Einstein's equations for empty space leave, for N bodies in any arrangement, "
       "against those the conservation laws give ('everything the totals leave').",
       None, "owed derivation (held by gr-compared-einsteins-definition, its c5)",
       "C4's reach beyond the totals inside closed surfaces",
       "A derivation first.", "Geometry", "DERIVABLE with IMPORT (his equations, comparison side)", "yes", None),
    op("GCO15", "7.3 (e)",
       "On whose clock the NICER repository's value of the Sun's G M / C^2 was read (Document 8, 7.3 item 4).",
       None, "a source question (held by gr-benchmark); no result here rests on it",
       "none (Document 8's numbers only)",
       "The source of the value, with the clock it was read on.", "observations",
       "OBSERVATION decides",
       "SPECIFIC (one value of one body); no general form is needed: A3.2 converts any value read on clocks of rate f",
       None),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    pr("Collapse", "workings-out-of-scope",
       "The Collapse occurs; how it works is out of scope. This page needs nothing of its workings beyond the two "
       "rows below.", "JUST IS (registry 2.1)", "the whole page", None, "C01"),
    pr("Collapse", "keeps-every-total",
       "Every collapse keeps every total A3 declares conserved, the complete amount of energy included; so the "
       "complete amount each observer's law holds, converted by A3.2, is the same at every moment (A3.1).",
       "DERIVED (collapse_keeps_of_conservation; registry 2.1)", "C1, C4, C5, C6, C7 (the definition used on both "
       "sides)", None, "C02"),
    pr("Collapse", "every-change-at-once",
       "Every change acts at once (A3.4): what acts on a whole at a moment is what the arrangement then gives it; in "
       "the comparison it is the row with no counterpart in Einstein's ten equations.",
       "DERIVED on H1 (Document 5: at_once_from_energy, delayed_law_breaks_energy); whether the Collapse and the "
       "Granularity carry it without H1 is central insight 3's open candidate", "3.2 (iv); 7.1 'Change in time'; "
       "A.8", None, "C06"),
    pr("Collapse", "what-holds-energy-after-a-change",
       "Only the bodies and light hold energy and momentum after a change (H1); without it an entry for the clocks "
       "and rulers, such as Einstein's t, can take up the amount Theorem B finds missing.",
       "NOT YET UNDERSTOOD (a HYPOTHESIS)", "7.1 'Change in time'; A.10; n5", None, "C38"),
    pr("Granularity", "one-clock-factor-for-every-energy",
       "If every energy at a place is a whole number of s omega, one factor f converts every energy (A3.2): the "
       "amount each observer reads, M/f, f Lambda = alpha, and the bridge's factor on amounts, energies, "
       "frequencies and durations would rest on it.",
       "NOT YET UNDERSTOOD (a candidate)", "C1 (the amount each observer reads); C6", None, "G24"),
    pr("Granularity", "only-wholes-hold-an-amount",
       "If only wholes hold an amount, the clocks and rulers hold none, and an entry such as Einstein's t for the "
       "clocks and rulers holds no amount: that is H1's content.",
       "NOT YET UNDERSTOOD (a candidate)", "n5; A.10", None, "G26"),
    pr("Granularity", "values-of-the-potential-energy-entries",
       "The values of the potential-energy entries of N bodies past what the premises on file fix (Document 6, "
       "NU-10); Document 6 names the route: 'the entries from the Geometry, Granularity and Collapse'.",
       "NOT YET UNDERSTOOD", "card c1; card c3", "R092", None),
    pr("Geometry", "still-class",
       "The still class: every clock rate f > 0 and every rulers h, symmetric and positive definite, with three "
       "continuous derivatives on an open set of places; nothing changes in time; no term joins the time and a "
       "place.", "DEFINITION (StillArrangement)", "every claim", None, None),
    pr("Geometry", "curvature-on-M31",
       "Curvature is the Riemann curvature of -C^2 f^2 dT^2 + h on M3,1, by its mathematical definition; for every "
       "still arrangement R00 = C^2 f Delta_h f, R0i = 0, R_ij = Ric(h)_ij - (1/f) grad_i grad_j f.",
       "DERIVED (central insight 7; still_metric_curvature, ricci_00)", "C1, C2, C3", None, "Y30"),
    pr("Geometry", "one-clock-iff-fdr-zero",
       "Clock rates at two places agree exactly when the integral of f . dr between them is zero; one number is "
       "every observer's amount exactly where that integral between every two observers is zero.",
       "DERIVED (same_clock_iff_fdr_integral_zero; fixed_amount_conserved_iff_fdr_zero)", "C6, C7", None, "Y17"),
    pr("Geometry", "rulers-for-every-arrangement",
       "The lengths the rulers read between places for every arrangement, by the integral of f . dr taken step by "
       "step; the bridge carries the change of the rulers between all observers in full.",
       "DERIVED for the bridge and the round class; the general computation owed", "C3 outside the round class",
       "R093", "Y33"),
    pr("Geometry", "H-P",
       "The curvature inside a region is determined by the complete amount inside it, by one function for every "
       "arrangement and every bounded region (law (T) rests on it).",
       "HINT; DERIVABLE candidate through the matter's waves", "C1 (F6.12 read as the law); C5", "R005", "Y34"),
    pr("Geometry", "own-surface-of-each-observer",
       "Each observer's own surface at a finite value of the integral of f . dr; one surface for observers exactly "
       "where that integral between them is zero; reading it as the causal boundary is the author's word (L11).",
       "DERIVED (own_length_surface_of_every_observer, merge_of_own_surfaces, own_surfaces_one_iff_fdr_zero); the "
       "reading HINT", "C6; E3", None, "Y37"),
    pr("Geometry", "where-each-entry-sits",
       "Where a potential energy's rest-energy equivalent sits, for every region that cuts a grouping (NU-3).",
       "set aside by the author's word", "card c2", "R001", "Y48"),
    pr("Geometry", "clocks-where-time-and-place-join",
       "The clocks and rulers of an arrangement that changes in time or moves steadily, with a term joining the "
       "time and a place.", "NOT YET UNDERSTOOD", "3.2 (iv); n5", None, "Y20"),
    pr("Geometry", "places-with-no-platform",
       "What the conservation laws give where no observer can be on a platform (NU-8).", "NOT YET UNDERSTOOD",
       "E4; n6", None, None),
    pr("Geometry", "positive-clock-rate-exists",
       "Every distribution of bounded density has a positive clock rate at every place (NU-7).",
       "NOT YET UNDERSTOOD (owed)", "A.3; 3.3 (vi)", "R266", None),
]


def main():
    with open(os.path.join(ART, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"doc": DOC, "written": WRITTEN,
                   "how_to_read": ("One row per Lean statement or owed item the page waits on. 'ref' is the page's "
                                   "point. 'register_id' is the row of plan/OPEN_PROOFS_REGISTER where the same "
                                   "statement already stands (null where none was found; related rows are named in "
                                   "'missing'). States: to come / frozen / proved in scratch / owed derivation / not "
                                   "yet understood. Kinds: DERIVABLE / JUST IS candidate / OBSERVATION decides / "
                                   "IMPORT."),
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
