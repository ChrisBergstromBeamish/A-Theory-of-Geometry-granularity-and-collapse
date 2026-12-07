# FIX-DERIVE-STEP-OBS · Hand-back

**State:** DONE, Sunday 6 December 2026, 03:13 to 03:30 PST (by `date`). The 15 corrections K1 to K15 of `docs\object-granularity\reviews\CHECK-DERIVE-STEP-OBS.md` (its section 10) are applied to `docs\object-granularity\derive\DERIVE-STEP-OBS.md` in the checker's words, each with a note at its place. Backups first, beside each file: `derive\DERIVE-STEP-OBS.md.before_fix` (sha256 `dfd89b206ae1f48ba88fe2ad4f4dea951552470ce76bb65e2893e5e1b72df998`, identical to the file before the fix), `derive\scripts_step_obs\StepObs.lean.before_fix` and `StepObs_compile.log.before_fix`, and in `LEAN\patterns_codex2\derive_step_obs\` `StepObs.lean.before_fix` (sha256 `36a95173…bf95`) and `compile.log.before_fix`. Fixed derivation: sha256 `7898bb564f29d01a0d1ddb5fbe3693ec035d1712ed1c8f5c5d33bb8c03ec2210`, 352 lines (300 before; 98 lines new or changed, 46 replaced). Not touched: any SPEC, any review, any Lean root. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`. Every Markdown file was written with the file tools, never through a shell heredoc.

## Checks run before this hand-back

- **The fix's script** (`reviews\FIX-DERIVE-STEP-OBS_work\verify_fix_step_obs.py`, output `verify_fix_step_obs_output.txt` beside it), run on the fixed file, on this hand-back and on the fixed scratch Lean: 127 checks, "ALL PASS".
  - Every new text found the stated number of times (57 fragments, each once).
  - Every replaced text gone (47 checks), except where a note quotes it, in single curly quotes, to say what was claimed (physics item 9).
  - Listed words: 0 in our own sentences of the fixed file, of this hand-back and of the fixed scratch Lean. The only listed word in the file is the author's own word in his msg_1229, inside his quotation.
  - Quotations of the author: 16 attributed quotations found word for word in the archives, 0 not found. msg_1248, msg_182 and msg_1407 matched byte for byte against their own files (msg_1248 in both archives).
  - K1's new quotation was found in `RULERS_BY_POINT_AMOUNTS.md` (T8.1, item 3), and K10's "the author's sentence, under our reading of it" in `Circumstances.lean`. Every other new quotation is the check's own words (its objections 14 to 23), or this file's own proposed text for SPEC 3.5.
  - Backslashes: none doubled, none lost (97 before, 135 after; every backslash text of the file before the fix is still there; every drive letter is followed by one; every absolute path exists). The escaped table bars rose by exactly the 2 of K3's new cell, exp(\|W\|/C²).
- **The project's tools** (`project_tools_output.txt`):
  - `check_words.py`: 0 in our own sentences, on the fixed file and on this hand-back.
  - `check_numbers.py`: APPROX 0, CHOICE 19, VALUE 8, each read. The VALUE hits are the version and line labels the deriver reported. The CHOICE hits are "one metric", named as general relativity's premise, and "two observers", "two places", "one observer" and "one clock" inside statements over every two observers or places, or one observer's own units. None is a chosen case.
  - The numbers 5/4, 3/5, 1/2 and π appear only in the list of the check's witnesses (section 8). Those are non-emptiness witnesses, not a statement, a result or a worked example of the file.
  - `check_author_quotes.py`: 80 passages listed, 61 on the file before the fix. The tool pairs quotation marks across the whole file, so each passage shorter than 20 characters shifts every pair after it.
  - Paired line by line instead (`perline_quote_list.py`, output beside it): 75 passages in the fixed file, 20 in the archive (the author's), 55 not. I read each of the 55: all are quotations of files, SPEC text, catalog search strings or objections, and none is the author's. This hand-back has 9 passages, none the author's: the derivation's own words, file quotations and the brief's phrase.
- **One slip, said:** a throwaway helper for the line-by-line pairing was first written through a shell heredoc in the system temporary folder. That breaks the standing instruction on backslash text (THEORY_COMMON §6). It was deleted unused for any file, and rewritten with the file tool as `perline_quote_list.py`. No project file was touched by it.

## Each correction: place, applied, why

| # | Place | Applied | What and why |
|---|---|---|---|
| K1 | 4.2, first line | Yes | T8.1 item 3's own words replace the quoted summary, which came from `HANDOFF.md`, not from T8.1. Found in the file by the script. |
| K2 | R2, first sentence; 4.5 row 1 | Yes | "In A3.2's change of units ... its length read on Q's rods (A3.2 converts no length); P's own rods and clock at Q's place are the carrier's". The account is named; nothing derived moves. |
| K3 | R4; 4.2 item 2; 4.5 row 2 | Yes, narrowed | Γt in P's own reading only where W(P → Q) ≤ 0; where W(P → Q) > 0, exp(\|W\|/C²)·t, and Γ is the carrier's account. |
| K4 | R5; 4.4 item 3 | Yes | The interval's sameness carries its condition: the comparison speed converted in A3.2's links, the links of motion at the observer's place. The carrier account holds where γ_P f_P ≥ f_O (BRIDGE C1). |
| K5 | 5.1; the answer in one line; section 15 item 1 | Yes, narrowed | ‘Least step’ becomes ‘floor’ where ONE-CLASS carries only the floor; no step reaches the floor (`class_floor_strict`). |
| K6 | R7 (b) and its last sentence; 5.2 (time part, example); the answer in one line; section 7 M3; section 14; section 15 item 1; section 16 item 1; section 17 | Yes, narrowed and strengthened | The accounts are named. The account-free condition is the headline (Circumstances (vi)); the reading against msg_1248 is removed. |
| K7 | R8; 5.4; SO-INTERVAL's words | Yes, narrowed | Exactly √\|s²\| only where s² ≠ 0, as the Lean's hypotheses require. |
| K8 | R9; 6.4; section 7, the boundary | Yes, narrowed | ‘Finite’ holds in the account of A3.2 and the bridge, (α). In (β), where the causal boundary on file sits (msg_1407), the clock rate on the surface is zero. (β) merges no two observers' surfaces; the merging step is BEYOND_GENERAL 2.2 (a). |
| K9 | Section 7: the premise, the M1 bullet, the M2 heading, the M3 heading, the observations; and R10 | Yes | The clause ‘M1 stops holding’ is removed (DOES NOT AGREE). The departures are P-CONT and P-INT. Section 7 as rewritten is below (physics item 8). |
| K10 | Section 11 | Yes | Three rows: BRIDGE D5 (IMPORT); the reading of the author's sentence in (vi) (UNTRACED until confirmed); BRIDGE C1 (IMPORT reduced). |
| K11 | Section 8, the Lean texts | Yes | `∀ (x : E) (t : ℝ),` and `∃ x : Space,` as the file has them. |
| K12 | Section 8, SO-MERGE | Yes | The freeze cards `step_one_number_iff` as new and cites `conservedAmong_fixed_iff` for the durations half (G2). |
| K13 | 5.4 | Yes | Why the common lower bound over every observer is zero while every observer's own floor is positive (SHARE-M; the packet leaves the fast reader's class, A6). |
| K14 | R7 (b) | Yes | At different places the comparison of directions between the platforms' rods is part of the condition; at a common place it is direct. |
| K15 | Section 12, the law list | Yes | R7 (b) and 5.2 rest on the reading of the author's sentence in (vi), UNTRACED until confirmed. |

**Edits beyond the 15, same direction, listed for review:**
- R10 rewritten to match section 7 after K9; the brief asked for this.
- Section 7:
  - after the premise paragraph, a note in the brief's words: M1 a straw figure, agreement never a result;
  - P-CONT's relatives: P-HIST, CONT and CONT-O, with DERIVE-GRAIN-PREMISE Theorem 4.4 and DERIVE-TICK section 16, Premise 1, as the brief asked;
  - P-CONT's premises named (those of `least_step_bound`, already in section 11);
  - the M2 bullet headed "M2 (P-INT)" and given K7's "for s² ≠ 0";
  - "The burden" now on P-CONT and P-INT (the check's section 9 (e));
  - a closing paragraph after the observations: neither observation separates this file from general relativity, and what would (the check's section 6).
- Section 15 item 2: the time part by the sign of W (K3's direction).
- Section 17, SO-INTERVAL: "greatest lower bound, reached where the interval is not zero" (K7's direction).
- Section 19, objection 9: the account named (the check's section 12).
- Section 11: the GR-MERGE row names P-CONT and P-INT and calls M3 this file's construction; a row added for the check's witnesses.
- Section 14: the list of the fix's narrowings.
- State line and a "Fixed" paragraph; section 18: the fixed files.
- Section 8: SO-READ's words name both accounts (K2) and the carrier's time part (K3); SO-MERGE's words name the account of its durations half (K6).
- The scratch Lean: docstrings only (below).

**Carried in (brief items 3 and 5):**
- The check's Lean: section 8 lists all seven statements by name, with the file `check_derive_step_obs\CheckStepObs.lean` and its sha256: `w1_boost_hyp`, `p41_pass`, `w2_zero_interval_and_floor`, `w2_numbers`, `w3_least_step_motion_nonempty`, `w4_equal_speed_relative`, `w5_durations_blind`. Each is labelled as the check's, not a card, a result or a worked example. They are also cited where they bear: 5.2, 5.4, the objections, and the premise table.
- The check's objections 14 to 23 are in section 19, with the line that the derivation's 13 stand.
- The check's list of what is not yet understood (its section 11) is in section 9, word for word.

## The list for physics item 9 (no watering down: what was weakened, where, and why)

- **Narrowed** (each place says what was claimed, what stands and why):
  - **R4, 4.2 item 2, 4.5 row 2, section 15 item 2 (K3).** Claimed: the time part of every step at rest on Q's platform is Γ times in P's own reading, for either sign of W. Stands: Γt in P's own reading only where W(P → Q) ≤ 0; otherwise P reads exp(\|W\|/C²)·t, and Γ is the carrier's account. Why: the check's E1, and BRIDGE C1: the carrier of P's energy factor exists at Q only where Γ ≥ 1. The bound k_W on d is unchanged.
  - **5.1, the answer in one line, section 15 (K5).** Claimed: with ONE-CLASS every observer's own ‘least step’ is one number on its own instruments. Stands: its own floor is; the least step is one number only when the class's whole description is. Why: ONE-CLASS fixes the floor's number and no more.
  - **R8, 5.4, section 7, SO-INTERVAL, section 17 (K7).** Claimed: the observer moving along the step reads exactly √\|s²\|, for every step. Stands: only where s² ≠ 0; where s² = 0, it is the greatest lower bound and no observer reads it. Why: the Lean's hypotheses; on a step of zero interval every speed below C gives d·γ(1 − β) > 0.
  - **The accounts named (K6): R7, 5.2, the answer in one line, sections 7, 14, 15, 16, 17.**
    - "The tick is common where I = 0" holds only through the clock rates in A's units.
    - In the observers' direct readings it fails for the derivation's own example: at a common place, equal speeds in different directions give I = 0 against the platform, and still γ_rel > 1 (the check's F1 and `w4_equal_speed_relative`).
    - In every account on file, a common reading needs W = 0 between every two observers, and no relative motion (Circumstances (vi)). That is now the headline, and it is stronger.
  - **R9, 6.4, section 7, objection 9 (K8).** Claimed: the tick read on each observer's own causal boundary is ‘finite’, with no account named. Stands: finite in the account of A3.2 and the bridge, (α). In the observer's own one-number calculation, (β), where the causal boundary on file sits, the clock rate on the surface is zero, and the tick there grows without bound as the surface is approached. Why: the check's test 6 and I1.
- **Removed as not agreeing:** R10's and section 7's clause that general relativity's premise ‘stops holding’ wherever observers read each other's durations γ_rel or Γ times. General relativity's one metric gives those readings: agreement, not a departure (K9, the check's section 6).
- **Removed as reading against the author:** "your net force of 19 November, not the work, separates them" (section 15 item 1), and the same contrast in R7 and 5.2 (K6).
- **Strengthened:** the account-free condition of K6. The burden is now placed exactly, on P-CONT and P-INT, where the difference is real.
- None of these lowers a proved bound or removes a derived result. No Lean statement changed.

## Physics item 8, as rewritten (section 7 of the derivation, its load-bearing text)

**The premise (GR-MERGE; general relativity, IMPORT, the comparison side; never a premise here).** FREEZE-GEO-DEFS section 7, item 1: "one metric for every observer, the clocks read off it"; every clock is read off it along its own motion, so in general relativity observers at an event in relative motion read each other's durations γ_rel times, and the clocks of observers on platforms at two places stand in the ratio of its time–time components. With it, the amount of energy is a number fixed at infinite distance and carried to every observer (GR_PROMPT section 1), and the boundary is "one causal boundary shared by every observer" (`Merge.lean`). For the step it touches two premises: **P-CONT**, a body's successive positions can lie arbitrarily close (the continuum; `LeastStep.lean`'s statement of what `least_step_bound` touches); **P-INT**, the size of a step is its interval, the one number every observer shares. (M3 below, a least step the same for every observer and place, is this file's construction of what a merged least step would be; general relativity holds none.)

- **M1 is a straw figure.** General relativity's one metric itself gives the γ_rel and Γ readings. Those readings are agreement, not departures, and agreement is never a result. They are not where general relativity stops holding.
- **M3 is the derivation's own construction,** not a premise of general relativity.
- **P-CONT stops holding** on each observer's own instruments: every step of its class is longer than its own positive floor (`least_step_bound`; R1; on SUCC-OPT, A1, A3, A4, A6, A7, CB-INSIDE). The grain and the tick carry the same failure of the continuum, with its relatives on file:
  - P-HIST (DERIVE-GRAIN-PREMISE section 8) stops holding below each pattern's grain, on A4 and SUCC-OPT;
  - CONT is false on A3 and A4, and CONT-O on A1 (with K-X.7), A2, A3, A4, A6, A7, with CB-INSIDE for space (DERIVE-GRAIN-PREMISE, Theorem 4.4);
  - the continuum of a clock's readings stops holding below 2·arccos(η)/Δω on each packet's own clock (DERIVE-TICK section 16, Premise 1).
- **P-INT stops holding as the carrier of the least step:** the merged size keeps exactly what every observer in relative motion shares, and on P∥ that has no positive floor (SO-INTERVAL: passing steps of zero interval), while every observer's own d has one (R1).
- **The observations.** The two first named could be made, and neither separates this file from general relativity: its one metric with special relativity at a place gives the same ratios within [1/k, k] in the first, and the same own times in own units in the second. Each separates the file only from M1 and M3 as first written. What would separate them:
  - for P-CONT, the minimum-scale README's observation (line 156), named on file, with no data on file;
  - for P-INT, no observation on file. What would have to be observed: successive collapse configurations of a registered particle on an observer's own instruments, d above that observer's class floor, with steps of zero interval among them.

## The cards, as corrected (all GENERAL; section 8 of the derivation)

- **SO-READ** (every packet, mode measure, step, threshold, Γ > 0, unit direction, γ²(1 − β²) = 1, every real inner-product space for the change at a place).
  - Words:
    - Between observers on platforms, in A3.2's change of units (lengths on the other observer's rods), the reading is `retime`, with the delay Γ times. The pairing, the floor and the least combined step (with c/Γ) are the same; the pure-time floor is Γ times.
    - At a place, the interval and every phase are the same. The combined length moves within γ(1 + \|β\|) both ways, both ends reached on whole classes; with SHARE-M, the least combined steps lie within that factor.
    - On P's own rods and clock at Q's place (the carrier), d moves within k_W both ways. The time part of a step at rest on Q's platform is Γ times in P's own reading where W(P → Q) ≤ 0, and exp(\|W\|/C²) times where W(P → Q) > 0.
  - Lean: unchanged (`retime_pairing` … `carrier_doppler`).
- **SO-MERGE** (every index type of observers, every set, every factor).
  - Words:
    - Every member of D reads every step as one number exactly when the length and time factors agree on D.
    - A duration, read through the clock rates in A's units (the account of the observers on platforms), reads one number on every member's clock exactly when (ln f_j − ln f_i) − (ln γ_j − ln γ_i) = 0 between every two.
    - In every account on file, one reading of every step needs the integral of f · dr zero between every two members, and no relative motion.
  - Lean: `step_one_number_iff : (∀ i ∈ D, ∀ j ∈ D, ∀ (x : E) (t : ℝ), φ i * ‖x‖ + C * α i * |t| = φ j * ‖x‖ + C * α j * |t|) ↔ ∀ i ∈ D, ∀ j ∈ D, φ i = φ j ∧ α i = α j`; `durations_one_number_iff`.
  - For the freeze: `step_one_number_iff` is carded as new, and `conservedAmong_fixed_iff` (gemini `General\Circumstances.lean:194`) is cited for the durations half.
- **SO-INTERVAL** (every reading; every packet of P∥, any mode measure, any frequencies).
  - Words: every reading of a step is at least √\|s²\|, and, for s² ≠ 0, the observer moving along it reads exactly that. For every packet whose wave vectors lie along one direction and which has a pure-time passing successor, there is a passing step of zero interval whose combined length is 2C\|t₀\|.
  - Lean: `zero_interval_passing : ∃ x : Space, (x, t₀) ∈ LeastStep.Pass P η ∧ ‖x‖ ^ 2 - c ^ 2 * t₀ ^ 2 = 0 ∧ LeastStep.d c (x, t₀) = 2 * c * |t₀|`, with `d_ge_sqrt_interval`, `boost_to_pure_time`, `boost_to_pure_space`.
- G8 is unchanged: N = 3, S = 0, W = 0, T = 0.

## The Lean result

- **The scratch, fixed:** docstrings only. The module docstring gains a fix note pointing to the check's witnesses; `retime` names A3.2's account (K2); `durations_one_number_iff` names its account (K6); `boost_to_pure_time` and `boost_to_pure_space` say the interval is nonzero (K7). No statement and no proof changed; no `sorry`, no `admit`.
  - `StepObs.lean`, 782 lines, sha256 `0ce3b559e9b98b09c9ebfd098dfdb09206da43f857f7c81d886d898a5f374676`.
  - It is now in `derive\scripts_step_obs\` and in `LEAN\patterns_codex2\derive_step_obs\`, with its log.
- **Compiled on copies** in `LEAN\patterns_codex2\fix_derive_step_obs\`, with `lake -d LEAN\patterns env lean <copy>`:
  - `StepObs.lean`: exit 0, no warning, 5.4 s; 39 `#print axioms` lines, each `[propext, Classical.choice, Quot.sound]` (`compile_fix.log`, sha256 `546323b6…de03`).
  - `CheckStepObs_fix.lean`: the fixed scratch followed by the checker's `CheckAppend.lean.part` unchanged; 910 lines, sha256 `fe527068…9481`. Exit 0, no warning; 46 axiom lines, each the same three standard axioms (`compile_check_fix.log`). So the check's seven witnesses still compile against the fixed scratch.

## For the controller

- The freeze (T3) can take SO-READ, SO-MERGE and SO-INTERVAL as section 8 now cards them. `step_one_number_iff` is new; the durations half cites `conservedAmong_fixed_iff` (K12).
- The check's note for you stands, untouched here: FREEZE-GEO-DEFS section 7 item 5 (frozen) states "one clock rate per event" as general relativity's premise. Its next check should read item 5 against item 1, as K9 did here.
- Section 16 item 1's proposed text for SPEC 3.5 and K-M3.8 is the corrected one (K6).

## For the author

No least step is common to every observer: a set of observers reads every step as one number, in every account on file, exactly where the integral of f · dr between every two of them is zero and none moves relative to another, and that is your f · dr requirement of 3 December with the frame's own observers included. The derivation had told you that your net force of 19 November, not the work, separates observers moving at equal speeds in different directions; that read against your msg_1248 and is removed, because once the frame's own observers are included your f · dr requirement and your net force separate them alike. General relativity's one metric gives the same time readings (γ between observers in relative motion, the ratio of clock rates between places), so those are agreement, not departures; its two premises that do stop holding are the continuum, on each observer's own instruments, where every step of its class is longer than its own positive floor, and the interval as the carrier of a least size, since whole classes of packets have passing steps of zero interval while every observer's own floor stays positive.
