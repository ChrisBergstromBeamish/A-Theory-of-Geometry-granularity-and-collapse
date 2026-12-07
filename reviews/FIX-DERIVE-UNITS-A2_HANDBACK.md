# FIX-DERIVE-UNITS-A2 · hand-back

**State:** DONE, Sunday 6 December 2026, 01:54 to 02:15 PST (by `date`). Model opus.

**Files.**
- Derivation, corrected: `T\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md` (294 lines, 57 117 bytes before; 310 lines, about 96 500 bytes after).
- Backups, made first, each byte-identical (checked with `cmp`): `DERIVE-UNITS-A2.md.before_fix`; `scripts\DeriveUnitsA2Scratch.lean.before_fix`; `scripts\compile.log.before_fix`.
- Scratch Lean, changed: `T\docs\units-distance-velocity\derive\scripts\DeriveUnitsA2Scratch.lean` (12 statements before, 16 after); its compiled copy and log in `LEAN\patterns_codex2\fix_derive_units_a2\` (the copy is byte-identical to the file in `scripts\`; the log is copied to `scripts\compile.log`).
- The fix's text check: `T\reviews\FIX-DERIVE-UNITS-A2_work\fix_units_a2_text_check.py`, output `fix_units_a2_text_check_output.txt`.
- Check applied: `T\docs\units-distance-velocity\reviews\CHECK-DERIVE-UNITS-A2.md` (not edited). C3 cited by `T\docs\attr-amount-of-energy\reviews\CHECK-C3-8F.md` and `invariant_signed_dichotomy` (`LEAN\patterns_codex2\check_c3_8f\CheckC38f.lean`), both read, not edited.
- Not edited: DERIVE-ENERGY-C3 (FIX-C3-8F has it), any check, any SPEC, any published page, any Lean root. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.

## 1. Each correction and its place

Every place carries a note *[Fix CU-n: what changed. Why: …]*.

| # | Places in DERIVE-UNITS-A2 | Applied |
|---|---|---|
| CU-1 | section 0 item 1; step 2's converse sentence; scratch `energy_factor_from_action` | RATE named; one nonzero action, Planck's included; the converse without RATE false as written (check K1c, `rate_needed`) |
| CU-2 | step 2, after "…equivalent to it." | his next sentence of msg_139, and which reading is derived |
| CU-3 | step 4; new row CARRIER; BRIDGE row; (W2), (W3), (W4), (N2); unreviewed-laws line; section 0 item 6; card U-1 (iv) | the bridge's (iii) for still arrangements; at every moment `carrier_at_place`, IMPORT CS-P11, reduced |
| CU-4 | new row CLOCK-PROBE; step 6b (both sentences); section 0 item 3; step 8's clock sentence; D1; unreviewed-laws line | the clock reading tied to CLOCK-PROBE; "against a clock of the same make at A's place" |
| CU-5 | step 7 (the sentence replaced); new row A3.3, A3.4 (momentum); unreviewed-laws line | A3.3 and A3.4's momentum clause shown on every member (check K3c) |
| CU-6 | section 0 item 6 | the energy and period channels of a pure mode; the length channel's extra ratio |
| CU-7 | step 10 (S2) and its conditional line; section 0 item 7; unreviewed-laws line | X-m added; the ratio for ν_G not the same written out |
| CU-8 | step 10 heading; (S3); section 0 item 7; D6; section 6's summary of (S3) | "not decided by the whole's motion, and can fail", with C3's scope in CHECK-C3-8F's exact form |
| CU-9 | C3 row; unreviewed-laws line; the header's "UNCHECKED, cited as such"; n7 | C3 checked (CHECK-DERIVE-ENERGY-C3 and CHECK-C3-8F, both AGREE AFTER CORRECTION); CARRIED and INV-STORE named |
| CU-10 | K-6's exact text; section 0 item 8; R1 | the exact pointwise and connected-set class, and the second printed sentence |
| CU-11 | new K-8; new R1b; law list (P5) | Document 11's P5, [own], 3.3 (iii), 3.7 (i), the two index pages' 3.7 line |
| CU-12 | (U2); R2 | the alarm in the checker's words; "No conflict between places; in motion, the alarm above" |
| CU-13 | section 6, GR3 | the energy form and the clock form told apart |
| CU-14 | card U-1R (d), (a′), (c′), pseudo code, Scratch list; G7; G8; 6c's second bullet; step 7; (S4); section 0 item 3; scratch section (F) | the counterexample in every real normed space; the pointwise and connected-set conjuncts |
| CU-15 | section 9, n8 and n9 | added |

Also from the check: its section 15 is now the derivation's own list of unfounded objections (section 10, items 1 to 14); its section 13 is section 9's n8, n9 (n1 to n7 stand, n7 with CU-9's label); the narrowings list is in section 10 ("Watering down"); G10 names the check; section 11 lists the files; a Fix paragraph follows the State line.

**Where the fix's words differ from the checker's, and why.**
1. **CU-8 and CU-9: C3's scope in the exact form of CHECK-C3-8F**, as the brief asks. "With every entry positive, or with every negative entry on the centre's clock" is written as the two instances of the dichotomy: the stores' own invariants decide unless a positive entry and a negative entry both ride off the centre's clock (`invariant_signed_dichotomy`). "On C3-X every store off the centre's clock breaks it" carries −2 ≤ δᵢ ≤ 1 and nonzero energy; without them CHECK-C3-8F finds it false as worded (`bound_needed`, `zero_store_keeps`). "Not yet independently checked" for C3's fixer's additions became "checked by CHECK-C3-8F, AGREE AFTER CORRECTION". The (S3) note says that C3's fixer's sentence "Where a negative entry rides off the centre's clock, the invariants can all hold while GR3 fails" is false as written in general (CHECK-C3-8F, C8F-4), and that it is not used.
2. **CU-11.** The hypothesis table's cell is quoted as printed: the column "Without it" holds "(a) no own reading to compare between places". The check writes "Without it: no own reading to compare between places". The check's "(n4)" in its 5.2 is written n9, where its own section 13 and CU-15 put that item (the derivation's n4 is another item).
3. **CU-15.** "Not computed in the derivation or here" is written "Not computed in the derivation or in its check".
4. **CU-7.** The clause that followed the old words (": between places of different projected tide, and between orientations at a place") now stands after the new words as "With ν_G the same, it fails between places of different projected tide, and between orientations at a place".
5. **Objection 10.** Its last sentence's verb is on the word list. It is written "Step 7 does not stop holding under it."
6. **Words only, in the derivation's own text, at five places.** These are the heading of section 5's first paragraph, three verbs in (U2), a noun in (D2), the G2 heading in section 7, and a phrase of the card's pseudo code. Each is marked. The mathematics is unchanged.

## 2. Rule 9: the list

**Narrowings (each place says what was claimed, what now stands and why).**
- **CU-3.** Claimed: the sizes convert by `bridge_between_two_places` (iii) for every arrangement at a moment.
  - Now: (iii) holds for an arrangement every part of which is still. At every moment of an arrangement that changes, the carrier is `carrier_at_place` (Document 6, 3.3 (ii), (vii)), for places with 0 < f(q) ≤ f(p), on special relativity at a place (IMPORT CS-P11, reduced).
  - Why: the bridge's own docstring limits (iii) to still arrangements.
- **CU-7.** Claimed: on the K_G Form with λ_G ≠ 0, ONE-RATE fails exactly where λ_G·(h_e(x) − h_e(y)) ≠ 0.
  - Now: the same, with ν_G the same number in the own units at the places compared (X-m, NOT FIXED) as a further condition. For ν_G not the same, the ratio is (ν_G(x)/ν_G(y))·√(F_G(x)/F_G(y)).
  - Why: check K7b; `kg_ratio_iff`.
- **CU-8.** Claimed: ONE-RATE "stops holding" store by store in motion, with C3 cited as UNCHECKED.
  - Now: the whole's motion does not decide it, and it can fail. The stores' own invariants decide it unless a positive entry and a negative entry both ride off the centre's clock. Where both do, as in (7c), every invariant can hold while GR3 fails, and a single store's own momentum or its laboratory phase rate decides.
  - Why: C3's own (6d) shows GR3 store by store where every entry is positive and each store keeps its own invariant. CHECK-C3-8F gives the exact scope.

**Hypotheses named, not narrowings of anything proved (listed so that they can be seen).**
- CU-1: RATE, already in step 2.
- CU-4: CLOCK-PROBE, for the clock form only. Without it f_k is make k's energy rate, not a clock's rate.
- CU-13: the clock form of GR3 rests on CLOCK-PROBE and step 8's premises.
- CU-6: the channel class that (N1) already carried.

**Strengthened or widened.**
- CU-1: the converse needs only one nonzero action.
- CU-5: step 7 now shows A3.3 and A3.4's momentum clause.
- CU-10: the finding's class on Document 6 is wider, pointwise.
- CU-14: the counterexample holds in every real normed space of places, and the pointwise and connected-set conjuncts are added.
- CU-8's D6: what decides is wider (every one-signed whole; a store's own pair gives its clock whenever eᵢ ≠ 0).

**Nothing proved is removed.**
- `balance_for_every_ratio` (on a path) stays proved.
- The earlier form of `energy_factor_from_action` (every action kept) is an instance of the new one (E = 1, Δτ = f).
- No result of the derivation is dropped.

**Unreviewed laws and imports that the changed statements rest on.**
- CS-P11 (IMPORT, reduced; `carrier_at_place`).
- CLOCK-PROBE (DEFINITION).
- X-m and λ_G ≠ 0 (NOT FIXED).
- The K_G Form (UNTRACED).
- C3's γ-STORE (UNTRACED), VAR (IMPORT) and CARRIED (HYPOTHESIS).
- C3's INV-STORE (A3-M for each store, UNTRACED) and H-SA5 (A3-M, UNTRACED).
- For the alarm: the split of (L) into A-1 to A-3 (UNTRACED).

## 3. The Lean result

- **Changed by a correction.**
  - CU-1: `energy_factor_from_action` now takes one nonzero action, with `hE : E ≠ 0` and `hτ : Δτ ≠ 0`.
  - CU-14: section (F) is added, with the checker's statements and proofs (Mathlib only). It holds `entry_log_ratio_hasFDerivAt`, `same_holding_iff_ratio_stationary` (a′), `same_holding_on_connected_iff` (c′) and `balance_for_every_ratio_anySpace` (d).
- **Command,** run in `LEAN\patterns_codex2\fix_derive_units_a2\`: `lake -d LEAN\gemini env lean DeriveUnitsA2Scratch.lean`.
- **Result.** Exit 0. Six deprecation warnings (`ContinuousLinearMap.smul_apply`, `sub_apply`, `add_apply`, `coe_smul'`). No error and no `sorry`.
- **`#print axioms`:** each of the 16 statements gives `[propext, Classical.choice, Quot.sound]`. They are:
  - `action_same_in_A_units`, `energy_factor_from_action`;
  - `log_entry_ratio_hasDerivAt`, `log_entry_ratio_eq`;
  - `make_ratio_eq_work_difference`, `one_rate_iff_work_difference_integral_zero`, `make_ratio_along_path`;
  - `balance_for_every_ratio`, `ratio_of_built_probe`;
  - `mode_frequency_ratio`, `mode_ratio_same_iff`;
  - `anchor_time_energy_in_A`;
  - `entry_log_ratio_hasFDerivAt`, `same_holding_iff_ratio_stationary`, `same_holding_on_connected_iff`, `balance_for_every_ratio_anySpace`.
- **Gate.** G8: N = 1 general (U-1R), S = 0, W = 0, T = 0. CU-14 widens U-1R's conjuncts and adds no proof.

## 4. The text check

`fix_units_a2_text_check.py` (`python -I -B -X utf8`) gives **ALL CHECKS PASS (95)**:
- **N:** every new text appears as often as the places it was ordered for (once each; the CU-10 short class twice, in section 0 item 8 and R1; the reading-U line twice; msg_611's sentence three times, once from before).
- **O:** no replaced text remains outside the fix notes, and no "UNCHECKED".
- **W:** no listed word appears outside the author's quotations and code spans. Working-rule names ("rule 9") are allowed.
- **Q:** the author's eight quotations in and near the changed text are word for word in the archive, msg_611's included. Every other quotation near a marker is in a named source, with three exceptions:
  - one abbreviated quote, with "…", of the derivation's own old text, inside a fix note;
  - two stretches of prose between quotation marks that the pairing script mispairs.
- **P:** the printed texts of Document 6, Document 11, the two index pages, the axioms page and CLOCKSTEP match the local copies.
- **L:** the compile log is as in section 3.

The project's `check_words.py` gives 9 hits, each the working rule's name "rule 9".

## 5. For the author

**The result, at full strength.**
- The conservation laws with the standing-wave axiom do not make clocks of different makes keep one rate from place to place. This is shown by a whole class. For every arrangement, every make, and every positive ratio ρ with a derivative, in every real normed space of places, a probe of rest amount ρ·μ meets A3.1 to A3.4 and the standing-wave axiom exactly.
- Two makes keep their ratio between two places exactly when the integral of the difference of their holding forces per unit rest amount, along a path between them, is zero. So general relativity's GR3 between places is the same statement as "equal holding force per unit rest amount for every make", and the conservation laws give neither. The burden is on GR3.
- Each observer's units convert into another's by f, γ and the bridge alone exactly where ONE-RATE holds. Where it does not, one extra factor d_O = exp(−∫(w_v − w_inst)·dr/C²) enters, while s, C and every speed as a fraction of C stay the same.

**Two findings on published work, for your next release. Nothing published is changed.**
1. **Document 6, 3.1 (ii).**
   - Its carrier, `probeEntry`, takes one rest amount for every place.
   - The exact statement: at a place, every body whose rest amount, read in the own units, does not change there needs the same holding force per unit rest amount. On a connected open set, exactly the bodies whose rest amount is the same at every place of it do. For the make that fixes the own units this holds by definition; for every other make it holds on ONE-RATE.
   - Held bodies of different make test ONE-RATE's gradient, not A3.2.
   - The full text to set beside it is K-6 of the derivation.
2. **Document 11's P5, [own], 3.3 (iii) and 3.7 (i), and the 3.7 line of the two index pages.** This is the checker's finding, not yet independently checked.
   - "Own units: a clock, ruler or quantum of a given make reads the same own value at every place" is labelled DEFINITION (SA-4).
   - It is a definition for the make that fixes B's own units. For every other make B carries, it is the premise ONE-RATE, which the conservation laws do not give.
   - SA-4 as published does not state it.
   - The printed words are in K-8.

**msg_610, an alarm under reading U only.**
- **Reading U:** what a clock and a ruler made of light show is not carried to every clock and ruler. Under it, the line you answered is about frames in relative motion at one event. There conservation does not forbid the same scale for every make, and (L)'s clause A-2 requires it. Your sentence "Requiring this would violate conservation mass energy" then stands against the split of (L) into clauses, which is UNTRACED. The mathematics does not decide it. Between places, your sentence holds exactly where some Form's constants depend on the place (λ_G ≠ 0 or X-m, both NOT FIXED).
- **Reading C:** the change acts at once, and light does not carry it. Nothing here bears on it.
- **On file, beside both readings:** the session restated msg_610 in the at-once reading, and your msg_611 answered: "If that is correct, then the answer to all three of them is yes."
- Neither reading is chosen, and your words are given no new meaning.
