import Mathlib

/-!
# CHECK-DRAFT-BUILD-OVERVIEW: Mathlib-only scratch recomputation

Written by the checker, not by the deriver. It imports Mathlib only and copies, or restates over
abstract types, the parts of `BuildParticleOverview.lean` that need no project module:

1. `FixesOn` and `constants_procedure`, copied word for word.
2. `Chain`, `Obligations` and `discharge`, copied word for word.
3. `decoupled_read`, with a local seven-constructor `Space` and a local `Port`.
4. The fourth conjunct of `historical_constants` (smallest fixing set for EVERY compatible data
   edition), restated over abstract types with the library lemmas it uses
   (`kept`, `read_anchor`, `read_candidate`, `reading_cases`, `probe_diff`, `support_suffices`,
   the anchor row of `holds`, and the candidate reading under `partner`) taken as hypotheses.
   This checks that the deriver's proof goes through for every data edition from those lemmas,
   with no use of edition 1.
5. That the compatibility hypothesis cannot be dropped: with no point agreeing on the
   non-anchor rows, the equivalence fails at J = ∅ for every constant with a nonzero inverse entry.
6. The five reversal readings of `reversal_readings`, recomputed on local copies of the
   decoders of `Quarks.Core.Types.Electric` and `ParticlePatterns.AntiParityDecide`.
-/

namespace CheckBPO

/-! ## 1. constants_procedure (copied) -/

section Procedure
variable {Θ O : Type}
def FixesOn (allowed : Set Θ) (value : Θ → ℝ) (read : O → Θ → ℝ) (J : Finset O) : Prop :=
  ∀ x ∈ allowed, ∀ y ∈ allowed, (∀ o ∈ J, read o x = read o y) → value x = value y

theorem constants_procedure (allowed : Set Θ) (value : Θ → ℝ) (read : O → Θ → ℝ)
    (eligible : Finset O) (hCompatible : allowed.Nonempty)
    (hInventory : FixesOn allowed value read eligible) :
    allowed.Nonempty ∧
    ((∀ x ∈ allowed, ∀ y ∈ allowed, value x = value y) ∨
      ∀ x ∈ allowed, ∃ y ∈ allowed, value y ≠ value x) ∧
    ∃ J ⊆ eligible, FixesOn allowed value read J ∧
      ∀ S ⊆ eligible, FixesOn allowed value read S → J.card ≤ S.card := by
  classical
  refine ⟨hCompatible, ?_, ?_⟩
  · by_cases h : ∀ x ∈ allowed, ∀ y ∈ allowed, value x = value y
    · exact Or.inl h
    · right
      intro x hx
      by_contra! equal
      exact h (fun a ha b hb => (equal a ha).trans (equal b hb).symm)
  · let sizes := fun n => ∃ J ⊆ eligible, FixesOn allowed value read J ∧ J.card = n
    have existsSize : ∃ n, sizes n := ⟨eligible.card, eligible, Finset.Subset.rfl, hInventory, rfl⟩
    obtain ⟨J, hJ, fixes, card⟩ := Nat.find_spec existsSize
    exact ⟨J, hJ, fixes, fun S hS hFix => card ▸ Nat.find_min' existsSize ⟨S, hS, hFix, rfl⟩⟩

/-- The dichotomy conjunct holds for every set, with no hypothesis: it is logic. -/
theorem dichotomy_is_logic (allowed : Set Θ) (value : Θ → ℝ) :
    (∀ x ∈ allowed, ∀ y ∈ allowed, value x = value y) ∨
      ∀ x ∈ allowed, ∃ y ∈ allowed, value y ≠ value x := by
  by_cases h : ∀ x ∈ allowed, ∀ y ∈ allowed, value x = value y
  · exact Or.inl h
  · right
    intro x hx
    by_contra! equal
    exact h (fun a ha b hb => (equal a ha).trans (equal b hb).symm)

/-- Non-emptiness of the hypotheses: a one-point set, the zero value, the empty inventory. -/
example : FixesOn ({()} : Set Unit) (fun _ => (0 : ℝ)) (fun (_ : Unit) _ => (0 : ℝ)) ∅ := by
  intro _ _ _ _ _; rfl
end Procedure

/-! ## 2. discharge (copied) -/

inductive LeafKind | math | hypothesis | relation | observation

inductive Chain : Prop → Type
  | leaf (kind : LeafKind) (source : String) (claim : Prop) : Chain claim
  | split {n : ℕ} {child : Fin n → Prop} {claim : Prop}
      (branches : ∀ i, Chain (child i)) (step : (∀ i, child i) → claim) : Chain claim

def Obligations {p : Prop} : Chain p → Prop
  | .leaf _ _ q => q
  | .split branches _ => ∀ i, Obligations (branches i)

theorem discharge {p : Prop} (tree : Chain p) (hLeaves : Obligations tree) : p := by
  induction tree with
  | leaf => exact hLeaves
  | split branches step ih => exact step (fun i => ih i (hLeaves i))

/-! ## 3. decoupled_read (local Space and Port) -/

inductive Space | electric | colour | flavour | spin | inertia | gravity | receiver

def Port : Space → Type
  | .receiver => ℝ
  | .gravity => ℝ
  | _ => Unit

theorem decoupled_read {State : Space → Type} {V : Type} (a : Space)
    (read : State a → Port a → V) (x y : (k : Space) → State k) (p q : Port a)
    (hLocal : x a = y a) (hPort : p = q) : read (x a) p = read (y a) q := by
  rw [hLocal, hPort]

/-! ## 4. The smallest fixing set for every compatible edition, from the library lemmas -/

inductive RowKey (Anchor K : Type) where
  | anchor (a : Anchor)
  | other (k : K)

def selectedRows {Anchor K Reading : Type} (anchorIndex : Anchor → Reading) (J : Set Reading) :
    Set (RowKey Anchor K) :=
  {k | match k with
    | .anchor a => anchorIndex a ∈ J
    | .other _ => True}

def AgreesOn {Theta Data R : Type} (holds : R → Data → Theta → Prop) (rows : Set R) (d : Data)
    (θ : Theta) : Prop :=
  ∀ r ∈ rows, holds r d θ

def identifiesValue {Theta Data Anchor K Reading Candidate : Type}
    (holds : RowKey Anchor K → Data → Theta → Prop) (anchorIndex : Anchor → Reading)
    (candidateIndex : Candidate → Reading) (candRead : Candidate → Theta → ℝ)
    (d : Data) (J : Set Reading) (value : Theta → ℝ) : Prop :=
  ∀ θ θ', AgreesOn holds (selectedRows (K := K) anchorIndex J) d θ →
    AgreesOn holds (selectedRows (K := K) anchorIndex J) d θ' →
    (∀ o, candidateIndex o ∈ J → candRead o θ = candRead o θ') → value θ = value θ'

theorem smallest_sets_every_compatible
    {Theta Data Anchor K Reading Candidate Const : Type}
    (holds : RowKey Anchor K → Data → Theta → Prop)
    (anchorIndex : Anchor → Reading) (candidateIndex : Candidate → Reading)
    (anchorRead : Anchor → Theta → ℝ) (dAnchor : Data → Anchor → ℝ)
    (candRead : Candidate → Theta → ℝ)
    (reading : Theta → Reading → ℝ) (c : Theta → Const → ℝ)
    (inverseRow : Const → Reading → ℚ) (partner : Theta → Reading → Theta)
    (h_anchor : ∀ a d θ, holds (.anchor a) d θ ↔ anchorRead a θ = dAnchor d a)
    (read_anchor : ∀ θ a, reading θ (anchorIndex a) = anchorRead a θ)
    (read_candidate : ∀ θ o, reading θ (candidateIndex o) = candRead o θ)
    (reading_cases : ∀ r, (∃ a, r = anchorIndex a) ∨ (∃ o, r = candidateIndex o))
    (kept : ∀ d θ r k, (∀ a, k = RowKey.anchor a → anchorIndex a ≠ r) →
      (holds k d (partner θ r) ↔ holds k d θ))
    (cand_partner : ∀ θ r o, candidateIndex o ≠ r → candRead o (partner θ r) = candRead o θ)
    (probe_diff : ∀ θ r x, c (partner θ r) x ≠ c θ x ↔ inverseRow x r ≠ 0)
    (support_suffices : ∀ θ θ' x,
      (∀ r, inverseRow x r ≠ 0 → reading θ r = reading θ' r) → c θ x = c θ' x)
    (d : Data) (hCompatible : ∃ θ, ∀ k, holds k d θ) (x : Const) (J : Set Reading) :
    identifiesValue holds anchorIndex candidateIndex candRead d J (fun θ => c θ x) ↔
      ∀ r, inverseRow x r ≠ 0 → r ∈ J := by
  constructor
  · intro fixed r hr
    by_contra missing
    obtain ⟨θ, hθ⟩ := hCompatible
    have kept' : AgreesOn holds (selectedRows (K := K) anchorIndex J) d (partner θ r) := by
      intro k hk
      apply (kept d θ r k ?_).2 (hθ k)
      rintro a rfl he
      exact missing (he ▸ hk)
    have equal := fixed (partner θ r) θ kept' (fun k _ => hθ k) (by
      intro o ho
      have different : candidateIndex o ≠ r := fun he => missing (he ▸ ho)
      exact cand_partner θ r o different)
    exact (probe_diff θ r x).2 hr equal
  · intro support θ θ' h h' candidates
    apply support_suffices
    intro r hr
    have mem := support r hr
    rcases reading_cases r with ⟨a, rfl⟩ | ⟨o, rfl⟩
    · rw [read_anchor, read_anchor]
      exact ((h_anchor a d θ).1 (h (.anchor a) mem)).trans ((h_anchor a d θ').1 (h' (.anchor a) mem)).symm
    · rw [read_candidate, read_candidate]
      exact candidates o mem

/-! ## 5. The compatibility hypothesis cannot be dropped -/

theorem iff_fails_without_compatibility
    {Theta Data Anchor K Reading Candidate Const : Type}
    (holds : RowKey Anchor K → Data → Theta → Prop)
    (anchorIndex : Anchor → Reading) (candidateIndex : Candidate → Reading)
    (candRead : Candidate → Theta → ℝ) (c : Theta → Const → ℝ)
    (inverseRow : Const → Reading → ℚ) (d : Data)
    (hNone : ∀ θ, ¬ AgreesOn holds (selectedRows (K := K) anchorIndex ∅) d θ)
    (x : Const) (hx : ∃ r, inverseRow x r ≠ 0) :
    ¬ (identifiesValue holds anchorIndex candidateIndex candRead d ∅ (fun θ => c θ x) ↔
        ∀ r, inverseRow x r ≠ 0 → r ∈ (∅ : Set Reading)) := by
  intro hiff
  obtain ⟨r, hr⟩ := hx
  have hmem := hiff.1 (fun θ _ h _ _ => absurd h (hNone θ)) r hr
  simp at hmem

/-! ## 6. The five reversal readings, on local copies of the decoders -/

def eps (x y : ℝ × ℝ) : ℝ := x.1 * y.2 - x.2 * y.1
def nsq (x : ℝ × ℝ) : ℝ := x.1 ^ 2 + x.2 ^ 2
def reflect (x : ℝ × ℝ) : ℝ × ℝ := (x.1, -x.2)
noncomputable def modeJ (μ : ℝ) (X V : ℝ × ℝ) : ℝ := μ * eps X V
noncomputable def modeE (μ ω : ℝ) (X V : ℝ × ℝ) : ℝ := μ / 2 * (nsq V + ω ^ 2 * nsq X)
def epsC (X V : ℂ × ℂ) : ℂ := X.1 * V.2 - X.2 * V.1
def nsqC (X : ℂ × ℂ) : ℂ := X.1 ^ 2 + X.2 ^ 2
noncomputable def modeJC (μ : ℝ) (X V : ℂ × ℂ) : ℂ := μ * epsC X V
noncomputable def modeEC (μ : ℝ) (ω : ℂ) (X V : ℂ × ℂ) : ℂ := μ / 2 * (nsqC V + ω ^ 2 * nsqC X)
def planeEmbed (x : ℝ × ℝ) : ℂ × ℂ := ((x.1 : ℂ), (x.2 : ℂ))
def planeContinue (X : ℂ × ℂ) : ℂ × ℂ := (Complex.I * X.1, Complex.I * X.2)
noncomputable def nsqH (X : ℂ × ℂ) : ℝ := Complex.normSq X.1 + Complex.normSq X.2
noncomputable def modeEH (μ ω : ℝ) (X V : ℂ × ℂ) : ℝ := μ / 2 * (nsqH V + ω ^ 2 * nsqH X)

/-- (1) the active reversal: (−q, +E). -/
theorem reading_active (μ ω κ : ℝ) (X V : ℝ × ℝ) :
    κ * modeJ μ (reflect X) (reflect V) = -(κ * modeJ μ X V) ∧
      modeE μ ω (reflect X) (reflect V) = modeE μ ω X V := by
  constructor <;> simp only [modeJ, modeE, eps, nsq, reflect] <;> ring

/-- (2) both columns continued, real clock, bilinear decoders: (−q, −E). -/
theorem reading_bilinear (μ ω κ : ℝ) (X V : ℝ × ℝ) :
    (κ : ℂ) * modeJC μ (planeContinue (planeEmbed X)) (planeContinue (planeEmbed V)) =
        -(((κ * modeJ μ X V : ℝ)) : ℂ) ∧
      modeEC μ (ω : ℂ) (planeContinue (planeEmbed X)) (planeContinue (planeEmbed V)) =
        -((modeE μ ω X V : ℝ) : ℂ) := by
  simp only [modeJC, modeEC, epsC, nsqC, planeContinue, planeEmbed, modeJ, modeE, eps, nsq]
  push_cast
  constructor
  · linear_combination ((κ : ℂ) * μ * ((X.1 : ℂ) * V.2 - (X.2 : ℂ) * V.1)) * Complex.I_sq
  · linear_combination ((μ : ℂ) / 2 * ((V.1 : ℂ) ^ 2 + (V.2 : ℂ) ^ 2 +
      (ω : ℂ) ^ 2 * ((X.1 : ℂ) ^ 2 + (X.2 : ℂ) ^ 2))) * Complex.I_sq

/-- (3) coordinate and clock continued together: (iq, E). -/
theorem reading_joint (μ ω κ : ℝ) (X V : ℝ × ℝ) :
    (κ : ℂ) * modeJC μ (planeContinue (planeEmbed X)) (planeEmbed V) =
        Complex.I * (((κ * modeJ μ X V : ℝ)) : ℂ) ∧
      modeEC μ (-Complex.I * ω) (planeContinue (planeEmbed X)) (planeEmbed V) =
        ((modeE μ ω X V : ℝ) : ℂ) := by
  simp only [modeJC, modeEC, epsC, nsqC, planeContinue, planeEmbed, modeJ, modeE, eps, nsq]
  push_cast
  constructor
  · ring
  · linear_combination ((μ : ℂ) / 2 * (ω : ℂ) ^ 2 * ((X.1 : ℂ) ^ 2 + (X.2 : ℂ) ^ 2) *
      (Complex.I ^ 2 - 1)) * Complex.I_sq

/-- (4) Hermitian energy with the bilinear circulation: (−q, +E). -/
theorem reading_hermitian (μ ω κ : ℝ) (X V : ℝ × ℝ) :
    (κ : ℂ) * modeJC μ (planeContinue (planeEmbed X)) (planeContinue (planeEmbed V)) =
        -(((κ * modeJ μ X V : ℝ)) : ℂ) ∧
      modeEH μ ω (planeContinue (planeEmbed X)) (planeContinue (planeEmbed V)) = modeE μ ω X V := by
  refine ⟨(reading_bilinear μ ω κ X V).1, ?_⟩
  simp only [modeEH, nsqH, planeContinue, planeEmbed, Complex.normSq_mul, Complex.normSq_I,
    one_mul, Complex.normSq_ofReal, modeE, nsq]
  ring

/-- (5) one extra negative direction as a spectator, old data pulled back: (−q, +E). -/
theorem reading_embedded (μ ω κ : ℝ) (X V : ℝ × ℝ) (y : ℝ) :
    (fun p : ((ℝ × ℝ) × (ℝ × ℝ)) × ℝ => (κ * modeJ μ p.1.1 p.1.2, modeE μ ω p.1.1 p.1.2))
      ((reflect X, reflect V), -y) = (-(κ * modeJ μ X V), modeE μ ω X V) := by
  simp only [Prod.mk.injEq]
  exact reading_active μ ω κ X V

end CheckBPO

#print axioms CheckBPO.constants_procedure
#print axioms CheckBPO.dichotomy_is_logic
#print axioms CheckBPO.discharge
#print axioms CheckBPO.decoupled_read
#print axioms CheckBPO.smallest_sets_every_compatible
#print axioms CheckBPO.iff_fails_without_compatibility
#print axioms CheckBPO.reading_active
#print axioms CheckBPO.reading_bilinear
#print axioms CheckBPO.reading_joint
#print axioms CheckBPO.reading_hermitian
#print axioms CheckBPO.reading_embedded
