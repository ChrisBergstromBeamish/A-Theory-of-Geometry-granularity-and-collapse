# FIX-DERIVE-MOMENTUM-UNITS · hand-back: the one round of fixes after CHECK-DERIVE-MOMENTUM-UNITS

**State: DONE. `derive\DERIVE-MOMENTUM-UNITS.md` is CHECKED AND FIXED.** Sunday 6 December 2026 (every time by `date`): read from 06:51 PST; `before_fix` copy 06:52 PST; edits 06:52 to 06:54 PST; Lean appended and compiled from 06:52 PST; scripts 06:55 PST; word, number and L checks 06:56 to 06:57 PST; state line 06:57 PST; this hand-back 06:58 PST. Read first: PHYSICS_RULES items 7 to 14, PROOF_GATE, the standing additions of SERIES_WAVE_1_MESSAGES (no sub-agents: none spawned; searches only inside named project folders), CHECK-DERIVE-MOMENTUM-UNITS whole and its work folder. **48 of 48 edits (22 corrections) applied, 0 not applied.** Every edit made with the Edit tool, in the checker's order; every old text found exactly once at its turn. With the 62 "(Fix N)" marks taken out, the derivation equals the checker's preview `DERIVE-MOMENTUM-UNITS.as_corrected_preview.md` line for line, apart from the state line (`FIX-DERIVE-MOMENTUM-UNITS_work\verify_fix.py` → `verify_fix_output.txt`: 48 new texts each found once, no old text left, 2 differing lines = line 3 before and after). No SPEC, page, FROZEN file, HANDOFF, FOR_CHRIS or Lean root touched; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.

**Files.**
- Derivation: `TR\docs\gr-doc5-at-once\derive\DERIVE-MOMENTUM-UNITS.md` (after: sha256 `84215412…45f0`); before: `...\derive\DERIVE-MOMENTUM-UNITS.before_fix.md` (sha256 `e07518f5…5399`).
- Scratch Lean: `LEAN\patterns_codex2\derive_momentum_units\MomentumUnits.lean` (sha256 `3b9957bf…266c`) and `MomentumUnitsWindow.lean` (sha256 `64120c7a…1728`), logs `compile_fix.log`, `compile_window_fix.log`; before: `*.lean.before_fix` (`92af99f6…7051`, `044f5580…0f7a`). Copies of all four Lean files and both new logs in `...\derive\scripts_momentum_units\` (`MomentumUnits_compile_fix.log`, `MomentumUnitsWindow_compile_fix.log`).
- Work folder: `TR\docs\gr-doc5-at-once\reviews\FIX-DERIVE-MOMENTUM-UNITS_work\` (`verify_fix.py` and its output; the derivation script's output before and after; the checker's script rerun from a copy, `check_mu_rerun.py`, and its output; the word, number, quotation and L reports).

---

## 1. The edits

"Found" is the number of times the checker's old text stood in the derivation when its turn came. Every new text is the checker's, word for word; the mark " (Fix N)" is the only addition (N the correction).

| Edit | Where | Found | Applied |
|---|---|---|---|
| 1.1 | Section 0, answer 1: two routes sharing A3.2, RATE, SA-4, B6; route 3 agreement; times of the class (R-a) | 1 | yes |
| 2.1 | Section 1, row MU-1: every time of the class (R-a) | 1 | yes |
| 2.2 | Row MU-1: route 2 rests on B6 too | 1 | yes |
| 2.3 | Row MU-1: carrier `momentum_map_from_push` with `momentum_map_eq`; LIN, PUSH | 1 | yes |
| 3.1 | Section 5, route 1 heading | 1 | yes |
| 3.2 | Route 1: M any linear map of the event (LIN) | 1 | yes |
| 3.3 | Route 1: the push no longer assumed nonzero | 1 | yes |
| 3.4 | Route 1: M(T₀)F̂ = BᵀF̂; with PUSH, M = Bᵀ, no form assumed | 1 | yes |
| 3.5 | Route 2: routes 1 and 2 share B6; route 3 agreement only | 1 | yes |
| 4.1 | Section 5, statement: times of the class (R-a) | 1 | yes |
| 4.2 | Section 5, the class: times of the class (R-a) | 1 | yes |
| 5.1 | Section 2, a time and its tilt: the tilt is defined on the class (R-a); K2c | 1 | yes |
| 6.1 | Section 3: rows LIN, PUSH, CONN-G, FILL, COL-SPAN, 𝔇-CR′ | 1 | yes |
| 6.2 | Section 4: 𝔇, 𝔇-CR, 𝔇-CR′ | 1 | yes |
| 6.3 | Section 4: CONN-G, FILL; COL-SPAN; LIN, PUSH | 1 | yes |
| 6.4 | Section 4, MU-1's imports by route (no A4 on DERIVE-SHARE-M's classes) | 1 | yes |
| 6.5 | Section 4, MU-3a, BN-1, BN-3 imports | 1 | yes |
| 7.1 | Section 6 (i): the split in the rod step dℓ | 1 | yes |
| 8.1 | Section 6 (ii): BRIDGE E5 for the energy; MU-1 and its inverse for the momentum | 1 | yes |
| 9.1 | Section 6 (iv): the identity exactly where B(x) = B(x′) | 1 | yes |
| 10.1 | Section 7: the DOES NOT AGREE sentence replaced (K5b; Document 5's T1) | 1 | yes |
| 11.1 | Section 8, MU-3a: CONN-G and FILL named in the argument | 1 | yes |
| 11.2 | MU-3a: without CONN-G (K7b), without FILL (K7c) | 1 | yes |
| 11.3 | Section 1, row MU-3a | 1 | yes |
| 12.1 | Section 0, answer 3 | 1 | yes |
| 12.2 | Section 13, NU-M1 | 1 | yes |
| 12.3 | Section 15, told item 2 | 1 | yes |
| 12.4 | Section 15: new hypotheses named | 1 | yes |
| 13.1 | Card C-MU3, G2: (ii) from `delayed_law_breaks_momentum` (c), every ρ_a = 1 | 1 | yes |
| 14.1 | Section 1, G8: N = 4 with the new carriers | 1 | yes |
| 14.2 | Card C-MU1 heading: `momentum_map_from_push` with `momentum_map_eq` | 1 | yes |
| 14.3 | Card C-BN3, G8: `energy_part_iff_same_from_affine` | 1 | yes |
| 15.1 | Section 9 (i), BN-1: 𝔇-CR′ for Lemma W's units | 1 | yes |
| 15.2 | Section 1, row BN-1 | 1 | yes |
| 16.1 | Section 9 (iii): the rate jumps where the change alters H_A g(x_a, v_a) (K12) | 1 | yes |
| 16.2 | Section 9 (iii): R not met on the open window either (K9b) | 1 | yes |
| 16.3 | Section 9 (iii): (b), (c) apply where H_A g(x_a, v_a) is kept | 1 | yes |
| 17.1 | Section 9 (iv), what BN-3 gives: H2, 𝔇-CR, COL-SPAN | 1 | yes |
| 17.2 | Section 9 (iv): d the energy part of COL-9's jump | 1 | yes |
| 17.3 | Section 0, answer 4 | 1 | yes |
| 17.4 | Section 1, row BN-3 | 1 | yes |
| 18.1 | Section 9 (vii): affine changes only (K13) | 1 | yes |
| 19.1 | Section 11, general relativity's premise restated in full (his (8), (8a) with t^λ_σ) | 1 | yes |
| 19.2 | Section 11, first bullet | 1 | yes |
| 20.1 | Section 15, told item 3 | 1 | yes |
| 21.1 | Section 15, narrowed: where the change leaves H_A g(x_a, v_a) the same | 1 | yes |
| 21.2 | Section 15, narrowed: a condition on the rate itself | 1 | yes |
| 22.1 | Section 14: objections 16 to 21 | 1 | yes |

The DOES NOT AGREE item (S4) is edit 10.1: section 7's sentence that the momentum is the same at every moment in T_A exactly when it is in T_A + w·x is replaced by the checker's text, which compares the two times on their own sets of events (a moment σ of T_A + k lies at σ − k(x_a) of T_A at each part), names the check's K5b, and points to Document 5's T1 with HOLD-P.

## 2. Lean and scripts

- **Lean brought in.** `Additions.part` and `AdditionsWindow.part` of the check appended, as written, to the scratch files; the results are byte for byte the check's `CheckMomentumUnits.lean` and `CheckMomentumUnitsWindow.lean` (`cmp`). Brought in: `momentum_map_from_push`, `momentum_map_eq`, the derivation of `momentum_factor_one` from them, the one-push witness, `energy_part_iff_same_from_affine` and the witnesses of `energy_part_iff_affine` and `regridding_keeps_balance_iff` (ii); in the window file, `balance_kept_iff_one_map_from_Bprime_c` and the `window_any_rate` witness.
- **Compiled.** `lake env lean derive_momentum_units/MomentumUnits.lean` run from `LEAN\patterns_codex2`: exit 0, no error, no `sorry`; one deprecation warning (`ContinuousLinearMap.smul_apply`, in the checker's proof). `lake -d LEAN\gemini env lean derive_momentum_units/MomentumUnitsWindow.lean` from the same folder: exit 0, no error; two deprecation warnings (`if_pos`, `if_neg`, in the checker's witness). Output identical to the check's `compile_check.log` and `compile_check_window.log` apart from the file path.
- **`#print axioms`**, all eleven: `momentum_factor_one`, `reading_as_covector`, `regridding_keeps_balance_iff`, `relations_iff_linear`, `energy_part_iff_affine`, `energy_part_iff_same`, `momentum_map_from_push`, `momentum_map_eq`, `energy_part_iff_same_from_affine`, `window_any_rate`, `balance_kept_iff_one_map_from_Bprime_c`: each `[propext, Classical.choice, Quot.sound]` only.
- **The derivation's script** `scripts_momentum_units\mu_checks.py`, rerun: 17 of 17 True; output identical to the output before the fix. No correction touches the script.
- **The checker's script** `check_mu.py`, rerun from a copy in the work folder: 27 of 27 True; output identical to the check's `check_mu_output.txt`.
- **Word and number checks** (from `GR-Dec 3\project\tools`, on the fixed derivation): `check_words.py`: 0 in our own sentences, 0 in Lean names, 2 in the author's quoted words (msg_724, msg_725; the same as before). The check's longer word list (`check_quotes_words.py`): 2, both in those quotations; the six quotations found word for word in the archives. `check_numbers.py`: APPROX 0, CHOICE 20, VALUE 2 (before the fix: APPROX 0, CHOICE 17, VALUE 2). The three new CHOICE hits are the checker's words: "the components at the two places" (Fix 8, the places x and x′ of MU-1′ (ii), any two), "from one class's places to another's" (Fix 11, a quantifier over the classes) and "read in a rigid box at one place" (Fix 22, objection 21: the rods' own connection at each place). None picks a case. The other 17 CHOICE and the 2 VALUE hits (version labels) are those the deriver read. `check_L.py`: REGION 3, all beside or quoting the sentence that there is no difference between inside and outside L (3 before the fix); every other L is the set of l's parts, a linear map, a Lagrangian or Lean's `→L`.

## 3. Narrowings and strengthenings (each told; physics item 9)

**Narrowed, each with its carrier:**
1. Section 7's sentence that the momentum is the same at every moment in T_A exactly when it is in T_A + w·x is withdrawn: a moment of T_A + w·x is another set of events, and with exchanges at places of different w·x_a every total can be the same at every moment of T_A while the total momentum in T_A + w·x is not (the check's K5b, N parts; the general statement is Document 5's T1).
2. MU-3a (the grid fixed up to an affine map) needs two more hypotheses, CONN-G (the classes chain every place holding a part) and FILL (those places dense in a connected open set, a change with a continuous derivative), each broken by a general family (K7b, K7c).
3. That every law of B′'s class breaks the momentum (BN-3) needs the Collapse's outcomes to span the redistributions that keep l's energy and momentum (COL-SPAN), and names H2 and 𝔇-CR; without COL-SPAN BN-3's "exactly when" holds over the outcomes that occur (`energy_part_iff_affine`).
4. BN-1's Lemma W in one observer's units needs 𝔇 read for the clock rates, rulers and tilt at the places of the parts outside l (𝔇-CR′, IMPORT, the premise under test; the check's section 2, item 8).
5. "Every time" in MU-1 and MU-2 is every time of DERIVE-T's class (R-a), T_A + k: in a time of another rate on the platforms the energy is fE/φ_t (K2c).
6. Section 9 (vii) (BN-3 the same in every grid of MU-3a's class) holds for affine changes; with one Jacobian only at the places, ∂h(v, v) gains a term (K13).
7. MU-1 is carried by two routes, not three on independent premises: routes 1 and 2 share A3.2, RATE, SA-4 and B6, and route 3 is agreement (the check's section 2, item 3: DERIVE-SHARE-M R8's k free of any factor by B6).
8. MU-1′ (iv): the momentum's map between two places is the identity exactly where B(x) = B(x′), not wherever the rulers agree (K4c); MU-1′ (i) is written in the rod step dℓ (K3a, K3b); BRIDGE E5 carries the energy factors only (Fix 8).
9. Section 15's "stronger than a condition on the derivative" is replaced: the condition at the moment is the one available where (b)'s is not, and where R holds it is met and (b) carries the content (correction 21).

Nothing proved is removed. Nothing beyond the check's narrowings is weakened.

**Made stronger, each with its carrier:**
1. MU-1's route 1 needs no form of the conversion given: with pushes in every direction the conversion is Bᵀ, form and factor at once (`momentum_map_from_push`, `momentum_map_eq`, compiled; K1a), and `momentum_factor_one` is its instance.
2. On DERIVE-SHARE-M's classes MU-1 needs no A4 (route 2 with DB, DERIVED there; DERIVE-SHARE-M R8 with DERIVE-UNITS-A2 step 2), the route nearer the author's msg_1095 and msg_1096.
3. B′'s (b), (c) apply at N clock rates on a larger set than the derivation said: wherever the change leaves H_A g(x_a, v_a) the same for every part of l (K12).

**Made exact (physics item 8, Fix 19).** General relativity's premise is restated in full: a total of momenta at separated places has no meaning independent of a chosen path or coordinates, and his printed (8) with (8a) forms a total, with t^λ_σ, in chosen coordinates. The difference now stands where the mathematics carries it: his total needs t^λ_σ (the denial of HOLD-P) and leaves the coordinates free; with HOLD-P, the account of the bodies alone fixes the grid up to an affine map (MU-3a). Proof gate after the fix: N = 4, S = 0, W = 0, T = 0. MU-3 (ii) is a call of B′ (c). `energy_part_iff_same` is got by substitution.

## 4. For the next-release list of Document 5 (copied from the check, section 6; no page changed)

Read in `GR-Dec 3\doc5\page_visible.txt`. Theorem B′ (`delayed_law_breaks_momentum`) is carried with R and HOLD-P. Places that carry R in the sentence are not wider: lines 83, 127, 446, 766, 881, 1392, 1868, 2239. Places stated wider than the carrier:

1. **Line 768** (3.3 (iii), its Why, In words). Exact text now: "a delayed law gives them what acts at their new places from the old arrangement, and the sum differs unless ∂_yΦ_a = ρ_aM as above." It gives R's form as what every delayed law gives l's parts. At N clock rates, what the clock rates and rulers give a part depends on its own energy and velocity (law (F); BN-3), so there the condition is at the moment itself (Σ δ_a g_a = 0, with COL-SPAN), not ∂_yΦ_a = ρ_aM. At the carrier's strength (the check's wording): "a delayed law in which each part responds where it is (R) gives them what acts at their new places from the old arrangement, and the sum differs unless ∂_yΦ_a = ρ_aM as above."
2. **Line 1288** (Part 5's list). Exact text now: "3.3 Every law that waits for light: `delayed_law_breaks_energy` , `coupling_eq_mixed_deriv` , `delayed_law_leaves_no_potential_coupling` , `no_coupling_no_action` , `delayed_law_breaks_momentum` , `circumstance_implies_no_motion` , `fixed_amount_conserved_iff_fdr_zero`". It puts `delayed_law_breaks_momentum` under every law that waits for light. At the carrier's strength (the check: B′ is for the laws with R, and HOLD-P), the entry reads "`delayed_law_breaks_momentum` (the laws with R, on HOLD-P)".
3. **Line 1390** (heading). Exact text now: "4.3 Every delayed law". The card under it (line 1392) names R for `delayed_law_breaks_momentum` ("`delayed_law_breaks_momentum`: R, HOLD-P → ..."). At the carrier's strength, the heading's reach for B′ is "the delayed laws with R (on HOLD-P)".
4. **Line 3083** (heading). Exact text now: "Result 3.3 · Every law that waits for light". At the carrier's strength, for B′: "every law that waits for light in which each part responds where it is (R), on HOLD-P".

The wordings in items 2 to 4 apply the check's sentence ("B′ is for the laws with R (and HOLD-P)") to each heading. The check gives a suggested wording only for line 768.

**The restoration under physics item 8 (the check's correction 19 and section 4).** General relativity's premise in full: "the total momentum of parts at separated places has no meaning independent of a chosen path or a chosen system of coordinates: one independent of every such choice is formed only where the metric has a symmetry (a translation it keeps) or at infinite distance, where the metric is flat; in a chosen system of coordinates his printed law of conservation, (8) with (8a) of 25 November 1915, forms a total of the bodies together with an entry t^λ_σ for the clocks and rulers, and that total depends on the choice." And: "Where the rulers have curvature, general relativity's total depends on the path or on the chosen coordinates and needs the entry t^λ_σ (the denial of HOLD-P); ours, with HOLD-P, depends on the grid, and the account of the bodies alone fixes the grid up to an affine map (MU-3a, on ISO, CONN, DIR, CONN-G and FILL); neither is the other's instance." Any published sentence that says a total is formed only with a symmetry or at infinite distance should carry his printed coordinate-dependent total with t^λ_σ beside it.

## 5. Seen, not changed

1. **Row MU-3a (edit 11.3).** The checker's new text begins "the jumps of the classes span", where the old began "and the jumps ...". The row now reads "the pairing reaches every part (CONN) the jumps of the classes span ...". An "and" is missing. Applied as written; the freeze may restore it.
2. **Section 13, "Shown".** It still says "MU-1 in its class (three routes; Lean C-MU1 and C-MU2)" and "MU-3a on ISO, CONN, DIR (transitive)". After Fixes 1, 3, 11 and 12, two routes carry MU-1 (route 3 is agreement), and MU-3a also needs CONN-G and FILL. The check does not correct this line.
3. **Section 11, second bullet's heading** ("A total momentum only with a symmetry or at infinite distance.") and its sentence ("every law in which a change acts on the others only after the light time breaks it ... wherever the gradient of ln f differs"). The heading echoes the premise sentence that Fix 19 restated. The sentence carries neither COL-SPAN, H2, 𝔇-CR nor the velocity term that Fix 17 adds elsewhere. The check does not correct them.
4. **Card C-MU1's body** (below the new heading of Fix 14) still gives `momentum_factor_one`'s gate line "G3 GENERAL (every space, every f, F, c)" and "G7 needed (without it MU-1 rests on VAR or DB)". The check's G3 finding is that its class of conversions is the given form c·Bᵀ; the new heading keeps it "only as such". Left for the freeze.
5. **Section 14, objection 1**, still answers with `momentum_factor_one` and "routes 1 to 3". Objection 9 still says "(one Jacobian everywhere)" where 9 (vii) is now for affine changes. Neither is corrected by the check.
6. **Section 15, "Made stronger"** lists the deriver's (a) to (c) only. The check's three strengthenings (section 3 above) stand in the corrected sections 4, 5 and 9 (iii) and in section 15's narrowed item, but not in that list.
7. **Section 12's file hashes, its axioms line and sections 16, 17** describe the files before the fix. The state line gives the new hashes and results.
8. **Document 5's page** already gives his printed (8) with t^λ_σ at lines 136, 879 and 977. So the restoration under physics item 8 above concerns sentences of the kind the derivation's section 11 had. Only the four places of section 4 above were read on the page.

**For the author: no question.** Alarm: none.
