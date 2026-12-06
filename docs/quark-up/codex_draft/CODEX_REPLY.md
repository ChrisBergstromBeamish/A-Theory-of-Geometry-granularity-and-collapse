The file of record is `theory_repo\docs\quark-up\codex_draft\QuarkUp.lean`. Codex's copy [Drafts/QuarkUp.lean](LEAN/patterns_codex/Drafts/QuarkUp.lean) is the draft before FIX-DRAFTS-ROLLS-AT, which moved ROLLS-OCCUR in `branchTotals` and `bothBranches` to the input (`hOccurs` at `before`, and at `x`); nothing else in the file changed, and the earlier `∀ x y` form implies the new one, so both statements are at least as strong. Its compile is under "Last `lake env lean` output". The draft contains **70 theorem declarations**. Lean checked 69 without `sorryAx`. The one GAP is `pulse_endpoint`. Its conditional theorem is proved. The missing step is an explicit trajectory satisfying the residual and endpoint inequalities of `Pilot.Leaf.MA.pulse_approx`. No other theorem depends on that gap.

Both requested `lake env lean` runs exited successfully. Kernel replay also passed for `Quarks.Up.Constants`, `Quarks.Up.Anti`, and `Quarks.Up.Export`. The draft is the only file changed. It contains 41 general declarations followed by 29 substitutions or data checks. Those 29 are declarations in this draft, a different count from the specification’s classification of the 101 frozen targets.

## Theorem and premise register

All names below are in `QuarkUp`. **PROVED** means Lean checked the stated conclusion on its stated inputs. **DERIVED** refers to the mathematics on those inputs. The UNTRACED and IMPORT entries give the additional dependencies of the physical reading. AXIOM retains the author’s explicit designation for A3, the CU-P11 whole-turn clause and C-LIFT. The opening HINT quotations carry no proof.

| Specification | Theorems | Status | Premises and scope |
|---|---|---|---|
| 2.1–3.2, electric transform | `electric`, `upReadout`, `prepared`, `thirds_proton`, `proton_spectra`, `wholes_spectra` | PROVED | DERIVED on the electric Form for the indicated positive modes, finite supports or summable data. EL-P1–P6 are UNTRACED as a physical selection. `upReadout` explicitly assumes the SA-8 preparation. The named spectra use the specified preparations. OBSERVED tags identify the wholes. |
| 3.3, energy and placement | `placement`, `minimum`, `ranks`, `redistribution`, `sameMode`, `disjointMinimum`, `least_energies`, `deuteron` | PROVED | DERIVED from the quadratic electric readings, positive injective placements and listed domain hypotheses. `sameMode` retains the cross terms. `disjointMinimum` takes the two attained minima as hypotheses. EL is UNTRACED for the physical reading. |
| 3.3, a4, SA-8 route A | `contentInverse`, `nucleons` | PROVED | IMPORT nucleon contents, UNTRACED additive assignment, OBSERVED AN-8 whole charges. The determinant and its inverse are DERIVED. |
| 3.3, a4, SA-8 route B | `deltaInverse` | PROVED | UNTRACED H-ADD and DELTA-EXHAUST, IMPORT DELTA-Q. The result includes the count and both charges. |
| 3.4, a2, c2 | `admission`, `separated_return`, `fractional_product_excluded` | PROVED | AXIOM CU-P11 whole-turn clause for complete products, UNTRACED TRIP-PHASE for wave registration, DERIVED exponential return criterion. `separated_return` evaluates the SA-8 preparation. |
| 3.4, c9 | `unitRatio`, `jointSupport`, `spaceTest` | PROVED | DERIVED integer arithmetic and phase products. D-SPACE and PRODUCT-RETURN specify the comparison being tested. Q-READ’s physical identification and its choice \(m=1\) are UNTRACED. `jointSupport` uses the support of one preparation. |
| 3.4, 3.8, free-third searches | `freeSearch`, `leeThirds` | PROVED | OBSERVED accepted-event window from Lee et al., IMPORT apparatus calibration and charge reduction, DERIVED exclusion of the disjoint residue class. |
| 3.5, colour | `colour`, `freeColour`, `three_line`, `occupied_zero` | PROVED | DERIVED on the marked colour Form. CC-P01–P05 are UNTRACED physical selections. `freeColour` concerns any finite collection of separately prepared free waves. |
| 3.5, 3.10, colour reversal | `colour_choice` | PROVED | UNTRACED marked reflection and UP-N1 assignment, IMPORT H14 classification, DERIVED reflected line totals. |
| 3.5, flavour | `flavour`, `transition`, `example_shares`, `port_example`, `bijection_count` | PROVED | DERIVED port and spectral arithmetic. FL-P1–P6 and the UP-N1 naming of an index are UNTRACED. `bijection_count` is finite permutation counting and has no physical import. |
| 3.5, spin | `spin`, `noPartReading`, `coherent`, `axial`, `diagonal`, `frequencyGap`, `doublet`, `coherent_shares`, `turn`, `degree_three` | PROVED | DERIVED on the spin Form. SP-A1–A3 and M1 are UNTRACED physical selections. C-LIFT is the AXIOM used for complete-packet quantization. `noPartReading` uses only finite subdivision, distinct labels and a nonconstant part reading. |
| 3.7, charge coupling | `receiver`, `response`, `pulseFromCertificate` | PROVED | UNTRACED EQ-P1–P6, IMPORT gradient decoder and EC-canonical rate identification for the physical response. `pulseFromCertificate` names the mathematical certificate as a hypothesis. |
| 3.7, pulse endpoint | `pulse_endpoint` | **GAP** | Same receiver premises. The unconditional enclosure requires the trajectory certificate described above. |
| 3.8, observed-whole checks | `residual`, `roster`, `wholeChecks` | PROVED | OBSERVED OC-1 whole tags and reported charges, IMPORT classifications and comparison assignments. The residual, parity and event checks are DERIVED on the registered rows. |
| 3.8, triality | `triality`, `triality_grid` | PROVED | IMPORT BN-E15 coefficients for their physical interpretation. The count identities, integrality equivalence and phase relation are DERIVED. |
| 3.8, endpoint | `endpoint` | PROVED | OBSERVED BN-P05 on covered events, UNTRACED OPL-0102 on an admitted outcome, IMPORT evaluated ordering and OP-02 complete energy account. The conclusion identifies the sole carrier and fixes every remaining energy to zero. |
| 3.8, c6 | `capacity`, `countBound` | PROVED | DERIVED for arbitrary parent charge, capacity and energy budget. `countBound` takes positive unit cost. Applying it to a charged pion uses its IMPORT evaluated energy. |
| 3.8, a7 | `branchTotals`, `bothBranches` | PROVED | AXIOM A3, UNTRACED per-outcome formalization, and ROLLS-OCCUR at the input (UNTRACED): `hOccurs : ∀ y, roll before y → occurs before y` in `branchTotals`, `∀ v, roll x v → occurs x v` in `bothBranches` (FIX-DRAFTS-ROLLS-AT; the universal form over every input implies it, and with A3 it is degenerate, CHECK-DRAFT-COLLAPSE-DECAY K1), explicit conserved reading and permitted branches. Both proofs use only their named hypotheses. |
| 3.9, c5 | `anchorCoordinates`, `constants`, `smallest`, `registry` | PROVED | DERIVED on the frozen 27-coordinate model and its UNTRACED Form selections. `registry` uses IMPORT CODATA 2022 central \(G\), K-Q.6’s AXIOM action unit and the registered windows. The log response \(k\) remains an input. |
| 3.9, a3 | `calibration`, `siResponse`, `historical` | PROVED | IMPORT CU-P02/P13 for the physical response, exact SI definitions for \(h,e\). The historical ledger uses IMPORT oil, photoelectric and torsion reductions and UNTRACED HIST_step. |
| 3.10, a5, c7 | `reversals`, `reverseShift`, `reversed_family`, `upAnti` | PROVED | DERIVED on each specified decoder. UNTRACED AS-P03–P09, AS-P11 for identifying the partner, UP-N1 for naming its entries, and the SA-8 preparation for the up instance. `reverseShift` itself is algebra. |

**STOP lines.** The file stops at six decisions or extensions. They are selecting a joint support or primitive ratio from the observed thirds, assigning a separate sixth-turn spin, adding an independent sixth-reading direction, choosing a physical reversal decoder, choosing the A11 construction architecture, and filling the missing six-flavour export. The checked results on each side of those stops remain available independently.

For c1 and c2, the one-file constraint permits calling the frozen statements and applying the later premise labels in this draft. Moving existing declarations and issuing a new `claims.json` edition remain repository work. For c5, I proved the anchor-coordinate equivalence before using the existing rank calculation with the current anchors. For the continuation readings, I wrote the explicit decoder formulas from the local source into the draft because the installed `AntiParityDecide` object predates those declarations.

## Notes for conversion to mathematics

**2.1 — Begin with the observed whole.** The tag identifies a proton, neutron, pion, Δ⁺⁺ or antiproton. Its electric transform gives a reading for any selected occupied mode. If that mode carries the prepared up circulation \(2s/3\), the inverse readout recovers precisely \(2s/3\). A laboratory measurement of this share requires registration of the probe on the same tagged whole.

**2.2 — Read the modes.** The period-averaged signed cosine readout gives \(-J_k/2\). The finite-energy theorem preserves the readout under its summability hypothesis. Distinct modal circulations add, and each free modal circulation and energy persists between collapses. Amplitudes placed in the same mode retain the ordered cross terms of the quadratic readings.

**2.3 — Separate preparation, energy and identification.** Thirds, halves and a single circle can carry the same proton charge. The absolute minimum is the unit circle in the first mode. For the seven specified lists, the exact placement minima in units of \(\omega_1s^*\) are \(3,3/2,1,7/3,4/3,4,9\). SA-8 gives \(u=2/3,\ d=-1/3\) by two routes. The nucleon route uses the contents and whole charges. The Δ route also obtains \(N=3\) from its additive exhaustive family and classified charges. The Geometry-only determination of the thirds would require the joint closing and its primitive ratio.

**2.4 — Test the lone share.** A circulation returns on its electric trip exactly when it is an integer multiple of the action unit. Both signs of the lone up share fail this test. Under product return, closing is equivalent to the six spectator factors having the inverse electric product together in one admitted preparation. The free-third search constrains its measured event window. The physical joint support remains to be determined.

**2.5 — Read colour, flavour and spin.** The marked colour loop gives half-integer bands, reflection and a directional bound. Its free energy has zero derivative with respect to separation. The flavour Form gives the transition \((n_u-n_d)\omega_1Q_F/3\) for the stated action, while naming an index “up” uses UP-N1. For spin, \(N\) equal coherent amplitude shares, read separately, sum to \(1/N\) of each quadratic whole reading. No function of the whole wave can recover a nonconstant separate up-spin reading across all subdivisions.

**2.7 — Read the receiver.** For nonzero total circulation, each modal contribution equals \(J_n/J_Q\) times the whole response. Additivity also covers zero total circulation and gives zero whole response there. The numerical pulse endpoint has a separate proof obligation. It requires a trajectory satisfying the stated residual bounds throughout the pulse.

**2.8 — Test the observed wholes.** The charge residual vanishes on all 41 registered classifications. Triality follows for arbitrary multiplicities on BN-E15. The proton endpoint conclusion uses the admitted-outcome count, energy account and ordering. The branch-total proof applies to each permitted outcome without selecting a branch, with ROLLS-OCCUR at the input that collapses. The widened capacity and charged-count theorems apply to every parent charge and budget.

**2.9 — Fix the constants.** The registered model identifies which observations fix each of its 27 coordinates and gives partners witnessing freedom. The current anchor uses CODATA 2022 \(G=(6.67430\pm0.00015)\times10^{-11}\,\mathrm{m^3\,kg^{-1}\,s^{-2}}\), with the quoted standard uncertainty stored separately. K-Q.6 gives \(s_Q=6.62607015\times10^{-34}/(2\pi)\,\mathrm{J\,s}\) exactly. CU-P02/P13 gives \(\kappa_Q=e/s_Q\) on its stated identification. The historical instrument inverses retain their own ledger entries. Lengths remain ratios pending the A7 vibration anchor.

**2.10 — Reverse the prepared wave.** The active reversal gives \((-q,+E)\). Bilinear readouts on the real clock after \(x\mapsto ix\) give \((-q,-E)\). Continuing the coordinate and clock gives \((iq,E)\). Hermitian energy with bilinear circulation gives \((-q,+E)\), as does the old-data projection in reading five. The sixth reading stops where it would add an independent direction. Charge and energy alone leave readings one, four and five indistinguishable.

## Complete file

```lean
import Quarks.Up.Constants
import Quarks.Up.Anti
import ParticlePatterns.Composition
import ParticlePatterns.AntiParityDecide

/-!
# The up quark as a share of one whole standing wave, and the anti-up

HINT (msg_112, OPL-0108, 16 November 2026):
"I don't think it has the three patterns, just what is observed. That said, you might see the patterns if you take the fourier transform (or the equivalent for the internal space)."

HINT (msg_886): "Every part of a particles standing wave runs on the same clock because they're all at the same location in m3,1".

Start with the tagged whole and its waves. All seven spaces retain their own Form.
The angle between two spaces is not yet defined. Sine orthogonality is on one interval.
The dimensional unit in each share ratio is the corresponding space's action unit.
Requires the stated Forms, standing-wave axiom, A3, SA-8 and evidence rows.
Already proved: the per-space closures cited below. Exports here are the in-scope
readings of UP-V1 and UP-V2 and the conditional paired mode in upAnti.
No full seven-space verdict or all-flavour table is asserted.
G8: 41 general declarations followed by 29 substitutions or data-check declarations
(including one open endpoint). No separate numerical toy calculation.
The constants of a selected Form are parameters throughout the general calculations.

Premise and law register. DERIVED below means the indicated mathematics on the named
inputs. EL (P1–P6), CC (P01–P05), FL (P1–P6), SP (A1–A3, M1), EQ (P1–P6) denote
the UNTRACED physical selections in Quarks.Core.H. Statements directly on the library
functions quantify over that Form. They need no premise selecting a laboratory wave.
The physical readings are conditional on those selections. CU-P11's whole-turn
clause and C-LIFT carry the author's AXIOM status (msg_1047). Each use as a physical
premise is explicit. Mathematical domains such as positive period and finite energy
are the hypotheses of the cited target. EXPLANATION: source-target names preserve
the frozen formulas, including their quantifiers. For a type_of% declaration Lean
inserts the full type of the named theorem. No declaration below selects a Form.
-/

namespace QuarkUp
open Real Quarks Quarks.Up Quarks.Core Quarks.Core.Evidence
open CollapseFromObservation CollapseFromObservation.Trips CollapseFromObservation.Domain
open ParticlePatterns
open scoped BigOperators
noncomputable section

/-- §3.2. DERIVED on EL. Finite support in positive modes, L,v>0; summability for
the infinite readout. Arbitrary clock for additivity and free modal persistence. -/
theorem electric :
    Targets.Electric.signed_cosine_readout_goal ∧ Targets.Electric.signed_cosine_readout_finite_energy_goal ∧
    Targets.Electric.averaged_density_goal ∧ Targets.Electric.modal_additivity_goal ∧
    Targets.Electric.modal_persistence_goal ∧ Targets.Electric.probe_inverse_goal :=
  ⟨Electric.Closed.signed_cosine_readout_closed, Electric.Closed.signed_cosine_readout_finite_energy_closed,
   Electric.Closed.averaged_density_closed, Electric.Closed.modal_additivity_closed,
   Electric.Closed.modal_persistence_closed, Electric.Closed.probe_inverse_closed⟩

open Quarks.Core.Types.Electric in
/-- §§2.1–2.3. DERIVED on EL. Read a mode of any tagged whole holding an up share.
UNTRACED Form selection; hshare is the SA-8 preparation in units of s.
hS and hmem locate an arbitrary occupied positive mode. -/
theorem upReadout (α v L s : ℝ) (hL : H.EL_P1 L) (hv : 0 < v)
    (S : Finset ℕ) (hS : ∀ n ∈ S, 0 < n) (a b c d : ℕ → ℝ) (k : ℕ) (hmem : k ∈ S)
    (hshare : modalJ a b c d α v L k = (2/3)*s) :
    -2 * periodAverage v L (weightedCirculation S a b c d α v L k) = (2/3)*s := by
  rw [electric.1 α v L hL hv S hS a b c d k (hS k hmem), ite_eq_left hmem, hshare]
  ring

open Quarks.Core.Types.Electric in
/-- §3.3. DERIVED on EL. hf separates modes, hpos gives their domain, hJ reads
their shares. The wave energy is the integral on the actual interval at time τ. -/
theorem placement {ι : Type*} [Fintype ι] (α v L : ℝ) (hα : 0 ≤ α) (hL : 0 < L)
    (f : ι → ℕ) (hf : Function.Injective f) (hpos : ∀ i, 0 < f i)
    (a b c d : ℕ → ℝ) (j : ι → ℝ) (hJ : ∀ i, modalJ a b c d α v L (f i) = j i) (τ : ℝ) :
    (π*v/L) * ∑ i, (f i : ℝ) * |j i| ≤ Electric.waveEnergy (Finset.univ.image f) a b c d α v L τ := by
  classical
  have floor := Electric.Lemma.mode_floor_le_energy α v L hα hL (Finset.univ.image f)
    (by intro n hn; obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hn; exact hpos i) a b c d τ
  rw [Finset.sum_image (fun x _ y _ e => hf e)] at floor
  rw [Finset.mul_sum]
  convert floor using 1
  exact Finset.sum_congr rfl fun i _ => by rw [hJ]; unfold om; ring

/-- §§3.2–3.3. DERIVED on EL. Nonzero integer total, positive distinct modes.
The floor equality, circular witnesses and share interval retain their exact domains. -/
theorem minimum :
    Targets.Electric.least_energy_whole_goal ∧ Targets.Electric.circle_readings_goal ∧
    (type_of% (@Patterns.Analysis.Electric.electric_equality_case)) ∧
    (type_of% Electric.Lemma.share_range_iff) ∧ (type_of% Composition.fixed_action_image) :=
  ⟨Electric.Closed.least_energy_whole_closed, Electric.Closed.circle_readings_closed,
   @Patterns.Analysis.Electric.electric_equality_case, Electric.Lemma.share_range_iff, @Composition.fixed_action_image⟩

/-- §3.3/a4. Any two whole charge readings with linearly independent content rows.
IMPORT content coefficients, UNTRACED additive assignment, OBSERVED whole anchors
when applied to AN-8. det is the DERIVED nondegeneracy condition for this inverse. -/
theorem contentInverse (a b c d u v p n : ℝ) (hp : a*u+b*v=p) (hn : c*u+d*v=n)
    (det : a*d-b*c ≠ 0) :
    u = (d*p-b*n)/(a*d-b*c) ∧ v = (a*n-c*p)/(a*d-b*c) := by
  subst p; subst n
  constructor <;> apply (eq_div_iff det).2 <;> ring

/-- §3.3/a4, SA-8 route B. UNTRACED hAdd (H-ADD) and exhaustive indexing of hFamily,
IMPORT the DELTA-Q classified charges in hFamily. No share count is supplied. -/
theorem deltaInverse (N : ℕ) (u d : ℝ) (Q : ℕ → ℝ) (hAdd : H.H_ADD N u d Q)
    (hFamily : (Finset.range (N+1)).image Q = {2,1,0,-1}) :
    N = 3 ∧ u = 2/3 ∧ d = -1/3 ∧ 2*u+d=1 ∧ u+2*d=0 ∧ u-d=1 := by
  apply (Composition.real_delta_inverse N u d (by linarith [hAdd.1]) ?_).2
  rw [← hFamily]
  apply Finset.image_congr
  intro k hk
  rw [hAdd.2 k (by simpa using hk)]
  nlinarith [congrArg ((k : ℝ) * ·) hAdd.1]

/-- §3.4/a2/c2. DERIVED on the electric Form. hs is the positive unit, hTrip
is TRIP-PHASE (UNTRACED physical registration). hComplete is the reviewed CU-P11
whole-turn AXIOM. Only its forward clause is used for a complete product. -/
theorem admission (J s : ℝ) (hs : 0 < s) (R : TripRoutes)
    (hTrip : TripPhase s (2*π*J) R) (complete : Prop) (hComplete : H.CU_P11 complete J s) :
    (R.WaveExists ↔ WholeTurn s J) ∧ (Types.Electric.returnMultiplier J s = 1 ↔ ∃ m : ℤ, J = m*s) ∧
    (complete → ∃ m : ℤ, J = m*s) :=
  ⟨wave_exists_iff_wholeTurn hTrip, Electric.Lemma.return_one_iff J s hs,
    fun hc => (Electric.Lemma.return_one_iff J s hs).1 (hComplete hc)⟩

/-- §3.4/c9. DERIVED for every integer ratio m. Q-READ assigning m=1 physically
is UNTRACED. The biconditional concerns the entire divisibility test. -/
theorem unitRatio (m : ℤ) :
    (∀ u d : ℤ, WholeTurn 1 (((m*(2*u-d) : ℤ) : ℝ)/3) ↔ 3 ∣ u+d) ↔ ¬ 3 ∣ m := by
  have third (n : ℤ) : WholeTurn 1 ((n : ℝ)/3) ↔ 3 ∣ n := by
    rw [wholeTurn_iff one_ne_zero]
    constructor
    · rintro ⟨k,h⟩
      exact ⟨k, by exact_mod_cast (show (n : ℝ) = 3*k by linarith)⟩
    · rintro ⟨k,rfl⟩
      exact ⟨k, by push_cast; ring⟩
  simp only [third]
  constructor
  · intro h hm
    have := (h 1 0).1 (dvd_mul_of_dvd_left hm _)
    omega
  · intro hm u d
    rw [Int.prime_three.dvd_mul, or_iff_right hm]
    omega

/-- §3.4/c9. DERIVED on D-SPACE or on PRODUCT-RETURN for one preparation.
support is any admitted set. The six spectator phases must occur together there. -/
theorem jointSupport (support : Set (Fin 7 → ℝ)) (q : ℝ) :
    (∃ x ∈ support, x 0 = q ∧ DJoint (∏ i, turnFactor (x i))) ↔
    ∃ x ∈ support, x 0 = q ∧ ∏ i : Fin 6, turnFactor (x i.succ) = (turnFactor q)⁻¹ := by
  have condition (x : Fin 7 → ℝ) :
      DJoint (∏ i, turnFactor (x i)) ↔ ∏ i : Fin 6, turnFactor (x i.succ) = (turnFactor (x 0))⁻¹ := by
    change (∏ i, turnFactor (x i)) = 1 ↔ _
    rw [Fin.prod_univ_succ]
    have hz : turnFactor (x 0) ≠ 0 := Complex.exp_ne_zero _
    constructor
    · intro h
      rw [← one_mul (∏ i : Fin 6, _), ← inv_mul_cancel₀ hz, mul_assoc, h, mul_one]
    · intro h
      rw [h, mul_inv_cancel₀ hz]
  constructor <;> rintro ⟨x,hx,rfl,h⟩
  · exact ⟨x,hx,rfl,(condition x).mp h⟩
  · exact ⟨x,hx,rfl,(condition x).mpr h⟩

-- STOP: c9. Selecting the joint support or m from the observed thirds would put
-- SA-8's output into the Geometry. The same-preparation map and primitive cycle are needed.

/-- §3.5 and a6. DERIVED on CC. Finite band support, positive quadratic
coefficients for the directional cone. Separation is a free external parameter. -/
theorem colour :
    Targets.Colour.twisted_return_goal ∧ Targets.Colour.reflection_goal ∧
    Targets.Colour.directional_bound_goal ∧ Targets.Colour.free_separation_goal :=
  ⟨Colour.Closed.twisted_return_closed, Colour.Closed.reflection_closed,
   Colour.Closed.directional_bound_closed, Colour.Closed.free_separation_closed⟩

/-- §3.5. DERIVED on FL. Arbitrary indices, any occupied positive mode, supplied
drive on the port. The UNTRACED UP-N1 pairing is needed to name an index "up". -/
theorem flavour (ω A : ℝ) (u d : ℕ) :
    (u:ℝ)*ω*A - (d:ℝ)*ω*A = ((u:ℝ)-d)*ω*A ∧
    (type_of% Flavour.Lemma.every_index_every_reading) ∧
    Targets.Flavour.neighbour_overlap_goal ∧ Targets.Flavour.port_transfer_goal ∧
    Targets.Flavour.pure_mode_goal ∧ Targets.Flavour.alias_goal ∧ Targets.Flavour.transition_energy_goal :=
  ⟨by ring, Flavour.Lemma.every_index_every_reading, Flavour.Closed.neighbour_overlap_closed,
   Flavour.Closed.port_transfer_closed, Flavour.Closed.pure_mode_closed, Flavour.Closed.alias_closed,
   Flavour.Closed.transition_energy_closed⟩

open Quarks.Core.Types.Spin in
/-- §3.5/a2/c2. DERIVED on SP. C-LIFT (hLift) is the whole-packet AXIOM.
The right-return hypothesis in the whole-wave theorem is SP-A2. -/
theorem spin (complete : Prop) (Q s : ℝ) (hs : 0 < s) (hLift : H.C_LIFT complete Q s) :
    (complete → ∃ n : ℕ, 0 < n ∧ Q = n*s) ∧ (type_of% Spin.Lemma.scale_readings) ∧
    (type_of% Spin.Lemma.whole_wave_no_separate_up_spin) ∧ Targets.Spin.scalar_store_goal :=
  ⟨fun hc => (Spin.Lemma.packet_return Q s hs).1 (hLift hc), Spin.Lemma.scale_readings,
   Spin.Lemma.whole_wave_no_separate_up_spin, Spin.Closed.scalar_store_closed⟩

-- STOP: A5. Assigning an independent sixth-turn phase to an up share selects a spin
-- comparison absent from the whole-wave data.

/-- §3.7. DERIVED for every finite modal support on EQ. The gradient decoder and
EC-canonical (the four rate hypotheses) are IMPORT for the physical response.
The neutral clause never divides by total circulation. -/
theorem receiver :
    Targets.ChargeCoupling.force_split_goal ∧ Targets.ChargeCoupling.neutral_goal ∧
    Targets.ChargeCoupling.share_persistence_goal ∧ (type_of% ChargeCoupling.Lemma.canonical_mode_rate) :=
  ⟨ChargeCoupling.Closed.force_split, ChargeCoupling.Closed.neutral,
   ChargeCoupling.Closed.share_persistence, ChargeCoupling.Lemma.canonical_mode_rate⟩

/-- §3.8. OBSERVED hQ (OC-1 reported whole charges); IMPORT hClass (BNC-E01
classification). DERIVED residual on every registered tag, including repeated
or independently indexed selections of any finite size. -/
theorem residual {ι : Type*} (tag : ι → Types.Common.Whole) (q I B S C B' : ι → ℤ)
    (hQ : ∀ i, q i = Row.rosterQ (tag i))
    (hClass : ∀ i, (I i,B i,S i,C i,B' i) =
      (Row.roster2I3 (tag i),Row.rosterB (tag i),Row.rosterS (tag i),Row.rosterC (tag i),Row.rosterBp (tag i))) :
    ∀ i, 2*q i-I i-B i-S i-C i-B' i=0 := by
  intro i
  have cls := hClass i
  simp only [Prod.mk.injEq] at cls
  obtain ⟨hi,hb,hs,hc,hb'⟩ := cls
  simpa only [hQ,hi,hb,hs,hc,hb'] using Wholes.Closed.roster_residual (tag i)

/-- §3.8. DERIVED for arbitrary multiplicities on the IMPORT BN-E15 dictionary.
The four coefficients are actual inputs through hDict. -/
theorem triality (u bu d bd : ℚ) (hDict : H.BN_E15 u bu d bd) (p n a b : ℕ) :
    let Q := ((p:ℚ)-a)*u + ((n:ℚ)-b)*d
    let B := ((p:ℚ)-a)*bu + ((n:ℚ)-b)*bd
    Q+B=(p:ℚ)-a ∧ ((∃ k : ℤ, Q=k) ↔ ∃ k : ℤ, B=k) ∧
    Complex.exp (2*π*Complex.I*(Q:ℂ)) = Complex.exp (-(2*π*Complex.I*(B:ℂ))) := by
  obtain ⟨rfl,rfl,rfl,rfl⟩ := hDict
  dsimp only
  convert Wholes.Closed.triality p n a b using 1 <;> push_cast <;> ring_nf

/-- §3.8/a6. OBSERVED BN-P05 only for covered events; hCount is OPL-0102
(UNTRACED) for an admitted outcome. hOrder is the IMPORT evaluated ordering.
hEnergy is OP-02's complete energy account (IMPORT); hPos and hp are its energy domain.
hs and ha specify the parent and the admitted outcome. -/
theorem endpoint (n : ℕ) (B : Fin n → ℤ) (E K : Fin n → ℝ) (Ep : ℝ)
    (sign : ℤ) (hs : sign=1 ∨ sign= -1) (hp : 0<Ep) (hOrder : H.TAB_ordering B E Ep)
    (hPos : ∀ i, 0≤E i ∧ 0≤K i) (admitted : Prop) (ha : admitted)
    (hCount : H.OPL_0102 admitted sign (∑ i, B i)) (hEnergy : ∑ i, (E i+K i)=Ep) :
    ∃ i, B i=sign ∧ E i=Ep ∧ K i=0 ∧ ∀ j, j≠i → B j=0 ∧ E j=0 ∧ K j=0 :=
  Wholes.Lemma.signed_endpoint n B E K Ep sign hs hp hOrder hPos (hCount ha).symm hEnergy

/-- a7. DERIVED for any family of permitted branches and any conserved total.
hConserve is A3 (AXIOM; per-outcome formalization UNTRACED), hOccurs is
ROLLS-OCCUR at the input `before` (UNTRACED), hRoll and hq locate the branch and conserved reading.
This is ConservationAxiom.collapse_keeps_of_conservation with the total explicit. -/
theorem branchTotals {X Q B V : Type*} (total : Q → X → V) (conserved : Q → Prop)
    (occurs roll : X → X → Prop) (before : X) (after : B → X)
    (hConserve : ∀ q, conserved q → ∀ x y, occurs x y → total q y = total q x)
    (hOccurs : ∀ y, roll before y → occurs before y) (hRoll : ∀ b, roll before (after b))
    (q : Q) (hq : conserved q) (b : B) : total q (after b) = total q before :=
  hConserve q hq _ _ (hOccurs _ (hRoll b))


/-- c6. DERIVED integer partitions. hs excludes zero entries. q and C are arbitrary.
For positive and negative submultisets the common excess k costs exactly 2k. -/
theorem capacity (s : Multiset ℤ) (hs : 0 ∉ s) (q C : ℤ) :
    let p := s.filter (0 < ·)
    let n := s.filter (· < 0)
    p + n = s ∧ ((s.sum = q ∧ (s.map abs).sum ≤ C) ↔
      ∃ k : ℤ, 0 ≤ k ∧ |q| + 2*k ≤ C ∧ p.sum = max q 0 + k ∧ n.sum = min q 0 - k) := by
  intro p n
  have split : p + n = s := by
    convert Multiset.filter_add_not (0 < ·) s using 2
    apply Multiset.filter_congr
    intro z hz
    have : z ≠ 0 := fun e => hs (e ▸ hz)
    omega
  have hp : ∀ z ∈ p, 0 < z := fun _ hz => Multiset.of_mem_filter hz
  have hn : ∀ z ∈ n, z < 0 := fun _ hz => Multiset.of_mem_filter (p := (· < (0 : ℤ))) hz
  have ep : p.map abs = p := (Multiset.map_congr rfl fun z hz =>
    abs_of_pos (hp z hz)).trans (Multiset.map_id' p)
  have en : n.map abs = n.map (- ·) := Multiset.map_congr rfl fun z hz => abs_of_neg (hn z hz)
  have minus : (n.map (- ·)).sum = -n.sum := by simpa using (Multiset.sum_map_neg (m := n) (f := id))
  have pos := Multiset.sum_nonneg fun z hz => (hp z hz).le
  have neg : n.sum ≤ 0 := by
    have h := Multiset.sum_nonneg (s := n.map abs) (fun z hz => by
      obtain ⟨w, _, rfl⟩ := Multiset.mem_map.mp hz; exact abs_nonneg w)
    simpa [en, minus] using h
  have ha : (s.map abs).sum = p.sum - n.sum := by
    rw [← split, Multiset.map_add, Multiset.sum_add, ep, en, minus, sub_eq_add_neg]
  have ht : s.sum = p.sum + n.sum := by rw [← split, Multiset.sum_add]
  refine ⟨split, ?_⟩
  rw [ht, ha, abs_eq_max_neg]
  constructor
  · rintro ⟨he, hc⟩
    exact ⟨min p.sum (-n.sum), by omega, by omega, by omega, by omega⟩
  · rintro ⟨k, hk, hc, h₁, h₂⟩
    constructor <;> omega

/-- c6. DERIVED sharp charged-count criterion. IMPORT evaluated per-product energy
when applied to charged pions. hε states positivity in the units of the budget E.
p,n count positive and negative unit charges. All neutral energy may be left over. -/
theorem countBound (q : ℤ) (m : ℕ) (E ε : ℝ) (hε : 0 < ε) :
    (∃ p n : ℕ, (p:ℤ)-n=q ∧ p+n=m ∧ (m:ℝ)*ε≤E) ↔
      (m:ℤ)≤⌊E/ε⌋ ∧ ∃ k : ℕ, m=q.natAbs+2*k := by
  have budget : (m:ℝ)*ε≤E ↔ (m:ℤ)≤⌊E/ε⌋ := by rw [Int.le_floor, le_div_iff₀ hε]; norm_cast
  simp only [budget]
  constructor
  · rintro ⟨p,n,hq,hm,hE⟩
    exact ⟨hE, min p n, by cases q <;> simp_all <;> omega⟩
  · rintro ⟨hE,k,hm⟩
    exact ⟨q.toNat+k, (-q).toNat+k, by omega, by cases q <;> simp_all <;> omega, hE⟩

open Quarks.Up.Constants Quarks.Up.Targets.Constants

/-- Coordinates for specified positive anchors in the registered units. The row names
are slots in the frozen linear map. Inputs are log values, so no positivity restriction
or physical identification is hidden in a call to Real.log. -/
def anchorData (wd : Data) (k s g : ℝ) : Data :=
  { wd with anchor := fun | .oil => k+s | .voltage => -k | .torsion => g }

/-- §3.9/c5. DERIVED re-expression of three anchor equations. Historical forward
rows are IMPORT (HIST reductions) only when used as instrument laws. -/
theorem anchorCoordinates (wd : Data) (k s g : ℝ) (θ : Theta) :
    AgreesOn historicalRows (anchorData wd k s g) θ ↔
      θ.c .κQ=k ∧ θ.c .sQ=s ∧ θ.c .G=g := by
  obtain ⟨ho,hv,ht⟩ := Constants.Lemma.oil_voltage_torsion θ
  constructor
  · intro h
    have a := h (.anchor .oil) (Constants.Lemma.anchor_mem .oil)
    have b := h (.anchor .voltage) (Constants.Lemma.anchor_mem .voltage)
    have c := h (.anchor .torsion) (Constants.Lemma.anchor_mem .torsion)
    change Obs.anchor .oil θ = k+s at a
    change Obs.anchor .voltage θ = -k at b
    change Obs.anchor .torsion θ = g at c
    exact ⟨by linarith, by linarith, ht.symm.trans c⟩
  · rintro ⟨hk,hs,hg⟩ r hr
    rcases hr with h | h | h <;> subst r
    · exact ho.trans (congrArg₂ (· + ·) hk hs)
    · exact hv.trans (congrArg Neg.neg hk)
    · exact ht.trans hg

/-- §3.9/c5. DERIVED on the 27-coordinate evidence model (UNTRACED Form choices).
For arbitrary data the common spacing condition characterizes feasibility.
Every agreeing point has the indicated partners. The 24 candidate values identify
all coordinates together with the anchors. -/
theorem constants (d : Data) :
    (type_of% (Constants.Lemma.window_projection d)) ∧
    (∀ x ∈ historicalConstants, fixed_by_goal d historicalRows x) ∧
    (∀ x ∉ historicalConstants, unfixed_goal d x) ∧ full_rank_goal d :=
  ⟨Constants.Lemma.window_projection d, Constants.Closed.baseline.2.1 d,
   Constants.Lemma.strong_freedom d, Constants.ForAll.full_rank d⟩

/-- §3.9. DERIVED smallest fixing set for every data set, over every subset
of the registered inventory. The equivalence includes empty agreement sets. -/
theorem smallest (d : Data) (J : Set Reading) (x : Const) :
    identifiesValue d J (fun θ => θ.c x) ↔
      ((∃ θ, AgreesOn (selectedRows J) d θ) → ∀ r, inverseRow x r ≠ 0 → r ∈ J) := by
  constructor
  · rintro fixed ⟨θ,hθ⟩ r hx
    by_contra hr
    have keep : AgreesOn (selectedRows J) d (partner θ r) := by
      intro k hk
      apply (Constants.Lemma.kept _ _ _ _ ?_).2 (hθ k hk)
      rintro a rfl ha
      exact hr (ha ▸ hk)
    apply (Constants.Lemma.probe_diff θ r x).2 hx
    apply fixed _ _ keep hθ
    intro o ho
    have hne : candidateIndex o ≠ r := fun he => hr (he ▸ ho)
    simp [← Constants.Lemma.read_candidate, Constants.Lemma.partner_reading, hne]
  · intro support θ θ' h h' hc
    apply Constants.Lemma.support_suffices
    intro r hr
    have hm := support ⟨θ,h⟩ r hr
    rcases Constants.Lemma.reading_cases r with ⟨a,rfl⟩ | ⟨o,rfl⟩
    · simp only [Constants.Lemma.read_anchor]
      exact (h (.anchor a) hm).trans (h' (.anchor a) hm).symm
    · simpa only [Constants.Lemma.read_candidate] using hc o hm

/-- a3. DERIVED κ from h and e if hCal (CU-P02/P13, IMPORT) identifies e=κs.
Both SI defining constants are exact. hpos is the positive action domain. -/
theorem calibration (s h e κ : ℝ) (hpos : 0 < s) (hCal : H.CU_P02_P13 s h e κ) :
    s = h/(2*π) ∧ κ = e/s := ⟨hCal.1, (eq_div_iff hpos.ne').2 hCal.2.symm⟩

/-- CODATA 2022 evaluated G, (central value, standard uncertainty), m³ kg⁻¹ s⁻²
(IMPORT). K-Q.6/GRN-31 fixes s_Q = ħ, exact by the standing-wave AXIOM and the SI
definition of h. QS-10B fixes a separate historical reduction in erg s. -/
def codataG : ℚ × ℚ := (6.67430e-11, 0.00015e-11)
def registryAction : ℝ := 6.62607015e-27 / (2*π) -- erg s, exact

/-- ANTI-P2's plane embedding, bilinear circulation and energy, and Hermitian energy.
These are the formulas in AntiParityDecide.lean, including in builds predating
the continued-clock declarations. a multiplies displacement and b multiplies velocity. -/
def continuedPlane (a : ℂ) (X : ℝ × ℝ) : ℂ × ℂ := (a*X.1,a*X.2)
def signedJ (μ : ℝ) (X V : ℂ × ℂ) : ℂ := μ*(X.1*V.2-X.2*V.1)
def signedE (μ : ℝ) (ω : ℂ) (X V : ℂ × ℂ) : ℂ :=
  μ/2*(V.1^2+V.2^2+ω^2*(X.1^2+X.2^2))
def sizeE (μ ω : ℝ) (X V : ℂ × ℂ) : ℝ :=
  μ/2*(V.1.normSq+V.2.normSq+ω^2*(X.1.normSq+X.2.normSq))

/-- §3.10/a5. DERIVED on the UNTRACED AS-P03–P09 maps and the specified decoders.
AS-P11 is needed to identify a physical partner. On reading 5 the old readings
factor through the projection. The extra coordinate can take any value. -/
theorem reversals (μ ω : ℝ) (X V : ℝ × ℝ) :
    let J := Types.Electric.modeJ μ X V
    let E := Types.Electric.modeE μ ω X V
    let xi := continuedPlane Complex.I X
    let vi := continuedPlane Complex.I V
    let v := continuedPlane 1 V
    (type_of% (Reversal.electric_mode (X,V) μ ω)) ∧
    (signedJ μ xi vi = -(J:ℂ) ∧ signedE μ ω xi vi = -(E:ℂ)) ∧
    (signedJ μ xi v = Complex.I*J ∧ signedE μ (-Complex.I*ω) xi v = (E:ℂ)) ∧
    (signedJ μ xi vi = -(J:ℂ) ∧ sizeE μ ω xi vi = E) ∧
    (∀ y : ℝ, (Reversal.circulation μ ∘ Prod.fst) (Reversal.electricD (X,V), -y) = -J ∧
      (Reversal.electricEnergy μ ω ∘ Prod.fst) (Reversal.electricD (X,V), -y) = E) ∧
    Targets.Anti.involution_goal ∧ Targets.Anti.reversal_readings_goal := by
  dsimp only
  have active := Reversal.electric_mode (X,V) μ ω
  refine ⟨active, ⟨?_,?_⟩, ⟨?_,?_⟩, ⟨?_,?_⟩, fun _ => ⟨active.1,active.2.1⟩,
    Anti.Closed.involution, Anti.Closed.reversal_readings⟩
  all_goals
    simp [signedJ,signedE,sizeE,continuedPlane,Types.Electric.modeJ,Types.Electric.modeE,
      Types.Electric.eps,Types.Electric.nsq,Complex.normSq_ofReal,mul_pow,Complex.I_sq]
  all_goals ring_nf
  all_goals simp [Complex.I_sq]

-- STOP: Reading 6 would add an independent direction to the approved Geometry.
-- STOP: Identifying a physical decoder requires a registered clock, charge and energy
-- on the same tagged pair. The common output of readings 1, 4 and 5 does not select one.

/-- §3.4. DERIVED on D-SPACE for any same-site history, with hElectric identifying
its distinguished electric coordinate (UNTRACED Q-READ identification). -/
theorem spaceTest (x : Fin 7 → ℝ) (q : ℝ) (hElectric : x 0=q) :
    DSpace (fun i => turnFactor (x i)) ↔
      (∃ m : ℤ, q=m) ∧ ∀ i : Fin 6, turnFactor (x i.succ)=1 := by
  subst q
  exact ⟨fun h => ⟨(turnFactor_eq_one_iff _).mp (h 0), fun i => h i.succ⟩,
    fun ⟨h,r⟩ => Fin.cases ((turnFactor_eq_one_iff _).mpr h) r⟩

/-- §§2.4,2.8. OBSERVED hWindow is the accepted charge window of each event
(Lee et al. 2002, Fig. 7 and Table II). IMPORT the calibrated drop charge.
hSep locates a tested charge class outside that window. -/
theorem freeSearch {ι : Type*} (r : ι → ℝ) (window target : Set ℝ)
    (hWindow : ∀ i, r i ∈ window) (hSep : Disjoint window target) :
    ¬ ∃ i, r i ∈ target := fun ⟨i,hi⟩ => Set.disjoint_left.mp hSep (hWindow i) hi

/-- §3.2. DERIVED on EL. Resolve an arbitrary list of prepared circles, including
unoccupied modes. hS and hk are the positive-mode domain. -/
theorem prepared (P : List (ℕ × ℝ × ℝ)) (S : Finset ℕ) (hS : ∀ i ∈ S, 0 < i)
    (k : ℕ) (hk : 0 < k) :
    type_of% (Electric.Lemma.readout_model (Types.Electric.prepData P) S hS k hk) :=
  Electric.Lemma.readout_model _ S hS k hk

/-- §3.3. DERIVED for every positive injective placement and every subset of
its labels. The k lowest positive indices have doubled sum k(k+1). -/
theorem ranks : type_of% @Electric.Lemma.placement_sum_ge := @Electric.Lemma.placement_sum_ge

/-- §3.5. DERIVED on the SP doublet for arbitrary complex axial amplitude. -/
theorem axial (z : ℂ) :
    Types.Spin.action ![z,0]=z.normSq ∧ Types.Spin.Sz ![z,0]=z.normSq/2 ∧
    Types.Spin.Sx ![z,0]=0 ∧ Types.Spin.Sy ![z,0]=0 := by
  simp [Types.Spin.action, Types.Spin.Sz, Types.Spin.Sx, Types.Spin.Sy]

open Quarks.Core.Types.Spin in
/-- §3.5. DERIVED on SP-M1. h₀,h₁ compare the two diagonal factors at any turn. -/
theorem diagonal (θ : ℝ) (e : ℂ) (h₀ : Complex.exp (-(θ/2:ℝ)*Complex.I)=e)
    (h₁ : Complex.exp ((θ/2:ℝ)*Complex.I)=e) (b : Doublet) : turn θ b = scale e b := by
  funext i
  fin_cases i
  · change _ * b 0 = e * b 0
    rw [h₀]
  · change _ * b 1 = e * b 1
    rw [h₁]

/-- §3.5. DERIVED for arbitrary degrees and scale on the SP spectrum. -/
theorem frequencyGap (Ω : ℝ) (l k : ℕ) : Types.Spin.freq Ω l - Types.Spin.freq Ω k =
    (√((l:ℝ)*(l+2))-√((k:ℝ)*(k+2)))*Ω := by unfold Types.Spin.freq; ring

/-- §3.10. DERIVED on active sign reversal. Every redistribution of the two
specified entries has the opposite total, for arbitrary original entries. -/
theorem reverseShift (a b c δ : ℝ) : -(a+δ) = -a-δ ∧ -(c-δ) = -c+δ ∧
    (-a-δ)+(-b)+(-c+δ) = -(a+b+c) := by constructor <;> [ring; constructor <;> ring]

/-- §3.7. Exact enclosure for any solution of the specified pulse. DERIVED
conditional on the mathematical trajectory certificate hCert. -/
theorem pulseFromCertificate (hCert : Pilot.Leaf.MA.pulse_approx) :
    Targets.ChargeCoupling.pulse_endpoint_goal := ChargeCoupling.Split.pulse_endpoint hCert


/-- §3.3. DERIVED on EL. Any admitted total persists after any zero-sum change of
modal circulations. The scaled range in minimum supplies the realization at a
specified action budget. -/
theorem redistribution {ι : Type*} [Fintype ι] (J δ : ι → ℝ) (s : ℝ)
    (zero : ∑ i, δ i = 0) (admitted : Types.Electric.returnMultiplier (∑ i, J i) s=1) :
    ∑ i, (J i+δ i) = ∑ i, J i ∧ Types.Electric.returnMultiplier (∑ i, (J i+δ i)) s=1 := by
  simp only [Finset.sum_add_distrib,zero,add_zero,admitted,and_self]

/-- §3.5. DERIVED for every finite subdivision, every pair of distinct labels,
and any nonconstant separate reading. With read=Sz this is the up-spin obstruction.
hvar is mathematical nonconstancy, not a physical selection. -/
theorem noPartReading {ι : Type*} [Fintype ι] [DecidableEq ι] {V : Type*} [AddCommGroup V]
    {A W : Type*} (wave : V → W) (read : V → A) (b : V) (i j : ι) (hij : i≠j)
    (hvar : ∃ x y, read x ≠ read y) :
    ¬ ∃ G : W → A, ∀ u : ι → V, ∑ k, u k = b → G (wave b) = read (u i) := by
  rintro ⟨G,h⟩
  have every (x : V) : G (wave b)=read x := by
    let u (k : ι) := (if i=k then x else 0)+(if j=k then b-x else 0)
    have total : ∑ k, u k=b := by simp [u,Finset.sum_add_distrib]
    simpa [u,Ne.symm hij] using h u total
  obtain ⟨x,y,ne⟩ := hvar
  exact ne ((every x).symm.trans (every y))

/-- §3.5. DERIVED on SP. At equal coherent amplitude the separate sum for
N positive parts is the whole reading divided by N, for each quadratic reading. -/
theorem coherent (N : ℕ) (hN : 0<N) (b : Types.Spin.Doublet) :
    ∀ F ∈ [Types.Spin.action, Types.Spin.Sx, Types.Spin.Sy, Types.Spin.Sz],
      (N:ℝ)*F (Types.Spin.scale (((1:ℝ)/N):ℂ) b)=F b/N := by
  intro F hF
  have ⟨a,x,y,z⟩ := Spin.Lemma.scale_readings ((1:ℝ)/N) b
  push_cast at a x y z ⊢
  have nz : (N:ℝ)≠0 := by exact_mod_cast hN.ne'
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hF
  rcases hF with rfl|rfl|rfl|rfl <;> simp only [a,x,y,z] <;> field_simp

/-- §3.7. UNTRACED EQP1–P5 coupling; IMPORT gradient identification hRead
for a physical receiver. Applies to every gain and receiver coordinate. -/
theorem response (K η z : ℝ) (F : ℝ → ℝ) (hRead : ∀ j, F j = Types.ChargeCoupling.force K j η z)
    (S : Finset ℕ) (J : ℕ → ℝ) :
    F (∑ i ∈ S,J i) = ∑ i ∈ S,F (J i) ∧ F 0=0 ∧
    ((∑ i ∈ S,J i) ≠ 0 → ∀ n, F (J n)=J n/(∑ i ∈ S,J i)*F (∑ i ∈ S,J i)) := by
  simp only [hRead]
  have h := (receiver.1 K η z S J).2.2.2
  exact ⟨h.1,(receiver.2.1 K η z).2,h.2⟩

/-- §§3.3,3.10. DERIVED on EL for any finite number of coherent amplitudes
in one mode. The double sums retain every ordered cross term. -/
theorem sameMode {ι : Type*} (S : Finset ι) (μ ω : ℝ) (X V : ι → ℝ × ℝ) :
    Types.Electric.modeJ μ (∑ i ∈ S,X i) (∑ i ∈ S,V i) =
      μ*∑ i ∈ S, ∑ j ∈ S, ((X i).1*(V j).2-(X i).2*(V j).1) ∧
    Types.Electric.modeE μ ω (∑ i ∈ S,X i) (∑ i ∈ S,V i) =
      μ/2*(∑ i ∈ S, ∑ j ∈ S, ((V i).1*(V j).1+(V i).2*(V j).2))+
      μ/2*ω^2*(∑ i ∈ S, ∑ j ∈ S, ((X i).1*(X j).1+(X i).2*(X j).2)) := by
  simp only [Types.Electric.modeJ,Types.Electric.modeE,Types.Electric.eps,Types.Electric.nsq,
    Prod.fst_sum,Prod.snd_sum, sq, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, ← Finset.sum_mul, true_and]
  ring

/-- §§2.4–2.5/a6. DERIVED on CC-P01–P03 for any finite family of separately
prepared free colour waves. R is arbitrary. The Form has no separation variable. -/
theorem freeColour {ι : Type*} (S : Finset ι) (M ν : ι → ℝ) (bands : ι → Finset ℤ)
    (a : ι → ℤ → ℂ) (R : ℝ) :
    HasDerivAt (fun _ : ℝ => ∑ i ∈ S, Types.Colour.waveE (M i) (ν i) (bands i) (a i)) 0 R :=
  hasDerivAt_const _ _

/-- §§3.2–3.5, 3.10, c7. DERIVED on the stated preparation. hRead is UNTRACED
AS-P03 (charge decoder); hPartner is UNTRACED AS-P11. hUp is the SA-8
assignment of this mode to the prepared whole. hLabel is UNTRACED UP-N1. -/
theorem upAnti (μ ω κ s : ℝ) (X V Xbar Vbar : ℝ × ℝ) (q qbar : ℝ)
    (hUp : Types.Electric.modeJ μ X V = (2/3)*s)
    (hRead : q=κ*Types.Electric.modeJ μ X V ∧ qbar=κ*Types.Electric.modeJ μ Xbar Vbar)
    (hPartner : (Xbar,Vbar)=Reversal.electricD (X,V))
    (band : ℕ → ℤ) (index : Bool → ℕ) (line antiLine : ℝ) (hLabel : H.UP_N1 band index line antiLine) :
    Types.Electric.modeJ μ Xbar Vbar = -(2/3)*s ∧ qbar= -q ∧
    Types.Electric.modeE μ ω Xbar Vbar = Types.Electric.modeE μ ω X V ∧
    line = 1/3 ∧ antiLine = -1/3 ∧ index true=1 := by
  obtain ⟨j,e,_⟩ := (reversals μ ω X V).1
  rw [← hPartner] at j e
  change Types.Electric.modeJ μ Xbar Vbar = -Types.Electric.modeJ μ X V at j
  obtain ⟨_,hu,_,hl,ha⟩ := hLabel
  exact ⟨by rw [j,hUp]; ring, by rw [hRead.1,hRead.2,j]; ring, e, hl, by rw [ha,hl]; ring, hu⟩

/-- §3.3. DERIVED composition of placements on disjoint electric intervals.
Each independent minimum is attained, and the total has their sum as its minimum. -/
theorem disjointMinimum (p n : List ℝ) (a b : ℝ) (hp : Targets.Electric.least_energy_goal p a)
    (hn : Targets.Electric.least_energy_goal n b) :
    (∀ (f : Fin p.length → ℕ) (g : Fin n.length → ℕ), Function.Injective f → (∀ i, 1 ≤ f i) → Function.Injective g → (∀ i, 1 ≤ g i) →
      a+b ≤ (∑ i, (f i:ℝ)*|p.get i|)+(∑ i, (g i:ℝ)*|n.get i|)) ∧
    ∃ (f : Fin p.length → ℕ) (g : Fin n.length → ℕ), Function.Injective f ∧ (∀ i, 1 ≤ f i) ∧
      Function.Injective g ∧ (∀ i, 1 ≤ g i) ∧ (∑ i, (f i:ℝ)*|p.get i|)+(∑ i, (g i:ℝ)*|n.get i|)=a+b := by
  obtain ⟨f,hf,h₁,ef⟩ := hp.2
  obtain ⟨g,hg,h₂,eg⟩ := hn.2
  exact ⟨fun f g injf posf injg posg => add_le_add (hp.1 f injf posf) (hn.1 g injg posg),
    f,g,hf,h₁,hg,h₂,congrArg₂ (·+·) ef eg⟩

/-! ## Instances and data checks -/

/-- Instance of `contentInverse`. SA-8 route A: hContents IMPORT (uud, udd);
hTags OBSERVED (AN-8). The result is DERIVED on both. -/
theorem nucleons (u d p n : ℝ) (hContents : 2*u+d=p ∧ u+2*d=n) (hTags : p=1 ∧ n=0) :
    u=2/3 ∧ d= -1/3 := by
  obtain ⟨rfl,rfl⟩ := hTags
  convert contentInverse 2 1 1 2 u d 1 0 (by linarith [hContents.1])
    (by linarith [hContents.2]) (by norm_num) using 1 <;> norm_num

/-- Instance of `minimum`. DERIVED on EL and the specified preparation. -/
theorem thirds_proton : Targets.Electric.thirds_proton_goal := by
  intro τ
  have ⟨a,b⟩ := minimum.2.1 1 one_pos (2/3) 0 τ
  have ⟨c,d⟩ := minimum.2.1 2 two_pos (2/3) (π/2) τ
  have ⟨e,f⟩ := minimum.2.1 3 three_pos (-1/3) π τ
  simp only [Nat.cast_one, Nat.cast_ofNat] at b d f
  dsimp only
  rw [a,b,c,d,e,f]
  norm_num

-- Each conjunct evaluates the same transform and the filter for the addressed mode.
local macro "read_spectra" : tactic => `(tactic|
  (dsimp only
   repeat' constructor
   all_goals rw [prepared _ _ (by decide) _ (by decide)]
   all_goals norm_num
   all_goals exact Electric.Lemma.prep_single _ _ (by decide) _ _ rfl))

/-- Instance of `prepared`. EL, three specified alternatives for one proton. -/
theorem proton_spectra : Targets.Electric.proton_spectra_goal := by
  unfold Targets.Electric.proton_spectra_goal
  read_spectra

/-- Instance of `prepared`. EL, neutron, Δ⁺⁺ and antiproton preparation data. -/
theorem wholes_spectra : Targets.Electric.wholes_spectra_goal := by
  unfold Targets.Electric.wholes_spectra_goal
  read_spectra

/-- Instance of `ranks`. DERIVED on EL, for the seven specified share lists
in units ω₁s*. The vectors are attaining placements. -/
theorem least_energies : Targets.Electric.least_energies_goal := by
  unfold Targets.Electric.least_energies_goal Targets.Electric.least_energy_goal
  refine ⟨⟨fun f hf h => ?_, ![1,2,3], by decide, by decide, ?_⟩,
    ⟨fun f hf h => ?_, ![1,2], by decide, by decide, ?_⟩,
    ⟨fun f hf h => ?_, ![1], by decide, by decide, ?_⟩,
    ⟨fun f hf h => ?_, ![1,2,3], by decide, by decide, ?_⟩,
    ⟨fun f hf h => ?_, ![1,2], by decide, by decide, ?_⟩,
    ⟨fun f hf h => ?_, ![1,2,3], by decide, by decide, ?_⟩,
    ⟨fun f hf h => ?_, ![1,2,4,3,5,6], by decide, by decide, ?_⟩⟩
  all_goals try (solve | simp [Fin.sum_univ_succ]; norm_num | simp)
  all_goals
    have all := ranks f hf h Finset.univ
    try (solve | simpa using h 0)
  case refine_1 =>
    have add := ranks f hf h {0,1}
    simp [Fin.sum_univ_succ] at all add ⊢
    norm_num [abs_of_pos,abs_of_neg] at all add ⊢
    linarith
  case refine_13 =>
    have add := ranks f hf h {0,1,3}
    simp [Fin.sum_univ_succ] at all add ⊢
    norm_num [abs_of_pos,abs_of_neg] at all add ⊢
    linarith
  all_goals
    have add : (1:ℝ) ≤ f 0 := by exact_mod_cast h 0
    simp [Fin.sum_univ_succ] at all ⊢
    norm_num [abs_of_pos,abs_of_neg] at all ⊢
    linarith

/-- Instance of `Electric.Lemma.return_one_iff`. DERIVED on SA-8's signed
preparation and the unit convention; the two complex values are exact. -/
theorem separated_return : Targets.Electric.separated_return_goal := by
  obtain ⟨a,_,b,_,_⟩ := Electric.Closed.separated_return_closed
  refine ⟨a, ?_, b, ?_, (Electric.Lemma.return_one_iff 1 1 one_pos).2 ⟨1,by norm_num⟩⟩
  all_goals
    intro h
    obtain ⟨m,hm⟩ := (Electric.Lemma.return_one_iff _ 1 one_pos).1 h
    have eq : (3:ℤ)*m=2 ∨ (3:ℤ)*m= -2 := by
      first | left; exact_mod_cast (show (3:ℝ)*m=2 by linarith)
            | right; exact_mod_cast (show (3:ℝ)*m= -2 by linarith)
    omega

/-- Instance of `Electric.Lemma.return_one_iff`. hReturn is CU-P11 (AXIOM).
Nonintegrality excludes the complete product for any unit and circulation. -/
theorem fractional_product_excluded (complete : Prop) (J s : ℝ) (hReturn : H.CU_P11 complete J s) :
    Targets.Electric.fractional_product_excluded_goal complete J s :=
  fun hs _ hn hc => hn ((Electric.Lemma.return_one_iff J s hs).1 (hReturn hc))

section
open Quarks.Core.Types.Colour Quarks.Up.Colour
/-- Instance of `Colour.Lemma.k_line_wave`. CC, k=3; phases from the preparation. -/
theorem three_line : Targets.Colour.three_line_goal := by
  obtain ⟨lines,e,j,_⟩ := Colour.Lemma.k_line_wave 3 (by decide)
  rw [show kLines 3 = {0,1,2} by decide] at lines e j
  have E (b) (hb : b ∈ ({0,1,2} : Finset ℤ)) :
      lineE 1 2 b (threeLine b) = lineE 1 2 b (kLine 3 b) := by
    unfold lineE; rw [Colour.Lemma.three_line_moduli b hb]
  have J (b) (hb : b ∈ ({0,1,2} : Finset ℤ)) :
      lineJ 1 2 b (threeLine b) = lineJ 1 2 b (kLine 3 b) := by
    unfold lineJ; rw [Colour.Lemma.three_line_moduli b hb]
  have j' := (Finset.sum_congr rfl J).trans j
  refine ⟨?_, (Finset.sum_congr rfl E).trans e, j', by norm_num [trialUnit], ?_⟩
  · intro b hb
    change lineE _ _ _ (threeLine _) = _ ∧ lineJ _ _ _ (threeLine _) = _ ∧ lineJ _ _ _ (threeLine _) / _ = _
    rw [E b hb, J b hb]
    have values := lines b hb
    norm_num at values
    exact values
  · change waveJ _ _ _ threeLine / trialUnit 1 2 = 1
    rw [show waveJ 1 2 {0,1,2} threeLine = 1/4 from j']
    norm_num [trialUnit]

/-- Instance of `Colour.Lemma.occupied_zero_band`. CC, matched reflected bands. -/
theorem occupied_zero : Targets.Colour.occupied_zero_goal := by
  let z : ℂ := ((1 / (√24 * (1/2)) : ℝ) : ℂ)
  obtain ⟨j,e⟩ := Colour.Lemma.occupied_zero_band 1 2 0 z
  change waveJ 1 2 {0,-1} Colour.neutralPair = 0 ∧ waveE 1 2 {0,-1} Colour.neutralPair = 1/3
  refine ⟨j,e.trans ?_⟩
  rw [show lineE 1 2 0 z = 1/6 from Colour.Lemma.neutral_pair_values.1]
  norm_num

/-- Instance of `Colour.Lemma.reflection`. CC-P05, UP-N1 UNTRACED; H14
classification IMPORT. Tests the marked and identity factors on the same lines. -/
theorem colour_choice : Targets.Anti.colour_choice_goal := by
  obtain ⟨_,j,u⟩ := Colour.Lemma.three_line_totals
  have rev := (Colour.Lemma.reflection 1 2 {0,1,2} threeLine).1
  change waveJ 1 2 {0,1,2} threeLine / _ = 1 ∧
    waveJ 1 2 _ (reflectCoeff threeLine) / _ = _ ∧ waveJ 1 2 {0,1,2} threeLine / _ ≠ _
  rw [rev,j,u,show Row.rosterB .H14 = -1 by rfl]
  norm_num
end

/-- Instance of `Flavour.Lemma.dilated_example`. FL, specified action shares. -/
theorem example_shares : Targets.Flavour.example_shares_goal := by
  intro ω Q
  obtain ⟨e,total,_⟩ := Flavour.Lemma.dilated_example ω Q 1 (by decide)
  norm_num at e total
  exact ⟨e,total⟩

/-- Instance of `Flavour.Lemma.port_work`. FL, supplied port preparation. -/
theorem port_example : Targets.Flavour.port_example_goal := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,e₁,e₂,_⟩ := Flavour.Lemma.port_example_wave
  exact ⟨by simpa using (Flavour.Lemma.port_work 1 √2 (-√2) 1 (by decide)).symm.trans e₁,
    by simpa using (Flavour.Lemma.port_work 1 0 1 2 (by decide)).symm.trans e₂, by ring, by norm_num⟩

/-- Instance of `Fintype.card_perm`. DERIVED for the six supplied labels. -/
theorem bijection_count : Targets.Flavour.bijection_count_goal := by
  unfold Targets.Flavour.bijection_count_goal
  rw [Fintype.card_perm, Fintype.card_fin]
  rfl

section
open Quarks.Core.Types.Spin
/-- Instance of `axial`. SP, arbitrary s≥0 and Ω at the prepared amplitude. -/
theorem doublet : Targets.Spin.doublet_goal := by
  intro s Ω hs
  obtain ⟨q,z,x,y⟩ := axial ((√s : ℝ) : ℂ)
  simp only [Complex.normSq_ofReal, Real.mul_self_sqrt hs] at q z
  exact ⟨q,z,x,y,by rw [q,(Spin.Lemma.frequencies Ω).1]; ring⟩

/-- Instance of `Spin.Lemma.scale_readings`. SP, amplitude thirds and three phases. -/
theorem coherent_shares : Targets.Spin.coherent_shares_goal := by
  refine ⟨fun b => ?_, by simp [Spin.Lemma.three_phases_cancel, Types.Spin.action]⟩
  obtain ⟨q,_,_,z⟩ := Spin.Lemma.scale_readings (1/3) b
  push_cast at q z
  rw [q,z]
  constructor <;> ring

/-- Instance of `diagonal`. SP-M1, equal-arm port. -/
theorem turn : Targets.Spin.turn_goal := by
  refine ⟨diagonal _ _ ?_ ?_, ?_, Patterns.Analysis.Spin.doublet_fringe_values⟩
  · simp [show 2*π/2=π by ring, Complex.exp_neg, Complex.exp_pi_mul_I]
  · simp [show 2*π/2=π by ring, Complex.exp_pi_mul_I]
  · intro b
    have h := diagonal (4*π) 1
      (by simp [show 4*π/2=2*π by ring, Complex.exp_neg, Complex.exp_two_pi_mul_I])
      (by simp [show 4*π/2=2*π by ring, Complex.exp_two_pi_mul_I]) b
    exact h.trans (funext fun i => one_mul (b i))

/-- Instance of `frequencyGap`. SP; the frozen enclosure is an exact inequality. -/
theorem degree_three : Targets.Spin.degree_three_goal := by
  refine ⟨fun Ω => ⟨?_,?_⟩, Spin.Closed.degree_three_closed.2⟩
  · convert frequencyGap Ω 3 1 using 1; norm_num
  · rw [(Spin.Lemma.frequencies Ω).1,(Spin.Lemma.frequencies Ω).2,
       show √(15:ℝ)=√5*√3 by rw [← Real.sqrt_mul (by norm_num)]; norm_num]
    ring
end

/-- Instance of `flavour`. FL and the prepared one-third action on the port. -/
theorem transition (ω Q : ℝ) (u d : ℕ) :
    (u:ℝ)*ω*(Q/3)-(d:ℝ)*ω*(Q/3)=((u:ℝ)-d)*ω*Q/3 := by
  rw [(flavour ω (Q/3) u d).1]
  ring

/-- Instance of `pulseFromCertificate`. EQ, EC-canonical (IMPORT).
The conditional implication is proved; this unconditional enclosure has an open M leaf. -/
theorem pulse_endpoint : Targets.ChargeCoupling.pulse_endpoint_goal := by
  apply pulseFromCertificate
  -- GAP: Construct g,g' satisfying every residual and endpoint inequality of Pilot.Leaf.MA.pulse_approx.
  sorry

/-- Instance of `residual`. OC-1 charge tags OBSERVED, classifications IMPORT. -/
theorem roster : Targets.Wholes.roster_residual_goal :=
  residual id _ _ _ _ _ _ (fun _ => rfl) (fun _ => rfl)

/-- Instance of `reverseShift`. DERIVED on the active reversal and SA-8 preparation. -/
theorem reversed_family : Targets.Anti.reversed_family_goal := by
  intro δ
  convert reverseShift (2/3) (2/3) (-1/3) δ using 1 <;> norm_num

/-- Instance of `constants`. c5, IMPORT CODATA 2022 central G in m³ kg⁻¹ s⁻².
s_Q is the K-Q.6 value in erg s. k is the log response in registered units.
Historical HIST reductions are separate entries of the frozen evidence ledger. -/
theorem registry (k : ℝ) :
    let d := anchorData Row.edition1 k (Real.log registryAction) (Real.log (codataG.1 : ℝ))
    nonempty_goal d ∧ (∀ x ∈ historicalConstants, fixed_by_goal d historicalRows x) ∧
    (∀ x ∉ historicalConstants, unfixed_goal d x) ∧ full_rank_goal d := by
  intro d
  obtain ⟨θ,hθ⟩ := Constants.Nonempty.edition_one
  have h := ((constants Row.edition1).1 (Obs.spacing θ)).mp ⟨θ,hθ,rfl⟩
  obtain ⟨w,hw,_⟩ := ((constants d).1 (Obs.spacing θ)).mpr h
  exact ⟨⟨w,hw⟩,(constants d).2⟩

/-- Instance of `freeSearch`. OBSERVED accepted residuals in Lee et al. (2002),
in units of e; IMPORT drag and apparatus calibration. Applies to ±1/3, ±2/3
modulo whole charge. Every such residue is at distance 1/3 from the integers. -/
theorem leeThirds {ι : Type*} (distance : ι → ℝ) (hLee : ∀ i, distance i ≤ 0.15) :
    ¬ ∃ i, distance i=1/3 := by
  apply freeSearch distance (Set.Iic 0.15) {1/3} hLee
  exact Set.disjoint_left.mpr fun x hx he => by
    have : x = 1/3 := he
    change x ≤ 0.15 at hx
    linarith

/-- Instance of `calibration`. Exact SI defining h (J s), e (C); hCal IMPORT.
The response on this identification is in C/(J s). -/
theorem siResponse (s κ : ℝ) (hs : 0<s)
    (hCal : H.CU_P02_P13 s 6.62607015e-34 1.602176634e-19 κ) :
    s = 6.62607015e-34/(2*π) ∧ κ = 1.602176634e-19/s :=
  calibration _ _ _ _ hs hCal

/-- Instance of `Constants.Fixes.electric_action`. Historical edition only.
IMPORT HIST_oil/photo/torsion, UNTRACED HIST_step. These are ledger reductions,
respectively statC/(erg s), erg s, and m³ kg⁻¹ s⁻². -/
theorem historical (θ : Theta) (agrees : Agrees Row.edition1 θ) :
    Real.exp (θ.c .κQ)=600*π/4.128e-15 ∧
    Real.exp (θ.c .sQ)=4.774e-10*4.128e-15/(600*π) ∧ Real.exp (θ.c .G)=6.73858e-11 :=
  ⟨Constants.Fixes.kappa θ agrees,Constants.Fixes.electric_action θ agrees,Constants.Fixes.torsion θ agrees⟩

/-- Instance of `residual` with the other frozen observations and assignment checks.
OBSERVED OC-1 whole tags; IMPORT classifications, BN-E15 contents and comparison
assignments. DERIVED checks of the recorded rows; each additional conjunct cites
its own certificate. -/
theorem wholeChecks : Targets.Wholes.roster_residual_goal ∧ Targets.Spin.measured_parity_goal ∧
    Targets.Wholes.comparison_residual_goal ∧ Targets.Wholes.multiplet_goal ∧
    Targets.Wholes.capture_balances_goal ∧ Targets.Wholes.encounter_counts_goal ∧
    Targets.Wholes.branch_residual_goal ∧ Targets.Wholes.readback_goal ∧
    Targets.Wholes.line_assignment_goal ∧ Targets.Wholes.decisive_predictions_goal :=
  ⟨roster,Spin.Closed.measured_parity_closed,Wholes.Closed.comparison_residual,
   Wholes.Closed.multiplet,Wholes.Closed.capture_balances,Wholes.Closed.encounter_counts,
   Wholes.Closed.branch_residual,Wholes.Closed.readback,Wholes.Closed.line_assignment,
   Wholes.Closed.decisive_predictions⟩

/-- Instance of `disjointMinimum` on disjoint
and common intervals. EL, three deuteron preparations. -/
theorem deuteron : Targets.Wholes.deuteron_preparations_goal ∧
    ∃ (f : Fin 3 → ℕ) (g : Fin 3 → ℕ), Function.Injective f ∧ (∀ i, 1 ≤ f i) ∧
      Function.Injective g ∧ (∀ i, 1 ≤ g i) ∧
      (∑ i, (f i:ℝ)*|([2/3,2/3,-1/3]:List ℝ).get i|)+
      (∑ i, (g i:ℝ)*|([2/3,-1/3,-1/3]:List ℝ).get i|)=16/3 := by
  obtain ⟨p,_,one,n,_,_,six⟩ := least_energies
  obtain ⟨f,g,hf,h₁,hg,h₂,eq⟩ := (disjointMinimum _ _ _ _ p n).2
  exact ⟨⟨p,n,by norm_num,six,one⟩,f,g,hf,h₁,hg,h₂,eq.trans (by norm_num)⟩

/-- Instance of `branchTotals`. A3 and the occurrence and conservation
hypotheses are the same on both branches. The branch selector is unnecessary. -/
theorem bothBranches {X Q V : Type*} (t : Q → X → V) (conserved : Q → Prop)
    (occurs roll : X → X → Prop) (x : X) (out : Bool → X)
    (hA3 : ∀ q, conserved q → ∀ u v, occurs u v → t q v=t q u)
    (hOccurs : ∀ v, roll x v → occurs x v) (hRoll : ∀ b, roll x (out b))
    (q : Q) (hq : conserved q) : t q (out false)=t q x ∧ t q (out true)=t q x :=
  ⟨branchTotals t conserved occurs roll x out hA3 hOccurs hRoll q hq false,
   branchTotals t conserved occurs roll x out hA3 hOccurs hRoll q hq true⟩


/-- Instance of `Composition.net_count_integrality` on Q-READ's primitive unit. BN-E15 is IMPORT for the
counts. Includes every collection in the frozen grid. -/
theorem triality_grid : Targets.Wholes.triality_finite_goal := by
  intro p n a b
  dsimp only
  have h := Composition.net_count_integrality ((p:ℤ)-a) ((n:ℤ)-b)
  constructor
  · rw [← Int.dvd_iff_emod_eq_zero, ← Int.dvd_iff_emod_eq_zero]
    change (3 ∣ 2*((p:ℤ)-a)-((n:ℤ)-b) ↔ 3 ∣ ((p:ℤ)-a)+((n:ℤ)-b)) at h
    convert h using 2 <;> ring
  · ring

/-! ## Appendix C. Comparisons and deciding readings

The constituent dictionary assigns charges and additive spins to parts (IMPORT).
SA-8 reproduces its charge assignments on its contents and anchors. The transform
also distinguishes preparations of equal whole charge. The whole spin wave admits
different subdivisions. A registered modal probe on the same tag and the whole's
angular response test the respective readings.

Dynamical confinement and CPT pairing are IMPORT comparisons. The own-trip test
uses the electric phase; the free colour energy has zero separation derivative.
Free-third searches constrain the accepted channel. Distinguishing the mechanisms
requires an outgoing distribution. For the antiparticle, charge and equal positive
energy select the signature shared by three readings. Selecting a physical map
requires a further reading that distinguishes those maps. For baryon number the
empty proton endpoint uses the stated count, energy and ordering. A verified
change of total baryon number would decide the extension beyond covered events.
-/

/-! ## Appendix D. Open gaps and what is required to close each

* D2/D3. Distinct spectra give identical whole charge. The probe inverse is exact.
  Independent identification needs the axis, gain, epoch, selection and clock mapping
  of Electric.Leaf.lab_registration on the same tagged whole.
* D-JOINT/c9. The inverse spectator product is necessary and sufficient on the
  supplied support. Its occurrence and the primitive electric ratio must be
  obtained from the joint preparation. These determine whether Geometry fixes thirds.
* A5. Quadratic spin readings and the whole-wave obstruction hold on SP.
  A separate sixth-turn interpretation needs its own registered phase comparison.
* Pulse M leaf. The exact receiver law and the conditional enclosure hold.
  The three numerical endpoint bounds require the residual certificate at pulse_endpoint.
* a5. The three equal-signature readings require a physical identification of decoder,
  clock and embedding. Charge and energy alone give the same ordered pair there.
* A7/c8. Lengths remain ratios until one vibration is registered. QS-18 needs the
  six-flavour join. No numerical value for the joint table is supplied here.

c1/c2 are repository moves and a registry edition. This file uses the frozen targets
in place and applies the later AXIOM labels here. c3 is a replay command. a1 is
editorial. These operations have no physics proposition as their conclusion.
-/

-- STOP: c7. Selecting either construction architecture would decide A11 for the author.
-- STOP: c8. Filling the six-by-seven export would require the missing joint table and
-- the two sections assigned to the other writer.

end
end QuarkUp

#print axioms QuarkUp.electric
#print axioms QuarkUp.upReadout
#print axioms QuarkUp.placement
#print axioms QuarkUp.minimum
#print axioms QuarkUp.contentInverse
#print axioms QuarkUp.deltaInverse
#print axioms QuarkUp.admission
#print axioms QuarkUp.unitRatio
#print axioms QuarkUp.jointSupport
#print axioms QuarkUp.colour
#print axioms QuarkUp.flavour
#print axioms QuarkUp.spin
#print axioms QuarkUp.receiver
#print axioms QuarkUp.residual
#print axioms QuarkUp.triality
#print axioms QuarkUp.endpoint
#print axioms QuarkUp.branchTotals
#print axioms QuarkUp.capacity
#print axioms QuarkUp.countBound
#print axioms QuarkUp.anchorCoordinates
#print axioms QuarkUp.constants
#print axioms QuarkUp.smallest
#print axioms QuarkUp.calibration
#print axioms QuarkUp.reversals
#print axioms QuarkUp.spaceTest
#print axioms QuarkUp.freeSearch
#print axioms QuarkUp.prepared
#print axioms QuarkUp.ranks
#print axioms QuarkUp.axial
#print axioms QuarkUp.diagonal
#print axioms QuarkUp.frequencyGap
#print axioms QuarkUp.reverseShift
#print axioms QuarkUp.pulseFromCertificate
#print axioms QuarkUp.redistribution
#print axioms QuarkUp.noPartReading
#print axioms QuarkUp.coherent
#print axioms QuarkUp.response
#print axioms QuarkUp.sameMode
#print axioms QuarkUp.freeColour
#print axioms QuarkUp.upAnti
#print axioms QuarkUp.disjointMinimum
#print axioms QuarkUp.nucleons
#print axioms QuarkUp.thirds_proton
#print axioms QuarkUp.proton_spectra
#print axioms QuarkUp.wholes_spectra
#print axioms QuarkUp.least_energies
#print axioms QuarkUp.separated_return
#print axioms QuarkUp.fractional_product_excluded
#print axioms QuarkUp.three_line
#print axioms QuarkUp.occupied_zero
#print axioms QuarkUp.colour_choice
#print axioms QuarkUp.example_shares
#print axioms QuarkUp.port_example
#print axioms QuarkUp.bijection_count
#print axioms QuarkUp.doublet
#print axioms QuarkUp.coherent_shares
#print axioms QuarkUp.turn
#print axioms QuarkUp.degree_three
#print axioms QuarkUp.transition
#print axioms QuarkUp.pulse_endpoint
#print axioms QuarkUp.roster
#print axioms QuarkUp.reversed_family
#print axioms QuarkUp.registry
#print axioms QuarkUp.leeThirds
#print axioms QuarkUp.siResponse
#print axioms QuarkUp.historical
#print axioms QuarkUp.wholeChecks
#print axioms QuarkUp.deuteron
#print axioms QuarkUp.bothBranches
#print axioms QuarkUp.triality_grid
```

## Last `lake env lean` output

The current file (after FIX-DRAFTS-ROLLS-AT), from `LEAN\patterns_codex2\` (Sat 5 Dec 2026, 23:01 PST): `lake -d LEAN\patterns env lean fix_drafts_3/QuarkUp.lean`, exit code 0. One warning, the GAP `pulse_endpoint` (line 769); no other `sorry`. Identical line for line, paths aside, to FIX-DRAFTS-ROLLS-AT's run of the same file:

```text
fix_drafts_3/QuarkUp.lean:769:8: warning: declaration uses `sorry`
'QuarkUp.electric' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.upReadout' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.placement' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.minimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.contentInverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.deltaInverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.admission' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.unitRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.jointSupport' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.colour' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.flavour' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.spin' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.receiver' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.residual' depends on axioms: [propext, Classical.choice]
'QuarkUp.triality' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.endpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.branchTotals' does not depend on any axioms
'QuarkUp.capacity' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.countBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.anchorCoordinates' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.constants' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.smallest' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.calibration' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.reversals' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.spaceTest' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.freeSearch' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.prepared' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.ranks' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.axial' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.diagonal' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.frequencyGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.reverseShift' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.pulseFromCertificate' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.redistribution' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.noPartReading' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.coherent' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.response' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.sameMode' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.freeColour' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.upAnti' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.disjointMinimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.nucleons' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.thirds_proton' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.proton_spectra' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.wholes_spectra' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.least_energies' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.separated_return' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.fractional_product_excluded' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.three_line' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.occupied_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.colour_choice' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.example_shares' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.port_example' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.bijection_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.doublet' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.coherent_shares' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.turn' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.degree_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.transition' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.pulse_endpoint' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'QuarkUp.roster' depends on axioms: [propext, Classical.choice]
'QuarkUp.reversed_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.registry' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.leeThirds' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.siResponse' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.historical' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.wholeChecks' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.deuteron' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.bothBranches' does not depend on any axioms
'QuarkUp.triality_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Codex's run of the draft before FIX-DRAFTS-ROLLS-AT (`lake env lean Drafts/QuarkUp.lean`):

```text
Drafts/QuarkUp.lean:769:8: warning: declaration uses `sorry`
'QuarkUp.electric' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.upReadout' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.placement' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.minimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.contentInverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.deltaInverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.admission' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.unitRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.jointSupport' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.colour' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.flavour' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.spin' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.receiver' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.residual' depends on axioms: [propext, Classical.choice]
'QuarkUp.triality' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.endpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.branchTotals' does not depend on any axioms
'QuarkUp.capacity' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.countBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.anchorCoordinates' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.constants' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.smallest' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.calibration' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.reversals' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.spaceTest' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.freeSearch' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.prepared' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.ranks' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.axial' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.diagonal' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.frequencyGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.reverseShift' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.pulseFromCertificate' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.redistribution' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.noPartReading' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.coherent' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.response' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.sameMode' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.freeColour' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.upAnti' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.disjointMinimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.nucleons' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.thirds_proton' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.proton_spectra' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.wholes_spectra' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.least_energies' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.separated_return' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.fractional_product_excluded' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.three_line' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.occupied_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.colour_choice' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.example_shares' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.port_example' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.bijection_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.doublet' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.coherent_shares' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.turn' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.degree_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.transition' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.pulse_endpoint' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'QuarkUp.roster' depends on axioms: [propext, Classical.choice]
'QuarkUp.reversed_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.registry' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.leeThirds' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.siResponse' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.historical' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.wholeChecks' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.deuteron' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuarkUp.bothBranches' does not depend on any axioms
'QuarkUp.triality_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
```