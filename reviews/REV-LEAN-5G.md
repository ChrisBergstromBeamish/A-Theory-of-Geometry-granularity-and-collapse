STATE (Sun 6 Dec 2026, 19:00 PST by `date`): DONE. GR_PROMPT.md read; PROOF_GATE.md read; the physics rules 7 to 14 (handed by the harness) read. Every section written; the 11 modules compiled by the reviewer, the witnesses compiled, the corrections program checked on scratch copies (section 6).

# REV-LEAN-5G: the independent review of LEAN-WRITER-5G's 11 new modules (ROOT-G part 1, 30 frozen statements)

*One independent Claude reviewer, on the 2026 Laptop, Sunday 6 December 2026, from 18:44 PST (by `date`). Template T5 of `specs\THEORY_STEP_BRIEFS.md`; model `specs\REV-LEAN-P1_MESSAGE.md` (its method; result `docs\space-charge\reviews\REV-LEAN-P1.md`, part read) and `GR-Dec 3\specs\REV-14_MESSAGE.md`. I did not write the Lean. No sub-agents; no push; no Lean of the root, no FROZEN.json, no card, no page edited. TR = `TR\`. Scratch: `LEAN\patterns_codex2\rev_lean_5g\` (copies in `TR\reviews\REV-LEAN-5G_work\`).*

*Read: the brief; `PROOF_GATE.md`; `GR_PROMPT.md`; T5 and T4 of `specs\THEORY_STEP_BRIEFS.md`; `specs\PRE_PROOF_GATE.md` (the card rule, msg_1463); `REV-14_MESSAGE.md`, `REV-LEAN-P1_MESSAGE.md`; the hand-back `reviews\LEAN-WRITER-5G_HANDBACK.md` and `LEAN-WRITER-5G_work\rows.json`; `plan\STAGE1_WRITING_PLAN.md` (head and ROOT-G part 1); the 33 rows of `plan\FROZEN.json` (the 30, and the three the writer placed as steps or guards); cards `proof_cards\R631_…` and `R263_…`; the 11 modules whole except the long proofs of ChangeOfFrame (its definitions, statements, docstrings, guards and the steps named below read); the item-8 sections of DERIVE-MEETING-CLASS, DERIVE-RAINBOW-EDGE, DERIVE-JOIN, DERIVE-OWN-SURFACE-GENERAL, DERIVE-THEOREM-A-N, DERIVE-FREE-FAMILY, DERIVE-MOMENTUM-UNITS, DERIVE-THEOREM-T-FAMILIES, DERIVE-RB-SLOPE, DERIVE-HAND-C4 (its three Rule 8 paragraphs), DERIVE-ENERGY-C3, and `docs\unify-gravity\SPEC.md` (UG-1, UG-2, E1 to E9); in the root: `heldMetric`, `held_volume_factor`, `joinedRods`, `variable_every_direction`, `mismatchPower`, the `rm…` definitions and `orbit_turn_remainder_bound_member` of RulersAll, `delayed_law_breaks_momentum` (c); in the patterns root: the header and declarations of `Patterns/Round2/AttrHandedness.lean`.*

## 0. Verdict

**All 30 statements stand exactly as frozen, are true as written, compile on Lean's three standard axioms, and have members that meet every hypothesis. None is weaker than its derivation or card; none needs a statement change. Every correction is to a docstring (comment only, no statement hash changes).** The one finding that runs across the batch: **no docstring of the 11 modules names the premise of general relativity (or of special relativity) it touches** (rule 8; GR_PROMPT; REV-14's standard), although each derivation names it in its item-8 section. Ten of the 11 modules get one paragraph each (R5G-01, 02, 06, 08 to 11, 14 to 16); ScaleRods needs none.

| # | Row | Statement (`Proofs.General.…`) | Verdict | Corrections |
|---|---|---|---|---|
| 1 | R631 | `CircumstancesInertia.inertia_clause_every_direction` | REVIEWED AFTER CORRECTION | R5G-01 |
| 2 | R574 | `ChangeOfFrame.turn_angle_every_direction` | REVIEWED AFTER CORRECTION | R5G-02 |
| 3 | R573 | `ChangeOfFrame.change_of_frame_every_direction` | REVIEWED AFTER CORRECTION | R5G-02, R5G-03 |
| 4 | R263 | `ScaleRods.joinedRods_det` | **REVIEWED** | — |
| 5 | R263 | `ScaleRods.joinedRods_heldMetric` | **REVIEWED** | — (note N1, for the freeze) |
| 6–13 | R131, R123, R126, R128, R129, R130, R122, R127 | `AtOnceGeneral.…` (eight) | REVIEWED AFTER CORRECTION | R5G-06 |
| 14–15 | R125, R124 | `AtOnceGeneral.kept_along_every_place_direction_iff`, `…_event_…` | REVIEWED AFTER CORRECTION | R5G-06, R5G-07 (their members) |
| 16 | R121 | `AtOnceN.at_once_at_N_clock_rates` | REVIEWED AFTER CORRECTION | R5G-08 |
| 17 | R236 | `BeyondStretch.decomposition_on_stretch` | REVIEWED AFTER CORRECTION | R5G-09 |
| 18, 29 | R168, R671 | `CausalBoundaryJoin.join_of_own_surface_and_registration_edge`, `…boundary_from_total_overlap` | REVIEWED AFTER CORRECTION | R5G-10 |
| 19–23 | R185/R186, R191, R174, R176, R173 | `MeetingClass.…` (five) | REVIEWED AFTER CORRECTION | R5G-11 (R191 also R5G-12) |
| 24–26 | R184, R187, R166 | `RainbowEdge.…` (three) | REVIEWED AFTER CORRECTION | R5G-14 |
| 27–28 | R165, R183 | `RulersAllCarriers.…` (two) | REVIEWED AFTER CORRECTION | R5G-15 |
| 30 | R672 | `EdgeClock.clock_map` | REVIEWED AFTER CORRECTION | R5G-16 |
| extra | row 51 | `ChangeOfFrame.addVel_line` (step) | REVIEWED AFTER CORRECTION | R5G-04 |
| extra | guard | `ChangeOfFrame.c4_hypotheses_met_every_kappa` | REVIEWED AFTER CORRECTION | R5G-05 (after decision item 3) |
| extra | Card C | `MeetingClass.meets_before_platforms_inside` | REVIEWED AFTER CORRECTION | R5G-11, R5G-13 (after decision item 2) |

**Totals (the 30):** REVIEWED 2; REVIEWED AFTER CORRECTION 28; NOT REVIEWED 0. Weakening corrections: none. Gates: every statement GENERAL in its class (R263's second statement GENERAL in the author's allowed case, three distance coordinates); none SPECIFIC. State change proposed: `frozen` → `reviewed` for R263 ×2 now; for the other 28 once the comment-only corrections are applied (R573 is `proved` → `reviewed` likewise). Per statement: `REV-LEAN-5G.json`.

## 1. Method

1. **Hash.** `tools\freeze_hash.py` (imported, not copied) run by my own script (`recompute.py`) on the 11 placed files, against FROZEN.json's `sha256_full`, located by name: **33 of 33 equal** (the 30, plus `addVel_line`, `c4_hypotheses_met_every_kappa`, `meets_before_platforms_inside`). (For `c4_hypotheses_met_every_kappa` the row's `statement` field is the v1 cut at the `let`; its `sha256_full` is equal.)
2. **Proof against the source** (`compare_bodies.py`): for each PLACE row, the whole declaration (statement and proof) in the placed module against the file the hand-back names. **25 identical character for character, and the 3 steps/guards too**; R130 and R671 differ only by the removed conjuncts and their proof branches (section 7). So every placed proof is the proof that its check passed.
3. **Compile** (`make_copies.py`, `compile_copies.sh`): a byte copy of each module with `#print axioms` appended for EVERY `theorem`/`lemma` it declares (99 names, the private `joinedRods_toMatrix` included, computed by me from the namespace lines), compiled with `lake env lean` in `LEAN\gemini`: **11 of 11 exit 0, 0 errors**. `check_axioms.py`: **99 of 99 answer `[propext, Classical.choice, Quot.sound]` exactly**; no `sorryAx`. The writer's oleans (18:37) are newer than the sources (18:34), so the witness file imports them. Warnings only: deprecations (`if_pos`, `if_neg`, `push_neg`), two unused section variables, and three unused hypotheses (N1, N3).
4. **Forbidden tokens** (`sorry`, `admit`, `native_decide`, `axiom` declarations, `set_option`, `unsafe`, `implemented_by`): none in code; the only hits are the header line "Certified module: no `sorry`…".
5. **Members** (`Witness5G.lean`, mine, written without reading the writer's `Members5G.lean`): every theorem with hypotheses applied to a member that meets all of them; compiled exit 0 (`witness_log.txt`). Where I could, the member has content (moving parts for R125/R124; off parts that differ part by part for R631; two observers of different clock rates for R672; κ = 0 and κ = 1 for R573).
6. **Cards** (`check_pseudo.py`): the docstrings against the two cards in `proof_cards\` (section 4).

## 2. Each statement: frozen text, claim, general, empty, rule 8

"Hash" = recomputed `sha256_full` equal to FROZEN.json's (first 16 characters). Rule 8: the premise each touches, as the derivation names it; the docstrings name none (corrections in section 6).

| Row | Hash | Against its derivation / card | Gate (G3, G4, number test) | Member (scratch) | Rule 8 premise touched |
|---|---|---|---|---|---|
| R631 | 0dd4bf10 | Card R631's output exactly, for every `χ ≠ 0` where the card reads "chi = kappa": STRONGER than the card (the card's form fails at κ = 0, where χ = κ = 0 breaks `hχ`); no condition dropped | GENERAL: N parts each side (any `Fintype`), every direction, every κ ≥ 0, every `V` below the ceiling | κ = 1, χ = 1, velocities ±1/2, off parts (1,0)/(0,1), V = 1/2 | Einstein's ONE fixed number for each body carried to observers in motion (GR_PROMPT §1, §2; `fixed_number_balance_kept_iff_nothing_exchanged`) |
| R574 | 971781f3 | Row 50's `obligation_in_words` (2.4): (a) α ∈ (0, π), (b) one θ ∈ [0, π) with the tan relation, (c) the two cosines with the sense; no `FiniteDimensional` asked: wider than the obligation | GENERAL | through `turn_angle_hypotheses_met`, three coordinates, κ = 1 | textbook turn (Thomas–Wigner), comparison only; its premise the textbook group (DERIVE-HAND-C4) |
| R573 | 5acca021 | C4 (i) to (v) with correction 10's three conjuncts in (iv) (plane, det Q = 1, the iff for κ > 0); the hypotheses carry no labels in the docstring (R5G-03) | GENERAL: every finite dimension, every κ ≥ 0 (κ > 0 for (iv)'s iff and (v)); one unit `e` is the derivation's input, every line is derived | κ = 1 and κ = 0, 𝒞 from the every-κ guard | SR's global inertial frames; GR's A2 in its region form (DERIVE-HAND-C4 Rule 8) |
| R263 det | d2fe9a9d | Card steps 2–5: `det = Γ²`, `√det = |Γ|` | GENERAL: every dimension | 3 coordinates, Γ = 2 | none in the statement (linear algebra on the theory's own joined rods); the reading (card step 7) is not written here |
| R263 held | 0caaa180 | Card step 6; `heldMetric` is defined on `Fin 3` only | the allowed specific case (one time, three distance coordinates); its every-dimension form is the private `joinedRods_toMatrix` (N2) | basisFun (Fin 3), Γ = 2 | as above |
| R131 | be5145d7 | FF-0 | GENERAL | T(t,x) = t, e = 1, β = 0 | FF-GR (DERIVE-FREE-FAMILY §9) |
| R123 | 9579e74f | FF-1 (i)–(iii) | GENERAL (any vector space of directions) | all zero, C = f = e = 1 | FF-GR |
| R126 | 7d5846d9 | FF-3; `K` every nonempty compact set | GENERAL; the region `f < e` is the class's reading, not a hypothesis | K = {0}, w = id, v = 1 | FF-GR |
| R128 | 762e86af | FF-4 (i), (ii) | GENERAL | f_A = 1, F = id, z = 0 | FF-GR |
| R129 | 44343825 | MU-1, MU-2 | GENERAL | (no hypothesis) | one four-vector per event, compared by one connection; 𝔇 (DERIVE-MOMENTUM-UNITS §11) |
| R130 | f3a9b9fc | MU-3 conjunct (i), as frozen (restricted) | GENERAL | (no hypothesis) | as R129 (section 7, A1) |
| R122 | 43f0d937 | BN-3 | GENERAL | (no hypothesis) | as R129 |
| R127 | 095c14ef | the checker's Route 1 | GENERAL | M constant, p T = T, f = F = 1 | as R129 |
| R125 | c09303f8 | TF-3 | GENERAL (every finite set of parts, every dimension ≥ 1) | two MOVING parts holding nothing | (RS), (F), (F′) (DERIVE-THEOREM-T-FAMILIES §7) |
| R124 | ecf5db04 | TF-4 | GENERAL | the same | the same |
| R121 | a6417eed | TA-1 (i)–(iv); `hsame` labelled V0 UNTRACED, `hE` A3.1 with H1, H2, H5 HYPOTHESES | GENERAL: every n, E, K, Ω | 2 parts, K = {0}, outcomes o ∈ ℝ | 𝔇 read for the clocks (DERIVE-THEOREM-A-N §9) |
| R236 | 1e2f0572 | S2 (the fundamental theorem of calculus) | GENERAL: every rods (through R, R′); names no place, no L | m = R = 1 on [0, 1] | the merge α_i = β_i with A's number (DERIVE-OWN-SURFACE-GENERAL §9) |
| R168 | e9fc6afb | JOIN-1 (i)–(vi) | GENERAL | inner hypotheses of (iv), (vi) met | the merge plus a zero-rate edge with no smallest registered energy (DERIVE-JOIN §8) |
| R185/R186 | 1e5d2765 | MC-4 at own time 0 | GENERAL: the 0 is the origin of the own time, a label (every crossing time by translation) | φ = −id | the merge (DERIVE-MEETING-CLASS §8) |
| R191 | a9b2b8b8 | MC-3 (i); the statement does NOT ask `D τ₀ > 0`, which the docstring names (R5G-12): stronger than its docstring | GENERAL | D = 1 − τ on [0, 2] | the same |
| R174 | 5b822125 | MC-3 (ii) | GENERAL | D = 1 − 2τ | the same |
| R176 | 78171875 | MC-6 at Z, no hypothesis past Z | GENERAL; names Z only as the limit of the clock rate, places no boundary there | f = 1 − τ, K = 1/2, E = 1 | the same |
| R173 | 92ae4b24 | MC-5 from "no bound" alone (the checker's) | GENERAL | ε = 1/(1 − c), c₀ = 1/2 | the same |
| R184 | 070a2dd3 | RE-1 (T), (N), (I), (S), (P), (L), (E) in K1's form, (A) | GENERAL; (A)'s `Min / 1` is A's units, a conversion to one observer's units (passes the number test) | G = C = 1; module examples meet (P), (E), (L) | the merge (Document 10 E1); (A) bears on it directly |
| R187 | e3f30733 | K3 | GENERAL | (no hypothesis) | the same |
| R166 | 40e120db | K4 | GENERAL | Q = id, φ′ = 0 < φ = 1 | the same |
| R165 | 929d6bb7 | G-RB2 | GENERAL in the rulers; reading SPECIFIC in the arrangement (B-1, told) | g = 0, a = 1/100, p = 1/50 (N4) | the one fixed number (DERIVE-RB-SLOPE §7) |
| R183 | 29ed27b0 | G-RB3 | the same | g = K = 0, k = 0, same orbit | the same |
| R671 | 5701a623 | OE-3 (iii), as frozen (restricted) | GENERAL | uP = ux = 0, σ = 2 | E1, E2 of `unify-gravity` |
| R672 | d9a5e1fd | EDGE-CLOCK (E), (S), (D8), (X), (I), (K) | GENERAL: every index set of observers, every clock K | two observers, φ = (1, 2) | E1, E2 of `unify-gravity`; (X) bears on it directly |

No statement drops a condition of its derivation; none singles out a place (G4: no hypothesis or conclusion names L; Z enters R176 only as the limit of the clock rate). Numbers in statements are the mathematics' own (`2`, `½`, `1 − c²`, `π`), the share's range `[0, 1)`, A's units (`/ 1`), or the allowed three coordinates.

## 3. The build record

Section 1, points 3 and 4. In addition: no file of the root other than the 11 is new or changed by the writer as far as the hand-back says; I did not audit the root's other files (out of scope). `Proofs.lean` does not import the 11 modules (the writer's pick-up P1, for the next writer: one `import` line each).

## 4. The two WRITE cards (msg_1463)

- **Pseudo code word for word:** `check_pseudo.py`: R631's 3 steps and R263's 7 steps stand in the docstrings of `inertia_clause_every_direction`, `joinedRods_det` and `joinedRods_heldMetric`, each line verbatim and as one block in the card's order. **PASS.**
- **The proofs follow the steps.** R631: step 1 (with the statement's `χ`; card "chi = kappa" is narrower, said in the docstring), step 2 (`Finset.sum_add_distrib`, the first conjunct, `hoff`), step 3. R263 det: steps 2, 3 (the matrix in a private step for every orthonormal basis, used with `stdOrthonormalBasis`), 4 (with Parseval, which the card does not name), 5. R263 held: step 6 (`field_simp`). Step 7 is no row: not written, said. **PASS.** The card updates the writer lists (its P3: card R631 "every χ ≠ 0"; card R263 the lemmas and step 7's missing row) are right; they are the gate's.

## 5. Notes (no correction to a statement now)

- **N1. `joinedRods_heldMetric` carries two hypotheses that do nothing.** Lean reports `hn` and `hΓ` unreferenced; to rule out an implicit use by `field_simp`, I compiled the same statement WITHOUT `hn` and `hΓ` (`RevLean5G.heldMetric_no_hyp`, with `one_div_one_div` in place of `field_simp`): exit 0, standard axioms. So the matrix identity holds for every `n` and every `Γ`, and FROZEN.json's `check_hypotheses` for this row, "hΓ needed (at Γ = 0 Lean's 1/0 = 0 breaks the identity)", is not borne out (in Lean `1/(1/0) = 0 = 0²`). The frozen statement is true and is what the card asks (the card says `Γ ≠ 0`); dropping the two would only strengthen it. For the freeze controller at the next round, not a correction now (and not a weakening).
- **N2. The general form of R263's second statement is private.** `joinedRods_toMatrix` (every orthonormal basis, every dimension) carries `joinedRods_heldMetric`, which is it at `Fin 3` plus the unfolding of `heldMetric` (defined on `Fin 3` only). By G2/G3 the general matrix statement is the one to hold publicly, with the three-coordinate form its instance ("Instance of"). For the next freeze round (project manager).
- **N3. `level_where_share_rises_of_unbounded`: `hc₀ : c₀ < 1` is unused** (it follows from `hub`). Harmless.
- **N4. R165's member at `g = 0`** makes the bound read `0 ≤ Θ₀`. It shows the class is not empty (every hypothesis met, compiled); a member with `g > 0` needs bounds on `exp(2∫ dt/(1 − g t))` and is not compiled here. The writer cited `orbit_turn_remainder_bound_member` without applying it (stated with `∃ g`); `RevLean5G.rb_numbers` now gives the numbers at `g = 0` in a form that applies (its P4 done in scratch).
- **N5. The members `member_place`, `member_event`** are theorems in the general file that are substitution instances of R125 and R124: R5G-07 gives them the "Instance of" opening (T2). The guards `turn_angle_hypotheses_met` and `c4_hypotheses_met_every_kappa` are not instances (they prove the hypotheses met for every κ in every finite dimension).

## 6. Corrections (for the next writer; all COMMENT ONLY)

The program, with exact old and new text: `TR\reviews\REV-LEAN-5G_work\corrections.json` (16 corrections, 18 replacements). Checked by `apply_check.py` on scratch copies: every old text found exactly once, all 18 applied, **no statement hash changed** in any file; the corrected copies compiled with `lake env lean` in the gemini root (`compile_corrected.sh`): **10 of 10 exit 0, 0 errors** (19:00 PST; `corrected\summary.txt`).

- **R5G-01** CircumstancesInertia, module header: rule 8 (Einstein's one fixed number per body carried to observers in motion).
- **R5G-02** ChangeOfFrame, module header: rule 8 (SR's global inertial frames; GR's A2 in its region form; the textbook turn for (2.4)), in DERIVE-HAND-C4's words.
- **R5G-03** ChangeOfFrame, R573's docstring: the hypotheses' labels from row 50's `premises` (`hrest`, `hvel` UNTRACED, carrying the converse).
- **R5G-04** ChangeOfFrame, `addVel_line`: "an instance of (iv) on one line" → a STEP of row 50 (the project manager's decision, row 51).
- **R5G-05** ChangeOfFrame, `c4_hypotheses_met_every_kappa`: the holder sentence (after decision item 3).
- **R5G-06** AtOnceGeneral, module header: rule 8 (FF-GR; the four-vector premise and 𝔇; (RS), (F), (F′)).
- **R5G-07** AtOnceGeneral, `member_place`, `member_event`: "Instance of …".
- **R5G-08** AtOnceN, header: rule 8 (𝔇 read for the clocks).
- **R5G-09** BeyondStretch, header: rule 8 (the merge with A's number; E3 not used).
- **R5G-10** CausalBoundaryJoin, header: rule 8 (the merge and the zero-rate edge; the two surfaces kept apart).
- **R5G-11** MeetingClass, header: rule 8 (the merge; each object meets its OWN surface; no boundary placed where a clock rate reaches zero).
- **R5G-12** MeetingClass, `passage_time`: the docstring names `D τ₀ > 0`, which the statement does not ask.
- **R5G-13** MeetingClass, `meets_before_platforms_inside`: its placement paragraph (after decision item 2).
- **R5G-14** RainbowEdge, header: rule 8; and R184's "name proposed for the freeze" → "frozen as …, register row R184".
- **R5G-15** RulersAllCarriers, header: rule 8 (the one fixed number; B-1 reading).
- **R5G-16** EdgeClock, header: rule 8 (E1, E2; (X)).

Corrections that would weaken a statement: **none.**

## 7. The writer's items for decision

1. **`addVel_line` (FROZEN.json row 51): a STEP.** By gate point 7 and the project manager's decision of 06:41 (row 51, `pm_decision`): it is general over every line, every κ ≥ 0, every unit `e`; `dep_comp` calls it (line 444), and row 50's proof calls `dep_comp`; it carries no claim of its own; it is not a substitution instance of row 50 (row 50 assumes finite dimension and says nothing of `addVel`'s value on a line). One holder: the gr root (the patterns root does not hold it: `AttrHandedness.lean` says "NOT placed here"). Row 51 stays `proved`; its `placed` can record `Proofs.General.ChangeOfFrame.addVel_line` as a step. Its docstring is corrected (R5G-04).
2. **`meets_before_platforms_inside`: a PLACE (its own frozen row), where it stands.** It is a row of FROZEN.json (gr-doc11-beyond, Card C (MC-6), state `frozen`, GENERAL), the general MC-6 (every place where the platform observer is on or inside its own surface), of which R176 is the form at Z; G1: Card C's pseudo code names it; G7: R176 calls it. Placed exactly as frozen (hash equal; proof identical to the source; member compiled). Proposed: `frozen` → `proved` now, `reviewed` with R5G-13 (its placement paragraph) and R5G-11 applied.
3. **`c4_hypotheses_met_every_kappa`: ONE holder, the gr root** (`Proofs.General.ChangeOfFrame`, beside R573, which it guards). The patterns-root copy (`Patterns/Round2/AttrHandedness.lean:400`, LEAN-WRITER-2) guards a statement that root does not hold (row 50 is not in the patterns root), so it fails G7 there, and it brings its own copies of `gam`, `formK`, `alongLine`, `turnOf`, `addVel`. Proposed: the row's `placed` names the gr root; the patterns copy is retired in a governed change by that root's writer (the project manager decides when). The two copies are equal in statement (`sha256_full` d1fd59bf… on both).
4. **R573 placed from `prove_row50\Row50Angle.lean`, not `C4Proofs.lean`: right.** FROZEN.json's `proved_already` says `C4Proofs.lean` DIFFERS (without correction 10's three conjuncts); the placed declaration is identical, statement and proof, to `Row50Angle.lean`'s (the file CHECK-PROVE-ROW-50 passed), and its hash is the frozen one. The plan's column should name `Row50Angle.lean` (the writer's P2).
5. **R130 and R671, the cut-downs: placed correctly.** Each placed statement is the frozen restricted text (hash equal), and each proof is the source's with only the removed conjuncts' branches taken out (`compare_bodies.json`); R671's conjunct (iii) uses none of the source's outer variables, so dropping them drops no condition. The narrowing is the gate's (FROZEN.json `restricted`), and the docstrings say so.
   - **A1 (told, rule 9; for the project manager and the author).** R130's removed conjunct (ii) is called a DUPLICATE of `delayed_law_breaks_momentum` (c). Read literally, (c) is narrower in its types: one space `E`, continuous maps `E →L[ℝ] E`, parts `Fin n` (it carries weights ρ, which (ii) does not). R130 (ii) as proved was stated for any index type and any two real vector spaces `V → W`. The two agree on the derivation's class (finite-dimensional momentum spaces, by a linear isomorphism, ρ ≡ 1), so nothing the derivation uses is lost; but a page that cites (ii) in its `V → W` form beyond that class would need (ii) itself. For R671, (i) is `rfl` and (ii)'s duplicate was not re-checked here.

## 8. Premises, laws, rule 8

- **Premises and laws:** the statements are mathematics on their classes; the labels in their docstrings are their sources' (e.g. R121 `hsame` V0 UNTRACED; R573 `hrest`, `hvel` UNTRACED, now to be written in, R5G-03). I added no premise and relabelled nothing. Unreviewed laws or imports this review rests on: none.
- **Rule 8:** the premise each statement touches is in section 2's last column, as each derivation names it; the docstrings will carry it after R5G-01 to R5G-16. No statement places a causal boundary where a clock rate reaches zero; none carries one number for the amount of energy between observers; none uses Einstein's first approximation.
- **Known false (PHYSICS_KNOWN_FALSE.md):** no statement here sets out to prove an entry (not opened; no conclusion here is of that kind as far as the derivations' item-8 sections show).

## 9. Files

- Report `TR\reviews\REV-LEAN-5G.md` (this file) and `TR\reviews\REV-LEAN-5G.json` (per statement: verdict, frozen and recomputed hash, witness, axioms, proof against source).
- `TR\reviews\REV-LEAN-5G_work\`: `corrections.json`, `apply_check.py` (+ `apply_check_out.json`), `compose_json.py`, and copies of the scratch scripts `recompute.py`, `make_copies.py`, `check_axioms.py`, `compare_bodies.py`, `check_pseudo.py`, `compile_copies.sh`, `compile_corrected.sh`, `Witness5G.lean`.
- Scratch `LEAN\patterns_codex2\rev_lean_5g\`: the copies with axioms lines (`copy_*.lean`, `log_*.txt`), `recompute_out.json`, `decls.json`, `axioms_result.json`, `compare_bodies.json`, `witness_log.txt`, `corrected\` (the corrected copies and their logs).
