**State, Sat 5 Dec 2026, 22:23 PST (by `date`): DONE.** FIX-DRAFTS-ROLLS-AT. Read first: `reviews\LEAN-ROLLS-OCCUR-AT_HANDBACK.md` (whole), `docs\collapse-decay\reviews\CHECK-DRAFT-COLLAPSE-DECAY.md` (whole: C1 to C11, K1 to K7), the checker's scratch `CollapseDecayCheck.lean` lines 690 to 978 (K4a to K6), the library's `ConservationAxiom.lean` (whole, the built root), the three drafts (whole where changed). **All three drafts compile: exit 0, every declaration on `propext`, `Classical.choice`, `Quot.sound` only (or fewer), no new `sorry`.** **Nothing is weakened: every moved hypothesis is weaker, every conclusion the same; Lean shows each earlier statement follows in one line from the corrected one (12 statements, `OldFromNew.lean`, exit 0).** No STOP was needed.

# FIX-DRAFTS-ROLLS-AT: C1 to C11 in the decay draft; ROLLS-OCCUR at the input in the fusion and quark-up drafts

T = `TR\`. Working folder `LEAN\patterns_codex2\fix_rolls_at\` (new; nothing written in `patterns`, `patterns_codex`, `gemini` or `patterns_codex2\Drafts\`; no `lake build`; one Lean process at a time; free memory 16.1 GB before the first run). Diffs, run outputs and the strength check are kept durably in `T\reviews\FIX-DRAFTS-ROLLS-AT_work\`.

## 0. Backups (beside each file; sha256 equal to the file before any change)

| Backup | sha256 |
|---|---|
| `docs\collapse-decay\codex_draft\CollapseDecay.lean.before_fix` | `469143f4…d42e` (= `patterns_codex\Drafts\CollapseDecay.lean`, = the checked draft) |
| `docs\collapse-decay\codex_draft\CODEX_REPLY.md.before_fix` | `c1d10268…526c` |
| `docs\collapse-fusion\codex_draft\CollapseFusion.lean.before_fix` | `7f118d31…14bb` (= `patterns_codex\Drafts\CollapseFusion.lean`) |
| `docs\quark-up\codex_draft\QuarkUp.lean.before_fix` | `9870b2eb…17c0` (= `patterns_codex\Drafts\QuarkUp.lean`, = the checked draft) |

After: `CollapseDecay.lean` `0aab439f…e1d0` (751 lines, 35 theorems); `CODEX_REPLY.md` (decay) `954782e3…a14c`; `CollapseFusion.lean` `d5d97e6d…0a0e`; `QuarkUp.lean` `65b41ab0…eba3`. Each T file is byte-identical to the compiled working copy.

## 1. The decay draft (`docs\collapse-decay\codex_draft\CollapseDecay.lean`)

Full diff: `FIX-DRAFTS-ROLLS-AT_work\CollapseDecay.lean.diff`. Per declaration (line numbers of the corrected file):

| Line | Declaration | Correction | Change |
|---|---|---|---|
| 19 to 22 | header G8 | C9 | "G8: five in-scope cards, 25 general … 12 instance declarations, zero worked examples and zero toy calculations." → "G8: N = 16 new general statements (the cards D-1, D-2 (i), D-2 (ii), D-3, D-6, D-8, and ten for a1, 3.3, 3.4 and 3.8), 9 citations of library or Mathlib results, S = 0, W = 10 (9 instance declarations and `rate_anchor`), T = 0. Each worked example waits for the author's yes by name (SPEC d3)." **W = 10, not C9's 12: see deviation D1.** |
| 41 to 62 | `survival_mixture` | C10 | docstring "mass is normalization" → "total is normalization"; hypothesis `mass` → `total` (binder and its two uses). Statement otherwise identical. |
| (73 to 75 old) | `ensemble` | C11 | removed (unused; the measure form of `survival_mixture` stays for Codex, as the check says) |
| 85 to 103 | `decay_totals_of_conservation` | C1, C4 | `(occurs : RollsOccur passes Occurs) … {b c}` → `{b : Fin m → ℂ} (occurs : RollsOccurAt passes Occurs b) … {c}`; proof `collapse_keeps_of_conservation passes Occurs Conserved ax b occurs hq c roll` (the library's per-input theorem). Docstring: C4's sentence in place of "hq selects a conserved reading (energy/momentum per A3, …)"; added "occurs is ROLLS-OCCUR at the parent's own wave b (`RollsOccurAt`: registry 2.1's first clause with the dice clause; UNTRACED as a formalization)" and C1's sentence "ROLLS-OCCUR over every input vector would, with A3, make every conserved reading zero at every option (CHECK-DRAFT-COLLAPSE-DECAY, K1); it is taken here at the parent's wave only, which the universal form implies." |
| 110 to 124 | `supported_family_total` | C1 | `{b}` moved before `occurs`; `(occurs : RollsOccurAt passes Occurs b)`; proof `face_condition_of_conservation passes Occurs Conserved ax b occurs hq o pass occupied`. Explicit argument order unchanged (callers in the draft and in fusion compile unchanged). Docstring: C1's sentence. |
| 134 to 160 | `stable_of_no_separating_option` | C1 | `(occurs : RollsOccurAt passes Occurs b)` (b is the section variable, already an argument; positions unchanged). Docstring: C1's sentence. Proof unchanged. |
| 255 to 285 | `stable_iff_no_separating_option` | C1 | same move; docstring C1's sentence; proof unchanged. |
| 163 to 167 | `split_share_curved` | C10 | "raw wave weights a" → "raw wave shares a"; "a positive-mass denominator when T has flat mass. At zero flat mass" → "a positive denominator when T has a positive flat share. At zero flat share". |
| 302 | `passing_odds` | C7 | "DERIVED on ODDS-JOIN." → "Citation of `OddsJoin.filtered_odds` (no new proof)." |
| 331 to 333 | `successive_shares` | C7, C10 | "option masses" → "option totals"; added "Citation of Mathlib's `div_eq_div_iff`." |
| 347 to 354 | `roll_share` | C5 | docstring replaced by C5's text, word for word. |
| 369 to 372 | `external_occupation` | C6 | C6's two sentences added, word for word. |
| 407 to 408 | `forget_label` | C7 | added "Citation of Mathlib's `Measure.map_apply`." |
| 414 to 419 | `partition_channels` | C7, C10 | "partitions its mass" → "partitions its share" + "Citation of Mathlib's `Finset.sum_fiberwise`."; binder `mass` → `share` (and its uses). |
| 476 | `first_epoch` | C10 | "records a realized split" → "marks a realized split". |
| 511 to 537 | `stable_parent` | C2, C1 | **moved to the general part** (before `## Instances`). Docstring: C2's text for the first two sentences, word for word; the D-2(i)/D-1 label sentences kept; C1's sentence (as "occurs n is ROLLS-OCCUR at the parent's wave b n of collapse n (`RollsOccurAt`) …"). Hypothesis `(occurs : ∀ n, RollsOccur (passes n) (Occurs n))` → `(occurs : ∀ n, RollsOccurAt (passes n) (Occurs n) (b n))`. Proof unchanged. |
| 543 to 545 | `constant_share` | C7 | added "The library's `Decay.survival_attempts` is this statement; here it is an application of D-1 (msg_1198)." |
| 571 to 582 | `rate_anchor` | C3 | **moved to the instances**, after `poisson_epochs`; docstring replaced by C3's text, word for word. Statement and proof unchanged. |
| 597 to 598 | `phase_totals` | C7 | added "The library's `TotalsKept.decay_totals_kept` is this statement." |
| 623 | `no_split_lifetime` | C10 | "empty records the absence" → "empty states the absence". |
| (596 to 601 old) | `analyser_lifetime` | C8 | removed |
| 630 to 644 | `energy_closed` | C8, C1 | docstring replaced by C8's text, word for word, plus C1's sentence; `{b}` moved before `occurs`; `(occurs : RollsOccurAt passes Occurs b)`. Proof unchanged. Stays in the instance part (C8 does not move it); see D3. |
| (614 to 624 old) | `tagged_channel` | C8 | removed |
| 646 to 687 | source register (a5, a6) | C10 | "evaluated fit or corrected" → "evaluated or corrected"; "The local record identifies" → "The local copy identifies" (twice); "The original fit and errors require verification." → "The original evaluation and its uncertainties are not yet read at the source."; "Recorded event yields" → "Observed event yields"; "fitted Z width" → "evaluated Z width"; "record absorption" → "observe absorption"; "the normalized weights" → "the normalized shares". |
| 706 to 708 | Appendix D, §3.7 open item | C1 (its open item 1, applied to the Lean copy of the same item) | "The library's RollsOccur ranges over every input b … requires checking that quantified domain for the preparation." → "The library's universal RollsOccur, over every input b including unnormalized vectors, is degenerate with A3 (CHECK-DRAFT-COLLAPSE-DECAY, K1); ROLLS-OCCUR is taken at the parent's wave (`RollsOccurAt`)." |
| 716 to 750 | `#print axioms` | C2, C3, C8 | reordered for the two moves; the two removed names dropped (35 lines). |

A search of the corrected file for `RollsOccur` finds only `RollsOccurAt` and the Appendix D sentence naming the universal form as degenerate; for `mass|weight|fit|record|parameter` it finds only the library name `weightedTotal_phaseMap` (a code name).

**The reply (`CODEX_REPLY.md`)**, full diff `FIX-DRAFTS-ROLLS-AT_work\CollapseDecay_CODEX_REPLY.md.diff`:
- Paragraph 1 (C9): "There are 25 general declarations, 12 instance declarations, and no `sorry` declarations." → C9's G8 line (with W = 10, D1), "There are no `sorry` declarations.", and "After the corrections C1 to C11 … the file has 35 theorems (C8 removes `analyser_lifetime` and `tagged_channel`); their compile is under "Final Lean output"." Codex's first sentence (37 theorems in its own run) is kept as the record of that run.
- Open item 1 (C1): "requires checking the domain of the preparation" → the universal `RollsOccur` "is degenerate with A3 … (CHECK-DRAFT-COLLAPSE-DECAY, K1). ROLLS-OCCUR is taken at the parent's wave: D‑6, D‑2 and their callers take `RollsOccurAt passes Occurs b`, which the universal form implies."
- Register rows (C1): `decay_totals_of_conservation` (also C4's A3 clauses), `supported_family_total`, `stable_of_no_separating_option`, `energy_closed`, `stable_parent` now say "ROLLS-OCCUR at the parent's wave b (`RollsOccurAt`; K1)". `stable_parent` (C2): "GENERAL", the electron and proton as a4 entries citing it. `rate_anchor` (C3): "instance of `poisson_epochs` (`poisson_clock`)", C3's premises. `roll_share` (C5): C5's premises and the reading against the author's "Correct.". `analyser_lifetime`, `tagged_channel`: "Removed (CHECK-DRAFT-COLLAPSE-DECAY C8)" with what a4's sentence cites. C10 in rows: weights → shares (`survival_mixture`, `split_share_curved`, `one_option`, `two_preparations`), masses → totals (`successive_shares`), "the MuLan fitted mean" → "MuLan's reported mean"; `phase_share`'s "weights" → "factors" (D2).
- Notes: 3.3 (C5's correction), 3.4 (C1), 3.7 (C1 and C4).
- "Complete file": the code block replaced by the corrected file; checked byte for byte (block sha256 = file sha256 = `0aab439f…e1d0`).
- "Final Lean output": my compile (command, exit 0, the 35 axiom lines) inserted first; Codex's two original runs kept below it, introduced as "Codex's runs on the draft before the corrections (37 theorems; the earlier library)".

**Deviations from the check's exact text (each said here; none weakens anything):**
- **D1 (C9's count).** C9 says "W = 12 (11 instance declarations and `rate_anchor`)". That count is the draft after C2 and C3 but before C8. With C8 applied (two instance declarations removed) the file has 9 instance declarations and `rate_anchor`, so I wrote W = 10. N = 16 and the 9 citations are unchanged (35 = 16 + 9 + 10).
- **D2 (C10's blanket "weights" → "shares").** In the `phase_share` row "weights" names w, the local factors, not shares; I wrote "factors" (the draft's own word for w). In the `survival_mixture` row I wrote "history shares and split shares" (the plain swap gives "shares and shares").
- **D3 (C8's docstring).** C8's docstring for `energy_closed` does not begin "Instance of"; the declaration stays in the instance part (C8 does not move it) and is counted in W, as C9 counts it. The next check may want either "Instance of `supported_family_total`." in front of C8's text or a move to the general part.
- **C11:** the "remove" option (no new proof added).
- **C1's sentence** is added to every docstring whose declaration takes `occurs` (six); the Appendix D item gets C1's open-item wording.

**Compile (decay):** from `LEAN\patterns_codex2\`, 22:17:24 to 22:17:31 PST:
`lake -d LEAN\patterns env lean -R fix_rolls_at -o fix_rolls_at/build/Drafts/CollapseDecay.olean fix_rolls_at/Drafts/CollapseDecay.lean` (the brief's command; `-R` and `-o` only also write the olean, module `Drafts.CollapseDecay`, that the fusion draft imports). **Exit 0**, 7 s, no warning, no `sorry` (and none in the text). Axiom lines (35):
```
'CollapseDecay.survival_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.survival_mixture' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.daughter_balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.decay_totals_of_conservation' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.supported_family_total' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.stable_of_no_separating_option' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.split_share_curved' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.channel_shares' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.stable_iff_no_separating_option' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.produced_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.space_dimension' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.passing_odds' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.split_at_collapse' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.face_bins' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.successive_shares' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.phase_share' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.roll_share' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.external_occupation' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.own_survival_counts' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.forget_label' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.partition_channels' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.first_channel_law' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.first_epoch' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.zero_split_iff_unoccupied' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.stable_parent' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.constant_share' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.regular_epochs' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.poisson_epochs' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.rate_anchor' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.constant_channels' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.phase_totals' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.one_option' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.two_preparations' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.no_split_lifetime' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseDecay.energy_closed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 2. The fusion draft (`docs\collapse-fusion\codex_draft\CollapseFusion.lean`)

The whole diff (`FIX-DRAFTS-ROLLS-AT_work\CollapseFusion.lean.diff`); nothing else changed:
```
+ -- Drafts.CollapseDecay: the corrected decay draft (CHECK-DRAFT-COLLAPSE-DECAY C1 to C11),
+ -- theory_repo\docs\collapse-decay\codex_draft\CollapseDecay.lean, sha256 0aab439f…e1d0.
  import Drafts.CollapseDecay
177  collision_total:   (occurs : RollsOccur passes Occurs)            → (occurs : RollsOccurAt passes Occurs b)
221  section Faces (face_support, fusion_totals_test):
                         (occurs : RollsOccur passes Occurs)            → (occurs : RollsOccurAt passes Occurs b)
328  product_survival:  (occurs : ∀ t, RollsOccur (passes t) (Occurs t)) → (occurs : ∀ t, RollsOccurAt (passes t) (Occurs t) (b t))
448  Appendix D:  "RollsOccur quantifies over all input vectors, including unnormalized ones. Using its per-roll
                  reading for a measured conservation requires that domain."
              →  "ROLLS-OCCUR is taken at the input concerned (`RollsOccurAt`); over all input vectors, including
                  unnormalized ones, it is degenerate with A3 (K1 of CHECK-DRAFT-COLLAPSE-DECAY)."
```
The input concerned: `b` in `collision_total` and the Faces section (the wave the odds and `support` are read on), `b t` at collapse t in `product_survival` (the wave `stable_of_no_separating_option` is applied to). All four moved without weakening (section 4); no STOP. Proofs unchanged: the decay draft's explicit argument order was kept, so every call (`supported_family_total ax occurs …`, `stable_of_no_separating_option (ev t) … (ax t) (occurs t) …`, `stable_iff_no_separating_option … (ax t) (occurs t) …`) compiles as written. **Pointing the import:** a Lean import names a module, not a path, so the line stays `import Drafts.CollapseDecay`; it resolves to the olean built from the corrected draft (`fix_rolls_at\build\Drafts\CollapseDecay.olean`, sha256 `7436b867…6b08`), and the comment above it names the file and its hash.

**Prerequisite:** `PureMath.MomCore` is not built in `patterns`. Its source was copied (read only) from `LEAN\patterns_codex\PureMath\MomCore.lean` (sha256 `69afcffb…54e4`) to `fix_rolls_at\PureMath\MomCore.lean` and compiled: `lake -d LEAN\patterns env lean -R fix_rolls_at -o fix_rolls_at/build/PureMath/MomCore.olean fix_rolls_at/PureMath/MomCore.lean`, exit 0, 7 s, 22:19:21 PST (two unused-variable warnings in MomCore's own lines 246 and 248; all its declarations on the three standard axioms; `momcore_run.txt`).

**Compile (fusion):** from `LEAN\patterns_codex2\`, PowerShell, 22:19:33 to 22:19:40 PST: `$env:LEAN_PATH = "LEAN\patterns_codex2\fix_rolls_at\build"; lake -d LEAN\patterns env lean -R fix_rolls_at -o fix_rolls_at/build/CollapseFusion.olean fix_rolls_at/CollapseFusion.lean` (lake appends the given LEAN_PATH to its own; checked with `lake env printenv LEAN_PATH`; `patterns` builds no `Drafts` or `PureMath`, so the imports can only resolve to these oleans). **Exit 0**, 7 s, no warning, no `sorry`. Axiom lines (25):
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
'CollapseFusion.face_support' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.fusion_totals_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.fusion_reweight' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.collision_channels' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.product_survival' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.decay_partition' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.decay_share' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.fusion_share' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.sole_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.baryon_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.capture_with_photon' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.listed_product_persists' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFusion.elastic_keep' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 3. The quark-up draft (`docs\quark-up\codex_draft\QuarkUp.lean`)

The whole diff (`FIX-DRAFTS-ROLLS-AT_work\QuarkUp.lean.diff`):
```
240  branchTotals docstring: "hOccurs is ROLLS-OCCUR (UNTRACED)" → "hOccurs is ROLLS-OCCUR at the input `before` (UNTRACED)"
245  branchTotals:  (hOccurs : ∀ x y, roll x y → occurs x y)  → (hOccurs : ∀ y, roll before y → occurs before y)
247  its proof:     hConserve q hq _ _ (hOccurs _ _ (hRoll b)) → hConserve q hq _ _ (hOccurs _ (hRoll b))
852  bothBranches:  (hOccurs : ∀ u v, roll u v → occurs u v)  → (hOccurs : ∀ v, roll x v → occurs x v)
```
Nothing else changed (CHECK-DRAFT-QUARK-UP's own corrections, C5's docstring sentence included, are not applied here).

**Compile (quark-up):** from `LEAN\patterns_codex2\`, 22:20:03 to 22:20:13 PST: `lake -d LEAN\patterns env lean -R fix_rolls_at -o fix_rolls_at/build/QuarkUp.olean fix_rolls_at/QuarkUp.lean`. **Exit 0**, 10 s. Output (`quarkup_run.txt`, 71 lines) **identical, line for line, to CHECK-DRAFT-QUARK-UP's run of the draft before the change** (`patterns_codex2\check_quark_up\run1_output.txt`, paths normalized): 66 declarations on `[propext, Classical.choice, Quot.sound]`; `residual` and `roster` on `[propext, Classical.choice]`; **`branchTotals` and `bothBranches`: "does not depend on any axioms"**; one warning "declaration uses `sorry`" at line 769, `pulse_endpoint` on `[propext, sorryAx, Classical.choice, Quot.sound]`: the GAP the quark-up check confirmed, untouched and unrelated to this move. No other `sorry`.

## 4. Nothing is weaker: each earlier statement from the corrected one

`FIX-DRAFTS-ROLLS-AT_work\OldFromNew.lean` (scratch, not a draft): each statement as it stood before (universal `RollsOccur`, or quark-up's `∀ x y`) is stated and proved in one line from the corrected declaration, through the library's `rollsOccurAt_of_rollsOccur` (quark-up: `fun _ h => hOccurs _ _ h`). Twelve: `decay_totals_of_conservation`, `supported_family_total`, `stable_of_no_separating_option`, `stable_iff_no_separating_option`, `energy_closed`, `stable_parent`, `collision_total`, `product_survival`, `face_support`, `fusion_totals_test`, `branchTotals`, `bothBranches`. Compiled with the same LEAN_PATH, 22:22:03 to 22:22:10 PST: `lake -d LEAN\patterns env lean fix_rolls_at/OldFromNew.lean`, **exit 0**; ten on `[propext, Classical.choice, Quot.sound]`, the two quark-up ones on no axioms (`old_from_new_run.txt`). So every corrected statement is at least as strong as the one it replaces. On the library's reading (`wtotal`, `Roll`), which the decay and fusion drafts use and quark-up's abstract form has as an instance, K1 and the library's `rollsOccurAt_nonvacuous` add that the corrected hypotheses are met with a nonzero conserved total, which the earlier ones were not.

## 5. Premises and laws

No premise is added. ROLLS-OCCUR is now `RollsOccurAt` at the input concerned (registry 2.1, first clause, said of the wave that collapses, with the dice clause; HINT msg_55, msg_919; UNTRACED as a formalization), the library's label. A3 as `Conservation` (AXIOM; per-roll reading UNTRACED); C4 names A3.1, A3.2 and A3.4 in D-6. **Law list:** none new. No premise of general relativity is used; the first paper appears nowhere; no number enters a calculation (the MuLan value in C3's docstring is copied with every printed digit and its uncertainty, 2.1969803(22) μs, IMPORT).

## 6. For the project manager (not changed here)

- **The two other replies are now behind their drafts:** `docs\collapse-fusion\codex_draft\CODEX_REPLY.md` (lines 28, 31, 240, 284, 391, 511 name `RollsOccur`; its code block is the draft before this fix) and `docs\quark-up\codex_draft\CODEX_REPLY.md` (lines 28, 299; its code block likewise). Left as Codex's records: the fusion check comes next, and the brief named only the Lean for these two.
- **Codex's copies in `LEAN\patterns_codex\Drafts\`** (`CollapseDecay.lean`, `CollapseFusion.lean`, `QuarkUp.lean`) still hold the earlier versions (not touched). The decay one no longer compiles against the root (LEAN-ROLLS-OCCUR-AT, section 6). To compile the corrected fusion draft elsewhere, use the oleans in `patterns_codex2\fix_rolls_at\build\` with the LEAN_PATH line above.
- **For CHECK-DRAFT-COLLAPSE-FUSION:** the docstring of `fusion_totals_test` says "The two D-2 declarations in CollapseDecay retain their original names and statements." The names are kept; the statements are now the stronger per-input ones. Its other open items (the arbitrary-set D-2 declaration, M-1 STOP) are unchanged.
- **Words left in the decay reply's notes** (C10 names only the reply's rows): note 3.3 "On a fixed split set with fixed weights"; note 3.5 heading "Curvature weights", "positive flat mass", "zero flat mass". For the next round.
- **Quark-up:** CHECK-DRAFT-QUARK-UP's C5 sentence ("`collapse_keeps_of_conservation` is its instance with X = Fin n → ℂ, total = wtotal, roll = Roll passes") still holds after this move: the library theorem is now per input as well, and `branchTotals` at `before` = b gives it.
