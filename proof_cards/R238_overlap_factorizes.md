# Draft proof card R238 `overlap_factorizes` (restated as PairingData's FACTOR instance)

Written Sunday 6 December 2026 (PST) by FREEZE-PREP-6, in its work folder, not in `proof_cards\` (the brief: no card is edited; to move into `proof_cards\R238_overlap_factorizes.md` on the project manager's word). The text as proved (`patterns_codex2\fix_drafts_4\GeneralBatch1.lean`:561; its twin `DraftCopy.WhereWhenWhat.overlap_factorizes` in the frozen byte copy `Patterns/Stage1/FreezeGeoDefs.lean`:134, unfrozen) is kept whole as conjuncts 1 and 2; PRE-PROOF-GATE-P (check C), the register's `after_overlap` and DERIVE-OVERLAP section 13 (Fix 32) ask it restated as the FACTOR instance of card OV-DEF (`PairingData`), the first Lean statement on that definition.

- **Name:** `overlap_factorizes`; with the definitions OV-DEF (`PairingData`, `density`, `onRegion`, `pairing`: a definitions row of its own, DERIVE-OVERLAP's card, byte for byte from `scripts_overlap\DeriveOverlap.lean` after Fix 32) and `factorData` (the FACTOR instance, frozen with this row).
- **Root and file:** ROOT-L; `Patterns/Stage1/GeometryWhereWhenWhat.lean` (the holder's module, as round 5 planned), the OV-DEF block first.
- **Inputs (hypotheses, labelled):** X, Y σ-finite measure spaces (places, one internal carrier), 𝕜 = ℝ or ℂ, V an inner-product space over 𝕜, with `[Module ℝ V] [IsScalarTower ℝ 𝕜 V]` (V read over ℝ for the pairing's real form; for 𝕜 = ℝ and 𝕜 = ℂ Mathlib supplies both) (MATH); `a b : L²(ν; 𝕜)`, `u v : L²(μ; V)` (MATH); `hA`, `hB`: FACTOR, each whole's wave ψ(x)·u(y) (GEO-X-11, UNTRACED, carried as named hypotheses, as in the proved text).
- **Output:** (1) the overlap integrand is integrable on ν × μ; (2) ∫ ⟪A, B⟫ d(ν × μ) = (∫ conj(a) b dν) · (∫ ⟪u, v⟫ dμ); (3) the pairing of OV-DEF on the FACTOR instance, `(factorData 𝕜 ν μ).pairing A B`, equals the real part of that product.
- **Anchor:** mathematics; FACTOR (UNTRACED) is the premise of the use, carried in the statement.
- **Pseudo code:**
  1. include the OV-DEF block (PairingData, density, onRegion, pairing) and factorData
  2. expand: ⟪A z, B z⟫ = (conj(a z.1) b z.1) ⟪u z.2, v z.2⟫ (hA, hB, inner_smul_left, inner_smul_right)
  3. call L2.integrable_inner twice and Integrable.mul_prod: (1)
  4. call integral_prod_mul: (2) (steps 2 to 4 are the proved text's proof, unchanged)
  5. unfold pairing, onRegion, density, factorData (Set.preimage_univ, Measure.restrict_univ, LinearMap.mk₂_apply): the pairing is ∫ re ⟪A, B⟫ d(ν × μ)
  6. call integral_re with (1), then (2): (3)
- **Mathlib lemmas:** found and used (the scratch file compiles the proof): `L2.integrable_inner`, `Integrable.mul_prod`, `integral_prod_mul`, `integral_re`, `RCLike.real_smul_eq_coe_smul`, `RCLike.re_ofReal_mul`, `LinearMap.mk₂`. Gap: none.
- **Test case:** possible: yes; worked: the proof compiles in scratch (`patterns_codex2\freeze_prep_6\FP6_Overlap.lean`, `lake env lean`, exit 0, axioms propext, Classical.choice, Quot.sound). The earlier instances `overlap_one_profile` and `real_overlap` (DraftCopy) are its instances (conjunct (2) at a = b with unit norm; conjunct (3) is `real_overlap` read as OV-DEF's pairing).
- **Gate verdict (FREEZE-PREP-6, the eight checks re-read for the restated text):** 1 PASS (FACTOR carried as hypotheses, labelled); 2 PASS (every σ-finite X, Y, both scalars, every V, every L² datum); 3 PASS (geometry-where-when-what 3.7 (iv) and its title's 'One Overlap ... Serves Both'; force-weak-overlap 2.3, 3.3); 4 PASS (the proved text is conjuncts 1 and 2; conjunct 3 is one substitution, step 5 to 6: the gate's 'its proof stands'); 5 PASS (mathematics; FACTOR at the use); 6 PASS (this card); 7 LIKELY (proved in scratch); 8 PASS (nothing of the proved text dropped). **GO.**
