STATE: DONE. Sun 6 December 2026, 04:24 to 04:41 PST (by `date`), by FIX-DERIVE-MEETING-CLASS (the 2026 Laptop; Claude, Opus; no sub-agents). Read first: `PHYSICS_RULES.md` (items 7 to 14), `PROOF_GATE.md`, the derivation, its scripts and scratch Lean, the check with its `_work` folder and its Lean, and `reviews\SERIES-ALIGN-14.md` (C14-1).

# FIX-DERIVE-MEETING-CLASS · hand-back

Paths: GR = `GR\`; TR = GR`theory_repo\`.

**Files changed:**
- `TR\docs\gr-doc11-beyond\derive\DERIVE-MEETING-CLASS.md`: now 401 lines; sha256 43752C3E44D6656484B5419153B76DE05B242424C0F7EFA0A467A0A38959CCDC.
  - Its backup: `DERIVE-MEETING-CLASS.md.before_fix` beside it, sha256 1FC5692F…7BD7, the text the check read.
- `LEAN\patterns_codex2\derive_meeting_class\DeriveMeetingClass.lean`: 466 lines; sha256 D1781770F521B9B26000B685CC0BF2E81F8E70DA9C98E8125743DAE2213A123A.
  - Its backup: `DeriveMeetingClass.lean.before_fix` beside it, sha256 F06CC605…1B6C.

**Files made:**
- `LEAN\patterns_codex2\fix_meeting_class\`: `DeriveMeetingClass_fix_copy.lean` and `fix_compile.log`.
- `TR\reviews\FIX-DERIVE-MEETING-CLASS_work\`:
  - `verify_fix.py` with `verify_fix_output.txt`;
  - the project checks' outputs (`check_words_output.txt`, `check_L_output.txt`, `check_L_report.md`, `check_quotations_output.txt`).
- This hand-back.

Nothing else changed. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`; no commit.

---

## 1. Each correction and its place

Each place carries a note *[Fix n]* in the derivation.

| Fix | Place in the derivation | What was applied (the checker's words) |
|---|---|---|
| 1 | 4.1, the κ paragraph | MC-3 and MC-8 hold with κ·R for every continuous κ; MC-6 only where κ ≤ γ at τ₁ (first form) and where κ stays bounded near Z (form at Z) |
| 2 | 4.4, its Lean line; card B; scratch docstring of `own_surface_met_at_a_place` | MC-4's second sign case cited to the checker's `own_surface_met_at_a_place_neg`, carried into the scratch file |
| 3 | 4.5, the inference; card B's input; MC-5's Lean line | "no upper bound on the levels toward 1", then c₀, c₁, c′ and the mean value theorem on [c′, c₁]; card B takes "no upper bound on [c₀, 1), and ε(c₀) > 1" in place of the limit; the checker's `level_where_share_rises_of_unbounded` carried |
| 4 | 4.5's bold sentence; section 0 item 4 | "in every arrangement every part of which is still (the class of T1, which the free form needs), N bodies of arbitrary shape an instance, whose clock surfaces ..." |
| 4, carried | section 0 item 4's head; 4.5's next sentence; 4.10; section 10; section 11 item 2; section 13 (4); card B's G3; MC-5's section comment in the Lean | *still* added beside MC-5's class at every place that states it, so that the text says one thing |
| 5 | P14 | "(in the round class DERIVED: R = r, with the joined rods, premise 4, HINT, L6; RULERS_BY_POINT_AMOUNTS T8.5)" |
| 6 | 4.6, the time on A's clock; card C | dt_A/dτ = E/f², bound with E_max, the largest E on the closed interval; in free motion E_max = e |
| 7 | section 0 item 5 | "passed at a finite own time ... before Z wherever k stays above a positive value near Z ...; met at equality where f² − E·k is continuous along the path (MC-3 (ii); MC-8 otherwise)" |
| 8 | 4.7, class W's parenthesis; `class_W`'s Lean docstring | "(among them every object let go with no speed relative to the platform at a place where f ≤ 1, e = f there)" |
| 9 | 4.7, the NU-7 sentence; card D | NU-7 sentence replaced; the exactness at a place; "Class W members of arbitrary shape are not shown." |
| 10 | 4.8, first sentence and the mountain-pass bullet | "with ε on S₀ equal to one of its one-sided values"; "and ε with them wherever the two jumps do not keep R/u the same" |
| 11 | 4.9; the 7.2 box head and opening sentence; 4.10; G8; section 13 (2) | F3 shown only by the toy, SPECIFIC; the box head and opening sentence in the checker's words; T = 1 (SPECIFIC) |
| 12 | section 5, P's bullet | 3.8's chain factor e₀/e_N named a different quantity, with f_P/f_O = 1.142702521585705167849954 and e_P/e_O = 0.7071067811865475244008444 (25 digits shown; Worked Example I's values) |
| 13 | section 5, P's bullet | "at least the smallest energy P registers (Document 6, 3.6 (c); HINT, L8; not this derivation's level share ε)" |
| 14 | section 0 item 8 | "the step's own form of the condition is 1/γ ≤ 2g·s/C²: on round clock surfaces (s = R, g = ā) the same statement as Document 6, 3.6 (b), elsewhere a second statement, which nothing on file makes an own surface (section 6, item 3)" |
| 15 | section 7 item 6 | MC-4's hypotheses in the level c = f, with dε/dc = 4.744294494358218316348058 and dc/dτ = −0.1127026717488249337979159 C/L (25 digits shown) |
| 16 | section 8 item 1; section 0 item 9 | "one observer's number, A's, to everyone ... (Document 10, (M2), its second part; with another observer's number, (M2)'s first part gives α_i/β_i equal to that observer's ratio)" |
| 17 | section 8 item 2 | "Where f ≤ 1 (a hypothesis here: no result on file gives f ≤ 1 at every place of every arrangement), with γ ≥ 1 this is f = 1 and γ = 1" |
| 18 | section 8 item 4 | "(round class, SPECIFIC: BEYOND T1.4 (iii), as Document 10's SPEC flags it)" |
| 19 | section 8 item 5; section 0 item 9 | 6 (a) decides form (b) only; form (b) decided on file by Document 12's 3.5 (v) with (iv′); C14-1's conditions and what it does not decide written out (section 3 below) |
| 20 | section 3, the quotation | the source's words, "an observer passing it fast enough (γ ≥ C²/(2ā·R)) lies inside its own surface there", with (on it at equality; F10.3: on or inside) |
| 21 | section 12 item 5 | "notes its review" |
| 22 | section 9 | "(376 lines, 344 of them not blank;" for the file as first written; the fixed file's own line follows |
| 23 | premise table (P18, and the law list's hypotheses); section 10; 4.10 | P18 · f ≤ 1 where it is used · HYPOTHESIS; the not-yet-shown line; "(members of arbitrary shape not shown)" |
| New numbers | section 7 item 7 | t_A and t_P at 40 digits, with the checker's values in full (section 5 below) |
| Lists | section 10; section 11 | the check's list of what is not yet understood (its section 12, all six items) and its note on c5; its objections X1 to X8 (its section 10) |
| State | line 1 | the fix's state line, the deriver's kept after it |

---

## 2. The list for item 9 (no watering down): what was narrowed, and what was strengthened

**Narrowed.** At each place: what was claimed, what stands, and why.
1. **MC-5 holds for STILL arrangements only** (fix 4).
   - Claimed: every arrangement of N bodies of arbitrary shape meeting H-INF.
   - Stands: every such arrangement every part of which is still.
   - Why: the free form, e the same along a free path, holds only in that class (T1, the derivation's own section 1).
2. **"Every bound object has e ≤ 1" is removed** (fix 8).
   - Claimed: every bound object is in MC-7's parenthesis.
   - Stands: every object with e ≤ 1, among them every object let go with no speed relative to the platform at a place where f ≤ 1.
   - Why: no result on file gives it, and the derivation's own path equations (P17) give bound free paths with e > 1. They are circular free paths at every area radius 3L/2 < r₀ < 2L in Worked Example I's arrangement, which is outside class W, with e² − 1 = (2 − r₀)/(r₀(2r₀ − 3)) in units of L (the check's D1; there is no difference between inside and outside L, and L enters only as the unit).
3. **f ≤ 1, used without a label, becomes a hypothesis, and is labelled** (fixes 8, 17, 23).
   - It is P18, HYPOTHESIS, in the premise table and the law list.
   - Section 8 item 2 now holds where f ≤ 1.
   - The general statement there stands as written: the integral of f · dr between the object and A, the work of its motion included, is zero.
4. **Class W members of arbitrary shape are not shown** (fix 9).
   - Claimed: NU-7 gives members of every shape.
   - Stands: the class, and its exactness at a place (D7).
   - Why: NU-7 gives a positive clock rate only, not k < f² on every clock surface.
5. **The F3 toy is SPECIFIC** (fix 11).
   - F3's statement (4.9) is general, but no member is shown except the toy.
   - The box now says SPECIFIC, and gate point 5a's opening sentence, which presupposes a general counterexample, is replaced by the checker's.
   - It stays listed to the author.
6. **MC-6 with a factor κ needs κ ≤ γ** (fix 1).
   - Claimed: MC-6 for every continuous κ.
   - Stands: MC-6 where κ ≤ γ at τ₁, and where κ stays bounded near Z.
   - Why: f·R ≤ u gives f·κ·R ≤ γ·u only where κ ≤ γ (D6).
7. **Section 0, items 5 and 8, get back the conditions their sources state** (fixes 7, 14).
   - Item 5 gets MC-6's two hypotheses: k above a positive value near Z, and continuity for equality.
   - Item 8 gets section 6 item 3's reading: the step's form is one statement with Document 6's on round clock surfaces and a second statement elsewhere.
8. The checker also narrowed section 8 item 4 (fix 18): the step from A's surface to Z is round class, SPECIFIC, as Document 10's SPEC flags it.

**Strengthened.** Each is cited to the checker's Lean, `LEAN\patterns_codex2\check_meeting_class\CheckMeetingClass.lean`, and carried word for word into the scratch file.
1. **MC-5 holds from *no bound* alone** (fix 3).
   - `CheckMeetingClass.level_where_share_rises_of_unbounded` asks only for no upper bound on [c₀, 1) and ε(c₀) > 1, in place of a limit and ε > 1 on the whole band.
   - The scratch's inference, ε > 1 on some band [c₀, 1), did not follow from *no bound* (D4). It is replaced, not weakened.
2. **MC-4's second sign case is proved** (fix 2): `CheckMeetingClass.own_surface_met_at_a_place_neg` (ε′ < 0, toward higher clock rates).
3. From the check's verdicts, now written in the derivation:
   - class W is exact at a place (D7);
   - the places where an object with γ ≥ 1 can be on its own surface are exactly {f ≥ k} (D8);
   - the decision of form (b) is now on file (fix 19).

Nothing else was weakened. No result was left out: the check's lists and objections were added, and Document 12's decision, which the derivation had left out, is now cited.

---

## 3. Physics item 8, as corrected

1. **The premise needs *A's*.** General relativity's premise is one causal boundary for every observer, made by carrying one observer's number, A's, to everyone: exactly α_i = β_i (Document 10, (M2), its second part). With another observer's number, (M2)'s first part gives α_i/β_i equal to that observer's ratio (fix 16).
2. **The finite own time is called agreement** (section 8 item 3), and it is marked as an observation that is not load bearing. The check agreed (its 6 (b)), and it is kept.
3. **Whose surface is met is carried by the mathematics.**
   - S(x*) lies on Q's own surface exactly when f_Q = k(x*), by algebra.
   - By conjunct (iv) with 𝓜_inside ≠ 0, no other observer's surface meets it there.
   - For observers in motion this uses H-AREA. The check agreed (its 6 (c)), and it is kept.
4. **6 (a) decides ONLY form (b).** It is now decided on file by Document 12's 3.5 (v) with (iv′): Mercury's orbit and the Cassini light time exclude form (b) held with the clock step and the free paths.
   - The derivation left this out; it is now cited in section 8 item 5, with its conditions as C14-1 gives them. C14-1's words: "So the carriers support exactly this: form (b), held with the clock step and the free paths, is excluded by Mercury's orbit and the Cassini light time, for the rulers of 3.5 (iv′) with R-b's class, in the round still setting, with the source's other rows kept."
   - Its carriers:
     - G12.1 to G12.3 (`RulersAll.lean`, GENERAL in the rulers, REV-16) and `mercury_cassini_every_bounded_rulers`;
     - R-a and R-b, named hypotheses (IMPORT);
     - four NUMERICAL hypotheses certified outside Lean (REV-16 MC2);
     - physics proof 7.1 for the fixed-number clock rates and the step to the turns and the light time.
   - Its other conditions:
     - the round still setting is SPECIFIC in the arrangement (Document 12's P21; its general case is a6);
     - Mercury and Cassini are a worked example, waiting on the author's yes by name. C14-1 notes that the word *Decided* waits on that yes if gate point 5 is read so.
   - The direct test alone, ā·R² on platforms at places of different clock rate, is not on file.
5. **Form (a) and the naming stay open:** 6 (b), none made; 6 (c), none on file.

---

## 4. The cards, as corrected

Proposed library file: `Proofs/General/MeetingClass.lean` (Part I root; one Lean writer). The full cards are in section 9 of the derivation.

- **Card A · `free_path_meets_own_surface`** (MC-1 to MC-3).
  - Inputs: as written; H-AREA named.
  - Output: on or inside ⟺ f²·R ≤ e·u; the passage time is finite, with the object outside before it; D(τs) = 0 where D is continuous.
  - With κ: MC-3 holds for every continuous κ.
  - Offered by the check, optional, not applied: the free form from M-4 alone, without law (T).
  - Freeze: now.
- **Card B · `own_surface_met_in_every_arrangement`** (MC-4, MC-5; fixes 2, 3, 4).
  - Inputs: an arrangement every part of which is still; ε differentiable on [c₀, 1), with ε(c₀) > 1 and no upper bound on [c₀, 1) (H-INF), in place of a limit; a path whose clock rate has a derivative of sign opposite to ε′.
  - Output: c* with ε′(c*) > 0 and ε(c*) > c*; γ = ε(c*)/c* > 1; outside just before, inside just after; the same for ε′ < 0 toward higher clock rates.
  - Pseudo code: `level_where_share_rises_of_unbounded`, `critical_motion`, `own_surface_met_at_a_place`, `own_surface_met_at_a_place_neg`.
  - Freeze: now.
- **Card C · `free_path_meets_before_zero`** (MC-6; fixes 1, 6, 7).
  - Inputs: as written, with f² − E·k continuous, and k ≥ k₀ > 0 near Z.
  - Output: the meeting at τs before τ₁ (before Z), where f² = E·k and f > 0, outside before it. Its time on A's clock is at most t_A(start) + E_max·Δτ/f_min².
  - With κ: only where κ ≤ γ at τ₁, and κ bounded near Z.
  - Freeze: now.
- **Card D · `never_meets_class_W`** (MC-7; fixes 8, 9, 23).
  - Output: outside at every own time; e·k < f² for e ≤ 1 and k < f²; W is exact at a place; no claim about every bound object.
  - Test: members of every shape need NU-7 and k < f² on every clock surface, neither derived.
  - Freeze: now.
- **Instance card:** `shell_B_meets_own_surface` (scratch `shell_meeting_instance`), unchanged.
- **The gate, G8:** N = 4, S = 0, W = 1 (Worked Example I, published), T = 1 (SPECIFIC).
- **The gate, G10:** CHECK-DERIVE-MEETING-CLASS, done.

**Specific cases cited, none load bearing, for the author's list:**
- the check's D1, the circular paths in Worked Example I's arrangement, the reason for removing a claim (section 2 item 2);
- Worked Example I's two factors at the meeting (fix 12) and its level-form numbers (fix 15), both substitutions into the instance of section 7;
- the toy, SPECIFIC.

---

## 5. The new numbers

The numbers are t_A and t_P at the meeting, in units L/C. Each was computed at 60 digits, two ways: the quadrature of e_B/f² dτ, and the published I.5 formula. The two agree to 40 digits. Forty significant digits are shown.

| | Value, 40 digits shown | The check's value, in full |
|---|---|---|
| t_A | 13.40837947708225248642998322012635595246 | 13.4083794770822524864299832201 (30 digits shown) |
| t_P = f_P·t_A | 8.210921999114362673633252732312819493649 | 8.210921999114362673633253 (25 digits shown) |
| f_P = √6/4 | 0.6123724356957945245493210186764728479915 | |

- Each of the check's values is the 40-digit value at its own number of digits; `verify_fix.py` confirms it against `c2_recompute_output.txt`.
- f_P/f_O, e_P/e_O, dε/dc and dc/dτ were recomputed too, and each matches the check's output at 25 digits.

---

## 6. The Lean

- **The copy:** `LEAN\patterns_codex2\fix_meeting_class\DeriveMeetingClass_fix_copy.lean`, the same sha256 as the fixed scratch file.
- **The command:** `lake -d LEAN\gemini env lean DeriveMeetingClass_fix_copy.lean`, run from that folder.
- **The result:**
  - exit 0, no error;
  - one linter warning: the binder `hc₀` of the checker's `level_where_share_rises_of_unbounded` is not referenced, the same warning as in the checker's own log, carried word for word;
  - `#print axioms`: [propext, Classical.choice, Quot.sound] for all 17 statements, the deriver's 15 and the checker's 2;
  - no `sorry`, no axiom declaration.
- **The checker's two statements** are in the scratch file byte for byte (`verify_fix.py`, Part 5).
- **Left as it was:** the header docstring's phrase on M-4, "reads every amount at γ times". The check's premise audit notes that REV-12 found it stronger than the Lean, but it is not one of the 23 corrections. It is listed here for the Lean writer.

---

## 7. The confirmation

**`verify_fix.py`** (`TR\reviews\FIX-DERIVE-MEETING-CLASS_work\`), run `python -I -B -X utf8 verify_fix.py`: 188 checks, all True (`verify_fix_output.txt`).
- Every new text of the 23 corrections appears once.
- No replaced text remains, and each replaced text was present in the backup.
- Every fix has a note at its place.
- No listed word appears in our own sentences, in the derivation, in the scratch Lean's comments or in this hand-back. The author's own quoted words are separate: 4 of them hold a listed word, and each is found word for word in his archive.
- Every quotation is exact. 41 are found word for word in their sources: the author's archives, the published pages, OWN_BOUNDARY, the SPECs, SERIES-ALIGN-14 and the check. The other 20 are the derivation's own objection phrasings and search strings, unchanged from the checked text.
- The 40-digit values match the check's output.
- The derivation is UTF-8 with no byte-order mark, has LF line endings only, and has quotation marks and backticks balanced on every line.

**The project's checks**, run from `GR\project\tools\`:
- `check_words.py`: 0 in our own sentences.
- `check_L.py`: REGION 8, each beside the no-difference sentence.
- `check_quotations.py`: the author's words are all found, msg_623 and msg_629 in the archive `wp10_gr\chris_words_2026-11-12\`. It also lists X7 and X8, the check's objection phrasings, because they stand within its reach after msg_1240 in X6's answer. Both are word for word in the check.

---

## 8. For the author

An object in free motion reaches its own surface (read as its own causal boundary) at a finite time on its own clock, on A's clock and on every platform's clock, at a place where clocks still tick, before it could reach Z, in every arrangement every part of which is still whose clock surfaces grow without bound toward infinite distance, with no shape and no number of bodies named. The surface it reaches belongs only to the observers whose clock rate equals k = 2G𝓜_inside/(C²R) at that place, not to everyone, and general relativity's way of merging everyone's surface into one, in its one-fixed-number form, is already excluded on file by Mercury's orbit and the Cassini light time (Document 12, with its conditions), while the other form and which surface the words causal boundary name are still open. The independent check found nothing that fails: this fix narrowed eight statements to exactly what their carriers hold, strengthened two (MC-5 and MC-4) with new Lean proofs, and lists every change above with its reason.
