import Mathlib

/-! # FREEZE-PREP-3 core `Round3_TimeCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-T (objects-framework), cards TC-1 to TC-4 with the check's companions (corr. 27) and `swapped_pairs_enough_at_most_two_sites` (an ADDITION the check did not list: SERIES-ALIGN-14 C14-8). Source: the fixed DeriveT.lean (scripts_T).
Source file: `theory_repo/docs/objects-framework/derive/scripts_T/DeriveT.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns_codex2 env lean` (no build). -/

set_option linter.unusedVariables false

/-!
# DERIVE-T scratch (`objects-framework` D4; home `object-collapse` COL-10, TM-3): the moment shared
# by separated bodies

Scratch for the derivation `docs\objects-framework\derive\DERIVE-T.md` (theory repository).
Compiled with `lake env lean` from `LEAN\patterns_codex2` (Mathlib only). Not a
library file, not built, nothing public. The mathematics is load bearing; every docstring is
narrative only (msg_993).

Class of every statement: every type of places or events, every index type of parts, sites or jumps
(N of them, any N), every time function, every offset function, every real value. No number of
bodies, no chosen clock, no place singled out. There is no difference between inside and outside L;
no statement here names L.

Cards: TC-1 `rate_fixes_no_offset`; TC-2 `account_kept_iff_each_moment_balances`;
TC-3 `moments_fixed_by_pairing`; TC-4 `onset_lags_decide`.

Carried in after the independent check (FIX-DERIVE-T, 6 December 2026): the checker's four
statements, word for word from `docs\objects-framework\reviews\CHECK-DERIVE-T_work\CheckDeriveT.lean`
(namespace `CheckDeriveT`, names unchanged): `compensation_apart_without_iso` (TC-2's companion: the
sentence of DT-3 that puts a jump and its compensation at one moment needs ISO);
`moments_agree_where_pairing_reaches` and `offsets_free_between_unreached_groups` (TC-3's companions:
what holds without CONN); `swapped_pairs_enough_at_most_two_sites` (TC-4's: three is the least
number of sites at which the swapped pairs do not decide one moment). The checker's members stay in
its file. The deriver's declarations below are unchanged.
-/

namespace DeriveT

/-! ## TC-1: the rate of a time at a clock fixes no offset between separated clocks -/

/-- **TC-1.** For every space `E` of places, every time function `T(t, x)` of the coordinate time
and the place, and every offset `k` of the place alone:

* (i) along every platform worldline `t ↦ (t, x)` the time `T` has the rate `r` exactly when `T + k`
  has the rate `r`: the relation `dτ = f dT` read on a platform holds for `T` exactly when it holds
  for `T + k`, whatever `k` is;
* (ii) along every path `y` of an observer in motion, the rate of `T + k` is the rate of `T` plus the
  rate of `k` along the path, and a clock with rate `τ'` (`≠ 0`) has the same rate in `T` and in
  `T + k` exactly when `k` does not change along the path at that moment.

Mathematics (the chain rule; the derivative of a constant). -/
theorem rate_fixes_no_offset {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (T : ℝ → E → ℝ) (k : E → ℝ) :
    (∀ (x : E) (s r : ℝ), HasDerivAt (fun t => T t x) r s ↔
      HasDerivAt (fun t => T t x + k x) r s) ∧
    (∀ (y : ℝ → E) (s r q τ' : ℝ), HasDerivAt (fun t => T t (y t)) r s →
      HasDerivAt (fun t => k (y t)) q s →
      HasDerivAt (fun t => T t (y t) + k (y t)) (r + q) s ∧
      (τ' ≠ 0 → r ≠ 0 → r + q ≠ 0 → (τ' / r = τ' / (r + q) ↔ q = 0))) := by
  sorry

/-! ## TC-2: the account is the same at every moment exactly when the jumps at each moment add to
zero -/

/-- The account at the moment `s` of a time whose moments put jump `i` at `m i`: the sum of every
jump at or before `s` (the starting account taken as zero). -/
noncomputable def account {ι V : Type*} [AddCommGroup V] (J : Finset ι) (d : ι → V) (m : ι → ℝ)
    (s : ℝ) : V :=
  ∑ i ∈ J.filter (fun i => m i ≤ s), d i

/-- **TC-2.** For every finite set `J` of jumps (any number, at any events of any parts), with values
`d i` in any additive group `V` of totals (the amount of energy in one observer's units, A3.1 with
A3.2; the momentum; any conserved total), and every time whose moments put jump `i` at `m i`: the
account is the same at every moment of that time exactly when, at every moment, the jumps at that
moment add to zero. So a jump is met by its compensation at one moment of the time, or the account
changes between them. Mathematics. -/
theorem account_kept_iff_each_moment_balances {ι V : Type*} [AddCommGroup V] (J : Finset ι)
    (d : ι → V) (m : ι → ℝ) :
    (∀ s s' : ℝ, account J d m s = account J d m s') ↔
      ∀ s : ℝ, ∑ i ∈ J.filter (fun i => m i = s), d i = 0 := by
  sorry

/-! ## TC-3: two times that keep every pair at one moment have the same moments -/

/-- **TC-3.** For every set `𝔈` of events, every assignment `part` of each event to the worldline of
one part (any number of parts), every pairing `R` of events (an equivalence: a jump and its
compensations, joined across every change), and every two times `T`, `T'`:

if each time puts every class of the pairing at one moment (`hT`, `hT'`: what TC-2 gives where the
jumps at a moment balance only within their class), each is one-to-one along every worldline
(`hinj`, `hinj'`: a time increases along every worldline), and the pairing reaches every part from
every event (`hconn`), then the two times have the same moments, and one is a relabeling of the
other: `T' = φ ∘ T`. Mathematics. -/
theorem moments_fixed_by_pairing {𝔈 ι : Type*} (part : 𝔈 → ι) (R : Setoid 𝔈) (T T' : 𝔈 → ℝ)
    (hT : ∀ e e', R e e' → T e = T e') (hT' : ∀ e e', R e e' → T' e = T' e')
    (hinj : ∀ e e', part e = part e' → T e = T e' → e = e')
    (hinj' : ∀ e e', part e = part e' → T' e = T' e' → e = e')
    (hconn : ∀ (e : 𝔈) (b : ι), ∃ e', part e' = b ∧ R e e') :
    (∀ e e', T e = T e' ↔ T' e = T' e') ∧ ∃ φ : ℝ → ℝ, ∀ e, T' e = φ (T e) := by
  sorry

/-! ## TC-4: the onset lags at N sites decide, free of every synchronization -/

/-- **TC-4.** For every index type `ι` of sites (any number of sites), every lag `m i j` of the
onset at site `j` after a change at site `i` (each clock reading taken into one time through the
clock's rate, A3.2 with the bridge):

* (a) the lags are differences of one value per site, `m i j = φ j − φ i`, exactly when
  `m i j + m j k = m i k` for every three sites;
* (b) for every offset `c` of the clocks (every synchronization), the lags read with the offsets,
  `m i j + c j − c i`, have that form exactly when `m` has it: the test is free of every
  synchronization;
* (c) for every run of a change at `i` at the moment `a i j` of a time `T` with its onset at `j` at
  the moment `b i j`, and every offset `k` with the onset at one moment of `T + k`
  (`b i j + k j = a i j + k i`), the lags read with the clock offsets `c` are `(c j − k j) − (c i − k i)`;
* (d) for every law whose onset at `j` waits at least `D i j` after the change at `i`, if
  `D i j + D j i > 0` for one pair of sites, the lags are not of that form;
* (e) with the light time `L i j` from `i` to `j` in `T`, the lead `a i j + L i j − b i j` of the light
  over the onset, read at the one site `j` on one clock, is `L i j + k j − k i` when the onset is at
  one moment of `T + k`, and the two leads of a swapped pair add to `L i j + L j i` for every `k`.
Mathematics. -/
theorem onset_lags_decide {ι : Type*} (m : ι → ι → ℝ) :
    ((∃ φ : ι → ℝ, ∀ i j, m i j = φ j - φ i) ↔ ∀ i j k, m i j + m j k = m i k) ∧
    (∀ c : ι → ℝ, (∃ φ : ι → ℝ, ∀ i j, m i j = φ j - φ i) ↔
      ∃ φ : ι → ℝ, ∀ i j, m i j + c j - c i = φ j - φ i) ∧
    (∀ a b : ι → ι → ℝ, ∀ k c : ι → ℝ, (∀ i j, b i j + k j = a i j + k i) →
      ∀ i j, (b i j + c j) - (a i j + c i) = (c j - k j) - (c i - k i)) ∧
    (∀ a b D : ι → ι → ℝ, ∀ c : ι → ℝ,
      (∀ i j, m i j = (b i j + c j) - (a i j + c i)) →
      (∀ i j, D i j ≤ b i j - a i j) →
      (∃ i j, 0 < D i j + D j i) → ¬ ∃ φ : ι → ℝ, ∀ i j, m i j = φ j - φ i) ∧
    (∀ a b L : ι → ι → ℝ, ∀ k : ι → ℝ, (∀ i j, b i j + k j = a i j + k i) →
      (∀ i j, a i j + L i j - b i j = L i j + k j - k i) ∧
      ∀ i j, (a i j + L i j - b i j) + (a j i + L j i - b j i) = L i j + L j i) := by
  sorry

/-- **TC-4 (a′), the swapped pairs alone do not decide one moment for every site.** For every index
type with three distinct sites (the least number of sites at which a cycle is not a swapped pair: a
number the mathematics produces), there are lags with `m i j + m j i = 0` for every two sites that
are not differences of one value per site. Mathematics. -/
theorem swapped_pairs_not_enough {ι : Type*} [DecidableEq ι] (i₁ i₂ i₃ : ι)
    (h12 : i₁ ≠ i₂) (h23 : i₂ ≠ i₃) (h13 : i₁ ≠ i₃) :
    ∃ m : ι → ι → ℝ, (∀ i j, m i j + m j i = 0) ∧ ¬ ∃ φ : ι → ℝ, ∀ i j, m i j = φ j - φ i := by
  sorry

end DeriveT

/-! # CHECK-DERIVE-T's statements, carried in by FIX-DERIVE-T

Word for word from `CheckDeriveT.lean` of the independent check (sha256 b0424e7d...7844), its
sections C-1 to C-3. Mathlib only. Class of every statement: every type of events, parts, groups,
sites or jumps, every group of totals, every time, every offset. No number of bodies, no chosen
clock, no place. -/

namespace CheckDeriveT

open DeriveT

/-! ## C-1. TC-2's "so" sentence needs ISO: without it a jump and its compensation can sit at two
moments of a time that keeps the account (a general counterexample: every group, every value, every
four distinct jumps, every two distinct moments). -/

theorem compensation_apart_without_iso {ι V : Type*} [DecidableEq ι] [AddCommGroup V]
    (i₁ i₂ i₃ i₄ : ι) (h12 : i₁ ≠ i₂) (h13 : i₁ ≠ i₃) (h14 : i₁ ≠ i₄) (h23 : i₂ ≠ i₃)
    (h24 : i₂ ≠ i₄) (h34 : i₃ ≠ i₄) (d : V) (s s' : ℝ) (hss : s ≠ s') :
    (∀ t t' : ℝ, account ({i₁, i₂, i₃, i₄} : Finset ι)
        (fun i => if i = i₁ ∨ i = i₃ then d else -d)
        (fun i => if i = i₁ ∨ i = i₄ then s else s') t =
      account ({i₁, i₂, i₃, i₄} : Finset ι)
        (fun i => if i = i₁ ∨ i = i₃ then d else -d)
        (fun i => if i = i₁ ∨ i = i₄ then s else s') t') ∧
    (fun i => if i = i₁ ∨ i = i₄ then s else s') i₁ ≠
      (fun i => if i = i₁ ∨ i = i₄ then s else s') i₂ := by
  sorry

/-! ## C-2. TC-3 where the pairing reaches, and where it does not -/

/-- Where the class of `e` meets the worldline of `e'`, the two times agree on whether `e` and `e'`
are at one moment (TC-3's argument, local; no CONN). -/
theorem moments_agree_where_pairing_reaches {𝔈 ι : Type*} (part : 𝔈 → ι) (R : Setoid 𝔈)
    (T T' : 𝔈 → ℝ)
    (hT : ∀ e e', R e e' → T e = T e') (hT' : ∀ e e', R e e' → T' e = T' e')
    (hinj : ∀ e e', part e = part e' → T e = T e' → e = e')
    (hinj' : ∀ e e', part e = part e' → T' e = T' e' → e = e')
    (e e' : 𝔈) (hreach : ∃ e'', part e'' = part e' ∧ R e e'') :
    T e = T e' ↔ T' e = T' e' := by
  sorry

/-- Where the pairing joins events only within groups of parts (`g` the group of a part), every
offset that is constant on each group keeps every hypothesis of TC-3, and moves the moments wherever
it differs between two groups: the moments between groups are not fixed (a general counterexample to
uniqueness without CONN: every pairing that stays within groups, every time, every offset). -/
theorem offsets_free_between_unreached_groups {𝔈 ι κ : Type*} (part : 𝔈 → ι) (g : ι → κ)
    (R : Setoid 𝔈) (T : 𝔈 → ℝ)
    (hR : ∀ e e', R e e' → g (part e) = g (part e'))
    (hT : ∀ e e', R e e' → T e = T e')
    (hinj : ∀ e e', part e = part e' → T e = T e' → e = e')
    (c : κ → ℝ) :
    (∀ e e', R e e' → T e + c (g (part e)) = T e' + c (g (part e'))) ∧
    (∀ e e', part e = part e' → T e + c (g (part e)) = T e' + c (g (part e')) → e = e') ∧
    (∀ e e', T e = T e' → c (g (part e)) ≠ c (g (part e')) →
      T e + c (g (part e)) ≠ T e' + c (g (part e'))) := by
  sorry

/-! ## C-3. Two sites: the swapped pairs alone decide one moment (so three is the least number at
which they do not, as `swapped_pairs_not_enough` says) -/

theorem swapped_pairs_enough_at_most_two_sites {ι : Type*} (m : ι → ι → ℝ)
    (htwo : ∀ i j k : ι, i = j ∨ j = k ∨ i = k)
    (hswap : ∀ i j, m i j + m j i = 0) :
    ∃ φ : ι → ℝ, ∀ i j, m i j = φ j - φ i := by
  sorry

end CheckDeriveT

/-! ## The axioms of every statement -/
