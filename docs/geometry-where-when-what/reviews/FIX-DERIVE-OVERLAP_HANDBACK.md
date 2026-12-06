# FIX-DERIVE-OVERLAP · hand-back (the one round of fixes after CHECK-DERIVE-OVERLAP)

**State: DONE.** Sunday 6 December 2026, 10:46 to 10:56 PST (times by `date`; the 2026 Laptop). All 38 corrections of `reviews\CHECK-DERIVE-OVERLAP.md` applied in the checker's words from `CHECK-DERIVE-OVERLAP_work\corrections.json` (47 old/new pairs; every old text found exactly once; none refused), each marked "(Fix N)" in `derive\DERIVE-OVERLAP.md` (now 360 lines, SHA-256 `931fc258f44c86094716d2aac2d50a407e7112f91097aac775728b4ff00bba7e`; its state line reads CHECKED AND FIXED with the times). Edit tool only. Copies before the fix: `derive\DERIVE-OVERLAP.before_fix.md`; `LEAN\patterns_codex2\derive_overlap\DeriveOverlap.lean.before_fix` (also in `derive\scripts_overlap\`). No sub-agents. Nothing in a SPEC, page, library file, FROZEN file, HANDOFF, FOR_CHRIS or Lean root was changed; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.

## 1. The corrections

Verified by `FIX-DERIVE-OVERLAP_work\verify_fix.py` (`verify_fix_output.txt`, `rows.json`): for each pair, the old text is in the before_fix copy exactly once, the new text (markers set aside) is in the fixed file exactly once, and no old text is left; markers for all 38 corrections present. Result: ALL 47 PAIRS (38 CORRECTIONS) OK.

| Fix | Place | Pairs | Applied |
|---|---|---|---|
| 1 | premise table, REV | 1 | yes |
| 2 | section 10, F3 row, parity cell | 2 | yes |
| 3 | premise table, after CIRC (PAIR-ACTION, ONE-RATE, EQP4, ONE-MODE/PHASE-UNIFORM/OPT-JOINT) | 3 | yes |
| 4 | premise table, kernel positivity | 4 | yes |
| 5 | premise table, EXT-CLOCK-X | 5 | yes |
| 6 | OV-4 (c) | 6 | yes |
| 7 | section 11, not yet understood, item 4 | 7 | yes |
| 8 | OV-1 (2), F1's sentence | 8 | yes |
| 9 | OV-5 (1), two places | 9, 10 | yes |
| 10 | OV-5 (3), heading | 11 | yes |
| 11 | OV-5 (3), the receiver standing still | 12 | yes |
| 12 | OV-5 (3), the pairing and the parallel | 13, 14 | yes |
| 13 | section 1, OV-5 row, two places | 15, 16 | yes |
| 14 | section 10, F6a energy cell | 17 | yes |
| 15 | section 10, msg_1445's sentences | 18 | yes |
| 16 | section 10, F1 verdict | 19 | yes |
| 17 | OV-1 (6) | 20 | yes |
| 18 | OV-5 (6), two places | 21, 22 | yes |
| 19 | OV-6 and section 1's OV-6 row, three places | 23, 24, 25 | yes |
| 20 | section 10, F3 row, DO-11 cell | 26 | yes |
| 21 | section 11, excluded by observation | 27 | yes |
| 22 | section 12, the observations | 28 | yes |
| 23 | section 16, for the author (4) | 29 | yes |
| 24 | section 12, general relativity's premise | 30 | yes |
| 25 | section 12, bridge (1) (the DOES NOT AGREE) | 31 | yes |
| 26 | section 12, "The place", three places | 32, 33, 34 | yes |
| 27 | section 12, the deciding observations | 35 | yes |
| 28 | section 11, item 3 | 36 | yes |
| 29 | section 16, for the author (3) | 37 | yes |
| 30 | law list, Maxwell's row | 38 | yes |
| 31 | section 18, objection 4 | 39 | yes |
| 32 | section 13, the audit's OV-0 row | 40 | yes |
| 33 | card OV-DEF | 41 | yes |
| 34 | section 13, rows OV-1 (4) and (6) | 42, 43 | yes |
| 35 | section 13, the `one_clock` row | 44 | yes |
| 36 | section 13, the list to re-prove | 45 | yes |
| 37 | section 3, unreviewed laws and imports | 46 | yes |
| 38 | section 18, objections 12 to 15 | 47 | yes; placed after objection 11 and kept as 12 to 15 (the renumbering in order the check allows) |

Not applied: none.

## 2. Lean and scripts

- **Scratch Lean** `LEAN\patterns_codex2\derive_overlap\DeriveOverlap.lean` (364 lines, SHA-256 `de0e40760d067ec42e299d74b286efe6e16535fb98965da1cf2929e10792868c`; copy in `derive\scripts_overlap\`). The checker's six statements are carried in unchanged at the end, in namespace `CheckDeriveOverlap` (the block from `namespace` to `end` is byte-identical to `check_overlap\CheckOverlapExtra.lean`, SHA-256 `2d4262f20d2b339085c4d99c741d40d25e757c88a3752767c8fcdb4edb46d2a3`): `zero_momentum_is_zero_momentum`, `zero_momentum_full_clock`, `inverse_external_block`, `inverse_cross_block`, `inverse_internal_block`, `reversal_isometry_iff`. They are cited at Fixes 1, 5, 6, 10, 11, 35, 36 and 38. One docstring changed: `cross_changes_full_clock` now reads as Fix 35 (V20). The module header names the six.
- `lake env lean derive_overlap/DeriveOverlap.lean` from `LEAN\patterns_codex2`: exit 0, no error, no `sorry`. All nineteen `#print axioms` lines (the deriver's thirteen and the checker's six) show `propext`, `Classical.choice`, `Quot.sound` only. Three linter warnings, all in the checker's statements as the check reports them: two unused section variables, and the unused `hM` of `reversal_isometry_iff`. Log: `derive_overlap\compile_fix.log`, also in `scripts_overlap\`.
- **The derivation's script** `scripts_overlap\overlap_checks.py` was rerun in place: 545 checks, 545 pass, ALL CHECKS PASS. Its output and rows are byte-identical to before the fix. No correction touched a script.
- **The checker's script**: a byte-identical copy `FIX-DERIVE-OVERLAP_work\check_overlap_copy.py` was run there, so the checker's own outputs stay untouched. Result: 255 checks, 255 pass, and the output and rows are byte-identical to the checker's.
- **`check_words.py`** on the fixed derivation: 0 hits (0 in our own sentences, 0 in Lean names, 0 in the author's quoted words).
- **`check_numbers.py`**: APPROX 0, CHOICE 20, VALUE 18. Before the fix it was APPROX 0, CHOICE 13, VALUE 13. All 7 new CHOICE hits and all 5 new VALUE hits are in the checker's corrections. Each one, read:
  - "two point charges" (Fixes 25 and 31) and "two charges" (Fix 24, Fix 25): these sentences show that a picture common in textbooks ("between the charges") does not hold. They point to the general statement: the interaction density is at every place, a τ of unbounded support (Fix 18). This is the allowed textbook case of the number test.
  - "both charges" (Fixes 27 and 29): the pair is any pair of N wholes, as section 15 already reads it.
  - "a single place" (Fix 17): an instance inside "every share of positive total", not a restriction.
  - VALUE: DO-11's exponents, given at 20 significant digits from `SOURCE-DO11_work\rows.json` (Fix 19). These are observations, at full precision.

## 3. Narrowings and strengthenings (physics instruction 9), one sentence each with its carrier

**Strengthened**
- **EXT-CLOCK-X (Fixes 5, 6, 7, 38).** Which block a store's clock reads follows from its internal state: zero internal momentum reads g_hor, and zero internal velocity reads g_E. So `one_clock` carries, on `pathRateH`, to stores of zero internal momentum (Fix 35). Carrier: `zero_momentum_full_clock` and `inverse_external_block`, compiled; K3, K4.
- **OV-1 (6) (Fix 17).** F1's overlap is positive for every pair without COL-13, a share held at a single place included. Carrier: u_B > 0 by the kernel's positivity (K10), held as a hypothesis of the kind of `hrep` (Fix 34).
- **The decider (Fixes 13, 18, 28, 29).** The deciding regions are those that cut the support of the placement. Against Maxwell's placement, a region that holds both charges already decides. Carrier: K7, the surface-integral argument.

**Narrowed, with the reason**
- **OV-6 (Fixes 19 to 23).** DO-11 excludes every force proportional to F3's cross terms at fixed profiles. It does not decide F3's route through Granularity's filter. Reason: no derivation on file makes the force proportional to the cross term. A force odd and of degree two in it (c·|c|) gives the product (K8, a HYPOTHESIS check). The one route on file, LF-5 (1) and LF-6, is the filter.
- **REV (Fixes 1, 2), a premise narrowed.** ℛ acts on K_Q alone and keeps that space's own inner product. It keeps a form with a cross block X exactly when X∘ℛ = X, so F6a and F6b are no longer ruled out by hypothesis. Carrier: `reversal_isometry_iff`, compiled; K2.
- **OV-5 (3) (Fixes 10 to 15).** "Linear in the charge moment" holds for the part odd in that moment, 2k_a[Σ_μ ĝ^{μa}j_μ + Σ_{b≠a}ĝ^{ab}k_b|ψ|²]. The cross block also changes the even parts. The coefficients are entries of the inverse metric, ĝ^{μa} = −(g_hor⁻¹Xg_I⁻¹)^{μa}. Carrier: `inverse_cross_block`, `inverse_internal_block`, `inverse_external_block`; K3, K5.
- **OV-5 (1) and OV-1 (2) (Fixes 8, 9).** The identity runs over every entry of law (T)'s amount, the once-added pair amounts included. The overlap energy of A with B is −𝒪_F1(e_A, u_B), with u_B B's own deficit, and the pair amount adds a term that depends on its placement. Carrier: K6.
- **Section 12, physics instruction 8 (Fixes 24, 26, 30, 31).** General relativity's premise is now stated as it holds it, with no straw figure. Maxwell's interaction density ε₀E_A·E_B is at every place and signed, and it nets zero between the planes through the two charges. The clock-rate source is Tolman's density, ε + Σ_i p_i = ε₀|E|², twice the energy density. Both are IMPORT, on the comparison side. Carrier: K7, K12.
- **Bridge (1), the DOES NOT AGREE (Fix 25).** Replaced: Maxwell's placement holds U once only over all of space. A ball of radius R > d about one charge holds U(1 − d/R). Carrier: K7.
- **The decider (Fix 27).** It is defined: two placements differ in the boundary integral of f·h^{ij}a_j√det h by 4πG∫_V(σ − σ′). It is not yet shown performable. What would make it performable: a named arrangement whose electric binding is a large share of its amount, and the size of the difference computed against what instruments read. Neither is on file.
- **Labels (Fixes 3, 4, 34, 37).** The kernel's symmetry and positivity are mathematics the Lean library does not have, held as a hypothesis (`hrep` of D0-K). PAIR-ACTION, ONE-RATE, EQP4, ONE-MODE, PHASE-UNIFORM and OPT-JOINT are now listed, each UNTRACED.
- **Cards (Fixes 32, 33, 36).** PairingData's Lean form is written only with the first frozen statement that uses it, and `form_symm` is named. The list of results to re-prove gains `physical_clock_goal` and SPEED-3's product-symbol results (`SpeedFix.symbol`, `OneSpeedProduct`, `external_block_gives_clock`, `product_mode_clock`, their use in `MinimumScale.InsideSource`).

Nothing else was weakened. No correction adds a caveat to a derived result.

## 4. The surviving routes for the electric force after the fix

1. **F1 with an entry odd in the receiver's charge** in law (T)'s read density (route (a), LF-3). Able in form, with coefficient κ = 4πG/C² (α tests it). It waits on the entry's amount. For a response, it also waits on the placement; for a local quadratic energy, the placement is derived (Fix 16).
2. **F4, the projection onto M3,1.** Able in form, with coefficient κ. It waits on the profile p, on `Forces.Targets`' identification and on the placement.
3. **F6a reading J_Q** (a tilt between two internal spaces, read through the charge moment). Able in form. It waits on the tilt's law of change (D3), on Ω₀, or on a K_E Form that depends on the place. Its ĝ^{ab} term is also made by cross blocks with M3,1 (Fix 14).
4. **F6b through the energy and the motion** (a cross block between an internal direction and M3,1). Able in form. Its odd part is linear in the charge moment (Fix 11), and it waits on the cross block's law of change (D3).
5. **F3 through Granularity's filter** (LF-6, as a part of LF-C1 only). After Fixes 19 to 23, DO-11 no longer decides it. By itself it is proved unable to give opposite charges an attraction (LF-5, on CIRC and PAIR-ACTION).

Closed:
- By mathematics: F1 alone, F2, F5, F3 on every space on which ℛ is the identity, F3 on K_Q for opposite circular charges, F6a through an angle alone, and F6b through the volume alone.
- By DO-11: every force proportional to F3's cross terms at fixed profiles.

## 5. For the project manager (outside the check's corrections, so left as they stand; nothing added)

1. Section 15, "No watering down": "F3's exclusion as the force carrier is by observation (DO-11)". This still carries the wording before Fixes 19 to 23.
2. Section 10, F6b row, energy cell: "for a receiver standing still, −2k_aωĝ^{0a}φ²". Fix 11 corrected this in OV-5 (3) but not in this cell.
3. Several places still treat EXT-CLOCK-X as a premise to name first, against Fixes 5 to 7, which narrow it:
   - section 13, "First name EXT-CLOCK-X";
   - card OV-TYPE, "Freeze: with EXT-CLOCK-X named";
   - section 15, A-2, "EXT-CLOCK-X is to be named first";
   - section 11, "item 4 a premise to name".
4. Section 14, G8, says T = 0. Fixes 25 and 31 bring K7's two-point-charge description into section 12 and objection 4, and the check classes K7 as a toy calculation (T = 1). It stands without a "TOY CALCULATION (not load bearing)" box (PROOF_GATE 5a). It is to be listed to the author.
5. The first-written state text, card OV-DEF's header and section 16, "For the controller", still say OV-DEF's verdict is WRITE. After Fix 32 it is "WRITE with the first Lean statement stated on it".

**Unreviewed laws and imports the results rest on (after the fix):**
- H-P (through law (T)).
- UNTRACED: REV, QUAD, LOCAL, CIRC, PAIR-ACTION, FACTOR, OPT-PLACE, EQP4, ONE-RATE and the odds' form.
- LIN-SYM where named.
- The kernel's symmetry and positivity (held as a hypothesis).
- Under DO-11: F-3 (IMPORT) and M-3 (UNTRACED).
- Tolman's form and Maxwell's placement: IMPORT, on the comparison side, a premise of nothing.

**Files:**
- `derive\DERIVE-OVERLAP.md` and `DERIVE-OVERLAP.before_fix.md`;
- `derive\scripts_overlap\` (`DeriveOverlap.lean`, `DeriveOverlap.lean.before_fix`, `compile_fix.log`, the rerun outputs);
- `reviews\FIX-DERIVE-OVERLAP_work\` (`verify_fix.py` with its output, `rows.json`, `check_overlap_copy.py` with `check_output.txt` and `check_rows.json`, `check_words_output.txt`, `check_numbers_output.txt`, and the before-fix number output).

**NEXT:** the freeze of the cards, as the check names it.
