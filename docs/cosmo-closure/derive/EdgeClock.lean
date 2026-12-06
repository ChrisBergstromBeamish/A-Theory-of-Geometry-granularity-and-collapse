import Mathlib

/-!
# EdgeClock: on whose clock the depth of an observer's edge is read (EDGE-CLOCK, 5 December 2026)

Brief: `theory_repo\specs\EDGE-CLOCK_MESSAGE.md`, with the coordinator's addition on msg_1406.
Report: `theory_repo\docs\cosmo-closure\derive\EDGE_CLOCK.md`. Imports Mathlib only.

The author (5 December 2026, msg_1404): "yes, but make sure this is what the math is telling us."

## What is restated here, and from where (each a DEFINITION in this file)

* `Beyond ε Ecap s`: D9 of Document 6 (`doc6\derive\BOUNDARY_DERIVATION.md`, Part D; the Lean
  `onOrBeyond` of CB-L3, `Proofs/General/CausalBoundary.lean`), written with the share.
* `share σ c φ = σ·c/φ`: the share of a quantum (BOUNDARY_DERIVATION D1, D2, (I4) (ii); M-4,
  `moving_observer_reads`): `φ` the receiving observer's own clock rate in A's units at arrival,
  `c` its direction factor, `σ` the quantum's entry in A's units at arrival per unit of its own
  energy at sending.
* `epsOwn ħ φ TA = ħ/(φ·TA)`: the floor `ε = ħ/T_H` (msg_317, W-0051: HINT) of an observer whose
  own reading of `T_H` is `φ·TA`, with `TA` the value of `T_H` in A's units (A3.2 for durations).
* `SameEdge`: two observers have one edge for every sender factor and every direction factor.

## The theorems

* `clock_map` (questions 1, 4, 5): for every index set of observers, the edge depends on the
  observer only through `TA`; one edge for two observers exactly when their `TA` agree; one own
  floor exactly when `φ·TA` agree; for two observers with different `φ` the two exclude each
  other; with one own floor, one edge exactly when one `φ` (the integral of f · dr between them,
  the work that changes the motion included, is zero); a clock `K` read as one number gives one
  edge exactly when `K` runs at one rate against A's clock at every observer, one own floor
  exactly when every observer's own clock runs at one rate on `K`.
* `depth_on_own_clock` (question 1, msg_1406): the depth on the observer's own clock along the
  light's path is `φ` times the light time in A's units, for every path, every rods and every
  clock rate along the path, the clock rate taken at any moment at each place; the candidate's
  product `Ecap·s·T` does not hold `φ`; the relay of Document 10, T6.1; the depth times `C` and the
  rods' length differ by `∫(φ/F − 1)dℓ`; the light time is at least the rods' length over `C·M`.
* `free_family_edges` (question 3): members of one free family (one energy factor `e = γ f`):
  `J = 0`, `I = 2W`, own clock rate `f²/e`, the share between members, the round trip; with `T_H`
  read on the family's time, one own floor and different edges for members at places of different
  clock rate, and one edge for every observer on a platform.
* `own_depth_reading` (questions 1, 2, 4, 5): `T_H` read as each observer's own depth of its own
  edge: the edge does not hold `φ`; one edge for observers with one light time whatever their
  clock rates; one own floor exactly when `φ·τ` agree; for observers with clock rates bounded below
  and light times without bound, no one `T_H` and floors that tend to zero.

## The class, and the labels

Every index set of observers (any number, at any places, on platforms or in any motion), every
positive clock rate and every positive light time, every sender factor and direction factor, every
path, every rods and every clock rate along it (at any moments), every `ħ > 0`, `Ecap > 0`.
No body, centre, shape, number of bodies, chosen clock, power or region is in a hypothesis.
There is no difference between inside and outside `L`. Labels: `Beyond` D9 (DERIVED in Document 6
given D8, HINT); `share` (form: A3.2 at arrival with the boost at the receiver, IMPORT reduced, as
6.6 (I4) (ii); `σ` in a changing arrangement: STUB-AT-ONCE-5); `epsOwn` (msg_317, W-0051, HINT;
A3.2, DEFINITION); `γ f = e` for members (BRIDGE C2, Document 10 3.3 (vi): DERIVED for still
arrangements); `ρ = 1` on members (`native_clock`, CODEX_REPLY_02 claim D, checked AGREE in
CHECK-PAST-ZERO-2); `dT = e·dt_A` at a fixed place (CHECK-PAST-ZERO-2 point 3, BEYOND T4.1).
-/

open Filter Topology

namespace EdgeClock

/-! ## 0. Definitions -/

/-- **D9** (BOUNDARY_DERIVATION, Part D; CB-L3 `onOrBeyond`, with the share): a sender lies on or
beyond the edge of an observer exactly when the largest own energy `Ecap` times the share `s` is at
most the observer's floor `ε` in its own units. DEFINITION; its reading as the edge of what the
observer registers is D8 (HINT). -/
def Beyond (ε Ecap s : ℝ) : Prop := Ecap * s ≤ ε

/-- **The share** (BOUNDARY_DERIVATION D1, D2, (I4) (ii); M-4): `σ·c/φ`. DEFINITION. -/
noncomputable def share (σ c φ : ℝ) : ℝ := σ * c / φ

/-- **The floor `ħ/T_H`** of an observer whose own reading of `T_H` is `φ·TA` (msg_317, W-0051,
HINT; A3.2 for durations). DEFINITION. -/
noncomputable def epsOwn (hbar φ TA : ℝ) : ℝ := hbar / (φ * TA)

/-- **One edge for two observers**, for every positive sender factor and direction factor.
DEFINITION. -/
def SameEdge (hbar Ecap φi Ti φj Tj : ℝ) : Prop :=
  ∀ σ c : ℝ, 0 < σ → 0 < c →
    (Beyond (epsOwn hbar φi Ti) Ecap (share σ c φi) ↔ Beyond (epsOwn hbar φj Tj) Ecap (share σ c φj))

/-! ## 1. Steps -/

/-- A step: the edge condition, written without the observer's clock rate. Mathematics. -/
theorem beyond_iff (hbar Ecap φ T σ c : ℝ) (hφ : 0 < φ) (hT : 0 < T) :
    Beyond (epsOwn hbar φ T) Ecap (share σ c φ) ↔ Ecap * σ * c * T ≤ hbar := by
  unfold Beyond epsOwn share
  rw [le_div_iff₀ (mul_pos hφ hT)]
  have h : Ecap * (σ * c / φ) * (φ * T) = Ecap * σ * c * T * (φ / φ) := by ring
  rw [h, div_self hφ.ne', mul_one]

/-- A step: one edge exactly when one `T`. Mathematics. -/
theorem sameEdge_iff (hbar Ecap φi Ti φj Tj : ℝ) (hh : 0 < hbar) (hE : 0 < Ecap)
    (hφi : 0 < φi) (hTi : 0 < Ti) (hφj : 0 < φj) (hTj : 0 < Tj) :
    SameEdge hbar Ecap φi Ti φj Tj ↔ Ti = Tj := by
  unfold SameEdge
  simp only [beyond_iff hbar Ecap φi Ti _ _ hφi hTi, beyond_iff hbar Ecap φj Tj _ _ hφj hTj]
  have key : ∀ a b : ℝ, 0 < a → 0 < b →
      (∀ σ c : ℝ, 0 < σ → 0 < c → (Ecap * σ * c * a ≤ hbar ↔ Ecap * σ * c * b ≤ hbar)) →
        b ≤ a := by
    intro a b ha hb hab
    have hσ : 0 < hbar / (Ecap * a) := div_pos hh (mul_pos hE ha)
    have e1 : Ecap * (hbar / (Ecap * a)) * 1 * a = hbar := by
      field_simp
    have e2 : Ecap * (hbar / (Ecap * a)) * 1 * b = hbar * (b / a) := by
      field_simp
    have h2 := (hab _ 1 hσ one_pos).1 (le_of_eq e1)
    rw [e2] at h2
    have h3 : b / a ≤ 1 := le_of_mul_le_mul_left (by linarith : hbar * (b / a) ≤ hbar * 1) hh
    exact (div_le_one₀ ha).1 h3
  constructor
  · intro h
    have a1 := key Ti Tj hTi hTj h
    have a2 := key Tj Ti hTj hTi (fun σ c hσ hc => (h σ c hσ hc).symm)
    linarith
  · intro h σ c _ _
    rw [h]

/-- A step: one own floor exactly when one `φ·T`. Mathematics. -/
theorem epsOwn_eq_iff (hbar φi Ti φj Tj : ℝ) (hh : 0 < hbar)
    (hi : 0 < φi * Ti) (hj : 0 < φj * Tj) :
    epsOwn hbar φi Ti = epsOwn hbar φj Tj ↔ φi * Ti = φj * Tj := by
  unfold epsOwn
  rw [div_eq_div_iff hi.ne' hj.ne']
  constructor
  · intro h
    have := mul_left_cancel₀ hh.ne' h
    linarith
  · intro h
    rw [h]

/-! ## 2. The clock map (questions 1, 4, 5) -/

/-- **The clock map: whatever clock reads `T_H`, the edge depends on the observer only through
`T_H`'s value in A's units; one edge and one own floor exclude each other for observers with
different clock rates.**

For every index type `ι` of observers (any number, at any places, on platforms or in any motion),
each with its own clock rate `φ i > 0` in A's units (`f` on a platform, `f/γ` in any motion, M-4)
and the value `TA i > 0` of `T_H` in A's units for that observer (its own reading is `φ i · TA i`,
A3.2), with the floor `ε_i = ħ/(φ_i·TA_i)` (msg_317, W-0051, HINT):

* (E) for every sender factor `σ` and direction factor `c`: the sender lies on or beyond `i`'s edge
  exactly when `Ecap·σ·c·TA_i ≤ ħ`: `φ_i` cancels;
* (S) `i` and `j` have one edge exactly when `TA_i = TA_j`;
* (D8) `i` and `j` hold one own floor (D8: "the same number in every observer's own units")
  exactly when `φ_i·TA_i = φ_j·TA_j`;
* (X) if `φ_i ≠ φ_j`, they do not have both one edge and one own floor;
* (I) with one own floor, one edge exactly when `φ_i = φ_j`;
* (K) for a clock `K` on which `T_H` reads one number `TK > 0`, with `ρ_i > 0` the rate of `i`'s own
  clock on `K` (own reading `ρ_i·TK`, so `TA_i = ρ_i·TK/φ_i`): one edge for `i` and `j` exactly
  when `ρ_i/φ_i = ρ_j/φ_j` (`K` runs at one rate against A's clock, `φ/ρ`, at both); one own floor
  exactly when `ρ_i = ρ_j`.

Class: every index set, every positive `φ`, `TA`, `ρ`, `TK`, every `σ`, `c`, every `ħ > 0`,
`Ecap > 0`. No clock is chosen: (K) holds for every clock. GENERAL. -/
theorem clock_map {ι : Type*} (hbar Ecap : ℝ) (hh : 0 < hbar) (hE : 0 < Ecap)
    (φ TA : ι → ℝ) (hφ : ∀ i, 0 < φ i) (hT : ∀ i, 0 < TA i) :
    (∀ i σ c, Beyond (epsOwn hbar (φ i) (TA i)) Ecap (share σ c (φ i)) ↔
        Ecap * σ * c * TA i ≤ hbar) ∧
    (∀ i j, SameEdge hbar Ecap (φ i) (TA i) (φ j) (TA j) ↔ TA i = TA j) ∧
    (∀ i j, epsOwn hbar (φ i) (TA i) = epsOwn hbar (φ j) (TA j) ↔ φ i * TA i = φ j * TA j) ∧
    (∀ i j, φ i ≠ φ j →
        ¬ (SameEdge hbar Ecap (φ i) (TA i) (φ j) (TA j) ∧
          epsOwn hbar (φ i) (TA i) = epsOwn hbar (φ j) (TA j))) ∧
    (∀ i j, epsOwn hbar (φ i) (TA i) = epsOwn hbar (φ j) (TA j) →
        (SameEdge hbar Ecap (φ i) (TA i) (φ j) (TA j) ↔ φ i = φ j)) ∧
    (∀ (ρ : ι → ℝ) (TK : ℝ), (∀ i, 0 < ρ i) → 0 < TK → (∀ i, TA i = ρ i * TK / φ i) →
        (∀ i j, SameEdge hbar Ecap (φ i) (TA i) (φ j) (TA j) ↔ ρ i / φ i = ρ j / φ j) ∧
        (∀ i j, epsOwn hbar (φ i) (TA i) = epsOwn hbar (φ j) (TA j) ↔ ρ i = ρ j)) := by
  have hS : ∀ i j, SameEdge hbar Ecap (φ i) (TA i) (φ j) (TA j) ↔ TA i = TA j :=
    fun i j => sameEdge_iff hbar Ecap _ _ _ _ hh hE (hφ i) (hT i) (hφ j) (hT j)
  have hD : ∀ i j, epsOwn hbar (φ i) (TA i) = epsOwn hbar (φ j) (TA j) ↔
      φ i * TA i = φ j * TA j :=
    fun i j => epsOwn_eq_iff hbar _ _ _ _ hh (mul_pos (hφ i) (hT i)) (mul_pos (hφ j) (hT j))
  refine ⟨fun i σ c => beyond_iff hbar Ecap _ _ σ c (hφ i) (hT i), hS, hD, ?_, ?_, ?_⟩
  · intro i j hne ⟨hs, he⟩
    have h1 := (hS i j).1 hs
    have h2 := (hD i j).1 he
    rw [h1] at h2
    exact hne (mul_right_cancel₀ (hT j).ne' h2)
  · intro i j he
    rw [hS i j]
    have h2 := (hD i j).1 he
    constructor
    · intro h1
      rw [h1] at h2
      exact mul_right_cancel₀ (hT j).ne' h2
    · intro h1
      rw [h1] at h2
      exact mul_left_cancel₀ (hφ j).ne' h2
  · intro ρ TK hρ hTK hTA
    refine ⟨fun i j => ?_, fun i j => ?_⟩
    · rw [hS i j, hTA i, hTA j]
      rw [show ρ i * TK / φ i = ρ i / φ i * TK by ring,
        show ρ j * TK / φ j = ρ j / φ j * TK by ring]
      constructor
      · intro h
        exact mul_right_cancel₀ hTK.ne' h
      · intro h
        rw [h]
    · rw [hD i j, hTA i, hTA j]
      have hi := (hφ i).ne'
      have hj := (hφ j).ne'
      rw [show φ i * (ρ i * TK / φ i) = ρ i * TK by field_simp,
        show φ j * (ρ j * TK / φ j) = ρ j * TK by field_simp]
      constructor
      · intro h
        exact mul_right_cancel₀ hTK.ne' h
      · intro h
        rw [h]

/-! ## 3. The depth on the observer's own clock (question 1; msg_1406) -/

/-- **The depth on the observer's own clock, along the light's path.**

For every `C ≠ 0`, every observer's own clock rate `φ > 0` in A's units at the moment of arrival,
every path parameter interval `[a, b]`, every clock rate `F s` of the observer on a platform at the
place the light passes at parameter `s`, taken at the moment the light passes it (the arrangement
updated moment by moment: any values), and every rods' length rate `ℓ' s` along the path (the
distance over the rods, "over curved space", msg_1406):

* (D) `∫ (φ/F)·(ℓ'/C) = φ·∫ ℓ'/(C·F)`: the light's durations, each read by the observer on a
  platform where the light passes and converted into the observer's units (A3.2, D1), add to `φ`
  times the light time in A's units (the brief's `T_PB`; Document 6 D7);
* (P) the candidate's product: `share σ c φ · (φ·τA) = σ·c·τA`: the observer's clock rate cancels;
* (R) the relay (Document 10, T6.1, the transitive argument made explicit): over every chain of
  links, `Σ (φ/f_k)·Δτ_k = φ·Σ Δτ_k/f_k`, each link's own crossing time `Δτ_k` read on its own clock
  of rate `f_k` at its own moment; and the link ratios telescope, `∏ f_k/f_{k+1} = f_0/f_n`, for
  every assignment of moments (the index is used only inside this argument);
* (L) `C·depth − rods' length = ∫ (φ/F − 1)·ℓ'`; where the path lies at or below the observer's
  clock rate (`0 < F ≤ φ`) and `ℓ' ≥ 0`, the rods' length is at most `C` times the depth;
* (B) where `0 < F ≤ M` and `ℓ' ≥ 0` along the path (`C > 0`): the light time in A's units is at
  least the rods' length over `C·M`.

Class: every path, every rods, every clock rate along the path at any moments, every observer.
GENERAL. -/
theorem depth_on_own_clock (C φ : ℝ) (hC : C ≠ 0) (hφ : 0 < φ) (F ℓ' : ℝ → ℝ) (a b : ℝ) :
    ((∫ s in a..b, (φ / F s) * (ℓ' s / C)) = φ * ∫ s in a..b, ℓ' s / (C * F s)) ∧
    (∀ σ c τA : ℝ, share σ c φ * (φ * τA) = σ * c * τA) ∧
    (∀ (n : ℕ) (fk Δ : ℕ → ℝ),
        (∑ k ∈ Finset.range n, (φ / fk k) * Δ k) = φ * ∑ k ∈ Finset.range n, Δ k / fk k) ∧
    (∀ (n : ℕ) (fk : ℕ → ℝ), (∀ k, fk k ≠ 0) →
        ∏ k ∈ Finset.range n, fk k / fk (k + 1) = fk 0 / fk n) ∧
    (IntervalIntegrable (fun s => φ / F s * ℓ' s) MeasureTheory.volume a b →
      IntervalIntegrable ℓ' MeasureTheory.volume a b →
        C * (∫ s in a..b, (φ / F s) * (ℓ' s / C)) - ∫ s in a..b, ℓ' s =
          ∫ s in a..b, (φ / F s - 1) * ℓ' s) ∧
    (a ≤ b → IntervalIntegrable (fun s => φ / F s * ℓ' s) MeasureTheory.volume a b →
      IntervalIntegrable ℓ' MeasureTheory.volume a b →
      (∀ s ∈ Set.Icc a b, 0 < F s ∧ F s ≤ φ ∧ 0 ≤ ℓ' s) →
        (∫ s in a..b, ℓ' s) ≤ C * ∫ s in a..b, (φ / F s) * (ℓ' s / C)) ∧
    (∀ M : ℝ, 0 < C → 0 < M → a ≤ b →
      IntervalIntegrable (fun s => ℓ' s / (C * F s)) MeasureTheory.volume a b →
      IntervalIntegrable ℓ' MeasureTheory.volume a b →
      (∀ s ∈ Set.Icc a b, 0 < F s ∧ F s ≤ M ∧ 0 ≤ ℓ' s) →
        (∫ s in a..b, ℓ' s) / (C * M) ≤ ∫ s in a..b, ℓ' s / (C * F s)) := by
  -- (D)
  have hD : (∫ s in a..b, (φ / F s) * (ℓ' s / C)) = φ * ∫ s in a..b, ℓ' s / (C * F s) := by
    rw [← intervalIntegral.integral_const_mul]
    congr 1
    ext s
    ring
  -- C times the depth is the integral of (φ/F)·ℓ'
  have hCD : C * (∫ s in a..b, (φ / F s) * (ℓ' s / C)) = ∫ s in a..b, φ / F s * ℓ' s := by
    rw [← intervalIntegral.integral_const_mul]
    congr 1
    ext s
    field_simp
  refine ⟨hD, ?_, ?_, ?_, ?_, ?_, ?_⟩
  -- (P)
  · intro σ c τA
    unfold share
    have := hφ.ne'
    field_simp
  -- (R) the sum
  · intro n fk Δ
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    ring
  -- (R) the telescoping product
  · intro n fk hfk
    induction n with
    | zero => simp [div_self (hfk 0)]
    | succ m ih =>
      rw [Finset.prod_range_succ, ih, div_mul_div_cancel₀ (hfk m)]
  -- (L) the identity
  · intro h1 h2
    rw [hCD, ← intervalIntegral.integral_sub h1 h2]
    congr 1
    ext s
    ring
  -- (L) the inequality
  · intro hab h1 h2 hpath
    rw [hCD]
    apply intervalIntegral.integral_mono_on hab h2 h1
    intro s hs
    obtain ⟨hF, hFφ, hl⟩ := hpath s hs
    have : 1 ≤ φ / F s := (one_le_div hF).2 hFφ
    nlinarith
  -- (B)
  · intro M hCpos hM hab h1 h2 hpath
    rw [← intervalIntegral.integral_div]
    apply intervalIntegral.integral_mono_on hab (h2.div_const _) h1
    intro s hs
    obtain ⟨hF, hFM, hl⟩ := hpath s hs
    exact div_le_div_of_nonneg_left hl (mul_pos hCpos hF)
      (mul_le_mul_of_nonneg_left hFM hCpos.le)

/-! ## 4. Members of one free family (question 3) -/

/-- **Members of one free family: zero energy required between them, twice the platforms'
integral of f · dr in their clock rates, and different edges.**

For every index type `ι` of members of one free family, each at a place with clock rate `f i > 0`
in A's units and with energy factor `γ i > 0` relative to the observer on the platform there, the
family's one energy factor `γ_i·f_i = e > 0` (BRIDGE C2; Document 10, 3.3 (vi); DERIVED for still
arrangements), and every `ħ, Ecap, TK > 0`:

* (J) `ln(γ_j f_j) − ln(γ_i f_i) = 0`: the integral of f · dr of the energy required between two
  members (`fdrRequired`, `Proofs/General/Circumstances.lean`) is zero;
* (φ) a member's own clock rate in A's units (M-4) is `f/γ = f²/e`;
* (I) `ln(f_j/γ_j) − ln(f_i/γ_i) = 2·(ln f_j − ln f_i)`: the integral of f · dr between two members,
  the work that changes the motion included (`fdrBetween`; 6.6's accounting across the motion), is
  twice the integral between their places;
* (M) `ln γ_j − ln γ_i = −(ln f_j − ln f_i)`: the motion's term (ln γ across the motion) is equal
  and opposite to the places' term;
* (I0) that integral is zero exactly when the clock rates at their places agree, exactly when their
  speeds agree;
* (v) a member's speed relative to the platform at its place: `γ²(1 − β²) = 1` gives
  `β² = 1 − f²/e²`;
* (sh) the share of a quantum from member `i` (leaving with direction factor `cs > 0`) to member
  `j` (arriving with `cr`): `(f_i/f_j)²·(cr/cs)`; and the round trip `i → j → i` is
  `(cr·cr')/(cs·cs')`: the clock rates cancel, only the direction factors remain;
* (Tm) `T_H` read as one number `TK` on the family's time (own rate `ρ = 1` on every member,
  `native_clock`): one own floor `ħ/TK` for every member, and two members have one edge exactly when
  the clock rates at their places agree;
* (Tp) `T_H` read on the family's time by observers on platforms (own rate `ρ = f/e`, since
  `dT = e·dt_A` at a fixed place, and `φ = f`): every two observers on platforms have one edge,
  and they hold one own floor exactly when their clock rates agree.

Class: every index set of members, every positive clock rate and energy factor with one `e`, every
direction factor, every `ħ, Ecap, TK > 0`, every pair of observers on platforms. GENERAL. -/
theorem free_family_edges {ι : Type*} (e hbar Ecap TK : ℝ) (he : 0 < e) (hh : 0 < hbar)
    (hE : 0 < Ecap) (hTK : 0 < TK) (f γ : ι → ℝ) (hf : ∀ i, 0 < f i) (hγ : ∀ i, 0 < γ i)
    (hfam : ∀ i, γ i * f i = e) :
    (∀ i j, Real.log (γ j * f j) - Real.log (γ i * f i) = 0) ∧
    (∀ i, f i / γ i = f i ^ 2 / e) ∧
    (∀ i j, Real.log (f j / γ j) - Real.log (f i / γ i) =
        2 * (Real.log (f j) - Real.log (f i))) ∧
    (∀ i j, Real.log (γ j) - Real.log (γ i) = -(Real.log (f j) - Real.log (f i))) ∧
    (∀ i j, (Real.log (f j / γ j) - Real.log (f i / γ i) = 0 ↔ f i = f j) ∧
        (f i = f j ↔ γ i = γ j)) ∧
    (∀ i (β2 : ℝ), γ i ^ 2 * (1 - β2) = 1 → β2 = 1 - f i ^ 2 / e ^ 2) ∧
    (∀ i j (cs cr : ℝ), 0 < cs →
        share (f i / (γ i * cs)) cr (f j / γ j) = (f i / f j) ^ 2 * (cr / cs)) ∧
    (∀ i j (cs cr cs' cr' : ℝ), 0 < cs → 0 < cs' →
        share (f i / (γ i * cs)) cr (f j / γ j) * share (f j / (γ j * cs')) cr' (f i / γ i) =
          (cr * cr') / (cs * cs')) ∧
    (∀ i j, epsOwn hbar (f i / γ i) (1 * TK / (f i / γ i)) = hbar / TK ∧
        (SameEdge hbar Ecap (f i / γ i) (1 * TK / (f i / γ i)) (f j / γ j) (1 * TK / (f j / γ j))
          ↔ f i = f j)) ∧
    (∀ p q : ℝ, 0 < p → 0 < q →
        SameEdge hbar Ecap p (p / e * TK / p) q (q / e * TK / q) ∧
        (epsOwn hbar p (p / e * TK / p) = epsOwn hbar q (q / e * TK / q) ↔ p = q)) := by
  have hγe : ∀ i, γ i = e / f i := fun i => by
    rw [eq_div_iff (hf i).ne']; exact hfam i
  have hφ : ∀ i, f i / γ i = f i ^ 2 / e := fun i => by
    rw [hγe i]; have := (hf i).ne'; have := he.ne'; field_simp
  have hφpos : ∀ i, 0 < f i / γ i := fun i => div_pos (hf i) (hγ i)
  have hlogφ : ∀ i, Real.log (f i / γ i) = 2 * Real.log (f i) - Real.log e := fun i => by
    rw [hφ i, Real.log_div (pow_pos (hf i) 2).ne' he.ne', Real.log_pow]
    push_cast; ring
  have hlogγ : ∀ i, Real.log (γ i) = Real.log e - Real.log (f i) := fun i => by
    rw [hγe i, Real.log_div he.ne' (hf i).ne']
  refine ⟨?_, hφ, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  -- (J)
  · intro i j
    rw [hfam i, hfam j, sub_self]
  -- (I)
  · intro i j
    rw [hlogφ i, hlogφ j]; ring
  -- (M)
  · intro i j
    rw [hlogγ i, hlogγ j]; ring
  -- (I0)
  · intro i j
    constructor
    · rw [hlogφ i, hlogφ j]
      constructor
      · intro h
        have h' : Real.log (f i) = Real.log (f j) := by linarith
        exact Real.log_injOn_pos (Set.mem_Ioi.2 (hf i)) (Set.mem_Ioi.2 (hf j)) h'
      · intro h
        rw [h]; ring
    · rw [hγe i, hγe j]
      constructor
      · intro h; rw [h]
      · intro h
        have h1 := (div_eq_div_iff (hf i).ne' (hf j).ne').1 h
        have h2 : f j = f i := mul_left_cancel₀ he.ne' h1
        exact h2.symm
  -- (v)
  · intro i β2 h
    have hg := (hγ i).ne'
    have he2 : f i ^ 2 / e ^ 2 = 1 / γ i ^ 2 := by
      rw [← hfam i]; have := (hf i).ne'; field_simp
    rw [he2]
    field_simp
    nlinarith [h]
  -- (sh)
  · intro i j cs cr hcs
    unfold share
    rw [hγe i, hγe j]
    have := (hf i).ne'; have := (hf j).ne'; have := he.ne'; have := hcs.ne'
    field_simp
  -- round trip
  · intro i j cs cr cs' cr' hcs hcs'
    unfold share
    rw [hγe i, hγe j]
    have := (hf i).ne'; have := (hf j).ne'; have := he.ne'; have := hcs.ne'; have := hcs'.ne'
    field_simp
  -- (Tm)
  · intro i j
    have hTi : 0 < 1 * TK / (f i / γ i) := div_pos (by linarith) (hφpos i)
    have hTj : 0 < 1 * TK / (f j / γ j) := div_pos (by linarith) (hφpos j)
    constructor
    · unfold epsOwn
      have hx := hφpos i
      have hcancel : ∀ x : ℝ, 0 < x → x * (1 * TK / x) = TK := by
        intro x hx'
        have := hx'.ne'
        field_simp
      rw [hcancel _ hx]
    · rw [sameEdge_iff hbar Ecap _ _ _ _ hh hE (hφpos i) hTi (hφpos j) hTj]
      rw [hφ i, hφ j]
      have hfi2 := pow_pos (hf i) 2
      have hfj2 := pow_pos (hf j) 2
      constructor
      · intro h
        have h0 : TK * (f j ^ 2 / e) = TK * (f i ^ 2 / e) := by
          rw [one_mul, div_eq_div_iff (div_pos hfi2 he).ne' (div_pos hfj2 he).ne'] at h
          exact h
        have h1 : f j ^ 2 / e = f i ^ 2 / e := mul_left_cancel₀ hTK.ne' h0
        have h2 : f j ^ 2 = f i ^ 2 := by
          rw [div_left_inj₀ he.ne'] at h1
          exact h1
        exact ((sq_eq_sq₀ (hf j).le (hf i).le).1 h2).symm
      · intro h
        rw [h]
  -- (Tp)
  · intro p q hp hq
    have hTp : 0 < p / e * TK / p := div_pos (mul_pos (div_pos hp he) hTK) hp
    have hTq : 0 < q / e * TK / q := div_pos (mul_pos (div_pos hq he) hTK) hq
    have ep : p / e * TK / p = TK / e := by have := hp.ne'; have := he.ne'; field_simp
    have eq' : q / e * TK / q = TK / e := by have := hq.ne'; have := he.ne'; field_simp
    constructor
    · rw [sameEdge_iff hbar Ecap _ _ _ _ hh hE hp hTp hq hTq, ep, eq']
    · rw [epsOwn_eq_iff hbar _ _ _ _ hh (mul_pos hp hTp) (mul_pos hq hTq), ep, eq']
      constructor
      · intro h
        exact mul_right_cancel₀ (div_pos hTK he).ne' h
      · intro h
        rw [h]

/-! ## 5. `T_H` read as each observer's own depth of its own edge (questions 1, 2, 4, 5) -/

/-- **The own-depth reading.** For every index type `ι` of observers with own clock rates
`φ i > 0` in A's units and the light time `τ i > 0` in A's units from the observer's edge to its
place, `T_H` read as the observer's own depth `φ_i·τ_i` (the brief's `T_PB`; P-ID with the own
clock; `depth_on_own_clock` (D)):

* (O1) the edge depends on the observer only through `τ`: `Ecap·σ·c·τ_i ≤ ħ`; its clock rate
  cancels;
* (O2) pointwise (for every sender at light time `τx` in A's units from the observer's place): the
  candidate's product `Ecap·s·T` is `Ecap·σ·c·τx`, which does not hold `φ`;
* (O3) one edge exactly when one `τ`; observers with different clock rates and one `τ` (for every
  two observers at one place in relative motion, whose light paths are one) have one edge and hold
  different own floors;
* (O4) one own floor exactly when `φ_i·τ_i = φ_j·τ_j`; for observers with one clock rate (joined by
  a zero integral of f · dr), exactly when one `τ`; in general exactly when `τ_j/τ_i = φ_i/φ_j`;
* (O5) for every sequence of observers whose clock rates are at least `m > 0` and whose light times
  have no bound: for every `T_H` some observer's own depth exceeds it, and their floors tend to zero.

Class: every index set, every positive `φ`, `τ`, every `σ`, `c`, every sequence of observers.
GENERAL. -/
theorem own_depth_reading {ι : Type*} (hbar Ecap : ℝ) (hh : 0 < hbar) (hE : 0 < Ecap)
    (φ τ : ι → ℝ) (hφ : ∀ i, 0 < φ i) (hτ : ∀ i, 0 < τ i) :
    (∀ i σ c, Beyond (epsOwn hbar (φ i) (τ i)) Ecap (share σ c (φ i)) ↔
        Ecap * σ * c * τ i ≤ hbar) ∧
    (∀ i, ∀ σ c τx : ℝ, Ecap * share σ c (φ i) * (φ i * τx) = Ecap * σ * c * τx) ∧
    (∀ i j, SameEdge hbar Ecap (φ i) (τ i) (φ j) (τ j) ↔ τ i = τ j) ∧
    (∀ i j, φ i ≠ φ j → τ i = τ j →
        SameEdge hbar Ecap (φ i) (τ i) (φ j) (τ j) ∧
          epsOwn hbar (φ i) (τ i) ≠ epsOwn hbar (φ j) (τ j)) ∧
    (∀ i j, epsOwn hbar (φ i) (τ i) = epsOwn hbar (φ j) (τ j) ↔ φ i * τ i = φ j * τ j) ∧
    (∀ i j, φ i = φ j → (epsOwn hbar (φ i) (τ i) = epsOwn hbar (φ j) (τ j) ↔ τ i = τ j)) ∧
    (∀ i j, epsOwn hbar (φ i) (τ i) = epsOwn hbar (φ j) (τ j) ↔ τ j / τ i = φ i / φ j) ∧
    (∀ (u : ℕ → ι) (m : ℝ), 0 < m → (∀ n, m ≤ φ (u n)) →
        Tendsto (fun n => τ (u n)) atTop atTop →
        (∀ TH : ℝ, ∃ n, TH < φ (u n) * τ (u n)) ∧
        Tendsto (fun n => epsOwn hbar (φ (u n)) (τ (u n))) atTop (𝓝 0)) := by
  obtain ⟨hE1, hS, hD, hX, -, -⟩ := clock_map hbar Ecap hh hE φ τ hφ hτ
  refine ⟨hE1, ?_, hS, ?_, hD, ?_, ?_, ?_⟩
  -- (O2)
  · intro i σ c τx
    unfold share
    have := (hφ i).ne'
    field_simp
  -- (O3)
  · intro i j hne heq
    have hs : SameEdge hbar Ecap (φ i) (τ i) (φ j) (τ j) := (hS i j).2 heq
    exact ⟨hs, fun he => hX i j hne ⟨hs, he⟩⟩
  -- (O4) one clock rate
  · intro i j hφeq
    rw [hD i j, hφeq]
    constructor
    · intro h; exact mul_left_cancel₀ (hφ j).ne' h
    · intro h; rw [h]
  -- (O4) the ratio form
  · intro i j
    rw [hD i j, div_eq_div_iff (hτ i).ne' (hφ j).ne']
    constructor
    · intro h; linarith
    · intro h; linarith
  -- (O5)
  · intro u m hm hlow hlim
    have hprod : Tendsto (fun n => φ (u n) * τ (u n)) atTop atTop := by
      have h1 : Tendsto (fun n => m * τ (u n)) atTop atTop := hlim.const_mul_atTop hm
      refine tendsto_atTop_mono (fun n => ?_) h1
      exact mul_le_mul_of_nonneg_right (hlow n) (hτ (u n)).le
    refine ⟨fun TH => ?_, ?_⟩
    · obtain ⟨n, hn⟩ := (tendsto_atTop.1 hprod (TH + 1)).exists
      exact ⟨n, by linarith⟩
    · unfold epsOwn
      exact (tendsto_const_nhds (x := hbar)).div_atTop hprod

/-! ## 6. One member of each class (satisfiability witnesses; they carry no physics) -/

/-- (X) is not empty: two observers with different clock rates and one `TA` share an edge and hold
different floors. -/
example : SameEdge 1 1 1 1 2 1 ∧ epsOwn 1 1 1 ≠ epsOwn 1 2 1 := by
  have h := clock_map (ι := Bool) 1 1 one_pos one_pos (fun b => if b then 1 else 2)
    (fun _ => 1) (fun b => by cases b <;> norm_num) (fun _ => one_pos)
  have hs : SameEdge 1 1 1 1 2 1 := by simpa using (h.2.1 true false).2 rfl
  refine ⟨hs, ?_⟩
  unfold epsOwn; norm_num

example : (∫ s in (0:ℝ)..1, ((1:ℝ) / (fun _ => (1:ℝ)) s) * ((fun _ => (1:ℝ)) s / 1)) =
    1 * ∫ s in (0:ℝ)..1, (fun _ => (1:ℝ)) s / (1 * (fun _ => (1:ℝ)) s) :=
  (depth_on_own_clock 1 1 one_ne_zero one_pos (fun _ => 1) (fun _ => 1) 0 1).1

/-- A free family with two members at places of different clock rate (`e = 1`; `f = 1/2, γ = 2`
and `f = 1, γ = 1`): `I = 2W ≠ 0`, `J = 0`. -/
example : Real.log ((1:ℝ) / 1) - Real.log ((1/2:ℝ) / 2) =
    2 * (Real.log 1 - Real.log (1/2:ℝ)) := by
  have h := free_family_edges (ι := Bool) 1 1 1 1 one_pos one_pos one_pos one_pos
    (fun b => if b then 1/2 else 1) (fun b => if b then 2 else 1)
    (fun b => by cases b <;> norm_num) (fun b => by cases b <;> norm_num)
    (fun b => by cases b <;> norm_num)
  simpa using h.2.2.1 true false

/-- Observers with clock rate 1 and light times `n + 1`: no one `T_H`. -/
example : ∀ TH : ℝ, ∃ n : ℕ, TH < (fun _ : ℕ => (1:ℝ)) (id n) * (fun n : ℕ => (n:ℝ) + 1) (id n) := by
  have h := own_depth_reading (ι := ℕ) 1 1 one_pos one_pos (fun _ => 1) (fun n => (n:ℝ) + 1)
    (fun _ => one_pos) (fun n => by positivity)
  have hlim : Tendsto (fun n : ℕ => (fun n : ℕ => (n:ℝ) + 1) (id n)) atTop atTop :=
    tendsto_atTop_add_const_right _ 1 tendsto_natCast_atTop_atTop
  exact (h.2.2.2.2.2.2.2 id 1 one_pos (fun _ => le_refl _) hlim).1

/-! ## 7. Axioms -/

#print axioms beyond_iff
#print axioms sameEdge_iff
#print axioms epsOwn_eq_iff
#print axioms clock_map
#print axioms depth_on_own_clock
#print axioms free_family_edges
#print axioms own_depth_reading

end EdgeClock
