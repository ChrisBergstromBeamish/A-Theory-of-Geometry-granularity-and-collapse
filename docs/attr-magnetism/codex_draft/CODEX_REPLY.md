Created [Drafts/AttrMagnetism.lean](LEAN/patterns_codex/Drafts/AttrMagnetism.lean), the first draft; its final `lake env lean Drafts/AttrMagnetism.lean` exited **0**. **This edition carries the corrections D1 to D11 of CHECK-DRAFT-ATTR-MAGNETISM.** The corrected file compiles with exit 0 (under "Lean output") and is the code block below. No statement is weaker: two are stronger (D10: `susceptibility_identity` without the unused normalization hypothesis; `sampled_readout_general`'s onto clause on α ≠ 0 in place of 0 < α), and every other change is in a docstring, a comment, a STOP line or Appendix D.

**Of 29 theorem declarations, 26 are proved without `sorryAx`.** Two have marked gaps, and the doublet instance inherits one of them. Both gaps are true statements (CHECK-DRAFT-ATTR-MAGNETISM, GAP 1 and GAP 2) and pure mathematics. M5, M7 and M8 are proved in full. M1’s open step is the surface form of Stokes: Stokes with the surface-integral term for a 1-form that is not closed, on integer chains of C² square patches; Mathlib has Green on a rectangle and the closed-form case on one patch, and lacks this statement. M4’s open step is, first, the differentiability of U along the axis turns (a continuous one-parameter subgroup of U(n+1) is t ↦ exp(tA), not in Mathlib), then constructing the spin weight bases and differentiating covariance in those bases. The four-state dimension bound is proved independently. G8: N = 15 new general statements (13 proved, 2 GAP), 10 steps inside proofs, 4 instances (1 by substitution, `scalar_comparison_force`; W = 2, `twelve_real_coefficients_one_scale` at n = 1 and `two_independent_binary_readings_need_four`; T = 1, `sampled_readout_two_line`), S = 0. Each W and T waits for the author's yes by name.

### Theorem register

**DERIVED** below identifies mathematics proved on the displayed domain. The physical identifications retain the specification’s labels.

| Specification point | Theorem | Status | Premises and laws |
|---|---|---|---|
| M1 · 3.3 | `m1DotMap_apply`, `m1_decompose` | Proved | DERIVED from the coordinate pairing and basis. Physical imports: none. |
| M1 · 3.3 | `m1_gradient_velocity`, `m1_gradient_position` | Proved | DERIVED by differentiation of the specified interaction. P7 is UNTRACED for its physical use. The position derivative requires differentiability of \(\Omega,a\). |
| M1 · 3.3 | `path_comparison_centre_force` | Proved | UNTRACED P7, named `hP7`. DERIVED centre variation and zero transverse work on `hΩ`, `ha`, `hx`: the identity holds at every event where Ω and a are differentiable and the path is differentiable. Reading this Euler–Lagrange term as a force is IMPORT under the standing words: a force is the offset of the centre of the collapse's density (F1, COL-24); its term −J∇Ω is the gradient of a pair energy (IMPORT) until F1's offset gives it. One time coordinate is read over the whole laboratory: the SPEC's domain, a laboratory over which the integral of f · dr between every two parts is zero (`same_clock_iff_fdr_integral_zero`); the form with the clock step is a2. Three distance coordinates (allowed, msg_1198); in n distance coordinates the term V × (∇ × a) is Σ_j V_j(∂_i a_j − ∂_j a_i). |
| M1 · 3.3 | `m1_gauge`, `gauge_kinetic_impulse` | Proved | DERIVED from P7’s one-form convention, path differentiability and \(C^2\) gauge function. Physical use: P7 UNTRACED, centre variation as force IMPORT. |
| M1 · 3.3 | `calibrated_momentum_rate` | Proved | UNTRACED P7 and IP3. IMPORT `hVariation`. `hq` is DEFINITION (DEF Q-1, q = κ_Q J_Q); E and B are DEFINITION (SPEC 3.1: calibrated responses), with the nonzero unit `hκ`. γ is any function of time: the statement holds at every speed and uses no change of frame. |
| M1 · 3.3 | `uniform_drive_impulse` | Proved | UNTRACED P7, IMPORT `hEL`, spatially uniform drive and zero scalar gradient. |
| M1 · 3.3 | `path_angle_loop` | Proved | UNTRACED P7 in `hPhase`. Both pullbacks are integrable. The spatial-loop clause uses the equal temporal contributions and stationary spatial comparison stated in the source page’s §9. |
| M1 · 3.3 | `m1_spatial_stokes` | **GAP** (true) | Open domain, regular spatial comparison, oriented finite surface chain and prescribed geometric boundary. GAP (true; pure mathematics): Stokes with the surface-integral term for a 1-form that is not closed, on integer chains of C² square patches. Mathlib has Green on a rectangle (`integral2_divergence_prod_of_hasFDerivAt_off_countable`), curve integrals (`curveIntegral`, `curveIntegral_symm`, `curveIntegral_trans`) and the closed-form case on one patch (`ContinuousMap.Homotopy.curveIntegral_add_curveIntegral_eq_of_hasFDerivWithinAt`); its private real proof is the template with the antisymmetric part kept. Then the line integral vanishes on the three edge relations (interval additivity, t ↦ 1 − t, `intervalIntegral.integral_comp_mul_deriv`) and descends by `AddSubgroup.closure_induction`. Physical interpretation: P7 UNTRACED. |
| M1 · test | `scalar_comparison_force` | Proved | DERIVED instance with \(a=0\). P7 UNTRACED for the interaction. |
| M4 · 3.5 | `axisTurnMatrix_mem`, `coordinatesHermitian` | Proved | DERIVED matrix identities. Physical imports: none. |
| M4 · 3.5 | `vector_reading_is_spin_multiple` | **GAP** (true) | Continuous irreducible unitary \(U\), Hermitian readings and rotation covariance. GAP (true; pure mathematics) at the step `ladder`; its first step is the differentiability of t ↦ U(gᵢ(t)) (note M4). The spin construction's M1 (a turn lifts to the multiplet, OPL-0177) and A1–A4 are UNTRACED for the physical identification. |
| M4 · test | `twelve_real_coefficients_one_scale` | **GAP inherited** | Applies the preceding theorem at \(n=1\) (W, a worked example), with the same physical premises. |
| M4 · 3.5 | `independently_preparable_joint_readings`, `two_independent_binary_readings_need_four` | Proved | DERIVED from Hermiticity, distinct eigenvalues and a nonzero joint state for every pair of outcomes. Physical identification of the preparations is UNTRACED. |
| M4 · 3.5 | `uncoupled_spin_slope` | Proved | UNTRACED exported energy separation `hSplit`. DERIVED using E1. |
| M5 · 3.6 | `samplerPolynomial_coeff`, `profileSampler_expand`, `profileSampler_fourier`, `finiteProfile_mean` | Proved | DERIVED by cosine orthogonality, finite integral linearity and E2. The arbitrary-profile result requires interval integrability. Electric P1–P6 are UNTRACED for physical use. |
| M5 · 3.6 | `sampled_readout_general` | Proved | DERIVED on positive interval length and speed, finite positive modes and arbitrary amplitudes. The neutral-range construction uses a nonzero storage coefficient (α ≠ 0). P1–P6 and the physical sampler P9 are UNTRACED. |
| M5 · test | `sampled_readout_two_line` | Proved | TOY CALCULATION (not load bearing). Instance of `sampled_readout_general` and E2 at L = π, v = 1, α = 2/π, lines {1, 2} with circulations +1 and −1; listed for the author (SPEC, Listed (2)). |
| M5 · 3.6 | `sampled_pair_moments` | Proved | §3.6. General over every index set of preparations and every pair; uses `sampled_readout_general`. UNTRACED P9 in `hP9`. Common zero-mean profile, energy-slope definition and nonzero reference moment for the ratio. |
| M7 · 3.8 | `susceptibility_identity`, `susceptibility_signs` | Proved | UNTRACED MG-P11 identifies the specimen mean. DERIVED using \(C^2\) energies, \(C^1\) populations and the moment definition; the identity needs no normalization of the populations. `susceptibility_signs`: §3.8, M7. A class on which each sign occurs (every finite fixed population, every volume, every c > 0, every B); uses `susceptibility_identity`; its populations are normalized and nonnegative, its volume positive. Physical imports: none. |
| M8 · 3.9 | `curl_has_no_source` | Proved | DERIVED by symmetry of the second derivative. UNTRACED P7 identifies \(B\) with a constant multiple of the regular curl. |

**STOP lines.** The draft stops before M2’s moving-source comparison, a2’s clock and orbital extension, M3’s turn rate and M6’s rod impulse. It also stops at the SPEC's loop clause: ΔΦ = −∮a·dX holds only where the two temporal integrals are equal (K1 of the check); dropping them would remove the Ω dt part of P7. The general difference keeps them.

### Notes for conversion to mathematics

**M1 · §3.3.** Differentiating \(J\,a\cdot V\) in velocity gives \(J\,a\). Its derivative along the path contains both the time derivative and the directional derivative of \(a\). Subtracting it from the position derivative leaves \(J[-\nabla\Omega-\partial_ta+V\times(\nabla\times a)]\). The cross product has zero projection along \(V\). A gauge change contributes \(-J\,d\chi/dt\) to the interaction and preserves the kinetic impulse. For a spatially uniform drive, \(P+Ja\) is constant. For the two-path comparison, §9’s equal temporal integrals leave the signed spatial circulation. Its conversion into a surface integral is the marked gap, a true statement of pure mathematics (Appendix D).

**M4 · §3.5.** First: t ↦ U(gᵢ(t)) is differentiable, since a continuous one-parameter subgroup of U(n+1) is t ↦ exp(tA); not in Mathlib; proof: B = ∫₀^ε U(s) ds is invertible for small ε and U(t)B = ∫ₜ^{t+ε} U(s) ds. Without it `turnGenerator` is the junk value 0. Then the commutators [Jᵢ,Jⱼ] = iεᵢⱼₖJₖ and [Jᵢ,Mⱼ] = iεᵢⱼₖMₖ; irreducibility passes to the J's because the axis turns generate SU(2); then the ladder data, or Schur (`Representation.IsIrreducible.finrank_intertwiningMap_self`) on J² and J·M with [J²,[J²,M]] = 2(J²M + MJ²) − 4(J·M)J. Once the spin weight bases are supplied, the double commutator gives zero second differences of the diagonal readings. A half-turn reverses the endpoint values, so one real slope multiplies every spin weight on all three axes. The construction of those bases and identities from \(U\) remains open in Lean. Independently, distinct joint outcomes have orthogonal nonzero states, giving dimension at least four for two independently preparable binary readings. For the exported separated energy, the common setting-dependent term cancels between spin channels, so the spin-linked slope is exactly zero.

**M5 · §3.6.** A full-period mean removes products of distinct temporal modes. The constant spatial harmonic reads \(\sum_mJ_m\), and E2 gives \(-J_m/2\) for harmonic \(2m\). A finite profile therefore reads \(w_0J_Q-\tfrac12\sum_m w_{2m}J_m\). Reflection reverses the density pointwise and preserves energy. For any distinct positive modes \(k,j\) and any real \(r\), modal circulations \(-2r,+2r\) give zero total circulation and sampled mean \(r\) at harmonic \(2k\). The requested two-line test gives \(W_0=0,\ W_2=-\tfrac12,\ W_4=+\tfrac12\) exactly.

**M7 · §3.8.** Differentiating the finite preparation mean gives the redistribution term \(p'_h\mu_h\) and the change-of-state term \(-p_hE''_h\), summed and divided by the sample volume. Fixed normalized populations with common energy \(kB^2/2\) give \(\chi_B=-k/\mathcal V\). Either sign follows at every setting by choosing the sign of \(k\).

**M8 · §3.9.** At every point where \(a\) is \(C^2\), each mixed spatial derivative in \(\operatorname{div}(\operatorname{curl}a)\) cancels its reversed derivative. Multiplication by the constant calibration preserves zero. Under P7, a regular global comparison therefore gives zero magnetic source density everywhere in its domain. This proof has no dependency on the M1 Stokes gap. In n distance coordinates the same symmetry gives ∂_iF_jk + ∂_jF_ki + ∂_kF_ij = 0 for F_ij = ∂_ia_j − ∂_ja_i (Appendix D).

### Lean output

**The corrected file** (FIX-DRAFTS-4, Sat 5 Dec 2026, 23:00:24 to 23:00:37 PST, by `date`): a byte-identical copy compiled with `lake env lean fix_drafts_4/AttrMagnetism.lean`, run from `LEAN\patterns_codex2\` (the way CHECK-DRAFT-ATTR-MAGNETISM compiled the draft). Exit 0. Two warnings, "declaration uses `sorry`", at `m1_spatial_stokes` (line 329) and `vector_reading_is_spin_multiple` (line 438): the two GAPs, both true statements of pure mathematics, not yet proved. 26 theorems on `propext`, `Classical.choice`, `Quot.sound` only; `m1_spatial_stokes`, `vector_reading_is_spin_multiple` and the doublet instance `twelve_real_coefficients_one_scale` (which inherits the second GAP) also on `sorryAx`:

```text
fix_drafts_4/AttrMagnetism.lean:329:8: warning: declaration uses `sorry`
fix_drafts_4/AttrMagnetism.lean:438:8: warning: declaration uses `sorry`
'_private.fix_drafts_4.AttrMagnetism.0.Drafts.AttrMagnetism.m1DotMap_apply' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_4.AttrMagnetism.0.Drafts.AttrMagnetism.m1_decompose' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_4.AttrMagnetism.0.Drafts.AttrMagnetism.m1_gradient_velocity' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_4.AttrMagnetism.0.Drafts.AttrMagnetism.m1_gradient_position' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.path_comparison_centre_force' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.m1_gauge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.calibrated_momentum_rate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.uniform_drive_impulse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.gauge_kinetic_impulse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.path_angle_loop' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.m1_spatial_stokes' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'_private.fix_drafts_4.AttrMagnetism.0.Drafts.AttrMagnetism.axisTurnMatrix_mem' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.vector_reading_is_spin_multiple' depends on axioms: [propext,
 sorryAx,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_4.AttrMagnetism.0.Drafts.AttrMagnetism.coordinatesHermitian' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.independently_preparable_joint_readings' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.uncoupled_spin_slope' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.fix_drafts_4.AttrMagnetism.0.Drafts.AttrMagnetism.samplerPolynomial_coeff' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_4.AttrMagnetism.0.Drafts.AttrMagnetism.profileSampler_expand' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_4.AttrMagnetism.0.Drafts.AttrMagnetism.profileSampler_fourier' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_4.AttrMagnetism.0.Drafts.AttrMagnetism.finiteProfile_mean' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.sampled_readout_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.susceptibility_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.curl_has_no_source' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.scalar_comparison_force' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.twelve_real_coefficients_one_scale' depends on axioms: [propext,
 sorryAx,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.two_independent_binary_readings_need_four' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.sampled_readout_two_line' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.sampled_pair_moments' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.susceptibility_signs' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Codex's last run on the first draft, before the corrections** (the same two `sorry` and the same axiom lines; line numbers of the first draft):

```text
Drafts/AttrMagnetism.lean:311:8: warning: declaration uses `sorry`
Drafts/AttrMagnetism.lean:410:8: warning: declaration uses `sorry`
'_private.Drafts.AttrMagnetism.0.Drafts.AttrMagnetism.m1DotMap_apply' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.Drafts.AttrMagnetism.0.Drafts.AttrMagnetism.m1_decompose' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.Drafts.AttrMagnetism.0.Drafts.AttrMagnetism.m1_gradient_velocity' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.Drafts.AttrMagnetism.0.Drafts.AttrMagnetism.m1_gradient_position' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.path_comparison_centre_force' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.m1_gauge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.calibrated_momentum_rate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.uniform_drive_impulse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.gauge_kinetic_impulse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.path_angle_loop' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.m1_spatial_stokes' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'_private.Drafts.AttrMagnetism.0.Drafts.AttrMagnetism.axisTurnMatrix_mem' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.vector_reading_is_spin_multiple' depends on axioms: [propext,
 sorryAx,
 Classical.choice,
 Quot.sound]
'_private.Drafts.AttrMagnetism.0.Drafts.AttrMagnetism.coordinatesHermitian' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.independently_preparable_joint_readings' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.uncoupled_spin_slope' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.Drafts.AttrMagnetism.0.Drafts.AttrMagnetism.samplerPolynomial_coeff' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.Drafts.AttrMagnetism.0.Drafts.AttrMagnetism.profileSampler_expand' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.Drafts.AttrMagnetism.0.Drafts.AttrMagnetism.profileSampler_fourier' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.Drafts.AttrMagnetism.0.Drafts.AttrMagnetism.finiteProfile_mean' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.sampled_readout_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.susceptibility_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.curl_has_no_source' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.scalar_comparison_force' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.twelve_real_coefficients_one_scale' depends on axioms: [propext,
 sorryAx,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.two_independent_binary_readings_need_four' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Drafts.AttrMagnetism.sampled_readout_two_line' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.sampled_pair_moments' depends on axioms: [propext, Classical.choice, Quot.sound]
'Drafts.AttrMagnetism.susceptibility_signs' depends on axioms: [propext, Classical.choice, Quot.sound]
```

### Complete file

```lean
import Mathlib
import Patterns.Analysis.Receivers
import Patterns.Analysis.Spectra
import Quarks.Up.Electric
import Pilot.R.Sampler

/-!
# attr-magnetism · frozen cards M1, M4, M5, M7, M8

SPEC setup (§§3.3, 3.5, 3.6, 3.8, 3.9):
“the charge comparison extends to paths in M3,1 as one comparison A = Ω dt − a·dX (P7)”
“On every spin multiplet, every reading that turns as a vector is a multiple of the spin.”
“One whole charge wave read through an even sampling profile”
“For every finite set of whole-sample preparations h”
“on P7 with a regular global **a**”

Premises and laws. DERIVED in a docstring means the mathematics on the displayed
domain. Regularity, finiteness, coordinates and integrability specify that domain.
The physical identifications are conditional. UNTRACED P7 selects the path comparison,
IP3 the kinetic momentum. Reading the Euler–Lagrange term as a force is IMPORT under
the standing words: a force is the offset of the centre of the collapse's density
(F1, COL-24); its term −J∇Ω is the gradient of a pair energy (IMPORT) until F1's
offset gives it. One time coordinate is read over the whole laboratory: the SPEC's
domain, a laboratory over which the integral of f · dr between every two parts is
zero (`same_clock_iff_fdr_integral_zero`); the form with the clock step is a2.
UNTRACED spin M1 and A1–A4 select the spin
representation, electric P1–P6 the oriented interval waves, P9 the physical sampler,
and MG-P11 the specimen mean. These selections remain for review. No raw numerical
anchors enter. E1 and E2 and the electric wave definitions are called at source.
The appendix records the missing mathematical steps. G8: N = 15 new general
statements (13 proved, 2 GAP), 10 steps inside proofs, 4 instances (1 by substitution,
`scalar_comparison_force`; W = 2, `twelve_real_coefficients_one_scale` at n = 1 and
`two_independent_binary_readings_need_four`; T = 1, `sampled_readout_two_line`), S = 0.
Each W and T waits for the author's yes by name.
No specific case supplies a premise of a general result.
-/

namespace Drafts.AttrMagnetism
noncomputable section
open Matrix
open scoped BigOperators Matrix

abbrev V3 := Fin 3 → ℝ
abbrev SpaceTime := ℝ × V3

def m1Basis (i : Fin 3) : V3 := Pi.single i 1
def m1Space (i : Fin 3) : SpaceTime := (0, m1Basis i)
def m1Clock : SpaceTime := (1, 0)

def m1Grad (Ω : SpaceTime → ℝ) (z : SpaceTime) : V3 :=
  fun i => fderiv ℝ Ω z (m1Space i)

def m1Time {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    (a : SpaceTime → F) (z : SpaceTime) : F := fderiv ℝ a z m1Clock

def m1Curl (a : SpaceTime → V3) (z : SpaceTime) : V3 :=
  let d := fun i j => fderiv ℝ a z (m1Space i) j
  ![d 1 2 - d 2 1, d 2 0 - d 0 2, d 0 1 - d 1 0]

def m1Force (J : ℝ) (Ω : SpaceTime → ℝ) (a : SpaceTime → V3) (z : SpaceTime) (v : V3) : V3 :=
  J • (-m1Grad Ω z - m1Time a z + crossProduct v (m1Curl a z))

def m1LInt (J : ℝ) (Ω : SpaceTime → ℝ) (a : SpaceTime → V3) (z : SpaceTime) (v : V3) : ℝ :=
  -J * Ω z + J * dotProduct (a z) v

private def m1DotMap (v : V3) : V3 →L[ℝ] ℝ :=
  ∑ i, v i • ContinuousLinearMap.proj i

/-- DERIVED from the finite coordinate pairing. -/
private theorem m1DotMap_apply (v w : V3) : m1DotMap v w = dotProduct v w := by
  simp [m1DotMap, dotProduct]

/-- DERIVED from the coordinate basis of time and space. -/
private theorem m1_decompose (v : V3) :
    (1, v) = m1Clock + ∑ i, v i • m1Space i := by
  ext j <;> simp [Fin.sum_univ_three, m1Clock, m1Space, m1Basis, Pi.single_apply]
  fin_cases j <;> simp

/-- DERIVED by differentiating the specified interaction in velocity (P7, UNTRACED). -/
private theorem m1_gradient_velocity (J : ℝ) (Ω : SpaceTime → ℝ) (a : SpaceTime → V3)
    (z : SpaceTime) (v : V3) (i : Fin 3) :
    fderiv ℝ (m1LInt J Ω a z) v (m1Basis i) = J * a z i := by
  have h := (hasFDerivAt_const (𝕜 := ℝ) (-J * Ω z) v).add ((m1DotMap (a z)).hasFDerivAt.const_mul J)
  rw [show m1LInt J Ω a z = (fun w => -J * Ω z + J * m1DotMap (a z) w) by
    funext w; rw [m1DotMap_apply]; rfl, show fderiv ℝ (fun w => -J * Ω z + J * m1DotMap (a z) w) v = _ from h.fderiv]
  simp [m1DotMap_apply, m1Basis, dotProduct, Pi.single_apply, mul_ite]

/-- DERIVED on hΩ and ha by the chain rule for the P7 interaction (UNTRACED). -/
private theorem m1_gradient_position (J : ℝ) {Ω : SpaceTime → ℝ} {a : SpaceTime → V3}
    {z : SpaceTime} (hΩ : DifferentiableAt ℝ Ω z) (ha : DifferentiableAt ℝ a z) (v : V3) (i : Fin 3) :
    fderiv ℝ (fun p => m1LInt J Ω a p v) z (m1Space i) =
      -J * m1Grad Ω z i + J * dotProduct (fderiv ℝ a z (m1Space i)) v := by
  have hd := (hΩ.hasFDerivAt.const_mul (-J)).add
    (((m1DotMap v).hasFDerivAt.comp z ha.hasFDerivAt).const_mul J)
  rw [show (fun p => m1LInt J Ω a p v) = (fun p => -J * Ω p + J * m1DotMap v (a p)) by
    funext p; rw [m1DotMap_apply, dotProduct_comm]; rfl, show fderiv ℝ (fun p => -J * Ω p + J * m1DotMap v (a p)) z = _ from hd.fderiv]
  simp [m1Grad, m1DotMap_apply, dotProduct_comm]

/-- Spatial derivative minus the time derivative of the velocity derivative, along the actual path. -/
def m1EulerLagrange (L : SpaceTime → V3 → ℝ) (x : ℝ → V3) (t : ℝ) : V3 :=
  fun i => fderiv ℝ (fun p => L p (deriv x t)) (t, x t) (m1Space i) -
    deriv (fun s => fderiv ℝ (L (s, x s)) (deriv x s) (m1Basis i)) t

/-- P7 (UNTRACED) supplies the interaction. DERIVED on hΩ, ha and hx: the identity
holds at every event where Ω and a are differentiable and the path is differentiable.
Reading this Euler–Lagrange term as a force is IMPORT under the standing words: a force
is the offset of the centre of the collapse's density (F1, COL-24); its term −J∇Ω is
the gradient of a pair energy (IMPORT) until F1's offset gives it. One time coordinate
is read over the whole laboratory: the SPEC's domain, a laboratory over which the
integral of f · dr between every two parts is zero (`same_clock_iff_fdr_integral_zero`);
the form with the clock step is a2. Three distance coordinates (allowed, msg_1198); in
n distance coordinates the term V × (∇ × a) is Σ_j V_j(∂_i a_j − ∂_j a_i). -/
theorem path_comparison_centre_force (J : ℝ) {Ω : SpaceTime → ℝ} {a : SpaceTime → V3}
    {L : SpaceTime → V3 → ℝ} (hP7 : L = m1LInt J Ω a)
    {x : ℝ → V3} {t : ℝ} (hΩ : DifferentiableAt ℝ Ω (t, x t))
    (ha : DifferentiableAt ℝ a (t, x t)) (hx : DifferentiableAt ℝ x t) :
    m1EulerLagrange L x t = m1Force J Ω a (t, x t) (deriv x t) ∧
      dotProduct (deriv x t) (crossProduct (deriv x t) (m1Curl a (t, x t))) = 0 := by
  subst L
  refine ⟨?_, dot_self_cross _ _⟩
  let z : SpaceTime := (t, x t)
  let v : V3 := deriv x t
  have hpath : HasDerivAt (fun s => (s, x s)) (1, v) t := (hasDerivAt_id t).prodMk hx.hasDerivAt
  ext i
  change fderiv ℝ (fun p => m1LInt J Ω a p v) z (m1Space i) -
    deriv (fun s => fderiv ℝ (m1LInt J Ω a (s, x s)) (deriv x s) (m1Basis i)) t = _
  simp_rw [m1_gradient_velocity]
  have hcomp := ((hasFDerivAt_apply i (a z)).comp z ha.hasFDerivAt).comp_hasDerivAt t hpath
  rw [m1_gradient_position J hΩ ha v i, show deriv (fun s => J * a (s, x s) i) t = _ from (hcomp.const_mul J).deriv]
  change -J * m1Grad Ω z i + J * dotProduct (fderiv ℝ a z (m1Space i)) v -
    J * (fderiv ℝ a z (1, v)) i = (m1Force J Ω a z v) i
  rw [m1_decompose v, map_add, map_sum]
  fin_cases i <;>
    simp [m1Force, m1Time, m1Curl, cross_apply, vec3_dotProduct, Fin.sum_univ_three, vecHead, vecTail] <;> ring

/-- The one-form convention is A = Ω dt − a·dx. Thus A + dχ has components
Ω + ∂ₜχ and a − ∇χ. DERIVED on hΩ, ha, hx and hχ; UNTRACED P7 for the physical reading. -/
theorem m1_gauge (J : ℝ) {Ω χ : SpaceTime → ℝ} {a : SpaceTime → V3}
    {x : ℝ → V3} {t : ℝ} (hΩ : DifferentiableAt ℝ Ω (t, x t))
    (ha : DifferentiableAt ℝ a (t, x t)) (hx : DifferentiableAt ℝ x t)
    (hχ : ContDiffAt ℝ 2 χ (t, x t)) :
    let z : SpaceTime := (t, x t)
    let v := deriv x t
    let Ω' := fun p => Ω p + m1Time χ p
    let a' := fun p => a p - m1Grad χ p
    m1LInt J Ω' a' z v = m1LInt J Ω a z v - J * deriv (fun s => χ (s, x s)) t ∧
      m1Force J Ω' a' z v = m1Force J Ω a z v := by
  let z : SpaceTime := (t, x t)
  let v := deriv x t
  let H := fderiv ℝ (fderiv ℝ χ) z
  have hH : DifferentiableAt ℝ (fderiv ℝ χ) z :=
    (hχ.fderiv_right (m := 1) (by decide)).differentiableAt (by decide)
  have hdir (u : SpaceTime) :
      HasFDerivAt (fun p => fderiv ℝ χ p u) (H.flip u) z := by
    convert hH.hasFDerivAt.clm_apply (hasFDerivAt_const (𝕜 := ℝ) u z) using 1
    simp [H]
  have hgrad : HasFDerivAt (m1Grad χ)
      (ContinuousLinearMap.pi (fun i => H.flip (m1Space i))) z :=
    hasFDerivAt_pi.mpr fun i => hdir (m1Space i)
  have ht : HasFDerivAt (fun p => Ω p + m1Time χ p)
      (fderiv ℝ Ω z + H.flip m1Clock) z := hΩ.hasFDerivAt.add (hdir m1Clock)
  have hs : HasFDerivAt (fun p => a p - m1Grad χ p)
      (fderiv ℝ a z - ContinuousLinearMap.pi (fun i => H.flip (m1Space i))) z :=
    ha.hasFDerivAt.sub hgrad
  have symmH (u w) : H u w = H w u := hχ.isSymmSndFDerivAt (by simp) u w
  have hcurl : m1Curl (fun p => a p - m1Grad χ p) z = m1Curl a z := by
    unfold m1Curl
    rw [hs.fderiv]
    simp only [sub_apply, Pi.sub_apply, ContinuousLinearMap.pi_apply,
      ContinuousLinearMap.flip_apply]
    rw [symmH (m1Space 2) (m1Space 1), symmH (m1Space 0) (m1Space 2),
      symmH (m1Space 1) (m1Space 0)]
    congr 1 <;> simp
  constructor
  · have hp := (hχ.differentiableAt (by decide)).hasFDerivAt.comp_hasDerivAt t
        ((hasDerivAt_id t).prodMk hx.hasDerivAt)
    change m1LInt J _ _ z v = m1LInt J Ω a z v - J * deriv (fun s => χ (s, x s)) t
    rw [show deriv (fun s => χ (s, x s)) t = fderiv ℝ χ z (1,v) from hp.deriv,
      m1_decompose v, map_add, map_sum]
    simp [m1LInt, m1Time, m1Grad, vec3_dotProduct, Fin.sum_univ_three]
    ring
  · change m1Force J _ _ z v = m1Force J Ω a z v
    unfold m1Force
    rw [hcurl]
    congr 2
    ext i
    simp only [Pi.sub_apply, Pi.neg_apply, m1Grad, ht.fderiv]
    simp [m1Time, hs.fderiv, symmH (m1Space i) m1Clock]
    ring

/-- §3.3. UNTRACED P7 is `hP7`. IMPORT `hVariation` identifies the centre
variation with kinetic momentum change. UNTRACED hIP3 identifies this kinetic P when
read as γ Mᵢ V. `hq` is DEFINITION (DEF Q-1, q = κ_Q J_Q); E and B are DEFINITION
(SPEC 3.1: calibrated responses), with the nonzero unit `hκ`. γ is any function of
time: the statement holds at every speed and uses no change of frame.
The uncalibrated force theorem allows every J. -/
theorem calibrated_momentum_rate (J κ q E₀ C : ℝ) (γ : ℝ → ℝ) {Ω : SpaceTime → ℝ} {a : SpaceTime → V3}
    {x P : ℝ → V3} {t : ℝ} (L : SpaceTime → V3 → ℝ) (hP7 : L = m1LInt J Ω a)
    (hΩ : DifferentiableAt ℝ Ω (t, x t)) (ha : DifferentiableAt ℝ a (t, x t))
    (hx : DifferentiableAt ℝ x t) (hκ : κ ≠ 0) (hq : q = κ * J)
    (hIP3 : P = fun s => (γ s * (E₀ / C^2)) • deriv x s)
    (hVariation : HasDerivAt (fun s => (γ s * (E₀ / C^2)) • deriv x s)
      (m1EulerLagrange L x t) t) :
    let z : SpaceTime := (t, x t)
    let E := κ⁻¹ • (-m1Grad Ω z - m1Time a z)
    let B := κ⁻¹ • m1Curl a z
    HasDerivAt P (q • (E + crossProduct (deriv x t) B)) t := by
  subst q
  rw [← hIP3] at hVariation
  rw [hP7, (path_comparison_centre_force J rfl hΩ ha hx).1] at hVariation
  have cancel : κ * J * κ⁻¹ = J := by field_simp
  simpa [m1Force, map_smul, ← smul_add, smul_smul, cancel] using hVariation

set_option backward.isDefEq.respectTransparency false in
/-- §3.3. A spatially uniform temporal drive and zero scalar gradient (page §9).
UNTRACED P7 selects `m1LInt`. IMPORT `hEL` reads the centre variation as the rate of
kinetic momentum. `hΩ`, `ha`, `hx` give local differentiability on the time interval. -/
theorem uniform_drive_impulse (J t₁ t₂ : ℝ) (Ω : ℝ → ℝ) (a x P : ℝ → V3)
    (hΩ : ∀ s ∈ Set.uIcc t₁ t₂, DifferentiableAt ℝ Ω s)
    (ha : ∀ s ∈ Set.uIcc t₁ t₂, DifferentiableAt ℝ a s)
    (hx : ∀ s ∈ Set.uIcc t₁ t₂, DifferentiableAt ℝ x s)
    (hEL : ∀ s ∈ Set.uIcc t₁ t₂, HasDerivAt P
      (m1EulerLagrange (m1LInt J (Ω ∘ Prod.fst) (a ∘ Prod.fst)) x s) s) :
    P t₂ - P t₁ = -J • (a t₂ - a t₁) := by
  have conserved (s) (hs : s ∈ Set.uIcc t₁ t₂) :
      HasDerivAt (fun r => P r + J • a r) (0 : V3) s := by
    let z : SpaceTime := (s, x s)
    have ht := hasFDerivAt_fst (𝕜 := ℝ) (p := z)
    have ho := (hΩ s hs).hasFDerivAt.comp z ht
    have hv := (ha s hs).hasFDerivAt.comp z ht
    have h := hEL s hs
    rw [(path_comparison_centre_force J rfl ho.differentiableAt hv.differentiableAt (hx s hs)).1] at h
    have drive : m1Force J (Ω ∘ Prod.fst) (a ∘ Prod.fst) z (deriv x s) = -J • deriv a s := by
      have hg : m1Grad (Ω ∘ Prod.fst) z = 0 := by
        ext i
        simp [m1Grad, ho.fderiv, m1Space]
      have hc : m1Curl (a ∘ Prod.fst) z = 0 := by
        ext i
        fin_cases i <;> simp [m1Curl, hv.fderiv, m1Space]
      simp [m1Force, hg, hc, m1Time, m1Clock, hv.fderiv]
    rw [drive] at h
    simpa [Pi.add_def] using h.add ((ha s hs).hasDerivAt.const_smul J)
  have total := intervalIntegral.integral_eq_sub_of_hasDerivAt conserved
    (intervalIntegrable_const (a := t₁) (b := t₂))
  simp at total
  rw [neg_smul, smul_sub]
  linear_combination (norm := abel) -total

/-- §3.3. DERIVED by integrating gauge invariance along the same path under
hΩ, ha, hx and hχ. P7 (UNTRACED) and centre variation (IMPORT) identify this
integral with the physical kinetic impulse. -/
theorem gauge_kinetic_impulse (J l r : ℝ) (Ω χ : SpaceTime → ℝ) (a : SpaceTime → V3)
    (x : ℝ → V3) (hΩ : ∀ t ∈ Set.uIcc l r, DifferentiableAt ℝ Ω (t, x t))
    (ha : ∀ t ∈ Set.uIcc l r, DifferentiableAt ℝ a (t, x t))
    (hx : ∀ t ∈ Set.uIcc l r, DifferentiableAt ℝ x t)
    (hχ : ∀ t ∈ Set.uIcc l r, ContDiffAt ℝ 2 χ (t, x t)) :
    (∫ t in l..r, m1Force J (fun z => Ω z + m1Time χ z) (fun z => a z - m1Grad χ z)
      (t, x t) (deriv x t)) = ∫ t in l..r, m1Force J Ω a (t, x t) (deriv x t) := by
  exact intervalIntegral.integral_congr fun t ht =>
    (m1_gauge J (hΩ t ht) (ha t ht) (hx t ht) (hχ t ht)).2

def spatialLine (a : V3 → V3) (x : ℝ → V3) : ℝ :=
  ∫ t in (0:ℝ)..1, dotProduct (a (x t)) (deriv x t)

/-- §3.3. UNTRACED P7 gives the lifted phase in hPhase. The paths have common ends.
DERIVED on ht and hs. Page §9 selects equal temporal integrals and a stationary
spatial comparison for its spatial loop angle. The first equality retains both terms. -/
theorem path_angle_loop (Ω : SpaceTime → ℝ) (a : SpaceTime → V3) (x y : ℝ → V3)
    (Φ : (ℝ → V3) → ℝ) (_hEnds : x 0 = y 0 ∧ x 1 = y 1)
    (hPhase : ∀ p ∈ ({x, y} : Set (ℝ → V3)), Φ p =
      ∫ t in (0:ℝ)..1, Ω (t, p t) - dotProduct (a (t, p t)) (deriv p t))
    (ht : ∀ p ∈ ({x, y} : Set (ℝ → V3)), IntervalIntegrable
      (fun t => Ω (t, p t)) MeasureTheory.volume 0 1)
    (hs : ∀ p ∈ ({x, y} : Set (ℝ → V3)), IntervalIntegrable
      (fun t => dotProduct (a (t, p t)) (deriv p t)) MeasureTheory.volume 0 1) :
    let T := fun p : ℝ → V3 => ∫ t in (0:ℝ)..1, Ω (t, p t)
    let A := fun p : ℝ → V3 => ∫ t in (0:ℝ)..1, dotProduct (a (t, p t)) (deriv p t)
    Φ x - Φ y = (T x - T y) - (A x - A y) ∧
      ∀ b : V3 → V3, a = b ∘ Prod.snd → T x = T y →
        Φ x - Φ y = -(spatialLine b x - spatialLine b y) := by
  dsimp only
  have split (p) (hp : p ∈ ({x, y} : Set (ℝ → V3))) := (hPhase p hp).trans
    (intervalIntegral.integral_sub (ht p hp) (hs p hp))
  rw [split x (by simp), split y (by simp)]
  refine ⟨by ring, ?_⟩
  intro b hb hequal
  rw [hb, hequal]
  unfold spatialLine
  simp only [Function.comp_apply]
  ring

-- STOP: The SPEC's clause ΔΦ = −∮a·dX holds only where the two temporal integrals are
-- equal (K1 of the check); dropping them would remove the Ω dt part of P7. The general
-- difference keeps them.

/-- An oriented 1-chain has integer multiplicities. Edge generators agree when their
parametrizations agree on the unit interval. -/
abbrev M1EdgeChain := ((Set.Icc (0 : ℝ) 1) → V3) →₀ ℤ
def m1Edge (γ : ℝ → V3) : M1EdgeChain := Finsupp.single (fun t => γ t) 1

/-- Reparametrizations that keep an oriented boundary chain. -/
inductive M1EdgeRelation (U : Set V3) : M1EdgeChain → Prop where
  | reverse (γ : ℝ → V3) (hγ : ContDiffOn ℝ 1 γ (Set.Icc 0 1))
      (hU : Set.MapsTo γ (Set.Icc 0 1) U) :
      M1EdgeRelation U (m1Edge γ + m1Edge (fun t => γ (1 - t)))
  | split (γ : ℝ → V3) (hγ : ContDiffOn ℝ 1 γ (Set.Icc 0 1))
      (hU : Set.MapsTo γ (Set.Icc 0 1) U) (u : Set.Icc (0 : ℝ) 1) :
      M1EdgeRelation U (m1Edge γ - m1Edge (fun t => γ (u * t)) -
        m1Edge (fun t => γ (u + (1 - u) * t)))
  | reparam (γ : ℝ → V3) (hγ : ContDiffOn ℝ 1 γ (Set.Icc 0 1))
      (hU : Set.MapsTo γ (Set.Icc 0 1) U) (r : ℝ → ℝ)
      (hr : ContDiffOn ℝ 1 r (Set.Icc 0 1)) (hm : StrictMonoOn r (Set.Icc 0 1))
      (h₀ : r 0 = 0) (h₁ : r 1 = 1) : M1EdgeRelation U (m1Edge (γ ∘ r) - m1Edge γ)

abbrev M1Patch := ℝ × ℝ → V3

def m1PatchBoundary (σ : M1Patch) : M1EdgeChain :=
  m1Edge (fun u => σ (u, 0)) + m1Edge (fun v => σ (1, v)) -
  m1Edge (fun u => σ (u, 1)) - m1Edge (fun v => σ (0, v))

def m1PatchFlux (a : V3 → V3) (σ : M1Patch) : ℝ :=
  ∫ u in (0 : ℝ)..1, ∫ v in (0 : ℝ)..1,
    dotProduct (m1Curl (fun z => a z.2) (0, σ (u, v)))
      (crossProduct (fderiv ℝ σ (u, v) (1, 0)) (fderiv ℝ σ (u, v) (0, 1)))

/-- §3.3. DERIVED target of Stokes on the geometric domain hU, ha, hS, hγ₁, hγ₂, h₁U, h₂U and hboundary. P7 (UNTRACED) supplies its spatial comparison. Each coefficient is the signed
multiplicity of a smooth patch. The oriented geometric boundary is γ₁ − γ₂ modulo
subdivision, reversal and increasing reparametrization. -/
theorem m1_spatial_stokes {U : Set V3} (hU : IsOpen U) {a : V3 → V3}
    (ha : ContDiffOn ℝ 1 a U) (S : List (ℤ × M1Patch)) {γ₁ γ₂ : ℝ → V3}
    (hS : ∀ q ∈ S, ContDiffOn ℝ 2 q.2 (Set.Icc (0 : ℝ × ℝ) 1) ∧
      Set.MapsTo q.2 (Set.Icc (0 : ℝ × ℝ) 1) U)
    (hγ₁ : ContDiffOn ℝ 1 γ₁ (Set.Icc 0 1)) (hγ₂ : ContDiffOn ℝ 1 γ₂ (Set.Icc 0 1))
    (h₁U : Set.MapsTo γ₁ (Set.Icc 0 1) U) (h₂U : Set.MapsTo γ₂ (Set.Icc 0 1) U)
    (hboundary : (S.map (fun q => q.1 • m1PatchBoundary q.2)).sum - (m1Edge γ₁ - m1Edge γ₂) ∈
      AddSubgroup.closure {r | M1EdgeRelation U r}) :
    spatialLine a γ₁ - spatialLine a γ₂ = (S.map (fun q => (q.1 : ℝ) * m1PatchFlux a q.2)).sum := by
  -- GAP (true; pure mathematics): Stokes with the surface-integral term for a 1-form that is not
  -- closed, on integer chains of C² square patches. Mathlib has Green on a rectangle
  -- (`integral2_divergence_prod_of_hasFDerivAt_off_countable`), curve integrals
  -- (`curveIntegral`, `curveIntegral_symm`, `curveIntegral_trans`) and the closed-form
  -- case on one patch
  -- (`ContinuousMap.Homotopy.curveIntegral_add_curveIntegral_eq_of_hasFDerivWithinAt`);
  -- its private real proof is the template with the antisymmetric part kept. Then the
  -- line integral vanishes on the three edge relations (interval additivity, t ↦ 1 − t,
  -- `intervalIntegral.integral_comp_mul_deriv`) and descends by
  -- `AddSubgroup.closure_induction`.
  sorry

-- STOP: The moving source and its frame comparison require M2.
-- STOP: Clock transport and the all-speed orbital extension belong to a2.

/-- DEFINITION, M4. The two-dimensional defining complex matrix group of unitary matrices
with determinant one, and the analogous unitary target of complex dimension `n + 1`. -/
abbrev SpinTurns := Matrix.specialUnitaryGroup (Fin 2) ℂ
abbrev SpinMatrix (n : ℕ) := Matrix (Fin (n + 1)) (Fin (n + 1)) ℂ
abbrev SpinRep (n : ℕ) := SpinTurns →* Matrix.unitaryGroup (Fin (n + 1)) ℂ

/-- DEFINITION, M4. The ordinary complex-linear representation underlying the unitary action. -/
def spinLinearAction {n : ℕ} (U : SpinRep n) :
    Representation ℂ SpinTurns (Fin (n + 1) → ℂ) where
  toFun g := Matrix.UnitaryGroup.toLin' (U g)
  map_one' := by rw [map_one, Matrix.UnitaryGroup.toLin'_one]; rfl
  map_mul' g h := by rw [map_mul, Matrix.UnitaryGroup.toLin'_mul]; rfl

/-- DEFINITION, M4. The ordered Cartesian basis of the traceless Hermitian 2 by 2
matrices. It fixes the spatial axes and their normalization. -/
def cartesianSpinBasis : Fin 3 → SpinMatrix 1 :=
  ![!![0, 1; 1, 0], !![0, -Complex.I; Complex.I, 0], !![1, 0; 0, -1]]

/-- DEFINITION, M4. The real Cartesian coefficient of `g† σᵢ g` in direction `σⱼ`,
using the trace pairing `Re tr(σⱼ σₖ)/2`. This fixes the rotation convention in covariance. -/
def turnCoefficient (g : SpinTurns) (i j : Fin 3) : ℝ :=
  (Matrix.trace (cartesianSpinBasis j * (g.val.conjTranspose * cartesianSpinBasis i * g.val))).re / 2

/-- DEFINITION, M4. Rotation covariance quantified over every lift of every proper rotation.
The physical identification of apparatus turns with these lifts and of readings with a
Hermitian vector is UNTRACED (the spin construction's M1 (a turn lifts to the multiplet,
OPL-0177) and A1–A4). -/
def VectorReadingCovariant {n : ℕ} (U : SpinRep n) (M : Fin 3 → SpinMatrix n) : Prop :=
  ∀ g : SpinTurns, ∀ i : Fin 3,
    (U g).val.conjTranspose * M i * (U g).val = ∑ j, turnCoefficient g i j • M j

/-- DEFINITION, M4. For a turn by angle `t` the defining matrix is
`cos(t/2) 1 - i sin(t/2) σᵢ`. -/
def axisTurnMatrix (i : Fin 3) (t : ℝ) : SpinMatrix 1 :=
  (Real.cos (t / 2) : ℂ) • 1 - (Complex.I * (Real.sin (t / 2) : ℂ)) • cartesianSpinBasis i

/-- DERIVED from the defining SU(2) matrices and the trigonometric identity. -/
private theorem axisTurnMatrix_mem (i : Fin 3) (t : ℝ) :
    axisTurnMatrix i t ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ := by
  have trig := Real.sin_sq_add_cos_sq (t / 2)
  unfold axisTurnMatrix
  generalize Real.cos (t / 2) = c at *
  generalize Real.sin (t / 2) = s at *
  rw [Matrix.mem_specialUnitaryGroup_iff, Matrix.mem_unitaryGroup_iff]
  constructor
  · ext a b
    fin_cases i <;> fin_cases a <;> fin_cases b <;>
      apply Complex.ext <;>
      norm_num [axisTurnMatrix, cartesianSpinBasis, Matrix.mul_apply, Matrix.star_apply,
        Fin.sum_univ_succ, Matrix.one_apply, Complex.mul_re, Complex.mul_im] <;>
      nlinarith
  · rw [Matrix.det_fin_two]
    fin_cases i <;> apply Complex.ext <;>
      norm_num [axisTurnMatrix, cartesianSpinBasis, Matrix.one_apply, Complex.mul_re, Complex.mul_im] <;>
      nlinarith

/-- DEFINITION, M4. The Hermitian generator convention is `i (d/dt)U(gᵢ(t))|₀`. -/
def turnGenerator {n : ℕ} (U : SpinRep n) (i : Fin 3) : SpinMatrix n :=
  fun a b => Complex.I * deriv
    (fun t : ℝ => (U ⟨axisTurnMatrix i t, axisTurnMatrix_mem i t⟩).val a b) 0
/-- The SU(2) highest-weight data required by M4. The three bases differ by proper
rotations and have the same diagonal readings. In the z basis the unnormalized raising
map takes each vector to the next. Differentiated vector covariance kills its double
commutator with the z reading, and a half-turn reverses the endpoint readings.
These are mathematical consequences to be proved from the representation hypotheses. -/
private def HasSpinLadderData {n : ℕ} (U : SpinRep n) (M : Fin 3 → SpinMatrix n) : Prop :=
  ∃ (e : ℕ → ℝ) (b : Fin 3 → Module.Basis (Fin (n + 1)) ℂ (Fin (n + 1) → ℂ))
      (raise : Module.End ℂ (Fin (n + 1) → ℂ)),
    (∀ i k, (M i).toLin' (b i k) = (e k : ℂ) • b i k) ∧
    (∀ i (k : Fin (n + 1)), (turnGenerator U i).toLin' (b i k) =
      (((k.val : ℝ) - (n : ℝ) / 2 : ℝ) : ℂ) • b i k) ∧
    (∀ (k : ℕ) (hk : k + 1 ≤ n),
      raise (b 2 ⟨k, by omega⟩) = b 2 ⟨k + 1, by omega⟩) ∧
    (∀ v, raise (raise ((M 2).toLin' v)) - (2 : ℂ) • raise ((M 2).toLin' (raise v)) +
      (M 2).toLin' (raise (raise v)) = 0) ∧
    e 0 + e n = 0

/-- M4, vector-reading card. Mathematical hypotheses: `U` is a continuous unitary
representation on ℂⁿ⁺¹, its underlying complex representation is irreducible, and the
three Hermitian readings obey the displayed SU(2) covariance. The generators are fixed
by differentiating this very action on the three Cartesian axis turns. The physical
identification with apparatus readings is conditional on the spin construction's M1
(a turn lifts to the multiplet, OPL-0177) and A1–A4 (UNTRACED);
in the trivial representation all three readings
vanish and the scalar need not be unique. -/
theorem vector_reading_is_spin_multiple {n : ℕ} (U : SpinRep n)
    (hcontinuous : Continuous U) (hirr : Representation.IsIrreducible (spinLinearAction U))
    (M : Fin 3 → SpinMatrix n) (hHermitian : ∀ i, (M i).IsHermitian)
    (hCov : VectorReadingCovariant U M) :
    ∃ γ : ℝ, ∀ i, M i = γ • turnGenerator U i := by
  have ladder : HasSpinLadderData U M := by
    -- GAP (true; pure mathematics): First: t ↦ U(gᵢ(t)) is differentiable, since a
    -- continuous one-parameter subgroup of U(n+1) is t ↦ exp(tA); not in Mathlib; proof:
    -- B = ∫₀^ε U(s) ds is invertible for small ε and U(t)B = ∫ₜ^{t+ε} U(s) ds. Without it
    -- `turnGenerator` is the junk value 0. Then the commutators [Jᵢ,Jⱼ] = iεᵢⱼₖJₖ and
    -- [Jᵢ,Mⱼ] = iεᵢⱼₖMₖ; irreducibility passes to the J's because the axis turns generate
    -- SU(2); then the ladder data, or Schur
    -- (`Representation.IsIrreducible.finrank_intertwiningMap_self`) on J² and J·M with
    -- [J²,[J²,M]] = 2(J²M + MJ²) − 4(J·M)J.
    -- Construct the SU(2) highest-weight basis from the irreducible continuous U.
    -- Differentiate vector covariance there to obtain [J₊,[J₊,M_z]]=0, and rotate the
    -- bases to the other two axes. The half-turn reversing z gives e(0) + e(n) = 0.
    sorry
  obtain ⟨e, b, raise, hM, hJ, step, double, endpoints⟩ := ladder
  have second (k : ℕ) (hk : k + 2 ≤ n) :
      e (k + 2) - e (k + 1) = e (k + 1) - e k := by
    let k₀ : Fin (n + 1) := ⟨k, by omega⟩
    let k₁ : Fin (n + 1) := ⟨k + 1, by omega⟩
    let k₂ : Fin (n + 1) := ⟨k + 2, by omega⟩
    have hr₀ : raise (b 2 k₀) = b 2 k₁ := step k (by omega)
    have hr₁ : raise (b 2 k₁) = b 2 k₂ := step (k + 1) hk
    have h := double (b 2 k₀)
    simp only [hM, hr₀, hr₁, map_smul, smul_smul, ← sub_smul, ← add_smul] at h
    have c := (smul_eq_zero.mp h).resolve_right ((b 2).ne_zero k₂)
    have cz : (e k : ℂ) - 2 * (e (k + 1) : ℂ) + (e (k + 2) : ℂ) = 0 := c
    have cr : e k - 2 * e (k + 1) + e (k + 2) = 0 := by exact_mod_cast cz
    linarith
  let γ := e 1 - e 0
  have successive (k : ℕ) (hk : k + 1 ≤ n) : e (k + 1) - e k = γ := by
    induction k with
    | zero => rfl
    | succ k ih => exact (second k hk).trans (ih (by omega))
  have affine (k : ℕ) (hk : k ≤ n) : e k = e 0 + (k : ℝ) * γ := by
    induction k with
    | zero => simp
    | succ k ih =>
      have prev := ih (by omega)
      have slope := successive k hk
      push_cast
      linarith
  have offset := affine n le_rfl
  refine ⟨γ, fun i => Matrix.toLin'.injective ?_⟩
  apply (b i).ext
  intro k
  rw [← algebraMap_smul ℂ γ (turnGenerator U i), map_smul, LinearMap.smul_apply, hM, hJ, smul_smul]
  congr 1
  change (e k : ℂ) = (γ : ℂ) * (((k.val : ℝ) - (n : ℝ) / 2 : ℝ) : ℂ)
  exact_mod_cast (show e k = γ * ((k.val : ℝ) - (n : ℝ) / 2) by
    have value := affine k.val (by omega)
    nlinarith)

/-- DEFINITION, M4. Four unrestricted real numbers give the two real diagonal entries
and the real and imaginary parts of the upper off-diagonal entry of a Hermitian matrix. -/
def hermitianCoordinates (c : Fin 4 → ℝ) : SpinMatrix 1 :=
  !![(c 0 : ℂ), ⟨c 1, c 2⟩; ⟨c 1, -c 2⟩, (c 3 : ℂ)]

/-- DERIVED by conjugation of the coordinate matrix. -/
private theorem coordinatesHermitian (c : Fin 4 → ℝ) : (hermitianCoordinates c).IsHermitian := by
  apply Matrix.IsHermitian.ext
  intro i j
  fin_cases i <;> fin_cases j <;> apply Complex.ext <;> simp [hermitianCoordinates]

/-- Independent preparation means that every pair of outcome labels has a nonzero common
eigenvector. The reading maps are Hermitian (symmetric for the complex inner product), and
different labels of each reading have different eigenvalues. These are mathematical
hypotheses. DERIVED: distinct pairs give orthogonal vectors, so the product of the outcome
counts is a lower bound for dimension. This also applies to commuting readings. Identifying
these outcomes with physically preparable states is UNTRACED (spin M1, A1–A4). -/
theorem independently_preparable_joint_readings {E α β : Type*}
    [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [Fintype α] [Fintype β] (A B : E →ₗ[ℂ] E)
    (hA : A.IsSymmetric) (hB : B.IsSymmetric)
    (a : α → ℂ) (b : β → ℂ) (ha : Function.Injective a) (hb : Function.Injective b)
    (prepare : ∀ p : α × β, ∃ v : E, v ≠ 0 ∧ A v = a p.1 • v ∧ B v = b p.2 • v) :
    Fintype.card α * Fintype.card β ≤ Module.finrank ℂ E := by
  classical
  choose v hv h₁ h₂ using prepare
  have independent : LinearIndependent ℂ v := by
    apply linearIndependent_of_ne_zero_of_inner_eq_zero hv
    intro p q hpq
    by_cases h : p.1 = q.1
    · have h' : p.2 ≠ q.2 := fun e => hpq (Prod.ext h e)
      exact hB.orthogonalFamily_eigenspaces.pairwise (hb.ne h'.symm)
        (Module.End.mem_eigenspace_iff.mpr (h₂ q)) (v p)
        (Module.End.mem_eigenspace_iff.mpr (h₂ p))
    · exact hA.orthogonalFamily_eigenspaces.pairwise (ha.ne (Ne.symm h))
        (Module.End.mem_eigenspace_iff.mpr (h₁ q)) (v p)
        (Module.End.mem_eigenspace_iff.mpr (h₁ p))
  simpa using independent.fintype_card_le_finrank

/-- §3.5. UNTRACED `hSplit` is the exported dependence of the spin energy and
the common charge energy on their respective arguments (page §11). Electric and P7-only
magnetic settings are substitutions. DERIVED E1 differentiates the constant splitting. -/
theorem uncoupled_spin_slope {σ : Type*} (H : σ → ℝ → ℝ) (common : ℝ → ℝ)
    (spin : σ → ℝ) (hSplit : ∀ s x, H s x = common x + spin s)
    (s₁ s₂ : σ) (x : ℝ) :
    -(1/2 : ℝ) * deriv (fun y => H s₁ y - H s₂ y) x = 0 := by
  have h : (fun y => H s₁ y - H s₂ y) = fun _ => spin s₁ - spin s₂ := by
    funext y
    rw [hSplit, hSplit]
    ring
  rw [h, (Patterns.Analysis.Receivers.receiver_centre_fixed_controls
    (spin s₁ - spin s₂) x).hasDerivAt.deriv]
  simp

-- STOP: Converting the spin direction into a turn rate requires M3.

section ModalSampler
open Real MeasureTheory Patterns.Analysis.Spectra

/-- Spatial sampler at clock reading τ, before averaging over the fundamental period. -/
noncomputable def profileSampler (p : ℝ → ℝ) (S : Finset ℕ) (a b c d : ℕ → ℝ)
    (α v L τ : ℝ) : ℝ :=
  α * ∫ x in (0:ℝ)..L, p x *
    (wave S a c v L τ x * waveDot S b d v L τ x - wave S b d v L τ x * waveDot S a c v L τ x)

/-- Cosine harmonics on the full fixed-end interval. -/
noncomputable def samplerHarmonic (L : ℝ) (j : ℕ) (x : ℝ) : ℝ := cos (j * (π / L * x))

/-- Fourier cosine coefficients, including the separately normalized constant coefficient. -/
noncomputable def samplerCoeff (p : ℝ → ℝ) (L : ℝ) (j : ℕ) : ℝ :=
  (if j = 0 then 1 else 2) / L * ∫ x in (0:ℝ)..L, p x * samplerHarmonic L j x

/-- A finite cosine profile with arbitrary positive and odd indices and an optional DC component. -/
noncomputable def samplerPolynomial (w : ℕ →₀ ℝ) (L x : ℝ) : ℝ :=
  ∑ k ∈ w.support, w k * samplerHarmonic L k x

/-- DERIVED by interval cosine orthogonality on hL. -/
private lemma samplerPolynomial_coeff (w : ℕ →₀ ℝ) {L : ℝ} (hL : 0 < L) (j : ℕ) :
    samplerCoeff (samplerPolynomial w L) L j = w j := by
  have hi (k : ℕ) : (∫ x in (0:ℝ)..L, samplerHarmonic L k x * samplerHarmonic L j x) =
      if k = j then (if j = 0 then L else L / 2) else 0 := by
    unfold samplerHarmonic
    rw [integral_rescale hL (fun x => cos (k * x) * cos (j * x))]
    by_cases hk : k = 0
    · subst k
      simp only [Nat.cast_zero, zero_mul, cos_zero, one_mul]
      have h := integral_cos_int_pi (j : ℤ)
      simp only [Int.cast_natCast, Nat.cast_eq_zero] at h
      rw [h]
      by_cases hj : j = 0
      · subst j; simp [Real.pi_ne_zero]
      · simp [hj, Ne.symm hj]
    · by_cases hj : j = 0
      · subst j
        simp only [Nat.cast_zero, zero_mul, cos_zero, mul_one]
        have h := integral_cos_int_pi (k : ℤ)
        simp [hk] at h
        simp [hk]
      · rw [integral_cos_cos_pi (Nat.pos_of_ne_zero hk) (Nat.pos_of_ne_zero hj)]
        by_cases hkj : k = j
        · simp [hkj, hj]; field_simp
        · simp [hkj]
  unfold samplerCoeff samplerPolynomial
  simp_rw [Finset.sum_mul, mul_assoc]
  rw [intervalIntegral.integral_finsetSum (fun k _ => (show Continuous
    (fun x => w k * (samplerHarmonic L k x * samplerHarmonic L j x)) by
      unfold samplerHarmonic; fun_prop).intervalIntegrable _ _)]
  simp_rw [intervalIntegral.integral_const_mul, hi, mul_ite, mul_zero]
  rw [Finset.sum_ite_eq']
  by_cases hj : j ∈ w.support
  · rw [ite_eq_left hj]; split_ifs <;> field_simp
  · have := Finsupp.notMem_support_iff.mp hj
    simp [hj, this]

/-- DERIVED by finite linearity of the spatial integral under hp. -/
private lemma profileSampler_expand {α v L : ℝ} (S : Finset ℕ) (a b c d : ℕ → ℝ)
    (p : ℝ → ℝ) (hp : IntervalIntegrable p volume 0 L) :
    profileSampler p S a b c d α v L = fun τ => α * ∑ n ∈ S, ∑ m ∈ S,
      (∫ x in (0:ℝ)..L, p x * (sin (n*π/L*x) * sin (m*π/L*x))) * cross a b c d v L n m τ := by
  let f (n : ℕ) (x : ℝ) := sin (n * π / L * x)
  let g (n m : ℕ) := ∫ x in (0:ℝ)..L, p x * (f n x * f m x)
  have hij (n m : ℕ) : IntervalIntegrable (fun x => p x * (f n x * f m x)) volume 0 L :=
    hp.mul_continuousOn (by dsimp [f]; fun_prop)
  change profileSampler p S a b c d α v L = fun τ => α * ∑ n ∈ S, ∑ m ∈ S,
      g n m * cross a b c d v L n m τ
  funext τ
  unfold profileSampler
  congr 1
  simp_rw [circulation_expand, Finset.mul_sum, ← mul_assoc (p _) (_ * _)]
  rw [intervalIntegral.integral_finsetSum (fun n _ =>
      by simpa only [Finset.sum_fn, f] using (IntervalIntegrable.sum S (fun m _ => (hij n m).mul_const (cross a b c d v L n m τ))))]
  apply Finset.sum_congr rfl
  intro n _
  rw [intervalIntegral.integral_finsetSum (fun m _ => (hij n m).mul_const _)]
  simp [g, f, intervalIntegral.integral_mul_const]

/-- DERIVED on hL, hv, hS and hp using orthogonality of the time modes. -/
private lemma profileSampler_fourier {α v L : ℝ} (hL : 0 < L) (hv : 0 < v)
    (S : Finset ℕ) (hS : ∀ n ∈ S, 0 < n) (a b c d : ℕ → ℝ) (p : ℝ → ℝ)
    (hp : IntervalIntegrable p volume 0 L) :
    periodAverage v L (profileSampler p S a b c d α v L) =
      samplerCoeff p L 0 * ∑ n ∈ S, modalJ a b c d α v L n -
        (∑ n ∈ S, samplerCoeff p L (2*n) * modalJ a b c d α v L n) / 2 := by
  let f (n : ℕ) (x : ℝ) := sin (n * π / L * x)
  let g (n m : ℕ) := ∫ x in (0:ℝ)..L, p x * (f n x * f m x)
  have hsp : profileSampler p S a b c d α v L = fun τ => α * ∑ n ∈ S, ∑ m ∈ S,
      g n m * cross a b c d v L n m τ := profileSampler_expand S a b c d p hp
  have hsum : periodAverage v L (fun τ => α * ∑ n ∈ S, ∑ m ∈ S, g n m * cross a b c d v L n m τ) =
      α * ∑ n ∈ S, ∑ m ∈ S, g n m * periodAverage v L (cross a b c d v L n m) :=
    Quarks.Up.Electric.Lemma.periodAverage_sum (v := v) (L := L) S g _ (cont_cross a b c d v L) α
  rw [hsp, hsum]
  have hdiag (n : ℕ) (hn : n ∈ S) : (∑ m ∈ S, g n m * periodAverage v L (cross a b c d v L n m)) =
      g n n * (om v L n * (a n * d n - b n * c n)) := by
    rw [Finset.sum_eq_single n, periodAverage_cross hL hv _ _ _ _ (hS n hn) (hS n hn), ite_eq_left rfl]
    · intro m hm hmn
      rw [periodAverage_cross hL hv _ _ _ _ (hS n hn) (hS m hm), ite_eq_right hmn.symm, mul_zero]
    · exact fun h => (h hn).elim
  rw [Finset.sum_congr rfl hdiag, Finset.mul_sum, Finset.mul_sum, Finset.sum_div,
    ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro n hn
  have hsin : ∀ x, p x * (f n x * f n x) = (p x - p x * samplerHarmonic L (2*n) x) / 2 := by
    intro x
    have hc : samplerHarmonic L (2*n) x = cos (2 * (n * π / L * x)) := by
      unfold samplerHarmonic; congr 1; push_cast; ring
    rw [hc, Real.cos_two_mul', ← sq]
    dsimp [f]
    linear_combination (p x / 2) * (Real.sin_sq_add_cos_sq (n * π / L * x))
  dsimp only [g]
  simp_rw [hsin]
  rw [intervalIntegral.integral_div, intervalIntegral.integral_sub hp
    (hp.mul_continuousOn (by unfold samplerHarmonic; fun_prop))]
  have hn2 : 2*n ≠ 0 := by have := hS n hn; omega
  have hzero : samplerCoeff p L 0 = 1/L * ∫ x in (0:ℝ)..L, p x := by
    simp [samplerCoeff, samplerHarmonic]
  have heven : samplerCoeff p L (2*n) =
      2/L * ∫ x in (0:ℝ)..L, p x * samplerHarmonic L (2*n) x := by simp [samplerCoeff, hn2]
  rw [hzero, heven]
  generalize (∫ x in (0:ℝ)..L, p x) = M
  generalize (∫ x in (0:ℝ)..L, p x * samplerHarmonic L (2*n) x) = N
  simp only [modalJ, Xc, Vc, mul_zero, cos_zero, sin_zero, mul_one, zero_add, add_zero]
  field_simp

set_option maxHeartbeats 800000 in
/-- DERIVED on hL, hv, hS. Apply E2 to each even harmonic in the actual profile. -/
private lemma finiteProfile_mean {α v L : ℝ} (hL : 0 < L) (hv : 0 < v)
    (S : Finset ℕ) (hS : ∀ n ∈ S, 0 < n) (a b c d : ℕ → ℝ) (w : ℕ →₀ ℝ) :
    periodAverage v L (profileSampler (samplerPolynomial w L) S a b c d α v L) =
        w 0 * ∑ n ∈ S, modalJ a b c d α v L n -
          (∑ n ∈ S, w (2*n) * modalJ a b c d α v L n) / 2 := by
  let J := modalJ a b c d α v L
  let P (k : ℕ) := profileSampler (samplerHarmonic L k) S a b c d α v L
  have hc (k : ℕ) : Continuous (P k) := by
    dsimp only [P]
    rw [profileSampler_expand S a b c d _ ((show Continuous (samplerHarmonic L k) by
      unfold samplerHarmonic; fun_prop).intervalIntegrable _ _)]
    exact continuous_const.mul (continuous_finsetSum _ fun n _ =>
      continuous_finsetSum _ fun m _ => continuous_const.mul (cont_cross _ _ _ _ _ _ n m))
  have htime (τ : ℝ) : profileSampler (samplerPolynomial w L) S a b c d α v L τ =
      ∑ k ∈ w.support, w k * P k τ := by
    dsimp only [P, profileSampler, samplerPolynomial]
    simp_rw [Finset.sum_mul, mul_assoc]
    rw [intervalIntegral.integral_finsetSum (fun k _ => (show Continuous
      (fun x => w k * (samplerHarmonic L k x * (wave S a c v L τ x * waveDot S b d v L τ x -
        wave S b d v L τ x * waveDot S a c v L τ x))) by
      unfold samplerHarmonic wave waveDot; fun_prop).intervalIntegrable _ _)]
    simp_rw [intervalIntegral.integral_const_mul, Finset.mul_sum]
    apply Finset.sum_congr rfl; intro k _; ring
  have hmean : periodAverage v L (profileSampler (samplerPolynomial w L) S a b c d α v L) =
      ∑ k ∈ w.support, w k * periodAverage v L (P k) := by
    unfold periodAverage
    simp_rw [htime]
    rw [intervalIntegral.integral_finsetSum (fun k _ => ((hc k).const_mul _).intervalIntegrable _ _)]
    simp_rw [intervalIntegral.integral_const_mul, Finset.mul_sum]
    apply Finset.sum_congr rfl; intro k _; ring
  have hsingle (k : ℕ) : periodAverage v L (P k) =
      (if k = 0 then ∑ n ∈ S, J n else 0) -
        (∑ n ∈ S, if k = 2*n then J n else 0) / 2 := by
    by_cases he : ∃ m : ℕ, 0 < m ∧ k = 2*m
    · obtain ⟨m, hm, rfl⟩ := he
      have hP : P (2*m) = weightedCirculation S a b c d α v L m := by
        have arg (x : ℝ) : samplerHarmonic L (2*m) x = cos (2*m*π*x/L) := by
          unfold samplerHarmonic; congr 1; push_cast; ring
        funext τ
        simp only [P, profileSampler, weightedCirculation, arg]
      rw [hP, Patterns.Analysis.Spectra.signed_cosine_readout hL hv S hS a b c d hm]
      simp [Nat.ne_of_gt hm, Finset.sum_ite_eq, J, neg_div]
    · have hcj (j : ℕ) : samplerCoeff (samplerHarmonic L k) L j = if k = j then 1 else 0 := by
        have hsingleProfile : samplerPolynomial (Finsupp.single k 1) L = samplerHarmonic L k := by
          funext x; simp [samplerPolynomial]
        rw [← hsingleProfile, samplerPolynomial_coeff _ hL]
        simp [Finsupp.single_apply]
      dsimp only [P]
      rw [profileSampler_fourier hL hv S hS a b c d _ ((show Continuous (samplerHarmonic L k) by
        unfold samplerHarmonic; fun_prop).intervalIntegrable _ _)]
      simp_rw [hcj, ite_mul, one_mul, zero_mul]
      rfl
  rw [hmean]
  simp_rw [hsingle, mul_sub, mul_ite, mul_zero, ← mul_div_assoc, Finset.mul_sum, mul_ite, mul_zero]
  rw [Finset.sum_sub_distrib, Finset.sum_ite_eq', ← Finset.sum_div, Finset.sum_comm]
  have heval (j : ℕ) (z : ℝ) : (if j ∈ w.support then w j * z else 0) = w j * z := by
    split_ifs with hj
    · rfl
    · rw [Finsupp.notMem_support_iff.mp hj, zero_mul]
  simp only [Finset.sum_ite_eq', heval, J]
  by_cases hz : 0 ∈ w.support
  · simp [hz]
  · simp [hz, Finsupp.notMem_support_iff.mp hz]


/-- M5. For all finite interval waves, E2 gives the even sample (zero for an absent line).
All interval-integrable profiles read only their constant coefficient and the even coefficients
of occupied modes. The formula for finite profiles uses their supplied coefficients directly.
The value-plane reflection acts at each point and preserves the spatial energy integral.
Every real reading has a neutral finite-energy witness. The physical interpretation is
conditional on electric P1–P6 and the sampler identification P9 (UNTRACED). -/
theorem sampled_readout_general {α v L : ℝ} (hL : 0 < L) (hv : 0 < v)
    (S : Finset ℕ) (hS : ∀ n ∈ S, 0 < n) (a b c d : ℕ → ℝ) :
    (periodAverage v L (weightedCirculation S a b c d α v L 0) = ∑ n ∈ S, modalJ a b c d α v L n) ∧
    (∀ (p : ℝ → ℝ), IntervalIntegrable p volume 0 L →
      periodAverage v L (profileSampler p S a b c d α v L) =
        samplerCoeff p L 0 * ∑ n ∈ S, modalJ a b c d α v L n -
          (∑ n ∈ S, samplerCoeff p L (2*n) * modalJ a b c d α v L n) / 2) ∧
    (∀ w : ℕ →₀ ℝ, periodAverage v L (profileSampler (samplerPolynomial w L) S a b c d α v L) =
        w 0 * ∑ n ∈ S, modalJ a b c d α v L n -
          (∑ n ∈ S, w (2*n) * modalJ a b c d α v L n) / 2) ∧
    (∀ x τ : ℝ, Quarks.Core.Types.Electric.density S a (-b) c (-d) α v L x τ =
      -Quarks.Core.Types.Electric.density S a b c d α v L x τ) ∧
    (∀ τ : ℝ, Quarks.Up.Electric.waveEnergy S a (-b) c (-d) α v L τ =
      Quarks.Up.Electric.waveEnergy S a b c d α v L τ) ∧
    (∀ x τ : ℝ, Quarks.Core.Types.Electric.density S a 0 c 0 α v L x τ = 0) ∧
    (α ≠ 0 → ∀ k j : ℕ, 0 < k → 0 < j → k ≠ j → ∀ r : ℝ,
      ∃ (lines : Finset ℕ) (A D : ℕ → ℝ), lines = {k,j} ∧ Quarks.Core.H.EL_P6 v L A 0 0 D ∧
      (∑ n ∈ lines, modalJ A 0 0 D α v L n) = 0 ∧
      periodAverage v L (weightedCirculation lines A 0 0 D α v L k) = r) := by
  have hX (n : ℕ) (τ : ℝ) : Xc (-b) (-d) v L n τ = -Xc b d v L n τ := by
    simp only [Xc, Pi.neg_apply]; ring
  have hV (n : ℕ) (τ : ℝ) : Vc (-b) (-d) v L n τ = -Vc b d v L n τ := by
    simp only [Vc, Pi.neg_apply]; ring
  have hVwave (τ x : ℝ) : waveDot S (-b) (-d) v L τ x = -waveDot S b d v L τ x := by
    simp [waveDot, hV, Finset.sum_neg_distrib]
  refine ⟨?_, profileSampler_fourier hL hv S hS a b c d, ?_, ?_, ?_, ?_, ?_⟩
  · have hconstant : weightedCirculation S a b c d α v L 0 =
        fun _ => ∑ n ∈ S, modalJ a b c d α v L n := by
      funext τ
      simp only [weightedCirculation, Nat.cast_zero, mul_zero, zero_mul, zero_div, cos_zero, one_mul]
      exact Quarks.Up.Electric.Closed.modal_additivity_closed α v L hL S hS a b c d τ
    rw [hconstant, periodAverage, intervalIntegral.integral_const, smul_eq_mul, sub_zero]
    have hω : 0 < om v L 1 := by unfold om; positivity
    field_simp
  · exact finiteProfile_mean hL hv S hS a b c d
  · intro x τ
    have hU : wave S (-b) (-d) v L τ x = -wave S b d v L τ x := by
      simp [wave, hX, Finset.sum_neg_distrib]
    change α * (wave S a c v L τ x * waveDot S (-b) (-d) v L τ x -
        wave S (-b) (-d) v L τ x * waveDot S a c v L τ x) = _
    rw [hU, hVwave]
    change _ = -(α * (wave S a c v L τ x * waveDot S b d v L τ x -
      wave S b d v L τ x * waveDot S a c v L τ x))
    ring
  · intro τ
    have hD (x : ℝ) : Quarks.Core.Types.Electric.waveDot S (-b) (-d) v L τ x =
        -Quarks.Core.Types.Electric.waveDot S b d v L τ x := hVwave τ x
    have hX' (n : ℕ) : Quarks.Core.Types.Electric.Xc (-b) (-d) v L n τ =
        -Quarks.Core.Types.Electric.Xc b d v L n τ := hX n τ
    simp only [Quarks.Up.Electric.waveEnergy, Quarks.Up.Electric.waveSlope, hD, hX', mul_neg,
      Finset.sum_neg_distrib, neg_sq]
  · intro x τ
    simp [Quarks.Core.Types.Electric.density, Quarks.Core.Types.Electric.wave,
      Quarks.Core.Types.Electric.waveDot, Quarks.Core.Types.Electric.Xc, Quarks.Core.Types.Electric.Vc]
  · intro hα k j hk hj hkj r
    let A (n : ℕ) : ℝ := if n ∈ ({k,j} : Finset ℕ) then 1 else 0
    let D (n : ℕ) : ℝ := if n ∈ ({k,j} : Finset ℕ) then
      (if n = k then -2*r else 2*r) / (α*L/2 * om v L n) else 0
    have hpair : ∀ n ∈ ({k,j} : Finset ℕ), 0 < n := by
      intro n hn; simp only [Finset.mem_insert, Finset.mem_singleton] at hn
      rcases hn with rfl | rfl <;> assumption
    have hJ (n : ℕ) (hn : n ∈ ({k,j} : Finset ℕ)) :
        modalJ A 0 0 D α v L n = if n = k then -2*r else 2*r := by
      have hω : 0 < om v L n := by have := hpair n hn; unfold om; positivity
      have hmem : n = k ∨ n = j := by simpa using hn
      simp [modalJ, Xc, Vc, A, D, hmem]
      field_simp
    refine ⟨{k,j}, A,D,rfl,?_,?_,?_⟩
    · apply summable_of_ne_finset_zero (s := {k,j})
      intro n hn
      have hmem : ¬ (n = k ∨ n = j) := by simpa using hn
      simp [A, D, hmem]
    · rw [Finset.sum_pair hkj, hJ k (by simp), hJ j (by simp)]
      simp [hkj.symm]
    · rw [Patterns.Analysis.Spectra.signed_cosine_readout hL hv {k,j} hpair A 0 0 D hk,
        ite_eq_left (by simp), hJ k (by simp)]
      simp

end ModalSampler

/-- §3.8, M7. UNTRACED MG-P11 (`hSample`) identifies the measured mean.
`hMoment` defines the energy slope. `hE`, `hp` specify its mathematical domain. -/
theorem susceptibility_identity {ι : Type*} (s : Finset ι) (E p μ : ι → ℝ → ℝ)
    (M : ℝ → ℝ) (vol B : ℝ) (hE : ∀ i ∈ s, ContDiff ℝ 2 (E i))
    (hp : ∀ i ∈ s, ContDiff ℝ 1 (p i))
    (hMoment : ∀ i ∈ s, μ i = fun x => -deriv (E i) x)
    (hSample : M = fun x => vol⁻¹ * ∑ i ∈ s, p i x * μ i x) :
    deriv M B = vol⁻¹ * ∑ i ∈ s,
      (deriv (p i) B * μ i B - p i B * deriv (deriv (E i)) B) := by
  rw [hSample]
  apply HasDerivAt.deriv
  apply HasDerivAt.const_mul
  apply HasDerivAt.fun_sum
  intro i hi
  rw [hMoment i hi, sub_eq_add_neg, ← mul_neg]
  exact (((hp i hi).differentiable (by decide) B).hasDerivAt.mul
    (((show ContDiff ℝ 1 (deriv (E i)) from (hE i hi).deriv').differentiable (by decide) B).hasDerivAt.neg))

-- STOP: An axial impulse delivered to a rod requires M6 and the momentum check a3.

def spatialDiv (b : SpaceTime → V3) (z : SpaceTime) : ℝ :=
  ∑ i, fderiv ℝ (fun y => b y i) z (m1Space i)

set_option backward.isDefEq.respectTransparency false in
/-- §3.9, M8. DERIVED by symmetry of the second derivative at the arbitrary point `z`.
`ha` is regularity there. UNTRACED P7 identifies the calibrated B with a constant
multiple of this curl (`hB`). Taking scale one gives div(curl a) itself. -/
theorem curl_has_no_source (a B : SpaceTime → V3) (z : SpaceTime) (scale : ℝ)
    (ha : ContDiffAt ℝ 2 a z) (hB : B = fun y => scale • m1Curl a y) :
    spatialDiv B z = 0 := by
  let D := fun (i j : Fin 3) (y : SpaceTime) => fderiv ℝ a y (m1Space i) j
  let H := fderiv ℝ (fderiv ℝ a) z
  have hd := (ha.fderiv_right (m := 1) (by decide)).differentiableAt (by decide)
  have first (i j : Fin 3) : HasFDerivAt (D i j)
      ((ContinuousLinearMap.proj j).comp (H.flip (m1Space i))) z := by
    have h := hd.hasFDerivAt.clm_apply (hasFDerivAt_const (𝕜 := ℝ) (m1Space i) z)
    simpa [D, H, Function.comp_def] using (hasFDerivAt_apply j _).comp z h
  have entry (i j k : Fin 3) :
      fderiv ℝ (fun y => scale * (D i j y - D j i y)) z (m1Space k) =
        scale * (H (m1Space k) (m1Space i) j - H (m1Space k) (m1Space j) i) := by
    exact congrArg (fun f : SpaceTime →L[ℝ] ℝ => f (m1Space k))
      (((first i j).sub (first j i)).const_mul scale).fderiv
  subst B
  rw [spatialDiv, Fin.sum_univ_three]
  change fderiv ℝ (fun y => scale * (D 1 2 y - D 2 1 y)) z (m1Space 0) +
    fderiv ℝ (fun y => scale * (D 2 0 y - D 0 2 y)) z (m1Space 1) +
    fderiv ℝ (fun y => scale * (D 0 1 y - D 1 0 y)) z (m1Space 2) = 0
  have symm := ha.isSymmSndFDerivAt (by simp)
  simp only [entry]
  dsimp only [H]
  rw [symm (m1Space 1) (m1Space 0), symm (m1Space 2) (m1Space 0),
      symm (m1Space 2) (m1Space 1)]
  ring

/-! ## Instances -/

/-- Instance of `path_comparison_centre_force` with vanishing spatial comparison. DERIVED on hΩ and hx, UNTRACED P7 for the interaction. -/
theorem scalar_comparison_force (J : ℝ) {Ω : SpaceTime → ℝ} {x : ℝ → V3} {t : ℝ}
    (hΩ : DifferentiableAt ℝ Ω (t, x t)) (hx : DifferentiableAt ℝ x t) :
    m1EulerLagrange (m1LInt J Ω (fun _ => 0)) x t = J • (-m1Grad Ω (t, x t)) := by
  have hz : m1Curl (fun _ => 0) (t, x t) = 0 := by ext i; fin_cases i <;> simp [m1Curl]
  simpa [m1Force, m1Time, hz] using
    (path_comparison_centre_force J rfl hΩ (differentiableAt_const (c := (0 : V3))) hx).1

/-- Instance of `vector_reading_is_spin_multiple` at n = 1. The three rows of `c`
supply twelve real coefficients, four per Hermitian reading. Their covariant triples
have a single common real scale. The general M4 multiplicity gap is inherited.
The only physical interpretation premises are the spin construction's M1 (a turn lifts
to the multiplet, OPL-0177) and A1–A4 (UNTRACED). -/
theorem twelve_real_coefficients_one_scale (U : SpinRep 1) (hc : Continuous U)
    (hi : Representation.IsIrreducible (spinLinearAction U))
    (c : Fin 3 → Fin 4 → ℝ)
    (hCov : VectorReadingCovariant U (fun i => hermitianCoordinates (c i))) :
    ∃ γ : ℝ, ∀ i, hermitianCoordinates (c i) = γ • turnGenerator U i :=
  vector_reading_is_spin_multiple U hc hi _ (fun i => coordinatesHermitian (c i)) hCov

/-- Instance of `independently_preparable_joint_readings` at two outcomes for each reading.
DERIVED from the same preparation and Hermiticity hypotheses. -/
theorem two_independent_binary_readings_need_four {E : Type*}
    [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    (A B : E →ₗ[ℂ] E) (hA : A.IsSymmetric) (hB : B.IsSymmetric)
    (a b : Fin 2 → ℂ) (ha : Function.Injective a) (hb : Function.Injective b)
    (prepare : ∀ p : Fin 2 × Fin 2, ∃ v : E, v ≠ 0 ∧
      A v = a p.1 • v ∧ B v = b p.2 • v) : 4 ≤ Module.finrank ℂ E := by
  simpa using independently_preparable_joint_readings A B hA hB a b ha hb prepare

section
open Real MeasureTheory Patterns.Analysis.Spectra

/-- TOY CALCULATION (not load bearing). This is a toy calculation to help explain the
general result above. It is not load bearing and is not required for the proof. Instance
of `sampled_readout_general` and E2 at L = π, v = 1, α = 2/π, lines {1, 2} with
circulations +1 and −1; listed for the author (SPEC, Listed (2)).
The three means use the constant, second and fourth spatial harmonics. -/
theorem sampled_readout_two_line :
    let W := fun k => periodAverage 1 π
      (weightedCirculation {1,2} Pilot.R.Samp.tmA₁ 0 0 Pilot.R.Samp.tmD₂ (2/π) 1 π k)
    W 0 = 0 ∧ W 1 = -1/2 ∧ W 2 = 1/2 := by
  obtain ⟨_, h₁, h₂, _⟩ := Pilot.Closed.E_IMAGE_twomode
  change modalJ Pilot.R.Samp.tmA₁ 0 0 Pilot.R.Samp.tmD₂ (2/π) 1 π 1 = 1 at h₁
  change modalJ Pilot.R.Samp.tmA₁ 0 0 Pilot.R.Samp.tmD₂ (2/π) 1 π 2 = -1 at h₂
  obtain ⟨hdc, _⟩ := sampled_readout_general (α := 2/π) pi_pos one_pos {1,2} (by decide)
    Pilot.R.Samp.tmA₁ 0 0 Pilot.R.Samp.tmD₂
  have hpos (k : ℕ) (hk : 0 < k) := Patterns.Analysis.Spectra.signed_cosine_readout
    (α := 2/π) pi_pos (v := 1) one_pos {1,2} (by decide) Pilot.R.Samp.tmA₁ 0 0 Pilot.R.Samp.tmD₂ hk
  exact ⟨by simpa [Finset.sum_pair (by decide : (1:ℕ) ≠ 2), h₁, h₂] using hdc,
    by simpa [h₁] using hpos 1 one_pos, by simpa [h₂] using hpos 2 two_pos⟩

/-- §3.6. General over every index set of preparations and every pair; uses
`sampled_readout_general`. Two arbitrary whole preparations on
one interval share the zero-mean profile (`h₀`). UNTRACED P9 (`hP9`) is the common
positive-channel energy −ΛWB/2. hSlope defines the signed moment. The denominator condition applies only to the ratio.
For neutron/proton the additional preparation data are ΣJₙ = 0 and ΣJₚ = 1. -/
theorem sampled_pair_moments {ι : Type*} {α v L Λ : ℝ} (hL : 0 < L) (hv : 0 < v)
    (S : ι → Finset ℕ) (hS : ∀ i n, n ∈ S i → 0 < n) (a b c d : ι → ℕ → ℝ)
    (w : ℕ →₀ ℝ) (h₀ : w 0 = 0) (μ : ι → ℝ) (H : ι → ℝ → ℝ) (B : ℝ)
    (hSlope : ∀ i, μ i = -deriv (H i) B)
    (hP9 : ∀ i, H i = fun x => (-Λ * periodAverage v L
      (profileSampler (samplerPolynomial w L) (S i) (a i) (b i) (c i) (d i) α v L) / 2) * x)
    (i j : ι) (hj : μ j ≠ 0) :
    let D := fun k => ∑ n ∈ S k, w (2*n) *
      Patterns.Analysis.Spectra.modalJ (a k) (b k) (c k) (d k) α v L n
    μ j = -(Λ/4) * D j ∧ D i / D j = μ i / μ j := by
  dsimp only
  have readMoment (k : ι) := (sampled_readout_general (α := α) hL hv (S k) (hS k)
    (a k) (b k) (c k) (d k)).2.2.1 w
  have eqn (k : ι) : μ k = -(Λ/4) * ∑ n ∈ S k, w (2*n) *
      Patterns.Analysis.Spectra.modalJ (a k) (b k) (c k) (d k) α v L n := by
    rw [hSlope, hP9, ((hasDerivAt_id' B).const_mul _).deriv, readMoment k, h₀]
    ring
  refine ⟨eqn j, ?_⟩
  rw [eqn j] at hj
  rw [eqn i, eqn j]
  exact (mul_div_mul_left _ _ (mul_ne_zero_iff.mp hj).1).symm

end

/-- §3.8, M7. A class on which each sign occurs (every finite fixed population, every
volume, every c > 0, every B); uses `susceptibility_identity`. UNTRACED MG-P11 is
instantiated with fixed normalized populations and common quadratic energy of either curvature.
`hvol`, `hc`, `hw`, `hn` specify volume, magnitude and populations. -/
theorem susceptibility_signs {ι : Type*} (s : Finset ι) (w : ι → ℝ) (vol c B : ℝ)
    (hvol : 0 < vol) (hc : 0 < c) (_hw : ∀ i ∈ s, 0 ≤ w i) (hn : ∑ i ∈ s, w i = 1) :
    let M := fun k x : ℝ => vol⁻¹ * ∑ i ∈ s, w i * (-(deriv (fun y : ℝ => k * y^2 / 2) x))
    0 < deriv (M (-c)) B ∧ deriv (M c) B < 0 := by
  dsimp only
  have each (k : ℝ) :
      deriv (fun x => vol⁻¹ * ∑ i ∈ s, w i * (-(deriv (fun y : ℝ => k * y^2 / 2) x))) B =
        vol⁻¹ * (-k) := by
    have slope : deriv (fun y : ℝ => k * y^2 / 2) = fun y => k * y := by
      funext y
      convert ((((hasDerivAt_id' y).pow 2).const_mul k).div_const 2).deriv using 1
      ring
    rw [susceptibility_identity s (fun _ y => k * y^2 / 2) (fun i _ => w i)
      (fun _ x => -deriv (fun y : ℝ => k * y^2 / 2) x) _ vol B
      (by intros; fun_prop) (by intros; fun_prop) (by intros; rfl) rfl]
    simp [slope, ← Finset.sum_mul, hn]
  rw [each, each]
  constructor <;> apply_rules [mul_pos, inv_pos.mpr, mul_neg_of_pos_of_neg] <;> linarith

/-! ## Appendix D. Open gaps and what is required to close each

M1, `m1_spatial_stokes`.
- Exact gap: the statement of `m1_spatial_stokes`, Stokes with the surface-integral term for a
  1-form that is not closed, on integer chains of C² square patches: for every open
  U ⊆ ℝ³, every C¹ a on U, every finite list of C² square patches into U with integer
  multiplicities and every two C¹ paths γ₁, γ₂ in U whose difference is the chain's
  boundary up to reversal, subdivision and increasing C¹ reparametrization,
  ∫γ₁ a·dX − ∫γ₂ a·dX is the sum, with those multiplicities, of the surface integrals
  of ∇ × a over the patches. The statement is true
  (CHECK-DRAFT-ATTR-MAGNETISM, GAP 1); it is pure mathematics.
- Why it matters: M1's surface-integral form of the loop clause.
- Current status: GAP. The proof is one `sorry`; of M1's declarations only this one
  lists `sorryAx`, and nothing else in M1 depends on it. `path_angle_loop` carries the
  line-integral form, with both temporal integrals kept.
- What closes it: Stokes with the surface-integral term for a 1-form that is not closed, on
  integer chains of C² square patches. Mathlib has Green on a rectangle
  (`integral2_divergence_prod_of_hasFDerivAt_off_countable`), curve integrals
  (`curveIntegral`, `curveIntegral_symm`, `curveIntegral_trans`) and the closed-form
  case on one patch
  (`ContinuousMap.Homotopy.curveIntegral_add_curveIntegral_eq_of_hasFDerivWithinAt`);
  its private real proof is the template with the antisymmetric part kept. Then the
  line integral vanishes on the three edge relations (interval additivity, t ↦ 1 − t,
  `intervalIntegral.integral_comp_mul_deriv`) and descends by
  `AddSubgroup.closure_induction`.

M4, `vector_reading_is_spin_multiple`.
- Exact gap: the step `ladder : HasSpinLadderData U M` inside the proof, from
  continuity, irreducibility, Hermiticity and covariance. The theorem's statement is
  true (CHECK-DRAFT-ATTR-MAGNETISM, GAP 2); the step is pure mathematics.
- Why it matters: M4's moment along the spin, which 2.5 and 2.9 rest on.
- Current status: GAP. The `sorry` sits at `have ladder`; the rest of the proof (from
  the ladder data: zero second differences, one real slope, every reading that slope
  times the spin) is complete. The doublet
  instance `twelve_real_coefficients_one_scale` inherits the GAP and closes when it
  closes. The dimension bound for jointly preparable readings is proved independently.
- What closes it: First: t ↦ U(gᵢ(t)) is differentiable, since a continuous
  one-parameter subgroup of U(n+1) is t ↦ exp(tA); not in Mathlib; proof:
  B = ∫₀^ε U(s) ds is invertible for small ε and U(t)B = ∫ₜ^{t+ε} U(s) ds. Without it
  `turnGenerator` is the junk value 0. Then the commutators [Jᵢ,Jⱼ] = iεᵢⱼₖJₖ and
  [Jᵢ,Mⱼ] = iεᵢⱼₖMₖ; irreducibility passes to the J's because the axis turns generate
  SU(2); then the ladder data, or Schur
  (`Representation.IsIrreducible.finrank_intertwiningMap_self`) on J² and J·M with
  [J²,[J²,M]] = 2(J²M + MJ²) − 4(J·M)J. On the ladder route: derive the weight bases,
  the double commutator and endpoint reversal from U and covariance.

M8, in n distance coordinates: ∂_iF_jk + ∂_jF_ki + ∂_kF_ij = 0 for F_ij = ∂_ia_j − ∂_ja_i.
-/

end
end Drafts.AttrMagnetism

#print axioms Drafts.AttrMagnetism.m1DotMap_apply
#print axioms Drafts.AttrMagnetism.m1_decompose
#print axioms Drafts.AttrMagnetism.m1_gradient_velocity
#print axioms Drafts.AttrMagnetism.m1_gradient_position
#print axioms Drafts.AttrMagnetism.path_comparison_centre_force
#print axioms Drafts.AttrMagnetism.m1_gauge
#print axioms Drafts.AttrMagnetism.calibrated_momentum_rate
#print axioms Drafts.AttrMagnetism.uniform_drive_impulse
#print axioms Drafts.AttrMagnetism.gauge_kinetic_impulse
#print axioms Drafts.AttrMagnetism.path_angle_loop
#print axioms Drafts.AttrMagnetism.m1_spatial_stokes
#print axioms Drafts.AttrMagnetism.axisTurnMatrix_mem
#print axioms Drafts.AttrMagnetism.vector_reading_is_spin_multiple
#print axioms Drafts.AttrMagnetism.coordinatesHermitian
#print axioms Drafts.AttrMagnetism.independently_preparable_joint_readings
#print axioms Drafts.AttrMagnetism.uncoupled_spin_slope
#print axioms Drafts.AttrMagnetism.samplerPolynomial_coeff
#print axioms Drafts.AttrMagnetism.profileSampler_expand
#print axioms Drafts.AttrMagnetism.profileSampler_fourier
#print axioms Drafts.AttrMagnetism.finiteProfile_mean
#print axioms Drafts.AttrMagnetism.sampled_readout_general
#print axioms Drafts.AttrMagnetism.susceptibility_identity
#print axioms Drafts.AttrMagnetism.curl_has_no_source
#print axioms Drafts.AttrMagnetism.scalar_comparison_force
#print axioms Drafts.AttrMagnetism.twelve_real_coefficients_one_scale
#print axioms Drafts.AttrMagnetism.two_independent_binary_readings_need_four
#print axioms Drafts.AttrMagnetism.sampled_readout_two_line
#print axioms Drafts.AttrMagnetism.sampled_pair_moments
#print axioms Drafts.AttrMagnetism.susceptibility_signs
```