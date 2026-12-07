# Card B12_INERTIA_NEEDED · `inertia_energy_needed` (DERIVE-B12-FORMS, E4; result R2 (e))

Written Monday 7 December 2026, 05:30 PST (by `date`), by DERIVE-B12. Proved in scratch (`DeriveB12.lean`, exit 0, standard axioms only); waits on the independent check (T2), the pre-proof gate and the freeze (T3).

- **Name:** `inertia_energy_needed`, with the corollary `no_energy_alone_but_inertia`.
- **Root and file:** ROOT-L, a general file of the Geometry (beside FreezeGeoDefs once c2, c3 are placed). The statement names no physical object; its reading names the inertia space.
- **Inputs (hypotheses, labelled):** a finite type `A` of spaces with a distinguished `I` (the inertia space); stores `S a`; energies `E a : S a → ℝ`, never negative (C-NN, DERIVED); a reading `RI : S I → ℝ` of the inertia store alone (A2's math line 0.4 read as P: AXIOM, NU-1 open); `RI x = 0` whenever `E I x = 0` (HOM′: DERIVED on the readings on file); `C ≠ 0`; a whole `z` with IN1, `RI (z I) = (Σ b, E b (z b)) / C²` (OBSERVED through IMPORT reductions; the rest energy of a whole of one part as the sum of its stores: A3.1, with no term between parts, S2 of insight 81).
- **Output:** `E I (z I) = 0 → ∀ a, E a (z a) = 0`; corollary: for `a ≠ I`, a state with `0 < E a (z a)` and zero energy on every other store does not meet IN1.
- **Pseudo code:** substitute HOM′ into IN1: the sum over stores is zero; `Finset.sum_eq_zero_iff_of_nonneg`.
- **Mathlib lemmas named:** `div_eq_zero_iff`, `pow_ne_zero`, `Finset.sum_eq_zero_iff_of_nonneg`.
- **Test case:** done in scratch. Its instance on definite Forms (`inertia_store_needed`, with `inertia_zero_iff`) is ONE-LINE.
- **Gate:** G1 R2 (e) (which spaces can carry a particle alone, on reading P); G2 nothing on file states it; G3 GENERAL (any A, any stores, any whole, not only a single occupied space); G4 no place; G7 needed: without it, msg_1501's "for many internal spaces" has no carrier on file. **Verdict: WRITE (small)**, the statement carrying reading P as a hypothesis by name.
