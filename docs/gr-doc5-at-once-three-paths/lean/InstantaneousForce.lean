/-
  The time invariance of the force: two particles.
  Why every force set by where the particles are acts at once (the author, msg_1999, 15 December 2026).

  The thought experiment (the gr-start-here page, the roadmap, not load bearing): two particles A and B inside a
  Gaussian surface that nothing crosses. Step 1: a hand moves A (energy put in). Step 2: the hand moves B (energy
  taken out). The information about where each particle is travels either by light or instantaneously.

  The minimum chain, three statements, every one general:

    felt_place                        D: under every delay, in step 2 the force on B is set by where A was
                                      before step 1 (step 2 made before the delay has passed) or by where A is
                                      after step 1 (step 2 made after it; at once, always).
    force_eq_of_taken_out_eq          The f · dr integral: two forces that take out the same energy on every
                                      short straight move of B from b, in every direction, are the same at b.
    force_set_by_place_acts_at_once   HEADLINE.

  The class, with no specific law, number or example in any statement or proof:
    E  : any real inner-product space: the places of B (any number of distance coordinates);
    ι  : any index set: the other particles, called A together, that step 1 may move (any number of them);
    φ c y : the force on B at the place y when the places of A that set it are c; any function, continuous in y;
    τ k t : the delay with which particle k of A acts on B at the moment t; any function;
    W₁ : the energy taken out minus put in during step 1, along whatever path A follows; any function;
    dE : the change of the energy held inside the surface apart from the hand, over a run with these moves; any
         function, the same for the two runs X and Y, which start in one state and end in one state (premise P2).

  No `sorry`, no `axiom`, no `native_decide`.
-/
import Mathlib

open MeasureTheory Filter Topology

namespace InstantaneousMsg1999

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {ι : Type*}

/-- **The force on B under a law with delays (hypothesis D; at once is the delay zero, I).**
The force on B at the moment `t`, as a function of B's place: set by where each particle `k` of A was at the
moment `t - τ k t`.

Pseudo code:
  forceOnB(t)(y) = φ( (x_k(t − τ_k(t)))_k , y )
  D ("by light"): τ_k(t) > 0, the time the information takes;  I ("instantaneously"): τ_k(t) = 0. -/
def forceOnB (φ : (ι → E) → E → E) (xA : ℝ → ι → E) (τ : ι → ℝ → ℝ) (t : ℝ) : E → E :=
  φ (fun k => xA (t - τ k t) k)

/-- **The energy taken out on a straight move of B (premise P3, the f · dr integral).**
B moves from `b` to `b + s • e` along the straight path `r ↦ b + r • e`, `r` from `0` to `s`, starting and ending at
rest, under the force `F` (a function of B's place). The energy the hand takes out minus the energy it puts in is
the work of `F` along the path.

Pseudo code:
  takenOut(F, b, e, s) = ∫₀ˢ ⟪F(b + r e), e⟫ dr          (= ∫ F · dr along the move) -/
noncomputable def takenOut (F : E → E) (b e : E) (s : ℝ) : ℝ :=
  ∫ r in (0 : ℝ)..s, inner ℝ (F (b + r • e)) e

omit [NormedAddCommGroup E] [InnerProductSpace ℝ E] in
/-- **Step 1 of the derivation (D): which places of A set the force on B during step 2.**
For every force law `φ`, every motion `xA` of A, every delay `τ`, every moment `t`:
(i) if A is at rest at `a` at every moment up to `t₀` (step 1 begins at `t₀`), and at the moment `t` every delay
is at least `τ₀` and `t ≤ t₀ + τ₀`, then the force on B at `t` is `φ a`: B moves as if A had not moved;
(ii) if A is at rest at `a'` at every moment from `t₁` on (step 1 ends at `t₁`), and at the moment `t` every
delay since `t₁` has passed, then the force on B at `t` is `φ a'`. At once (`τ = 0`), (ii) holds at every
moment `t ≥ t₁`.

Pseudo code:
  x_A(u) = a  for u ≤ t₀,   x_A(u) = a'  for u ≥ t₁
  (i)  τ_k(t) ≥ τ₀ for every k,  t ≤ t₀ + τ₀   ⟹  t − τ_k(t) ≤ t₀  ⟹  forceOnB(t) = φ(a)
  (ii) t ≥ t₁ + τ_k(t) for every k              ⟹  t − τ_k(t) ≥ t₁  ⟹  forceOnB(t) = φ(a')
  Run X (step 2 made right away, before the delay has passed): B feels φ(a).
  Run Y (step 2 made after the delay has passed), and every run at once: B feels φ(a'). -/
theorem felt_place (φ : (ι → E) → E → E) (xA : ℝ → ι → E) (τ : ι → ℝ → ℝ)
    (a a' : ι → E) (t₀ t₁ τ₀ t : ℝ)
    (hbefore : ∀ u ≤ t₀, xA u = a) (hafter : ∀ u, t₁ ≤ u → xA u = a') :
    ((∀ k, τ₀ ≤ τ k t) → t ≤ t₀ + τ₀ → forceOnB φ xA τ t = φ a) ∧
    ((∀ k, t₁ + τ k t ≤ t) → forceOnB φ xA τ t = φ a') := by
  constructor
  · intro hτ ht
    unfold forceOnB
    congr 1
    funext k
    rw [hbefore (t - τ k t) (by linarith [hτ k])]
  · intro hτ
    unfold forceOnB
    congr 1
    funext k
    rw [hafter (t - τ k t) (by linarith [hτ k])]

/-- **Step 3 of the derivation (the f · dr integral): the same energy on every short move gives the same force.**
For every two forces `F`, `G` on B (continuous functions of B's place) and every place `b`: if, in every
direction `e`, every straight move of B from `b` short enough takes out the same energy under `F` as under `G`,
then `F b = G b`.

Pseudo code:
  e    := F(b) − G(b)
  g(r) := ⟪F(b + r e) − G(b + r e), e⟫                     (continuous)
  takenOut(F, b, e, s) − takenOut(G, b, e, s) = ∫₀ˢ g       (linearity of the integral)
  = 0 for every s near 0                                    (hypothesis)
  d/ds ∫₀ˢ g at s = 0 is g(0)                               (fundamental theorem of calculus)
  ⟹ g(0) = 0,  g(0) = ⟪e, e⟫ = ‖e‖²  ⟹  e = 0  ⟹  F(b) = G(b) -/
theorem force_eq_of_taken_out_eq (F G : E → E) (hF : Continuous F) (hG : Continuous G) (b : E)
    (h : ∀ e : E, ∀ᶠ s in 𝓝 (0 : ℝ), takenOut F b e s = takenOut G b e s) :
    F b = G b := by
  set e : E := F b - G b with he
  have hpath : Continuous fun r : ℝ => b + r • e :=
    continuous_const.add (continuous_id.smul continuous_const)
  have hFi : Continuous fun r : ℝ => inner ℝ (F (b + r • e)) e :=
    (hF.comp hpath).inner continuous_const
  have hGi : Continuous fun r : ℝ => inner ℝ (G (b + r • e)) e :=
    (hG.comp hpath).inner continuous_const
  set g : ℝ → ℝ := fun r => inner ℝ (F (b + r • e)) e - inner ℝ (G (b + r • e)) e with hg_def
  have hg : Continuous g := hFi.sub hGi
  -- the difference of the two energies taken out is the integral of g
  have hdiff : ∀ s : ℝ, takenOut F b e s - takenOut G b e s = ∫ r in (0 : ℝ)..s, g r := by
    intro s
    unfold takenOut
    rw [hg_def, intervalIntegral.integral_sub (hFi.intervalIntegrable _ _) (hGi.intervalIntegrable _ _)]
  -- its derivative at the start of the move is g 0
  have hd : HasDerivAt (fun s => ∫ r in (0 : ℝ)..s, g r) (g 0) 0 :=
    (hg.integral_hasStrictDerivAt 0 0).hasDerivAt
  -- it is zero for every move short enough, so its derivative there is 0
  have hzero : (fun s => ∫ r in (0 : ℝ)..s, g r) =ᶠ[𝓝 0] fun _ => (0 : ℝ) := by
    filter_upwards [h e] with s hs
    rw [← hdiff, hs, sub_self]
  have hd0 : HasDerivAt (fun s => ∫ r in (0 : ℝ)..s, g r) 0 0 :=
    (hasDerivAt_const (0 : ℝ) (0 : ℝ)).congr_of_eventuallyEq hzero
  have hg0 : g 0 = 0 := hd.unique hd0
  -- g 0 = ⟪e, e⟫
  have h1 : g 0 = inner ℝ e e := by
    simp only [hg_def, zero_smul, add_zero, he, inner_sub_left]
  have hee : inner ℝ e e = (0 : ℝ) := by
    rw [← h1]
    exact hg0
  have he0 : e = 0 := inner_self_eq_zero.mp hee
  exact sub_eq_zero.mp he0

/-- **HEADLINE: every force set by where the particles are acts at once.**
For every force law `φ` on B that is continuous in B's place and that depends on where A is
(`φ a b ≠ φ a' b` for some places), every energy `W₁` of step 1 and every change `dE` of the energy held inside
apart from the hand (the same on the two runs, which start in one state and end in one state: P2): it is NOT the
case that, for every start `(a, b)`, every `a'` close enough to `a`, every direction `e` and every `s` small
enough, the energy taken out minus put in is `- dE` on both runs
  X: step 1 (A from a to a'), then right away step 2 (B from b to b + s e) before the delay has passed, so that
     B feels A at a (`felt_place` (i)), and
  Y: step 1, then step 2 after the delay has passed, so that B feels A at a' (`felt_place` (ii)).
"Close enough" and "small enough" are the room every positive delay leaves: moves short enough are made before it
has passed. So under every delay, however short, conservation (P1 with P2 and P3) fails on some run; the force
must act at once (I), where runs X and Y are one and the same run.

Pseudo code:
  suppose conservation on X and Y:
    W₁ + takenOut(φ(a),  b, e, s) = −dE(a, a', b, e, s)
    W₁ + takenOut(φ(a'), b, e, s) = −dE(a, a', b, e, s)
  ⟹ takenOut(φ(a), b, e, s) = takenOut(φ(a'), b, e, s)   for every e, every s small enough   (Step 2)
  ⟹ φ(a, b) = φ(a', b)                                     (force_eq_of_taken_out_eq, Step 3)
  for every a' close enough to a: c ↦ φ(c, b) is locally constant
  the places of A form one connected whole (ι → E is convex)
  ⟹ φ(c, b) = φ(c', b) for every c, c'                     (Step 4)
  but φ depends on where A is (hdep): so conservation cannot hold on every such run. -/
theorem force_set_by_place_acts_at_once
    (φ : (ι → E) → E → E) (hφ : ∀ c, Continuous (φ c))
    (hdep : ∃ (a a' : ι → E) (b : E), φ a b ≠ φ a' b)
    (W₁ : (ι → E) → (ι → E) → E → ℝ) (dE : (ι → E) → (ι → E) → E → E → ℝ → ℝ) :
    ¬ ∀ (a : ι → E) (b : E), ∀ᶠ a' in 𝓝 a, ∀ e : E, ∀ᶠ s in 𝓝 (0 : ℝ),
        W₁ a a' b + takenOut (φ a) b e s = - dE a a' b e s ∧
        W₁ a a' b + takenOut (φ a') b e s = - dE a a' b e s := by
  intro hcons
  obtain ⟨a₀, a₀', b₀, hne⟩ := hdep
  apply hne
  -- Steps 2 and 3: for every a' close enough to a, the force on B at b₀ is the same
  have hloc : IsLocallyConstant (fun c => φ c b₀) := by
    rw [IsLocallyConstant.iff_eventually_eq]
    intro a
    filter_upwards [hcons a b₀] with a' ha'
    refine (force_eq_of_taken_out_eq (φ a) (φ a') (hφ a) (hφ a') b₀ (fun e => ?_)).symm
    filter_upwards [ha' e] with s hs
    linarith [hs.1, hs.2]
  -- Step 4: the places of A form one connected whole
  exact hloc.apply_eq_of_isPreconnected
    (convex_univ : Convex ℝ (Set.univ : Set (ι → E))).isPreconnected trivial trivial

end InstantaneousMsg1999

-- The axioms each statement rests on (the check prints them):
#print axioms InstantaneousMsg1999.felt_place
#print axioms InstantaneousMsg1999.force_eq_of_taken_out_eq
#print axioms InstantaneousMsg1999.force_set_by_place_acts_at_once
