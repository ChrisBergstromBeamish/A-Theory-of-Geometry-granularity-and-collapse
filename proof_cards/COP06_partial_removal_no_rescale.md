# Card COP06 · `partial_removal_no_rescale` (PO-6 of DERIVE-PATHS-ODDS)

Written 6 December 2026 by BUILD-collapse-odds-paths (row COP06 of `docs\collapse-odds-paths\OPEN_PROOFS.json`; no register row yet). Form: `specs\PRE_PROOF_GATE.md`, last section. Not written in Lean; waits on the pre-proof gate run and the author's go.

- **Name:** `partial_removal_no_rescale` (DERIVE-PATHS-ODDS 4.2, B2; checked: CHECK-PATHS-ODDS rows 7, 32: "PO-6 is provable as stated: from `hkeep`, qR o₂ = q o₂, so o₂ ∈ K, λ = 1, then o₁ ∈ K forces qR o₁ = q o₁"; `hVU` unused, which harms nothing).
- **Root and file:** ROOT-L, beside `CollapseFromObservation/OddsJoin.lean` (the statement names no physical object; a general counterexample class, PROOF_GATE 5a).
- **Inputs (hypotheses, labelled):** an end map `e : Γ → Ω` (DEFINITION: routes with ends, `Routes.options`); `amt : Ω → Finset Γ → ℝ` with `hamt : ∀ o S, 0 ≤ amt o S` (the amount read from a fibre: AMOUNT-LOCAL is the form of the statement, UNTRACED as physics, carried here as the shape of the hypothesis); `U V : Finset Γ`, `hVU : V ⊆ U`; `o₁ o₂`, `hne : o₁ ≠ o₂`; `hkeep` (o₂'s fibre unchanged); `h₂` (o₂'s amount before positive); `h₁` (o₁'s amount after positive); `hch` (o₁'s amount changed).
- **Output:** `¬ ∃ K : Finset Ω, 0 < ∑ o ∈ K, q o / ∑ j, q j ∧ ∀ o, qR o / ∑ j, qR j = if o ∈ K then (q o / ∑ j, q j) / ∑ k ∈ K, q k / ∑ j, q j else 0` (the full text: DERIVE-PATHS-ODDS section 12, and the page's Appendix D).
- **Anchor:** mathematics. Its reading as the Collapse's odds rests on ODDS-SHARE (UNTRACED; Collapse list question 13); its instances include the dark-fringe kind (OBSERVED, provisional). The title's clause "No Common Factor Holds" rests on it.
- **Pseudo code:**
  1. rintro ⟨K, hpos, hR⟩; set Z := ∑ q, ZR := ∑ qR, S := ∑_{k∈K} q k / Z.
  2. qR o₂ = q o₂ (rewrite with `hkeep`); so qR o₂ > 0 (`h₂`), ZR > 0 (`Finset.single_le_sum` with `hamt`).
  3. o₂ ∈ K: otherwise hR o₂ gives qR o₂ / ZR = 0, against step 2.
  4. from hR o₂: q o₂ / ZR = (q o₂ / Z) / S, so ZR = Z · S, i.e. λ := ZR/(Z S) = 1 (cancel q o₂ > 0; Z > 0 from `h₂`).
  5. o₁ ∈ K: otherwise hR o₁ gives qR o₁ / ZR = 0, against `h₁`.
  6. from hR o₁ and step 4: qR o₁ = q o₁, against `hch`. ∎
- **Mathlib lemmas:** `Finset.single_le_sum`, `div_eq_div_iff`, `mul_left_cancel₀`, `div_pos` (standard; found by name in use in `OddsJoin.lean`). No gap.
- **Test case:** possible; a member (DERIVE-PATHS-ODDS section 12): `amt o S = ‖∑ γ ∈ S, a γ‖ ^ 2` with two routes of o₁ carrying a and −a, a ≠ 0, one removed, and one route of o₂ carrying a nonzero number (with the square, o₁ goes from zero to positive: here `h₁` holds after, and before its amount is 0, so `hch` holds). Worked when it compiles on the three standard axioms.
- **Gate (this builder's reading):** 1 PASS (mathematics; the physics premises are readings, named); 2 PASS (every Ω, Γ, e, amt, removal with the two options: a class, with or without cross terms, correction C1); 3 PASS (the title's clause and 3.4 B2); 4 PASS (`region_odds_agree_iff` covers amounts without cross terms in [0, 1] only; this covers every form); 5 PASS (mathematics); 6 PASS; 7 LIKELY; 8 PASS (covers the dark-fringe subclass that `region_odds_agree_iff` cannot hold). **Verdict: GO**, pending the author's go.
