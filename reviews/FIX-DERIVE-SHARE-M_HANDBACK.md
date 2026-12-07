# FIX-DERIVE-SHARE-M · Hand-back

**State:** DONE, Sunday 6 December 2026, 04:57 to 05:17 PST (by `date`). The 20 corrections of `docs\collapse-minimum-step\reviews\CHECK-DERIVE-SHARE-M.md` (its section 5) are applied to `docs\collapse-minimum-step\derive\DERIVE-SHARE-M.md` in the checker's words, each with a note *(Fix N)* at its place; where the same sentence also stood at a place the check did not list, the same correction is applied there with the note *(Fix N, another place)*. Backups first: `derive\DERIVE-SHARE-M.md.before_fix` (sha256 `abd4e1e4169dc8793e0b44b8a125992094d30dc66a96d00e13ac490d424bb03b`, the text the check read) and `derive\scripts_share_m\ShareM.lean.before_fix` (sha256 `df727829f154127d83e0ca95c02c6003e988f7affe8de181aac32f17dec22eca`). Fixed derivation: sha256 `d563372fac8c2e361b1c9e99cb5cfa97854d684a8fddb540bebc25317d5873f8`, 322 lines (272 before; 111 lines new or changed). Not touched: any SPEC, any review, the derivation's scratch `derive_share_m\`, the check's `check_share_m\`, any Lean root. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`. Every Markdown file was written with the file tools. No sub-agent.

## Checks run before this hand-back

- **`derive\scripts_share_m\verify_fix.py`** (output `verify_fix_output.txt` beside it), run on the fixed file, on this hand-back and on the fixed Lean: "ALL CONFIRMED".
  - Every new text of the 20 corrections stands as many times as the places the check names: once each, except correction 3's condition on REG-A (in R5 and the REG-A row) and correction 9's reversed reader (in the (L) and MODE-LOCAL rows), twice each, the two places the check names for each.
  - No replaced text remains (an old text that is the start of its own new text is looked for after the new texts are taken out). The straw figure of correction 14 is gone; the words "the hint's mathematics" stand only inside the three notes that say what was claimed.
  - Every correction has its note; every new text from the check is found word for word in CHECK-DERIVE-SHARE-M.md.
  - The check's 12 objections (as items 17 to 28 of section 13) and its 3 items of what is not yet understood (section 9) stand word for word.
  - The brief's words in our own sentences: 0 in the fixed file, 0 in this hand-back, 0 in the two Lean docstrings the fix wrote.
  - msg_139 in full: the block quotation is lines 3 to 9 of the archive file, character for character (line 1 is the archive's header, line 2 empty). Every other quotation, of the author and of files, found at its source.
  - The Mathlib names and lines cited for SM-3b found, and every divergence theorem of that Mathlib is in its two box files.
  - The Lean: every name and signature quoted in the cards found; the check's statements carried in byte for byte; the derivation's statements and proofs unchanged byte for byte; the compiled copy is the same bytes; the compile log as below.

## Each correction: place, applied, why

| # | Place | Applied | What and why |
|---|---|---|---|
| 1 | R3 (i); also 4.2 item 1 | Yes | The displayed formula a′ − a = −⟨v, d⟩/(ω − ⟨v, k⟩) is now in Lean: the check's `share_quotient_form` (C1), carried in. |
| 2 | R3 (iv) | Yes | Only one direction is in Lean; the converse by hand is written out. |
| 3 | R5's heading; "automatic under MOM-SPLIT" in R5 and the REG-A row; also the short answer item 3, 4.3, G7, the SM-2 card | Yes, narrowed, told | SM-2 is where the hint points, with the constant (L)'s; continuity of the integral needs ∫‖p_j‖/ω_j dμ finite. |
| 4 | Section 2: INDEX, INTEG, POS rows; also the law list and the unreviewed laws by result | Yes | Used, not named. INDEX DEFINITION; INTEG HYPOTHESIS (mathematics); POS as P3. |
| 5 | 4.4's first line; R6; also the short answer item 4 | Yes, narrowed, told | SM-3 with INTEG and INDEX: the series and the distribution argument need M finite. |
| 6 | 4.4 SM-3b; R6's last clause; also the short answer item 4, section 7, the SM-3b card, objection 16 | Yes, narrowed, told | The class needs the action bound ‖a(V)V + C²D(V)‖ ≤ C·a(V); without it some reader reads a negative action (K6e). Still a whole class; the counterexample stands. |
| 7 | 4.4 SM-3b (check S13); also the SM-3b card's pseudo code | Yes | The integrand is C² times the divergence of Φ_v·D. |
| 8 | (a) 4.4, after the shared read velocities; (b) R6; (c) the short answer item 5; (d) section 11; also R7, the short answer item 4, section 6 item 1, section 9 | Yes, strengthened, told | Every mode on the causal boundary of every complete packet carries DB, with no premise on light: every one for finitely many modes (`boundary_group_db` with `whole_kept_per_read_velocity`, in Lean), almost every one for every mode measure (by hand). |
| 9 | The short answer item 5; section 5 item 4, with the parity observation after "[by hand, on MODE-LOCAL]"; the (L) and MODE-LOCAL rows; also R7, section 7, section 9 | Yes | MODE-REST is (L) on a reader with reversed axes, not L-4's text; parity in beta decay (`ATTRIBUTES_BY_SPACE_v0.1.md` line 54, item 13, read again) bears on MODE-LOCAL's second clause. |
| 10 | Section 6 item 1 | Yes, narrowed, told; the boundary class added | The one-coordinate class meets `hdb` only after a null set of modes is taken out; the premises in full. |
| 11 | Section 6 item 3; also the short answer item 7 | Yes, narrowed, told | ħ's sameness in relative motion rests on (L), an axiom; stronger for the whole only. |
| 12 | Section 6 item 4; R7's last sentence | Yes | Exact for one reader along e and for every reader across the line. |
| 13 | Section 7 (a); R10; also 4.3, objection 2, the SM-2 card | Yes, narrowed, told | The constant by (L) (AXIOM), DERIVED only between platforms; the whole number DERIVED. |
| 14 | Section 7, the comparison side and the burden sentence; also R10 and section 12 | Yes (physics item 8, as corrected) | The premise as established physics holds it: E = ħω, p = ħk from energy and momentum as generators of translations with one ħ. The straw figure is removed; the burden is on that premise, which none of the three objects carries. |
| 15 | Section 7, what would decide; also section 12 | Yes (physics item 8, as corrected) | One observer's reading decides (`db_preserved` with SM-1 (iii)). De Broglie, Compton and radiation-pressure observations exist (named from memory); none is on file. |
| 16 | Section 0, his setup; a new paragraph after it; also 4.3 and section 11's alarm check | Yes, narrowed, told | His frames are at different places; reading "every frame" at one place is this derivation's choice. The new paragraph says what the mathematics gives in his setup and at one place, and chooses no reading for him. |
| 17 | Section 12, For the author, two places | Yes | His setup first; the constant an axiom; the boundary class added. |
| 18 | Section 8: the SM-3 card's heading, SM-1's Lean list, section 12 item 4; also R6, 4.4, G2, G8, For Codex | Yes | SM-3a is proved (the check's), and carried into `ShareM.lean`; SM-3b stays owed, with the action bound. |
| 19 | 4.1 | Yes | `planck_fixes_scale` also needs ρ_E ≠ 0 (its `hD`). |
| 20 | Section 9 item 1, two places | Yes | What is not yet understood narrows, as correction 8 gives. |

Also carried in (the brief's item 5): the check's objections, as section 13 items 17 to 28, and its list of what is not yet understood, in section 9.

**One addition of the fix itself, not from the check, by hand and not yet checked** (in the INTEG row): on POS with CB-INSIDE every packet meets INTEG, since ‖d_j‖/ω_j ≤ ‖p_j‖/ω_j + a_j‖k_j‖/ω_j ≤ 2a_j/C and ∫a_j dμ = Q is finite (p_j measurable in j); the same bound ‖p_j‖/ω_j ≤ a_j/C gives REG-A's integrability. It makes the narrowing of corrections 3 and 5 smaller for packets that meet POS. The next check should read it.

## The physics item 9 list (no watering down): what was narrowed, where, why

Each narrowing is the check's; at each place the note says what was claimed, what stands and why. No derived result is lost.

1. **The constant** (corrections 3, 11, 13, 16; at R5, R10, sections 0, 4.3, 6 item 3, 7 (a), 12, objection 2 and the short answer). Claimed: the constant's sameness for every reader at a place is derived (SM-2), and SM-2 is "the hint's mathematics". Stands: the constant's sameness in relative motion is axiom (L)'s "with the same constants", DERIVED only between platforms (R2); only the whole number of every complete packet is derived in relative motion (SM-2). Why: SM-2 takes one unit for every reader as its hypothesis.
2. **SM-3b's class** (correction 6). Claimed: any action density. Stands: every action density with the lower bound ‖a(V)V + C²D(V)‖ ≤ C·a(V) (for instance a(V) ≥ C²‖D(V)‖/(C − ‖V‖)), every ψ scaled to meet it, still a whole class; the counterexample stands. Why: without the bound some reader reads a negative action (K6e).
3. **Integrability** (corrections 3, 4, 5). Claimed: SM-3 for every packet with ω_j > 0 and CB-INSIDE, and REG-A from MOM-SPLIT alone. Stands: with INTEG, a HYPOTHESIS of the mathematics, named and labelled, and INDEX, a DEFINITION; every packet of finitely many modes meets both (and, by the fix's unchecked step, every packet on POS with CB-INSIDE). Why: the series of 4.4 and the distribution argument need the vector measure finite; continuity of an integral needs integrability.
4. **The "almost every mode" class and `hdb`** (correction 10). Claimed: the one-coordinate class carries DB for `least_step_motion_on_db`. Stands: it meets `hdb`, which asks every mode, only after the null set of modes off DB is taken out of the packet; an almost-everywhere form of `hdb` is not in Lean. Why: `hdb` asks every mode.
5. **His setup** (correction 16). Claimed: his frame is an observer on a platform or in uniform motion at a place. Stands: his frames are at different places; the reading at one place is this derivation's choice, not his setup. Why: the archive's context of msg_139.

**Strengthened, told** (correction 8): every mode on the causal boundary of every complete packet carries DB and SHARE-M, with no premise on light (O-LIGHT and L4 not used): every one for finitely many modes, shared read velocities included (in Lean), almost every one for every mode measure (by hand).

## The cards, as corrected

- **SM-1, SHARE-M in relative motion at a place.** PROVED, GENERAL. `share_split_identity`, `share_one_motion_iff`, `reader_freq_pos`, `every_reader_nonneg_iff_inside`, `share_every_motion_iff`, `db_preserved`; and the check's `share_quotient_form` (C1, the displayed formula) and `boundary_group_db` (C3, the boundary groups).
- **SM-2, the whole number.** PROVED, GENERAL. `whole_action_same`, `whole_action_same_ball`, `whole_action_two_readers`; `hwhole` is A1 in every reader's units with the one unit `h` for every reader, the constant's sameness by (L) (AXIOM), a hypothesis and not the conclusion; `hc` is REG-A.
- **SM-3a, the finite case.** PROVED, GENERAL (any finite family, any real inner-product space): the check's `whole_kept_per_read_velocity` (C6), with `partial_fractions_zero` (C4), `partial_fractions_grouped` (C5) and `ker_inner_ne_top`, carried in. To the library by the Lean writer.
- **SM-3b, the counterexample with more than one distance coordinate.** OWED, not in Lean. What blocks it is size, not the mathematics: Mathlib states its divergence theorem only in box coordinates (`integral_divergence_of_hasFDerivAt_off_countable` on boxes in `Fin (n + 1) → ℝ`, `DivergenceTheorem.lean:267`, with its `_of_equiv` form at `:314`; `integral2_divergence_prod_of_hasFDerivAt` on rectangles in `ℝ × ℝ`, `:551`; the box-integral form in `BoxIntegral\DivergenceTheorem.lean:262`). The card needs its statement in those coordinates, the derivative of Φ_v·D, and the action bound.
- **The equivalence with zero divergence for every mode measure.** By hand; its Lean is not owed unless a document claims the measure form.
- **Witnesses** (the check's, carried in; WITNESS, they carry no result): C2 `c2_least_step_motion_on_db_nonempty` (with `P41`, `p41_pass`, `boosted41`), C7 `c7_db_iff_rest_hyp`, `c7_whole_hyp`. Listed to the author under G8: they use the values 3/5, 5/4, 1 and 2 only to show hypothesis sets not empty.
- Gate G8 after the fix: N = 3 (unchanged: C1 and C3 belong to SM-1's card, C4 to C6 are SM-3a), S = 0, W = 0, T = 0; witnesses 3.

## The Lean result

- `derive\scripts_share_m\ShareM.lean` (sha256 `2fcfa18790d5d63c48f08ee1c773f09947045b7a4ab9bd3aa54d53d032a20be0`, 79 632 bytes): the derivation's file, its statements and proofs unchanged byte for byte, one docstring paragraph added; three Mathlib imports added at the head, as the check's file has them; then the check's statements from `LEAN\patterns_codex2\check_share_m\CheckShareM.lean` (namespace `MinimumScale.MS.StepObs.ShareM.Check`), byte for byte from its namespace to the end, under a docstring that says where they come from. Built by `build_fix_lean.py` (sha256 `bcfc317e3e821b5ac6d7e5ab7c87c0f28fbef854cbdb24892d367e2becc97bd7`), which asserts that only the two docstrings change.
- The copy `LEAN\patterns_codex2\fix_share_m\ShareM_fix.lean` (the same bytes), compiled with `lake -d LEAN\patterns env lean ShareM_fix.lean` in that folder: **exit 0, no error, no `sorry`**; three warnings, each a deprecation (`if_pos`, `if_neg` inside the proof of `whole_kept_per_read_velocity`, as the check found).
- `#print axioms`: **60 lines (39 base, 12 derivation, 9 check), every one `[propext, Classical.choice, Quot.sound]`**: standard axioms only. Log: `compile_fix.log`, copied as `derive\scripts_share_m\ShareM_fix_compile.log` (sha256 `8af27fe9ba644f6e6ff0c5d5aa0339462594332e74ba15b8b8ad798235b426b2`).
- One Mathlib identifier inside the check's carried code (the name of Mathlib's measure that gives each point one unit, used for `P41`) contains a word of the brief's list; it is Mathlib's name, not ours, and is unchanged.

## For the author

The check's sentence (CHECK-DERIVE-SHARE-M section 8), word for word:

Nothing is asked. Told: (i) in your own setup of msg_139 (observer B at the photon's position and the far observer, at different places), every mode's action is the same number for observers on platforms, derived; (ii) for observers moving at one place, with Planck's constant the same in every observer's units (axiom (L)), the whole action of every complete packet is the same for every observer, and each mode's exactly when its momentum is its action times its wave vector; (iii) new in this check: that relation is derived for every mode of light of every complete packet, with no premise on light; (iv) narrowed, with reasons: section 5's last paragraph.

On physics item 8, as corrected: established physics does derive p = ħk for each mode, from its premise that energy and momentum are the generators of translations with one ħ, so the burden is on that premise, which none of the three objects carries; one observer's reading of a mode's momentum, wave vector, energy and frequency decides, and such observations exist (de Broglie, Compton), but none is on file.

Listed to you under the proof gate: the three witnesses above (they carry no result), and the fix's one unchecked addition (INTEG from POS).

## Files

- `docs\collapse-minimum-step\derive\DERIVE-SHARE-M.md` (fixed) and `DERIVE-SHARE-M.md.before_fix`.
- `docs\collapse-minimum-step\derive\scripts_share_m\`: `ShareM.lean` (fixed), `ShareM.lean.before_fix`, `build_fix_lean.py`, `ShareM_fix_compile.log`, `verify_fix.py`, `verify_fix_output.txt`.
- `LEAN\patterns_codex2\fix_share_m\`: `ShareM_fix.lean`, `compile_fix.log`.
- sha256: `verify_fix.py` `4bd43967faa4fbd9ef917263bcd3690a6f674a5e821ad3b9f56778be01c474b5`; `verify_fix_output.txt` `3bd3ac6086c3cc291bb5fa91c1380aeef42ac57aafa846e060610e21b25ea569` (239 checks, each OK, "ALL CONFIRMED"; run again after this line was written, same bytes).
