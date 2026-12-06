# make_open_proofs.py: writes ..\OPEN_PROOFS.json, the list of Lean statements and owed derivations
# the page geometry-where-when-what waits on (BUILD_WAVE_1_MESSAGE.md, "The open-proofs list",
# added 6 December 2026). The frozen rows take their Lean text from plan\FROZEN.json, character
# for character; the other rows are written here from the page's carriers (named in each row).
# Run: python -I -B -X utf8 make_open_proofs.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
DOC = "geometry-where-when-what"
OUT = os.path.join(ART, "OPEN_PROOFS.json")

GEO_ONLY = "Geometry (M3,1's block; c5's density slot); mathematics only"
AP_CLAIM = {
    "distinct_own": "3.6 (b): (ii) distinct centres implies (iv) own histories",
    "far_distinct": "3.6 (b): (iii) centres at least l apart implies (ii)",
    "disjoint_own_either": "3.6 (b): (i) disjoint supports implies (iv), unless both densities vanish at every event",
    "candidate_own_of_withinW": "3.6 (b), title: under WITHIN-OWN every candidate is a candidate under own histories",
    "not_candidate_of_one_supportW": "3.6 (b), title: two daughters on one support are never a candidate",
    "disjoint_withinW": "3.6 (b): candidate (i) meets WITHIN-OWN on wholes",
    "distinct_within": "3.6 (b): candidate (ii) meets WITHIN-OWN",
    "far_within": "3.6 (b): candidate (iii) meets WITHIN-OWN",
    "ownBoundary_withinOwn": "3.6 (b): own histories itself meets WITHIN-OWN, the widest",
    "oneSupport_factor": "3.6 (d): own histories the same for every observer whose factor is real and not zero",
    "oneSupport_equiv": "3.6 (d): own histories unchanged by a change of the observer's coordinates of the events",
    "disjoint_factor": "3.6 (d): disjoint supports the same for every such observer",
    "disjoint_equiv": "3.6 (d): disjoint supports unchanged by a bijection of the events",
}


def frozen_rows():
    with open(os.path.join(TR, "plan", "FROZEN.json"), encoding="utf-8") as fh:
        rows = json.load(fh)["rows"]
    out = []
    for r in rows:
        if r.get("doc") != DOC:
            continue
        name = r["name"]
        is_defs = name.startswith("WITHIN-OWN")
        out.append({
            "doc": DOC,
            "ref": "3.6 (b), (d), (f); Section 4.6; Appendix C",
            "statement": r.get("card", "") + ("" if is_defs else " (FROZEN.json, " + r.get("frozen_at", "") + ")"),
            "lean_text": r.get("statement", ""),
            "lean_name": None if is_defs else name,
            "sha256": r.get("sha256"),
            "state": "frozen; proved in scratch (DeriveApart.lean, exit 0, three standard axioms)" if not is_defs
                     else "frozen (definitions)",
            "claim_served": "3.6 (f): the separation comparison lies within own histories (WITHIN-OWN, frozen)" if is_defs
                            else AP_CLAIM.get(name, "3.6"),
            "missing": "Placement: the Lean writer proves the frozen statement in ROOT-L (Codex, pure mathematics), then one review and one physics derivation.",
            "objects": GEO_ONLY + "; with Collapse (Decay.Candidate, the outcome of an event) where the statement names Candidate or Boundary",
            "kind": "DERIVABLE (mathematics on the definitions; no premise of physics in the statement)",
            "general": "yes (" + r.get("general_or_specific", "") + ")",
            "file_frozen": r.get("file_frozen"),
        })
    return out


HAND = [
    {"ref": "3.8 (i); 4.8; Appendix C", "lean_name": "share_centre_eq_whole_centre",
     "statement": "c1: for every real Banach space E with a measurable structure, every measure, every nonnegative measurable density of positive finite total and finite first moment, every finite index and factors c_k >= 0 with shares c_k * rho (ONE-SUPPORT): every share with c_k > 0 has the whole's centre, and the difference of any two such centres is zero.",
     "lean_text": "theorem share_centre_eq_whole_centre (docs/general-batch-1/codex_draft/GeneralBatch1.lean, line 504)",
     "state": "proved in scratch (Codex's draft, checked AGREE: CHECK-DRAFT-GENERAL-BATCH-1 section 4); not frozen in FROZEN.json; PROOFS.json 'to state'",
     "claim_served": "3.8 (i) and the title's 'Inside One Particle Is Between the Shares of One Whole' read with one support",
     "missing": "A freeze row, the widening below, placement in ROOT-L and one review.",
     "objects": "Geometry (M3,1's block, the density slot); the hypothesis ONE-SUPPORT (GEO-X-11, UNTRACED) is where Granularity and the Collapse would enter",
     "kind": "DERIVABLE (pure mathematics); its premise ONE-SUPPORT is OBSERVATION-decided or DERIVABLE (A2, a4)",
     "general": "yes"},
    {"ref": "3.8 (i); 4.8", "lean_name": "centre_smul (c1 widened)",
     "statement": "c1 widened: for every factor u of an observer's units and every map of places psi into a real normed space, centre(c * rho) = centre(rho) for every c != 0, with centre = (integral of u*rho)^-1 * integral of (u*rho)*psi.",
     "lean_text": "theorem centre_smul (u : E → ℝ) (ψ : E → E') (ρ : E → ℝ) {c : ℝ} (hc : c ≠ 0) : ... (docs/geometry-where-when-what/derive/scripts/DeriveApart.lean, line 128)",
     "state": "proved in scratch (DERIVE-APART's Lean, checked)",
     "claim_served": "3.8 (i): the distance between shares on one support is zero for every observer's units and map of places",
     "missing": "The card c1 restated in this form (a widening, not a new proof), then Codex and ROOT-L.",
     "objects": GEO_ONLY, "kind": "DERIVABLE (pure mathematics)", "general": "yes"},
    {"ref": "3.7 (iv); 4.7; Appendix C", "lean_name": "overlap_factorizes (with real_overlap)",
     "statement": "c2: for sigma-finite (X, nu), (Y, mu), scalars R or C, an inner-product space V, L2 profiles psi_A, psi_B and L2 internal waves u_A, u_B with the waves psi(x)*u(y) (FACTOR): the overlap integrand is integrable on nu x mu and its integral is (integral conj(psi_A) psi_B dnu) * (integral <u_A, u_B> dmu); its real part is the real overlap.",
     "lean_text": "theorem overlap_factorizes (docs/general-batch-1/codex_draft/GeneralBatch1.lean, line 561); theorem real_overlap (line 585)",
     "state": "proved in scratch (Codex's draft, checked AGREE; real_overlap AGREE AFTER CORRECTION, a label); not frozen; PROOFS.json 'to state'",
     "claim_served": "3.7 (iv) and the title's 'One Overlap, the Cross Terms of One Reading, Serves Both' on FACTOR",
     "missing": "A freeze row, placement in ROOT-L and one review; one mismatch on c5 left to a3 (a complex profile on the six real spaces).",
     "objects": "Geometry (M3,1 and one internal space with its measure); FACTOR (GEO-X-11, UNTRACED)",
     "kind": "DERIVABLE (pure mathematics); FACTOR itself DERIVABLE candidate (one history per whole) or OBSERVATION-decided",
     "general": "yes"},
    {"ref": "3.4 to 3.6; 4.4 to 4.6", "lean_name": "WhereWhenWhat.Defs (Whole, Parts, Inside, Between)",
     "statement": "c3: Whole := Complete over any finite set of attributes; Parts := blockwise sum over a finite index; Inside := k != l and Parts and Whole; Between := Whole and Whole and apart, apart an argument.",
     "lean_text": "FreezeGeoDefs.lean lines 946, 953, 958, 964 (docs/object-geometry/derive/FreezeGeoDefs.lean)",
     "state": "frozen (definitions, 6 December 2026, 04:01 PST, in the FreezeGeoDefs row)",
     "claim_served": "the title's one particle, inside, between",
     "missing": "Placement in ROOT-L after DecayOver.lean lands (a later freeze edit).",
     "objects": "Granularity (Complete: the whole-turn test, values, readings); Collapse (Decay.Boundary.apart, Candidate); Geometry (the blocks)",
     "kind": "DERIVABLE (definitions on the three objects)", "general": "yes (any finite set of attributes, any blocks, any frames)"},
    {"ref": "3.7 (i), (ii); 4.7", "lean_name": "whole_reading_parts_plus_overlap (S-3)",
     "statement": "S-3: for a real vector space V with a symmetric bilinear form B and Q(u) = B(u, u), and every finite family of shares, Q(sum u_i) = sum Q(u_i) + sum over i != j of B(u_i, u_j); for n equal shares Q(n u) = n^2 Q(u).",
     "lean_text": None,
     "state": "to come (to state; holder force-strong-overlap, card in unify-strong)",
     "claim_served": "3.7 (ii): the overlap is the cross terms of one reading, inside and between",
     "missing": "A freeze of the statement at its holder, then Codex (expected a call chain on Mathlib's quadratic maps).",
     "objects": "Geometry (a reading quadratic in the wave on an internal space); mathematics only",
     "kind": "DERIVABLE (pure mathematics)", "general": "yes"},
    {"ref": "3.5 (4), 3.5 (5), 3.7 (ii); 7.6 item 1", "lean_name": None,
     "statement": "a1 DERIVE-WWW: the definitions of 3.4 to 3.6 in the general case on Decay's types; Candidate and one_or_several read with them; S-3 giving the overlap inside and between; the finding (whether 'the parts of a whole share its history' holds for every whole or for the parts that do not pass alone) with what the mathematics gives under each reading, and which reading the files carry.",
     "lean_text": None, "state": "owed derivation (Claude, then its independent check)",
     "claim_served": "3.5 (5): whether Inside and Between exclude each other; 3.7 (ii)",
     "missing": "The derivation itself; which reading of the finding the files carry (with A2).",
     "objects": "Granularity (the test that draws the line: what passes alone is a whole); Collapse (Candidate, one_or_several); Geometry",
     "kind": "DERIVABLE", "general": "yes (every whole of any number of shares)"},
    {"ref": "3.7 (iii); 7.6 item 2", "lean_name": None,
     "statement": "a3 DERIVE-OVERLAP-DATA: the overlap's data on an internal space in the general case (D, C, the inner product, dnu = dV dmu_a), tested against what the strong and weak documents need; whether the older flavour candidate F_mn is an instance; the zero pairing of M-10 compared with it; whether a profile on M3,1 is real or complex.",
     "lean_text": None, "state": "owed derivation (one task with unify-weak's a3)",
     "claim_served": "3.7 (iii): the overlap's data outside FACTOR",
     "missing": "A definition to write and test (not a choice); the physical volume dV where det h < 0 has no measure on file.",
     "objects": "Geometry (fibres, measures, the rulers h); Granularity (which waves pass, as the data's domain)",
     "kind": "DERIVABLE (a definition tested against the documents' needs)", "general": "yes"},
    {"ref": "3.8 (iii); E2; 7.6 item 3", "lean_name": None,
     "statement": "a4: read at their sources the elastic electric form factors of the neutron and of the proton and the neutron-electron scattering length, every printed digit with its uncertainty and each reduction's imports labelled; then state what each branch of 3.8 gives for the electric reading on M3,1 of a whole whose total electric reading is zero, and whether the observations separate the branches.",
     "lean_text": None, "state": "owed derivation (Codex reads the sources; Claude states)",
     "claim_served": "3.8 (iii): which branch of A2 holds for the quarks of a hadron",
     "missing": "The reading of the sources at full precision, and the statement of each branch's prediction.",
     "objects": "Geometry (the place of shares in M3,1); Collapse (whether collapses give shares their own histories); observations: form factors, scattering length",
     "kind": "OBSERVATION decides", "general": "yes (every whole whose total electric reading is zero)"},
    {"ref": "3.6 (f); 7.3; 7.6 item 8", "lean_name": None,
     "statement": "Whether the separation comparison equals own histories: every pair of complete wholes with their own histories is apart.",
     "lean_text": None, "state": "owed derivation",
     "claim_served": "the converse of WITHIN-OWN; freezing apart := OwnHistories dens",
     "missing": "A derivation of apart from Granularity's test of the daughters and the Collapse's event form; none on file.",
     "objects": "Granularity (the daughters' test); Collapse (the event form, the outcome's family); observations: an outcome at positive odds whose daughters have own histories and fail an added condition would exclude that condition",
     "kind": "DERIVABLE candidate (from Granularity and the Collapse); OBSERVATION excludes each added condition, one at a time",
     "general": "yes"},
    {"ref": "3.6 (c), (f); 7.3; 7.6 item 9", "lean_name": None,
     "statement": "Which density c5's slot is (the squared norm of the profile, or the energy density of the centre of energy), and with it DENS-WAVE, REG-PLACE and the pointwise reading of ONE-SUPPORT ((D-a) to (D-d)).",
     "lean_text": None, "state": "owed derivation (held by particle-standing-waves 3.1, queue P1)",
     "claim_served": "3.6 (c): own histories not empty; 3.6 (e): registered decays meet (ii) and (iv)",
     "missing": "The external block's content; which density the centre uses.",
     "objects": "Geometry (the external block); Granularity and the Collapse through momentum's centre of energy (momentum is derived from them)",
     "kind": "DERIVABLE candidate", "general": "yes"},
    {"ref": "3.8 (ii); 7.6 item 9", "lean_name": None,
     "statement": "ONE-SUPPORT and FACTOR as statements about waves (GEO-X-11: one history P(T) per whole); whether the shares of one whole have histories of their own (A2; GEO-M3-4, a placement of internal points, MISSING).",
     "lean_text": None, "state": "owed derivation (particle-standing-waves 3.1, queue PS1); A2 with the author",
     "claim_served": "3.7 (iv) and 3.8 (i) as statements about quarks and waves",
     "missing": "No file constructs a share's own history (PROJ-1's stop D1: how an internal wave depends on place in M3,1).",
     "objects": "Geometry; Collapse (the author's words of 1 December 2026: collapses that put internal spaces apart separate a particle); Granularity (what passes alone); observations: a4",
     "kind": "DERIVABLE candidate from the Collapse and Granularity; OBSERVATION decides (a4)", "general": "yes"},
    {"ref": "E4; 7.3; 7.6 item 10", "lean_name": None,
     "statement": "The length of one given curve as two observers on platforms at different values of the integral of f . dr read it, by the integral of f . dr taken step by step with the arrangement modelled as point amounts whose setup changes at each step.",
     "lean_text": None, "state": "owed derivation (DERIVE-APART section 7, item 9)",
     "claim_served": "E4: whether a stop of general relativity's one metric is placed here",
     "missing": "The computation itself (THEORY_COMMON 2a's method).",
     "objects": "Geometry (M3,1's rulers); the conservation laws (A3.1, A3.2) through the clock step",
     "kind": "DERIVABLE", "general": "yes (N bodies of arbitrary shape)"},
    {"ref": "3.6 (g); 7.6 item 11", "lean_name": "L2 (one general file for the separation statements)",
     "statement": "inverse_square_iff and radial_comparison in one general file, in place of the up quark's case file.",
     "lean_text": None, "state": "to come",
     "claim_served": "3.6 (g): the one statement on a separation held here",
     "missing": "The Lean writer's file.",
     "objects": GEO_ONLY, "kind": "DERIVABLE (mathematics)", "general": "yes (the statements are general; the file they live beside is a case file)"},
    {"ref": "3.3 (iv); 7.6 item 6", "lean_name": "warped_countermodel, warped_example (stub)",
     "statement": "The gate audit (a6) of every Lean name of the older page; the SPECIFIC warped_countermodel and warped_example leave the page for same_clock_iff_fdr_integral_zero.",
     "lean_text": None, "state": "owed (audit)",
     "claim_served": "3.3 (ii) carries the general counterexample in its two directions",
     "missing": "The audit by --decl and the stub's text.",
     "objects": "Geometry (clock rates on M3,1)", "kind": "DERIVABLE (already general on file)",
     "general": "SPECIFIC (one metric, two stores, C = 1); the general form is on file: same_clock_iff_fdr_integral_zero"},
    {"ref": "3.5 (3)", "lean_name": "separated_electric",
     "statement": "A separated share with 3 not dividing u + d fails its own test.",
     "lean_text": "theorem separated_electric (particle-patterns/ParticlePatterns/Confinement.lean, line 94; ROOT-L, not public)",
     "state": "proved (not public); SPECIFIC",
     "claim_served": "3.5 (3): why Inside asks no test of a share alone",
     "missing": "Its general form: attr-standing-waves C3's first equivalence (D-SPACE over every finite set of spaces), held there.",
     "objects": "Granularity (the whole-turn test on the electric space)", "kind": "DERIVABLE",
     "general": "SPECIFIC by the number test (the seven slots, the thirds, s = 1); general form owed at attr-standing-waves C3"},
    {"ref": "3.3 (i); 3.6 (d); E5", "lean_name": "moving_observer_reads",
     "statement": "An observer in motion has the clock rate f/gamma and reads every amount at gamma times the reading of the observer on the platform at its place.",
     "lean_text": "theorem moving_observer_reads (lean-proofs gr-site-v2.26.0, general-relativity/Proofs/General/Motion.lean, line 592)",
     "state": "proved; review to come",
     "claim_served": "the physics reading of AP-2 (3.6 (d)); 3.3 (i)",
     "missing": "Its independent review (the relativity series).",
     "objects": "Geometry (clock rates, rulers); the conservation laws", "kind": "DERIVABLE (derived)", "general": "yes"},
    {"ref": "3.1 (5); 3.6 (d); 7.6 item 13", "lean_name": None,
     "statement": "COL-10: the moment shared by separated bodies.",
     "lean_text": None, "state": "owed derivation (object-collapse 3.6)",
     "claim_served": "readings (ii) and (iii) of the comparison taken at a moment other than one named observer's clock",
     "missing": "MISSING on file; every 'at one moment' on this page is on one named observer's clock.",
     "objects": "Collapse (one event time for every block, EVENT-FORM); Geometry",
     "kind": "DERIVABLE candidate from the Collapse", "general": "yes"},
    {"ref": "3.9; 7.6 item 13", "lean_name": None,
     "statement": "GEO-X-17: the pairing between two spaces, a pairing of GEO.compare's type for a != b; a zero pairing on every admitted pair, or a value not zero (a tilt).",
     "lean_text": None, "state": "owed derivation (object-geometry 3.6); the decision set aside by the author (d3)",
     "claim_served": "3.9, needed by unify-weak W-4 only",
     "missing": "The comparison T_{b->a} with its domain, units and law of change.",
     "objects": "Geometry; observations: full-wave registrations on one identified preparation (GEO-X-9)",
     "kind": "OBSERVATION decides", "general": "yes"},
]


def main():
    rows = []
    for h in HAND:
        r = {"doc": DOC}
        r.update(h)
        rows.append(r)
    rows[5:5] = []
    rows = rows[:4] + frozen_rows() + rows[4:]
    out = {"_about": "The Lean statements and owed derivations the page geometry-where-when-what waits on "
                     "(BUILD_WAVE_1_MESSAGE.md, 'The open-proofs list'). Written 6 December 2026 by "
                     "BUILD-geometry-where-when-what with tools/make_open_proofs.py; the frozen rows' Lean "
                     "text is plan/FROZEN.json's, character for character.",
           "rows": rows}
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("wrote", OUT, len(rows), "rows")


if __name__ == "__main__":
    main()
