import Proofs.Instances.RealSystems

/-! # FREEZE-MERGE-3 core `Round3_RbSlopeCarriersCore.lean` (statements only; every proof is `sorry`)

Written by FREEZE-MERGE-3, Sunday 6 December 2026, on the project manager's decision 5 (the merge of round 3):
the three general carriers of card c7 of DERIVE-RB-SLOPE (gr-doc12-real-systems), G-RB1 (i), G-RB2 and G-RB3,
which CHECK-FREEZE-ROUND3-B (section 3; section 11 item 3) asks to freeze in c7's place. c7's two parts are
SPECIFIC and wait on the author's yes by name to the worked example; these three are GENERAL (mathematics on
functions: every slope, every bound, every orbit `0 < a < p`, every measurable `k` of the bound).
Source file: `LEAN/patterns_codex2/fix_rb_slope/RbSlopeFix.lean`; each docstring and statement
below is its text, character for character; the `import` and `open` lines are the source's, and every
definition the statements use is the published `Proofs/General/RulersAll.lean`'s (tag `gr-site-v2.24.0`).
Compile with `lake -d LEAN/gemini env lean` (no build). -/

set_option linter.unusedVariables false

open Real MeasureTheory Set Filter Topology
open Proofs.General.RulersAll Proofs.Instances.RealSystems

namespace DeriveRbSlope

/-! ## Part G: the general carriers of card c7 -/

/-- G-RB1 (mathematics). A rulers `Y = 1 − g·u + u²·k(u)` that is positive at `u`, with `|k(u)| ≤ K`,
has `g·u < 1 + K·u²`: no rulers of the bound is positive at `u` once `g ≥ (1 + K·u²)/u`. Class: every
`g`, `K`, `u`, `k`; no number, no special place (there is no difference between inside and outside L). -/
theorem slope_lt_of_rulers_pos (g K u : ℝ) (k : ℝ → ℝ) (hkK : |k u| ≤ K)
    (hY : 0 < rulersY g k u) : g * u < 1 + K * u ^ 2 := by
  sorry

/-- G-RB2 (mathematics). **The family member's turn, bounded from below for every slope `g ≥ 0`.**
For `0 < a < p`, `1 − g·u > 0` on `[a, p]` (`rmY0m > 0`) and `Π₀,lo > 0`: `π·g·(a + p) ≤ Θ₀`.
Proof: `Ẽ₀` is convex on `[a, p]` (`rmA_dd2_E0`: `0 < Ẽ₀[a, p, u] ≤ E₂`), so `Π₀,lo ≤ Π₀ < 1`; then
`1/(Y₀√Π₀) ≥ 1/Y₀ ≥ 1 + g·u` (as `(1 + g·u)(1 − g·u) ≤ 1`), and `∫₀^π u(χ) dχ = π(a + p)/2`.
Class: every `g ≥ 0`, every `a < p`; no number, no special place (there is no difference between
inside and outside L). -/
theorem family_turn_ge_linear (g a p : ℝ) (ha : 0 < a) (hap : a < p) (hg : 0 ≤ g)
    (hy0m : 0 < rmY0m g a p) (hP0 : 0 < rmPi0lo g a p) :
    π * g * (a + p) ≤ orbitTurn (fun u => 1 - g * u) (orbitE (fun u => 1 - g * u) a) a p := by
  sorry

/-- G-RB3 (mathematics). **Every rulers of the bound, bounded from below.** For every `g ≥ 0`,
`K ≥ 0`, `0 < a < p`, every measurable `k` with `|k| ≤ K` on `[a, p]`, under the four conditions
of `orbit_turn_remainder_bound`: `π·g·(a + p) − R_M(K, g, a, p) ≤ Θ(1 − g·u + u²·k(u))`.
`orbit_turn_remainder_bound` with `family_turn_ge_linear`. Class: every `g ≥ 0`, `K`, `a < p`,
every measurable `k` of the bound; no number, no special place (there is no difference between
inside and outside L). -/
theorem orbit_turn_ge_linear_sub_RM (g K a p : ℝ) (k : ℝ → ℝ) (ha : 0 < a) (hap : a < p)
    (hg : 0 ≤ g) (hK : 0 ≤ K) (hk : Measurable k) (hkK : ∀ u ∈ Icc a p, |k u| ≤ K)
    (hym : 0 < rmYm g K a p) (hy0m : 0 < rmY0m g a p) (hE1 : rmDbar g K a p < rmE1 g a p)
    (hPi : 0 < rmPilo g K a p) :
    π * g * (a + p) - remainderRM g K a p ≤
      orbitTurn (rulersY g k) (orbitE (rulersY g k) a) a p := by
  sorry

end DeriveRbSlope
