# make_open_proofs.py: writes ..\OPEN_PROOFS.json, the list of the Lean statements and owed derivations the
# page force-electrostatic-overlap waits on (BUILD_WAVE_1_MESSAGE.md, "The open-proofs list", added
# 6 December 2026 on the author's word: "we'll have a list of lean proofs that we're waiting on. We'll look at
# the lean proofs as a batch"). The frozen rows take their Lean text from plan\FROZEN.json, unchanged.
# Fields: doc, ref, statement, lean (the Lean text where a card exists), lean_name, state, claim_served,
# missing, objects, kind, general.
# Run: python -I -B -X utf8 make_open_proofs.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(DOC))
DOC_ID = "force-electrostatic-overlap"
OUT = os.path.join(DOC, "OPEN_PROOFS.json")

PLACE = ("Nothing mathematical: it is proved in the derivation's scratch Lean (three standard axioms); it waits on "
         "the Lean writer of its root to write it there, then kernel replay and one independent review of the placed Lean.")

# words for each frozen statement, at full strength: (ref, words, claim served, objects, general)
FROZEN_WORDS = {
    "offset_zero_on_region_iff_factor_const": (
        "3.5 (iii)",
        "For every real vector space E of places, every factor w : E → ℝ and every region V with w > 0 on V: every "
        "share p ≥ 0 with Σp > 0 on every finite set of places in V has its centre of odds at its own centre exactly "
        "when w takes the same value at every place of V.",
        "claim item 4: the null inside a charged shell, read as a factor flat inside (E-4 (iii) in the offset's terms)",
        "Collapse (the odds); Geometry (places of M3,1); observation: the shell null (Williams, Faller and Hill 1971)",
        "yes: every real vector space, every region, every positive factor"),
    "like_pair": (
        "3.4 (b)",
        "On a mode of K_Q, for every state m and every a, b, φ: a·m joined with b times m a phase φ later has charge "
        "and energy (a² + b² + 2ab cos φ) times m's.",
        "claim item 5: the cancellation; route (b); the filter (LF-6)",
        "Geometry (K_Q's Form, UNTRACED)", "yes: every state, amplitude and phase"),
    "mirror_pair": (
        "3.4 (b)",
        "On a mode of K_Q, for every state m and every a, b, φ: a·m joined with b times the mirror of m a phase φ "
        "later has charge (a² − b²)J(m) + 2abμK(m) sin φ and energy (a² + b²)E(m) + abμQ(m) cos φ.",
        "claim item 5: the cancellation; route (b)", "Geometry (K_Q's Form; REFL for the reading as charges)",
        "yes: every state, amplitude and phase"),
    "circular_iff_no_mirror_cross": (
        "3.4 (b)", "K(m) = 0 and Q(m) = 0 together exactly when m is circular, B = ±ω(−A₂, A₁).",
        "claim item 5", "Geometry (K_Q's Form)", "yes: every state"),
    "circular_floor": (
        "3.4 (b)", "On the circular states, ω|J| = E (in the Lean's variables, 2·Jn = ±En).",
        "claim item 5", "Geometry (K_Q's Form)", "yes: every circular state"),
    "circular_mirror_no_interference": (
        "3.4 (b)",
        "For every circular state, every a, b and every φ: a·m joined with b times the mirror of m a phase φ later "
        "has charge (a² − b²)J(m) and energy (a² + b²)E(m): no cross term at any phase.",
        "claim item 5: circular electric waves of opposite sense add with no cross term at any phase",
        "Geometry (K_Q's Form, CIRC UNTRACED)", "yes: every circular state, amplitude and phase"),
    "parity_decomposition": (
        "3.5", "For every function O of two signs, O(s_a, s_b) = O_ee + s_a O_oe + s_b O_eo + s_a s_b O_oo at each "
        "of the four settings.", "claim item 3: the sign table", "Collapse (the offset); observation: E-4 (i)",
        "yes: every function of the signs; every receiver and source of N wholes, the others held"),
    "e4i_iff_parity": (
        "3.5", "O(+,+) < 0, O(−,−) < 0, O(+,−) > 0, O(−,+) > 0 exactly when −O_oo exceeds each of "
        "O_ee + O_oe + O_eo, O_ee − O_oe − O_eo, −O_ee − O_oe + O_eo and −O_ee + O_oe − O_eo.",
        "claim item 3 and the title: like apart, opposite together, exactly", "Collapse; observation: E-4 (i)",
        "yes: every function of the signs"),
    "e4i_parity_necessary": (
        "3.5", "If the observed signs hold, then |O_ee|, |O_oe|, |O_eo| < −O_oo.", "claim item 3",
        "Collapse; observation: E-4 (i)", "yes"),
    "e4i_parity_sufficient": (
        "3.5", "If |O_ee| + |O_oe| + |O_eo| < −O_oo, the observed signs hold.", "claim item 3",
        "Collapse; observation: E-4 (i)", "yes"),
    "equal_sizes_iff_parity": (
        "3.5", "O(+,+) = O(−,−) = −O(+,−) = −O(−,+) exactly when O_ee = O_oe = O_eo = 0.",
        "claim item 3: equal sizes for like and opposite pairs", "Collapse; observation: E-4 (ii)", "yes"),
    "route_a_reversal_iff": (
        "3.4 (a)", "For every finite share p ≥ 0 with Σp > 0, every u and every g, e with g ± e > 0 at every option: "
        "the offsets along n under 1/(g + e) and 1/(g − e) have opposite signs exactly when "
        "|S(g/(g² − e²))| < |S(e/(g² − e²))|.",
        "route (a): when the receiver's reversal reverses its offset; on PAIR-ONLY, E-4 (i) on route (a)",
        "Collapse (the odds); Geometry (M3,1's clock rates, w = 1/f)",
        "yes: every finite share and every positive g ± e; its product clause on PAIR-ONLY (UNTRACED)"),
    "stationary_odd": (
        "3.4 (a)", "For every member Ω of the family with Ω(−z) = 2Ω(0) − Ω(z), every k and every set I closed "
        "under z ↦ −z on which the stationary point zs J of k z²/2 + JΩ(z) is unique: zs(−J) = −zs J.",
        "route (a): the parity of the charge-coupling entries", "Geometry (K_E's family, UNTRACED)",
        "yes: every member with the symmetry, every symmetric I with uniqueness"),
    "stationary_interaction_even": (
        "3.4 (a)", "On the same class, (−J)Ω(zs(−J)) = JΩ(zs J) − 2JΩ(0).",
        "route (a): U* even in the charges at the stationary state", "Geometry (K_E's family, UNTRACED)", "yes"),
    "source_reversal_same_equation": (
        "3.4 (a)", "k z + J(−d) = k z + (−J)d: the source's reversal gives the receiver's stationary equation.",
        "route (a)", "Geometry (K_E's family)", "yes"),
    "tilted_mean_mono": (
        "3.6 (iii)", "For every finite share p ≥ 0 with Σp > 0, every u and every a ≤ b: "
        "Σpu e^{au}/Σp e^{au} ≤ Σpu e^{bu}/Σp e^{bu}.",
        "claim item 6: where the clock-rate gradient is the same across the receiver, an inverse-square gradient "
        "never gives an inverse-square offset per collapse", "Collapse (the odds); Geometry (M3,1's clock rates)",
        "yes: every finite share, every u, every a ≤ b"),
}

ROWS = [
    {"ref": "3.2", "lean_name": "odds_centre_offset_every_wave (F-2, held by force-gravity-overlap)",
     "statement": "For every finite ι, every p ≥ 0 with Σp > 0, every w ≥ 0 with Σpw > 0 and places x in a real vector "
                  "space: centre(p, w) − c = Cov_p(x, w)/E_p[w]; w the same on the occupied options gives offset 0; "
                  "w monotone along n gives n·offset ≥ 0; the centre lies in the convex hull of {x_i : p_i w_i > 0}.",
     "state": "to come (card frozen in force-gravity-overlap; Lean to state)",
     "claim_served": "claim item 1; every offset on the page",
     "missing": "The Lean statement written in its root (gemini) after its derivation and check in force-gravity-overlap; "
                "(i) is proved today by offset_eq and filtered_mean.",
     "objects": "Collapse (the odds)", "kind": "DERIVABLE (mathematics)", "general": "yes"},
    {"ref": "3.2", "lean_name": "electric_offset_every_wave (E-1)",
     "statement": "F-2 with w := w_a, the electric local factor, for each of N waves.",
     "state": "to come (a call chain)", "claim_served": "claim item 2: the offset as the only route",
     "missing": "F-2 in Lean, and E-3's factor as an input.", "objects": "Collapse",
     "kind": "DERIVABLE (a call chain)", "general": "yes"},
    {"ref": "3.4", "lean_name": "electric_local_factor (E-3)",
     "statement": "The local factor w_a(x) > 0 that the overlap of the charges' waves sets at wave a's places on M3,1, "
                  "for N waves, with E-4's targets read for it.",
     "state": "owed derivation (cannot be frozen)",
     "claim_served": "claim item 7; the index entry 'How the electrostatic force flows naturally from the overlap'",
     "missing": "On route (a), the amounts of the entries odd in the charges and where their rest-energy equivalents "
                "sit (OVERLAP-ENERGY; d1, set aside by the author's word); on (c) a dependence of K_E on place with "
                "KE-FACTOR; on (d) the angle between spaces read with J_Q; on (e) a place-dependent internal measure; "
                "with the filter, OPT-JOINT's ρ and m.",
     "objects": "Geometry (M3,1, K_Q, K_E, the overlap); Collapse (the odds); Granularity (the whole-turn test); "
                "observations E-4 (i) to (v)",
     "kind": "DERIVABLE (the author's word: a derivation, not a hint; its inputs named)", "general": "yes"},
    {"ref": "3.5", "lean_name": "ElectricForceTargets (E-4, structure)",
     "statement": "A candidate factor meets the targets exactly when its offsets satisfy 3.5 (i) to (v); (i) as RA-1 (ii) "
                  "for both signs, (iii) as LF-2's right side, (ii) a GAP line until DO-11 is read.",
     "state": "to come (freeze now)", "claim_served": "claim items 3 and 4",
     "missing": "The structure written after FormTargets; DO-11 for target (ii).",
     "objects": "Collapse; observations: like charges repel, the shell null, α, DO-11",
     "kind": "DERIVABLE (the structure, mathematics); OBSERVATION decides its contents", "general": "yes"},
    {"ref": "3.5", "lean_name": "select_local_factor_electric (E-4, selection)",
     "statement": "Exactly one candidate of E-3 meets every target of E-4 and the others are shown not to; otherwise the "
                  "form of electric_form_not_unique.",
     "state": "to come (after E-3)", "claim_served": "claim item 7", "missing": "E-3.",
     "objects": "Geometry, Collapse, Granularity; observations E-4", "kind": "DERIVABLE once E-3 is", "general": "yes"},
    {"ref": "3.6", "lean_name": "offset_bounded_every_separation (E-5)",
     "statement": "For a wave's shares on a finite set of places, a factor w > 0 and every separation, coincidence "
                  "included: |offset| ≤ max over the wave's places of |x_i − c|.",
     "state": "to come (freeze now)", "claim_served": "claim item 1; the title's 'Every Offset Bounded at Every Separation'",
     "missing": "Its derivation and check, then the Lean writer; it calls F-2 (iv).", "objects": "Collapse",
     "kind": "DERIVABLE (mathematics)", "general": "yes"},
    {"ref": "3.6", "lean_name": "electric_results_in_offset_frame (E-6)",
     "statement": "Each of the eleven DIST-1 and PROJ-1 results that use −dU/dd restated with the force as the offset and "
                  "no pair-energy gradient, or a GAP line.",
     "state": "to come (after a6)", "claim_served": "3.6 (iv): the shell results on file, in the offset's terms",
     "missing": "The gate audit a6 of the forces Lean (77 theorems), which names the eleven results.",
     "objects": "Collapse; Geometry", "kind": "DERIVABLE", "general": "yes"},
    {"ref": "3.6 (iii)", "lean_name": "tilted_mean_mono, strict form (RA-4)",
     "statement": "T(a) < T(b) for a < b when u takes different values at some occupied options; T′ the tilted variance; "
                  "T linear on no interval.",
     "state": "derived in prose and script, checked; not yet in Lean",
     "claim_served": "claim item 6: 'rises strictly' and 'linear on no interval'",
     "missing": "The strict form written from the same pair sum by the Lean writer.",
     "objects": "Collapse", "kind": "DERIVABLE (mathematics)", "general": "yes"},
    {"ref": "3.7", "lean_name": "acceleration_from_offset (F-4, held by force-gravity-overlap)",
     "statement": "How an offset per collapse becomes an acceleration.",
     "state": "to come; not yet understood",
     "claim_served": "every reading of the offset as an acceleration; E-4 (iii) as an acceleration; E6",
     "missing": "P-TICK2 (UNTRACED), the tick's size, and the Collapse file's M-6 and TM-5, not fixed.",
     "objects": "Collapse (collapses at all times, registry 2.3); Granularity (the tick's size)",
     "kind": "DERIVABLE (DT-16)", "general": "yes"},
    {"ref": "3.4 (a)", "lean_name": "local_factor_is_inverse_clock (C2, held by force-gravity-overlap)",
     "statement": "w = √det h = 1/f where the carrier of A's energy factor shares a time with the observers on platforms.",
     "state": "to come (a call chain on reviewed Lean)", "claim_served": "route (a); LF-2's reading on route (a)",
     "missing": "Written as a call chain in its root.", "objects": "Geometry (M3,1's rulers); Collapse (the odds)",
     "kind": "DERIVABLE", "general": "yes, on its class; elsewhere the f · dr method"},
    {"ref": "3.3", "lean_name": "e1 (v), (vi) (space-charge-coupling); receiver_centre_fixed_controls",
     "statement": "No interaction U = J_QΩ(z, λ) of the family moves a centre, and F_z(J_Q) = J_Q·F_z(1).",
     "state": "card to freeze in space-charge-coupling; its mathematics proved (receiver_centre_fixed_controls, patterns root, not public)",
     "claim_served": "claim item 2", "missing": "The freeze of e1 in its holder; EQP2 to EQP4 are UNTRACED, selected.",
     "objects": "Geometry (K_E)", "kind": "DERIVABLE (mathematics); its physics rests on the family, UNTRACED", "general": "yes"},
    {"ref": "3.4 (d)", "lean_name": "C-U2 (unit-electric-charge)",
     "statement": "An angle alone does not carry the amplitude the charge scales with, nor its sense.",
     "state": "freeze now in its holder", "claim_served": "route (d), LF-8", "missing": "The freeze in its holder.",
     "objects": "Geometry (K_Q)", "kind": "DERIVABLE", "general": "yes"},
    {"ref": "3.4, the filter", "lean_name": "M-1, M-2 (momentum)",
     "statement": "M-1: for waves on a mode at a place with amplitudes a_k ≠ 0, the phases at which |Σa_k e^{iφ_k}|²·s passes "
                  "the whole-turn test have measure zero; M-2: removing a share ρ with centre m moves the centre by "
                  "−(ρ/(1 − ρ))(m − x̄).",
     "state": "cores proved; review pending (momentum)", "claim_served": "the filter (LF-6) and LF-C1",
     "missing": "The review of the cores in momentum.", "objects": "Granularity (the whole-turn test); Collapse",
     "kind": "DERIVABLE", "general": "yes"},
    {"ref": "3.4, the filter", "lean_name": "(none: OPT-JOINT, held by object-granularity)",
     "statement": "At an option where several wholes' waves overlap, whether the outcome leaves each whole to be tested on "
                  "its own (then R = 0) or one assembled wave (then a like joint is removed on all but a null set of phases).",
     "state": "owed derivation", "claim_served": "the filter's push R; LF-C1; the stop",
     "missing": "Which of the two readings on file holds (FIBRE-ASSEMBLY, UNTRACED, for the second).",
     "objects": "Granularity (the admission at an option); Collapse (its options)",
     "kind": "DERIVABLE (a task of Granularity's object file)", "general": "yes"},
    {"ref": "3.4, the filter", "lean_name": "(none: LF-C1's A and R)",
     "statement": "Whether 0 < n·Φ_O and n·Φ_L < R (in LF-C1's form 0 < A < R), with equal sizes at n·Φ_L + n·Φ_O = R.",
     "state": "owed derivation", "claim_served": "the stop (3.4)", "missing": "OPT-JOINT's ρ and m; d1 and OVERLAP-ENERGY for Φ.",
     "objects": "Granularity; Collapse; Geometry", "kind": "DERIVABLE", "general": "yes"},
    {"ref": "3.4 (a)", "lean_name": "(none: OVERLAP-ENERGY)",
     "statement": "The amount the pair entries hold, as a function of the arrangement.",
     "state": "owed derivation", "claim_served": "route (a); the stop",
     "missing": "No derivation on file; on file only the textbook pair energy (IMPORT) and Ω₀ (a comparison).",
     "objects": "Geometry (K_Q, K_E, the overlap); conservation A3.1", "kind": "DERIVABLE", "general": "yes"},
    {"ref": "3.4 (a)", "lean_name": "(none: d1)",
     "statement": "Where a potential energy's rest-energy equivalent sits, the pair entries' and U's.",
     "state": "owed; set aside by the author's word (list (d) d1)", "claim_served": "route (a); the stop",
     "missing": "Set aside: 'For now, we don't know how the universe encodes the rest energy.' (3 December 2026).",
     "objects": "Geometry (M3,1 and the internal spaces); conservation A3.1",
     "kind": "DERIVABLE in the author's word ('The full proof will require several hundred pages and additional physics.'); set aside",
     "general": "yes"},
    {"ref": "3.4 (a)", "lean_name": "(none: STAT or FIXED-KE)",
     "statement": "Which K_E state a whole holds: its stationary point, or a state the reversal of a charge keeps.",
     "state": "owed (space-charge-coupling: 'the K_E reading kept: NOT FIXED')", "claim_served": "the entries' parity in 3.4 (a)",
     "missing": "A derivation in space-charge-coupling.", "objects": "Geometry (K_E); Collapse",
     "kind": "DERIVABLE", "general": "yes"},
    {"ref": "3.4 (c)", "lean_name": "(none: a dependence of K_E on place; KE-FACTOR)",
     "statement": "Ω₀(x − x_b; q_b), or a Form of K_E that changes with the place through the other charges, and a map from "
                  "K_E's state to a factor on M3,1.",
     "state": "owed derivation", "claim_served": "route (c)",
     "missing": "Nothing on file fixes Ω₀ (SeparationP8.force); only K_G's Form changes with the event.",
     "objects": "Geometry (K_E, K_G); Collapse", "kind": "DERIVABLE", "general": "yes"},
    {"ref": "3.4 (d)", "lean_name": "(none: GEO-X-17, the angle between two spaces)",
     "statement": "The angle between two spaces, and a reading of it that carries J_Q.", "state": "owed definition",
     "claim_served": "route (d)", "missing": "A definition in the Geometry.", "objects": "Geometry",
     "kind": "DERIVABLE (a definition of the Geometry)", "general": "yes"},
    {"ref": "3.4 (e)", "lean_name": "(none: a place-dependent internal measure)",
     "statement": "An internal measure or size on K_Q or K_E that changes with the place through the other charges.",
     "state": "owed derivation (geometry-where-when-what)", "claim_served": "route (e)",
     "missing": "Whether an internal space's measure changes from place to place is not yet understood.",
     "objects": "Geometry", "kind": "DERIVABLE", "general": "yes"},
    {"ref": "3.4", "lean_name": "(none: the overlap as a quantity on an internal space)",
     "statement": "The overlap of the particle observing and the particle being observed, as a quantity.",
     "state": "owed definition (geometry-where-when-what a3)", "claim_served": "E-3, step 2",
     "missing": "Its mathematics; on file only the author's words of 4 December 2026.",
     "objects": "Geometry; Collapse (observing)", "kind": "DERIVABLE (a definition)", "general": "yes"},
    {"ref": "3.1", "lean_name": "(none: A4, P-WAVE-KEPT or MEASURE-KEPT)",
     "statement": "Which reading of the odds holds at the moment of a collapse; under MEASURE-KEPT, how a wave's shares move "
                  "beside the other bodies between collapses.",
     "state": "with the author (wf-born-rule list (b))", "claim_served": "every route through the factor",
     "missing": "The author's answer to A4, then the derivation in wf-born-rule.", "objects": "Collapse",
     "kind": "DERIVABLE (wf-born-rule's tasks); with the author", "general": "yes"},
    {"ref": "3.5 (ii)", "lean_name": "(none: DO-11)",
     "statement": "How the force depends on the sizes of the charges: the product or √|q_a q_b| (a force ratio of 2 against "
                  "√2 for ions of charge e and 2e of one species at one source and separation).",
     "state": "an observation to read (a7)", "claim_served": "E-4 (ii); E3",
     "missing": "The observation read at its source.", "objects": "observation",
     "kind": "OBSERVATION decides", "general": "yes"},
    {"ref": "3.5, E1 to E6", "lean_name": "(none: the sources of a7)",
     "statement": "Coulomb 1785; DO-18; Williams, Faller and Hill 1971; Kreuzer 1968; Millikan 1913 and the other observations "
                  "of charged and neutral wholes side by side; the scattering limits on a size of the electron; α; every "
                  "printed digit with its uncertainty.",
     "state": "sources to read", "claim_served": "E-4's targets; the deciders of E1 to E6",
     "missing": "Each read at its source.", "objects": "observations", "kind": "OBSERVATION decides", "general": "yes"},
    {"ref": "3.6 (iv)", "lean_name": "(the gate audit a6 of the forces Lean: interior_null_forces_inverse and kin)",
     "statement": "G1 to G10 by declaration, kernel replay and guard audit of the 77 forces theorems, the eleven results "
                  "that use −dU/dd named one by one.",
     "state": "proved, one review; no gate check, kernel replay or guard audit", "claim_served": "3.6 (iv); E-6",
     "missing": "The audit.", "objects": "Collapse; Geometry", "kind": "DERIVABLE", "general": "yes, each within its class"},
    {"ref": "3.8", "lean_name": "separation_reciprocal, separation_comparison, radial_comparison, SeparationP8.force",
     "statement": "The separation statements of 3.8.",
     "state": "proved (patterns root, not public); to move into one general file (Lean task L2)",
     "claim_served": "2.8 and 3.8", "missing": "The move (L2).", "objects": "Geometry (K_E's comparison)",
     "kind": "DERIVABLE (mathematics); Ω₀ itself IMPORT as a force reading", "general": "yes"},
]


def main():
    data = json.load(open(os.path.join(TR, "plan", "FROZEN.json"), encoding="utf-8"))
    rows = []
    for r in data["rows"]:
        if r.get("doc") != DOC_ID:
            continue
        ref, words, claim, objects, general = FROZEN_WORDS[r["name"]]
        rows.append({"doc": DOC_ID, "ref": ref, "statement": words, "lean": r["statement"],
                     "lean_name": r["name"], "state": "frozen; proved in scratch",
                     "claim_served": claim, "missing": PLACE, "objects": objects,
                     "kind": "DERIVABLE (mathematics, proved)", "general": general})
    missing = set(FROZEN_WORDS) - {r["lean_name"] for r in rows}
    if missing:
        raise SystemExit("words for statements not frozen: %s" % sorted(missing))
    for r in ROWS:
        row = {"doc": DOC_ID}
        row.update(r)
        rows.append(row)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(rows, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("wrote", OUT, "rows:", len(rows))


if __name__ == "__main__":
    main()
