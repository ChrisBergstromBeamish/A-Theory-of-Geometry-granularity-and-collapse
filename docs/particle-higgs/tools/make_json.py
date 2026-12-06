# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for particle-higgs, from the rows below
# (each read off the page particle-higgs.html and its SPEC; nothing derived). BUILD-particle-higgs, 6 December
# 2026, in the form of particle-electron's make_json.py. Run: python -I -B -X utf8 make_json.py
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "particle-higgs"
WRITTEN = ("Sunday 6 December 2026, 14:37 PST (by date), by BUILD-particle-higgs (build wave 7), from the page "
           "particle-higgs.html and its SPEC; nothing derived, no proof written (the author's hold on proofs "
           "until every wave is built)")

G3 = "Geometry; Granularity; Collapse"


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("PHG01", "3.1, C0; card c1",
       "higgs_instance: the substitution W = every preparation of the Higgs read through its daughters (census row "
       "CEN-0007 as a constraint) into build_particle, exporting its Forms, readings, admission verdicts, constants' "
       "state, reversal reading and readings on M3 + M1; steps: lattice_iff at m = 0, spin_projection at j = 0 with "
       "space-spin 3.4 (iii) at k = 0, pattern-inertia's band test, the four NO-READING certificates, SA-5 at "
       "E0 = D_H, zero_mixed_derivative for every partner, constants_procedure, the reversal on the listed readings.",
       "higgs_instance", "to come", "C0 and the export of every point (the Higgs's row, cited by particle-w, "
       "particle-z, particle-photon, collapse-decay, bsm-new-particles, pattern-inertia)",
       "build_particle with its gaps closed (bindings december, the joint gap X-g, the anchors' rows) and its step "
       "on M3 + M1; the author's yes by name (a worked example).",
       G3 + "; observations: census edition 5, CEN-0007", "DERIVABLE (a substitution into a general statement)",
       "SPECIFIC: an instance; its general form is build_particle (R441), on file as a checked draft", None),
    op("PHG02", "3.1, 7.1", "build_particle: the one general construction of which every particle document is an "
       "instance (build-particle-overview c1), its export carrying the whole's readings on M3 + M1.",
       "BuildParticleOverview.build_particle", "to come (drafted with GAPs, checked)", "C0",
       "the bindings december; the joint GAP; the inventory GAP; the draft's correction round.",
       G3 + "; every row of the edition", "DERIVABLE", "yes", "R441"),
    op("PHG03", "3.1, 7.1 step 4", "X-g: one common preparation of the observed whole read on every space "
       "(build_particle's joint gap), for the Higgs as for every whole.", None,
       "owed derivation (held by particle-standing-waves 3.3)", "C0, C1: the seven readings belong to one prepared "
       "Higgs", "the history set of a whole and its restriction to each space.",
       "Collapse (the history set); Geometry (the restriction to each space)",
       "OBSERVATION decides (as the register holds it)", "yes", "R436"),
    op("PHG04", "3.1, 7.1", "december: the bindings of the construction's fixed inputs as Lean data.",
       "BuildParticleOverview.december", "owed (a statement to freeze)", "C0",
       "the selectors' tests and candidate families, the comparisons, the rows and the forward functions as data.",
       "Geometry; observations", "DERIVABLE", "yes", "R695"),
    op("PHG05", "3.1, 7.1", "The edition's rows for every anchor (AN-1's holder, AN-2, AN-3) for build_particle's "
       "inventory.", None, "owed (rows; held at lib-anchors c1)", "C0, C12",
       "the rows themselves.", "Granularity (s = hbar); observations", "OBSERVATION decides", "yes", "R698"),
    op("PHG06", "3.3, 3.5, 7.1 step 2", "select_form(a) on the five spaces where no Form is selected (K_S and K_I "
       "among them); on K_Q and K_C sufficient, not unique.", None, "owed derivation (build-particle-overview c2)",
       "C3, C5: the empty store and the band are read on Forms not yet selected",
       "a selector derivation for each space (a constraint-based choice).", "Geometry; observations as constraints",
       "DERIVABLE (constraint-based) / OBSERVATION decides", "yes", "R102"),
    op("PHG07", "3.8; card c2",
       "store_pairing_bound_and_freedom: in every real inner-product space, with E_s = |Z_s|^2/2 and "
       "B_Hf = <Z_H, Z_f>/2: (i) B_Hf^2 <= E_H E_f; (ii) E_f = 0 implies B_Hf = 0; (iii) if E_H > 0 and every "
       "E_f > 0, every finite table r_f >= 0 is g E_H E_f c_f with g > 0 and c_f in [0, 1], in every order.",
       "store_pairing_bound_and_freedom", "to come",
       "C8: the bound, light's zero rate under the direct-pairing reading, and 'no order is predicted'",
       "only the hold on proofs: pure mathematics (Mathlib's Cauchy-Schwarz and an explicit scale); then its "
       "physics derivation (a10) and one independent check.",
       "Geometry (the stores' vectors); no observation", "DERIVABLE (pure mathematics)", "yes", None),
    op("PHG08", "3.4; card c3",
       "turn_signs_agree: for every group with a central z and every linear T intertwining D_in with "
       "D_orb (x) (x)_k D_k, z acting by signs eps_in, 1, eps_k: T != 0 implies eps_in = prod_k eps_k.",
       "turn_signs_agree", "to come (held by space-spin, its card S7)",
       "C4: no parent of half-odd spin gives four charged leptons or two photons",
       "only the hold on proofs and the freeze at its holder (pure mathematics).",
       "Geometry (the spin space's full turn)", "DERIVABLE (pure mathematics)", "yes", "R474"),
    op("PHG09", "3.4", "The transition's hypotheses for each split: a linear amplitude that keeps the turns (it "
       "intertwines them), a single-valued orbital part, no other participant that carries a turn; M1 (a turn of "
       "a body acts on K_S by T_g).", None, "owed derivation (UNTRACED)",
       "C4: the turn signs read as physics",
       "what the Collapse does on the spin space at a split (the Collapse's property C19); M1 (Geometry Y46).",
       "Collapse (a transition intertwines the turns); Geometry (M1)",
       "DERIVABLE from the Collapse and the Geometry, or JUST IS candidate (a property of the Collapse)", "yes",
       None),
    op("PHG10", "3.4", "transverse_plane: the plane across a ray returns after one turn, R_n(2 pi) the identity on "
       "it (particle-photon c2).", "transverse_plane", "to come (held by particle-photon)",
       "C4: light's full-turn sign +1", "only the hold on proofs (pure mathematics).", "Geometry (M3)",
       "DERIVABLE (pure mathematics)", "yes", None),
    op("PHG11", "3.5, 3.6, 3.7, 3.8", "A3-M: the momentum of an energy H moving at V is HV/C^2 for every body and "
       "every store, traced to the Collapse and Granularity.", None, "owed derivation (UNTRACED)",
       "C5 (the invariant at every speed), C6, C7 (each daughter's invariant), C8 (light's stores)",
       "the Collapse's route to the momentum step (four statements not on file).",
       "Collapse; Granularity (momentum is derived from them)", "DERIVABLE", "yes", "R022"),
    op("PHG12", "3.6, 3.8", "NONNEG-BIND: no entry of a body is negative.", None, "owed derivation (UNTRACED)",
       "C6 (every positive store rides the centre's clock where SA-5 holds), C8 (light's co-moving stores empty)",
       "a derivation of the sign of every entry, binding included.",
       "Geometry (the stores); Collapse (the allocation)", "DERIVABLE", "yes", "R505"),
    op("PHG13", "3.6; n2", "The ownership map: which local energies are one whole's distinct stores, and how "
       "binding enters, for the Higgs as for every whole.", None, "owed derivation (UNTRACED)",
       "C6: how D_H divides among the stores",
       "the map itself; where the rest energy is encoded is set aside by the author (3 December 2026).",
       "Geometry (the stores); Collapse (the allocation of a whole's rest energy, C30)", "DERIVABLE", "yes",
       "R442"),
    op("PHG14", "3.5", "I-store: the whole rest energy read as one store (e = D, B = 0) for the band test.", None,
       "UNTRACED", "C5: the single-store witness",
       "a derivation that one store carries the listed total, or the census read with B free (then no band can "
       "fail).", "Geometry (K_I); Collapse (the allocation)", "DERIVABLE", "yes", None),
    op("PHG15", "3.6", "C3's remaining parts at attr-amount-of-energy: every_store_on_the_centre_clock (a), (b), "
       "(c), (e) to (g) for N entries in their own spaces, and (b'), (g').", "every_store_on_the_centre_clock",
       "proved in scratch (parts) / to come (b', g')", "C6: the carriage of positive stores",
       "the freeze, and the parts still to state.", "Geometry (the stores' clocks)", "DERIVABLE", "yes", "R629"),
    op("PHG16", "3.6", "gamma-STORE and INV-STORE: each store's action written in its own time; each entry of "
       "nonzero energy keeps its own invariant.", None, "owed derivation (UNTRACED)",
       "C6: which clock each store keeps as physics", "a derivation from the Collapse and Granularity.",
       "Collapse (the clock a store keeps after a collapse, C31); Geometry (Y19)", "DERIVABLE", "yes", "R502"),
    op("PHG17", "3.8", "co_moving_stores_empty: in every light preparation, every store moving with it has zero own "
       "energy, as one statement (attr-amount-of-energy card c2).", "co_moving_stores_empty",
       "to come (held by attr-amount-of-energy)", "C8: E_gamma = 0",
       "the card at its holder, on NONNEG-BIND and A3-M.", "Geometry (the stores of light)", "DERIVABLE", "yes",
       None),
    op("PHG18", "3.7, 3.8", "rest_invariant_superadditive: for every finite family with C|P_k| <= H_k, the own "
       "invariants add to at most the invariant of the sum (general-batch-1's checked draft).",
       "rest_invariant_superadditive", "proved in scratch (checked AGREE, not frozen)",
       "C7: free pairs and groups of daughters; C8 through photon_empty", "the freeze and placement after the hold.",
       "Geometry (M3,1)", "DERIVABLE (mathematics)", "yes", None),
    op("PHG19", "3.7; n9", "GEO-X-17: the pairing between two spaces or stores, with its data and its response; a "
       "zero pairing or a tilt.", None, "owed derivation (a definition held by object-geometry 3.9); the decision "
       "set aside by the author", "C7: where any interaction energy of the Higgs with a partner would enter",
       "the definition with its data; the decision is set aside.", "Geometry", "DERIVABLE (the definition) / "
       "OBSERVATION decides (the value)", "yes", "R107"),
    op("PHG20", "3.8, 3.9", "survival_product (D-1) and channel_shares (D-8): freeze and placement.",
       "survival_product, channel_shares", "proved in scratch (collapse-decay's checked draft)",
       "C8 (the shares), C9 (survival)", "the freeze after the hold.", "Collapse", "DERIVABLE", "yes", "R255"),
    op("PHG21", "3.5", "decay_totals_of_conservation (D-6): every conserved total of the daughters equals the "
       "parent's, on A3 with ROLLS-OCCUR at the parent's own wave.", "decay_totals_of_conservation",
       "proved in scratch (checked AGREE AFTER CORRECTION C1)", "C5: the daughters' invariant is the parent's",
       "the freeze; DAUGHTER-PARTITION (UNTRACED).", "Collapse (keeps every total; groups its outcome)",
       "DERIVABLE", "yes", "R132"),
    op("PHG22", "3.9", "survival_read_by_observer (D-5): S_A(t) = S(int_0^t f/gamma dt'), on moving_observer_reads.",
       "survival_read_by_observer", "to come (collapse-decay; ROOT-G)", "C9: survival as each observer reads it",
       "a2 at collapse-decay; if it is a substitution into moving_observer_reads, no new proof.",
       "Collapse; Geometry (M3,1 clocks)", "DERIVABLE (by substitution, if it is one)", "yes", None),
    op("PHG23", "3.9; n5", "The epochs: the length of one collapse step on each space, so the opportunity rate r "
       "apart from the share p.", None, "owed derivation", "C9: the width and the split times from the three objects",
       "a derivation from the Collapse and Granularity, or an observation that reads p on its own (central "
       "insight 36).", "Collapse (C60); Granularity (the least step)", "DERIVABLE / OBSERVATION decides", "yes",
       "R083"),
    op("PHG24", "3.10", "inertia_admitted_image (space-inertia c1): on D-SPACE with s = hbar, the common phase gives "
       "{0} u [hbar nu_I, inf), the time return hbar nu_I N.", "inertia_admitted_image", "to come",
       "C10: the floor or the ladder", "its derivation first.", "Granularity; Geometry (K_I)", "DERIVABLE", "yes",
       "R501"),
    op("PHG25", "3.10", "census_on_admitted_image (pattern-inertia c2): the set of nu_I > 0 at which every census "
       "reading meets the axiom's image, under I-store.", "census_on_admitted_image", "to come",
       "C10: the census's constraint on nu_I", "its derivation first; c1 above.",
       "Granularity; observations (census edition 5)", "DERIVABLE", "yes", None),
    op("PHG26", "3.10; n1", "K-I.1 and TRIP-DOMAIN: which cycle a complete inertia wave closes, and which waves "
       "make their own trips.", None, "not yet understood (K-I.1 NOT FIXED)",
       "C10, and n1 (why the store takes the observed amplitude)", "a derivation of the cycle, or an observation "
       "that decides.", "Granularity (TRIP-DOMAIN, READ-TURN)", "JUST IS candidate, or OBSERVATION decides", "yes",
       "R053"),
    op("PHG27", "3.11; n8", "R-PROBE: how an outside probe registers an internal mode; here, whether the Higgs's "
       "electric cell is empty or an occupied neutral wave.", None, "owed derivation",
       "C11: which electric wave the Higgs holds", "a forward map from an internal mode to what a probe registers.",
       "Collapse (what a tagging registers, C29); Geometry (Y61)", "DERIVABLE / OBSERVATION decides", "yes",
       "R710"),
    op("PHG28", "3.8; n3", "Which options the Higgs's split offers the Collapse: how a neutral pattern's content "
       "passes into light and into the other channels, and its overlap with light and charge.", None,
       "not yet understood", "C8: the channel shares from the three objects",
       "the options Granularity passes at the split; the Collapse's workings are out of scope (registry 2.1).",
       "Granularity (the options); Collapse (draws among them); Geometry (the overlap)",
       "DERIVABLE (the options) / JUST IS (the workings, out of scope)", "yes", None),
    op("PHG29", "3.2; n4", "The production rate: which options a collision offers the Collapse.", None,
       "not yet understood (bsm-pattern n3, bsm-new-particles n1)", "C2: a produced yield from the three objects",
       "the options of an encounter.", "Granularity; Collapse", "DERIVABLE", "yes", None),
    op("PHG30", "n6", "How an outside reflection acts on every occupied space, and so the Higgs's parity.", None,
       "not yet understood", "the census's P NOT-GIVEN; HG-D02 as a constraint",
       "the action of a reflection on each Form.", "Geometry (each Form)", "DERIVABLE / OBSERVATION decides",
       "yes", None),
    op("PHG31", "3.3; n7", "How the daughters' directions follow from the parent: the Collapse on the spin space "
       "with the daughters' own packets.", None, "not yet understood",
       "C3: the angular readings on M3 as a construction", "the spin part of angular momentum at a collapse.",
       "Collapse (C18); Geometry (the daughters' Geometry, Y51)", "DERIVABLE", "yes", None),
    op("PHG32", "7.6; a1", "The census row CEN-0007 and the summary table's Higgs lines (fractions, strengths, "
       "cross sections, modifiers) read at every printed digit, each labelled.", None, "owed (data)",
       "C1, C2, C8: the observations at full precision", "the summary table read again on the PDF on file "
       "(its extracted text shifts its columns).", "observations", "OBSERVATION", "SPECIFIC by nature (data of one "
       "row; no proof)", None),
    op("PHG33", "7.6; a4", "HG-D01 to HG-D10 read at their sources with every printed digit; a search for a "
       "published peak position in bins of the parent's speed (DO-7's instance), 'none on file' if none.", None,
       "owed (data)", "C6: the observation that decides which clock each store keeps",
       "the sources read; the binned result, if one exists.", "observations", "OBSERVATION decides",
       "SPECIFIC by nature (data; no proof)", None),
    op("PHG34", "3.5", "L6: higgs_preparation_combination renamed without the particle's name and moved into "
       "space-inertia 3.4's general module, its docstring without the Higgs.", "higgs_preparation_combination",
       "owed (a Lean task, no proof change; queue HG1)", "C5", "the rename at the next Lean round.",
       "Geometry (K_I)", "DERIVABLE (already proved; a rename)", "yes", None),
    op("PHG35", "3.12", "The higgs row entered at the census's digits as a constraint, and nAH marked a variable "
       "of a preparation (lib-anchors c1's inputs; queue HG4).", None, "owed (lib-anchors c1)",
       "C12: no Form constant fixed; the peak sets one amplitude",
       "lib-anchors c1's regenerated register.", "Granularity (one amplitude per species, G37); observations",
       "OBSERVATION (an anchor of a preparation)", "yes", None),
    op("PHG36", "3.4, 3.8; a10", "The physics derivations of cards c2 and c3 (one short proof in physics beside "
       "each Lean proof, not load bearing).", None, "owed", "C4, C8",
       "the cards themselves first (after the hold).", "Geometry", "DERIVABLE", "yes", None),
    op("PHG37", "3.5", "SR-AT-PLACE: whether SR-1 replaces the imported special relativity at a place inside "
       "moving_observer_reads, so that SA-5 rests on A3 with the anchor only.", None, "owed derivation",
       "C5: the invariant at every speed below C", "SR-1's premises traced (A3-M among them).",
       "Collapse; Granularity; Geometry (M3,1)", "DERIVABLE", "yes", "R113"),
    op("PHG38", "3.11", "Document 6's L10 (UNTRACED) and the reversal of free paths R (HINT), under the fall at "
       "every velocity.", None, "UNTRACED", "C11: the fall", "a derivation of L10; R stands as the author's hint.",
       "Geometry (M3,1)", "DERIVABLE (L10) / JUST IS candidate (R)", "yes", None),
    op("PHG39", "3.5, 3.9", "ROLLS-OCCUR at the parent's own wave: a roll occurs at the input that collapses.",
       None, "JUST IS candidate (registry 2.1)", "C5 (the daughters' sums), C9 (a share at every collapse)",
       "the author's decision on the registry entry.", "Collapse (C03)", "JUST IS candidate", "yes", "R692"),
    op("PHG40", "n2", "Where each entry of the complete amount sits: how the universe encodes the rest energy.",
       None, "set aside by the author's word (3 December 2026)", "n2: the division among stores",
       "set aside: 'For now, we don't know how the universe encodes the rest energy.'", "Geometry (M3,1 and the "
       "internal spaces); conservation A3.1", "DERIVABLE (in the author's word; set aside)", "yes", "R001"),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    pr("Collapse", "workings-out-of-scope", "The Collapse occurs; how it works, including how a neutral pattern's "
       "content passes into light, is out of scope.", "JUST IS (registry 2.1)", "3.8, 3.9; n3", None, "C01"),
    pr("Collapse", "keeps-every-conserved-total", "Every total A3 declares conserved, the energy and the momentum "
       "among them, is the same before and after every collapse, summed over the daughters; so the daughters' "
       "invariant is the parent's.", "DERIVED (collapse_keeps_of_conservation, reviewed; D-6 "
       "decay_totals_of_conservation, checked draft, on ROLLS-OCCUR at the parent's own wave)", "3.5, 3.8",
       "R132", "C02"),
    pr("Collapse", "rolls-occur-at-the-parent", "A roll occurs at the parent's own wave.",
       "JUST IS candidate (registry 2.1)", "3.5, 3.9", "R692", "C03"),
    pr("Collapse", "acts-on-each-space-separately", "The Collapse acts no finer than an internal space, on each "
       "space on its own; lifetimes need no space of their own (the author, 27 November 2026, a hint).",
       "JUST IS (registry 2.2, its second clause)", "3.9", None, "C08"),
    pr("Collapse", "draws-among-granularity-options", "The Collapse draws only among the options Granularity passes.",
       "DERIVED in the form of COLLAPSE-DEF's Choice; SOUND NOT YET UNDERSTOOD", "3.8", "R027", "C10"),
    pr("Collapse", "odds-share-of-physical-volume", "The odds of an option are its share of physical volume "
       "(ODDS-1); the channel shares are odds over the options a split offers.",
       "DERIVED on UNTRACED premises (settled on file as the odds' form)", "3.8", "R029", "C11"),
    pr("Collapse", "momentum-step", "A3-M: the momentum of an energy H moving at V is HV/C^2, for every store; "
       "under SA-5's invariant, each daughter's invariant and light's empty stores.", "NOT YET UNDERSTOOD",
       "3.5, 3.6, 3.7, 3.8", "R022", "C17"),
    pr("Collapse", "daughters-directions", "How the daughters' directions follow from the parent: the spin part of "
       "angular momentum at a collapse.", "NOT YET UNDERSTOOD", "3.3; n7", None, "C18"),
    pr("Collapse", "transition-intertwines-the-turns", "At a split, the transition keeps the turns (it intertwines "
       "the parent's representation with the daughters'), with a single-valued orbital part and no unseen "
       "participant that carries a turn; then the full-turn signs agree.",
       "NOT YET UNDERSTOOD (UNTRACED hypotheses of card c3's physics)", "3.4", "R474", "C19"),
    pr("Collapse", "what-a-tagging-registers", "What a registration reads of an internal mode: whether the Higgs's "
       "electric cell is empty or an occupied neutral wave.", "NOT YET UNDERSTOOD (R-PROBE)", "3.11; n8", "R710",
       "C29"),
    pr("Collapse", "rest-energy-allocation", "How a whole's rest energy is shared among its stores, binding "
       "included, and which modes it holds through a decay.", "NOT YET UNDERSTOOD", "3.6; n2", "R442", "C30"),
    pr("Collapse", "stores-clocks", "Which clock each store keeps after a collapse; whether any store of the Higgs "
       "runs off the centre's clock.", "NOT YET UNDERSTOOD (the motion's part DERIVED by pair_iff)", "3.6",
       "R502", "C31"),
    pr("Collapse", "lifetimes-and-widths", "The survival of a whole is the product of the shares that keep it "
       "whole; its width and split times from the three objects.", "DERIVED (the product form: survival_product, "
       "checked draft); NOT YET UNDERSTOOD (the shares and times for a named whole)", "3.9; n5", "R255", "C32"),
    pr("Collapse", "outcome-form", "Which options a split offers and the form of its outcome: how the Higgs's "
       "content passes into its channels.", "NOT YET UNDERSTOOD (COLLAPSE-FORM set aside)", "3.8; n3, n4", "R072",
       "C35"),
    pr("Collapse", "groups-outcome-into-wholes", "A collapse groups its outgoing content into outgoing wholes "
       "(DAUGHTER-PARTITION).", "NOT YET UNDERSTOOD; JUST IS candidate", "3.5", None, "C54"),
    pr("Collapse", "opportunity-rate-per-space", "The opportunity rate of collapses on each space; a lifetime "
       "alone fixes only the product of the rate and the share.", "NOT YET UNDERSTOOD (the rate); DERIVED "
       "(rate_anchor: the product only)", "3.9; n5", "R083", "C60"),
    pr("Granularity", "standing-wave-axiom", "A wave exists exactly when one trip round its turn multiplies it by a "
       "whole turn.", "JUST IS as it stands (AXIOM, the author's yes)", "3.3, 3.10, 3.11", None, "G02"),
    pr("Granularity", "whole-values", "The admissible standing waves: charge 0 on the lattice; magnitude 0 on the "
       "winding k = 0.", "DERIVED on the standing-wave axiom (lattice_iff, electric_return, spin_projection)",
       "3.3, 3.11", None, "G01"),
    pr("Granularity", "unit-s-equals-hbar", "One unit s = hbar on every internal space.",
       "JUST IS (registry 3.1: OBSERVED, used as the anchor)", "3.10, 3.12", None, "G03"),
    pr("Granularity", "energy-floor-or-ladder-on-KI", "On the standing-wave axiom the inertia store's energy has "
       "the floor {0} u [hbar nu_I, inf) on the common phase or the ladder hbar nu_I N on the time return.",
       "DERIVED per space in statement (space-inertia 3.8); its card to come", "3.10", "R501", "G08"),
    pr("Granularity", "trip-domain", "Which waves make their own trips (D-SPACE or D-JOINT).",
       "JUST IS candidate, or OBSERVATION decides", "3.10", "R053", "G09"),
    pr("Granularity", "which-cycle-on-KI", "Which closed cycle a complete inertia wave closes (K-I.1).",
       "NOT YET UNDERSTOOD", "3.10; n1", None, "G10"),
    pr("Granularity", "admission-on-five-spaces", "The admission test on the spaces where no Form is selected, the "
       "spin and the inertia spaces among them.", "NOT YET UNDERSTOOD (MISSING)", "3.3, 3.5", "R045", "G11"),
    pr("Granularity", "which-rest-energy-admitted", "Which whole waves are admitted, and at which rest energy: why "
       "the inertia store takes the observed amplitude.", "NOT YET UNDERSTOOD; HINT", "n1", None, "G34"),
    pr("Granularity", "one-amplitude-per-species", "Each species has its own amplitude: the Higgs's nAH is a "
       "variable of a preparation that its peak fixes, not a constant of a Form.",
       "JUST IS candidate (anchors)", "3.12", None, "G37"),
    pr("Granularity", "stores-of-zero-own-energy", "Light's co-moving stores have zero own energy, so light's "
       "direct pairing with any store is zero.", "NOT YET UNDERSTOOD (as one statement: co_moving_stores_empty to "
       "come, on NONNEG-BIND and A3-M)", "3.8", None, "G39"),
    pr("Granularity", "fixes-E-over-omega", "Granularity fixes E/omega, not E: the whole-turn test does not fix the "
       "inertia store's energy by itself.", "DERIVED", "3.5, 3.10", None, "G43"),
    pr("Geometry", "seven-internal-spaces", "M3,1 and seven internal spaces, one per attribute; the '+' claims no "
       "product, no shared metric, no coupling; the angle between two spaces is not yet defined.",
       "JUST IS (registry 1.0 to 1.7; axiom A2)", "3.1, 3.7", None, "Y02"),
    pr("Geometry", "full-turn-sign", "One full turn multiplies a function of winding k by (-1)^k; on K_S the sign "
       "is (-1)^(2j).", "DERIVED (space-spin 3.6 (ii); spin_character_parity)", "3.4", "R471", "Y06"),
    pr("Geometry", "each-form", "The spin Form and the inertia Form as their selectors would output them.",
       "NOT YET UNDERSTOOD (UNTRACED, selected)", "3.3, 3.5", "R102", "Y07"),
    pr("Geometry", "attribute-sets-a-floor", "On K_I every positive energy occurs at every degree: the listed band "
       "fixes one total, never a Form constant.", "DERIVED (inertia_positive_range; space-inertia 3.4)", "3.5",
       None, "Y13"),
    pr("Geometry", "constants-of-each-form", "The Higgs's row fixes no constant of any Form.",
       "DERIVED (constants_procedure; nuisance_amplitude_rank)", "3.12", None, "Y14"),
    pr("Geometry", "clock-is-the-body's", "Every internal wave of a whole keeps the whole's clock; which store "
       "keeps which clock no reading of the whole's motion decides.", "DERIVED (a DEFINITION, and DERIVE-ENERGY-C3)",
       "3.6", None, "Y15"),
    pr("Geometry", "separate-laws-and-the-pairing", "The law of each space holds no state of another (GEO-X-9), so "
       "every partner's rest energy has zero derivative in the Higgs's amplitude; the pairing between two spaces "
       "(GEO-X-17) is where an interaction would enter.", "DERIVED as a definition (the type; "
       "zero_mixed_derivative); which pairing: NOT YET UNDERSTOOD", "3.7; n9", "R107", "Y21"),
    pr("Geometry", "the-fall", "Every carrier of energy falls at -C^2 grad ln f in every arrangement that does not "
       "change in time.", "DERIVED (Document 6, 3.5 (ii), (iv); L10 UNTRACED)", "3.11", None, "Y25"),
    pr("Geometry", "exact-reversal", "An exact reversal on the seven Forms: the charge reversed, every store's "
       "energy kept.", "DERIVED (charge_odd, stores_even, rest_even)", "3.11", None, "Y38"),
    pr("Geometry", "changes-of-observer", "SA-5 for a whole: H = gamma E0, P = gamma E0 V/C^2, the invariant the "
       "same at every speed below C.", "DERIVED in the earned direction (SR-1); A3-M UNTRACED", "3.5", "R113",
       "Y44"),
    pr("Geometry", "spin-lift-M1", "A turn of a body acts on K_S by T_g.", "UNTRACED", "3.3, 3.4", None, "Y46"),
    pr("Geometry", "where-each-entry-sits", "Where each entry of the complete amount sits.",
       "DERIVED in part; NOT YET UNDERSTOOD for the rest energy (set aside)", "n2", "R001", "Y48"),
    pr("Geometry", "ownership-and-nonneg-bind", "A whole's stores: the ownership map and NONNEG-BIND.",
       "NOT YET UNDERSTOOD", "3.6, 3.8", "R505", "Y49"),
    pr("Geometry", "daughters-geometry", "The daughters' Geometry: their directions and decay planes from the "
       "parent.", "NOT YET UNDERSTOOD", "3.3; n7", None, "Y51"),
    pr("Geometry", "forward-map", "A forward map from an internal wave to what a tag registers.",
       "NOT YET UNDERSTOOD (central insight 13; R-PROBE)", "3.11; n8", "R710", "Y61"),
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
                   "names the row of library/LEDGER_<OBJECT>.md where the same property stands (the field's name "
                   "kept from the model's schema, for the merge).",
                   "rows": PROPS}, fh, ensure_ascii=False, indent=1)
    print("open proofs:", len(OPEN), "with a register id:", sum(1 for r in OPEN if r["register_id"]))
    print("object properties:", len(PROPS), dict(Counter(p["object"] for p in PROPS)))


if __name__ == "__main__":
    main()
