# R286 WWW: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Updated in place by HOLD-DERIVE-G, Sun Dec 6 2026, between 20:39 and 20:55 PST (by `date` at both ends; the 2026 Laptop),** from the derivation `docs/geometry-where-when-what/derive/DERIVE-WWW.md` (unchecked; its independent check is next). **What changed:** DERIVE-WWW is on file, so the cards it yields are written: W3 `inside_not_between_of_one_support` (with its step `oneSupport_of_shares`), W2 `definitions_alone_do_not_exclude`, W1 `inside_and_between_iff` (ONE-LINE); all three compiled in scratch (`LEAN\patterns_codex2\hold_derive_g\WWW.lean`, standard axioms only). Which reading the files carry: neither, as mathematics; A2 does not bear on 3.5 (5) (W4). Checks 1, 6, 7 move from HOLD to PASS.

**Updated in place by FIX-HOLD-G, Sun Dec 6 2026, from 21:43 PST (by `date`; the 2026 Laptop),** from the independent check `reviews/CHECK-HOLD-G.md` (its sections 4, 6 and 7). **What changed:** W3 asks ONE-SUPPORT of the two parts only ([Fix C2]); the equivalence `excludes_iff_oneSupport` is added as W3′, the statement the check recommends in W3's place ([Fix C1]); W2 is restated for every finite index, every two distinct parts and either test ([Fix C3], the number test); each in the checker's compiled text, verbatim (`reviews/CHECK-HOLD-G_work/lean/WWWCheck.lean`, sha256 `0aecebaef28801781eef15be0b93f717aa0b7edeb1406c684ae604e7ebd7f4dd`; compiled again by FIX-HOLD-G, `LEAN\patterns_codex2\fix_hold_g\WWWCheck.lean`, the same sha256, from `LEAN\patterns` with `lake env lean`: no error, no `sorry`, each theorem on `propext`, `Classical.choice`, `Quot.sound` only); the gate line below carries the check's re-gate. W1 unchanged. Copy before the fix: `R286_WWW.before_fix.md`.

**Gate verdict: GO** (LIKELY: compiled in scratch). Minimum-chain proposal: W3 WRITE (small) for 3.5 (5); W2 WRITE (small) only if the page keeps "and not otherwise"; W1 ONE-LINE. **Re-gate (CHECK-HOLD-G, section 7):** W1 `inside_and_between_iff` ONE-LINE (no library proof), as the card; compiled. W3 `inside_not_between_of_one_support` **GO**, with ONE-SUPPORT of the two parts only; better, in its place, **`excludes_iff_oneSupport`** (it carries the page's "exactly when"; W3 is its "if" direction); compiled with proofs. W2 `definitions_alone_do_not_exclude` **REWRITE** (number test): `definitions_alone_do_not_exclude_general`: every finite index K, every k ≠ l with Parts z zs, either test: ∃ g b, Inside g test z zs k l ∧ Between g test b (zs k) (zs l); written only if the page keeps "and not otherwise" (G7).

## (W3) `inside_not_between_of_one_support`

- **Name:** inside_not_between_of_one_support (with `oneSupport_of_shares`, and `not_between_of_oneSupport` as its last step)
- **Root and file:** ROOT-L, the c3 file beside `CollapseFromObservation.Decay` where the Lean writer places the frozen `WhereWhenWhat` definitions of `docs/object-geometry/derive/FreezeGeoDefs.lean` (lines 909 to 1026), with DERIVE-APART's frozen `OneSupport`, `OwnHistories`, `WithinOwnW` (plan/FROZEN.json, "WITHIN-OWN (the definitions of DERIVE-APART 3.9)", state proved).
- **Inputs (hypotheses, labelled):**
  - g : GranularityOver W A Rd, test : DomainTest, b : Boundary W Fr (DEFINITION; any data, either test, any comparison)
  - dens : History W Fr → X → ℝ (c5's slot `density`, NOT FIXED which density)
  - hW : WITHIN-OWN on wholes, ∀ y y', Whole g test y → Whole g test y' → b.apart y y' → OwnHistories dens y y' (DERIVED in DERIVE-APART for each of SPEC a2's four candidates; frozen)
  - z, zs : K → History W Fr; [Fix C2] for the two parts k and l only: ck cl : ℝ with dens (zs k) = fun e => ck * dens z e and dens (zs l) = fun e => cl * dens z e (ONE-SUPPORT of the two parts, UNTRACED: GEO-X-11, the Collapse list's C59)
  - 0 < ck, 0 < cl (MATH)
  - Inside g test z zs k l (DEFINITION)
- **Output:** ¬ Between g test b (zs k) (zs l).
- **Anchor:** the frozen definitions (c3; DERIVE-APART 3.9); registry 2.1 (the Collapse's outcomes, through `Candidate`).

### Pseudo code (numbered steps: include / call / step / GAP)

1. include `CollapseFromObservation.Decay` and the c3 definitions (`GranularityOver`, `Whole`, `Parts`, `Inside`, `Between`) with `OneSupport`, `OwnHistories`, WITHIN-OWN on wholes.
2. step `oneSupport_of_shares` ([Fix C2] in the checker's form for the two parts only, `oneSupport_of_two_shares`): dens (zs l) = (cl / ck) • dens (zs k), with cl / ck > 0 (`div_pos`; `field_simp`), so OneSupport dens (zs k) (zs l).
3. step `not_between_of_oneSupport`: from Between, hW gives OwnHistories = ¬OneSupport; contradiction with step 2.
4. (On the seven spaces, the same with `Decay.Complete` in place of `Whole`, through `decay_complete_iff`.)

**Mathlib lemmas:** `div_pos`, `field_simp` (and `funext`). Found and used: the scratch file compiles.

**Test case:** done in scratch (`lake -d LEAN\patterns env lean WWW.lean`; axioms `propext`, `Classical.choice`, `Quot.sound`). Negative control: W2.

**[Fix C2] The checker's compiled statements, verbatim** (`reviews/CHECK-HOLD-G_work/lean/WWWCheck.lean`, namespace `CheckHoldG.WWW`, `import CollapseFromObservation.Decay`; its c3 definitions copied from FreezeGeoDefs lines 909 to 970, `OneSupport`, `OwnHistories` from DeriveApart lines 99, 102, WITHIN-OWN on `Whole` as `WithinOwnWhole` (DeriveApart line 475); proofs in that file):

```lean
/-- ONE-SUPPORT for the two parts only (the checker's form of `oneSupport_of_shares`). -/
theorem oneSupport_of_two_shares (dens : History W Fr → X → ℝ) (z y y' : History W Fr)
    (c c' : ℝ) (hc : 0 < c) (hc' : 0 < c') (hy : dens y = fun e => c * dens z e)
    (hy' : dens y' = fun e => c' * dens z e) : OneSupport dens y y' := by
```

```lean
/-- W3 (card), with ONE-SUPPORT asked of the two parts only. -/
theorem inside_not_between_of_one_support [∀ i, AddCommMonoid (W i)] {K : Type} [Fintype K]
    {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (b : Boundary W Fr) (dens : History W Fr → X → ℝ) (hW : WithinOwnWhole g test b dens)
    (z : History W Fr) (zs : K → History W Fr) {k l : K} (ck cl : ℝ) (hk : 0 < ck) (hl : 0 < cl)
    (hzk : dens (zs k) = fun e => ck * dens z e) (hzl : dens (zs l) = fun e => cl * dens z e)
    (_hin : Inside g test z zs k l) : ¬ Between g test b (zs k) (zs l) :=
```

## (W3′) [Fix C1] `excludes_iff_oneSupport` (the equivalence; the check's re-gate: better, in W3's place)

- **Inputs:** dens : History W Fr → X → ℝ (NOT FIXED which density); z, zs : K → History W Fr over a finite index K; k, l with k ≠ l; Parts z zs (DEFINITION).
- **Output:** for every density map, every whole and every two distinct parts of a decomposition: Inside excludes Between under every data, test and comparison meeting WITHIN-OWN exactly when OneSupport(z_k, z_l) ("share one support" meaning with each other).
- **Pseudo code:** "if": W3's last step, `not_between_of_oneSupport`. "Only if": when the two parts do not share one support, the data under which every history passes (`trivialData`, `whole_trivialData`) and the comparison "apart := not on one support" meet WITHIN-OWN and give both relations.
- **The checker's compiled statement, verbatim** (the same file):

```lean
/-- **The "exactly when" (the checker's).** For every density map, every whole and every two
distinct parts of a decomposition: Inside excludes Between under every data, test and comparison
meeting WITHIN-OWN exactly when the two parts share one support. -/
theorem excludes_iff_oneSupport [∀ i, AddCommMonoid (W i)] {K : Type} [Fintype K] {A : Type}
    {Rd : A → Type} (dens : History W Fr → X → ℝ) (z : History W Fr) (zs : K → History W Fr)
    (k l : K) (hkl : k ≠ l) (hz : Parts z zs) :
    (∀ (g : GranularityOver W A Rd) (test : DomainTest) (b : Boundary W Fr),
        WithinOwnWhole g test b dens → Inside g test z zs k l → ¬ Between g test b (zs k) (zs l))
      ↔ OneSupport dens (zs k) (zs l) := by
```

- **Chance:** GO (compiled with proofs by the check; standard axioms only).

## (W2) `definitions_alone_do_not_exclude` ([Fix C3] REWRITE, number test: `definitions_alone_do_not_exclude_general`)

- **Inputs:** any W with additive blocks, any A, Rd; z, zs : Fin 2 → History W Fr with Parts z zs (MATH). [Fix C3] The general form: every finite index K, every k ≠ l with Parts z zs, either test.
- **Output:** ∃ g b, Inside g .perSpace z zs 0 1 ∧ Between g .perSpace b (zs 0) (zs 1). [Fix C3] The general form: ∃ g b, Inside g test z zs k l ∧ Between g test b (zs k) (zs l); written only if the page keeps "and not otherwise" (G7). The checker's compiled statement, verbatim (the same file):

```lean
/-- W2 in the general case (the checker's): every finite index, every two distinct parts, either
domain test. -/
theorem definitions_alone_do_not_exclude_general [∀ i, AddCommMonoid (W i)] {K : Type}
    [Fintype K] {A : Type} {Rd : A → Type} (test : DomainTest) (z : History W Fr)
    (zs : K → History W Fr) (k l : K) (hkl : k ≠ l) (hz : Parts z zs) :
    ∃ (g : GranularityOver W A Rd) (b : Boundary W Fr),
      Inside g test z zs k l ∧ Between g test b (zs k) (zs l) :=
```
- **Pseudo code:** 1 the data g: every value allowed, no registered cycle, no reading, every return 1; the comparison: every pair apart; 2 Whole holds of every history; 3 unfold Inside and Between.
- **Chance:** LIKELY (compiled in scratch). A mathematical member of the data type; it says nothing about the theory's Granularity (NOT FIXED).

## (W1) `inside_and_between_iff`

- **Output:** Inside g test z zs k l ∧ Between g test b (zs k) (zs l) ↔ k ≠ l ∧ Parts z zs ∧ Whole g test z ∧ Whole g test (zs k) ∧ Whole g test (zs l) ∧ b.apart (zs k) (zs l). ONE-LINE (`unfold`; `tauto`), compiled; no library proof needed.

**SPEC card:** `geometry-where-when-what` SPEC a1 (DERIVE-WWW), c3 (the definitions).

## The eight checks (after the derivation)

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | DERIVE-WWW is written; which reading the files carry is answered (neither, as mathematics; section 6 there); A2 does not bear on 3.5 (5) (W4); ONE-SUPPORT and WITHIN-OWN are carried as hypotheses in W3's statement. |
| 2 General | PASS | Every data, test, comparison, density map, whole, decomposition; every finite set of attributes. |
| 3 On the chain | PASS | Page 3.5 (5) (W3; W2 for "not otherwise"), 3.7 (ii) (S-3, ALREADY). |
| 4 Not already proved | PASS | `not_candidate_of_one_supportW` (frozen) is the statement for candidates, not for Between; nothing states W1 to W3. |
| 5 Anchor | PASS | The frozen definitions; DERIVE-APART 3.9; registry 2.1. |
| 6 Function card | PASS | Above, compiled. |
| 7 A good chance it works | PASS | LIKELY: done in scratch. |
| 8 Not weaker, not one objection | PASS | W3 asks ONE-SUPPORT of the two parts only (weaker hypothesis than "every whole's parts"); W1, W2 make "not otherwise" exact. |
