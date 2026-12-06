**All 12 frozen cards are proved.** **This edition carries the corrections of CHECK-DRAFT-GENERAL-BATCH-1 (D1 to D10, D12, D13; D11 is for the merge).** It contains 40 theorem declarations across the seven documents: the first draft's 39 and the one-line bridge `Anti.weightedTotal_eq_wtotal` (the check's KB1). ANTI C2 is now stated on the SPEC's own `CollapseFromObservation.TotalsKept.weightedTotal` (D6), which is built in the `patterns` root, so the corrected file compiles there (under "Lean output"): exit 0, zero warnings. Every theorem uses only `propext`, `Classical.choice`, and `Quot.sound`. GAPs: **0**. STOPs: **0**. No statement is weaker: D6 restates C2 and its pair test on a definition that is the same by `rfl` (KB1, added as the bridge, with the import of `TotalsKept` and its axiom line), and every other change is in a docstring. G8: 18 general statements, 1 restatement of a library result, 10 instances in a general class, 8 worked examples (W), 2 constraint checks on observed rows (C), S = 0, T = 0 (CHECK-DRAFT-GENERAL-BATCH-1, section 11), and the bridge; each W waits for the author's yes by name. The first draft is [Drafts/GeneralBatch1.lean](LEAN/patterns_codex2/Drafts/GeneralBatch1.lean); it was the only file changed in that run.

### Theorems and premises

Every theorem in the table has status **PROVED**. Names in each row share the indicated namespace. **DERIVED** describes the implication from the named mathematical hypotheses. Physical identifications used by applications are listed separately in the same row.

| Specification point | Namespace and theorems | Premises and provenance |
|---|---|---|
| UEC C-U1, 3.4 and 3.6(iii) | `Charge` — `fixed_action_every_circulation`, `different_turns`, `lattice`, `normalized`, `zero_action`, `closed_height`, `thirds_test`, `three_senses_test` | **DERIVED** on the selected electric Form for \(\mu,\omega>0\), \(I\ge0\), \(\lvert j\rvert\le I\). `fixed_action_every_circulation` is `single_mode_realizable` (←) with E = ω𝓘 in place of E/ω = 𝓘; the new content of C-U1 is (a) to (c). The lattice clauses take \(s>0\) and the stated integer or off-lattice conditions: `different_turns` and `lattice` are C-U1 (a) and (b) for every s > 0 and n ∈ ℕ, corollaries of `fixed_action_every_circulation`. `closed_height`, C-U1 (c): DERIVED on two closings taken as hypotheses: `signed`, the turn's closing (the standing-wave axiom, AXIOM, on TRIP-DOMAIN, not yet understood), and `ordinary`, the closing of the common oscillator phase, which is not yet understood (TURN-Q, UNTRACED, selector; SPEC 2.4, n3); with the budget and positive I, s. The two tests substitute the specification’s exact readings. |
| UEC C-U2, 3.7 | `Charge` — `registered_angle_not_charge`, `fourfold` | **DERIVED** for \(\mu>0\) and every unit direction \(d\), using the Form’s dot product and oriented determinant. CU-P09 is **UNTRACED** when it supplies a particular registered direction. The first clause holds for every reading computed from X alone (β(X, d) is one; K2): it is carried by the velocity. The scaling clause is `Forces.Projection.scaled_mode` for t > 0 (its `modeJ` is `Quarks.Core.Types.Electric.modeJ`, the same formula); cite it at the merge. |
| ANTI C1, 3.3 | `Anti` — `continued_readings_general`, `plane_test`, `diagonal_test` | **DERIVED** for any finite coordinate set, continuation subset, real coefficient matrix and real input vectors. G4 ("a central principle; HINT msg_903, msg_941 behind it", SPEC 3.3; PR6 G4) motivates the substitution. QUADRATIC-READOUT and SIGNED-ATTRIBUTES are **UNTRACED** physical identifications. |
| ANTI C2, 3.7(i) | `Anti` — `weightedTotal_eq_wtotal`, `kept_totals_allow_absence`, `pair_absence_test` | **DERIVED** from the named zero weighted sum, stated on the SPEC's `TotalsKept.weightedTotal`; `weightedTotal_eq_wtotal` is the one-line bridge to `CollapseAxiom.wtotal` (`rfl`). The pair test discharges it at weights \(1,-1\) and unit amplitudes, stated as the library's `signed_total_allows_pair_absence`, with ![0, 0]. ATTR-READ is **UNTRACED** as a physical interpretation. |
| ANTI C3, 3.10 | `Anti` — `modal_room_general`, `roster_room` | **DERIVED**, conditional on the **UNTRACED** calibration \(\kappa J_\star=e/2\), for positive \(\mu,\omega_i,J_\star\). The general labels are arbitrary integers. B ↦ −B is the library's `Reversal.electricD` (`Electric.reflect` on displacement and velocity; K4). The identification of the k label modes with hadron numbers is AS-P11 with equation (1), **UNTRACED**; it differs from the constituent reading (**IMPORT**, comparison only): under (1) a proton's first three modes read (1/2, 1/2, 0) e against (2/3, 2/3, −1/3) e. The roster instance uses the 41 rows of `Patterns.Finite.Roster` (AS-P11 vectors (2I₃, B, S, C, B′), generated from an assistant's table): **UNTRACED** until each is traced to its census row (`bsm-pattern` a5); their values are the listing's classifications (**IMPORT**). |
| BSM c1, 3.6 | `Patterns.Finite.Totals` — `sum_fixes_no_part`, `sole_part`, `total_fixes_no_component`, `allocation_freedom` | **DERIVED** for a finite index with two distinct members and a nonzero transfer in an additive commutative group. `sole_part` proves the singleton boundary. The boundary of c1: with one part the total is the part, so c1's two distinct members are needed. The substitutions use five integer columns and \(n\ge2\) real stores; for `total_fixes_no_component`, the 41 rows of `Patterns.Finite.Roster` are **UNTRACED** until each is traced to its census row (`bsm-pattern` a5), their values **IMPORT**. Physical imports: none. |
| BSM c2, 3.4(iii) | `Patterns.Finite.Totals` — `whole_charge_range`, `signed_choice_range`, `signed_images` | **DERIVED** for rational \(u-d=1\) and arbitrary natural \(p,q\). H-ADD is **UNTRACED** as an identification of physical shares. The signed-pair instances use SA-8's thirds (charges **OBSERVED**, contents **IMPORT**), and the second coordinate is the per-share baryon number, +1/3 for each forward and −1/3 for each reversed part (OPL-0107, **UNTRACED**, with BN-E15, **IMPORT**). |
| WWW c1, 3.6(i) | `WhereWhenWhat` — `share_centre_eq_whole_centre`, `two_bump_centre`, `independent_centres` | **DERIVED** under the stated density, total and moment hypotheses. ONE-SUPPORT is the **UNTRACED** physical premise expressed by `hShare`. The negative control uses any distinct \(a,b\) and one common measure. |
| WWW c2, 3.5 | `WhereWhenWhat` — `overlap_factorizes`, `overlap_one_profile`, `real_overlap` | **DERIVED** for real or complex \(L^2\) data on σ-finite measure spaces. FACTOR is **UNTRACED** in the physical application and explicit in `hA`, `hB` and the product measure. The shared-profile instance adds unit squared norm. `real_overlap` is c2, its real part, for all L² data: a corollary of `overlap_factorizes`. |
| UNITS U-3, 3.7(ii) | `Units` — `equation_part_forces_no_speed`, `electric_double_test` | **DERIVED** for positive \(C,v_s\), a named mismatch \(v_s\ne C\), and `lap` preserving zero. PRODUCT-ISO is the **UNTRACED** symbol condition evaluated by the theorem. `OneSpeedProduct`'s external block τ² − C²\|k\|² is PRODUCT-EXT in the library (**IMPORT**), relabelled SA-5 with SA-6 by SPEC a1. |
| ENERGY C1, 3.8 | `Energy` — `rest_invariant_superadditive`, `balanced_test`, `aligned_test`, `aligned_counterclass` | **DERIVED** for finite families in any real inner-product space, \(C>0\), \(C\lVert P_i\rVert\le H_i\). The tests respectively add zero total vector, pairwise alignment, and a nonempty family with common \(e>C\lVert p\rVert\). Physical imports: none. |
| BARYON C2, 3.4 | `Patterns.Finite` — `separate_readings_match`, `reach_residual`, `roster_parity` | **DERIVED** for real exports. The parity clause takes integer \(b,f,m\), \(2i=m\) and zero residual. The family clause takes even differences in \(m\). `roster_parity` uses the existing checked residual on the 41 rows of `Patterns.Finite.Roster` (AS-P11 vectors (2I₃, B, S, C, B′), generated from an assistant's table): **UNTRACED** until each is traced to its census row (`bsm-pattern` a5); their values are the listing's classifications (**IMPORT**). Its content is that each row's charge is a whole number (C-1, **OBSERVED**) with `classified_residual`, the hadron identity on the 41 names (**IMPORT**; held at 3.2). |

### Notes for conversion to mathematics

**UEC C-U1.** The existing `single_mode_realizable` theorem constructs amplitudes from the square roots associated with \(I+j\) and \(I-j\). It realizes every allowed circulation at the same ordinary action. At \(I>0\), \(J/I\) fills \([-1,1]\), and simultaneous closings give \(m/n\). At \(I=0\), the circulation is exactly zero. Ordinary normalization is undefined there, while Lean’s totalized division gives the singleton range \(\{0\}\).

**UEC C-U2.** Hold the displacement at an arbitrary unit direction \(d\). Zero velocity and quarter-turned velocity have the same registered angle and circulations \(0\) and \(\mu\). This excludes every angle-only function. Scaling both vectors by any positive \(t\) preserves the angle and multiplies circulation by \(t^2\).

**ANTI C1.** Each matrix entry acquires one factor of \(i\) for each continued index it touches. Continuing all coordinates gives the factor \(i^2=-1\). Conjugating the first argument changes that factor to \(\bar i i=1\). The plane and diagonal substitutions recover the requested readings.

**ANTI C2.** A zero-amplitude family has weighted total zero for every choice of weights. Any input with zero weighted total therefore matches it on that reading, including an empty mode family. The first draft used the compiled `CollapseAxiom.wtotal`. This edition states C2 on the SPEC's `TotalsKept.weightedTotal` (CHECK-DRAFT-GENERAL-BATCH-1 D6), and the one-line bridge `weightedTotal_eq_wtotal` proves by `rfl` that the two are one definition.

**ANTI C3.** Assign the \(k\) label modes their prescribed circulations and put the remainder in the first mode. The coefficients sum to \(2Q_w\). The calibration then gives total charge \(eQ_w\), and reflecting each circular mode reverses its circulation at equal energy. This construction works for every label list, including the empty list.

**BSM c1.** Transfer any nonzero group element into the chosen component and subtract it at a distinct component. This preserves the sum and changes the chosen reading, which excludes recovery by a function of the sum. The distinct-component hypothesis is essential. With a sole component, that component equals the sum.

**BSM c2.** Begin at \(pd-qu\). Changing any forward lower choice to an upper choice, or any reversed upper choice to a lower choice, adds one. Every adjustment from zero through \(p+q\) can be allocated, so the range has both endpoints and every intervening step. The three signed-image tests use the library’s original tables.

**WWW c1.** Positive scaling multiplies the first moment and the total by the same factor, which cancels in the centre. For an arbitrary Banach space, the proof also identifies the precise Bochner-integrability condition: under the finite norm-moment hypothesis, vector integrability is equivalent to almost-everywhere strong measurability. Two densities concentrated at distinct points give the requested negative control.

**WWW c2.** Sesquilinearity puts \(\overline{\psi_A}\psi_B\) in the external integral and the internal inner product in the other integral. Both factors are integrable by their \(L^2\) hypotheses. A common normalized profile makes the external factor one. Taking real parts gives the real overlap.

**UNITS U-3.** On the zero wave the derivative terms vanish and every internal operator returns zero. This works at each supplied speed assignment. A single coefficient different from \(C\) suffices to exclude `OneSpeedProduct` by the library’s equivalence.

**ENERGY C1.** Factoring each radicand as \((H_i-C\lVert P_i\rVert)(H_i+C\lVert P_i\rVert)\) gives a finite Cauchy–Schwarz proof of superadditivity. The total invariant vanishes exactly when every member saturates its bound and every pair is aligned. This corrects the alignment-only test: identical momenta with common \(e>C\lVert p\rVert\) give a strictly positive invariant for every nonempty finite family.

**BARYON C2.** Shifting \(x\) by \(d\) shifts the residual by \(2d\), so every target residual is reachable. At a match, doubling gives \(2x=m+b+f\). Thus \(x\) is integral exactly when that integer sum is even, and changing \(m\) by any even number preserves the verdict.

### Complete file

```lean
import Patterns.Finite.Algebra
import Patterns.Finite.Roster
import Patterns.Analysis.Electric
import CollapseFromObservation.TripsCycles
import CollapseFromObservation.CollapseAxiom
import CollapseFromObservation.TotalsKept
import ParticlePatterns.CompositionData
import InternalWaveSpeed.SpeedFix
import Mathlib.MeasureTheory.Function.L2Space
import Mathlib.MeasureTheory.Integral.Prod

/-!
# General pure-mathematics cards, batch 1

The setup for each card is its named inputs and the formula in its statement.
DERIVED labels the mathematical implication. UNTRACED and IMPORT labels name
the supplied identifications where a physical application uses them. All inputs,
readings and tests below are exact. Each card gives In in its binders, Out in
its proposition, Code in its proof and Test in the named specializations. The zero vector represents absent amplitudes.
-/
open scoped BigOperators

/-! ## unit-electric-charge · UEC 3.4, 3.6(iii), 3.7 -/
namespace Charge
open Patterns.Finite.Algebra CollapseFromObservation Patterns.Analysis

/-- C-U1. DERIVED on the electric Form (SEL-01), for the positive constants μ,ω,
nonnegative action I and the named budget hj. single_mode_realizable constructs
the amplitudes by taking the two square roots of the diagonalized quadratic form.
It is `single_mode_realizable` (←) with E = ω𝓘 in place of E/ω = 𝓘; the new content
of C-U1 is (a) to (c). -/
theorem fixed_action_every_circulation {μ ω I j : ℝ} (hμ : 0 < μ) (hω : 0 < ω)
    (_hI : 0 ≤ I) (hj : |j| ≤ I) :
    ∃ A B, modeE μ ω A B = ω * I ∧ modeJ μ ω A B = j := by
  obtain ⟨A,B,hJ,hE⟩ := (single_mode_realizable μ ω j I hμ hω).2 hj
  exact ⟨A,B, ((div_eq_iff hω.ne').1 hE).trans (mul_comm _ _), hJ⟩

/-- C-U1 (a), for every s > 0, n ∈ ℕ and j off sℤ with |j| ≤ ns: a corollary of
`fixed_action_every_circulation`. DERIVED for positive
step s, natural n and off-lattice j in the budget, using wholeTurn_iff. -/
theorem different_turns {μ ω s j : ℝ} (n : ℕ) (hμ : 0 < μ) (hω : 0 < ω)
    (hs : 0 < s) (hj : |j| ≤ (n : ℝ)*s) (off : ¬ ∃ m : ℤ, j = m*s) :
    ∃ A B, modeE μ ω A B = ω*(n*s) ∧ modeJ μ ω A B = j ∧
      WholeTurn s (modeE μ ω A B / ω) ∧ ¬ WholeTurn s (modeJ μ ω A B) := by
  obtain ⟨A,B,hE,hJ⟩ := fixed_action_every_circulation hμ hω (by positivity) hj
  refine ⟨A,B,hE,hJ,?_,?_⟩
  · rw [hE, mul_div_cancel_left₀ _ hω.ne']
    exact (wholeTurn_iff_nat hs (by positivity)).2 ⟨n,rfl⟩
  · rwa [hJ, wholeTurn_iff hs.ne']

/-- C-U1 (b), for every s > 0, n ∈ ℕ and |m| ≤ n: a corollary of
`fixed_action_every_circulation`. DERIVED under
the positive-step and integer budget hypotheses, including n = 0. -/
theorem lattice {μ ω s : ℝ} (n : ℕ) (m : ℤ) (hμ : 0 < μ)
    (hω : 0 < ω) (hs : 0 < s) (hm : |m| ≤ (n : ℤ)) :
    ∃ A B, modeE μ ω A B = ω*(n*s) ∧ modeJ μ ω A B = m*s ∧
      WholeTurn s (modeE μ ω A B / ω) ∧ WholeTurn s (modeJ μ ω A B) := by
  have h : |(m : ℝ)| ≤ (n : ℝ) := by exact_mod_cast hm
  have hj : |(m : ℝ)*s| ≤ (n : ℝ)*s := by
    rw [abs_mul, abs_of_pos hs]
    exact mul_le_mul_of_nonneg_right h hs.le
  obtain ⟨A,B,hE,hJ⟩ := fixed_action_every_circulation hμ hω (by positivity) hj
  refine ⟨A,B,hE,hJ,?_,(wholeTurn_iff hs.ne').2 ⟨m,hJ⟩⟩
  rw [hE, mul_div_cancel_left₀ _ hω.ne']
  exact (wholeTurn_iff_nat hs (by positivity)).2 ⟨n,rfl⟩

/-- C-U1(c). DERIVED at every I ≥ 0. At zero action Lean's totalized ratio
has singleton range {0}. At positive action the ordinary quotient spans [-1,1]. -/
theorem normalized {μ ω I c : ℝ} (hμ : 0 < μ) (hω : 0 < ω) (hI : 0 ≤ I) :
    (∃ A B, modeE μ ω A B = ω*I ∧ modeJ μ ω A B / I = c) ↔
      if I = 0 then c = 0 else c ∈ Set.Icc (-1 : ℝ) 1 := by
  by_cases hz : I = 0
  · subst I
    simp only [ite_true, div_zero, mul_zero]
    constructor
    · rintro ⟨_,_,_,rfl⟩
      rfl
    · rintro rfl
      exact ⟨0,0, by simp [modeE],rfl⟩
  simp only [hz, ↓reduceIte]
  have hp := lt_of_le_of_ne hI (Ne.symm hz)
  constructor
  · rintro ⟨A,B,hE,hc⟩
    have h := (single_mode_realizable μ ω _ I hμ hω).1
      ⟨A,B,rfl,by rw [hE,mul_div_cancel_left₀ _ hω.ne']⟩
    rw [← hc]
    exact ⟨(le_div_iff₀ hp).2 (by linarith [(abs_le.mp h).1]),
      (div_le_iff₀ hp).2 (by linarith [(abs_le.mp h).2])⟩
  · rintro ⟨hl,hr⟩
    have h : |c*I| ≤ I := by
      rw [abs_mul, abs_of_pos hp]
      simpa using mul_le_mul_of_nonneg_right (abs_le.2 ⟨hl,hr⟩) hI
    obtain ⟨A,B,hE,hJ⟩ := fixed_action_every_circulation hμ hω hI h
    exact ⟨A,B,hE,by rw [hJ,mul_div_cancel_right₀ _ hz]⟩

/-- Instance of `single_mode_realizable`. DERIVED zero-action endpoint of C-U1
for all positive mode constants. The circulation itself is zero. -/
theorem zero_action {μ ω A B : ℝ} (hμ : 0 < μ) (hω : 0 < ω) (hE : modeE μ ω A B = 0) :
    modeJ μ ω A B = 0 :=
  abs_nonpos_iff.mp ((single_mode_realizable μ ω _ 0 hμ hω).1 ⟨A,B,rfl,by simp [hE]⟩)

/-- C-U1 (c). DERIVED on two closings taken as hypotheses: `signed`, the turn's closing
(the standing-wave axiom, AXIOM, on TRIP-DOMAIN, not yet understood), and `ordinary`,
the closing of the common oscillator phase, which is not yet understood (TURN-Q,
UNTRACED, selector; SPEC 2.4, n3); with the budget and positive I, s.
The two exact lattice indices give the normalized height. -/
theorem closed_height {s I J : ℝ} (hs : 0 < s) (hI : 0 < I)
    (hj : |J| ≤ I) (ordinary : WholeTurn s I) (signed : WholeTurn s J) :
    ∃ (n : ℕ) (m : ℤ), 0 < n ∧ |m| ≤ (n : ℤ) ∧ I = n*s ∧ J = m*s ∧
      J/I = (m : ℝ)/n := by
  obtain ⟨n,hn⟩ := (wholeTurn_iff_nat hs hI.le).1 ordinary
  obtain ⟨m,hm⟩ := (wholeTurn_iff hs.ne').1 signed
  have hn' : 0 < n := by
    by_contra! hz
    simp [Nat.eq_zero_of_le_zero hz] at hn
    linarith
  have hbound : |(m : ℝ)| ≤ (n : ℝ) := by
    rw [hm,hn,abs_mul,abs_of_pos hs] at hj
    exact (mul_le_mul_iff_left₀ hs).1 hj
  exact ⟨n,m,hn',by exact_mod_cast hbound,hn,hm,by rw [hm,hn]; exact mul_div_mul_right _ _ hs.ne'⟩

/-- Signed angle from X to d, with the orientation of Electric.eps. -/
noncomputable def beta (X d : ℝ × ℝ) := (⟨Electric.dot X d, Electric.eps X d⟩ : ℂ).arg

/-- C-U2. DERIVED on the electric Form (SEL-01) for every positive μ and unit d.
CU-P09 (UNTRACED) would supply a particular registered unit direction.
Positive rescaling preserves its angle, scales J quadratically, and reversing V negates J.
The first clause holds for every reading computed from X alone (β(X, d) is one; K2): it
is carried by the velocity. The scaling clause is `Forces.Projection.scaled_mode` for
t > 0 (its `modeJ` is `Quarks.Core.Types.Electric.modeJ`, the same formula); cite it at
the merge. -/
theorem registered_angle_not_charge {μ : ℝ} (hμ : 0 < μ) (d : ℝ × ℝ)
    (hd : Electric.nsq d = 1) :
    (¬ ∃ g : ℝ → ℝ, ∀ X V : ℝ × ℝ, X ≠ 0 → Electric.modeJ μ X V = g (beta X d)) ∧
    ∀ (t : ℝ) (_ht : 0 < t) (X V : ℝ × ℝ), beta (t • X) d = beta X d ∧
      Electric.modeJ μ (t • X) (t • V) = t^2 * Electric.modeJ μ X V ∧
      Electric.modeJ μ X (-V) = -Electric.modeJ μ X V := by
  constructor
  · have dn : d ≠ 0 := by rintro rfl; norm_num [Electric.nsq] at hd
    have he : Electric.eps d (Electric.D d) = Electric.nsq d := by
      simp [Electric.eps, Electric.D, Electric.nsq]
      ring
    rintro ⟨g,hg⟩
    have h₁ := hg d (Electric.D d) dn
    have h₂ := hg d 0 dn
    simp [Electric.modeJ, Electric.eps] at h₂
    rw [Electric.modeJ, he, hd, mul_one] at h₁
    linarith
  · intro t ht X V
    have eq : (⟨Electric.dot (t • X) d, Electric.eps (t • X) d⟩ : ℂ) =
        (t : ℂ) * (⟨Electric.dot X d, Electric.eps X d⟩ : ℂ) := by
      apply Complex.ext <;> simp [Electric.dot, Electric.eps] <;> ring
    exact ⟨by rw [beta, eq, Complex.arg_ofReal_mul ht]; rfl,
      by simp [Electric.modeJ, Electric.eps]; ring,
      by simp [Electric.modeJ, Electric.eps]; ring⟩

/-- Instance of `different_turns`. DERIVED at the readings of electric_cycles_differ. -/
theorem thirds_test {μ ω : ℝ} (hμ : 0 < μ) (hω : 0 < ω) :
    ∃ A B, modeE μ ω A B = ω ∧ modeJ μ ω A B = 1/3 ∧
      WholeTurn 1 (modeE μ ω A B / ω) ∧ ¬ WholeTurn 1 (modeJ μ ω A B) := by
  have off : ¬ ∃ m : ℤ, (1/3 : ℝ) = m*1 := by
    rintro ⟨m,hm⟩
    have h0 : (0 : ℤ) < m := by exact_mod_cast (show (0 : ℝ) < m by linarith)
    have h1 : m < (1 : ℤ) := by exact_mod_cast (show (m : ℝ) < 1 by linarith)
    omega
  simpa using different_turns (μ := μ) (ω := ω) (j := 1/3) 1 hμ hω (s := 1)
    one_pos (by norm_num) off

/-- Instance of `lattice`. DERIVED equal-energy readings of three_senses, for
each m in {-1,0,1} and every positive step. -/
theorem three_senses_test {μ ω s : ℝ} (hμ : 0 < μ) (hω : 0 < ω) (hs : 0 < s)
    (m : ℤ) (hm : |m| ≤ 1) : ∃ A B, modeE μ ω A B = ω*s ∧ modeJ μ ω A B = m*s := by
  obtain ⟨A,B,hE,hJ,_⟩ := lattice 1 m hμ hω hs (by simpa using hm)
  exact ⟨A,B,by simpa using hE,hJ⟩

/-- Instance of `registered_angle_not_charge`. DERIVED at factor two for every
registered unit direction, including a supplied EQP4 direction. -/
theorem fourfold {μ : ℝ} (hμ : 0 < μ) (d X V : ℝ × ℝ) (hd : Electric.nsq d = 1) :
    beta ((2 : ℝ) • X) d = beta X d ∧
    Electric.modeJ μ ((2 : ℝ) • X) ((2 : ℝ) • V) = 4 * Electric.modeJ μ X V := by
  obtain ⟨ha,hj,_⟩ := (registered_angle_not_charge hμ d hd).2 2 (by norm_num) X V
  exact ⟨ha,by norm_num at hj; exact hj⟩

end Charge

/-! ## attr-antiparticle · ANTI 3.3, 3.7(i), 3.10 -/
namespace Anti
open ComplexConjugate

/-- Coordinate continuation on the supplied subset of the finite index. -/
def cont {ι : Type*} [DecidableEq ι] (S : Finset ι) (x : ι → ℝ) (j : ι) : ℂ :=
  if j ∈ S then Complex.I * (x j : ℂ) else x j

/-- Matrix evaluation, with no symmetry assumption on its real coefficients. -/
def form {ι : Type*} [Fintype ι] (β : ι → ι → ℝ) (x y : ι → ℂ) : ℂ :=
  ∑ j, ∑ l, (β j l : ℂ) * x j * y l

/-- C1. DERIVED by expanding the specified bilinear and conjugate-first readings.
The inputs are the subset, real matrix and two real vectors. G4 ("a central principle;
HINT msg_903, msg_941 behind it", SPEC 3.3; PR6 G4) motivates the substitution.
QUADRATIC-READOUT and SIGNED-ATTRIBUTES
are UNTRACED physical identifications. The identities concern the displayed forms. -/
theorem continued_readings_general {ι : Type*} [Fintype ι] [DecidableEq ι]
    (S : Finset ι) (β : ι → ι → ℝ) (x y : ι → ℝ) :
    form β (cont S x) (cont S y) =
      ∑ j, ∑ l, Complex.I ^ ((if j ∈ S then 1 else 0) + (if l ∈ S then 1 else 0) : ℕ) *
        (β j l : ℂ) * x j * y l ∧
    form β (cont Finset.univ x) (cont Finset.univ y) =
      -form β (fun j => x j) (fun l => y l) ∧
    form β (fun j => conj (cont Finset.univ x j)) (cont Finset.univ y) =
      form β (fun j => x j) (fun l => y l) := by
  refine ⟨?_, ?_, ?_⟩
  all_goals unfold form
  · congr 1
    ext j
    apply Finset.sum_congr rfl
    intro l _
    by_cases hj : j ∈ S <;> by_cases hl : l ∈ S <;> simp [cont, hj, hl] <;> ring_nf <;> simp
  · simp_rw [← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro j _
    apply Finset.sum_congr rfl
    intro l _
    simp [cont]
    ring_nf
    simp
  · apply Finset.sum_congr rfl
    intro j _
    apply Finset.sum_congr rfl
    intro l _
    simp [cont]
    ring_nf
    simp

/-- The one-line bridge (CHECK-DRAFT-GENERAL-BATCH-1 KB1): the SPEC's
`TotalsKept.weightedTotal` (TotalsKept.lean, line 154) and the compiled companion
`CollapseAxiom.wtotal` are one definition. -/
theorem weightedTotal_eq_wtotal {n : ℕ} (q : Fin n → ℝ) (b : Fin n → ℂ) :
    CollapseFromObservation.TotalsKept.weightedTotal q b =
      CollapseFromObservation.CollapseAxiom.wtotal q b := rfl

/-- C2. DERIVED from the named zero sum `hZero` and the definition of
`TotalsKept.weightedTotal`.
ATTR-READ (UNTRACED) is its physical interpretation. The zero vector covers any n. -/
theorem kept_totals_allow_absence {n : ℕ} (q : Fin n → ℝ) (b : Fin n → ℂ)
    (hZero : ∑ j, q j * Complex.normSq (b j) = 0) :
    CollapseFromObservation.TotalsKept.weightedTotal q b =
      CollapseFromObservation.TotalsKept.weightedTotal q 0 := by
  simpa [CollapseFromObservation.TotalsKept.weightedTotal] using hZero

open Patterns.Finite.Algebra

/-- C3. DERIVED on the electric Form for the positive inputs μ,ω,Jstar and
conditional on `cal`, equation (1), UNTRACED. Signed labels are arbitrary data.
Reflection in the second coordinate sends the ellipse amplitude B to -B.
B ↦ −B is the library's `Reversal.electricD` (`Electric.reflect` on displacement and
velocity; K4). The identification of the k label modes with hadron numbers is AS-P11
with equation (1), UNTRACED; it differs from the constituent reading (IMPORT, comparison
only): under (1) a proton's first three modes read (1/2, 1/2, 0) e against
(2/3, 2/3, −1/3) e. -/
theorem modal_room_general {W : Type*} {k : ℕ} (c : W → Fin k → ℤ) (Q : W → ℤ)
    (ω : Fin (k+1) → ℝ) {μ Jstar κ e : ℝ} (hμ : 0 < μ) (hω : ∀ i, 0 < ω i)
    (_hstar : 0 < Jstar) (cal : κ * Jstar = e/2) :
    ∃ (J A B : W → Fin (k+1) → ℝ), ∀ w,
      J w 0 = Jstar * ((2 * Q w - ∑ i, c w i : ℤ) : ℝ) ∧
      (∀ i, J w i.succ = Jstar * (c w i : ℝ)) ∧ κ * (∑ i, J w i) = e * (Q w : ℝ) ∧
      ∀ i, |B w i| = |A w i| ∧ modeJ μ (ω i) (A w i) (B w i) = J w i ∧
        modeE μ (ω i) (A w i) (B w i) = ω i * |J w i| ∧
        modeJ μ (ω i) (A w i) (-(B w i)) = -(J w i) ∧
        modeE μ (ω i) (A w i) (-(B w i)) = modeE μ (ω i) (A w i) (B w i) := by
  have circle (i) (t : ℝ) : ∃ A B, |B| = |A| ∧ modeJ μ (ω i) A B = t ∧
      modeE μ (ω i) A B = ω i * |t| ∧ modeJ μ (ω i) A (-B) = -t ∧
      modeE μ (ω i) A (-B) = modeE μ (ω i) A B := by
    let r := Real.sqrt (|t| / (μ * ω i))
    have hr : modeJ μ (ω i) r r = |t| := by
      simpa only [r, one_mul] using circular_witness 1 μ (ω i) t one_pos hμ (hω i)
    have he : modeE μ (ω i) r r = ω i * |t| := by rw [← hr]; unfold modeE modeJ; ring
    have rev (A B : ℝ) : modeJ μ (ω i) A (-B) = -modeJ μ (ω i) A B ∧
        modeE μ (ω i) A (-B) = modeE μ (ω i) A B := by constructor <;> simp [modeJ, modeE]
    by_cases ht : 0 ≤ t
    · have hj := hr.trans (abs_of_nonneg ht)
      exact ⟨r,r,rfl,hj,he,(rev r r).1.trans (congrArg Neg.neg hj),(rev r r).2⟩
    · have hj : modeJ μ (ω i) r (-r) = t := by rw [(rev r r).1, hr, abs_of_neg (lt_of_not_ge ht),neg_neg]
      exact ⟨r,-r,abs_neg _,hj,(rev r r).2.trans he,
        (rev r (-r)).1.trans (congrArg Neg.neg hj),(rev r (-r)).2⟩
  let coeff (w : W) : Fin (k+1) → ℤ :=
    Fin.cons (α := fun _ : Fin (k+1) => ℤ) (2 * Q w - ∑ i, c w i) (c w)
  let J (w : W) (i : Fin (k+1)) := Jstar * (coeff w i : ℝ)
  choose A B hmode using fun w i => circle i (J w i)
  refine ⟨J,A,B,fun w => ⟨rfl,fun _ => rfl,?_,hmode w⟩⟩
  have total : (∑ i, coeff w i) = 2 * Q w := by simp [coeff, Fin.sum_univ_succ]
  calc
    κ * ∑ i, J w i = (κ * Jstar) * ((∑ i, coeff w i : ℤ) : ℝ) := by
      simp only [J, Int.cast_sum, Finset.mul_sum, mul_assoc]
    _ = e * (Q w : ℝ) := by rw [total,cal]; push_cast; ring

/-- Instance of `continued_readings_general`. DERIVED plane circulation tests
of continued_real_clock and one_coordinate, with the full conjugate-first test. -/
theorem plane_test (x v : Fin 2 → ℝ) :
    let ε := fun j l : Fin 2 => if j = l then (0 : ℝ) else if j = 0 then 1 else -1
    let D : ℂ := (x 0 : ℂ)*v 1 - (x 1 : ℂ)*v 0
    form ε (cont Finset.univ x) (cont Finset.univ v) = -D ∧
      form ε (fun j => conj (cont Finset.univ x j)) (cont Finset.univ v) = D ∧
      ∀ a : Fin 2, form ε (cont {a} x) (cont {a} v) = Complex.I * D := by
  intro ε D
  have hd : form ε (fun j => x j) (fun j => v j) = D := by simp [form, Fin.sum_univ_two, ε, D]; ring
  refine ⟨(continued_readings_general Finset.univ ε x v).2.1.trans (congrArg Neg.neg hd),
    (continued_readings_general Finset.univ ε x v).2.2.trans hd, ?_⟩
  intro a
  rw [(continued_readings_general {a} ε x v).1]
  fin_cases a <;> simp [Fin.sum_univ_two, ε, D] <;> ring

/-- Instance of `continued_readings_general`. DERIVED partial_rotation test
with the diagonal matrix and any finite coordinate set. -/
theorem diagonal_test {ι : Type*} [Fintype ι] [DecidableEq ι] (S : Finset ι) (x : ι → ℝ) :
    let δ := fun j l : ι => if j = l then (1 : ℝ) else 0
    form δ (cont S x) (cont S x) + form δ (fun j => x j) (fun j => x j) =
      2 * ∑ j ∈ Finset.univ.filter (fun j => j ∉ S), (x j : ℂ)^2 := by
  intro δ
  have plain (u : ι → ℂ) : form δ u u = ∑ j, u j * u j := by
    simp [form, δ, apply_ite Complex.ofReal, ite_mul]
  rw [(continued_readings_general S δ x x).1, plain, ← Finset.sum_add_distrib,
    Finset.sum_filter, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [Finset.sum_eq_single j]
  · by_cases hj : j ∈ S <;> simp [δ, hj, Complex.I_sq]
    ring
  · intro l _ hlj
    simp [δ, Ne.symm hlj]
  · simp

/-- Instance of `kept_totals_allow_absence`. DERIVED opposite unit weights
and unit amplitudes of signed_total_allows_pair_absence, stated as the library's
`signed_total_allows_pair_absence`, with ![0, 0] (CHECK-DRAFT-GENERAL-BATCH-1 KB3). -/
theorem pair_absence_test :
    CollapseFromObservation.TotalsKept.weightedTotal (n := 2) ![1, -1] ![1, 1] =
      CollapseFromObservation.TotalsKept.weightedTotal (n := 2) ![1, -1] ![0, 0] := by
  have hz : (![0, 0] : Fin 2 → ℂ) = 0 := by
    ext j
    fin_cases j <;> simp
  rw [hz]
  exact kept_totals_allow_absence _ _ (by simp [Fin.sum_univ_two])

/-- Instance of `modal_room_general`. The 41 rows of `Patterns.Finite.Roster` (AS-P11
vectors (2I₃, B, S, C, B′), generated from an assistant's table): UNTRACED until each is
traced to its census row (`bsm-pattern` a5); their values are the listing's
classifications (IMPORT). Equation (1) remains UNTRACED. -/
theorem roster_room (ω : Fin 5 → ℝ) {μ Jstar κ e : ℝ} (hμ : 0 < μ)
    (hω : ∀ j, 0 < ω j) (hs : 0 < Jstar) (cal : κ * Jstar = e/2) :
    let row := fun w : Fin Patterns.Finite.Roster.roster.length => Patterns.Finite.Roster.roster.get w
    let labels := fun w (i : Fin 4) => (row w).r[i.val+1]?.getD 0
    ∃ J A B : Fin Patterns.Finite.Roster.roster.length → Fin 5 → ℝ, ∀ w,
      J w 0 = Jstar * ((2 * (row w).q - ∑ i, labels w i : ℤ) : ℝ) ∧
      (∀ i, J w i.succ = Jstar * (labels w i : ℝ)) ∧
      κ * (∑ i, J w i) = e * ((row w).q : ℝ) ∧
      ∀ i, |B w i| = |A w i| ∧ modeJ μ (ω i) (A w i) (B w i) = J w i ∧
        modeE μ (ω i) (A w i) (B w i) = ω i * |J w i| ∧
        modeJ μ (ω i) (A w i) (-(B w i)) = -(J w i) ∧
        modeE μ (ω i) (A w i) (-(B w i)) = modeE μ (ω i) (A w i) (B w i) := by
  intro row labels
  exact modal_room_general labels (fun w => (row w).q) ω hμ hω hs cal

end Anti

/-! ## bsm-pattern · BSM 3.6, 3.4(iii) -/
namespace Patterns.Finite.Totals

/-- c1. DERIVED finite-group arithmetic. The named witnesses hij and ha give a
second position and a nonzero transfer at any chosen k. -/
theorem sum_fixes_no_part {ι A : Type*} [Fintype ι] [DecidableEq ι] [AddCommGroup A]
    (i j : ι) (hij : i ≠ j) (a : A) (ha : a ≠ 0) (k : ι) :
    (∀ r : ι → A, ∃ s : ι → A, (∑ t, s t) = ∑ t, r t ∧ s k ≠ r k) ∧
    ¬ ∃ f : A → A, ∀ r : ι → A, r k = f (∑ t, r t) := by
  obtain ⟨l, hkl⟩ : ∃ l : ι, k ≠ l := by
    by_cases h : k = i
    · exact ⟨j, by simpa [h] using hij⟩
    · exact ⟨i, h⟩
  have vary (r : ι → A) : ∃ s : ι → A, (∑ t, s t) = ∑ t, r t ∧ s k ≠ r k := by
    refine ⟨fun t => r t + ((if t = k then a else 0) - (if t = l then a else 0)), ?_, ?_⟩
    · simp [Finset.sum_add_distrib, Finset.sum_sub_distrib]
    · simpa [hkl] using ha
  refine ⟨vary, ?_⟩
  rintro ⟨f, hf⟩
  obtain ⟨s, hs, hk⟩ := vary (fun _ => 0)
  exact hk ((hf s).trans ((congrArg f hs).trans (hf (fun _ => 0)).symm))

/-- BSM 2.6 boundary test. DERIVED for any sole index. Its entry equals the
sum, so changing that entry at fixed sum is impossible. The boundary of c1: with one
part the total is the part, so c1's two distinct members are needed. -/
theorem sole_part {ι A : Type*} [Fintype ι] [Subsingleton ι] [AddCommMonoid A]
    (k : ι) (r : ι → A) :
    (∑ t, r t) = r k ∧ ¬ ∃ s : ι → A, (∑ t, s t) = ∑ t, r t ∧ s k ≠ r k := by
  have only (f : ι → A) : (∑ t, f t) = f k := Finset.sum_eq_single k
    (fun t _ ne => (ne (Subsingleton.elim t k)).elim) (by simp)
  exact ⟨only r, fun ⟨s,hs,hk⟩ => hk ((only s).symm.trans (hs.trans (only r)))⟩

/-- A subset lists exactly the indices reading u. Its complement reads d. -/
def wholeCharges (u d : ℚ) (p q : ℕ) : Set ℚ :=
  {x | ∃ (s : Finset (Fin p)) (t : Finset (Fin q)),
    x = (∑ i, if i ∈ s then u else d) - (∑ i, if i ∈ t then u else d)}

/-- c2. DERIVED for the named unit step (H-ADD, UNTRACED as an identification
of physical shares). p and q may both be zero. -/
theorem whole_charge_range (u d : ℚ) (step : u - d = 1) (p q : ℕ) :
    wholeCharges u d p q = {x | ∃ m : ℕ, m ≤ p + q ∧ x = p*d - q*u + m} := by
  have choices {n : ℕ} (s : Finset (Fin n)) :
      (∑ i, if i ∈ s then u else d) = n*d + s.card*(u-d) := by
    have he (i : Fin n) : (if i ∈ s then u else d) =
        d + (if i ∈ s then (1 : ℚ) else 0) * (u-d) := by
      by_cases h : i ∈ s <;> simp [h]
    simp [he, Finset.sum_add_distrib, mul_sub]
  have card {n : ℕ} (s : Finset (Fin n)) : s.card ≤ n := by simpa using s.card_le_univ
  have realize {n m : ℕ} (hm : m ≤ n) : ∃ s : Finset (Fin n), s.card = m := by
    obtain ⟨s, _, hs⟩ := Finset.exists_subset_card_eq (s := (Finset.univ : Finset (Fin n))) (by simpa using hm)
    exact ⟨s, hs⟩
  ext x
  constructor
  · rintro ⟨s,t,rfl⟩
    refine ⟨s.card + (q - t.card), by have := card s; omega, ?_⟩
    rw [choices, choices, step, Nat.cast_add, Nat.cast_sub (card t), show u = d + 1 by linarith]
    ring
  · rintro ⟨m,hm,rfl⟩
    let a := min m p
    have ha : a ≤ p := min_le_right _ _
    have ham : a ≤ m := min_le_left _ _
    have hb : m - a ≤ q := by dsimp [a]; omega
    obtain ⟨s,hs⟩ := realize ha
    obtain ⟨t,ht⟩ := realize (Nat.sub_le q (m-a))
    refine ⟨s,t,?_⟩
    rw [choices, choices, hs, ht, step, Nat.cast_sub hb, Nat.cast_sub ham, show u = d + 1 by linarith]
    ring

/-- Instance of `sum_fixes_no_part`. The 41 rows of `Patterns.Finite.Roster` (AS-P11
vectors (2I₃, B, S, C, B′), generated from an assistant's table): UNTRACED until each is
traced to its census row (`bsm-pattern` a5); their values are the listing's
classifications (IMPORT). -/
theorem total_fixes_no_component (r : Fin 5 → ℤ) (k : Fin 5) :
    ∃ s : Fin 5 → ℤ, (∑ t, s t) = ∑ t, r t ∧ s k ≠ r k :=
  (sum_fixes_no_part (0 : Fin 5) 1 (by decide) (1 : ℤ) one_ne_zero k).1 r

/-- Instance of `sum_fixes_no_part`. DERIVED first part of allocation_freedom for real stores. -/
theorem allocation_freedom {n : ℕ} (hn : 2 ≤ n) (e : Fin n → ℝ) :
    ∃ s : Fin n → ℝ, s ≠ e ∧ (∑ t, s t) = ∑ t, e t :=
  ((sum_fixes_no_part (⟨0,by omega⟩ : Fin n) ⟨1,by omega⟩ (by simp) (1 : ℝ) one_ne_zero
    ⟨0,by omega⟩).1 e).imp fun s ⟨hs,hk⟩ => ⟨fun eq => hk (congrFun eq _), hs⟩

/-- Signed pair image on the thirds. The second coordinate is the per-share baryon
number, +1/3 for each forward and −1/3 for each reversed part (OPL-0107, UNTRACED, with
BN-E15, IMPORT). -/
def signedChoices (p q : ℕ) : Finset (ℚ × ℚ) :=
  Finset.univ.image fun st : Finset (Fin p) × Finset (Fin q) =>
    ((∑ i, if i ∈ st.1 then (2/3 : ℚ) else -1/3) -
     (∑ i, if i ∈ st.2 then (2/3 : ℚ) else -1/3), ((p : ℚ) - q)/3)

/-- Instance of `whole_charge_range` at SA-8's thirds (charges OBSERVED, contents
IMPORT), for all p, q, with the per-share baryon number. -/
theorem signed_choice_range (p q : ℕ) :
    signedChoices p q = (Finset.range (p+q+1)).image (fun m : ℕ =>
      ((p : ℚ)*(-1/3) - q*(2/3) + m, ((p : ℚ)-q)/3)) := by
  apply Finset.coe_injective
  trans (fun c : ℚ => (c, ((p : ℚ)-q)/3)) '' wholeCharges (2/3) (-1/3) p q
  · ext z
    constructor
    · intro h
      obtain ⟨⟨s,t⟩, _, rfl⟩ := Finset.mem_image.mp h
      exact ⟨_, ⟨s,t,rfl⟩,rfl⟩
    · rintro ⟨_,⟨s,t,rfl⟩,rfl⟩
      exact Finset.mem_image.mpr ⟨(s,t),Finset.mem_univ _,rfl⟩
  · have enum : wholeCharges (2/3) (-1/3) p q =
        ↑((Finset.range (p+q+1)).image (fun m : ℕ => p*(-1/3) - q*(2/3) + (m : ℚ))) := by
      rw [whole_charge_range _ _ (by norm_num)]
      ext x
      simp [eq_comm]
    rw [enum, ← Finset.coe_image, Finset.image_image]
    rfl

open ParticlePatterns.Composition

/-- Instance of `signed_choice_range`. DERIVED signed_images of the three library
tables, on BN-E15 (IMPORT). The finite conversions identify their encodings. -/
theorem signed_images :
    triples = {(-1,1), (0,1), (1,1), (2,1)} ∧
    reversedTriples = {(-2,-1), (-1,-1), (0,-1), (1,-1)} ∧ pairs = {(-1,0), (0,0), (1,0)} := by
  rw [show triples = signedChoices 3 0 by decide +kernel,
    show reversedTriples = signedChoices 0 3 by decide +kernel,
    show pairs = signedChoices 1 1 by decide +kernel, signed_choice_range, signed_choice_range, signed_choice_range]
  decide +kernel

end Patterns.Finite.Totals

/-! ## geometry-where-when-what · WWW 3.6(i), 3.5 -/
namespace WhereWhenWhat
open MeasureTheory
open scoped NNReal InnerProductSpace ComplexConjugate

noncomputable def centre {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [MeasurableSpace E] (ν : Measure E) (ρ : E → ℝ) : E :=
  (∫ x, ρ x ∂ν)⁻¹ • ∫ x, ρ x • x ∂ν

/-- c1. DERIVED for nonnegative measurable ρ of positive finite total and finite
first moment. ONE-SUPPORT (UNTRACED, GEO-X-11) is the named proportionality
`hShare`. The same arbitrary measure and units enter every centre. -/
theorem share_centre_eq_whole_centre {E K : Type*} [NormedAddCommGroup E]
    [NormedSpace ℝ E] [CompleteSpace E] [MeasurableSpace E] [Fintype K]
    (ν : Measure E) (ρ : E → ℝ) (_hMeas : Measurable ρ) (hPos : ∀ x, 0 ≤ ρ x)
    (_hFinite : Integrable ρ ν) (hMass : 0 < ∫ x, ρ x ∂ν)
    (hMoment : Integrable (fun x => ‖x‖ * ρ x) ν)
    (c : K → ℝ≥0) (share : K → E → ℝ) (hShare : ∀ k x, share k x = (c k : ℝ) * ρ x) :
    (∀ k, 0 < c k → centre ν (share k) = centre ν ρ) ∧
    (∀ k l, 0 < c k → 0 < c l → centre ν (share k) - centre ν (share l) = 0) ∧
    (Integrable (fun x => ρ x • x) ν ↔ AEStronglyMeasurable (fun x => ρ x • x) ν) := by
  have scale (k) (hk : 0 < c k) : centre ν (share k) = centre ν ρ := by
    have point (x : E) : share k x • x = (c k : ℝ) • (ρ x • x) := by
      rw [hShare, mul_smul]
    simp_rw [centre, point]
    rw [integral_smul]
    simp only [hShare, integral_const_mul, smul_smul]
    congr 1
    have hc : (c k : ℝ) ≠ 0 := ne_of_gt (show (0 : ℝ) < c k from hk)
    field_simp [hc, hMass.ne']
  refine ⟨scale, fun k l hk hl => by rw [scale k hk, scale l hl, sub_self],
    fun h => h.aestronglyMeasurable, fun hm => hMoment.mono' hm ?_⟩
  exact Filter.Eventually.of_forall fun x => by rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (hPos x), mul_comm]

/-- Instance of `share_centre_eq_whole_centre`. DERIVED for a density written as
the sum of two arbitrary profiles meeting the card's total and moment conditions. -/
theorem two_bump_centre {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
    [MeasurableSpace E] (ν : Measure E) (p q : E → ℝ) (c : ℝ≥0) (hc : 0 < c)
    (hm : Measurable (p+q)) (hn : ∀ x, 0 ≤ (p+q) x) (hf : Integrable (p+q) ν)
    (hp : 0 < ∫ x, (p+q) x ∂ν) (hw : Integrable (fun x => ‖x‖ * (p+q) x) ν) :
    centre ν (fun x => (c : ℝ) * (p+q) x) = centre ν (p+q) :=
  (share_centre_eq_whole_centre ν (p+q) hm hn hf hp hw (fun _ : Unit => c)
    (fun _ x => (c : ℝ) * (p+q) x) (fun _ _ => rfl)).1 () hc

/-- WWW c1 negative control. DERIVED for all distinct a,b on one common
measure. The two indicator densities have different centres and cannot be
multiples of one another. -/
theorem independent_centres (a b : ℝ) (hab : a ≠ b) :
    let ν := Measure.dirac a + Measure.dirac b
    let spike := fun t x : ℝ => if x = t then (1 : ℝ) else 0
    centre ν (spike a) = a ∧ centre ν (spike b) = b ∧
      ¬ ∃ c : ℝ, ∀ x, spike b x = c * spike a x := by
  classical
  dsimp only
  have int (f : ℝ → ℝ) : (∫ x, f x ∂(Measure.dirac a + Measure.dirac b)) = f a + f b := by
    rw [integral_add_measure (integrable_dirac (by finiteness)) (integrable_dirac (by finiteness)),
      integral_dirac, integral_dirac]
  refine ⟨by simp [centre, int, hab.symm], by simp [centre, int, hab], ?_⟩
  rintro ⟨c, hc⟩
  simpa [hab.symm] using hc b

variable {X Y 𝕜 V : Type*} [MeasurableSpace X] [MeasurableSpace Y] [RCLike 𝕜]
    [NormedAddCommGroup V] [InnerProductSpace 𝕜 V]
    {ν : Measure X} {μ : Measure Y} [SigmaFinite ν] [SigmaFinite μ]

/-- c2. FACTOR (UNTRACED, GEO-X-11) gives the named wave equalities `hA`, `hB`
and the product measure with fixed μ. DERIVED for the supplied L² profiles and
internal waves by sesquilinearity, L² integrability and product integration.
Applying the real-part map gives the real overlap. -/
theorem overlap_factorizes
    (a b : Lp 𝕜 2 ν) (u v : Lp V 2 μ) (A B : X × Y → V)
    (hA : ∀ z, A z = a z.1 • u z.2) (hB : ∀ z, B z = b z.1 • v z.2) :
    Integrable (fun z => inner 𝕜 (A z) (B z)) (ν.prod μ) ∧
    (∫ z, inner 𝕜 (A z) (B z) ∂ν.prod μ) =
      (∫ x, conj (a x) * b x ∂ν) * ∫ y, inner 𝕜 (u y) (v y) ∂μ := by
  have expand (z : X × Y) : inner 𝕜 (A z) (B z) =
      (conj (a z.1) * b z.1) * inner 𝕜 (u z.2) (v z.2) := by
    rw [hA, hB, inner_smul_left, inner_smul_right, mul_assoc]
  simp_rw [expand]
  have outerInt : Integrable (fun x => conj (a x) * b x) ν := by
    simpa only [RCLike.inner_apply'] using L2.integrable_inner (𝕜 := 𝕜) a b
  exact ⟨outerInt.mul_prod (L2.integrable_inner (𝕜 := 𝕜) u v), integral_prod_mul (fun x => conj (a x) * b x) (fun y => inner 𝕜 (u y) (v y))⟩

/-- Instance of `overlap_factorizes`. DERIVED for coincident profiles with
the unit squared norm `hUnit` of WWW 3.5. -/
theorem overlap_one_profile (a : Lp 𝕜 2 ν) (u v : Lp V 2 μ)
    (hUnit : (∫ x, conj (a x) * a x ∂ν) = 1) :
    (∫ z : X × Y, inner 𝕜 (a z.1 • u z.2) (a z.1 • v z.2) ∂ν.prod μ) =
      ∫ y, inner 𝕜 (u y) (v y) ∂μ := by
  simpa [hUnit] using (overlap_factorizes a a u v _ _ (fun _ => rfl) (fun _ => rfl)).2

/-- c2, its real part, for all L² data: a corollary of `overlap_factorizes`.
DERIVED real overlap of the same L² factors. -/
theorem real_overlap (a b : Lp 𝕜 2 ν) (u v : Lp V 2 μ) :
    (∫ z : X × Y, RCLike.re (inner 𝕜 (a z.1 • u z.2) (b z.1 • v z.2)) ∂ν.prod μ) =
      RCLike.re ((∫ x, conj (a x) * b x ∂ν) * ∫ y, inner 𝕜 (u y) (v y) ∂μ) := by
  obtain ⟨hi,he⟩ := overlap_factorizes a b u v _ _ (fun _ => rfl) (fun _ => rfl)
  exact (integral_re hi).trans (congrArg RCLike.re he)

end WhereWhenWhat

/-! ## units-distance-velocity · UNITS 3.7(ii) -/
namespace Units
open InternalWaveSpeed.SpeedFix Quarks.Core.Evidence MinimumScale.Fundamental

/-- The equation conjunct of WholeWaveEquation at the zero function, written
by substitution so it can be tested independently of the symbol conjunct. -/
abbrev ZeroEquation {K : Store → Type*} (C : ℝ) (v : Store → ℝ)
    (lap : (s : Store) → (K s → ℝ) → K s → ℝ) : Prop :=
  ∀ (t : ℝ) (x : Fin 3 → ℝ) (u : (s : Store) → K s),
    iteratedDeriv 2 (fun _ : ℝ => (0 : ℝ)) t =
      C^2 * (∑ j : Fin 3, iteratedDeriv 2 (fun _ : ℝ => (0 : ℝ)) (x j)) +
        ∑ s, v s ^ 2 * lap s (fun _ => 0) (u s)

/-- U-3. DERIVED for positive C and v, a mismatch `hDiff`, and zero preservation
`hZero`. PRODUCT-ISO (UNTRACED) is the separate symbol test evaluated here.
`OneSpeedProduct`'s external block τ² − C²|k|² is PRODUCT-EXT in the library (IMPORT),
relabelled SA-5 with SA-6 by SPEC a1. -/
theorem equation_part_forces_no_speed {K : Store → Type*} {C : ℝ} (hC : 0 < C)
    (v : Store → ℝ) (hv : ∀ s, 0 < v s) (hDiff : ∃ s, v s ≠ C)
    (lap : (s : Store) → (K s → ℝ) → K s → ℝ) (hZero : ∀ s z, lap s (fun _ => 0) z = 0) :
    ZeroEquation C v lap ∧ ¬ OneSpeedProduct C v := by
  obtain ⟨s, hs⟩ := hDiff
  exact ⟨fun t x u => by simp [hZero], fun h => hs ((one_speed_product_iff hC v hv).mp h s)⟩

/-- Instance of `equation_part_forces_no_speed`. DERIVED at electricDouble C,
with the same positive C and zero-preserving operator as pde_conjunct_idle. -/
theorem electric_double_test {K : Store → Type*} {C : ℝ} (hC : 0 < C)
    (lap : (s : Store) → (K s → ℝ) → K s → ℝ) (hZero : ∀ s z, lap s (fun _ => 0) z = 0) :
    ZeroEquation C (electricDouble C) lap ∧ ¬ OneSpeedProduct C (electricDouble C) :=
  equation_part_forces_no_speed hC _ (fun s => by unfold electricDouble; split <;> positivity)
    ⟨.electric, by simp [electricDouble]; linarith⟩ lap hZero

end Units

/-! ## attr-amount-of-energy · ENERGY 3.8 -/
namespace Energy
open scoped InnerProductSpace

/-- C1. DERIVED for every finite family in a real inner-product space, from
positive C and the pointwise bounds `h`. No physical identification is used.
The equality criterion includes empty families and zero vectors. -/
theorem rest_invariant_superadditive {ι E : Type*} [Fintype ι] [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] {C : ℝ} (hC : 0 < C) (H : ι → ℝ) (P : ι → E)
    (h : ∀ i, C * ‖P i‖ ≤ H i) :
    C * ‖∑ i, P i‖ ≤ ∑ i, H i ∧
    (∑ i, Real.sqrt (H i ^ 2 - C^2 * ‖P i‖ ^ 2)) ≤
      Real.sqrt ((∑ i, H i)^2 - C^2 * ‖∑ i, P i‖ ^ 2) ∧
    ((∑ i, H i)^2 = C^2 * ‖∑ i, P i‖ ^ 2 ↔
      (∀ i, H i = C * ‖P i‖) ∧ (∀ i j, ⟪P i, P j⟫_ℝ = ‖P i‖ * ‖P j‖)) := by
  let a (i : ι) := C * ‖P i‖
  have ha (i : ι) : 0 ≤ a i := mul_nonneg hC.le (norm_nonneg _)
  have hminus (i : ι) : 0 ≤ H i - a i := sub_nonneg.mpr (h i)
  have hplus (i : ι) : 0 ≤ H i + a i := add_nonneg ((ha i).trans (h i)) (ha i)
  have hsum : (∑ i, a i) ≤ ∑ i, H i := Finset.sum_le_sum fun i _ => h i
  have haSum : (∑ i, a i) = C * ∑ i, ‖P i‖ := (Finset.mul_sum ..).symm
  have htri : C * ‖∑ i, P i‖ ≤ ∑ i, a i :=
    haSum ▸ mul_le_mul_of_nonneg_left (norm_sum_le _ _) hC.le
  refine ⟨htri.trans hsum, ?_, ?_⟩
  · have hid (i : ι) : H i^2 - C^2 * ‖P i‖^2 = (H i - a i) * (H i + a i) := by
      dsimp [a]
      ring
    calc
      _ = ∑ i, Real.sqrt (H i - a i) * Real.sqrt (H i + a i) :=
        Finset.sum_congr rfl fun i _ => by rw [hid i, Real.sqrt_mul (hminus i)]
      _ ≤ Real.sqrt (∑ i, (H i - a i)) * Real.sqrt (∑ i, (H i + a i)) :=
        Real.sum_sqrt_mul_sqrt_le _ hminus hplus
      _ = Real.sqrt ((∑ i, (H i - a i)) * (∑ i, (H i + a i))) :=
        (Real.sqrt_mul (Finset.sum_nonneg fun i _ => hminus i) _).symm
      _ ≤ _ := by
        apply Real.sqrt_le_sqrt
        rw [Finset.sum_sub_distrib, Finset.sum_add_distrib]
        nlinarith [(sq_le_sq₀ (mul_nonneg hC.le (norm_nonneg (∑ i, P i)))
          (Finset.sum_nonneg fun i _ => ha i)).2 htri]
  · have hn : (∑ i, ‖P i‖)^2 = ∑ i, ∑ j, ‖P i‖ * ‖P j‖ := by
      rw [pow_two, Finset.sum_mul]
      simp_rw [Finset.mul_sum]
    have hp : ‖∑ i, P i‖^2 = ∑ i, ∑ j, ⟪P i, P j⟫_ℝ := by
      rw [← real_inner_self_eq_norm_sq, sum_inner]
      simp_rw [inner_sum]
    rw [← mul_pow, sq_eq_sq₀ (Finset.sum_nonneg fun i _ => (ha i).trans (h i))
      (mul_nonneg hC.le (norm_nonneg _))]
    constructor
    · intro he
      have heSum : (∑ i, a i) = ∑ i, H i := le_antisymm hsum (he ▸ htri)
      have heNorm : ‖∑ i, P i‖ = ∑ i, ‖P i‖ :=
        (mul_right_inj' hC.ne').mp (he.symm.trans (heSum.symm.trans haSum))
      have hz : (∑ i, (H i - a i)) = 0 := by rw [Finset.sum_sub_distrib, heSum, sub_self]
      refine ⟨fun i => sub_eq_zero.mp ((Finset.sum_eq_zero_iff_of_nonneg
        (fun k _ => hminus k)).mp hz i (Finset.mem_univ _)), ?_⟩
      let d (i j : ι) := ‖P i‖ * ‖P j‖ - ⟪P i, P j⟫_ℝ
      have hd (i j : ι) : 0 ≤ d i j := sub_nonneg.mpr (real_inner_le_norm _ _)
      have hz' : (∑ i, ∑ j, d i j) = 0 := by
        simp only [d, Finset.sum_sub_distrib, ← hn, ← hp, heNorm, sub_self]
      intro i j
      have row := (Finset.sum_eq_zero_iff_of_nonneg
        (fun k _ => Finset.sum_nonneg (fun l _ => hd k l))).mp hz' i (Finset.mem_univ _)
      exact (sub_eq_zero.mp ((Finset.sum_eq_zero_iff_of_nonneg
        (fun l _ => hd i l)).mp row j (Finset.mem_univ _))).symm
    · rintro ⟨hvalues, hpairs⟩
      have eqNorm : ‖∑ i, P i‖ = ∑ i, ‖P i‖ := by
        apply (sq_eq_sq₀ (norm_nonneg _) (Finset.sum_nonneg fun _ _ => norm_nonneg _)).1
        simp only [hp, hn, hpairs]
      simp only [hvalues, ← Finset.mul_sum, eqNorm]

/-- Instance of `rest_invariant_superadditive`. DERIVED opposite-pair test,
in the general form of any family with zero total vector. -/
theorem balanced_test {ι E : Type*} [Fintype ι] [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {C : ℝ} (hC : 0 < C) (H : ι → ℝ) (P : ι → E) (h : ∀ i, C * ‖P i‖ ≤ H i)
    (balanced : ∑ i, P i = 0) :
    Real.sqrt ((∑ i, H i)^2 - C^2 * ‖∑ i, P i‖^2) = ∑ i, H i := by
  have pos := (rest_invariant_superadditive hC H P h).1
  simpa [balanced] using Real.sqrt_sq (show 0 ≤ ∑ i, H i by simpa [balanced] using pos)

/-- Instance of `rest_invariant_superadditive`. DERIVED correction of the
alignment test. Along one direction the invariant vanishes exactly when every
pointwise bound is saturated. A strict member therefore gives a counterclass. -/
theorem aligned_test {ι E : Type*} [Fintype ι] [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {C : ℝ} (hC : 0 < C) (H : ι → ℝ) (P : ι → E) (h : ∀ i, C * ‖P i‖ ≤ H i)
    (aligned : ∀ i j, ⟪P i, P j⟫_ℝ = ‖P i‖ * ‖P j‖) :
    (Real.sqrt ((∑ i, H i)^2 - C^2 * ‖∑ i, P i‖^2) = 0 ↔ ∀ i, H i = C * ‖P i‖) ∧
    ((∃ i, C * ‖P i‖ < H i) → 0 < Real.sqrt ((∑ i, H i)^2 - C^2 * ‖∑ i, P i‖^2)) := by
  obtain ⟨bound,_,crit⟩ := rest_invariant_superadditive hC H P h
  have lower : 0 ≤ C * ‖∑ i, P i‖ := mul_nonneg hC.le (norm_nonneg _)
  have rad : 0 ≤ (∑ i, H i)^2 - C^2 * ‖∑ i, P i‖^2 := by
    rw [sub_nonneg, ← mul_pow]
    exact (sq_le_sq₀ lower (lower.trans bound)).2 bound
  have iffZero := (Real.sqrt_eq_zero rad).trans (sub_eq_zero.trans crit)
  refine ⟨by simpa [aligned] using iffZero, ?_⟩
  rintro ⟨i,hi⟩
  exact lt_of_le_of_ne (Real.sqrt_nonneg _) fun eq => hi.ne ((iffZero.mp eq.symm).1 i).symm

/-- Instance of `aligned_test`. DERIVED for every nonempty family with identical
p and a common e strictly above C‖p‖, including nonzero p. -/
theorem aligned_counterclass (ι : Type*) [Fintype ι] [Nonempty ι] {E : Type*}
    [NormedAddCommGroup E] [InnerProductSpace ℝ E] {C : ℝ} (hC : 0 < C)
    (p : E) (e : ℝ) (he : C*‖p‖ < e) :
    0 < Real.sqrt ((∑ _ : ι, e)^2 - C^2 * ‖∑ _ : ι, p‖^2) :=
  (aligned_test hC (fun _ : ι => e) (fun _ => p) (fun _ => he.le)
    (fun _ _ => by rw [real_inner_self_eq_norm_sq, pow_two])).2
      ⟨Classical.arbitrary ι,he⟩

end Energy

/-! ## geometry-baryon-constraints · BARYON 3.4 -/
namespace Patterns.Finite
universe u

def residual (x i β h : ℝ) := 2 * (x - i) - β - h

/-- C2. DERIVED for real exports, with the named doubling and match equations
in the parity clauses. The finite family has fixed integer β,h and even
differences between doubled i readings. No classification enters the algebra. -/
theorem separate_readings_match (x i β h d : ℝ) :
    residual (x + d) i β h = residual x i β h + 2*d ∧
    (residual x i β h = 0 ↔ x = i + (β + h)/2) ∧
    (∀ (b f m : ℤ) (_hDouble : 2*i = m) (_hMatch : residual x i b f = 0),
      (∃ z : ℤ, x = z) ↔ Even (m + b + f)) ∧
    (∀ {K : Type u} [Fintype K] (X I : K → ℝ) (M : K → ℤ) (b f : ℤ)
      (_hDouble : ∀ k, 2*I k = M k) (_hMatch : ∀ k, residual (X k) (I k) b f = 0)
      (_hStep : ∀ j k, ∃ t : ℤ, M k = M j + 2*t), ∀ j k,
      (∃ z : ℤ, X j = z) ↔ ∃ z : ℤ, X k = z) := by
  have parity (X I : ℝ) (b f m : ℤ) (hd : 2*I = m) (hr : residual X I b f = 0) :
      (∃ z : ℤ, X = z) ↔ Even (m + b + f) := by
    unfold residual at hr
    constructor
    · rintro ⟨z, rfl⟩
      refine ⟨z, ?_⟩
      exact_mod_cast (show (m : ℝ) + b + f = z + z by linarith)
    · rintro ⟨z, hz⟩
      have hz' : (m : ℝ) + b + f = z + z := by exact_mod_cast hz
      exact ⟨z, by linarith⟩
  refine ⟨by unfold residual; ring, by unfold residual; constructor <;> intro e <;> linarith,
    parity x i, ?_⟩
  intro K _ X I M b f hd hr step j k
  rw [parity _ _ _ _ _ (hd j) (hr j), parity _ _ _ _ _ (hd k) (hr k)]
  obtain ⟨t, ht⟩ := step j k
  constructor
  · rintro ⟨z, hz⟩
    exact ⟨z+t, by omega⟩
  · rintro ⟨z, hz⟩
    exact ⟨z-t, by omega⟩

/-- Instance of `separate_readings_match`. DERIVED for any desired residual. -/
theorem reach_residual (x i β h target : ℝ) :
    residual (x + (target - residual x i β h)/2) i β h = target := by
  rw [(separate_readings_match.{0} x i β h _).1]
  ring

/-- Instance of `separate_readings_match`. DERIVED parity on each roster row
from its recorded residual. The 41 rows of `Patterns.Finite.Roster` (AS-P11 vectors
(2I₃, B, S, C, B′), generated from an assistant's table): UNTRACED until each is traced
to its census row (`bsm-pattern` a5); their values are the listing's classifications
(IMPORT). Its content is that each row's charge is a whole number (C-1, OBSERVED) with
`classified_residual`, the hadron identity on the 41 names (IMPORT; held at 3.2). -/
theorem roster_parity (r : Roster.Entry) (hr : r ∈ Roster.roster) :
    Even r.r.sum := by
  have row : 2*r.q = r.r.sum := by
    simpa using List.all_eq_true.mp Roster.classified_residual r hr
  let m := r.r[0]?.getD 0
  let b := r.r[1]?.getD 0
  let f := (r.r.drop 2).sum
  have splitRow : r.r.sum = m + b + f := by
    dsimp [m,b,f]
    generalize r.r = entries
    rcases entries with _ | ⟨a,_ | ⟨c,cs⟩⟩ <;> simp [add_assoc]
  have hm : 2*((m : ℝ)/2) = m := by ring
  have hr' : residual r.q ((m : ℝ)/2) b f = 0 := by
    have eq : (2 : ℝ)*r.q = (m : ℝ) + b + f := by exact_mod_cast row.trans splitRow
    unfold residual
    linarith
  have even := ((separate_readings_match.{0} r.q ((m : ℝ)/2) b f 0).2.2.1 b f m hm hr').mp ⟨r.q,rfl⟩
  exact splitRow ▸ even

end Patterns.Finite

#print axioms Charge.fixed_action_every_circulation
#print axioms Charge.different_turns
#print axioms Charge.lattice
#print axioms Charge.normalized
#print axioms Charge.zero_action
#print axioms Charge.closed_height
#print axioms Charge.registered_angle_not_charge
#print axioms Charge.thirds_test
#print axioms Charge.three_senses_test
#print axioms Charge.fourfold
#print axioms Anti.continued_readings_general
#print axioms Anti.weightedTotal_eq_wtotal
#print axioms Anti.kept_totals_allow_absence
#print axioms Anti.modal_room_general
#print axioms Anti.plane_test
#print axioms Anti.diagonal_test
#print axioms Anti.pair_absence_test
#print axioms Anti.roster_room
#print axioms Patterns.Finite.Totals.sum_fixes_no_part
#print axioms Patterns.Finite.Totals.sole_part
#print axioms Patterns.Finite.Totals.whole_charge_range
#print axioms Patterns.Finite.Totals.total_fixes_no_component
#print axioms Patterns.Finite.Totals.allocation_freedom
#print axioms Patterns.Finite.Totals.signed_choice_range
#print axioms Patterns.Finite.Totals.signed_images
#print axioms WhereWhenWhat.share_centre_eq_whole_centre
#print axioms WhereWhenWhat.two_bump_centre
#print axioms WhereWhenWhat.independent_centres
#print axioms WhereWhenWhat.overlap_factorizes
#print axioms WhereWhenWhat.overlap_one_profile
#print axioms WhereWhenWhat.real_overlap
#print axioms Units.equation_part_forces_no_speed
#print axioms Units.electric_double_test
#print axioms Energy.rest_invariant_superadditive
#print axioms Energy.balanced_test
#print axioms Energy.aligned_test
#print axioms Energy.aligned_counterclass
#print axioms Patterns.Finite.separate_readings_match
#print axioms Patterns.Finite.reach_residual
#print axioms Patterns.Finite.roster_parity
```

### Lean output

**The corrected file** (FIX-DRAFTS-4, Sat 5 Dec 2026, 22:57:46 to 22:57:54 PST, by `date`): a byte-identical copy compiled with `lake -d LEAN\patterns env lean fix_drafts_4/GeneralBatch1.lean`, run from `LEAN\patterns_codex2\`. D6 imports `CollapseFromObservation.TotalsKept`, which is built in `patterns` only; CHECK-DRAFT-GENERAL-BATCH-1 compiled its bridge (KB1 to KB3) the same way. The sources of the file's 45 local modules are the same in the two roots except three, `TripsCycles`, `TripsColour` and `TripsWholeTurn`, which differ in docstring labels only. Exit 0, zero warnings. 40 theorems, every one on `propext`, `Classical.choice`, `Quot.sound` only:

```text
'Charge.fixed_action_every_circulation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.different_turns' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.lattice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.normalized' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.zero_action' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.closed_height' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.registered_angle_not_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.thirds_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.three_senses_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.fourfold' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.continued_readings_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.weightedTotal_eq_wtotal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.kept_totals_allow_absence' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.modal_room_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.plane_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.diagonal_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.pair_absence_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.roster_room' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.sum_fixes_no_part' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.sole_part' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.whole_charge_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.total_fixes_no_component' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.allocation_freedom' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.signed_choice_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.signed_images' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.share_centre_eq_whole_centre' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.two_bump_centre' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.independent_centres' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.overlap_factorizes' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.overlap_one_profile' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.real_overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Units.equation_part_forces_no_speed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Units.electric_double_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Energy.rest_invariant_superadditive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Energy.balanced_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Energy.aligned_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Energy.aligned_counterclass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.separate_readings_match' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.reach_residual' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.roster_parity' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Codex's last run on the first draft, before the corrections** (`lake env lean Drafts/GeneralBatch1.lean` in `patterns_codex2`; 39 theorems):

```text
'Charge.fixed_action_every_circulation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.different_turns' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.lattice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.normalized' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.zero_action' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.closed_height' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.registered_angle_not_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.thirds_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.three_senses_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Charge.fourfold' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.continued_readings_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.kept_totals_allow_absence' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.modal_room_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.plane_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.diagonal_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.pair_absence_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Anti.roster_room' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.sum_fixes_no_part' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.sole_part' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.whole_charge_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.total_fixes_no_component' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.allocation_freedom' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.signed_choice_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Totals.signed_images' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.share_centre_eq_whole_centre' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.two_bump_centre' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.independent_centres' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.overlap_factorizes' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.overlap_one_profile' depends on axioms: [propext, Classical.choice, Quot.sound]
'WhereWhenWhat.real_overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Units.equation_part_forces_no_speed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Units.electric_double_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Energy.rest_invariant_superadditive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Energy.balanced_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Energy.aligned_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Energy.aligned_counterclass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.separate_readings_match' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.reach_residual' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.roster_parity' depends on axioms: [propext, Classical.choice, Quot.sound]
```
