# CHECK-DERIVE-ONSET · the independent check of `derive\DERIVE-ONSET.md` (`gr-doc5-at-once` a6, O5)

**State: DONE.** Sunday 6 December 2026, read from 05:23 PST, scripts and Lean 05:30 to 05:45 PST, written 05:46 to 05:50 PST (by `date`). THEORY_COMMON read (sections 2a, 5, 6); GR_PROMPT.md read; PHYSICS_RULES items 7 to 14 and PROOF_GATE read whole. Template: T2 of `specs\THEORY_STEP_BRIEFS.md` with T1 of `..\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points), the standing additions of both files (no sub-agents: none spawned; searches only inside named project folders). Verdicts: **25 statements judged: 11 AGREE, 14 AGREE AFTER CORRECTION, 0 DOES NOT AGREE; 18 corrections.** Next: the deriver's one round of corrections (or the controlling session's), then the freeze (T3) of OS-1 to OS-6 as corrected, with C-3, C-4, C-5, C-6, C-7, C-8 of this check offered for it.

**What was run.**
- The deriver's Lean, copied unchanged to `LEAN\patterns_codex2\check_onset\DeriveOnset_copy.lean` (sha256 `bb433e2b…0372`, the same as `derive_onset\DeriveOnset.lean` and `scripts_onset\DeriveOnset.lean`), compiled with `lake env lean` run from `LEAN\patterns_codex2`: exit 0, no error, no warning; every one of the seven statements on `propext`, `Classical.choice`, `Quot.sound` (`copy_compile.log`).
- The check's Lean, `check_onset\CheckOnset.lean` (the deriver's file word for word, then section `CheckOnset`; sha256 `37bd4720…4c6f`): exit 0, no error, three notes on deprecated names; all 16 statements on the three standard axioms, no `sorry` (`check_compile.log`). Copies of both files and logs in `CHECK-DERIVE-ONSET_work\`.
- The check's script `CHECK-DERIVE-ONSET_work\check_onset.py` (written here; the deriver's script neither imported nor called): **55 of 55 True** (`check_onset_output.txt`). Unlike the deriver's script, it INTEGRATES the two histories α and β of N parts (4 to 7, three distance coordinates) under an at-once law with A4 and special relativity at a place, and reads every onset off the integrated motions; mpmath at 50 digits, exact fractions for light times, lags and leads.
- `quotes_check.py`: the five quotations of the author in section 0 found word for word in the archive (`quotes_check_output.txt`).
- No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`; no file changed but this report and the work folder (and the scratch folder `check_onset\`).

---

## 1. The premise table and the law list, audited before any recomputation

| Id | Verdict | Why |
|---|---|---|
| P1 A3.1 to A3.4 | stands | Labelled DEFINITION as the Lean labels do (DERIVE-T labels A3 HINT for its standing, used as DEFINITION: the same use). The at-once clause of A3.4 is never used as a premise: checked, every "at once" enters through P4 or "the at-once law taken as the law". No circle. |
| P2 D7 | stands | `hplace` in OS-1, OS-2. |
| P3 COL | **correct the label and the class** (corr. 13) | "occurrence OBSERVED in kind, no primary observation cited" is not an OBSERVED label: with no observation named it is the object Collapse (registry 2.1) for "such changes occur", with H4 (HYPOTHESIS) for "outcomes in every direction". Document 5's class (page_visible.txt line 627) adds "the change keeps the amount of energy and the momentum"; section 2's "The change" (line 53) omits it. DO-1 holds for every u, so nothing in DO-1 changes; but the outcomes that A3.1 and A3.4 admit are that subclass (a single part cannot take a velocity jump without light or another part), and general relativity's own front (F) is held for exactly such changes (section 6 below). |
| P4 at-once law | stands, with a finding | By DO-3 itself, every change whose outcome alters the integral of f · dr to some part's place alters ∂_T f there at T₀; DT-8 (iii) (DERIVE-T.md line 174) says Theorem A holds as stated only where the change leaves X unchanged. So at N clock rates the branch "Theorem A's hypotheses" of P4 is not on file at any such change, and DO-2 and DO-3 rest there on the branch "the at-once law taken as the law" (corr. 14). The derivation's NU-O1 names this; its rows do not. |
| P5 to P7 | stand | Carriers read at their lines (section 3 below). |
| P8 DOM | stands | Mathematics, a condition of the class. |
| P9 ANA | **correct** (corr. 1) | As worded ("analytic in the time on a connected set of moments that contains T₀") it is met only by ΔG_j ≡ 0 near T₀: α and β agree before T₀ (section 2), so ΔG_j is zero on an interval just before T₀, and analyticity at T₀ then forces zero on the whole set (CheckOnset `ana_through_change_forces_zero`, C-1; member `kink_not_analyticAt`, C-2: the difference a velocity jump gives is never analytic at T₀). The hypothesis belongs on the moments after T₀ (C-3). |
| P10 to P12 | stand | Labels as on file. |
| P13 to P15 | stand | T_C, CB-T, SYM as DERIVE-T labels them. |
| P16, P17 | stand, with a finding | 𝔇 with U is defined per pair (Lemma W's inputs: each part b's history up to T − τ_ab; page_visible.txt line 632) but Lemma W concludes only for τ, the least light time between l and the rest. DO-4 (c), DO-5 (ii) and (iv) use "waits at least D_ij"; for every law of 𝔇 that needs Lemma W run site by site, through every chain of parts, with the triangle inequality of the light times (corr. 6). |
| P18, P19 | stand | Comparison side; hints. Quotations exact. |
| **missing** | **add** (corr. 15) | (a) C4's own premises where DO-5 (i) uses it: A4 (IMPORT), special relativity at a place (IMPORT reduced), analytic 𝒰 (HYPOTHESIS) (page_visible.txt line 881); C4 concerns ONE member of 𝔇, the law that places each part at the analytic continuation of its motion. (b) The inequality of the first light, OS-5's `htri`, with the moments at which each light is sent: DEFINITION (D as the time of the first light from a that reaches b) with "light from i that reaches j goes on". (c) Order-keeping of light from j to O (t + D_jO(t) does not decrease): UNTRACED, needed only for laws that wait longer than D_ij (C-6, C-7). (d) Lemma W site by site (P16 above). |

**Silent imports looked for** (T1 point 1): one number for an amount carried between observers: none (E_A is in A's units and converted). Zero divergence as a proof: none. General relativity's description of a region taken as given: none. Straightest paths as a postulate: none; the light times D_ab are taken as given functions, and the order-keeping of light is the one premise about light found unstated (above). A delay in our own description: none. A place singled out: none; L is not named. An older document as a source: Document 5, DERIVE-T and DERIVE-C2-FDR are cited as checked carriers; paper 1 nowhere.

**Law list:** stands as written; add C4's imports to DO-5's row and the light premises (b), (c) to DO-4's.

---

## 2. Verdicts, one per numbered statement

### V-1 · DO-1 (i) to (vi), (viii): the onset of every quantity set by the state at the moment · **AGREE**
- (i), (ii): recomputed on integrated histories, three members (N = 4, 7, 4; |l| = 1, 2, 1): ΔG = 0 at T₀ exactly; the right rate equals J to 1 part in 10⁷ or better (lines 1A).
- (v): on the one history that happens, right rate minus left rate (the history before T₀ integrated backwards) equals J (lines 1B). The jump is exactly the derivative along u: OS-1 (ii) and OS-2 carry it for every normed space of arrangements and every quantity; compiled.
- (iii), (iv), (vi): OS-1 conjuncts 3, 4 and OS-3, compiled; members with J ≠ 0 and with a value jump compiled (section `Members`).
- (viii): both inequalities hold on the integrated window (lines 1F); OS-4 compiled; member with κ = 0 compiled.
- Its strength: stronger than R1 (every quantity, one history, the window bound), as section 14 says. No number of bodies, no form, no place.

### V-2 · DO-1 (vii): "no onset waits" (OS-6) · **AGREE AFTER CORRECTION** (corr. 1, 2)
- ANA is a premise: P9, labelled "mathematics, a HYPOTHESIS of OS-6". As worded it is degenerate (P9 above): the statement "either ΔG_j = 0 on U, or ΔG_j ≠ 0 at moments as close after T₀ as one likes" then never reaches its second alternative.
- Corrected, with the hypothesis on the moments after T₀: C-3 `onset_now_or_never_after` (U preconnected, U ⊇ (T₀, T₀ + τ), T₀ need not be in U) and C-3′ (the "now or never" form), compiled; member with φ ≠ 0 compiled. On the interval from T₀ to the next change in either history, both histories solve the at-once law; where its right side and G_j are analytic, ΔG_j is analytic there (C4's argument, page_visible.txt line 788). Then: the change alters the quantity at moments as close after T₀ as one likes, or not at all before the next change.
- **What holds without ANA:** DO-1 (i) to (vi) and (viii); the onset at T₀ wherever J_j ≠ 0 (OS-1 (iii)), or wherever a higher one-sided derivative of ΔG_j at T₀ is not zero (line 6A checks the case of a jump of the acceleration: the second derivative of G_j jumps by DG_j(x)(w)). Nothing more: C-4 `window_then_change` is a general counterexample (every G constant on a ball about x₀ and not along the ray; J = 0; ΔG_j zero on (T₀, T₀ + r/‖u‖), not zero later), compiled; smooth members exist (Mathlib's `ContDiffBump`); TOY CALCULATION 3B (not load bearing): an at-once law with a smooth pair function of bounded reach gives a window of zeros at j, then a change. The change still acted at once on the parts in reach (R1); the onset at j waits on the places, not on a delay of the law. NU-O2's "whether a difference can be zero on a window and not after it is not settled here" is settled by C-4: it can (corr. 2).

### V-3 · DO-2: what acts at site j · **AGREE AFTER CORRECTION** (corr. 3, 4)
- **R1's form, against its carrier.** `coupling_eq_mixed_deriv`, `LEAN\gemini\Proofs\General\AtOnce.lean` line 680, conjunct 1 (lines 686 to 687): the right derivative of 𝒰′(x^β)z − 𝒰′(x^α)z is D²𝒰(x(T₀))(u, z); with z = Pi.single a e and what acts −∇_a𝒰, J = −Σ_{b∈l} e · 𝒰_ab u_b. Document 5's text: `GR\doc5\page_visible.txt` line 1110. The check `coupling_rate_is_instance` compiles and is that conjunct word for word, in a wider class (normed, not inner-product, spaces). Recomputed on integrated histories (1A): matches.
- **The holder** (`instrument_registers_at_once`, `AtOnceCycles.lean` line 449, conjunct 2, lines 461 to 463): +Σ_{a∈I} Σ_{b∈l} e · 𝒰_ab u_b. Recomputed (1C): matches.
- **The free instrument: the sign.** Section 6 (line 131) writes G = −∂_a𝒰 e/ε_a + ∂_c𝒰 e/ε_c, whose derivative along u is −Σ_{b∈l} e · (𝒰_ab/ε_a − 𝒰_cb/ε_c) u_b. DO-2's table (line 41), section 6 and DO-5 (v) (line 183) print it without the minus sign. Computation (1D, three members): read rates −0.01174060215, −0.003221504959, +0.004493429403; DO-2's printed J +0.01174060208, +0.00322150496, −0.004493429402 (10 digits shown). GL-7's third conjunct is an inequality and is not touched.
- **R2's third derivative.** DO-5 (v) says the third derivative of the relative places "takes the jump of Σ_{b∈l} e · (𝒰_ab/ε_a − 𝒰_cb/ε_c) u_b". With R2's own map (page_visible.txt line 1118: accelerations (C²/ε)(δ − (δ·v)v/C²)) the jump of e · d³(x_a − x_c)/dT³ at T₀ is e · M w, w = −Σ_{b∈l} (𝒰_ab/ε_a − 𝒰_cb/ε_c) u_b, M w = C²(w − (w·v)v/C²), v the common velocity. Computation (1E): jumps −0.1142636223, −0.03766213326, +0.06941398145 against e · M w −0.1142636179, −0.03766213542, +0.06941398143; the derivation's form gives +0.0117…, +0.00322…, −0.00449… (10 digits shown; agreement to the finite-difference step).
- At N clock rates and without V0: AGREE as written (the value waits on a3; the moment does not, under the at-once law).

### V-4 · DO-3: the clock rate at site j · **AGREE AFTER CORRECTION** (corr. 14)
- **The form, against its carriers.** `clockStep_from_conservation` (ii), `LEAN\gemini\Proofs\General\Clock.lean` line 330, conclusion line 338: ∫_a^b w(x′)/C² ds = ln(f(T, x b)/f(T, x a)); `fdr_integral_eq_log_ratio` line 293; `clock_eq_exp_neg_fdr_integral_path`, `AnyClock.lean` line 138; Corollary A3, page_visible.txt lines 654 to 658. With x a = P_R and x b = P_j this is DO-3's ln(f_j/f_R) = (1/C²)∫_{P_R}^{P_j} W · dy, W the holding work per unit rest amount; ln f_j = −(1/C²)∫_{P_j}^∞ W · dy with f → 1 at infinite distance, so J_{f,j} = −(f_j/C²) D_x[∫_{P_j}^∞ W · dy](u). Signs and factors agree.
- **Recomputed on integrated histories** (2A to 2F, three members): the path integral along a curved path equals the ends to 10⁻³⁰; the rate of Δ ln(f_j/f_R) equals (1/C²)∫ D_xW(u) · dy computed by quadrature of the derivative of the integrand (not by differentiating the integral); the rate of Δf_j equals the A's-units form with the integral out to infinite distance; the light-in-flight reading's rate −(E_A/f_j²) J_{f,j}; W = C²∇ ln f, so a common factor of f near P_j alters no W.
- **The correction:** DO-3's sentence "at every change the rate of ln(f_j/f_R) jumps by J_{f,jR}" carries Corollary A3's form, which at N clock rates rests on Theorem A; by DO-3 itself the change alters ∂_T f at the parts' places, which is NU-5's case (P4 above). The statement keeps the condition NU-O1 already names.
- In words, "the rate at which u alters the integral of f · dr between the two places, over C²", oriented from P_R to P_j, with f · dr the holding work as in `clock_eq_exp_neg_fdr_integral_path`: AGREE.

### V-5 · DO-4 (a), (b): the onset in T_C and on each observer's clock · **AGREE**
- (a) is conditioned as it must be (J_j ≠ 0, or ANA as corrected). Under every law of 𝔇 with U, s_j ≥ T₀ + τ is Lemma W as written.
- (b): every observer at j reads the onset at its own reading of the one event at T₀; the rate per unit of its own time jumps by J_j/ρ_O where ρ_O is continuous (f at its place continuous where the places do not jump, DO-3; γ and q continuous): checked.

### V-6 · DO-4 (c): what is registered with the light · **AGREE AFTER CORRECTION** (corr. 6)
- It is a statement about what is REGISTERED through light: the change and every onset are at once; what O registers through light comes with the light. Both directions under the at-once law: s = T₀ and both lights sent at T₀, so O registers the onset at j first exactly when D_jO(T₀) < D_iO(T₀), an identity (4A; OS-5 conjunct 1).
- **The class of "every delayed law".** The derivation's class is right: "every law whose onset at j waits at least D_ij" (DO-4 (c), line 166). The wider wording "under every delayed law, never" needs two steps not written: (1) every law of 𝔇 with U is in that class only by Lemma W run site by site with the triangle inequality of light times (Lemma W as written gives τ, the least light time between l and the rest; with D_ij > τ and an onset in [T₀ + τ, T₀ + D_ij) an observer can register the onset first); (2) with light times that depend on the moment of sending (the arrangement changes at T₀ itself), the inequality used is D_iO(T₀) ≤ D_ij(T₀) + D_jO(T₀ + D_ij(T₀)), and for a law that waits LONGER than D_ij also the order-keeping of light from j to O. C-6 `registration_order_moving` carries both (and shows (F)'s exact front needs no order-keeping); C-7 `order_needs_light_order` is the general counterexample without order-keeping (4C); with it, never (4B).
- Every observer O is itself at a site: under the at-once law its own instruments register an onset at T₀, before any light (DO-4 (a)); the statement is about the registrations through light alone, as the derivation says at line 168.

### V-7 · DO-5 (i): C4's role · **AGREE** (premises added under corr. 15)
- Without changes the earlier state does not fix, ONE member of 𝔇, the law that continues each motion, gives every history the at-once law gives, for analytic 𝒰 (page_visible.txt line 786); so no observation of any kind, onset or other, can separate the at-once law from that member. A change of the Collapse's kind is what Lemma W makes that member unable to follow. The derivation's wording ("the law that continues each motion") names the member correctly.

### V-8 · DO-5 (ii): the size at j and the exact lower bound · **AGREE AFTER CORRECTION** (corr. 7)
- The rate jump J_j at T₀ on one history (OS-2) is the reading that needs no history that did not happen: AGREE.
- "The at-once law and every delayed law with U give values of G_j that differ by exactly ΔG_j" over (T₀, T₀ + D_ij): exact where the delayed law gives the at-once law's α on that window (C4's member, for analytic 𝒰), and on the window (T₀, T₀ + D_ij) only with Lemma W site by site (V-6). For another member of 𝔇 the two laws' α differ too, and the instrument compares with the continuation of the registered history before T₀.
- The bound: "at least D_ij‖J_j‖/2 wherever κ D_ij ≤ ‖J_j‖" follows from OS-4 (1F). It says less than OS-4 gives: where κD_ij ≤ ‖J_j‖, D_ij‖J_j‖ − κD_ij²/2 at the window's end; where κD_ij > ‖J_j‖, ‖J_j‖²/(2κ) at T₀ + ‖J_j‖/κ (C-5 `onset_window_sup_bound`, compiled; 1F, three members). The derivation says nothing for the second case.

### V-9 · DO-5 (iii): the timing at j on one clock · **AGREE AFTER CORRECTION** (corr. 8)
- The sign decides between "at once" and (F), in this direction: Λ_ij > 0 excludes (F) and every law that waits at least the light time; Λ_ij = 0 is (F)'s front (5B, 5C). Its premise: CB-T's strict form for the pair in that direction (HYPOTHESIS, UNTRACED). Without it one lead can be zero under at once (5D: offsets with D_ij(T_C) = 0).
- A positive lead alone does not single out the at-once law: every law that waits a part λ of the light time gives a positive lead (1 − λ)D_ij(T_C) (5B). "Equal to the one-way light time read in T_C" cannot be read without T_C's offsets. What decides with no offset and no CB-T: the two leads of a swapped pair add to the two-way light time L_ij + L_ji exactly when λ = 0 (C-8 `swapped_leads_two_way`, compiled; TC-4 (e) is its case λ = 0, `DeriveT.lean` lines 273 to 275), and the two-way light time is read on one clock by light sent from i to j and back.

### V-10 · DO-5 (iv): the triangle test follows · **AGREE**
- Against TC-4 (`onset_lags_decide`, `docs\objects-framework\derive\scripts_T\DeriveT.lean` line 263): conjunct 3 gives m_ij = (c_j − k_j) − (c_i − k_i) when each onset is at its change's moment of T + k; conjunct 1 gives every cycle sum zero; conjunct 2 offset-free; conjunct 4 with D_ij + D_ji > 0 excludes the form for every law that waits at least D; under (F) every swapped lag sum is D_ij + D_ji (5E, 5F, exact fractions). `swapped_pairs_not_enough` (line 319) and `swapped_pairs_enough_at_most_two_sites` (line 431) as cited. The readings of each run at T₀ before its own change alters a clock reading: checked. It needs, per run, J ≠ 0 at the instrument or ANA as corrected.

### V-11 · DO-5 (v), (vi): what each instrument reads; what a chosen instrument needs · **AGREE AFTER CORRECTION** (corr. 4, 18)
- (v): the free instrument's reading as in V-3; and one reading the list lacks (performability, section 6 below): tying a jump at j to the change at i before the light from i is registered.
- (vi): AGREE.

### V-12 · Section 12, point 1: the premises as general relativity holds them · **AGREE AFTER CORRECTION** (corr. 10, 11)
- (F): no straw figure; two additions make it general relativity's whole premise: in general relativity a source changes only as its energy and momentum are kept at each place, so the front is held for changes that keep them (COL's clause, corr. 13); and "what the other parts were a light-time earlier" means their places, velocities and every derivative then, with any extrapolation (𝔇's definition, page_visible.txt line 632; objection O2 relies on it).
- (F′): Einstein's printed (8), (8a) as quoted. General relativity holds that this energy has no density at a point (t^λ_σ is not a tensor; it is assigned to regions or averaged over several wavelengths); say so, or the reader meets a weaker premise than the one general relativity holds.
- (RS): AGREE, as DERIVE-T section 14 and the SPEC state it.

### V-13 · Section 12, point 2: the bridge · **AGREE**
Every registration through light is agreement, said so, and carries nothing.

### V-14 · Section 12, point 3: where each premise stops holding · **AGREE AFTER CORRECTION** (corr. 9, 12)
- (F): "at every change ... whose outcome alters a quantity at j (J_j ≠ 0; on ANA, any alteration at all): ... every law of 𝔇 with U leaves the amount of energy not the same ... (Theorem B)". Theorem B's carrier has a condition the sentence drops: the change must alter, by more than one common acceleration, what the present arrangement gives the parts of another body, along that body's own outcomes (GR_PROMPT §2; `delayed_law_breaks_energy`). J_j ≠ 0 for one quantity at j (a clock rate, or one part along one direction) does not give it. The sentence is stronger than its carrier.
- (F′): AGREE (not touched; NU-13).
- (RS): "the change and its onset are one pair of events for every observer" is true in general relativity too; what gives "at once" one meaning for every observer is DT-3 and DT-4 (on ISO, CONN, EXIST-T: the pairing puts the pair at one moment of T_C, unique up to relabelling) with DO-4 (a). Cite them with their hypotheses.

### V-15 · Section 12, point 4: what the observations decide · **AGREE AFTER CORRECTION** (corr. 8)
As V-9: "Λ_ij > 0, equal to the one-way light time on j's clock: the at-once law" becomes: Λ_ij > 0 (on CB-T's strict form) excludes (F) and every law that waits at least the light time; the at-once law is identified by the swapped leads adding to the two-way light time. The rest of point 4 (the third observer, the two onsets at one site, the family by DT-10 (f), agreement never a result): AGREE.

### V-16 · OS-1 `onset_at_change` · **AGREE** (GENERAL) · card text corr. 16
Compiles; axioms standard; member with fderiv G u ≠ 0 compiled. Its step `deriv_zero_of_vanish` is not "the vector form of" AtOnce.lean's `rightDeriv_eq_zero_of_vanish`: that lemma (AtOnce.lean line 355) is already stated for every real normed space F, with the same hypotheses; the library version calls it (G2). `ne_zero_after` generalizes `ne_zero_after_of_deriv` (AtOnceCycles.lean line 401, real values only): new.

### V-17 · OS-2 `rate_jump_at_change` · **AGREE** (GENERAL)
Compiles; member with a velocity jump on one history (`max T 0`) compiled.

### V-18 · OS-3 `onset_value_jump` · **AGREE** (GENERAL)
Compiles; member with a value jump compiled. Under G7, by the derivation's own reading of DO-3's integral form (a substitution of Mathlib, no card), OS-3 is a substitution of Mathlib's `ContinuousAt.tendsto.comp`: for the freeze to decide, consistently (section 7).

### V-19 · OS-4 `onset_window_bound` · **AGREE** (GENERAL)
Compiles; member compiled; C-5 is its corollary for the second case (V-8).

### V-20 · OS-5 `registration_order` · **AGREE AFTER CORRECTION** (corr. 6)
As mathematics it is right for one light time per pair. Its reading in DO-4 (c) needs the light times at their moments of sending (C-6), and for laws that wait longer than D_ij the order-keeping of light (C-7 shows it is needed). Offered for the freeze: C-6 with C-7 as its companion counterexample.

### V-21 · OS-6 `onset_now_or_never` · **AGREE AFTER CORRECTION** (corr. 1)
The theorem holds (the identity theorem). As applied, its hypothesis `T₀ ∈ U` with the difference of section 2 is met only by the zero difference (C-1, C-2). Offered for the freeze in its place: C-3 and C-3′ (`Ioo T₀ (T₀ + τ) ⊆ U`, T₀ not required in U).

### V-22 · Section 10, instances · **AGREE**
Line by line: R1 meets OS-1's hypotheses (`coupling_rate_is_instance` compiles); GL-7's conjuncts are OS-1 (ii), (iii) with the three G named; 3.6 (vi) is DO-3 with OS-1 (i), (ii); FDR-1 is OS-3 with G = C² ln f(·, P), continuous at the two arrangements; DT-10 (e) is DO-4 (c) at O = j with TC-4 (e) the carrier; COLLAPSE-DEF Appendix C is TC-4 (c), (d). The author's msg_434 ("10 seconds after the source changed") is an instance under either reading, D_jO or D_jO − D_iO; a HINT, nothing rests on it. No physics is proved inside any case.

### V-23 · Section 11, the worked examples · **AGREE**
WE-ONSET-1 to 3 are SPECIFIC, proposed for the author's yes by name, none computed, none a carrier, no instrument number given. Each will need an outcome u that keeps energy and momentum (corr. 13).

### V-24 · Section 14, shown and not yet shown · **AGREE AFTER CORRECTION** (corr. 2, 14, 15)
"Shown" stands with the corrections above. NU-O2's last sentence is settled by C-4 (corr. 2). NU-O1 is the general case at N clock rates, not an edge (P4 above). Add the order-keeping of light from j to O as not yet shown (UNTRACED; NU-O6's neighbour). "Weaker or narrower than a source: none" stands, apart from V-8's bound, which says less than OS-4 gives.

### V-25 · Section 15, for the author · **AGREE AFTER CORRECTION** (corr. 1, 19)
Item 1's "the change alters the quantity from that moment or never" holds on ANA as corrected, and "never" means "not before the next change in either history". Items 2 to 5: AGREE; no alarm against the author's words (msg_434, msg_609, msg_610, msg_436 read whole; quotations exact).

---

## 3. The brief's seven tests, answered

1. **DO-1 to DO-4 recomputed, N parts, every quantity named.** Yes, on integrated histories (what acts, the holder, the free instrument, the clock-rate ratio, the clock rate in A's units, light in flight, the rulers' factor by the same form). The rate jump is exactly the derivative along u (OS-1 (ii), OS-2; 1A, 1B, 2B, 2D). R1's form: AtOnce.lean line 680 (conjunct 1, lines 686 to 687); page_visible.txt line 1110. The clock-rate form: Clock.lean line 330 (conclusion line 338), line 293; AnyClock.lean line 138; page_visible.txt lines 654 to 658. One sign slip (the free instrument) and one missing factor (R2's map) found.
2. **"From T₀ or never".** Analyticity is a premise, P9, "mathematics, a HYPOTHESIS of OS-6"; as worded it is degenerate; corrected in C-3. Without it: the onset at T₀ wherever J_j or a higher one-sided derivative is not zero, and nothing more (C-4).
3. **"Sees the onset first exactly when D_jO < D_iO; under every delayed law, never."** Both directions hold under the at-once law. "Every delayed law" is the class "waits at least D_ij": every law of 𝔇 with U is in it by Lemma W site by site; with light times read at their moments, and for laws waiting longer than light, with order-keeping light. A statement about what is REGISTERED through light: yes.
4. **DO-5.** C4's role: right, for its one member of 𝔇, on A4, special relativity at a place and analytic 𝒰. The lower bound: right; it says less than OS-4 gives (C-5). The triangle test follows, checked against TC-4.
5. **Physics item 8.** (F), (F′), (RS) are general relativity's, no straw figure; two additions make (F) and (F′) whole. The sign of the one-clock lead decides between at once and (F) in the direction positive: not (F); zero: (F); on CB-T's strict form. The swapped leads decide with no hypothesis on CB-T and against laws that wait part of the light time. Performable in kind; the instruments in section 6. Agreement is never a result in the derivation: checked.
6. **The proof gate.** Every statement for N parts in bodies of any form (a space of functions included), any clock rates, no place, no number but those the mathematics makes; the three worked examples SPECIFIC, not carriers, not computed. G8 as reported (N = 6), with section 7's note on OS-3.
7. **Both directions, and both drifts.** Section 5.

---

## 4. The objections, each with the place that answers it

The derivation's list (section 16), judged:

| # | Answer judged |
|---|---|
| O1 (faster than light, cause and effect) | stands: DO-4 (b), (c); RS is the premise under test; with corr. 12 for "one meaning for every observer". |
| O2 (velocity terms make it look at once) | stands: DO-5 (i), C4 for its one member; Theorem B has no hypothesis on the velocities. |
| O3 (GW170817) | stands: DO-4 (c); that observation registered both with the light; it does not clock an onset at a separated site against the light from the same change. |
| O4 (no counterfactual history) | stands: OS-2. |
| O5 (an estimate) | stands: OS-1, OS-2 exact; OS-4 an inequality; checked. |
| O6 (two bodies, round) | stands. |
| O7 (needs infinity or rest) | stands: DO-3's ratio between any two places; DT-7. |
| O8 (a delayed law can jump at T₀) | stands after corr. 5: under 𝔇 with U, what the delayed law sets at j is the same in α and β on the window (Lemma W); not "ΔG_j = 0", which is the at-once map's difference. |
| O9 (own clock defines its time) | stands. |
| O10 (the onset is light) | stands. |
| O11 (J = 0 means the onset waits) | stands only on ANA as corrected (C-3). Without ANA the objection's conclusion CAN hold (C-4): the onset at j can wait on the places of the other bodies; the change still acted at once on every part in reach (R1). Write it so (corr. 2). |
| O12 (synchronization) | stands; add C-8 for the leads. |
| O13 (agreement confirms) | stands. |
| O14 (too small) | stands. |

Objections the check adds, each with the place that answers it:

| # | Objection | Answer |
|---|---|---|
| O15 | "An instrument at j registers jumps from every change everywhere, each at its own moment; before the light from i is registered, nothing ties a jump at j to the change at i." | DO-2, DO-3: the jump is J_j = DG_j(x(T₀))(u), its size and direction fixed by u; for repeated changes at i, the shift on j's one clock that matches the series of jumps to the series of light registrations from i is the lead, read after the light, with no synchronization (corr. 18). |
| O16 | "A change that alters one part's velocity breaks momentum conservation, so u is not admissible." | Document 5's class (page_visible.txt line 627): the change keeps the energy and the momentum; DO-1 holds for every u, so for every admissible u (corr. 13). |
| O17 | "ANA is never true of the actual difference, so 'no onset waits' is empty." | C-1, C-2 show the worded form is empty; C-3 is the corrected form, met on the interval after T₀ (corr. 1). |
| O18 | "Lemma W gives only the least light time, so an observer can see a delayed onset first." | Lemma W site by site with the triangle inequality of light times (corr. 6); C-6. |
| O19 | "The one-way light time is a convention, so the lead's value tests nothing." | The lead's sign needs one clock (on CB-T's strict form); the swapped leads' sum is the two-way light time, free of every offset (C-8, TC-4 (e)) (corr. 8). |
| O20 | "(F′) is stated as a local energy, which general relativity does not hold." | corr. 11: state its non-local form. |
| O21 | "Under (F) a change of the Collapse's kind cannot even be described, so (F) is a straw figure here." | General relativity holds the front for every change that keeps energy and momentum at each place; the changes of COL keep them (corr. 10, 13). |

---

## 5. Both directions, and both drifts (T1 points 7 and 8)

**Each tested equivalence, both directions, by member:** OS-5 conjunct 1 (both directions, 4A); DO-1 (iii)/(iv) (J ≠ 0 ⟹ nonzero just after; zero window ⟹ J = 0; both compiled; members both ways); C-8's "two-way exactly when λ = 0" (both directions, compiled); TC-4 (a) (both directions, on file). Each claimed equivalence tried against random members: none broke.

**Drift toward general relativity (a result written weaker than the mathematics):** none found in the derivation. The check's own corrections narrow four sentences, each said in so many words (item 9): corr. 6 (the "never" of DO-4 (c) for laws waiting longer than light needs order-keeping light; carrier: C-7), corr. 7 ("differ by exactly ΔG_j" where the two laws give one α; carrier: Lemma W's and C4's statements), corr. 8 (a positive lead alone does not single out the at-once law; carrier: 5B, C-8), corr. 9 (Theorem B's condition restored; carrier: GR_PROMPT §2). None assumes a premise of general relativity; each is what the carrier states or what a counterexample forces. Two corrections strengthen: corr. 7's bound (C-5) and corr. 8's offset-free decider (C-8).

**Drift away from general relativity (a result put in by hand):** found at corr. 1 (ANA worded so that its claim was empty), corr. 9 (Theorem B's condition dropped), corr. 12 ("one pair of events" used where DT-3, DT-4 carry the point). Each conclusion of the author's that the derivation calls shown (msg_434, msg_609, msg_610) enters at DO-4 (c) and DO-3 by derivation, not by hand.

---

## 6. Physics item 8, and the decider in practice

- **The premise, where it stops, the burden:** as the derivation states, with corr. 9 to 12. Under the at-once law, (F)'s front is where the light from the change is registered, not where the change acts; the burden is on (F) and on RS.
- **What decides, and in which direction:** the one-site lead positive (on CB-T's strict form): not (F) and no law that waits at least the light time; zero: (F)'s front; the swapped leads adding to the two-way light time: the at-once law and no law that waits part of the light time; the triangle test: one moment for every site; the third observer with D_jO < D_iO registering the onset first: not any law that waits at least the light time (with order-keeping light for those that wait longer).
- **Performable, in kind. The instruments:**
  - at i, a change the earlier state does not fix whose outcome keeps energy and momentum and alters the quantity at j (J_j ≠ 0), repeated;
  - at j, one of: a force sensor held on a platform, read continuously for the rate of the holder's force; two free parts, read for the third derivative of their separation (jump e · M w); a clock compared with a clock at another place through what acts;
  - at j, a detector of the light from the same change, read on the same clock;
  - for the swapped leads, the same pair of instruments with i and j exchanged, and light sent from i to j and back, read on one clock (the two-way light time);
  - for the triangle test, three or more such sites, each clock's rate known through the bridge.
- **What each must resolve:** the onset on j's clock to better than the lead; G_j to better than the window bound (V-8); the series matching of O15.
- **Whether a chosen instrument resolves a chosen change:** worked examples WE-ONSET-1 to 3, for the author's yes; none computed here. None of these observations is on file.
- **Agreement is never a result:** the derivation keeps every registration through light as agreement only (section 12, point 2).

---

## 7. For the controlling session (the freeze)

- Freeze OS-1 (its library form calling `rightDeriv_eq_zero_of_vanish`), OS-2, OS-4 with C-5 as a conjunct or companion, OS-5 replaced by C-6 with C-7 as its general counterexample, OS-6 replaced by C-3 and C-3′, C-4 as the general counterexample of NU-O2, C-8 as a companion of TC-4 (e). G8 then reports C-4 and C-7 as general counterexamples, listed to the author. C-1, C-2 are checks, not cards.
- OS-3 and (as corrected) C-3 are one-step substitutions of Mathlib (`ContinuousAt.tendsto.comp`; the identity theorem), as DO-3's integral form is of Mathlib's differentiation under the integral sign, which the derivation does not make a card (G7). Decide all three the same way.
- For a3 (Theorem A at N clock rates): DO-3 gives the jump of ∂_T f at each part's place at a change, −(f/C²) D_x[∫_{x_a}^∞ W · dy](z), the term that enters X(H) − X(H′) (DT-8 (iii)).
- The deriver's script line "one-site lead at once = D_ij (> 0 off the diagonal), zero when waiting" computes only the first half; the script carries nothing, so this is noted, not corrected.

## 8. What is not yet understood (exact statements; nothing offered to close them)

- Whether light from j to O keeps its order (t + D_jO(t) does not decrease) where the arrangement changes in time: needed for the "never" of DO-4 (c) for laws that wait longer than the light time; not derived (beside NU-O6, NU-8).
- At N clock rates, the form of what acts and of the clock rate at any change whose outcome alters ∂_T f at a part's place, which by DO-3 is every change whose outcome alters the integral of f · dr to that place: NU-O1, NU-5, a3.
- Whether every changing body has outcomes that keep energy and momentum and give J_j ≠ 0 at a chosen site: the edge of 𝒞 on file (confined spans) bears on it; not written for the onset.

---

## 9. The corrections

Each: id, place, old words, new words, why.

1. **ANA.** Section 3 P9 (line 74); section 5 (vii) (line 115); OS-6 card (line 254); DO-4 (a) (line 160); section 6, free instrument (line 131); O11 (line 308). Old: "ANA: ΔG_j is analytic in the time on a connected set of moments that contains T₀". New: "ANA: on the interval from T₀ to the next change in either history, ΔG_j is analytic on a connected set U of moments after T₀ that contains a window (T₀, T₀ + τ); then either ΔG_j = 0 at every moment of U, or ΔG_j ≠ 0 at moments as close after T₀ as one likes (C-3, C-3′ of CHECK-DERIVE-ONSET)". OS-6's input `T₀ ∈ U` becomes `Ioo T₀ (T₀ + τ) ⊆ U`. Why: α and β agree before T₀, so analyticity at T₀ forces ΔG_j ≡ 0 (C-1, C-2).
2. **NU-O2, last sentence** (line 270), and O11. Old: "For a law at once whose right side is not analytic, whether a difference can be zero on a window and not after it is not settled here." New: "Without ANA a difference can be zero on a window and not after it: C-4 (`window_then_change`), a general counterexample (every quantity constant near the arrangement of T₀ and not along the outcome); a law at once of bounded reach is a member. The change still acts at once on every part in reach (R1); the onset at j then waits on the places, not on a delay of the law." Why: C-4, compiled; toy 3B.
3. **The free instrument's sign.** Section 1 DO-2 (line 41); section 6 (line 131); section 9 (v) (line 183). Old: "Σ_{b∈l} e · (𝒰_ab/ε_a − 𝒰_cb/ε_c) u_b". New: "−Σ_{b∈l} e · (𝒰_ab/ε_a − 𝒰_cb/ε_c) u_b". Why: the derivative of G = −∂_a𝒰e/ε_a + ∂_c𝒰e/ε_c along u; lines 1D.
4. **R2's third derivative.** Section 6 (line 131) and section 9 (v) (line 183). Old: "whose third derivative takes the jump of Σ_{b∈l} e · (𝒰_ab/ε_a − 𝒰_cb/ε_c) u_b (R2)". New: "the third derivative of e · (x_a − x_c) jumps at T₀ by e · M w, w = −Σ_{b∈l} (𝒰_ab/ε_a − 𝒰_cb/ε_c) u_b, M w = C²(w − (w·v)v/C²), v the common velocity (R2's map, page 3.6 (ii))". Why: lines 1E.
5. **Section 5, the contrast** (line 120), and O8 (line 305). Old: "Under every law of 𝔇 with U, Lemma W gives ΔG_j = 0 on (T₀, T₀ + τ)". New: "Under every law of 𝔇 with U, Lemma W gives that what the law sets at j is the same in α and β on (T₀, T₀ + τ)". Why: ΔG_j is the difference of the at-once map; under 𝔇, l's parts move differently in β, so ΔG_j ≠ 0 there wherever J_j ≠ 0.
6. **DO-4 (c) and OS-5** (lines 43, 164 to 167, 252). Add after "With D_iO ≤ D_ij + D_jO": "each light time read at the moment its light is sent, D_iO(T₀) ≤ D_ij(T₀) + D_jO(T₀ + D_ij(T₀)) (DEFINITION: D the time of the first light that reaches); for a law that waits longer than D_ij, also: light from j to O keeps its order (t + D_jO(t) does not decrease; UNTRACED) (C-6, C-7). Every law of 𝔇 with U waits at least D_ij at j by Lemma W run site by site, through every chain of parts, with the triangle inequality of the light times." Why: C-7 is a member registered first without order-keeping; Lemma W as written gives only τ.
7. **DO-5 (ii)** (lines 44, 174). Old: "the at-once law and every delayed law with U give values of G_j that differ by exactly ΔG_j, and OS-4 bounds it from below: wherever κ D_ij ≤ ‖J_j‖, ‖ΔG_j(T₀ + D_ij)‖ ≥ D_ij ‖J_j‖/2". New: "under the at-once law G_j departs from α's by exactly ΔG_j; under every law that waits at least D_ij it is α's; the two predictions differ by exactly ΔG_j where the two laws give one α (C4's member, analytic 𝒰). OS-4 bounds it from below: where κD_ij ≤ ‖J_j‖, ‖ΔG_j(T₀ + D_ij)‖ ≥ D_ij‖J_j‖ − κD_ij²/2 ≥ D_ij‖J_j‖/2; where κD_ij > ‖J_j‖, ‖ΔG_j(T₀ + ‖J_j‖/κ)‖ ≥ ‖J_j‖²/(2κ) (C-5)." Why: V-8.
8. **The lead.** DO-5 (iii) (line 176) and section 12 point 4, first bullet (line 231). Old: "Λ_ij > 0, equal to the one-way light time on j's clock: the at-once law, and (F) does not apply". New: "Λ_ij > 0 (on CB-T's strict form for the pair): not (F), and no law that waits at least the light time; Λ_ij = 0: (F)'s front. A positive lead alone also holds for a law that waits part of the light time; the at-once law is the one for which the two leads of every swapped pair add to the two-way light time L_ij + L_ji, which one clock reads by light sent from i to j and back (C-8; TC-4 (e)); that test needs no offset and no CB-T." Why: 5B, 5D, C-8.
9. **Theorem B's condition.** Section 12 point 3, (F) (line 226). Old: "at every change of the Collapse's kind whose outcome alters a quantity at j (J_j ≠ 0; on ANA, any alteration at all): with H1, H2, H5 and COL, every law of 𝔇 with U leaves the amount of energy not the same". New: "at every change of the Collapse's kind that alters, by more than one common acceleration, what the present arrangement gives the parts of another body along that body's own outcomes: with H1, H2, H5 and COL, every law of 𝔇 with U leaves the amount of energy not the same". Why: the carrier's condition (GR_PROMPT §2; `delayed_law_breaks_energy` with `coupling_eq_mixed_deriv`); J_j ≠ 0 for one quantity does not give it.
10. **(F) whole.** Section 12 point 1, (F) (line 215). Add: "General relativity holds this front for every change of a source that keeps its energy and momentum at each place, and 'what the other parts were a light-time earlier' means their places, velocities and every derivative then, with any extrapolation (𝔇's definition, Document 5 3.2 (i))." Why: no straw figure; O2 and O21.
11. **(F′) whole.** Section 12 point 1, (F′) (line 216). Add: "General relativity gives that energy no density at a point: t^λ_σ is not a tensor, and the energy is assigned to regions or averaged over several wavelengths." Why: the premise as general relativity holds it.
12. **(RS), "no meaning shared".** Section 12 point 3, (RS) (line 228). Old: "'No meaning shared by every observer': the change and its onset are one pair of events for every observer (DO-4 (b))." New: "'No meaning shared by every observer': under the at-once law the change and its onset are at one moment of T_C (DO-4 (a)), which the pairing fixes up to relabelling on ISO and CONN (DT-3, DT-4, on EXIST-T); the pair is the same for every observer (DO-4 (b))." Why: that the pair is one pair of events holds in general relativity as well; DT-3, DT-4 carry the point.
13. **The change keeps energy and momentum; P3's label.** Section 2, "The change" (line 53): add "the change keeps the amount of energy and the momentum (Document 5's class, 3.2; A3.1, A3.4); DO-1 holds for every u, so for every such u". P3 (line 68): old "occurrence OBSERVED in kind, no primary observation cited"; new "the object Collapse (registry 2.1); 'outcomes in every direction' H4 (HYPOTHESIS); no observation cited". Why: section 1.
14. **N clock rates in DO-2 and DO-3.** Section 1 rows DO-2, DO-3 ("Rests on") and section 7, "The onset" (line 142): add "at N clock rates, where the change alters ∂_T f at the parts' places (by DO-3, every change whose outcome alters the integral of f · dr to a part's place), on the at-once law taken as the law; Theorem A there is NU-5 (a3); the value of J_f waits on it (NU-O1), the moment of the onset does not". Why: P4 above; DT-8 (iii).
15. **Premise table rows.** Section 3: add (a) C4 with A4 (IMPORT), special relativity at a place (IMPORT reduced), analytic 𝒰 (HYPOTHESIS), for DO-5 (i), with "C4 concerns one member of 𝔇"; (b) the inequality of the first light, light times read at their moments (DEFINITION), DO-4 (c), DO-5; (c) order-keeping light from j to O (UNTRACED), DO-4 (c) for laws that wait longer than the light time; (d) Lemma W site by site (DERIVED from 𝔇's definition with the triangle inequality of light times; to be written), DO-4 (c), DO-5 (ii), (iv). Section 14: add (c) to "not yet shown". Why: section 1.
16. **OS-1 card** (line 244). Old: "the second is the vector form of AtOnce.lean's `rightDeriv_eq_zero_of_vanish`". New: "the second is AtOnce.lean's `rightDeriv_eq_zero_of_vanish` (line 355), already stated for every real normed space; the library form calls it (G2)". Why: the same statement.
17. **Section 15 item 1** (line 284). Old: "no onset waits: the change alters the quantity from that moment or never". New: "no onset waits: the change alters the quantity from that moment, or not before the next change (on ANA, on the moments after the change; without it, a law of bounded reach can show a window first, C-4)". Why: corr. 1, 2.
18. **Tying the jump to the change.** DO-5 (iii) or (v) (lines 176, 180 to 186): add "The jump at j is tied to the change at i by its size and direction J_j = DG_j(x(T₀))(u), and, for repeated changes at i, by the shift on j's clock that matches the series of jumps at j to the series of registrations of the light from i: read after the light, on one clock, with no synchronization." Why: every change everywhere gives a jump at j at its own moment (O15).

---

## 10. For the author (told, not asked)

The derivation stands, and the check strengthens part of it. Under the at-once law, a change at one site starts altering what acts, the holders' forces, the clock-rate ratios and the rulers' factor at every other site at the change's own moment. The rate of each jumps by exactly its derivative along the outcome. The check recomputed this by integrating the motions of N parts, and the Lean compiles. Three things are corrected:
- the free instrument's sign and R2's factor;
- the analytic hypothesis, which was worded so that it only held when nothing changed; it is now placed after the change (proved);
- the order at a third observer and the "differ by exactly" over the window, which now name the premises about light they need.

New, from the check: two leads of a swapped pair that add to the two-way light time single out the at-once law against every law that waits part of the light time, with no clock synchronization. Without analyticity, a law of bounded reach can show a window before the onset. That is the at-once law's own motion, not a delay. No result reads against your words.
