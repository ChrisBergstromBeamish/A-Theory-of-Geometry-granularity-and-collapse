STATE (Sun 6 Dec 2026, 06:33 PST by `date`; work 05:33 to 05:47 and 06:22 to 06:33, a weekly usage limit between; nothing redone after it): DONE. PROVE-ROW-50 (Claude, Opus), step P4, scratch only. **Row 50 `change_of_frame_every_direction` PROVED exactly as frozen.** The angle (2.4) proposal: Lean text written and PROVED. Row 51: not an instance by substitution (section 6).

# PROVE-ROW-50: row 50 of `plan\FROZEN.json` proved as frozen; the angle (2.4) as a proposal

## 1. The proof's file and the two hashes

- **File:** `LEAN\patterns_codex2\prove_row50\ProveRow50.lean`, sha256 `e2d703632b09fcae9e4735d877be1939a1673fbdfc31f83b13c30ce3e7ce9135` (copy in `PROVE-ROW-50_work\lean_copy\`, same hash). Mathlib only; no import of gemini.
- **Statement:** byte-equal to row 50's `statement` entry (checked by script, `PROVE-ROW-50_work\hashes_and_verify.txt`: "statement byte-equal to the row: True").
- **`python -I -B -X utf8 tools\freeze_hash.py` (default, whole statement):** `5acca021e7b2d198288aab482dffa6f1fc86357cd8490bbad1f5a04c8222dd25 change_of_frame_every_direction`. Equals the row's `sha256_full`.
- **`--v1`:** `5acca021e7b2d198288aab482dffa6f1fc86357cd8490bbad1f5a04c8222dd25`. Equals the row's `sha256` (the statement holds no `let`, so the two cuts are the same text).
- **`tools\verify_codex_lean.py freeze_cores\Round2_HandC4Core.lean <file>`:** `SAME` for all four theorems of the core (`change_of_frame_every_direction`, `addVel_line`, `c4_hypotheses_met_every_kappa`, `c4_hypotheses_jointly_met`) and all five definitions (`gam`, `formK`, `alongLine`, `turnOf`, `addVel`); forbidden tokens: none; RESULT: PASS. A separate scan of the code (comments skipped) finds no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `opaque` or `extern`; the one `set_option` is the core's own `linter.unusedVariables false` (line 24, a byte copy).
- The same file proves the other three statements of the core with their frozen hashes: `addVel_line` `66217d74…a347b8` (row 51), `c4_hypotheses_met_every_kappa` full `d1fd59bf…5eec31` and v1 `c8d63e22…fedd10`, `c4_hypotheses_jointly_met` full `520842428d7e…348c3f`. All are equal to the core's.

## 2. Build lines and axioms

Compiled with `lake env lean prove_row50/ProveRow50.lean` run from `LEAN\patterns_codex2` (script `prove_row50\run.sh`; it waits until no other `lean.exe` or `lake.exe` runs; never `lake build`):

```
ProveRow50.lean start=05:46:22 end=05:46:30 exit=0 sorry=0 errors=0
ProveRow50.lean start=06:31:23 end=06:31:35 exit=0 sorry=0 errors=0   (re-run on the final file, same hash)
```

The one warning is the section-variable linter on the reused step `gfacts` (as in the check's log). `#print axioms` is run on every theorem of the file, 49 of them. Every one prints `[propext, Classical.choice, Quot.sound]`, for example `'Round2HandC4.change_of_frame_every_direction' depends on axioms: [propext, Classical.choice, Quot.sound]`. Logs: `ProveRow50.log` (beside the file and in `PROVE-ROW-50_work\lean_copy\`).

## 3. How it is proved: what is reused, what is new

- **Assembly by script** (`PROVE-ROW-50_work\assemble.py`): the core's lines 26 to 67 (the definitions) and 68 to 98 (row 50's docstring and statement) are byte copies, and so are `C4Proofs.lean` lines 46 to 546, 688 to 741, 749 to 770, 789 to 818 and 819 to 857. These are every proved step of `CheckC4` and both guards, used word for word.
- **Copied from gemini** (`Proofs\SR\FromConservation.lean`), proofs unchanged, on the core's `gam` (the same text): `gam_pos`, `gam_sq`, `coeff_eq_gam`, `compose_inside` and `gam_compose`. They replace the gemini import.
- **New steps** (each a step inside row 50's proof, proof gate point 7):
  - `addVel_inside_gam`: (2.3) and the ceiling, κ|w|² < 1 and γ(w) = γ₁γ₂(1 + κu₁·u₂). It holds for every κ ≥ 0 in every real inner-product space, from `comp_preimage` and the kept form.
  - `alongLine_perp`, `addVel_perp`: the plane. A z orthogonal to u₁ and u₂ is orthogonal to w, and every change along those lines leaves (0, z) as it is, so Q z = z.
  - `det_alongLine`: det B(u) = 1 for every κ with κ|u|² < 1 (no sign of κ needed) and every finite dimension. B(u) = 1 + A∘B with B X = (t, u·x) ∈ ℝ², and the Weinstein–Aronszajn identity (`Matrix.det_one_add_mul_comm`) reduces it to a two-by-two determinant, γ(1 + k|u|²) − γ²κ|u|² = γ²(1 − κ|u|²) = 1.
  - `det_turnOf`: det R(Q) = det Q (`LinearMap.det_prodMap`).
  - With them, (iv) takes Q from `two_changes`, and det Q = det B(u₂) det B(u₁) / det B(w) = 1. These are the two facts CHECK-FREEZE-ROUND2 section 3.2 found "on file nowhere". They are also gap (a) of card C4-2 (`change_of_frame_SL2C`, DERIVE-HAND-C4 line 471), now on file in scratch.
- (i), (ii), (iii), (v) and (iv)'s iff are the check's proof, word for word.

## 4. The witness (row 50 is not true by empty hypotheses)

`row50_witness` (compiled, standard axioms): for every κ ≥ 0, with E = `EuclideanSpace ℝ (Fin 3)` (three distance coordinates, the author's allowed specific case) and e = `EuclideanSpace.single 0 1` (‖e‖ = 1), the set 𝒞 = {R(Q)B(w) : κ|w|² < 1} is not empty and meets all five hypotheses `hSR1`, `hturn`, `hcomp`, `hrest` and `hvel` at once. It is an instance of the general guard `c4_hypotheses_met_every_kappa` (every κ ≥ 0, every real inner-product space, every unit e; proved in the same file, statement as frozen). `row50_witness_conclusion` applies row 50 to that witness, so the theorem and its witness compile together.

## 5. The angle (2.4): a PROPOSAL for the next freeze round (no state in FROZEN.json)

**The words** (row 50's `obligation_in_words`, DERIVE-HAND-C4 line 441): "where u₁ and u₂ are linearly independent and κ > 0, with α ∈ (0, π) the angle between them and τᵢ = √κ γᵢ|uᵢ|/(1 + γᵢ), the Q of (iv) satisfies (Q û₁)·û₁ = cos θ and (Q û₁)·û₂ = cos θ cos α + sin θ sin α, where θ ∈ [0, π) is fixed by tan(θ/2) = τ₁τ₂ sin α/(1 + τ₁τ₂ cos α) (2.4); the second equation is the sense, from u₁ toward u₂."

**State: PROVED** (in scratch). File `LEAN\patterns_codex2\prove_row50\Row50Angle.lean`, sha256 `7ce1bed82e01a1eeffe9315e41aaf495729a7fd81115f0426c9d23d4efa0dd23`. It is row 50's file with the angle section added; row 50's statement in it is again `5acca021…` and verify PASS. Build: `Row50Angle.lean start=06:30:12 end=06:30:26 exit=0 sorry=0 errors=0`. `#print axioms` is run on all 57 theorems: `[propext, Classical.choice, Quot.sound]` only.

**Proposed Lean text**, with the core's definitions unchanged and no new definition. Its whole-statement hash is `971781f33057b40993d9a8a0bfa01bc526aaee76052a24defd23a3b6ab66a7e9`, and v1 gives the same (no `let`):

```lean
theorem turn_angle_every_direction (κ : ℝ) (hκ : 0 < κ) (u₁ u₂ : E)
    (h₁ : κ * ‖u₁‖ ^ 2 < 1) (h₂ : κ * ‖u₂‖ ^ 2 < 1) (hind : LinearIndependent ℝ ![u₁, u₂])
    (Q : E ≃ₗᵢ[ℝ] E)
    (hQ : alongLine κ u₂ ∘ₗ alongLine κ u₁ = turnOf Q ∘ₗ alongLine κ (addVel κ u₁ u₂)) :
    (0 < InnerProductGeometry.angle u₁ u₂ ∧ InnerProductGeometry.angle u₁ u₂ < Real.pi) ∧
    (∃! θ : ℝ, 0 ≤ θ ∧ θ < Real.pi ∧
      Real.tan (θ / 2) =
        (Real.sqrt κ * gam κ ‖u₁‖ * ‖u₁‖ / (1 + gam κ ‖u₁‖)) *
          (Real.sqrt κ * gam κ ‖u₂‖ * ‖u₂‖ / (1 + gam κ ‖u₂‖)) *
            Real.sin (InnerProductGeometry.angle u₁ u₂) /
        (1 + (Real.sqrt κ * gam κ ‖u₁‖ * ‖u₁‖ / (1 + gam κ ‖u₁‖)) *
          (Real.sqrt κ * gam κ ‖u₂‖ * ‖u₂‖ / (1 + gam κ ‖u₂‖)) *
            Real.cos (InnerProductGeometry.angle u₁ u₂))) ∧
    (∀ θ : ℝ, 0 ≤ θ → θ < Real.pi →
      Real.tan (θ / 2) =
        (Real.sqrt κ * gam κ ‖u₁‖ * ‖u₁‖ / (1 + gam κ ‖u₁‖)) *
          (Real.sqrt κ * gam κ ‖u₂‖ * ‖u₂‖ / (1 + gam κ ‖u₂‖)) *
            Real.sin (InnerProductGeometry.angle u₁ u₂) /
        (1 + (Real.sqrt κ * gam κ ‖u₁‖ * ‖u₁‖ / (1 + gam κ ‖u₁‖)) *
          (Real.sqrt κ * gam κ ‖u₂‖ * ‖u₂‖ / (1 + gam κ ‖u₂‖)) *
            Real.cos (InnerProductGeometry.angle u₁ u₂)) →
      inner ℝ (Q (‖u₁‖⁻¹ • u₁)) (‖u₁‖⁻¹ • u₁) = Real.cos θ ∧
      inner ℝ (Q (‖u₁‖⁻¹ • u₁)) (‖u₂‖⁻¹ • u₂) =
        Real.cos θ * Real.cos (InnerProductGeometry.angle u₁ u₂) +
          Real.sin θ * Real.sin (InnerProductGeometry.angle u₁ u₂))
```

**The choices a Lean form needs, and why each says the same as the words:**

1. **"The Q of (iv)":** every Q with (iv)'s defining equation B(u₂)B(u₁) = R(Q)B(u₁ ⊕ u₂), under (iv)'s hypotheses κ|uᵢ|² < 1. Such a Q is unique (cancelling B(w) on the right, the step `cancel` of row 50's proof). It exists in every finite dimension (row 50 (iv)). So "every Q of (iv)" and "the Q of (iv)" name the same map.
2. **"α ∈ (0, π) the angle between them":** α is `InnerProductGeometry.angle u₁ u₂`, that is arccos(u₁·u₂/(|u₁||u₂|)), the angle of u₁ and u₂ as vectors of the one space E. This is the derivation's "taken as triples of components" (line 137). The words state α ∈ (0, π) as a fact about independent vectors, and conclusion (a) proves it.
3. **τᵢ, γᵢ, ûᵢ and "·":** written out in place, with no new definition. τᵢ = `Real.sqrt κ * gam κ ‖uᵢ‖ * ‖uᵢ‖ / (1 + gam κ ‖uᵢ‖)`, γᵢ = `gam κ ‖uᵢ‖`, ûᵢ = `‖uᵢ‖⁻¹ • uᵢ`, and · is `inner ℝ`.
4. **"θ ∈ [0, π) is fixed by tan(θ/2) = …":** stated as (b) exactly one θ ∈ [0, π) has tan(θ/2) = … (`∃!`), and (c) every θ ∈ [0, π) with tan(θ/2) = … satisfies both equations. Together these say that the one θ fixed by (2.4) satisfies them, which is what the words say. The words do not say tan of what branch; θ/2 ∈ [0, π/2) is the branch the words fix.
5. **The class:** every real inner-product space. Finite dimension is not needed for the angle once Q is given, so this covers the brief's class (every finite-dimensional one) and more. It holds for every κ > 0 and every independent u₁, u₂ below the ceiling. It is not narrowed anywhere.

**The proof, in steps** (each a step of this one statement):
- `alongLine_plane₁`, `alongLine_plane₂`, `alongLine_plane_neg`, `addVel_plane`: the changes act on the plane of u₁ and u₂ coordinate by coordinate.
- `turn_on_first`, for every κ > 0 and no independence needed: Q u₁ = ((γ₁ + γ₂)/(1 + s)) u₁ + (γ₂(γ₁ − 1)(1 + s + γ₁ + γ₂)/(γ₁(1 + γ₂)(1 + s))) u₂, with s = γ₁γ₂(1 + κu₁·u₂) = γ(w). It comes from R(Q) = B(u₂)B(u₁)B(−w) applied to (0, u₁), with |uᵢ|² = (γᵢ² − 1)/(κγᵢ²).
- Then, with D = (1 + γ₁)(1 + γ₂) + κγ₁γ₂ u₁·u₂ > 0:
  - tan(θ/2) = κγ₁γ₂|u₁||u₂| sin α / D;
  - the identity D² + κ²γ₁²γ₂²(|u₁|²|u₂|² − (u₁·u₂)²) = 2(1 + s)(1 + γ₁)(1 + γ₂) gives cos²(θ/2) = D²/(2(1 + s)(1 + γ₁)(1 + γ₂));
  - cos θ = 2cos²(θ/2) − 1 and sin θ = 2 tan(θ/2) cos²(θ/2) close both equations exactly.
- No approximation is used, and no number enters except the ½ and the 2 of the half angle, which the mathematics produces.

**Guard of the proposal** (compiled, standard axioms):
- `turn_angle_hypotheses_met`: in every finite-dimensional real inner-product space with two independent vectors v₁, v₂, and for every κ > 0, uᵢ = (1 + κ|vᵢ|²)⁻¹vᵢ are independent and below the ceiling, and (iv)'s Q exists, so all hypotheses hold together.
- `turn_angle_witness`: its instance at three distance coordinates (the allowed specific case) with the first two unit vectors, for every κ > 0.

**Script check (not load bearing):** `PROVE-ROW-50_work\angle_check.py`, output `angle_check_output.txt`.
- 180 draws, n = 2 to 7, κ > 0, at 60 digits: worst error 3.6·10⁻⁵⁹ on the two equations, det Q = 1, the plane and (2.3). The opposite sense, cos θ cos α − sin θ sin α, fails at every draw with sin θ ≠ 0.
- With sympy, exactly: ⟨Q u₁, u₁⟩ = |u₁|² cos θ, and ⟨Q u₁, u₂⟩ = (u₁·u₂) cos θ + |u₁||u₂| sin θ sin α. ALL PASS.
- `angle_steps.py` gives the closed forms of each step that the Lean proof uses.

## 6. Row 51 (`addVel_line`)

**It does not follow from row 50 as an instance in one line (by substitution).** Three reasons:
- **The class.** Row 50 carries `[FiniteDimensional ℝ E]`; row 51 does not, and holds in every real inner-product space. Row 51 is not a substitution into row 50.
- **The first conjunct.** `addVel κ (v₁ • e) (v₂ • e) = ((v₁ + v₂)/(1 + κv₁v₂)) • e` is the value of the definition `addVel` on one line. Row 50's statement says nothing about the value of `addVel`, so this conjunct is a computation on the definition and not a consequence of (iv).
- **The second conjunct.** In finite dimension and for κ > 0 it follows from (iv)'s iff (the two velocities lie on one line, so Q = 1) together with the first conjunct. At κ = 0, (iv)'s iff is not available (`0 < κ →`), and Q = 1 needs a further step.

**Where it stands:** a **step** inside row 50's proof. `dep_comp` uses it, and `dep_comp` gives (iv)'s iff in the direction "the lines agree ⇒ Q = 1". That is gate point 7, the other option row 51's notes already name ("or the controller labels it a step"). The docstring "Instance of `change_of_frame_every_direction`" would say more than a one-line derivation carries.

**Other facts for the Lean writer:**
- Row 51's statement is proved as frozen in `ProveRow50.lean` with the core's definitions, Mathlib only (hash `66217d74…a347b8`; verify SAME). Row 51's earlier `verify_codex_lean` failure ("DIFFERS def gam", C4Proofs imported `gam` from gemini) does not arise on this file.
- Row 51's `general_or_specific` entry reads "INSTANCE of change_of_frame_every_direction (iv) on one line". Section 7 item 4 reports this.

## 7. Where the frozen statement or the definitions are not as the derivation's words say (reported; no frozen text changed)

1. **Which three conjuncts were missing from the proved text.**
   - The brief and row 50's `proved_already` say that C4Proofs.lean proves the statement "without correction 10's three conjuncts", and the brief names the plane, det, and the iff. Correction 10's three conjuncts are (2.3), the plane and det Q = 1 (CHECK-DERIVE-HAND-C4 correction 10; DERIVE-HAND-C4 lines 428 to 438).
   - The iff `(0 < κ → (Q = refl ↔ …))` was already in C4Proofs.lean's (iv) (its line 571). No effect: all five conjuncts of (iv) are proved here.
2. **Theorem 2 (f), the other order, is not carried.** DERIVE-HAND-C4 line 155 says B(u₁)B(u₂) has the composed velocity u₂ ⊕ u₁ = Q(u₁ ⊕ u₂), with the same γ (checks B). Row 50's (iv) does not state it, section 8's words for (iv) do not name it, and correction 10 did not list it. The frozen statement says less than Theorem 2 there.
   - I did not search the catalog for a Lean form of it, and wrote none (not asked).
3. **The angle (2.4) with its sense** is frozen in words only. Section 5 gives the Lean text and its proof, for the next freeze round.
4. **Row 51's label.** "INSTANCE of change_of_frame_every_direction (iv) on one line" is not obtainable by substitution (section 6). It is a step of row 50's proof, and a general statement of its own over every line and every real inner-product space.
5. **(2.3) is stated more narrowly than it holds.** Row 50 states it under finite dimension. It holds in every real inner-product space (`addVel_inside_gam` uses no dimension). This is no difference in content.
6. **The definitions.** `gam`, `formK`, `alongLine`, `turnOf` and `addVel` are byte for byte the core's (verify SAME). They say what Step 1's B(u), R(Q), F(t, x) and (2.2) say (γ₁/(1 + γ₁) = γ₁²/(γ₁(1 + γ₁))). I found no difference.
7. **Det Q = 1 for κ > 0.** Step 2 (b) says "det B = 1 for every change along a line (check A1), so det Q = det Λ = 1". That stood on a script; it is now in Lean (`det_alongLine`, every κ, every finite dimension; `det_turnOf`). The frozen conjunct `LinearMap.det Q.toLinearMap = 1` (with Q an isometry) is the words' Q ∈ SO(n).

## 8. Premises, labels, law list, the GR-premise check, the proof gate

- **Premises:** those of row 50, unchanged and not relabelled:
  - SR1-LINE (`hSR1`, FOLLOWS);
  - S-I with E-R (`hturn`);
  - A-2 with COMP (`hcomp`);
  - A-1e (`hrest`) and L-1e (`hvel`): UNTRACED readings of the anchor's words, which carry the converse;
  - K0 and K+;
  - SA-2's linearity, for (v).
- **The steps added here:** all mathematics (DERIVED). No premise is added.
- **Law list:** no law added.
- **IMPORT:** none. Mathlib only, with five helpers copied from gemini's mathematics.
- **The angle proposal:** mathematics on the definitions, given (iv)'s Q. It uses no premise of physics.
- **The GR-premise check (PHYSICS_RULES.md item 8):** this work touches the textbook's turn (the Thomas–Wigner turn, comparison only). DERIVE-HAND-C4 Step 2's block on that premise stands unchanged. The turn exists exactly when κ > 0 and the lines differ, a consequence of A3-M through κ > 0. Agreement of (2.4) with the textbook formula is not a result.
- **Proof gate G1 to G8:**
  - Row 50 is the frozen general statement (G1 to G3: every finite-dimensional real inner-product space, every κ ≥ 0). Its new lemmas are steps (gate point 7).
  - The proposal is one general statement (N = 1: every real inner-product space, every κ > 0, every independent pair) with one general guard.
  - The two witnesses (`row50_witness`, `turn_angle_witness`) are instances of general guards at the allowed specific case of three distance coordinates, with κ left general. They are listed here for the author; neither carries a claim.
  - S = 0, W = 0, T = 0.

## 9. Files

| Path | What it is |
|---|---|
| `LEAN\patterns_codex2\prove_row50\ProveRow50.lean` | Row 50's proof file, sha256 `e2d70363…7e7ce9135`, with its log `ProveRow50.log` |
| `LEAN\patterns_codex2\prove_row50\Row50Angle.lean` | Row 50 plus the angle proposal, sha256 `7ce1bed8…7c02fc2e`, with its log `Row50Angle.log` |
| `prove_row50\parts\F1` to `F7` | The new text the assembler joins to the byte copies |
| `prove_row50\run.sh`, `runs.txt` | The compile script and every run |
| `PROVE-ROW-50_work\assemble.py` | Builds both files from the core, C4Proofs.lean and the parts |
| `PROVE-ROW-50_work\hashes_and_verify.txt` | `freeze_hash.py` (both modes) and `verify_codex_lean.py` on both files; the byte comparison with the row |
| `PROVE-ROW-50_work\angle_check.py`, `angle_steps.py` | The script checks, with their outputs |
| `PROVE-ROW-50_work\lean_copy\` | Copies of both Lean files, the parts, the logs and the script |

Nothing is written in FROZEN.json, the core, the derivation, the check, or in `patterns`, `patterns_codex` or `gemini`; no `lake build`; no sub-agents.
