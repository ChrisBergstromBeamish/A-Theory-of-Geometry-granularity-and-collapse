# CHECK-FREEZE-ROUND2: the independent check of the 45 proposed freeze rows of round 2

**State:** DONE, Sunday 6 December 2026, 03:01 to 03:48 PST (by `date`). Model opus. Read first: `PHYSICS_RULES.md` (items 7 to 14, handed at start), `PROOF_GATE.md`, `specs\THEORY_STEP_BRIEFS.md` (T3, T4), `plan\FROZEN.json` (`_how_to_read`, 32 rows), `tools\freeze_hash.py`, `tools\verify_codex_lean.py`, `plan\BUILD_ORDER.md`; then the proposal `plan\FROZEN_PROPOSED_ROUND2.json` (45 rows), the nine core files, the preparer's report `reviews\FREEZE-PREP-2.md` and its work folder. Nothing edited outside my own folders: `plan\FROZEN.json`, `plan\FROZEN_PROPOSED_ROUND2.json`, the core files and the tools are unchanged. No `lake build`. Nothing written in `patterns`, `patterns_codex` or `gemini`. One Lean run at a time (each script waits until no `lean.exe` or `lake.exe` runs). No Downloads folder opened. Scripts and their outputs: `reviews\CHECK-FREEZE-ROUND2_work\`; Lean: `LEAN\patterns_codex2\check_freeze_round2\` (copies of the tests in the work folder's `lean\`).

## 0. In brief

- **Verdicts: 34 rows FREEZE AS PROPOSED; 8 rows FREEZE WITH THIS TEXT (section 3); 3 rows DO NOT FREEZE (rows 3, 22, 23: each is given by another result, PROOF_GATE G2/G7). One row is missing:** C3-X (f″), which the derivation places in this freeze ("to state at the freeze (T3)"); its text is in section 3, proved here.
- **Every statement of the 45 rows is now proved, except row 19** (C4 with correction 10). GP-3 (row 26), which was proved nowhere, is **proved by this check as the row writes it** (`TestGP3.lean`, exit 0, `propext`, `Classical.choice`, `Quot.sound` only). Row 19 is true as far as I can see but is not proved: the determinant conjunct needs det(alongLine) = 1 and det(turnOf Q) = det Q, on file nowhere (section 4).
- **Every text the preparer marks "proved already" is what it says**, character for character after whitespace (script `check_rows.py`); the three flagged ones are settled in section 2. Every proving file compiled from a byte copy, exit 0, no `sorry`, standard axioms only (20 files, section 5).
- **The three statements the preparer wrote:** C3-X (g) (row 17) is exactly C8F-10's corrected card, general, true (compiled) and at full strength (the range is exact). g2 (row 28) is true, and L2, L3 (all four conjuncts) and `rescaled_comparison` follow from it **exactly as stated on file**; it is at the card's strength but not at the mathematics' full strength (it holds for every real λ_x, every λ_t ≥ 0, every d ≠ 0): text in section 3. GP-3 (row 26) is a faithful writing of the card and is true (proved); it leaves out (iii)'s closing clause, an infinite family: text in section 3.
- **Weaker than the sources, now with texts at full strength, each proved:** row 27 (g1: one δ for every set of placements, as C10-7, the SPEC and the check's correction 1 cite L1); rows 31 and 32 (TK-3, TK-4: the band and hk almost everywhere, the corrected cards; the fixer's Lean, now compiled by a second party, this check); row 19 (correction 10's angle obligation (2.4) in words was in no frozen text); row 15 ((8e′)'s "the two δ have one sign" was carried by the witness only).
- **One SPECIFIC row stood where the general one is on file in words:** row 44 fixes the twisted loop's ε = ½; the check's O1 covers every real loop. O1 is proved here, with row 44 as its instance at ε = ½ (section 3). Flag for the author (PROOF_GATE point 6).
- **Hashes:** all 44 statement hashes and the definitions file's hash recompute. **The `let` finding is confirmed** (minimal example, section 6); the same scan also misplaces the end when a comment inside a statement holds a bracket. A fix (exact code) and a migration that keeps every old hash verifiable are in section 6, with preview files. The 5 FROZEN.json rows with a `let` were checked: their proved files carry the whole frozen statement, so nothing slipped through.
- **Holders:** rows 23 to 26 (c3, c4, GP-3) are cited by `granularity-the-grain` (6), earlier than their holder `object-granularity` (22); the brief's order says `granularity-the-grain`, the sources (C10-6, both SPECs) say `object-granularity`: the project manager's. Every other holder is the earlier document or stands in one cycle with its citers (section 7).

## 1. How the check was made

- **Text against text** (`check_rows.py`): each row's statement against its core file (freeze_hash.py's own function, imported unchanged), its sha256 recomputed, the whole statement extracted (section 6's fixed cut), and every declaration the row names as proving it found in its file, whitespace normalised, comments stripped apart, the name replaced by the row's. Output `check_rows_out.json`.
- **Definitions and context** (`check_defs.py`): every definition copied into a core against its source file. 24 of 26 BYTE FOR BYTE; `joint` and `occ` the same body with the library file's `variable {n m k : ℕ}` written into the signature, as the core says. The section `variable` and `open` lines the statements rest on are those of the proving files; where a core opens more (`open Finset` in the C2 core; `open CollapseFromObservation …` in the Fusion core), the proving file's opens are a superset or the overloaded name is settled by its type (`univ` as `Set.univ`), and both compile: the meaning is the same.
- **Statement against its source:** nine read-only auditors (opus, one group each; brief `SOURCE_AUDIT_BRIEF.md`; their reports `src_C2.md`, `src_FUSION.md`, `src_ENERGY.md`, `src_HAND.md`, `src_GRAIN.md`, `src_THEGRAIN.md`, `src_TICK.md`, `src_UNITS.md`, `src_COLOURGEO.md`; about 2.1 million tokens together). They quote each card after its fix, the check's verdict and every correction, with lines. I re-read the load-bearing quotations myself for rows 15, 16, 19, 26, 27, 28, 31, 32 and 44.
- **Lean** (section 5): every proving file compiled from a byte copy with `#print axioms` lines appended; the nine cores compiled from byte copies (44 `sorry` warnings, one per statement, 0 errors); this check's own tests and its replacement texts.

## 2. Verdict per row

"Source" is the corrected card with the check's verdict and corrections and the fix hand-back. "Proved" settles the preparer's "proved already" (my comparison, then my compile). Gate by PROOF_GATE G3, G4.

| # | Row | Against the source | Proved (settled) | Gate | Verdict |
|---|---|---|---|---|---|
| 1 | collapse_changes_overlapped_odds | SAME (OC-1; V32, V12) | SAME TEXT, DeriveC2 and CheckC2 (other name) | GENERAL | FREEZE AS PROPOSED. Correction 16: rename to `volumeOdds_eq_iff_pairwise_ratio`, or keep the name and open the docstring with "the odds' core; the collapse enters only through w and w′" (the core ends with it): no hash change either way |
| 2 | joint_data_kept_by_pairing_map | SAME (OC-1b; V33, V26) | DeriveC2.occ_joint_map SAME TEXT; CheckC2.occ_joint_pairing_map DIFFERS only in form (entry by entry, `(i j : Fin n)`): the row follows from it by `funext`, it from the row by `congrFun` | GENERAL | FREEZE AS PROPOSED |
| 3 | occ_joint_change | SAME (OC-1b's second statement) | SAME TEXT | GENERAL | **DO NOT FREEZE** (G2): the library's `occ_joint` (`Joint.lean` 87) gives it with two rewrites and a subtraction; the derivation's own G2 cell says so (DERIVE-C2 line 215). The document calls `occ_joint`. If kept at the card's letter, it is correct and proved |
| 4 | density_identity_of_ratio_on_open | SAME (stronger than card (a) read with its shared inputs: no `Nontrivial E`, no positivity, every real c) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 5 | ratio_on_open_forces_one | SAME, exactly correction 17's card | CheckC2 SAME TEXT | GENERAL | FREEZE AS PROPOSED (hH stays a hypothesis: "harmonic implies real-analytic" is still owed, as the row's premises say) |
| 6 | outcome_chance_bounds | SAME (FU-2) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 7 | outcome_chance_positive_iff | SAME (FU-2 reading-free) | FusionReadings SAME TEXT, other name. The fusion draft's declaration of the same name is R1-specific and is called by `decay_share` (draft line 440) | GENERAL | FREEZE AS PROPOSED; the draft's same-named declaration must be renamed when it is re-based (no source says how) |
| 8 | regroup_of_count | SAME (FU-3 as drafted) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 9 | one_or_several_of_fields | SAME (correction 1); `CollisionCandidate`, `CanProduceFrom` byte for byte section 9's | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 10 | collision_readings | SAME (correction 3) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 11 | pair_iff | SAME (C3 (d)) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 12 | invariant_signed_dichotomy | SAME (C3 (h) signed; FIX-C3-8F replaces `invariant_store_C3` by it; substitution shown in `src_ENERGY.md`) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 13 | identity_8f | SAME | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 14 | both_sides_class | SAME (C3-X (a) to (d)) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 15 | nonempty_any_two_nonzero | SAME as the card's (e); WEAKER than (8e′) and the check's line 76 ("with e_a > 0 > e_b the two δ have one sign"), which the statement does not carry (only its proof's witness does) | SAME TEXT | GENERAL | **FREEZE WITH THIS TEXT** (section 3, 3.1) |
| 16 | c3x_f_sharp | SAME (C8F-11) | SAME TEXT | GENERAL | FREEZE AS PROPOSED (and add (f″), section 3, 3.8) |
| 17 | carriage_unseen_by_the_whole_g | SAME, exactly C8F-10 | TestCardG SAME TEXT (compiled here); CheckC38f.c3x_g is its instance (−1 in place of −2) | GENERAL | FREEZE AS PROPOSED |
| 18 | bound_needed | SAME | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 19 | change_of_frame_every_direction | SAME as correction 10's Lean (the three conjuncts exact, inside ∃ Q); WEAKER than correction 10 as a whole: the angle (2.4) "frozen as a stated obligation" is in no frozen text | **NOT PROVED as written.** C4Proofs.lean's text, comment lines stripped, differs from the row by exactly the three conjuncts; that weaker form compiled (gemini root) | GENERAL | **FREEZE WITH THIS TEXT**: the Lean as proposed (hash unchanged) and DERIVE-HAND-C4 line 441's obligation in words beside it (section 3, 3.2); keep `hrest`, `hvel` labelled UNTRACED readings that carry the converse |
| 20 | addVel_line | SAME (the card's test) | SAME TEXT | INSTANCE of row 19 (iv) on one line | FREEZE AS PROPOSED, placed in an instance file whose docstring begins "Instance of `change_of_frame_every_direction`" (correction 17's second option); otherwise it is a step and no row |
| 21 | c4_hypotheses_met_every_kappa | SAME (correction 11, the corrected card's guard) | SAME TEXT (whole statement) | GENERAL | FREEZE AS PROPOSED, **with `sha256_full`** (`d1fd59bf…df5eec31`): the tool's `sha256` covers the text only up to `let 𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E)` |
| 22 | c4_hypotheses_jointly_met | SAME as proved (κ > 0 only) | SAME TEXT | GENERAL on κ > 0 | **DO NOT FREEZE** (G7): optional in every source; row 21 is the guard the corrected card carries; it follows from rows 19 and 21 |
| 23 | whole_value_leaves_modes_unbounded | SAME (c3 (i)) | SAME TEXT | GENERAL | **DO NOT FREEZE** (G2): row 24 at n₀ := 0, ε := 1 gives it by substitution; the scratch proof of (ii) calls (i) as its first step, so it is a step inside row 24 (PROOF_GATE point 7) |
| 24 | modes_unbounded_near_one_mode | SAME (c3 (ii)) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 25 | finite_modes_under_band_trips | SAME (c4; the one name, C10-6, correction 24) | GrainPremise.finite_modes_under_floor SAME TEXT, other name | GENERAL | FREEZE AS PROPOSED |
| 26 | distinguishable_waves_finite | SAME as the card's freeze line and correction 9; (i)'s number deferred by the card; (iii)'s closing clause ("infinitely many … mutually distinguishable at every η ≥ 0") not written | **Proved by this check** as the row writes it (`TestGP3.lean`) | GENERAL | **FREEZE WITH THIS TEXT** (section 3, 3.3), proved |
| 27 | distinguishable_finite_action | SAME TEXT as the check's L1 and the card's output; WEAKER than every place that cites L1 (C10-7; SPEC 3.1 U-iii and 3.2; the check's correction 1 as applied, DERIVE-GRAIN-PREMISE line 118: "a δ(P, η) > 0 below which no displacement is distinguishable"): in the row δ is chosen after S | SAME TEXT | GENERAL | **FREEZE WITH THIS TEXT** (section 3, 3.4), proved |
| 28 | packet_scaling | SAME as card g2 (λ_x, λ_t, d > 0) | Proved by the preparer's test and again here | GENERAL | **FREEZE WITH THIS TEXT** (section 3, 3.5): full strength, proved, the row's text its instance |
| 29 | pure_time_band | SAME (TK-1; corrections 1, 2) | CheckTick.band_floor_ae SAME TEXT other name; DeriveTick SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 30 | family_attains_band | SAME (TK-2; correction 2's `htwo` exact) | CheckTick.family_attains_ae SAME TEXT other name; DeriveTick SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 31 | attains_only_band | WEAKER than the corrected card (band everywhere, card almost everywhere); at the check's strength | before_fix SAME TEXT; the fixer's DeriveTick.lean DIFFERS only by `∀ᵐ j ∂μ` | GENERAL | **FREEZE WITH THIS TEXT** (section 3, 3.6): the corrected card's, compiled here from a byte copy of the fixer's file |
| 32 | time_part_band | WEAKER than the corrected card (hk and band everywhere) | as row 31 | GENERAL | **FREEZE WITH THIS TEXT** (section 3, 3.6), as row 31 |
| 33 | action_same_in_A_units | SAME (U-1R (f)) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 34 | energy_factor_from_action | SAME (CU-1's converse) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 35 | log_entry_ratio_hasDerivAt | SAME (U-1R (a)) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 36 | log_entry_ratio_eq | SAME (U-1R (a)'s identity) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 37 | make_ratio_along_path | SAME (U-1R (b), every real normed space) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 38 | one_rate_iff_work_difference_integral_zero | SAME in strength (on the path variable; the card writes (c) on a path in E, one composition apart) | SAME TEXT | GENERAL | FREEZE AS PROPOSED; the card's G2 note lets it be carried by calls of CS-H (ii)'s step `log_ratio_eq_integral` instead: the project manager's |
| 39 | balance_for_every_ratio_anySpace | SAME (CU-14's (d)) | SAME TEXT | GENERAL (5a) | FREEZE AS PROPOSED |
| 40 | same_holding_iff_ratio_stationary | SAME (CU-14's (a′)) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 41 | same_holding_on_connected_iff | SAME (CU-14's (c′)) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 42 | mode_ratio_same_iff | SAME (U-1R (e), the check's six guards) | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 43 | select_form_colour | SAME (C30 narrowed words and a docstring only); five definitions byte for byte | SAME TEXT | GENERAL | FREEZE AS PROPOSED |
| 44 | closed_cycle_lattice | SAME as the card; WEAKER than the check's O1 (CHECK-COLOUR-C6 line 207: every real loop) | SAME TEXT | **SPECIFIC** (ε = ½, the twisted loop C0, fixed) | **FREEZE WITH THIS TEXT**: O1, `closed_cycle_lattice_loop` (section 3, 3.7), proved, with this row as its instance at ε = ½ (proved). Flag to the author (point 6) |
| 45 | FreezeGeoDefs (c2, c3, c5) | SAME (the sources freeze the whole corrected file by its hash; C1 to C11 applied) | compiled by the preparer; hash recomputes | GENERAL (definitions) | FREEZE AS PROPOSED. L10 (`DecayOver.lean`, not yet in the root) will change the bytes: a later re-freeze. The row's note points to the fix's "section 3, item 4"; it is section 6, item 4 (hand-back line 63) |

The three "proved already" flags of the preparer's table, settled:
- `joint_data_kept_by_pairing_map`: the check's form DIFFERS in form only; it is proved twice over (row 2).
- `change_of_frame_every_direction`: DIFFERS by exactly correction 10's three conjuncts; the corrected text is not proved (section 4).
- `distinguishable_waves_finite`: was proved nowhere; proved now by this check, as the row writes it.

## 3. The texts to freeze where a row's text changes, and the missing row

Each is proved in this check's tests with the same text (whitespace apart; `check_replacements.py`, `check_tests.py`) and the same definitions (byte for byte). The statement files to freeze from are `check_freeze_round2\Replacements_Mathlib.lean` and `Replacements_Patterns.lean` (copies in the work folder's `lean\`; each compiles, one `sorry` per statement); `replacements.json` holds each text with both hashes. None holds a `let`, so the old and the whole hash agree for each.

**3.1 Row 15** (proved: `TestEnergyColour.lean`, `nonempty_any_two_nonzero_support`). sha256 `585e8282fd9daa42eb60a29ec7bf2dc40fe0367bc2c45cd4c72cd1dd9f664296`.
```
theorem nonempty_any_two_nonzero {ι : Type*} [Fintype ι] [DecidableEq ι] (e : ι → ℝ)
    {a b : ι} (hab : a ≠ b) (ha : e a ≠ 0) (hb : e b ≠ 0) :
    ∃ δ : ι → ℝ, ∑ i, e i * δ i = 0 ∧ (∀ i, -1 ≤ δ i ∧ δ i ≤ 1) ∧ δ a ≠ 0 ∧ δ b ≠ 0 ∧
      (∀ i, i ≠ a → i ≠ b → δ i = 0) ∧ (e a * e b < 0 → 0 < δ a * δ b)
```
The proposed text is its instance (drop the last two conjuncts; proved as `nonempty_any_two_nonzero` in the same test).

**3.2 Row 19**: the Lean as proposed (sha256 `5acca021…8222dd25`, unchanged), not proved, with these words frozen beside it as a stated obligation (DERIVE-HAND-C4 line 441, word for word): "where u₁ and u₂ are linearly independent and κ > 0, with α ∈ (0, π) the angle between them and τᵢ = √κ γᵢ|uᵢ|/(1 + γᵢ), the Q of (iv) satisfies (Q û₁)·û₁ = cos θ and (Q û₁)·û₂ = cos θ cos α + sin θ sin α, where θ ∈ [0, π) is fixed by tan(θ/2) = τ₁τ₂ sin α/(1 + τ₁τ₂ cos α) (2.4); the second equation is the sense, from u₁ toward u₂." It is checked by script only (CHECK-DERIVE-HAND-C4 X3, n = 2 to 7); no Lean text of it exists.

**3.3 Row 26**: the row's text with one conjunct added at the end of (iii) (proved: `TestGP3.lean`, `distinguishable_waves_finite_infinite`; the row's own text is proved there as `distinguishable_waves_finite`). sha256 `019fd4fb92197f5071e82bec6071925ce56293e1a249ab71e57a9705baa0ab54`. The added conjunct, after `… = 0)` of the orthogonality:
```
      ∧ ((fun i => (lp.single 2 i ((Real.sqrt (K' / ω i) : ℝ) : ℂ) : lp (fun _ : ι => ℂ) 2)) ''
        {i | 0 < ω i}).Infinite
```
(the whole text is in `Replacements_Mathlib.lean`). The clause alone holds with no SPEC-DISC, no K and no η (`waves_infinite`, proved); the card states (iii) under its shared inputs, and so does this text.

**3.4 Row 27** (proved: `TestGrainTheGrain.lean`, `distinguishable_finite_action_uniform`; the row's text follows, proved there). sha256 `d076b76dda032f70f853b7da37c0ffe27e5bc5dcd4d0436062d5820458dae1af`.
```
theorem distinguishable_finite_action (μ : Measure ι) (p : ι → ℝ) (k : ι → Space)
    (ω : ι → ℝ) (hp : Integrable p μ) (hk : ∀ x : Space, Measurable fun j => ⟪k j, x⟫)
    (hω : Measurable ω) (hp1 : ∫ j, p j ∂μ = 1) {η : ℝ} (hη : η < 1) :
    ∃ δ > 0, ∀ S : Set (Space × ℝ), S.Pairwise (fun a b => ‖ovl μ p k ω (b - a)‖ ≤ η) →
      S.Pairwise (fun a b => δ ≤ dist a b) ∧
        ∀ B : Set (Space × ℝ), Bornology.IsBounded B → (S ∩ B).Finite
```

**3.5 Row 28** (proved: `TestGrainTheGrain.lean`, `packet_scaling_full`; with `scale` byte for byte the core's). sha256 `b25722f9e4634894f4900c4c65bb6af0f29d3be5cceb0bf0e2280597a4e6113a`.
```
theorem packet_scaling {μ : Measure ι} (P : Packet μ) (lx : ℝ) {lt d : ℝ} (hlt : 0 ≤ lt)
    (hd : d ≠ 0) :
    (scale P lx lt d hlt).Q = d ^ 2 * P.Q ∧
      (scale P lx lt d hlt).E = d ^ 2 * lt * P.E ∧
      (∀ j, (scale P lx lt d hlt).share j = P.share j) ∧
      ∀ x t, (scale P lx lt d hlt).pairing x t = P.pairing (lx • x) (lt * t)
```
The proposed text is its instance (`hlt.le`, `hd.ne'`). The card's G3 line reads "every packet, every λ_x, λ_t, d"; the ranges are those the mathematics needs: λ_t ≥ 0 for the frequencies to stay nonnegative (a `Packet`), d ≠ 0 for the shares (at d = 0 every share is 0).

**3.6 Rows 31 and 32**: the corrected cards (DERIVE-TICK lines 265, 266), the fixer's `DeriveTick.lean` lines 311 to 314 and 550 to 554, byte for byte; compiled here from a byte copy (exit 0; `attains_only_band`, `time_part_band`, `pairing_of_k_zero` on the three standard axioms). sha256 `978fa3131397c81bf4ef8a25e5c0a18e6e83dc9fdb3108fba126ff2677f9a875` (TK-3) and `f2550d8624e843914ddcf5731f0fc7d386672a98565f1cee7fd540b9d78d02ca` (TK-4).
```
theorem attains_only_band (P : Packet μ) {t η ωlo ωhi : ℝ} (hQ : 0 < P.Q)
    (hband : ∀ᵐ j ∂μ, P.b j ≠ 0 → ωlo ≤ P.ω j ∧ P.ω j ≤ ωhi) (hW : 0 < ωhi - ωlo) (hη1 : η < 1)
    (ht : |t| = 2 * Real.arccos η / (ωhi - ωlo)) (hA4 : ‖P.pairing 0 t‖ ≤ η) :
    (∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi) ∧ P.E / P.Q = (ωlo + ωhi) / 2

theorem time_part_band (P : Packet μ) {x : Space} {t η ωlo ωhi : ℝ} (hQ : 0 < P.Q)
    (hk : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.k j = 0)
    (hband : ∀ᵐ j ∂μ, P.b j ≠ 0 → ωlo ≤ P.ω j ∧ P.ω j ≤ ωhi) (hW : 0 < ωhi - ωlo)
    (hA4 : ‖P.pairing x t‖ ≤ η) :
    2 * Real.arccos η / (ωhi - ωlo) ≤ |t|
```
The proposed texts follow by `ae_of_all`. The preparer held them back because the fixer alone had checked them; this check is a second party (compile and statement against the card; `src_TICK.md` (a) to (d)). If the project manager wants a separate review first, the proposed texts are the fallback, listed as narrower than the corrected cards.

**3.7 Row 44** replaced by O1 (proved: `TestEnergyColour.lean`, `closed_cycle_lattice_loop`; the row's text proved there from it at ε = ½). sha256 `c78eeddb8086e327d9393f9021c7cf251b93cb58f3ba3edb844a0851e06652c9`.
```
theorem closed_cycle_lattice_loop (ε α β γ : ℝ) :
    (∀ b : ℤ, (b : ℝ) + ε ≠ 0 → ∃ k : ℤ, α * ((b : ℝ) + ε) + β + γ * |(b : ℝ) + ε| = k) ↔
    (∃ p : ℤ, α + γ = p) ∧ (∃ q : ℤ, α - γ = q) ∧
      (∃ k : ℤ, β + ε * (α + γ) = k) ∧ (∃ k : ℤ, β + ε * (α - γ) = k)
```
It needs no condition on ε (the check's "2ε ∈ ℤ" is not used). At ε = 0 (the periodic loop C+) it gives the closed cycles section 12 item 1 claims for `CircleTurn_goal`, a claim with no other carrier on file.

**3.8 The missing row, C3-X (f″)** (DERIVE-ENERGY-C3 line 319, the card's formula; the freeze line: "(f″) **to state** at the freeze (T3), not proved, then the writer's to prove"; SERIES-ALIGN-11 queue C11-6). Proved here (`TestEnergyColour.lean`, `c3x_f_fails_below`), on the core's `cq`, `kx` (byte for byte). sha256 `b21a94171a93bf6d335fcd617ce764218be809f10e79604db37744a4672ff460`. Holder: `attr-amount-of-energy`.
```
theorem c3x_f_fails_below {C : ℝ} (hC : 0 < C) {δ : ℝ} (hδ : δ < -2) {X : F} (hX : ‖X‖ < C)
    (hX0 : X ≠ 0) (hq : cq C X ≤ 1 + 2 / δ) :
    ∃ c : F, (kx C δ X - ⟪c, X⟫) ^ 2 - C ^ 2 * ‖c‖ ^ 2 = 1
```
The card's words "such X exist for every δᵢ < −2" are proved too (`c3x_f_fails_every_below`: with a unit vector, some X ≠ 0 below C and some c keep the invariant), so (f)'s conclusion fails for every δ < −2 and the bound −2 of row 16 is exact on both sides. `f_needs_lower_bound` (δ = −5) is an instance.

## 4. The three statements the preparer wrote, and the two rows not proved as written

- **C3-X (g), row 17.** General: every family δ, every δᵢ in [−2, 1] other than 0, every X ≠ 0 below C, every real inner-product space. True: the preparer's two-line proof compiled here (`TestCardG`, standard axioms). Full strength: the range is exact. Row 18 gives the failure for every δ > 1 and every δ < −2. At δᵢ = 0 or X = 0 the left side is 1 (identity_8f), so both exclusions are needed. It is exactly C8F-10's card.
- **g2, row 28.** General over every packet; true (the preparer's test and mine). Its instances follow by substitution, each in the form the files state:
  - L2: λ_x = 1, λ_t = λ, d = 1/√λ.
  - L3: λ_x = λ, λ_t = d = 1. Its fourth conjunct, ‖λ⁻¹x₀‖ = ‖x₀‖/λ, is the norm of a scalar multiple, not the row.
  - `rescaled_comparison`: λ_x = λ_t = 1.
  - `l2_exact`, `l3_exact` and `rescaled_exact` (`TestGrainTheGrain.lean`) state them on `scaleTime`, `scaleSpace` and `Packet.rescale` themselves. One identification of packets is needed: `packet_eq`, since `Packet` has no ext lemma. The preparer's instances were restated on `scale` and left out L3's fourth conjunct.
  - Not at full strength: text 3.5.
- **GP-3, row 26.** The formalization is faithful (`src_GRAIN.md`, part by part).
  - `partOn` is D8's P_Ω.
  - (ii) is correction 9's text.
  - The Summable conjuncts are load bearing and present.
  - True: proved here in full. (i) projects onto the finite set ω ≤ Ω with Ω = 4(K + 1)/(1 − η). Distinct members then lie at least (1 − η)/2 apart there, in a finite-dimensional, hence proper, subspace. (ii) and (iii) are direct.
  - At full strength except (iii)'s closing clause: text 3.3.
  - Not settled: the number of (i). The card defers it to G7 with "no claim of this document rests on the number", but U-iv states the number (DERIVE-GRAIN-PREMISE line 75; `granularity-the-grain` SPEC line 67). As long as U-iv keeps it, the number has no carrier but GP-3: the project manager's G7 decision is owed.
- **What blocks row 19 (C4 with correction 10).** The proved part is C4Proofs.lean's statement, which is the row less the three conjuncts. My reading, not proved here:
  - (2.3) is the time part of the composition equation at (1, 0).
  - The plane conjunct is the equation at (0, z) for z orthogonal to u₁ and u₂, since `addVel κ u₁ u₂` lies in their span.
  - Both are short once the composition equation is in hand.
  - `LinearMap.det Q.toLinearMap = 1` needs det(alongLine κ u) = 1 and det(turnOf Q) = det Q on ℝ × E. Neither is on file; Mathlib has `LinearMap.det_prodMap` for the second. This is the preparer's GAP item (a) of C4-2.
  - The angle (2.4) has no Lean text at all.
  - As far as I can see the statement is true for every κ ≥ 0: at κ = 0 every map is a shear of determinant 1 and Q is the identity. A Lean writer can be given it.
- **GP-3**: nothing blocks it any more (proved above).

## 5. Lean runs (all from `LEAN\patterns_codex2\`, `lake -d LEAN/<root> env lean check_freeze_round2/<file>`, one run at a time)

| File (byte copy + appended `#print axioms`) | Root | Exit | Axiom lines (all `propext, Classical.choice, Quot.sound`) |
|---|---|---|---|
| CheckC2, DeriveC2Scratch | patterns | 0, 0 | 11, 16 |
| DeriveC2Analytic | patterns_codex2 | 0 | 3 |
| CollapseFusion (draft; olean written to my `build\`), Old.CollapseFusion, OldFromNewA1 | patterns, `LEAN_PATH` = my `build\` and `fix_drafts_3\build` | 0, 0, 0 | 22, 20, 13 |
| FusionReadings, DeriveEnergyC3Scratch | patterns | 0, 0 | 16, 20 |
| CheckC38f, CheckEnergyC3, TestCardG | patterns_codex2 | 0, 0, 0 | 22, 9, 17 |
| C4Proofs (8 min), DeriveUnitsA2Scratch | gemini | 0, 0 | 10, 26 |
| GrainPremise, CheckGrain, TestPacketScaling, CheckTick, DeriveTick, DeriveTick.lean.before_fix | patterns | all 0 | 12, 10, 5, 14, 21, 15 |
| DeriveColourC6 | patterns_codex2 | 0 | 2 |
| This check's TestGP3, TestEnergyColour | patterns_codex2 | 0, 0 | 3, 6 |
| This check's TestGrainTheGrain | patterns | 0 | 7 |
| The nine cores; Replacements_Mathlib, Replacements_Patterns | as each needs | all 0 | one `sorry` per statement (44; 4 + 4), no error |

No proving file and no test of this check has a `sorry` or `sorryAx`. Logs: `check_freeze_round2\logs\` (summaries copied to the work folder's `lean\logs\`).

## 6. The hashes, and the `let` finding

**Recomputed.** Every row's `sha256` recomputes with `freeze_hash.py`'s own function on its core file (44 of 44), and the definitions row's file hash recomputes (`5b0a0a05…079f`, bytes and LF text alike). The two C4 guards' `sha256_full_statement` equal the whole-statement hash below.

**The finding, confirmed.** `freeze_hash.py` ends a statement at the first `:=` at bracket depth 0. A `let` (or `have`) inside a statement has its own `:=` at depth 0, so the hash stops there. Minimal example (`hash_tool_test.py`, `migrate_preview.py`):
```
theorem t (n : Nat) :
    let m : Nat := n + 1
    m = n + 1 := by …
theorem t (n : Nat) :
    let m : Nat := n + 2
    m = n + 2 := by …
```
Both give the same sha256 `708a4254bb884f4f…` (the hashed text is `theorem t (n : Nat) :\n    let m : Nat` in both); the whole statements give `fa41cfc1…` and `eed40100…`. A second defect of the same scan: a comment inside a statement holding an unmatched bracket shifts the depth, and the hash then runs past the proof's `:=` (example in `migrate_preview_out.txt`: `theorem u (x : Nat) -- a comment with ( and :=` hashes `… := rfl`). Affected: rows 21 and 22 here, and five rows of FROZEN.json (its rows 6, 11, 13, 14 and 16, all from `MomCore.lean`; their names are in `migrate_preview_out.txt`, and their `statement` entries end at `let …`). **For those five, the proved file `MomCore_codex.lean` carries the whole frozen statement character for character**, so the verification of 4 December missed nothing in fact.

**The fix (exact code).** Replace `tools\freeze_hash.py` by `reviews\CHECK-FREEZE-ROUND2_work\freeze_hash_v2_proposed.py`, quoted here whole:
```python
"""Freeze the statements of a Lean file (step P3 of THEORY_STEP_BRIEFS.md): for every `theorem` or `lemma`,
the statement text from the keyword to just before the `:=` that opens its proof, exactly as written, and its
sha256.

    python -I -B -X utf8 freeze_hash.py <file.lean> [--json] [--v1]

The same program checks a returned proof: run it on the prover's file and compare the hashes.

Two hashes (CHECK-FREEZE-ROUND2, 6 December 2026):
  * the whole statement (default; FROZEN.json entry `sha256_full`): the statement ends at the first `:=` at
    bracket depth 0 that is not the `:=` of a `let`, `have`, `letI` or `haveI` opened at depth 0 inside the
    statement; comments and string literals are skipped while scanning (they stay in the hashed text);
  * v1 (`--v1`; FROZEN.json entry `sha256`, rows frozen before the change): the statement ends at the first
    `:=` at depth 0, whatever opened it. For a statement with a `let` this hashes only the text up to the
    let's type. Kept only so that rows frozen under it can be recomputed."""
import hashlib
import io
import json
import re
import sys

DECL = re.compile(r"(?m)^(?:theorem|lemma)\s+(\S+)")
OPEN, CLOSE = "([{⟨⦃", ")]}⟩⦄"
BINDERS = ("letI", "haveI", "let", "have")
IDCH = re.compile(r"[\w'!?₀-₉ₐ-ₜ]")


def _end_v1(text, j):
    depth = 0
    while j < len(text):
        c = text[j]
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif depth == 0 and text.startswith(":=", j):
            break
        j += 1
    return j


def _skip(text, j):
    """End of the comment or string literal that starts at j, or None."""
    if text.startswith("--", j):
        k = text.find("\n", j)
        return len(text) if k < 0 else k
    if text.startswith("/-", j):
        depth, k = 0, j
        while k < len(text):
            if text.startswith("/-", k):
                depth, k = depth + 1, k + 2
            elif text.startswith("-/", k):
                depth, k = depth - 1, k + 2
                if depth == 0:
                    return k
            else:
                k += 1
        return len(text)
    if text[j] == '"':
        k = j + 1
        while k < len(text) and text[k] != '"':
            k += 2 if text[k] == "\\" else 1
        return k + 1
    return None


def _binder_at(text, j):
    for kw in BINDERS:
        if text.startswith(kw, j):
            before = text[j - 1] if j > 0 else " "
            after = text[j + len(kw)] if j + len(kw) < len(text) else " "
            if before != "." and not IDCH.match(before) and not IDCH.match(after):
                return kw
    return None


def _end_full(text, j):
    depth, pending = 0, 0
    while j < len(text):
        k = _skip(text, j)
        if k is not None:
            j = k
            continue
        c = text[j]
        if c in OPEN:
            depth += 1
        elif c in CLOSE:
            depth -= 1
        elif depth == 0 and _binder_at(text, j):
            kw = _binder_at(text, j)
            pending += 1
            j += len(kw)
            continue
        elif depth == 0 and text.startswith(":=", j):
            if pending:
                pending -= 1
            else:
                break
        j += 1
    return j


def _statements(text, end):
    out = []
    for m in DECL.finditer(text):
        stmt = text[m.start():end(text, m.end())].rstrip()
        out.append((m.group(1), stmt, hashlib.sha256(stmt.encode("utf-8")).hexdigest()))
    return out


def statements(text):
    """The whole statement of every theorem (from 6 December 2026 on)."""
    return _statements(text, _end_full)


def statements_v1(text):
    """The cut used before 6 December 2026 (at the first depth-0 `:=`); for old rows only."""
    return _statements(text, _end_v1)


def main():
    text = io.open(sys.argv[1], encoding="utf-8").read().replace("\r\n", "\n")
    rows = statements_v1(text) if "--v1" in sys.argv else statements(text)
    if "--json" in sys.argv:
        print(json.dumps([{"name": n, "statement": s, "sha256": h} for n, s, h in rows], ensure_ascii=False, indent=1))
    else:
        for n, s, h in rows:
            print(h, n)


if __name__ == "__main__":
    main()
```
`verify_codex_lean.py` needs no change: it imports `statements`, which now compares whole statements. Equal whole statements imply equal v1 texts, so every check it made before is kept and the cut part is now covered. Tested: on all 32 FROZEN.json rows and all 44 proposed statements, `statements_v1` reproduces every stored `sha256`, and `statements` agrees with the preparer's two `sha256_full_statement` values (`migrate_preview_out.txt`).

**The migration (keeps every existing row verifiable).** In FROZEN.json and in the round-2 rows:
- keep `sha256` exactly as frozen, and name it in `_how_to_read` as the v1 hash ("recomputable with `freeze_hash.py --v1`");
- add `sha256_full` to every row (the hash a returned proof is checked against from now on);
- add `statement_full` to the five rows above (their `statement` entry stays as it is);
- fold the round-2 rows' `sha256_full_statement` and `hash_note` into `sha256_full`.

The result, for the project manager to diff and adopt, is in `FROZEN.migrated_preview.json` and `FROZEN_PROPOSED_ROUND2.migrated_preview.json` (written by `migrate_preview.py`; `plan\` untouched). The texts of section 3 should enter with `sha256_full` (equal to their `sha256`, no `let`).

Two smaller points for the tool, not changed by the fix:
- `DECL` finds only declarations at column 0 with no attribute or modifier (`@[simp] theorem`, `private theorem` are missed).
- `verify_codex_lean.py` compares `def` blocks only. The rows that freeze structures (`CollisionCandidate`, `ColourTargets`, the Geometry file) carry their own hashes, as the preparer says.

## 7. Holders (`check_holders.py`: the documents whose SPEC, derivations, drafts or scripts name each statement)

- Rows 1 to 22 and 27 to 45: every document that names the statement is the holder or comes after it, or stands in the same cycle (build order 7 to 29 is one cycle, "not ordered among themselves"). `invariant_signed_dichotomy` and `bound_needed`: held by `attr-amount-of-energy` (45), cited by `space-inertia` (50) and `units-distance-velocity` (58): OK. `select_form_colour`: `space-colour` (17) with citers 24, 25 in the same cycle and 82 later: OK. FreezeGeoDefs: named by `geometry-where-when-what` (9), `space-colour` (17), `object-geometry` (21), `object-granularity` (22), all in the one cycle: the order does not decide, and `object-geometry` as the sources have it stands. The row holds c3 of `geometry-where-when-what` too (FREEZE-GEO-DEFS line 1); the doc entry could say both.
- **Rows 23 to 26 (c3, c4, GP-3): a conflict for the project manager.** `granularity-the-grain` (6, not in the cycle) names them, and comes before `object-granularity` (22). By the brief's order the holder is `granularity-the-grain`. By SERIES-ALIGN-10 C10-6, `object-granularity`'s SPEC (line 15, 99, 119) and `granularity-the-grain`'s own SPEC H2 ("GP-3, c3, c4 stay with `object-granularity` (C10-6; S1), cited here") it is `object-granularity`. The rows follow the sources. The hash does not change either way. Also, `object-granularity`'s own c3 and c4 cards (SPEC lines 95, 96) are still the earlier forms with "Freeze: after a4", while the derivation's general cards say "Freeze: now".
- No statement is proposed twice, and none repeats a FROZEN.json row.

## 8. The gate (PROOF_GATE G3, G4; G2 and G7 where they decide a verdict)

- GENERAL: every row except row 44 (SPECIFIC: ε = ½ fixed; replaced by O1) and row 20 (an INSTANCE of row 19, kept only as an instance file).
- Row 22 is general on κ > 0 only, narrower than its theorem's class; not needed (row 21).
- Numbers that pass the number test:
  - `Space` = three distance coordinates, the author's allowed case (rows 27 to 32);
  - the 1 of a unit vector, the 2 of ℓ² and of the squares;
  - the 2 and arccos of the tick rows, produced by the mathematics.
- No row singles out a place (G4). No row uses L.
- G2 or G7 failures: rows 3, 22, 23 (section 2). Row 38 is optional under its card's own G2 note.
- No SPECIFIC row stands where a general one is owed once row 44 is replaced.

## 9. What the sources place with these cards that no row carries (for the project manager's list)

- C3-X (f″): section 3.8 (the sources put it in this freeze).
- C3 (c), on which C3-X's closing clause rests; and the converse half of `invariant_one_side`, which DERIVE-ENERGY-C3 section 6 states as a strengthening. Neither is in the preparer's brief. C3 (a), (b), (e), (f), (g), C3-T and A3M-X (a), (c) are "Freeze: yes" in the derivation and not proposed (preparer's section 4 item 5).
- `phase_sources` and `fusion_totals_test`: the fusion derivation names them for the freeze "as drafted" (lines 239, 241, 283). `fusion_totals_test` is an instance of `collapse-decay`'s D-2.
- TK-8 (`least_step_attained`, `continuous_pure_pairing`, `least_step_strict`): in the tick derivation's freeze line. Compiled here, standard axioms, but its statement was not read against its card by this check.
- c3's electric `ModalState` instance: a composition with `mode_bound_eq_iff`, not a substitution, asked by the card's pseudo code.
- 4.9's "at most N(E/σ)" for c4: it follows from row 25's first conjunct; not stated.
- The angle (2.4): words only (3.2).

## 10. For the project manager: what to merge

1. **As proposed (34):** rows 1, 2, 4 to 14, 16 to 18, 20, 21, 24, 25, 29, 30, 33 to 43, 45.
   - Row 21 enters with `sha256_full`.
   - Row 20 enters as an instance file.
   - Row 7: rename the draft's same-named declaration when it is re-based.
   - Row 1: the name or docstring choice of correction 16.
2. **With the texts of section 3 (8):** rows 15, 19 (the Lean unchanged; the (2.4) words beside it), 26, 27, 28, 31, 32, and 44 (replaced by `closed_cycle_lattice_loop`; tell the author about the specific row it replaces).
3. **Add:** C3-X (f″) `c3x_f_fails_below` (3.8), held by `attr-amount-of-energy`.
4. **Do not merge:** rows 3, 22, 23 (G2/G7), unless kept at the card's letter by your decision; each is true and proved.
5. **Hash tool:** adopt `freeze_hash_v2_proposed.py` as `tools\freeze_hash.py` and the migration of section 6 (`FROZEN.migrated_preview.json`, `FROZEN_PROPOSED_ROUND2.migrated_preview.json`).
6. **Decide:** the holder of c3, c4, GP-3 (section 7); G7 for GP-3's number while U-iv states it; row 38 by calls or as a row.

## 11. Physics items 7 to 9

- No premise was changed, added or dropped: every row stays mathematics on the named hypotheses its premise column lists (the preparer's section 3 and 10, unchanged).
- Nothing was weakened. Every changed text is at least as strong as the row it replaces, which follows from it (each shown in Lean).
- Rows 3, 22 and 23 are not weakenings either: each is given in full by another result, and the reason is G2 or G7.
- The one place left below the sources is row 19's angle (2.4), which no one has stated in Lean. It goes beside the row in words, as correction 10 asks.
- Unreviewed laws and imports the rows rest on: as the preparer's section 10 lists them, unchanged.
