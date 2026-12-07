**State, Sat 5 Dec 2026, 23:02 PST (by `date`): DONE.** FIX-DRAFTS-3. Read first: `docs\collapse-fusion\reviews\CHECK-DRAFT-COLLAPSE-FUSION.md` (whole: D1 to D11, R-1 to R-6, K1 to K8), the checker's scratch `patterns_codex2\check_collapse_fusion\CollapseFusionCheck.lean` (K1 to K4), the model hand-backs `reviews\FIX-DRAFTS-ROLLS-AT_HANDBACK.md` and `reviews\FIX-DRAFTS-2_HANDBACK.md`, the decay and fusion drafts and the three replies (whole where changed), the fusion SPEC's 3.4 and shared-card lines, the decay SPEC's 3.4, and (for the coordinator's added correction) the PDG RPP 2026 muon listing on file. **D-2 for any set A (`no_outcome_without_totals`) is placed once, in the decay draft beside D-2; decay's two D-2 declarations and fusion's `fusion_totals_test` are now its instances in one line each, their statements unchanged.** **Both drafts compile, exit 0: decay 37 theorems, fusion 20 theorems, every one on `propext`, `Classical.choice`, `Quot.sound` only, no warning, no `sorry`.** **Nothing is weakened: every changed statement implies its earlier form in one line (15 statements, `OldFromNew3.lean`, exit 0).** The three replies are level with their files; each code block equals its file byte for byte. The coordinator's correction (TM-10's anchor is TISHCHENKO 13) is applied. No STOP was needed.

# FIX-DRAFTS-3: D-2 for any set A placed once; CHECK-DRAFT-COLLAPSE-FUSION applied; the replies brought level

T = `TR\`. Working folder `LEAN\patterns_codex2\fix_drafts_3\` (new). Nothing was written in `patterns`, `patterns_codex`, `gemini` or any `Drafts\` folder of a Lean root (the working folder's own `Drafts\` subfolder holds my copy of the decay draft, as the module path `Drafts.CollapseDecay` needs, the way the two earlier fixers and the checker did). No `lake build`. One Lean process at a time: before each run I checked for `lean`/`lake` processes. Once another agent's run was going (`check_general_batch_2`, 22:58:28), and I waited for it to finish before my next run. Free memory was 13.6 to 14.5 GB. No specification and no review was edited. No Downloads folder was opened or listed. Diffs, run outputs, the scratch file and the splice script are kept in `T\reviews\FIX-DRAFTS-3_work\`.

## 0. Backups (beside each file, made at 22:48 before any change; sha256 equal to the file at that time)

| Backup | sha256 |
|---|---|
| `docs\collapse-decay\codex_draft\CollapseDecay.lean.before_fix3` | `0aab439f…e1d0` (FIX-DRAFTS-ROLLS-AT's file) |
| `docs\collapse-decay\codex_draft\CODEX_REPLY.md.before_fix3` | `954782e3…a14c` |
| `docs\collapse-fusion\codex_draft\CollapseFusion.lean.before_fix3` | `d5d97e6d…0a0e` (the checked file) |
| `docs\collapse-fusion\codex_draft\CODEX_REPLY.md.before_fix3` | `60ab93d8…bca9` |
| `docs\quark-up\codex_draft\CODEX_REPLY.md.before_fix3` | `737276b2…78d1` |

After: `CollapseDecay.lean` `3a4a6704…741e` (814 lines, 37 theorems); decay `CODEX_REPLY.md` `0b00ab8e…2623`; `CollapseFusion.lean` `73a5508a…649e` (491 lines, 20 theorems); fusion `CODEX_REPLY.md` `b9f2595c…d16f`; quark-up `CODEX_REPLY.md` `b10e854c…efe9` (its `QuarkUp.lean`, `65b41ab0…eba3`, is unchanged). Each T `.lean` file is byte-identical to the copy I compiled (`cmp`), and each reply's code block is byte-identical to its file (sha256 of the block = sha256 of the file, all three).

## 1. D-2 for any set A, placed once (task 1)

Where: the decay draft, in `section Options`, directly before D-2 (i). D-2 (ii) was moved up from after `channel_shares` to directly after D-2 (i), so the general card and its two instances stand together. Full diff: `FIX-DRAFTS-3_work\CollapseDecay.lean.diff`.

| Declaration (decay draft) | What changed |
|---|---|
| `outcomeChance` (def, new here) | **Moved from the fusion draft:** χ_A is defined once, beside the one statement that needs it. The body is unchanged. D8's word change was applied to its docstring ("Conditional mass" → "Conditional share"), with two added sentences: it is fusion SPEC 3.2's χ_A, `splitChance` is this sum for the separating options, and it is "Defined once, here, with D-2 for any set A (CHECK-DRAFT-COLLAPSE-FUSION D10)". |
| `face_support` (moved here) | **Moved from the fusion draft** (D10: "with `face_support` moved there"). The statement, argument order and proof are unchanged: decay's section variables are fusion's Faces variables in the same order, so every call compiles as written. The docstring is fusion's, with D1's sentence; see deviation E2. |
| `no_outcome_without_totals` (new) | **K1's statement and proof, word for word**, with `CollapseDecay.` dropped and `face_support` now the local one. The statement holds for every decidable set A of options: blocked ⇒ χ_A = 0, and with OCCUPY, χ_A = 0 ⇔ blocked. Its docstring is mine: fusion SPEC 3.4 (ii) and a2, "one card, placed once and called by both documents", the labels of `face_support`, and OCCUPY only in the converse. |
| `stable_of_no_separating_option` (D-2 (i)) | The statement is unchanged. The proof is now one application: `(no_outcome_without_totals ev passes b B h Conserved ax occurs merge nn certain live support (fun o => 2 ≤ ev.count o)).1 blocked` (K3). The docstring now begins "Instance of `no_outcome_without_totals` with A the separating options, `2 ≤ ev.count o` (`splitChance` is `outcomeChance` of that set by definition; CHECK-DRAFT-COLLAPSE-FUSION K3)", and "DERIVED on these inputs." was removed. The other labels and C1's sentence are kept. |
| `stable_iff_no_separating_option` (D-2 (ii)) | Moved beside D-2 (i). The statement is unchanged. The proof is `(…).2 occupy` (K3). The docstring now begins "Instance of …"; the rest is kept. |
| header G8 | "N = 16 new general statements (the cards D-1, D-2 for any set A (`no_outcome_without_totals`, shared with collapse-fusion), its face step `face_support`, D-3, D-6, D-8, and ten for a1, 3.3, 3.4 and 3.8), 9 citations …, S = 0, W = 12 (11 instance declarations, among them D-2 (i) and D-2 (ii) for the separating options, and `rate_anchor`), T = 0." (37 = 16 + 9 + 12.) |
| `#print axioms` | `face_support` and `no_outcome_without_totals` were added before D-2 (i), and D-2 (ii) was moved after it (37 lines). |

**The coordinator's correction (mid-task, from `docs\particle-muon\SPEC.md` H3; CHECK-DRAFT-COLLAPSE-DECAY S3), applied.** I read it at the source: the PDG RPP 2026 muon listing on file, `LEAN\patterns\quarks\evidence\census-ed2\work\text\rpp2026-list-muon.pdf.txt`. Line 89 reads "2.1969803± 0.0000021 ± 0.0000007 1 TISHCHENKO 13 CNTR +". Footnote line 108: "TISHCHENKO 13 uses 1.6 × 1012 µ+ events and supersedes WEBBER 11." Reference line 1117: "TISHCHENKO 13 PR D87 052003 V. Tishchenko et al. (MuLan Collab.)". WEBBER 11 is at line 106: "2.1969803± 0.0000022". The two changes:
- `rate_anchor` docstring: "The reported MuLan mean, 2.1969803(22) μs, is IMPORT (see the source register)." → "The TM-10 anchor is TISHCHENKO 13's reported mean of the positive muon, 2.1969803 ± 0.0000021 ± 0.0000007 μs, IMPORT (see the source register)."
- Section 7 register: the MuLan bullet → "TISHCHENKO 13 (MuLan Collab.), PR D87 052003, as the PDG RPP 2026 muon listing on file prints it. OBSERVED counter registrations of 1.6 × 10¹² μ⁺ events (positive muons only). IMPORT 2.1969803 ± 0.0000021 ± 0.0000007 μs, the TM-10 anchor; TM-10 uses rate_anchor. The listing marks it as superseding MuLan's 2011 letter (WEBBER 11, 2.1969803 ± 0.0000022 μs; CHECK-DRAFT-COLLAPSE-DECAY S3)."

No code uses the number: `rate_anchor`'s statement holds for every r, p, s. Every printed digit and both uncertainties are carried. The listing does not name the two uncertainties' kinds on that line, so I did not call them statistical and systematic (`particle-muon` a2 leaves that to `lib-anchors` a1). WEBBER 11's DOI, which the old bullet carried, is dropped with its citation. The decay reply's `rate_anchor` row says the same.

**Compile (decay)**, the fusion check's way, from `LEAN\patterns_codex2\`, 22:56:25 to 22:56:33 PST: `lake -d LEAN\patterns env lean -R fix_drafts_3 -o fix_drafts_3/build/Drafts/CollapseDecay.olean fix_drafts_3/Drafts/CollapseDecay.lean`. **Exit 0**, no warning, no `sorry`. The output is 37 lines, all `[propext, Classical.choice, Quot.sound]` (`decay_run.txt`; the same 37 lines are in the decay reply). The olean has sha256 `45877128…ed7a`. An earlier run at 22:53, before the TM-10 docstring change, also exited 0 with the same 37 lines.

**The decay reply** (full diff `FIX-DRAFTS-3_work\CollapseDecay_CODEX_REPLY.md.diff`):
- Paragraph 1: the G8 line now matches the file. "After the corrections C1 to C11 … the file had 35 theorems …" is followed by "After FIX-DRAFTS-3 it has 37: D-2 for any set A is placed here once, beside D-2, with `face_support` moved here from the fusion draft (CHECK-DRAFT-COLLAPSE-FUSION D10, K1); D-2 (i) and D-2 (ii) are its instances in one line each, their statements unchanged (K3); TM-10's anchor is TISHCHENKO 13." Codex's first sentence ("37 theorems", its own run before C8) is kept as the record of that run.
- Register: new rows `face_support` and `no_outcome_without_totals`. `stable_of_no_separating_option` and `stable_iff_no_separating_option` are marked "Instance of `no_outcome_without_totals` … statement unchanged", and the D-2 (ii) row was moved beside D-2 (i). The `rate_anchor` row gives TISHCHENKO 13 with both uncertainties.
- Note 3.4: one sentence was added saying both directions are the instance, with A the separating options, of D-2 for any set A.
- "Complete file": the corrected file. "Final Lean output": my run first, then FIX-DRAFTS-ROLLS-AT's run (relabelled "The run before FIX-DRAFTS-3, …"), then Codex's runs, both kept.

## 2. The fusion draft: D1 to D11 (task 2)

Full diff: `FIX-DRAFTS-3_work\CollapseFusion.lean.diff`.

| Correction | Where | Applied |
|---|---|---|
| D1 | `collision_total`, `fusion_totals_test`, `product_survival` (and `face_support`, now in decay) | D1's sentence ("occurs is ROLLS-OCCUR at the incoming account's own wave b (`RollsOccurAt`: …); the universal form implies this one (`rollsOccurAt_of_rollsOccur`).") was added, word for word. In `product_survival` it reads "occurs t is ROLLS-OCCUR at the wave b t of collapse t". In `fusion_totals_test`, "The two D-2 declarations in CollapseDecay retain their original names and statements." was replaced by D1's new text, word for word. |
| D2 | `collision_total` | "hq selects a conserved total (A3 or an OBSERVED conservation where anchored)." was replaced by D2's text, word for word (A3.1 with A3.2, A3.4, A3 item 5 for charge and the signed baryon number, OBSERVED anchor). |
| D3 | header, `collision_output`, `fusion_share` | The header's three R1 sentences were replaced by D3's text, word for word. `collision_output`: D3's citation sentence was added. `fusion_share`: "x and joint register R1 as in collision_output" → "z := joint x, under R1's premise as in collision_output". |
| D4 | `settled_share`, `centre_shift`, `modal_collision_total`, `fusion_reweight`, `collision_channels`, `product_survival`, `decay_share` | Each of D4's texts was applied word for word. In `modal_collision_total`, the file's last sentence, "This equality holds separately at every outcome.", which is not in D4's "old" text, is kept after the new text. |
| D5 | `baryon_product`, `capture_with_photon`, `listed_product_persists`, `elastic_keep` | **Removed** (D5's first option, as C8 did in the decay draft; no yes by name from the author is on file). In their place there is one `/-! a4 … -/` comment, with one sentence per case citing `modal_collision_total`, `CollapseDecay.survival_product`, `keep_iff_unique` and `sole_product`. The BNC-T16 sentence carries D5's labels for `unitB`, word for word. The four `#print axioms` lines were removed. |
| D6 | Appendix D §3.7 | D6's text, with the D5 branch resolved: "… by D-1 with every listed split share zero (a4's sentence citing `CollapseDecay.survival_product`)." |
| D7 | header G8 | Adapted to D5 and D10 being applied in the same round (E1): "G8: N = 7 new general statements (FU-2's two, FU-3, `keep_iff_unique`, `phase_sources`, `outcome_partition`, `zero_share_iff`), 8 citations or substitutions, S = 0, W = 5 instance declarations (each waits for the author's yes by name, SPEC d2), T = 0. D-2 for any set A (`no_outcome_without_totals`) and its face step `face_support` are placed once, in the decay draft; `fusion_totals_test` is its instance." (20 = 7 + 8 + 5.) |
| D8 | words | "Conditional mass" → "Conditional share" (now in decay); "its masses" → "its odds"; "nonnegative masses" → "nonnegative odds"; "0 < removed mass < 1" → "0 < removed share < 1"; "nonnegative flat masses" → "nonnegative flat shares"; "its flat mass is positive" → "its flat share is positive"; "survivor mass" → "surviving share"; "positive count" → "a positive number of outgoing particles"; "an event's count" → "an event's number of outgoing particles"; line 463 → D8's Bragg-angle text. Two items no longer apply: "zero mass" (line 418) left with `listed_product_persists` (D5), and the binder `mass` (256, 259) left with the old proof of `fusion_totals_test` (D10). A search of the file for mass, fit, weight and count in prose finds only code names (`fusion_reweight`, `count` binders). |
| D9 | GAP after the STOP | D9's exact statement was added as `--` lines, word for word. |
| D10 | Faces section, the a2 GAP, Appendix D | `face_support` was moved to the decay draft. `fusion_totals_test`'s proof is now K2's one application: `CollapseDecay.no_outcome_without_totals ev passes b B h Conserved ax occurs merge nn certain live support (fun o => Fus (σ o))`. Its statement is unchanged, and its docstring begins "Instance of `CollapseDecay.no_outcome_without_totals` with A the fusion options, `Fus (σ o)` (CHECK-DRAFT-COLLAPSE-FUSION K2)." The a2 GAP comment (old lines 271 to 272) was removed. In Appendix D, the first a2 sentences were removed and one sentence put in their place: "D-2 for any set A is placed once, as `CollapseDecay.no_outcome_without_totals`; fusion_totals_test is its instance." |
| D11 | a5 | "(one standard deviation; IMPORT as a reduced value)" → "(99) as printed on p. 20 (IMPORT as a reduced value)", word for word. |
| (D10's consequence) | header, imports | "Already proved: …, D-2 for separation, …" → "…, D-2 for any set A (`CollapseDecay.no_outcome_without_totals`), …". The import comment now names the decay draft with D-2 for any set A placed in it, sha256 `3a4a6704…741e`. `open CollapseDecay (outcomeChance)` was added, with a comment line saying χ_A is defined once in the decay draft. |

**Compile (fusion)**, the check's way: MomCore was copied read only from `LEAN\patterns_codex\PureMath\MomCore.lean` (`69afcffb…54e4`) to `fix_drafts_3\PureMath\` and compiled with `lake -d LEAN\patterns env lean -R fix_drafts_3 -o fix_drafts_3/build/PureMath/MomCore.olean fix_drafts_3/PureMath/MomCore.lean`: exit 0, 22:53:56 to 22:54:04, with its own two unused-variable warnings at lines 246 and 248. Then, from `LEAN\patterns_codex2\` in PowerShell, 22:56:42 to 22:56:48 PST: `$env:LEAN_PATH = "LEAN\patterns_codex2\fix_drafts_3\build"; lake -d LEAN\patterns env lean -R fix_drafts_3 -o fix_drafts_3/build/CollapseFusion.olean fix_drafts_3/CollapseFusion.lean`, against the decay olean above. **Exit 0** on the first run, no warning, no `sorry`. Axiom lines (20, `fusion_run.txt`):
```
'CollapseFusion.outcome_chance_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.outcome_chance_positive_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.regroup_of_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.outcome_partition' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.keep_iff_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.phase_sources' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.collision_output' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.settled_share' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.centre_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.collision_total' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.modal_collision_total' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.zero_share_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.fusion_totals_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.fusion_reweight' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.collision_channels' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.product_survival' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.decay_partition' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.decay_share' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.fusion_share' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.sole_product' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**The fusion reply, R-1 to R-6** (full diff `FIX-DRAFTS-3_work\CollapseFusion_CODEX_REPLY.md.diff`):
- **R-1.** The code block is the corrected file (byte-identical). "Last `lake env lean` output" now puts my compile first (command, LEAN_PATH, 20 lines), then one sentence on the check's compile of the file between the fixes, then Codex's 25-line run, kept and labelled "Codex's run of the first draft, on the earlier library" (E5). Line 1 names the T file as the file of record, and Codex's link is kept, named as the first draft. Line 7: "imported the existing declarations verbatim" → R-1's text. The bullet is now headed "(closed)" and says how D10 closes it. Its link now points to T's decay draft. Line 11: Codex's text is kept, and two sentences were added: the `%TEMP%` prerequisites no longer compile, and the file compiles against the olean of the corrected decay draft (sha256 named).
- **R-2.** Rows 28, 31, 32 and 35 now say ROLLS-OCCUR at the incoming account's own wave b (at b t in `product_survival`). Row 28 carries D2's list. Row 40 (`baryon_product`) is "Removed (D5)" with D5's labels. The other three a4 rows are "Removed (D5)", each with its citing sentence. Rows 31 and 32 also say "moved to the decay draft" and "Instance of `CollapseDecay.no_outcome_without_totals` … statement unchanged".
- **R-3.** Line 1: D7's line (as adapted, E1). Line 3: D3's sentences on R1, then "FU-2 and FU-3 are proved."
- **R-4.** Line 9: "with the uncertainty (99) as printed".
- **R-5.** Rows 19, 27, 30, 33, 34 and 42 and notes 3.3, 3.5 and 3.6: mass/masses → share/shares/odds. Row 26: "positive surviving action". Note 3.2: "positive-odds label".
- **R-6.** Notes 3.4 and 3.7 now carry ROLLS-OCCUR at the incoming account's own wave (3.7: at the product's wave at each collapse).
- **Also, to match the file (E4):** the rows for the D3 and D4 labels (`collision_output`, `settled_share`, `centre_shift`, `modal_collision_total`, `fusion_reweight`, `collision_channels`, `product_survival`, `decay_share`, `fusion_share`) were updated. Row 19 notes that χ_A is defined in the decay draft. Note 3.4 names the general card. Note 3.7's III-19 sentence follows D6. The register's opening sentence now says the four Removed rows are one sentence each.

## 3. The up-quark reply (task 3; only the reply changed)

Full diff: `FIX-DRAFTS-3_work\QuarkUp_CODEX_REPLY.md.diff`.
- Line 1: the T file is named as the file of record. Codex's link is kept, named as the draft before FIX-DRAFTS-ROLLS-AT, with what that fix moved and that the earlier `∀ x y` form implies the new one. Codex's counts (70 declarations, the one GAP) are kept; they still hold.
- Row "3.8, a7": ROLLS-OCCUR at the input, with the two new `hOccurs` types (`∀ y, roll before y → occurs before y`; `∀ v, roll x v → occurs x v`). The universal form implies it and is degenerate with A3 (CHECK-DRAFT-COLLAPSE-DECAY K1).
- Note 2.8: "…without selecting a branch, with ROLLS-OCCUR at the input that collapses."
- "Complete file": the current `QuarkUp.lean` (`65b41ab0…eba3`), byte-identical.
- The output heading is now "Last `lake env lean` output". My run of the current file comes first, then Codex's run, kept and labelled as the draft before FIX-DRAFTS-ROLLS-AT.

**Compile (quark-up, a copy; the draft itself was not changed)**, from `LEAN\patterns_codex2\`, 23:01:03 to 23:01:12 PST: `lake -d LEAN\patterns env lean fix_drafts_3/QuarkUp.lean`. **Exit 0**, 71 lines (`quarkup_run.txt`), **identical line for line, paths aside, to FIX-DRAFTS-ROLLS-AT's run** (`diff`, empty). 66 declarations are on the three standard axioms. `residual` and `roster` are on `[propext, Classical.choice]`. `branchTotals` and `bothBranches` "do not depend on any axioms". There is one warning, "declaration uses `sorry`" at line 769: `pulse_endpoint` on `[propext, sorryAx, Classical.choice, Quot.sound]`, the GAP the quark-up check confirmed, untouched. No other `sorry`.

## 4. Nothing is weaker

`FIX-DRAFTS-3_work\OldFromNew3.lean` is a scratch file, not a draft. It imports my built `Drafts.CollapseDecay` and `CollapseFusion`. Each changed statement, in its form before this fix (`0aab439f…e1d0` and `d5d97e6d…0a0e`), is stated there and proved in one line from the corrected declaration. The earlier `CollapseFusion.outcomeChance` is restated there as `oldOutcomeChance`, with the same body. The statements covered:
- `old_stable_of_no_separating_option`, `old_stable_iff_no_separating_option` (statements unchanged; new proofs).
- `old_face_support` (moved).
- `old_outcome_chance_bounds`, `old_outcome_chance_positive_iff`, `old_settled_share`, `old_fusion_share`, `old_zero_share_iff`, `old_fusion_totals_test` (these name χ_A, now the decay draft's definition).
- `check_K1` and `check_K3`: the checker's K1 and K3, as `CollapseDecay.no_outcome_without_totals` itself and its instance at A = separating options. So the placed declaration is K1 as stated, and nothing weaker.
- `removed_baryon_product`, `removed_capture_with_photon`, `removed_listed_product_persists`, `removed_elastic_keep`: the four declarations removed by D5 still follow from the kept general statements, with their original proofs.

Compiled with the same LEAN_PATH, 22:58:22 to 22:58:28 PST: `lake -d LEAN\patterns env lean fix_drafts_3/OldFromNew3.lean`, **exit 0**. All 15 are on `[propext, Classical.choice, Quot.sound]` (`old_from_new_run.txt`).

Under rule 9, in so many words: **nothing was weakened.** No statement changed its meaning. D-2 (i), D-2 (ii) and `fusion_totals_test` keep their statements word for word and are now derived from one stronger card, D-2 for any set A. The four a4 cases removed by D5 are carried by their general statements, which are kept: one sentence each in the draft, and the scratch shows each still follows. The TM-10 change replaces a superseded IMPORT value in two docstrings; no statement or proof uses the number.

## 5. Deviations from the check's exact text (each said here; none weakens anything)

- **E1 (D7's G8 count).** D7's text assumes D10 is not yet applied ("is not yet placed; once it is …") and gives N = 9 and W = 8 ("With D5 applied, W = 4"). With D5 and D10 applied in this round, `face_support` is in the decay draft and `fusion_totals_test` is an instance. So the line reads N = 7, W = 5, and its last sentence says the card is placed. The 8 citations are unchanged.
- **E2 (D1's sentence on `face_support` in its new home).** D1's "at the incoming account's own wave b" is kept, with "(in decay, the parent's)" added, because the declaration now serves both documents. Fusion's "the readings in incompatible are those of collision_total" became "… of supported_family_total", since `collision_total` is not in the decay file. The sentence "Moved here from the fusion draft (CHECK-DRAFT-COLLAPSE-FUSION D10)" was added.
- **E3 (where D-2 (ii) sits).** "Beside D-2's two declarations" (the brief): D-2 (ii) was moved from after `channel_shares` to directly after D-2 (i), just outside `section Options`. Its own explicit binders were kept, so its statement is unchanged.
- **E4 (texts that are mine).** These are my wording, not the check's:
  - in the decay draft, the docstring of `no_outcome_without_totals`, the two added sentences on `outcomeChance`, and the "Instance of …" openings of D-2 (i) and (ii);
  - in the fusion draft, the `open CollapseDecay (outcomeChance)` comment line, the one Appendix D sentence that replaces the removed a2 sentences, and the a4 comment's framing (its BNC-T16 sentence is D5's text);
  - in all three replies, the added register and note sentences.
- **E5 (R-1's "this check's compile first").** The check's compile is of the file between the two fixes, so it is not the record of the current file. My compile of the current file comes first. The check's compile is named in one sentence (it printed the same 25 lines as Codex's, so they are not repeated). Codex's run is kept below.
- **E6 (D5).** I took D5's "remove" option; D5's `baryon_product` text applies "if it stays", so it went into the a4 sentence and the reply row. D6's "(…, or … if D5 removes it)" is written in its resolved form.
- **E7 (D11, word for word).** The sentence reads "… 5.576 712 99(99) × 10⁻¹³ m (99) as printed on p. 20 (IMPORT as a reduced value)." A comma before "(99) as printed" would read more clearly. I kept the check's exact text.

## 6. Premises and laws

No premise was added. D-2 for any set A rests on A3 as `Conservation` (AXIOM; per-roll reading UNTRACED), ROLLS-OCCUR at the input's own wave (`RollsOccurAt`, registry 2.1 first clause with the dice clause; UNTRACED as a formalization), the three chance premises (UNTRACED), `support` (UNTRACED registration), and OCCUPY (UNTRACED, converse only). These are exactly the premises of the two declarations it now carries. Labels changed, as the check directs:
- `hq`'s list names A3.1/A3.2, A3.4 and A3 item 5 (AXIOM) for charge and the signed baryon number.
- R1's own premise is named: the joint history passes `Complete` as one history (UNTRACED).
- Each citation is named as a citation (G2).
- BNC-T16's `unitB` is OBSERVED, and the keeping is A3 item 5, carried by DECAY-AS-PHASE (UNTRACED).

TM-10's anchor, TISHCHENKO 13, is IMPORT (the evaluated mean). Its registrations are OBSERVED.

**Law list:** none new. No premise of general relativity is used. The first paper appears nowhere. No number enters a calculation. Both values quoted carry every printed digit: TISHCHENKO 13 with both uncertainties, and a5's wavelength with its (99).

## 7. For the project manager (not changed here)

- **Codex's copies** in `LEAN\patterns_codex\Drafts\` (`CollapseDecay.lean`, `CollapseFusion.lean`, `QuarkUp.lean`) still hold the first drafts; they were not touched. To compile the corrected fusion draft elsewhere, use the oleans in `patterns_codex2\fix_drafts_3\build\` with the LEAN_PATH line in section 2. The decay olean there has sha256 `45877128…ed7a`.
- **Still open from FIX-DRAFTS-ROLLS-AT:** the decay reply's notes 3.3 ("fixed weights") and 3.5 ("Curvature weights", "positive flat mass", "zero flat mass"). No correction in this brief names them.
- **D3 of FIX-DRAFTS-ROLLS-AT (`energy_closed` in the decay draft's instance part without "Instance of")** is unchanged.
- **The fusion check's 7c (S1 to S4) and the deriver's brief's stale line** are for the SPEC's next edit and the controller. Not touched.
- **Next check:** the new decay declarations (`outcomeChance`, `face_support`, `no_outcome_without_totals`) and the reordering are the only new Lean. `no_outcome_without_totals` is K1 verbatim, and `check_K1` shows it equals the checker's statement.
- **Files:** `LEAN\patterns_codex2\fix_drafts_3\`:
  - the compiled copies: `Drafts\CollapseDecay.lean`, `PureMath\MomCore.lean`, `CollapseFusion.lean`, `QuarkUp.lean`;
  - `build\`;
  - `OldFromNew3.lean` (sha256 `11c20f06…466c`);
  - `splice.py`;
  - five run outputs.

  `T\reviews\FIX-DRAFTS-3_work\` holds five diffs, the five run outputs, `OldFromNew3.lean` and `splice.py`.
