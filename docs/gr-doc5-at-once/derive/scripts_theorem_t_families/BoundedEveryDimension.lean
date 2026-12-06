import Proofs.General.AtOnceCycles

/-!
# DERIVE-THEOREM-T-FAMILIES: scratch card TF-2b (calls the gemini root; read only)

Working file of `DERIVE-THEOREM-T-FAMILIES.md` (theory repository,
`docs\gr-doc5-at-once\derive\`), section 5.3. It calls, without changing them,
`momentum_every_time_local_balance` (GL-1) and `balance_near_one_part`
(`Proofs/General/AtOnceCycles.lean`) and `curve_identities_of_integral_fderiv_eq_zero` (GL2.2,
`Proofs/Math/GL2_Curves.lean`). Compiled with `lake -d LEAN\gemini env lean`
run from `LEAN\patterns_codex2`; nothing is written in the gemini root.

* `bounded_exchange_every_dimension` (card TF-2b): for an exchange of bounded duration, if
  (E_w) holds for every `w` of a nonempty open set, no part's momentum or energy changes at any
  moment, in every number of distance coordinates, one included. GL-1 with GL-2 give this for two
  or more coordinates and with the hypothesis that a part's momentum is zero where its velocity is
  zero; here neither is used.
* `member_bounded`: a member of the class (witness).
-/

open Filter Topology
open Proofs.General.AtOnceCycles
open MathForCodex1

namespace DeriveTheoremTFamilies

variable {ι : Type*} [Fintype ι] {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Card TF-2b · `bounded_exchange_every_dimension`** (mathematics; the reading is the
derivation's section 5.3). For every finite set of parts, every finite-dimensional real
inner-product space of places with at least one dimension (any number of distance coordinates,
one included), every continuously differentiable worldlines at distinct places at every moment,
and every continuous rates `k` (momenta) and `e` (energies) of compact support (an exchange of
bounded duration): if (E_w) (`RidgeBalance`) holds for every `w` of a nonempty open set, then
`k_a = 0` and `e_a = 0` at every moment for every part. -/
theorem bounded_exchange_every_dimension [FiniteDimensional ℝ E] [Nontrivial E]
    (x k : ι → ℝ → E) (e : ι → ℝ → ℝ)
    (hx : ∀ a, ContDiff ℝ 1 (x a)) (hk : ∀ a, Continuous (k a))
    (hks : ∀ a, HasCompactSupport (k a)) (he : ∀ a, Continuous (e a))
    (hes : ∀ a, HasCompactSupport (e a))
    (hdist : ∀ t a b, a ≠ b → x a t ≠ x b t)
    {W : Set E} (hW : IsOpen W) (hWne : W.Nonempty)
    (hridge : ∀ w ∈ W, RidgeBalance x k e w) :
    ∀ a, k a = 0 ∧ e a = 0 := by
  have hLB : LocalBalance x k e :=
    (momentum_every_time_local_balance x k e (fun a => (hx a).continuous) hk hks he hes).1
      W hW hWne hridge
  intro a
  let N : Set (ℝ × E) := {p | ∀ b, b ≠ a → p.2 ≠ x b p.1}
  have hN : IsOpen N := by
    have hNeq : N = ⋂ b, {p : ℝ × E | b ≠ a → p.2 ≠ x b p.1} := by
      ext p
      simp [N]
    rw [hNeq]
    refine isOpen_iInter_of_finite fun b => ?_
    by_cases hb : b = a
    · have : {p : ℝ × E | b ≠ a → p.2 ≠ x b p.1} = Set.univ := by
        ext p
        simp [hb]
      rw [this]
      exact isOpen_univ
    · have : {p : ℝ × E | b ≠ a → p.2 ≠ x b p.1} = {p : ℝ × E | p.2 ≠ x b p.1} := by
        ext p
        simp [hb]
      rw [this]
      exact isOpen_ne_fun continuous_snd ((hx b).continuous.comp continuous_fst)
  have hxN : ∀ t, (t, x a t) ∈ N := fun t b hb => hdist t a b (Ne.symm hb)
  have hothers : ∀ b, b ≠ a → ∀ t, (t, x b t) ∉ N := fun b hb t hmem => hmem b hb rfl
  have hbal1 : ∀ Ψ : ℝ × E → ℝ, ContDiff ℝ 1 Ψ → HasCompactSupport Ψ → tsupport Ψ ⊆ N →
      ∀ u : E, ∫ t, (fderiv ℝ Ψ (t, x a t) (1, 0) * inner ℝ (k a t) u +
        e a t * fderiv ℝ Ψ (t, x a t) (0, u)) = 0 := by
    intro Ψ hΨ hΨs hΨN u
    rw [← balance_near_one_part hothers hΨN u]
    exact hLB Ψ hΨ hΨs u
  obtain ⟨hid, hconst⟩ := curve_identities_of_integral_fderiv_eq_zero (I := Set.univ)
    isOpen_univ hN (fun _ _ => Set.mem_univ _) (hx a).contDiffOn (fun t _ => hxN t)
    (hk a).continuousOn (he a).continuousOn hbal1
  obtain ⟨c, hc⟩ := hconst Set.univ subset_rfl isPreconnected_univ
  have hc0 : c = 0 := by
    obtain ⟨M, hM⟩ := (hks a).isCompact.bddAbove
    have hnot : M + 1 ∉ tsupport (k a) := fun h => by
      have := hM h
      linarith
    rw [← hc (M + 1) (Set.mem_univ _)]
    exact image_eq_zero_of_notMem_tsupport hnot
  have hk0 : k a = 0 := funext fun t => by
    rw [hc t (Set.mem_univ t), hc0]
    rfl
  refine ⟨hk0, funext fun t => ?_⟩
  obtain ⟨v, hv⟩ := exists_ne (0 : E)
  have h1 := hid t (Set.mem_univ t) v v
  rw [hk0] at h1
  simp only [Pi.zero_apply, inner_zero_left, zero_mul] at h1
  have hvv : inner ℝ v v ≠ 0 := by
    rw [real_inner_self_eq_norm_sq]
    have : ‖v‖ ≠ 0 := norm_ne_zero_iff.mpr hv
    positivity
  exact (mul_eq_zero.mp h1.symm).resolve_right hvv

/-- **A member of TF-2b's class** (witness): parts held at distinct places with no momentum
rate and no energy rate meet every hypothesis, for every nonempty open set of `w`. -/
theorem member_bounded [FiniteDimensional ℝ E] [Nontrivial E] (z : ι → E)
    (hz : Function.Injective z) {W : Set E} (hW : IsOpen W) (hWne : W.Nonempty) :
    ∀ a, (fun (_ : ι) (_ : ℝ) => (0 : E)) a = 0 ∧ (fun (_ : ι) (_ : ℝ) => (0 : ℝ)) a = 0 :=
  bounded_exchange_every_dimension (fun a _ => z a) (fun _ _ => 0) (fun _ _ => 0)
    (fun _ => contDiff_const) (fun _ => continuous_const) (fun _ => HasCompactSupport.zero)
    (fun _ => continuous_const) (fun _ => HasCompactSupport.zero)
    (fun _ _ _ hab => hz.ne hab) hW hWne
    (fun w _ φ _ _ => by simp)

end DeriveTheoremTFamilies

#print axioms DeriveTheoremTFamilies.bounded_exchange_every_dimension
#print axioms DeriveTheoremTFamilies.member_bounded

/-! ## CHECK-DERIVE-THEOREM-T-FAMILIES: the checker's additions (appended to a copy of TF-2b's card)

* `bounded_exchange_iff`: both directions of TF-2b: for an exchange of bounded duration in every
  number of distance coordinates, (E_w) on a nonempty open set of `w` holds exactly when no part's
  momentum or energy changes (and then (E_w) holds for every `w`).
* `bounded_exchange_one_coordinate`: the card at `E = ℝ` (one distance coordinate), so the class
  is not empty of that case and the statement is not vacuous there.
-/

namespace CheckTFamilies

open DeriveTheoremTFamilies Proofs.General.AtOnceCycles

theorem bounded_exchange_iff {ι : Type*} [Fintype ι] {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] [FiniteDimensional ℝ E] [Nontrivial E]
    (x k : ι → ℝ → E) (e : ι → ℝ → ℝ)
    (hx : ∀ a, ContDiff ℝ 1 (x a)) (hk : ∀ a, Continuous (k a))
    (hks : ∀ a, HasCompactSupport (k a)) (he : ∀ a, Continuous (e a))
    (hes : ∀ a, HasCompactSupport (e a))
    (hdist : ∀ t a b, a ≠ b → x a t ≠ x b t) :
    (∃ W : Set E, IsOpen W ∧ W.Nonempty ∧ ∀ w ∈ W, RidgeBalance x k e w) ↔
      ∀ a, k a = 0 ∧ e a = 0 := by
  constructor
  · rintro ⟨W, hW, hWne, hr⟩
    exact bounded_exchange_every_dimension x k e hx hk hks he hes hdist hW hWne hr
  · intro h
    refine ⟨Set.univ, isOpen_univ, Set.univ_nonempty, fun w _ φ _ _ => ?_⟩
    have hk0 : ∀ a t, k a t = 0 := fun a t => congrFun (h a).1 t
    have he0 : ∀ a t, e a t = 0 := fun a t => congrFun (h a).2 t
    simp [hk0, he0]

theorem bounded_exchange_one_coordinate {ι : Type*} [Fintype ι]
    (x k : ι → ℝ → ℝ) (e : ι → ℝ → ℝ)
    (hx : ∀ a, ContDiff ℝ 1 (x a)) (hk : ∀ a, Continuous (k a))
    (hks : ∀ a, HasCompactSupport (k a)) (he : ∀ a, Continuous (e a))
    (hes : ∀ a, HasCompactSupport (e a))
    (hdist : ∀ t a b, a ≠ b → x a t ≠ x b t)
    {W : Set ℝ} (hW : IsOpen W) (hWne : W.Nonempty)
    (hridge : ∀ w ∈ W, RidgeBalance x k e w) :
    ∀ a, k a = 0 ∧ e a = 0 :=
  bounded_exchange_every_dimension x k e hx hk hks he hes hdist hW hWne hridge

end CheckTFamilies

#print axioms CheckTFamilies.bounded_exchange_iff
#print axioms CheckTFamilies.bounded_exchange_one_coordinate
