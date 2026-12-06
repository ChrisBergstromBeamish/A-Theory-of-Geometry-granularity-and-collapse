# CHECK-C3-8F · The independent check of (8f), of the scope of the rule-8 sentence on GR3, and of C3-X (f)'s added bound, in DERIVE-ENERGY-C3

**State (Sunday 6 December 2026, 01:29 to 01:44 PST, by `date`).** DONE. GR_PROMPT.md read. Model opus, effort xhigh. I did not write the derivation or the fix. Method: template T1 of `specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (via T2 of `specs\THEORY_STEP_BRIEFS.md`, line 59). Read: `docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md` (as fixed, 392 lines), `reviews\FIX-DERIVE-ENERGY-C3_HANDBACK.md`, `reviews\FIX-DERIVE-ENERGY-C3_work\fix_c3_checks.py`, the earlier check's `CheckEnergyC3.lean`, and the derivation's scratch Lean (step 8, `both_sides_class`). Changed: nothing but this report and my own scripts.

- **My scripts:** `docs\attr-amount-of-energy\reviews\check_c3_8f_scripts\check_c3_8f.py`, with its output `check_c3_8f_output.txt`. K1 to K6, ALL CHECKS PASS. They use exact sympy algebra, with the gradient taken by sympy in three components rather than by the fixer's chain rule. The random sweeps use mpmath at 80 digits. I used the fixer's script only to compare.
- **My Lean:** `LEAN\patterns_codex2\check_c3_8f\CheckC38f.lean`, with a copy and `compile.log` beside the scripts. It was run with `lake -d LEAN\patterns env lean`: exit 0, 15 statements, no `sorry`. Every one uses only `propext`, `Classical.choice` and `Quot.sound`. There was no `lake build`, and I wrote nothing in any root.

## 0. Verdicts

| # | Statement | Verdict |
|---|---|---|
| 1a | The identity (8f): (kᵢ − dkᵢ(X)(X))² − C²‖dkᵢ‖² − 1 = δᵢ(1 − q)[2 + δᵢ(1 − q − q² − q³)] at every X below C | **AGREE.** It is exact (K1a, K1b), and proved in Lean in the general case (`identity_8f`). The derivative it uses is shown to be kᵢ's own (`kx_hasFDerivAt`). |
| 1b | (8f)'s consequence as step 8 prints it: with −1 ≤ δᵢ ≤ 1, every store of the class that is off the centre's clock breaks its own invariant at every nonzero velocity | **AGREE AFTER CORRECTION.** In the clock form it is true (`c3x_g`), and the range widens to −2 ≤ δᵢ ≤ 1, which is exact (`c3x_g_sharp`, `bound_needed`). In the store form Hᵢ² − C²‖Pᵢ‖² = eᵢ², it needs eᵢ ≠ 0 (`store_8f`). A store of zero energy keeps its invariant on every clock (`zero_store_keeps`, K4). |
| 1c | The same claim as the brief and five places of the text word it: "every store of C3-X off the centre's clock breaks its own invariant", with no bound on δᵢ | **DOES NOT AGREE as worded.** C3-X's frozen "In" puts no bound on δ. For every δᵢ > 1 and every δᵢ < −2, a store off the centre's clock keeps its own invariant at exactly one nonzero speed (`bound_needed`). Exact witnesses: δᵢ = 250/119 at ‖X‖ = 3C/5, and δᵢ = −2197/451 at ‖X‖ = 12C/13 (K3). The true form is in correction C8F-1. |
| 2 | "GR3 can fail store by store only where a store's own invariant breaks" holds with every entry positive, or with every negative entry on the centre's clock, and is false in (7c) | **AGREE AFTER CORRECTION.** The (7c) counterexample is right (K6a, `edge_7c`), and the fixer's scope is a true sufficient condition. "Only when" is not exact, and one sentence beside it is false as a universal. The exact scope is `invariant_signed_dichotomy`: the invariants decide unless a positive entry and a negative entry both ride off the centre's clock (section 2). Stores of zero energy have to be excluded as well. |
| 3 | C3-X (f) needs −1 ≤ δᵢ "so the clock runs forward" | **AGREE.** A lower bound is needed: without one, (f) is false (`f_needs_lower_bound`: δᵢ = −5). The bound −1 ≤ δᵢ is enough (`c3x_f`). The exact bound is −2 ≤ δᵢ (`c3x_f_sharp`), offered as a strengthening. The real edge is not the forward clock but \|kᵢ\| < q. |

## 1. The premises, audited before recomputing

The additions rest on these premises. All of them are named in the derivation's table, and nothing comes in silently.
- **The clock class kᵢ = q(1 + δᵢ(1 − q)).** A DEFINITION (step 8).
- **q.** FOLLOWS (SR-L8).
- **A store read alone, Hᵢ = eᵢ(kᵢ − dkᵢ(V)(V)) and Pᵢ = −eᵢdkᵢ(V).** This is the Legendre pair of the store's own term of the action. It rests on γ-STORE (UNTRACED) and VAR (IMPORT), as the INV-STORE row says.
- **SA-5 for each store.** INV-STORE, a HYPOTHESIS that carries A3-M for each store (UNTRACED).
- **SA-5 for the whole.** H-SA5, on A3-M (UNTRACED).
- **(7c) "at every velocity".** CARRIED (HYPOTHESIS).

No use of A3.1 to A3.4 enters (8f): it is mathematics about one clock function. Nothing carries one number for the amount of energy across observers, nothing uses a divergence, and no place is singled out. Every statement holds at every velocity below C, in every real inner-product space and for every C > 0, with no approximation. GR3 is used only as the comparison side.

None of the Lean statements below assumes any physics. Read as physics, they carry the labels above. The added parts of the text contain no quotation of the author.

## 2. What I recomputed, and how

**(8f) itself.**
- In K1a I took k(X) in three components, let sympy take its gradient, and eliminated x₃² through ‖X‖² = C²(1 − q²). The result is 1 + δ[2(1 − q) + δ(1 − 2q + q⁴)], which is δ(1 − q)[2 + δ(1 − q − q² − q³)] + 1, identically in every direction.
- K1b compares 75 exact points: five directions, C ∈ {1, 7/3, 299792458} and five values of δ.
- In Lean, `identity_8f` uses the operator norm of dkᵢ ∈ F*, with ‖⟪X, ·⟫‖ = ‖X‖.

**The bracket.** The bracket B = 2 + δp(q) is affine in δ, and it is positive at both ends of [−2, 1] for 0 < q < 1:
- B(δ = 1) = (1 − q)(q² + 2q + 3) > 0;
- B(δ = −2) = 2q(1 + q + q²) > 0.

So B > 0 on all of [−2, 1] (`bracket_pos`). The Lean proof uses 3B = (δ + 2)(p + 2) + 2(1 − δ)(1 − p).

The range is exact. p falls strictly from 1 to −2 on (0, 1), so B = 0 at q* = p⁻¹(−2/δ), and q* lies in (0, 1) exactly when δ > 1 or δ < −2. At that one speed the store keeps its invariant, although it is off the centre's clock because kᵢ − q = qδᵢ(1 − q) ≠ 0. `bound_needed` proves this for every such δ, in every space with a unit vector and for every C, by the intermediate value theorem. K3 gives four exact witnesses, each inside a C3-X family with two positive entries.

**The sign.** With −2 ≤ δᵢ ≤ 1, a faster store (δᵢ > 0) reads more than 1 and a slower store reads less (`c3x_g_sign`). In the store form, read more or less than eᵢ², for eᵢ ≠ 0.

**The bound in (f).**
- For every c, (k − ⟪c, X⟫)² − C²‖c‖² < 1 whenever \|k\| < q (`abs_slow_store_off_invariant`). The proof: \|k − t\| < q + sn, and (q + sn)² − C²s² − 1 = −(n/C − qsC)² (K5a).
- The supremum over c is k²/q² (K5b). So the invariant can be met for some c exactly when \|k\| ≥ q.
- On C3-X, \|1 + δ(1 − q)\| < 1 for −2 ≤ δ < 0 and 0 < q < 1 (K5d). So (f) holds there (`c3x_f_sharp`).
- For δ < −2, \|k\| ≥ q at every speed with q ≤ 1 − 2/\|δ\|. A witness: δ = −5, ‖X‖ = 4C/5, k = −3/5, q = 3/5 and c = (4/(3C))·X/‖X‖ give exactly 1 (`f_needs_lower_bound`, K5c). δ = −5 is in C3-X: e = (1, 5), δ = (−5, 1).

**The rule-8 sentence.** `invariant_signed_dichotomy` takes entries of any sign, with every entry of nonzero energy on a forward clock that keeps its own invariant at V, and the value half Σᵢ eᵢkᵢ(V) = (Σᵢ eᵢ)q(V). Then:
- **either** every entry of nonzero energy rides the centre's clock at V, its derivative included;
- **or** a positive entry and a negative entry both run off it, each faster than the centre's clock.

The proof: each invariant puts kᵢ ≥ q, and Σᵢ eᵢ(kᵢ − q) = 0 then leaves the off-clock entries either empty or of both signs.

Consequences:
- The fixer's two cases are the instances in which the second branch is empty: every entry positive is (6d), and every negative entry on the clock is (7b).
- Two more cases are instances too: every entry negative, and every positive entry on the centre's clock.
- The second branch is reached with SA-5's full pair at every velocity, as (7c) shows (K6a, `edge_7c`).
- K6b tests 300 random N-clock families that keep every invariant, 245 of them with mixed signs: no one-signed whole meets the value half off the clock.

**A remark, beyond the brief.** Take SA-5's full pair at V, every invariant kept, and exactly one positive entry and one negative entry off the centre's clock. Then the two are of equal size.

The proof, in words: on a forward clock that keeps the invariant, kᵢ = ⟪cᵢ, V⟫ + √(1 + C²‖cᵢ‖²). Along any line through the centre's c, φ(s) = k(c_q + sw) − q is strictly convex, with φ(0) = 0. The derivative half forces w_b = r·w_p with r = e_p/\|e_b\|, and the value half forces rφ(1) = φ(r), which holds only for r = 1. K6c checks this on 300 members, numerically. There is no Lean for this remark. So the equal size in (7c) is forced, not chosen.

Wherever a store's invariant holds, the store's own momentum decides. By `invariant_one_side`, kᵢ = q exactly when Pᵢ = γeᵢV/C² (K6d). In every case, with eᵢ ≠ 0, the store's own pair decides: dkᵢ(V) = −Pᵢ/eᵢ and kᵢ(V) = (Hᵢ − Pᵢ(V))/eᵢ.

## 3. My Lean statement of (8f)

File: `CheckC38f.lean`. Here `cq C X = √(1 − ‖X‖²/C²)`, `dcq C X = −(1/(C² cq C X)) • innerSL ℝ X`, `kx C δ X = cq C X * (1 + δ * (1 − cq C X))` and `dkx C δ X = (1 + δ − 2 * δ * cq C X) • dcq C X`.

```lean
theorem kx_hasFDerivAt {C : ℝ} (hC : 0 < C) (δ : ℝ) {X : F} (hX : ‖X‖ < C) :
    HasFDerivAt (kx C δ) (dkx C δ X) X

theorem identity_8f {C : ℝ} (hC : 0 < C) (δ : ℝ) {X : F} (hX : ‖X‖ < C) :
    (kx C δ X - dkx C δ X X) ^ 2 - C ^ 2 * ‖dkx C δ X‖ ^ 2 - 1 =
      δ * (1 - cq C X) * (2 + δ * (1 - cq C X - cq C X ^ 2 - cq C X ^ 3))

theorem c3x_g_sharp {C : ℝ} (hC : 0 < C) {δ : ℝ} (h1 : -2 ≤ δ) (h2 : δ ≤ 1) (hδ : δ ≠ 0)
    {X : F} (hX : ‖X‖ < C) (hX0 : X ≠ 0) :
    (kx C δ X - dkx C δ X X) ^ 2 - C ^ 2 * ‖dkx C δ X‖ ^ 2 ≠ 1

-- C3-X (g) as offered for the freeze, with "the derivative of kᵢ" made part of the statement
theorem c3x_g {ι : Type*} (δ : ι → ℝ) {C : ℝ} (hC : 0 < C) :
    ∀ i, -1 ≤ δ i → δ i ≤ 1 → δ i ≠ 0 → ∀ X : F, ‖X‖ < C → X ≠ 0 →
      HasFDerivAt (kx C (δ i)) (dkx C (δ i) X) X ∧
      (kx C (δ i) X - dkx C (δ i) X X) ^ 2 - C ^ 2 * ‖dkx C (δ i) X‖ ^ 2 ≠ 1

theorem store_8f {C : ℝ} (hC : 0 < C) {δ e : ℝ} (he : e ≠ 0) (h1 : -2 ≤ δ) (h2 : δ ≤ 1)
    (hδ : δ ≠ 0) {X : F} (hX : ‖X‖ < C) (hX0 : X ≠ 0) :
    (e * (kx C δ X - dkx C δ X X)) ^ 2 - C ^ 2 * ‖(-e) • dkx C δ X‖ ^ 2 ≠ e ^ 2

theorem bound_needed {C : ℝ} (hC : 0 < C) {δ : ℝ} (hδ : 1 < δ ∨ δ < -2) {u : F} (hu : ‖u‖ = 1) :
    ∃ X : F, ‖X‖ < C ∧ X ≠ 0 ∧ kx C δ X ≠ cq C X ∧
      (kx C δ X - dkx C δ X X) ^ 2 - C ^ 2 * ‖dkx C δ X‖ ^ 2 = 1
```

These are also proved:
- `c3x_g_sign`;
- `bracket_pos`;
- `zero_store_keeps`;
- `abs_slow_store_off_invariant` (\|k\| < q ⟹ < 1 for every c);
- `c3x_f_sharp` (−2 ≤ δ < 0);
- `c3x_f` (−1 ≤ δ < 0: the fix's (f));
- `f_needs_lower_bound`;
- `invariant_signed_dichotomy`;
- `edge_7c`.

Each statement is general:
- **Velocities:** every real inner-product space F.
- **Speeds:** every C > 0 and every velocity below C.
- **Index:** every δ in the named range.
- **Entries:** every finite family, of any sign.

Each witness lives in every F with a unit vector and for every C. These are scratch statements, not the Lean writer's file: the names, the module and the proofs are the writer's (T4).

## 4. Corrections (id, place, old words, new words, why)

Every old text below is quoted from `DERIVE-ENERGY-C3.md` as fixed.

**C8F-1 · (8f), the bold heading (step 8).**
- Old: "**With −1 ≤ δᵢ ≤ 1 (as in (8c)), every store of the class off the centre's clock breaks its own invariant, at every nonzero velocity.**"
- New: "**With −1 ≤ δᵢ ≤ 1 (as in (8c)), every store of the class with nonzero energy that is off the centre's clock breaks its own invariant, at every nonzero velocity; the identity gives the same for −2 ≤ δᵢ ≤ 1, and that range is exact.**"
- Why: a store with eᵢ = 0 reads Hᵢ = Pᵢ = 0 and keeps 0 = 0 on every clock (K4, `zero_store_keeps`). The range widens to the exact one (`c3x_g_sharp`, `bound_needed`).

**C8F-2 · (8f), the paragraph after the identity.**
- Old: "So at every X ≠ 0 below C (0 < q < 1) the left side is zero exactly when δᵢ = 0: a store of the class keeps its own invariant exactly when it rides the centre's clock (8d); a faster store (δᵢ > 0) reads Hᵢ² − C²‖Pᵢ‖² > eᵢ², a slower one (δᵢ < 0) reads less; at rest (q = 1) every store keeps it."
- New: "So at every X ≠ 0 below C (0 < q < 1) the left side is zero exactly when δᵢ = 0: a store of the class with eᵢ ≠ 0 keeps its own invariant exactly when it rides the centre's clock (8d); a faster store (δᵢ > 0) reads Hᵢ² − C²‖Pᵢ‖² > eᵢ², a slower one (δᵢ < 0) reads less; at rest (q = 1) every store keeps it. A store with eᵢ = 0 reads Hᵢ = Pᵢ = 0 and keeps it on every clock. The bracket is affine in δᵢ and positive at δᵢ = 1 ((1 − q)(q² + 2q + 3)) and at δᵢ = −2 (2q(1 + q + q²)), so the statement holds for −2 ≤ δᵢ ≤ 1; for δᵢ > 1 or δᵢ < −2 the bracket vanishes at exactly one speed (p falls strictly from 1 to −2), where the store keeps its own invariant while off the centre's clock (δᵢ = 250/119 at ‖X‖ = 3C/5; δᵢ = −2197/451 at ‖X‖ = 12C/13). Lean: CHECK-C3-8F, `identity_8f`, `c3x_g_sharp`, `c3x_g_sign`, `store_8f`, `bound_needed`."
- Why: the eᵢ ≠ 0 condition and the exact range, as in C8F-1. The Lean now exists, in the check's scratch.

**C8F-3 · Section 0 item 6, and the state line.**
- Old: "every store of the class that is off the centre's clock breaks its own invariant Hᵢ² − C²‖Pᵢ‖² = eᵢ² at every nonzero velocity (step 8 (8f)), so the stores' own readings decide."
- New: "every store of the class with nonzero energy that is off the centre's clock breaks its own invariant Hᵢ² − C²‖Pᵢ‖² = eᵢ² at every nonzero velocity (step 8 (8f)), so the stores' own readings decide (a store of zero energy reads Hᵢ = Pᵢ = 0 on every clock; only its laboratory phase rate reads its clock)."
- In the state line:
  - Old: "(every store of C3-X off the centre's clock breaks its own invariant; the check's n9)"
  - New: "(every store of C3-X with nonzero energy and −2 ≤ δᵢ ≤ 1 that is off the centre's clock breaks its own invariant; the check's n9)".
- Why: as in C8F-1. Item 6's class (each rate a moving clock's) is exactly −1 ≤ δᵢ ≤ 1, so only eᵢ ≠ 0 is missing there.

**C8F-4 · Section 0 item 8.**
- First change:
  - Old: "With every entry positive, or with every negative entry on the centre's clock, GR3 can fail store by store only where a store's own invariant breaks ((6d), (7b)); on C3-X every store off the centre's clock breaks it (8f)."
  - New: "With each store of nonzero energy keeping its own invariant on a forward clock and SA-5's value half for the whole, either every store of nonzero energy rides the centre's clock at V, its derivative included, or a positive entry and a negative entry both run off it, each faster (CHECK-C3-8F, `invariant_signed_dichotomy`). So GR3 can fail store by store only where a store's own invariant breaks, unless a positive entry and a negative entry both ride off the centre's clock: never for a whole whose nonzero entries all have one sign, nor where every entry of one sign rides the centre's clock (every entry positive: (6d); every negative entry on it: (7b)). On C3-X with −2 ≤ δᵢ ≤ 1 every store of nonzero energy off the centre's clock breaks it (8f)."
- Second change:
  - Old: "Where a negative entry rides off the centre's clock, the invariants can all hold while GR3 fails (7c)"
  - New: "Where a positive entry and a negative entry both ride off the centre's clock, the invariants can all hold while GR3 fails (7c)".
- Why:
  - "On C3-X" without a bound is false (`bound_needed`).
  - The old scope is sufficient, not exact.
  - The old last sentence is false as a universal: a negative entry off the clock, with every positive entry on it, breaks its own invariant (`invariant_signed_dichotomy`, second branch empty).

**C8F-5 · Section 6, the bullet "Exactly where GR3 can fail store by store".**
- First change:
  - Old: "With every entry positive, or with every negative entry on the centre's clock, and every clock running forward, **GR3 can fail store by store, while the whole obeys SA-5, only where a store's own invariant Hᵢ² − C²‖Pᵢ‖² = eᵢ² breaks**: if every store keeps it, every store rides the centre's clock at V, its derivative included, on N clocks, pointwise ((6d), `invariant_store_C3`; with a negative entry on the clock, (7b), `invariant_one_side` with `signed_one_sided`)."
  - New: "With every clock running forward, **GR3 can fail for a store of nonzero energy, while the whole obeys SA-5, only where a store's own invariant Hᵢ² − C²‖Pᵢ‖² = eᵢ² breaks, or where a positive entry and a negative entry both ride off the centre's clock**: if every store of nonzero energy keeps it, either every one rides the centre's clock at V, its derivative included, or a positive and a negative entry both run off it, each faster, on N clocks, pointwise (CHECK-C3-8F, `invariant_signed_dichotomy`). The second branch is empty for every whole whose nonzero entries all have one sign ((6d), `invariant_store_C3`, every entry positive) and wherever every entry of one sign rides the centre's clock ((7b), `invariant_one_side` with `signed_one_sided`, every negative entry on it)."
- Second change:
  - Old: "every store off the centre's clock breaks it at every nonzero velocity ((8f); the slower half also `slow_store_off_invariant`)"
  - New: "with −2 ≤ δᵢ ≤ 1, every store of nonzero energy off the centre's clock breaks it at every nonzero velocity ((8f), `c3x_g_sharp`, `store_8f`; the slower half also `slow_store_off_invariant`)".
- Third change:
  - Old: "Where a negative entry rides off the centre's clock the invariants do not decide:"
  - New: "Where a positive entry and a negative entry both ride off the centre's clock the invariants do not decide (with SA-5's full pair at V and exactly these two off, they are of equal size: CHECK-C3-8F, K6c):".
- Why: as in C8F-4.

**C8F-6 · Section 6, "What could decide".**
- Old: "With every entry positive, or every negative entry on the centre's clock: if each store of a moving whole, read alone, keeps Hᵢ² − C²‖Pᵢ‖² = eᵢ², every store rides the centre's clock (6d); a store off it breaks its invariant (on C3-X every one does, (8f)), so any reading of one store's energy and momentum decides. With a negative entry off the centre's clock ((7c)): the invariants can all hold, and a single store's own momentum (Pᵢ = 0 on the laboratory's clock against γeᵢV/C² on the centre's) or its laboratory phase rate decides."
- New: "Unless a positive entry and a negative entry both ride off the centre's clock: if each store of nonzero energy of a moving whole, read alone, keeps Hᵢ² − C²‖Pᵢ‖² = eᵢ², every one rides the centre's clock (`invariant_signed_dichotomy`; (6d)); a store off it breaks its invariant (on C3-X with −2 ≤ δᵢ ≤ 1 every one of nonzero energy does, (8f)), so any reading of one store's energy and momentum decides. With a positive entry and a negative entry both off the centre's clock ((7c)): the invariants can all hold, and a single store's own momentum (on N clocks wherever its invariant holds, `invariant_one_side`; in (7c) Pᵢ = 0 on the laboratory's clock against γeᵢV/C² on the centre's) or its laboratory phase rate decides. In every case a store's own pair decides: with eᵢ ≠ 0, dkᵢ(V) = −Pᵢ/eᵢ and kᵢ(V) = (Hᵢ − Pᵢ(V))/eᵢ."
- Why: the exact scope; and the momentum's reach, which is wider than (7c) (rule 9).

**C8F-7 · Section 9, n1.**
- Old: "With every entry positive, or every negative entry on the centre's clock, each store's own invariant decides it (6d), (7b); with a negative entry off the clock it does not ((7c)), and a single store's own momentum or laboratory phase rate does."
- New: "Each store's own invariant decides it for every store of nonzero energy unless a positive entry and a negative entry both ride off the centre's clock (`invariant_signed_dichotomy`; (6d), (7b)); when they do, it does not ((7c)), and a single store's own momentum or laboratory phase rate does. For a store of zero energy only its laboratory phase rate does."
- Why: as in C8F-4.

**C8F-8 · Section 9, n9.**
- Old: "Answered in exact algebra by (8f): every store of C3-X with δᵢ ≠ 0, faster or slower, breaks its own invariant at every nonzero velocity below C. What is not yet written: its Lean form (C3-X (g))."
- New: "Answered by (8f): every store of C3-X with eᵢ ≠ 0 and −2 ≤ δᵢ ≤ 1, δᵢ ≠ 0, faster or slower, breaks its own invariant at every nonzero velocity below C; for δᵢ > 1 or δᵢ < −2 it keeps it at exactly one speed. Proved in the check's scratch Lean (CHECK-C3-8F: `identity_8f`, `c3x_g_sharp`, `store_8f`, `bound_needed`); the Lean writer's C3-X (g) is still to write."
- Why: n9 as printed has no bound and no eᵢ ≠ 0 (`bound_needed`; K4).

**C8F-9 · Section 10 item 6.**
- First change:
  - Old: "its stores off the centre's clock break that invariant one by one ((8f), every one, at every nonzero velocity)"
  - New: "its stores of nonzero energy off the centre's clock break that invariant one by one ((8f), every one with −2 ≤ δᵢ ≤ 1, at every nonzero velocity)".
- Second change:
  - Old: "Where a negative entry rides off the centre's clock the invariants can all hold while GR3 fails ((7c))"
  - New: "Where a positive entry and a negative entry both ride off the centre's clock the invariants can all hold while GR3 fails ((7c))".
- Optionally, widen the item's first sentence from "with every entry positive (or every negative entry on the centre's clock)" to "unless a positive entry and a negative entry both ride off the centre's clock".
- Why: as in C8F-3 and C8F-4.

**C8F-10 · Section 7, C3-X "Out", (g).**
- Old: "(g) (in no scratch) ∀ i, −1 ≤ δᵢ ≤ 1 → δᵢ ≠ 0 → ∀ X, ‖X‖ < C → X ≠ 0 → (kᵢ X − dkᵢ X X)² − C²‖dkᵢ X‖² ≠ 1, with dkᵢ X = (1 + δᵢ − 2δᵢ q X) • dq X, the derivative of kᵢ"
- New: "(g) ∀ i, −2 ≤ δᵢ → δᵢ ≤ 1 → δᵢ ≠ 0 → ∀ X, ‖X‖ < C → X ≠ 0 → HasFDerivAt kᵢ (dkᵢ X) X ∧ (kᵢ X − dkᵢ X X)² − C²‖dkᵢ X‖² ≠ 1, with dkᵢ X = (1 + δᵢ − 2δᵢ q X) • dq X (CHECK-C3-8F scratch: `kx_hasFDerivAt`, `c3x_g_sharp`; the printed −1 ≤ δᵢ is `c3x_g`); (g′) ∀ i, (1 < δᵢ ∨ δᵢ < −2) → (∃ u, ‖u‖ = 1) → ∃ X, ‖X‖ < C ∧ X ≠ 0 ∧ kᵢ X ≠ q X ∧ (kᵢ X − dkᵢ X X)² − C²‖dkᵢ X‖² = 1 (`bound_needed`)"
- Also in its pseudo code:
  - Old: "then the sign of the bracket by `nlinarith` on 0 < q < 1, |δᵢ| ≤ 1"
  - New: "then the sign of the bracket from 3B = (δ + 2)(p + 2) + 2(1 − δ)(1 − p) on 0 < q < 1, −2 ≤ δᵢ ≤ 1".
- In "Scratch":
  - Old: "(g): the fixer's F1 to F3 (sympy, mpmath), no Lean"
  - New: "(g), (g′): CHECK-C3-8F's `CheckC38f.lean`".
- Why: the derivative is made part of the statement rather than a comment (the gate on emptiness). The range is exact (rule 9; G6). (g′) states where the range stops.

**C8F-11 · Section 7, C3-X (f) (offered, not required).** Keep the fix's (f) as printed: it is proved as `c3x_f`. Add:

"(f′) ∀ i, −2 ≤ δᵢ → δᵢ < 0 → ∀ X, ‖X‖ < C → X ≠ 0 → ∀ c, (kᵢ X − ⟪c, X⟫)² − C²‖c‖² ≠ 1 (`c3x_f_sharp`, through `abs_slow_store_off_invariant`: |k| < q gives < 1 for every c); for δᵢ < −2 it fails (`f_needs_lower_bound`, δᵢ = −5)."

In the Fix note of (f), replace "because `slow_store_off_invariant` needs the clock forward (k > 0), which (c) gives only for δᵢ ≥ −1" with "because without a lower bound (f) is false (δᵢ = −5, ‖X‖ = 4C/5: k = −3/5, and c = (4/(3C))X/‖X‖ keeps the invariant); −1 ≤ δᵢ is enough, through `slow_store_off_invariant`; the exact bound is −2 ≤ δᵢ, where |kᵢ| < q".

Why: the fixer's reason is a proof route, not the edge. The edge is \|kᵢ\| < q, not kᵢ > 0.

**C8F-12 · (8c) (the checker's words from CC-6, which carry the same omission).**
- Old: "a store whose clock runs slower than the centre's never keeps its own invariant Hᵢ² − C²‖Pᵢ‖² = eᵢ²"
- New: "a store of nonzero energy whose clock runs slower than the centre's (and runs forward) never keeps its own invariant Hᵢ² − C²‖Pᵢ‖² = eᵢ²".
- In the same sentence:
  - Old: "the faster stores of the class broke it at every member checked (the check's K5f; for every member, slower and faster, by the exact identity of (8f) below)"
  - New: "the faster stores of the class of nonzero energy broke it at every member checked (the check's K5f; for every member with eᵢ ≠ 0, slower and faster, by the exact identity of (8f) below)".
- Why: eᵢ = 0 (`store_invariant_iff` is stated for eᵢ ≠ 0).

## 5. Rule 8

**The premise touched.** GR3, "every clock at one place runs at one rate, whatever it is made of", in its motion half. The check adds two things.
- **(i) Where GR3 fails store by store.** On every member of C3-X with −2 ≤ δᵢ ≤ 1, GR3 fails store by store at every nonzero velocity. Every reading of the whole is SA-5's at every velocity. And each store of nonzero energy off the centre's clock breaks SA-5's invariant read alone (`c3x_g_sharp`, `store_8f`).
- **(ii) Exactly where the per-store invariants carry GR3's motion half.** On N clocks, pointwise, they carry it for every store of nonzero energy unless a positive entry and a negative entry both ride off the centre's clock (`invariant_signed_dichotomy`). That second case is realized with SA-5's full pair at every velocity ((7c)). There the store's own momentum carries it wherever its invariant holds.

**What it rests on.** Where GR3's motion half is derived here, it rests on INV-STORE (SA-5 for each store; A3-M for each store, UNTRACED) and on H-SA5 (A3-M, UNTRACED), with γ-STORE (UNTRACED) and VAR (IMPORT). General relativity writes GR3 for every body as a premise, and the burden is on it.

**What could decide.** A reading of one store of a moving whole: its own energy and momentum together, Hᵢ and Pᵢ, which give kᵢ(V) and dkᵢ(V) whenever eᵢ ≠ 0, or its laboratory phase rate. This is DO-7. None is on file. Agreement with general relativity is not a result here.

## 6. What is not yet understood (exact; nothing offered to close it)

- Unchanged from the derivation: n1, n2, n7 (INV-STORE from the three objects) and n3 (A3-M).
- New and exact: whether the store model has stores of zero own energy. Their clocks are read by no reading of the whole and by no reading of their own energy and momentum. A3.1 gives each entry a sign, and nothing on file excludes zero.
- The equal-size remark of section 2 has its proof in words and a numerical check (K6c), and no Lean.

## 7. Rule 9, and for the author

Nothing is weakened. Each of the following corrects a sentence that is false as written to its true scope, and each is listed here so that it can be seen:
- adding eᵢ ≠ 0 (C8F-1 to C8F-3, C8F-8, C8F-9, C8F-12);
- adding the bound on δᵢ where "on C3-X" stood unqualified (C8F-4, C8F-5, C8F-6, C8F-8);
- replacing "where a negative entry rides off the centre's clock the invariants do not decide" (C8F-4 to C8F-7).

In the last case the negative claim narrows to its true case. The positive claim, that the invariants decide, becomes stronger: it covers every one-signed whole and every whole with the entries of one sign on the clock.

Three results are strengthened:
- (8f)'s range, to −2 ≤ δᵢ ≤ 1, exact;
- (f)'s bound, to −2 ≤ δᵢ, exact;
- the reach of a store's own momentum, to N clocks wherever its invariant holds.

**For the author (nothing to answer).**
- (8f) is right, and it is now proved in Lean in the general case (scratch).
- Its exact reach is every store of nonzero energy with −2 ≤ δᵢ ≤ 1.
- The fixer's scope of the rule-8 sentence is right but not the whole of it. The exact statement: each store's own invariant decides its clock unless a positive entry and a negative entry both ride off the centre's clock, as in (7c), where a store's own momentum decides.
