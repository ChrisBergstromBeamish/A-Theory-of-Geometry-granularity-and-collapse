STATE (Sun 6 Dec 2026, written from 16:45 PST, times read by `date`; work from 16:37): DONE. CHECK-PROVE-ROW-50 (Claude, Opus), the independent check of PROVE-ROW-50 (template T2 with the standing additions of `specs\THEORY_STEP_BRIEFS.md`; `PROOF_GATE.md` G1 to G10). **R573 `change_of_frame_every_direction`: PASS (place). R574 `turn_angle_every_direction`: PASS (place, its Lean text frozen with row 50).** Compile: ProveRow50.lean and Row50Angle.lean each exit 0, no error, no `sorry`; every `#print axioms` (49 and 57 theorems) gives `[propext, Classical.choice, Quot.sound]` only. No Lean, page, register or FROZEN file edited; no `lake build`; no copy compiled (no work folder needed); no sub-agents.

# CHECK-PROVE-ROW-50: the independent check of row 50's proof and of the angle (2.4)

I did not write the proof. Sources read: `plan\FROZEN.json` row 50 (all fields); `plan\OPEN_PROOFS_REGISTER.md` rows R573, R574 (and R576, FRAME-CONVERSE); `reviews\PRE-PROOF-GATE-P.md`; the HANDOFF lines naming PROVE-ROW-50; the proof's report `docs\attr-handedness\reviews\PROVE-ROW-50.md`; the core `freeze_cores\Round2_HandC4Core.lean`; the two proof files `LEAN\patterns_codex2\prove_row50\ProveRow50.lean` and `...\Row50Angle.lean`, read in full where they are new (lines 660 to 1111 of the first; 1022 to 1430 of the second); `docs\attr-handedness\derive\DERIVE-HAND-C4.md` sections 2, 3, Step 2 and section 8; `tools\freeze_hash.py` (docstring and run).

## 1. The statements against the frozen text, byte for byte

| Check | R573 (row 50) | R574 (the angle) |
|---|---|---|
| Frozen text | FROZEN.json row 50 `statement` (1,404 characters) | Row 50 `obligation_in_words` (frozen in words; no Lean text frozen) |
| Text in the proof file | byte-equal to the row's `statement` in both files and in the core; it occurs exactly once in each file | the Lean text of the report's section 5 is byte-equal to the file's statement (1,482 characters); the words are byte-equal in DERIVE-HAND-C4 line 441, in the report, and (spaces aside) in the Lean docstring |
| `freeze_hash.py` whole statement | `5acca021e7b2d198288aab482dffa6f1fc86357cd8490bbad1f5a04c8222dd25` in ProveRow50.lean, Row50Angle.lean and the core = row's `sha256_full` | `971781f33057b40993d9a8a0bfa01bc526aaee76052a24defd23a3b6ab66a7e9` = the report's |
| `freeze_hash.py --v1` | the same hash = row's `sha256` (no `let` in the statement) | the same (no `let`) |
| Context of the statement | definitions block (core lines 26 to 66) byte-equal to the proof files' lines 24 to 64; same `namespace Round2HandC4`, `section General`, the one `variable` line; `verify_codex_lean.py core file`: SAME for the four core theorems and the five definitions, forbidden tokens none, RESULT PASS (both files) | the same definitions; no new definition |
| What could change how the statement reads | none found: no `instance`, `attribute`, `notation`, `macro`, `syntax`, `elab`, `axiom`, `opaque`, `extern`, `implemented_by`, `native_decide`, `unsafe`, `debug`, `#eval` or `run_cmd` in either file; one `set_option`, the core's own `linter.unusedVariables false` | the same scan |
| File sha256 | `e2d703632b09fcae9e4735d877be1939a1673fbdfc31f83b13c30ce3e7ce9135` = the report's | `7ce1bed82e01a1eeffe9315e41aaf495729a7fd81115f0426c9d23d4efa0dd23` = the report's section 5 (its section 9 abbreviates it wrongly: correction K1) |

Row50Angle.lean is ProveRow50.lean with two insertions only (`diff`: lines 1022 to 1430, the angle section; lines 1517 to 1524, eight `#print axioms` lines). So compiling it compiles row 50 again.

## 2. Compile and axioms

Each file compiled by itself, in its root, with `lake env lean` run from `LEAN\patterns_codex2` (Lean `v4.37.0-rc1`, the root's `lean-toolchain`; Mathlib only; no other `lean.exe` or `lake.exe` running at the start; never `lake build`; logs to my scratchpad, the proof's folder untouched):

```
ProveRow50 start=16:39:05 end=16:47:18 exit=0 errors=0 sorry=0 lines "depends on axioms"=49
Row50Angle start=16:47:18 end=16:47:32 exit=0 errors=0 sorry=0 lines "depends on axioms"=57
```

(The first run's eight minutes are the loading of Mathlib's files from disk; the second took 14 s.)

- **Axioms.** Every `#print axioms` line of both files (49 and 57, one per theorem of each file) reads `[propext, Classical.choice, Quot.sound]`; none other. Among them: `'Round2HandC4.change_of_frame_every_direction' depends on axioms: [propext, Classical.choice, Quot.sound]` (both files), and the same for `turn_angle_every_direction`, `turn_on_first`, `turn_angle_hypotheses_met`, `turn_angle_witness`, `det_alongLine`, `det_turnOf`, `addVel_inside_gam`, `row50_witness`, `row50_witness_conclusion`. No "declaration uses `sorry`".
- **The one warning** in each log is the section-variable linter on the reused step `gfacts` (line 146); it changes nothing.
- **Both logs are byte-identical** to the prover's logs (`prove_row50\ProveRow50.log`, `Row50Angle.log`).
- Both files' sha256 are unchanged after the compile.

## 3. The proof read: general case, hypotheses, strength

### R573, `change_of_frame_every_direction`

- **The class (G3).** Every finite-dimensional real inner-product space E (every number of distance coordinates), every κ ≥ 0 (κ > 0 only where the frozen text says, for (iv)'s iff and for (v)), every set 𝒞 of linear changes, every unit e, every c ∈ 𝒞 (every observer reached at the event), every u₁, u₂ below the ceiling (every direction). No step fixes a dimension, a κ, a direction or a member of 𝒞. The case split κ = 0 or κ > 0 in `two_changes` covers both parts of the class. The number two in (iv) is the one the transitive argument needs (DERIVE-HAND-C4 Step 2, "The general case, N changes", made explicit as msg_1196 asks). The three distance coordinates appear only in `row50_witness`, an instance of the general guard `c4_hypotheses_met_every_kappa` (every κ ≥ 0, every space, every unit e), at the author's allowed specific case; it carries no claim. GENERAL.
- **No special place (G4).** No hypothesis or conclusion names a region, L or a place. The statement is at one event, and holds at every event. PASS.
- **The hypotheses as stated.** `hSR1`, `hturn`, `hcomp`, `hrest`, `hvel` are byte-equal to the frozen text (they are inside the hashed statement). In the proof: (iii) uses `hSR1`, `hturn`, `hcomp` (`every_line_in`); (i) uses `hvel` and `hrest`; (ii) uses (i); (iv) uses no hypothesis on 𝒞 (mathematics on the definitions: `addVel_inside_gam`, `two_changes`, `alongLine_perp`, `addVel_perp`, `det_alongLine`, `det_turnOf`, `no_turn_dep`, `dep_comp`); (v) ⇒ uses (ii), (v) ⇐ uses `polar`, `hiii`, `hturn`, `hcomp`. This is the division DERIVE-HAND-C4 section 8 states ("(iii), (iv) and (v) ⇐ use neither; (i), (ii) and (v) ⇒ rest on them"). The converse "every change of frame is R(Q)B(w)" is NOT proved here and is not claimed: it is carried by `hrest` and `hvel` as named hypotheses, labelled UNTRACED readings of the anchor's words, and it is its own row, R576 FRAME-CONVERSE (Collapse list question 18). The proof report relabels nothing (its section 8).
- **Strength.** The proved statement is the frozen one, byte for byte, in the frozen context. Nothing is proved weaker than the frozen text. The new steps are stronger than they need to be, with no effect on the row: `addVel_inside_gam`, `alongLine_perp`, `addVel_perp` hold in every real inner-product space; `det_alongLine` holds for every κ with κ|u|² < 1 (no sign of κ).
- **The two facts found "on file nowhere"** (CHECK-FREEZE-ROUND2 section 3.2): det B(u) = 1 (`det_alongLine`, by `Matrix.det_one_add_mul_comm` on B(u) = 1 + A∘B with B into ℝ²; the two-by-two determinant γ(1 + k|u|²) − γ²κ|u|², with k = κγ²/(1 + γ), equals γ²(1 − κ|u|²) = 1: I checked this identity by hand, using k|u|² = γ − 1) and det R(Q) = det Q (`LinearMap.det_prodMap`). Both are proved and used in (iv)'s determinant conjunct: det Q · 1 = 1 · 1.
- **Not true by empty hypotheses.** `row50_witness` (every κ ≥ 0) and `row50_witness_conclusion` (row 50 applied to it) compile with the theorem.

**Verdict R573: PASS (place).** The statement is proved exactly as frozen, in the general case, with standard axioms.

### R574, `turn_angle_every_direction`

- **Against the frozen words.** The words: "where u₁ and u₂ are linearly independent and κ > 0, with α ∈ (0, π) the angle between them and τᵢ = √κ γᵢ|uᵢ|/(1 + γᵢ), the Q of (iv) satisfies (Q û₁)·û₁ = cos θ and (Q û₁)·û₂ = cos θ cos α + sin θ sin α, where θ ∈ [0, π) is fixed by tan(θ/2) = τ₁τ₂ sin α/(1 + τ₁τ₂ cos α) (2.4); the second equation is the sense, from u₁ toward u₂." The Lean says, for every Q with (iv)'s defining equation: (a) α ∈ (0, π); (b) exactly one θ ∈ [0, π) has tan(θ/2) equal to (2.4)'s right side; (c) every such θ satisfies both equations. (b) and (c) together say "the θ fixed by (2.4) satisfies them", which is the words. α is `InnerProductGeometry.angle u₁ u₂` (the derivation's "taken as triples of components"); τᵢ, γᵢ, ûᵢ are written out in place with the core's `gam`; no new definition. The words' α ∈ (0, π) is proved, not assumed. "The Q of (iv)" as "every Q with (iv)'s equation" says the same, since such a Q is unique (cancelling B(w) on the right; `cancel` in row 50's proof) and exists in finite dimension (row 50 (iv)).
- **The sense.** With û₂ = cos α û₁ + sin α ê (ê the unit of the plane orthogonal to û₁, toward u₂), a turn of û₁ by θ toward u₂ gives Q û₁ = cos θ û₁ + sin θ ê, so (Q û₁)·û₂ = cos θ cos α + sin θ sin α. The second equation is exactly the sense from u₁ toward u₂. The opposite sense fails at every draw of section 4.
- **The class (G3).** Every real inner-product space (the statement carries no `FiniteDimensional`: wider than the words' class, which is row 50's; nothing narrowed), every κ > 0, every linearly independent pair below the ceiling. The two excluded cases are covered elsewhere and are not specific cases: for κ > 0 and u₁, u₂ on one line, Q = 1 by row 50 (iv)'s iff (θ = 0); κ = 0 is outside the words (see K2 for what is stated there). No number enters the proof but the ½ and the 2 of the half angle, which the mathematics produces. The guard `turn_angle_hypotheses_met` (every finite-dimensional space with two independent vectors, every κ > 0) and its instance `turn_angle_witness` (three distance coordinates, the allowed specific case) show that the hypotheses hold together. GENERAL.
- **G4.** No place. PASS.
- **The proof read.** `turn_on_first` gives Q u₁ in closed form from R(Q) = B(u₂)B(u₁)B(−w) on (0, u₁), with |uᵢ|² = (γᵢ² − 1)/(κγᵢ²); then tan(θ/2) = κγ₁γ₂|u₁||u₂| sin α / D with D = (1 + γ₁)(1 + γ₂) + κγ₁γ₂ u₁·u₂ > 0, the identity D² + κ²γ₁²γ₂²(|u₁|²|u₂|² − (u₁·u₂)²) = 2(1 + s)(1 + γ₁)(1 + γ₂) for cos²(θ/2), and the double-angle formulas. No approximation. The branch: θ/2 ∈ [0, π/2), where `Real.arctan` inverts `Real.tan`; existence by θ = 2 arctan X, uniqueness by `Real.arctan_tan`.

**Verdict R574: PASS (place, its Lean text frozen with row 50).** The Lean text says what the frozen words say, no less, in a class at least as wide; proved with standard axioms; its hypotheses are met.

## 4. My own script check (not load bearing; the compile carries the results)

Written from the core's definitions, not from PROVE-ROW-50's scripts (`HOME\AppData\Local\Temp\claude\57642094fb47eb23\382fe6f3-3adf-49c6-9722-3586205af9e3\scratchpad\cpr50\angle_recheck.py`, the session's scratchpad, which may be cleared: the brief allows no other folder for it, and nothing rests on it; mpmath at 60 digits, seed 50). For 240 draws (n = 2 to 7, κ > 0, velocities below the ceiling): B(u₂)B(u₁)B(−w) = diag(1, Q) with Q orthogonal, det Q = 1, (2.3), κ|w|² < 1, Q z = z on the complement of the plane, and both equations of (2.4): worst error 3.3·10⁻⁵⁸. The opposite sense (cos θ cos α − sin θ sin α) fails at 240 of 240 draws. κ = 0: B(u₂)B(u₁)B(−w) = 1 exactly (n = 2 to 5). κ > 0 on one line: = 1 to 7.5·10⁻⁶⁰; two lines that differ: never 1 (smallest largest entry of the difference 5.5·10⁻⁴). ALL PASS. Agreement of (2.4) with the textbook formula is not a result and was not tested.

## 5. Premises, labels and the law list (audited before the recompute)

- The premises of row 50 are unchanged and keep their labels in the proof and its report: SR1-LINE (`hSR1`, FOLLOWS in SR-1); S-I with E-R (`hturn`); A-2 with COMP (`hcomp`); A-1e (`hrest`) and L-1e (`hvel`), UNTRACED readings of the anchor's words, which carry the converse; K0 and K+; SA-2's linearity for (v). No premise is added; the new steps are mathematics. No IMPORT: Mathlib only, the five helpers copied from gemini are mathematics on the same `gam` text (copied with their proofs; they compile here).
- The angle uses no premise of physics: it is mathematics on the definitions, given (iv)'s Q.
- Law list: no law added. The laws inside A-1e and L-1e stay on the author's law list as DERIVE-HAND-C4 section 2 puts them; they are hypotheses of row 50, not results.
- Unreviewed laws and imports the two results rest on: A-1e and L-1e (UNTRACED; for (i), (ii), (v) ⇒ only), S-I with E-R, A3-M through κ > 0 (the iff, (v), the angle), SA-2's linearity ((v)). No import.

## 6. Where the premise of general and special relativity is touched (PHYSICS_RULES item 8)

- *Premise touched:* the textbook's group of changes in every direction (the Lorentz group, IMPORT until C4) and the textbook's turn of composed changes (the Thomas–Wigner turn; comparison only). *What the proved mathematics shows:* every composite of changes along lines and turns is a change of frame on SR1-LINE, S-I, A-2 alone (the earned direction, (iii), (iv), (v) ⇐); the turn of two changes along lines exists, lies in the plane of the two velocities, has determinant one, is the identity for κ > 0 exactly when the lines agree, and has the angle (2.4) with its sense, all from κ > 0 (A3-M) and with no statement about light. The converse rests on A-1e and L-1e by name (R576). *Observation that could decide κ > 0 through the turn:* the precession of a carried spin under composed changes along different lines (DERIVE-HAND-C4 Step 2; named there from memory, no source read here, no number used).
- The κ = 0 half of "the turn exists exactly when κ > 0 and the lines differ" (with κ = 0 there is no turn) is not stated by row 50 or by either proof file: K2.

## 7. Unfounded objections, each with the place that answers it (the standing addition of 00:13)

The proof report has no such list; written here from its premise table and law list.

1. "Row 50 is the textbook Lorentz group, taken in." Answered: no step uses the textbook group or a statement about light; the hypotheses are `hSR1` to `hvel` (FROZEN row 50 `premises`; DERIVE-HAND-C4 Steps 1 to 4); (iii), (iv), (v) ⇐ use neither `hrest` nor `hvel` (section 3 above).
2. "The converse is proved from nothing." Answered: it is not proved and not claimed; `hrest` and `hvel` carry it, labelled UNTRACED; FRAME-CONVERSE is its own row (R576).
3. "It is proved in three distance coordinates." Answered: the theorem holds in every finite-dimensional real inner-product space; three coordinates appear only in the witness, an instance of a general guard (`c4_hypotheses_met_every_kappa`; `turn_angle_hypotheses_met`).
4. "Two velocities is a number, so (iv) and the angle are specific." Answered: two is the number the transitive argument needs; the N-change form is DERIVE-HAND-C4 Step 2, "The general case, N changes".
5. "det Q = 1 rests on a script." Answered: `det_alongLine` and `det_turnOf`, proved in Lean (ProveRow50.lean lines 726 to 785).
6. "The theorem may be true by empty hypotheses." Answered: `row50_witness` for every κ ≥ 0; `turn_angle_witness` for every κ > 0.
7. "The angle is only stated for independent velocities, so it is a special case." Answered: on one line (κ > 0), Q = 1 by row 50 (iv)'s iff, θ = 0; the words fix independence themselves.
8. "Agreement of (2.4) with the textbook formula is the result." Answered: agreement is not a result (DERIVE-HAND-C4 Step 2, its block on the premise touched); the result is the mathematics from the definitions and κ > 0.

## 8. The proof gate, G1 to G10

| | R573 | R574 |
|---|---|---|
| G1 claim | DERIVE-HAND-C4 section 8, (i) to (v); attr-handedness 3.4 (P6) | Theorem 2 (2.4) with its sense; SPEC 3.4 cites the page's turn angle (d4) |
| G2 not already proved | the earlier `CheckC4.change_of_frame_every_direction` lacks correction 10's three conjuncts (row `proved_already`: DIFFERS) | no Lean text on file before this (row `notes`) |
| G3 general | GENERAL (section 3) | GENERAL (section 3) |
| G4 no special place | PASS | PASS |
| G5 not one objection | PASS | PASS |
| G6 not weaker | byte-equal to the frozen text | says the frozen words; class wider |
| G7 needed | carries (i) to (v) | carries (2.4) |
| G8 | N = 1 frozen statement; S = 0, W = 0, T = 0; the witness at three coordinates is the allowed specific case, listed | N = 1; S = W = T = 0; the same for its witness |
| G9 physics proof | to be written with the placed proof (step P7), not here | the same |
| G10 reviewed | this check | this check |

## 9. Corrections and notes (id, place, old, new, why)

- **K1** (the report; no Lean). `docs\attr-handedness\reviews\PROVE-ROW-50.md` section 9, table row of Row50Angle.lean. Old: "sha256 `7ce1bed8…7c02fc2e`". New: "sha256 `7ce1bed8…a0dd23`". Why: the file's sha256 is `7ce1bed82e01a1eeffe9315e41aaf495729a7fd81115f0426c9d23d4efa0dd23` (section 5 of the same report has it right); "7c02fc2e" is the end of no hash on file here.
- **K2** (the frozen statement, next round; not a defect of this proof). Theorem 2 (b) ends "For κ = 0 ... B(u₂)B(u₁) = B(u₁ + u₂) directly (check A6): Q = 1", and (e) and Step 2's block on the premise touched say the turn exists exactly when κ > 0 and the lines differ. Row 50 (iv) states Q = 1 only in its κ > 0 iff; at κ = 0 it gives a Q with the plane and det 1, and no statement of either proof file and no conjunct of row 50 says Q = 1 there (row 51 covers one line only; the catalog was not searched). It follows from (iv) at κ = 0 by a short computation on the definitions (at t = 0, B(u₂)B(u₁)(0, x) = (0, x) and R(Q)B(w)(0, x) = (0, Qx), so Q = 1), not by substitution into the statement alone. New (proposed for the next round, beside Theorem 2 (f)): "κ = 0 → ∀ u₁ u₂, alongLine 0 u₂ ∘ₗ alongLine 0 u₁ = alongLine 0 (addVel 0 u₁ u₂)", or (iv)'s last conjunct widened to "(κ = 0 → Q = refl) ∧ (0 < κ → (Q = refl ↔ …))". Why: the frozen statement says less than Theorem 2 here (PHYSICS_RULES item 9: reported; nothing is weakened by this check). `two_changes` already chooses Q = refl at κ = 0 inside its proof.
- **K3** (note). PROVE-ROW-50 section 7 item 2 (Theorem 2 (f), the other order, not in the row): confirmed; row 50 (iv) does not state B(u₁)B(u₂) or u₂ ⊕ u₁ = Q(u₁ ⊕ u₂). Already in the row's `next_round_note`.
- **K4** (note). Row 51 (`addVel_line`, PROVE-ROW-50 section 6) is outside R573 and R574 and was not checked here, beyond this: its statement compiles with its frozen hash `66217d74…a347b8` in both files.

## 10. Verdicts

| Register row | Statement | Verdict |
|---|---|---|
| R573 | `change_of_frame_every_direction` (FROZEN.json row 50) | **PASS (place)**: proved exactly as frozen, general, standard axioms, hypotheses met |
| R574 | `turn_angle_every_direction` (Row50Angle.lean) | **PASS (place)**: its Lean text says the frozen words; it can be frozen with row 50 at hash `971781f3…66a7e9` |

The hold of PRE-PROOF-GATE-P on both rows rests on this check only; with it, both are PLACE. K1 is a fix to the report's text; K2 and K3 go to the next freeze round.

## For the author

Nothing to decide. One item for the next round, reported (K2): the frozen row 50 does not state that with κ = 0 two changes along lines leave no turn; the derivation says it, and the mathematics gives it in one short step.

Tokens used by this check: about 110,000 (my estimate of the context read and written; the harness gives the exact figure), within the budget of 250,000. Finished 16:49 PST.
