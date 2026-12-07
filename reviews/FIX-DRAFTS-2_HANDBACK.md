**State, Sat 5 Dec 2026, 22:35 PST (by `date`): DONE.** FIX-DRAFTS-2. Read first: `docs\pattern-colour\reviews\CHECK-DRAFT-PATTERN-MATH.md` (whole), `docs\attr-exclusion\reviews\CHECK-DRAFT-ATTR-EXCLUSION.md` (whole), the two drafts and the two replies (whole), `project\WORDS.md`, the model hand-back `reviews\FIX-DRAFTS-ROLLS-AT_HANDBACK.md`. **Both drafts compile, exit 0.** Pattern maths: 20 theorems, every one on `propext`, `Classical.choice`, `Quot.sound` only, no `sorry`. Exclusion: 11 theorems, ten on the three standard axioms only, `release_route_stops` also on `sorryAx` (C8's GAP, `coupling`, only). **The false declaration `placements_infinite_as_specified` is removed; C1's false `sorry`d conjunct is replaced by its true form (E1's integrability hypothesis, a call of `pair_exchange`). Nothing true is weakened.** No STOP was needed in this work.

# FIX-DRAFTS-2: the corrections of CHECK-DRAFT-PATTERN-MATH and CHECK-DRAFT-ATTR-EXCLUSION applied to the two drafts

T = `TR\`. Working folder `LEAN\patterns_codex2\fix_drafts_2\` (new). Nothing written in `patterns`, `patterns_codex`, `gemini` or any `Drafts\` folder; no `lake build`; one Lean process of mine at a time (Codex had one `lake`/`lean` pair running, started 22:29 and 22:31; free memory 14.5 GB and 13.7 GB before my two runs). No specification and no review edited. The Downloads file was not opened, and no Downloads folder was listed. Diffs and run outputs are kept in `T\reviews\FIX-DRAFTS-2_work\`.

## 0. Backups (beside each file, made before any change; sha256 equal to the checked files)

| Backup | sha256 |
|---|---|
| `docs\pattern-colour\codex_draft\PatternMath.lean.before_fix2` | `37bdb295…3fa1` (= the checked draft) |
| `docs\pattern-colour\codex_draft\CODEX_REPLY_PATTERN_MATH.md.before_fix2` | `5a8fecc8…0a03` |
| `docs\attr-exclusion\codex_draft\AttrExclusion.lean.before_fix2` | `db19466e…4f30` (= the checked draft) |
| `docs\attr-exclusion\codex_draft\CODEX_REPLY.md.before_fix2` | `554d2c3d…5776` |

After: `PatternMath.lean` `b10078d8…c5179` (410 lines, 20 theorems); `CODEX_REPLY_PATTERN_MATH.md` `99eaf96f…40f7`; `AttrExclusion.lean` `0176d4fd…3e1113` (1025 lines, 11 theorems); `CODEX_REPLY.md` (exclusion) `c851c651…648b`. Each T `.lean` file is byte-identical to the compiled working copy, and each reply's code block is byte-identical to its file (checked by sha256 after the splice).

## 1. The pattern-maths draft (`docs\pattern-colour\codex_draft\PatternMath.lean`)

Full diff: `FIX-DRAFTS-2_work\PatternMath.lean.diff`. Line numbers of the corrected file.

| Line | Declaration | Correction | Change |
|---|---|---|---|
| 26 to 28 | `unrouted_no_reading_of_empty` | D1 | added "For the census, `hEmpty` is a DEFINITION resting on the OBSERVED inventory." after the sentence naming `hEmpty` |
| 40 to 46 | `unrouted_no_reading` | D1 | "DERIVED routing for each member of `hSpace` by the four empty branches in Reconciliation." → D1's text, word for word |
| 93 to 99 | `placements_infinite_as_specified` | D2 | **removed** (statement, `sorry`, docstring) and its `#print axioms` line. In its place a comment: the statement is false (T empty has one placement; K1a, K1b), kept with its `sorry` it let the file prove `False` (K1c), a false statement is not kept even with a `sorry`, and the corrected statement, "infinite exactly when T has at least one tag", is proved above as the second conjunct of `placements_agree_without_index_reading`, `(SameReading O p).Infinite ↔ Nonempty T` |
| 144 to 152 | `rate_window_set` | D3, D7 | "fitting modes" → "passing modes"; D3's two sentences added, word for word (H-FWD with P1, P2, MX-P06 UNTRACED, MX-P05 IMPORT; "The statement itself is interval arithmetic.") |
| 195 to 197 | `fitting_modes_of_window_pass` | D7 | "fitting gaps" → "passing gaps" |
| 281 to 294 | the four `*_no_reading` | D1 | each "DERIVED routing." / "Gravitational-coupling routing, DERIVED." / "Charge-coupling receiver routing, DERIVED." → "The routing a DEFINITION on the OBSERVED inventory; the verdict DERIVED." ("Colour 3.3." and "Flavour 3.1." kept as their own sentence) |
| 310 to 314 | `two_three_tag_groups` | D5 | D5's text, word for word |
| 341 to 344 | `four_window_small_fits` | D6 | "Instance of `rate_window_set`." → "Instance of `rate_window_set` and `fitting_modes_of_window_pass`." |
| 383 to 389 | Appendix D | D2 | replaced by D2's text, word for word (heading now "Appendix D"; "Open gaps" leaves with D2). "is corrected in the specification" is true: S1 is in `docs\pattern-flavour\SPEC.md` (3.7 and card c1, as of 22:05) |

**The reply** (`CODEX_REPLY_PATTERN_MATH.md`; full diff `FIX-DRAFTS-2_work\CODEX_REPLY_PATTERN_MATH.md.diff`):
- Paragraph 1 (D2): "Of 21 theorem declarations, 20 are proved and one has a GAP." → "20 theorem declarations, all proved, on the three standard axioms."; the sentence on `sorryAx` replaced by the corrections applied, the removal, and where the compile is; the link to Codex's `Drafts` copy kept, named as the first draft.
- Paragraph 2 (D2): "I retained the unrestricted statement with `sorry` and proved the exact criterion separately." → D2's text. "The GAP is confined to flavour c1's claim" → "The first draft's one open point was flavour c1's claim" (it is not a gap).
- D10's G8 line added, word for word.
- Register: the six routing rows take D1's text; the GAP row removed (D2); `two_three_tag_groups` takes D5's label sentence, `rate_window_set` D3's label, `four_window_small_fits` D6's "Instance of"; D7 words in the rows and the c2 note.
- "Complete file": the corrected file. "Lean output": my compile first, then Codex's run on the first draft, kept and labelled as such.

**Compile (pattern maths)**, the check's way: from `LEAN\patterns_codex2\`, `lake env lean fix_drafts_2/PatternMath.lean`, 22:29:26 to 22:29:32 PST. **Exit 0**, no warning, no `sorry`. 20 axiom lines, every one `[propext, Classical.choice, Quot.sound]` (`FIX-DRAFTS-2_work\pattern_math_run.txt`).

**Deviations and choices (none weakens anything):**
- **P1 (D7 and the brief).** The Lean names keep "fit" (`ForwardFit`, `fitting_modes_of_window_pass`, `four_window_small_fits`, `hFit`, `Pilot.Fits`), as the brief says. In prose: where "fit" meant the window test, the check's words "passing"/"passes"; where it meant the Pilot's predicate, "agreement predicate" and "agree with it". No "fit", "fits" or "fitting" is left in prose.
- **P2.** The register rows for D3, D5 and D6 were updated as well as the docstrings, so that the register matches the file.
- **Not applied:** D4 and D9 (marked optional by the check); D8 (re-pointing library statements as instances: for the Lean writer, in the library, which is not mine to write; `nuisance_rank_four` and `nuisance_rank_39` stay until that is done).

## 2. The exclusion draft (`docs\attr-exclusion\codex_draft\AttrExclusion.lean`)

Full diff: `FIX-DRAFTS-2_work\AttrExclusion.lean.diff`. Line numbers of the corrected file.

| Line | Declaration | Correction | Change |
|---|---|---|---|
| 1 to 3 | imports | D13 | `CollapseFromObservation.Chances` and `Patterns.Analysis.Spin` removed (not used by name; the file compiles without them) |
| 114 to 155 | `slot_symmetric_commutes` (C1) | D1 | docstring: "The final quantifier keeps the unrestricted kernel in Part T. The missing extension is marked below." → D1's text, word for word. **Statement:** the false fifth conjunct (no integrability) → D1's, with `MeasureTheory.Integrable (fun z => K ‖d + z.1 - z.2‖) (ν.prod μ) →`. **Proof:** the `by_cases` with its `sorry` → `intro μ ν _ _ K d hi; exact Forces.Projection.pair_exchange μ ν K d hi` (E1 itself) |
| 169 to 177 | `repeated_state_lift` (C7) | D9 | D9's text added, word for word |
| 241 to 288 | `two_port_share` (C11) | D7 | docstring: D7's sentence added; the STOP, worded as a STOP: "-- STOP: The share read at full overlap tests EX-P06 for the kind that is read (SPEC 3.9). It is an observation, kind by kind: it does not give EX-P06 for a kind not read, and it does not bear on EX-P07." |
| 289 to 295 | `kind_character` (C4) | D4 | D4's text added, word for word |
| 356 | STOP after C5 | D5 | D5's text, word for word (adds EX-P07 through C4) |
| 368 to 375 | `invariant_pair_sign` (C3) | D8, D12 | D8's sentence added; "in the weight basis" → "in the basis of magnetic indices" |
| 540 to 550 | `filled_family` (C9) | D3, D12 | "The supplied representation input … (UNTRACED) says each U(1)-valued character of SU(2) is trivial." → D3's text, word for word; "`L` here is the orbital degree." added |
| 660 | STOP after C9 | D6 | D6's text, word for word (adds EX-P07, C4) |
| 666, 672 | `SpinWeights`, `spinMatrix` | D12 | "weight index `k` represents the magnetic weight" → "the index `k` represents the magnetic index"; "orthonormal weight basis" → "orthonormal basis of magnetic indices" |
| 695 to 715 | `release_route_stops` (C8) | D2 (b), (c), D12 | D2 (b)'s text (see E1 below); D2 (c)'s two sentences added after "… kept mean of S + L."; "For the weight matrices" → "For the spin matrices"; added the GAP mark: "The coupled-J clause (SPEC 3.8 (ii), every total J) rests on the inner lemma `coupling`, which is a GAP: its statement is true as written (recomputed for d = 1..4, ℓ = 0..4, CHECK-DRAFT-ATTR-EXCLUSION R1) and not yet proved. The missing piece is the Clebsch–Gordan decomposition of (V_j ⊗ V_j) ⊗ V_ℓ under the total generators, with the swap acting by (−1)^(2j−S) on each spin-S part; Mathlib does not hold it." |
| 719, 722, 735 | `release_route_stops` statement and proof | D2 (b) | the variable `inertia` renamed `Is` (binder, its use, the `intro`); the statement is otherwise identical |
| 795 to 803 | `coupling`, inside the proof | D2 (a) | the GAP comment replaced by D2 (a)'s text, word for word; the `sorry` stays (the GAP is true, not proved) |
| 853 to 854 | `channel_filling` (C10) | D12 | "`L` here is the channel length." added |
| 964 to 1010 | Appendix D | D11, D8, D10, D12 | §3.2(iii): D11's text ("… is false (CHECK-DRAFT-ATTR-EXCLUSION K1); the conjunct carries E1's integrability hypothesis and is proved as a call of E1. No gap remains here."); new §3.3 bullet, D8's sentence; new bullet naming the two pieces of pure mathematics carried and not proved (D9's identity, D3's character fact); §3.6: D10's text (Spin page, Appendix A2, site clone path and anchor, "HINT/IMPORT until derived", GRN-40 odd band only) in place of "The general harmonic argument here is a source reference."; §3.8(ii): marked "GAP, true as written (recomputed for d = 1..4, ℓ = 0..4, …), not yet proved", naming the Clebsch–Gordan decomposition, "weight-space witnesses" → "witnesses on the extreme magnetic indices"; the last line → D12's G8 line, word for word |

**The site clone page D10 cites was checked to exist** (no Downloads folder opened): `SITES\general-relativity\Internal-Spaces\Spin-from-Internal-Geometry\Spin-from-Internal-Geometry.html`, with `id="s-app-A2"` heading "Appendix A2 — Character and two lowest modes". A search finds no "Downloads" left in the draft or the reply.

**The reply** (`CODEX_REPLY.md`; full diff `FIX-DRAFTS-2_work\AttrExclusion_CODEX_REPLY.md.diff`):
- Paragraph 1: the corrected status first (ten complete, one `sorry`: C8's GAP, true as written, not yet proved, the missing Clebsch–Gordan step); the first draft's "nine … two `sorry`" kept as the record of that draft; Codex's sentence on `LEAN_PATH` kept.
- Paragraph 2 (D11): D11's text in place of "The gap belongs to §3.2(iii)'s unrestricted kernel quantifier."; "The two gaps have different consequences." → "The two gaps of the first draft were not alike."; the C8 sentence marked true as written.
- Register: C1 "**Proved**", E1 with its hypothesis and D11's text; C7 D9's text; C11 D7's mixture sentence and STOP, "mixture weight" → "mixture share"; C4 D4's text; C5 the STOP with EX-P07 (D5); C3 "axial weights" → "axial characters" and D8's sentence; C9 D3's text and the STOP with EX-P07 (D6); C8 the GAP marked true as written, D2 (b)'s GRN-40 holder and I_s (`Is`), D2 (c)'s A3 sentence, the missing Clebsch–Gordan step. D12's G8 line added after the register.
- Notes: §3.2 (D11), §3.3 "opposite-weight coefficients" → "coefficients of opposite magnetic index", §3.6 (D10: the Downloads link removed), §3.7 (the character fact, pure mathematics), §3.8 (the GAP marked), §3.9 "negative-sector weight" → "negative-sector share".
- "Lean output": my compile first, then Codex's last run on the first draft, kept and labelled. "Complete file": the corrected file.

**Compile (exclusion)**, the check's way: from `LEAN\patterns_codex2\`, `lake -d LEAN\patterns env lean fix_drafts_2/AttrExclusion.lean`, 22:31:37 to 22:31:53 PST (16 s; the check's run took 4 min 39 s, before the two unused imports were removed). **Exit 0.** One warning, "declaration uses `sorry`" at line 716 (`release_route_stops`). Axiom lines (`FIX-DRAFTS-2_work\attr_exclusion_run.txt`):
```
'AttrExclusion.antisymmetric_repeated_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.class_volumes_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.slot_symmetric_commutes' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.repeated_state_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.two_port_share' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.kind_character' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.block_exchange_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.invariant_pair_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.filled_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'AttrExclusion.release_route_stops' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'AttrExclusion.channel_filling' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Deviations and choices (none weakens anything):**
- **E1 (D2 (b)).** D2 (b)'s text says "the constant written `inertia`"; D2 also asks for the rename to `Is`, so the docstring and the reply say "the constant written `Is`".
- **E2 (marking C8's GAP).** Besides D2 (a)'s comment, the GAP is named in the docstring, Appendix D §3.8(ii), the reply's paragraphs 1 and 2, row C8 and note §3.8 (my sentences, from the check's section 3b), as the brief asks.
- **E3 (D10's "…").** The sentence "The physical exchange inference for even winding reaches the §3.4 STOP." is kept after D10's text: it is about the STOP, not the source. D10's text is also put in the Lean Appendix D §3.6 bullet, so file and reply agree.
- **E4 (D11).** Applied to the reply paragraph 2, note §3.2 and row C1, and to the Lean Appendix D §3.2(iii) bullet (there "CHECK K1" is written out as "CHECK-DRAFT-ATTR-EXCLUSION K1").
- **E5 (Appendix D).** D8 asks for "the same in Appendix D": done. I also added one bullet naming D3's and D9's pure mathematics (from the check's 9a), so that the appendix lists every piece carried and not proved.
- **E6 (words, D12).** "highest-weight vector" stays: it is in D2 (a)'s exact text, a term of mathematics. Lean names `Weights`, `SpinWeights`, `weights` stay (code).
- **E7.** The register rows C4, C5, C8, C9, C11 were updated as well as the docstrings and STOPs, so that the register matches the file; D12's G8 line is also in the reply's prose.

## 3. Nothing is weaker

- **Pattern maths.** The only change to a statement is the removal of `placements_infinite_as_specified`, which is false (K1b proves its negation; K1c derives `False` from it). Its true form, the equivalence `(SameReading O p).Infinite ↔ Nonempty T`, was already proved and is unchanged; for every set of one or more tags it gives the infinitude exactly as before. Every other change is in a docstring, a comment or Appendix D (the diff shows it).
- **Exclusion.** The only change to a statement is C1's last conjunct: the false unrestricted form (K1: two s-finite measures and a nonnegative measurable kernel give 1 and 0, at every d) is replaced by its true form, E1 with its integrability hypothesis (K2). This is the correction of a false statement, not a weakening: I say so here under rule 9. The physical point is unchanged: wherever the pairing of two intensities is defined (the pair function integrable), it is the same for both orderings and cannot tell the two exchange signs apart. The rename `inertia` → `Is` does not change the statement's meaning, and removing the two unused imports changes no statement. C8's true GAP is kept as it was. Every other change is in a docstring, a STOP line, a comment or Appendix D.

## 4. Premises and laws

No premise is added. Labels changed, as the checks direct: the census routing is now a DEFINITION resting on the OBSERVED inventory, and only the verdict is DERIVED (it was called DERIVED); H-FWD is named at `rate_window_set`; the partition reading of the 36-count is labelled (charge column IMPORT on edition 3's quark rows, one row OBSERVED; which indices form each group is a hypothesis); the SU(2) character fact is now pure mathematics, true, carried as a hypothesis (it was called UNTRACED); `hmode` and the action cite their holder GRN-40 (DERIVED there on UNTRACED spin A1–A3 and S-POS); COL-33's kept S + L is named as outside A3's list (A3.4 holds momentum; ALERT C-B), and clause (ii) does not rest on it; the mixture reading in C11 is named under EX-P11 (UNTRACED); EX-P07 is named at the STOPs after C5 and C9; the Spin page, Appendix A2, is labelled HINT/IMPORT until derived. **Law list:** none new. No premise of general relativity is used. The first paper appears nowhere. No measured number enters (the pattern draft's `lamV`, `delV` are untouched exact rationals).

## 5. For the project manager (not changed here)

- **Codex's copies** in `LEAN\patterns_codex2\Drafts\` (`PatternMath.lean`, `AttrExclusion.lean`) still hold the first drafts (not touched). The replies' first-line links still point there, named as the first draft.
- **Specification findings, not mine to apply:** pattern S2 to S6 (flavour; S6 also gravitational coupling) and S5 (colour); S1 is already in the flavour SPEC. Exclusion S1 to S8 (`docs\attr-exclusion\SPEC.md`).
- **Pattern D8** (re-point the library's specific statements as instances, then drop `nuisance_rank_four` and `nuisance_rank_39`) is for the Lean writer. **Pattern D4, D9** are optional and not applied.
- **For Codex (pure mathematics, as the exclusion check lists):** `coupling` (the Clebsch–Gordan step), the one-body determinant identity (D9), the SU(2) character fact (D3), the third-centre boundary of 3.3 (D8), the degree-k modes for every winding k (S2), the channel of 3.7 in D distance coordinates (S3).
- **Files:** `LEAN\patterns_codex2\fix_drafts_2\` (`PatternMath.lean`, `AttrExclusion.lean`, the two run outputs, the two output-section fragments); `T\reviews\FIX-DRAFTS-2_work\` (four diffs, two run outputs).
