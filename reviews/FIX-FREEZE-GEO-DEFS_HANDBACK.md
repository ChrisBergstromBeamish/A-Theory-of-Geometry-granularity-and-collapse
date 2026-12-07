# FIX-FREEZE-GEO-DEFS · hand-back

**State:** DONE, Sunday 6 December 2026, work from 01:20 PST, this file written 01:40 PST (by `date`). The eleven corrections of `docs\object-geometry\reviews\CHECK-FREEZE-GEO-DEFS.md` are applied to the frozen Geometry definitions, in the checker's words and with its Lean. Each correction makes a definition wider or exact; each place in the text says what was narrower and why it no longer is. Nothing is weakened (rule 9: see Section 7). No `lake build`; no root, no `Drafts\` folder, no SPEC card and no review written or edited; no Downloads folder opened.

## 1. Files

| File | What | SHA-256 |
|---|---|---|
| `T\docs\object-geometry\derive\FREEZE-GEO-DEFS.md` | the corrected frozen text (367 lines) | `56501232e5db055d93f48f459d5f9f160ff57aa8b70b9086c8e57289fdcd222b` |
| `T\docs\object-geometry\derive\FreezeGeoDefs.lean` | the corrected Lean (1220 lines), byte-identical to my folder's copy | `5b0a0a059cfdeabd5a7f3eb979a3ca1e4b1b641fc3319ce419b95f79c2ff079f` |
| `T\docs\object-geometry\derive\FREEZE-GEO-DEFS.md.before_fix` | backup of the text before the fix | `c6b417f4ec7d512e95f8262c2c9d803474b3b951461e08647a7af88f987dbe74` |
| `T\docs\object-geometry\derive\FreezeGeoDefs.lean.before_fix` | backup of the Lean before the fix (= the freeze's stated hash) | `d5bb3787812bed504a62f5044b4c7275f4f60e1f41994480b9fe8bb615bfaf34` |
| `LEAN\patterns_codex2\fix_freeze_geo_defs\FreezeGeoDefs.lean` | my compiled copy | as above |
| same folder: `compile1.log`, `compile2.log` | the last: `exit 0`, 15 `#print axioms` lines, each `[propext, Classical.choice, Quot.sound]`, nothing else | |
| same folder: `copy_check.py`, `copy_check.log` | the WWW copy against `GeneralBatch1.lean` lines 492 to 591 (SHA-256 `17d9be02…c8ac6`): SAME, 100 lines | |
| same folder: `DecayOver_L10.lean`, `compile_L10.log` | task L10's exact file, compiled: `exit 0`, standard axioms only | `e92e7d5614b7e50727de92ef8048de56b58c049ff2e93144f2659ae9135ad5f1` |

Compiled with `lake -d LEAN\patterns env lean FreezeGeoDefs.lean` from my folder (01:26, 01:35, 01:36 PST; the last is the file in place). No `sorry`, no `admit`, no `axiom` declaration, no error, no warning. Unchanged: `patterns_codex2\freeze_geo_defs\` (its Lean still has the hash `d5bb3787…faf34`) and the checker's folder.

## 2. The corrections, where each stands

| Id | In the text (`FREEZE-GEO-DEFS.md`) | In the Lean | Narrower before; now |
|---|---|---|---|
| C1 | 1.1 (the checker's new definition, and a note), 1.2, 1.3 (8), 1.4, 6, 9, 10 (1) | `InternalForm` with `lagrangian`, `energy` slots; `QuadraticForm` (𝔔) with `lagrangian_eq`, `energy_eq`; `Geometry.Quadratic`; checks K1, K2, K3 | c2 was the class of quadratic actions and so closed SEL-01's open selection (quartic candidate 6, candidate 7 linear in u̇, both NOT EXCLUDED); now the action is a slot and QUAD a named subclass, on which every result that needs modes rests by name |
| C2 | 1.1 item 2, items 3 to 5, 2.1 (sphere), 2.2, 3.1, 3.2 (`scalar`, `instRC`) | `𝕜` with `RCLike 𝕜`; `Submodule 𝕜`; Hermitian 𝔮; `sphereForm` over any finite-dimensional complex V; `scalar7` | V was real on every space, K_S's "1 complex" only a real plane; now the scalars are chosen per space, and over ℝ every frozen statement is unchanged |
| C3 | 1.1 item 7, 1.2, 1.3 (3), 2.2, 3.3, 3.4 (8), 6, 7 item 5 | no clock structure field; `Geometry.ClockOnPlatform P τ` | DOES NOT AGREE as frozen (Section 3 here) |
| C4 | 3.1 item 8, 3.2, 3.3 (`Block`, `place`), 3.4 (12), 3.7, 5 (D1 closed) | `Ext`, `extScalar`, `profile`, `density`; `Block` with `G.Ext`; `Geometry.place`; K6, K9, K10 | the whole's density and profile on M³ were outside c5 and the place P was free; now P(T) = (T, place) is the whole's own place, from its own history |
| C5 | 0, 4.1, 4.2, 4.4, 10 (2) | `WhereWhenWhat.GranularityOver`, `DSpaceOver`, `TurnsOver`, `Whole`, `ofDecay`, `decay_complete_iff`, `toDecay`, `decayEquiv`; K4, K5 | c3 stated over c5 for the seven only (`Fin 7` slots); now over every finite A, and on the seven it says exactly what the frozen c3 said |
| C6 | 3.1 item 6, 3.2, 3.4 (6), 3.5, 6, 7 item 4 | `clockRate : Event n → ℂ` | f real could not hold GEO line 0.9's f = ±i√(−F) where F < 0; now nothing about its sign, reality or value is imposed |
| C7 | 3.3 (`volumeSq`), 3.4 (13), 5 | `volumeSq`; no measure defined; `place` takes ν | `Real.sqrt` of det h < 0 is 0, so `physVolume` gave measure zero there; now every WWW statement holds for every measure |
| C8 | 0, 3.6, 10 (6) | `approvedLine form Ext extScalar profile density C hC f h hh`; `selectionsOnFile P …` | the frozen line fixed the seven selections (colour's still "to state"); now every Form is an argument and the selections on file are one member |
| C9 | 3.2 row A, 3.5, 6 | | GEO-X-2's wording was quoted as the author's; now HINT, msg_966, in the checker's quotation |
| C10 | 1.2, 1.4, 6 | | LIN-B was inside c2 unlabelled; now labelled DEFINITION, on file |
| C11 | the state line, 8 (with the hash), 10 (2) to (4) pointing to CHECK Section 11 | header | "Frozen" now reads "Frozen after CHECK-FREEZE-GEO-DEFS's C1 to C10" with the corrected file's hash |

## 3. The two failures, as said at their places

1. **The clock slot per event (C3).** A clock rate carried per Form per event cannot represent one event holding wholes whose rates are f and 4f/5 (a whole on a platform and a whole moving at 3C/5, γ = 5/4). The clock belongs to each whole. At 1.1 item 7, at 3.3 (`ClockOnPlatform`), in Section 7 item 5 and in the docstrings of `InternalForm` and `ClockOnPlatform` the text says: "One clock rate per event is general relativity's premise and must never be built into a definition (rule 8)." In Section 7 item 5 it is tied to RC-10: its one metric gives each event one time–time component and every clock there is read off it, the step that merges the frames' values into one.
2. **`PlatformClocks` with a real f (C6, C7).** The real type could not express the file's imaginary value where F < 0, and the volume definition then gave those places measure zero. The check's corrected types are applied: f in ℂ, `volumeSq` exact, no measure defined, `ClockOnPlatform` per whole.

## 4. WWW c1 and c2 over the corrected definitions (text Section 5)

- **c1 (`share_centre_eq_whole_centre`) states with no mismatch left** (K6): for every Geometry, history, finite family of shares and measure ν, with ONE-SUPPORT on `G.density`, `G.place ν (zs k none f) = G.place ν (z none f)` for every c_k > 0. The frozen D1 (the outside datum `dens`) is closed by C4.
- **c2 (`overlap_factorizes`) states with one exact mismatch left** (K7, K8): with the wholes' own `G.profile eA`, `G.profile eB` in L²(ν), the overlap is (∫ conj(ψ_A)ψ_B dν)·∫⟨u_A, u_B⟩ dμ_a for every space whose values are an inner-product space over the profiles' scalars (`hV`), and at each space's own scalars on every space (K8). **The one remaining mismatch, kept open as the check leaves it:** `hV` holds for a real profile on every space (K12) and for a complex profile on K_S (K13); a complex profile on the six real V_a puts ψ(x)u(y) in V_a ⊗ ℂ. Whether the profile is real or complex is the overlap's data (gww a3), left open as `extScalar`, not a definition.
- The WWW copy compiles unchanged inside the file (SAME).

## 5. What I added beyond the check's Lean (each named; none changes a definition's content)

1. Namespace `FreezeGeoDefs` (was `CheckFreezeGeoDefs`), a new header, and the freeze's docstrings restored (the seven Forms, the constructors, `Place`, `Event`, the Geometry structure fields), with the clock removed and, at each corrected definition, what was narrower and why it no longer is.
2. `WhereWhenWhat.toDecay` and `WhereWhenWhat.decayEquiv`: the data in both directions, `Decay.Granularity W ≃ {g : GranularityOver W Space Reading // g.admitted = fun _ r => r.Admitted}` through any bijection `e`. With the check's `decay_complete_iff` this is "shown equivalent to the current seven-slot one" at the level of the data as well as of the predicate.
3. The freeze's check 6 kept (`Option A` is `Decay.Block`, by `rfl`), with the new signature of `approvedLine`.
4. In K6 the hypothesis name `hMass` is `hTotal` (the word list); the verbatim WWW copy keeps its own name.
5. Wording only: SEL-01's candidate 7 is written "linear in u̇" with SEL-01's words "a doubled first-order wave" in quotation marks (`check_numbers.py` read "first-order" as an approximation; candidate 7's Lagrangian (γ/2)ε(u, u̇) − (b/2)|u′|² is linear in u̇, so the meaning is the same); the Lagrangian is written ℒ, not L, in the Lean docstrings (`check_L.py`); `scalar7`'s docstring corrected to "ℂ on K_S, ℝ on the six others".
6. More `#print axioms` lines (15 declarations).

## 6. Task L10 for the Lean writer (ROOT-L, `CollapseFromObservation`): the exact change

Not made by me: it is a change in a root.

1. **Add** the file `LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\DecayOver.lean` with exactly the text below. It is `fix_freeze_geo_defs\DecayOver_L10.lean` without its two closing `#print axioms` lines; that file compiles with `lake -d LEAN\patterns env lean` (exit 0; `decay_complete_iff` and `decayEquiv` rest on `propext`, `Classical.choice`, `Quot.sound` only).
2. **Add** `import CollapseFromObservation.DecayOver` to `CollapseFromObservation.lean` if that file lists the library's modules.
3. **Keep unchanged**, as instances: `Decay.Granularity`, `Decay.Complete`, `Decay.Turns`, `Domain.DSpace` on `Fin 7`, and the `Fin 7` theorems (`electric_owner`, `joint_residue_free`, the witnesses), SPECIFIC by the number test as already listed. No order of the `Fin 7` slots is chosen: `DomainReadings` orders them electric, colour, flavour, spin, inertia, gravitational coupling, charge coupling, and `Space` orders electric, spin, colour, flavour, inertia, gravity, receiver (only slot 0 agrees); the bijection `e` stays an argument.
4. **After it lands** (a later freeze edit, not now): `FreezeGeoDefs.WhereWhenWhat.GranularityOver`, `DSpaceOver`, `TurnsOver`, `ofDecay`, `decay_complete_iff`, `toDecay`, `decayEquiv` can be replaced by the root's names, and `Whole g test z` defined as `Decay.CompleteOver g test z`.
5. When c2 or c5 is typed in a root: the `RCLike` instance structure fields need `set_option synthInstance.checkSynthOrder false in` at their instance registration, as in `FreezeGeoDefs.lean`.

```lean
import CollapseFromObservation.Decay

/-!
# Granularity's data over any set of attributes

FIX-FREEZE-GEO-DEFS, task L10 (CHECK-FREEZE-GEO-DEFS, correction C5). `Decay.Granularity` fixes
seven return slots (`localReturn : State W → Fin 7 → ℂ`, with `DSpace` on `Fin 7`) and readings
over the seven-constructor `ParticlePatterns.Space`, so `Decay.Complete` states only for A2's
seven attributes. `GranularityOver W A Rd` indexes the returns, the readings and their admission
by the attributes `A` themselves; `CompleteOver` is `Complete` over it. `Decay.Granularity` is
its instance through any bijection `Space ≃ Fin 7` (`ofDecay`; no order of the slots is chosen:
`DomainReadings` and `Space` order them differently), `Decay.Complete` is `CompleteOver` there
(`decay_complete_iff`, both directions), and the data correspond both ways (`decayEquiv`).
`Decay.Granularity` and its `Fin 7` theorems stay, as instances.
-/

namespace CollapseFromObservation.Decay

open Ownership (History)
open ParticlePatterns (Space Reading)

variable {I F : Type} {W : I → Type}

/-- Granularity's data over any set of attributes `A` with reading types `Rd`. -/
structure GranularityOver (W : I → Type) (A : Type) (Rd : A → Type) where
  values : (i : I) → Set (W i)
  unitSize : I → ℝ
  positive : ∀ i, 0 < unitSize i
  cycles : (i : I) → W i → Set ℝ
  readings : State W → (a : A) → List (Rd a)
  admitted : (a : A) → Rd a → Prop
  localReturn : State W → A → ℂ
  jointReturn : State W → ℂ

/-- D-SPACE over any set of attributes: each space's own complete wave returns in step. -/
def DSpaceOver {A : Type} (u : A → ℂ) : Prop := ∀ a, u a = 1

/-- The turn test over any set of attributes. -/
def TurnsOver {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (x : State W) : Prop :=
  match test with
  | .perSpace => DSpaceOver (g.localReturn x)
  | .joint => CollapseFromObservation.Domain.DJoint (g.jointReturn x)

/-- `Complete` over any set of attributes. -/
def CompleteOver {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (z : History W F) : Prop :=
  ∀ f, (∀ i, z i f ∈ g.values i ∧
      ∀ J ∈ g.cycles i (z i f), CollapseFromObservation.WholeTurn (g.unitSize i) J) ∧
    (∀ a, ∀ r ∈ g.readings (slice z f) a, g.admitted a r) ∧ TurnsOver g test (slice z f)

/-- `Granularity` as a member of the general data, through any bijection of the seven
constructors with the seven return slots. -/
def ofDecay (g : Granularity W) (e : Space ≃ Fin 7) : GranularityOver W Space Reading where
  values := g.values
  unitSize := g.unitSize
  positive := g.positive
  cycles := g.cycles
  readings := g.readings
  admitted _ r := r.Admitted
  localReturn x s := g.localReturn x (e s)
  jointReturn := g.jointReturn

/-- `Complete` is `CompleteOver` at `ofDecay`, both directions. -/
theorem decay_complete_iff (g : Granularity W) (e : Space ≃ Fin 7) (test : DomainTest)
    (z : History W F) : Complete g test z ↔ CompleteOver (ofDecay g e) test z := by
  have hT : ∀ x, Turns g test x ↔ TurnsOver (ofDecay g e) test x := by
    intro x
    cases test with
    | perSpace =>
      show (∀ i : Fin 7, g.localReturn x i = 1) ↔ ∀ s : Space, g.localReturn x (e s) = 1
      exact ⟨fun h s => h (e s), fun h i => by simpa using h (e.symm i)⟩
    | joint => exact Iff.rfl
  exact forall_congr' fun f => and_congr Iff.rfl (and_congr Iff.rfl (hT _))

/-- The seven-slot data from the general data at A = `Space` and `Reading`, through the same
bijection. -/
def toDecay (g : GranularityOver W Space Reading) (e : Space ≃ Fin 7) : Granularity W where
  values := g.values
  unitSize := g.unitSize
  positive := g.positive
  cycles := g.cycles
  readings := g.readings
  localReturn x i := g.localReturn x (e.symm i)
  jointReturn := g.jointReturn

/-- Through any bijection `e`, `Granularity` is exactly the general data at A = `Space` whose
admission is `Reading`'s own. -/
def decayEquiv (e : Space ≃ Fin 7) :
    Granularity W ≃ {g : GranularityOver W Space Reading // g.admitted = fun _ r => r.Admitted} where
  toFun g := ⟨ofDecay g e, rfl⟩
  invFun g := toDecay g.1 e
  left_inv g := by
    cases g
    simp [ofDecay, toDecay]
  right_inv g := by
    obtain ⟨⟨v, u, p, c, r, a, l, j⟩, h⟩ := g
    cases h
    simp [ofDecay, toDecay]

end CollapseFromObservation.Decay
```

Gate for L10: G1 the claim is C5 (c3 over any finite set of attributes); G2 nothing in the library gives it (the check's search); G3 general in I, W, F and A, the seven and `Fin 7` only in the instance maps; G6 not weaker (`decay_complete_iff` and `decayEquiv` both directions); G8 no proof added to the minimum set (an instance check and an equivalence of data).

## 7. Rules 8 and 9

- **Rule 9.** No result is weakened. Every correction widens a class, adds a slot or makes a definition exact; `PlatformClocks` is replaced by the same statement per whole; `physVolume` is removed and every statement that used it now holds for every measure. The WWW c2 mismatch is left open as the overlap's data (gww a3), and is not written as a failure of the theorem. The one wording change for a tool ("first-order" to "linear in u̇", SEL-01's words kept in quotation marks) keeps the meaning exactly.
- **Rule 8.** Two premises of general relativity that the frozen types carried in are now named at their places and in Section 7 (items 4 and 5), each IMPORT on the comparison side, with the burden on the premise: a real clock rate for every observer on a platform (so none where F < 0), and one clock rate per event. No observation that decides either is named on file.

## 8. Premise table and law list of this fix

| Premise | Label |
|---|---|
| ACTION (S = ∫dτ_a ℒ, ℒ a slot); LIN-B; QUAD as `Geometry.Quadratic` | as the check labels them: UNTRACED; DEFINITION; UNTRACED |
| The scalars ℝ on six spaces, ℂ on K_S | the approved dimension table (msg_1070), instance data |
| The external block, its profile and density | slots, NOT FIXED; `place` a DEFINITION |
| f/γ (used only to show C3); GEO line 0.9 (used only to show C6) | DERIVED on file, review pending; the object file's one-body listed case |

**Law list:** none taken as a premise; no new law. **Unreviewed laws and imports the result rests on:** the variation of an action as physics (IMPORT, unchanged, only through each space's stated energy); the comparison-side premises of general relativity in Section 7 (IMPORT, comparison side; no definition rests on them).

## 9. Checks run (`GR-Dec 3\project\tools\`, 01:37 PST, on the final files)

- `check_words.py`: the text, 3 in our own sentences, each "rule 8" (the name of a working rule, as other documents report it), and 4 Lean names (`Family.count`, the root's); the Lean, 3 "rule 7"/"rule 8" and `y.count` twice (the root's `Family.count`, check K5). The text as first frozen had 0; the 3 new ones are the sentence the brief asks for at its place.
- `check_numbers.py`: the text APPROX 0, CHOICE 19, VALUE 20, each read (labels, terms on file, general relativity's premises named on the comparison side, the allowed n = 3, the on-file writings of m and k); the Lean statements APPROX 0, CHOICE 0, VALUE 0.
- `check_L.py`: REGION 0; FORMULA 26 in the text and 7 in the Lean (L², L_Q, L_F, ROOT-L); OTHER 0.

## 10. Open, and for the controller

1. C9's second quoted sentence ("the math is much easier to do it this way.") is applied as the check gives it; msg_966 is not in `GR-Dec 3\chris_words`, so I did not re-read it. The first sentence ("…it's possible that each attribute does not have it's own internal space, but we made this assumption") is corroborated on file (`docs\quark-attributes\SPEC.md` line 9, "the author, 1 December 2026").
2. The SPEC cards still carry the narrower choices (real V, the clock slot, the quadratic form, seven slots): the alignment pass, with the old and new words in CHECK-FREEZE-GEO-DEFS Section 11, For the controller 2. I edited no card.
3. Task L10 (Section 6) is the Lean writer's.
4. a2 (DERIVE-FORM) shows the seven members of 𝔔; Codex may type c3 `modal_energy_sum` on 𝔔.
5. For the author: none.
