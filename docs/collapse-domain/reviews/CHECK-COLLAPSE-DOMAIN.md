STATE (CHECK-COLLAPSE-DOMAIN, independent checker; Fri 4 December 2026, started 21:52 PST, written 22:12 PST, by `date`): COMPLETE. 49 verdicts: AGREE 25, AGREE AFTER CORRECTION 23, DOES NOT AGREE 1. Two alarms, each with its premise list (section 4). Scripts cd1 to cd4 rerun: outputs identical to the files on disk, every line True. My scripts: `reviews\scripts\ck1_quotations_both_archives.py`, `ck2_corrections.py`, each with its `_output.txt` (all True). No file changed except this report and my scripts; no git command; no Downloads folder opened.

# Independent check of "What a collapse can collapse" (COLLAPSE-DOMAIN)

Checked: `TR\docs\collapse-domain\derive\COLLAPSE_DOMAIN_DERIVATION.md` with `scripts\cd1` to `cd4`, against its brief `TR\specs\COLLAPSE-DOMAIN_MESSAGE.md` (with the 21:30 PST correction: O-i, O-ii and O-iii carried side by side). Read first, in full: `GR\specs\COMMON_RULES.md`, `RL\PROOF_GATE.md`, `RL\PREMISE_RULE.md`, `RL\PHYSICS_IRON_MAN_PROTOCOL.md`; then the sources at the lines cited: the published Minimum Collapse Step (sections 2 to 6.4, A1 to A8, eqs. (7) to (34), (41) to (46)); `GR\doc6\derive\BOUNDARY_DERIVATION.md` (Parts A, B, D; STOP 2); `GR\doc6\derive\LAW_DERIVATION.md` (D0-K); the Collapse object (COL-3, COL-11, COL-13, X-6, X-20, X-23, X-24, line 107); the Granularity object (lines 18, 19, 39, 44, GRN-20, GRN-42, GRN-OPT, K-M3.4, K-S.4, K-X.13, GRN-U); `AXIOM_STANDING_WAVES_v0.5.md` (lines 16, 46, 59); `FIELDS.md` (T-30); `DEFINITIONS_AUDIT_v0.1.md` (T-10, T-30, T-39); `SECONDARY_AXIOMS_v0.6.md` (REGION-ACTION); `TR\docs\force-gravity-overlap\SPEC.md` (b1); `TR\plan\QVET_2.md` (FG-b1); `TR\plan\QVET_1.md` (SC-b3); `Momentum.lean` (`overlapShare`, line 181); `Proofs\SR\FromConservation.lean` (header, SR-L1 to SR-L9, SR-L15); `GR\doc5\derive\ATONCE_GENERAL.md` (Corollary A3); `THINGS_THAT_JUST_ARE.md` (2.1 to 2.3); `PHYSICS_FRAMING.md` (for Q8). The author is quoted below only from CW and `GR\chris_words\`.

Every result is judged on its own text, scripts and sources. Labels used: DERIVED, DEFINITION, OBSERVED, HINT, IMPORT, UNTRACED, NOT FIXED, mathematics.

## 1. Recomputation

- cd1 to cd4, rerun with `python -I -B -X utf8`: each output identical to the `_output.txt` on disk (diff empty); 10 + 12 + 13 + 11 lines, all True.
- What the scripts carry, read line by line: cd1 (a) is the complex Lagrange identity pair by pair (correct; it gives R1.1 for every number of modes). cd1 (b), (f), cd4 (d) "d_f_from_deficits" restate a definition or an identity and carry no inequality; the inequalities they stand beside (|A| ≤ 1; ω̄ ≤ E_cap/ħ; u_B < 1) were checked by hand here and in ck2 (f). cd3 (c) assumes the change of (ω, k) with the frame as a covector, which is the statement that the phase is the same number for every observer (see V20): the check is an identity of that assumption, not a derivation of it.
- ck2 (mine): (a) C-b on O-i written with A1 and A2 for both particles keeps ħ, as Għ/C³ (V5); (b) the kernel's mean over a shell-shaped share is 1/R at every place inside it and 1/a outside (V14); (c) proportional coefficient sequences have the same mean frequency, and at equal action the same energy (V26); (d) R4.1's two inequalities coincide exactly at n = 1 and differ by (n − 1)ħ otherwise (V23); (e) κ ≤ ln(n_max·ω_max·T_H) with a largest whole number n_max (V24); (f) inside D0-K's hypothesis f > 0, u_B < 1 at every place (V28). All True.
- ck1 (mine): every quotation within reach of an author marker, searched in both archives together: 60 stretches; 49 found character for character; the 11 not found are not the author's words (search-term lists of the Searched line, the brief's H2 phrase, C2's object text, QVET_2's D02 title, the file title of CURRENT_PAPER.html). All 39 of section 1's quotations are found.

## 2. Verdicts

GENERAL or SPECIFIC (G3) is given for each result.

| # | Result or STOP | Verdict | GEN/SPEC |
|---|---|---|---|
| V1 | R1.1 (Cauchy–Schwarz, Lagrange identity) | AGREE | mathematics |
| V2 | R1.2, S_AB = A_AB·√(n_A n_B)·ħ, \|A_AB\| ≤ 1 | AGREE | GENERAL |
| V3 | Q1 (a), two packets in one comparison basis | AGREE | GENERAL |
| V4 | Q1 (b), where ħ enters O-i, O-ii, O-iii | AGREE | GENERAL |
| V5 | R1.3, ħ cancels from every candidate condition | AGREE AFTER CORRECTION (changes a result) | GENERAL |
| V6 | R1.4, one moment against space and time | AGREE | GENERAL |
| V7 | The share in the four-dimensional O-iii | AGREE | GENERAL |
| V8 | O-ii and O-i over time | AGREE | GENERAL |
| V9 | Q1 (d), "It shouldn't matter" tested | AGREE AFTER CORRECTION (changes a result); ALARM | GENERAL |
| V10 | Q1 (e), internal spaces | AGREE | GENERAL |
| V11 | Lemma Z | AGREE | mathematics |
| V12 | Lemma B | AGREE AFTER CORRECTION | mathematics |
| V13 | Lemma RL | AGREE AFTER CORRECTION | mathematics |
| V14 | R2 and the Q2 table | AGREE AFTER CORRECTION (changes a result) | GENERAL |
| V15 | Which form msg_1377 describes | AGREE AFTER CORRECTION (changes a result) | GENERAL |
| V16 | ALARM of section 4 (C2) | AGREE AFTER CORRECTION (premise list) | GENERAL |
| V17 | R3.1 | AGREE AFTER CORRECTION (changes its scope) | GENERAL with a STOP |
| V18 | R3.2 | AGREE | GENERAL |
| V19 | R3.3 | AGREE AFTER CORRECTION (label) | GENERAL |
| V20 | The phase the same for every observer; beside item 3.1 | AGREE AFTER CORRECTION (label) | GENERAL |
| V21 | The author's question, msg_1373 and msg_1371 | AGREE | GENERAL |
| V22 | C-a: condition, set, edge, energy | AGREE | GENERAL |
| V23 | R4.1 | AGREE | GENERAL |
| V24 | R4.2, κ ≤ ln(ω_max·T_H) | AGREE AFTER CORRECTION (changes what is missing) | GENERAL, conditional |
| V25 | C-b on O-iii, \|A_AB\| ≥ (n_A n_B)^(−1/2) | AGREE | GENERAL |
| V26 | C-b on O-iii at the least whole action, and its exclusion by (a) | AGREE AFTER CORRECTION (changes a result) | SPECIFIC (n = 1) |
| V27 | C-b on O-ii | AGREE | GENERAL |
| V28 | C-b on O-i, and its instance excluded by (a) | AGREE AFTER CORRECTION | instance SPECIFIC (n_A = 1) |
| V29 | R4.3 | AGREE | GENERAL |
| V30 | C-c gives a least separation, never a largest | AGREE AFTER CORRECTION (changes a result) | GENERAL |
| V31 | C-c the same statement as the MCS; H3 | AGREE | GENERAL |
| V32 | Q5 | AGREE | GENERAL |
| V33 | Q6 (a), Fermi LAT and GBM 2009 | AGREE AFTER CORRECTION | SPECIFIC (S) |
| V34 | Q6 (c), Hubble 1929 | AGREE AFTER CORRECTION | SPECIFIC (S) |
| V35 | Q7, the loop | AGREE AFTER CORRECTION (changes a result) | GENERAL |
| V36 | Q8 | AGREE AFTER CORRECTION | words |
| V37 | STOP-1 | AGREE AFTER CORRECTION | |
| V38 | STOP-2 | AGREE | |
| V39 | STOP-3 | AGREE | |
| V40 | STOP-4 | AGREE | |
| V41 | STOP-5, T_H | DOES NOT AGREE | |
| V42 | STOP-6 | AGREE AFTER CORRECTION | |
| V43 | STOP-7 | AGREE | |
| V44 | STOP-8, observation (b) | AGREE (confirmed) | |
| V45 | STOP-9 | AGREE | |
| V46 | Premise table | AGREE AFTER CORRECTION | |
| V47 | Law list | AGREE AFTER CORRECTION | |
| V48 | The gate and the G8 line | AGREE AFTER CORRECTION | |
| V49 | check_words, check_numbers, quotations | AGREE | |

Tally: AGREE 25; AGREE AFTER CORRECTION 23; DOES NOT AGREE 1.

## 3. The reasons and the corrections, as exact text

**V1 to V4.** R1.1: the identity cd1 (a) is right for complex coefficients, and equality holds exactly for proportional sequences. R1.2: hypotheses are A1 for both packets and one orthonormal comparison basis, both stated; A1 is the only place ħ enters O-iii and the unnormalised O-ii (n_A n_B ħ²ρ), and in O-i ħ enters only when B's energy is written with A1 (and ω̄ = E/Q, A2), as Għ/C³ (cd1 (i) rechecked). Nothing else in the three forms holds ħ (the basis is written with k and ω, the kernel with G and C). The "whole number of ħ exactly when n_A n_B is a square" sentence is exact.

**V5, R1.3 (changes a result).** R1.3 shows the cancellation for C-a, C-b on O-iii, C-b on O-ii and C-c. It does not hold for C-b on O-i written with A1 and A2 for both particles: n_A·O-i(A|B) ≥ 1 becomes 4π·n_A·n_B·(Għ/C³)·(ω̄_B/C)·f_x·K ≥ 1, with K the double mean of the rods' kernel over the two shares (ck2 (a): its derivative in ħ is not zero). The derivation's own Q1 (b) gives this factor; section 0 item 1 and R1.3 then say the opposite. Correction, section 0 item 1, replace "In every candidate condition written with A1 and A2, ħ cancels: what is left is a condition on phases and whole numbers. Where a scale appears, it comes from T_H, from a top frequency, or from the waves' profiles, never from ħ alone." by: "In C-a, C-b on O-iii and O-ii, and C-c, written with A1 and A2, ħ cancels: what is left is a condition on phases and whole numbers, and a scale comes from T_H, a top frequency or the waves' profiles. In C-b on O-i, written with A1 and A2 for both particles, ħ stays, as Għ/C³: 4π·n_A·n_B·(Għ/C³)·(ω̄_B/C)·f(x)·⟨𝒢_h⟩_AB ≥ 1." Same change at the end of R1.3 ("in every condition it cancels" becomes "in every condition except C-b on O-i it cancels").

**V6 to V8.** R1.4 (i), (ii) and the window mean are exact (cd2 (a), (b)); "a rate" is right. The share in the four-dimensional O-iii: under its stated hypotheses (one make, sharp frequencies, a still arrangement) the mismatch (s − 1)ω_own on every shared spatial mode gives a zero mean per unit time unless s = 1, that is unless the integral of f · dr between them is zero.

**V9, Q1 (d) (changes a result; ALARM, section 4).** The three steps are computed correctly from their premises, but the conclusion is stated more strongly against the author's words than the steps carry, and it is not flagged as an alarm.
- Step 1 holds at the moment of registration only. At the moment of sending, the quantum's wave and the particle's wave are both at x. The moment of comparison is not fixed (the derivation's own STOP-3).
- Step 3: by the derivation's own Q1 (c), the observing particle and a particle of its make with sharp frequencies, joined by a non-zero integral of f · dr, also have zero overlap per unit time. So over space and time the two choices give the same value, zero, in that whole class. They differ only where the observed particle shares a frequency with the observing particle in P's units.
- Correction, replace "So "It shouldn't matter" holds for none of the three forms as an identity; the difference enters at the place of each wave at the moment of comparison (all forms), at the energy at that place (O-i), and at the shells (O-iii over space and time)." by: "So the two choices do not give one value of the overlap for every pair of waves. The difference enters at three steps. (1) At the moment of registration, the place of each wave differs (all forms); at the moment of sending both waves are at x, and which moment is meant is not on file (STOP-3). (2) In O-i, the energy and its place at the moment T differ; the placing rests on P13 (UNTRACED). (3) In O-iii over space and time, the shells differ; this rests on A5 (UNTRACED), on the strict form for a positive rest frequency (not on file), on PH-P08 (IMPORT) and on the window (STOP-3). Over space and time the two choices give the same value, zero per unit time, for every observed particle that shares no frequency with the observing particle in P's units. For particles of one make with sharp frequencies, that is every pair joined by a non-zero integral of f · dr (Q1 (c)). ALARM: this reads against the author's msg_1379; each step rests on a premise that is NOT FIXED, UNTRACED or IMPORT (section 4), so it decides nothing against his words."

**V10, V11.** No step needs an internal space except A1 (STOP-1). Lemma Z: hypotheses stated (ω_j ≥ 0, square-summable coefficients, a fixed square-integrable profile); bounded and analytic in the lower half-plane, continuous to the line; the uniqueness theorem for bounded analytic functions (F. and M. Riesz, Lusin–Privalov) applies; the corollary for a fixed region follows. In content it is Hegerfeldt's theorem on positive frequencies and strict localisation (see V48, G2).

**V12, Lemma B.** The mathematics is right (Paley–Wiener–Schwartz; zero set of a real-analytic function of measure zero). Correction, replace "this is the uncertainty principle of msg_1368 in exact form, a theorem of Fourier analysis, with no physics in it." by "this is a qualitative uncertainty principle of Fourier analysis (a non-zero function and its Fourier transform cannot both have bounded support), with no physics in it; whether it is what the author's msg_1368 names is his to say." Reason: the old wording gives the author's words a meaning (`PREMISE_RULE.md`, items 8 and 10). Also add "with A5" wherever Lemma B's conclusion about places is used (R2, the alarm). A top frequency bounds the wavenumber only through A5.

**V13, Lemma RL.** Riemann–Lebesgue is right for square-integrable coefficient functions (their product is integrable). For the finite census, replace "(Kronecker)" by "(Dirichlet's simultaneous approximation theorem; Bohr's almost periodicity)". Kronecker's theorem needs rationally independent frequencies; the return holds without that hypothesis. Add the hypothesis: "for a finite census of modes on which a displacement acts by one phase per mode (A3, UNTRACED), with finite Q".

**V14, R2 and the Q2 table (changes a result).**
- (a) O-i: positivity at every finite separation is carried. D0-K's kernel is the Green's function of a uniformly elliptic operator, positive, tending to zero only at infinite distance, between c₁/r and c₂/r under D0-K's hypotheses (f > 0 at every place, rods positive and bounded).
- "Falls as 1/r", in the msg_1377 paragraph "at every separation and for every arrangement, with no condition", is not carried for two waves whose shares overlap. Inside a shell-shaped share of B, the kernel's mean is 1/R at every place (ck2 (b)), so O-i(A|B) is the same wherever A's share lies inside. Under a top frequency every share has unbounded support (Lemma B), so the shares always overlap.
- Correction, table row O-i, replace "**Never exactly zero at a finite separation; falls as 1/r on flat rulers** (msg_19's "1/r")." by "**Never exactly zero at a finite separation, and zero only at infinite separation; the kernel is exactly 1/(4π\|y − y′\|) on flat rulers** (msg_19's "1/r"); between two waves the fall holds where the shares do not overlap (for spherical shares exactly as 1/a) and in the limit of infinite separation, not at every separation: inside a shell-shaped share O-i does not change with place."
- (b) COL-13 is "∀X, ∀x in the observable universe, ψ_X(x) ≠ 0" (HINT). It excludes a support that leaves out part of the observable universe, and it says nothing beyond the observable universe. Correction, R2 and the O-ii row: "which COL-13 (HINT) excludes" becomes "which COL-13 (HINT) excludes for supports that leave out part of the observable universe".

**V15, msg_1377 paragraph (changes a result).** Replace "For O-i it holds at every separation and for every arrangement, with no condition (positive, falling, never zero; 1/r on flat rulers)." by "For O-i it holds for every arrangement in the limit and wherever the shares do not overlap (positive, never zero, zero only at infinite separation; the kernel 1/r on flat rulers); where the shares overlap it need not fall."

**V16, the ALARM (C2).** The result is carried for O-i, and the alarm is rightly raised. The premise list needs four corrections (section 4): A5 (UNTRACED) for the top-frequency route; COL-13 removed as a carrier beyond the observable universe; the reading of "overlaps" in C2 as "a non-zero value of O-i, O-ii or O-iii" added (UNTRACED; T-30 and T-39 are PROSE ONLY); D0-K's hypotheses named. O-i's positivity does not need P13: B's amount at any place gives u_B > 0 everywhere.

**V17, R3.1 (changes its scope).** In one observer's units, with Δx = CΔt·n̂ and the modes' (k_j, ω_j) the same along the path, θ_j = −ν_jΔt is exact (cd3 (a), (b)). The extension "In an arrangement whose clock rate varies from place to place, the same holds mode by mode along the path ... with α_j the local angle between the mode and the path" gives each mode of fixed frequency a local wavevector and direction at each place of the path. A mode has that exactly only where the readings are uniform; as a description along a ray it is the eikonal reading, an approximation that the brief excludes. Correction: replace that sentence by "In a still arrangement whose clock rate varies along the path, a mode of fixed frequency in A's units has no local direction defined on file. **STOP:** the phase of each mode along the path there is not yet understood (no approximation is used)." Section 0 item 3 then holds where the readings along the path are uniform in one observer's units, and stops elsewhere.

**V18.** R3.2: |1 − A| ≤ ν̄Δt and ν̄ = (E − C·P_n)/Q are right (cd3 (f)). |A| changes only through the spread of ν. By Lemma Z with ν_j ≥ 0, A is zero on no interval. The spread of ν needs a mode off n̂ (for light ν = ω(1 − cos α)), so "the spread of directions" is the necessary ingredient.

**V19, R3.3, label.** "ν_j ≥ w₀²/(ω_j + C|k_j|) > 0" for modes with a positive rest frequency uses ω² = C²|k|² + w₀² with w₀ > 0. Only A5's non-strict form is on file (K-M3.4, NOT FIXED). Its route through SR-L15 (H² − K²P² = E₀², DERIVED in Lean for a body) needs energy proportional to frequency and momentum to wavenumber mode by mode, which the law page holds as IMPORT. Add after "(cd2 (d))": "(the strict form for a positive rest frequency: not on file; via SR-L15 read mode by mode: IMPORT)". The same label goes into Q1 (d) step 3 and Q6.

**V20, the phase the same for every observer, label.** cd3 (c) changes (ω, k) as a covector. That assumption is the statement that the phase at an event is one number for every observer. Correction: "The phase is the same number for every observer" becomes "Taking the phase at an event to be one number for every observer (UNTRACED; it is the change of (ω, k) as a covector), a boost along n̂ ..."; the scalings by D and 1/D then follow from SR-L1 to SR-L9 (DERIVED, Lean).

**V21, V22.** Items (i) to (v) are carried; (v) keeps msg_1162's "where that integral is zero". C-a's condition, set, edge and energy dependence follow from D8 and D9, and both msg_45 and msg_127 are kept.

**V23, R4.1.** MCS (32) at r = 0, η = 0 (allowed: A4 states 0 ≤ η < 1), Δt = T_H, with Q unchanged and E = E₀s gives E₀sT_H ≥ nħ. That is D8 with ε = ħ/T_H exactly at n = 1 and differs by (n − 1)ħ otherwise (ck2 (d)). The text says (32) is "only if"; keep that wording also in Q7 (V35).

**V24, R4.2 (changes what is missing).** E ≤ nħω_max is right. The bound needs a largest whole number for a quantum of light, not n = 1: κ ≤ ln(n_max·ω_max·T_H) (ck2 (e)). Correction, R4.2, section 0 item 5 and Q7 (1): "together with "a quantum of light holds the least whole action" (not on file)" becomes "together with a largest whole number n_max of the action of a quantum of light (not on file; n_max = 1 is one case), giving κ ≤ ln(n_max·ω_max·T_H)". Searched: library, archives and catalog for a whole action of a quantum of light; no hit (section 6).

**V25, V27.** C-b on O-iii: the threshold and τ = Q/E are right, and the share does not enter (cd1 (h)). C-b on O-ii: right. The unnormalised form n_A n_B ħ²ρ is set against ħ²; say so ("against ħ²: n_A n_B ρ_𝒫 ≥ 1").

**V26, C-b on O-iii at the least whole action, and its exclusion (changes a result).** The equality case of R1.1 requires proportional sequences. Those have the same mean frequency, and at Q_A = Q_B = ħ the same energy (ck2 (c)): that is the exact step. The step "never are (they lie on different shells)" holds only for proportionality kept over an interval of time. For shared content spread over more than one value of |k|, the frequency difference w₀²/(ω + C|k|) is not common, and then only on the shells' premises (V19, PH-P08 IMPORT, A5 UNTRACED). At one moment, the coefficients are spatial, and nothing on file excludes a detector particle whose spatial profile is proportional to the registered quantum's. Correction, Q6 (a), replace "**C-b on O-iii at the least whole action for both packets is excluded by (a)**: it admits only pairs whose waves are proportional, which a detector's particle and the quantum it registers never are, nor a detector's particle and a source particle of another make (exact step: R1.1's equality case)." by "**C-b on O-iii at the least whole action for both packets, required over an interval of time, is excluded by (a)**: it admits only pairs whose coefficients stay proportional (R1.1's equality case; then equal mean frequency and, at equal action, equal energy), which, over an interval of time, waves on different shells are not unless their shared content lies on one value of \|k\| (shells: A5 UNTRACED, the strict form for a positive rest frequency not on file, PH-P08 IMPORT). Read at one moment, it is not excluded by anything on file. This instance (n = 1) is a specific case, flagged to the author." Section 0 item 4's "both readings are excluded by observation (a)" becomes "the O-i reading is excluded by (a); the O-iii reading is excluded by (a) when required over an interval of time, on the shells' premises".

**V28, C-b on O-i.** The exact step for the instance is on the mean over A's wave, not at P. Replace "(exact step: u_B ≤ 1 − f_P < 1 wherever f_P > 0)" by "(exact step: D0-K holds with f > 0 at every place, its own hypothesis, so u_B ≤ 1 − f < 1 at every place and the mean over A's shares, which sum to one, is below one; ck2 (f))". The product E_A·(Q_A/E_A) is this derivation's reading (STOP-4), so the exclusion is of that reading; say so. n_A = 1 is a specific case (V48).

**V29, R4.3.** Right, with its hypothesis that both waves have the same frequency on each shared mode (needed for Σ|w_j|ω_j ≤ √(ω̄_Aω̄_B)); cd4 (a), (b) rechecked.

**V30, C-c (changes a result).** R4.3 gives only a lower bound, as stated. "Never a largest" for the set admitted holds for η > 0: with a continuous spectrum, every large enough displacement is admitted (Lemma RL); with a finite census, a strict admission recurs at displacements as large as one likes (V13). At η = 0 the set admitted is the zero set of A_AB, and nothing shown makes it unbounded. Correction: "**A least separation, never a largest: C-c gives no maximum distance.**" becomes "**A least separation; for η > 0 never a largest, so C-c gives no maximum distance; at η = 0 the set admitted is the zero set of A_AB, whose extent is not shown.**"

**V31, V32.** C-c for a wave and its own past and future is the MCS (GRN-20), and H3 is placed correctly. Q5 is carried, within V17's scope. The separations named (W; ν·T_AB; the rods' kernel; d₊) are the ones the mathematics uses. msg_434 and msg_1370 are kept side by side, and neither is assumed.

**V33, Q6 (a).** I read the primary publication, Abdo et al., Science 323, 1688–1693 (27 March 2009). It prints "E_h = 13.22 (+0.70, −1.54) GeV" in interval d; "Three photons in the fourth time bin had energies above 6 GeV."; "GROND determined the redshift of this source to be z = 4.35 ± 0.15 (15)"; and "t = 16.54 s", which the paper calls "a conservative upper limit on its Δt relative to ~MeV photons". All values agree. Corrections:
- Replace "from the most distant sources" (as applied to this source) by "from a source at z = 4.35 ± 0.15". GRB 080916C is a distant source, not the most distant observed.
- Add: "The LAT's energies are reconstructions through the instrument's response (a detector model inside the value), as the redshift is photometric: not wholly raw."
- Add to the four-dimensional exclusion's premises: "PH-P08 (IMPORT), A5 (UNTRACED), the strict form for a positive rest frequency (not on file)".

**V34, Q6 (c).** The sentences "Two solutions have been made, one using the 24 nebulae individually, the other combining them into 9 groups according to proximity in direction and in distance." and "The results establish a roughly linear relation between velocities and distances ..." were verified in a transcription. The table line with K could not be read from a primary copy here (page images only; two scans unreachable), so its digits stand as the derivation reports them, unverified by this check. Corrections:
- The printed line carries "±" between each solution and its probable error. Write "+465 ± 50" and "+513 ± 60" if the printed line has the signs, and name them probable errors.
- Add: "The velocities are the measured line shifts read as velocities ("measured velocities in km./sec."), a reading inside the value besides the distances'."

**V35, Q7 (changes a result).** See V41: on file, T_H is defined through the observable universe. Replace "The author ties it to "the big bang" (msg_317); if T_H is a time of the cosmology, the loop returns at the value, not at the form." by "On file T_H is read through the observable universe itself: W-0051 (17 October 2026, his acceptance, compiled in `ROOT_HINTS_v0.1.md` line 749) gives its radius as "cT_H", and the law page's L-LLGC2-21 (UNTRACED, IMPORT, HINT) gives T_H as "the time span of an observer's observable universe". With that reading ε = ħ/T_H holds the size of the observable region, so the loop is not broken at the value; it returns there." Replace "a received quantum of energy ε and the least whole action can first have a successor that does not overlap it" by "a received quantum of energy ε and the least whole action cannot have a successor that does not overlap it before T_H (MCS (32), "only if"); that it can at T_H is not shown (A8, UNTRACED)". With V24: n_max in place of "the least whole action".

**V36, Q8.** The bridge sentence "In the domain named above, our edge for every quantum is of the zero kind and the established form is what remains." has no carrier for its second half: no result of Q1 to Q7 contains a time since a beginning. Replace it by "In the domain named above, our edge for every quantum is of the zero kind (D6, D12); whether a time since a beginning then bounds what is registered is in no result here." In the bullet before it, "what is left to bound what is registered is whether the light has arrived" gets the same treatment: "nothing here derives an arrival condition". The rest keeps BRIDGE then EXTENSION at full strength.

**V37, STOP-1.** It stands, and the MCS page itself supports it: A3, "Its full M^{3,1} application is not derived by internal action quantization alone"; section 6.4 item 3, "Internal action quantization alone supplies neither." Correction: "On file, Q = n s* is derived on the spin space (Granularity G18 to G21, GRN-42 ...)" becomes "On file, Q = n s* holds on the spin space as the standing-wave AXIOM on C-DOMAIN (GRN-42: "AXIOM on C-DOMAIN (GRN-P07, UNTRACED)"); whole values J_q = m s_q are also on file on the electric space (II-gran (8)), also an internal space."

**V38 to V40, V43 to V45.** STOP-2 is T-10, "to define". STOP-3 is the window: correct, and MCS section 2 avoids the same divergent integral. STOP-4: the product is not on file. STOP-7 is STUB-AT-ONCE-5 (BOUNDARY D2). STOP-8 is confirmed: my searches found no primary publication for (b) either (section 6). STOP-9 is right for O-i's written form, but O-i's positivity and the n_A = 1 exclusion do not need P13.

**V41, STOP-5: DOES NOT AGREE.** The claim "T_H. Its definition is not on file" (section 0 item 4, section 6 C-a, STOP-5, the Searched line's "every hit opened") is not what the files hold.
- `PHYSICS_SPRINT_ONE_v0.1\root\ROOT_HINTS_v0.1.md` line 749 and `root\IDEA_HINTS_v0.1.md` line 749 hold W-0051 (17 October 2026), the author's acceptance of "the observable universe (radius cT_H)" with "ħ/T_H ≈ 10⁻³³ eV". These are the compiled words before 12 November that CW's README points to; they are not in the two archives, and are named here, not quoted as the archive's words.
- The same words stand in `wp24_black_holes\CHRIS_WORDS_ON_BLACK_HOLES_2026-11-16.md` line 10, in `SMALLEST_TRANSITION_ON_FILE.md` lines 7, 230 and 252 (law L-LLGC2-21: "The smallest transition energy is Planck's constant divided by T_H, the time span of an observer's observable universe.", labelled UNTRACED, IMPORT, HINT), and in DECISIONS RL-522 (6 November).
- The derivation's search hit none of these.
- On the brief's other question: the second paper's files (`wp39_second_paper`, outside Codex exchange logs) and the published repository hold no T_H, as the derivation says. The sentence the author answered in msg_317 is in the conclusion of `wp29_codex_review\CR5\CURRENT_PAPER.html`, titled "Photon Thought Experiment — Stationary Frames" (RL-1137: "the conclusion's second thought experiment"). That is paper 1 by the standing note, and it gives T_H = 13.8 billion years. msg_314 to msg_318 confirm this context.
- **Where ε = ħ/T_H comes from:** W-0051 (17 October, his acceptance, HINT), then RL-522 (6 November), then paper 1's conclusion (20 November), then his msg_317 and msg_318 in that context (HINT), then msg_1377 quoting the session. **It does not rest on paper 1**: it predates it, and paper 1 only used it and gave T_H a value, which is not to be used.

Replacement STOP-5: "**STOP-5 (C-a, Q7).** A definition of T_H that does not wait on the observable region. On file, T_H is read through the observable universe: W-0051 (17 October, his acceptance; `ROOT_HINTS_v0.1.md` line 749): the radius cT_H; L-LLGC2-21 (UNTRACED, IMPORT, HINT): "the time span of an observer's observable universe". Both make ε hold the size of the observable region, so neither breaks the loop at the value. Whether T_H is the same own reading for every observer (BOUNDARY D10) is not on file. Not in the second paper; paper 1 (the Photon Thought Experiment document) gives a value, not used. Not supplied."

**V42, STOP-6.** "and that a quantum of light holds the least whole action" becomes "and a largest whole number n_max for a quantum of light (V24)".

**V46, premise table: add rows.**
- P10 sources: W-0051 (17 October) and L-LLGC2-21 (UNTRACED, IMPORT, HINT).
- P23: the strict form ω² − C²|k|² = w₀² > 0 for a particle's modes. Not on file (A5's ≥ only); via SR-L15 read mode by mode: IMPORT. Used in Q1 (d) step 3, R3.3, Q6.
- P24: the phase at an event is one number for every observer ((ω, k) as a covector). UNTRACED. Used in Q3, beside item 3.1.
- P25: a mode's local direction along a path where the clock rate varies. Not on file: STOP (V17).
- P26: "overlaps" in C2 read as a non-zero O-i, O-ii or O-iii. UNTRACED. Used in the alarm.
- P27: the moment of comparison in Q1 (d) step 1. NOT FIXED (STOP-3).

**V47, law list.**
- Add item 12: P23 (IMPORT, not on file in its strict form), carrying Q1 (d) step 3 and the Q6 exclusions.
- In "Unreviewed laws and imports each result rests on", replace "Q6: the two sources." by "Q6: the two sources; the four-dimensional exclusion and the O-iii instance's exclusion over time: PH-P08 (IMPORT), P23 (IMPORT), A5 (UNTRACED)."
- Replace "C-b: A1, A2, P13." by "C-b: A1, A2; P13 for O-i's written form only."

**V48, the gate.**
- G1: the two new proofs carry questions of the brief, not a "Proves here" line. By the gate ("No claim, no proof") they go to the author by name.
- G2: Lemma Z's content is Hegerfeldt's theorem (positive frequencies forbid a strict localisation that persists), mathematics that can be called; N could be 1.
- G3: the least-whole-action instances of C-b that carry exclusions (V26, V28) use the number n = 1, which is a choice inside the class n ≥ 1, not a number the mathematics produces. They are SPECIFIC.
- Corrected G8 line: **N = 2 (or 1 with G2), S = 4 (Fermi LAT and GBM 2009; Hubble 1929; C-b on O-iii at n_A = n_B = 1; C-b on O-i at n_A = 1), W = 0, T = 0**. Each S is flagged to the author.
- G4 to G7, G9: AGREE (no region named; L not mentioned; nothing weakened; each result needed). G10: this brief carries the gate.

**V49.**
- `check_words.py`: 0 in our own sentences, 0 in Lean names, 2 in the author's quoted words (msg_127, msg_59); exit 0.
- `check_numbers.py`: APPROX 0, CHOICE 0, VALUE 0; allowed 4; quoted 100; exit 0.
- No forbidden word in the derivation's own sentences; I also read by hand every hit of the words that `COMMON_RULES.md` lists.
- Two notation points, outside the tally:
  - The letter A names both the observing particle and Document 6's reference observer. In O-i, "A's units" and W(A,x) are Document 6's A; say so.
  - "the share of the source's quanta crossing a detector" (Q3 (ii)) uses "share" for a fraction. Elsewhere "share" means s = e^(−W) or a wave's share; write "fraction".

## 4. The alarms, with their premises

**ALARM 1, Q1 (d), against msg_1379.** The author (msg_1379, 4 December 2026): "It shouldn't matter. In our analogy, the particle being observed is far off in the distance that we're observing from earth." Each step's premises:
- Step 1, the place of each wave at the moment of comparison: the moment taken as the registration (NOT FIXED: STOP-3; at the moment of sending both waves are at x); light's path to P (SA-5, IMPORT, reduced; SR-L8, SR-L9, DERIVED); B stays at x (the author's setup, HINT). Rests on a NOT FIXED premise.
- Step 2, O-i, energy and place at T: D0-K (DERIVED); A3.4 (axiom); D2 (DERIVED); the placing of B's amount and of the quantum's amount by their shares (P13, UNTRACED). Rests on an UNTRACED premise.
- Step 3, O-iii over space and time, the shells: A5 (UNTRACED); the strict form for a positive rest frequency (not on file; IMPORT via SR-L15 mode by mode); PH-P08 (IMPORT); R1.4 (mathematics on A3's time part, UNTRACED, and GEO-X-20); the window (STOP-3, NOT FIXED). In the class of V9 the two choices agree.
- So no step is carried by DERIVED premises and mathematics alone. The difference decides nothing against his words, and it is reported as his hint against P27, P13, A5, P23 and PH-P08.

**ALARM 2, C2 with the overlap's positivity, against msg_992.** The author (msg_992, 1 December 2026): "It was loosely defined as acting on every internal space and also m3,1 on particle in the causual boundary (past, present and future)." Premises of "a collapse domain with no edge":
- C2, "a collapse of one wave changes the odds of every wave it overlaps": HINT (principles C2); X-23 NOT FIXED, "a proof to write".
- "Overlaps" in C2 read as a non-zero O-i, O-ii or O-iii: UNTRACED (P26; DEFINITIONS_AUDIT T-30 and T-39: PROSE ONLY).
- For O-i: D0-K (DERIVED; hypotheses f > 0 at every place, rods uniformly elliptic); the kernel's positivity (mathematics: maximum principle, Green's function bounds); B's amount positive.
- For O-ii and O-iii: a top frequency (K-X.13, NOT FIXED, as a hypothesis) with A5 (UNTRACED), through Lemma B (mathematics). COL-13 (HINT) gives non-zero waves only inside the observable universe and does not carry the result beyond it.
- Every route rests on C2 (HINT, NOT FIXED) and the reading P26 (UNTRACED). The result decides nothing against msg_992, and it is reported as his hint against C2's reading.
- What the mathematics says plainly: the set of waves with a non-zero overlap and the set of quanta that register at P are different sets; only the second has an edge here, through ε. The Collapse object already holds both COL-3 (the domain, "in the causal boundary") and COL-13 ("It acts on everything", within the observable universe). They agree if the observable universe is the region inside the causal boundary.

**Not an alarm, the reverse direction (physics instruction 9).** In ALARM 1, the derivation did not weaken a result of the author's; it left out the class in which his words hold (V9). I list that here as a place where the derivation is stronger than its steps, against his words.

## 5. Where the derivation is stronger or weaker than its steps

Stronger than its steps:
- V5: ħ "cancels in every condition".
- V9: "It shouldn't matter" fails, without the class where it holds.
- V14 and V15: O-i "falls at every separation, with no condition"; COL-13 "excludes the bounded support".
- V17: R3.1 in an arrangement whose clock rate varies.
- V26: "never are" proportional at one moment.
- V28: the exact step taken at P only.
- V30: "never a largest" at η = 0.
- V33: "the most distant sources".
- V35: "can first have a successor".
- V36: "the established form is what remains".
- V41: "not on file".
- V12: the author's msg_1368 given a meaning.

Weaker than its steps:
- V24 and V42: what is missing is named more narrowly than needed (n = 1 instead of a largest n), so the missing piece looks harder to supply than it is.
- V35: Q7 leaves conditional ("if T_H is a time of the cosmology") what the files settle: with T_H as on file, the loop returns at the value.

No result is softened by a caveat that the mathematics does not carry.

## 6. Searched and Catalog lines

- Searched: T_H in the round-loop tree by Grep ("W-0051", "T_H", "radius cT_H", "ħ/T_H"): hits in `root\ROOT_HINTS_v0.1.md:749`, `root\IDEA_HINTS_v0.1.md:749`, `wp24_black_holes\CHRIS_WORDS_ON_BLACK_HOLES_2026-11-16.md:10`, `wp24_black_holes\SMALLEST_TRANSITION_ON_FILE.md:7,230,252`, `wp26_cosmology\OBSERVABLE_UNIVERSE_BY_TEMPERATURE_v0.2.md`, `DECISIONS.md` RL-522 (line 967), RL-1137, RL-1139, `wp29_codex_review\CR5\CURRENT_PAPER.html`, memory note gr-observable-universes line 24; both archives: msg_317, msg_318, msg_1377 only; `wp39_second_paper`: none outside `codex_engine\exchanges`; published `general-relativity`: none.
- Catalog: searched "T_H"; nearest: OBJ:COLLAPSE:hc7a8b184, OBJ:COLLAPSE:TM-8, CONST:COL:TM-8 (no T_H item). Catalog: searched "the observable universe radius cT_H corresponds to the smallest possible transition energy"; nearest: MSG:317, REP:L:unified/premise_audit_2026-12-01/GRANULARITY_DEFINITION#he8711fda, MEM:gr-observable-universes (the last holds W-0051's words, line 24).
- Searched: A1 for M3,1 coefficients: Granularity object lines 18, 39, GRN-42, K-S.4; MCS A1, A3 (line 106), section 6.4 item 3; standing-wave axiom lines 16, 59. Catalog: searched "packet action Q = n hbar for the coefficients of a wave in M3,1"; nearest: OBJ:GRANULARITY:GRN-42, OBJ:GRANULARITY:h5db1f622, ANCHOR:AN-1.
- Searched: a whole action for a quantum of light: library (Grep "photon … n = 1 | least whole | Q = ħ"): no hit. Catalog: searched "a quantum of light holds the least whole action n = 1"; nearest: MSG:325, MSG:127, MSG:151 (none states it).
- Searched: the strict dispersion for a positive rest frequency: library (Grep "rest frequency | ω² = C² | w_0"): only A5's non-strict K-M3.4; `FromConservation.lean` SR-L15 (H² − K²P² = E₀² for a body). Catalog: searched "a mode with a positive rest frequency omega squared equals C squared k squared plus rest frequency squared"; nearest: SETTLED:the-odds-of-the-collapse-follow, CONST:GRN:K-M3.4, AX:PRINCIPLES:h0774ea64 (CB-INSIDE, non-strict).
- Searched: the time window (STOP-3), the product (STOP-4). Catalog: searched "the time window over which the overlap in M3,1 is taken"; nearest: MSG:524, MSG:118, MSG:727 (no window). Catalog: searched "product of the overlap and Planck's constant"; nearest: MSG:1374, MSG:1376, MSG:1377 (no product defined).
- Searched: a top frequency: K-X.13 (NOT FIXED), GRN-U, QVET_1 SC-b3 (holder settled, statement "to define"). Catalog: searched "top frequency"; nearest: QVET1:SC-b3, OBJ:GRANULARITY:K-X.13, MSG:1048.
- Searched: observation (b): web, two searches on the physics only (a radiometer's or spacecraft's registrations of one source at several distances): no primary publication with digits found; candidate records named by the search results (the Mariner 6 and 7 cavity radiometer, 1970 compilation) were not read. Catalog: searched "rate of registered quanta from one source falls with distance"; nearest: REP:L:unified/premise_audit_2026-12-01/AUDIT_C_particles_forces#hfc27a268, DER:doc6/BOUNDARY_DERIVATION:h840a04c1, AX:SECONDARY:DIST-1 (no observation with digits).
- Searched: Q6's primaries on the web, physics terms only: Science 323, 1688–1693 (2009) read in full text (values in V33); Hubble 1929, PNAS 15, 168–173: two sentences verified in a transcription; the table line could not be read (V34).
- Searched: the words of 7 November: `DECISIONS.md` holds "It's not a proof. It's anchored" once (RL-580), not the archives, as the derivation says. msg_1370 opens with "yes," and does not say what it answers, as P9 says.
