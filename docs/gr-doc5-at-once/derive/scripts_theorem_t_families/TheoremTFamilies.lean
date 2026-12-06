import Mathlib

/-!
# DERIVE-THEOREM-T-FAMILIES: scratch cards TF-3 and TF-4 (Mathlib only)

Working file of `DERIVE-THEOREM-T-FAMILIES.md` (theory repository,
`docs\gr-doc5-at-once\derive\`), item a5 of `docs\gr-doc5-at-once\SPEC.md`. Mathematics only:
no hypothesis of physics enters a statement. The reading of each statement is in the
derivation (sections 5.4 and 5.5 there).

* `tiltDeriv`: the derivative term of the parts' total of momenta in the times `T₀ + ε η`
  (a DEFINITION).
* `exists_test_function`: test functions with a value and a gradient chosen at one place and
  value and derivative zero at the places of a finite set not holding it.
* `kept_along_every_place_direction_iff` (card TF-3): the derivative term is the same at every
  moment for every test function of the place exactly when every part either holds nothing
  (energy and momentum rate zero at every moment) or stays at one place with its energy and
  momentum rate the same at every moment.
* `kept_along_every_event_direction_iff` (card TF-4): the derivative term is zero at every
  moment for every test function exactly when every part holds no energy and no momentum rate.
* `member_place`, `member_event`: members of the classes (witnesses).

Class: every finite set of parts, every finite-dimensional real inner-product space of places
with at least one dimension (any number of distance coordinates, one included), every open set
of places holding the parts, every continuous worldline, energy and momentum rate (for TF-4, no
continuity at all), parts at distinct places at every moment. No body, number of bodies, place
or time is named.
-/

open scoped ContDiff
open Filter Topology Metric

namespace DeriveTheoremTFamilies

open Classical

variable {ι : Type*} [Fintype ι] {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **The derivative term** (DEFINITION). For the worldlines `x`, the energies `ε` and the
momentum rates `k` of the parts (in the description of a time `T₀`), a test function `η` of the
place, a moment `s` and a direction `u`:
`Σ_a (ε_a(s) ∂_uη(x_a(s)) − η(x_a(s)) ⟪k_a(s), u⟫)`. It is the derivative in `ε` at `ε = 0` of
the parts' total of momenta in the time `T₀ + ε η` at its moment `s`, read along `u`
(derivation, section 5.4). -/
noncomputable def tiltDeriv (x : ι → ℝ → E) (ε : ι → ℝ → ℝ) (k : ι → ℝ → E) (η : E → ℝ)
    (s : ℝ) (u : E) : ℝ :=
  ∑ a, (ε a s * fderiv ℝ η (x a s) u - η (x a s) * inner ℝ (k a s) u)

/-- **Test functions** (mathematics). For every open set `V` of places, every place `z` of `V`,
every finite set `S` of places not holding `z`, every value `b` and every vector `g`: a smooth
function of compact support carried inside `V`, with the value `b` and the gradient `g` at `z`,
and with value and derivative zero at every place of `S`. -/
theorem exists_test_function [FiniteDimensional ℝ E] {V : Set E} (hV : IsOpen V) {z : E}
    (hzV : z ∈ V) (S : Finset E) (hz : z ∉ S) (b : ℝ) (g : E) :
    ∃ η : E → ℝ, ContDiff ℝ ∞ η ∧ HasCompactSupport η ∧ tsupport η ⊆ V ∧ η z = b ∧
      fderiv ℝ η z = innerSL ℝ g ∧ ∀ y ∈ S, η y = 0 ∧ fderiv ℝ η y = 0 := by
  have hSc : IsOpen ((S : Set E)ᶜ) := S.finite_toSet.isClosed.isOpen_compl
  obtain ⟨r, hr, hrsub⟩ := Metric.isOpen_iff.mp (hV.inter hSc) z ⟨hzV, hz⟩
  let c : ContDiffBump z := ⟨r / 4, r / 2, by positivity, by linarith⟩
  let A : E → ℝ := fun y => b + (innerSL ℝ g y - innerSL ℝ g z)
  have hAc : ContDiff ℝ ∞ A :=
    contDiff_const.add ((innerSL ℝ g).contDiff.sub contDiff_const)
  have hA : HasFDerivAt A (innerSL ℝ g) z :=
    ((innerSL ℝ g).hasFDerivAt.sub_const (innerSL ℝ g z)).const_add b
  have hcz : (c : E → ℝ) z = 1 :=
    c.one_of_mem_closedBall (Metric.mem_closedBall_self c.rIn_pos.le)
  -- off the closed ball of radius `r / 2` the function vanishes near every place
  have hfar : ∀ y, y ∉ Metric.ball z r →
      (fun y => A y * (c : E → ℝ) y) =ᶠ[𝓝 y] fun _ => (0 : ℝ) := by
    intro y hy
    have hy' : y ∉ tsupport (c : E → ℝ) := by
      rw [c.tsupport_eq]
      intro h
      apply hy
      rw [Metric.mem_ball]
      rw [Metric.mem_closedBall] at h
      have : c.rOut = r / 2 := rfl
      linarith
    filter_upwards [notMem_tsupport_iff_eventuallyEq.mp hy'] with w hw
    simp [hw]
  refine ⟨fun y => A y * (c : E → ℝ) y, hAc.mul c.contDiff, ?_, ?_, ?_, ?_, ?_⟩
  · show HasCompactSupport (A * (c : E → ℝ))
    exact c.hasCompactSupport.mul_left
  · intro y hy
    have h1 : y ∈ tsupport (c : E → ℝ) := tsupport_mul_subset_right hy
    rw [c.tsupport_eq] at h1
    have : y ∈ Metric.ball z r := by
      rw [Metric.mem_ball]
      rw [Metric.mem_closedBall] at h1
      have : c.rOut = r / 2 := rfl
      linarith
    exact (hrsub this).1
  · simp [A, hcz]
  · have hη : (fun y => A y * (c : E → ℝ) y) =ᶠ[𝓝 z] A := by
      filter_upwards [c.eventuallyEq_one] with w hw
      simp [hw]
    exact (hA.congr_of_eventuallyEq hη).fderiv
  · intro y hy
    have hyb : y ∉ Metric.ball z r := fun h => (hrsub h).2 hy
    have h0 := hfar y hyb
    exact ⟨h0.eq_of_nhds, ((hasFDerivAt_const (0 : ℝ) y).congr_of_eventuallyEq h0).fderiv⟩

/-- The derivative term at a test function chosen at a place `z` (mathematics): only the parts
at `z` at the moment `s` enter. -/
theorem tiltDeriv_test (x : ι → ℝ → E) (ε : ι → ℝ → ℝ) (k : ι → ℝ → E) (η : E → ℝ) (s : ℝ)
    (z : E) (b : ℝ) (g : E) (hηz : η z = b) (hdz : fderiv ℝ η z = innerSL ℝ g)
    (hoff : ∀ a, x a s ≠ z → η (x a s) = 0 ∧ fderiv ℝ η (x a s) = 0) (u : E) :
    tiltDeriv x ε k η s u =
      ∑ a, if x a s = z then ε a s * inner ℝ g u - b * inner ℝ (k a s) u else 0 := by
  unfold tiltDeriv
  refine Finset.sum_congr rfl fun a _ => ?_
  by_cases h : x a s = z
  · rw [if_pos h, h, hηz, hdz, innerSL_apply_apply]
  · obtain ⟨h1, h2⟩ := hoff a h
    rw [if_neg h, h1, h2]
    simp

/-- At distinct places, the sum over the parts at the place of part `a` is part `a`'s term. -/
theorem sum_at_place (x : ι → ℝ → E) (s : ℝ) (hdist : ∀ a b, a ≠ b → x a s ≠ x b s) (a : ι)
    (F : ι → ℝ) : (∑ b, if x b s = x a s then F b else 0) = F a := by
  classical
  rw [Finset.sum_eq_single a]
  · simp
  · intro b _ hb
    rw [if_neg (hdist b a hb)]
  · intro h
    exact absurd (Finset.mem_univ a) h

/-- **The extraction** (mathematics). If the derivative term is the same at the moments `s`
and `s'` for every test function carried by `V`, and part `a` holds an energy or a momentum rate
at `s`, then some part stands at `s'` at the place of `a` at `s`, with the same energy and the
same momentum rate. -/
theorem extract [FiniteDimensional ℝ E] [Nontrivial E] {V : Set E} (hV : IsOpen V)
    (x : ι → ℝ → E) (ε : ι → ℝ → ℝ) (k : ι → ℝ → E) (hxV : ∀ a t, x a t ∈ V)
    (hdist : ∀ t a b, a ≠ b → x a t ≠ x b t)
    (hkept : ∀ η : E → ℝ, ContDiff ℝ ∞ η → HasCompactSupport η → tsupport η ⊆ V →
      ∀ s s' u, tiltDeriv x ε k η s u = tiltDeriv x ε k η s' u)
    (a : ι) (s s' : ℝ) (hne : ¬ (ε a s = 0 ∧ k a s = 0)) :
    ∃ b, x b s' = x a s ∧ ε b s' = ε a s ∧ k b s' = k a s := by
  classical
  let S : Finset E :=
    ((Finset.univ.image fun c => x c s') ∪ (Finset.univ.image fun c => x c s)).erase (x a s)
  have hzS : x a s ∉ S := Finset.notMem_erase _ _
  have hoff : ∀ η : E → ℝ, (∀ y ∈ S, η y = 0 ∧ fderiv ℝ η y = 0) →
      (∀ c, x c s ≠ x a s → η (x c s) = 0 ∧ fderiv ℝ η (x c s) = 0) ∧
      (∀ c, x c s' ≠ x a s → η (x c s') = 0 ∧ fderiv ℝ η (x c s') = 0) := by
    intro η hS
    refine ⟨fun c hc => hS _ ?_, fun c hc => hS _ ?_⟩
    · exact Finset.mem_erase.mpr
        ⟨hc, Finset.mem_union_right _ (Finset.mem_image_of_mem _ (Finset.mem_univ c))⟩
    · exact Finset.mem_erase.mpr
        ⟨hc, Finset.mem_union_left _ (Finset.mem_image_of_mem _ (Finset.mem_univ c))⟩
  have key : ∀ (b0 : ℝ) (g u : E),
      ε a s * inner ℝ g u - b0 * inner ℝ (k a s) u =
        ∑ c, if x c s' = x a s then ε c s' * inner ℝ g u - b0 * inner ℝ (k c s') u else 0 := by
    intro b0 g u
    obtain ⟨η, hη, hc, hsupp, hηz, hdz, hS⟩ := exists_test_function hV (hxV a s) S hzS b0 g
    have e1 := tiltDeriv_test x ε k η s (x a s) b0 g hηz hdz ((hoff η hS).1) u
    have e2 := tiltDeriv_test x ε k η s' (x a s) b0 g hηz hdz ((hoff η hS).2) u
    have h := hkept η hη hc hsupp s s' u
    rw [e1, e2, sum_at_place x s (hdist s) a
      (fun c => ε c s * inner ℝ g u - b0 * inner ℝ (k c s) u)] at h
    exact h
  obtain ⟨v, hv⟩ := exists_ne (0 : E)
  have hvv : inner ℝ v v ≠ 0 := by
    rw [real_inner_self_eq_norm_sq]
    have : ‖v‖ ≠ 0 := norm_ne_zero_iff.mpr hv
    positivity
  by_cases hex : ∃ b, x b s' = x a s
  · obtain ⟨b, hb⟩ := hex
    have hsum : ∀ (b0 : ℝ) (g u : E),
        (∑ c, if x c s' = x a s then ε c s' * inner ℝ g u - b0 * inner ℝ (k c s') u else 0) =
          ε b s' * inner ℝ g u - b0 * inner ℝ (k b s') u := by
      intro b0 g u
      have := sum_at_place x s' (hdist s') b
        (fun c => ε c s' * inner ℝ g u - b0 * inner ℝ (k c s') u)
      rw [hb] at this
      exact this
    refine ⟨b, hb, ?_, ?_⟩
    · have h1 := key 0 v v
      rw [hsum] at h1
      simp only [zero_mul, sub_zero] at h1
      exact (mul_right_cancel₀ hvv h1).symm
    · apply ext_inner_right ℝ
      intro u
      have h1 := key 1 0 u
      rw [hsum] at h1
      simp only [inner_zero_left, mul_zero, one_mul, zero_sub, neg_inj] at h1
      exact h1.symm
  · exfalso
    push_neg at hex
    have hsum0 : ∀ (b0 : ℝ) (g u : E),
        (∑ c, if x c s' = x a s then ε c s' * inner ℝ g u - b0 * inner ℝ (k c s') u else 0) =
          0 := by
      intro b0 g u
      exact Finset.sum_eq_zero fun c _ => if_neg (hex c)
    apply hne
    constructor
    · have h1 := key 0 v v
      rw [hsum0] at h1
      simp only [zero_mul, sub_zero] at h1
      exact (mul_eq_zero.mp h1).resolve_right hvv
    · apply ext_inner_right ℝ
      intro u
      have h1 := key 1 0 u
      rw [hsum0] at h1
      simp only [inner_zero_left, mul_zero, one_mul, zero_sub, neg_eq_zero] at h1
      rw [h1, inner_zero_left]

/-- **Local stillness** (mathematics). Under the hypothesis of `extract`, with continuous
worldlines: where part `a` holds an energy or a momentum rate at `s`, it stays at its place, and
its energy and momentum rate stay the same, at every moment near `s`. -/
theorem locally_still [FiniteDimensional ℝ E] [Nontrivial E] {V : Set E} (hV : IsOpen V)
    (x : ι → ℝ → E) (ε : ι → ℝ → ℝ) (k : ι → ℝ → E) (hxV : ∀ a t, x a t ∈ V)
    (hx : ∀ a, Continuous (x a)) (hdist : ∀ t a b, a ≠ b → x a t ≠ x b t)
    (hkept : ∀ η : E → ℝ, ContDiff ℝ ∞ η → HasCompactSupport η → tsupport η ⊆ V →
      ∀ s s' u, tiltDeriv x ε k η s u = tiltDeriv x ε k η s' u)
    (a : ι) (s : ℝ) (hne : ¬ (ε a s = 0 ∧ k a s = 0)) :
    ∀ᶠ s' in 𝓝 s, x a s' = x a s ∧ ε a s' = ε a s ∧ k a s' = k a s := by
  have hev : ∀ᶠ s' in 𝓝 s, ∀ b, b ≠ a → x b s' ≠ x a s := by
    rw [Filter.eventually_all]
    intro b
    by_cases hb : b = a
    · exact Filter.Eventually.of_forall fun _ h => absurd hb h
    · exact ((hx b).continuousAt.eventually (eventually_ne_nhds (hdist s b a hb))).mono
        fun _ h _ => h
  filter_upwards [hev] with s' hs'
  obtain ⟨b, hb1, hb2, hb3⟩ := extract hV x ε k hxV hdist hkept a s s' hne
  have hba : b = a := by
    by_contra h
    exact hs' b h hb1
  subst hba
  exact ⟨hb1, hb2, hb3⟩

/-- **Card TF-3 · `kept_along_every_place_direction_iff`** (mathematics; the reading is the
derivation's section 5.4). For every finite set of parts, every finite-dimensional real
inner-product space of places with at least one dimension, every open set `V` of places holding
the parts, every continuous worldlines `x` at distinct places at every moment, and every
continuous energies `ε` and momentum rates `k`: the derivative term is the same at every two
moments for every smooth test function of the place carried by `V` exactly when every part
either holds nothing (`ε_a = 0` and `k_a = 0` at every moment) or stays at one place with its
`ε_a` and `k_a` the same at every moment. -/
theorem kept_along_every_place_direction_iff [FiniteDimensional ℝ E] [Nontrivial E]
    {V : Set E} (hV : IsOpen V) (x : ι → ℝ → E) (ε : ι → ℝ → ℝ) (k : ι → ℝ → E)
    (hxV : ∀ a t, x a t ∈ V) (hx : ∀ a, Continuous (x a)) (hε : ∀ a, Continuous (ε a))
    (hk : ∀ a, Continuous (k a)) (hdist : ∀ t a b, a ≠ b → x a t ≠ x b t) :
    (∀ η : E → ℝ, ContDiff ℝ ∞ η → HasCompactSupport η → tsupport η ⊆ V →
        ∀ s s' u, tiltDeriv x ε k η s u = tiltDeriv x ε k η s' u) ↔
      ∀ a, (∀ s, ε a s = 0 ∧ k a s = 0) ∨
        ((∀ s s', x a s = x a s') ∧ ∀ s s', ε a s = ε a s' ∧ k a s = k a s') := by
  constructor
  · intro hkept a
    by_cases h0 : ∀ s, ε a s = 0 ∧ k a s = 0
    · exact Or.inl h0
    · obtain ⟨s₀, hs₀⟩ := not_forall.mp h0
      right
      let A : Set ℝ := {s | x a s = x a s₀ ∧ ε a s = ε a s₀ ∧ k a s = k a s₀}
      have hcl : IsClosed A :=
        (isClosed_eq (hx a) continuous_const).inter
          ((isClosed_eq (hε a) continuous_const).inter (isClosed_eq (hk a) continuous_const))
      have hop : IsOpen A := by
        rw [isOpen_iff_mem_nhds]
        intro s hs
        have hne : ¬ (ε a s = 0 ∧ k a s = 0) := by
          rw [hs.2.1, hs.2.2]
          exact hs₀
        filter_upwards [locally_still hV x ε k hxV hx hdist hkept a s hne] with s' hs'
        exact ⟨hs'.1.trans hs.1, hs'.2.1.trans hs.2.1, hs'.2.2.trans hs.2.2⟩
      have hA0 : A ≠ ∅ := Set.ne_empty_iff_nonempty.mpr ⟨s₀, rfl, rfl, rfl⟩
      have huniv : A = Set.univ := (isClopen_iff.mp ⟨hcl, hop⟩).resolve_left hA0
      have hall : ∀ s, s ∈ A := fun s => huniv ▸ Set.mem_univ s
      exact ⟨fun s s' => (hall s).1.trans (hall s').1.symm,
        fun s s' => ⟨(hall s).2.1.trans (hall s').2.1.symm,
          (hall s).2.2.trans (hall s').2.2.symm⟩⟩
  · intro h η _ _ _ s s' u
    unfold tiltDeriv
    refine Finset.sum_congr rfl fun a _ => ?_
    rcases h a with h0 | ⟨hxa, hc⟩
    · rw [(h0 s).1, (h0 s).2, (h0 s').1, (h0 s').2]
      simp
    · rw [hxa s s', (hc s s').1, (hc s s').2]

/-- **Card TF-4 · `kept_along_every_event_direction_iff`** (mathematics; the reading is the
derivation's section 5.5). For every finite set of parts, every finite-dimensional real
inner-product space of places with at least one dimension, every open set `V` holding the parts,
every worldlines at distinct places at every moment and every energies `ε` and momentum rates
`k` (no continuity is used): the derivative term is zero at every moment for every smooth test
function of the place carried by `V` exactly when no part holds an energy or a momentum rate at
any moment. -/
theorem kept_along_every_event_direction_iff [FiniteDimensional ℝ E] [Nontrivial E]
    {V : Set E} (hV : IsOpen V) (x : ι → ℝ → E) (ε : ι → ℝ → ℝ) (k : ι → ℝ → E)
    (hxV : ∀ a t, x a t ∈ V) (hdist : ∀ t a b, a ≠ b → x a t ≠ x b t) :
    (∀ η : E → ℝ, ContDiff ℝ ∞ η → HasCompactSupport η → tsupport η ⊆ V →
        ∀ s u, tiltDeriv x ε k η s u = 0) ↔
      ∀ a s, ε a s = 0 ∧ k a s = 0 := by
  classical
  constructor
  · intro h a s
    let S : Finset E := (Finset.univ.image fun c => x c s).erase (x a s)
    have key : ∀ (b0 : ℝ) (g u : E), ε a s * inner ℝ g u - b0 * inner ℝ (k a s) u = 0 := by
      intro b0 g u
      obtain ⟨η, hη, hc, hsupp, hηz, hdz, hS⟩ :=
        exists_test_function hV (hxV a s) S (Finset.notMem_erase _ _) b0 g
      have e1 := tiltDeriv_test x ε k η s (x a s) b0 g hηz hdz
        (fun c hc' => hS _ (Finset.mem_erase.mpr
          ⟨hc', Finset.mem_image_of_mem _ (Finset.mem_univ c)⟩)) u
      rw [sum_at_place x s (hdist s) a
        (fun c => ε c s * inner ℝ g u - b0 * inner ℝ (k c s) u)] at e1
      rw [← e1]
      exact h η hη hc hsupp s u
    obtain ⟨v, hv⟩ := exists_ne (0 : E)
    have hvv : inner ℝ v v ≠ 0 := by
      rw [real_inner_self_eq_norm_sq]
      have : ‖v‖ ≠ 0 := norm_ne_zero_iff.mpr hv
      positivity
    constructor
    · have h1 := key 0 v v
      simp only [zero_mul, sub_zero] at h1
      exact (mul_eq_zero.mp h1).resolve_right hvv
    · apply ext_inner_right ℝ
      intro u
      have h1 := key 1 0 u
      simp only [inner_zero_left, mul_zero, one_mul, zero_sub, neg_eq_zero] at h1
      rw [h1, inner_zero_left]
  · intro h η _ _ _ s u
    unfold tiltDeriv
    refine Finset.sum_eq_zero fun a _ => ?_
    rw [(h a s).1, (h a s).2]
    simp

/-- **A member of TF-3's class** (witness): parts held at distinct places, each with an energy
the same at every moment and no momentum rate, meet the hypothesis of the left side. -/
theorem member_place [FiniteDimensional ℝ E] [Nontrivial E] (z : ι → E)
    (hz : Function.Injective z) (c : ι → ℝ) :
    ∀ η : E → ℝ, ContDiff ℝ ∞ η → HasCompactSupport η → tsupport η ⊆ Set.univ →
      ∀ s s' u,
        tiltDeriv (fun a (_ : ℝ) => z a) (fun a (_ : ℝ) => c a) (fun _ _ => (0 : E)) η s u =
          tiltDeriv (fun a (_ : ℝ) => z a) (fun a (_ : ℝ) => c a) (fun _ _ => (0 : E)) η s' u :=
  (kept_along_every_place_direction_iff isOpen_univ _ _ _ (fun _ _ => Set.mem_univ _)
    (fun _ => continuous_const) (fun _ => continuous_const) (fun _ => continuous_const)
    (fun _ _ _ hab => hz.ne hab)).2 fun _ => Or.inr ⟨fun _ _ => rfl, fun _ _ => ⟨rfl, rfl⟩⟩

/-- **A member of TF-4's class** (witness): parts at distinct places holding no energy and no
momentum rate meet the hypothesis of the left side. -/
theorem member_event [FiniteDimensional ℝ E] [Nontrivial E] (z : ι → E)
    (hz : Function.Injective z) :
    ∀ η : E → ℝ, ContDiff ℝ ∞ η → HasCompactSupport η → tsupport η ⊆ Set.univ → ∀ s u,
      tiltDeriv (fun a (_ : ℝ) => z a) (fun _ _ => (0 : ℝ)) (fun _ _ => (0 : E)) η s u = 0 :=
  (kept_along_every_event_direction_iff isOpen_univ _ _ _ (fun _ _ => Set.mem_univ _)
    (fun _ _ _ hab => hz.ne hab)).2 fun _ _ => ⟨rfl, rfl⟩

end DeriveTheoremTFamilies

#print axioms DeriveTheoremTFamilies.exists_test_function
#print axioms DeriveTheoremTFamilies.kept_along_every_place_direction_iff
#print axioms DeriveTheoremTFamilies.kept_along_every_event_direction_iff
#print axioms DeriveTheoremTFamilies.member_place
#print axioms DeriveTheoremTFamilies.member_event

/-! ## CHECK-DERIVE-THEOREM-T-FAMILIES: the checker's additions (appended to a copy of the card file)

* `card_left_side_with_constant_rates`: parts held at distinct places with any constant energies
  and any constant momentum rates meet the left side of `kept_along_every_place_direction_iff`;
  so the card gives the momentum RATE the same at every moment, not the momentum.
* `still_parts_keep_total_every_offset`: for parts held at their places with constant rates that
  add to zero, the total read in every time `T₁ + λη` (reading (A): `P₀ + (s − λη(z)) k + λ ε g`)
  is the same at every moment `s`, for every `λ`: the total is kept in every time of the class
  while each part's momentum changes (correction 1 of the check).
-/

namespace CheckTFamilies

open DeriveTheoremTFamilies

theorem card_left_side_with_constant_rates {ι : Type*} [Fintype ι] {E : Type*}
    [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (z : ι → E) (c : ι → ℝ) (k : ι → E) :
    ∀ η : E → ℝ, ∀ s s' u,
      tiltDeriv (fun a (_ : ℝ) => z a) (fun a (_ : ℝ) => c a) (fun a (_ : ℝ) => k a) η s u =
        tiltDeriv (fun a (_ : ℝ) => z a) (fun a (_ : ℝ) => c a) (fun a (_ : ℝ) => k a) η s' u := by
  intro η s s' u
  rfl

theorem still_parts_keep_total_every_offset {ι : Type*} [Fintype ι] {E : Type*}
    [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (z : ι → E) (P0 k g : ι → E) (ε : ι → ℝ) (hsum : ∑ a, k a = 0) (η : E → ℝ)
    (lam s s' : ℝ) :
    ∑ a, (P0 a + (s - lam * η (z a)) • k a + (lam * ε a) • g a) =
      ∑ a, (P0 a + (s' - lam * η (z a)) • k a + (lam * ε a) • g a) := by
  have h : ∀ r : ℝ, ∑ a, (P0 a + (r - lam * η (z a)) • k a + (lam * ε a) • g a) =
      ∑ a, (P0 a - (lam * η (z a)) • k a + (lam * ε a) • g a) + r • ∑ a, k a := by
    intro r
    rw [Finset.smul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [sub_smul]
    abel
  rw [h s, h s', hsum, smul_zero, smul_zero]

end CheckTFamilies

#print axioms CheckTFamilies.card_left_side_with_constant_rates
#print axioms CheckTFamilies.still_parts_keep_total_every_offset
