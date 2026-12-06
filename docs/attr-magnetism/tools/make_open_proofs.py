# make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for attr-magnetism
# (BUILD_WAVE_1_MESSAGE, "The open-proofs list"; BUILD_COMMON_v2, addition 3). Written by
# BUILD-attr-magnetism, Sunday 6 December 2026. Nothing here is proved by this build; each "state" is the
# state on file. Run: python -I -B -X utf8 make_open_proofs.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "attr-magnetism"
SCR = "proved in scratch"


def row(i, ref, statement, lean, state, claim, missing, objects, kind, general, register=None):
    return {"id": "AMG%02d" % i, "doc": DOC, "ref": ref, "statement": statement, "lean_name": lean,
            "state": state, "claim_served": claim, "missing": missing, "objects": objects, "kind": kind,
            "general": general, "register_id": register}


ROWS = [
    row(1, "3.3; card M1",
        "For every J, every Omega and a differentiable at the event (t, X(t)) and every path X differentiable at t, "
        "with L = -J Omega + J a.V (P7): the centre variation of L is J[-grad Omega - d_t a + V x curl a] and "
        "V.(V x curl a) = 0; with kappa != 0, q = kappa J, E = (-grad Omega - d_t a)/kappa, B = curl a/kappa and "
        "P = gamma(t)(E0/C^2)V for every function gamma, if the centre variation is the rate of P then "
        "dP/dt = q(E + V x B); A + d chi changes L by -J d chi/dt and leaves the force and its integral over every "
        "interval unchanged; a drive with Omega and a functions of t alone gives P(t2) - P(t1) = -J[a(t2) - a(t1)]; "
        "between two paths over one clock interval with the same ends the angle difference is the difference of the "
        "temporal integrals minus that of the spatial ones, and -(loop integral of a) where the temporal integrals "
        "are equal and a does not change with t.",
        "Drafts.AttrMagnetism.path_comparison_centre_force (with calibrated_momentum_rate, m1_gauge, "
        "gauge_kinetic_impulse, uniform_drive_impulse, path_angle_loop, scalar_comparison_force)",
        SCR, "C3: the force on a moving charge on the P7 class, at every speed",
        "the minimum-chain audit, the freeze, the kernel replay and an independent review (the batch after every "
        "first pass; the author's hold of 6 December 2026)",
        "Geometry (M3,1 and the charge space's comparison: P7, UNTRACED); observations: the bend (MG-D02)",
        "DERIVABLE (mathematics, on the named hypotheses P7 UNTRACED, IP3 UNTRACED, the force reading IMPORT)", "yes"),
    row(2, "3.3, item 5; card M1 (surface form)",
        "For every open U in R^3, every C^1 a on U, every finite list of C^2 square patches into U with integer "
        "multiplicities and every two C^1 paths whose difference is the chain's boundary up to reversal, "
        "subdivision and increasing reparametrization: the difference of the line integrals of a equals the sum, "
        "with those multiplicities, of the surface integrals of curl a.",
        "Drafts.AttrMagnetism.m1_spatial_stokes", "to come (GAP: true by the independent check's argument; one sorry)",
        "C3: the surface form of the loop clause",
        "Stokes with the surface term for a 1-form that is not closed, on integer chains of C^2 patches: not in "
        "Mathlib (it has Green on a rectangle, curve integrals and the closed-form case on one patch)",
        "none (pure mathematics)", "DERIVABLE (pure mathematics)", "yes"),
    row(3, "3.3; card M2",
        "For every C > 0, every u with |u| < C and every Omega0, on STATIC (Omega0(X0) dt0 in the frame moving with "
        "the source) and COMMON-ANGLE (one angle for a path in both frames) and the change of frame "
        "t0 = gamma_u(t - u.X/C^2): Omega = gamma_u Omega0 composed with the change of frame, a = Omega u/C^2.",
        "uniform_source_comparison (card; no Lean)", "to come",
        "C3: the uniform source, no independent magnetic normalization",
        "the general statement first (a2), with the change of frame in every direction (it rests on S-I, gap D-1); "
        "derived on the earlier page for this class with the change of frame then imported",
        "Geometry (M3,1: the change of frame; K_E's comparison: STATIC, COMMON-ANGLE); observations: the static "
        "and current scales against an independently measured C",
        "DERIVABLE (the one-form comparison); STATIC and COMMON-ANGLE UNTRACED", "yes"),
    row(4, "3.4; card M3",
        "For every C, every C^1 four-velocity U and every orthonormal triad e_i with U.e_i = 0: "
        "de_i/dtau = (a.e_i/C^2)U + Omega_ij e_j keeps the triad's relations exactly when Omega is skew; the "
        "projected-generator transport keeps s.U = 0 and s.s = 1; on every planar transverse bend "
        "r_B = 1 + gamma(k - 1) and r_E = 1 - gamma + k gamma beta^2; then the general form on every path and "
        "every setting, with clock rates that differ over the laboratory.",
        "rest_axes_transport (card; no Lean)", "to come",
        "C4: the axes that move with a packet; every k meets the frame relations",
        "the general statement (a2): every path, every setting, the composition of boosts in different directions "
        "(no Lean on file), the clock step",
        "Geometry (M3,1: the change of frame, the rulers for T1); Granularity and the Collapse if they turn the "
        "axes (not yet understood); observations: the trap (MG-D03), the ring (MG-D04), r_B and r_E against speed",
        "DERIVABLE (the frame relations); P8 and k: OBSERVATION decides (r_B, r_E against speed with k fixed "
        "independently)",
        "SPECIFIC in (iii) (planar transverse bends); the general form on every path is owed (a2)"),
    row(5, "3.5; card M4",
        "For every n, every continuous unitary representation U of SU(2) on C^(n+1), irreducible over C, and every "
        "triple M of Hermitian matrices covariant under every element: M_i = gamma J_i for one real gamma, "
        "J_i = i d/dt U(g_i(t)) at t = 0.",
        "Drafts.AttrMagnetism.vector_reading_is_spin_multiple",
        "to come (GAP: true by the independent check's argument; one sorry, at the ladder data)",
        "C5 and the working title: a moment has no direction but the spin's; 2.9",
        "the differentiability of t -> U(g_i(t)) (a continuous homomorphism of the real line into the unitary "
        "group is t -> exp(tA); not in Mathlib), then the commutators, irreducibility of the generators, and the "
        "ladder data or Schur's lemma on J^2 and J.M",
        "Geometry (K_S: the spin multiplet; the lift of a turn, M1/OPL-0177, UNTRACED)",
        "DERIVABLE (pure mathematics)", "yes"),
    row(6, "3.5; card M4 (the bound and the zero slope)",
        "For every finite-dimensional complex inner-product space and every two Hermitian readings with injective "
        "value labels on finite sets of sizes p and q, if every pair of values has a nonzero joint eigenvector, the "
        "dimension is at least pq. Exports H(s, x) = common(x) + spin(s) give -1/2 d/dx(H(s1, x) - H(s2, x)) = 0.",
        "Drafts.AttrMagnetism.independently_preparable_joint_readings; Drafts.AttrMagnetism.uncoupled_spin_slope",
        SCR, "C5: four joint states for a second two-valued label; the exports' zero slopes",
        "the freeze, the kernel replay and a review (the batch)",
        "Geometry (K_S); observations: the silver branches (MG-D01), the trap (MG-D03), the electric reversals "
        "(MG-D08)", "DERIVABLE (mathematics; the split hSplit UNTRACED)", "yes"),
    row(7, "3.6; card M5",
        "For every L > 0, v > 0, every finite set of positive lines, all amplitudes and every alpha: the period mean "
        "of the unsampled circulation is J_Q; every interval-integrable profile reads c0 J_Q - 1/2 sum c_2n J_n; "
        "every finite profile w reads w0 J_Q - 1/2 sum w_2m J_m; the reflection reverses the density at every place "
        "and clock reading and keeps the energy; the linear wave has zero density; for alpha != 0, every two "
        "distinct positive lines and every real r, a neutral finite-energy wave on them reads r; on P9, for every "
        "pair of preparations with mu_j != 0 and every zero-mean profile, mu_j = -(Lambda/4) D_j and "
        "D_i/D_j = mu_i/mu_j.",
        "Drafts.AttrMagnetism.sampled_readout_general; Drafts.AttrMagnetism.sampled_pair_moments", SCR,
        "C6: one whole charge wave read unevenly; the two hadron equations",
        "the freeze, the kernel replay and a review (the batch); the general electric module the instance "
        "requirement asks for (it now imports Quarks.Up.Electric)",
        "Geometry (K_Q: P1 to P6, UNTRACED; P9, UNTRACED); observations: the proton's and the neutron's moments",
        "DERIVABLE (mathematics)", "yes"),
    row(8, "3.7; card M6",
        "For every N, spins with {S_a, S_b} = eps_abc S_c, a body's L and every H with {H, theta.G} = 0 for every "
        "theta: G = L + sum S_i is constant; a setting along n gives no torque about n on moments gamma_i S_i; on "
        "IS-JM, dmu/dJ_rod = -gamma_s for every N and every degree of reversal, and -gamma_s/(1 - b) with a share b "
        "to another recipient.",
        "joint_turn_axial_balance (card; no Lean)", "to come (after a3)",
        "C7: spins and a body",
        "a3: the check against momentum's M-1 to M-5 (whether this is a call of that document's angular "
        "statements, G2)",
        "Collapse and Granularity (angular momentum kept at a collapse, DT-17); Geometry (K_S brackets); "
        "observations: Einstein and de Haas, Barnett, Beck (MG-D07)",
        "DERIVABLE (bracket algebra); IS-JM: OBSERVATION decides (the recipients of a specimen)", "yes"),
    row(9, "3.8; card M7",
        "For every finite set of preparations with C^2 energies and C^1 populations and mu_h = -E'_h, the mean "
        "M = vol^-1 sum p_h mu_h has dM/dB = vol^-1 sum [p'_h mu_h - p_h E''_h] at every B; on fixed populations "
        "summing to one with a common energy -+ c B^2/2, c > 0, each sign occurs.",
        "Drafts.AttrMagnetism.susceptibility_identity; Drafts.AttrMagnetism.susceptibility_signs", SCR,
        "C8: a specimen's response, both signs", "the freeze, the kernel replay and a review (the batch)",
        "Granularity and the Collapse (a specimen's occupations, not yet understood); observations: Faraday, Curie",
        "DERIVABLE (mathematics)", "yes"),
    row(10, "3.9; card M8",
        "For every a twice differentiable at the event and every constant scale, div(scale curl a) = 0 there; in n "
        "distance coordinates d_i F_jk + d_j F_ki + d_k F_ij = 0 for F_ij = d_i a_j - d_j a_i.",
        "Drafts.AttrMagnetism.curl_has_no_source", SCR, "C9: no magnetic source on P7 with a regular global a",
        "the freeze, the kernel replay and a review (the batch)",
        "Geometry (P7's a defined over the whole region); observation: MoEDAL 2019 (a finite null)",
        "DERIVABLE (mathematics)", "yes"),
    row(11, "3.3 (I); a2",
        "The orbital slope of a charge circling in a uniform setting at every speed, in place of the low-speed "
        "Hamiltonian at fixed canonical momentum (mu_L = (q/2M_I)L, g_L = 1, on file at low speed only).",
        None, "owed derivation", "C3's orbital instance",
        "the derivation at every speed (the low-speed form fails the proof gate's G3)",
        "Geometry (M3,1, K_Q, K_I)", "DERIVABLE", "SPECIFIC (low speed) on file; the general form owed"),
    row(12, "3.3; a2",
        "The P7 class over a laboratory where the integral of f.dr between parts is not zero: the centre "
        "variation with the clock step (C^2 grad f = f w) carried along the path.",
        None, "owed derivation", "C3 beyond the one-clock domain",
        "the derivation (the clock step is proved: clockStep_from_conservation)",
        "Geometry (M3,1: the clock rates)", "DERIVABLE", "yes"),
    row(13, "3.2; force-electrostatic-overlap E-3",
        "The local factor w_a(x) > 0 that the overlap of the charges' waves sets at wave a's places on M3,1, for N "
        "waves, so that the offset of the centre of the odds moves a charged centre.",
        "electric_local_factor (held by force-electrostatic-overlap)", "owed derivation",
        "C2, C3: what moves a charged centre through its charge",
        "the law of change of a pairing that reads the receiver's charge (the overlap derivation's D3)",
        "Collapse (the odds and their offset); Geometry (the pairing, GEO-X-17); observations E-4, DO-11",
        "DERIVABLE (routes narrowed by the overlap derivation)", "yes", "R002"),
    row(14, "3.3; unify-electrostatics Q-4",
        "Whether the offset of a moving charge's odds over its whole history gives 3.3's V x B term (the targets: "
        "M1 and M2).",
        "moving_pair_whole_history_overlap (held by unify-electrostatics)", "owed derivation",
        "C3: P7 from the Collapse's odds",
        "the whole-history overlap of a moving pair (the author's words of 16 November 2026, HINT) and E-3",
        "Collapse (odds over whole histories, registry 2.3); Geometry (the overlap in M3,1)",
        "DERIVABLE candidate", "yes"),
    row(15, "3.3; STATIC",
        "Omega0(x - x_b; q_b): the comparison a resting source sets as a function of the place, or a Form of K_E "
        "that changes with the place through the other charges.",
        None, "owed derivation", "C3: the uniform-source form",
        "nothing on file fixes Omega0; only K_G's Form changes with the event",
        "Geometry (K_E's Form; the pairing between spaces)", "DERIVABLE candidate, or OBSERVATION decides", "yes",
        "R104"),
    row(16, "3.4, 3.5; unify-electrostatics Q-5",
        "What turns a packet's axes, and the spin's moment from the charge coupling: a construction that contains "
        "the response P8 tests, with one species' k anchored and a second checked.",
        "spin_moment_from_charge_coupling (held by unify-electrostatics)", "owed derivation",
        "C4, C5: the factor of each species",
        "the pairing between the spin space and the charge-coupling space (GEO-X-17), and its angle",
        "Geometry (the pairing between spaces); observations: the trap and the ring as anchors",
        "DERIVABLE candidate; k is an OBSERVATION (anchor)", "yes", "R107"),
    row(17, "3.3 (a reading); 7.4",
        "Whether P7's comparison is an instance of the overlap derivation's F6b, a connection on K_Q's value plane "
        "over M3,1 (D_mu u = d_mu u - X_mu R u), and the law of change of that cross block.",
        None, "owed derivation", "C3, C9: P7 from the Geometry; how a tilt would show",
        "the law of change of the cross block (D3); which pairing the Geometry has is not determined",
        "Geometry (cross blocks between an internal direction and M3,1)",
        "DERIVABLE candidate; the author allows the possibility (6 December 2026)", "yes", "R107"),
    row(18, "3.3, 3.4; the change of frame",
        "Whether SR-1 replaces the imported special relativity at a place inside moving_observer_reads, so that the "
        "change of frame in every direction rests on A3 with the anchor only (S-I, gap D-1; A3-M, gap D-2).",
        "moving_observer_reads; Proofs.SR.FromConservation", "owed derivation",
        "C3, C4: the change of frame in every direction",
        "the derivation that SR-1's change of frame gives the readings moving_observer_reads takes from CS-P11; "
        "S-I and A3-M traced",
        "Geometry (M3,1); the conservation laws (A3)", "DERIVABLE", "yes", "R113"),
    row(19, "Section 5; reviews",
        "One independent review each of receiver_centre_fixed_controls (E1), doublet_allocations, bloch_identity, "
        "doublet_vector_square, moving_observer_reads and SR-1.",
        "receiver_centre_fixed_controls; doublet_allocations; bloch_identity; doublet_vector_square; "
        "moving_observer_reads; Proofs.SR.FromConservation", "proved (reviews owed)",
        "C2, C3, C5: their status words", "the reviews", "none (mathematics)", "DERIVABLE (reviews)", "yes",
        "R402"),
    row(20, "3.3, 3.5; the law list",
        "The force read as the centre variation of an action, with its term -J grad Omega and the branch forces as "
        "gradients of an energy, restated as the offset of the centre of the Collapse's odds, or a GAP line.",
        None, "owed derivation", "C3, C5: the one unreviewed law the page rests on",
        "the offset form of a centre variation (F-2 with the local factor of E-3)",
        "Collapse (the odds' offset)", "DERIVABLE candidate", "yes", "R018"),
    row(21, "3.6 (I)",
        "The whole proton and neutron waves on the charge interval as instances of the general construction, and a "
        "reading that the reflection u2 -> -u2 reverses, so that the neutron's orientation is fixed.",
        None, "owed derivation", "C6: which neutral wave the neutron is",
        "the general construction of a whole particle (build-particle-overview) and the reflection-odd reading "
        "(attr-antiparticle)",
        "Granularity (admissible whole waves) and the Collapse (which persist); Geometry (K_Q); observations: the "
        "two moments", "DERIVABLE candidate; OBSERVATION decides the orientation", "yes"),
    row(22, "3.9",
        "The rows' measured outcomes as functions of their actual preparations (rows 26, 27 through the fibre "
        "test; rows 6, 7, 8 through the overlap's data), so that the test runs on each.",
        "combined_rows; overlap_rows (GAPs of attr-standing-waves' draft)", "to come (GAP in attr-standing-waves)",
        "C9: the verdict row by row",
        "observations not on file; the overlap's data (geometry-where-when-what)",
        "Geometry (the overlap's data); observations", "OBSERVATION decides", "yes"),
    row(23, "7.7; a4",
        "Every value of MG-D01 to MG-D10 read at its primary source with every printed digit and its uncertainty; "
        "values reduced through quantum electrodynamics labelled OBSERVED through a QED model.",
        None, "owed (sources)", "C3 to C9: the anchors and constraints",
        "the reading at the sources (two values on file: the proton's moment; the muon's (g-2)/2 as the listing "
        "prints it)", "observations", "OBSERVATION", "yes"),
    row(24, "Section 5; a5",
        "One physics derivation, not load bearing, beside E2 and each of M1 to M8 in the minimum set.",
        None, "owed derivation", "the three supports of the page", "none written",
        "as each card", "DERIVABLE", "yes"),
    row(25, "E4; 3.3",
        "Whose time 'one moment' is across separated bodies, so that the induction impulse's 'a at each moment' "
        "need not name one observer's clock.",
        None, "owed derivation", "E4, C3: changes act at once", "DERIVE-T",
        "Collapse (its moment at all times, registry 2.3); Geometry (M3,1 clocks)",
        "DERIVABLE candidate, or JUST IS candidate (registry 2.3)", "yes", "R081"),
    row(26, "Section 5.4",
        "The specific statements leave the documents: ec_two_mode_samples becomes a call of E2 "
        "(signed_cosine_readout); ec_moment_ratio and ec_evaluated_ratio (measured values, an amplitude fixed by "
        "hand) leave the documents.",
        "Patterns.Finite.Algebra.ec_two_mode_samples; ec_moment_ratio; Numerics.ec_evaluated_ratio", "proved",
        "none (they carry nothing)", "the scrub at the batch (proof gate 9)", "none",
        "SPECIFIC: general forms E2 (ec_two_mode_samples); none needed for the ratio",
        "SPECIFIC, general form named"),
]

PROPS = [
    ("Collapse", "force as the offset",
     "The force on a centre is the offset of the centre of the Collapse's odds from the wave's own centre; a "
     "magnetic force on a moving charge is such an offset.",
     "DERIVED as mathematics (the offset formula, F-2); the electric local factor NOT YET UNDERSTOOD (E-3)",
     "C2, C3", "R002"),
    ("Collapse", "odds over whole histories of a moving charge",
     "The odds over a moving charge's whole history give the term across the velocity (V x B) of 3.3.",
     "NOT YET UNDERSTOOD (unify-electrostatics Q-4); the author's whole-history overlap (16 November 2026) is a HINT",
     "C3", None),
    ("Collapse", "changes at once",
     "Every change acts at once; the induction impulse reads a at each moment.",
     "DERIVED on H1 (Document 5, Theorem B, reviewed); at all times: JUST IS (registry 2.3)", "E4, C3", None),
    ("Collapse", "the shared moment",
     "One moment across separated bodies, read without naming one observer's clock.",
     "NOT YET UNDERSTOOD (T-18; COL10)", "E4", "R081"),
    ("Collapse", "the analyser's two outcomes",
     "An analyser on a spin doublet draws one of the two allocations n+ + n- = 1 in whole numbers; its odds are "
     "needed, its workings are out of scope.",
     "DERIVED that only two allocations exist (doublet_allocations); the odds of each NOT YET UNDERSTOOD", "C5",
     None),
    ("Collapse", "angular momentum kept at a collapse",
     "A collapse that reverses a body's spins keeps the sum of the body's and the spins' angular momentum.",
     "JUST IS candidate / DERIVED candidate (momentum DT-17, from the Collapse and Granularity on the author's "
     "standing word that momentum, linear and angular, follows from them); not derived here", "C7", None),
    ("Collapse", "a specimen's preparations",
     "Which whole-sample preparations a specimen holds, with what populations, at a temperature and setting.",
     "NOT YET UNDERSTOOD (with Granularity's admission)", "C8", None),
    ("Granularity", "whole steps of spin",
     "A packet's spin projection takes the values +-s0/2 on the doublet, with s = hbar.",
     "DERIVED on the standing-wave axiom (space-spin; attr-standing-waves C1)", "C5", None),
    ("Granularity", "whole units of charge circulation",
     "A whole wave's total circulation is a whole number of units (the proton one, the neutron zero).",
     "DERIVED on the axiom for K_Q (space-charge)", "C6", None),
    ("Granularity", "admissible whole hadron waves",
     "The proton and neutron are among the few admissible whole waves passed from Granularity to the Collapse.",
     "NOT YET UNDERSTOOD; HINT (the author, 16 November 2026)", "C6", None),
    ("Granularity", "joint occupations",
     "Which joint occupations of electron patterns a specimen admits (exclusion).",
     "NOT YET UNDERSTOOD (attr-exclusion's pair wave; exchange IMPORT where used)", "C8", None),
    ("Granularity", "what turns a packet's axes",
     "The rate at which a moving packet's axes turn, fixed for each species (k).",
     "NOT YET UNDERSTOOD; JUST IS candidate only as an anchor (k is a constant its observation fixes)", "C4", None),
    ("Geometry", "P7, the comparison on paths",
     "The charge comparison extends from the internal clock to paths of M3,1 as A = Omega dt - a.dX.",
     "UNTRACED, under test; candidate: a cross block between K_Q's value plane and M3,1 (the overlap derivation's "
     "F6b), allowed by the author's word of 6 December 2026, not determined", "C3, C9", "R107"),
    ("Geometry", "the pairing and the angle between spaces",
     "Whether the spaces, and an internal direction and M3,1, sit at a tilt; the pairing's law of change.",
     "NOT YET UNDERSTOOD (not determined; GEO-X-17 proposed by the overlap derivation)", "C4, C9", "R107"),
    ("Geometry", "Omega0 from K_E",
     "The comparison a resting source sets as a function of the place (STATIC), and one angle for both frames "
     "(COMMON-ANGLE).", "NOT YET UNDERSTOOD (UNTRACED)", "C3", "R104"),
    ("Geometry", "the change of frame at a place",
     "Observers in relative motion at a place compare clocks and rulers by t0 = gamma(t - u.X/C^2).",
     "DERIVED in SR-1 along one line of motion on A3-M, S-H, S-I (UNTRACED) and the anchor (HINT); every "
     "direction rests on S-I", "C3, C4", "R113"),
    ("Geometry", "the clock step over a laboratory",
     "C^2 grad f = f w; one clock serves a laboratory exactly where the integral of f.dr between its parts is zero.",
     "DERIVED (clockStep_from_conservation; same_clock_iff_fdr_integral_zero, reviewed)", "C3", None),
    ("Geometry", "a turn lifts to the spin multiplet",
     "A turn of the apparatus acts on a packet's spin multiplet as a representation of SU(2) (M1, OPL-0177).",
     "UNTRACED; candidate: the same missing object as the pairing between spaces (space-spin's insight)", "C5",
     "R107"),
    ("Geometry", "the spin Form",
     "The doublet on the spin space's selected Form, with its brackets.",
     "DERIVED on the selected Form (space-spin); the Form's selection UNTRACED", "C5, C7", None),
    ("Geometry", "the charge interval",
     "The oriented value plane on a fixed interval, with the wave's action, fixed ends and finite energy (P1 to P6).",
     "UNTRACED (selected Form; space-charge)", "C6", None),
    ("Geometry", "what samples a whole wave's density",
     "A whole hadron's magnetic response samples its circulation density through one profile, orientation and "
     "strength (P9).", "NOT YET UNDERSTOOD (UNTRACED)", "C6", None),
    ("Geometry", "a regular comparison over the whole region",
     "P7's a is defined and twice differentiable over the whole region, so no magnetic source exists.",
     "UNTRACED (a hypothesis of the class); a confirmed magnetic charge would leave it", "C9", None),
    ("Geometry", "where a pair entry sits",
     "The once-added amount of a pair entry is placed among places as the curvature totals of regions that cut "
     "its support read it.",
     "DERIVED in part (the overlap derivation, OV-5: not fixed by the totals of regions holding the whole "
     "arrangement); the placement itself NOT YET UNDERSTOOD", "E1", "R001"),
]


def main():
    op = {"_how_to_read": ("The Lean statements and owed derivations the page attr-magnetism.html waits on, one row "
                           "each (BUILD_WAVE_1_MESSAGE, 'The open-proofs list', with BUILD_COMMON_v2). Written by "
                           "BUILD-attr-magnetism, Sunday 6 December 2026. Nothing here is proved by this build; each "
                           "'state' is the state on file. register_id names a row of plan/OPEN_PROOFS_REGISTER.json "
                           "where one exists. Every proof is held until all waves are built (the author, 6 December "
                           "2026)."),
          "doc": DOC, "rows": ROWS}
    pp = {"_how_to_read": ("What the page attr-magnetism.html needs of each of the three objects (BUILD_COMMON_v2, "
                           "addition 3). One row per property. Written by BUILD-attr-magnetism, Sunday 6 December "
                           "2026. The Collapse's workings are out of scope (registry 2.1): only what is needed of it "
                           "is recorded."),
          "doc": DOC,
          "rows": [{"object": o, "property": p, "statement": s, "status": st, "serves": sv, "register_id": r}
                   for o, p, s, st, sv, r in PROPS]}
    for name, data in (("OPEN_PROOFS.json", op), ("OBJECT_PROPERTIES.json", pp)):
        with open(os.path.join(ART, name), "w", encoding="utf-8", newline="\n") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
        print("wrote", name, len(data["rows"]), "rows")


if __name__ == "__main__":
    main()
