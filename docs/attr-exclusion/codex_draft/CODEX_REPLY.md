Created [Drafts/AttrExclusion.lean](LEAN/patterns_codex2/Drafts/AttrExclusion.lean) with all eleven cards in list (c)’s order. **After the corrections of CHECK-DRAFT-ATTR-EXCLUSION (D1 to D13), ten theorem declarations have complete proofs and one contains one `sorry`: C8's GAP, the inner lemma `coupling`, whose statement is true as written (recomputed for d = 1..4, ℓ = 0..4) and not yet proved; it needs a Clebsch–Gordan decomposition that Mathlib does not hold.** The corrected file compiles with exit 0 (under "Lean output") and is the code block below. In the first draft nine theorem declarations had complete proofs and two contained one `sorry` each; the `sorry` of C1 stood on a false statement and is gone (D1). For the first draft, both single-file checks exited with code `0`. I used the existing compiled `Forces.Projection` from the sibling `patterns` checkout through `LEAN_PATH`, after verifying that its source matched the working copy by SHA-256. The draft was the only file changed.

The two gaps of the first draft were not alike. In **C1**, the tensor commutators, eigenvalue calculation and whole-action sum are proved. §3.2(iii)’s unrestricted kernel quantifier is false (CHECK K1); the conjunct carries E1’s integrability hypothesis and is proved as a call of E1. In **C8**, both zero-mean witnesses and the central-turn obstruction are proved. The gap belongs to the statement about every fixed total \(J\); that statement is true as written (recomputed for d = 1..4, ℓ = 0..4) and not yet proved.

### Theorem and premise register

“Proved” means Lean checked the implication under the listed hypotheses. EX-P05, EX-P06 and EX-P07 appear at the physical STOPs. No theorem takes the existence of those constructions for every physical kind as a premise.

| Card | Theorem and point | Status | Premises and provenance |
|---|---|---|---|
| C6 | `antisymmetric_repeated_zero`, §3.5 | **Proved** | **DERIVED** from alternation, equality of two distinct slots, and unitary exchange. The pair norm formula uses unit \(a,b\). **STOP** at physical joint-wave and sector assignment, EX-P05/P06. |
| C2 | `class_volumes_add`, §3.2(iv) | **Proved** | **DERIVED** for a unitary involution, commuting orthogonal projection and opposite eigenvectors. EX-P13 gives relabelling closure. COL-16(d) is **UNTRACED** for the physical class map. |
| C1 | `slot_symmetric_commutes`, §3.2(i–iii) | **Proved** | **DERIVED** tensor identities for arbitrary linear \(A,g\), and action addition from E2. GRN-42 supplies the physical whole-turn reading. C-LIFT is **UNTRACED** on EX and attributed to the axiom’s words in the registry. C-DOMAIN is **UNTRACED**. The last conjunct is E1 (`Forces.Projection.pair_exchange`) with its hypothesis: the pair function is integrable on the product. §3.2(iii)’s unrestricted kernel quantifier is false (CHECK K1); the conjunct carries E1’s integrability hypothesis and is proved as a call of E1. |
| C7 | `repeated_state_lift`, §3.5 | **Proved** | **DERIVED** from the directional derivative of a unit vector, multilinearity and determinant contraction. Orthonormality applies to the distinct-orbital clause. The determinant clause is the one-slot occupation of the antisymmetric wave only through the one-body determinant identity: for orthonormal v, N!·⟨Π_−(⊗v), Σ_i slot_i(y x†) Π_−(⊗v)⟩ = Σ_i ⟨x, v_i⟩⟨v_i, y⟩. That identity is not proved in this file (pure mathematics). The repeated-state clause allows every \(n\), including \(n>\dim H\). The physical chart reading uses GRN-42 as above. |
| C11 | `two_port_share`, §3.9 | **Proved** | **UNTRACED** EX-P11 supplies the balanced mixer and unresolved quadratic detector. **DERIVED** from that apparatus map for unit inputs, either sign and any mixture share in \([0,1]\). The third conjunct's share w·read(−1) + (1 − w)·read(1) is EX-P11's quadratic detector applied to an incoherent mixture of the two sectors (**UNTRACED** with EX-P11): a substitution, as SPEC 3.9 says. **STOP**: the share read at full overlap tests EX-P06 for the kind that is read (SPEC 3.9); it does not give EX-P06 for a kind not read, and it does not bear on EX-P07. |
| C4 | `kind_character`, §3.4 | **Proved** as character algebra | **DERIVED** from a character of \(S_N\) and its action on one nonzero test vector for one transposition. The theorem includes \(N<2\). Applied to a kind, χ is EX-P06's character and `sample` is EX-P07 with C3 (both **UNTRACED**; neither is a premise of this draft). The theorem holds for every character χ of S_N; the kind's sign follows only where both hold. **STOP** at the physical common character and admissible witness, EX-P06/P07. |
| C5 | `block_exchange_sign`, §3.4 | **Proved** | **DERIVED** from the constituent flip actions and, for a total-spin component, a nonzero central intertwiner. EX-P10 is the block-relabelling identity. The physical spin Form S0/M1 is **UNTRACED**. **STOP** at EX-P05/P06; the constituent signs (−1)^(p i) = (−1)^(2j_i) need EX-P07 through C4. |
| C3 | `invariant_pair_sign`, §3.3 | **Proved** under the requested representation hypotheses | **UNTRACED** selected spin Form S0/M1. The axial characters, reversing half-turn and common action commuting with transpose are named inputs. **DERIVED** family count, sign, absence of the opposite sector, zero-separation identity and copy-label boundary. SPEC 3.3's second boundary class (a second orbital family about a third centre, with invariants in both sectors) is not drafted here; it returns to list (c). Physical admissibility reaches EX-P05/P07. |
| C9 | `filled_family`, §3.7 | **Proved** under the requested representation hypothesis | **DERIVED** exterior dimensions, swap-sector dimensions, determinant action and orbital parity. The shell count uses its two stated factor dimensions. The supplied input `unitaryCharactersTrivial` is pure mathematics and true (SU(2) is perfect: every element is a product of commutators). It is carried as a hypothesis, as card C9 allows ('det: GAP'), because Mathlib does not yet hold it; it is not a premise of the theory and carries no physics label. It enters only the rotation-invariance clause. **STOP** at the joint wave and sector of an actual kind (EX-P05, EX-P06); naming the kind's sector by its spin needs EX-P07 (C4). |
| C8 | `release_route_stops`, §3.8 | **GAP** in the coupled-\(J\) clause: true as written (recomputed for d = 1..4, ℓ = 0..4), not yet proved | `hmode` and the action Q = I_s ω ‖a‖² are GRN-40's spin wave and its reading (DERIVED there on spin A1–A3 and S-POS, which are **UNTRACED**); the constant written `Is` is GRN-40's I_s, and the conclusion holds for every value of it. COL-33’s physical kept-mean reading is **UNTRACED**; the kept S + L is outside A3's list (A3.4 holds momentum; the spin part is ALERT C-B of the Collapse object, a difference for the author), and clause (ii) does not rest on it. **DERIVED** constancy on a transitive fibre, zero frequency and action under the free-mode equation, normalized zero-mean witnesses in both sectors, and the central obstruction. The joint Casimir and swap decomposition remains open in Lean: it needs the Clebsch–Gordan decomposition of (V_j ⊗ V_j) ⊗ V_ℓ, which Mathlib does not hold. |
| C10 | `channel_filling`, §3.7 | **Proved** | **DERIVED** least distinct-mode sum for every nondecreasing spectrum. **UNTRACED** EX-P14 supplies the periodic dispersion and additive configuration energy. The channel calculation uses positive \(\omega_0,C,s,L\). Both minima are attained. |

EX-P08 supplies observational constraints. EX-P09 and EX-P12 supply **IMPORT** comparisons. None carries a Lean proof in the draft. There are zero particle instances, worked examples or toy calculations. G8: N = 11 new general statements (C1's last conjunct a call of E1), S = 0, W = 0, T = 0. Number-test notes: C10's channel has one distance coordinate (SPECIFIC unless widened to D coordinates); C6 (iii) is the pair case of det[⟨a_i, a_k⟩]/N!.

### Notes for conversion to mathematics

**§3.1.** The construction uses copies of each pattern’s existing arguments. To infer that the physical exchange reading factors through the existing spin reading requires a joint wave, one sign per kind, and an admissible direction-free pair for every kind. Those are the three physical STOPs. The factorization criterion already appears in `AttrStandingWaves.existing_readings_carry_iff`.

**§3.2.** Swapping the slots commutes with both the sum of identical one-slot operators and a common linear transformation. Both exchanged combinations have eigenvalue \(\lambda+\mu\), and admitted actions add in the whole-unit lattice. A label-blind orthogonal projection preserves opposite exchange eigenvalues, so their cross term vanishes for every relative phase. The existing pairing theorem reverses the two integrations when the joint kernel is integrable. §3.2(iii)’s unrestricted kernel quantifier is false (CHECK K1); the conjunct carries E1’s integrability hypothesis and is proved as a call of E1. [Existing pairing theorem](LEAN/patterns_codex2/forces/Forces/Projection.lean:222)

**§3.3.** Write \(p=2j\). At an arbitrary reference direction, axial invariance leaves exactly the \(p+1\) coefficients of opposite magnetic index. Each choice extends uniquely to a direction-free family. Reversing the relative direction and exchanging the slots multiplies every such family by \((-1)^p\), the scalar of a full turn on one spin factor. At zero separation the same identity holds. Independent radial or spectator copy labels permit invariant families of both signs.

**§3.4.** A nonzero vector detects the scalar of one transposition. Conjugacy carries that scalar to every transposition, and generation gives \(\chi(\sigma)=\operatorname{sgn}(\sigma)^{2j}\). Exchanging corresponding constituents of equally prepared blocks multiplies their signs. The product is \((-1)^{N_{\mathrm{odd}}}\) and equals the central-turn scalar on every occurring total-spin component. Applying the character calculation to an entire physical kind reaches EX-P06/P07.

**§3.5.** Equal factors in distinct slots make the alternating projection vanish. Unitary exchange then gives zero amplitude against every wave of negative exchange in any complete-state basis. For a repeated positive tensor, differentiating in each slot gives \(n\langle u,du\rangle\), and the chart transition is the \(n\)-th power. Rank-one probes recover \(n\,uu^\dagger\) for repeated occupation and unit occupation on each orthonormal orbital of a determinant.

**§3.6.** For \(k\geq0\), the fixed-character spin-space calculation gives \(k+1\) lowest modes, eigenvalue \(k(k+2)\), and \(j=k/2\). Negative winding gives the conjugate representation. The spectrum for every winding k (k + 1 lowest modes, eigenvalue k(k + 2), j = k/2) is stated on the published Spin page, Appendix A2 ('Character and two lowest modes'; site clone `Internal-Spaces\Spin-from-Internal-Geometry\Spin-from-Internal-Geometry.html`, anchor `s-app-A2`) and in EX §13: HINT/IMPORT until derived. GRN-40 holds the odd-degree band only (ℓ = 1, 3, 5, …). The physical exchange inference for even winding reaches the §3.4 STOP.

**§3.7.** A \(d\)-dimensional family has \(\binom dq\) alternating states at occupation \(q\). Its top exterior power is one-dimensional, and rotations act there by their determinant. The supplied character fact (pure mathematics and true; carried as a hypothesis because Mathlib does not yet hold it) makes that determinant one. In the free periodic channel, filling the \(N\) lowest distinct complete modes attains the minimum, including a partially filled level. Its negative length derivative is strictly positive once a nonzero spatial mode is occupied. Allowing repetitions gives the length-independent minimum \(Ns\omega_0\).

**§3.8.** Transitivity makes an invariant one-pattern wave constant. Its rotational derivatives vanish, giving zero frequency and action under the specified free-mode equation. For every \(j\geq\tfrac12\), Lean constructs a unit wave in each exchange sector with all three generator-sum means zero. The central turn also forces an equivariant map from a negative-central-sign source into two identical spin factors to vanish. The remaining step identifies the joint Casimir and swap eigenspaces needed for the fixed-\(J\) result. It is a GAP: the statement is true as written (recomputed for d = 1..4, ℓ = 0..4) and not yet proved; it needs the Clebsch–Gordan decomposition of the tensor product, which Mathlib does not hold.

**§3.9.** The two one-particle paths through the balanced mixer contribute opposite direct and exchanged amplitudes to the coincidence port. Their squared norm gives \(p_{LR}=(1-\eta|\langle a,b\rangle|^2)/2\). At full overlap the negative and positive sectors read one and zero, respectively, so an incoherent mixture reads exactly its negative-sector share.

### Lean output

**The corrected file** (FIX-DRAFTS-2, Sat 5 Dec 2026, 22:31:37 to 22:31:53 PST, by `date`): a byte-identical copy compiled with `lake -d LEAN\patterns env lean fix_drafts_2/AttrExclusion.lean`, run from `LEAN\patterns_codex2\` (the way CHECK-DRAFT-ATTR-EXCLUSION compiled it: `Forces.Projection` is built in `patterns`). Exit 0. One warning, "declaration uses `sorry`", at `release_route_stops` (line 716): C8's GAP, the inner lemma `coupling`, true as written and not yet proved. Ten theorems on `propext`, `Classical.choice`, `Quot.sound` only; `release_route_stops` also on `sorryAx`:

```text
fix_drafts_2/AttrExclusion.lean:716:8: warning: declaration uses `sorry`
'AttrExclusion.antisymmetric_repeated_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.class_volumes_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.slot_symmetric_commutes' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.repeated_state_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.two_port_share' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.kind_character' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.block_exchange_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.invariant_pair_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.filled_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.release_route_stops' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'AttrExclusion.channel_filling' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Codex's last run on the first draft, before the corrections** (two `sorry`; the one in `slot_symmetric_commutes` stood on a false statement and is gone, CHECK-DRAFT-ATTR-EXCLUSION D1):

```text
Drafts/AttrExclusion.lean:124:8: warning: declaration uses `sorry`
Drafts/AttrExclusion.lean:692:8: warning: declaration uses `sorry`
'AttrExclusion.antisymmetric_repeated_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.class_volumes_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.slot_symmetric_commutes' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'AttrExclusion.repeated_state_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.two_port_share' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.kind_character' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.block_exchange_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.invariant_pair_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.filled_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.release_route_stops' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'AttrExclusion.channel_filling' depends on axioms: [propext, Classical.choice, Quot.sound]
```

### Complete file

```lean
import Mathlib
import CollapseFromObservation.Admission
import Forces.Projection

/-!
# Exclusion and the complete state of identical patterns

§3, list (c). EX §11 gives the setup: “Take one copy of \(V_j\) per packet
and put \(p=2j\). At fixed nonzero separation the only directional argument
is \(\hat r\).” The centre motion is removed and the spectators agree.
The algebra allows every finite slot count. A transposition acts on two slots.
Symbols for lengths, actions and frequencies retain their source units.

The DERIVED statements below are mathematical implications. Their named
domains specify the objects under test. UNTRACED labels identify the physical
inputs in the SPEC. EX-P13 defines identical labels. EX-P08 is observational.
EX-P09 and EX-P12 are comparison imports and carry no proof here.
-/

open scoped TensorProduct BigOperators ComplexConjugate
open CollapseFromObservation
namespace AttrExclusion
noncomputable section
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

section C6

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]

/-- The signed sum over all slot permutations, divided by `n!`, extended by multilinearity. -/
def antisymmetricProjection {n : ℕ} :
    Module.End ℂ (PiTensorProduct ℂ (fun _ : Fin n => V)) :=
  PiTensorProduct.lift ((n.factorial : ℂ)⁻¹ •
    (MultilinearMap.alternatization
      (PiTensorProduct.tprod ℂ : (Fin n → V) →ₘₗ[ℂ] _)).toMultilinearMap)

/-- The antisymmetric projection on the tensor square, in commutor form. -/
def antisymmetricPair (x : V ⊗[ℂ] V) : V ⊗[ℂ] V :=
  (2 : ℂ)⁻¹ • (x - TensorProduct.comm ℂ V V x)

/-- C6, §3.5. DERIVED from alternation, unitary exchange and the tensor inner product.
The slots `hij`, `heq` contain equal factors. For an amplitude, `hswap` is a
unitary exchanging those slots of `pureTensor`, and `ψ` has eigenvalue minus one
under that exchange. The two-factor norm formula assumes unit norms for `a` and `b`. -/
theorem antisymmetric_repeated_zero :
    (∀ {n : ℕ} (v : Fin n → V) {i j : Fin n} (_hij : i ≠ j) (_heq : v i = v j),
      antisymmetricProjection (PiTensorProduct.tprod ℂ v) = 0) ∧
    (∀ {n : ℕ} (pureTensor : (Fin n → V) →ₘₗ[ℂ] H) (v : Fin n → V)
      {i j : Fin n} (_hij : i ≠ j) (_heq : v i = v j) (swap : H ≃ₗᵢ[ℂ] H)
      (_hswap : ∀ w, swap (pureTensor w) = pureTensor (w ∘ Equiv.swap i j))
      (ψ : H) (_hψ : swap ψ = -ψ), inner ℂ ψ (pureTensor v) = 0) ∧
    (∀ (a b : V) (_ha : ‖a‖ = 1) (_hb : ‖b‖ = 1),
      ‖antisymmetricPair (a ⊗ₜ[ℂ] b)‖ ^ 2 = (1 - ‖inner ℂ a b‖ ^ 2) / 2) := by
  refine ⟨?_, ?_, ?_⟩
  · intro n v i j hij heq
    simp [antisymmetricProjection, PiTensorProduct.lift.tprod,
      AlternatingMap.map_eq_zero_of_eq _ v heq hij]
  · intro n pureTensor v i j _hij heq swap hswap ψ hψ
    have hfixed : swap (pureTensor v) = pureTensor v := by
      rw [hswap, show v ∘ Equiv.swap i j = v from funext (Equiv.apply_swap_eq_self heq)]
    have h := swap.inner_map_map ψ (pureTensor v)
    rw [hψ, hfixed, inner_neg_left] at h
    exact add_self_eq_zero.mp (neg_eq_iff_add_eq_zero.mp h)
  · intro a b ha hb
    rw [antisymmetricPair, TensorProduct.comm_tmul, norm_smul, mul_pow, norm_sub_sq (𝕜 := ℂ),
      TensorProduct.inner_tmul, ← inner_conj_symm b a, RCLike.mul_conj,
      ← RCLike.ofReal_pow, RCLike.ofReal_re]
    norm_num [ha, hb]
    ring

-- STOP: Applying C6 to physical packets requires a joint amplitude (EX-P05) and
-- the alternating-sector assignment for the kind, including embedded pairs (EX-P06).
end C6

section C2

/-- C2, §3.2(iv). DERIVED for opposite eigenspaces of a unitary involution.
EX-P13 gives relabelling closure. COL-16(d) is UNTRACED for the physical class map.
The orthogonal projection onto `U` commutes
with `T` by `hcomm`, and `hp` and `hm` give the two opposite exchange eigenvalues.
The relative phase angle `α` is any real number. -/
theorem class_volumes_add (T : H ≃ₗᵢ[ℂ] H) (_hT : Function.Involutive T)
    (U : Submodule ℂ H) [U.HasOrthogonalProjection]
    (hcomm : ∀ z, T (U.starProjection z) = U.starProjection (T z))
    (p m : H) (hp : T p = p) (hm : T m = -m) (α : ℝ) :
    inner ℂ p m = 0 ∧ inner ℂ (U.starProjection p) (U.starProjection m) = 0 ∧
    ‖U.starProjection (p + Complex.exp ((α : ℂ) * Complex.I) • m)‖ ^ 2 =
      ‖U.starProjection p‖ ^ 2 + ‖U.starProjection m‖ ^ 2 := by
  have orth {x y : H} (hx : T x = x) (hy : T y = -y) : inner ℂ x y = 0 := by
    have h := T.inner_map_map x y
    rw [hx, hy, inner_neg_right] at h
    exact add_self_eq_zero.mp (neg_eq_iff_add_eq_zero.mp h)
  have ho := orth
    (show T (U.starProjection p) = U.starProjection p by rw [hcomm, hp])
    (show T (U.starProjection m) = -U.starProjection m by rw [hcomm, hm, map_neg])
  refine ⟨orth hp hm, ho, ?_⟩
  rw [map_add, map_smul, norm_add_sq (𝕜 := ℂ), inner_smul_right, ho,
    norm_smul, Complex.norm_exp_ofReal_mul_I]
  simp

-- STOP: Interpreting these components as physical joint amplitudes requires EX-P05.
-- Selecting a single exchange sector for every pair of a kind requires EX-P06.
end C2

section C1

open TensorProduct
variable {V : Type*} [AddCommGroup V] [Module ℂ V]

/-- The sum of one linear operator acting in each of the two tensor slots. -/
def slotSum (A : Module.End ℂ V) : Module.End ℂ (V ⊗[ℂ] V) :=
  map A LinearMap.id + map LinearMap.id A

/-- C1, §3.2(i–iii). DERIVED tensor identities, addition in the whole-turn
lattice (E2) and E1 on its integrability domain. The last conjunct is E1
(`Forces.Projection.pair_exchange`) with its hypothesis: the pair function is integrable
on the product. Without it the two orderings can differ, even for a nonnegative
measurable kernel and two s-finite measures, at every d (CHECK-DRAFT-ATTR-EXCLUSION K1).
The use of the whole-turn test for physical packets is GRN-42, C-LIFT and
C-DOMAIN (UNTRACED on EX). The same complex-linear `A` acts in each summand and the same `g` in
both tensor factors. If `a` and `b` obey the displayed eigenvalue equations for
`A`, their exchanged combinations have eigenvalue `u + v`; coefficients `s = 1`
and `s = -1` give both exchange signs. The equation includes a zero combination. -/
theorem slot_symmetric_commutes (A g : Module.End ℂ V) :
    Commute (TensorProduct.comm ℂ V V).toLinearMap (slotSum A) ∧
    Commute (TensorProduct.comm ℂ V V).toLinearMap (map g g) ∧
    (∀ (a b : V) (u v : ℂ) (_ha : A a = u • a) (_hb : A b = v • b) (s : ℂ),
      slotSum A (a ⊗ₜ[ℂ] b + s • (b ⊗ₜ[ℂ] a)) =
        (u + v) • (a ⊗ₜ[ℂ] b + s • (b ⊗ₜ[ℂ] a))) ∧
    (∀ (s a b : ℝ) (_hs : s ≠ 0) (_ha : WholeTurn s a) (_hb : WholeTurn s b),
      WholeTurn s (a+b)) ∧
    (∀ (μ ν : MeasureTheory.Measure Forces.ElectricDistance.Space)
      [MeasureTheory.SFinite μ] [MeasureTheory.SFinite ν] (K : ℝ → ℝ)
      (d : Forces.ElectricDistance.Space),
      MeasureTheory.Integrable (fun z : Forces.ElectricDistance.Space ×
        Forces.ElectricDistance.Space => K ‖d + z.1 - z.2‖) (ν.prod μ) →
      Forces.Projection.pairAverage μ ν K d = Forces.Projection.pairAverage ν μ K (-d)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · change _ ∘ₗ _ = _ ∘ₗ _
    ext a b
    simp [slotSum, add_comm]
  · change _ ∘ₗ _ = _ ∘ₗ _
    ext a b
    simp
  · intro a b u v ha hb s
    have pure (x y : V) (r t : ℂ) (hx : A x = r • x) (hy : A y = t • y) :
        slotSum A (x ⊗ₜ[ℂ] y) = (r + t) • (x ⊗ₜ[ℂ] y) := by
      simp [slotSum, hx, hy, ← smul_tmul', tmul_smul, add_smul]
    rw [map_add, map_smul, pure a b u v ha hb, pure b a v u hb ha, add_comm v u,
      smul_add, smul_comm s]
  · intro s a b hs ha hb
    obtain ⟨m, rfl⟩ := (wholeTurn_iff hs).1 ha
    obtain ⟨n, rfl⟩ := (wholeTurn_iff hs).1 hb
    exact (wholeTurn_iff hs).2 ⟨m+n, by push_cast; ring⟩
  · intro μ ν _ _ K d hi; exact Forces.Projection.pair_exchange μ ν K d hi

-- STOP: A physical two-packet tensor amplitude requires EX-P05. The commutators
-- preserve both exchange signs. Assigning a kind to one sign requires EX-P06.
end C1

/-- The bra of a pure product, on the algebraic tensor product of all slots. -/
def productBra {n : ℕ} (v : Fin n → H) :=
  PiTensorProduct.lift ((MultilinearMap.mkPiAlgebra ℂ (Fin n) ℂ).compLinearMap
    (fun i => (innerSL ℂ (v i)).toLinearMap))

/-- Sum of the one-orbital occupation operators, acting on a probe vector. -/
def occupation {n : ℕ} (v : Fin n → H) (z : H) : H := ∑ i, inner ℂ (v i) z • v i

/-- C7, §3.5. DERIVED tensor and determinant contractions. The local directional
derivative `du`, unit norm `hu`, orthonormal occupied orbitals `hv` and unit
`hs` are mathematical domains. GRN-42 C-LIFT / C-DOMAIN are UNTRACED for the
physical reading of the chart transition (Admission, G18–G20). The last two
identities test the occupation operator against every rank-one probe.
The determinant clause is the one-slot occupation of the antisymmetric wave only through
the one-body determinant identity: for orthonormal v,
N!·⟨Π_−(⊗v), Σ_i slot_i(y x†) Π_−(⊗v)⟩ = Σ_i ⟨x, v_i⟩⟨v_i, y⟩. That identity is not proved
in this file (pure mathematics). -/
theorem repeated_state_lift (n : ℕ) (u : ℝ → H) (t : ℝ) (v' : H)
    (du : HasDerivAt u v' t) (hu : ‖u t‖ = 1) (s φ : ℝ) (hs : s ≠ 0)
    (x y : H) :
    HasDerivAt (fun r => productBra (fun _ : Fin n => u t)
      (PiTensorProduct.tprod ℂ (fun _ => u r))) (n * inner ℂ (u t) v') t ∧
    transition s (n * s) φ = transition s s φ ^ n ∧ WholeTurn s (n * s) ∧
    (∀ z : ℂ, PiTensorProduct.tprod ℂ (fun _ : Fin n => z • u t) =
      z^n • PiTensorProduct.tprod ℂ (fun _ : Fin n => u t)) ∧
    (∑ i : Fin n, productBra (fun _ : Fin n => u t) (PiTensorProduct.tprod ℂ
      (Function.update (fun _ => u t) i (inner ℂ x (u t) • y)))) =
        n * (inner ℂ x (u t) * inner ℂ (u t) y) ∧
    (∀ (v : Fin n → H) (_hv : Orthonormal ℂ v), (∑ i : Fin n, (Matrix.of (fun k l => inner ℂ (v k)
      (Function.update v i (inner ℂ x (v i) • y) l))).det) =
        ∑ i, inner ℂ x (v i) * inner ℂ (v i) y) ∧
    (∀ z, occupation (fun _ : Fin n => u t) z = (n : ℂ) • (inner ℂ (u t) z • u t)) ∧
    (∀ (v : Fin n → H) (_hv : Orthonormal ℂ v) i, occupation v (v i) = v i) ∧
    (∀ (v : Fin n → H) z (_hperp : ∀ i, inner ℂ (v i) z = 0), occupation v z = 0) := by
  classical
  have bra (f g : Fin n → H) :
      productBra f (PiTensorProduct.tprod ℂ g) = ∏ i, inner ℂ (f i) (g i) := by
    simp [productBra, PiTensorProduct.lift.tprod]
  refine ⟨?_, ?_, (wholeTurn_iff hs).2 ⟨n, by simp⟩, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp only [bra, Finset.prod_const, Finset.card_univ, Fintype.card_fin]
    have h := (hasDerivAt_const t (u t)).inner ℂ du
    simpa [hu] using h.fun_pow n
  · simp only [transition, mul_div_cancel_right₀ _ hs, div_self hs, one_mul,
      Complex.ofReal_mul, Complex.ofReal_natCast, mul_assoc, Complex.exp_natCast_mul]
  · intro z
    simpa using (PiTensorProduct.tprod ℂ (s := fun _ : Fin n => H)).map_smul_univ
      (fun _ => z) (fun _ => u t)
  · trans ∑ _ : Fin n, inner ℂ x (u t) * inner ℂ (u t) y
    · apply Finset.sum_congr rfl
      intro i _
      rw [bra]
      rw [Finset.prod_eq_single i]
      · simp
      · intro k _ hki
        simp [Function.update_of_ne hki, hu]
      · simp
    · simp
  · intro v hv
    apply Finset.sum_congr rfl
    intro i _
    let c (k : Fin n) := inner ℂ x (v i) * inner ℂ (v k) y
    have hm : Matrix.of (fun k l => inner ℂ (v k)
        (Function.update v i (inner ℂ x (v i) • y) l)) =
        (1 : Matrix (Fin n) (Fin n) ℂ).updateCol i (fun k => ∑ l, c l • (1 : Matrix _ _ ℂ) k l) := by
      ext k l
      by_cases hl : l = i
      · subst l
        simp [Matrix.updateCol, c, Matrix.one_apply]
      · simp [Matrix.updateCol, orthonormal_iff_ite.mp hv, Matrix.one_apply, hl]
    rw [hm, Matrix.det_updateCol_sum]
    simp [c]
  · intro z
    simp [occupation, Nat.cast_smul_eq_nsmul]
  · intro v hv i
    simp [occupation, orthonormal_iff_ite.mp hv]
  · intro v z hz
    simp [occupation, hz]

-- STOP: Reading the repeated pure tensor or determinant as the physical joint wave needs EX-P05.

/-- C11, §3.9. UNTRACED EX-P11 (`mixer`): the balanced port amplitudes
and unresolved quadratic detector. DERIVED algebra on unit inputs `ha`, `hb`;
`w` is the negative-sector fraction of an incoherent mixture.
The third conjunct's share w·read(−1) + (1 − w)·read(1) is EX-P11's quadratic detector
applied to an incoherent mixture of the two sectors (UNTRACED with EX-P11): a
substitution, as SPEC 3.9 says. -/
theorem two_port_share (a b : H) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1)
    (read : ℝ → ℝ) (w : Set.Icc (0 : ℝ) 1)
    (mixer : ∀ η : ℝ, η = 1 ∨ η = -1 → read η =
      let c : ℂ := 1 / Real.sqrt 2
      ‖(c * -c) • (a ⊗ₜ[ℂ] b) + ((η : ℂ) * c * c) • (b ⊗ₜ[ℂ] a)‖ ^ 2) :
    (∀ η : ℝ, η = 1 ∨ η = -1 →
      read η = (1 - η * ‖inner ℂ a b‖ ^ 2) / 2) ∧
    (‖inner ℂ a b‖ = 1 → read (-1) = 1 ∧ read 1 = 0 ∧
      w.val * read (-1) + (1 - w.val) * read 1 = w.val) := by
  have coef : (1 / (Real.sqrt 2 : ℂ)) ^ 2 = (2 : ℂ)⁻¹ := by
    rw [one_div, inv_pow, ← Complex.ofReal_pow, Real.sq_sqrt (by norm_num)]
    norm_num
  have formula : ∀ η : ℝ, η = 1 ∨ η = -1 →
      read η = (1 - η * ‖inner ℂ a b‖ ^ 2) / 2 := by
    intro η hη
    let c : ℂ := 1 / Real.sqrt 2
    have ports : (c * -c) • (a ⊗ₜ[ℂ] b) + ((η : ℂ) * c * c) • (b ⊗ₜ[ℂ] a) =
        -(c^2 • (a ⊗ₜ[ℂ] b - (η : ℂ) • (b ⊗ₜ[ℂ] a))) := by
      rw [smul_sub, smul_smul, neg_sub]
      module
    rw [mixer η hη]
    change ‖(c * -c) • (a ⊗ₜ[ℂ] b) + ((η : ℂ) * c * c) • (b ⊗ₜ[ℂ] a)‖ ^ 2 = _
    rw [ports, norm_neg, show c^2 = _ from coef, norm_smul, norm_inv, mul_pow]
    rcases hη with rfl | rfl
    · simp only [Complex.ofReal_one, one_smul, one_mul]
      rw [norm_sub_sq (𝕜 := ℂ), TensorProduct.inner_tmul, ← inner_conj_symm b a,
        RCLike.mul_conj, ← RCLike.ofReal_pow, RCLike.ofReal_re]
      norm_num [ha, hb]
      ring
    · simp only [Complex.ofReal_neg, Complex.ofReal_one, neg_one_smul, sub_neg_eq_add]
      rw [norm_add_sq (𝕜 := ℂ), TensorProduct.inner_tmul, ← inner_conj_symm b a,
        RCLike.mul_conj, ← RCLike.ofReal_pow, RCLike.ofReal_re]
      norm_num [ha, hb]
      ring
  refine ⟨formula, fun h => ?_⟩
  rw [formula (-1) (Or.inr rfl), formula 1 (Or.inl rfl), h]
  norm_num

-- STOP: The share read at full overlap tests EX-P06 for the kind that is read (SPEC 3.9).
-- It is an observation, kind by kind: it does not give EX-P06 for a kind not read, and it
-- does not bear on EX-P07.

/-- C4, §3.4. DERIVED from conjugacy of transpositions and generation of S_N.
`sample` tests an abstract character on one nonzero vector, with the vacuous
case for fewer than two slots. The scalar on a transposition is the single-slot
central turn in the spin-p/2 representation.
Applied to a kind, χ is EX-P06's character and `sample` is EX-P07 with C3 (both
UNTRACED; neither is a premise of this draft). The theorem holds for every character χ
of S_N; the kind's sign follows only where both hold (STOP below). -/
theorem kind_character {n : ℕ} (p : ℕ) (χ : Equiv.Perm (Fin n) →* ℂˣ)
    (sample : n < 2 ∨ ∃ (i k : Fin n) (v : H), i ≠ k ∧ v ≠ 0 ∧
      (χ (Equiv.swap i k) : ℂ) • v = (-1 : ℂ) ^ p • v) :
    (∀ σ, (χ σ : ℂ) = (((Equiv.Perm.sign σ : ℤˣ) : ℤ) : ℂ) ^ p) ∧
    (∀ i k : Fin n, i ≠ k → ∀ x : H, (χ (Equiv.swap i k) : ℂ) • x =
      (-1 : ℂ) ^ p • x) := by
  have swaps (i k : Fin n) (hik : i ≠ k) : (χ (Equiv.swap i k) : ℂ) = (-1 : ℂ)^p := by
    rcases sample with hn | ⟨a, b, v, hab, hv, he⟩
    · exact False.elim (hik (Fin.ext (by omega)))
    · rw [isConj_iff_eq.mp (χ.map_isConj (Equiv.Perm.isConj_swap hik hab))]
      exact smul_left_injective ℂ hv he
  refine ⟨fun σ => ?_, fun i k h x => by rw [swaps i k h]⟩
  induction σ using Equiv.Perm.swap_induction_on with
  | one => simp
  | swap_mul σ i k hik ih =>
    simp [swaps i k hik, Equiv.Perm.sign_swap hik, ih]
    rw [← mul_pow, neg_one_mul]

-- STOP: Assigning χ and the sample to every kind needs EX-P06 and EX-P07. This also stops the physical no-new-space and even-winding sign inferences.

/-- C5, §3.4. DERIVED block relabelling in the group of independent pair flips.
`actions` gives the constituent signs on a common wave (EX-P10 algebra).
`central` specifies an intertwining total-spin component of the tensor product,
and `nonzero` says that component occurs. Form S0/M1 is UNTRACED as physics. -/
theorem block_exchange_sign {n : ℕ} (p : Fin n → ℕ) (P : ℕ)
    (ρ : (Fin n → Multiplicative (ZMod 2)) →* Module.End ℂ H) (ψ : H)
    (actions : ∀ i, ρ (Pi.mulSingle i (Multiplicative.ofAdd (1 : ZMod 2))) ψ =
      (-1 : ℂ) ^ p i • ψ)
    {V : Fin n → Type*} [∀ i, AddCommGroup (V i)] [∀ i, Module ℂ (V i)] :
    ρ (fun _ => Multiplicative.ofAdd (1 : ZMod 2)) ψ = (∏ i, (-1 : ℂ)^p i) • ψ ∧
    (∏ i, (-1 : ℂ)^p i) = (-1 : ℂ) ^ (Finset.univ.filter fun i => Odd (p i)).card ∧
    (∀ (F : (Π i, V i) →ₘₗ[ℂ] H) (_nonzero : ∃ v, F v ≠ 0)
      (_central : ∀ v, F (fun i => (-1 : ℂ) ^ p i • v i) = (-1 : ℂ)^P • F v),
      (-1 : ℂ)^P = ∏ i, (-1 : ℂ)^p i) := by
  classical
  let flip (i : Fin n) : Fin n → Multiplicative (ZMod 2) := Pi.mulSingle i (Multiplicative.ofAdd (1 : ZMod 2))
  have act (S : Finset (Fin n)) : ρ (∏ i ∈ S, flip i) ψ = (∏ i ∈ S, (-1 : ℂ)^p i) • ψ := by
    induction S using Finset.induction_on with
    | empty => simp
    | insert i S hi ih =>
      rw [Finset.prod_insert hi, Finset.prod_insert hi, map_mul, mul_apply_eq_comp,
        ih, map_smul, actions i, smul_smul, mul_comm]
  have allFlip : (∏ i, flip i) = fun _ => Multiplicative.ofAdd (1 : ZMod 2) := by
    ext k
    simp [flip, Finset.prod_apply, Pi.mulSingle_apply]
  refine ⟨allFlip ▸ act Finset.univ, ?_, ?_⟩
  · rw [← Finset.prod_const]
    rw [Finset.prod_filter]
    apply Finset.prod_congr rfl
    intro i _
    rcases Nat.even_or_odd (p i) with h | h
    · simp [h.neg_one_pow, Nat.not_odd_iff_even.mpr h]
    · simp [h.neg_one_pow, h]
  · intro F nonzero central
    obtain ⟨v, hv⟩ := nonzero
    apply smul_left_injective ℂ hv
    change (-1 : ℂ)^P • F v = _ • F v
    rw [← central, F.map_smul_univ]
    rfl

-- STOP: Identifying actual equally prepared wholes with these joint waves and scalar constituent sectors needs EX-P05 and EX-P06; the constituent signs (−1)^(p i) = (−1)^(2j_i) need EX-P07 through C4.

abbrev Weights (p : ℕ) := Fin (p + 1)
abbrev PairCoeffs (p : ℕ) := Matrix (Weights p) (Weights p) ℂ

/-- A wave on the direction sphere, written on rotations modulo the axial
stabilizer. The first identity rotates both spin slots; the second descends
to the direction. The choice of reference axis is arbitrary. -/
def DirectionFree {G : Type*} [Group G] {p : ℕ} (D : G →* Module.End ℂ (PairCoeffs p))
    (axis : ℝ → G) (A : G → PairCoeffs p) :=
  (∀ g h, A (g*h) = D g (A h)) ∧ (∀ g t, A (g * axis t) = A g)

/-- C3, §3.3. UNTRACED Form S0/M1 as selected spin geometry. Named mathematical
representation data in the basis of magnetic indices are `weights` (axial characters),
`half` (lift of the reversing half-turn) and `diagonal` (identical spin actions
commute with transpose). The central turn on one symmetric power is (-1)^p.
The unrestricted radial or spectator copy labels below carry the trivial rotation
action. Ordered distinct copy labels and their reversals span both swap signs.
SPEC 3.3's second boundary class (a second orbital family about a third centre, with
invariants in both sectors) is not drafted here; it returns to list (c). -/
theorem invariant_pair_sign {G : Type*} [Group G] (p : ℕ)
    (D : G →* Module.End ℂ (PairCoeffs p)) (axis : ℝ → G) (J : G)
    (weights : ∀ t v i k, D (axis t) v i k =
      Complex.exp ((((i.val : ℂ) + k.val - p) * t) * Complex.I) * v i k)
    (half : ∀ v (i k : Weights p), D J v i k =
      (-1 : ℂ) ^ (i.val+k.val) * v i.rev k.rev)
    (diagonal : ∀ g v, (D g v).transpose = D g v.transpose) :
    (∀ c : Weights p → ℂ, ∃! A, DirectionFree D axis A ∧ ∀ i, A 1 i i.rev = c i) ∧
    (∀ A, DirectionFree D axis A → ∀ g, (A (g*J)).transpose = (-1 : ℂ)^p • A g) ∧
    (∀ A, DirectionFree D axis A →
      (∀ g, (A (g*J)).transpose = -((-1 : ℂ)^p) • A g) → A = 0) ∧
    (∀ v, (∀ g, D g v = v) → v.transpose = (-1 : ℂ)^p • v) ∧
    (∀ (F : (Fin p → H) →ₘₗ[ℂ] H) v, F (fun i => -v i) = (-1 : ℂ)^p • F v) ∧
    (∀ {B : Type} (l r : B), l ≠ r → ∀ ε : ℂ, ε = 1 ∨ ε = -1 →
      ∃ A : B → B → G → PairCoeffs p, (∀ i k, DirectionFree D axis (A i k)) ∧
        A l r ≠ 0 ∧ ∀ i k g, (A k i (g*J)).transpose = (ε * (-1 : ℂ)^p) • A i k g) := by
  classical
  let seed (c : Weights p → ℂ) : PairCoeffs p := fun i k => if k = i.rev then c i else 0
  have key (v : PairCoeffs p) : (∀ t, D (axis t) v = v) ↔ v = seed (fun i => v i i.rev) := by
    constructor
    · intro h
      ext i k
      by_cases e : k = i.rev
      · simp [seed, e]
      · have hsum : i.val + k.val ≠ p := by
          intro he
          apply e (Fin.ext (by simp only [Fin.val_rev]; omega))
        have hc : (i.val : ℂ) + k.val - p ≠ 0 := by
          apply sub_ne_zero.mpr
          exact_mod_cast hsum
        have hh := congrFun (congrFun (h (Real.pi / ((i.val : ℝ) + k.val - p))) i) k
        rw [weights] at hh
        push_cast at hh
        rw [show ((i.val : ℂ) + k.val - p) * (Real.pi / ((i.val : ℂ) + k.val - p)) =
          Real.pi by field_simp, Complex.exp_pi_mul_I] at hh
        simp [seed, e]
        linear_combination -hh / 2
    · intro h t
      ext i k
      rw [weights]
      by_cases e : k = i.rev
      · have hi : i.val + k.val = p := by subst k; simp only [Fin.val_rev]; omega
        have he : (i.val : ℂ) + k.val - p = 0 := sub_eq_zero.mpr (by exact_mod_cast hi)
        simp [he]
      · have hz := congrFun (congrFun h i) k
        simp [seed, e] at hz
        simp [hz]
  have build (c : Weights p → ℂ) : DirectionFree D axis (fun g => D g (seed c)) := by
    have hz := (key (seed c)).2 (by ext i k; simp [seed])
    exact ⟨fun g h => by simp, fun g t => by simp [hz]⟩
  have unique (c : Weights p → ℂ) : ∃! A, DirectionFree D axis A ∧ ∀ i, A 1 i i.rev = c i := by
    refine ⟨fun g => D g (seed c), ⟨build c, fun i => by simp [seed, id]⟩, ?_⟩
    rintro A ⟨h, hc⟩
    have h0 (t : ℝ) : D (axis t) (A 1) = A 1 := by
      simpa using (h.1 (axis t) 1).symm.trans (by simpa using h.2 1 t)
    funext g
    simpa [((key _).1 h0 : A 1 = _), hc] using h.1 g 1
  have sign (A : G → PairCoeffs p) (h : DirectionFree D axis A) (g : G) :
      (A (g*J)).transpose = (-1 : ℂ)^p • A g := by
    have h0 (t : ℝ) : D (axis t) (A 1) = A 1 := by
      simpa using (h.1 (axis t) 1).symm.trans (by simpa using h.2 1 t)
    have hJ : (D J (A 1)).transpose = (-1 : ℂ)^p • A 1 := by
      ext i k
      change D J (A 1) k i = (-1 : ℂ)^p * A 1 i k
      rw [half]
      have hbase := (key _).1 h0
      by_cases e : k = i.rev
      · subst k
        have hi : i.rev.val + i.val = p := by simp only [Fin.val_rev]; omega
        rw [hi, Fin.rev_rev]
      · have hz := congrFun (congrFun hbase i) k
        have hz' := congrFun (congrFun hbase k.rev) i.rev
        simp [seed, e] at hz
        simp [seed, Ne.symm e] at hz'
        simp [hz, hz']
    have orbit (k : G) : A k = D k (A 1) := by simpa using h.1 k 1
    rw [h.1, orbit J, diagonal, hJ, map_smul, ← orbit]
  refine ⟨unique, sign, ?_, ?_, ?_, ?_⟩
  · intro A h ho
    funext g
    have hh := (sign A h g).symm.trans (ho g)
    rw [neg_smul] at hh
    ext i k
    have he := congrFun (congrFun hh i) k
    change (-1 : ℂ)^p * A g i k = -((-1 : ℂ)^p * A g i k) at he
    exact (mul_eq_zero.mp (add_self_eq_zero.mp (eq_neg_iff_add_eq_zero.mp he))).resolve_left (by simp)
  · intro v h
    simpa using sign (fun _ => v) ⟨fun _ _ => (h _).symm, fun _ _ => rfl⟩ 1
  · intro F v
    simpa using F.map_smul_univ (fun _ => (-1 : ℂ)) v
  · intro B l r hne ε hε
    obtain ⟨A, ⟨hA, hc⟩, _⟩ := unique (fun _ => 1)
    let f (i k : B) : ℂ := (if i = l ∧ k = r then 1 else 0) +
      ε * (if k = l ∧ i = r then 1 else 0)
    have flip (i k : B) : f k i = ε * f i k := by
      unfold f
      split_ifs <;> rcases hε with rfl | rfl <;> norm_num
    refine ⟨fun i k g => f i k • A g, fun i k =>
      ⟨fun g h => by simp only [hA.1, map_smul], fun g t => by simp only [hA.2]⟩, ?_, ?_⟩
    · intro hz
      have h := congrFun (congrFun (congrFun hz 1) 0) (0 : Weights p).rev
      change f l r * A 1 0 (0 : Weights p).rev = 0 at h
      rw [hc] at h
      simp [f, hne.symm] at h
    · intro i k g
      rw [Matrix.transpose_smul, sign A hA, flip, smul_smul, smul_smul]
      congr 1
      ring

-- STOP: Treating the constructed mathematical family as an admissible isolated physical pair needs EX-P05 and EX-P07.

section FilledFamily
open Module

/-- Exchange eigenspace inside the ordinary complex tensor square. -/
abbrev pairExchangeSector (W : Type*) [AddCommGroup W] [Module ℂ W] (s : ℂ) :=
  Module.End.eigenspace (TensorProduct.comm ℂ W W).toLinearMap s

/-- Coordinates on the +1 swap eigenspace, indexed by unordered pairs. -/
private noncomputable def symmetricCoordinates {I W : Type*} [Fintype I] [AddCommGroup W]
    [Module ℂ W] (b : Basis I ℂ W) :
    pairExchangeSector W 1 ≃ₗ[ℂ] (Sym2 I → ℂ) := by
  have flipCoeff (x : W ⊗[ℂ] W) (i j : I) :
      (b.tensorProduct b).equivFun ((TensorProduct.comm ℂ W W) x) (i, j) =
        (b.tensorProduct b).equivFun x (j, i) := by
    induction x using TensorProduct.inductionOn with
    | tmul x y => simp [Basis.equivFun_apply, mul_comm]
    | add x y hx hy => simpa only [map_add, Pi.add_apply] using congrArg₂ (· + ·) hx hy
  let B := (b.tensorProduct b).equivFun
  have hs (x : pairExchangeSector W 1) (i j : I) : B x.val (i, j) = B x.val (j, i) := by
    have h : TensorProduct.comm ℂ W W x.val = x.val := by
      simpa using Module.End.mem_eigenspace_iff.mp x.prop
    simpa only [h] using flipCoeff x.val i j
  let expandCoeffs (y : Sym2 I → ℂ) := B.symm (fun p ↦ y s(p.1, p.2))
  have hExpand (y : Sym2 I → ℂ) : expandCoeffs y ∈ pairExchangeSector W 1 := by
    rw [Module.End.mem_eigenspace_iff, one_smul]
    apply B.injective
    funext ⟨i, j⟩
    change B (TensorProduct.comm ℂ W W (expandCoeffs y)) (i, j) = B (expandCoeffs y) (i, j)
    rw [flipCoeff]
    dsimp only [expandCoeffs]
    rw [B.apply_symm_apply]
    exact congrArg y Sym2.eq_swap
  exact {
    toFun := fun x ↦ Sym2.lift ⟨fun i j ↦ B x.val (i, j), hs x⟩
    invFun := fun y ↦ ⟨expandCoeffs y, hExpand y⟩
    left_inv := fun x ↦ Subtype.ext <| by
      apply B.injective
      funext ⟨i, j⟩
      simp [expandCoeffs]
    right_inv := fun y ↦ by
      funext p
      induction p using Sym2.inductionOn with
      | _ i j => simp [expandCoeffs]
    map_add' := fun x y ↦ by
      funext p
      induction p using Sym2.inductionOn with
      | _ i j => simp
    map_smul' := fun r x ↦ by
      funext p
      induction p using Sym2.inductionOn with
      | _ i j => simp
  }

/-- C9. The alternating family uses its actual exterior power in every degree.
The two spin sectors are eigenspaces of exchange on the spin tensor square.
The shell capacity uses the stated dimensions of its orbital and spin factors.
The supplied input `unitaryCharactersTrivial` is pure mathematics and true (SU(2) is
perfect: every element is a product of commutators). It is carried as a hypothesis, as
card C9 allows ('det: GAP'), because Mathlib does not yet hold it; it is not a premise
of the theory and carries no physics label. The determinant has unit norm for every
unitary representation, so this input fixes its top exterior power pointwise.
`orbitalDimension` and `spinDimension` supply the shell's two mode counts.
The relative orbital mode is the diagonal restriction of a real multilinear form.
`L` here is the orbital degree. -/
theorem filled_family (W S O X : Type*) [NormedAddCommGroup W] [InnerProductSpace ℂ W] [FiniteDimensional ℂ W]
    [AddCommGroup S] [Module ℂ S] [FiniteDimensional ℂ S]
    [AddCommGroup O] [Module ℂ O] [FiniteDimensional ℂ O] [AddCommGroup X] [Module ℝ X]
    (L twiceSpin : ℕ) :
    (∀ q, finrank ℂ (⋀[ℂ]^q W) = (finrank ℂ W).choose q) ∧
    (∀ q, q ≤ finrank ℂ W → 0 < finrank ℂ (⋀[ℂ]^q W)) ∧
    (∀ q, finrank ℂ W < q → ∀ v : ⋀[ℂ]^q W, v = 0) ∧
    finrank ℂ (⋀[ℂ]^(finrank ℂ W) W) = 1 ∧
    (∀ f : W →ₗ[ℂ] W, exteriorPower.map (finrank ℂ W) f = f.det • LinearMap.id) ∧
    (∀ (_unitaryCharactersTrivial : ∀ χ : Matrix.specialUnitaryGroup (Fin 2) ℂ →* ℂˣ,
        (∀ g, ‖(χ g : ℂ)‖ = 1) → χ = 1)
      (ρ : Matrix.specialUnitaryGroup (Fin 2) ℂ →* (W ≃ₗᵢ[ℂ] W)) g,
        (ρ g).toLinearEquiv.toLinearMap.det = 1 ∧
        exteriorPower.map (finrank ℂ W) (ρ g).toLinearEquiv.toLinearMap = LinearMap.id) ∧
    (∀ (_orbitalDimension : finrank ℂ O = 2 * L + 1) (_spinDimension : finrank ℂ S = twiceSpin + 1),
      finrank ℂ (O ⊗[ℂ] S) = (2 * L + 1) * (twiceSpin + 1)) ∧
    IsCompl (pairExchangeSector S 1) (pairExchangeSector S (-1)) ∧
    finrank ℂ (pairExchangeSector S 1) = finrank ℂ S * (finrank ℂ S + 1) / 2 ∧
    finrank ℂ (pairExchangeSector S (-1)) = finrank ℂ S * (finrank ℂ S - 1) / 2 ∧
    finrank ℂ (⋀[ℂ]^2 S) = finrank ℂ (pairExchangeSector S (-1)) ∧
    (∀ (T : MultilinearMap (.id ℝ) (fun _ : Fin L ↦ X) ℂ) (x y : X),
      T (fun _ ↦ y - x) = (-1 : ℂ) ^ L * T (fun _ ↦ x - y)) ∧
    (∀ (χ : ℂ) (v : S ⊗[ℂ] S), (-1 : ℂ) ^ L • TensorProduct.comm ℂ S S v = χ • v ↔
      v ∈ pairExchangeSector S (χ * (-1) ^ L)) := by
  classical
  have topAction (f : W →ₗ[ℂ] W) :
      exteriorPower.map (finrank ℂ W) f = f.det • LinearMap.id := by
    let b := Module.finBasis ℂ W
    let D := exteriorPower.alternatingMapLinearEquiv b.det
    have hD : Function.Injective D := by
      apply (LinearMap.injective_iff_surjective_of_finrank_eq_finrank (by simp)).mpr
      apply LinearMap.surjective_iff_ne_zero.mpr
      intro h
      exact b.det_ne_zero ((exteriorPower.alternatingMapLinearEquiv.map_eq_zero_iff).mp h)
    apply exteriorPower.linearMap_ext
    apply AlternatingMap.ext
    intro v
    apply hD
    simp [D, LinearMap.compAlternatingMap_apply]
    exact b.det_comp f v
  have splitSquare : IsCompl (pairExchangeSector S 1) (pairExchangeSector S (-1)) := by
    let τ : Module.End ℂ (S ⊗[ℂ] S) := (TensorProduct.comm ℂ S S).toLinearMap
    change IsCompl (τ.eigenspace 1) (τ.eigenspace (-1))
    refine ⟨τ.eigenspaces_iSupIndep.pairwiseDisjoint (by norm_num : (1 : ℂ) ≠ -1), ?_⟩
    rw [codisjoint_iff, Submodule.eq_top_iff']
    intro x
    have h : τ (τ x) = x := TensorProduct.comm_comm _ _ _ x
    rw [Submodule.mem_sup]
    refine ⟨(2 : ℂ)⁻¹ • (x + τ x), ?_, (2 : ℂ)⁻¹ • (x - τ x), ?_, ?_⟩
    · rw [Module.End.mem_eigenspace_iff]
      simp [h, add_comm]
    · rw [Module.End.mem_eigenspace_iff]
      simp [h, ← smul_neg]
    · module
  have dimPlus : finrank ℂ (pairExchangeSector S 1) = (finrank ℂ S + 1).choose 2 := by
    simpa only [Module.finrank_fintype_fun_eq_card, Sym2.card, Fintype.card_fin] using
      (symmetricCoordinates (Module.finBasis ℂ S)).finrank_eq
  have chooseSquare (d : ℕ) : (d + 1).choose 2 + d.choose 2 = d * d := by
    induction d with
    | zero => decide
    | succ d ih =>
      simp only [Nat.choose_succ_succ, Nat.choose_one_right, Nat.choose_zero_right] at *
      nlinarith [ih]
  have dimMinus : finrank ℂ (pairExchangeSector S (-1)) = (finrank ℂ S).choose 2 := by
    have h := Submodule.finrank_add_eq_of_isCompl splitSquare
    rw [dimPlus, Module.finrank_tensorProduct] at h
    have hc := chooseSquare (finrank ℂ S)
    omega
  refine ⟨fun _ ↦ by simp, fun q h ↦ by simpa using Nat.choose_pos h, ?_, by simp, topAction,
    ?_, ?_, splitSquare, ?_, ?_, ?_, ?_, ?_⟩
  · intro q h v
    exact (Module.finrank_zero_iff.mp (by simp [Nat.choose_eq_zero_of_lt h] :
      finrank ℂ (⋀[ℂ]^q W) = 0)).elim _ _
  · intro unitaryCharactersTrivial ρ g
    let forget : (W ≃ₗᵢ[ℂ] W) →* (W ≃ₗ[ℂ] W) :=
      { toFun f := f.toLinearEquiv, map_one' := rfl, map_mul' := fun _ _ ↦ rfl }
    let χ := LinearEquiv.det.comp (forget.comp ρ)
    have hu (k : Matrix.specialUnitaryGroup (Fin 2) ℂ) : ‖(χ k : ℂ)‖ = 1 := by
      change ‖((ρ k).toLinearEquiv.det : ℂ)‖ = 1
      rw [LinearEquiv.coe_det, ← LinearMap.normDet_eq_norm_det]
      exact (ρ k).toLinearIsometry.normDet_eq_one
    have hχ : (ρ g).toLinearEquiv.det = 1 := DFunLike.congr_fun (unitaryCharactersTrivial χ hu) g
    have hd : (ρ g).toLinearEquiv.toLinearMap.det = 1 := by
      simpa only [LinearEquiv.coe_det, Units.val_one] using congrArg Units.val hχ
    exact ⟨hd, by simp [topAction, hd]⟩
  · intro orbitalDimension spinDimension
    rw [Module.finrank_tensorProduct, orbitalDimension, spinDimension]
  · rw [dimPlus, Nat.choose_two_right, Nat.add_sub_cancel, Nat.mul_comm]
  · rw [dimMinus, Nat.choose_two_right]
  · rw [exteriorPower.finrank_eq, dimMinus]
  · intro T x y
    simpa only [neg_one_smul, neg_sub, RingHom.id_apply, Finset.prod_const,
      Finset.card_univ, Fintype.card_fin, Complex.real_smul, Complex.ofReal_pow,
      Complex.ofReal_neg, Complex.ofReal_one] using
      T.map_smul_univ (fun _ ↦ (-1 : ℝ)) (fun _ ↦ x - y)
  · intro χ v
    rw [Module.End.mem_eigenspace_iff]
    have sq : (-1 : ℂ) ^ L * (-1) ^ L = 1 := by rw [← mul_pow]; simp
    constructor
    · intro h
      change TensorProduct.comm ℂ S S v = (χ * (-1) ^ L) • v
      have e := congrArg (fun t : S ⊗[ℂ] S ↦ (-1 : ℂ) ^ L • t) h
      simpa only [smul_smul, sq, one_smul, mul_comm ((-1 : ℂ) ^ L) χ] using e
    · intro h
      change TensorProduct.comm ℂ S S v = _ at h
      rw [h, smul_smul, mul_left_comm, sq, mul_one]

end FilledFamily

-- STOP: Assigning the alternating capacity to an actual kind needs its joint wave and sector (EX-P05, EX-P06); naming the kind's sector by its spin needs EX-P07 (C4).

section C8

open TensorProduct

/-- `d = 2j`; the index `k` represents the magnetic index `k - d/2`. -/
abbrev SpinWeights (d : ℕ) := EuclideanSpace ℂ (Fin (d + 1))

private def raiseEntry {d : ℕ} (i k : Fin (d+1)) : ℂ :=
  if i.val = k.val + 1 then (Real.sqrt ((d - k.val : ℕ) * (k.val + 1 : ℝ)) : ℂ) else 0

/-- Matrices of (Jx,Jy,Jz) in the orthonormal basis of magnetic indices. -/
private def spinMatrix (d : ℕ) (axis : Fin 3) : Matrix (Fin (d+1)) (Fin (d+1)) ℂ :=
  Matrix.of (fun i k : Fin (d+1) =>
    if axis = 0 then (raiseEntry i k + raiseEntry k i) / 2
    else if axis = 1 then (raiseEntry i k - raiseEntry k i) / (2 * Complex.I)
    else if i = k then (k.val : ℂ) - d / 2 else 0)

def spinGenerator (d : ℕ) (axis : Fin 3) : Module.End ℂ (SpinWeights d) :=
  Matrix.toEuclideanLin (spinMatrix d axis)

/-- Total Casimir and full exchange in the two spin slots and the relative orbital slot. -/
def coupledSpinOccurs (d ℓ J : ℕ) (s : ℂ) : Prop :=
  let generator (a : Fin 3) :=
    TensorProduct.map (slotSum (spinGenerator d a)) LinearMap.id +
      TensorProduct.map LinearMap.id (spinGenerator (2*ℓ) a)
  ∃ ψ : (SpinWeights d ⊗[ℂ] SpinWeights d) ⊗[ℂ] SpinWeights (2*ℓ), ψ ≠ 0 ∧
    (-1 : ℂ)^ℓ • TensorProduct.map (TensorProduct.comm ℂ _ _).toLinearMap LinearMap.id ψ = s • ψ ∧
    (∑ a : Fin 3, (generator a)^2) ψ = ((J : ℂ) * (J+1)) • ψ

/-- Derivative of the wave along a left rotation parametrized by physical angle. -/
def rotationDerivative {G X : Type*} [Group G] [MulAction G X] (path : ℝ → G)
    (wave : X → ℂ) (x : X) := deriv (fun t => wave ((path t)⁻¹ • x)) 0

/-- C8, §3.8. Mathematical domains: `G` acts transitively on the fibre `X`,
`hinv` gives invariance of the complex wave, and `hnonzero` makes its value at `x₀`
nonzero. `path` gives the three physical-angle rotation paths. `hmode` and the action
Q = I_s ω ‖a‖² are GRN-40's spin wave and its reading (DERIVED there on spin A1–A3 and
S-POS, which are UNTRACED); the constant written `Is` is GRN-40's I_s, and the
conclusion holds for every value of it. The vanishing is DERIVED
under those identifications. For the spin matrices, `hd` gives `d = 2j ≥ 1`
and `hs` chooses `s = ±1`. Full exchange includes the relative orbital factor
`(-1)^ℓ`. `hcentral` is equivariance of the complex-linear `F` at the central
turn, with source sign minus one and each target factor of sign `(-1)^d`.
The zero means and the central obstruction are DERIVED in these representations.
EX-P04 / COL-33 is UNTRACED for reading a generator mean as the physically kept
mean of S + L. The kept S + L is outside A3's list (A3.4 holds momentum; the spin part
is ALERT C-B of the Collapse object, a difference for the author). Clause (ii) does not
rest on it: it shows that the kept mean does not select a sector.
The tensor witness here has the two spin slots.
The coupled-J clause (SPEC 3.8 (ii), every total J) rests on the inner lemma `coupling`,
which is a GAP: its statement is true as written (recomputed for d = 1..4, ℓ = 0..4,
CHECK-DRAFT-ATTR-EXCLUSION R1) and not yet proved. The missing piece is the
Clebsch–Gordan decomposition of (V_j ⊗ V_j) ⊗ V_ℓ under the total generators, with the
swap acting by (−1)^(2j−S) on each spin-S part; Mathlib does not hold it. -/
theorem release_route_stops {G X E : Type*} [Group G] [MulAction G X]
    [MulAction.IsPretransitive G X] [AddCommGroup E] [Module ℂ E] :
    (∀ (wave : X → ℂ) (x₀ : X), (∀ (g : G) x, wave (g • x) = wave x) →
      ∀ (path : Fin 3 → ℝ → G) (Ω ω Is : ℝ), wave x₀ ≠ 0 →
      (ω : ℂ)^2 * wave x₀ = -4 * (Ω : ℂ)^2 *
        ∑ a, rotationDerivative (path a) (rotationDerivative (path a) wave) x₀ →
      (∀ x, wave x = wave x₀) ∧ ω = 0 ∧ Is * ω * ‖wave x₀‖^2 = 0) ∧
    (∀ d : ℕ, 0 < d → ∀ s : ℂ, s = 1 ∨ s = -1 →
      ∃ ψ : SpinWeights d ⊗[ℂ] SpinWeights d, ‖ψ‖ = 1 ∧
        TensorProduct.comm ℂ _ _ ψ = s • ψ ∧
        ∀ a, inner ℂ ψ (slotSum (spinGenerator d a) ψ) = 0) ∧
    (∀ d : ℕ, 0 < d →
      (∀ J, 0 < J → (∃ ℓ, coupledSpinOccurs d ℓ J 1) ∧
        (∃ ℓ, coupledSpinOccurs d ℓ J (-1))) ∧
      (∀ s, (∃ ℓ, coupledSpinOccurs d ℓ 0 s) ↔ s = (-1 : ℂ)^d)) ∧
    (∀ (d : ℕ) (F : E →ₗ[ℂ] SpinWeights d ⊗[ℂ] SpinWeights d),
      (∀ x, TensorProduct.map ((-1 : ℂ)^d • LinearMap.id)
        ((-1 : ℂ)^d • LinearMap.id) (F x) = F (-x)) → F = 0) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro wave x₀ hinv path Ω ω Is hnonzero hmode
    have hc (x : X) : wave x = wave x₀ := by
      obtain ⟨g, hg⟩ := MulAction.exists_smul_eq G x₀ x
      exact hg ▸ hinv g x₀
    have hd (a : Fin 3) : rotationDerivative (path a) wave = 0 := by
      funext x
      simp [rotationDerivative, hinv]
    have hw : ω = 0 := by
      simp only [hd] at hmode
      simp [rotationDerivative, hnonzero] at hmode
      exact hmode
    exact ⟨hc, hw, by simp [hw]⟩
  · intro d hd s hs
    let u := (EuclideanSpace.single (0 : Fin (d+1)) (1 : ℂ))
    let v := (EuclideanSpace.single (Fin.last d) (1 : ℂ))
    let p := u ⊗ₜ[ℂ] v
    let q := v ⊗ₜ[ℂ] u
    let w := p + s • q
    have hidx : (0 : Fin (d+1)) ≠ Fin.last d := fun h => by
      have := congrArg Fin.val h
      simp_all
    have huu : inner ℂ u u = 1 := by simp [u]
    have hvv : inner ℂ v v = 1 := by simp [v]
    have huv : inner ℂ u v = 0 := by simp [u, v, EuclideanSpace.inner_single_left, hidx]
    have hun : ‖u‖ = 1 := by simp [u]
    have hvn : ‖v‖ = 1 := by simp [v]
    have hvu := inner_eq_zero_symm.mp huv
    have hw : w ≠ 0 := by
      intro he
      have h : inner ℂ p w = 1 := by
        rw [show w = p + s • q from rfl, inner_add_right, inner_smul_right p q s]
        simp only [p, q, inner_tmul, huu, hvv, huv, one_mul, zero_mul, mul_zero, add_zero]
      simp [he] at h
    let c : ℂ := ((‖w‖ : ℝ)⁻¹ : ℝ)
    refine ⟨c • w, ?_, ?_, ?_⟩
    · simp [c, norm_smul, norm_ne_zero_iff.mpr hw]
    · rw [map_smul, smul_comm s]
      congr 1
      rcases hs with rfl | rfl <;> simp [w, p, q, add_comm]
    · intro a
      have entry (i : Fin (d+1)) :
          inner ℂ (EuclideanSpace.single i (1 : ℂ))
            (spinGenerator d a (EuclideanSpace.single i (1 : ℂ))) =
          (if a = 0 ∨ a = 1 then 0 else (i.val : ℂ) - d/2) := by
        rw [EuclideanSpace.inner_single_left]
        change _ * (Matrix.mulVec (spinMatrix d a) (Pi.single i (1 : ℂ))) i = _
        rw [Matrix.mulVec_single_one]
        simp [spinMatrix, raiseEntry]
        split_ifs <;> simp_all
      have hz : inner ℂ u (spinGenerator d a u) + inner ℂ v (spinGenerator d a v) = 0 := by
        rw [show u = _ from rfl, show v = _ from rfl, entry, entry]
        split_ifs <;> simp
        ring
      rw [map_smul, inner_smul_left w _ c, inner_smul_right w _ c]
      suffices h : inner ℂ w (slotSum (spinGenerator d a) w) = 0 by simp [h]
      rcases hs with rfl | rfl <;>
        simp [w, p, q, slotSum, inner_add_left, inner_add_right, hun, hvn, huv, hvu] <;> linear_combination 2 * hz
  · intro d hd
    have coupling (ℓ J : ℕ) (s : ℂ) : coupledSpinOccurs d ℓ J s ↔ ∃ S : ℕ,
        S ≤ d ∧ S ≤ ℓ + J ∧ ℓ ≤ S + J ∧ J ≤ S + ℓ ∧ s = (-1 : ℂ)^(d-S+ℓ) := by
      -- GAP (true as written; recomputed for d = 1..4, ℓ = 0..4, CHECK-DRAFT-ATTR-EXCLUSION
      -- R1): a nonzero joint eigenvector of the full exchange and the total Casimir with
      -- values s and J(J+1) exists iff some S ≤ d satisfies the triangle conditions with ℓ
      -- and J and s = (−1)^(d−S+ℓ). Needs the su(2) relations of `spinMatrix`, a
      -- highest-weight vector in each spin-S part for '⇐', and the decomposition of the
      -- tensor product for '⇒' (for J = 0: Casimir zero gives an invariant vector, and C3
      -- gives its sign). Mathlib has the sl₂-triple results but no Clebsch–Gordan
      -- decomposition.
      sorry
    constructor
    · intro J hJ
      let k := d-1+J
      have ha : coupledSpinOccurs d J J ((-1 : ℂ)^k) :=
        (coupling _ _ _).2 ⟨1, by omega, by omega, by omega, by omega, rfl⟩
      have hb : coupledSpinOccurs d (J+1) J (-((-1 : ℂ)^k)) := by
        apply (coupling _ _ _).2
        refine ⟨1, by omega, by omega, by omega, by omega, ?_⟩
        change -((-1 : ℂ)^k) = (-1 : ℂ)^(k+1)
        simp [pow_succ]
      rcases neg_one_pow_eq_or ℂ k with h | h
      · exact ⟨⟨J, h ▸ ha⟩, ⟨J+1, by simpa [h] using hb⟩⟩
      · exact ⟨⟨J+1, by simpa [h] using hb⟩, ⟨J, h ▸ ha⟩⟩
    · intro s
      constructor
      · rintro ⟨ℓ, hs⟩
        obtain ⟨S, hSd, hS, hℓ, _, he⟩ := (coupling _ _ _).1 hs
        rwa [show d-S+ℓ=d by omega] at he
      · rintro rfl
        exact ⟨0, (coupling _ _ _).2 ⟨0, by omega, by omega, by omega, by omega, by simp⟩⟩
  · intro d F hcentral
    have hpair : TensorProduct.map ((-1 : ℂ)^d • (LinearMap.id : Module.End ℂ (SpinWeights d)))
        ((-1 : ℂ)^d • LinearMap.id) = (LinearMap.id : Module.End ℂ (SpinWeights d ⊗[ℂ] SpinWeights d)) := by
      ext u v
      simp [TensorProduct.tmul_smul, ← TensorProduct.smul_tmul', smul_smul, ← mul_pow]
    ext x
    have h := hcentral x
    rw [hpair, LinearMap.id_apply, map_neg] at h
    have hz : (2 : ℂ) • F x = 0 := by
      rw [two_smul]
      exact eq_neg_iff_add_eq_zero.mp h
    exact (smul_eq_zero.mp hz).resolve_left (by norm_num)

-- STOP: Realizing an invariant output as an isolated physical pair requires
-- EX-P05 (joint amplitude) and EX-P07 (admissible invariant pair for the kind).
end C8

/-- The integer twoJ is twice J. Each spatial integer has exactly twoJ + 1 slots. -/
abbrev ChannelMode (twoJ : ℕ) := ℤ × Fin (twoJ + 1)

def channelSlot (twoJ : ℕ) : ℕ ≃ ChannelMode twoJ :=
  (Nat.divModEquiv (twoJ + 1)).trans
    (Equiv.prodCongr Equiv.intEquivNat.symm (Equiv.refl _))

def channelFrequency (ω₀ C : ℝ) (n : ℤ) (L : ℝ) : ℝ :=
  Real.sqrt (ω₀ ^ 2 + C ^ 2 * ((2 * Real.pi * n) / L) ^ 2)

/-- C10. EX-P14 (UNTRACED) identifies periodic free configuration energies with the
additive mode sum. The enumeration, its ordering, both attained minima, and the
derivative of the distinct-mode minimum follow by mathematics. `L` here is the channel
length. -/
theorem channel_filling (twoJ N : ℕ) (e : ℕ → ℝ) (he : Monotone e)
    (ω₀ C s L : ℝ) (hω : 0 < ω₀) (hC : 0 < C) (hs : 0 < s) (hL : 0 < L)
    (energy : (Fin N → ChannelMode twoJ) → ℝ → ℝ)
    (EX_P14 : ∀ f ℓ, 0 < ℓ → energy f ℓ = s * ∑ i, channelFrequency ω₀ C (f i).1 ℓ) :
    let r := channelSlot twoJ
    let spectrum := fun ℓ => Set.range (fun f : Fin N ↪ ChannelMode twoJ => energy f ℓ)
    let force := fun i : Fin N => C ^ 2 * (2 * Real.pi * (r i).1) ^ 2 /
      (L ^ 3 * channelFrequency ω₀ C (r i).1 L)
    IsLeast (Set.range (fun f : Fin N ↪ ℕ => ∑ i, e (f i))) (∑ i : Fin N, e i) ∧
    IsLeast (spectrum L) (s * ∑ i : Fin N, channelFrequency ω₀ C (r i).1 L) ∧
    IsLeast (Set.range (fun f : Fin N → ChannelMode twoJ => energy f L)) (N * s * ω₀) ∧
    -deriv (fun ℓ => sInf (spectrum ℓ)) L = s * ∑ i, force i ∧
    ((∃ i : Fin N, (r i).1 ≠ 0) → 0 < -deriv (fun ℓ => sInf (spectrum ℓ)) L) := by
  intro r spectrum force
  have rank_le (f : Fin N ↪o ℕ) (i : Fin N) : i.val ≤ f i := by
    rcases i with ⟨i, hi⟩
    induction i with
    | zero => exact Nat.zero_le _
    | succ i ih =>
      exact Nat.succ_le_of_lt ((ih (by omega)).trans_lt
        (f.strictMono (show (⟨i, by omega⟩ : Fin N) < ⟨i + 1, hi⟩ from Nat.lt_succ_self i)))
  have sorted (w : ℕ → ℝ) (hw : Monotone w) :
      IsLeast (Set.range (fun f : Fin N ↪ ℕ => ∑ i, w (f i))) (∑ i : Fin N, w i) := by
    refine ⟨⟨Fin.valEmbedding, rfl⟩, ?_⟩
    rintro _ ⟨f, rfl⟩
    let A := Finset.univ.map f
    have hA : A.card = N := by simp [A]
    calc
      _ ≤ ∑ i : Fin N, w (A.orderEmbOfFin hA i) := Finset.sum_le_sum fun i _ => hw (rank_le _ i)
      _ = ∑ k ∈ A, w k := by
        conv_rhs => rw [← A.map_orderEmbOfFin_univ hA, Finset.sum_map]
        rfl
      _ = _ := Finset.sum_map _ _ _
  have absRank (z : ℤ) : (Equiv.intEquivNat z + 1) / 2 = z.natAbs := by
    cases z with
    | ofNat n => change (2 * n + 1) / 2 = n; omega
    | negSucc n => change (2 * n + 1 + 1) / 2 = n + 1; omega
  have ordered : Monotone (fun k => (r k).1.natAbs) := by
    intro a b hab
    change (Equiv.intEquivNat.symm (a / (twoJ + 1))).natAbs ≤
           (Equiv.intEquivNat.symm (b / (twoJ + 1))).natAbs
    simp only [← absRank, Equiv.apply_symm_apply]
    exact Nat.div_le_div_right (Nat.add_le_add_right (Nat.div_le_div_right hab) 1)
  have freq_le (ℓ : ℝ) {a b : ℤ} (h : a.natAbs ≤ b.natAbs) :
      channelFrequency ω₀ C a ℓ ≤ channelFrequency ω₀ C b ℓ := by
    have hn : (a.natAbs : ℤ) ^ 2 ≤ (b.natAbs : ℤ) ^ 2 := by gcongr
    simp only [Int.natCast_natAbs, sq_abs] at hn
    have hab : (a : ℝ) ^ 2 ≤ (b : ℝ) ^ 2 := by exact_mod_cast hn
    unfold channelFrequency
    apply Real.sqrt_le_sqrt
    simp only [div_pow, mul_pow]
    gcongr
  have minusMin (ℓ : ℝ) (hℓ : 0 < ℓ) : IsLeast (spectrum ℓ)
      (s * ∑ i : Fin N, channelFrequency ω₀ C (r i).1 ℓ) := by
    refine ⟨⟨Fin.valEmbedding.trans r.toEmbedding, EX_P14 _ _ hℓ⟩, ?_⟩
    rintro _ ⟨f, rfl⟩
    change _ ≤ energy f ℓ
    rw [EX_P14 _ _ hℓ]
    apply mul_le_mul_of_nonneg_left _ hs.le
    let w k := channelFrequency ω₀ C (r k).1 ℓ
    apply (sorted w (fun _ _ hab => freq_le _ (ordered hab))).2
    exact ⟨f.trans r.symm.toEmbedding, by simp [w]⟩
  have zeroFreq : channelFrequency ω₀ C 0 L = ω₀ := by simp [channelFrequency, Real.sqrt_sq hω.le]
  have plusMin : IsLeast (Set.range (fun f : Fin N → ChannelMode twoJ => energy f L))
      (N * s * ω₀) := by
    constructor
    · refine ⟨fun _ => (0, 0), ?_⟩
      change energy (fun _ => (0, 0)) L = _
      rw [EX_P14 _ _ hL]; simp [zeroFreq]; ring
    · rintro _ ⟨f, rfl⟩
      change _ ≤ energy f L
      rw [EX_P14 _ _ hL]
      calc
        _ = s * ∑ _ : Fin N, channelFrequency ω₀ C 0 L := by simp [zeroFreq]; ring
        _ ≤ _ := mul_le_mul_of_nonneg_left (Finset.sum_le_sum fun i _ =>
          freq_le _ (Nat.zero_le (f i).1.natAbs)) hs.le
  have modeDeriv (i : Fin N) :
      HasDerivAt (channelFrequency ω₀ C (r i).1) (-force i) L := by
    let k : ℝ := 2 * Real.pi * (r i).1
    have hd := (((hasDerivAt_const L k).div (hasDerivAt_id L) hL.ne').pow 2).const_mul (C ^ 2)
    have hv : 0 < ω₀ ^ 2 + C ^ 2 * (k / L) ^ 2 := by positivity
    convert (hd.const_add (ω₀ ^ 2)).sqrt hv.ne' using 1
    · rfl
    change -(C ^ 2 * k ^ 2 / (L ^ 3 * √(ω₀ ^ 2 + C ^ 2 * (k / L) ^ 2))) = _
    have hroot := (Real.sqrt_pos.2 hv).ne'
    simp only [Pi.div_apply, Pi.pow_apply, id_eq, Nat.cast_ofNat, Nat.reduceSub, pow_one,
      zero_mul, zero_sub, mul_one]
    generalize hR : √(ω₀ ^ 2 + C ^ 2 * (k / L) ^ 2) = R at *
    field_simp
  have hD : HasDerivAt (fun ℓ => sInf (spectrum ℓ)) (s * ∑ i, -force i) L :=
    ((HasDerivAt.fun_sum (u := Finset.univ) (fun i _ => modeDeriv i)).const_mul s).congr_of_eventuallyEq
      ((eventually_gt_nhds hL).mono fun ℓ hℓ => (minusMin ℓ hℓ).csInf_eq)
  have pressure : -deriv (fun ℓ => sInf (spectrum ℓ)) L = s * ∑ i, force i := by
    rw [hD.deriv, Finset.sum_neg_distrib]; ring
  refine ⟨sorted e he, minusMin L hL, plusMin, pressure, ?_⟩
  rintro ⟨i, hi⟩
  rw [pressure]
  apply mul_pos hs
  have hpos (j : Fin N) : 0 < channelFrequency ω₀ C (r j).1 L := by unfold channelFrequency; positivity
  apply Finset.sum_pos' (fun j _ => div_nonneg (mul_nonneg (sq_nonneg _) (sq_nonneg _))
    (mul_nonneg (pow_nonneg hL.le _) (hpos j).le))
  refine ⟨i, Finset.mem_univ _, ?_⟩
  have hn : ((r i).1 : ℝ) ≠ 0 := by exact_mod_cast hi
  exact div_pos (mul_pos (sq_pos_of_pos hC)
    (sq_pos_of_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) Real.pi_ne_zero) hn)))
    (mul_pos (pow_pos hL _) (hpos i))

-- STOP: Choosing the occupancy domain of a physical kind by its spin needs EX-P05, EX-P06 and EX-P07.

/-! ## Appendix D. Open gaps and what is required to close each

* §3.1, §§3.3–3.6. EX-P05, EX-P06 and EX-P07 are UNTRACED. Geometry
  must construct the joint amplitude on copies of the existing arguments.
  Granularity must derive the common sector, including embedded pairs, and
  exhibit a nonzero admissible direction-free pair for every kind. C3 classifies
  the mathematical families and C4 tests a character. Applying the §3.1
  factorization test to physical readings needs those three results.
  The function to call then is `AttrStandingWaves.existing_readings_carry_iff`.
* §3.2(iii). §3.2(iii)'s unrestricted kernel quantifier is false
  (CHECK-DRAFT-ATTR-EXCLUSION K1); the conjunct carries E1's integrability
  hypothesis and is proved as a call of E1. No gap remains here. The C1 tensor
  and whole-action calculations are independent.
* §3.3. SPEC 3.3's second boundary class (a second orbital family about a third
  centre, with invariants in both sectors) is not drafted here; it returns to list (c).
* §3.5, §3.7 (pure mathematics, carried and not proved in this file). The one-body
  determinant identity named in C7's docstring; the triviality of every U(1)-valued
  character of SU(2), C9's hypothesis `unitaryCharactersTrivial` (true: SU(2) is
  perfect; Mathlib does not yet hold it).
* §3.6. The spectrum for every winding k (k + 1 lowest modes, eigenvalue k(k + 2),
  j = k/2) is stated on the published Spin page, Appendix A2 ('Character and two
  lowest modes'; site clone
  `Internal-Spaces\Spin-from-Internal-Geometry\Spin-from-Internal-Geometry.html`,
  anchor `s-app-A2`) and in EX §13: HINT/IMPORT until derived. GRN-40 holds the
  odd-degree band only (ℓ = 1, 3, 5, …).
* §3.8(ii). GAP, true as written (recomputed for d = 1..4, ℓ = 0..4,
  CHECK-DRAFT-ATTR-EXCLUSION R1), not yet proved: for the total-J statement, identify
  the joint eigenspaces of the displayed Casimir and swap, including their parity, as
  in `coupling`. The missing piece is the Clebsch–Gordan decomposition of the tensor
  product, which Mathlib does not hold. The witnesses on the extreme magnetic indices
  already settle the separate mean-vector question.
* §3.8(i,iii). A direction-free source with nonzero action, and the joint
  amplitude of the daughters, require constructions from the parent and daughter
  Geometry and Collapse. C8 computes the free mode and the central obstruction.

Law register. C3 and C8 use the selected spin Form S0/M1 (UNTRACED).
GRN-42's C-LIFT is called the axiom's words in the registry and UNTRACED
on EX. C-DOMAIN is UNTRACED. EX-P11 and EX-P14 enter only their named
apparatus and channel formulas. EX-P08 constrains a reading. EX-P09 and
EX-P12 are IMPORT comparisons. E3's doublet fringe and normalization and
E4's interval square-law construction belong to their source modules. No
exchange theorem uses them to assign a sector.

G8: N = 11 new general statements (C1's last conjunct a call of E1), S = 0, W = 0, T = 0.
Number-test notes: C10's channel has one distance coordinate (SPECIFIC unless widened
to D coordinates); C6 (iii) is the pair case of det[⟨a_i, a_k⟩]/N!.
-/

end
end AttrExclusion

#print axioms AttrExclusion.antisymmetric_repeated_zero
#print axioms AttrExclusion.class_volumes_add
#print axioms AttrExclusion.slot_symmetric_commutes
#print axioms AttrExclusion.repeated_state_lift
#print axioms AttrExclusion.two_port_share
#print axioms AttrExclusion.kind_character
#print axioms AttrExclusion.block_exchange_sign
#print axioms AttrExclusion.invariant_pair_sign
#print axioms AttrExclusion.filled_family
#print axioms AttrExclusion.release_route_stops
#print axioms AttrExclusion.channel_filling
```