**State, Sat 5 Dec 2026, 22:56 PST (by `date`): DONE.** CHECK-LIB-ROLLS-OCCUR-AT, the first independent review of `CollapseFromObservation\ConservationAxiom.lean` as repaired today (SPEC `object-collapse`, a1 REV-LEAN-COL). I wrote none of it. Read whole: the module, CHECK-DRAFT-COLLAPSE-DECAY (C1, K1, K1b, K4 to K6, sections 8 and 9), the checker's K statements (`patterns_codex2\check_collapse_decay\CollapseDecayCheck.lean` 725 to 977), LEAN-ROLLS-OCCUR-AT_HANDBACK and its work folder (both `.before` files, `old_from_new.lean`, `check_axioms.lean`), `CollapseAxiom.lean` (1 to 110, 285 to 469), `Handedness.lean` (420 to 505, and the diff against its `.before`), COL-14 of the v0.3 candidate and the diff against `.before_rolls_at.md`, the `object-collapse` SPEC (lines 1 to 5, 3.4, the a-list, the closing lists), the CFO README (CONSERVATION-AXIOM section, 1032 to 1065, and lines 978 to 1028), registry 2.1 and 2.2 (`THINGS_THAT_JUST_ARE.md` v0.7), A5 and C4 of `PRINCIPLES_DRAFT_v0.6.md`, and the published page `AXIOMS_GR_v0.1.html` (lines 34 to 46, 279 to 284, 840 to 845, the row of line 1003).

**Headline.** The repair does what it says, in Lean: every compile exit 0, every declaration on `propext`, `Classical.choice`, `Quot.sound` only, kernel replay exit 0. **Verdicts: 1 AGREE AFTER CORRECTION (wording), 2 AGREE AFTER CORRECTION (wording), 3 AGREE, 4 AGREE, 5 AGREE AFTER CORRECTION (wording; the published sentence IS carried, with a nonzero signed charge), 6 the README DOES NOT AGREE with the module: replacement text C8, 7 AGREE (no other module).** No statement of the module needs to change; every correction is a docstring, header, README, COL-14 or page line. My member of point 3 (three options, the parent's wave on two faces, a signed total −1/+1 and a second total) compiles, and so does a general form: at one input, or over any stated class S of inputs, the axiom with ROLLS-OCCUR holds for some `Occurs` **exactly when** every conserved reading meets the face condition there (R6). Nothing of the theory is weakened; two of my corrections narrow sentences to what the Lean proves (C4, C6), named below under rule 9.

# CHECK-LIB-ROLLS-OCCUR-AT

## 0. What was checked, and how

Folder `LEAN\patterns_codex2\check_lib_rolls_at\` (mine; nothing written in `patterns`, `patterns_codex`, `gemini` or `patterns_codex2\Drafts`). One Lean run at a time (no other Lean was running; 13.6 GB free). Every compile was `lake -d LEAN\patterns env lean -DautoImplicit=false -DrelaxedAutoImplicit=false -Dweak.linter.mathlibStandardSet=true -DmaxSynthPendingDepth=3 <file>`, the root's `leanOptions`, so the Mathlib style linters ran (they fired on my own long lines, so they were live).

| Run | File | sha256 (16) | Result |
|---|---|---|---|
| 1 | `ConservationAxiom_copy.lean`, byte-identical to the module | `ffbe1ff828c290f3` | exit 0, **no message** (no warning, no long line), 6 s |
| 2 | the copy plus `#print axioms` for every declaration and a list of every non-internal declaration the file adds | `97599a59aa6361fb` | exit 0; exactly 10 declarations (`Conservation`, `RollsOccurAt`, the four theorems, `RollsOccur`, `rollsOccurAt_of_rollsOccur`, `rollsOccur_degenerate`, `rollsOccurAt_nonvacuous`); all 10 on `[propext, Classical.choice, Quot.sound]` |
| 3 | `Handedness_copy.lean`, byte-identical to `Handedness.lean` | `dd45e47e53bbaf91` | exit 0; three long-line warnings at lines 7, 10, 13 (the header's quotations, unchanged since 1 December); none near `separation_test` |
| 4 | `CheckLibRollsAt.lean`, my statements R1 to R6 against the built root | `c6ac9671a91bb1c4` | exit 0, no warning, 19 `#print axioms` lines, all `[propext, Classical.choice, Quot.sound]`, no `sorry` |
| 5 | `lake env leanchecker CollapseFromObservation.ConservationAxiom` (kernel replay of the built module; reads, writes nothing) | | exit 0, no message, 19 s |

The built olean (22:02:36) is newer than the source (22:02:22); the source hashes match the hand-back's "after" values. `grep` finds no `sorry`, `admit`, `native_decide` or `axiom` declaration in the module.

## 1. Premises audited first

| Premise | Where used | Module's label | Audit |
|---|---|---|---|
| A3 as `Conservation Occurs Conserved` | the four theorems, R2 to R6 | the author's AXIOM (msg_955, msg_963, A3; msg_966); per-roll reading UNTRACED | right |
| ROLLS-OCCUR at the input `b` (`RollsOccurAt`) | the four theorems; `separation_test` | registry 2.1, first clause, said of the wave that collapses (A5); the dice clause SUPPORT (msg_55, msg_919, HINT); UNTRACED as a formalization | right; two points of wording (C1, C2) |
| `Roll` = HAPPENS (`SharesSumOne c`), WHOLE-OPTIONS (`WholeShares c`), SUPPORT (`OnDice`) | through `keeps_on_every_roll_iff` | UNTRACED readings (COLLAPSE-AXIOM) | right; its physics state (outcome form (a), retired as physics, RC-6) is carried by COL-14, not by the module, which is mathematics |
| COUNT-FORM (`wtotal`) | everywhere | UNTRACED | right |
| `RollsOccur` (every input vector) | only `rollsOccurAt_of_rollsOccur`, `rollsOccur_degenerate`, `rollsOccurAt_nonvacuous` (to show the implication and the degeneracy) | DEGENERATE with `Conservation` | right: no result about the theory rests on it |

**Law list.** No new law. The module rests on A3's per-roll reading, ROLLS-OCCUR's reading, `Roll`'s three readings and COUNT-FORM (all UNTRACED formal readings; A3 itself is the author's axiom, ROLLS-OCCUR's content registry 2.1 with msg_55). No IMPORT. No premise of general relativity is used; the first paper appears nowhere. No observed number enters: the numbers of my members (3/5, 4/5, −1, 1, 2, 7/25) are exact rationals of a mathematical member, not values of the theory.

## 2. The seven verdicts

### 1. Is `RollsOccurAt passes Occurs b` the formal reading of "the collapse occurs and it rolls the dice", said of the wave that collapses? Labelled UNTRACED? The dice clause's source named?

**AGREE AFTER CORRECTION (C1, C2, C3).**
- The reading is right in form: `∀ c, Roll passes b c → Occurs b c`, at the one input `b`, the wave whose collapse is in question. The four theorems take it as a hypothesis at that `b`, so each speaks of a wave at which the collapse occurs.
- Sources, as they stand on file: registry 2.1 (v0.7) "keeps that the collapse occurs"; it does not contain the words "rolls the dice". Those are msg_55's ("Collapse rolls the dice", HINT). The module attributes the two parts correctly: "occurs (registry entry 2.1, first clause, just is), and it rolls the dice (msg_55)" (docstring, line 62 to 63); header line 23 to 25 adds A5 ("The collapse occurs, as finely as granularity allows, at all times", registry 2.1 to 2.3: checked) and "the dice clause is COLLAPSE-AXIOM's SUPPORT (msg_55 and msg_919, HINT; UNTRACED as a formalization)". **UNTRACED as a formalization: yes, in the header (line 25) and the docstring (line 64).** **The dice clause's source: named (msg_55; msg_919).**
- C1 (wording of `Occurs`). `Conservation`'s docstring reads `Occurs b c` as "the input `b` is followed in nature by the outcome `c`". At a wave on two passing faces, `RollsOccurAt` makes `Occurs b e_0` and `Occurs b e_1` both hold (my member: `Roll passes3 b3 (Pi.single 0 1)` and `Roll passes3 b3 (Pi.single 1 1)`, both in `Occurs3`). One collapse lands on one face. So the reading the hypothesis needs is "the collapse of `b` **can** have the outcome `c`"; read as "the one outcome that happened", `RollsOccurAt` could hold only at inputs with one roll, the whole inputs, where the axiom is not needed (`dice_keeps_on_whole`). The Lean is unchanged by this; the gloss should say it.
- C2 (which direction comes from where). SUPPORT, inside `Roll` (`OnDice`), says the outcome lands **only** on faces with positive odds. `RollsOccurAt` adds the converse: **every** such face is an outcome the collapse can have. That converse is the content of "Collapse rolls the dice" (msg_55): a die can land on each face it has. The header should name the two directions and their sources.
- C3. COL-14's label names only REGISTRY 2.1 for `RollsOccurAt`'s content: the dice clause and its source (msg_55, msg_919, HINT) are missing there (the module and the SPEC's 3.4 (ii) have them).

### 2. Do the four theorems carry at least what the old ones did? Is every old statement a one-line consequence? Does `conservation_axiom_needed_and_sufficient` still say what its name says?

**AGREE AFTER CORRECTION (C5, wording only).**
- Names kept: all four. Conclusions: identical to the old ones. Hypotheses: `RollsOccurAt passes Occurs b` in place of `RollsOccur passes Occurs`, which is weaker (`rollsOccurAt_of_rollsOccur`). So each is at least as strong, and strictly stronger in content: the old hypotheses with a nonzero conserved reading and one passing option are unsatisfiable (`rollsOccur_degenerate`), the new ones are not (`rollsOccurAt_nonvacuous`; R3; R6). The argument order changed (`b` before `hocc`); the only caller, `separation_test`, was moved.
- One-line consequences: **yes, compiled independently** (R2, my own text against the `.before` signatures, lines 65 to 68, 75 to 79, 86 to 90, 97 to 102): each old statement is one term, the new theorem applied to `rollsOccurAt_of_rollsOccur hocc b`; for `conservation_axiom_needed_and_sufficient` both conjuncts come from the new theorem (the second at `b := 0`).
- The name: the first conjunct is "sufficient", now per input; the second conjunct, "needed", is unchanged (`dice_does_not_imply_keeps`: some normalized two-face input has a roll that changes the count). So the name says what it said. But the words "**at each input**" (header line 41, docstring line 101) do not hold of the needed half: at a whole input the axiom is not needed (`dice_keeps_on_whole`, which the header itself states two lines earlier). The needed half holds at each normalized input on two occupied faces, one of them passing: compiled as R5 (`R5_needed_at`, general in `n`, from `mixed_every_whole_outcome_changes` and `single_is_roll`; SPEC 3.4 (iii) already names this general counterexample, with `dice_does_not_imply_keeps` its two-face instance). C5 gives the words; R5 is offered to GATE-COL (a2) as the general form under the proof gate (rule 12), not as a required change.

### 3. `rollsOccur_degenerate` is exactly K1? `rollsOccurAt_nonvacuous` exhibits `Conservation`, `RollsOccurAt` at the parent's wave and a NONZERO conserved total together?

**AGREE (both).**
- **Exactly K1: yes.** R1: K1's statement copied from `CollapseDecayCheck.lean` 733 to 736 is proved by `rollsOccur_degenerate` in one application (`R1_K1_from_library`), and the two propositions are one term up to which binders are implicit (`R1_same_proposition`, by `rfl`). The library's proof is K1's proof with two `simp` sets shortened. Credited to CHECK-DRAFT-COLLAPSE-DECAY in its docstring.
- **`rollsOccurAt_nonvacuous`: yes.** Its statement (the `#check` in run 4) has, in one conjunction: every option passes, `SharesSumOne b`, `Conservation Occurs Conserved`, `RollsOccurAt passes Occurs b`, a roll from `b`, `Conserved q`, `wtotal q b ≠ 0` (it is 1), `q 0 ≠ q 1` (1 and 2), and no `Occurs'` with the universal reading. It is K5's two-option member. Two remarks, neither a fault: (a) its parent's wave is whole (`e_0`), so its `Conservation` is `dice_keeps_on_whole` and needs none of the axiom's content; (b) its reading is positive, not signed. My member (section 3) covers both: the parent's wave is on two faces, not whole, and one reading is signed.
- C7 (recommended): one sentence in its docstring naming (a).

### 4. Is `Handedness.separation_test` stronger or the same, never weaker?

**AGREE: stronger.** The diff against `Handedness.lean.before` changes only the hypothesis `roll` (`RollsOccur passes occurs` to `RollsOccurAt passes occurs b`, at the same `b` as `occupied` and the conclusion), the one call (`face_condition_of_conservation … hc b roll hq`) and the docstring. The conclusion is word for word the same. R4 compiles the old statement from the new one in one term (`rollsOccurAt_of_rollsOccur roll b`). The byte-identical copy compiles (run 3); `#print axioms` standard.

### 5. Is the header true to the code? Is the published sentence carried for real particles, with a nonzero charge?

**Header: AGREE AFTER CORRECTION (C1, C2, C4, C5, C6).** Checked sentence by sentence against the code: the AXIOM bullet, the ROLLS-OCCUR bullet (modulo C1, C2), Theorems 1 and 2, "No Lean `axiom` declaration … `#print axioms` stays at propext, Classical.choice and Quot.sound" (run 2: all 10), and the section on the universal reading (K1's two inputs; K1b; the weaker hypothesis; non-vacuity) are true to the code. Three sentences say more than the Lean proves:
- lines 34 to 36 (and docstring 90 to 92): "a superposition spans only faces with the same conserved totals": `faces_agree_of_conservation` takes `passes j`, `passes k`; faces the wave occupies that granularity removes are not constrained (C4);
- line 41 and docstring 101: "at each input" on the needed half (C5, verdict 2);
- lines 119 to 121: "any nonzero conserved total … made their hypotheses unsatisfiable": only once one option passes (`rollsOccur_degenerate` takes `passes j`); with no passing option there is no roll and the old hypotheses hold vacuously (C6).

**The published sentence: AGREE, it is carried, with a nonzero and signed charge.** The page (`AXIOMS_GR_v0.1.html` lines 44 and 283, under A3's "Charge and the signed baryon count"): "The totals of the readings are kept in every collapse (C4; `collapse_keeps_of_conservation`)"; line 844: "The collapse moves content and never removes it (C4; …)".
- Every collapse has its input, the wave that collapses; registry 2.1 with msg_55's dice clause is `RollsOccurAt` at that input; with A3 (charge and the signed baryon count among the conserved readings), the repaired `collapse_keeps_of_conservation` gives `wtotal q c = wtotal q b` on every roll from it. Before the repair the sentence was carried only by zero readings once one option passes (K1).
- With a nonzero charge: R3 (`R3_member`, `R3_keeps_on_member`): a signed total −1 kept on every roll from a parent on two faces, a second total 1 kept too. In the general case, R6: for **every** normalized wave and **every** value `Q` that one particle's charge has at every place its wave occupies, the repaired hypotheses hold (`R6_every_normalized_wave`); and with `Q ≠ 0` they **force** the wave that collapses to be normalized once it occupies one passing face (`R6_normalized_of_hypotheses`, DERIVED on the UNTRACED readings): the computation that made the universal reading degenerate (input 2·e_j) becomes, at one input, the normalization of that input.
- What it rests on (labels, not a weakening): A3 (AXIOM; per-roll reading UNTRACED) and ROLLS-OCCUR's reading (UNTRACED), nothing else. Theorem 2's conclusion is A3 applied to the roll (`hax q hq b c (hocc c hc)` would prove it in one term); what the Lean adds beyond A3 is Theorem 1, the face condition, which is the structure msg_963 asked for. The outcome form is `Roll`, which COL-14 marks "retired (RC-6): to be restated on the author's model once the collapse is fully defined"; A3 itself states the keeping per outcome with no outcome form (SPEC 3.4 (i)). Both are the library's existing labels; the repair changes neither.
- One stale cell on the page: line 1003, "Line today: 75" for `collapse_keeps_of_conservation`; it is now 82 (C10). The name is kept, so the citation stands.

### 6. The CFO README on ROLLS-OCCUR

**The README as it stands DOES NOT AGREE with the module** (the step: lines 1042 and 1055 state `RollsOccur`, every roll the dice allows from every input, as the premise; lines 1043 to 1046 state the theorems without the input; line 1064 counts "4 theorems"; lines 1041, 1042, 1054, 1055 use the retired word for the collapse six times, msg_990). **AGREE AFTER CORRECTION: the exact replacement text is C8.** It also answers the SPEC's a7.

### 7. Does any other module of the patterns root still use the universal `RollsOccur` as a hypothesis?

**AGREE: none.** `grep -rn --exclude-dir=reports --exclude-dir=.lake --include='*.lean' "RollsOccur\|rollsOccur"` over `LEAN\patterns` (385 Lean files outside `reports\` and `.lake\`): only `ConservationAxiom.lean` (the definition, the implication, the degeneracy and the non-vacuity) and `Handedness.lean` (the repaired hypothesis `RollsOccurAt`, line 492, and its docstring). A search for the universal form written inline (`∀ b c, Roll … → Occurs …`, `∀ x y, roll x y → occurs x y`) finds only the module's own definitions. The only importers of `ConservationAxiom` are `Handedness.lean` and the aggregate `CollapseFromObservation.lean`; `CollapseAxiom.lean` line 52 names `face_condition_of_conservation` in prose, still true.
Outside the Lean, the same search over every other file type (outside `reports\` and `.lake\`) finds the universal form stated in prose, listed for the project manager (C11): the CFO README (3); `wf\pages\electric\article\` (Electric_Charge_Article v0.1 and v0.2, 3 each; `parts\` and `parts_v02\` p05, p06, p09, 1 each); `wf\pages\gr1_conservation_and_einsteins_equations\article\` (`Conservation_Does_Not_Imply_Einsteins_Equations_v0.1.html` 11, among them card A.14 "RollsOccur · def INPUT · used by: collapse_keeps_of_conservation"; `cards.json` 9; `parts\` p06 4, p07 1, p08 1, p09 2, p12 3, `p06_s4.tmpl.html` 1; `cards_list.txt`, `cards_order.json` 1 each; `tools\extract_cards.py` 1, `gen_cards.py` 3); `wf\pages\master_the_whole_story\review_work\GR1.txt` (11); `wf\specs\electric\Electric_Charge_TECHNICAL_SPEC_v0.1.html` and its two `broken\` copies (2 each); `wf\specs\tools_sp2\sp2_entries.json` (1), `sp2_units.json` (2). Not searched by the brief's rule: `patterns\reports\` (the hand-back lists `reports\unified\axioms_premises\`, 9 files).

## 3. The member of point 3, in Lean

Three options, every one passing; the parent's wave on options 0 and 1 (shares 9/25 and 16/25), not whole; two conserved readings, the signed `qQ = (−1, −1, +1)` and `qB = (1, 1, 2)`; `Occurs` the rolls from the parent's wave. A different construction from the library's witness (three options, a parent on two faces, two readings); it uses only the library's definitions and lemmas. Mathematics only: a member of the class, not a case of the theory.

```lean
def passes3 : Fin 3 → Prop := fun _ => True
noncomputable def b3 : Fin 3 → ℂ := ![((3 / 5 : ℝ) : ℂ), ((4 / 5 : ℝ) : ℂ), 0]
def qQ : Fin 3 → ℝ := ![-1, -1, 1]
def qB : Fin 3 → ℝ := ![1, 1, 2]
def Conserved3 (q : Fin 3 → ℝ) : Prop := q = qQ ∨ q = qB
def Occurs3 (b c : Fin 3 → ℂ) : Prop := b = b3 ∧ Roll passes3 b c
noncomputable def b3' : Fin 3 → ℂ := ![((3 / 5 : ℝ) : ℂ), 0, ((4 / 5 : ℝ) : ℂ)]

theorem b3_zero_ne : b3 0 ≠ 0 := by norm_num [b3]
theorem b3_one_ne : b3 1 ≠ 0 := by norm_num [b3]
theorem b3_sum : SharesSumOne b3 := by
  simp only [SharesSumOne, Fin.sum_univ_three, b3]
  simp
  norm_num
theorem wtotal_qQ_b3 : wtotal qQ b3 = -1 := by
  simp only [wtotal, Fin.sum_univ_three, b3, qQ]
  simp
  norm_num
theorem wtotal_qB_b3 : wtotal qB b3 = 1 := by
  simp only [wtotal, Fin.sum_univ_three, b3, qB]
  simp
  norm_num

theorem face3 {q : Fin 3 → ℝ} (hq : Conserved3 q) : FaceCondition passes3 q b3 := by
  intro j _ hb
  rcases hq with rfl | rfl
  · rw [wtotal_qQ_b3]
    fin_cases j
    · rfl
    · rfl
    · exact absurd (by simp [b3]) hb
  · rw [wtotal_qB_b3]
    fin_cases j
    · rfl
    · rfl
    · exact absurd (by simp [b3]) hb

theorem conservation3 : Conservation Occurs3 Conserved3 := by
  rintro q hq b c ⟨rfl, hc⟩
  exact (keeps_on_every_roll_iff passes3 q b3).mpr (face3 hq) c hc

theorem rollsAt3 : RollsOccurAt passes3 Occurs3 b3 := fun _ hc => ⟨rfl, hc⟩

theorem R3_member :
    ∃ (passes : Fin 3 → Prop) (Occurs : (Fin 3 → ℂ) → (Fin 3 → ℂ) → Prop)
      (Conserved : (Fin 3 → ℝ) → Prop) (b : Fin 3 → ℂ) (q r : Fin 3 → ℝ),
      (∀ j, passes j) ∧ SharesSumOne b ∧ b 0 ≠ 0 ∧ b 1 ≠ 0 ∧ ¬ WholeShares b ∧
      Conservation Occurs Conserved ∧ RollsOccurAt passes Occurs b ∧
      Roll passes b (Pi.single 0 1) ∧ Roll passes b (Pi.single 1 1) ∧
      Conserved q ∧ Conserved r ∧ q ≠ r ∧ wtotal q b = -1 ∧ wtotal r b = 1 ∧
      q 0 < 0 ∧ 0 < q 2 ∧ q 2 ≠ wtotal q b ∧
      wtotal ![0, 1, 0] (Pi.single 0 1) ≠ wtotal ![0, 1, 0] b ∧
      (¬ ∃ Occurs' : (Fin 3 → ℂ) → (Fin 3 → ℂ) → Prop,
        Conservation Occurs' Conserved ∧ RollsOccur passes Occurs') ∧
      (¬ ∃ Occurs' : (Fin 3 → ℂ) → (Fin 3 → ℂ) → Prop,
        Conservation Occurs' Conserved ∧
          ∀ b' c, SharesSumOne b' → Roll passes b' c → Occurs' b' c) := by
  refine ⟨passes3, Occurs3, Conserved3, b3, qQ, qB, fun _ => trivial, b3_sum, b3_zero_ne,
    b3_one_ne, ?_, conservation3, rollsAt3, single_is_roll trivial b3_zero_ne,
    single_is_roll trivial b3_one_ne, Or.inl rfl, Or.inr rfl, ?_, wtotal_qQ_b3, wtotal_qB_b3,
    ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro h
    rcases h 0 with h0 | h0
    · simp [b3] at h0
    · simp [b3] at h0
      norm_num at h0
  · intro h
    have h0 := congrFun h 0
    norm_num [qQ, qB] at h0
  · norm_num [qQ]
  · norm_num [qQ]
  · rw [wtotal_qQ_b3]
    norm_num [qQ]
  · simp only [wtotal, Fin.sum_univ_three, b3]
    simp
    norm_num
  · rintro ⟨O, hax, hocc⟩
    have h := rollsOccur_degenerate passes3 O Conserved3 hax hocc (q := qQ) (Or.inl rfl)
      (j := 0) trivial 0
    norm_num [qQ] at h
  · rintro ⟨O, hax, hocc⟩
    have hn : SharesSumOne b3' := by
      simp only [SharesSumOne, Fin.sum_univ_three, b3']
      simp
      norm_num
    have hr : Roll passes3 b3' (Pi.single 0 1) := single_is_roll trivial (by norm_num [b3'])
    have e := hax qQ (Or.inl rfl) _ _ (hocc _ _ hn hr)
    have l : wtotal qQ (Pi.single 0 1) = -1 := by
      simp only [wtotal, Fin.sum_univ_three]
      simp [qQ]
    have r : wtotal qQ b3' = 7 / 25 := by
      simp only [wtotal, Fin.sum_univ_three, b3', qQ]
      simp
      norm_num
    rw [l, r] at e
    norm_num at e

theorem R3_keeps_on_member (c : Fin 3 → ℂ) (hc : Roll passes3 b3 c) :
    wtotal qQ c = -1 ∧ wtotal qB c = 1 := by
  constructor
  · rw [← wtotal_qQ_b3]
    exact collapse_keeps_of_conservation passes3 Occurs3 Conserved3 conservation3 b3 rollsAt3
      (Or.inl rfl) c hc
  · rw [← wtotal_qB_b3]
    exact collapse_keeps_of_conservation passes3 Occurs3 Conserved3 conservation3 b3 rollsAt3
      (Or.inr rfl) c hc
```

What it shows, conjunct by conjunct: the parent's wave is normalized, occupies two faces and is not whole (so the axiom's content is used: `dice_keeps_on_whole` does not apply); A3 and ROLLS-OCCUR at it hold; two distinct rolls exist; two distinct conserved readings, one signed, with parent totals −1 and 1; a passing option (2) carries a different value of the signed total (+1), which the face condition keeps the wave off; a roll changes the share of option 1 (16/25 to 0), a reading that is not conserved, so the collapse moves content while both conserved totals are kept; no `Occurs'` gives A3 with ROLLS-OCCUR over every input vector (K1) **or over every normalized input** (K1b, input (3/5)e_0 + (4/5)e_2: −1 against 7/25). `R3_keeps_on_member` is the repaired Theorem 2 on it: total −1 and total 1 kept on every roll. All in `CheckLibRollsAt.lean` (run 4).

## 4. The other scratch statements (R1, R2, R4 as in section 2; R5, R6 general)

- **R5 `R5_needed_at`** (general in `n`): at every normalized input occupying faces `j ≠ k`, `j` passing, some roll changes the modal total with reading 1 on face `k`. The needed half at each such input (verdict 2, C5).
- **R6 `R6_class_on_iff`** (general in `n`, `passes`, `Conserved` and a class `S` of inputs): `(∃ Occurs, Conservation Occurs Conserved ∧ ∀ b, S b → RollsOccurAt passes Occurs b) ↔ ∀ b, S b → ∀ q, Conserved q → FaceCondition passes q b`. `R6_class_at_iff` is S = {b}. So the class the repaired theorems speak of is exactly the face condition at the input, and CHECK-DRAFT-COLLAPSE-DECAY's section 8 item 1 ("ROLLS-OCCUR at the actual parent wave or over a stated class of prepared waves") has its mathematical answer for every S: the class is non-empty exactly when every conserved reading meets the face condition at every wave of S. S = every input vector forces zero readings (K1), S = every normalized input forces one value at every option (K1b), S = the wave that collapses gives the face condition there and nothing more.
- **R6 `R6_constant_face_iff`, `R6_every_normalized_wave`, `R6_normalized_of_hypotheses`**: for a reading with one value `Q ≠ 0` on every face, the face condition at `b` (one passing face occupied) holds exactly when `b`'s shares add up to one; so every normalized wave is a member, with any such `Q`; and the repaired hypotheses with such a reading force the wave that collapses to be normalized.

For GATE-COL (a2), under the proof gate (rule 12): `rollsOccurAt_nonvacuous` is an existence statement witnessed by one two-option instance; `R6_class_on_iff` and `R6_every_normalized_wave` are its general forms. Offered, not required: the controller decides with the gate audit.

## 5. Corrections (numbered; place, old words, new words, why)

- **C1.** `ConservationAxiom.lean` lines 55 to 56 (`Conservation`'s docstring). Old: "`Occurs b c` says that the input `b` is followed in nature by the outcome `c`." New: "`Occurs b c` says that the collapse of the input `b` can have the outcome `c` in nature: one collapse lands on one face, and `Occurs b c` holds for every outcome its collapse can have." And lines 62 to 64 (`RollsOccurAt`'s docstring). Old: "and it rolls the dice (msg_55): every roll the dice allows from `b` occurs." New: "and it rolls the dice (msg_55, HINT): every roll the dice allows from `b` is an outcome its collapse can have." Why: verdict 1; at a wave on two passing faces `RollsOccurAt` puts two outcomes in `Occurs` (R3), and one collapse has one; read as the one outcome that happened, the hypothesis would hold only at whole inputs. No Lean statement changes; the reading stays UNTRACED.
- **C2.** Header lines 21 to 26. After "(msg_55 and msg_919, HINT; UNTRACED as a formalization)." add: "SUPPORT, inside `Roll`, says the outcome lands only on faces with positive odds; ROLLS-OCCUR adds the converse, that each such face is an outcome the collapse of `b` can have (msg_55, "Collapse rolls the dice": a die can land on each face it has; HINT)." Why: verdict 1; the two directions have different places in the Lean and the law list should see both.
- **C3.** `library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` line 258 (COL-14). Old: "RollsOccurAt's content REGISTRY 2.1 (first clause, said of the wave that collapses), its formal reading UNTRACED." New: "RollsOccurAt's content REGISTRY 2.1 (first clause, said of the wave that collapses) with the dice clause (SUPPORT, msg_55 and msg_919, HINT; msg_55 "Collapse rolls the dice", HINT), its formal reading UNTRACED." Same line, old: "Theorem 1, at every input b with `RollsOccurAt passes Occurs b`: ∀ j, passes j → b j ≠ 0 → q j = wtotal q b" New: "Theorem 1, at every input b with `RollsOccurAt passes Occurs b`, for every conserved q: ∀ j, passes j → b j ≠ 0 → q j = wtotal q b". Its Lean line numbers (:58, :66, :72, :82, :93, :104, :132, :137, :146, :185; CollapseAxiom :386, :418, :457) are right. Why: verdict 1 (registry 2.1 does not contain the dice words); the reading q is bound in the Lean (`Conserved q`).
- **C4.** Header lines 34 to 36. Old: "A consequence of Theorem 1 (`faces_agree_of_conservation`): two faces the dice can land on carry the same value of every conserved total. With the axiom, a superposition spans only faces with the same conserved totals." New: "A consequence of Theorem 1 (`faces_agree_of_conservation`): at an input where ROLLS-OCCUR holds, two faces the dice can land on carry the same value of every conserved total. With the axiom, the faces a superposition occupies that granularity passes carry the same conserved totals." Docstring lines 90 to 92. Old: ": a superposition spans only faces with the same conserved totals." New: ": the faces the superposition `b` occupies that granularity passes carry the same conserved totals." Why: the theorem takes `passes j` and `passes k`; a face the wave occupies that granularity removes is not a face the dice can land on, and A3 per roll says nothing about it. The same sentence is in `PRINCIPLES_DRAFT_v0.6.md` C4, Level 2 ("the wave spans only options with the same conserved totals"): for the author's yes, not changed here.
- **C5.** Header lines 40 to 42. Old: "Both halves together, at each input: `conservation_axiom_needed_and_sufficient`." New: "Both halves together: `conservation_axiom_needed_and_sufficient`, sufficient at each input where ROLLS-OCCUR holds, and needed in that HAPPENS, WHOLE-OPTIONS and the dice clause do not give keeping (`dice_does_not_imply_keeps`, on two faces; at every normalized input on two occupied faces, one of them passing, some roll changes the other face's share: `mixed_every_whole_outcome_changes` with `single_is_roll`)." Docstring lines 101 to 103. Old: "**Needed and sufficient, at each input.** With the axiom of conservation and ROLLS-OCCUR at the input `b`, every roll from `b` keeps every conserved total. Without the axiom, …" New: "**Needed and sufficient.** Sufficient at each input: with the axiom of conservation and ROLLS-OCCUR at the input `b`, every roll from `b` keeps every conserved total. Needed: without the axiom, …" (rest unchanged). Why: verdict 2; at a whole input the axiom is not needed (`dice_keeps_on_whole`).
- **C6.** Lines 119 to 121. Old: "So the four theorems above, in their earlier form on it, held only for zero conserved readings, and any nonzero conserved total (an electric charge) made their hypotheses unsatisfiable." New: "So the four theorems above, in their earlier form on it, held only for zero conserved readings once one option passes granularity, and any nonzero conserved total (an electric charge) made their hypotheses unsatisfiable with one passing option (with none there is no roll at all)." Why: `rollsOccur_degenerate` takes `passes j`; with no passing option no `Roll` exists (`SharesSumOne c` needs an occupied face, `OnDice` needs it to pass), `RollsOccur` holds vacuously and `Conservation` holds with an empty `Occurs`, for any reading.
- **C7** (recommended). `rollsOccurAt_nonvacuous` docstring, after "differs between the options.": "The parent's wave here is whole, so `Conservation` holds without the axiom's content (`dice_keeps_on_whole`); a member whose parent occupies two faces, with a signed total, is CHECK-LIB-ROLLS-OCCUR-AT's R3." Why: verdict 3.
- **C8.** CFO README (`LEAN\patterns\collapse\collapse-from-observation\README.md`), CONSERVATION-AXIOM section. Replace line 1034 with:
  > *1 December 2026. One module, `CollapseFromObservation/ConservationAxiom.lean`, written by the session (Claude) and brought in line with COLLAPSE-AXIOM in that unit's edit round; no Codex run. 5 December 2026: ROLLS-OCCUR read at the input that collapses (LEAN-ROLLS-OCCUR-AT, on CHECK-DRAFT-COLLAPSE-DECAY's C1 and K1); first independent review: CHECK-LIB-ROLLS-OCCUR-AT.*

  Replace lines 1041 to 1046 with:
  > - AXIOM, the conservation laws (`Conservation`): every pair of an input and an outcome that occurs keeps every conserved total. For the collapse, such a pair is one roll: the wave that collapses and an outcome its collapse can have.
  > - ROLLS-OCCUR at the input `b` (`RollsOccurAt passes Occurs b`): the collapse of the wave `b` occurs, and it rolls the dice, so every roll the dice allows from `b` is a pair that occurs. It is read at the wave that collapses, not over every input vector (last item).
  > - Theorem 1, the face condition (`face_condition_of_conservation`): at an input where ROLLS-OCCUR holds, every face the dice can land on (the incoming wave occupies it and granularity passes it) carries the input's value of every conserved total.
  > - Theorem 2 (`collapse_keeps_of_conservation`): so every roll from that input keeps every conserved total. The proof goes through Theorem 1 and COLLAPSE-AXIOM's `keeps_on_every_roll_iff`, which shows where the axiom's content sits: on the faces.
  > - Consequence (`faces_agree_of_conservation`): at such an input, two faces the dice can land on carry the same value of every conserved total. With the axiom, the faces a superposition occupies that granularity passes carry the same conserved totals.
  > - Needed and sufficient (`conservation_axiom_needed_and_sufficient`): with the axiom, every roll from an input where ROLLS-OCCUR holds keeps every conserved total; without it, HAPPENS, WHOLE-OPTIONS and the dice clause do not give it (`dice_does_not_imply_keeps`, on two faces; at every normalized input on two occupied faces, one of them passing, some roll changes the other face's share: `mixed_every_whole_outcome_changes` with `single_is_roll`). On whole inputs no axiom is needed (`dice_keeps_on_whole`); the axiom carries the inputs that occupy several faces.
  > - The universal reading, kept and degenerate (`RollsOccur`: every roll from every input vector, unnormalized ones included, occurs). With `Conservation` it makes every conserved reading zero at every option once one option passes (`rollsOccur_degenerate`; CHECK-DRAFT-COLLAPSE-DECAY, K1); over normalized inputs only, every conserved reading takes one value at every option (K1b). The per-input reading is the weaker hypothesis (`rollsOccurAt_of_rollsOccur`), so each theorem above is stronger than its form of 1 December, with the same name and conclusion, and its hypotheses hold together with a nonzero conserved total (`rollsOccurAt_nonvacuous`). Only `rollsOccurAt_of_rollsOccur` and `rollsOccur_degenerate` take `RollsOccur`, to show the implication and the degeneracy.

  Replace the two premise rows, lines 1054 and 1055, with:
  > | CONSERVATION | Every pair of an input and an outcome that occurs keeps every conserved total (`Conservation`). | The author's premise: the conservation laws are an axiom (msg_955, msg_963; axiom A3 of the axioms draft, agreed in msg_966). The per-roll formal reading (such a pair is one roll; a conserved total is a modal total) is UNTRACED. |
  > | ROLLS-OCCUR | At the wave `b` that collapses, every roll the dice allows from `b` is a pair that occurs (`RollsOccurAt passes Occurs b`). | The collapse occurs: registry entry 2.1, first clause, said of the wave that collapses; stops at registry entry 2.1 (just is) (axiom A5 of the axioms draft). The dice: COLLAPSE-AXIOM's SUPPORT (msg_55, msg_919, HINT) and its converse, each face with positive odds an outcome the collapse can have (msg_55, "Collapse rolls the dice", HINT). Formal reading UNTRACED. Over every input vector (`RollsOccur`) it is degenerate with CONSERVATION (`rollsOccur_degenerate`). |

  Replace line 1058 with:
  > **Law list.** The conservation laws are the axiom, the author's premise; their per-roll formal reading is UNTRACED and goes on the author's law list as a formalization. ROLLS-OCCUR's formal reading at the input that collapses (`RollsOccurAt`) is UNTRACED and goes on the law list with COLLAPSE-AXIOM's formal readings; the reading over every input vector (`RollsOccur`) is on it as degenerate with the axiom (CHECK-DRAFT-COLLAPSE-DECAY, K1). [Register](reports/CONSERVATION-AXIOM/register.json)

  Replace line 1064 with:
  > **Checks.** 5 December 2026 (LEAN-ROLLS-OCCUR-AT): `lake build CollapseFromObservation.ConservationAxiom ParticlePatterns.Handedness CollapseFromObservation ParticlePatterns --log-level=error`, exit 0. All 10 declarations (3 definitions, 7 theorems) use only propext, Classical.choice and Quot.sound (LEAN-ROLLS-OCCUR-AT's `check_axioms.lean`; CHECK-LIB-ROLLS-OCCUR-AT, on a byte-identical copy). No sorry, admit, axiom declaration or native_decide. Kernel replay: `lake env leanchecker CollapseFromObservation.ConservationAxiom` exited 0 with no messages (CHECK-LIB-ROLLS-OCCUR-AT, 5 December 2026). The SHA-256 of `ConservationAxiom.lean` is `ffbe1ff828c290f32fed4b70bf3549a5e3322278cbda8148b588848813cd1224`; the [register](reports/CONSERVATION-AXIOM/register.json) holds the 1 December value until it is updated.

  And line 1011 (COLLAPSE-AXIOM's premise table), old: "CONSERVATION-AXIOM uses it, per roll, and derives the face condition from it." New: "CONSERVATION-AXIOM uses it, per roll, with ROLLS-OCCUR at the input that collapses, and derives the face condition from it." Why: verdict 6; SPEC a7; the retired word for the collapse (msg_990) leaves the section.
- **C9.** `Handedness.lean` line 483 to 484 (docstring), optional: "over every input vector it is degenerate with conservation" → "over every input vector it is degenerate with conservation once one option passes". Why: as C6.
- **C10.** `general-relativity` repository, `Relativity/Textbook-Solution-Does-Not-Conserve-Energy/AXIOMS_GR_v0.1.html` line 1003, the row of `collapse_keeps_of_conservation`: "Line today" 75 → 82. At the page's next version, on its own publishing rules; not edited here.
- **C11.** For the project manager, not modules: the prose files of verdict 7 (`wf\pages\electric\…`, `wf\pages\gr1_conservation_and_einsteins_equations\…`, `wf\pages\master_the_whole_story\review_work\GR1.txt`, `wf\specs\electric\…`, `wf\specs\tools_sp2\…`) state `RollsOccur passes Occurs` as the hypothesis of `collapse_keeps_of_conservation`; at their next edition: `RollsOccurAt passes Occurs b`, at the input that collapses. `PRINCIPLES_DRAFT_v0.6.md` C4 ("from A3 and A5") and its Level 2 sentence (C4 above) are for the author's yes.

## 6. Rules

- **Rule 9 (no watering down).** No result of the theory is weakened. Two corrections narrow sentences of the header to what the Lean proves, and say so: C4 (the faces granularity removes are not constrained by `faces_agree_of_conservation`; the broader sentence was never carried by the Lean, before or after the repair) and C6 (the degeneracy of the earlier reading needs one passing option). C5 removes "at each input" from the needed half, where it is false at whole inputs, and R5 gives the needed half at each input on two occupied faces, which is stronger than the two-face instance. The published sentence is carried, and now with nonzero charges; its labels (A3, ROLLS-OCCUR's reading, `Roll` with RC-6) are the library's own.
- **Rule 8.** The module states keeping per roll, at once, with no current between faces; the README's rule-8 paragraph (line 1062) applies unchanged. This review adds nothing on general relativity.
- **Rule 10.** No rule is offered. **Rule 11.** No observed number; every number in the members is exact. **Rule 12.** R5 and R6 are general; R3 is the instance the brief asked for, not for the library; GATE-COL may take R6 as the general form of `rollsOccurAt_nonvacuous`.
- **Words.** The module and the hand-back use no retired word; the README section uses the retired word for the collapse six times, on lines 1041, 1042, 1054 and 1055 (C8 removes it).

## 7. Not yet understood

1. Which class of waves registry 2.1's "the collapse occurs" ranges over in the theory beyond the wave that collapses: R6 settles the mathematics for every stated class S (the class is non-empty exactly when the face condition holds at every wave of S); which S is the theory's is the physics question CHECK-DRAFT-COLLAPSE-DECAY section 8 item 1 named.
2. Whether the faces the Geometry and granularity give a collapse meet the face condition (COLLAPSE-AXIOM, CA-1): unchanged by the repair; with the axiom they must.
3. The outcome form: `Roll` is form (a), retired as physics (RC-6); restating the four theorems on the author's model waits on N5, as COL-14 says.

## 8. For the project manager

- Apply C1, C2, C4 to C7, C9 in `ConservationAxiom.lean` and `Handedness.lean` (docstrings and header only; no statement changes, so no caller moves; one Lean writer, `lake build` of the two modules and the two aggregates); C3 at the next candidate of OBJECT_COLLAPSE; C8 in the CFO README; C10 at the page's next version; C11 at each file's next edition.
- Files: `LEAN\patterns_codex2\check_lib_rolls_at\` (`CheckLibRollsAt.lean`, the two byte-identical copies, `ConservationAxiom_copy_axioms.lean`, `run1_copy.txt` to `run5_leanchecker.txt`).
- For the author: nothing to ask. To know: the library's reading of "the collapse occurs and rolls the dice", taken at the wave that collapses, now carries "the totals of the readings are kept in every collapse" with a nonzero charge, and for one particle's charge it holds at every wave whose shares add up to one, and only there.
