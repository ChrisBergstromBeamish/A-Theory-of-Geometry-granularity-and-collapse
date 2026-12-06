Lean checked all 28 theorem declarations. **25 are proved without `sorryAx`. Three physical claims remain GAPs**: deriving the trip multiplier from Geometry, identifying the measured outputs of the seven combined-reading rows, and establishing the five physical overlap factorizations. The final check exited `0`. The only file changed was [Drafts/AttrStandingWaves.lean](LEAN/patterns_codex2/Drafts/AttrStandingWaves.lean).

C6 has a proved intermediate result. A continuous, unit-modulus multiplier satisfying \(m(A+B)=m(A)m(B)\) has the form \(e^{ikA}\) for a **unique** real \(k\). The remaining physical steps are to construct the multiplier, establish these hypotheses for it, and identify \(k=1/\hbar\).

C5 has one **STOP**. The factorization criterion holds for all types on the *realized* readings. On the entire declared reading type, Lean also proves the exact condition for extending the factor. If the preparation and output types are both empty while the reading type is inhabited, the unrestricted total factor has no possible value. Any actual measured preparation supplies the output needed for the specification’s total-map version.

The canonical charge-space checkout contains C4, but its module is absent from the supplied working copy. I used Mathlib’s general discrete-image theorem locally. I checked the half-unit counterexample and the seven-space specialization through stdin. The half-unit example stays outside the draft. The G‑1 entry appears only as a ledger identifier for the approved totals. Its derivation remains with Claude. Items a5 and a6 remain the controller’s edition updates.

### Theorem and premise ledger

All names below are in `AttrStandingWaves`. **SWA** denotes the confirmed standing-wave AXIOM, comprising ROUTE-TURN, TRIP-PHASE and EXIST-READING. **Route anchor** denotes ANCHOR-EXT, OBSERVED and provisional. The last column names the physical premises and imports. “None” means the theorem uses only the mathematical hypotheses listed there.

| Theorem | Specification point | Status | Premises and provenance |
|---|---|---|---|
| `standing_wave_test` | 3.1, E1/E2, a2. Survival, whole turn, integer reading and unbounded sums | Proved | SWA, route anchor, \(s\ne0\). |
| `signed_and_lossy` | 3.1. Signed return and loss at any phase | Proved | SWA, route anchor, TRIP-SIGN **UNTRACED** for nonidentity return. Unit norm or strict loss as stated. |
| `shared_action_unit` | 3.1. The same \(\hbar\) on every space | Proved | Common unit **AXIOM**, with msg_1090 **HINT**. AN‑1 **OBSERVED** anchor. SI defining value **IMPORT**, uncertainty zero. SWA and route anchor. |
| `tripPhase_not_implied_general` | 3.2, C2. Exact return alone allows every off-lattice reading | Proved | Exact return, \(A=2\pi J\), \(s\ne0\), off-lattice \(J\), route anchor and EXIST-READING. TRIP-PHASE is the premise tested. |
| `turn_action_general` | 3.3, C1. Orbit derivative and both action integrals | Proved | None. Isometric exponential, bounded linear generator and any finite mode family. Every linear generator in the specified finite dimensions is bounded. Physical turn selection is TURN-a **UNTRACED**. |
| `wave_on_isometric_turn` | 3.3 with 3.1. The action integral gives the whole-unit test | Proved | C1 hypotheses, SWA, route anchor, \(s\ne0\). TURN-a **UNTRACED** for a physical application. |
| `orbit_generator` | 3.3. Generator of a sine/cosine orbit | Proved | None. Differentiation of the displayed orbit. |
| `attribute_by_characteristics` | 3.4. One proof for each defining characteristic | Proved | DEF naming **DECISION**. The equivalence is **DERIVED** from that decision. Physical characteristic proofs remain inputs. |
| `turning_const_of_whole` | 3.6, C4. One integer throughout a preconnected set | Proved | Preconnectedness. Continuity from the Form **UNTRACED**. Whole values at every reading from SWA on TRIP-DOMAIN **UNTRACED**. |
| `change_requires_collapse` | 3.6. A difference of whole endpoints is a whole step and requires a collapse | Proved | Whole endpoints. Continuity and completeness throughout each collapse-free interval, with C4’s labels. |
| `domain_tests_general` | 3.7, C3. All four domain tests on any finite type | Proved | \(s>0\). PRODUCT-RETURN **UNTRACED** when identifying the physical joint return. |
| `opposite_phase` | 3.7. Exact compensation by the remaining phases | Proved | Nonzero selected factor. PRODUCT-RETURN **UNTRACED** as physics. |
| `existing_readings_carry_iff` | 3.8, C5. Realized and total factorization criteria | Proved | None. Arbitrary preparation and reading maps. The total-map extension condition is explicit. |
| `separating_pair_iff` | 3.8. Exact witness that the existing record cannot carry a measured distinction | Proved | None for the equivalence. Applying it physically requires two actual preparations and their complete existing records. |
| `attribute_by_overlap` | 3.8, C7. Factorization through the specified overlap integral | Proved | Specified carriers, domain, pairing, measure and integrability. Physical choice of comparison data **UNTRACED**. |
| `phase_character` | C6, step 4. Existence and uniqueness of the phase slope | Proved | None for the mathematics. Unit modulus, continuity and composition are named hypotheses. Their physical application is **UNTRACED**. |
| `phase_from_geometry` | 3.1, C6. The designated physical trip has the SWA multiplier | **GAP** | Geometry’s multiplier and its action dependence **UNTRACED**. AN‑1 **OBSERVED** supplies the action anchor. Calibration of the derived slope remains open. |
| `edition_inventory` | 3.5, 3.8. Approved table, 23-row sort and 31 printed verdicts | Proved | **EXPLANATION** source metadata from DEF Part 9, `ATTRIBUTES_BY_SPACE` and the index. The arithmetic and coverage checks are **DERIVED**. |
| `combined_rows` | a4. Physical factor for each of the seven combined-reading rows | **GAP** | Actual preparation and measurement bindings **UNTRACED**. C5 reduces each outstanding proof to equality on fibres. |
| `overlap_rows` | C7. Physical overlap factors for rows 6, 7, 8, 13 and 17 | **GAP** | Part II comparison data **UNTRACED**. Integrability and equality of measured results on each overlap fibre remain open. |
| `electric_action` | E4. Electric action is \(2\pi J_Q\) | Proved instance | C1 with the source’s `Dq`, rotation and dot product. TURN-Q **UNTRACED**, selected on D‑SPACE by SEL‑01. |
| `spin_generator` | 3.3. Generator of the GEO-S-5 lift | Proved instance | GEO-S-5’s displayed lift, M1 **UNTRACED**. Its derivative gives \(-i(\mathbf n\cdot\boldsymbol\sigma)/2\). |
| `electric_wave` | E4. Electric survival and whole units | Proved instance | Electric action, SWA, route anchor, TURN-Q and TRIP-DOMAIN **UNTRACED**. |
| `electric_return_only` | E3. Return-only routes for all off-lattice electric data | Proved instance | C2, electric return and action. TURN-Q **UNTRACED** for its physical identification. |
| `charge_between_events` | Q1d. One charge value between events | Proved instance | C4 premises and DEF Q‑1’s charge reading \(q=\kappa J\). |
| `seven_returns` | E5. All clauses of the source’s `sevenReturns` | Proved instance | C3 at the exact unit \(1\), with PRODUCT-RETURN **UNTRACED** as physics. |
| `named_attribute` | 3.4–3.5. The characteristic criterion for each named entry | Proved instance | The entry’s DEF **DECISION** and its characteristic predicates. The theorem gives the criterion for each entry. |
| `combined_components` | a4. Explicit component functions for rows 10, 14, 15, 16 and 27 | Proved instance | C5 and the stated formulas. Orbital, tag and specimen identifications **UNTRACED**. The neutral-response coefficients are inputs. |

The two Millikan reductions use L5 and L6, **IMPORT**, for their historical tests. Neither reduction enters the proof of the shared-unit theorem. The three additional `sorry` warnings belong to the missing **data definitions** `geometryTrip`, `combinedStudy` and `comparisonFor`. None of the 25 closed theorems depends on them.

### Notes for conversion to mathematics

**3.1.** Each trip multiplies the preceding contribution by the same phase. At phase one the contributions add in step. At any other unit phase their partial sums stay bounded and their averages tend to zero. With action \(2\pi J\), phase one is equivalent to \(J=ns\) for an integer \(n\). A return factor \(\sigma\) enters the product \(\sigma e^{iA/s}\). Strict loss makes the average vanish at every phase. AN‑1 fixes the common action unit exactly as \(h/(2\pi)\).

**3.2.** Take any turn returning its full datum and any reading outside \(s\mathbb Z\). Give each route only what the turn returns. All contributions then equal one and the wave survives. The whole-turn test fails at that same reading. This identifies exactly where the action phase enters the derivation, for the entire off-lattice class.

**3.3.** Differentiation gives \(d(R_tX)/dt=D R_tX\). The generator commutes with its exponential, and the isometry preserves the inner product, so each integrand equals \(\langle P,DX\rangle\) at every \(t\). Integration to \(T\) gives \(TJ\). At \(T=2\pi\) the result is \(2\pi J\). The electric specialization identifies the source rotation with this exponential. Differentiation of the stated spin lift gives its generator at the identity.

**3.4.** A naming decision specifies which characteristics a reading must exhibit. Each characteristic is a predicate on the reading across preparations, allowing comparisons, reversals and changes. A proof for every predicate establishes that the reading meets the definition. The measured behaviour has a separate map and output type.

**3.5.** The dated ledger has seven spaces, eight entries and 29 characteristics. Their 45 status rows comprise 18 PROVED, seven DERIVED, 17 NOT YET SHOWN and three DECISIONS. Lean checks those counts, distinct characteristic-row IDs and the 12 observations to bring in. Q1d now has a Lean proof in this draft while retaining its historical status in the ledger.

**3.6.** A continuous image of a preconnected interval lying in the discrete set \(s\mathbb Z\) has one value throughout. If two whole endpoints read \(ms\) and \(ns\), their difference is exactly \((n-m)s\). Under completeness and continuity throughout every collapse-free interval, distinct endpoint readings imply that the interval contains a collapse.

**3.7.** Multiplication of the returns on any finite family adds their phase arguments. Passing separately requires every reading to belong to \(s\mathbb Z\). Passing jointly requires the sum to belong to \(s\mathbb Z\). Joint-only survival therefore has an exact signature, an integral total with at least one off-lattice component. Detecting a fractional charge in a complete whole together with its compensating internal phase would distinguish the two domains.

**3.8.** An existing record carries a measured reading precisely when preparations with equal records give equal measured outputs. On realized records the proof constructs the factor directly. Two complete and equal records with different measured outputs witness failure. Substituting the GEO-X-10 integral gives the same test for overlap. The index records no row establishing a need for a new space. The complete physical maps for the seven combined-reading rows and five overlap rows remain the specific proof obligations.

### Complete file

```lean
import CollapseFromObservation.DomainReadings
import CollapseFromObservation.TripsTargets
import ParticlePatterns.Confinement
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Topology.Instances.ZMultiples
import Mathlib.Topology.Homotopy.Lifting
import Mathlib.Analysis.Convex.Contractible
import Mathlib.Analysis.Normed.Module.Convex
import Mathlib.Topology.Algebra.Module.LocallyConvex
import Mathlib.Topology.Instances.RealVectorSpace
import Mathlib.Analysis.SpecialFunctions.Complex.Circle

/-!
# Attributes as standing waves

Setup (SWA v0.5, wording confirmed by “yes”, HINT, msg_1047).
“Only standing waves exist. A wave that makes trips round a closed turn of its Geometry
exists only if its trips add in step. Otherwise it interferes with itself and cancels.”

Requires SWA, its route anchor, AN-1 and the selected turns where used. E1–E5 are
library calls. C1–C5 and the row tests below export general mathematics. The DEF
snapshot is dated 2 December 2026. Each physical application keeps its own premises.
ANCHOR-EXT is OBSERVED, provisional (opened-route interference). ROUTE-TURN,
TRIP-PHASE and EXIST-READING are AXIOM, SWA msg_1047. The copy of TripsWholeTurn
uses the earlier labels in its comments. G8: sixteen closed general theorems, eight substitution theorems, one edition check,
three open theorem statements. Independent specific proofs, worked examples and toys: zero.
-/

namespace AttrStandingWaves
open CollapseFromObservation CollapseFromObservation.Trips CollapseFromObservation.Domain
open Real Set MeasureTheory
open scoped BigOperators InnerProductSpace

-- Existing cards re-exported directly from their proofs (E1–E5).
export CollapseFromObservation (wholeTurn_iff wholeTurn_iff_nat wholeTurn_pos_ge transition_circuit sphere_period)
export CollapseFromObservation.Trips (wave_exists_iff_wholeTurn wave_exists_iff_int unbounded_iff_wholeTurn
  wave_exists_iff_return electric_turn_returns without_tripPhase_every_circulation electric_turn_action electric_whole_turn)
export CollapseFromObservation.Trips.TripRoutes (waveExists_iff partialSum_bounded_iff abel_of_eachTrip no_wave_of_lossy)
export CollapseFromObservation.Domain (DSpace DJoint ProductReturn dSpace_iff_lattices dJoint_iff_lattice
  dSpace_imp_dJoint phase_joint_only_iff product_turnFactors)

abbrev InLattice (s J : ℝ) := ∃ n : ℤ, J = n * s

/-- 3.1, E1/E2. DERIVED on routes (ROUTE-TURN, ANCHOR-EXT), hPhase (TRIP-PHASE)
and hRead (EXIST-READING), at the labels above. hs is the mathematical unit domain.
E1 also gives TripRoutes.partialSum_bounded_iff and TripRoutes.abel_of_eachTrip.
E2 supplies wholeTurn_iff_nat, wholeTurn_pos_ge, transition_circuit and sphere_period. -/
theorem standing_wave_test {s J : ℝ} (hs : s ≠ 0) (routes : TripRoutes) {existsWave : Prop}
    (hRead : existsWave ↔ routes.WaveExists) (hPhase : TripPhase s (2 * π * J) routes) :
    (existsWave ↔ WholeTurn s J) ∧ (WholeTurn s J ↔ InLattice s J) ∧
    (existsWave ↔ InLattice s J) ∧
    ((¬ ∃ c : ℝ, ∀ n, ‖routes.partialSum n‖ ≤ c) ↔ WholeTurn s J) :=
  ⟨hRead.trans (wave_exists_iff_wholeTurn hPhase), wholeTurn_iff hs,
   hRead.trans (wave_exists_iff_int hs hPhase), unbounded_iff_wholeTurn hPhase⟩

/-- 3.1, E1. DERIVED on ROUTE-TURN, ANCHOR-EXT and EXIST-READING as above.
hPhase includes TRIP-SIGN (UNTRACED for nonidentity return). hUnit and hLoss
specify the sizes of the two candidate multipliers. The loss test holds at any phase. -/
theorem signed_and_lossy (routes : TripRoutes) (s A : ℝ) {σ : ℂ} (hUnit : ‖σ‖ = 1) :
    (∀ _hPhase : TripPhaseReturn s A σ routes, routes.WaveExists ↔
      σ * Complex.exp (((A / s : ℝ) : ℂ) * Complex.I) = 1) ∧
    (∀ u : ℂ, ‖u‖ < 1 → routes.EachTrip u → ¬ routes.WaveExists) :=
  ⟨fun hPhase => wave_exists_iff_return hUnit hPhase, fun _ hLoss hStep =>
    TripRoutes.no_wave_of_lossy hLoss hStep⟩

/-- AN-1, SI joule seconds. h is exact by definition (I2, IMPORT), uncertainty zero.
The two Millikan tests in units of 10⁻²⁷ erg s are 1.04549264 (source gives no uncertainty)
and 1.04587872 with propagated uncertainty 0.00568 on the stated apparatus assumptions.
L5 and L6 are IMPORT for those reductions. Neither reduced value enters a calculation here. -/
noncomputable def hbarSI : ℝ := 6.62607015 / 10 ^ 34 / (2 * π)

/-- 3.1. hAnchor is AN-1 (OBSERVED anchor, SI convention above). hCommon is the
shared unit of SWA (AXIOM, msg_1047; HINT msg_1090, “merge”). hPhase is TRIP-PHASE.
DERIVED for every space with its own routes, with the same action unit. -/
theorem shared_action_unit {I : Type*} (s : I → ℝ) (anchor : ℝ) (J : I → ℝ)
    (routes : I → TripRoutes) (hAnchor : anchor = hbarSI) (hCommon : ∀ a, s a = anchor)
    (hPhase : ∀ a, TripPhase (s a) (2 * π * J a) (routes a)) (a : I) :
    s a = hbarSI ∧ ((routes a).WaveExists ↔ InLattice hbarSI (J a)) := by
  have h := (hCommon a).trans hAnchor
  have hpos : 0 < hbarSI := by unfold hbarSI; positivity
  exact ⟨h, wave_exists_iff_int hpos.ne' (h ▸ hPhase a)⟩

/-- 3.2, C2. DERIVED. hReturn is exact return of the full datum, hAction is its
action and hOff the nonlattice condition. ANCHOR-EXT and the EXIST-READING definition
are used on returnRoutes. No choice of electric mode or reading enters. -/
theorem tripPhase_not_implied_general {V : Type*} (turn : V → V) (x : V)
    {s A J : ℝ} (hs : s ≠ 0) (hReturn : turn x = x) (hAction : A = 2 * π * J)
    (hOff : ¬ InLattice s J) :
    turn x = x ∧ returnRoutes.EachTrip 1 ∧ returnRoutes.WaveExists ∧
      ¬ WholeTurn s J ∧ ¬ TripPhase s A returnRoutes := by
  have survives := (returnRoutes.waveExists_iff (by simp) returnRoutes_eachTrip).2 rfl
  have fails := mt (wholeTurn_iff hs).1 hOff
  exact ⟨hReturn, returnRoutes_eachTrip, survives, fails, fun h =>
    fails ((wave_exists_iff_wholeTurn (hAction ▸ h)).1 survives)⟩

open NormedSpace in
/-- 3.3, C1. DERIVED. hIso is the isometry hypothesis of the card. In finite
dimension every linear D has the continuous representative D.toContinuousLinearMap.
The same proof holds for a bounded D on any complete real inner-product space.
TURN-a (UNTRACED) selects which physical turn uses this calculation. -/
theorem turn_action_general {V ι : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [CompleteSpace V] [Fintype ι] (D : V →L[ℝ] V)
    (hIso : ∀ t : ℝ, Isometry (exp (t • D) : V →L[ℝ] V)) (X P : ι → V) (T : ℝ) :
    (∀ (t : ℝ) (x : V), HasDerivAt (fun u : ℝ => exp (u • D) x) (D (exp (t • D) x)) t) ∧
    (∫ t in (0 : ℝ)..T, ∑ n, ⟪exp (t • D) (P n), D (exp (t • D) (X n))⟫_ℝ) =
      T * (∑ n, ⟪P n, D (X n)⟫_ℝ) ∧
    (∫ t in (0 : ℝ)..T, ∑ n, ⟪exp (t • D) (P n), deriv (fun u : ℝ => exp (u • D) (X n)) t⟫_ℝ) =
      T * (∑ n, ⟪P n, D (X n)⟫_ℝ) := by
  have hd (t : ℝ) (x : V) : HasDerivAt (fun u : ℝ => exp (u • D) x) (D (exp (t • D) x)) t := by
    simpa using (hasDerivAt_exp_smul_const' D t).clm_apply (hasDerivAt_const t x)
  have density (t : ℝ) (p x : V) : ⟪exp (t • D) p, D (exp (t • D) x)⟫_ℝ = ⟪p, D x⟫_ℝ := by
    have commute : D (exp (t • D) x) = exp (t • D) (D x) :=
      DFunLike.congr_fun (((Commute.refl D).smul_right t).exp_right.eq) x
    rw [commute]
    apply (LinearMap.norm_map_iff_inner_map_map (𝕜 := ℝ) (exp (t • D))).mp _ p (D x)
    intro y
    simpa using (hIso t).dist_eq y 0
  refine ⟨hd, ?_, ?_⟩
  · simp_rw [density]
    simp [intervalIntegral.integral_const, smul_eq_mul]
  · simp_rw [fun t x => (hd t x).deriv, density]
    simp [intervalIntegral.integral_const, smul_eq_mul]

/-- 3.3 with 3.1. DERIVED by substitution at one full circuit. hIso is C1's
geometric condition. hPhase is SWA on the selected turn (TURN-a, UNTRACED). -/
theorem wave_on_isometric_turn {V ι : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [CompleteSpace V] [Fintype ι] (D : V →L[ℝ] V)
    (hIso : ∀ t : ℝ, Isometry (NormedSpace.exp (t • D) : V →L[ℝ] V)) (X P : ι → V)
    {s : ℝ} (hs : s ≠ 0) (R : TripRoutes)
    (hPhase : TripPhase s (∫ t in (0 : ℝ)..(2 * π), ∑ n,
      ⟪NormedSpace.exp (t • D) (P n), deriv (fun u : ℝ => NormedSpace.exp (u • D) (X n)) t⟫_ℝ) R) :
    R.WaveExists ↔ InLattice s (∑ n, ⟪P n, D (X n)⟫_ℝ) := by
  rw [(turn_action_general D hIso X P (2 * π)).2.2] at hPhase
  exact (standing_wave_test hs R Iff.rfl hPhase).2.2.1

/-- 3.3. DERIVED derivative of any sine/cosine orbit. For GEO-S-5 take
k = 2 and y = −i (n·σ)x (M1, UNTRACED). -/
theorem orbit_generator {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (k : ℝ) (x y : V) :
    HasDerivAt (fun t : ℝ => Real.cos (t / k) • x + Real.sin (t / k) • y) ((1 / k) • y) 0 := by
  have h := (hasDerivAt_id (0 : ℝ)).div_const k
  simpa [Pi.add_def] using (h.cos.smul_const x).add (h.sin.smul_const y)

/-- 3.4. A characteristic tests the entire reading on preparations, so it may
compare states, changes and channels. The measured behaviour has its own type.
HINT msg_103, “I feel like Electric charge is an attribute. The charge ratio is not.” -/
structure AttributeCard (H V Y : Type*) where
  Characteristic : Type
  shows : Characteristic → (H → V) → Prop
  measured : H → Y

/-- 3.4. DERIVED on hName (DEF Part 3, naming DECISION) and the family of
characteristic proofs. A physical Form is UNTRACED until selected. The carrier
can come from a pattern or from the overlap of patterns (C7). -/
theorem attribute_by_characteristics {H V Y : Type*} (card : AttributeCard H V Y)
    (carries : (H → V) → Prop) (hName : ∀ r, carries r ↔ ∀ c, card.shows c r)
    (r : H → V) : (∀ c, card.shows c r) ↔ carries r := (hName r).symm

/-- 3.6, C4. DERIVED. hInterval is preconnectedness, hForm is continuity on it
(UNTRACED for the physical Form), hWhole is the 3.1 lattice conclusion under
TRIP-DOMAIN (UNTRACED) at every reading. This includes the empty interval.
The canonical Patterns.Spaces.Common has the pairwise result. This checkout lacks that
module; the shared Mathlib discrete-image theorem gives the common integer directly. -/
theorem turning_const_of_whole {T : Type*} [TopologicalSpace T] {K : Set T} {s : ℝ}
    {J : T → ℝ} (hInterval : IsPreconnected K) (hForm : ContinuousOn J K)
    (hWhole : ∀ t ∈ K, InLattice s (J t)) :
    ∃ n : ℤ, ∀ t ∈ K, J t = n * s := by
  let Zs : Set ℝ := AddSubgroup.zmultiples s
  have hd : IsDiscrete Zs := SetLike.isDiscrete_iff_discreteTopology.mpr inferInstance
  have hm : MapsTo J K Zs := by
    intro t ht
    obtain ⟨n, hn⟩ := hWhole t ht
    exact AddSubgroup.mem_zmultiples_iff.mpr ⟨n, by simpa only [zsmul_eq_mul, Function.const_apply] using hn.symm⟩
  obtain ⟨v, hv, eqv⟩ := hInterval.eqOn_const_of_mapsTo hd hForm hm
    (show Zs.Nonempty from ⟨0, (AddSubgroup.zmultiples s).zero_mem⟩)
  obtain ⟨n, hn⟩ := AddSubgroup.mem_zmultiples_iff.mp hv
  exact ⟨n, fun t ht => (eqv ht).trans (by simpa only [zsmul_eq_mul, Function.const_apply] using hn.symm)⟩

/-- 3.6. DERIVED. hEnds is completeness at both endpoints through 3.1.
hFree carries the two between-collapse premises separately, continuity from the
Form (UNTRACED) and whole values at every reading (SWA on TRIP-DOMAIN, UNTRACED).
The CU-E5 drive leaves the lattice between readings and is outside hFree. -/
theorem change_requires_collapse {s : ℝ} (J : ℝ → ℝ) (collapse : Set ℝ) (a b : ℝ)
    (hEnds : InLattice s (J a) ∧ InLattice s (J b))
    (hFree : Disjoint (uIcc a b) collapse →
      ContinuousOn J (uIcc a b) ∧ ∀ t ∈ uIcc a b, InLattice s (J t)) :
    InLattice s (J b - J a) ∧ (J b ≠ J a → ∃ t ∈ uIcc a b, t ∈ collapse) := by
  obtain ⟨⟨m, hm⟩, ⟨n, hn⟩⟩ := hEnds
  refine ⟨⟨n-m, by rw [hm, hn, Int.cast_sub, sub_mul]⟩, ?_⟩
  intro changed
  by_contra absent
  have free := hFree (Set.disjoint_left.mpr fun t ht hc => absent ⟨t, ht, hc⟩)
  obtain ⟨k, hk⟩ := turning_const_of_whole isPreconnected_uIcc free.1 free.2
  exact changed ((hk b right_mem_uIcc).trans (hk a left_mem_uIcc).symm)

/-- 3.7, C3. DERIVED. hs is the positive common unit. hProduct is PRODUCT-RETURN
(UNTRACED when identifying a physical joint trip). The four tests are algebra on
any finite set, including the empty set. EP-12 leaves the physical domain open. -/
theorem domain_tests_general {ι : Type*} [Fintype ι] {s : ℝ} (hs : 0 < s)
    (J : ι → ℝ) (whole : ℂ) (hProduct : whole = ∏ a, turnFactor (J a / s)) :
    let per := ∀ a, turnFactor (J a / s) = 1
    (per ↔ ∀ a, InLattice s (J a)) ∧ (DJoint whole ↔ InLattice s (∑ a, J a)) ∧
    (per → DJoint whole) ∧
    ((DJoint whole ∧ ¬ per) ↔ InLattice s (∑ a, J a) ∧ ∃ a, ¬ InLattice s (J a)) := by
  dsimp only
  have per := forall_congr' fun a => (turnFactor_div_eq_one_iff s (J a)).trans (wholeTurn_iff hs.ne')
  have joint : DJoint whole ↔ InLattice s (∑ a, J a) := by
    rw [DJoint, hProduct, product_turnFactors, ← Finset.sum_div]
    exact (turnFactor_div_eq_one_iff _ _).trans (wholeTurn_iff hs.ne')
  refine ⟨per, joint, fun h => ?_, ?_⟩
  · exact hProduct.trans (Finset.prod_eq_one fun a _ => h a)
  · rw [joint, per, not_forall]

/-- 3.7. DERIVED. hProduct (PRODUCT-RETURN, UNTRACED as physics) splits any
finite product into a selected contribution and the product of the remaining phases. -/
theorem opposite_phase {u rest whole : ℂ} (hu : u ≠ 0) (hProduct : whole = u * rest) :
    DJoint whole ↔ rest = u⁻¹ := by
  change whole = 1 ↔ _
  rw [hProduct]
  constructor
  · intro h
    calc
      rest = u⁻¹ * (u * rest) := by rw [← mul_assoc, inv_mul_cancel₀ hu, one_mul]
      _ = u⁻¹ := by rw [h, mul_one]
  · rintro rfl
    exact mul_inv_cancel₀ hu

/-- 3.8, C5. DERIVED. On realized readings no inhabitation hypothesis is needed.
For a total b on B, hTarget supplies an output for any unused value of B. A measured
Y at any preparation supplies it. Both directions keep every pair of preparations. -/
theorem existing_readings_carry_iff {H B V : Type*} (R : H → B) (Y : H → V) :
    ((∃ b : range R → V, Y = b ∘ rangeFactorization R) ↔ Function.FactorsThrough Y R) ∧
    ((∃ b : B → V, Y = b ∘ R) ↔ Function.FactorsThrough Y R ∧ Nonempty (B → V)) ∧
    (∀ _hTarget : Nonempty V, (∃ b : B → V, Y = b ∘ R) ↔ Function.FactorsThrough Y R) := by
  constructor
  · constructor
    · rintro ⟨b, rfl⟩ x y h
      exact congrArg b (Subtype.ext h)
    · intro h
      exact ⟨Y ∘ rangeSplitting R, funext fun x =>
        h (apply_rangeSplitting R (rangeFactorization R x)).symm⟩
  · refine ⟨⟨?_, ?_⟩, fun hTarget => (Function.factorsThrough_iff Y).symm⟩
    · rintro ⟨b, rfl⟩
      exact ⟨fun _ _ h => congrArg b h, ⟨b⟩⟩
    · rintro ⟨fibres, ⟨fallback⟩⟩
      exact ⟨Function.extend R Y fallback, funext fun x => (fibres.extend_apply fallback x).symm⟩

-- STOP: The unrestricted total-map clause has no extension on an unused value in this case. If H and V are empty and B is inhabited, such a b has no value.

/-- 3.8. DERIVED. With R the complete existing record, a separating pair is
exactly the obstruction on realized records. The physical test needs both actual
preparations and their complete records (Attributes §1, D-21). -/
theorem separating_pair_iff {H B V : Type*} (R : H → B) (Y : H → V) :
    (¬ ∃ b : range R → V, Y = b ∘ rangeFactorization R) ↔
      ∃ h h', R h = R h' ∧ Y h ≠ Y h' := by
  rw [(existing_readings_carry_iff R Y).1, Function.FactorsThrough]
  push Not
  rfl

/-- GEO-X-10. The two carriers may have different fibres. The comparison
returns a value in a specified normed space, integrated against the specified measure on the domain. -/
noncomputable def overlap {H X E : Type*} [MeasurableSpace X] [NormedAddCommGroup E]
    [NormedSpace ℝ E] [CompleteSpace E] {A B : X → Type*}
    (D : Set X) (ν : Measure X) (ca : H → ∀ x, A x) (cb : H → ∀ x, B x)
    (pair : ∀ x, A x → B x → E) (h : H) : E :=
  ∫ x in D, pair x (ca h x) (cb h x) ∂ν

/-- 3.8, C7. DERIVED criterion on specified overlap data. Selecting D, ν, the
carriers and the pairing is UNTRACED. hIntegral requires an actual integral
on each realized preparation. Which readings meet the criterion is a separate goal. -/
theorem attribute_by_overlap {H X V E : Type*} [MeasurableSpace X] [NormedAddCommGroup E]
    [NormedSpace ℝ E] [CompleteSpace E] {A B : X → Type*}
    (D : Set X) (ν : Measure X) (ca : H → ∀ x, A x) (cb : H → ∀ x, B x)
    (pair : ∀ x, A x → B x → E) (Y : H → V)
    (_hIntegral : ∀ h, IntegrableOn (fun x => pair x (ca h x) (cb h x)) D ν) :
    let O := overlap D ν ca cb pair
    (∃ b : range O → V, Y = b ∘ rangeFactorization O) ↔
      ∀ h k, O h = O k → Y h = Y k :=
  (existing_readings_carry_iff _ _).1

/-- C6, mathematical step 4. DERIVED from hUnit, hContinuous and hCompose.
Their application to the physical trip multiplier is UNTRACED. This determines
the form of a continuous action character and gives a unique real slope. -/
theorem phase_character (m : ℝ → ℂ) (hUnit : ∀ x, ‖m x‖ = 1) (hContinuous : Continuous m)
    (hCompose : ∀ x y, m (x+y) = m x * m y) :
    ∃! k : ℝ, ∀ x : ℝ, m x = Complex.exp ((↑(k*x) : ℂ) * Complex.I) := by
  let f : C(ℝ, Circle) := ⟨fun x => ⟨m x, mem_sphere_zero_iff_norm.mpr (hUnit x)⟩,
    hContinuous.subtype_mk _⟩
  have hadd (x y : ℝ) : f (x+y) = f x * f y := Subtype.ext (hCompose x y)
  have hzero : f 0 = 1 := by
    exact mul_left_cancel (show f 0 * f 0 = f 0 * 1 by simpa using (hadd 0 0).symm)
  obtain ⟨F, ⟨F0, hF⟩, _⟩ := Circle.isCoveringMap_exp.existsUnique_continuousMap_lifts f 0 0
    (by simpa using hzero.symm)
  have proj (x : ℝ) : Circle.exp (F x) = f x := congrFun hF x
  have addF (x y : ℝ) : F (x+y) = F x + F y := by
    have e := Circle.isCoveringMap_exp.eq_of_comp_eq
      (g₁ := fun y : ℝ => F (x+y)) (g₂ := fun y : ℝ => F x + F y)
      (by fun_prop) (by fun_prop) (by
        funext y
        change Circle.exp (F (x+y)) = Circle.exp (F x + F y)
        rw [Circle.exp_add, proj, proj, proj, hadd]) 0 (by simp [F0])
    exact congrFun e y
  let additive : ℝ →+ ℝ := ⟨⟨F, F0⟩, addF⟩
  have linear (x : ℝ) : F x = F 1 * x := by
    simpa [additive, smul_eq_mul, mul_comm] using map_real_smul additive F.continuous x (1 : ℝ)
  refine ⟨F 1, fun x => ?_, fun k hk => ?_⟩
  · have he := congrArg (fun z : Circle => (z : ℂ)) (proj x).symm
    change (f x : ℂ) = _
    simpa only [Circle.coe_exp, linear x] using he
  · have eqLift := Circle.isCoveringMap_exp.eq_of_comp_eq
      (g₁ := fun x : ℝ => k*x) (g₂ := fun x : ℝ => F x)
      (by fun_prop) F.continuous (by
        funext x
        change Circle.exp (k*x) = Circle.exp (F x)
        rw [proj]
        exact Subtype.ext (hk x).symm) 0 (by simp [F0])
    simpa using congrFun eqLift 1

/-! ## Fixed source obligations
An opaque binding with a GAP names the particular data the source requires.
It prevents an open physical equality from being asserted for arbitrary functions.
These bindings and their obligations are never used in the closed proofs. -/

structure TripData where
  Wave : Type
  multiplier : Wave → ℂ
  returned : Wave → ℂ
  action : Wave → ℝ

/-- C6, UNTRACED. Designated data of the Geometry, in SI action units. -/
opaque geometryTrip : TripData := by
  -- GAP: construct Geometry's wave type and its multiplier, return and action on the same trip.
  sorry

/-- 3.1, C6. Target of TripsTargets on the designated Geometry. AN-1 anchors
hbarSI. The independence result C2 explains why return alone cannot supply this step. -/
theorem phase_from_geometry :
    Targets.TripPhase_goal hbarSI geometryTrip.multiplier geometryTrip.returned geometryTrip.action := by
  -- GAP: derive the multiplier and its dependence on action. The proposed composition
  -- and continuity premises are UNTRACED. Identify the slope of phase_character with 1/ħ.
  sorry

/-- EXPLANATION. DEF Part 9 fields are IDs, characteristic count, status rows
(proved, derived, outstanding, decision), and observations to bring in. -/
structure Entry where
  space : ParticlePatterns.Space
  id : String
  characteristics : Nat
  proved : List String
  derivedRows : List String
  outstanding : List String
  decisions : List String
  observations : Nat

def ledger : List Entry := [
  ⟨.electric, "Q-1", 6, ["Q1a","Q1c","Q2","Q3a","Q3b","Q4a","Q4b","Q4c"],
    ["Q1b","Q1d","Q5b"], ["Q5c","Q6a","Q6b"], ["QD1","QD2","Q5a"], 3⟩,
  ⟨.colour, "C-1", 5, [], [], ["CL1","CL2","CL3","CL4","CL5"], [], 2⟩,
  ⟨.flavour, "F-1", 4, ["FL1a","FL2a","FL2b"], [], ["FL1b","FL3","FL4"], [], 1⟩,
  ⟨.spin, "S-1", 5, ["SP2","SP3"], ["SP1a","SP1b","SP5"], ["SP4"], [], 2⟩,
  ⟨.inertia, "I-1", 3, ["IN1a","IN2"], ["IN3"], ["IN1b"], [], 1⟩,
  ⟨.gravity, "G-1", 2, ["GF1","GF2"], [], [], [], 0⟩,
  ⟨.gravity, "G-2", 0, [], [], [], [], 2⟩,
  ⟨.receiver, "E-1", 4, ["CC1a"], [], ["CC1b","CC2","CC3","CC4"], [], 1⟩]

/-- EXPLANATION. ATTRIBUTES_BY_SPACE §3, first sort. In order: overlap,
combined readings, joint wave, Collapse, external space, preparation, and
room/constraints/no printed reading. The existence of the joint wave is UNTRACED. -/
def indexSort : List (List Nat) :=
  [[6,7,8,13,17], [10,11,14,15,16,27,31], [9,12,29], [22], [30], [21], [19,20,23,24,28]]

/-- EXPLANATION. I-index, “The 31 rows at a glance”, grouped by its printed verdicts:
consequence, constraint plus consequence, constraint, external space, new space required. -/
def verdicts : List (List Nat) :=
  [[1,3,10,12,24,25,26,27,29], [2,4,5,6,7,8,9,13,14,17,18,19,21,22,23],
   [11,15,16,20,28,31], [30], []]

/-- 3.5, 3.8. DERIVED arithmetic on EXPLANATION metadata (DEF Part 9,
ATTRIBUTES_BY_SPACE §§2–3 and the index's verdict table). The approved table and the proposed index sort have
different provenance. This checks the actual row IDs for disjointness and coverage. -/
theorem edition_inventory :
    (ledger.map Entry.space).eraseDups.length = 7 ∧ ledger.length = 8 ∧
    (ledger.map Entry.characteristics).sum = 29 ∧
    (ledger.map (·.proved.length)).sum = 18 ∧ (ledger.map (·.derivedRows.length)).sum = 7 ∧
    (ledger.map (·.outstanding.length)).sum = 17 ∧ (ledger.map (·.decisions.length)).sum = 3 ∧
    (ledger.flatMap (fun e => e.proved ++ e.derivedRows ++ e.outstanding ++ e.decisions)).length = 45 ∧
    (ledger.flatMap (fun e => e.proved ++ e.derivedRows ++ e.outstanding ++ e.decisions)).Nodup ∧
    (ledger.map Entry.observations).sum = 12 ∧ indexSort.flatten.length = 23 ∧
    (indexSort.flatten ++ [1,2,3,4,5,18,25,26]).Nodup ∧
    (List.range' 1 31).all (fun n => (indexSort.flatten ++ [1,2,3,4,5,18,25,26]).contains n) = true ∧
    verdicts[4]! = [] ∧ verdicts.flatten.Nodup ∧ verdicts.flatten.length = 31 ∧
    (List.range' 1 31).all verdicts.flatten.contains = true := by decide

/-- A row's actual preparations, existing readout and independently specified
measured behaviour. For an overlap row the existing readout is the GEO-X-10 integral. -/
structure Study where
  H : Type
  B : Type
  V : Type
  existing : H → B
  measured : H → V

abbrev CombinedRow := {n : Nat // n ∈ indexSort[1]!}
abbrev OverlapRow := {n : Nat // n ∈ indexSort[0]!}

/-- a4. UNTRACED missing bindings to the preparations and the measured row. -/
opaque combinedStudy (r : CombinedRow) : Study := by
  -- GAP: bind the actual preparations, combined readings and measured outcome for each row.
  sorry

/-- a4. UNTRACED actual row bindings. Exact branch (i) obligation on all seven
designated studies, via C5. Appendix D specifies what the source supplies per row. -/
theorem combined_rows (r : CombinedRow) :
    let d := combinedStudy r
    ∃ b : range d.existing → d.V, d.measured = b ∘ rangeFactorization d.existing := by
  apply (existing_readings_carry_iff _ _).1.mpr
  -- GAP: establish equality of the independent measured behaviour on every actual fibre.
  sorry

structure Comparison where
  H : Type
  V : Type
  measured : H → V
  X : Type
  mX : MeasurableSpace X
  D : Set X
  ν : @Measure X mX
  A : X → Type
  B : X → Type
  ca : H → ∀ x, A x
  cb : H → ∀ x, B x
  E : Type
  [groupE : NormedAddCommGroup E]
  [normE : NormedSpace ℝ E]
  [completeE : CompleteSpace E]
  pair : ∀ x, A x → B x → E

/-- C7. UNTRACED physical binding to the five designated overlap rows. -/
opaque comparisonFor (r : OverlapRow) : Comparison := by
  -- GAP: construct both carrier maps, domain, pairing, measure and actual measured map from Part II.
  sorry

/-- C7. Exact physical row obligation. DERIVED criterion above. The physical
binding, integrability and equality on fibres are UNTRACED. -/
theorem overlap_rows (r : OverlapRow) :
    let d := comparisonFor r
    letI := d.mX
    letI := d.groupE
    letI := d.normE
    letI := d.completeE
    let O := overlap d.D d.ν d.ca d.cb d.pair
    (∀ h, IntegrableOn (fun x => d.pair x (d.ca h x) (d.cb h x)) d.D d.ν) ∧
      ∃ b : range O → d.V, d.measured = b ∘ rangeFactorization O := by
  let d := comparisonFor r
  let _ := d.mX
  let _ := d.groupE
  let _ := d.normE
  let _ := d.completeE
  have hInt : ∀ h, IntegrableOn (fun x => d.pair x (d.ca h x) (d.cb h x)) d.D d.ν := by
    -- GAP: prove integrability on the domain of the Part II comparison.
    sorry
  refine ⟨hInt, (attribute_by_overlap d.D d.ν d.ca d.cb d.pair d.measured hInt).mpr ?_⟩
  -- GAP: prove equality of the actual measured results at equal overlap on all preparations.
  sorry

/-- Source formulas for identifiable components of a4 (Attributes §§3.10,
3.14–3.16, 3.27). These entries describe what a specified tuple of readings yields.
Projection is the spin component along the supplied unit direction. -/
inductive Component (ι : Type*) [Fintype ι] where
  | shell (degree : ℕ)
  | projection (spin direction : ι → ℝ) (unitDirection : ∑ i, direction i ^ 2 = 1)
  | transfer (leptonChargeChange : ℝ)
  | neutral (aMinus aPlus pMinus pPlus : ℝ)
  | magnetic (volume : {v : ℝ // 0 < v}) (p dp moment energySecond : ι → ℝ)

noncomputable def componentValue {ι : Type*} [Fintype ι] : Component ι → ℝ
  | .shell l => 2 * (2 * (l : ℝ) + 1)
  | .projection S n _ => ∑ i, S i * n i
  | .transfer q => SignType.sign q
  | .neutral am ap pm pp => am * pm + ap * pp
  | .magnetic vol p dp μ e₂ => (∑ i, (dp i * μ i - p i * e₂ i)) / vol

/-! ## Instances -/

/-- Instance of `turn_action_general`. E4, the selected K_Q turn on any number
of modes (TURN-Q, UNTRACED, SEL-01). The real inner product of ℂ represents
the source's dot on pairs. The proof identifies the exponential with its rotation. -/
theorem electric_action {M : ℕ} (X P : Fin M → ℝ × ℝ) :
    (∫ t in (0 : ℝ)..(2 * π), turnOneForm X P t) = 2 * π * circulation X P := by
  let C := Complex.equivRealProdCLM.symm
  let D := ContinuousLinearMap.mul ℝ ℂ Complex.I
  have gen (x : ℝ × ℝ) : C (Dq x) = D (C x) := by
    apply Complex.ext <;> simp [D, C, Dq, Complex.mul_re, Complex.mul_im]
  let L : ℂ →+* (ℂ →L[ℝ] ℂ) := { NonUnitalAlgHom.Lmul ℝ ℂ with
    map_one' := ContinuousLinearMap.ext (fun _ => one_mul _) }
  have scalar (t : ℝ) (z : ℂ) :
      NormedSpace.exp (t • D) z = Complex.exp ((t : ℂ) * Complex.I) * z := by
    have h := NormedSpace.map_exp L (ContinuousLinearMap.mul ℝ ℂ).continuous (t • Complex.I)
    change ContinuousLinearMap.mul ℝ ℂ (NormedSpace.exp (t • Complex.I)) =
      NormedSpace.exp (ContinuousLinearMap.mul ℝ ℂ (t • Complex.I)) at h
    rw [map_smul, ← Complex.exp_eq_exp_ℂ] at h
    exact congrArg (fun f : ℂ →L[ℝ] ℂ => f z) h.symm
  have iso (t : ℝ) : Isometry (NormedSpace.exp (t • D) : ℂ →L[ℝ] ℂ) := by
    apply AddMonoidHomClass.isometry_of_norm (NormedSpace.exp (t • D))
    intro z
    rw [scalar, norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul]
  have rotate (x : ℝ × ℝ) (t : ℝ) : C (rot t x) = Complex.exp ((t : ℂ) * Complex.I) * C x := by
    rw [Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin]
    apply Complex.ext <;> simp only [C, Complex.equivRealProdCLM_symm_apply_re,
      Complex.equivRealProdCLM_symm_apply_im, rot, Complex.mul_re, Complex.mul_im,
      Complex.add_re, Complex.add_im, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re,
      Complex.I_im] <;> ring
  have hdot (x y : ℝ × ℝ) : inner ℝ (C x) (C y) = dot x y := by
    change (C y * star (C x)).re = _
    simp [C, dot, Complex.mul_re]
    ring
  have base (p x : ℝ × ℝ) : dot p (Dq x) = eps x p := by unfold dot Dq eps; ring
  have h := (turn_action_general D iso (fun n => C (X n)) (fun n => C (P n)) (2 * π)).2.1
  simp_rw [scalar, ← rotate, ← gen, hdot, dot_rot_Dq_rot, base] at h
  simpa only [turnOneForm_eq, circulation] using h

/-- Instance of `orbit_generator`. GEO-S-5, M1 (UNTRACED): for every axis
operator N = n·σ the source lift has generator −iN/2 at the identity. -/
theorem spin_generator {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [Module ℂ V]
    (N : V →ₗ[ℂ] V) (x : V) :
    HasDerivAt (fun t : ℝ => Real.cos (t / 2) • x + Real.sin (t / 2) • (-Complex.I • N x))
      ((1 / 2 : ℝ) • (-Complex.I • N x)) 0 :=
  orbit_generator 2 x (-Complex.I • N x)

/-- Instance of `standing_wave_test`. E4. DERIVED with TURN-Q (UNTRACED), hPhase
(SWA, AXIOM) on the selected domain of own trips (TRIP-DOMAIN, UNTRACED). -/
theorem electric_wave {s : ℝ} (hs : s ≠ 0) {M : ℕ} (X P : Fin M → ℝ × ℝ)
    (R : TripRoutes) (hPhase : TripPhase s (∫ t in (0 : ℝ)..(2 * π), turnOneForm X P t) R) :
    (R.WaveExists ↔ WholeTurn s (circulation X P)) ∧
    (R.WaveExists ↔ InLattice s (circulation X P)) := by
  rw [electric_action] at hPhase
  have h := standing_wave_test hs R Iff.rfl hPhase
  exact ⟨h.1, h.2.2.1⟩

/-- Instance of `tripPhase_not_implied_general`. E3 at every off-lattice electric
datum. DERIVED on the same premises as C2, with TURN-Q as in E4. -/
theorem electric_return_only {s : ℝ} (hs : s ≠ 0) {M : ℕ} (X P : Fin M → ℝ × ℝ)
    (hOff : ¬ InLattice s (circulation X P)) :
    ((fun n => rot (2 * π) (X n)) = X ∧ (fun n => rot (2 * π) (P n)) = P) ∧
    returnRoutes.EachTrip 1 ∧ returnRoutes.WaveExists ∧ ¬ WholeTurn s (circulation X P) ∧
    ¬ TripPhase s (∫ t in (0 : ℝ)..(2 * π), turnOneForm X P t) returnRoutes := by
  let turn (p : (Fin M → ℝ × ℝ) × (Fin M → ℝ × ℝ)) :=
    (fun n => rot (2 * π) (p.1 n), fun n => rot (2 * π) (p.2 n))
  have ret := electric_turn_returns X P
  have closed : turn (X,P) = (X,P) := Prod.ext ret.1 ret.2
  exact ⟨ret, (tripPhase_not_implied_general turn (X,P) hs closed (electric_action X P) hOff).2⟩

/-- Instance of `turning_const_of_whole`. Q1d. hForm and hWhole have C4's
premises. Charge is κ times the turning by DEF Q-1. -/
theorem charge_between_events {T : Type*} [TopologicalSpace T] {K : Set T} {s κ : ℝ}
    {J : T → ℝ} (hInterval : IsPreconnected K) (hForm : ContinuousOn J K)
    (hWhole : ∀ t ∈ K, InLattice s (J t)) : ∃ n : ℤ, ∀ t ∈ K, κ * J t = n * (κ * s) := by
  obtain ⟨n, hn⟩ := turning_const_of_whole hInterval hForm hWhole
  exact ⟨n, fun t ht => by rw [hn t ht]; ring⟩

/-- Instance of `domain_tests_general`. E5 and sevenReturns at the common unit 1.
PRODUCT-RETURN (UNTRACED as physics). The inverse of the singled return is the
product of the others by opposite_phase. -/
theorem seven_returns : ParticlePatterns.UnifiedTargets.Confinement.sevenReturns := by
  intro x U hp
  have h := domain_tests_general one_pos x U (by simpa [ProductReturn] using hp)
  exact ⟨by simpa [InLattice, DSpace] using h.1,
    opposite_phase (Complex.exp_ne_zero _) (hp.trans (Fin.prod_univ_succ _)),
    by simpa [InLattice, DSpace] using h.2.2.2⟩

/-- Instance of `attribute_by_characteristics`. DEF, each of the eight named entries.
DERIVED on decision and functions for its own characteristics. DEF Part 9 records
which such functions are on file. Measured behaviours are separate card fields. -/
theorem named_attribute {H V Y : Type*} (e : Entry) (_hEntry : e ∈ ledger)
    (cards : String → AttributeCard H V Y) (named : String → (H → V) → Prop)
    (decision : ∀ r, named e.id r ↔ ∀ c, (cards e.id).shows c r) (r : H → V) :
    (∀ c, (cards e.id).shows c r) ↔ named e.id r :=
  attribute_by_characteristics (cards e.id) (named e.id) decision r

/-- Instance of `existing_readings_carry_iff`. For each supplied component formula
the combined readings determine the result. The physical identifications of the
orbital family, tag and specimen readout are UNTRACED. The coefficients of the
neutral response are inputs. DEF's measurement maps remain separate in combined_rows. -/
theorem combined_components {ι H : Type*} [Fintype ι] (read : H → Component ι) :
    ∃ b : range read → ℝ, componentValue ∘ read = b ∘ rangeFactorization read :=
  (existing_readings_carry_iff read _).1.mpr fun _ _ h => congrArg componentValue h

/-! ## Appendix D. Open gaps and what is required to close each

* C6: physical derivation of the one-trip factor. SWA supplies the factor for
  the existence tests. Construct the multiplier on the same Geometry trip as
  its action and return, establish action-only composition and continuity, and calibrate
  the unique slope of phase_character to obtain the equality in phase_from_geometry.
* TURN-a: the five prose-only selectors in GEO-X-15 have no selected generator
  here. C1 gives their action when a selector identifies its orbit. Compare
  Trips.Targets.ColourTurn_goal and CircleTurn_goal. The spin generator above
  follows the defined lift. Selection is part of each Form.
* 3.4–3.5: use the actual function for each DEF characteristic, ending at
  registry 1.1–1.7. The 17 outstanding rows and 12 observations in the dated
  ledger need their listed maps or primary records. A naming decision supplies
  no missing characteristic. The six former identifications P5, CC-P04, P4,
  OPL-0177, GP2 and EQP4 are UNTRACED; no proof uses them as a match.
* 3.6–3.7: identifying which complete waves own a repeat needs TRIP-DOMAIN.
  A fractional charge in a complete whole with the opposite phase on another
  space separates the domains (EP-12). The thirds in separated_electric and joint_support are downstream uses. Lee et al. 2002 report zero of 1.7 × 10⁷
  drops between residual charges 0.15 e and 0.85 e. This supplies no such pair.
* a4, source index and DEF Part 8: 10 has orbital capacities and the free channel,
  with the physical orbital identification UNTRACED; shell ordering and hardness
  need interactions. 11 supplies exclusion on occupations; its full measured
  row has no map here. 14 supplies spin projection; a persistent neutrino tag
  needs the production and detection maps. 15 distinguishes lepton-branch charge
  transfers; the channel strengths need transition data. 16 resolves two spin
  projections; their coefficients need a measured or derived response. 27 gives
  the susceptibility formula at fixed temperature, composition and shape and positive fixed
  volume on MG-P11 (UNTRACED); it needs the specimen's occupations and energy
  derivatives. 31 needs the map from internal outcomes to external support and
  paired detector readings. For each row the full test is combined_rows.
* C7: five physical row maps await Part II. The generic integral and factor
  criterion are available now; determine integrability and run the fibre test
  on the realized preparations for each row in the first group of indexSort.
* D-21: a witness for a new space requires two full existing records with a
  distinct measured output. The index has no whole particle with all seven
  states supplied. Its 31-row verdict is that no new space is shown needed.
* a5/a6 are the controller's two edition updates. a1/a2 here are the Lean
  derivations and their conversion notes. Independent review is a later stage.
-/
end AttrStandingWaves

#print axioms AttrStandingWaves.standing_wave_test
#print axioms AttrStandingWaves.signed_and_lossy
#print axioms AttrStandingWaves.shared_action_unit
#print axioms AttrStandingWaves.tripPhase_not_implied_general
#print axioms AttrStandingWaves.turn_action_general
#print axioms AttrStandingWaves.wave_on_isometric_turn
#print axioms AttrStandingWaves.orbit_generator
#print axioms AttrStandingWaves.attribute_by_characteristics
#print axioms AttrStandingWaves.turning_const_of_whole
#print axioms AttrStandingWaves.change_requires_collapse
#print axioms AttrStandingWaves.domain_tests_general
#print axioms AttrStandingWaves.opposite_phase
#print axioms AttrStandingWaves.existing_readings_carry_iff
#print axioms AttrStandingWaves.separating_pair_iff
#print axioms AttrStandingWaves.attribute_by_overlap
#print axioms AttrStandingWaves.phase_character
#print axioms AttrStandingWaves.phase_from_geometry
#print axioms AttrStandingWaves.edition_inventory
#print axioms AttrStandingWaves.combined_rows
#print axioms AttrStandingWaves.overlap_rows
#print axioms AttrStandingWaves.electric_action
#print axioms AttrStandingWaves.spin_generator
#print axioms AttrStandingWaves.electric_wave
#print axioms AttrStandingWaves.electric_return_only
#print axioms AttrStandingWaves.charge_between_events
#print axioms AttrStandingWaves.seven_returns
#print axioms AttrStandingWaves.named_attribute
#print axioms AttrStandingWaves.combined_components
```

### Last `lake env lean Drafts/AttrStandingWaves.lean` output

```text
Drafts/AttrStandingWaves.lean:330:7: warning: declaration uses `sorry`
Drafts/AttrStandingWaves.lean:336:8: warning: declaration uses `sorry`
Drafts/AttrStandingWaves.lean:406:7: warning: declaration uses `sorry`
Drafts/AttrStandingWaves.lean:412:8: warning: declaration uses `sorry`
Drafts/AttrStandingWaves.lean:438:7: warning: declaration uses `sorry`
Drafts/AttrStandingWaves.lean:444:8: warning: declaration uses `sorry`
'AttrStandingWaves.standing_wave_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.signed_and_lossy' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.shared_action_unit' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.tripPhase_not_implied_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.turn_action_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.wave_on_isometric_turn' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.orbit_generator' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.attribute_by_characteristics' does not depend on any axioms
'AttrStandingWaves.turning_const_of_whole' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.change_requires_collapse' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.domain_tests_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.opposite_phase' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.existing_readings_carry_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.separating_pair_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.attribute_by_overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.phase_character' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.phase_from_geometry' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'AttrStandingWaves.edition_inventory' depends on axioms: [propext, Classical.choice]
'AttrStandingWaves.combined_rows' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'AttrStandingWaves.overlap_rows' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'AttrStandingWaves.electric_action' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.spin_generator' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.electric_wave' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.electric_return_only' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.charge_between_events' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.seven_returns' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrStandingWaves.named_attribute' does not depend on any axioms
'AttrStandingWaves.combined_components' depends on axioms: [propext, Classical.choice, Quot.sound]
```