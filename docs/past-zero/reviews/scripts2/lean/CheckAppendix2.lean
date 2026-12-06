
/-! ## CHECK-PAST-ZERO-2: the checker's statements (appended to a copy of the draft; not load bearing) -/
namespace PastZero
section Check2
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- CHECK 1. `grain_sites`, first conjunct, gives its hypothesis `hs` back: the two are one statement. -/
theorem grain_sites_first_converse {X : Type*} [MetricSpace X] (S : Set X) {ℓ : ℝ}
    (h : ∀ (T : Type) (p q : T → S) (t : T), dist (p t : X) (q t : X) < ℓ ↔ p t = q t) :
    S.Pairwise fun x y => ℓ ≤ dist x y := by
  intro x hx y hy hne
  by_contra hlt
  push_neg at hlt
  have := (h Unit (fun _ => ⟨x, hx⟩) (fun _ => ⟨y, hy⟩) ()).mp hlt
  exact hne (congrArg Subtype.val this)

/-- CHECK 2. The transfer in `evolving_iff` beyond `exterior_iff` is its two difference
hypotheses: with them, the two laws are equivalent for any numbers whatever. -/
theorem transfer_is_the_hypotheses (aS WS aT WT KS KT M N G : ℝ)
    (hClock : aT - aS = WT - WS) (hTotal : KT - KS = 4 * Real.pi * G * (N - M)) :
    (aS = WS ∧ KS = 4 * Real.pi * G * M) ↔ (aT = WT ∧ KT = 4 * Real.pi * G * N) := by
  constructor <;> rintro ⟨h1, h2⟩ <;> constructor <;> linarith

/-- CHECK 3. `N_T` is the sum of its two supplied inputs: no platform and no share enters it,
by construction. -/
example (rest other : ℝ → Set E → ℝ) (T : ℝ) (B : Set E) :
    N_T rest other T B = rest T B + other T B := rfl

section Flat2
variable [FiniteDimensional ℝ E]
local instance : CompleteSpace E := FiniteDimensional.completeSpace ℝ E

/-- CHECK 4. With flat rulers, two gradient velocities with one speed field give one Q, hence one
regional law with one source (`familyTotals` depends on v only through Q): the law sees V only
through |V|². -/
theorem flat_Q_sees_speed_only {U : Set E} (ho : IsOpen U) (C : ℝ)
    (φ₁ φ₂ ψ : E → ℝ) (v₁ v₂ : E → E) (h1 : ContDiffOn ℝ 2 φ₁ U) (h2 : ContDiffOn ℝ 2 φ₂ U)
    (hv1 : EqOn v₁ (gradient φ₁) U) (hv2 : EqOn v₂ (gradient φ₂) U)
    (hψ : DifferentiableOn ℝ ψ U)
    (he1 : ∀ y ∈ U, ψ y = ‖v₁ y‖ ^ 2 / 2) (he2 : ∀ y ∈ U, ψ y = ‖v₂ y‖ ^ 2 / 2)
    {x : E} (hx : x ∈ U) :
    Q C (fun _ => Euclidean) v₁ x = Q C (fun _ => Euclidean) v₂ x :=
  (flat_gradient_flux ho C φ₁ ψ v₁ h1 hv1 hψ he1 hx).2.trans
    (flat_gradient_flux ho C φ₂ ψ v₂ h2 hv2 hψ he2 hx).2.symm

end Flat2
end Check2

/-- CHECK 5. In a space with one place, the local Poisson statement is false: the hypothesis
`[Nontrivial E]` of `classical_local_analysis` is needed. -/
theorem localSmoothPoisson_fails_dim_zero :
    ¬ LocalSmoothPoisson (EuclideanSpace ℝ (Fin 0)) := by
  intro h
  obtain ⟨D, u, _, hz, _, _, hΔ⟩ :=
    h univ 0 (fun _ => 1) isOpen_univ (mem_univ _) contDiffOn_const
  have hx := hΔ 0 hz
  have hr : Module.finrank ℝ (EuclideanSpace ℝ (Fin 0)) = 0 := by simp
  have : IsEmpty (Fin (Module.finrank ℝ (EuclideanSpace ℝ (Fin 0)))) := by
    rw [hr]; infer_instance
  rw [InnerProductSpace.laplacian_eq_iteratedFDeriv_stdOrthonormalBasis] at hx
  simp at hx

end PastZero

#print axioms PastZero.grain_sites_first_converse
#print axioms PastZero.transfer_is_the_hypotheses
#print axioms PastZero.flat_Q_sees_speed_only
#print axioms PastZero.localSmoothPoisson_fails_dim_zero
