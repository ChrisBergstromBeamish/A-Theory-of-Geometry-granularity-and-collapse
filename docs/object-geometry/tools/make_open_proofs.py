# make_open_proofs.py: writes ..\OPEN_PROOFS.json, the Lean statements and owed derivations the page
# object-geometry waits on (BUILD_WAVE_1_MESSAGE.md, "The open-proofs list"). The Lean text of the
# drafted statements is read from Codex's draft (docs\general-batch-4\codex_draft\GeneralBatch4.lean)
# and of the frozen definitions from derive\FreezeGeoDefs.lean, character for character, from the
# declaration's line to the ":=" that opens its proof or body.
# Run: python -I -B -X utf8 make_open_proofs.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
DRAFT = os.path.join(TR, "docs", "general-batch-4", "codex_draft", "GeneralBatch4.lean")
FROZEN = os.path.join(ART, "derive", "FreezeGeoDefs.lean")
OUT = os.path.join(ART, "OPEN_PROOFS.json")
DOC = "object-geometry"


def stmt(path, line):
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    out = []
    is_structure = lines[line - 1].lstrip().startswith("structure")
    for ln in lines[line - 1:line + 60]:
        if is_structure and not ln.strip():
            break
        if ":=" in ln:
            out.append(ln[:ln.index(":=")].rstrip())
            break
        out.append(ln)
    rel = os.path.relpath(path, TR).replace("\\", "/")
    return "\n".join(out) + "\n  -- (%s, line %d)" % (rel, line)


def rows():
    D, F = DRAFT, FROZEN
    return [
        dict(ref="3.6 G-e; 4.6; 5.6; Appendix C (c1)", lean_name="modal_totals_kept",
             statement="c1: for every index type J, every b, b' : J -> C with |b'_j| = |b_j| for every j, every q : J -> R and every c: (i) if j -> q_j|b_j|^2 is summable, so is j -> q_j|b'_j|^2, with the same sum; (ii) sum (c q_j)|b'_j|^2 = c sum q_j|b_j|^2 with no summability; (iii) both for every sum given as a HasSum; (iv) both on every finite set of modes. Its named instances: phase_evolution_keeps_summable_totals (free evolution) and clock_change_canonical (E' = fE; every action-type reading unchanged).",
             lean_text=stmt(D, 67),
             state="proved in scratch (Codex's draft, checked AGREE, stronger than the card: CHECK-DRAFT-GENERAL-BATCH-4 1a); not frozen; PROOFS.json 'to state'",
             claim_served="2.6 and 3.6 G-e: free evolution between collapses and the clock change, stated once for every internal space; the title's 'Free Evolution Between Collapses and the Clock Change'",
             missing="The minimum-chain audit's verdict, a freeze row, placement in ROOT-L beside TotalsKept, one review and one physics derivation.",
             objects="Geometry (every Form's modes); the Collapse bounds the interval it holds on (between collapses, COL-18); its clock reading needs DT-5 (a3) and A3.2",
             kind="DERIVABLE (pure mathematics)", general="yes"),
        dict(ref="3.6 G-c; 4.6; 5.6; Appendix C (c3)", lean_name="modal_energy_sum",
             statement="c3: for every real inner-product space with a Hilbert basis of modes (any index), lambda >= 0, a submodule D holding the modes and a symmetric nonnegative bilinear form on D, lower semicontinuous on D, with each mode an eigenmode against every psi in D, and every datum (phi in D, phidot): E = (K/2)(|phidot|^2 + (d/r)^2 b(phi, phi)) = sum_j E_j; where every omega_j > 0, |b_j|^2 = E_j/omega_j, E = sum omega_j |b_j|^2, and Q = sum |b_j|^2 summable when the omega_j have a positive lower bound.",
             lean_text=stmt(D, 252),
             state="proved in scratch (Codex's draft, checked AGREE AFTER CORRECTION, D3 applied by FIX-DRAFTS-7); not frozen; PROOFS.json 'to state'",
             claim_served="2.6 and 3.6 G-c: the energy as the sum of the modes' energies, for every Form of the quadratic class; the title's 'the Energy as the Sum of the Modes' Energies'",
             missing="Its statement on c2's class (QuadraticForm with IsMember as a hypothesis, scalars R or C: FREEZE-GEO-DEFS For Codex 1); then freeze, ROOT-L, review; its use on each instance waits on that instance's completeness (rows below).",
             objects="Geometry (each Form); Granularity through GRN-U and K-X.13 (finite or summable sums of modes)",
             kind="DERIVABLE (pure mathematics)", general="yes"),
        dict(ref="3.6 G-f; 5.6; Appendix C (c4 (i), (ii))", lean_name="fixed_end_interval_spectrum; fixed_end_interval_fields; degree_one_least_energy; interval_least_energy",
             statement="c4 (i), (ii): the line held at both ends with values in any real inner-product space V: lambda = (n pi)^2 and u = sin(n pi xi/L) c, and the converse; the modes orthonormal in dxi/L; the form's pairing of the modes (n pi)^2 delta_nm <a, b>; omega_n = n pi v/L; the separated wave; w1 Q <= E with equality exactly when all action is in degree one.",
             lean_text=stmt(D, 338) + "\n\n" + stmt(D, 409),
             state="proved in scratch (Codex's draft, checked AGREE, or AGREE AFTER CORRECTION with D4, D5 applied); not frozen",
             claim_served="2.6 and 3.6 G-f, for K_Q (V = R^2) and K_F (V = R)",
             missing="A freeze row for (i), (ii); ROOT-L; one review; one physics derivation.",
             objects="Geometry (the interval Forms, UNTRACED selections)", kind="DERIVABLE (pure mathematics)", general="yes"),
        dict(ref="3.6 G-f; 5.6 (c4 (ii'), (iii))", lean_name=None,
             statement="c4 (ii'), (iii): every finite-energy datum on the line held at both ends is the energy-norm limit of its modal truncations, so the interval Form is a member of the quadratic class (IsMember) and c3 applies to it.",
             lean_text=None, state="to come (a GAP for T1; a comment in the draft)",
             claim_served="3.6 G-f's membership of the quadratic class; 3.6 G-c on K_Q and K_F",
             missing="(a) the modes tensored with a basis of V form a Hilbert basis of L^2 (pure mathematics now: the odd extension); (b) the energy domain, the form's closedness and its eigen relation on it (T1, with a2).",
             objects="Geometry (the interval Forms); Granularity if the admitted data are capped (K-X.13)",
             kind="DERIVABLE (pure mathematics, with a2's definition of the energy domain)", general="yes"),
        dict(ref="3.6 G-f'; 5.6; Appendix C (c6 (i) to (iv))", lean_name="circle_modes_general_spectrum; circle_profiles_any_phase; circle_profile_zeros; circle_least_energy; circle_form_pairing; circle_scaling",
             statement="c6 (i) to (iv): the circle modes with values in any complete real inner-product space V, at any phase theta0 and a constant tide F: lambda = n^2 and the converse; the profiles sqrt2 cos(n(theta - theta0)) v and sqrt2 sin(n(theta - theta0)) v orthonormal, the two kinds with zero pairing, zero means; the zeros exactly at theta0 + (2j + 1) pi/(2n), and in one turn exactly j = 0, ..., 2n - 1; the form's pairing of the modes n^2 delta_nm <v, w>; nu sqrtF Q <= E with equality exactly in degree one; scaling by d multiplies E, every E_j and Q by d^2, so the positive actions are every positive number, infimum 0, none least.",
             lean_text=stmt(D, 530) + "\n\n" + stmt(D, 597) + "\n\n" + stmt(D, 648),
             state="proved in scratch (Codex's draft, checked AGREE, or AGREE AFTER CORRECTION with D6 applied; circle_form_pairing added by FIX-DRAFTS-7, the check's K9); not frozen",
             claim_served="2.6 and 3.6 G-f', for K_I, K_G and K_E",
             missing="A freeze row for (i) to (iv), (iii') excepted; ROOT-L; one review; one physics derivation.",
             objects="Geometry (the circle Forms, UNTRACED selections; K_G's tide F)", kind="DERIVABLE (pure mathematics)", general="yes"),
        dict(ref="3.6 G-f'; 5.6 (c6 (iii'), (v))", lean_name=None,
             statement="c6 (iii'), (v): every finite-energy datum on the circle is the energy-norm limit of its modal truncations, so the circle Form is a member of the quadratic class and c3 applies to it.",
             lean_text=None, state="to come (a GAP for T1; a comment in the draft)",
             claim_served="3.6 G-f' membership; 3.6 G-c on K_I, K_G, K_E",
             missing="(a) Mathlib's Fourier Hilbert basis on the circle in its real zero-mean form, tensored with a basis of V (pure mathematics now); (b) the energy domain and the form's closedness and eigen relation on it (T1, with a2).",
             objects="Geometry (the circle Forms)", kind="DERIVABLE (pure mathematics, with a2's definition of the energy domain)", general="yes"),
        dict(ref="3.5 (iii), (vi); 5.5; 7.6 item 2", lean_name="QuadraticForm.IsMember (intervalForm)",
             statement="a2 for the interval constructor (K_Q with V = R^2, K_F with V = R): IsSpectral (square integrability, sesquilinearity of the form on the admitted profiles, the modes admitted with pairing 1 on the diagonal and 0 off it, each an eigenmode) and ModesComplete (the two Parseval sums), in the quadratic class's encoding.",
             lean_text=stmt(F, 279), state="owed derivation (a2, DERIVE-FORM, Claude), then the proofs (Codex)",
             claim_served="2.5 and 3.5: each internal space an instance of the general Form, a full member of the quadratic class",
             missing="The restatement in the class's encoding of the results on file (dirichlet_spectrum_interval_goal_closed, sine_orthogonality, flavour_modes_orthonormal; space-charge A.5, A.6) and the completeness of row 4.",
             objects="Geometry", kind="DERIVABLE (mathematics on the selected Forms)", general="yes (one constructor, every V, every size)"),
        dict(ref="3.5 (iii), (vi); 5.5; 7.6 item 2", lean_name="QuadraticForm.IsMember (circleForm, sigma = +1)",
             statement="a2 for the periodic circle constructor (K_I, K_G, K_E): IsSpectral and ModesComplete in the class's encoding.",
             lean_text=None, state="owed derivation (a2), then the proofs",
             claim_served="2.5 and 3.5", missing="Restating periodic_spectrum, profile_normalization, profiles_orthogonal and c6 at any phase in the class's encoding; the completeness of row 6.",
             objects="Geometry", kind="DERIVABLE (mathematics on the selected Forms)", general="yes"),
        dict(ref="3.5 (iii), (vi); 5.5; 7.6 item 2", lean_name="QuadraticForm.IsMember (circleForm, sigma = -1)",
             statement="a2 for the twisted circle constructor (K_C): IsSpectral and ModesComplete in the class's encoding.",
             lean_text=None, state="owed derivation (a2), then the proofs",
             claim_served="2.5 and 3.5", missing="Restating twisted_spectrum, harmonic_twisted_iff, twisted_reconstruction; completeness through space-colour c2 (conditional on file).",
             objects="Geometry", kind="DERIVABLE (mathematics on the selected Form)", general="yes"),
        dict(ref="3.5 (iii), (vi); 5.5; 7.6 item 2", lean_name="QuadraticForm.IsMember (sphereForm)",
             statement="a2 for the three-sphere constructor (K_S, scalars C): IsSpectral and ModesComplete, with the spectrum l(l + 2) and its multiplicity.",
             lean_text=None, state="owed derivation (a2, with space-spin S1's goals), then the proofs",
             claim_served="2.5 and 3.5; 3.6 G-c on K_S (space-spin S2 (i))", missing="The spectrum and multiplicity on S3 are goals on file (space-spin S1); only l = 1 is written; S.EXTRA.274.",
             objects="Geometry", kind="DERIVABLE (mathematics on the selected Form)", general="yes"),
        dict(ref="3.1; 3.5; 5.1; 5.5", lean_name="FreezeGeoDefs (InternalForm, QuadraticForm, Geometry, approvedLine)",
             statement="c2 and c5: the general Form with its quadratic class and obligations, and the Geometry with the approved line as one instance (definitions).",
             lean_text=stmt(F, 185) + "\n\n" + stmt(F, 608), state="frozen (6 December 2026, 04:01 PST; file hash 5b0a0a05...079f)",
             claim_served="2.1, 2.5: the one object and the general Form", missing="Placement in ROOT-L by the Lean writer (with DecayOver.lean, a later freeze edit).",
             objects="Geometry; Granularity's data enter through c3's GranularityOver (geometry-where-when-what)", kind="DERIVABLE (definitions)", general="yes"),
        dict(ref="3.3 (iv); 3.12 item 1; 7.6 item 1", lean_name=None,
             statement="a1: the signature of the metric made by the clock rate and the rulers (row 1-b) for arrangements that change in time and for metrics with a term joining the time and a place.",
             lean_text=None, state="owed derivation (a1, DERIVE-GEO, Claude)",
             claim_served="2.3: what '3,1' carries beyond the still class", missing="A derivation of the readings f and h, and of the metric they make, for arrangements that change in time (the stub 'at-once' for the rulers along a free path).",
             objects="Geometry (M3,1's readings); the Collapse through the at-once moment (COL-10)", kind="DERIVABLE (from A3 and the readings)", general="yes"),
        dict(ref="3.3 (v); 3.12 item 2; 7.6 item 1", lean_name=None,
             statement="a1: what fixes M3's topology, smooth structure and orientation (rows M3-b to M3-d); today a HIDDEN CHOICE carried by the types R x R^3, Fin 4 -> R and Event n.",
             lean_text=None, state="owed derivation (a1)",
             claim_served="2.12 item 2; the constants of M3 (3.10)", missing="No alternative and no deciding observation is named on file.",
             objects="Geometry (A1); Granularity (the grain: every quantity resolved only to the least separation) bears on the smooth structure",
             kind="JUST IS candidate (A1 holds M3,1 as just is; whether its topology is part of that is not yet understood) or DERIVABLE from Granularity", general="yes"),
        dict(ref="3.7 (i); 2.7; 7.6 item 3", lean_name="Geometry.ClockOnPlatform (target)",
             statement="a3: an internal wave of a whole on a platform along P(T) keeps time on the clock of the observer on a platform at its place, dtau_a/dT = f(P(T)); of a whole in motion, f/gamma (DT-5 for every space).",
             lean_text=stmt(F, 687), state="owed derivation (a3, DERIVE-CLOCK, Claude; one run with space-flavour a2)",
             claim_served="2.7; 3.6 G-e's physical reading (the clock change); every space document's clock row (Q-g, C-f, F-g)",
             missing="The identification of the whole's clock with the readings of M3,1 (A3.2 with moving_observer_reads); the author's words of 30 November 2026 are HINTs.",
             objects="Geometry (the readings f, the whole's clock); the Collapse only through the moment of a registration", kind="DERIVABLE", general="yes"),
        dict(ref="3.7 (ii); 7.6 item 3", lean_name="Ownership.pathRate",
             statement="a3: GEO-T-2 settled: pathRate on the metric of central result 14 equals C f for an observer on a platform and C f/gamma in motion, so that the second clock on file is an instance of SA-4's and EXT-CLOCK leaves the premise table.",
             lean_text=None, state="owed derivation (a3)",
             claim_served="3.7 (ii); internal_change_preserves_clock off its UNTRACED hypothesis", missing="The computation of pathRate on g-hat = -C^2 f^2 dT^2 + h for both observers.",
             objects="Geometry", kind="DERIVABLE", general="yes"),
        dict(ref="3.2 (iv); 7.6 item 4", lean_name=None,
             statement="a4: the rulers and the odds' local factor w between places for every arrangement, by result 13 (iii) and the author's method (the arrangement modelled as point amounts whose setup changes at each step of the integral of f dot dr).",
             lean_text=None, state="owed derivation (a4)",
             claim_served="2.2 for arrangements that are not round; rows M3-g (and GEO-M3-5); GEO-X-19's w_i = sqrt(det h_i) with wf-born-rule C2",
             missing="The step-by-step integral carried out in the general case.",
             objects="Geometry; the Collapse's odds (COL-7) use its w", kind="DERIVABLE", general="yes"),
        dict(ref="3.9; 3.12 item 4", lean_name=None,
             statement="GEO-X-17: the pairing between two spaces, a comparison of GEO.compare's type for a != b with its data stated and the response calculated from it; a zero pairing on every admitted pair, or a tilt; it must also cover a base term with an internal term.",
             lean_text=None, state="owed derivation (a definition, held here); the decision set aside by the author (d1)",
             claim_served="2.9; exported to geometry-where-when-what, unify-weak W-4, space-spin n2", missing="The comparison with its domain, units and law of change.",
             objects="Geometry; observations: full-wave registrations on one identified preparation (GEO-X-9)", kind="OBSERVATION decides", general="yes"),
        dict(ref="3.5 (vii); 3.12 item 3", lean_name=None,
             statement="GEO-X-15: the general Form's turn and its reading J on K_C, K_F, K_I, K_G, K_E.",
             lean_text=None, state="owed derivation (each space's selector)",
             claim_served="3.6 G-h on five spaces", missing="Which turn reads each attribute (PROSE ONLY on file; TURN-Q decided for K_Q by SEL-01).",
             objects="Geometry (the Forms); Granularity (the whole-turn test reads the turn)", kind="DERIVABLE (from Granularity's test and the observations each attribute is defined by)", general="yes"),
        dict(ref="3.4; 3.5 (vii); premise QUAD", lean_name=None,
             statement="Each Form's selection, and QUAD (every Form's action quadratic): today SEL-01 for K_Q ('sufficient, not unique'), no selector for the six others.",
             lean_text=None, state="owed derivation (the selectors)",
             claim_served="2.4, 2.5: the seven spaces as instances; everything stated on the quadratic class",
             missing="Each selector's output: constraints in, the Form out, with its strength.",
             objects="Geometry; Granularity (the whole-turn condition is among the constraints); observations (each attribute's characteristics, the approved table)",
             kind="OBSERVATION decides (constraint-based selection), DERIVABLE where a constraint is Granularity's", general="yes"),
        dict(ref="3.10 (iv) row X-m; 3.12 item 5", lean_name="Geometry.FormSameEverywhere (target)",
             statement="X-m: whether a Form's metric or constants vary with the event beyond F_G.",
             lean_text=None, state="owed derivation",
             claim_served="3.10; E3's extension (curvature of M3,1 only)", missing="Not yet understood what fixes it; CURV-M31 is a HINT.",
             objects="Geometry; observations not named on file", kind="OBSERVATION decides, or DERIVABLE (not yet understood which)", general="yes"),
        dict(ref="3.12 item 6; 7.6 item 12", lean_name=None,
             statement="A4: the wave's motion in M3,1 between collapses: derived, or anchored on observations.",
             lean_text=None, state="owed derivation; the question is with the author (b1 of the specification, asked 4 December 2026)",
             claim_served="2.12 item 6 only", missing="Nothing on file carries a wave's profile in M3,1 from one place and time to another; the only route on file imports Schrodinger's equation for a freely spreading wave.",
             objects="Geometry (M3,1); the Collapse (between collapses); observations (the author's word: all possible paths anchored on observations)",
             kind="OBSERVATION decides, or JUST IS candidate (the author's words of 13 November and 5 December 2026); IMPORT on the only route on file", general="yes"),
        dict(ref="3.2 (vi); 5.2; 7.6 item 6", lean_name="oneBody_clock; fdr_curvatures; oneBody_ricci_zero; held_volume_factor",
             statement="a6: stubs for the one-body Lean, which leaves the chain; its general form is results 12 to 14 (on file).",
             lean_text=None, state="proved (public), SPECIFIC; the stubs to come",
             claim_served="none: the listed case is solved by the general results", missing="The stubs and the scrub of the references (proof gate point 9).",
             objects="Geometry", kind="DERIVABLE (the general form is on file)", general="SPECIFIC; the general form: results 12 to 14"),
        dict(ref="3.6 G-e instances; 7.6 item 11", lean_name="clock_registration (colour, flavour)",
             statement="Queue L2: the two clock_registration (one mode each) moved to general files as instances of c1 (ii).",
             lean_text=None, state="to come (the Lean writer)",
             claim_served="3.6 G-e's instances", missing="c1 placed in ROOT-L first.",
             objects="Geometry", kind="DERIVABLE (an instance)", general="SPECIFIC (one mode); the general form is c1 (ii)"),
    ]


def main():
    out = []
    for r in rows():
        row = {"doc": DOC}
        row.update(r)
        out.append({k: row.get(k) for k in ("doc", "ref", "lean_name", "statement", "lean_text", "state",
                                             "claim_served", "missing", "objects", "kind", "general")})
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"_about": "The Lean statements and owed derivations the page object-geometry waits on "
                   "(BUILD_WAVE_1_MESSAGE.md, 'The open-proofs list'). Written 6 December 2026 by "
                   "BUILD-object-geometry with tools/make_open_proofs.py; the Lean text of the drafted "
                   "statements is GeneralBatch4.lean's and of the frozen definitions FreezeGeoDefs.lean's, "
                   "character for character, to the ':=' that opens the proof or body.",
                   "rows": out}, fh, ensure_ascii=False, indent=1)
    print("wrote", OUT, len(out), "rows")


if __name__ == "__main__":
    main()
