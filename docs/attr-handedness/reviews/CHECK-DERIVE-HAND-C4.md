STATE (Sun 6 Dec 2026, 01:17 PST by `date`; work from 00:39): DONE, one pass. GR_PROMPT.md read; THEORY_COMMON read (sections 2a and 4 to 6). The mathematics of DERIVE-HAND-C4 is right wherever it was recomputed (43 own checks, exact and 80 digits, all pass; the deriver's 71 reproduce). Three of the four proposed Lean statements are PROVED as worded, on the three standard axioms only: `change_of_frame_every_direction`, `addVel_line`, `c4_hypotheses_jointly_met`. `change_of_frame_SL2C` is NOT proved (only its third conjunct is). One sentence DOES NOT AGREE (section 0 item 5: "no invertible map of one doublet does that"). P6's move from IMPORT is earned in one direction and not in the other (section 3.3). 19 corrections, none weakening a result. NEXT: the controller's freeze (T3), with corrections 10, 11 and 17 applied to section 8. Nothing changed outside `reviews\` and the scratch folder `LEAN\patterns_codex2\check_derive_hand_c4\`; no `lake build`; no commit; the deriver's folder untouched.

# CHECK-DERIVE-HAND-C4: the independent check of DERIVE-HAND-C4

Written by CHECK-DERIVE-HAND-C4 (Claude, Opus), 6 December 2026. Template T1 of `specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points), as T2 of `specs\THEORY_STEP_BRIEFS.md` asks, with that file's standing addition (the list of unfounded objections, section 13).

**Read.** `GR_PROMPT.md`, `PROOF_GATE.md`, `PREMISE_RULE.md` (whole); the derivation (whole), its script, output and Lean statement file (whole); `docs\attr-handedness\SPEC.md` (the rows 3.4, 3.8, C3, C4, the law list); `specs\THEORY_COMMON.md` sections 2a, 4 to 6; SR-1's report `SR1_FromConservation.md` (sections 1 to 3 and Appendix D); `SECONDARY_AXIOMS_v0.6.md` 1.1, 1.2, SA-2, SA-5; `Proofs\Frames\GlobalForms.lean` (GL-1, GL-5, GL-6), `AnyClock.lean` (O3 corollary), `General\CircumstancesCounterexamples.lean` (`boostNum`, `boostVel`, `boostVel_gam`), `General\Scale.lean` (`joined_rods_from_bridge`, header); the author's messages msg_609, msg_1002, msg_1005, msg_1007, msg_1196, msg_1198. About 0.3 MB in all. Nothing of the first paper.

**Files of this check** (`reviews\check_derive_hand_c4_scripts\`):
- `chk_exact.py`, output `chk_exact_output.txt`: 28 checks, exact rational arithmetic and sympy (sha256 10f3a0d7…991d81).
- `chk_mp.py`, output `chk_mp_output.txt`: 15 checks at 80 digits, tolerance 10⁻⁶⁰ (sha256 747131b4…a4ba).
- `C4Proofs.lean`, output `C4Proofs_lean_output.txt`: the proofs (sha256 b017631d…1998). Compiled as a scratch copy in `LEAN\patterns_codex2\check_derive_hand_c4\` with `lake -d LEAN\gemini env lean`; no error, no `sorry`.

---

## 0. Verdicts on the six statements of the brief

| # | Statement (the brief's wording) | Verdict | Corrections |
|---|---|---|---|
| 1 | The composition: B(u₂)B(u₁) = R(Q)B(w), γ(w) = γ₁γ₂(1 + κu₁·u₂), the turn in the plane with tan(θ/2) = τ₁τ₂ sin α/(1 + τ₁τ₂ cos α), the identity exactly when κ = 0 or the lines agree | **AGREE AFTER CORRECTION.** The derivation's Theorem 2 is right, every part, every κ ≥ 0, every n (exact in n = 1 to 7; sense "from u₁ toward u₂" confirmed; (2.1), (2.2), the ceiling and the "identity exactly when" PROVED in Lean for every κ ≥ 0 and every finite n). Corrected wording of the brief's last clause: "the identity exactly when κ = 0, or one of the two changes is zero, or the two lines agree" (the derivation already says so). The proposed Lean statement is weaker than Theorem 2: it omits (2.3), Q ∈ SO(n), the plane and the angle | 10, 19 |
| 2 | The changes are exactly the maps that keep t² − κ\|x\|² and the direction of time; for n = 3 they act as SL(2,ℂ); C3's brackets follow | **AGREE AFTER CORRECTION.** Corrected: "for κ > 0, the changes are exactly the LINEAR maps that keep t² − κ\|x\|² and the direction of time (linearity is SA-2's derivative at the event, a hypothesis); that no change lies outside them rests on A-1e and L-1e. For n = 3 and κ = 1/C², the changes with determinant one act as X ↦ AXA†, A ∈ SL(2,ℂ), each by exactly ±A. C3's brackets follow for κ > 0, given M1." Without linearity, or at κ = 0, the claim is false (section 3.1) | 1, 2, 12 |
| 3 | Nothing uses f, so the result holds at every f | **AGREE.** No step of 0 to 5 or 7 contains f, a conversion or a place; the transfer to every event is (L)'s "at every event … with the same constants" (core) | — |
| 4 | Handedness: P6 and det P = 1 move from IMPORT to FOLLOWS; h_O = −s·d̂_O; overtaking is an instance; every mirror swaps s = ±1, with no preference | **AGREE AFTER CORRECTION.** h_O = −s·d̂_O, overtaking, det P = 1 and "no preference": AGREE (recomputed). P6: earned for "every A ∈ SL(2,ℂ) is a change of observer"; NOT earned beyond the derivation's own writing for "every change of observer is an A" (section 3.3). One sentence DOES NOT AGREE: "no invertible map of one doublet does that" (an antilinear map does, section 3.6) | 3, 5, 6, 7, 8, 18 |
| 5 | Not yet shown: A-1/L-1's mathematics (only Step 4 rests on it); S-I's length form (D-1); the turn on A3-M (D-2); BRIDGE (HINT); nothing joins events (A1) | **AGREE AFTER CORRECTION.** Each item is right. Add: A-1's words are SR-1's, not the author's; what A-1e carries (one clock rate, one synchronization, one ruler for frames of one state of motion); every statement about EVERY change of frame rests on Step 4; linearity (SA-2); SR-1's 2.9 sideways readings (prose); M1; the angle has no Lean statement; C4-2 not proved | 4, 5, 16 |
| 6 | Rule 8: A2 over a region holds exactly only where no force acts; in A's units the changes keep special relativity's form only where fλ = 1 | **AGREE AFTER CORRECTION.** The first sentence is exact (FD, FR-5, FR-6, GL-5), but its named observation does not decide between this derivation and general relativity. The second is exact mathematics only as "with A's own C", for a conversion that keeps times and distances apart, and it is not where A2 stops holding (A2 is a statement in the laboratory's own readings, where (i) holds exactly); its named observation does not decide either | 13, 14, 15 |

---

## 1. Premise audit (point 1), before any recomputation

| Premise | The derivation's label | The check |
|---|---|---|
| SR1-LINE | FOLLOWS in SR-1; 2.9's sideways readings prose; SA-2 in place of S-H at one event | Right. The FD table's row on SR-1 says exactly this. |
| K0 (κ ≥ 0) | FOLLOWS, SR-L6 | Right. |
| K+ (κ > 0) | FOLLOWS, SR-L11 on A3-E, A3-P, A3-M (D-2), O-MERGE, O-MOTION | Right. The observations were made where f is near 1; that one κ serves at every f is (L)'s "the same constants" (core), not an observation. |
| REG-3.2 | the author's anchor | Right. |
| S-I (L-4), `hturn` | "(L), clause L-4 (core, msg_1007)" | Partly. L-4's mathematics on file is ONE reversal along the line (A(−v) = A(v), D(−v) = −D(v)). `hturn` (every Q ∈ O(n) gives a frame) is S-I read in every direction, SR-1's "registry 1.0 as read" (D-1), with E-R. Correction 9. |
| E-R | UNTRACED as physics | Right. |
| A-2 (L-3), `hcomp` | (L), L-3 | Right. |
| COMP | mathematics | Right. |
| A-1e, `hrest` | A-1's words in SR-1 (the anchor, msg_609); "UNTRACED as a split"; the writing UNTRACED | Right that it is UNTRACED, but more than a split: the words "unique up to its origin and the directions of its axes" are SR-1's writing. The author's words in msg_609 are only the line he answered "Sure, but include the proof…": "every uniformly moving frame is valid" (searched both archives for "unique up to", "directions of (its\|the) axes", "uniformly moving frame": only msg_609's line). The closest text with the author's approval is (L)'s core sentence "the same function of their relative velocity and of the relative directions of their axes" (msg_1007, "1. core"). `hrest` carries three contents for two frames of one state of motion: their clocks tick alike (a = 1), they share one synchronization (the change gives a distance step no time part), and their rulers read alike (Q an isometry, with E-R). Each is load bearing: a clock of another rate, another synchronization and another ruler each break F and each is excluded by `hrest` alone (check X7). Correction 5. |
| L-1e, `hvel` | L-1 with SR-L5; UNTRACED as a writing | Right. Note the direction: L-1 on file says each velocity below the ceiling HAS a frame; L-1e says each frame HAS such a velocity, with its clock forward. Along a line SR-L5 gives the ceiling from A > 0; in every direction it is written here. A map whose inverse sends the time axis outside the forward set (for example the exchange of t and one distance reading) is not excluded by `hrest` (whose hypothesis it does not meet), and is excluded by `hvel` alone (X7). |
| SA-2 | MATHEMATICS as a hypothesis, with one everyday observation | Right, and load bearing for "exactly the maps that keep F": without linearity the statement is false (section 3.1). |
| FD; A3.2; M-4; BRIDGE; EN; M1 | core; axiom; proved, review pending; HINT; FOLLOWS in SR-1 on A3-M; UNTRACED | Right (M-4's state matches GR_PROMPT's table). |

**What comes in silently** (point 1's list): one number carried between observers: no ((6d) converts each reading through the platform, A3.2); zero divergence as a proof: no; general relativity's description of a region: no; straightest paths: no; a delay in our own description: no; a place singled out: no ("no difference between inside and outside L", section 3); an older document as a source: only the gravity paper's statement 4, as HINT (BRIDGE), which THEORY_COMMON 2a allows. The anchor line of msg_609 also names "special relativity at a point"; the derivation never uses it as a premise (it derives it), so there is no circle.

**Uses of conservation:** labelled, and right: A3.1 and A3.4 only through K+ and EN (SR-1, A3-M), A3.2 and A3.3 only in Step 6.

**Law list:** right. Two laws sit inside the derivation's own writings and belong on the author's law list with them: "frames of one state of motion at an event share clock rate, synchronization and rulers" (inside A-1e) and "every frame at an event moves below the ceiling, its clock forward" (inside L-1e). The clock hypothesis inside BRIDGE is listed by the derivation: right.

---

## 2. Recomputation (point 2), with the check's own scripts

**Exact (`chk_exact.py`, 28 of 28 pass).** Velocities with rational γ (κ = q², β = 2τ/(1 + τ²), directions from rational points of the sphere), so every identity is tested in exact rationals; κ = 0 separately.
- X1: B(u) keeps F, det B(u) = 1, B(−u)B(u) = 1; n = 1 to 8, κ = 0 and κ > 0.
- X2: (1.1) for rational Q ∈ O(n), reversals included, n = 2 to 6; Step 1's reflection takes e to û and gives (1.2).
- X3: Theorem 2 in n = 1 to 7: L⁻¹(1, 0) = γ(w)(1, w) with (2.2); (2.3) and γ(w)²(1 − κ\|w\|²) = 1; LB(w)⁻¹ = R(Q), Q orthogonal, det Q = 1; Q z = z for z orthogonal to u₁, u₂; the angle by tr Q = n − 2 + 2 cos θ and (Q û₁)·û₁ = cos θ (47 draws); the sense, (Q û₁)·û₂ = cos θ cos α + sin θ sin α, so the turn is from u₁ toward u₂ by +θ; the other order gives Q(u₁ ⊕ u₂) and the same γ.
- X4: κ = 0 gives B(u₁ + u₂); collinear changes (either sense) compose with Q = 1; the one-line value (v₁ + v₂)/(1 + κv₁v₂).
- X5: chains of 7 changes and turns are R(Q)B(w), n = 2 to 5.
- X6: (3.3) on form keepers NOT built from changes along lines (Cayley transforms, 25 draws, n = 1 to 5); the two counterexamples of section 3.1.
- X7: the four witnesses of section 1 (clock rate, synchronization, ruler, exchange of t and x).
- X8: (3.6) from the derivatives of B itself, κ symbolic (n = 3 in the ε form; n = 4 as [k_i, k_j] = −κ r_ij); (3.7); σ/2 and s(i/2)σ obey (3.7) for both s.
- X9: P B(u) P = B(−u); every mirror −Q reverses the change generators and keeps the turn generators, each up to the turn Q.
- X10: DB_κ(u)D⁻¹ = B_κ′(u′) with κ′ = κa²/λ² = κ/(f²λ²); the changes and turns keep, up to a factor, only F (the solution space of invariant symmetric forms has dimension one, n = 1 to 4); with rulers converted differently by direction they keep only F∘D⁻¹, which is not isotropic; with a D that mixes time and distance they keep no form t² − k\|x\|² even with isotropic rulers.
- X11: X ↦ AXA† over the Gaussian rationals: keeps F, positive time part, det = 1 (and = \|det A\|⁴ in GL(2,ℂ)), −A gives the same change, the actions compose, and each is R(Q)B(w) with Q ∈ SO(3), exactly.

**80 digits (`chk_mp.py`, 15 of 15 pass).** A_w = √((γ + 1)/2) − √((γ − 1)/2)ŵ·σ acts as B(w); the derivation's construction 1 + Σⱼ(Qeⱼ·σ)σⱼ = 2 conj(tr U)·U gives U ∈ SU(2) acting as Q; every random A ∈ SL(2,ℂ) equals ±U A_w; (5.4) in SL(2,ℂ), with the axis along +u₁ × u₂; W ∈ SU(2); (7.1) h′ = −s·d̂ (60 draws, any A); h_O = s·p̂; W(A_w, p) = 1 along p's line in either sense and ≠ 1 off it; both actions give one W; overtaking (η + r < 0) gives W = 1 and h′ = −h; the antilinear exchange of section 3.6; the complex-linear maps commuting with the three σ's form a space of dimension one.

**(7.1) analytically** (the check's own route, not load bearing beyond the scripts): h′ = (Wu)†(p̂′·σ)(Wu) = (R_W s)·p̂′ = s·(R_W⁻¹p̂′), and R_W⁻¹p̂′ = −d̂, the direction in which the packet's own observer (axes set from O) reads O′, because W is the turn between the packet's axes set from O and from O′.

**The deriver's script**, re-run in the scratch folder: 71 of 71 True; its output reproduces the output file on file (the only difference is a byte-order mark).

**Lean (`C4Proofs.lean`).** The four definitions and the three statements below are copied from `DeriveHandC4Statement.lean` (sha256 5B58673F…B172E3, confirmed) and compared by script: identical. Every `#print axioms` shows `propext`, `Classical.choice`, `Quot.sound` only.
- `change_of_frame_every_direction`: **PROVED** as worded, all five conjuncts, every κ ≥ 0, every finite-dimensional E. The route: (1.1) and Mathlib's `reflection_sub` give (iii); `hvel`, `hrest` and (iii) give (i) with uniqueness; (ii) from (i); for (iv), the composite reads s(1, addVel) as (1, 0) with s = γ₁γ₂(1 + κu₁·u₂) (`comp_preimage`), and the polar form at that point (`polar_at`); "Q = 1 ⇒ one line" by comparing the time row and the time column, which forces (u₁·u₂)² = \|u₁\|²\|u₂\|² (Cauchy–Schwarz equality); "one line ⇒ Q = 1" by `addVel_line`; (v) from `polar` (a linear form keeper is injective, so surjective in finite dimension; the preimage of (1, 0) has positive time part by the bilinear form).
- `addVel_line`: **PROVED** as worded (κ ≥ 0, every unit e).
- `c4_hypotheses_jointly_met`: **PROVED** as worded (κ > 0).
- `change_of_frame_SL2C`: **NOT PROVED.** Its third conjunct is proved (`actsAs_comp`). The first two need: (a) `LinearMap.det` of `alongLine` equal to 1 and of `turnOf Q` equal to det Q; (b) for every Q ∈ SO(3) a U ∈ SU(2) with U(x·σ)U† = (Qx)·σ, the cover of the turns, which is in neither Mathlib (gemini's package) nor either Lean root (catalog searched, below); (c) the determinant of X ↦ AXA† on the readings, \|det A\|⁴ (exact in X11), or the connectedness of SL(2,ℂ) with continuity of the determinant; (d) the kernel ±1 (one line of Schur once AA† = 1, correction 12). The statement is true: every step is checked in X11 and M1.
- The check's additions, not proposed for the freeze unless the controller wants them: `rest_vel_iff_inside` (section 3.3), `c4_hypotheses_met_every_kappa` (correction 11).
- Catalog (THEORY_COMMON 2a) for the Lean gap (b): searched "every turn of three distance coordinates is given by a two by two unitary matrix of determinant one, up to sign"; "the action X to A X A dagger has determinant one on the readings; special unitary cover of the turns"; "the turn angle of two changes along different lines in Lean, Wigner angle tan half theta"; nearest: `GeneralBatch3.HandBoost.W_special` (C3's draft: W is special unitary; RELATED, not the cover), `Drafts.AttrMagnetism.axisTurnMatrix_mem` (a turn about a coordinate axis lies in SU(2); RELATED: axes only), and DERIVE-HAND-C4 itself. No candidate closes it.

---

## 3. The five tests of the brief

### 3.1 "Exactly the maps that keep t² − κ|x|²": proved, or assumed?

Proved for **linear** maps and **κ > 0**, and nothing more. The derivation says both ((3.3) "Let Λ be linear"; section 0 item 2 "For κ > 0, every linear map"; Lean (v) quantifies over `→ₗ[ℝ]` maps under `0 < κ`). Linearity is an assumption: SA-2's "linear as a derivative" at the event (a hypothesis of differentiability, labelled so). Linearity also gives continuity and keeps the zero step. Without it the statement is false: X ↦ B(φ(X))X with φ continuous keeps F at every X and the time direction of (1, 0), and is not additive (X6). At κ = 0 it is false too: (t, x) ↦ (t, Mx) with M not orthogonal keeps t² and the direction of time and is not R(Q)B(w) (X6). Neither failure touches a claim the derivation makes; both fail the brief's shorter wording.

### 3.2 Every κ ≥ 0, κ = 0 included, and every n

Theorem 2, (1.1), (1.2), (3.1), (3.2), (3.4), (3.6), (4.1), and (i) to (iv) of section 8: every κ ≥ 0 and every n ≥ 1 (Lean for every finite-dimensional E; exact in n = 1 to 8). At κ = 0 the turn is 1 and (2.2) gives u₁ + u₂. The converse (3.3), (v), (3.7), Step 5 and Step 7 need κ > 0, and Step 5 and Step 7 need n = 3. The derivation states each restriction. One gap: the proposed guard covers κ > 0 only, while the theorem is stated for κ ≥ 0, and at κ = 0 the guard's set of form keepers fails `hrest` ((t, x) ↦ (t, 2x)). The check proves a guard for every κ ≥ 0 (correction 11).

### 3.3 Does P6's move rest on the anchors and the derivation, or on the deriver's writing?

Never on the textbook group: no step uses it or any statement about light (every step was traced in the Lean proof). The question splits.

- **"Every A ∈ SL(2,ℂ) acts as a change of observer"** (𝒢 ⊆ 𝒞, and with it Λ_A ∈ 𝒞): rests on `hSR1` (SR-1's line), `hturn` (S-I read in every direction with E-R, D-1), `hcomp` (A-2), K+ (A3-M, D-2) and REG-3.2, with mathematics. It does NOT use A-1e or L-1e. **This direction is earned** on those premises. The derivation's (5.1) cites "By Step 4" for it, which wrongly suggests it needs A-1e (correction 2).
- **"Every change of observer with determinant one is such an A"**, and with it "the changes keep F" for every change ((i), (ii), (v) ⇒, (5.2), (7e)'s "every observer"): rests on A-1e and L-1e, and the check proves that, given `hSR1`, `hturn`, `hcomp` (with κ ≥ 0, finite dimension), **`hrest` ∧ `hvel` is EQUIVALENT to "every member of 𝒞 is turnOf Q ∘ alongLine w"** (`rest_vel_iff_inside`; ⇒ is (i); ⇐ is `rest_vel_of_inside`). So for this direction the deriver's writing does all the work: the conclusion is its two hypotheses restated as one. **This direction is not earned beyond the writing.** It FOLLOWS conditional on A-1e and L-1e, UNTRACED as writings of (L)'s core words, and must carry that condition by name wherever P6 is used to speak of every observer (corrections 1, 3, 4).

The writing is a fair reading of (L)'s core sentence "the same function of their relative velocity and of the relative directions of their axes" together with L-1's "at v = 0 the two frames are one" and SR-L5. It is not a reading of the author's own words, which on file say only "every uniformly moving frame is valid" (msg_609) and "1. core" (msg_1007). Without the writing, a set 𝒞 that meets `hSR1`, `hturn` and `hcomp` can hold maps that keep no form: the set of all invertible linear maps does (X7).

### 3.4 Is "nothing uses f" true at every step?

Yes for Steps 0 to 5 and 7: no clock rate, no conversion and no place appears in any of them, or in the Lean statements. Step 6 uses f by design, as a conversion. That the result holds at every f rests on (L)'s "at every event … in every direction … with the same constants" (core), which carries SR-1's κ and the observations behind K+ to every event.

### 3.5 Rule 8 about A2: exact, and its observation named?

Section 7 below. In short: the region statement is exact on FD, FR-5, FR-6 and GL-5; the A's-units statement is exact mathematics but not a place where A2 stops; neither named observation decides between the two descriptions (corrections 13 to 15).

### 3.6 The antilinear exchange (found in recomputing (7f))

The derivation's (7f) shows that no complex-linear M keeps every σ_i and reverses every K_i: right. Section 0 item 5 states more: "no invertible map of one doublet does that". **DOES NOT AGREE**, with this computation: the antilinear map u ↦ σ_y u* gives σ_y A* σ_y = (A†)⁻¹ for every A ∈ SL(2,ℂ), so it carries the s = +1 action to the s = −1 action, and σ_y U* σ_y = U for every U ∈ SU(2), so it keeps every turn (M4, 40 draws at 80 digits; the identity is exact). So the mirror is not the only exchange of the two actions. The conclusion stands and is strengthened: the change of frame prefers neither action, and a preference for one is an asymmetry under the mirror and under this antilinear exchange alike (correction 6).

---

## 4. The instance requirement (point 3)

- SR-1's one line (`addVel_line`): an instance of (iv), with Q = 1 by the iff. Its hypotheses are met (κv² < 1). Note: the check's proof of (iv) "⇐" uses `addVel_line` as a step over every line; so as Lean stands it is a general step, not a file that only applies the general theorem. Correction 17.
- C3's collinear test: an instance of (7d), hypotheses met (w on p's line). Right.
- Part I's `boostVel`: the reading B(V)(1, w) = (γ_V(1 − κV·w), `boostNum κ V w`) is exact (`boostNum` read at its line 1219); its FOLLOWS in every direction rests on Step 1, which needs only `hSR1`, `hturn`, `hcomp`. Right.
- No physics is proved inside any case. The random draws of both script sets test identities only; none is a worked example.

## 5. Strength (point 4)

- Section 8's statement of C4 is WEAKER than Theorem 2: it drops (2.3), Q ∈ SO(n), "Q is the identity off the plane of u₁ and u₂", and the angle (2.4) with its sense. The SPEC's 3.4 row cites "the page's Wigner angle (d4)", so the angle needs a carrier. Correction 10 (the first three cost little: `polar_at` already returns γ(w) = s).
- (7b) is stronger than needed: det P = 1 follows from EN in each frame alone (H = E₀γ, P = κHw), without Step 3 (correction 18).
- (6c)'s "exactly when D's space part is a multiple of an isometry" holds for a D that converts times and distances separately; that condition is unnamed (correction 13).
- (1.1)'s label: `hturn` is wider than L-4's mathematics (correction 9).
- No statement is narrower than its carrier.

## 6. The author's words (point 5)

All six quotations are exact (compared with both archives): msg_609 (the full sentence, with its typo "appendic"), msg_1002, msg_1005 (truncated before its parenthesis, as the secondary axioms quote it), msg_1007 ("1. core"), msg_1198 answer 5, msg_1196 answers 4 and 6. Each is used as a HINT. Where the derivation calls A-1's wording "the anchor, msg_609", the wording is SR-1's (correction 5). No result reads against the author's words.

## 7. Rule 8 (point 6)

- **Step 0, A2 in its region form.** Premise named; the mathematics is exact on FD (core): a frame where a force acts on its probes is one event (FR-6), and on an open set no force acts exactly where the work is zero in every direction (FR-5); along a line, one clock rate exactly where no force acts (GL-5). The observation: "clock comparisons at different heights" show whether a laboratory is one frame, but they do not decide between this derivation and general relativity. Its A2 is stated for a small freely falling laboratory and used to first order, and on the comparison side (from memory, not read) it also gives different rates at different heights of a held laboratory. What would decide: this theory's computed rates of clocks of one make at rest at separated places of a freely falling laboratory, against general relativity's at every order. Not computed (correction 14).
- **Step 2, the turn.** The observation (spin precession under composed changes) decides κ > 0 against κ = 0, not against general relativity. The derivation says agreement decides nothing: right.
- **Step 6 (ii).** Exact mathematics (X10), with A's own C, for a D that keeps times and distances apart. But A2 is a statement in the laboratory's own clocks and rulers, where (i) holds exactly. So (ii) does not mark a place where A2 stops holding: it says where the far observer may write special relativity's form with its own C. Observation (a), light at C f² along the force (GL-1), does not decide between the two: on the comparison side (textbook, not read) the far observer of the textbook solution also reads light along the radius at C f². GL-6, cited "along a stretch", carries the hypothesis `hf₀ : f x₀ = 1` at one place of the stretch; name it (correction 15).
- **A1** untouched: right, as SR-1 and the secondary axioms left it.

## 8. The pull, in both directions (point 7)

- "Cannot" statements: (7f) "no invertible M" (its premise, complex-linear, unnamed in section 0: section 3.6); "the converse needs κ > 0" (stated); "no single κ′ serves in A's units" where the rods differ by direction (exact for a block-diagonal D, X10). No "cannot" rests on general relativity's description.
- Results that match a sentence of the author's: "EVERYTHING … directly derived from conservation laws" (msg_609) for local special relativity. The line where the result enters is Step 4. For "every change is R(Q)B(w)" it is put in by `hrest` and `hvel`, not derived there (section 3.3). For "every R(Q)B(w) is a change" it is derived (Steps 1 to 3).
- The pull toward the textbook: the derivation's rule-8 paragraphs name the textbook group, Thomas–Wigner turn and helicity as comparison only, and no step uses them. Right.

## 9. Where a hypothesis is under test (point 8)

The hypothesis under test is "A-1e and L-1e say what (L)'s words say". Tried to break it by members of the class: the set of all invertible linear maps meets `hSR1`, `hturn`, `hcomp` and contains maps that keep no form; each such map is excluded by `hrest` or by `hvel` alone (X7). And the equivalence with 𝒞 ⊆ 𝒢 was computed in both directions (Lean). Both directions computed; none assumed.

## 10. The proof gate, G1 to G10: GENERAL or SPECIFIC for each result cited

| Result | Verdict |
|---|---|
| Theorem 2 with the chain of N changes; (1.1); (1.2) | GENERAL (every κ ≥ 0, every n, every u₁, u₂, every N; the number two is the transitive one, msg_1196 answer 6, made explicit) |
| (3.1) to (3.3); (4.1); Step 6 | GENERAL (the converse for κ > 0, as stated) |
| (3.6) | GENERAL in its n-form [k_i, k_j] = −κ r_ij (X8); the ε form is n = 3 |
| (3.7), Step 5 (C4-2), Step 7 | SPECIFIC, the allowed case n = 3 (msg_1198 answer 5); the every-n statement is C4 |
| `change_of_frame_every_direction` | GENERAL; proved |
| `addVel_line` | INSTANCE (and a step of the general proof: correction 17) |
| `c4_hypotheses_jointly_met` | a guard (step), κ > 0 only: narrower than the theorem's class (correction 11) |
| `change_of_frame_SL2C` | SPECIFIC, allowed (n = 3); not proved |

G1 (claims: 3.4's P6, the SPEC's 2.4, `boostVel`'s reading): right. G2 (searches): right, and the check's catalog searches add nothing that closes C4. G4: no place singled out. G6: nothing weaker than what it replaces. G7: each needed. G8: N = 2, S = 0, W = 0, T = 0: right. G9: physics derivations after the Lean. G10: this report.

## 11. The derivation's statements, one by one

| Statement | Verdict |
|---|---|
| (1.1), (1.2), B(u)⁻¹ = B(−u) | AGREE (X1, X2; Lean `turn_conj`, `exists_turn_to`, `alongLine_neg_comp`) |
| Theorem 2 (a) to (f), (2.1) to (2.4) | AGREE (X3, X4, M2; Lean for (2.1), (2.2), the ceiling and (e)) |
| The chain of N changes | AGREE (X5) |
| (3.1), (3.2), (3.3), the uniqueness of (Q, w) | AGREE as stated (linear, κ > 0 for (3.3)) (X6; Lean `polar`, (i)) |
| (3.4) the mirror | AGREE (X9); "every mirror" holds up to the turn Q of a mirror −Q |
| (3.6), (3.7) | AGREE (X8) |
| (4.1), 𝒞 = 𝒢 | AGREE on A-1e and L-1e; given the rest, equivalent to them (section 3.3) |
| (5.1) | AGREE AFTER CORRECTION 2 |
| (5.2), (5.4) | AGREE (M1, M2) |
| (5.3) | AGREE AFTER CORRECTION 12 (one missing line) |
| (5.5) | AGREE, given M1 |
| (6a), (6b), (6d) | AGREE ((6d)'s last sentence about `variable_every_direction` is EXPLANATION, not recomputed) |
| (6c) | AGREE AFTER CORRECTION 13 |
| (7a) | AGREE AFTER CORRECTION 3 |
| (7b) | AGREE (correction 18 lightens its premises) |
| (7c), (7d), (7e), (7g) | AGREE (M3); (7e)'s wording, correction 8; notation, correction 7 |
| (7f) | AGREE for complex-linear maps; section 0's sentence DOES NOT AGREE (section 3.6; correction 6) |
| Section 5 | AGREE (correction 17 on placement) |
| Section 8, three statements | AGREE: PROVED as worded; C4-2 true but NOT PROVED here |

---

## 12. Corrections (id, place, old words, new words, why)

Each old text occurs exactly once in the derivation (checked by script). None weakens a result.

1. **Section 0, item 2.** Old: "The group of changes in every direction, which textbook physics calls the Lorentz group, is no longer an IMPORT here. It FOLLOWS on the premises of section 2." New: "The group of changes in every direction, which textbook physics calls the Lorentz group, is no longer an IMPORT here. That every composite of changes along lines and turns is a change of frame FOLLOWS on SR1-LINE, S-I with E-R, A-2 and, for κ > 0, A3-M (Steps 1 to 3). That no change of frame lies outside them FOLLOWS on A-1e and L-1e, which, given those premises, are together equivalent to it (CHECK-DERIVE-HAND-C4, `rest_vel_iff_inside`): it is conditional on them by name." Why: section 3.3.
2. **(5.1).** Old: "So Λ_A ∈ 𝒢 (Step 3), and det Λ_A = 1 (SL(2,ℂ) is connected, and A = 1 gives 1). By Step 4, Λ_A is a change of frame." New: "So Λ_A ∈ 𝒢 (Step 3), and det Λ_A = 1 (SL(2,ℂ) is connected, and A = 1 gives 1; directly, det Λ_A = \|det A\|⁴). Since 𝒢 ⊆ 𝒞 by Steps 1 and 3 and A-2, Λ_A is a change of frame; neither A-1e nor L-1e is used." Why: this direction does not rest on the writing; citing Step 4 hid that.
3. **(7a).** Old: "P6 leaves the IMPORT label. On the page and in the SPEC's law list, "local special relativity in every direction (IMPORT until C4; AS-L)" is now FOLLOWS on the premises of section 2, with the unreviewed items listed there." New: "P6 leaves the IMPORT label in two parts. "Every A ∈ SL(2,ℂ) acts as a change of observer" FOLLOWS on SR1-LINE, S-I with E-R, A-2, K+ (A3-M) and REG-3.2 ((5.1)). "Every change of observer with determinant one is such an A" ((5.2)) FOLLOWS on these and on A-1e and L-1e, UNTRACED as writings, which given the rest are equivalent to it; it is conditional on them by name. On the page and in the SPEC's law list, "local special relativity in every direction (IMPORT until C4; AS-L)" becomes FOLLOWS in these two parts, with the unreviewed items of section 2. Neither part uses the textbook group or a statement about light." Why: section 3.3.
4. **Section 0, item 6.** Old: "The mathematics of A-1 in every direction is this derivation's writing of the anchor's words; only Step 4 rests on it." New: "The mathematics of A-1 and L-1 in every direction is this derivation's writing of (L)'s words (A-1's own wording is SR-1's). Step 4 is the only step that uses it, and every statement about every change of frame at the event rests on Step 4: (i), (ii) and (v) ⇒ of section 8, (5.2), (7a)'s second part and (7e)'s "every observer". Given SR1-LINE, S-I and A-2, A-1e and L-1e together are equivalent to "every change of frame is R(Q)B(w)"." Why: section 3.3.
5. **Section 2, row A-1e.** Old: "A-1's words in SR-1: "each state of uniform motion has a frame, unique up to its origin and the directions of its axes, made with clocks and rulers of one make at rest in it" (the anchor, msg_609; the split into clauses is UNTRACED as a split)" New: "A-1's words in SR-1: "each state of uniform motion has a frame, unique up to its origin and the directions of its axes, made with clocks and rulers of one make at rest in it". The wording is SR-1's (UNTRACED as wording, not only as a split): the author's words in msg_609 are the line "every uniformly moving frame is valid", which he answered "Sure, but include the proof…"; "the relative directions of their axes" is in (L), core by msg_1007. A-1e carries, for two frames of one state of motion, three contents beyond a turn of the axes: their clocks tick alike, they share one synchronization, their rulers read alike (with E-R). Each is load bearing (CHECK-DERIVE-HAND-C4, X7)" Why: section 1.
6. **Section 0, item 5.** Old: "Every mirror carries the boost action s to −s, and no invertible map of one doublet does that." New: "Every mirror carries one boost action to the other (a mirror −Q up to the turn Q), and no complex-linear invertible map of one doublet does that. The antilinear map u ↦ σ_y u* does: σ_y A* σ_y = (A†)⁻¹ for every A ∈ SL(2,ℂ), and it keeps every turn. So a preference for one action is an asymmetry under the mirror and under that antilinear exchange alike." In (7f), old: "No invertible M on one doublet keeps every σ_i and reverses every K_i" New: "No complex-linear invertible M on one doublet keeps every σ_i and reverses every K_i". Why: section 3.6 (DOES NOT AGREE as worded).
7. **Notation, section 0 item 5 and (7e), (7f).** Old: "where s = u†σu is the spin direction" and "Let s = u†σu be the spin direction that O_p reads" New: "where ŝ = u†σu is the spin direction" and "Let ŝ = u†σu be the spin direction that O_p reads", with h_O = −ŝ·d̂_O in (7.1) and section 0. Why: s also names the sign ±1 of the boost action in the same items.
8. **Section 0, item 5.** Old: "So all observers on one side of one line read the same h, those on the other side read −h, and observers on other lines read values in between." New: "So all observers whom the packet's own observer reads moving in one direction read the same h, those it reads moving in the opposite direction read −h, and observers it reads moving along other lines read values in between." Why: "one side of a line" names a half-plane, on which h varies.
9. **Section 2, row S-I (L-4).** Append to the label: "L-4's mathematics on file is one reversal along the line of motion; turning the axes by every Q ∈ O(n) (`hturn`) is S-I read in every direction (SR-1: registry 1.0 as read, D-1), with E-R." Why: section 1.
10. **Section 8, (iv) of the proposed statement.** Add, inside the existential over Q: `gam κ ‖addVel κ u₁ u₂‖ = gam κ ‖u₁‖ * gam κ ‖u₂‖ * (1 + κ * inner ℝ u₁ u₂)` ((2.3)); `∀ z, inner ℝ u₁ z = 0 → inner ℝ u₂ z = 0 → Q z = z` (the plane); `LinearMap.det Q.toLinearMap = 1` (Q ∈ SO(n)); and freeze the angle (2.4) with its sense as a stated obligation, since the SPEC's 3.4 cites the page's Wigner angle (d4). Why: section 5; without these the Lean statement is weaker than Theorem 2.
11. **Section 8, card C4, Guard.** Old: "*Guard (a step, as SR-1's `headline_hypotheses_jointly_met`):* `c4_hypotheses_jointly_met`. For every κ > 0, the set of form keepers that keep the direction of time meets all five hypotheses at once, so the theorem is not true by empty hypotheses." New: "*Guard (a step, as SR-1's `headline_hypotheses_jointly_met`):* `c4_hypotheses_met_every_kappa`. For every κ ≥ 0, the set {turnOf Q ∘ alongLine κ w : κ\|w\|² < 1} meets all five hypotheses at once, so the theorem is not true by empty hypotheses at any κ of its class (proved in CHECK-DERIVE-HAND-C4's `C4Proofs.lean`). At κ = 0 the set of form keepers does not meet `hrest`." Why: section 3.2.
12. **(5.3).** Old: "If AXA† = X for every Hermitian X, then A commutes with 1, σ_x, σ_y and σ_z, so A = λ1 (check D5), and det A = 1 gives A = ±1." New: "If AXA† = X for every Hermitian X, then X = 1 gives AA† = 1, so AX = XA for every Hermitian X: A commutes with σ_x, σ_y and σ_z, so A = λ1 (check D5), and det A = 1 gives A = ±1." Why: "commutes" needs A† = A⁻¹ first.
13. **(6c).** Old: "Let D be the conversion at e of the platform's readings into A's units: time t_A = aτ with a = 1/f (A3.2's clock rate), and the rulers by whatever map the arrangement gives at e." New: "Let D be the conversion at e of the platform's readings into A's units, converting times and distances separately: time t_A = aτ with a = 1/f (A3.2's clock rate), and the rulers by whatever map the arrangement gives at e." And old: "So they keep a common form t² − k\|x\|² exactly when D's space part is a multiple of an isometry." New: "So, for such a D, they keep a common form t² − k\|x\|² exactly when D's space part is a multiple of an isometry; a D that mixes time and distance leaves no such form even with rulers alike in every direction (CHECK-DERIVE-HAND-C4, X10)." Why: section 5.
14. **Step 0, Rule 8.** Old: "Clock comparisons at different heights are of this kind (named from memory; none read here; no number used)." New: "Clock comparisons at different heights are of this kind (named from memory; none read here; no number used). Such a comparison shows whether a laboratory is one frame; it does not decide between this derivation and general relativity, whose A2 is stated for a small freely falling laboratory and used to first order, and which (comparison side, not read) also gives different rates at different heights of a held laboratory. What would decide: this theory's computed rates of clocks of one make at rest at separated places of a freely falling laboratory, against general relativity's at every order. Not computed." Why: section 7.
15. **Step 6, Rule 8.** After "(ii) Written in A's units with A's C, the changes taken together keep special relativity's form exactly where fλ = 1 in every direction, and with A's rulers, exactly where the integral of f · dr to infinite distance is zero (6c)." add: "(ii) is a statement in A's units. A2 is a statement in the laboratory's own clocks and rulers, where (i) holds exactly, so (ii) does not mark a place where A2 stops holding: it says where the far observer may write special relativity's form with its own C." Old: "Along a stretch of places this is GL-6 `global_forms_iff_no_force` (the global forms hold exactly where no force acts)." New: "Along a stretch of places that holds one place with clock rate 1 (GL-6's hypothesis `hf₀`), this is GL-6 `global_forms_iff_no_force` (the global forms hold exactly where no force acts)." After "(a) for (ii), the speed of light as the frame of the calculation reads it at a place with f ≠ 1, C f² along a path (GL-1; EP-1 on file; the delay of light that passes a body is of this kind; named, comparison)." add: "On the comparison side (textbook, not read) the far observer of the textbook solution also reads light along the radius at C f², so (a) does not decide between them." The same in section 6's row for Step 6. Why: section 7.
16. **Section 7 (what is not yet understood).** Add three items: "7. Section 8's statement of C4 does not carry (2.3), Q ∈ SO(n), the plane or the angle (2.4) (correction 10)." "8. C4-2 `change_of_frame_SL2C` is true (checked exactly and at 80 digits) but not proved in Lean: the cover of SO(3) by SU(2), the determinant of X ↦ AXA† on the readings, and `LinearMap.det` of the changes are not in Mathlib or either root." "9. Linearity at the event is SA-2's hypothesis; without it the converse (3.3) is false." Why: section 2.
17. **Section 5 and card C4's Test.** Add: "`addVel_line` is also a step of (iv) over every line (its "one line ⇒ Q = 1"). The Lean writer keeps that step in the general file and states `addVel_line` in the instance file, with its docstring beginning "Instance of `change_of_frame_every_direction`", or the controller labels it a step under the gate's point 7." Why: section 4.
18. **(7b).** Old: "So they change by the same Λ as the readings, and F gives H² − C²\|P\|² = E₀² for every observer and every direction (Step 3)." New: "So they change by the same Λ as the readings, and F gives H² − C²\|P\|² = E₀² for every observer and every direction (Step 3); EN alone gives it in each frame, since H = E₀γ(w) and P = κHw give H² − C²\|P\|² = H²(1 − κ\|w\|²) = E₀²." Why: fewer premises (A3-M through EN only).
19. **Step 2 (d).** Old: "(d) *The angle.* The two-by-two form of Step 5 gives it in two lines (5.4)." New: "(d) *The angle.* By (c) the turn acts in the plane of u₁ and u₂, and x ↦ √κ x carries every κ > 0 to κ = 1, so the angle is one computation in two distance coordinates, for every n. The two-by-two form of Step 5 gives it in two lines (5.4)." Why: (5.4) is written for n = 3; the reduction for every n is (c) with the scaling (checked exactly in n = 2 to 7, X3).

---

## 13. Unfounded objections, with the place in the derivation that answers each (the standing addition)

The derivation has no such list. Written here from its premise table and law list.

1. "This is the textbook Lorentz group, an IMPORT." The group is derived. Steps 1 to 3 build it from SR-1's line, S-I, A-2 and mathematics; no step uses the textbook group or light (section 2, law list; Step 1's rule-8 paragraph). The closing direction rests on A-1e and L-1e, which are named (correction 1).
2. "κ > 0 needs the constancy of the speed of light." No. K+ comes from SR-L11 on A3-M (section 2; Step 2's rule-8 paragraph).
3. "The result holds only where f = 1." No. Steps 1 to 5 use no f (6a); the statement is exact at every event.
4. "SL(2,ℂ) is borrowed from spinor theory." No. (5.1) to (5.3) obtain the action from Steps 1 to 4 with mathematics.
5. "Linearity is smuggled in." No. It is SA-2, labelled, at Step 0 and in section 2. It is a hypothesis, and named as one.
6. "The turn has to be put in by hand, or needs accelerations." No. It comes from composition alone (Theorem 2).
7. "Frames at an event need free fall." No. FD and Step 0 give frames at one event where a force acts; the observer on the platform enters through BRIDGE, labelled HINT (6b; Step 6's rule-8 paragraph (i)).
8. "Without one metric joining events this means nothing." The result is at each event and claims nothing across events. A1 is untouched (Step 3's rule-8 paragraph; section 7 item 6).
9. "The measured mirror asymmetry contradicts 'no preference'." No. (7f): the change of frame gives none; a preference is an observed asymmetry, with the burden on the coupling premise X3.
10. "Three distance coordinates is a specific case." It is the allowed specific case (msg_1198 answer 5); C4 is stated for every n.
11. "Two changes is a number." It is the number the transitive argument needs, made explicit (Step 2, "The general case, N changes"; msg_1196 answer 6).

---

## 14. What is not yet understood (exact statements)

1. Whether A-1e and L-1e say what (L)'s core words say. With them, every change of frame at an event is R(Q)B(w). Without them, a set of changes meeting `hSR1`, `hturn` and `hcomp` can contain maps that keep no form. Given those three, the two are together equivalent to the conclusion (`rest_vel_iff_inside`).
2. S-I in every direction, with E-R (D-1); A1's "what "3,1" carries" (GEO-T-3).
3. A3-M (D-2), on which κ > 0, and so the turn, rest.
4. The observer on the platform (BRIDGE, HINT), with the clock hypothesis inside it.
5. In Lean: the angle (2.4), Q ∈ SO(n) and the plane are not in the proposed statement; C4-2 is not proved (the cover of SO(3) by SU(2), the determinant of X ↦ AXA†, `LinearMap.det` of the changes).
6. Not touched: anything joining readings at different events (A1; SR-1's D-7).

## 15. For the author

Listed, not asked (THEORY_COMMON 5):
- (1) Local special relativity in every direction now follows in one direction from SR-1's line, the turning of axes and the composed frame: every change of observer of the two-by-two form is a change of frame. The other direction, that no change of frame lies outside them, rests on the derivation's mathematical writing of (L)'s words "the relative directions of their axes" and of L-1. Given the other premises, that writing is equivalent to it. Neither direction uses the textbook group or light.
- (2) The mirror is not the only map that exchanges the two boost actions of one doublet: an antilinear map (complex conjugation followed by σ_y) also does, keeping every turn. The change of frame prefers neither action.
- (3) Nothing to ask.
