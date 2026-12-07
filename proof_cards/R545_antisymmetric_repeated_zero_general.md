# Proof card R545 (general form) `antisymmetric_norm_gram`

Written Sun Dec  6 17:27 PST 2026 (by `date`) by GENERAL-FORMS-R545-R549 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). It is the general form of conjunct (iii) of R545 `AttrExclusion.antisymmetric_repeated_zero`, which PRE-PROOF-GATE-P (section 4, row 99) sent to REWRITE: place (i) and (ii), and bring the pair norm's general form to the author (PROOF_GATE point 6). **Not written until the author says yes** (`reviews/GENERAL-FORMS-R545-R549.md`, section 2). The statement elaborates with `sorry`: `LEAN\patterns_codex2\general_forms_545_549\GeneralForms545549.lean`.

- **Name:** `antisymmetric_norm_gram`
- **Root and file:** patterns root (ROOT-L); attr-exclusion's module (`AttrExclusion.lean`, section C6), beside `antisymmetric_repeated_zero`, whose conjuncts (i) and (ii) are placed as they stand.
- **Inputs (hypotheses, labelled):**
  - `n : ℕ`: every number of slots, 0 and 1 included (the class)
  - `V`: every complex inner-product space of one slot (the class)
  - `H`: every complex inner-product space that receives the n slots (the class)
  - `P : (Fin n → V) →ₘₗ[ℂ] H`: every n-linear product map (the class; conjunct (ii) on file uses the same form, `pureTensor`)
  - `hprod : ∀ v w, ⟪P v, P w⟫ = ∏ i, ⟪v i, w i⟫`: mathematics, the defining property of the inner product of products (for n = 2 it is Mathlib's `TensorProduct.inner_tmul`)
  - `x : Fin n → V`: every family of n one-slot states; no norm fixed (the special case fixed unit norms)
- **Output (Lean-like):** `((‖(n!)⁻¹ • ∑ σ : Perm (Fin n), sign σ • P (x ∘ σ)‖ ^ 2 : ℝ) : ℂ) = det (gram ℂ x) / n!`, where `gram ℂ x i k = ⟪x i, x k⟫` (Mathlib's `Matrix.gram`). In words: the squared norm of the antisymmetrized product of N states is the determinant of their N × N matrix of inner products, divided by N!.
- **Anchor:** mathematics (the signed sum over slot permutations and the inner product of products). No physical premise enters.
- **Pseudo code:**
  1. include Mathlib (`Analysis.InnerProductSpace.GramMatrix`, `LinearAlgebra.Matrix.Determinant.Basic`, `GroupTheory.Perm.Sign`; the whole of `Mathlib` is imported in the module already).
  2. let y := ∑ σ, sign σ • P (x ∘ σ). Write the squared norm as an inner product: call `inner_self_eq_norm_sq_to_K`; take the scalar (n!)⁻¹ out of both slots: call `inner_smul_left`, `inner_smul_right`; its conjugate is itself (`map_inv₀`, `map_natCast`), so ⟪(n!)⁻¹ y, (n!)⁻¹ y⟫ = (n!)⁻² ⟪y, y⟫.
  3. expand ⟪y, y⟫ = ∑ σ ∑ τ sign σ · sign τ · ⟪P (x ∘ σ), P (x ∘ τ)⟫: call `sum_inner`, `inner_sum`, `inner_smul_left`, `inner_smul_right` (a sign is ±1, its conjugate is itself).
  4. call `hprod`: ⟪P (x ∘ σ), P (x ∘ τ)⟫ = ∏ i, ⟪x (σ i), x (τ i)⟫.
  5. reindex the product by σ: call `Equiv.prod_comp σ`: ∏ i, ⟪x (σ i), x (τ i)⟫ = ∏ j, ⟪x j, x ((τ * σ⁻¹) j)⟫.
  6. reindex the inner sum by ρ = τ * σ⁻¹: call `Equiv.sum_comp (Equiv.mulRight σ)`; the signs: sign σ · sign (ρ * σ) = sign ρ: call `Equiv.Perm.sign_mul`, `Int.units_mul_self`.
  7. the inner sum is now ∑ ρ, sign ρ · ∏ j, G j (ρ j) = det Gᵀ = det G with G = gram ℂ x: call `Matrix.det_apply'` (on Gᵀ), `Matrix.transpose_apply`, `Matrix.det_transpose`, `Matrix.gram` (unfold).
  8. the outer sum has n! equal terms: call `Finset.sum_const`, `Finset.card_univ`, `Fintype.card_perm`, `Fintype.card_fin`.
  9. (n!)⁻² · n! · det G = det G / n!: `field_simp` with `Nat.factorial_ne_zero`.
  GAP: none.
- **Mathlib lemmas:** found, each by `#check` in the scratch file (exit 0): `Matrix.gram`, `Matrix.det_apply'`, `Matrix.det_transpose`, `Equiv.Perm.sign_mul`, `Equiv.Perm.sign_inv`, `Equiv.sum_comp`, `Equiv.prod_comp`, `Fintype.card_perm`, `inner_sum`, `sum_inner`, `inner_smul_left`, `inner_smul_right`, `inner_self_eq_norm_sq_to_K`, `Finset.sum_const`, and the pseudo code's other calls `Int.units_mul_self`, `Matrix.transpose_apply`, `Finset.card_univ`, `Fintype.card_fin`, `Nat.factorial_ne_zero`, `map_inv₀`, `map_natCast`, `Equiv.mulRight` (run `elab_run2.txt`: exit 0, the only warnings the four `sorry`s). Gap: none. (This Mathlib holds no inner product on `PiTensorProduct`; the statement does not need one: the product map `P` with `hprod` carries every realization, as conjunct (ii) on file does with `pureTensor`.)
- **Test case:** Possible: yes. Worked (not load bearing; `general_forms_545_549/test_general_forms.py`, 50-digit arithmetic, `test_run1.txt`): 96 random families, n = 0 to 5, one-slot dimension 1 to 4, norms drawn from 0.3 to 2: worst |lhs − rhs| = 5.35e-51; the determinant real to 3.1e-52; n > dimension gives 0 on both sides; the instance n = 2, unit a, b against (1 − |⟨a, b⟩|²)/2: 4.01e-51. How to tell it worked: the theorem compiles on `propext`, `Classical.choice`, `Quot.sound` only, and `pair_case_is_instance` (scratch file) gives conjunct (iii) by substitution.
- **Gate verdict (the eight checks of a statement to WRITE):**
  1. Questions answered: **PASS**. Mathematics only; no premise waits on a question of the author's.
  2. General: **PASS**. Every n, every V, every H with a product map, every family x, no norm fixed. The number 2 of the special case is gone; n! and the determinant are what the mathematics produces. No place is singled out (G4).
  3. On the chain: **PASS** while attr-exclusion's claim C5 carries the norm clause (its claim box: "for unit a, b, ‖Π−(a⊗b)‖² = (1 − |⟨a, b⟩|²)/2"). With conjunct (iii) out of the root (REWRITE), taking this away leaves that clause unproved. If the author instead takes the norm clause out of C5, this statement is not needed (G7) and is not written.
  4. Not already proved: **PASS**. No Gram-determinant or antisymmetric-norm statement in the patterns root, the gr root (gemini), the patterns_codex2 scratch folders or `plan/FROZEN.json` (git grep for `Matrix.gram`, `unitaryGroup`, `det_gram`, `antisymmetric_norm`, 6 December 2026; the only hit is the draft's comment naming this form).
  5. Anchor: **PASS**. Mathematics.
  6. Function card: **PASS** (this card).
  7. A good chance it works: **PASS, LIKELY**. Every lemma found; no gap; the statement elaborates.
  8. Not weaker, not one objection: **PASS**. Conjunct (iii) is its instance by substitution: n = 2, H = V ⊗ V, P v = v 0 ⊗ v 1, x = ![a, b], ‖a‖ = ‖b‖ = 1. Then (2!)⁻¹ ∑ σ sign σ • P (![a, b] ∘ σ) = ½(a⊗b − b⊗a) = `antisymmetricPair (a ⊗ b)`, and det gram = ‖a‖²‖b‖² − |⟨a, b⟩|² = 1 − |⟨a, b⟩|², so the right side is (1 − |⟨a, b⟩|²)/2. Not an answer to an objection.
  **Verdict: GO (LIKELY), on the author's yes** (PROOF_GATE point 6: the case it replaces is a specific case).
- **Claim carried:** attr-exclusion C5 (3.5 (a)): the norm of the antisymmetrized product of N states, the pair norm its instance N = 2. Consequence (not part of the statement): det gram = 0 exactly when the N states are linearly dependent, so the antisymmetrized product in H is zero for every linearly dependent family, a repeated state being one such family.
- **Changes:** first card (no earlier card on file for this form).
