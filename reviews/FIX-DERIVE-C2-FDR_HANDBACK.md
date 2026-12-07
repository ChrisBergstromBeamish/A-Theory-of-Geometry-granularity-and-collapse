# FIX-DERIVE-C2-FDR · hand-back

**State:** DONE, Sunday 6 December 2026, 02:11 to 02:39 PST (by `date`). The one round that applies CHECK-DERIVE-C2-FDR's corrections to DERIVE-C2-FDR. PHYSICS_RULES (physics instructions 7 to 14) and PROOF_GATE read first; the earlier fix (FIX-DERIVE-C2_HANDBACK, DERIVE-C2) read as the model.

**Files.**
- Derivation, corrected: `T\docs\object-collapse\derive\DERIVE-C2-FDR.md` (347 lines before, 397 after).
- Its backup, made first: `T\docs\object-collapse\derive\DERIVE-C2-FDR.md.before_fix` (byte-identical copy of the 01:34 file).
- Scratch Lean, corrected: `LEAN\patterns_codex2\derive_c2_fdr\DeriveC2Fdr.lean` (282 lines before, 451 after); its backup `DeriveC2Fdr.lean.before_fix`.
- The compiled copy, the scripts and their outputs: `LEAN\patterns_codex2\fix_c2_fdr\` (`DeriveC2Fdr.lean`, `compile.log`, `apply_fix.py`, `corrections.json`, `fix_checks.py`, `fix_checks_output.txt`, `verify_fix.py`, `verify_fix_output.txt`, `scan_words.py`, `check_L_report.md`).
- The check applied, not edited: `T\docs\object-collapse\reviews\CHECK-DERIVE-C2-FDR.md`, with its `CHECK-DERIVE-C2-FDR_work\`.
- Nothing else edited: no Lean root, no SPEC, no object file, no page; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`. The harness took every write, so no `rows.json` was needed.

(T = `TR\`.)

## 1. The 23 corrections, each at its place

Applied by `apply_fix.py`: every old text is read from the checker's own `find_old_texts.py` (each found once there), and every new text is cut out of the check's section 8 between two anchors, so the new words are the checker's. Each correction has a short note at its place, *(correction n; …)*, ‘correction n’ being the check's.

| # | Place in DERIVE-C2-FDR | What it does |
|---|---|---|
| 1 | section 1, row FDR-1, class column | the identity for every rods; the step to the odds with w = 1/f (CARRIER-VOL, or CS-P15 in one grid) (F1) |
| 2 | section 1, row FDR-2: the content sentence and the class column | the centre shift's content with the change of A's amount that A3.1 asks; two continuous derivatives on a neighbourhood of the segment (F3) |
| 3 | section 1, row FDR-3: the R4 clause and ‘Rests on’ | R4's line only for a collapse round on both sides; one constant under P13; SCALE UNTRACED for the rods of the places, DERIVED per reading (F2, F5, labels) |
| 4 | section 4, the segment | t labels arrangements, not a time; RC-1's class at every arrangement of the segment; the card asks the whole space |
| 5 | section 4, ‘For a centre shift’ (four parts: λm_A; the formula's second term; the reading of the two terms; the bold statement) | F3 |
| 6 | section 5, Lemma RO's hypotheses | an outcome hypothesis (d2); under P13; under the place-by-place reading applied to e (F4) |
| 7 | section 5, the last sentence of ‘What Lemma RO says for the reach’ | R4's line only for a collapse round on both sides; the side that is not round needs a chosen reading; T8.6 (F2) |
| 8 | section 6, SCALE's heading; section 10 and section 11, SCALE's rows | the six labels (F2) |
| 9 | section 6, the table, row R4 | exponent 1 for a collapse round on both sides (F2) |
| 10 | section 6, after the proof (P13): new paragraph ‘On less than SCALE(n)’ | one constant K suffices (F5) |
| 11 | section 6, the line after the place-by-place proof | D0-R under P13; OC-1c (a) the instance of OC-1d's continuation step (F8) |
| 12 | section 6, corollary 4; section 8, item 4 | measure zero also on the rods joined from one reference and on R4's line round to round (F6) |
| 13 | section 6, FDR-4 | R4's line between two outcomes only if both are round (F2) |
| 14 | section 7: the first and second bullets; ‘The statement OC-1 needs’ | F1, F2, F3, F5 |
| 15 | section 9, the gate, OC-1d's G6 cell | R4 under P13; R4 at full strength under the place-by-place reading stays DERIVE-C2's |
| 16 | section 10, three new rows; section 11, the line ‘Unreviewed laws and imports’ (Lemma RO) | the read density's change, the amounts kept, the same places before and after |
| 17 | section 12: new paragraph ‘A second premise touched: an empty region outside a body’; ‘The observation that could decide’ (i) | physics instruction 8; Γ_s as a third reading (F1) |
| 18 | section 13, OC-1d's card (inputs; ‘Freeze in two statements’); section 17, item 1 | Z, law (T) off Z, SCALE as one constant; (i) and (ii); OC-1c (a) the instance of (i) (F5, F8) |
| 19 | section 14, OC-1e (two sentences) | at once; F3 |
| 20 | section 15: ‘Against DERIVE-C2’; the alarm check | F2; the ‘non-zero’, no size |
| 21 | section 16, items 1, 2, 3 (the whole item) and 5 | F1, F3, F2, F7; at once |
| 22 | section 19, objections 4 and 5; objections 11 to 13 added | F7, F2 |
| 23 | section 10 and section 11, CS-P15's label | ‘stops holding on file’ for the barred word |

**Where I changed the checker's words, and why.** Once: in correction 4, the check's number word before ‘arrangement’ is written ‘a given’ (‘stated at a given arrangement’), because the project's number test (`check_numbers.py`, G3) reads the number word there as a choice; the meaning is the same (RC-1 is stated at the arrangement a). In section 19 the label the check wrote in straight quotation marks in objection 2 is written ‘At once’, as the file writes labels. Both are declared in `verify_fix.py` and in section 18.

## 2. The statement the check did not agree with (V36), corrected

Section 16 item 3 and objection 4 said the clock rate takes its old value only in the limit of infinite distance. That is false as written: on D0-R under P13, a centre shift of a wave whose share is round about its centre, every other wave kept, leaves f⁺ = f⁻ on the whole plane through the midpoint of the shift and across it, at a finite separation (the check's (F1), exact). Section 16 item 3 and objection 4 now carry corollary 2's statement: the clock rate is unchanged only at infinite distance and where the change of the integral of f · dr from infinite distance is zero, a closed set with no interior point. That is the author's form, quoted at item 3 from `GR-Dec 3\chris_words\msg_1162_…txt`, word for word:

The author (3 December 2026, msg_1162): "N=1 ONLY in the special case at infinity or where there is a path of f dot dr where the integral is zero"

Corollary 2 (section 6) gains one sentence naming that author's form and the finite-separation plane.

## 3. Physics instruction 9: the list (what was weakened, where, why)

None of these narrowings assumes a premise of general relativity. They rest on this derivation's Lemma RO and A3.1, on Document 6's 5.3 and T8.6, and on mathematics. Each is written at its place with what was claimed, what stands and why.

1. **FDR-1's ‘on every rods’ (section 3, new paragraph; sections 1, 7, 16, objection 1).**
   - Stands: the identity holds for every rods. The step to the odds, and with it E, holds with w = 1/f: under CARRIER-VOL for every rods, or on CS-P15 in one grid.
   - With the platforms' own volume factor w = Γ_s = 1/Y_s, E stays exact on D0-R and on rods joined from one reference common to B's options.
   - On R4's line and the curvature readings the set is E_Γ := {B outside S : ln(Y_s⁻/Y_s⁺) takes a common value at all of B's occupied passing options}. On R4's line ln(w⁺/w⁻) = ½ ln((1 + 2ru⁺)/(1 + 2ru⁻)), which has the sign of δ′ (the check's (A4) to (A6)).
2. **The content of a centre shift (section 4, new paragraph; sections 1, 7, 14, 16).** It is A's integral of f · dr along D plus the change of A's amount that A3.1 asks, at the clock rates of A's new places (the check's (B3), (B4)).
3. **Lemma RO's class (section 5, new paragraph; section 1 row, sections 10, 11, 14, 16 item 4).** It holds under P13, or applied to e, with the shifted waves' amounts kept. With an amount changed as well, it is not yet understood (section 8 item 9).
4. **R4's line in SCALE (section 5, new paragraph; sections 1, 6, 7, 8 item 1, 9, 15, 16).**
   - It enters SCALE only for a collapse round both before and after. By Lemma RO no centre shift is round on both sides, except a rigid translation of the whole.
   - So for a collapse that moves a centre, the reach rests on a chosen reading of the side that is not round, not on the rulers on file (T8.6).
5. **False as written, corrected (V36, F7):** section 16 item 3 and objection 4, as section 2 above says.

My consistency edits that carry these narrowings to the sentences the check did not list:
- Section 3: ‘Whatever the rods’ became ‘With B's local factor w = 1/f, whatever the rods’.
- Section 1: the line ‘The statement OC-1 needs’ gains w = 1/f and ‘SCALE read before and after’.
- Section 1: the FDR-2 row's last sentence names the full content and ‘summed over the segment of arrangements’.
- Section 7: the first bullet's tail names the full content.
- Section 9: OC-1d's G1 cell reads ‘on every reading of the rods with SCALE read before and after’ in place of ‘on the rods on file’.
- Section 12: ‘for every rods’ now points to w = 1/f.
- Section 15: the open step also names section 8 item 7.

**Strengthened:**
- SCALE needs only one constant factor under P13, not a power of c. The check's Lean `levelset_interior_forces_same_density` carries it, and its script line (D3) gives K = c²/c_P (section 6, ‘On less than SCALE(n)’).
- Measure zero also holds on the rods joined from one reference and on R4's line for a round-to-round collapse (section 6, corollary 4; the check's F6, its (E2)). This fix's `fix_checks.py` (R1), (R2) test the two steps.

**Strengthened by this fix's Lean:**
- OC-1d (i) and the place-by-place companion now ask law (T) only off a closed set with empty interior.
- They ask SCALE only on the one set where it is used.
- The companion now gives c e⁻ = K e⁺ for every constant K; the earlier e⁻ = e⁺ is its case K = c.

**One reading of mine, for the next check** (section 5, the F4 paragraph, ‘Where the amounts kept is not an extra premise’):
- Take the shift of one wave A with every other wave kept. Under P13 the amounts are the 𝓜̃_X, whose sum is 𝓜, so A3.1 itself keeps 𝓜̃_A and Lemma RO applies with no further hypothesis. The check uses this in V36: ‘so λ = 1 by A3.1 under P13’.
- I wrote it so that the F4 narrowing does not read weaker than the mathematics. It is not independently checked.

**Conditions put back:** the three rows of correction 16.

**Unreviewed laws and imports the corrected results rest on:**
- H-P (HINT, through law (T)).
- SCALE (UNTRACED for the rods of the places; DERIVED per reading).
- P13 or its place-by-place form (UNTRACED).
- A top frequency (K-X.13 NOT FIXED) and A5 (UNTRACED).
- The read density's change at some place (UNTRACED in general, d2).
- The amounts kept in Lemma RO (UNTRACED, d2).
- P-WAVE-KEPT, CARRIER-VOL or CS-P15, OPT-PLACE, FILTER-KEPT, the odds' form, DRAW-AFTER, the outcome forms and ONLY-S (UNTRACED).
- Corollary A3's HOLD-E (HYPOTHESIS).
- The bridge's special relativity at a place (IMPORT, reduced).

## 4. The cards, as the corrected derivation carries them

**OC-1e · `reach_reciprocity`.**
- The Lean statement is unchanged (the check's V31, AGREE).
- Its class, `ContDiff ℝ 2 M` on the whole space, is narrower than the text's (a neighbourhood of the segment), and is named so.
- t labels arrangements, not a time.
- Readings it holds on: every rods, since it uses none. Its reading for a centre shift is the full content (F3).

**OC-1d, frozen as two statements (correction 18):**

```lean
theorem reach_levelset_continuation {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {fm fp ρm ρp Lm Lp : E → ℝ} {κ : ℝ} (hκ : κ ≠ 0) {Z : Set E} (hZc : IsClosed Z)
    (hZi : interior Z = ∅)
    (hTm : ∀ y, y ∉ Z → Lm y = κ * ρm y) (hTp : ∀ y, y ∉ Z → Lp y = κ * ρp y)
    (ham : AnalyticOnNhd ℝ ρm univ) (hap : AnalyticOnNhd ℝ ρp univ)
    {c K : ℝ} (hScale : EqOn Lm (fun y => K * Lp y) (interior {y | fm y = c * fp y} ∩ Zᶜ))
    (hint : (interior {y | fm y = c * fp y}).Nonempty) :
    ∀ y, ρm y = K * ρp y

theorem reach_levelset_no_interior {E : Type*} [NormedAddCommGroup E]
    [NormedSpace ℝ E] [MeasurableSpace E] (μ : Measure E)
    {fm fp ρm ρp Lm Lp : E → ℝ} {κ : ℝ} (hκ : κ ≠ 0) {Z : Set E} (hZc : IsClosed Z)
    (hZi : interior Z = ∅)
    (hTm : ∀ y, y ∉ Z → Lm y = κ * ρm y) (hTp : ∀ y, y ∉ Z → Lp y = κ * ρp y)
    (hScale : ∀ (V : Set E) (c : ℝ), IsOpen V → V ⊆ Zᶜ → 0 < c →
      EqOn fm (fun y => c * fp y) V → ∃ K : ℝ, EqOn Lm (fun y => K * Lp y) V)
    (ham : AnalyticOnNhd ℝ ρm univ) (hap : AnalyticOnNhd ℝ ρp univ)
    (hTot : ∫ y, ρm y ∂μ = ∫ y, ρp y ∂μ) (hne : ∫ y, ρp y ∂μ ≠ 0)
    {c : ℝ} (hc : 0 < c) (hint : (interior {y | fm y = c * fp y}).Nonempty) :
    ∀ y, ρm y = ρp y
```

- (ii) is the check's `levelset_interior_forces_same_density`, word for word; a `rfl` check in the scratch confirms it.
- Corollary `reach_no_interior_of_change`: the check's `no_interior_of_change` statement.
- Companion `reach_levelset_no_interior_placewise`: ρ̃ = f e, law (T) off Z, one constant K, giving c e⁻ = K e⁺ at every place.
- OC-1c (a) is the instance of (i) with K = c².
- The earlier card (cⁿ, law (T) at every place) is the instance of (ii) with Z empty and K = cⁿ. It stays in the backup and is not to freeze.

Readings it holds on, with each reading's K:

| Reading | K | Where it holds |
|---|---|---|
| D0-R | c² | every place |
| Rods joined from a reference carried with the region | c | every place |
| Rods joined from one reference not carried | c²/c_P | where f ≤ f_P |
| The curvature readings | c | where they have a value |
| R4's line | c | only for a collapse round on both sides |

- (ii) is the P13 form.
- Under the place-by-place reading, the companion closes where K = c, and on D0-R through DERIVE-C2's R4 at full strength. For any other K it closes for every collapse whose e after is no constant multiple of e before.
- For a collapse that moves a centre, the reading of the side that is not round is a choice (T8.6).

## 5. The Lean result

- **Command**, from `LEAN\patterns_codex2`: `lake env lean fix_c2_fdr/DeriveC2Fdr.lean`. Exit 0 in about 7 s. No `lake build`.
- **`#print axioms`**: all 11 statements on `propext`, `Classical.choice`, `Quot.sound` only, with no `sorry` (`fix_c2_fdr\compile.log`).
  - The check's three, carried in word for word under `CheckC2Fdr` from `CHECK-DERIVE-C2-FDR_work\CheckC2Fdr.lean`: `levelset_interior_forces_same_density`, `no_interior_of_change`, `member_with_change`.
  - This derivation's eight: `fdr_change`, `oc1_core`, `odds_unchanged_iff_reach_const`, `reach_reciprocity`, `reach_levelset_continuation`, `reach_levelset_no_interior`, `reach_no_interior_of_change`, `reach_levelset_no_interior_placewise`.
  - Also compiled: the `rfl` check that (ii) is the check's statement, and a member of (ii)'s class.
- The compiled copy is byte for byte the scratch in `derive_c2_fdr`.
- GENERAL or SPECIFIC (G10): every statement is GENERAL. It holds for every normed space of places, every closed set with empty interior, every constant K, every measure and every complete amount. G8 stays N = 2, S = W = T = 0.

## 6. Checks run on the corrected file (`verify_fix.py`, all PASS; `verify_fix_output.txt`)

- (A) Every new text appears exactly once (56 edits).
- (B) Every new text is in the check word for word, apart from the two declared changes.
- (C) None of the 91 old texts remains outside the new texts, and each stood once in the backup.
- (D) Each of the 23 corrections has its note.
- (E) The brief's listed words: 0 in our own sentences.
  - A listed word appears only inside the author's quoted words.
  - The phrase the brief bars for where clocks agree appears nowhere, quoted or not.
  - The project's `check_words.py` gives 0, `check_numbers.py` gives APPROX, CHOICE and VALUE 0, and `check_L.py` finds every mention beside the no-difference sentence.
- (F) 11 quotations of the author, each word for word in its own message with its date: msg_967, msg_1162, msg_1228, msg_1229, msg_1244, msg_1245, msg_1381.
  - `check_quotations.py` finds 0 missing in the archive of 12 November.
  - In `GR-Dec 3\chris_words` it finds 2 missing: both are msg_967, which is filed only in the archive of 12 November.
- (G) Section 16 item 3 and objection 4 carry corollary 2's statement, and msg_1162 is quoted at item 3.
- (H) Lemma RO is nowhere written as the author's.
- (I) The check's lists are in the file:
  - section 8 items 7 to 12 hold its ‘not yet understood’, word for word;
  - section 19 holds its audited objections (12 of 13 word for word; item 5 in correction 22's words) and its founded objections.
- (J) Both backups exist.
- At-once words in the derivation: 3. Each is general relativity's premise (section 12), an objection (section 19), or how rest amounts are laid out (section 2). Every change in the derivation's own sentences is at once.
- `fix_checks.py`: 3 lines, all True.

## 7. Edits beyond the 23, so the file stays consistent with itself

- **State line:** a ‘Corrected’ paragraph.
- **Section 1:** Lemma RO's row (P13 or e; the amounts kept); FDR-3's ‘Carried by’; the G8 line.
- **Section 6:**
  - In the divergence step a listed word became ‘vector functions’ (also in section 10).
  - The P13 and place-by-place proofs cite the corrected Lean.
  - Corollary 2 names the author's form and the finite-separation plane.
- **Section 8:** item 1 reads ‘for a collapse round on both sides’; items 7 to 12 hold the check's list.
- **Section 9:** OC-1d's G2 and G3 cells, and the G10 list.
- **Section 10:** the class of RC-1 row, the P13 row, the SCALE row, the Mathematics row.
- **Section 11:** the P13 row, and the unreviewed line's SCALE label.
- **Section 13:** the compile line, OC-1e's class and readings, and OC-1d's card (output, pseudo code, test, readings, Lean).
- **Section 14:** OC-1d (one constant; two steps), Lemma RO (its class), ‘Summed over the segment’.
- **Section 15:** the physics instruction 9 paragraph.
- **Section 16:** item 4 (Lemma RO, this derivation's, with its class) and new item 6.
- **Section 17:** items 1 and 4.
- **For Codex:** OC-1d's two statements.
- **Section 18:** the check's files and the fix's files.
- **Section 19:** the header note, and the founded objections with where each is met.

## 8. For the author

A collapse changes the odds of every other wave at once, except a wave whose occupied options all sit where the change of the integral of f · dr from infinity takes the same value. This holds for every rulers when the odds are read against the carrier of A's energy factor, 1/f; with the platforms' own volume factor the exceptional set is a different one on R4's line and the curvature readings. On every reading of the rulers whose rods answer ‘every clock of a region times one factor’ with one constant factor, read before and after, with every share real-analytic and under P13, a collapse that changes the read density leaves no region at any separation with its clocks as they were. Those readings are D0-R, the rods joined from a reference, the curvature readings, and R4's line when the arrangement is round before and after. The clocks are unchanged only at infinity and where the change of the integral of f · dr is zero, a set with no interior point that can lie at a finite separation, and no size is claimed. Your round rulers cover only one side of a collapse that moves a centre, so there the reach rests on a chosen reading of the side that is not round, not on the rulers on file.

## 9. For the controller

- **Freeze:**
  - OC-1e `reach_reciprocity`, unchanged.
  - OC-1d as (i) `reach_levelset_continuation` and (ii) `reach_levelset_no_interior`, which is the check's statement, with `reach_no_interior_of_change` and `reach_levelset_no_interior_placewise` (section 13 of the derivation; scratch `derive_c2_fdr\DeriveC2Fdr.lean`).
- **For the next check:** the one reading this fix adds (section 5, ‘Where the amounts kept is not an extra premise’), and the place-by-place companion's K form.
- **Not yet understood** (section 8 items 7 to 12):
  - the rods of the side that is not round (T8.6);
  - which local factor the odds read;
  - Lemma RO with amounts moved among several waves, or read place by place;
  - outcomes past the sufficient conditions;
  - FDR-3's converse off D0-R;
  - real-analytic f on the curvature readings.
