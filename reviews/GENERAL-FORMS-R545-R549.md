# GENERAL-FORMS-R545-R549 · the general forms of two special cases, for the author's review

**State:** DONE. Sunday 6 December 2026, 17:27 PST (by `date`), the 2026 Laptop. On the author's msg_1464 (word for word: "Let's do the two special cases as well. Please write the general forms so I can review and then we can do them as well."). Report only: **no proof written**; the two general statements and their two substitutions elaborate with `sorry` in one scratch file; no register, page, SPEC, ledger or FROZEN file edited; nothing written in a root or in gemini; no sub-agents. Brief: `PROOF_GATE.md` (rule 12, point 6), `specs/PRE_PROOF_GATE.md`, `reviews/PRE-PROOF-GATE-P.md` section 4 (rows 99 and 103), `PHYSICS_RULES.md` rules 7 to 14.

**Your one action:** for each of the two, "yes to write it, or change it". One choice inside R549 is yours as well (section 3.6).

## 1. The two in one line each

| Row | Special case on file | General form (name) | Elaborates |
|---|---|---|---|
| R545 (iii) | ‖Π−(a⊗b)‖² = (1 − \|⟨a, b⟩\|²)/2 for unit a, b (two slots) | `antisymmetric_norm_gram`: for every N and every N states x₁, …, x_N (any norms), ‖Π−(x₁⊗…⊗x_N)‖² = det[⟨x_i, x_k⟩]/N! | yes (exit 0, `sorry` only) |
| R549 | the balanced mixer c = 1/√2: read(η) = (1 − η\|⟨a, b⟩\|²)/2; at full overlap 1, 0 and w | `two_port_share_lossless`: for every lossless two-port mixer U (unitary) with transmission share T = \|U₀₀\|², every a, b: read(η) = (T² + (1 − T)²)‖a‖²‖b‖² − 2ηT(1 − T)\|⟨a, b⟩\|²; at full overlap ‖a‖²‖b‖², (1 − 2T)²‖a‖²‖b‖² and ((1 − 2T)² + 4T(1 − T)w)‖a‖²‖b‖² | yes (exit 0, `sorry` only) |

Scratch file: `LEAN\patterns_codex2\general_forms_545_549\GeneralForms545549.lean`, checked with `lake env lean general_forms_545_549/GeneralForms545549.lean` on that one file (exit 0; four warnings "declaration uses `sorry`", one per statement; every Mathlib lemma the cards name resolves by `#check`; outputs `elab_run1.txt` and, with the pseudo code's remaining calls added, `elab_run2.txt`). Numerical test, not load bearing: `test_general_forms.py`, output `test_run1.txt` (50-digit arithmetic).

## 2. R545 `antisymmetric_repeated_zero`, conjunct (iii)

### 2.1 The special case on file
`LEAN\patterns_codex2\fix_drafts_2\AttrExclusion.lean`, line 52 (the page cites `docs/attr-exclusion/codex_draft/AttrExclusion.lean`, line 45, same text):

```lean
(∀ (a b : V) (_ha : ‖a‖ = 1) (_hb : ‖b‖ = 1),
  ‖antisymmetricPair (a ⊗ₜ[ℂ] b)‖ ^ 2 = (1 - ‖inner ℂ a b‖ ^ 2) / 2)
-- antisymmetricPair x = (2 : ℂ)⁻¹ • (x - TensorProduct.comm ℂ V V x)
```
Why it is specific (PRE-PROOF-GATE-P row 99; the check's note S4): two slots and unit norms. Conjuncts (i) and (ii) are general (every N, every space) and are placed as they stand.

### 2.2 The general statement
**In words.** For every number N of slots and every N one-slot states (any norms), the squared norm of their antisymmetrized product is the determinant of the N × N matrix of their inner products, divided by N!.

**In Lean** (elaborates):
```lean
theorem antisymmetric_norm_gram {n : ℕ} (P : (Fin n → V) →ₘₗ[ℂ] H)
    (hprod : ∀ v w : Fin n → V, inner ℂ (P v) (P w) = ∏ i, inner ℂ (v i) (w i))
    (x : Fin n → V) :
    ((‖(n.factorial : ℂ)⁻¹ • ∑ σ : Equiv.Perm (Fin n),
        ((Equiv.Perm.sign σ : ℤ) : ℂ) • P (x ∘ σ)‖ ^ 2 : ℝ) : ℂ) =
      (Matrix.gram ℂ x).det / n.factorial
```
`H` is every inner-product space that receives the n slots through an n-linear product map `P` whose inner products are the products of the slot inner products (`hprod`, the defining property of the inner product of products; conjunct (ii) on file uses the same form, `pureTensor`). This Mathlib holds no inner product on `PiTensorProduct`; the statement does not need one.

### 2.3 Why it is general (G3, G4)
The class: every n (0 and 1 included), every one-slot space V, every H with a product map, every family x, no norm fixed. The 2 of the special case is gone; n! and the determinant are what the mathematics produces. No region or place enters (G4).

### 2.4 Not weaker (G6): the substitution
Put n = 2, H = V ⊗ V, P v = v 0 ⊗ v 1 (it meets `hprod` by Mathlib's `TensorProduct.inner_tmul`), x = ![a, b]:
- the two permutations give (2!)⁻¹ (a⊗b − b⊗a) = `antisymmetricPair (a ⊗ b)`;
- det gram = ⟨a, a⟩⟨b, b⟩ − ⟨a, b⟩⟨b, a⟩ = ‖a‖²‖b‖² − |⟨a, b⟩|²;
- with ‖a‖ = ‖b‖ = 1 the right side is (1 − |⟨a, b⟩|²)/2: conjunct (iii) word for word.
The scratch file states this substitution as `pair_case_is_instance` (elaborates). The general form shows more: every N, every norm, and (a consequence, not part of the statement) zero exactly when the N states are linearly dependent, a repeated state being one such family.

### 2.5 The card
`proof_cards/R545_antisymmetric_repeated_zero_general.md`. Plan in plain words: write the norm as an inner product; expand the double sum over pairs of permutations; each term is a product of slot inner products (`hprod`); reindex so that one permutation is the relative one; that inner sum is the determinant; the outer sum gives N! equal copies; divide. Nine steps, every one a call of a named Mathlib lemma, **no GAP**. Gate: 1 PASS, 2 PASS, 3 PASS while C5 carries the norm clause, 4 PASS, 5 PASS (mathematics), 6 PASS, 7 PASS LIKELY, 8 PASS. **GO (LIKELY), on your yes.**

### 2.6 What the pages that cite the special case would say
(Proposed text only; nothing edited. Per PROOF_GATE point 1 and point 9, msg_1198: the pages cite the general statement, the pair case is written as its instance, and the pair clause leaves the root as a statement of its own.)

| Place | Now | Would say |
|---|---|---|
| `attr-exclusion.html`, claim box C5 | "… and for unit a, b, ‖Π−(a⊗b)‖² = (1 − \|⟨a, b⟩\|²)/2 (antisymmetric_repeated_zero …)" | "… and for every N and every a : Fin N → H, ‖Π−(a₁⊗…⊗a_N)‖² = det[⟨a_i, a_k⟩]/N! (antisymmetric_norm_gram); the pair norm (1 − \|⟨a, b⟩\|²)/2 for unit a, b is its instance N = 2." |
| same, 3.5 (a) and its note | "The last clause is the pair case of ‖Π−(a₁⊗…⊗a_N)‖² = det[⟨a_i, a_k⟩]/N!, which is not on file; no claim here needs it (the check's note S4)." | "The last clause is antisymmetric_norm_gram, for every N; the pair norm is its instance N = 2, H = V ⊗ V, x = ![a, b], unit a, b." |
| same, 4.5 card C6 (Out) | "…; ‖Π−(a⊗b)‖² = (1 − \|⟨a, b⟩\|²)/2" | "…; ‖Π−(⊗x)‖² = det gram(x)/N! (the pair: its instance)", with the card's pseudo code |
| same, 5.1 declarations | `antisymmetric_repeated_zero`, three conjuncts | `antisymmetric_repeated_zero` (i), (ii); a new line for `antisymmetric_norm_gram` |
| same, the flags paragraph (G8) and the C6 row ("pair norm flagged, S4") | "The pair norm … is the pair case of det[⟨a_i, a_k⟩]/N! (the check's S4) … Kept, flagged." | "The pair norm is the instance N = 2 of antisymmetric_norm_gram (general, every N); S4 is closed by it." |
| same, the Lean listing of 3.5 | the three-conjunct text | (i), (ii), then the general statement |
| `hk-gaps.html`, R545 entry | "General: general (the pair norm: the pair case, the transitive argument)"; "the pair norm is the N = 2 case of det/N!, which no claim needs" | "General: general; the pair norm is the instance N = 2 of antisymmetric_norm_gram" |
| `plan/OPEN_PROOFS_REGISTER.md` R545; `docs/attr-exclusion/SPEC.md` C6; `OPEN_PROOFS.json` EXC06 | the pair norm in the statement or Out | (i), (ii); the general form in a row of its own (the register assigns it) |
| `particle-electron.html` (cites C5 for exclusion) | uses (i) and (ii) only | unchanged |

## 3. R549 `two_port_share`

### 3.1 The special case on file
`fix_drafts_2\AttrExclusion.lean`, line 247 (page: `codex_draft/AttrExclusion.lean`, line 247):

```lean
theorem two_port_share (a b : H) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1)
    (read : ℝ → ℝ) (w : Set.Icc (0 : ℝ) 1)
    (mixer : ∀ η : ℝ, η = 1 ∨ η = -1 → read η =
      let c : ℂ := 1 / Real.sqrt 2
      ‖(c * -c) • (a ⊗ₜ[ℂ] b) + ((η : ℂ) * c * c) • (b ⊗ₜ[ℂ] a)‖ ^ 2) :
    (∀ η : ℝ, η = 1 ∨ η = -1 →
      read η = (1 - η * ‖inner ℂ a b‖ ^ 2) / 2) ∧
    (‖inner ℂ a b‖ = 1 → read (-1) = 1 ∧ read 1 = 0 ∧
      w.val * read (-1) + (1 - w.val) * read 1 = w.val)
```
Why it is specific (PRE-PROOF-GATE-P row 103): `mixer` fixes the balanced port amplitude c = 1/√2 (EX-P11, "the balanced mixer", UNTRACED), a chosen value of the apparatus, and unit inputs.

### 3.2 The general statement
**In words.** For every lossless two-port mixer, with transmission share T, and every two input states a, b: the one-in-each-port reading is (T² + (1 − T)²)‖a‖²‖b‖² − 2ηT(1 − T)|⟨a, b⟩|² for exchange sign η = ±1. At full overlap the negative sector reads ‖a‖²‖b‖², the positive sector (1 − 2T)²‖a‖²‖b‖², and a mixture with negative-sector share w reads ((1 − 2T)² + 4T(1 − T)w)‖a‖²‖b‖², which gives w for every mixer with 0 < T < 1.

**What "lossless" means in the statement:** `U ∈ Matrix.unitaryGroup (Fin 2) ℂ`, that is U U† = 1: for every input, the squared amplitudes over the two output ports add up to those over the two input ports; nothing is absorbed and nothing is added. `U q p` is the amplitude from input port p to output port q.

**In Lean** (elaborates):
```lean
theorem two_port_share_lossless (a b : H) (U : Matrix (Fin 2) (Fin 2) ℂ)
    (hU : U ∈ Matrix.unitaryGroup (Fin 2) ℂ) (T : ℝ) (hT : ‖U 0 0‖ ^ 2 = T)
    (read : ℝ → ℝ) (w : Set.Icc (0 : ℝ) 1)
    (mixer : ∀ η : ℝ, η = 1 ∨ η = -1 → read η =
      ‖(U 0 0 * U 1 1) • (a ⊗ₜ[ℂ] b) + ((η : ℂ) * U 0 1 * U 1 0) • (b ⊗ₜ[ℂ] a)‖ ^ 2) :
    (∀ η : ℝ, η = 1 ∨ η = -1 →
      read η = (T ^ 2 + (1 - T) ^ 2) * (‖a‖ ^ 2 * ‖b‖ ^ 2)
        - 2 * η * T * (1 - T) * ‖inner ℂ a b‖ ^ 2) ∧
    (‖inner ℂ a b‖ = ‖a‖ * ‖b‖ →
      read (-1) = ‖a‖ ^ 2 * ‖b‖ ^ 2 ∧
      read 1 = (1 - 2 * T) ^ 2 * (‖a‖ ^ 2 * ‖b‖ ^ 2) ∧
      w.val * read (-1) + (1 - w.val) * read 1 =
        ((1 - 2 * T) ^ 2 + 4 * T * (1 - T) * w.val) * (‖a‖ ^ 2 * ‖b‖ ^ 2))
```

### 3.3 Why it is general (G3, G4)
The class: every unitary 2 × 2 mixing U (every transmission share), every a, b with no norm fixed, every mixture share w. Nothing is fixed: c = 1/√2 and the unit norms are gone. η = ±1 is what the mathematics produces (the character of a transposition squares to 1; R544 `kind_character`). Two inputs on two ports is the one transposition the reading tests, and `kind_character` carries that sign to every pair of N slots: a number inside a transitive argument, required for it (G3); the page: "A pair enters only where a transposition is the object". No place enters (G4).

### 3.4 Not weaker (G6): the substitution
Put U = c·[[1, 1], [1, −1]], c = 1/√2: U is unitary; U₀₀U₁₁ = c·(−c) and U₀₁U₁₀ = c·c, the special `mixer` word for word; T = |c|² = 1/2. Put ‖a‖ = ‖b‖ = 1, so full overlap |⟨a, b⟩| = ‖a‖‖b‖ is the special |⟨a, b⟩| = 1. Then:
- T² + (1 − T)² = 1/2 and 2T(1 − T) = 1/2: read(η) = (1 − η|⟨a, b⟩|²)/2;
- (1 − 2T)² = 0 and 4T(1 − T) = 1: read(−1) = 1, read(+1) = 0, and the mixture reads w.
The scratch file states this substitution as `balanced_mixer_is_instance` (elaborates). The general form shows more: the reading tests the sector share with every mixer that mixes (0 < T < 1), not only the balanced one.

### 3.5 The card
`proof_cards/R549_two_port_share_general.md`. Plan in plain words: read four equations off unitarity (row and column norms 1, columns orthogonal); from them the two reflection shares are 1 − T and the product of the two paths' amplitudes is −T(1 − T); expand the squared norm of the two-term amplitude; substitute; at full overlap the two sectors give (T + (1 − T))² = 1 and (T − (1 − T))² = (1 − 2T)². Eight steps, each a call of a named Mathlib lemma or `ring`, **no GAP**. Gate: 1 PASS (EX-P11 carried as the named hypothesis, less of it than on file), 2 PASS with the choice of 3.6, 3 PASS, 4 PASS, 5 PASS, 6 PASS, 7 PASS LIKELY, 8 PASS. **GO (LIKELY), on your yes.**

### 3.6 One choice that is yours
PRE-PROOF-GATE-P named a further form "for N inputs on N ports if a claim needs more than the pair". C9 reads the sign of one transposition, and R544 carries it to all of S_N, so this card keeps two ports (section 3.3). If you want the N-input form (N patterns on a lossless N-port mixer, the one-in-each-port reading as a sum over permutations of products of U's entries and of the states' inner products, times the kind's character), say so; it is not written and not on file. A second, smaller widening is also possible and is not in this form: the `mixer` hypothesis itself follows from the linear port map U acting on the two patterns' joint wave (the numerical test confirms the coincidence reading to 8.02e-51); proving that would leave only EX-P11's quadratic detector as a hypothesis.

### 3.7 What the pages that cite the special case would say
| Place | Now | Would say |
|---|---|---|
| `attr-exclusion.html`, claim box C9 | "For every two unit vectors a, b, on EX-P11 (UNTRACED: the balanced mixer and the quadratic detector): pLR = (1 − η\|⟨a, b⟩\|²)/2 … reads w there (two_port_share …)" | "For every a, b and every lossless two-port mixer U (unitary) with transmission share T, on EX-P11 (UNTRACED: the mixer's port map and the quadratic detector): pLR = (T² + (1 − T)²)‖a‖²‖b‖² − 2ηT(1 − T)\|⟨a, b⟩\|²; at full overlap ‖a‖²‖b‖², (1 − 2T)²‖a‖²‖b‖², and a mixture reads ((1 − 2T)² + 4T(1 − T)w)‖a‖²‖b‖², which gives w for every 0 < T < 1 (two_port_share_lossless). The balanced mixer (L ± R)/√2 is its instance T = 1/2: (1 − η\|⟨a, b⟩\|²)/2; 1, 0 and w." |
| same, 3.9 statement | the balanced form | the general form, then "Instance: U = c·[[1, 1], [1, −1]], T = 1/2, unit a, b" |
| same, 4.9 card C11 | "In: unit a, b; the mixer and detector (EX-P11) …" | "In: a, b; U unitary, T = \|U₀₀\|²; the mixer form and detector (EX-P11) …", with the card's pseudo code |
| same, 5.1 declarations; the C11 row | `two_port_share` | `two_port_share_lossless`; "two_port_share: an instance (T = 1/2)" |
| same, 7.1 summary | "the reading that tests the sign kind by kind (two_port_share; 3.9)" | "(two_port_share_lossless, every lossless two-port mixer; 3.9)" |
| same, premise table, EX-P11 | "the balanced mixer and the quadratic detector, with the mixture reading · UNTRACED · 3.9 · two_port_share" | "a lossless two-port mixer and the quadratic detector, with the mixture reading (the balanced mixer an instance) · UNTRACED · 3.9 · two_port_share_lossless" |
| same, the Lean listing of 3.9 | the balanced text | the general text |
| `hk-gaps.html`, R549 entry | "General: general" | "General: general (every lossless two-port mixer; the balanced mixer its instance)" |
| `plan/OPEN_PROOFS_REGISTER.md` R549; `docs/attr-exclusion/SPEC.md` C11 ("In: EX-P11 (UNTRACED): the mixer (L ± R)/√2 …"); `OPEN_PROOFS.json` EXC11 | the balanced mixer | "In: EX-P11 (UNTRACED): a lossless two-port mixer U; (L ± R)/√2 its instance" |

## 4. Premises, laws, and the working rules

**Premise table.**
| Premise | Statement | Label |
|---|---|---|
| `hprod`: inner products of products are products of inner products | R545 general | DEFINITION (mathematics; Mathlib's `TensorProduct.inner_tmul` for two slots) |
| `hU`: lossless = unitary | R549 general | DEFINITION of the class (mathematics) |
| `mixer`: the port map's one-in-each-port amplitude, read by the quadratic detector | R549 general | UNTRACED (EX-P11 without its chosen value) |
| the mixture reading w·read(−1) + (1 − w)·read(+1) | R549 general | UNTRACED (with EX-P11; D7) |
| η = ±1 | R549 general | DERIVED (R544 `kind_character`: the character of a transposition squares to 1); the kind's sign itself is EX-P06, not used by the mathematics |
| c = 1/√2; unit norms; two slots in R545 | the special cases | gone from the general forms |

**Law list.** EX-P11's quadratic detector and its port map (UNTRACED, carried as the named hypothesis `mixer`, already on the law list of CHECK-DRAFT-ATTR-EXCLUSION); the mixture reading (UNTRACED with it). No other law; R545's general form uses none. **Unreviewed laws and imports the results rest on:** EX-P11 (R549 only); none for R545.

**Rule 8.** No premise of general relativity is touched by either statement. **Paper 1:** not used. **Rule 9 (no watering down):** nothing is weakened. Each general form shows everything its special case shows (sections 2.4 and 3.4) and more; the special proofs stay on file in the scratch drafts at full strength. **Rule 10:** nothing is imposed; both forms are mathematics from their stated hypotheses. **Rule 11:** the numerical test runs at 50 digits; residuals are shown to 3 significant digits. **G8 for these two:** new general proofs proposed N = 2, specific S = 0, worked examples W = 0, toy calculations T = 0; the numerical test is each card's test case, not a document's worked example.

## 5. Files
- `LEAN\patterns_codex2\general_forms_545_549\GeneralForms545549.lean` (statements with `sorry`), `elab_run1.txt` and `elab_run2.txt` (its runs)
- `LEAN\patterns_codex2\general_forms_545_549\test_general_forms.py`, `test_run1.txt`
- `TR\proof_cards\R545_antisymmetric_repeated_zero_general.md`, `TR\proof_cards\R549_two_port_share_general.md`
- this file; the reading copy `READING-COPIES\GENERAL_FORMS_R545_R549.html`
