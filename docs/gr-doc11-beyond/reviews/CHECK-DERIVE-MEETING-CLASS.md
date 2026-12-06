STATE: CHECKED. Sun 6 December 2026, 04:03 to 04:24 PST (by `date`), by CHECK-DERIVE-MEETING-CLASS (the 2026 Laptop; Claude, Opus; no sub-agents). GR_PROMPT.md read; PROOF_GATE.md read; PHYSICS_RULES.md (items 7 to 14) read; template T2 of `specs\THEORY_STEP_BRIEFS.md` with T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (eight points) and both standing additions read. Checked: `docs\gr-doc11-beyond\derive\DERIVE-MEETING-CLASS.md` (sha256 1FC5692F3A72D6566E9BE6050AF418F9594C35908A44417F09479086783A7BD7, 68194 bytes, written 04:02:24, unchanged during the check), its `scripts_meeting\`, and its scratch Lean (sha256 F06CC605…1B6C, matches the derivation's). Result: 20 verdicts: 5 AGREE, 15 AGREE AFTER CORRECTION, 0 DOES NOT AGREE; 23 corrections; every number recomputed (75 checks of my own, all True); Lean copy compiled, exit 0, three standard axioms each, every statement non-empty. I changed no file but this report and its `_work` folder, with one exception named in section 7: running the deriver's script rewrote its own output file with byte-identical content.

# CHECK-DERIVE-MEETING-CLASS · The independent check of the meeting class (item a3 of `gr-doc11-beyond`)

Paths: GR = `GR\`; TR = GR`theory_repo\`. My scripts and their outputs: `TR\docs\gr-doc11-beyond\reviews\CHECK-DERIVE-MEETING-CLASS_work\` (`c2_recompute.py`, `c5_quotations.py`, `c7_words.py`, `c8_bytes_and_quotes.py`, each with `_output.txt`; copies of the Lean check and its logs). My Lean folder: `LEAN\patterns_codex2\check_meeting_class\`.

---

## 1. Premise table audit (point 1 of the template, before any recomputation)

| # | Derivation's premise | Its label | Audit |
|---|---|---|---|
| P1, P2 | A3.1, A3.2 | DEFINITION | Right. Each use of conservation names A3.1 to A3.4 (line 74): e along a free path A3.1 and A3.2; the amount read A3.3 moving form; conversions A3.2; A3.4 unused. |
| P3 | A3.3 moving form, f/γ, γ·𝓜/f | DEFINITION; special relativity at a place IMPORT, reduced (L2) | Right; matches `moving_observer_reads`' own docstring (Motion.lean 565 to 571). REV-12 found "reads every amount at γ times" stronger than the Lean, which carries it for the amount the observer's law holds; the derivation uses exactly that amount. |
| P4, P5, P6 | clock step; T1; HB | DERIVED; DERIVED; HYPOTHESIS | Right. |
| P7 | law (T) | DERIVED on H-P (HINT) and the law at infinite distance (OBSERVED) | Right; used only in the readings form, as stated. |
| P8, P9 | own surface; read as causal boundary | DERIVED; HINT (L11) | Right. |
| P10 | H-AREA | UNTRACED | Right and named at every use in motion. Section 4.1's claim about any factor κ is too wide for MC-6 (correction 1). |
| P11 | R a value of the clock surface, for every rods | DEFINITION | Right. |
| P12, P13 | HPATH; regular clock surfaces | DERIVED with R (HINT, L9), L2, L10; mathematics | Right. |
| P14 | H-INF | HYPOTHESIS; "in the round class DERIVED: R = r" | The round-class part rests on the joined rods, premise 4 (HINT, L6), and RULERS_BY_POINT_AMOUNTS T8.5: label incomplete (correction 5). The inference drawn from it in MC-5 needs a step (correction 3). |
| P15 | nothing past Z | not used | Right: no HC, HP, HZ, HV anywhere. |
| P16, P17 | instance rods and spheres; toy paths | DERIVED with L6, a choice; DERIVED with R (HINT) | Right. |

**Premises used without a row** (found by this audit):
- **U1, f ≤ 1 at every place.** It is used in section 8 item 2 ("With f ≤ 1 and γ ≥ 1 this is f = 1 and γ = 1") and in MC-7's parenthesis (an object let go at rest has e = f ≤ 1). No result on file gives f ≤ 1 at every place of every arrangement: no Lean statement in `LEAN\gemini\Proofs`, and no sentence in the visible text of Documents 6 and 11 or in `TR\docs`. The nearest is DERIVE-RAINBOW-EDGE, which writes "at every place where f < 1". Corrections 8, 17 and 23.
- **U2, "every bound object" has e ≤ 1** (MC-7). Not derived, and the derivation's own path equations (P17) give bound free paths with e > 1. In Worked Example I's arrangement there are circular free paths at every 3L/2 < r₀ < 2L, with e² − 1 = (2 − r₀)/(r₀(2r₀ − 3)) in units of L. At r₀ = 1.8L, e = 1.088662107903634710309904 (25 digits shown; `c2_recompute`, D1). That arrangement is not in class W. Correction 8.
- **U3, E = γ·f bounded on the closed interval.** MC-6's time on A's clock "in any motion" uses the constant e of free motion (correction 6).
- **U4, still arrangement.** The class of T1 (every part still), which the free form needs, is left out of MC-5's headline and of section 0 item 4 (correction 4).

**Silent imports looked for** (point 1's list), none found:
- one number for the amount carried between observers;
- zero divergence used as conservation;
- general relativity's description of a region. Schwarzschild appears only in section 8 item 3, as an observation and not load bearing. The toy's V(r) comes from P17, with R named.
- straightest paths without R;
- a delay in our own description: section 5 ends "Changes are at once";
- a place singled out: L appears only as the unit, beside the sentence that there is no difference between inside and outside L, and Z appears only as the limit of a path;
- paper 1.

**Law list:** L1, L2, L6, L9, L10 and L11, with HB, H-AREA and H-INF. These are complete except for U1.

---

## 2. Test 1: MC-1 as a call

| Called | File and line (today) | Class | Review |
|---|---|---|---|
| F10.3 `own_surface_at_own_place` | `LEAN\gemini\Proofs\General\Merge.lean`, line 379 (docstring 352 to 378) | GENERAL: every setting, every f_O > 0, f_x > 0, R > 0, ā and 𝓜_in with law (T), every γ > 0 with f_O = f_x/γ | REV-14 (then line 363): GENERAL, AGREE AFTER CORRECTION R14-15 |
| M-4 `moving_observer_reads` | `LEAN\gemini\Proofs\General\Motion.lean`, line 592 (docstring 553 to 591), namespace `Proofs.General.Motion` | GENERAL: every real inner-product space of places, every setting, every f_x > 0 and m_x with f_x·m_x = S.M, every u with ‖u‖² < C² | REV-12 (then line 583): GENERAL, AGREE AFTER R12-40 |

A second declaration with the same name, `PastZero.Round1.moving_observer_reads` (`Proofs\General\PastZero.lean`, line 416), is a restated copy marked "LEANX, Motion.lean 592". It is not imported by the scratch file, and the call resolves to Motion's.

**Hypotheses at every place the derivation uses them.**
- **`free_condition`.** It calls F10.3 with f_O = f_x/(e/f_x) and γ = e/f_x > 0 (e > 0, f_x > 0; `rfl` for f_O = f_x/γ), with R > 0 and law (T). Met.
- **`moving_condition`.** It calls M-4 with m_x = S.M/f_x (f_x ≠ 0) and ‖u‖² < C². Met.
- **The amount.** M-4 carries the amount as `S.M`, and `Setting` requires M > 0. MC-1 for the amount inside a clock surface therefore uses a setting with M = 𝓜_inside > 0. Where 𝓜_inside = 0 the derivation does not call MC-1 (MC-2: f²R > 0 = e·u), which is right.
- **In motion,** H-AREA is named at every use (F10.3's own docstring names it too).
- **Conjunct (iv)** of `own_length_surface_of_every_observer` (CausalBoundary.lean 703 to 706), used in MC-2 item 5 for observers in motion, is algebra in the clock-rate value and holds with f/γ under H-AREA, as stated.
- **The free form f²R ≤ e·u** is on file as Document 10's 3.1 (iv), a substitution with no Lean statement of its own (Document 10 SPEC, line 44). Calling it, rather than proving it again, passes G2.

Verdict on test 1: **AGREE.**

---

## 3. Verdicts, one per numbered statement

| # | Statement | Verdict | Carrier of the verdict |
|---|---|---|---|
| 1 | Section 0 item 1, MC-1 (4.1, first four lines) | AGREE | Section 2; Part A: MC-1, F10.3, free form exact; 20 000 random exact members, both directions, 0 breaks |
| 2 | 4.1, the paragraph on a factor κ | AGREE AFTER CORRECTION (1) | D6: f = 1/2, R = 1, u = 3/5, γ = 6/5, κ = 2γ: the observer on the platform is inside, the object with κ is outside. MC-6 needs κ ≤ γ at τ₁ (20 000 members, 0 breaks with κ ≤ γ) |
| 3 | Section 0 item 2, MC-2 (4.2) and its items 1 to 5 | AGREE | Part A, exact. Both directions, 0 breaks. D8: the places where an object with γ ≥ 1 can be on its own surface are exactly {f ≥ k} (both directions), so item 3 is an equivalence |
| 4 | Section 0 item 3, MC-3 (4.3) | AGREE | `passage_time`, `meets_at_finite_own_time` compiled; both are non-empty (D τ = 1 − τ on [0, 2] meets at 1) |
| 5 | MC-4 (4.4) | AGREE AFTER CORRECTION (2) | The Lean carries only ε′ > 0, F′ < 0; the docstring's second case is proved in my copy (`own_surface_met_at_a_place_neg`, standard axioms) |
| 6 | MC-5 (4.5) | AGREE AFTER CORRECTION (3, 4, 5) | D4: "no bound" does not give "ε > 1 on some band". `level_where_share_rises_of_unbounded` (my copy, standard axioms) proves MC-5 from "no bound" and one level with ε > 1, which is less than the scratch's limit |
| 7 | Section 0 item 4 | AGREE AFTER CORRECTION (4) | U4 |
| 8 | Section 0 item 5, MC-6 (4.6) | AGREE AFTER CORRECTION (6, 7) | Part A: the chain f ≤ k, f ≤ E ⟹ f² ≤ E·k, 0 breaks; the Lean is non-empty (f = 1 − τ reaches Z at τ = 1). U3: dt_A/dτ = E/f², so the bound needs the largest E on the interval |
| 9 | Section 0 item 6, MC-7 (4.7) | AGREE AFTER CORRECTION (8, 9) | U1, U2. D7: W is exact at a place (every e ≤ 1 outside ⟺ k < f²). Members of arbitrary shape are not shown (section 5 below) |
| 10 | MC-8 (4.8) | AGREE AFTER CORRECTION (10) | At a layer ε jumps by u₊/u₋ (R and f continuous). At a mountain-pass place R and u both jump, and ε jumps unless R/u is kept |
| 11 | F3 (4.9) and the toy (7.2) | AGREE AFTER CORRECTION (11) | The toy's numbers are exact: V(2) = 1, V′(2) = 0, V″(2) = −1/4, 1 − V = (r − 2)²/r³. The four own times agree to 15 digits with two closed forms (40 digits) and a quadrature (20 digits). F3 has no general class, so the box is SPECIFIC |
| 12 | 4.10, the table | AGREE AFTER CORRECTION (follows 8, 9, 11) | |
| 13 | Section 0 item 7, section 5 (whose surface; the two surfaces) | AGREE AFTER CORRECTION (12, 13) | D2: at the meeting, f_P/f_O = 1.142702521585705167849954 and Document 11 3.8's e_P/e_O = 0.7071067811865475244008444, two different quantities written side by side. ε is also Document 6's symbol for the registration threshold |
| 14 | Section 0 item 8, section 6 (rulers, c5, point amounts) | AGREE AFTER CORRECTION (14) | Part A: 1/γ ≤ 2g·s/C² and ε_step = f·C²/(2g·s), exact; ε_step = ε on round clock surfaces; h_β scales R by √β. Section 0 item 8's "the condition becomes" is stronger than 6.3's "two statements; nothing chooses" |
| 15 | Section 7, the instance, items 1 to 9 | AGREE AFTER CORRECTION (15) | Part B, 60 digits: every value; τ_B and t_A each two ways (40 digits). Item 6 states MC-4's hypothesis in r, not in the level |
| 16 | Section 8 items 1 to 5, and section 0 item 9 (rule 8) | AGREE AFTER CORRECTION (16, 17, 18, 19) | Section 6 below |
| 17 | Section 9, the scratch Lean and cards A to D | AGREE | Section 7 below. Two strengthenings are offered for cards B and A (corrections 2, 3); the line number is trivial (correction 22) |
| 18 | Sections 10 to 13 | AGREE AFTER CORRECTION (21, 23) | Section 12 item 5 confirmed: GR_PROMPT line 20 still reads "proved, review pending", while REV-12 reviewed M-4 |
| 19 | Test 8, the quotation-mark write | AGREE | Section 8 below: no damage |
| 20 | Quotations | AGREE AFTER CORRECTION (20) | All 11 of the author's quotations are word for word in his archives. One quotation of OWN_BOUNDARY is not |

---

## 4. Test 2: recomputation (`c2_recompute.py`, written without the deriver's script; 75 checks, all True)

- **ε, by exact algebra.** f²R − e·u = u·(ε − e), ε = f²/k, and at ε = e the object's clock rate f²/e = k.
- **f² = e·k > 0 at the meeting,** for every e > 0 and k > 0 (symbolic). The platform at a meeting is on or outside its own surface, and every place with f ≥ k is a possible meeting place (D8).
- **The crossing at a finite own time.** The greatest-lower-bound passage and its equality under continuity are proved in Lean and non-empty. MC-4's sign argument is right in both sign cases (Lean).
- **Its equality condition.** Equality holds exactly where D is continuous at the passage. At a layer D jumps; at a mountain-pass place it jumps unless R/u is kept (correction 10).
- **The point-amount form** (section 6). The own length 2γ·g·s²/C² is exact, so s ≤ own length ⟺ 1/γ ≤ 2g·s/C²; in free motion the step surface is where e = f·C²/(2g·s); with g = ā and s = R it is ε under law (T).
- **Both directions** (point 8), with 20 000 random exact rational members for each statement:
  - each equivalence (MC-1, MC-2 with ≤ and with =, F10.3) in both directions;
  - each one-way claim (MC-2.3 and its second sentence, MC-6's chain, class W, MC-7) with attempts to break it.

  No member breaks any of them.
- **The deriver's script** was rerun only to compare: its output is identical to mine at every digit both give.

---

## 5. Test 3: H-INF and the failure classes

- **H-INF's label** is HYPOTHESIS (P14). In the round class it is DERIVED with premise 4 (HINT, L6) (correction 5).
- **It is needed by MC-5 only:** it supplies a level where ε rises above the clock rate in every arrangement that meets it. MC-1 to MC-4 and MC-6 to MC-8 do not use it, and without it MC-4 holds at every such level, as the derivation says.
- **Its wording, "no bound", is enough,** but the derivation's next inference is not: an ε with no upper bound can return below 1 arbitrarily near the level 1 (D4: ε(c) = (1 + sin(1/(1 − c)))/(1 − c) + 0.1).
- **The proof that works with "no bound":** take c₀ with ε(c₀) > 1 and c₁ > c₀ with ε(c₁) > ε(c₀). Let c′ be the greatest level in [c₀, c₁] with ε(c′) ≤ ε(c₀). The mean value theorem on [c′, c₁] gives c* with ε′(c*) > 0 and ε(c*) > ε(c₀) > 1 > c*. This is proved in Lean in my copy (`level_where_share_rises_of_unbounded`).
- **F1 (MC-7):**
  - **The statement is GENERAL:** `never_meets` holds for every type of places, and W is cut out by an inequality on readings.
  - **W is exact at a place** (D7).
  - **Members of arbitrary shape are not shown.** Document 6's NU-7 would give a positive clock rate, not k < f² on every clock surface, so the derivation's sentence that ascribes the existence of members to NU-7 says more than NU-7 gives (correction 9).
  - **Round members exist** (my D1b: every still thin shell of area radius above 2L, k = L/r < 1 − L/r for r > 2L, k = 0 inside). That is a specific case, reported here and not proposed for the document (gate point 6).
- **F2 (MC-8):** GENERAL, for every layer of any shape and every mountain-pass clock surface (mountain-pass theorem, mathematics). Correction 10 tightens one sentence.
- **F3:**
  - **The statement of 4.9 is GENERAL but has no member** outside the toy, and the derivation says so.
  - **The toy is the only member shown, so it is SPECIFIC.** It carries "TOY CALCULATION (not load bearing)" and gate 5a's opening sentence, which presupposes a general counterexample that 4.9 says is not derived. The box must say SPECIFIC (correction 11). It is already listed to the author (section 13 (2)).

---

## 6. Test 4 to 7: the instance, c5, rule 8, the two surfaces

**The instance** (point 3, line by line). Each line names a general statement that exists, its hypotheses are met, and no physics is proved inside the case.
- **The two published values.** τ_B = 10.54235061320914220506206 L/C and r_m = (1 + √3/2)L = 1.866025403784438646763723 L. Both match I.7 at every digit given, and match the page's 50-digit data to 45 and 48 digits.
- **Recomputed.** τ_B two ways: the closed form 8(χ + sin χ cos χ), and a quadrature in w with r = 4 − w². The two agree to 40 digits.
- **New: t_A = 13.40837947708225248642998 L/C.** Recomputed two ways: the published I.5 formula, and a quadrature of e_B/f² dτ. They agree to 40 digits.
- **New: t_P = 8.210921999114362673633253 L/C.**
- **Not on the page.** Neither t_A nor t_P is on the published page or in its data (searched in `GR\doc10\page_visible.txt`).
- **Line 9.** I.8's τ_B and t_A at the shell are reproduced at 45 digits.
- **Line 6** gives MC-4's hypotheses in r. In the level c = f they read:
  - ε(c) = c²/(1 − c²);
  - dε/dc = 4.744294494358218316348058 > 0;
  - dc/dτ = −0.1127026717488249337979159 C/L < 0;
  - ε = e_B > c (25 digits shown; correction 15).
- **Line 8.** The least clock rate 1/√3 is above 4 − 2√3, and P's own surface lies at 2√6L/3 < r_m. Confirmed.

**c5 and the point-amount bound.**
- **c5 carries no values.** `TR\docs\gr-field-equations\` holds only `SPEC.md`, whose c5 reads "Not freezable: derivations first". Note that there are two c5s: `gr-field-equations`' c5 (CU1, the rods), and `gr-doc11-beyond`'s c5 (card A). The derivation keeps them apart by name.
- **The bound** 1/γ ≤ 2g·s/C² is recomputed exactly.
- **Where s is open:**
  - RULERS_BY_POINT_AMOUNTS T1.5 ("What the step does not fix: the distance s");
  - 5.4 (each candidate reading of s fails on a whole class);
  - T8.6 (the one function s at every place whose clock surface is not round).
- **Where s is fixed:** on round clock surfaces, s = R (T1.5, T8.5).
- **"Not yet understood" is never written of the conversion between observers.** Section 6 item 1 and item 4 ("The bridge is not this item") and section 10 say so in so many words; the brief's line holds.
- **Note for the project manager, not a correction.** Sections 0 item 8, P11 and 6 item 4 write "not yet understood" of the lengths the platforms' rods read between places of an arrangement that is not round. That follows T8.6, but it is close to the wording the author answered on 3 December 2026 with "We already showed this, it's just f dot dr." It is worth carrying in any message to him as the item c5 owes by his method (point amounts set up afresh at each step of the integral of f · dr), not as a gap in the rulers.

**Rule 8** (section 8; point 6).
- **(a) The premise is stated almost exactly.** Document 10's physics item 8 point 1 reads "laying one observer's number, A's, over every place ... exactly the statement α_i = β_i". The derivation's "carrying one observer's number to everyone: in this mathematics exactly α_i = β_i" leaves out "A's": with another observer's number, (M2)'s first part gives α_i/β_i equal to that observer's ratio, not α_i = β_i (correction 16).
- **(b) The finite own time is called agreement** (section 0 item 9; section 8 item 3), marked as an observation that is not load bearing. Yes.
- **(c) "Whose surface" is carried by the mathematics.** S(x*) lies on Q's own surface ⟺ f_Q = k(x*) (algebra, Part A), and no other observer's surface meets it there (conjunct (iv), 𝓜_inside ≠ 0), with H-AREA for observers in motion. Yes.
- **(d) Document 10's 6 (a) is a decider for one form of the premise, not for this difference as a whole.**
  - Since SERIES-ALIGN-14 (C14-1, 03:49 PST), 6 (a) reads: "Decided, for form (b) held together with the clock step and the free paths". Document 12 (v2.24.0, 3.5 (v) with (iv′)) excludes the one fixed number by Mercury's orbit and the Cassini light time, with every condition of its carrier.
  - The direct test, ā·R² on platforms at places of different clock rate, decides form (b) alone, and it is not on file. 6 (a) decides nothing else.
  - Form (a), lengths in each observer's unit, also gives one surface for all, the same for every speed. Its observation is 6 (b): none made.
  - Which surface the words *causal boundary* name is 6 (c): none on file.
  - So, for "whose surface is met": 6 (a) excludes the merge in form (b) under its carrier's conditions and leaves form (a) and the naming open.
  - The derivation's section 8 item 5 says the 6 (c) part, but writes "No such pair of readings is on file" with no mention of the decision now on file. That leaves out a result (rule 9). Section 0 item 9 also names 6 (a) as the decider of "the premise", unqualified (correction 19).

**Two surfaces.**
- **The own surface and the registration edge are never one word.** Section 5 keeps them apart, and Z is a third set. The definition of the causal boundary (each observer's own surface, where in the round class the clock rate in its own one-number calculation is zero) is stated as the brief gives it.
- **The phrase barred for that surface's value never occurs** (`c7_words`).
- **One collision of symbols:** the level share ε and Document 6's registration threshold ε (correction 13).

---

## 7. Lean

- **The copy.** `LEAN\patterns_codex2\check_meeting_class\DeriveMeetingClass_copy.lean`, sha256 equal to the deriver's.
- **Compiled.** With `lake -d LEAN\gemini env lean`, exit 0, no error and no warning (`copy_compile.log`). `#print axioms` gives [propext, Classical.choice, Quot.sound] for all 15 statements. There is no `sorry` and no axiom declaration.
- **Emptiness.** `CheckMeetingClass.lean` (the copy plus my additions; sha256 0C8D09876202FEEEC7AFAF801B6FD5D7767C2502DF79C24D9747EDF04D91DD42) applies every statement with hypotheses to a member that meets them:
  - `free_condition` for every setting;
  - `moving_condition` at u = 0;
  - `level_where_share_rises` with ε(c) = 1 + 1/(1 − c);
  - `meets_before_zero` with f = 1 − τ reaching Z at τ = 1;
  - the others with the simplest members.

  `shell_meeting_instance` has no hypotheses. The file also proves two checks of my own, `level_where_share_rises_of_unbounded` and `own_surface_met_at_a_place_neg`, both on the standard axioms. Exit 0, with one linter warning on an unused binder in my own theorem. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.
- **For the cards.**
  - Card B can take "no upper bound, and one level with ε > 1" in place of a limit, which is a stronger theorem (correction 3).
  - Card A can carry the free form from M-4 alone, without law (T). `free_condition` asks law (T) only because it routes through F10.3; the text says law (T) is not needed, and `moving_condition` gives the reason. This is optional.
- **One thing I changed outside my own files.** Running the deriver's `meeting_class_checks.py` rewrote its own `scripts_meeting\meeting_class_checks_output.txt` at 04:16:21 PST. The file is still 4044 bytes and identical to my redirected copy (`deriver_script_rerun_output.txt`, compared with `diff`).

---

## 8. Test 8: the quotation-mark write (`c8_bytes_and_quotes.py`)

- **Encoding.** The file is UTF-8 with no byte-order mark, decodes cleanly, and has LF line endings only (364 of them, no CR).
- **Characters.** There are no control characters. Every backtick escape that a double-quoted PowerShell string would have turned into a control character (`` `f ``, `` `n ``, `` `r ``, `` `b ``: 18 code spans begin with them) is intact. There is no U+FFFD, no mojibake, no stray "?" inside a formula, and no "$".
- **Symbols.** All 42 non-ASCII symbols are intact (𝓜, ε, γ, Σ, τ, ≤, ≥, √, ², ·, and the rest).
- **Quotation marks.** Straight double quotes and backticks are balanced on every line, and there are no curly quotes. The one replacement is section 1's quotation of 3.7 (iv) ("Read as 'no object reaches its own causal boundary', ..."). It is announced in the text, and its parts are found on the published page.
- **Backslashes.** There are 23 distinct path tokens with backslashes, no doubled backslash and no backslash before a quote, and each path resolves on disk.

**No damage.**

---

## 9. Point 7: the trained habit, in both directions

- **Toward general relativity.**
  - The finite own time is agreement, never a stop.
  - The burden is put on α_i = β_i.
  - Schwarzschild is used in no step.
  - The round toy uses P17 with R named.
- **Against the new.** Each "cannot" or "never" was traced to its premises:
  - "never meets" (MC-7): the confinement γ ≥ 1 and class W (on U1 and U2, corrections 8 and 9);
  - "approached for all own time" (F3): P17 with R (HINT), in the toy only;
  - "the registration edge is never met": `registration_edge_of_every_observer`, conjunct (own), on file.

  None rests on general relativity's description taken in silently.
- **Where a sentence of the author's is called supported** (section 13 (3) and (4)), the result enters at MC-5, derived there with H-INF and L11 named. It is not put in by hand.

---

## 10. Unfounded objections, each with the place that answers it

The derivation's list (its section 11, items 1 to 15) was read against each place it names. Each place answers its objection. For items 2 and 5 the places are MC-5 and MC-6, which hold after corrections 3 and 7. Objections met during this check and found unfounded:

| # | Objection | The place that answers it |
|---|---|---|
| X1 | "The meeting needs law (T), a hint." | MC-1 (b), `moving_condition`: from M-4 alone; law (T) enters only the readings form 1/γ ≤ 2ā·R/C² |
| X2 | "H-INF brings in general relativity's flatness at infinity." | P14: a HYPOTHESIS on the rods, labelled; MC-4 holds without it at every rising level; nothing of general relativity is used |
| X3 | "The instance's own time is Schwarzschild's geodesic." | Section 7 items 1 and 6: the path is Document 6, 3.5 (ii), with R (HINT); section 8 item 3: Schwarzschild used in no step |
| X4 | "No observer on a platform shares B's surface, so the surface is not physical." | MC-2 item 5 and section 7 item 8: observers in motion with f/γ = 4 − 2√3 share it; nothing requires an observer on a platform |
| X5 | "A jump of ε at a layer means the mathematics fails there." | MC-3 (i) and MC-8: the passage is at a finite own time, without equality |
| X6 | "Nothing reads the meeting, so it is no result." | Section 5: the surface is a statement of the object's calculation (msg_1240, HINT), and Document 11, 3.7 (i) |
| X7 | "MC-3 is empty: it only says a sign changes." | MC-4, MC-5, MC-6 supply the paths for which it holds; the Lean emptiness tests (section 7) |
| X8 | "The class is round in disguise." | MC-2 to MC-8 name no shape; the class is cut by readings (ε, k, f) and by H-INF; the round shell enters only section 7 and the toy |

---

## 11. Corrections (numbered; place, old words, new words, why)

1. **4.1, the κ paragraph.**
   - *Old:* "MC-3, MC-6 and MC-8 hold with R replaced by κ·R for every κ continuous along the path".
   - *New:* "MC-3 and MC-8 hold with R replaced by κ·R for every κ continuous along the path; MC-6 holds with it where κ ≤ γ at τ₁ (its first form) and where κ stays bounded near Z (its form at Z)".
   - *Why:* D6.
2. **4.4 and card B.**
   - *Change:* the scratch docstring of `own_surface_met_at_a_place` states "With ε' < 0, the same holds for F' > 0", which is not in its statement. Card B gets the second case (`own_surface_met_at_a_place_neg`, proved in `check_meeting_class`).
   - *Why:* MC-4's text claims both signs.
3. **4.5.**
   - *Old:* "R has no bound, so ε = f²·R/u has no bound as the level tends to 1, and ε > 1 on some band [c₀, 1)."
   - *New:* "R has no bound, so ε = f²·R/u has no upper bound on the levels toward 1. Take a level c₀ there with ε(c₀) > 1, a higher level c₁ with ε(c₁) > ε(c₀), and the greatest level c′ in [c₀, c₁] with ε(c′) ≤ ε(c₀). The mean value theorem on [c′, c₁] gives c* with ε′(c*) > 0 and ε(c*) > 1 > c*."
   - *Also:* card B's input becomes "no upper bound on [c₀, 1), and ε(c₀) > 1" in place of the limit (`level_where_share_rises_of_unbounded`).
   - *Why:* D4. The new input is a stronger theorem.
4. **4.5's bold sentence and section 0 item 4.**
   - *Old:* "in every arrangement of N bodies of arbitrary shape whose clock surfaces ..." / "through every place of every clock surface ...".
   - *New:* "in every arrangement every part of which is still (the class of T1, which the free form needs), N bodies of arbitrary shape an instance, whose clock surfaces ...".
   - *Why:* U4; section 1's own class.
5. **P14.**
   - *Old:* "(in the round class DERIVED: R = r)".
   - *New:* "(in the round class DERIVED: R = r, with the joined rods, premise 4, HINT, L6; RULERS_BY_POINT_AMOUNTS T8.5)".
6. **4.6, the time on A's clock.**
   - *Old:* "(t_A ≤ t_A(start) + e·Δτ/f_min², f bounded below ...)".
   - *New:* "(dt_A/dτ = E/f² with E = γ·f; t_A ≤ t_A(start) + E_max·Δτ/f_min², E_max the largest E on the closed own-time interval up to τs, γ continuous there; in free motion E_max = e, Document 11, 3.2 (iii); f bounded below ...)".
   - *Why:* U3.
7. **Section 0 item 5.**
   - *Old:* "It is met before every place where the platform observer is on or inside its own surface, and before Z (MC-6), in any motion, with no hypothesis past Z."
   - *New:* "It is passed at a finite own time before every place where the platform observer is on or inside its own surface, and before Z wherever k stays above a positive value near Z (MC-6), in any motion, with no hypothesis past Z; it is met at equality where f² − E·k is continuous along the path (MC-3 (ii); MC-8 otherwise)."
   - *Why:* the summary dropped two hypotheses of MC-6.
8. **4.7, class W.**
   - *Old:* "(every bound object, and every object let go with no speed relative to the platform at any place, e = f there)".
   - *New:* "(among them every object let go with no speed relative to the platform at a place where f ≤ 1, e = f there)".
   - *Why:* U1, U2 (D1).
9. **4.7.**
   - *Old:* "That arrangements of every shape exist in it with a positive clock rate at every place is Document 6's NU-7 (existence of the clock rate for a given distribution), held by `gr-field-equations`, not this derivation."
   - *New:* "Whether arrangements of every shape are members needs the clock rate of each (Document 6's NU-7, held by `gr-field-equations`) and k < f² on every clock surface of it; neither is derived here. At a place, k < f² holds exactly when every object with e ≤ 1 is outside its own surface there."
   - *Why:* NU-7 gives a positive clock rate only; D7.
10. **4.8.**
    - *First sentence, add:* "with ε on S₀ equal to one of its one-sided values".
    - *Mountain-pass bullet, old:* "and R and 𝓜_inside jump."
    - *Mountain-pass bullet, new:* "and R and 𝓜_inside jump, and ε with them wherever the two jumps do not keep R/u the same."
11. **4.9 and 7.2.**
    - *4.9, add after "cannot be dropped":* "(the mode F3 is shown only by the toy of 7.2, SPECIFIC; paths that never come close are F1's)".
    - *Box head, old:* "TOY CALCULATION (not load bearing)".
    - *Box head, new:* "TOY CALCULATION (not load bearing; SPECIFIC: one round arrangement, one path; F3 has no general class yet, 4.9)".
    - *Opening sentence, old:* "to help explain the general counterexample above".
    - *Opening sentence, new:* "to help explain the general statement of 4.9, whose members in arrangements of arbitrary shape are not derived".
    - *G8:* T = 1 (SPECIFIC).
    - *Why:* gate 5a presupposes a general counterexample; gate 6.
12. **Section 5, P's bullet.**
    - *Old:* "along every chain of observers, Γ(O₀, O_N) = e₀/e_N (Document 11, 3.8)".
    - *New:* "(Document 11, 3.8's chain factor e₀/e_N is a different quantity: it equals the ratio of clock rates between observers on platforms, and not for an observer in motion; at the meeting f_P/f_O = 1.142702521585705167849954 and e_P/e_O = 0.7071067811865475244008444, 25 digits shown)".
    - *Why:* D2.
13. **Section 5, P's bullet.**
    - *Old:* "P registers it exactly when its energy in P's units is at least ε (HINT, L8)".
    - *New:* "P registers it exactly when its energy in P's units is at least the smallest energy P registers (Document 6, 3.6 (c); HINT, L8; not this derivation's level share ε)".
14. **Section 0 item 8.**
    - *Old:* "Applied step by step with the author's point amounts, the condition becomes 1/γ ≤ 2g·s/C²".
    - *New:* "Applied step by step with the author's point amounts, the step's own form of the condition is 1/γ ≤ 2g·s/C²: on round clock surfaces (s = R, g = ā) the same statement as Document 6, 3.6 (b), elsewhere a second statement, which nothing on file makes an own surface (section 6, item 3)".
    - *Why:* its carrier, 6.3.
15. **Section 7 item 6, add:** "In the level c = f, as MC-4 states its hypotheses: ε(c) = c²/(1 − c²) in the empty part; at r_m, dε/dc = 4.744294494358218316348058 > 0, dc/dτ = −0.1127026717488249337979159 C/L < 0, and ε = e_B > c (γ > 1); 25 digits shown."
16. **Section 8 item 1 (and section 0 item 9's premise sentence).**
    - *Old:* "made by carrying one observer's number to everyone: in this mathematics exactly α_i = β_i for every observer i (Document 10, (M2))".
    - *New:* "made by carrying one observer's number, A's, to everyone: in this mathematics exactly α_i = β_i for every observer i (Document 10, (M2), its second part; with another observer's number, (M2)'s first part gives α_i/β_i equal to that observer's ratio)".
17. **Section 8 item 2.**
    - *Old:* "With f ≤ 1 and γ ≥ 1 this is f = 1 and γ = 1".
    - *New:* "Where f ≤ 1 (a hypothesis here: no result on file gives f ≤ 1 at every place of every arrangement), with γ ≥ 1 this is f = 1 and γ = 1".
    - *Why:* U1. The general statement, that the integral of f · dr between the object and A (the work of its motion included) is zero, stands as written.
18. **Section 8 item 4, after "is Z (Document 11, cs-1)", add:** "(round class, SPECIFIC: BEYOND T1.4 (iii), as Document 10's SPEC flags it)".
19. **Section 8 item 5 and section 0 item 9.**
    - *Section 8 item 5, old:* "The premise in its form (b), the one fixed number, is decided by Document 10, physics item 8, 6 (a): ... No such pair of readings is on file."
    - *Section 8 item 5, new:* "Document 10, physics item 8, 6 (a) decides the premise's form (b), the one fixed number, and only that form. Held together with the clock step and the free paths, form (b) is decided on file: Document 12 (v2.24.0, 3.5 (v) with (iv′)) excludes it by Mercury's orbit and the Cassini light time, with every condition of its carrier (Document 10's SPEC, 6 (a), after SERIES-ALIGN-14, C14-1). Alone, it is decided by the direct test: the holding acceleration ā of observers on platforms at places of different clock rate, with the area radius R of their clock surface (law (T): ā·R² = G·𝓜_inside/f; the one fixed number: ā·R² = G·𝓜_inside); no such pair of readings is on file. 6 (a) does not decide form (a), lengths in each observer's unit (6 (b): none made), nor which surface the words causal boundary name (6 (c): none on file). For this difference, whose surface is met, 6 (a) excludes the merge in form (b) under its carrier's conditions and leaves form (a) and the naming open." The sentences "In the meeting's own terms: ..." and "Which surface the words ... (section 5)" are kept.
    - *Section 0 item 9, old:* "The observation that decides the premise: Document 10, physics item 8, 6 (a)."
    - *Section 0 item 9, new:* "The observation that decides the premise's form (b): Document 10, physics item 8, 6 (a) (decided on file together with the clock step and the free paths, Document 12; the direct test alone not on file); form (a): 6 (b), none made; which surface the causal boundary is: 6 (c), none on file."
    - *Why:* the decision on file was left out (rule 9); 6 (a)'s reach.
20. **Section 3, the quotation.**
    - *Old:* "an observer passing a place fast enough (γ ≥ C²/(2ā·R)) lies inside its own surface there".
    - *New:* the source's words, "an observer passing it fast enough (γ ≥ C²/(2ā·R)) lies inside its own surface there" (OWN_BOUNDARY, G5 (b) 3), with "(on it at equality; F10.3: on or inside)".
21. **Section 12 item 5.**
    - *Old:* "Document 10's SPEC records its review (REV-12)".
    - *New:* "Document 10's SPEC notes its review (REV-12)".
    - *Why:* the words list.
22. **Section 9.**
    - *Old:* "(344 lines;".
    - *New:* "(376 lines, 344 of them not blank;".
23. **Premise table, section 10 and section 4.10.**
    - *Add the row:* "P18 · f ≤ 1 at the places where it is used (section 8 item 2; MC-7's parenthesis) · HYPOTHESIS · no result on file for every arrangement".
    - *Add to "Not yet shown":* "f ≤ 1 at every place; members of class W of arbitrary shape (NU-7 and k < f²)".
    - *In 4.10's F1 row, after "W × {e ≤ 1}", add:* "(members of arbitrary shape not shown)".

**What these corrections narrow, and what they strengthen** (rule 9: stated for the author).
- **Narrowed, each with its carrier:**
  - MC-5's class to still arrangements (4): the derivation's own section 1;
  - section 0 items 5 and 8 to the hypotheses and the reading their carriers hold (7, 14);
  - MC-7's parenthesis loses "every bound object" (8; D1);
  - F1's members of arbitrary shape are not shown (9);
  - F3 is SPECIFIC (11; 4.9's own words);
  - section 8 item 2 holds where f ≤ 1 (17);
  - MC-6 with a factor κ needs κ ≤ γ (1; D6).
- **Strengthened:**
  - MC-5 from "no bound" alone (3);
  - MC-4's second sign case (2);
  - W exact at a place (9);
  - the meeting places exactly {f ≥ k} (verdict 3);
  - the decision of form (b) now on file (19).

---

## 12. What is not yet understood (exact statements, nothing offered to close them)

- Whether f ≤ 1 at every place of every arrangement every part of which is still.
- Whether class W has members of every shape: the clock rate of each distribution (NU-7) and k < f² on all of its clock surfaces.
- Whether F3's mode (a free path that approaches a clock surface with ε = e for all own time) has members in arrangements of arbitrary shape.
- Whether bound free paths with e > 1 exist in members of class W.
- H-INF for arrangements that are not round.
- The function s of the step's point amount at places whose clock surface is not round (c5's item by the author's method).

---

## 13. For the author

No question. The meeting with one's own surface at a finite own time now has a general class: still arrangements meeting H-INF, a hypothesis on the area radius toward infinite distance. With the own surface read as the causal boundary (L11), that class goes in the direction of your words of 25 November 2026. The check found nothing that fails. It found 23 places to state more exactly, and one decision on file that the derivation left out: Document 12's exclusion of the one fixed number, which decides only that form of general relativity's merge.
