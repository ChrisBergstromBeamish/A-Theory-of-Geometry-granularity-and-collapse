import MinimumScale.LeastStep
import MinimumScale.InsideSource

/-! # FREEZE-PREP-3 core `Round3_GCCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-GC (collapse-minimum-step a2), added by the coordinator's message after FIX-DERIVE-GC: the general, unconditional cards at the corrected strength, c4 NEAREST-IND (GC-2 with its class, the iffs on A8 at every k, and GC-3) and c4b BETWEEN (GC-2 (b)). Not here: c5 (GC-1) and GC-4 (i), call chains; c6 (GC-4 (ii)) and c7, conditional on the rebuilt page. The helper `measurable_phase` (the scratch's copy of TickScratch.measurable_phase), which the definition `translate` uses, is kept with its proof and is not proposed. Source: the fixed scratch DeriveGC.lean (compiled copy DeriveGC_fix_copy.lean).
Source file: `LEAN/patterns_codex2/fix_gc/DeriveGC_fix_copy.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns env lean` (no build). -/

set_option linter.unusedVariables false

/-!
# DERIVE-GC scratch (`collapse-minimum-step` a2): the general counterexamples GC-1 to GC-4

Scratch for `docs\collapse-minimum-step\derive\DERIVE-GC.md` (theory_repo). Compiled with
`lake -d LEAN\patterns env lean DeriveGC.lean`, run in this folder. Not a library
file, not built, nothing public. The mathematics is load bearing; every docstring is narrative
only (msg_993).

Class of every statement: every `Packet μ` of `MinimumScale.MS` (any mode type, any mode measure:
the sum measure `Measure.count` for a finite or countable family, any other measure for a
continuous one; a sequence of packets is on one mode measure for the whole sequence, as
`least_step_bound` takes it), every sequence of packets, every sequence of steps, every threshold
`η`, and every observer's class: each statement holds for every value of the observer's own
comparison speed `c`, unit `s`, cap `cap` and threshold bound `ηmax`.

Section A holds local copies, word for word except that six of them (`scaleTime`, `scaleTime_Q`,
`scaleTime_E`, `scaleTime_pairing`, `scaleSpace`, `no_space_floor_without_inside`) leave out the
binder `{μ : Measure ι}`, which the file's `variable` line supplies (the statements are the same),
of statements proved in two other scratch files; each names its source. They are copies so that
this file compiles on its own; they are not new proofs, and they are cited, not carded, in the
derivation. (FIX-DERIVE-GC, correction 7 of CHECK-DERIVE-GC.)

Section I (FIX-DERIVE-GC, 6 December 2026) carries in, byte for byte as the checker wrote them, the
checker's own Lean of CHECK-DERIVE-GC (`CHECK-DERIVE-GC_work\CheckGC_extra.lean`, namespace
`MinimumScale.MS.GCScratch.Check`): 28 theorems that show no hypothesis set is empty, that A8 at
every `k` cannot be dropped from GC-2's equivalence, the two-point modulus with any wave vectors,
and the link of c7's realization to the packet's pairing (`finite_link`); and its `#same_type`
command, which compares each instance's type with the SPECIFIC statement on file. They carry no
result; `#print axioms` follows for each.
-/

namespace MinimumScale.MS.GCScratch

open MeasureTheory
open scoped RealInnerProductSpace
open Packet

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

/-! ## A. Local copies (DERIVE-TICK's scratch `DeriveTick.lean` as fixed; CHECK-DERIVE-GRAIN-PREMISE's
`CheckGrain.lean`). Each is a copy; the holder is the file named. -/

/-- Copy of `TickScratch.measurable_phase` (`DeriveTick.lean` 65). -/
theorem measurable_phase (P : Packet μ) (x : Space) (t : ℝ) : Measurable (P.phase x t) :=
  (P.measurable_projection x).sub (P.measurable_ω.mul_const _)

/-! ## B. GC-2 and GC-3: NEAREST against the route's hypotheses (card c4) -/

/-- The configurations that start at `c0` and step by `σ k` at each `k`. -/
def cfgOf (c0 : Space × ℝ) (σ : ℕ → Space × ℝ) (k : ℕ) : Space × ℝ :=
  c0 + ∑ i ∈ Finset.range k, σ i

/-- **GC-2, the route's hypotheses do not give NEAREST.** For every sequence of packets meeting
A1, A6, A7 and CB-INSIDE as `least_step_bound` takes them, every sequence of passing steps `σ`,
and every `k₀` at which `σ k₀` is longer than some passing step `s₁` of the packet before it: the
configurations that start anywhere and step by `σ` meet every hypothesis of `least_step_bound`
(so its strict floor), and fail NEAREST. GENERAL: every packet, every mode measure (one for the
whole sequence, as `least_step_bound` takes it; packets on different mode measures are carried to
one by the disjoint union of their mode types, by hand: FIX-DERIVE-GC, correction 8), every
sequence, every observer's constants. -/
theorem route_hypotheses_not_nearest (Pk : ℕ → Packet μ) (σ : ℕ → Space × ℝ) (c0 : Space × ℝ)
    {s c cap η ηmax : ℝ} {k₀ : ℕ} {s₁ : Space × ℝ}
    (hσ : ∀ k, σ k ∈ LeastStep.Pass (Pk k) η)
    (hs₁ : s₁ ∈ LeastStep.Pass (Pk k₀) η) (hlt : LeastStep.d c s₁ < LeastStep.d c (σ k₀))
    (hIn : ∀ k, (Pk k).ReadInside c)
    (hA1 : ∀ k, ∃ n : ℕ+, (Pk k).Q = (n : ℝ) * s) (hA6 : ∀ k, 0 < (Pk k).E ∧ (Pk k).E ≤ cap)
    (hA7 : η ≤ ηmax ∧ ηmax < 1) (hs : 0 < s) (hc : 0 < c) :
    cfgOf c0 σ 0 = c0 ∧
      (∀ k, cfgOf c0 σ (k + 1) - cfgOf c0 σ k ∈ LeastStep.Pass (Pk k) η) ∧
      (∀ k, (1 - ηmax) * s * c / cap < LeastStep.d c (cfgOf c0 σ (k + 1) - cfgOf c0 σ k)) ∧
      ¬ LeastStep.Nearest c η (cfgOf c0 σ) Pk := by
  sorry

/-- **GC-3, NEAREST is consistent with the route's hypotheses.** For every sequence of packets
meeting A1, A6, A7, CB-INSIDE and A8 at every `k`, and every start: the configurations whose every
step is a least passing step of the packet before it meet every hypothesis of `least_step_bound`,
its strict floor, NEAREST, and `least_step`'s equality. GENERAL. -/
theorem nearest_consistent (Pk : ℕ → Packet μ) (c0 : Space × ℝ) {s c cap η ηmax : ℝ}
    (hA8 : ∀ k, (LeastStep.Pass (Pk k) η).Nonempty)
    (hIn : ∀ k, (Pk k).ReadInside c)
    (hA1 : ∀ k, ∃ n : ℕ+, (Pk k).Q = (n : ℝ) * s) (hA6 : ∀ k, 0 < (Pk k).E ∧ (Pk k).E ≤ cap)
    (hA7 : η ≤ ηmax ∧ ηmax < 1) (hs : 0 < s) (hc : 0 < c) :
    ∃ cfg : ℕ → Space × ℝ, cfg 0 = c0 ∧
      (∀ k, cfg (k + 1) - cfg k ∈ LeastStep.Pass (Pk k) η) ∧
      (∀ k, (1 - ηmax) * s * c / cap < LeastStep.d c (cfg (k + 1) - cfg k)) ∧
      LeastStep.Nearest c η cfg Pk ∧
      (∀ k, LeastStep.d c (cfg (k + 1) - cfg k) =
        sInf (LeastStep.d c '' LeastStep.Pass (Pk k) η)) := by
  sorry

/-- **GC-2's class, exactly.** For every sequence of packets with A8 at every `k`: some
configurations step by passing steps and fail NEAREST exactly when some packet of the sequence has
two passing steps of different combined length. No hypothesis on the packets' action, energy or
wave vectors enters: A1, A6, A7 and CB-INSIDE constrain the packets, never the choice among their
passing steps. GENERAL. -/
theorem not_nearest_iff (Pk : ℕ → Packet μ) {c η : ℝ}
    (hA8 : ∀ k, (LeastStep.Pass (Pk k) η).Nonempty) :
    (∃ cfg : ℕ → Space × ℝ, (∀ k, cfg (k + 1) - cfg k ∈ LeastStep.Pass (Pk k) η) ∧
        ¬ LeastStep.Nearest c η cfg Pk) ↔
      ∃ k, ∃ s₁ ∈ LeastStep.Pass (Pk k) η, ∃ s₂ ∈ LeastStep.Pass (Pk k) η,
        LeastStep.d c s₁ < LeastStep.d c s₂ := by
  sorry

/-- **When the route's hypotheses do force NEAREST, exactly.** For every sequence of packets with
A8 at every `k`: every configurations that step by passing steps meet NEAREST exactly when, at every
`k`, every passing step of the packet before has one and the same combined length. GENERAL. -/
theorem nearest_forced_iff (Pk : ℕ → Packet μ) {c η : ℝ}
    (hA8 : ∀ k, (LeastStep.Pass (Pk k) η).Nonempty) :
    (∀ cfg : ℕ → Space × ℝ, (∀ k, cfg (k + 1) - cfg k ∈ LeastStep.Pass (Pk k) η) →
        LeastStep.Nearest c η cfg Pk) ↔
      ∀ k, ∀ s₁ ∈ LeastStep.Pass (Pk k) η, ∀ s₂ ∈ LeastStep.Pass (Pk k) η,
        LeastStep.d c s₁ = LeastStep.d c s₂ := by
  sorry

/-! ### Whole classes inside GC-2's class: a packet with two passing steps of different length -/

/-- **Class K-a.** Every packet with a step at which its pairing is strictly below the threshold
has two passing steps of different combined length (the step, and a nearby one with a longer
time part). GENERAL: every packet, every mode measure, every `η`, every `c > 0`. -/
theorem two_lengths_of_interior (P : Packet μ) {c η : ℝ} (hc : 0 < c) {s₀ : Space × ℝ}
    (hlt : ‖P.pairing s₀.1 s₀.2‖ < η) :
    s₀ ∈ LeastStep.Pass P η ∧
      ∃ s₂ ∈ LeastStep.Pass P η, LeastStep.d c s₀ < LeastStep.d c s₂ := by
  sorry

/-- **Class K-b.** Every packet whose passing steps are not bounded has, beside any passing step, a
longer one. GENERAL. -/
theorem two_lengths_of_unbounded (P : Packet μ) {c η : ℝ} (hc : 0 < c) {s₀ : Space × ℝ}
    (hunb : ¬ Bornology.IsBounded (LeastStep.Pass P η)) :
    ∃ s₂ ∈ LeastStep.Pass P η, LeastStep.d c s₀ < LeastStep.d c s₂ := by
  sorry

/-- **Class K-c.** Every packet whose occupied wave vectors are all orthogonal to one direction
`u ≠ 0` (wave vectors in a plane, along one line, or zero) carries every passing step along `u`,
and so has, beside any passing step, a longer one. GENERAL. -/
theorem two_lengths_of_flat (P : Packet μ) {c η : ℝ} {u : Space} (hu : u ≠ 0)
    (hflat : ∀ᵐ j ∂μ, P.b j ≠ 0 → ⟪P.k j, u⟫ = 0) {s₀ : Space × ℝ}
    (hs₀ : s₀ ∈ LeastStep.Pass P η) :
    (∀ r : ℝ, (s₀.1 + r • u, s₀.2) ∈ LeastStep.Pass P η) ∧
      ∃ s₂ ∈ LeastStep.Pass P η, LeastStep.d c s₀ < LeastStep.d c s₂ := by
  sorry

/-! ## C. GC-2 (b): "nothing admissible lies between" does not give NEAREST -/

/-- A3's translate of a packet by the step `a`: each coefficient times its phase factor. -/
noncomputable def translate (P : Packet μ) (a : Space × ℝ) : Packet μ where
  b := fun j => P.b j * phasor (P.phase a.1 a.2 j)
  k := P.k
  ω := P.ω
  measurable_b := P.measurable_b.mul (Complex.continuous_exp.measurable.comp
    (measurable_const.mul (Complex.continuous_ofReal.measurable.comp (measurable_phase P a.1 a.2))))
  measurable_projection := P.measurable_projection
  measurable_ω := P.measurable_ω
  nonneg_ω := P.nonneg_ω
  action_finite := by
    refine P.action_finite.congr (Filter.Eventually.of_forall fun j => ?_)
    simp only [norm_mul, phasor_norm, mul_one]
  energy_finite := by
    refine P.energy_finite.congr (Filter.Eventually.of_forall fun j => ?_)
    simp only [norm_mul, phasor_norm, mul_one]

/-- **The translated configuration has the same pairing.** A3 keeps every |b_j|, so the packet of
the configuration reached by a step passes exactly the same steps. GENERAL. -/
theorem translate_pairing (P : Packet μ) (a : Space × ℝ) (x : Space) (t : ℝ) :
    (translate P a).pairing x t = P.pairing x t := by
  sorry

theorem pass_translate (P : Packet μ) (a : Space × ℝ) (η : ℝ) :
    LeastStep.Pass (translate P a) η = LeastStep.Pass P η := by
  sorry

/-- **Nothing admissible between, on every packet whose pairing has modulus |cos Θ| for an additive
Θ.** For every such packet and every `0 ≤ η < 1/2`: no passing step minus a passing step passes.
GENERAL over the class (every packet with half its action at each of two points of wave vector and
frequency; DERIVE-TICK's band family with zero wavenumber is the case `Θ(x, t) = (ωhi − ωlo)t/2`).
An additive Θ with |cos Θ| = |A| is linear (by hand; FIX-DERIVE-GC, correction 11), so this
additive class is the linear class. -/
theorem between_of_cos (P : Packet μ) (Θ : Space × ℝ → ℝ) (hΘ : ∀ a b, Θ (a - b) = Θ a - Θ b)
    (hP : ∀ s : Space × ℝ, ‖P.pairing s.1 s.2‖ = |Real.cos (Θ s)|) {η : ℝ} (hη0 : 0 ≤ η)
    (hη : η < 1 / 2) :
    ∀ s₂ ∈ LeastStep.Pass P η, ∀ s ∈ LeastStep.Pass P η, s₂ - s ∉ LeastStep.Pass P η := by
  sorry

/-- **The threshold 1/2 is exact.** On every packet of the class whose `Θ` takes every real value
(for the band family with zero wavenumber, every packet with ωhi > ωlo), "no passing step minus a
passing step passes" holds exactly when `η < 1/2`. GENERAL over the class. -/
theorem between_iff_of_cos (P : Packet μ) (Θ : Space × ℝ → ℝ) (hΘ : ∀ a b, Θ (a - b) = Θ a - Θ b)
    (hΘs : Function.Surjective Θ)
    (hP : ∀ s : Space × ℝ, ‖P.pairing s.1 s.2‖ = |Real.cos (Θ s)|) {η : ℝ} (hη0 : 0 ≤ η) :
    (∀ s₂ ∈ LeastStep.Pass P η, ∀ s ∈ LeastStep.Pass P η, s₂ - s ∉ LeastStep.Pass P η) ↔
      η < 1 / 2 := by
  sorry

/-- **GC-2 (b).** On every sequence of packets whose pairings have modulus |cos L_k| for additive
`L_k`, at every `0 ≤ η < 1/2`: every configurations that step by passing steps have nothing
admissible strictly between successive configurations (no step `s` from configuration k passes
for `P_k` with the rest passing for the translated packet), and those with a non-least step fail
NEAREST. So "nothing admissible lies between" does not give NEAREST. GENERAL over the class. -/
theorem between_not_nearest (Pk : ℕ → Packet μ) (Θ : ℕ → Space × ℝ → ℝ)
    (hΘ : ∀ k a b, Θ k (a - b) = Θ k a - Θ k b)
    (hP : ∀ k (s : Space × ℝ), ‖(Pk k).pairing s.1 s.2‖ = |Real.cos (Θ k s)|)
    {c η : ℝ} (hη0 : 0 ≤ η) (hη : η < 1 / 2) (σ : ℕ → Space × ℝ) (c0 : Space × ℝ)
    (hσ : ∀ k, σ k ∈ LeastStep.Pass (Pk k) η) {k₀ : ℕ} {s₁ : Space × ℝ}
    (hs₁ : s₁ ∈ LeastStep.Pass (Pk k₀) η) (hlt : LeastStep.d c s₁ < LeastStep.d c (σ k₀)) :
    (∀ k, cfgOf c0 σ (k + 1) - cfgOf c0 σ k ∈ LeastStep.Pass (Pk k) η) ∧
      (∀ k, ∀ s ∈ LeastStep.Pass (Pk k) η,
        (cfgOf c0 σ (k + 1) - cfgOf c0 σ k) - s ∉ LeastStep.Pass (translate (Pk k) s) η) ∧
      ¬ LeastStep.Nearest c η (cfgOf c0 σ) Pk := by
  sorry

/-! ## D. GC-1 (the space part of the floor needs CB-INSIDE) and GC-4 (i) (no cap, no floor):
compositions of the copied scaling statements with `ms25_strict` -/

/-! ## E. GC-4 (ii): a Form on a bounded domain (card c6) -/

/-! ## F. The SPECIFIC Lean on file, each derived from the general statements by substitution -/

/-! ## G. The converse of MS (16): the general counterexample -/

/-! ## H. Each instance proves exactly the SPECIFIC statement on file (its type, by `type_of%`) -/

end MinimumScale.MS.GCScratch

/-! ## I. The checker's Lean, carried in by FIX-DERIVE-GC (6 December 2026), byte for byte from CHECK-DERIVE-GC_work\CheckGC_extra.lean and CheckGC_axioms.lean: the checker's 28 witnesses, its `#same_type` command, and `#print axioms` for every theorem of the file. -/

/-! # CHECK-DERIVE-GC: the independent check's own Lean (appended to a copy of `DeriveGC.lean`)

Written by the checker (6 December 2026). Witnesses that no hypothesis set is empty, the role of A8
in GC-2's equivalence, the two-point family's modulus with nonzero wave vectors (the derivation's
open item of 4.3 item 2, for two modes), the link of c7's realization to the packet's pairing, and
the type identity of each instance with the SPECIFIC statement on file. Nothing here is a card. -/

namespace MinimumScale.MS.GCScratch.Check

open MeasureTheory
open scoped RealInnerProductSpace
open Packet
open MinimumScale.MS.GCScratch

/-! ## 1. The band family's member: its passing step at every η ∈ [0, 1], at every displacement -/

/-! ## 2. GC-2 and GC-3: a whole family meets every hypothesis (not only MS (41)) -/

/-! ## 3. GC-2's equivalence: A8 at every k cannot be dropped -/

/-! ## 4. The classes K-a, K-b, K-c are not empty -/

/-! ## 5. The two-point family with any wave vectors: its modulus |cos Θ| (the derivation's open
item 4.3 item 2, here for two modes on `Fin 2`), and GC-2 (b) on it -/

/-! ## 6. GC-1: a whole family meets its hypotheses (two wave vectors at one frequency) -/

/-! ## 7. GC-4 (i) and (ii): witnesses -/

/-! ## 8. c7: the realization is the packet's pairing (the by-hand link of 6.2 item 3), and a
member of the class -/

/-! ## 8b. The remaining hypothesis sets: `between_not_nearest`, `space_part_needs_inside`,
`converse_16_fails` -/

end MinimumScale.MS.GCScratch.Check

/-! ## 9. The type of each instance against the SPECIFIC statement on file -/

/-! ## 10. Axioms of every theorem of the file, and of the three SPECIFIC statements on file -/
