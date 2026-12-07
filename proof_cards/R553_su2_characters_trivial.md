# Proof card R553 `su2_characters_trivial`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key EXC-U1-CHAR; source B #42.

- **Name:** `su2_characters_trivial`
- **Root and file:** patterns root; the attr-exclusion module; discharges the hypothesis unitaryCharactersTrivial of filled_family (docs/attr-exclusion/codex_draft/AttrExclusion.lean:551)
- **Inputs (hypotheses, labelled):**
  - chi : Matrix.specialUnitaryGroup (Fin 2) C ->* C-units (every homomorphism; the codomain is commutative)
- **Output (Lean-like):** forall g, chi g = 1
- **Anchor:** mathematics
- **Pseudo code:**
  1. include Mathlib LinearAlgebra.UnitaryGroup (specialUnitaryGroup, UnitaryGroup.lean:277)
  2. every g in SU(2) is [[a, -conj b], [b, conj a]] with |a|^2 + |b|^2 = 1 (from g^dagger g = 1 and det g = 1: algebra on four entries)
  3. Euler form: g = D(alpha) R(beta) D(gamma) with D(t) = diag(e^(it), e^(-it)), R(t) the real rotation; choose cos beta = |a|, sin beta = |b|, alpha + gamma = arg a, gamma - alpha = arg b (Complex.norm_mul_exp_arg_mul_I)
  4. D(2t) = [D(t), J] with J = [[0, -1], [1, 0]] in SU(2); R(2t) = [R(t), K] with K = diag(i, -i) in SU(2): matrix multiplication
  5. chi of a commutator is 1 (map_mul, map_inv, mul_comm in the commutative codomain)
  6. chi g = chi(D) chi(R) chi(D) = 1
- **Mathlib lemmas:** found: Matrix.specialUnitaryGroup (LinearAlgebra/UnitaryGroup.lean:277); Complex.norm_mul_exp_arg_mul_I (Analysis/SpecialFunctions/Complex/Arg.lean:56). Gap: perfectness of SU(2) and the Euler-angle form, filled inside the proof (explicit algebra)
- **Test case:** Possible: yes (every step is finite algebra on 2 x 2 complex matrices). Worked: filled_family compiles with the hypothesis discharged by this theorem; #print axioms standard
- **Gate verdict:** GO (POSSIBLE)
- **Claim carried:** attr-exclusion C7 (the filled family has no direction)
- **Changes:** first card (no earlier card on file for this row).
