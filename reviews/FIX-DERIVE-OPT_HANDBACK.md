# FIX-DERIVE-OPT · hand-back: CHECK-DERIVE-OPT's 22 corrections applied to `object-granularity` a5 (DERIVE-OPT)

**State:** DONE. Sunday 6 December 2026, work 03:00 to 03:19 PST (by `date`). Read: PHYSICS_RULES 7 to 14, PROOF_GATE whole, CHECK-DERIVE-OPT whole (with its `CheckAdditions.lean.part`, `quote_check.py` and its output), DERIVE-OPT whole, its scratch Lean by declaration and docstring, DERIVE-GRAIN-PREMISE 4.9 and its header, msg_865, msg_917 and msg_919 in the archive, the registry's entry 2.2, the two file sources of C17 and C18. Every search stayed inside the named folders.

**Files.**
- The derivation: `docs\object-granularity\derive\DERIVE-OPT.md` (SHA-256 `79704bc5…efe0c`, 500 lines). Before this round: `DERIVE-OPT.md.before_fix` (`9fab8e1d…6e1a`).
- C7's second file: `docs\object-granularity\derive\DERIVE-GRAIN-PREMISE.md`, one sentence appended to 4.9 (`d1607cf4…1b28`). Before: `DERIVE-GRAIN-PREMISE.md.before_fix_opt` (`c6672cfb…fca9`).
- The scratch Lean: `LEAN\patterns_codex2\derive_opt\DeriveOpt.lean` (`c990b8b1…ac1d`, 823 lines), with the same text in `derive\scripts_opt\DeriveOpt.lean`. Before: `DeriveOpt.lean.before_fix` in both places (`24aeef8f…ad1a`).
- The compiled copy: `LEAN\patterns_codex2\fix_derive_opt\DeriveOpt.lean` with `compile_fix.log`.
- Work folder: `theory_repo\reviews\FIX-DERIVE-OPT_work\`. It holds `corrections.py` (the rows), `apply_fix.py`, `rows.json`, `check_fix.py` with `check_fix_output.txt`, `build_lean.py` with its output, `lean_result.txt`, `compile_fix.log` and `project_tools_output.txt`. Run each script as `python -I -B -X utf8 <name>`.
- Not changed: the SPEC, the object files, the registry, the axioms files, every Lean root. No `lake build`. Nothing was written in `patterns`, `patterns_codex` or `gemini`.

---

## 1. Each correction and its place

Every correction is in the checker's words, with a note at its place (*Fix Cn*; *Narrowed, Fix Cn* where a result is weakened). An "F" row is an edit that follows from a correction, as the brief asks: TRIP-WHOLE named wherever NF is used, and the cards and definitions restated. In all, 88 edits.

| Correction | Places in DERIVE-OPT (section) |
|---|---|
| C1 | 2.3, first bullet (𝒜_a only on data tying `values` to 𝒲_a ∩ T_a and `cycles` to {J_a(w)}); 2.3, after `passes_iff_admitted` (the step waits on TRIP-DOMAIN) |
| C2 | 2.5 (the place of an option is its configuration, N wholes); 3, "they are one set" |
| C3 | 3, second bullet: the exact class (`region_odds_agree_iff`) and the general counterexample (`removed_yet_agree`). Also 0 item 3 (F). Objection 12 does not cite the old sentence, so it is unchanged, as C3 allows |
| C4 | 3, "what decides": the option is D-2's; (a) with FIBRE-ASSEMBLY is one instance |
| C5 | 3 (iii); 0 item 3; 8, the momentum row; 11, the FILTER-ODDS-G row; 15, "shown"; 18 item 12. Also F: the REFINE row in 10; OPT-1's gate; 14 G6 |
| C6 | 0 item 4 (two places); 4.1: the statement's label and words, the derivation, non-emptiness, "What NF says", the label; 10, the TRIP-WHOLE row; 11; 15 "shown" and item 9; 16 objection 6; 17. Also F: 4.1 step (4) "On TRIP-WHOLE"; 4.1 "NF's filter (on TRIP-WHOLE)"; 4.2; 10, ADD-READ row and unreviewed laws; 17; 18 item 1 |
| C7 | DERIVE-GRAIN-PREMISE 4.9 (line 153): the appended sentence, with msg_865 in full; DERIVE-OPT 4.1's label names the same open item |
| C8 | covered by C6's non-emptiness addition (`packet_action_parts_differ`), noted there |
| C9 | 0 item 7 (two places); 6, "What this gives for NEAREST". Also F: 8, the LeastStep row; 12, P5; 13, OPT-2 in words; 16 objection 4 |
| C10 | 0 item 8 (two places); 7, the mismatch paragraph; 7, end of "Card C6, general form"; 15 item 5 |
| C11 | 0 item 9; 8, the rows for `Decay.Candidate`, `ConservationAxiom`, DERIVE-C2 and FREEZE-GEO-DEFS; 18 item 8. Also F: 18 item 14 (CHECK-DERIVE-OPT section 11, item 2) |
| C12 | 2.7 (C-DOMAIN named; c1 as it stands) |
| C13 | 2.3, the empty outcome (`COUNT-FORM` at the step; `Candidate.occupied`). Also F: 16 objection 7 |
| C14 | 12, P1. Also F: 16 objection 2 |
| C15 | 12, P2: the premise, where it stops holding, the observation |
| C16 | 12, P3 withdrawn |
| C17 | 12, P4 |
| C18 | 12, P5: the SPEC's E2 observation |
| C19 | 13, OPT-3 in words; 14, G8. Also F: 0 item 10 (N = 4); 13, OPT-1's second statement and OPT-3 as an equivalence; 19 |
| C20 | 4.1: msg_919's quoted line labelled as the assistant's |
| C21 | 20: the item asking for a yes is replaced by the check's told-not-asked text. msg_865 is quoted in full (section 6 below). The "Searched:" and "Catalog:" lines are kept, and the check's search is added |
| C22 | 10, FIN-PART row: DEFINITION, a choice of bins. Also F: 7, "each bin has the part's action" |

**Other edits.**
- The State line, and a "Fix round" paragraph after it.
- Section 13: the compile line; the ten definitions restated; the checker's statements listed by name and file.
- Section 15: items 10 and 11, from the check's section 7.
- Section 16: objections 15 to 18, from the check's section 6.
- Section 20: the narrowed and strengthened lists.

**Two quotations made exact.** These are corrections beyond the 22, found by the quotation check that the brief asks for:
- 2.4: "All possible paths" (msg_935) becomes the author's "all possible paths". He wrote it in lower case.
- 4.1: the msg_865 excerpt keeps the archive's double space before its words ‘can exist’.

## 2. Narrowed (PHYSICS_RULES item 9): what was weakened, where, and why

Each is also written at its place and in DERIVE-OPT section 20. No narrowing assumes a premise of general relativity.

1. **NF's label.**
   - Where: 0 item 4; 4.1; 10; 11; 15; 16; 17.
   - Claimed: NF DERIVED from the standing-wave axiom with c2 and c5.
   - Stands: NF is the registry's clause (‘just is’) on TRIP-WHOLE, and its formal reading is UNTRACED.
   - Why: the derivation's step (4) took TRIP-WHOLE without naming it. A TRIP-DOMAIN under which each part's waves make their own trips meets the axiom, c2 and c5, and reads verdicts on parts of one space (`packet_action_parts_differ`). Which waves make trips is TRIP-DOMAIN (EP-12). For bands of modes, it is DERIVE-GRAIN-PREMISE 4.9's open question.
   - The clause keeps its full standing as the author's entry.
2. **FILTER-ODDS-G.**
   - Where: 0 item 3; 3 (iii); 8; 11; 15; 18 item 12.
   - Claimed: DERIVED for every finite refinement.
   - Stands: its pass-share half is DERIVED for every finite refinement, with REFINE. Momentum's phase-made share (a continuum) and the history half stay UNTRACED, as they were before this derivation.
   - Why: the history half is not touched, and momentum's share is made by a continuum of phases.
3. **"The admission removes no passing successor."**
   - Where: 0 item 7; 6; 8; 12 P5; 13 OPT-2; 16.
   - Stands: the whole-turn test on readings diagonal in the modes removes no passing successor of a packet admitted on them.
   - Why: that is the only test `admission_keeps_pass` carries.
4. **P3 and P4** (section 12).
   - P3 is withdrawn as a straw figure. The textbook's admissible values are invariants, stated in no frame.
   - P4's "stops holding" is withdrawn. The filter reads no clock rate, so it neither rests on the premise nor shows where it stops.

**Strengthened** (from the check):
- the exact class of agreement, `region_odds_agree_iff`;
- OPT-3 as an equivalence;
- C3's bins carry every part's action;
- NF's non-emptiness at the level of states;
- NEAREST's finding with both models.

## 3. The cards and the ten definitions, as corrected

**Definitions** (Lean text in 2.6 unchanged; restated in section 13):
- **D-1 `admitted` (𝒜_i):** the states that are values and whose every registered cycle is a whole turn. It is the compact line's 𝒜_a only on data with values 𝒲_a ∩ T_a and cycles {J_a(w)}. That cycles part is TRIP-WHOLE, and the tie is not written.
- **D-2 `Options`:** a label with its outcome (any number of wholes, each a history on every block) and the wave's part.
- **D-3 `ofEvent`:** the options of a wave, at its event.
- **D-4 `Occupied`:** the part is not zero. This is not `Candidate.occupied`.
- **D-5 `Passes`:** every whole is `Whole`.
- **D-6 `passes`:** passes(o) ⟺ Passes(outcome(o)). It stands as written (`passes_iff_admitted`).
- **D-7 `OnDice`:** passes and occupied. DERIVE-C2's "occupies" is D-7.
- **D-8 `wholePlace`:** an option's place is its configuration, the places of its N wholes.
- **D-9 `regionOf` with `passShare`:** a region of configurations, never a new option.
- **D-10 `partAt`, `actionAt`, `RegionActionOf`:** how the profile changes with the measure is not yet understood.

**Cards.** G8: N = 4, S = 0, W = 0, T = 0, with section 3 now adopting C3's exact class.
- **OPT-1.** `region_filtered_odds`, with its second statement `region_odds_agree_iff` (the checker's; its member class is `removed_yet_agree`). It derives FILTER-ODDS-G's pass-share half.
- **OPT-2.** `admission_keeps_pass` with `reading_translate`. It covers the whole-turn test on readings diagonal in the modes. Both LEAST-STEP-2 models meet the definitions; they are SPECIFIC and on file.
- **OPT-3.** `regionAction_of_option_regions` with its core `action_of_restriction`. It is an equivalence by `option_regions_iff_volume_half`, so all of REGION-ACTION's physics stays in the volume half (UNTRACED).

**NF has no Lean statement.** It holds on TRIP-WHOLE, the registry's, and TRIP-WHOLE is named as its premise on every line that names NF (check 4).

## 4. Lean

- **The checker's nine statements are carried in unchanged.** They sit in the scratch's section `CheckDeriveOpt`: `region_odds_agree_iff`, `removed_yet_agree`, `partAction_sum`, `packet_action_parts_differ`, `regionActionOf_iff_volume_half`, `option_regions_iff_volume_half`, `bin_of_action`, `fin_part_satisfiable`, `passes_not_empty`. They are cited by name and file (CHECK-DERIVE-OPT, `CheckDeriveOpt.lean`).
- **Four docstrings follow the corrections:** the header, `admission_keeps_pass`, `regionAction_of_option_regions` and `regionAction_bins`. The code with comments removed is identical to the checker's `CheckDeriveOpt.lean` (`build_lean.py`), so no statement or proof changed.
- **The compiled copy:** `lake -d LEAN\patterns env lean DeriveOpt.lean`, run in `fix_derive_opt\`, gives exit 0, no error and no `sorry`. All 30 `#print axioms` (the derivation's 21 and the checker's 9) show `propext`, `Classical.choice` and `Quot.sound` only.
- **Four deprecation warnings,** all in the checker's proofs as carried: `push_neg`, `if_true` twice, `if_pos`.

## 5. Checks (`check_fix.py`: ALL PASS, 134 checks)

- **Replay:** the backups with the 88 rows applied equal the live files.
- **Every new text appears exactly once,** and no replaced text remains.
- **Every correction C1 to C22 has a note at its place.**
- **Every line that names NF also names TRIP-WHOLE.**
- **Listed words: none in the new texts.**
  - The only hits are three uses of the checker's Lean term for a structure's component (C1, C11, C13), kept in his words. None is a physical term.
  - The project's `check_words.py` gives the same one hit as before the round: `Fin y.count` in 2.6's code block. Lean names went from 17 to 24, all `count` or `rule` inside identifiers such as `COUNT-FORM`, `y.count` and `PHYSICS_RULES`.
  - DERIVE-GRAIN-PREMISE: no hit before or after.
- **Quotations:**
  - Every quotation of the author in DERIVE-OPT, and both in the new sentence of DERIVE-GRAIN-PREMISE, is found exactly as written in the archive, in the message its line cites.
  - The project's `check_quotations.py` reports 21 not found (19 before). Every one is a quotation of a file, the registry, an objection or a catalog query, none of them his words.

## 6. For the author

**What an option is, and when the filter passes it.**
- **What an option is.** An option of a collapse is one label of the collapse's event, together with two things:
  - what the collapse would leave there, its outcome: a family of wholes, any number of them, each a history on every block of the Geometry (the external block on M³ + M¹ and one block per internal space), past, present and future;
  - the collapsing wave's part there.
- **Why it is the outcome that Granularity removes.** Granularity's test reads a state on a block. So what it removes is an outcome, never a bare label and never a set of places. An option's places are read from its outcome, one per whole.
- **When the filter passes it.** An option passes exactly when every whole it leaves is, at every frame of its own history, admitted on every block: its state there is an allowed value, every registered cycle of it is a whole turn of the unit s = ħ, every reading is admitted, and the domain test holds. That is the standing-wave axiom applied to what the collapse leaves: only standing waves exist.
- **The same verdict for every observer.** The verdict reads actions only, the same number for every observer on a platform and in motion. It needs no shared clock and no clock rate.
- **What the dice can land on.** The options passed to the collapse are those that pass. The faces the dice can land on are those that pass and that the wave occupies. With the three chance premises, positive odds hold exactly there.
- **The empty outcome.** It passes Granularity vacuously, and conservation of the complete amount removes it (A3.1, on `COUNT-FORM`).
- **A region of places.** It is a set of options, and its odds are the sum of their filtered odds. Odds taken with no filter agree with these exactly on the class `region_odds_agree_iff` states. A removed occupied option is needed for them to differ, and is not enough.
- **Whole spaces.** On TRIP-WHOLE, the second clause of the author's entry 2.2, every verdict reads whole spaces.

**Told, not asked (nothing waits on an answer).** In the check's section 9 words, with msg_865 quoted in full from the archive:

> Your entry 2.2 reads "It acts as finely as granularity allows: no finer than an internal space." Its second clause can be written on Granularity's test as: on each internal space the only cycle tested is the turn of the whole state of that space, or, under the joint reading, the joint return of all spaces. With it, every verdict reads whole spaces, and a test of a part of one space alone is excluded; a Granularity that tested each part alone would remove more options. Without it, the standing-wave axiom and the Geometry's frozen definitions also allow a choice under which each part's waves make their own trips, and then verdicts are read on parts of one space. Which waves make trips is TRIP-DOMAIN, not yet understood. To the assistant's question, "The domain: is the test applied to the whole wave, or to each mode separately?", your words of 30 November (msg_865), in full, were: "The science can tell us, but we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future. There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave)  can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea." The mathematics does not derive the clause from the axiom and the frozen definitions; it stays your registry entry as you wrote it, and nothing is written into it.

**Why msg_865 is quoted in full.** The check quoted only "The science can tell us". Alone, those words would drop "we need a standing wave in all internal dimensions" and "we need to allow for this idea", which change what the answer says. So the full answer is quoted, both in DERIVE-OPT section 20 and in DERIVE-GRAIN-PREMISE 4.9.

**Unreviewed laws and imports these results rest on.**
- TRIP-WHOLE: the registry's, with its formal reading UNTRACED.
- UNTRACED: REFINE; FILTER-ODDS's premises (REGION-ACTION and the three chance premises); the volume half; `COUNT-FORM`; FIBRE-ASSEMBLY; SUCC-OPT; A3 (MS); A4 (MS); C-DOMAIN; PRODUCT-RETURN.
- IMPORT: P1 and P2, on the comparison side only.

## 7. For the controller

1. **C7 changed a second file,** DERIVE-GRAIN-PREMISE 4.9: one sentence appended, with a backup. Its other text is unchanged.
2. **`region_odds_agree_iff` joins OPT-1 at T3,** with `removed_yet_agree` as its member class. Both are pure mathematics, for Codex.
3. **Places outside this derivation are listed in DERIVE-OPT section 18, not changed here.** They are DERIVE-C2 line 48's "occupies" (item 8) and the name `Candidate.occupied` (item 14).
