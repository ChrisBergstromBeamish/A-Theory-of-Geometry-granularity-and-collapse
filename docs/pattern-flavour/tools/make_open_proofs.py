# make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for the page pattern-flavour
# (build wave 6, 6 December 2026; BUILD_WAVE_1_MESSAGE.md "The open-proofs list" and BUILD_COMMON_v2.md
# addition 3). No row is proved here: the author holds every proof until all waves are built.
# Run: python -I -B -X utf8 make_open_proofs.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "pattern-flavour"


def op(ref, statement, lean_name, state, claim, missing, objects, kind, general, register_id=None, holder=DOC):
    return {"doc": DOC, "ref": ref, "statement": statement, "lean_name": lean_name, "state": state,
            "claim_served": claim, "missing": missing, "objects": objects, "kind": kind, "general": general,
            "register_id": register_id, "holder": holder}


OPEN = [
    op("3.7; 4.7; Appendix C (c1)",
       "c1: for every finite type T of tags and every observation map O on the injections T -> N>=1 with "
       "O(sigma o p) = O(p) for every permutation sigma of N>=1: (i) the placements p' with O p' = O p are every "
       "injection, an infinite set exactly when T is nonempty (for T empty, the one empty placement); (ii) for every "
       "S with |S| = |T| they include all |T|! bijections T ~ S; (iii) under a matched partition read by O "
       "(T = disjoint union of G_j, S = disjoint union of S_j, |G_j| = |S_j|) exactly the prod_j |G_j|! "
       "group-respecting bijections agree.",
       "placements_agree_without_index_reading", "to come",
       "2.7 and the title's last clause (no observation on file places a tag on a mode); G7: carried today only by the number 6",
       "T1 (the derivation in the general case), T2, the freeze, then Codex's draft from the card; the minimum-chain "
       "audit first. On file only the six-name instances f_prep_counts, bijections_six, bijections_within_signs, "
       "bijection_count_closed, Pilot.Closed.F_PREP_bij (SPECIFIC).",
       "Geometry (the positive indices of K_F's Form, GEO-F-3); observation: OC-1, no column reads an index (V.F.noindex)",
       "DERIVABLE (pure combinatorics: permutation invariance, Fintype.card_equiv, Fintype.card_perm)", "yes"),
    op("3.4; 3.6; 4.4; Appendix C (c2)",
       "c2: for every m >= 1 windows 0 < lo_i <= hi_i and H-FWD as a named hypothesis: for every (Omega, m_i, n_i) "
       "with every |m_i - n_i| Omega in W_i: (i) for every k >= 1, (Omega/k, k m_i, k n_i) passes; (ii) for every "
       "t, (Omega, m_i + t, n_i + t) passes with every gap kept; (iii) every 0 < Omega < 2 min_i {lambda_i, delta_i} "
       "has passing gaps, so with every delta_i > 0 the set has no positive lower bound, and by (i) a family with one "
       "passing point has none; with the set form Passes_W(Omega) <-> 0 < Omega and for all i, Omega in the union "
       "over d >= 1 of [lo_i/d, hi_i/d].",
       "rate_windows_fix_no_spacing", "to come",
       "2.4 and 2.6 (the windows fix no spacing, gap, mode number or constant); G7: carried today on four windows only",
       "T1, T2, the freeze, then Codex's draft (it stops on any reframing of H-FWD); the minimum-chain audit first. "
       "Its parts are on file (dilation_preserves_rates, translation_preserves_gap, small_spacing for every m, "
       "mul_mem_Icc_iff); the set level for every m is not stated (passesW is on four windows).",
       "Geometry (one spacing Omega_F = pi v_F/L_F of K_F, P1, P2); observations: the four meson windows (evaluated, IMPORT)",
       "DERIVABLE (pure mathematics with H-FWD as a hypothesis); probably ONE-LINE calls of the four parts on file",
       "yes"),
    op("3.11; 4.11; Appendix C (c3); 7.3 n6",
       "c3: for every electric reading m (m = 0 included) and spin j, the admitted wholes on the seven Forms with "
       "readings (m, j): which Form data can differ among them (the flavour mode; the inertia store's admitted "
       "values on its time return; the sizes) and the rest energies they admit as functions of the Forms' "
       "constants; fix on D_e, test on D_mu and D_tau.",
       "charged_family", "to state",
       "n6 (what separates the electron, muon and tau, and at m = 0 the neutral tags); cited by particle-electron, "
       "particle-muon, particle-tau and the three neutrino documents",
       "T1 first (Claude: reading a rest energy through a clock rate, A3.2, is general relativity's step); the "
       "inertia store's admitted values (pattern-inertia c1, c2) and the admission on each space (R045) are inputs "
       "not yet on file.",
       "Geometry (the seven Forms and their constants); Granularity (the admitted wholes); observations: the rest "
       "energies D_e, D_mu, D_tau as anchors with their uncertainties",
       "DERIVABLE with an OBSERVATION as anchor (fix on one, test on two)", "yes"),
    op("3.1; 4.1",
       "C1 unrouted_no_reading at sigma = flavour: for every census row r, Certifies r flavour noReading and not "
       "Alarm r flavour; for every list of rows, the flavour inventory is (0, 0, its length).",
       "unrouted_no_reading", "to come",
       "2.1 and the title's first clause (every flavour cell NO-READING, no alarm), in general; the editions 1 to 3 "
       "are carried today by counts_flavour",
       "pattern-colour's card C1: its T1 and Codex's draft (pattern-colour a1).",
       "observation: OC-1 (the census schema)", "DERIVABLE (definitions; one induction)", "yes", None, "pattern-colour"),
    op("3.1; 5.1; 7.6 a1",
       "a1: the 1,196 per-row flavour certificates of each census edition regenerated with docstrings that begin "
       "'Instance of unrouted_no_reading (sigma = flavour)'.",
       None, "to come (re-pointing; no proof changes)",
       "3.1's instances", "C1 first; then the generator (gen_reconcile.py) by the Lean writer.",
       "observation: OC-1", "DERIVABLE (mechanical)", "SPECIFIC (instances of C1)"),
    op("3.3; 7.6 a4",
       "a4: generated read-backs on census edition 5 for V.F.types (the e, mu, tau rows per sign, the six neutral "
       "sign rows, the four K rows, the D0, B_d, B_s pairs) and V.F.isolabels; F.GAPS.ratio-obey (every solution's "
       "gap ratios lie in the ratio windows); F.EXTRA.395-533.noCPT (5.299 < 8.81 and the no-CPT disjointness).",
       None, "to come (checks of observations)",
       "3.3 and 3.5 (the listing as constraints)", "the generator for edition 5 (Codex); BLOCKED on the claims page.",
       "observations: OC-1, the meson windows", "OBSERVATION decides (read-backs)", "SPECIFIC by the number test (observations)"),
    op("3.5 (iii); 7.6",
       "F.GAPS.index: every solution of the four windows has an occupied index of at least 3353 (from d_Bs >= 3352 "
       "with m = n + d, n >= 1); so a physically established ceiling on the occupied index below 3353 excludes the "
       "common-spacing Form.",
       None, "to come (one line)",
       "E1's deciding observation", "m = n + d with n >= 1 is not modelled in Lean (BLOCKED on the claims page).",
       "Geometry (positive indices); observations: the four windows", "DERIVABLE (one line on flavour_index_floor)",
       "SPECIFIC (instance by observation of 3.4)"),
    op("3.9; 7.6 a3; 7.11",
       "a3: the neutrino comparison from the printed digits in exact rational arithmetic: the ratios 2445/76 and "
       "630/19, the windows [3460/111, 24680/743] and [24800/777, 25600/743], no gap ratio of three consecutive "
       "lines in either, the ratio 32 of (a, a+1, a+33) in both.",
       "Pilot.Closed.F_PREP_neutrino; f_neutrino_witness", "proved, public at v1.2.0 (repair round; re-audit pending)",
       "2.9 / 3.9 (three consecutive lines excluded)",
       "the re-audit of Pilot.Closed.F_PREP_neutrino (it computes the windows from Pilot.R.Data); f_neutrino_witness "
       "copies the earlier page's printed windows, of which [31.92, 34.45] is not an outward rounding.",
       "observations: S067DM1, S067DM3 (template constants, IMPORT)", "OBSERVATION (arithmetic on the listing)",
       "SPECIFIC by the number test; its general part is single_line_constant and f1"),
    op("3.3; 3.5; 3.9; 7.6 a5",
       "a5: the four meson rate entries with their AC and no-CPT lines, S067DM1, S067DM3 and S007NE/NI at the "
       "listing's printed values, flags and labels, as rows of a new observations file beside OBSERVATIONS_v0.1.",
       None, "owed (sources)", "3.3, 3.5, 3.9 (the windows and scales as anchors with their uncertainties)",
       "Codex's transcription; the controller places the rows.", "observations", "OBSERVATION", "SPECIFIC (data)"),
    op("3.4; E2; 7.6 a6",
       "a6: MX-P05's clock half (gamma with the carried clock g = 1/gamma) is an instance of Part I's "
       "moving_observer_reads (f_O = f/gamma); whether anything on file carries H = gamma E_* for an energy carried "
       "by the moving whole.",
       None, "owed derivation (joint check)",
       "3.4's H-FWD reduction of each rate to the whole's own clock",
       "one joint check, run once for space-flavour a2, attr-mixing a2 and quark-up c4 (Claude; Part I).",
       "Geometry (M3,1, the clock along a path); observation: none", "DERIVABLE", "yes", "R500", "space-flavour"),
    op("3.4; n3",
       "WHOLE-CLOCK: an internal wave of a whole keeps the clock of the observer on a platform at the whole's place; "
       "in motion, f/gamma (DT-5 for every space); behind MX-P06, on which H-FWD rests.",
       None, "owed derivation", "3.4, 3.5 (H-FWD's clock); n3",
       "a3 at object-geometry; the author's hint of 30 November 2026 beside MX-P06 points to it.",
       "Geometry (M3,1; a whole's waves at one place); Collapse (the parts of a whole at one place, the hint's reading); "
       "observation: meson rates against momentum spectra", "DERIVABLE candidate", "yes", "R097", "object-geometry"),
    op("3.9 (i)", "f1 tag_share_general: for every finite set S of positive lines and every rows s, b: |A_bs(tau)|^2 = "
       "sum over m, n in S of conj(b_m) s_m b_n conj(s_n) e^{-i(m-n) Omega_F tau}; constant exactly when every gap's "
       "sum vanishes.",
       "tag_share_general", "to come", "2.9 (a changing yield needs two shared lines), in general",
       "space-flavour's card f1 (T1, Codex's draft).", "Geometry (K_F's modes)", "DERIVABLE", "yes", "R494", "space-flavour"),
    op("3.8 (b)", "f2 flavour_timing_invariant: for every m, n >= 1, T_mn = z_m^n conj(z_n)^m is the same at every time "
       "of the free evolution; a sign family multiplies it by eps_m^n eps_n^m, the reflection by (-1)^(m+n).",
       "flavour_timing_invariant", "to come", "2.8 / 3.8 (b): the flavour space's signed witness is kept by free motion",
       "space-flavour's card f2.", "Geometry (K_F's modes)", "DERIVABLE", "yes", "R495", "space-flavour"),
    op("3.8 (a)", "attr-mixing c1 separable_motion_keeps_each_circulation (with c4 uniform_coupling_keeps_total): every "
       "separable motion keeps each modal circulation J_n = det(X_n, P_n).",
       "separable_motion_keeps_each_circulation", "to come", "2.8 / 3.8 (a): the electric circulation is kept by every separable motion",
       "attr-mixing's cards c1, c4.", "Geometry (K_Q's modes)", "DERIVABLE", "yes", "R599", "attr-mixing"),
    op("3.8; n4", "K-MAP: the motion, or the discrete change Granularity supports, that takes a neutral whole between its "
       "opposite tags at fixed total charge, its rate, and its readout in the charged daughters.",
       None, "owed derivation", "2.8 / 3.8: the alarm on FL3; n4",
       "free and coupled motion keep every circulation and the flavour witness; nothing on file derives another motion "
       "from the Geometry of the space that holds the neutral sign, or a change by the Collapse on it; CPLEAR's "
       "sign-by-time bins and KTeV's data are not assembled.",
       "Geometry (the space carrying the neutral sign); Collapse (a change on it, row C41); Granularity (its options); "
       "observations: CPLEAR 1998, BABAR 2002, CDF 2006, KTeV",
       "DERIVABLE, or JUST IS candidate (a property of the Collapse), or OBSERVATION decides", "yes", "R608", "quark-strange"),
    op("3.2; n1", "ADMISSION: on K_F, which cycle the standing-wave axiom compares (K-F.1: the common turn or the free "
       "time), hence the admission G_F (K-F.3): which flavour packets are complete, which indices are occupied.",
       None, "owed derivation", "3.2 (whether a passing reading's wave is a complete packet); 3.10; n1",
       "TRIP-DOMAIN and READ-TURN (central insight 9) are not settled; a calibrated action step on independently "
       "prepared wholes would decide.",
       "Granularity (the axiom on a cycle; s = hbar); Geometry (the Form); observation: an action step",
       "DERIVABLE or OBSERVATION decides; TRIP-DOMAIN a JUST IS candidate", "yes", "R045", "object-granularity"),
    op("3.7; n2", "TAG-PREP: which preparation each tag makes (F-1 FL1b): the map from a listed tag to a mode or blend "
       "of K_F, through a registered reading sensitive to the mode (both quadratures or the nodes) on a tagged whole.",
       None, "owed (observation decides)", "2.7 (placements), n2",
       "no observation on file reads a mode of K_F; no forward map from a K_F wave to an instrument (central insight 13).",
       "Geometry (the forward map); Collapse (what a detector registers, row C29); observation: a mode-sensitive "
       "reading on a tagged whole", "OBSERVATION decides", "yes"),
    op("3.10; n6", "OCCUPIED: how many indices of K_F are occupied in nature (GEO NYC-12: the exclusion of candidates, "
       "among them a fourth family, not carried).",
       None, "owed", "2.10, n6", "no general statement fixes the number; the S007 numbers read no index.",
       "Granularity (the admission); Geometry; observation", "DERIVABLE or OBSERVATION decides", "yes"),
    op("3.2; 3.4; c1; c2; 7.6 a8", "a8: one physics derivation for each proof in the minimum set (3.2, 3.4, c1, c2).",
       None, "owed (documentation)", "Sections 3 and 4", "after the minimum-chain audit and the proofs.",
       "—", "DERIVABLE", "yes"),
    op("5; 7.6 a10", "a10: an independent review of the public statements cited here (the claims page's audit LEAN-3 is "
       "the only one on file); the re-audit of Pilot.Closed.F_PREP_neutrino and Pilot.Closed.F_PREP_bij.",
       None, "owed (review)", "every claim of Section 3 carried by public Lean", "T5 reviews.", "—", "DERIVABLE", "yes"),
]

PROPS = [
    ("Collapse", "keeps every conserved total",
     "Every collapse keeps every total the conservation axiom declares conserved (the complete amount of energy, "
     "momentum, the charge); the balances of a tag event rest on it.",
     "DERIVED: collapse_keeps_of_conservation from A3 (registry 2.1; ledger row C02)", "3.3 (A3.1, A3.4)", None),
    ("Collapse", "each listed event is a collapse",
     "Every selected event, track, vertex and time of the census and the experiments is an observation, a collapse "
     "of the wave (the author's hint of 28 November 2026, quoted on the earlier page).",
     "HINT", "3.1, 3.3", None),
    ("Collapse", "which flavour reading a collapse keeps",
     "Which reading of K_F a collapse keeps as the attribute (COL F-1); this would decide whether any classification "
     "column (S, C, B') is a reading of K_F. Flavour does change in weak decays (FL4, OBSERVED).",
     "NOT YET UNDERSTOOD; JUST IS candidate (ledger row C20)", "3.1, 3.10", "R487"),
    ("Collapse", "a neutral tag's conversion",
     "What turns a neutral meson tag into its antimeson tag at fixed total charge, if not a motion of the Geometry: a "
     "change by the Collapse on the space that holds the neutral sign.",
     "NOT YET UNDERSTOOD (ledger row C41); JUST IS candidate only as a statement", "3.8 (the alarm), n4", "R608"),
    ("Collapse", "event numbers from the squared comparison",
     "Registered event numbers follow the squared comparison |A_bs|^2 (MX-P03, MX-P04): the Collapse's odds.",
     "JUST IS candidate or DERIVABLE through wf-born-rule C1, C2 (ledger rows C11, C40)", "3.9", None),
    ("Collapse", "what a detector registers of a whole's mode",
     "How an outside registration reads an internal mode of a whole: which preparation each tag makes (n2).",
     "NOT YET UNDERSTOOD (ledger row C29)", "3.7, n2", "R456"),
    ("Collapse", "flavour change in decays",
     "The change of flavour in weak decays and its balance in strong and electromagnetic channels (FL4).",
     "NOT YET UNDERSTOOD; set aside with the weak mechanism (d4); collapse-decay's", "n5", None),
    ("Granularity", "the admission on K_F",
     "Which cycle the standing-wave axiom compares on K_F (K-F.1), hence G_F (K-F.3): which flavour waves are "
     "complete packets and which indices are occupied.",
     "NOT YET UNDERSTOOD (ledger rows G10, G11)", "3.2, 3.10, n1", "R045"),
    ("Granularity", "the unit s = hbar",
     "One unit for every space by the standing-wave axiom, fixed by Planck's constant (AN-1; K-F.4).",
     "JUST IS (registry 3.1, OBSERVATION used as the anchor)", "n1", None),
    ("Granularity", "a ceiling on the occupied index",
     "Whether Granularity fixes a largest frequency or a finite number of modes in a whole (TOP-FREQ): a ceiling on "
     "the occupied index below 3353 would exclude the common-spacing Form on the four windows.",
     "JUST IS candidate (TOP-FREQ); NOT YET UNDERSTOOD (ledger rows G12, C42)", "3.5 (iii), E1", "R064"),
    ("Geometry", "every index and gap has its wave",
     "On K_F's Form every positive index has a pure wave at every energy, and every positive gap a two-line wave.",
     "DERIVED on the selected Form: flavour_image, flavour_gap_wave (every_index_every_reading, two_line_fringe); "
     "the Form UNTRACED", "3.2", None),
    ("Geometry", "one spacing for every whole",
     "L_F and v_F are constants of the space, so every whole's flavour beats are whole multiples of one "
     "Omega_F = pi v_F / L_F (P1, P2).",
     "DERIVED on the Form (space-flavour 3.2); the Form UNTRACED", "3.4, 3.5", "R102"),
    ("Geometry", "the whole's clock",
     "Every internal wave of a whole keeps the whole's clock (MX-P06); in motion, f/gamma; on it a listed rate is a "
     "beat on the whole's own clock.",
     "NOT YET UNDERSTOOD; DERIVABLE candidate (central insight 11; ledger row Y16); HINT of 30 November 2026",
     "3.4, 3.5, n3", "R097"),
    ("Geometry", "the constants are not fixed",
     "No observation on file fixes L_F, v_F or I_F; three named measurements would; the windows bound v_F/L_F.",
     "DERIVED (space-flavour 3.12: Pilot.Unfixed.Constants, f_successive_ranks; ledger row Y14)", "3.6", None),
    ("Geometry", "a forward map from a flavour wave to an instrument",
     "A production and detection equation that reads an index or a quadrature of K_F on a tagged whole.",
     "NOT YET UNDERSTOOD (central insight 13; ledger row Y07)", "3.1, 3.7, n2", None),
    ("Geometry", "where the neutral sign is held",
     "Which space holds the sign that tells a neutral meson from its antimeson, and whether a coupling between modes "
     "on it turns one into the other (c4's class or wider).",
     "NOT YET UNDERSTOOD (attr-mixing n3)", "3.8, n4", "R608"),
    ("Geometry", "what separates wholes of equal charge and spin",
     "Which Form data differ among the admitted wholes of equal charge and spin (the flavour mode, the inertia store's "
     "admitted values, the sizes), and the rest energies they admit.",
     "NOT YET UNDERSTOOD (card c3, to state)", "n6", None),
    ("Geometry", "how many indices are occupied",
     "Whether the Geometry excludes candidates, among them a fourth family (GEO NYC-12).",
     "NOT YET UNDERSTOOD", "3.10, n6", None),
    ("Geometry", "one whole, one preparation",
     "A tagged particle is one history with, on each space, the wave it carries; a tag reads the whole, and what a "
     "share of a whole is waits on one definition (X-g).",
     "NOT YET UNDERSTOOD; candidate (central insight 10)", "3.7, 3.10", "R436"),
]


def main():
    op_doc = {"_about": "One row per Lean statement or owed derivation the page pattern-flavour waits on (build wave 6, "
                        "6 December 2026; first pass). Fields as BUILD_WAVE_1_MESSAGE.md names them, with register_id "
                        "(plan/OPEN_PROOFS_REGISTER.md) where a row exists, and holder where the statement is held by "
                        "another document. No row is proved here; the author holds every proof until all waves are built.",
              "rows": OPEN}
    pr_doc = {"_about": "One row per property the page pattern-flavour needs of one of the three objects "
                        "(BUILD_COMMON_v2, addition 3). The Collapse's workings are out of scope: only what is needed "
                        "of it is recorded.",
              "rows": [{"object": o, "property": p, "statement": s, "status": st, "serves": sv, "register_id": r}
                       for o, p, s, st, sv, r in PROPS]}
    for name, doc in (("OPEN_PROOFS.json", op_doc), ("OBJECT_PROPERTIES.json", pr_doc)):
        with open(os.path.join(ART, name), "w", encoding="utf-8", newline="\n") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
        print("wrote", name, len(doc["rows"]), "rows")


if __name__ == "__main__":
    main()
