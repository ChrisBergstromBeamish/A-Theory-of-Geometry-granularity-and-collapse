# make_json.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for particle-z, from the rows below (each
# read off the page particle-z.html and its SPEC; nothing derived). Adapted in form from
# TR\docs\particle-electron\tools\make_json.py by BUILD-particle-z, 6 December 2026.
# Run: python -I -B -X utf8 make_json.py
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "particle-z"
WRITTEN = ("Sunday 6 December 2026, 14:33 PST (by date), by BUILD-particle-z (build wave 7), from the page "
           "particle-z.html and its SPEC; nothing derived, no proof written (the author's hold on proofs until every "
           "wave is built); the weak mechanism stays set aside")

G3 = "Geometry; Granularity; Collapse"


def op(key, ref, statement, lean, state, claim, missing, objects, kind, general, reg):
    return {"id": key, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": reg}


OPEN = [
    op("PZ01", "3.1, C0; card c1",
       "z_instance: the substitution W = the Z's observed preparations (census row CEN-0006 as a constraint) into "
       "build_particle, exporting for each internal space its Form, the reading, the admission verdict, each "
       "constant's state, the reversal reading itself and the separating options with the invisible share at its "
       "labels; steps: electric_return and lattice_iff at q = 0 (m = 0), spin_projection at j = 1, the four "
       "NO-READING certificates and the band test, D-6 and 3.7 on the Z's options with D-8's sum for the invisible "
       "share, constants_procedure, reverse at the all-zero reversed readings.",
       "z_instance", "to come",
       "C0 and the export of every point (the Z's row, cited by unify-weak V3.7, particle-higgs, pattern-flavour, "
       "pattern-gravitational-coupling 2.6)",
       "build_particle with its gaps closed (december, X-g, the anchors' rows, the export on M3 + M1); the "
       "substitution of W waits on III-36's stop (the primary reductions not on disk); the freeze of the decay "
       "draft; the author's yes by name (a worked example).",
       G3 + "; observations: census edition 5, CEN-0006; the Z listing",
       "DERIVABLE (a substitution into a general statement)",
       "SPECIFIC: an instance; its general form is build_particle (R441), on file as a checked draft", None),
    op("PZ02", "3.1, 7.1", "build_particle: the one general construction of which every particle document is an "
       "instance (build-particle-overview c1), with its bindings december, the anchors' rows and the export's "
       "readings on M3 + M1.", "BuildParticleOverview.build_particle",
       "to come (drafted with GAPs, checked)", "C0",
       "the bindings december (R695); the inventory of the anchors' rows (R698); the joint gap X-g (R436); the "
       "export on M3 + M1 (R702).", G3, "DERIVABLE", "yes", "R441"),
    op("PZ03", "3.1", "X-g: for the Z, the set of its histories and the realized restriction to each internal "
       "space, so that one common preparation is read on every space.", None, "owed derivation",
       "C0, C1 (the seven readings belong to one prepared Z)",
       "a definition of the history set of a whole and of its restriction to each space (Collapse C25, Geometry "
       "Y26).", G3, "DERIVABLE", "yes", "R436"),
    op("PZ04", "3.1, 3.2, 3.3", "select_form on the five spaces where none is selected, and the admission G_a "
       "there; the electric Form's P1 to P6 and the spin Form's A1 to A3 and M1 traced.", None,
       "owed derivation", "C1 to C3 (the Forms on which the Z's readings are admitted)",
       "the selectors (SEL-01 is sufficient, not unique, on K_Q; K_C sufficient, not unique; none on five) and "
       "the admission on five spaces.", "Geometry; Granularity", "DERIVABLE", "yes", "R102"),
    op("PZ05", "3.4; card c2", "wz_rest_energies: D_W, D_Z and D_W/D_Z as functions of the Forms' constants "
       "from the stores the W and the Z occupy, their Granularity and the strengths, or the exact statement that "
       "is not yet understood (NYC-6, WZ-3).", "wz_rest_energies",
       "to come (a stub, held by particle-w)", "C4's last clause; the title's 'not yet understood'",
       "each space's Form; the Granularity of each store (IN1); the strengths (CC3, NOT YET SHOWN); held by "
       "particle-w.", G3 + "; observations: CEN-0004, CEN-0006", "DERIVABLE",
       "yes (one statement for the W and the Z)", None),
    op("PZ06", "3.6, 7.3 z1", "z1: which neutral wholes make the Z's invisible share, and how many kinds there are.",
       None, "owed derivation (not yet understood)", "C6 (the invisible share names no daughter)",
       "a width per species derived or read on its own; an identified invisible daughter; no tag is read.",
       "Collapse (the channel shares); Granularity (which wholes are admitted); observations: S007NE, S007NI, "
       "the invisible width", "OBSERVATION decides (an identified invisible daughter or a per-species width read on "
       "its own)", "yes", None),
    op("PZ07", "3.2, 7.3 z2", "z2: whether the Z's electric store is empty, a line wave, or two counter-circulating "
       "parts with J1 + J2 = 0 (III-75); the same statement as particle-higgs n8.", None,
       "owed derivation (not yet understood)", "C2 (the Z's 0 holds three states)",
       "what a registration reads of a whole's electric store (R-PROBE, central insight 25; the forward map, "
       "insight 13).", "Collapse (what a registration reads, C29); Geometry (the electric Form)",
       "OBSERVATION decides (a reading of a tagged neutral whole's electric store)",
       "yes (every neutral whole: the Z, the Higgs)", None),
    op("PZ08", "3.5, 3.6, 7.3 z3", "z3: what gives each Z channel its share q_f, the observed dependence of the "
       "shares on the daughters' electric readings included (the comparison theory draws it through the mixing "
       "angle).", None, "owed derivation (not yet understood)", "C5, C6",
       "a derivation of the channel shares from the Collapse's odds on Granularity's options (D-8 holds the form, "
       "not the values); the strengths are the weak mechanism, set aside.",
       "Collapse (odds, C11); Granularity (the passing options); Geometry (the daughters' Geometry, Y51)",
       "DERIVABLE (the form); the strengths set aside with the weak mechanism", "yes (every parent's channels)",
       None),
    op("PZ09", "3.7, 7.3 z4", "z4: whether the Z is its own reversal image as a wave (its full involution); which "
       "reversal reading is physical (result 9).", None, "owed derivation (not yet understood)", "C7",
       "an independently tagged preparation and its full involution (III-75); an observation decides result 9.",
       "Geometry (the decoders, Y40; the exact reversal, Y38); observations", "OBSERVATION decides", "yes",
       "R460"),
    op("PZ10", "3.5", "D-6 decay_totals_of_conservation: for every grouping of the outgoing modes, every conserved "
       "reading and every outcome the roll allows from the parent's own wave, the daughters' totals equal the "
       "parent's; with energy_closed (3.7): a channel whose daughters' rest energies add to more than the parent's "
       "is closed.", "CollapseDecay.decay_totals_of_conservation; CollapseDecay.energy_closed",
       "proved in scratch (checked: AGREE AFTER CORRECTION C1, applied)", "C5",
       "the batch freeze after the hold; ROLLS-OCCUR's formal reading (R692); DAUGHTER-PARTITION and "
       "DAUGHTER-READ (R661).", "Collapse (keeps every total; ROLLS-OCCUR); Granularity (passing options)",
       "DERIVABLE (DERIVED in scratch on A3 and ROLLS-OCCUR at the parent's own wave)", "yes", "R132"),
    op("PZ11", "3.6", "D-8 channel_shares and constant_channels: every channel's eventual share converges, the "
       "shares add to the sum of S_n p_n; with constant shares each is q_f/p, so they add to one.",
       "CollapseDecay.channel_shares; CollapseDecay.constant_channels", "proved in scratch (checked: AGREE)",
       "C6", "the batch freeze after the hold.", "Collapse (the shares of the separating options)",
       "DERIVABLE (DERIVED in scratch)", "yes", "R255"),
    op("PZ12", "3.4", "The Z's survival on its own clock: D-5 (S_A(t) = S(integral of f/gamma)) and its r p; "
       "the Z's Collapse constant (lib-anchors row Z, NOT FIXED); r apart from p.", None,
       "owed derivation (D-5 to come at collapse-decay); r p NOT FIXED", "C4 (no survival read)",
       "a survival reading of the Z (none on file: a width bears on survival only through LT-P15, IMPORT); D-5; "
       "a derivation of r from the Collapse and Granularity or a reading of p on its own (insight 36).",
       "Collapse (opportunity rate, C60); Granularity (the least step)",
       "OBSERVATION decides (a survival reading); DERIVABLE (r)", "yes", "R690"),
    op("PZ13", "3.3, inherited w2", "Which spin sector carries the Z's J = 1 (k = 0 with r = 1, or |k| = 2), or "
       "whether it lies on M3,1; a reading of J free of the helicity premise.", None,
       "owed derivation (held by particle-w, w2)", "C3",
       "the spin Form's sectors; an observation free of the coupling premise (none named).",
       "Geometry (the spin Form); Granularity (the windings)", "DERIVABLE (the sector); OBSERVATION decides "
       "(the free reading)", "yes (the W and the Z)", None),
    op("PZ14", "3.3", "Conservation of J at a collapse: the exchange between the spin part of angular momentum and "
       "a body's turning (SP5), under the momentum document's derivation.", None,
       "owed derivation (not yet understood)", "C3 (the census's 'law' relabelled as a citation)",
       "the spin part at a collapse (Collapse C18); PRODUCT-ODDS and APART-PASSES UNTRACED.",
       "Collapse; Granularity", "DERIVABLE", "yes", None),
    op("PZ15", "7.3 w4", "The production map for the neutral parent (III-76: stopped at the neutral production "
       "map, whole-store registration and primary scan); its inner workings out of scope, the totals and the odds "
       "not.", None, "owed derivation (the totals and the odds); the workings out of scope",
       "C0 (step 2 of the instance)", "the primary scan on disk; whole-store registration.",
       "Collapse (odds; workings out of scope); observations: the scan", "OBSERVATION decides (the primary scan) "
       "with DERIVABLE odds", "yes", None),
    op("PZ16", "3.8, inherited w3", "Whether the weak overlaps, or the Collapse on separate internal spaces, emit "
       "any whole, and whether a Z is one.", None, "owed derivation, SET ASIDE (the weak mechanism)",
       "C8 (WZ-5)", "the weak mechanism, set aside by the author's word.", "Collapse; Geometry (the overlap)",
       "DERIVABLE (set aside)", "yes", "R694"),
    op("PZ17", "3.8", "The hand in the Z's readings and the strengths of its channels (SLD's two settings, the "
       "tau polarization, the lepton asymmetries): ODD-SHARE and the strengths.", None,
       "owed derivation, SET ASIDE (the weak mechanism)", "C8",
       "the weak mechanism, set aside by the author's word; HAND-1's Z items stay observations.",
       "Collapse (what a decay's Collapse reads, C55)", "DERIVABLE (set aside)", "yes", "R693"),
    op("PZ18", "E1", "The pairing between two spaces (GEO-X-17): whether the Geometry holds one that joins the Z "
       "with light; the author's word keeps the possibility open (6 December 2026).", None,
       "owed derivation (a definition with its law of change)", "E1 (no statement on file joins the Z with light)",
       "a definition of the pairing with its data and the response calculated from it.",
       "Geometry (Y21, Y22)", "DERIVABLE", "yes", "R107"),
    op("PZ19", "3.4 to 3.8, 7.11", "Data: the Z listing read on its pages (the 16 rest-energy and 14 width "
       "measurements and which enter each average, the LHCb 2025 row included; every mode with its uncertainty "
       "and confidence level; the S-matrix readings with the interference term free; the tau polarization and "
       "the asymmetries); S007NE and S007NI at their source; SLD's A_LR and polarization at the paper, with "
       "statistical and systematic parts apart.", None, "owed (a data task)", "the instances of C4 to C8",
       "a reading of the listing's PDF and the papers at full precision (the text layer shifts).",
       "observations", "OBSERVATION", "yes (data)", None),
    op("PZ20", "3.1", "SpinCompositionEd3.r0006 regenerated on census edition 5 (J 'OBSERVED through an electroweak "
       "model') or marked an edition-3 read-back.", "ParticlePatterns.SpinCompositionEd3.r0006",
       "to come (a Lean task; no proof changes)", "none (a read-back)",
       "the regeneration after the hold.", "observations", "IMPORT (a read-back of listed labels)",
       "SPECIFIC (a read-back; no general form owed)", None),
    op("PZ21", "3.3", "The census's next edition: the Z's J premise 'conservation of J ... (law)' relabelled as a "
       "citation of the momentum document's derivation, never a law.", None, "owed (a census task)",
       "C3", "the census's next edition.", "observations", "IMPORT (a label)", "yes (every row with that premise)",
       None),
]


def pr(obj, prop, statement, status, serves, reg, ledger):
    return {"object": obj, "property": prop, "statement": statement, "status": status, "serves": serves,
            "register_id": reg, "ledger": ledger}


PROPS = [
    pr("Collapse", "workings-out-of-scope", "The Collapse occurs; how a collision's content passes into a Z and "
       "its daughters, and which outcome occurs, is out of scope.", "JUST IS (registry 2.1)", "3.5, 7.4 d1", None,
       "C01"),
    pr("Collapse", "keeps-every-conserved-total", "Every outcome the roll allows from the parent's own wave keeps "
       "every total A3 declares conserved: charge, baryon number, the amount of energy, momentum.",
       "DERIVED (collapse_keeps_of_conservation, reviewed; D-6 decay_totals_of_conservation, proved in scratch)",
       "3.2, 3.5", "R132", "C02"),
    pr("Collapse", "rolls-occur-at-the-parent", "A roll the dice allow occurs at the parent's own wave, so A3 is "
       "read on each allowed outcome.", "JUST IS candidate (registry 2.1); formal reading UNTRACED", "3.2, 3.5",
       "R692", "C03"),
    pr("Collapse", "separately-on-each-space", "The Collapse acts no finer than an internal space, and on each "
       "internal space separately; the author's hint of 28 November 2026 for the Z's decays.",
       "JUST IS (registry 2.2) for 'no finer'; JUST IS candidate or DERIVABLE for SEPARATE", "3.5, Section 1",
       None, "C08"),
    pr("Collapse", "one-whole-or-several-apart", "Every family a collapse produces is one complete whole, or two or "
       "more complete wholes with every pair apart.", "DERIVED (one_or_several)", "3.5", None, "C24"),
    pr("Collapse", "outgoing-wholes", "Each outgoing mode belongs to one outgoing whole whose reading is the sum "
       "over its modes (DAUGHTER-PARTITION, DAUGHTER-READ).", "NOT YET UNDERSTOOD; JUST IS candidate", "3.5",
       "R661", "C54"),
    pr("Collapse", "channel-shares-partition", "The channels partition the separating options; their eventual "
       "shares add to the whole chance to separate, and with constant shares each is q_f/p, so the shares add to "
       "one and the invisible share is what the visible shares leave.",
       "DERIVED (channel_shares, constant_channels; proved in scratch)", "3.6", "R255", "C32"),
    pr("Collapse", "what-gives-each-share", "What gives each Z channel its share, the dependence on the daughters' "
       "electric readings included.", "NOT YET UNDERSTOOD (z3); the strengths set aside", "3.5, 3.6", None,
       "C11"),
    pr("Collapse", "survival-and-width", "A width bears on survival only through a line model (LT-P15, IMPORT); "
       "no survival of the Z is read.", "NOT YET UNDERSTOOD", "3.4", "R690", "C32"),
    pr("Collapse", "opportunity-rate", "A lifetime fixes the product r p only; r per space needs a derivation "
       "or an independent reading of p.", "NOT YET UNDERSTOOD (rate_anchor DERIVED for the product)", "3.4",
       "R083", "C60"),
    pr("Collapse", "what-a-registration-reads", "What a registration reads of a whole's electric store, so "
       "whether the Z's store is empty, a line wave or two counter-circulating parts.", "NOT YET UNDERSTOOD (z2)",
       "3.2", None, "C29"),
    pr("Collapse", "spin-part-at-a-collapse", "At a collapse the spin part of angular momentum and a body's "
       "turning exchange so that the total is kept.", "NOT YET UNDERSTOOD", "3.3", None, "C18"),
    pr("Collapse", "momentum-from-collapse-and-granularity", "Momentum, linear and angular, comes from the Collapse "
       "and Granularity's filter by one logic; never added as a law.", "DERIVED where it stands (momentum)",
       "3.3", None, "C16"),
    pr("Collapse", "what-a-decay-reads-of-the-hand", "What a decay's Collapse reads of the moving doublet: the "
       "hand in the Z's readings.", "NOT YET UNDERSTOOD (set aside with the weak mechanism)", "3.8", "R693",
       "C55"),
    pr("Collapse", "allocation-of-rest-energy", "How the Z's rest energy is allocated among its stores.",
       "NOT YET UNDERSTOOD (w1, WZ-3)", "3.4", None, "C30"),
    pr("Granularity", "whole-values", "The Z's 0 and 1 pass the whole-turn test: a wave exists exactly when the "
       "action of a turn is a whole number of steps.", "DERIVED on the standing-wave axiom", "3.2, 3.3", None,
       "G01"),
    pr("Granularity", "one-unit", "s = hbar on every internal space.", "JUST IS (registry 3.1)", "3.2, 3.3", None,
       "G03"),
    pr("Granularity", "floor-not-energy", "At J_Q = 0 every E_Q >= 0 occurs: the reading 0 sets no electric "
       "energy.", "DERIVED (space-charge 3.6)", "3.2", None, "G08"),
    pr("Granularity", "admission-on-five-spaces", "The admission on colour, flavour, inertia, the gravitational "
       "coupling and the charge coupling.", "NOT YET UNDERSTOOD", "3.1", "R045", "G11"),
    pr("Granularity", "which-wholes-at-which-rest-energies", "Which whole waves are admitted, and at which rest "
       "energies: the Z's and the W's from their own stores.", "NOT YET UNDERSTOOD (WZ-3)", "3.4", None, "G34"),
    pr("Granularity", "partner-admissible", "The partner of an admissible wave is admissible.", "DERIVED", "3.7",
       None, "G31"),
    pr("Geometry", "seven-spaces", "M3,1 and seven internal spaces, one per attribute; the '+' claims no product "
       "of spaces; the angle between two spaces is not yet defined.", "JUST IS (registry 1.0 to 1.7)", "3.1",
       None, "Y02"),
    pr("Geometry", "each-form", "The Form of each internal space (sufficient, not unique, on K_Q and K_C; none "
       "selected on five).", "NOT YET UNDERSTOOD from the theory", "3.1 to 3.3", "R102", "Y07"),
    pr("Geometry", "three-neutral-states", "On the electric Form at J_Q = 0: the empty store, the line wave and "
       "two counter-circulating parts.", "DERIVED (space-charge 3.5, 3.6, 3.10)", "3.2", None, "Y13"),
    pr("Geometry", "pairing-between-spaces", "The Geometry may hold a pairing between two spaces; none on file "
       "joins the Z with light.", "DERIVED as a definition; its law NOT YET UNDERSTOOD", "E1", "R107", "Y21"),
    pr("Geometry", "separate-free-actions", "On separate free actions no other pattern gives the Z its rest "
       "energy.", "DERIVED (zero_mixed_derivative, GEO-X-9)", "3.4", None, None),
    pr("Geometry", "exact-reversal", "An exact reversal acts on every whole at equal energy; the Z's image reads as "
       "the Z.", "DERIVED on AS-P03 to AS-P09 (UNTRACED)", "3.7", "R514", "Y38"),
    pr("Geometry", "which-decoder", "Which reversal reading is physical; whether the Z is its own image as a "
       "wave.", "NOT YET UNDERSTOOD (z4)", "3.7", "R460", "Y40"),
    pr("Geometry", "daughters-geometry", "The Geometry of the Z and its daughters: their joint amplitude and which "
       "are apart.", "NOT YET UNDERSTOOD", "3.5", "R557", "Y51"),
    pr("Geometry", "the-fall", "A free Z on a platform accelerates at -C^2 grad ln f, its amount of energy not "
       "entering.", "DERIVED (Document 6, 3.5 (ii))", "3.8", None, "Y25"),
    pr("Geometry", "stores-of-a-whole", "Which local energies of the Z are its distinct stores.",
       "NOT YET UNDERSTOOD", "3.4", None, "Y49"),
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
                   "file. The Collapse's workings are out of scope: its rows state what is needed of it. 'ledger' "
                   "names the row of library/LEDGER_<OBJECT>.md where the same property stands.",
                   "rows": PROPS}, fh, ensure_ascii=False, indent=1)
    print("open proofs:", len(OPEN), "with a register id:", sum(1 for r in OPEN if r["register_id"]))
    print("object properties:", len(PROPS), dict(Counter(p["object"] for p in PROPS)))


if __name__ == "__main__":
    main()
