/-
DERIVE-MOMENTUM-UNITS (`gr-doc5-at-once` a4): the window step of Theorem B′ for momenta in any
observer's units, as an INSTANCE of the library's `momentum_window_step`
(`Proofs/General/AtOnce.lean`, reviewed REV-11). Scratch: compiled with
`lake -d LEAN\gemini env lean`; nothing is written in the gemini root.
-/
import Mathlib
import Proofs.General.AtOnce

open Filter Topology

namespace DeriveMomentumUnitsWindow

/-- **BN-1 (instance of `momentum_window_step`).** For every number `n` of parts, every real normed
space `V` of momenta, every set `L` of the parts of `l`, every window `(T₀, T₀ + τ)`, and every two
histories `α`, `β` of the momenta `P` of the parts in ONE observer's units (any conversion of the
readings; the clock rates, the rulers and the moments enter only through `P`) with rates `G`:
if the total is the same at every moment in each history (A3.4 with HOLD-P, in that observer's
units), the histories agree at some moment before the change, and the parts outside `l` have the
same momenta in both on the window (Lemma W), then (i) the rates of the parts of `l` add to the same
total in both at every moment of the window, `Σ_{a∈L} (Gβ_a − Gα_a) = 0`; and (ii) where `τ > 0`,
every right limit at `T₀` of that sum is zero (the condition at the moment just after the change).
Proof of (i): `momentum_window_step` with the momentum space as its space of places, two marker
places and the response `Φ` that reads each history's rate at its marker (a substitution). -/
theorem window_any_rate {n : ℕ} {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (L : Finset (Fin n)) (T₀ τ : ℝ) (Pα Pβ Gα Gβ : Fin n → ℝ → V)
    (hp : ∀ a, ∀ T ∈ Set.Ioo T₀ (T₀ + τ),
      HasDerivAt (Pα a) (Gα a T) T ∧ HasDerivAt (Pβ a) (Gβ a T) T)
    (hPα : ∀ T T' : ℝ, ∑ a, Pα a T = ∑ a, Pα a T')
    (hPβ : ∀ T T' : ℝ, ∑ a, Pβ a T = ∑ a, Pβ a T')
    (hbefore : ∃ T₁, ∀ a, Pβ a T₁ = Pα a T₁)
    (hout : ∀ a ∉ L, ∀ T ∈ Set.Ioo T₀ (T₀ + τ), Pβ a T = Pα a T) :
    (∀ T ∈ Set.Ioo T₀ (T₀ + τ), ∑ a ∈ L, (Gβ a T - Gα a T) = 0) ∧
    (∀ ℓ : V, 0 < τ →
      Tendsto (fun T => ∑ a ∈ L, (Gβ a T - Gα a T)) (𝓝[>] T₀) (𝓝 ℓ) → ℓ = 0) := by
  have hW : ∀ T ∈ Set.Ioo T₀ (T₀ + τ), ∑ a ∈ L, (Gβ a T - Gα a T) = 0 := by
    by_cases hV : ∃ e : V, e ≠ 0
    · obtain ⟨e, he⟩ := hV
      classical
      have h := Proofs.General.AtOnce.momentum_window_step L T₀ τ
        (fun a T y => if y = 0 then Gα a T else Gβ a T)
        (fun _ _ => 0) (fun _ _ => e) Pα Pβ Gα Gβ (fun _ _ => 0) (fun _ _ => 0)
        (fun T _ a _ => by simp [he]) (fun T _ => by simp) hp hPα hPβ hbefore hout
      intro T hT
      have h1 := h T hT
      simpa [he] using h1
    · simp only [not_exists, not_not] at hV
      intro T _
      rw [hV (∑ a ∈ L, (Gβ a T - Gα a T))]
  refine ⟨hW, fun ℓ hτ hlim => ?_⟩
  have hev : (fun T => ∑ a ∈ L, (Gβ a T - Gα a T)) =ᶠ[𝓝[>] T₀] fun _ => (0 : V) := by
    filter_upwards [Ioo_mem_nhdsGT (by linarith : T₀ < T₀ + τ)] with T hT
    exact hW T hT
  have h0 : Tendsto (fun T => ∑ a ∈ L, (Gβ a T - Gα a T)) (𝓝[>] T₀) (𝓝 0) :=
    tendsto_const_nhds.congr' hev.symm
  exact tendsto_nhds_unique hlim h0

end DeriveMomentumUnitsWindow

#print axioms DeriveMomentumUnitsWindow.window_any_rate

/-! ## CHECK-DERIVE-MOMENTUM-UNITS: the checker's additions to the window file (scratch). -/

namespace CheckMomentumUnitsWindow

/-- Witness: the hypotheses of `window_any_rate` can all be met with momenta that change and rates
that differ between the two histories (two parts, both parts of `l`). -/
example : ∃ (Pα Pβ Gα Gβ : Fin 2 → ℝ → ℝ),
    (∀ a, ∀ T ∈ Set.Ioo (0 : ℝ) (0 + 1),
      HasDerivAt (Pα a) (Gα a T) T ∧ HasDerivAt (Pβ a) (Gβ a T) T) ∧
    (∀ T T' : ℝ, ∑ a, Pα a T = ∑ a, Pα a T') ∧
    (∀ T T' : ℝ, ∑ a, Pβ a T = ∑ a, Pβ a T') ∧
    (∃ T₁, ∀ a, Pβ a T₁ = Pα a T₁) ∧
    (∀ a ∉ (Finset.univ : Finset (Fin 2)), ∀ T ∈ Set.Ioo (0 : ℝ) (0 + 1), Pβ a T = Pα a T) ∧
    (∃ a, ∃ T ∈ Set.Ioo (0 : ℝ) (0 + 1), Gβ a T ≠ Gα a T) := by
  refine ⟨fun a T => if a = 0 then T else -T, fun a T => 2 * (if a = 0 then T else -T),
    fun a _ => if a = 0 then 1 else -1, fun a _ => 2 * (if a = 0 then 1 else -1),
    ?_, ?_, ?_, ⟨0, fun a => by simp⟩, fun a ha => absurd (Finset.mem_univ a) ha, ?_⟩
  · intro a T _
    by_cases ha : a = 0
    · simp only [if_pos ha]
      exact ⟨hasDerivAt_id' T, (hasDerivAt_id' T).const_mul (2 : ℝ)⟩
    · simp only [if_neg ha]
      exact ⟨hasDerivAt_neg' T, (hasDerivAt_neg' T).const_mul (2 : ℝ)⟩
  · intro T T'
    simp [Fin.sum_univ_two]
  · intro T T'
    simp [Fin.sum_univ_two]
  · refine ⟨0, (1 : ℝ) / 2, ⟨by norm_num, by norm_num⟩, ?_⟩
    norm_num

/-- MU-3 (ii) in the class where it is used (a real normed space of momenta, continuous linear
maps, finitely many places) is an instance of `delayed_law_breaks_momentum` conjunct (c) with
every factor `ρ_a = 1`: a call of the library, not a new statement (G2). -/
theorem balance_kept_iff_one_map_from_Bprime_c {n : ℕ} {E : Type*} [NormedAddCommGroup E]
    [NormedSpace ℝ E] (L : Finset (Fin n)) (A : Fin n → E →L[ℝ] E) :
    (∀ u : Fin n → E, (∀ c ∉ L, u c = 0) → ∑ a ∈ L, u a = 0 → ∑ a ∈ L, A a (u a) = 0) ↔
      ∃ Γ : E →L[ℝ] E, ∀ a ∈ L, A a = Γ := by
  have hc := (Proofs.General.AtOnce.delayed_law_breaks_momentum (n := n) (E := E)).2.2.1 L
    (fun _ => 1) A (fun _ _ => one_ne_zero)
  simpa using hc

end CheckMomentumUnitsWindow

#print axioms CheckMomentumUnitsWindow.balance_kept_iff_one_map_from_Bprime_c
