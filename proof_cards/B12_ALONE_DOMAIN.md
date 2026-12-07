# Card B12_ALONE_DOMAIN · `tuple_returns_iff` and `occupied_domain` (DERIVE-B12-FORMS, E1 to E3; result R2 (b), (c))

Written Monday 7 December 2026, 05:30 PST (by `date`), by DERIVE-B12. Statement only for the library: proved in scratch (`LEAN\patterns_codex2\derive_b12\DeriveB12.lean`, exit 0, standard axioms only); waits on the derivation's independent check (T2), the pre-proof gate and the freeze (T3). No register row is assigned: the controller places it.

- **Name:** `tuple_returns_iff` (with `returns_iff` as its step) and `occupied_domain` (with `alone_domain_free` as its one-line instance).
- **Root and file:** ROOT-L (`LEAN\patterns\`), beside `CollapseFromObservation\DomainReadings.lean` (which holds `DSpace`, `DJoint`). Pure mathematics.
- **Inputs (hypotheses, labelled):** any type `A` of spaces (finite for the product); any complex vector spaces `V a` with no zero divisors for the scalar action; multipliers `z : A → ℂ`; a state `ψ : (a : A) → V a`; returns `u : A → ℂ`; an occupied set `O : Finset A` with `u b = 1` off `O` (EMPTY-ONE: DERIVED on the tuple reading by `returns_iff`; on a product reading, required by the wholes on file with empty stores).
- **Output:** (i) `z • ψ = ψ ↔ (ψ = 0 ∨ z = 1)`; (ii) `(∀ a, z a • ψ a = ψ a) ↔ ∀ a, ψ a ≠ 0 → z a = 1`; (iii) `((∀ b, u b = 1) ↔ ∀ b ∈ O, u b = 1) ∧ ((∏ b, u b) = ∏ b ∈ O, u b)`.
- **Anchor:** the standing-wave axiom (AXIOM, msg_1047) for the reading of `z` as one trip's multiplier; the tuple reading of a whole's state is the approved "+" (msg_1067); the product reading is D-JOINT's (EP-12).
- **Pseudo code:** (i) `(z − 1) • ψ = 0`, `smul_eq_zero`; (ii) (i) store by store; (iii) split on `b ∈ O`; `Finset.prod_subset`.
- **Mathlib lemmas named:** `smul_eq_zero`, `sub_smul`, `Finset.prod_subset`, `Finset.prod_eq_single`.
- **Test case:** done in scratch; worked when it compiles on the three standard axioms (it does).
- **Gate:** G1 R2 (b), (c); G2 nothing on file states it (`DSpace`, `DJoint` are definitions); G3 GENERAL (any A, any values, any occupied set; the single space is the instance `alone_domain_free`); G4 no place; G7 needed for "TRIP-DOMAIN drops out of the single-space question". **Verdict: WRITE (small).**
