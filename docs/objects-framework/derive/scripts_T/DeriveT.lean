import Mathlib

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
  refine ⟨fun x s r => ?_, fun y s r q τ' hT hk => ⟨hT.add hk, fun hτ hr hrq => ?_⟩⟩
  · exact (hasDerivAt_add_const_iff (k x)).symm
  · rw [div_eq_div_iff hr hrq]
    constructor
    · intro h
      have h2 : τ' * q = 0 := by linarith
      rcases mul_eq_zero.mp h2 with h3 | h3
      · exact absurd h3 hτ
      · exact h3
    · intro h
      rw [h, add_zero]

/-! ## TC-2: the account is the same at every moment exactly when the jumps at each moment add to
zero -/

/-- The account at the moment `s` of a time whose moments put jump `i` at `m i`: the sum of every
jump at or before `s` (the starting account taken as zero). -/
noncomputable def account {ι V : Type*} [AddCommGroup V] (J : Finset ι) (d : ι → V) (m : ι → ℝ)
    (s : ℝ) : V :=
  ∑ i ∈ J.filter (fun i => m i ≤ s), d i

theorem account_split {ι V : Type*} [AddCommGroup V] (J : Finset ι) (d : ι → V) (m : ι → ℝ)
    (s : ℝ) :
    account J d m s = ∑ i ∈ J.filter (fun i => m i < s), d i +
      ∑ i ∈ J.filter (fun i => m i = s), d i := by
  unfold account
  rw [← Finset.sum_filter_add_sum_filter_not (J.filter (fun i => m i ≤ s)) (fun i => m i < s)]
  rw [Finset.filter_filter, Finset.filter_filter]
  congr 1
  · apply Finset.sum_congr _ (fun _ _ => rfl)
    apply Finset.filter_congr
    intro i _
    constructor
    · intro h
      exact h.2
    · intro h
      exact ⟨h.le, h⟩
  · apply Finset.sum_congr _ (fun _ _ => rfl)
    apply Finset.filter_congr
    intro i _
    constructor
    · intro h
      exact le_antisymm h.1 (not_lt.mp h.2)
    · intro h
      exact ⟨h.le, not_lt.mpr h.ge⟩

theorem account_below {ι V : Type*} [AddCommGroup V] (J : Finset ι) (d : ι → V) (m : ι → ℝ) :
    ∃ s₀ : ℝ, ∀ s ≤ s₀, account J d m s = 0 := by
  obtain ⟨b, hb⟩ := (J.image m).bddBelow
  refine ⟨b - 1, fun s hs => ?_⟩
  unfold account
  apply Finset.sum_eq_zero
  intro i hi
  rw [Finset.mem_filter] at hi
  have h1 : b ≤ m i := hb (Finset.mem_image_of_mem m hi.1)
  linarith [hi.2]

theorem account_before {ι V : Type*} [AddCommGroup V] (J : Finset ι) (d : ι → V) (m : ι → ℝ)
    (s : ℝ) :
    (∑ i ∈ J.filter (fun i => m i < s), d i = 0) ∨
      ∃ s' < s, ∑ i ∈ J.filter (fun i => m i < s), d i = account J d m s' := by
  by_cases hS : ((J.image m).filter (fun v => v < s)).Nonempty
  · right
    have hmem : ((J.image m).filter (fun v => v < s)).max' hS ∈
        (J.image m).filter (fun v => v < s) := Finset.max'_mem _ hS
    have hlt : ((J.image m).filter (fun v => v < s)).max' hS < s := (Finset.mem_filter.mp hmem).2
    refine ⟨((J.image m).filter (fun v => v < s)).max' hS, hlt, ?_⟩
    unfold account
    apply Finset.sum_congr _ (fun _ _ => rfl)
    apply Finset.filter_congr
    intro i hi
    constructor
    · intro h
      apply Finset.le_max'
      exact Finset.mem_filter.mpr ⟨Finset.mem_image_of_mem m hi, h⟩
    · intro h
      exact lt_of_le_of_lt h hlt
  · left
    apply Finset.sum_eq_zero
    intro i hi
    rw [Finset.mem_filter] at hi
    exfalso
    apply hS
    exact ⟨m i, Finset.mem_filter.mpr ⟨Finset.mem_image_of_mem m hi.1, hi.2⟩⟩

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
  constructor
  · intro hsame
    obtain ⟨s₀, hs₀⟩ := account_below J d m
    have hzero : ∀ s, account J d m s = 0 := by
      intro s
      rw [hsame s s₀]
      exact hs₀ s₀ le_rfl
    intro s
    have hsplit := account_split J d m s
    rw [hzero s] at hsplit
    rcases account_before J d m s with h | ⟨s', _, h⟩
    · rw [h, zero_add] at hsplit
      exact hsplit.symm
    · rw [h, hzero s', zero_add] at hsplit
      exact hsplit.symm
  · intro hbal
    have hzero : ∀ s, account J d m s = 0 := by
      intro s
      unfold account
      rw [← Finset.sum_fiberwise_of_maps_to (s := J.filter (fun i => m i ≤ s))
        (t := (J.image m).filter (fun v => v ≤ s)) (g := m)]
      · apply Finset.sum_eq_zero
        intro v hv
        have hvs : v ≤ s := (Finset.mem_filter.mp hv).2
        rw [Finset.filter_filter]
        have h := hbal v
        rw [← h]
        apply Finset.sum_congr _ (fun _ _ => rfl)
        apply Finset.filter_congr
        intro i _
        constructor
        · intro hh
          exact hh.2
        · intro hh
          exact ⟨hh ▸ hvs, hh⟩
      · intro i hi
        rw [Finset.mem_filter] at hi ⊢
        exact ⟨Finset.mem_image_of_mem m hi.1, hi.2⟩
    intro s s'
    rw [hzero s, hzero s']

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
  have hsame : ∀ e e', T e = T e' ↔ T' e = T' e' := by
    intro e e'
    constructor
    · intro h
      obtain ⟨e'', hp, hR⟩ := hconn e (part e')
      have h1 : T e'' = T e' := by rw [← hT e e'' hR, h]
      have h2 : e'' = e' := hinj e'' e' hp h1
      rw [h2] at hR
      exact hT' e e' hR
    · intro h
      obtain ⟨e'', hp, hR⟩ := hconn e (part e')
      have h1 : T' e'' = T' e' := by rw [← hT' e e'' hR, h]
      have h2 : e'' = e' := hinj' e'' e' hp h1
      rw [h2] at hR
      exact hT e e' hR
  refine ⟨hsame, ?_⟩
  classical
  refine ⟨fun v => if h : ∃ e, T e = v then T' (Classical.choose h) else 0, fun e => ?_⟩
  have hex : ∃ e₀, T e₀ = T e := ⟨e, rfl⟩
  dsimp only
  split_ifs
  exact ((hsame _ _).mp (Classical.choose_spec hex)).symm

/-- A member of TC-3's class (its hypotheses are met; not load bearing): the events are a part and a
moment, `ι × ℝ`, for every index type `ι` of parts; the pairing joins the events of one moment; `T`
is the moment and `T'` its exponential. -/
example {ι : Type*} :
    let R : Setoid (ι × ℝ) := Setoid.ker Prod.snd
    (∀ e e' : ι × ℝ, R e e' → e.2 = e'.2) ∧ (∀ e e' : ι × ℝ, R e e' → Real.exp e.2 = Real.exp e'.2) ∧
    (∀ e e' : ι × ℝ, e.1 = e'.1 → e.2 = e'.2 → e = e') ∧
    (∀ e e' : ι × ℝ, e.1 = e'.1 → Real.exp e.2 = Real.exp e'.2 → e = e') ∧
    (∀ (e : ι × ℝ) (b : ι), ∃ e' : ι × ℝ, e'.1 = b ∧ R e e') := by
  intro R
  refine ⟨fun e e' h => h, fun e e' h => by rw [show e.2 = e'.2 from h], fun e e' h1 h2 =>
    Prod.ext h1 h2, fun e e' h1 h2 => Prod.ext h1 (Real.exp_injective h2), fun e b =>
    ⟨(b, e.2), rfl, rfl⟩⟩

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
  refine ⟨⟨?_, ?_⟩, ?_, ?_, ?_, ?_⟩
  · rintro ⟨φ, hφ⟩ i j k
    rw [hφ i j, hφ j k, hφ i k]
    ring
  · intro htri
    by_cases hne : Nonempty ι
    · obtain ⟨i₀⟩ := hne
      refine ⟨fun j => m i₀ j, fun i j => ?_⟩
      have h1 := htri i₀ i j
      linarith
    · refine ⟨fun _ => 0, fun i _ => ?_⟩
      exact absurd ⟨i⟩ hne
  · intro c
    constructor
    · rintro ⟨φ, hφ⟩
      exact ⟨fun j => φ j + c j, fun i j => by rw [hφ i j]; ring⟩
    · rintro ⟨φ, hφ⟩
      exact ⟨fun j => φ j - c j, fun i j => by have := hφ i j; linarith⟩
  · intro a b k c hk i j
    have := hk i j
    linarith
  · intro a b D c hm hD hpos hpot
    obtain ⟨i, j, hij⟩ := hpos
    obtain ⟨φ, hφ⟩ := hpot
    have h1 := hφ i j
    have h2 := hφ j i
    have h3 := hm i j
    have h4 := hm j i
    have h5 := hD i j
    have h6 := hD j i
    linarith
  · intro a b L k hk
    refine ⟨fun i j => ?_, fun i j => ?_⟩
    · have := hk i j
      linarith
    · have := hk i j
      have := hk j i
      linarith

/-- **TC-4 (a′), the swapped pairs alone do not decide one moment for every site.** For every index
type with three distinct sites (the least number of sites at which a cycle is not a swapped pair: a
number the mathematics produces), there are lags with `m i j + m j i = 0` for every two sites that
are not differences of one value per site. Mathematics. -/
theorem swapped_pairs_not_enough {ι : Type*} [DecidableEq ι] (i₁ i₂ i₃ : ι)
    (h12 : i₁ ≠ i₂) (h23 : i₂ ≠ i₃) (h13 : i₁ ≠ i₃) :
    ∃ m : ι → ι → ℝ, (∀ i j, m i j + m j i = 0) ∧ ¬ ∃ φ : ι → ℝ, ∀ i j, m i j = φ j - φ i := by
  let σ : ι → ι → ℝ := fun i j =>
    if i = i₁ ∧ j = i₂ then 1 else if i = i₂ ∧ j = i₁ then -1 else 0
  refine ⟨σ, fun i j => ?_, ?_⟩
  · simp only [σ]
    by_cases ha : i = i₁ ∧ j = i₂
    · obtain ⟨rfl, rfl⟩ := ha
      simp [h12, h12.symm]
    · by_cases hb : i = i₂ ∧ j = i₁
      · obtain ⟨rfl, rfl⟩ := hb
        simp [h12, h12.symm]
      · have hc : ¬ (j = i₁ ∧ i = i₂) := fun h => hb ⟨h.2, h.1⟩
        have hd : ¬ (j = i₂ ∧ i = i₁) := fun h => ha ⟨h.2, h.1⟩
        simp [ha, hb, hc, hd]
  · rintro ⟨φ, hφ⟩
    have e12 := hφ i₁ i₂
    have e23 := hφ i₂ i₃
    have e31 := hφ i₃ i₁
    simp only [σ] at e12 e23 e31
    simp [h12, h12.symm, h23.symm, h13.symm] at e12 e23 e31
    linarith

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
  refine ⟨?_, ?_⟩
  · rw [account_kept_iff_each_moment_balances]
    intro t
    rw [Finset.sum_filter]
    rw [Finset.sum_insert (by simp [h12, h13, h14]), Finset.sum_insert (by simp [h23, h24]),
      Finset.sum_insert (by simp [h34]), Finset.sum_singleton]
    by_cases hs : s = t <;> by_cases hs' : s' = t <;>
      simp [h12, h13, h14, h23, h24, h34, h12.symm, h13.symm, h14.symm, h23.symm, h24.symm,
        h34.symm, hs, hs']
  · simp [h12.symm, h24, hss]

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
  obtain ⟨e'', hp, hR⟩ := hreach
  constructor
  · intro h
    have h1 : T e'' = T e' := by rw [← hT e e'' hR, h]
    have h2 : e'' = e' := hinj e'' e' hp h1
    rw [h2] at hR
    exact hT' e e' hR
  · intro h
    have h1 : T' e'' = T' e' := by rw [← hT' e e'' hR, h]
    have h2 : e'' = e' := hinj' e'' e' hp h1
    rw [h2] at hR
    exact hT e e' hR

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
  refine ⟨fun e e' h => by rw [hT e e' h, hR e e' h], fun e e' hp h => ?_, fun e e' h hc => ?_⟩
  · apply hinj e e' hp
    rw [hp] at h
    linarith
  · intro h2
    apply hc
    linarith

/-! ## C-3. Two sites: the swapped pairs alone decide one moment (so three is the least number at
which they do not, as `swapped_pairs_not_enough` says) -/

theorem swapped_pairs_enough_at_most_two_sites {ι : Type*} (m : ι → ι → ℝ)
    (htwo : ∀ i j k : ι, i = j ∨ j = k ∨ i = k)
    (hswap : ∀ i j, m i j + m j i = 0) :
    ∃ φ : ι → ℝ, ∀ i j, m i j = φ j - φ i := by
  have hdiag : ∀ i, m i i = 0 := fun i => by have := hswap i i; linarith
  by_cases hne : Nonempty ι
  · obtain ⟨i₀⟩ := hne
    refine ⟨fun j => m i₀ j, fun i j => ?_⟩
    rcases htwo i₀ i j with h | h | h
    · subst h; simp [hdiag]
    · subst h; simp [hdiag]
    · subst h; have := hswap i i₀; simp [hdiag]; linarith
  · exact ⟨fun _ => 0, fun i _ => absurd ⟨i⟩ hne⟩

end CheckDeriveT

/-! ## The axioms of every statement -/

#print axioms DeriveT.rate_fixes_no_offset
#print axioms DeriveT.account_kept_iff_each_moment_balances
#print axioms DeriveT.moments_fixed_by_pairing
#print axioms DeriveT.onset_lags_decide
#print axioms DeriveT.swapped_pairs_not_enough
#print axioms CheckDeriveT.compensation_apart_without_iso
#print axioms CheckDeriveT.moments_agree_where_pairing_reaches
#print axioms CheckDeriveT.offsets_free_between_unreached_groups
#print axioms CheckDeriveT.swapped_pairs_enough_at_most_two_sites
