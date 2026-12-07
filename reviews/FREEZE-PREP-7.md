# FREEZE-PREP-7: the proposed freeze of the HOLD-P, HOLD-A and HOLD-G re-gates and of three register gaps, for the project manager's decision

**State:** DONE, Sunday 6 December 2026, 22:35 to 23:16 PST (by `date`), on the 2026 Laptop. Model opus. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE whole, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template by its parts); GR_PROMPT.md read (R585 uses A3.2 and `moving_observer_reads`; R266, R281 sit in the gr root); PHYSICS_RULES.md (items 7 to 14, also handed at the start); `specs\PRE_PROOF_GATE.md` whole. NEXT: the independent check (CHECK-FREEZE-7) of the 59 texts of `plan\FROZEN_PROPOSED_ROUND7.json`, then the project manager's merge. Model followed: FREEZE-PREP-6 (method, row form, step scripts) with what CHECK-FREEZE-6 corrected in it (a context for every row's module; unused hypotheses named; every placement's edit tested where a clash was possible; logs written only into the scratch folders). **Nothing edited** outside my two folders and the scratch folders: `plan\FROZEN.json`, every card, every derivation, every SPEC, the register and every root file are unchanged. No `lake build`; nothing written in `LEAN\patterns\` or `LEAN\gemini\` (checked: no log or file of mine in either root); each scratch run waited until no other `lean.exe` or `lake.exe` ran (other agents built all evening; my runs waited for them); no sub-agents; no Codex; nothing pushed; no Downloads folder; no recursive search from the home folder or a drive root (the by-name search walks the two Lean roots only, `.lake` excluded); Python as `python -I -B -X utf8`. Read: about 600 kB (the three checks and three fix hand-backs, REGISTER-ALIGN-1, the sixteen cards, DERIVE-REST-AXES sections 0 to 4, DERIVE-WINDOW-T and CHECK-WINDOW-T by their gate lines, the scratch Lean of the three fixes, the placed modules by their headers and the lines used).

## 0. In brief

- **60 rows proposed** in `plan\FROZEN_PROPOSED_ROUND7.json` (copy: `reviews\FREEZE-PREP-7_work\rows.json`): **59 statements** and **1 holder decision**.
  - By kind: **PLACE 53** (proved in scratch, the proof on file to place; 47 of them checked by CHECK-HOLD-P/-A/-G, 6 owe their check: section 7), **WRITE 6** (Lean statement elaborated with `sorry`), **HOLDER 1** (space-charge c5).
  - By root: **ROOT-L 55** (53 PLACE, 2 WRITE) plus the holder; **ROOT-G 4** (WRITE: R266 ×2, R281 ×2).
  - By class: **GENERAL 50**, **INSTANCE 9** (each named with the general row it is an instance of; section 8 item 2).
  - **Held inside the proposal: 1** (`clock_rate_exists`, R266 (a), `do_not_freeze: true`, as the brief asks).
- **Every text elaborates** (17 scratch files, exit 0, 0 errors; section 6). Every hash recomputes, by `freeze_hash.py`'s functions and again by `tools\freeze_hash.py` run as a program (`--json`, `--v1`): 59 of 59 equal. 92 copied statements are SAME TEXT as their sources (the checkers' and fixers' files).
- **R585's `turn_law` has its Lean statement now** (section 3.3): written from DERIVE-REST-AXES TA-5, COMPAT-P labelled UNTRACED in its docstring, **compiled: it elaborates (exit 0, one `sorry`, the statement itself)**. Not proved.
- **R675 `window_on_shared_ticks`: re-gated, HOLD on check 3** (no SPEC or page line carries WT-5); not proposed (section 5).
- **Written new and proved here:** R526 (ii) `forward_inverse`, R900's countable `uniform_turning_receiver_readings` (standard axioms, no `sorry`); their checks are owed.
- **Not included, by the brief:** SO1, SO2.

## 1. The files

- `plan\FROZEN_PROPOSED_ROUND7.json`: the 60 rows under a `_how_to_read`. Each row: `name`, `kind`, `proposal` (the brief's item), `register_row`, `statement`, `sha256` (v1), `sha256_full`, `root`, `module`, `module_path`, `card`, `card_file`, `doc`, `cited_by`, `derivation`, `check`, `claim_carried`, `state`, `file_frozen`, `file_line`, `parse_check` (log, root, run time, exit, errors, `sorry` warnings, the axioms printed, `proved_here`), `general_or_specific`, `gate`, `premises`, `g2_by_name` (FROZEN.json and both roots, at run time), and where they apply `definitions` (each block's text and own sha256, with its `g2_by_name`), `context`, `instance_of`, `context_check`, `fixed_in_this_freeze`, `told_rule9`, `do_not_freeze`, `g7_note`.
- `reviews\FREEZE-PREP-7_work\`: `step0_survey.py` (every theorem of the fixes' scratch files, with `sorry` flags), `step1_assemble.py` (the scratch files from byte copies, each change an exact replacement that must match a stated number of times; `assemble_out.json`), `step2_rows.py` (the rows; hashes by `freeze_hash.py`'s own functions, imported by path; the by-name search; the definition checks; `--write` writes the proposal, `rows.json`, `checks.json`, `step2_out.txt`), `not_proposed.json` (every statement left out, with its reason, and R675's eight checks), `src\` (the new texts: `R585_turn_law.lean`, `R524_registered_sector.lean`, `R526_forward_inverse.lean`, `R900_readings.lean`, `R286_context.lean`, `R675_window.lean`), `cards\R585_turn_law_addition.md` (the draft of `turn_law`'s Lean text for the card, on your word, since no card is edited here).
- Scratch, ROOT-L, `LEAN\patterns_codex2\freeze_prep_7\` (compiled with `lake -d LEAN/patterns env lean`): `FP7_R488`, `FP7_R524`, `FP7_R526`, `FP7_R723`, `FP7_R554`, `FP7_R581`, `FP7_R581_ctx`, `FP7_R585`, `FP7_R592`, `FP7_StepTime`, `FP7_WWW`, `FP7_WWW_ctx`, `FP7_R900`, `FP7_R545`, `FP7_R675` (`.lean` and `.log`), `run_one.sh`.
- Scratch, ROOT-G, `LEAN\gemini_scratch\freeze_prep_7\` (compiled with `lake -d LEAN/gemini env lean`): `FP7_R266`, `FP7_R281`, `run_one.sh`. Its first two runs failed before Lean started ("no default toolchain": elan reads the toolchain from the working folder); the script now runs from the patterns_codex2 scratch folder, whose `lean-toolchain` is the gemini root's (both `leanprover/lean4:v4.37.0-rc1`, read), and writes its log by absolute path into the gemini scratch folder. No file was written in the gemini root.

## 2. Item 1: the four HOLD-P cards (CHECK-HOLD-P section 8: re-gate GO for all four)

| Row | Statements (sha256_full, first 16) | Kind | Class | Proposed module |
|---|---|---|---|---|
| R488 | `joint_admits_iff` 625aaf1137ed1389, `constant_admits_all_iff` eb68e34fdc6dadf3, `constant_excluded` 6619acb701a7a44c, `one_space_differs_excluded` 6e028a27d9f727a1 | PLACE | GENERAL | `Patterns/Stage1/SpaceColour.lean` (+ `import CollapseFromObservation.DomainReadings`) |
| R488 | `parity_excludes_constant` 9d44d69aab258e46, `unit_rest_admits_one` 54c1dea997401c4c | PLACE | INSTANCE (of `one_space_differs_excluded`; of `constant_admits_all_iff` and `joint_admits_iff`) | the same |
| R524 | `loop_J_power` 9b0ab29109757f47 | PLACE | GENERAL (every σ with σ² = 1) | `Patterns/Analysis/Variation.lean`, beside `colour_J_power` (the card's home) |
| R524 | `one_profile_reading_zero` 428c4328d5ec429f, `registered_effort_identity` e971600cb77f6f4c, `efforts_balance_general` 68503e7f5016a047, `forced_pair_turn_rate` 2e557367d79ce268 | PLACE | GENERAL | `Patterns/Stage1/SpaceChargeCoupling.lean` (new with R523) |
| R524 | `free_pair_turn_rate` 35af39ccd7333aee, `eqp4_efforts_balance` 863464c0af466a44 (v1 aaccc128bdbee702: depth-0 `let`s), `eqp4_tau_a_is_derivative` d5b50d5b4da322a8 | PLACE | INSTANCE | the same |
| R524 | `registered_sector` (i) to (iii) 5482ed879055ae3a | **WRITE** | GENERAL | the same |
| R526 | `forward_monomial` a689215f1450d554, `ecExp_is_ecDesign` 7fcf6a8e0fe80bd7, `display_fibre_iff` e748768c440ae9ca, `display_equation_iff` f23d2a6755552687, `display_second_derivative` 5025bf6e9c7e9b1f, `display_energy` c01b79907a017d42, `display_rows_rank` 769ae8d55135cb86, `display_rows_kernel` 39b10d61cb13c990, `omega_row_in_span` 0a2a797bd134c4a5, `forward_rows_rank4` 3bf2ba09767f9fbf, `source_envelope_change` b75aae84641e47c0 | PLACE | GENERAL | `Patterns/Stage1/SpaceChargeCoupling.lean` (+ `import Patterns.Finite.Ranks`) |
| R526 | `forward_inverse` (ii) 7867aad84626d8db | PLACE (written and proved here; check owed) | GENERAL | the same |
| R723 | `hadd_run_shares` 8aaca6a7c297676f, `hadd_run_readings` 43d59e5f70d3a982, `hadd_run_exists` 544694cfda7db186, `nucleon_keeps_iff` d8771ab3eb612b30 | PLACE | GENERAL | `Patterns/Stage1/QuarkDown.lean` (new, beside QuarkUp.lean; `import Quarks.Core.Premises`) |
| R723 | `delta_class_qd_set` 03951ba60557d81a, `delta_class_qd_set_hadd` f101a2391859be8b, `delta_nucleon_keeps_iff` 9745a0ae7c9ae054, `kept_iff` 18123e17728da5f9 | PLACE | INSTANCE (the observed inputs substituted: BNC-E01's Δ readings, AN-8's P = 1) | the same |

- **R524: `loop_J_power` is the general statement, `colour_J_power` its instance.** `colour_J_power` (Patterns/Analysis/Variation.lean:1050, in the library, no FROZEN row) is σ = −1, and K_E's clause σ = +1 (M := κ_E, ν := c_E/R_E): both are one-line calls in `FP7_R524.lean`'s two `example`s (the checker's). After placement its proof becomes the call, its docstring "Instance of loop_J_power", and the pages that cite it cite the general one (C524-9, PROOF_GATE point 9).
- **R524 `registered_sector` (i) to (iii), written here.** No Lean text of (i) to (iii) was on file (the gate: "may be written now"; SPEC e2: "Freeze: (i) to (iii) yes"). Written from the card's Output and C524-4's first class (the library's `Field`; finite-energy data stay with the modal form `forced_pair_turn_rate`): z = ⟨h_r, w⟩ has ż = ⟨h_r, w_t⟩ and κ(z̈ + (nν)²z) = F; w_⊥ = w − h_r z has zero overlap and is free; H_E[w] = H_E[h_r z] + H_E[w_⊥] at every instant; every continuous wave of zero overlap leaves z, and every function of z (C, U, F_z), unchanged. Four definitions frozen with it (`regProfile`, `regProfileDeriv`, `profOverlap`, `kEnergyAt`: the library's inline forms of `Spectra.profile_overlap` and `profile_normalization`, named once; the names clash with nothing the module opens: the library's `Variation.waveEnergy` and Round2's `ovl` are other objects, and `kEnergyAt`'s docstring says how it is `waveEnergy` on a Trial). The card's "F continuous" is not asked (not needed: stronger). The card's steps 1 to 6 are the docstring, word for word. Gate: GO (LIKELY), the eight checks in the row.
- **R526 (ii) `forward_inverse`, written and proved here** (`field_simp` on the five readings, the card's step 3): R_E = 𝒟/(2π), c_E = R_E ω_n/n, κ_E = 2H_E/(ω_n²A²), η = 2π/Δz, g = F_z(0)/(Kη) with the checker's `forward` (K = −q q_s λ C, so this is the card's g = −F_z(0)/(q q_s λ C η)).
- **The modal and EQP4 statements of R524** are the deriver's (`hold_derive_p\RegisteredSector.lean`, byte copies); CHECK-HOLD-P recomputed their mathematics by script but did not compile them: compiled here, standard axioms; the reading of their Lean proofs is owed (section 7).
- **Not rows:** the deriver's one-mark `efforts_balance_general`, its `one_profile_reading_zero` and `periodic_J_power` (superseded by the checker's general forms); the cone ν|J_k| ≤ E_k, which the card's step 12 takes from `modal_bound` (Quarks/Down/Electric.lean:112, on file; coefficient 1, the κ form by scaling: a G2 note, no row). Each in `not_proposed.json`.

## 3. Item 2: the four HOLD-A cards (CHECK-HOLD-A section 9: re-gate GO for all four)

### 3.1 The rows

| Row | Statements (sha256_full, first 16) | Kind | Class | Module |
|---|---|---|---|---|
| R554 | `exc_third_centre` ef72199692c08cdf | PLACE | GENERAL | `Patterns/Stage1/AttrExclusion.lean` |
| R581 | `mirror_lift_group` 34f8a1491909270d, `sq_eq_one_iff_of_det_one` edb212d9d6cdf61f, `winding_kept` c9e178dca3b9deb8, `bloch_su2` ac2a58b65ef44901, `rot_det` 019e75acb18799fb, `bloch_phase` 2b28b317de4a8f4c, `mirror_reading` 979e91a7b717b187, `mirror_reading_O3` f7eb0e8b165294cf | PLACE | GENERAL (COVER carried as `hcov`) | `Patterns/Stage1/AttrHandedness.lean` |
| R585 | `rest_axes_transport` b55d554dd73550f4, `spin_transport_kept` d8829125f3329113 | PLACE (the checker's proofs) | GENERAL | `Patterns/Stage1/AttrMagnetism.lean` |
| R585 | **`turn_law` 70e71d3edb5daaa5** | **WRITE** | GENERAL | the same |
| R592 | `orbital_slope` 71c8793c84ddd959 | PLACE | GENERAL (three distance coordinates, the allowed case) | the same |

### 3.2 Found in placing them

- **R581's `bloch` is already placed** in `Patterns/Stage1/AttrHandedness.lean:77` with the same text after the docstring (checked by script). The rows use the placed one; only `su2` and `rot` are new definitions. The eight statements were compiled inside `namespace Stage1.AttrHandedness` with the module's opens (`FP7_R581_ctx.lean`, character for character, `sorry`: exit 0), so `bloch` resolves to the placed one and nothing clashes.
- The checkers' tests are not rows: `exc_equal_degree` (R554), the half-turn counterexample and its steps (R581), as CHECK-HOLD-A's G8 says.

### 3.3 R585 `turn_law`: the Lean text written from the derivation

From DERIVE-REST-AXES TA-5 ("For every C¹ frame Λ(τ) with Λᵀ g Λ = η and Λ (C, 0, 0, 0) = U, write s = Λ (0, σ). Then σ′ = W σ, W = −(Λ⁻¹ DΛ)_ss + κ (Λ⁻¹ F Λ)_ss … both are skew"), in the components form of `rest_axes_transport` (the checker's `bil`, `app`), every number n of distance coordinates (index 0 the time coordinate), the transport of s TA-3's word for word:

```lean
theorem turn_law (C : ℝ) (I : Set ℝ) (hI : IsOpen I)
    (g g' Γ : ℝ → Fin (n + 1) → Fin (n + 1) → ℝ)
    (hg : ∀ τ ∈ I, HasDerivAt g (g' τ) τ)
    (hcomp : ∀ τ ∈ I, ∀ a b, g' τ a b = ∑ c, (Γ τ c a * g τ c b + g τ a c * Γ τ c b))
    (Λ Λ' : ℝ → Fin (n + 1) → Fin (n + 1) → ℝ) (hΛ : ∀ τ ∈ I, HasDerivAt Λ (Λ' τ) τ)
    (hframe : ∀ τ ∈ I, (Matrix.of (Λ τ))ᵀ * Matrix.of (g τ) * Matrix.of (Λ τ) = etaForm n)
    (U A : ℝ → Fin (n + 1) → ℝ) (hΛU : ∀ τ ∈ I, app (Λ τ) (Matrix.vecCons C 0) = U τ)
    (F : ℝ → Fin (n + 1) → Fin (n + 1) → ℝ)
    (hF : ∀ τ ∈ I, ∀ X Y, bil (g τ) X (app (F τ) Y) = -bil (g τ) (app (F τ) X) Y)
    (κ : ℝ) (s : ℝ → Fin (n + 1) → ℝ)
    (hs : ∀ τ ∈ I, HasDerivAt s ((bil (g τ) (A τ) (s τ) / C ^ 2) • U τ +
      κ • (app (F τ) (s τ) + (bil (g τ) (U τ) (app (F τ) (s τ)) / C ^ 2) • U τ) -
        app (Γ τ) (s τ)) τ)
    (σ : ℝ → Fin n → ℝ) (hsσ : ∀ τ ∈ I, s τ = app (Λ τ) (Matrix.vecCons 0 (σ τ))) :
    ∀ τ ∈ I,
      (∀ i : Fin n, HasDerivAt (fun t => σ t i)
        (∑ j : Fin n, (-frameTurn (Λ τ) (Λ' τ) (Γ τ) + κ • frameSetting (Λ τ) (F τ)) i.succ j.succ *
          σ τ j) τ) ∧
      (∀ i j : Fin n, frameTurn (Λ τ) (Λ' τ) (Γ τ) i.succ j.succ =
        -frameTurn (Λ τ) (Λ' τ) (Γ τ) j.succ i.succ) ∧
      (∀ i j : Fin n, frameSetting (Λ τ) (F τ) i.succ j.succ =
        -frameSetting (Λ τ) (F τ) j.succ i.succ)
```

with three definitions frozen with it: `etaForm k` = diag(−1, 1, …, 1) on `Fin (k + 1)`, `frameTurn L L' Γ = (of L)⁻¹ * (of L' + of Γ * of L)` (Λ⁻¹ DΛ), `frameSetting L F = (of L)⁻¹ * of F * of L` (Λ⁻¹ F Λ).

- **Compiled, plainly:** `FP7_R585.lean`, `lake env lean` from the patterns root, 22:51:46 to 22:51:56 PST: **exit 0, 0 errors, one `sorry` warning (this statement); `#print axioms turn_law` shows `sorryAx`. It elaborates; it is NOT proved.** The proof is the Lean writer's (LIKELY, size M; the route, from the derivation's section 4, is in the docstring: Λ⁻¹ = η Λᵀ g by `hframe`, so σ = η Λᵀ g s is differentiable; Λ⁻¹U = C e₀ removes the multiples of U; the zero derivative of Λᵀ g Λ on the open I with `hcomp` gives Mᵀη + ηM = 0; `hF` gives ηN + Nᵀη = 0). The derivation's exact checks (B4: W skew to 1.2 × 10⁻²⁵, σ against Λ⁻¹ s to 3.4 × 10⁻¹⁴) were read, not rerun.
- **COMPAT-P stays UNTRACED, in the docstring:** "COMPAT (`hcomp`) is a hypothesis of the class, carried in the statement; its reading as the comparison of readings between neighbouring platform observers where the clock rates and rulers vary is COMPAT-P, UNTRACED (not derived on file; it is the metric-compatibility half of general relativity's Levi-Civita premise) [Fix R585-1]". P8 (κ, every κ) and T1 are named there too.
- **Told (physics item 9): wider than TA-5's words**, in three named ways the statement does not use: no symmetry of g, no C ≠ 0, every n; σ's derivative is a conclusion (it follows from σ = η Λᵀ g s), not a hypothesis. Nothing narrower.
- **Gate (eight checks, in the row): GO.** 4: by name none in FROZEN.json or either root; catalog, three searches ("σ′ = W σ with W the space block…", "turn law of the carried axes on every path…", "transport of a spin in a frame with compatible comparison…"): nearest GEO-S-5, DERIVE-HAND-C4's L-1e, SPEC attr-magnetism M3; none states it. 6: the card's steps 6 and 7 are the docstring; the card's Output gets this Lean text on your word (`cards\R585_turn_law_addition.md`).

## 4. Item 3: the HOLD-G re-gates (CHECK-HOLD-G section 7)

| Row | Statement (sha256_full, first 16) | Root, module | Kind | Verdict here |
|---|---|---|---|---|
| R266 (b) | `clock_class_needs_continuous_density` a47664418090845e | ROOT-G, `Proofs/General/ClockExists.lean` (new) | WRITE | **GO** (POSSIBLE) |
| R266 (a) | `clock_rate_exists` bad775c75a22eaf9 (its "∃!" restated: a continuous solution exists; any two agree at almost every place) | the same | WRITE | **HOLD, `do_not_freeze`**: Mathlib gap L (D^{1,2} with weak gradients, truncation, De Giorgi–Nash–Moser, Harnack) |
| R281 (a) | `span_every_direction` f52a17ece75a9c04 | ROOT-G, `Proofs/General/Span.lean` (new) | WRITE | **GO** (POSSIBLE) |
| R281 (b) | `span_confined_two_parts` 4d7f2f0846302563 | the same | WRITE | **GO** (LIKELY) |
| R282 | `nearest_of_time_invariant_options` 1234e49856e940c8 (general), `nearest_common_frequency_no_time_part` 3e7e611628746d10 (its call; the general counterexample) | ROOT-L, `Patterns/Stage1/GranularityTheGrainChains.lean` (round 6's module for the doc) | PLACE | **GO** in its general form |
| R282 (b) | `time_part_bound` a48046a41054e463 | the same | PLACE | **GO**; ONE-LINE from `ms25_strict`: freeze only if a page states it (G7) |
| R286 | `excludes_iff_oneSupport` 02ccbb9d91a1d3e7 | ROOT-L, `Patterns/Stage1/GeometryWhereWhenWhat.lean` | PLACE | **GO**: the iff chosen over W3 (stronger: W3 is its "if" composed with `oneSupport_of_two_shares`) |
| R286 W2 | `definitions_alone_do_not_exclude_general` 87b51e07fa4834e1 | the same | PLACE | **REWRITE done**: every finite index, every k ≠ l, either test; freeze only if the page keeps "and not otherwise" (G7) |

- R266 and R281 compile in the gemini root (exit 0, the two `sorry` warnings each, as the check states them). Their definitions (`HasWeakGrad`, `InD12`, `WeakSol`; `eps`, `vel`, `shell`) go with the rows; no clash in ROOT-G.
- **R286 on the placed definitions.** The checker proved the two statements on byte copies of c3's definitions (each SAME TEXT as `Patterns/Stage1/FreezeGeoDefs.lean`, checked) and of WITHIN-OWN's `OneSupport`, `OwnHistories` (the same bodies as the placed ones in `GeometryWhereWhenWhat.lean`, whose binders take `dens` by `variable`, checked). `FP7_WWW_ctx.lean` states both texts, character for character, on the PLACED definitions (`import Patterns.Stage1.FreezeGeoDefs`, `Patterns.Stage1.GeometryWhereWhenWhat`): exit 0. `WithinOwnWhole` (WITHIN-OWN on c3's `Whole`; DeriveApart line 475) is a **new definition** frozen with the iff's row: the frozen WITHIN-OWN row's `WithinOwnW` is on `Decay.Complete`, not on c3's `Whole`.
- R282's members (`standing_facts`, `standing_facts_pos`) and the checker's `nearest_with_both_comparisons` (on its form `crossPairing`, UNTRACED) are not rows (`not_proposed.json`).

## 5. Item 4: the register gaps; item 5: R675

- **R900 `uniform_turning_receiver_readings`, countable** (5ce02525afcc…; PLACE, check owed): SPEC e1 (ii), (iv) to (vii) in R523's frozen class, beside R523 in `Patterns/Stage1/SpaceChargeCoupling.lean`, on R523's nine frozen definitions (byte for byte, checked). **Proved here**, standard axioms; the draft's finite form is its instance (an `example`, `tsum_fintype`). Choice B as for R523: the shares in (vi) and the modes in (vii) are asked to be `Summable` (the class of finite J_Q); **the proof does not use them** (named; choice A, without them, is true and stronger: yours, as for R523).
- **R545 (i), (ii) `antisymmetric_repeated_zero`** (fa12da178af89e40; PLACE): the source's text without (iii), byte for byte, with `antisymmetricProjection` (SAME TEXT); the source's proof of (i), (ii), unchanged; checked by CHECK-DRAFT-ATTR-EXCLUSION row 1; GENERAL (every n slots, every space); beside `antisymmetric_norm_gram` in section C6 of `Patterns/Stage1/AttrExclusion.lean`.
- **space-charge c5, the one holder (HOLDER row):** PureMath's placed FROZEN rows [1] `coord_eq_of_sum_rows`, [2] `exists_agree_ne_of_dual`, [3] `coord_fixed_iff_mem_span` (`Patterns/Math/SpaceChargeMath.lean`). Spaces/Common.lean's `fixed_of_rowspan`, `needed_of_dual` are their ℝ applications; Pilot's `coord_fixed_of_combination` is an instance of row [1] (A = the rows of nonzero weight): the SPEC's citation (c5, F4) moves to row [1]. Pilot's `row_needed` (a partner that differs on the dropped row's own reading) is a different statement, not an instance of row [2] by substitution, and is cards A.121 to A.123's step, not c5's content: not a second holder. No Lean changes.
- **R675 `window_on_shared_ticks`: HOLD, not proposed.** The eight checks (`not_proposed.json`): 1 PASS, 2 PASS, **3 HOLD** (WT-5 is a derivation's claim; no SPEC or page line carries it: searched every docs `.md` and every TR `.json`, `.md`, `.html` for "WT-5", "window_on_shared_ticks", "within one tick", only DERIVE-WINDOW-T, CHECK-WINDOW-T and the card; R675 is in no minimum-chain audit; CHECK-WINDOW-T point 7 and [Fix C19]: "HOLD until the controller places the claim"), 4 PASS, 5 PASS, 6 PASS, 7 LIKELY (its card's text elaborates: `FP7_R675.lean`, exit 0, one `sorry`), 8 PASS. It waits on the claim's placement on a page or SPEC.

## 6. Elaboration (scratch only)

| File | Root | What | Run (PST) | Exit | Errors | `sorry` |
|---|---|---|---|---|---|---|
| FP7_R488 | patterns | R488, 6 rows (copy of FixR488) | 22:54:30–22:54:40 | 0 | 0 | 0 |
| FP7_R524 | patterns | R524, 8 PLACE rows + `registered_sector` | 23:10:45–23:10:53 | 0 | 0 | 1 |
| FP7_R526 | patterns | R526, 11 rows + `forward_inverse` (proved) | 23:10:54–23:11:06 | 0 | 0 | 0 |
| FP7_R723 | patterns | R723, 8 rows | 22:56:37–22:56:48 | 0 | 0 | 0 |
| FP7_R554 | patterns | R554 | 22:57:39–22:57:49 | 0 | 0 | 0 |
| FP7_R581 / _ctx | patterns | R581, 8 rows; the same in the module's context | 22:57:50–22:58:00 / 23:11:07–23:11:17 | 0 / 0 | 0 / 0 | 0 / 8 |
| FP7_R585 | patterns | R585, 2 rows + `turn_law` | 22:51:46–22:51:56 | 0 | 0 | 1 |
| FP7_R592 | patterns | R592 | 22:58:01–22:58:11 | 0 | 0 | 0 |
| FP7_StepTime | patterns | R282, 3 rows | 22:58:12–22:58:21 | 0 | 0 | 0 |
| FP7_WWW / _ctx | patterns | R286, 2 rows; the same on the placed definitions | 22:58:22–22:58:30 / 22:53:52–22:54:01 | 0 / 0 | 0 / 0 | 0 / 2 |
| FP7_R900 | patterns | R900 (proved) | 22:52:11–22:52:21 | 0 | 0 | 0 |
| FP7_R545 | patterns | R545 (i), (ii) | 22:53:42–22:53:52 | 0 | 0 | 0 |
| FP7_R675 | patterns | R675 (not proposed) | 22:54:02–22:54:11 | 0 | 0 | 1 |
| FP7_R266 | gemini | R266 (a), (b) | 22:59:00–22:59:13 | 0 | 0 | 2 |
| FP7_R281 | gemini | R281 (a), (b) | 22:59:14–22:59:26 | 0 | 0 | 2 |

Every proved row prints `propext`, `Classical.choice`, `Quot.sound` only, except `mirror_lift_group` (`propext`) and `winding_kept` (none). The copies differ from their sources only in the namespace, one comment line and the statements added (92 statements SAME TEXT).

## 7. For the project manager (nothing changed here)

1. **Six PLACE rows owe their independent check** (PRE_PROOF_GATE check A; CHECK-FREEZE-7 can be it): `forward_inverse`, `uniform_turning_receiver_readings` (my proofs), and `forced_pair_turn_rate`, `free_pair_turn_rate`, `eqp4_efforts_balance`, `eqp4_tau_a_is_derivative` (the deriver's Lean; CHECK-HOLD-P checked their mathematics by script only).
2. **Nine INSTANCE rows** (R488 ×2, R524 ×3, R723 ×4). The card lists them as outputs and the checks re-gated them GO. THEORY_COMMON §4 (the author, 4 December) allows an instance only as a call of the general proof: the writer proves `unit_rest_admits_one`, `eqp4_efforts_balance`, `eqp4_tau_a_is_derivative`, `delta_class_qd_set`, `kept_iff` as calls (today some are direct proofs), with "Instance of" docstrings. R723's four carry measured inputs: freeze them or keep only the general rows, as you decide.
3. **Two G7-conditional rows:** `time_part_bound` (only if a page states the bound) and `definitions_alone_do_not_exclude_general` (only if the page keeps "and not otherwise").
4. **R900:** choice B (Summable kept, as your R523 decision) or A (dropped; stronger, true).
5. **turn_law into the card** on your word (`cards\R585_turn_law_addition.md`).
6. **colour_J_power** becomes `loop_J_power`'s instance; its five citing places change (C524-9).
7. **Modules:** I chose the docs' Stage1 modules where the cards name another home (R488, R526, R723, R282: each row says the card's option). `Patterns/Stage1/SpaceChargeCoupling.lean` (new) then imports R523's three plus `Patterns.Analysis.Variation` and `Patterns.Finite.Ranks`. `loop_J_power` goes into `Patterns/Analysis/Variation.lean` (a library file).
8. **R581's `bloch`** is the placed one; the writer declares only `su2`, `rot`.
9. **R286's `WithinOwnWhole`** is new (the frozen `WithinOwnW` is on `Complete`); the module needs `import Patterns.Stage1.FreezeGeoDefs`.
10. **R675** waits on a page or SPEC line for WT-5.
11. **c5:** the SPEC's citation and register row R888's note change on your word.

## 8. Premises, laws, physics items 8, 9, 12

- **Premise table** (each carried as a hypothesis or a definition, with its source's label; every row's `premises` field): R488: D-JOINT (DEFINITION, EP-12), PRODUCT-RETURN, T1/T2/T3 (UNTRACED), OTHERS-EQUAL, OTHERS-ONE (hypotheses), B (IMPORT); R524, R526: EQP2 to EQP4 (UNTRACED), the canonical evolution (IMPORT), EQP5 (UNTRACED, the efforts' reading); R723: H-ADD, NUCLEON-ADD (UNTRACED), BNC-E01, AN-8 (OBSERVED) in the instances; R554: EX-P05, M1 (UNTRACED, readings only); R581: P13 (a), (b), P4 (UNTRACED), COVER (`hcov`, mathematics); R585: COMPAT (hypothesis), COMPAT-P (UNTRACED, the a2 reading), P8, T1 (UNTRACED); R592: P7, IP3, BIND (UNTRACED), ACTION (IMPORT); R266: law (P) as the equation (DERIVED in Document 6 on H-P, HINT; L5 OBSERVED), A3.1, A3.2; R281: SA-5 (IMPORT reduced), A3.1, A3.4 with D7, COL-OPEN (hypothesis, new against Document 5's COL); R282: NEAREST (registry 2.2), A4 at η, SUCC-OPT (reading (a) HINT msg_1489; "exactly the options" UNTRACED), CB-INSIDE (UNTRACED); R286: ONE-SUPPORT (UNTRACED, GEO-X-11), WITHIN-OWN, dens NOT FIXED; R900: as R523; R545: EX-P05, EX-P06 (readings only). **Laws introduced: none. Unreviewed laws or imports a proposal here rests on: none of mine** (each rests on the mathematics and the scratch runs; the premises above are the statements' hypotheses or readings, labelled by their sources).
- **Item 8.** `turn_law` and `rest_axes_transport`: they hold for every comparison that keeps the form; the premise of general relativity touched is the Levi-Civita premise (one comparison, metric-compatible and torsion-free, is the physical one). Its compatibility half is COMPAT-P, UNTRACED here; with the comparison by conversion through one observer's units the relations are not kept (DERIVE-REST-AXES B3). Shown: TA-0 to TA-5 for every compatible Γ. Not yet shown: which comparison the theory's readings use where clock rates and rulers vary. The burden is on the premise that it is the Levi-Civita one. R266 (b): the row's clause "a clock rate of two continuous derivatives for every arrangement" fails wherever the density read jumps; (a) is held. R281: Document 5's at-once circumstance, on SA-5 and COL-OPEN. R592: no premise of general relativity tested (N2). The rest: none. No causal boundary placed, no one number carried for the amount of energy between observers, no approximation.
- **Item 9 (told).** Weakened: nothing. Wider than the texts they come from: `turn_law` (three named ways), `registered_sector` (F not asked continuous), R286 (the iff in W3's place; W2 to every index), R900 (countable). Hypotheses kept that truth does not need, named: R900's three `Summable`. Narrowings carried from the checks, not made here: C524-4 (the class of R524 (i) to (iii)).
- **Item 12.** G3, G4 read on all 59: no special place; the numbers are the mathematics' (2π, √2, σ² = 1, the signature −1, 1 of one time coordinate, five constants of the Form, n = 2 and P = 0 as SPAN-G's exception) or the allowed three distance coordinates; the 9 instances are named as such.
- **Words:** WORDS.md held; nothing here says the internal spaces are orthogonal or that they are not.

## 9. For the author

Nothing is asked.

## 10. For Codex (the division's test)

After the freeze, the proofs of `registered_sector`, `turn_law`, `clock_class_needs_continuous_density`, `span_every_direction` and `span_confined_two_parts` are mathematics on frozen statements with every physical premise a hypothesis; `turn_law` and the two R281 statements touch general relativity's premises in their reading (item 8), so by the division they are Claude's unless you decide that the frozen statement alone settles it.

## 11. Tokens

About 300,000 (an estimate; the harness's figure is not visible to this agent).
