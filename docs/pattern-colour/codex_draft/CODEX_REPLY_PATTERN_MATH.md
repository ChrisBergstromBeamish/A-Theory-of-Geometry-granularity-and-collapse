**Lean checked all four requested cards. 20 theorem declarations, all proved, on the three standard axioms.** After the corrections of CHECK-DRAFT-PATTERN-MATH (D1, D2, D3, D5, D6, D7, D10), the file compiles with exit 0 and no `sorry` (its compile is under "Lean output"); the false declaration `placements_infinite_as_specified` of the first draft is removed (D2). The first draft, as Codex wrote it, is in [Drafts/PatternMath.lean](LEAN/patterns_codex2/Drafts/PatternMath.lean); the corrected file is the code block below.

The first draft's one open point was flavour c1’s claim of infinitely many placements **for every finite tag set**. The empty tag set has exactly one placement. The unrestricted statement is false at the empty tag set and is not kept; the exact criterion is proved. Agreement of every placement, the factorial count, and the matched-partition count all include zero tags.

G8: N = 8 general statements carrying the four cards (C1: 1; c1: 3; c2: 3; c3: 1); S = 0; 12 instance declarations, the cards' tests and the specifications' instance rows; T = 0.

## Theorem and premise audit

The names below are local to `ParticlePatterns` for routing, `Patterns.Finite.Flavour` for placements and rates, and `Patterns.Finite.Ranks` for inertia. “None” in the premises column means no physical import or unreviewed law is needed for that mathematical result.

| Theorem | Specification point | Status | Premises and provenance |
|---|---|---|---|
| `unrouted_no_reading_of_empty` | Colour 3.3, arbitrary space and population | Proved | `hEmpty` supplies empty routing for every row. Empty routing: a DEFINITION of the census Lean resting on the OBSERVED inventory (SPEC 3.1); the verdict DERIVED from it. |
| `unrouted_no_reading` | Colour C1, shared four-space card | Proved | `hSpace` is membership in the four specified spaces. Empty routing: a DEFINITION of the census Lean resting on the OBSERVED inventory (SPEC 3.1); the verdict DERIVED from it. |
| `colour_no_reading` | Colour C1 instance | Proved | **DERIVED** membership of `.colour`. Empty routing: a DEFINITION of the census Lean resting on the OBSERVED inventory (SPEC 3.1); the verdict DERIVED from it. |
| `flavour_no_reading` | Flavour 3.1, C1 instance | Proved | **DERIVED** membership of `.flavour`. Empty routing: a DEFINITION of the census Lean resting on the OBSERVED inventory (SPEC 3.1); the verdict DERIVED from it. |
| `gravity_no_reading` | Gravitational-coupling C1 instance | Proved | **DERIVED** membership of `.gravity`. Empty routing: a DEFINITION of the census Lean resting on the OBSERVED inventory (SPEC 3.1); the verdict DERIVED from it. |
| `receiver_no_reading` | Charge-coupling C1 instance | Proved | **DERIVED** membership of `.receiver`. Empty routing: a DEFINITION of the census Lean resting on the OBSERVED inventory (SPEC 3.1); the verdict DERIVED from it. |
| `placements_agree_without_index_reading` | Flavour 3.7, c1(i,ii) | Proved | Finite tags, `hBlind` permutation invariance, equal cardinalities for the factorial clause. **DERIVED** combinatorics. Application of `hBlind` to the listing uses OC-1/V.F.noindex, **IMPORT**. Positive mode labels use GEO-F-3 on P1–P3, **UNTRACED**. |
| `index_reading_distinguishes_placements` | Flavour c1, index-sensitive test | Proved | `hRead` supplies a decoder for one named tag’s index. **DERIVED** for direct evaluation at that tag. None. |
| `matched_placement_count` | Flavour 3.7, c1(iii) | Proved | `p` matches the finite sets. `hRead` says agreement is exactly equality of group labels on every tag. **DERIVED** for the group-label observation. None. |
| `six_tag_placements` | Flavour 2.7, six-index instance | Proved | The c1 `hBlind` and mode-label premises above, with `hS` specifying six indices. **DERIVED** count \(6!=720\). |
| `two_three_tag_groups` | Flavour 2.7, two matched groups | Proved | `hRead` supplies the partition reading and `hThree` the exact group sizes. **DERIVED** count \(3!3!=36\). In flavour 2.7 the two groups are the electric signs of the six names, as the census's charge column lists them (at its labels: **IMPORT** on the quark rows of edition 3, one row **OBSERVED**); which indices form each group is a hypothesis, and no observation on file reads it. |
| `rate_window_set` | Flavour 3.4, c2(iii) and the exact passing set | Proved | `hm`, `hLo`, `hWidth` specify a nonempty finite family, positive lower endpoints and nonnegative half-widths. Strictly positive half-widths give arbitrarily small passing spacings without an initial passing point. **DERIVED** interval arithmetic. Evaluated windows are **IMPORT** when substituted. `WindowPass` is the window test of H-FWD (P1, P2, MX-P06 **UNTRACED**; MX-P05 **IMPORT**). |
| `fitting_modes_of_window_pass` | Flavour 3.4, passing gaps realized by positive modes | Proved | `hPass` supplies a positive spacing and passing gaps. The lower modes are arbitrary positive indices. **DERIVED** by adding each gap to its lower mode. None beyond the stipulated mathematical test. |
| `rate_windows_fix_no_spacing` | Flavour 2.6 and 3.4, c2(i,ii) | Proved | `hFwd` supplies positive distinct modes and the common-spacing rate equation. `hWindow` supplies membership. The physical H-FWD interpretation carries P1/P2 and MX-P06 **UNTRACED**, MX-P05 **IMPORT**. The \(\pi v/L\) identity is conditional on `hScale`. All transformations are **DERIVED**. |
| `four_window_aliases` | Flavour c2, Pilot dilation and translation tests | Proved | `hFit` is the existing Pilot agreement predicate (`Pilot.Fits.FlavourAlias`) on the four **IMPORT** windows, with H-FWD provenance as above. That both transformed points agree with it is **DERIVED** from the general theorem. |
| `four_window_small_fits` | Flavour c2, four-window existence test | Proved | Instance of `rate_window_set` and `fitting_modes_of_window_pass`. `hε` is any positive spacing bound. The centres and errors are the exact **IMPORT** values `lamV` and `delV`, in rad ns⁻¹. Endpoint positivity and existence of passing Pilot mode pairs are **DERIVED**. |
| `nuisance_rank_any` | Inertia 2.10 and 3.8, c3 | Proved | Arbitrary rational \(m\times k\) matrix and the specified block \(2I_m\). **DERIVED** rank identity. Interpreting the block as one free amplitude per row uses the Form IP1/IP2/IP4, **UNTRACED**. |
| `nuisance_rank_four` | Inertia c3, four-column register | Proved | **DERIVED** substitution \(k=4\). Same physical interpretation as c3. |
| `nuisance_rank_three` | Inertia c3, three intrinsic constants under AN-2 | Proved | **DERIVED** substitution \(k=3\). AN-2 identifies the register. The rank proof uses only its matrix. |
| `nuisance_rank_39` | Inertia 3.8, existing 39-row test | Proved | **DERIVED** substitution \(m=39,\ k=4\), for every matrix of that size. Same physical interpretation as c3. |

## Notes for conversion to mathematics

**Colour C1.** If every row routes an empty list to a space, each row receives a NO-READING certificate. An alarm would require an element of that empty list. Each step of the inventory fold therefore adds one to the third count, giving \((0,0,|rs|)\) in each of the three Lean editions. The same proof serves colour, flavour, gravitational coupling and charge coupling for every population, including the empty list.

**Flavour c1.** Any two injections of a finite tag set into the positive indices differ by a permutation of those indices. An observation invariant under every such permutation therefore agrees on every placement. For nonempty tags the fibre is infinite, since any chosen tag can be moved to any positive index. For empty tags it has one member. On a fixed set of \(N\) indices, all \(N!\) bijections agree. When the reading distinguishes exactly the matched groups, restriction to each group gives independent bijections and the count is \(\prod_j |G_j|!\).

**Flavour c2.** Under H-FWD, multiplying both mode numbers by \(k\ge1\) multiplies their absolute gap by \(k\). Dividing the spacing by \(k\) then preserves every rate exactly. For \(k>1\), every positive gap grows and the spacing decreases. A common positive translation changes both mode numbers while preserving every gap. For a finite family of positive-error windows, every positive spacing below \(2\min_i\{\lambda_i,\delta_i\}\) passes. Even when some errors vanish, any existing passing point generates passing points below every positive spacing bound by dilation.

**Inertia c3.** The amplitude columns form the invertible rational matrix \(2I_m\). They already have rank \(m\), and selecting those columns from \([M\mid 2I_m]\) gives a lower bound of \(m\) on the full rank. The number of rows gives the matching upper bound. Thus the full rank is \(m\) and the marginal rank of the \(k\) constant columns is exactly zero for every \(m,k\), including zero.

## Complete file

```lean
import ParticlePatterns.Census.Coverage
import ParticlePatterns.CensusEd2.Coverage
import ParticlePatterns.CensusEd3.Coverage
import Patterns.Finite.Ranks
import Pilot.P.ManualFlavour

/-!
# Four pattern cards

Setup (specification wording): “∀ space σ with ∀ r, R_σ(r) = []” (colour 3.3),
“every placement T ↪ ℕ≥1 agrees with O wherever one does” (flavour 3.7),
“a common shift of a pair's modes keeps its gap” (flavour 2.6), and
“each row its own amplitude” (inertia 3.8). Physical provenance is given at each card.
All counts, rates, window endpoints and ranks below use exact arithmetic.
-/

namespace ParticlePatterns

/-- The row certificate and the inventories of the three Lean editions. -/
abbrev UnroutedVerdict (s : Space) : Prop :=
  (∀ r, Certifies r s .noReading ∧ ¬ Alarm r s) ∧
  ∀ rs, Census.inventoryCounts rs s = (0, 0, rs.length) ∧
    CensusEd2.inventoryCounts rs s = (0, 0, rs.length) ∧
    CensusEd3.inventoryCounts rs s = (0, 0, rs.length)

/-- Colour 3.3. DERIVED conditional on the named routing identity `hEmpty`.
For the census, `hEmpty` is a DEFINITION resting on the OBSERVED inventory.
Its four uses below are definitional consequences of `CensusRow.readings`. -/
theorem unrouted_no_reading_of_empty (s : Space)
    (hEmpty : ∀ r : CensusRow, r.readings s = []) : UnroutedVerdict s := by
  refine ⟨fun r => by simp [Certifies, Alarm, hEmpty], fun rs => ?_⟩
  have fold (xs : List CensusRow) (n : ℕ) :
      xs.foldl (fun (a, f, z) _ => (a, f, z + 1)) (0, 0, n) = (0, 0, n + xs.length) := by
    induction xs generalizing n with
    | nil => rfl
    | cons r tail ih => simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using ih (n + 1)
  have count : Census.inventoryCounts rs s = (0, 0, rs.length) := by
    simpa [Census.inventoryCounts, hEmpty] using fold rs 0
  exact ⟨count, count, count⟩

/-- Instance of `unrouted_no_reading_of_empty`. C1 serves pattern-colour, pattern-flavour,
pattern-gravitational-coupling and pattern-charge-coupling. The routing of each
member of `hSpace` to `[]` is a DEFINITION of the census Lean (the four empty
branches of `CensusRow.readings`), resting on the OBSERVED inventory of the listing's
columns (colour SPEC 3.1, 2.3; `pattern-overview` 3.1). The verdict is DERIVED from it
and holds whatever the row holds. -/
theorem unrouted_no_reading (s : Space) (hSpace : s ∈ [.colour, .flavour, .gravity, .receiver]) :
    UnroutedVerdict s := by
  apply unrouted_no_reading_of_empty
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hSpace
  rcases hSpace with rfl | rfl | rfl | rfl <;> exact fun _ => rfl

end ParticlePatterns

namespace Patterns.Finite.Flavour

abbrev Placement (T : Type*) := T ↪ ℕ+
abbrev SameReading {T V : Type*} (O : Placement T → V) (p : Placement T) :=
  {q : Placement T | O q = O p}
abbrev IndexBlind {T V : Type*} (O : Placement T → V) :=
  ∀ (s : Equiv.Perm ℕ+) (q : Placement T), O (q.trans s.toEmbedding) = O q

/-- Flavour c1(i,ii), 3.7. DERIVED conditional on `hBlind`, the permutation
invariance interpreting OC-1 / V.F.noindex (IMPORT listing schema). The positive
index labels are GEO-F-3 on P1–P3 (UNTRACED). `_hSize` is the equal-cardinality input.
The exact infinitude criterion includes the empty tag type. -/
theorem placements_agree_without_index_reading {T V : Type*} [Fintype T]
    (O : Placement T → V) (hBlind : IndexBlind O) (p : Placement T) :
    SameReading O p = Set.univ ∧ ((SameReading O p).Infinite ↔ Nonempty T) ∧
    ∀ (S : Finset ℕ+) (_hSize : S.card = Fintype.card T),
      (∀ e : T ≃ S, e.toEmbedding.trans (Function.Embedding.subtype _) ∈ SameReading O p) ∧
      Nat.card (T ≃ S) = (Fintype.card T).factorial := by
  classical
  have agree (q : Placement T) : O q = O p := by
    obtain ⟨s, hs⟩ := Equiv.Perm.exists_extending_pair p q p.injective q.injective
    have he : p.trans s.toEmbedding = q := Function.Embedding.ext (fun x => hs x)
    exact he ▸ hBlind s p
  have allTags : SameReading O p = Set.univ := Set.eq_univ_of_forall agree
  refine ⟨allTags, ?_, fun S hSize => ⟨fun e => agree _, ?_⟩⟩
  · rw [allTags, Set.infinite_univ_iff]
    constructor
    · contrapose!
      intro hEmpty
      let := hEmpty
      infer_instance
    · rintro ⟨a⟩
      apply Infinite.of_surjective (fun q : Placement T => q a)
      intro b
      exact ⟨p.trans (Equiv.swap (p a) b).toEmbedding, Equiv.swap_apply_left _ _⟩
  · rw [Nat.card_eq_fintype_card]
    exact Fintype.card_equiv (Fintype.equivOfCardEq (by simpa using hSize.symm))

-- Removed here: the first draft's `placements_infinite_as_specified`, "for every finite T
-- the set of agreeing placements is infinite". That statement is false: for T empty the only placement
-- is the empty one, so the set has exactly one member (CHECK-DRAFT-PATTERN-MATH K1a, K1b), and
-- kept with its `sorry` it let this file prove `False` (K1c). A false statement is not kept,
-- not even with a `sorry`. The corrected statement, "the set is every placement, and it is
-- infinite exactly when T has at least one tag", is proved above: it is the second conjunct
-- of `placements_agree_without_index_reading`, `(SameReading O p).Infinite ↔ Nonempty T`.

/-- Flavour c1's index-sensitive test. The mathematical input `hRead` says a
tag's index can be recovered from the observation (DERIVED for evaluation at the tag).
Every placement then has a distinguishable placement. -/
theorem index_reading_distinguishes_placements {T V : Type*} [Fintype T]
    (O : Placement T → V) (tag : T) (read : V → ℕ+)
    (hRead : ∀ q, read (O q) = q tag) (p : Placement T) :
    SameReading O p ≠ Set.univ ∧ ¬ IndexBlind O := by
  classical
  obtain ⟨b, hb⟩ := exists_ne (p tag)
  let q := p.trans (Equiv.swap (p tag) b).toEmbedding
  have hq : q tag = b := Equiv.swap_apply_left _ _
  have different (h : O q = O p) : False := hb (hq.symm.trans ((hRead q).symm.trans
    ((congrArg read h).trans (hRead p))))
  have proper (h : SameReading O p = Set.univ) : False :=
    different (Set.eq_univ_iff_forall.mp h q)
  exact ⟨proper, fun hi => proper (placements_agree_without_index_reading O hi p).1⟩

/-- Flavour c1(iii), 3.7. `p` matches the finite tag and index sets. `group` gives
the target partition. `hRead` states exactly what the optional partition reading
distinguishes (DERIVED for the group-label map by function extensionality, a named
hypothesis for any other encoding). DERIVED count in its fibre. -/
theorem matched_placement_count {T S J V : Type*} [Fintype T] [Fintype S] [Fintype J]
    (p : T ≃ S) (group : S → J) (O : (T ≃ S) → V)
    (hRead : ∀ e, O e = O p ↔ ∀ x, group (e x) = group (p x)) :
    Nat.card {e : T ≃ S // O e = O p} =
      ∏ j, (Nat.card {x : T // group (p x) = j}).factorial := by
  classical
  let f := fun x => group (p x)
  let restrict : {e : T ≃ S // ∀ x, group (e x) = f x} ≃
      (∀ j, {x // f x = j} ≃ {y // group y = j}) := {
    toFun := fun e j => e.val.subtypeEquiv (fun x => by rw [e.property x])
    invFun := fun h => ⟨Equiv.ofFiberEquiv h, Equiv.ofFiberEquiv_map h⟩
    left_inv := by intro e; apply Subtype.ext; ext x; rfl
    right_inv := by intro h; funext j; apply Equiv.ext; rintro ⟨x, rfl⟩; rfl }
  rw [Nat.card_congr ((Equiv.subtypeEquivRight hRead).trans restrict), Nat.card_pi]
  apply Finset.prod_congr rfl
  intro j _
  simp only [Nat.card_eq_fintype_card]
  exact Fintype.card_equiv (p.subtypeEquiv (fun _ => Iff.rfl))

abbrev WindowPass {m : ℕ} (W : Fin m → Set ℝ) (ω : ℝ) :=
  0 < ω ∧ ∀ i, ∃ d : ℕ, 0 < d ∧ (d : ℝ) * ω ∈ W i

/-- Flavour c2(iii), 3.4. The domain is a nonempty family (`hm`), with positive
lower endpoints (`hLo`) and nonnegative half-widths (`hWidth`). These are mathematical
inputs, DERIVED by exact comparison for the IMPORT evaluations in the instance.
DERIVED from `mul_mem_Icc_iff` and `small_spacing`. The pointwise strict
bounds express the finite minimum. Positive errors give a passing spacing
below every positive bound even before any passing modes have been supplied.
`WindowPass` is the window test of H-FWD (P1, P2, MX-P06 UNTRACED; MX-P05 IMPORT):
read physically, a passing spacing is one Ω_F whose whole-number multiples meet every
window on the whole's own clock. The statement itself is interval arithmetic. -/
theorem rate_window_set {m : ℕ} (hm : 0 < m) (c δ : Fin m → ℝ)
    (hLo : ∀ i, 0 < c i - δ i) (hWidth : ∀ i, 0 ≤ δ i) :
    let W := fun i => Set.Icc (c i - δ i) (c i + δ i)
    (∀ ω, WindowPass W ω ↔ 0 < ω ∧ ∀ i, ω ∈ ⋃ d : ℕ+,
      Set.Icc ((c i - δ i) / (d : ℝ)) ((c i + δ i) / (d : ℝ))) ∧
    (∀ ω, 0 < ω → (∀ i, ω < 2 * min (c i) (δ i)) → WindowPass W ω) ∧
    ((∀ i, 0 < δ i) → ∀ ε > 0, ∃ ω < ε, WindowPass W ω) := by
  dsimp only
  have small (ω : ℝ) (hω : 0 < ω) (h : ∀ i, ω < 2 * min (c i) (δ i)) :
      WindowPass (fun i => Set.Icc (c i - δ i) (c i + δ i)) ω := by
    obtain gaps := small_spacing m c δ ω hω
      (fun i => lt_of_lt_of_le (h i) (by gcongr; exact min_le_left ..))
      (fun i => lt_of_lt_of_le (h i) (by gcongr; exact min_le_right ..))
    refine ⟨hω, fun i => ?_⟩
    obtain ⟨d, hd, hFit⟩ := gaps i
    obtain ⟨hl, hu⟩ := abs_lt.mp hFit
    exact ⟨d, hd, by constructor <;> linarith⟩
  refine ⟨fun ω => and_congr_right fun _ => forall_congr' fun i => ?_, small, ?_⟩
  · simp only [Set.mem_iUnion]
    constructor
    · rintro ⟨d, hd, hw⟩
      exact ⟨⟨d, hd⟩, (mul_mem_Icc_iff d ω _ _ (by exact_mod_cast hd)).mp hw⟩
    · rintro ⟨d, hw⟩
      exact ⟨d, d.property, (mul_mem_Icc_iff (d : ℕ) ω _ _ (by exact_mod_cast d.property)).mpr hw⟩
  · intro hPos ε hε
    obtain ⟨j, _, hj⟩ := Finset.exists_min_image Finset.univ (fun i => min (c i) (δ i))
      ⟨⟨0, hm⟩, Finset.mem_univ _⟩
    let b := min ε (min (c j) (δ j))
    have hb : 0 < b := lt_min hε (lt_min (by linarith [hLo j, hWidth j]) (hPos j))
    refine ⟨b / 2, by linarith [min_le_left ε (min (c j) (δ j))], small _ (by positivity) ?_⟩
    intro i
    have hbi : b ≤ min (c i) (δ i) := (min_le_right ..).trans (hj i (Finset.mem_univ _))
    linarith

/-- The absolute mode gap used by Pilot.P.ManualFlavour.gap. -/
abbrev modeGap (a b : ℕ) := ((a : ℤ) - (b : ℤ)).natAbs

/-- The algebraic part of H-FWD on rates expressed on the whole's own clock. -/
abbrev ForwardFit {m : ℕ} (rate : Fin m → ℝ) (ω : ℝ) (a b : Fin m → ℕ) :=
  0 < ω ∧ ∀ i, 0 < a i ∧ 0 < b i ∧ 0 < modeGap (a i) (b i) ∧
    (modeGap (a i) (b i) : ℝ) * ω = rate i

/-- Flavour c2, 3.4. DERIVED from the named gap witnesses `hPass` in the
H-FWD window test. Every set of passing gaps lifts to positive mode pairs
at every choice of lower modes. No physical premise selects those modes. -/
theorem fitting_modes_of_window_pass {m : ℕ} {W : Fin m → Set ℝ} {ω : ℝ}
    (hPass : WindowPass W ω) (lower : Fin m → ℕ+) :
    ∃ upper rate, ForwardFit rate ω upper (fun i => lower i) ∧ ∀ i, rate i ∈ W i := by
  choose d hd hw using hPass.2
  let upper := fun i => d i + (lower i : ℕ)
  have gap (i) : modeGap (upper i) (lower i) = d i := by simp [modeGap, upper]
  refine ⟨upper, fun i => (d i : ℝ) * ω, ⟨hPass.1, fun i => ?_⟩, hw⟩
  exact ⟨Nat.add_pos_left (hd i) _, (lower i).property, (gap i).symm ▸ hd i, by rw [gap]⟩

/-- Flavour c2(i,ii), 3.4. `hFwd` is H-FWD on the supplied own-clock rates
(P1/P2 and MX-P06 UNTRACED, MX-P05 IMPORT for the clock interpretation).
`hWindow` is membership in the input windows (evaluations IMPORT). The equation
`hScale` is the H-FWD scale πv/L (P1/P2 UNTRACED). All transformations below
are DERIVED. The original rate vector witnesses window membership after each change. -/
theorem rate_windows_fix_no_spacing {m : ℕ} {W : Fin m → Set ℝ} {rate : Fin m → ℝ}
    {ω : ℝ} {a b : Fin m → ℕ} (hFwd : ForwardFit rate ω a b)
    (hWindow : ∀ i, rate i ∈ W i) :
    (∀ k : ℕ, 1 ≤ k →
      ForwardFit rate (ω / k) (fun i => k * a i) (fun i => k * b i) ∧
      (∀ i, modeGap (k * a i) (k * b i) = k * modeGap (a i) (b i)) ∧
      (1 < k → ω / k < ω ∧ ∀ i, modeGap (a i) (b i) < modeGap (k * a i) (k * b i)) ∧
      (∀ v L : ℝ, ∀ _hScale : ω = Real.pi * v / L, ω / k = Real.pi * (v / k) / L)) ∧
    (∀ t : ℕ, ForwardFit rate ω (fun i => a i + t) (fun i => b i + t) ∧
      (∀ i, modeGap (a i + t) (b i + t) = modeGap (a i) (b i)) ∧
      (0 < t → ∀ i, a i < a i + t ∧ b i < b i + t)) ∧
    (∀ ε > 0, ∃ ω' < ε, WindowPass W ω') := by
  have dilate (k : ℕ) (i : Fin m) :
      modeGap (k * a i) (k * b i) = k * modeGap (a i) (b i) := by
    simp [modeGap, ← mul_sub, Int.natAbs_mul]
  have scaled (k : ℕ) (hk : 1 ≤ k) :
      ForwardFit rate (ω / k) (fun i => k * a i) (fun i => k * b i) := by
    refine ⟨div_pos hFwd.1 (by exact_mod_cast hk), fun i => ?_⟩
    obtain ⟨ha, hb, hd, hr⟩ := hFwd.2 i
    refine ⟨Nat.mul_pos hk ha, Nat.mul_pos hk hb, ?_, ?_⟩
    · rw [dilate k i]; exact Nat.mul_pos hk hd
    · rw [dilate k i, dilation_preserves_rates ω _ k hk, hr]
  refine ⟨fun k hk => ⟨scaled k hk, dilate k, ?_, fun v L hScale => by rw [hScale]; ring⟩, ?_, ?_⟩
  · intro hLarge
    have hkR : (1 : ℝ) < k := by exact_mod_cast hLarge
    refine ⟨div_lt_self hFwd.1 hkR, fun i => ?_⟩
    rw [dilate]
    simpa only [one_mul] using Nat.mul_lt_mul_of_pos_right hLarge (hFwd.2 i).2.2.1
  · intro t
    have shift (i) : modeGap (a i + t) (b i + t) = modeGap (a i) (b i) := by
      simp only [modeGap, Nat.cast_add, translation_preserves_gap]
    refine ⟨⟨hFwd.1, fun i => ?_⟩, shift, fun ht i => ⟨by omega, by omega⟩⟩
    obtain ⟨ha, hb, hd, hr⟩ := hFwd.2 i
    exact ⟨by dsimp; omega, by dsimp; omega, (shift i).symm ▸ hd, by simpa only [shift] using hr⟩
  · intro ε hε
    obtain ⟨k, hk⟩ := exists_nat_gt (ω / ε)
    have hkR : 0 < (k : ℝ) := (div_pos hFwd.1 hε).trans hk
    have hkN : 0 < k := by exact_mod_cast hkR
    have hf := scaled k hkN
    refine ⟨ω / k, (div_lt_iff₀ hkR).mpr (by simpa [mul_comm] using (div_lt_iff₀ hε).mp hk),
      hf.1, fun i => ?_⟩
    exact ⟨_, (hf.2 i).2.2.1, (hf.2 i).2.2.2 ▸ hWindow i⟩

end Patterns.Finite.Flavour

namespace Patterns.Finite.Ranks

/-- Inertia c3, 3.8. DERIVED for arbitrary rational `M`. The block `2 • 1` is the
specified input, one independent amplitude per row (Form IP1/IP2/IP4, UNTRACED
in the physical application). Its invertibility is `two_smul_one_isUnit`. -/
theorem nuisance_rank_any {m k : ℕ} (M : Matrix (Fin m) (Fin k) ℚ) :
    let B := 2 • (1 : Matrix (Fin m) (Fin m) ℚ)
    (Matrix.fromCols M B).rank = m ∧ (Matrix.fromCols M B).rank - B.rank = 0 := by
  dsimp only
  let B := 2 • (1 : Matrix (Fin m) (Fin m) ℚ)
  have hB : B.rank = m := by
    rw [Matrix.rank_of_isUnit _ (two_smul_one_isUnit m), Fintype.card_fin]
  have hMinor : B.rank ≤ (Matrix.fromCols M B).rank :=
    Matrix.rank_submatrix_le (Matrix.fromCols M B) id Sum.inr
  have hFull : (Matrix.fromCols M B).rank = m :=
    le_antisymm (by simpa using (Matrix.fromCols M B).rank_le_card_height) (hB.ge.trans hMinor)
  exact ⟨hFull, by change (Matrix.fromCols M B).rank - B.rank = 0; rw [hFull, hB, Nat.sub_self]⟩

end Patterns.Finite.Ranks

/-! ## Instances by substitution -/

namespace ParticlePatterns

/-- Instance of `unrouted_no_reading`. Colour 3.3. The routing a DEFINITION on the
OBSERVED inventory; the verdict DERIVED. -/
theorem colour_no_reading : UnroutedVerdict .colour := unrouted_no_reading _ (by simp)

/-- Instance of `unrouted_no_reading`. Flavour 3.1. The routing a DEFINITION on the
OBSERVED inventory; the verdict DERIVED. -/
theorem flavour_no_reading : UnroutedVerdict .flavour := unrouted_no_reading _ (by simp)

/-- Instance of `unrouted_no_reading`. The routing a DEFINITION on the OBSERVED
inventory; the verdict DERIVED. -/
theorem gravity_no_reading : UnroutedVerdict .gravity := unrouted_no_reading _ (by simp)

/-- Instance of `unrouted_no_reading`. The routing a DEFINITION on the OBSERVED
inventory; the verdict DERIVED. -/
theorem receiver_no_reading : UnroutedVerdict .receiver := unrouted_no_reading _ (by simp)

end ParticlePatterns

namespace Patterns.Finite.Flavour

/-- Instance of `placements_agree_without_index_reading`. Six tags on any six indices,
with the same IMPORT schema hypothesis `hBlind`, UNTRACED labels and exact size `hS`. -/
theorem six_tag_placements {V : Type*} (O : Placement (Fin 6) → V) (hBlind : IndexBlind O)
    (p : Placement (Fin 6)) (S : Finset ℕ+) (hS : S.card = 6) :
    (∀ e : Fin 6 ≃ S, e.toEmbedding.trans (Function.Embedding.subtype _) ∈ SameReading O p) ∧
    Nat.card (Fin 6 ≃ S) = 720 := by
  simpa only [Fintype.card_fin, show Nat.factorial 6 = 720 from rfl] using
    (placements_agree_without_index_reading O hBlind p).2.2 S (by simpa using hS)

/-- Instance of `matched_placement_count`. Two matched groups of three, DERIVED
for the partition reading `hRead` and the group sizes `hThree`. In flavour 2.7 the two
groups are the electric signs of the six names, as the census's charge column lists them
(at its labels: IMPORT on the quark rows of edition 3, one row OBSERVED); which indices
form each group is a hypothesis, and no observation on file reads it. -/
theorem two_three_tag_groups {T S V : Type*} [Fintype T] [Fintype S] (p : T ≃ S)
    (group : S → Fin 2) (O : (T ≃ S) → V)
    (hRead : ∀ e, O e = O p ↔ ∀ x, group (e x) = group (p x))
    (hThree : ∀ j, Nat.card {x : T // group (p x) = j} = 3) :
    Nat.card {e : T ≃ S // O e = O p} = 36 := by
  rw [matched_placement_count p group O hRead]
  simp_rw [hThree]
  decide

open Pilot.P.ManualFlavour

/-- Instance of `rate_windows_fix_no_spacing`. The two Pilot transformations at the
four generated windows. `hFit` supplies H-FWD and the IMPORT window memberships,
with P1/P2/MX-P06 UNTRACED and the own-clock interpretation MX-P05 IMPORT. -/
theorem four_window_aliases (p : AliasPoint) (hFit : Pilot.Fits.FlavourAlias p) :
    Pilot.Fits.FlavourAlias (dilate2 p) ∧ Pilot.Fits.FlavourAlias (translate1 p) := by
  have hFwd : ForwardFit (rate p) p.Ω p.m p.n :=
    ⟨hFit.1, fun i => ⟨(hFit.2 i).1, (hFit.2 i).2.1, gap_pos p hFit i, rfl⟩⟩
  have h := rate_windows_fix_no_spacing hFwd (W := window) (fun i => (hFit.2 i).2.2)
  have toPilot (q : AliasPoint) (hq : ForwardFit (rate p) q.Ω q.m q.n) :
      Pilot.Fits.FlavourAlias q := by
    refine ⟨hq.1, fun i => ⟨(hq.2 i).1, (hq.2 i).2.1, ?_⟩⟩
    have hr : rate q i = rate p i := (hq.2 i).2.2.2
    exact hr.symm ▸ (hFit.2 i).2.2
  exact ⟨toPilot _ (h.1 2 (by decide)).1, toPilot _ (h.2.1 1).1⟩

/-- Instance of `rate_window_set` and `fitting_modes_of_window_pass`. The four exact
IMPORT evaluations `lamV` and `delV` (rad ns⁻¹) admit Pilot mode pairs below every
positive spacing bound.
DERIVED arithmetic with the same H-FWD interpretation as `four_window_aliases`. -/
theorem four_window_small_fits (ε : ℝ) (hε : 0 < ε) :
    ∃ p : AliasPoint, p.Ω < ε ∧ Pilot.Fits.FlavourAlias p := by
  have hLo (i : Fin 4) : 0 < (lamV i : ℝ) - (delV i : ℝ) := by
    fin_cases i <;> norm_num [lamV, delV, Matrix.cons_val]
  have hδ (i : Fin 4) : 0 < (delV i : ℝ) := by
    fin_cases i <;> norm_num [delV, Matrix.cons_val]
  obtain ⟨ω, hlt, hPass⟩ := (rate_window_set (by decide : 0 < 4) _ _ hLo
    (fun i => (hδ i).le)).2.2 hδ ε hε
  have hw : WindowPass window ω := by simpa [WindowPass, window, win] using hPass
  obtain ⟨a, r, hf, hr⟩ := fitting_modes_of_window_pass hw (fun _ => 1)
  refine ⟨⟨ω, a, fun _ => 1⟩, hlt, hf.1, fun i => ⟨(hf.2 i).1, (hf.2 i).2.1, ?_⟩⟩
  change (modeGap (a i) 1 : ℝ) * ω ∈ window i
  exact (hf.2 i).2.2.2.symm ▸ hr i

end Patterns.Finite.Flavour

namespace Patterns.Finite.Ranks

/-- Instance of `nuisance_rank_any`. Four-column register, DERIVED for every `M`. -/
theorem nuisance_rank_four {m : ℕ} (M : Matrix (Fin m) (Fin 4) ℚ) :
    let B := 2 • (1 : Matrix (Fin m) (Fin m) ℚ)
    (Matrix.fromCols M B).rank = m ∧ (Matrix.fromCols M B).rank - B.rank = 0 :=
  nuisance_rank_any M

/-- Instance of `nuisance_rank_any`. Three intrinsic constants under AN-2,
DERIVED for every `M`. The choice of columns is the register's. -/
theorem nuisance_rank_three {m : ℕ} (M : Matrix (Fin m) (Fin 3) ℚ) :
    let B := 2 • (1 : Matrix (Fin m) (Fin m) ℚ)
    (Matrix.fromCols M B).rank = m ∧ (Matrix.fromCols M B).rank - B.rank = 0 :=
  nuisance_rank_any M

/-- Instance of `nuisance_rank_any`. The 39-row register test, DERIVED for every `M`. -/
theorem nuisance_rank_39 (M : Matrix (Fin 39) (Fin 4) ℚ) :
    (Matrix.fromCols M (2 • (1 : Matrix (Fin 39) (Fin 39) ℚ))).rank = 39 :=
  (nuisance_rank_any M).1

end Patterns.Finite.Ranks

/-! ## Appendix D

Flavour c1 (i) is carried by `placements_agree_without_index_reading` in its exact
form: the set of agreeing placements is every placement, and it is infinite exactly
when T is nonempty (for T empty it is the one empty placement). The card's "infinite
for every finite tag set" is false at T empty and is corrected in the specification.
No gap remains. -/

#print axioms ParticlePatterns.unrouted_no_reading_of_empty
#print axioms ParticlePatterns.unrouted_no_reading
#print axioms Patterns.Finite.Flavour.placements_agree_without_index_reading
#print axioms Patterns.Finite.Flavour.index_reading_distinguishes_placements
#print axioms Patterns.Finite.Flavour.matched_placement_count
#print axioms Patterns.Finite.Flavour.rate_window_set
#print axioms Patterns.Finite.Flavour.fitting_modes_of_window_pass
#print axioms Patterns.Finite.Flavour.rate_windows_fix_no_spacing
#print axioms Patterns.Finite.Ranks.nuisance_rank_any
#print axioms ParticlePatterns.colour_no_reading
#print axioms ParticlePatterns.flavour_no_reading
#print axioms ParticlePatterns.gravity_no_reading
#print axioms ParticlePatterns.receiver_no_reading
#print axioms Patterns.Finite.Flavour.six_tag_placements
#print axioms Patterns.Finite.Flavour.two_three_tag_groups
#print axioms Patterns.Finite.Flavour.four_window_aliases
#print axioms Patterns.Finite.Flavour.four_window_small_fits
#print axioms Patterns.Finite.Ranks.nuisance_rank_four
#print axioms Patterns.Finite.Ranks.nuisance_rank_three
#print axioms Patterns.Finite.Ranks.nuisance_rank_39
```

## Lean output

**The corrected file** (FIX-DRAFTS-2, Sat 5 Dec 2026, 22:29:26 to 22:29:32 PST, by `date`): a byte-identical copy compiled with `lake env lean fix_drafts_2/PatternMath.lean`, run from `LEAN\patterns_codex2\`. Exit 0, no warning, no `sorry`. 20 axiom lines, each on `propext`, `Classical.choice`, `Quot.sound` only:

```text
'ParticlePatterns.unrouted_no_reading_of_empty' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.unrouted_no_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.placements_agree_without_index_reading' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Patterns.Finite.Flavour.index_reading_distinguishes_placements' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Patterns.Finite.Flavour.matched_placement_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.rate_window_set' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.fitting_modes_of_window_pass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.rate_windows_fix_no_spacing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Ranks.nuisance_rank_any' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.colour_no_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.flavour_no_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.gravity_no_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.receiver_no_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.six_tag_placements' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.two_three_tag_groups' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.four_window_aliases' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.four_window_small_fits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Ranks.nuisance_rank_four' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Ranks.nuisance_rank_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Ranks.nuisance_rank_39' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Codex's run on the first draft, before the corrections** (21 theorems; `placements_infinite_as_specified` has since been removed, CHECK-DRAFT-PATTERN-MATH D2):

```text
Drafts/PatternMath.lean:91:8: warning: declaration uses `sorry`
'ParticlePatterns.unrouted_no_reading_of_empty' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.unrouted_no_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.placements_agree_without_index_reading' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Patterns.Finite.Flavour.placements_infinite_as_specified' depends on axioms: [propext,
 sorryAx,
 Classical.choice,
 Quot.sound]
'Patterns.Finite.Flavour.index_reading_distinguishes_placements' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Patterns.Finite.Flavour.matched_placement_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.rate_window_set' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.fitting_modes_of_window_pass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.rate_windows_fix_no_spacing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Ranks.nuisance_rank_any' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.colour_no_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.flavour_no_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.gravity_no_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.receiver_no_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.six_tag_placements' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.two_three_tag_groups' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.four_window_aliases' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Flavour.four_window_small_fits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Ranks.nuisance_rank_four' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Ranks.nuisance_rank_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Ranks.nuisance_rank_39' depends on axioms: [propext, Classical.choice, Quot.sound]
```
