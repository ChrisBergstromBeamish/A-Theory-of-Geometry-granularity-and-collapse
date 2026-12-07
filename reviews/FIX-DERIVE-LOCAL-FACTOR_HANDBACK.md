# FIX-DERIVE-LOCAL-FACTOR · hand-back

**State:** DONE, Sunday 6 December 2026, 03:36 to 03:53 PST (by `date`). The one fix round of `docs\force-electrostatic-overlap\derive\DERIVE-LOCAL-FACTOR.md` after its independent check `docs\force-electrostatic-overlap\reviews\CHECK-DERIVE-LOCAL-FACTOR.md` (17 verdicts: AGREE 2, AGREE AFTER CORRECTION 15, DOES NOT AGREE 0; 22 corrections). Read first: `PHYSICS_RULES.md` (items 7 to 14, handed at the start), `PROOF_GATE.md` whole; the derivation whole, its `scripts_lf\` and its scratch Lean; the check whole, its `corrections.json`, `check_lf_output.txt`, `verify_corrections.py` (head) and its Lean (`CheckLocalFactor.lean`, `DeriveLocalFactor_members.lean`, the three compile logs); the archive files of msg_113, msg_114, msg_115, msg_925 and msg_926, each whole (`PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\`; `GR-Dec 3\chris_words\` holds none of the five).

**Backups:** `derive\DERIVE-LOCAL-FACTOR.md.before_fix` (SHA-256 `4a66381530380b9339dd4ed2f347130605c3dc15bc9079010e46d49ee0d57581`, the version the check read); the scratch Lean's `DeriveLocalFactor.lean.before_fix` in `LEAN\patterns_codex2\derive_local_factor\` and in `derive\scripts_lf\` (SHA-256 `35ba34eb9d795f64ad66a6b52247bae750ad8616ecb530d111edf9471b23e10b`). The corrected derivation: 556 lines, SHA-256 `f5a46b679fb21c56b3780ebd8c3fadc971df71c31ba89df6a45ceb78bdda1182`.

**What was done.** All 22 corrections applied in the checker's words (the new texts of `corrections.json` stand verbatim, each once), each with a note headed **[Fix N]** at its place (53 notes). Every narrowing note says what was claimed, what stands and why, marked "NARROWED, instruction 9". Where the check's verdicts name the same words at other places (verdict 3: section 13, section 22, LF-10; verdict 6: correction 8 for LF-5; verdict 7 and correction 17: LF-6's class), the correction is carried there, with a note marked **carried**. The check's Lean statements are cited by name and file; its two general statements and two members are carried into the scratch. Cards LF-2 and LF-4 restated. The check's unfounded objections are the derivation's objections 17 to 23; its list of what is not yet understood stands in section 22. A new section 28 lists the corrections with their places. No other file changed: not the SPEC, not the check, not any object file, not `patterns`, `patterns_codex` or `gemini`; no `lake build`.

## 1. Each correction and its place

| N | Kind | Place(s) in `DERIVE-LOCAL-FACTOR.md` |
|---|---|---|
| 1 | NARROWED | section 1, LF-1's class (note in the row's last cell); carried to section 22 |
| 2 | NARROWED | section 5, LF-2's reading; section 14, LF-10 item 3; carried to section 6 (To E-4 (iii)), section 13, section 22, objection 7, the LF-2 card |
| 3 | condition added | section 6, LF-0 item 7 (the f · dr form of OC-1 on CS-P15's rulers or BRIDGE E7 with CARRIER-VOL) |
| 4 | factor 2 | section 8, LF-5 item 2: the like pairing is ab cos φ·E(m)/ω (check K8) |
| 5 | reason; amounts beside places | section 6, LF-3 (i) and To E-4 (i): U is not kept out of the factor by having no argument of place; w⁺/w⁻ = (g − e)/(g + e); the transitive step from two options to every finite set written out |
| 6 | NARROWED | section 16: the stop's statement, its lead, route (a)'s bullet, the new bullet on candidates adding, the note, CANDIDATE LF-C1; pointer at LF-6's To E-4 (section 9) |
| 7 | NARROWED | section 15, under MEASURE-KEPT (at the moment of a collapse; the premises named) and under P-WAVE-KEPT (routes (a), (c), (d), (e) open); objection 9 |
| 8 | WIDENED | section 1 (LF-4 row), section 7 (two places), section 23; carried to section 1 (LF-5 row), sections 2 and 3 (REFL rows), sections 8, 9, 22, 25 and the LF-4 card |
| 9 | NARROWED | section 23 (the alarm: two bullets, the verdict, the sentence on msg_114's mechanism); section 0 (msg_115 added); section 7 (the general form of the complete like cancellation) |
| 10 | NARROWED | section 27, objection 3 |
| 11 | context | section 0, msg_113 with its last paragraph |
| 12 | decider | section 19, E1 |
| 13 | decider | section 19, E2 (Theorem B, `delayed_law_breaks_energy`) |
| 14 | decider | section 19, E3; for the controller, the SPEC's E1 too (section 25 (8)) |
| 15 | decider | section 19, E4 (DO-11 performable) |
| 16 | conditions | section 9, LF-6 items 2 and 4 |
| 17 | WIDENED | section 9, LF-6 item 5 (every finite set of wholes); section 18; carried to section 1 (LF-6 row), section 22, objection 11 |
| 18 | NARROWED | section 24, R2 and R4 |
| 19 | premise row | section 2, d1's row (its note below the table, so the row stands verbatim) |
| 20 | NARROWED | section 10, LF-7 item 2 |
| 21 | freeze | section 18's table and section 21 (LF-4 named by its seven declarations; the `Kc` docstring corrected in the scratch); section 25 (7) for the controller |
| 22 | label | section 2, ONE-RATE's row: UNTRACED; carried to section 1 (LF-3 row) and section 3 |

## 2. The instruction 9 list (no watering down, said in so many words)

**Narrowed** (each was wider than its carrier; the mathematics of every result stands; nothing proved is removed):
1. **LF-1** (correction 1). Claimed: every route. Stands: LF-1 on every route that leaves the receiver's filtered share the same for both signs (routes (a), (c), (d), (e)); for route (b) and the filter, E-4 (i) is a statement on the total shift from the receiver's own unfiltered centre. Why: Granularity's filter changes the receiver's share with its sign (LF-6).
2. **LF-2's reading** (correction 2). Claimed: on route (a) the shell null is exactly the f · dr null, the receiver's own entries included. Stands: LF-2 itself (GENERAL, compiled) and its exact f · dr reading for a factor that depends on place alone. Why: the Lean's w : E → ℝ does not depend on the share; check S2 gives share-dependent factors with no offset that are not one value.
3. **The stop** (correction 6). Claimed: each candidate on file fails one of the two conditions. Stands: each candidate, taken alone, fails one on its premises or stops before it can be put to them. **Route (a) is NOT shown to fail:** the receiver's reversal changes 1/f across its options by (g − e)/(g + e) (checks A4, A5; `reversal_ratio_common_iff`). Route (a) is open, not closed; it stops at d1.
4. **Section 15** (correction 7). Claimed: under MEASURE-KEPT, with REFL and CIRC, no candidate on file gives the observed attraction. Stands: that, only at the moment of a collapse, for each candidate by itself, on CIRC, PAIR-ACTION, ONE-MODE, PHASE-UNIFORM and M-1's reading of OPT-JOINT. Between collapses the shares' motion is not on file. Under P-WAVE-KEPT, routes (a), (c), (d) and (e) stay open, each at its named input.
5. **The alarm** (correction 9). Claimed: the result reads against msg_114 and msg_113. Stands: against one reading of msg_114 only (the pair combined taken as opposite charges; msg_114 names no sign), with msg_115 beside it, "wait, it might be the reverse."; not against msg_113, whose last paragraph asks about colour; in agreement with msg_925 and msg_926.
6. **Objection 3** (correction 10). Claimed: the objection is msg_114's. Stands: the objection and its answer; msg_114 does not speak of attraction.
7. **R4** (correction 18). As section 15: at the moment of a collapse, on the premises now named; the attraction is observed and what gives it is not yet understood.
8. **LF-7 item 2** (correction 20). Claimed: route (a) under ONE-RATE does not have the parity LF-1 asks for. Stands: route (d) does not; route (a) has it through the entries odd in the receiver's charge, where they sit (d1).

**Widened** (each on the checker's computation):
- **REFL is not needed** for the circular cancellation (correction 8): check K9, any two circular states of opposite sense, independent amplitudes and phases, add with no cross term in J or E, with no mirror (the deriver's own K5 agrees).
- **LF-6 holds for N wholes** (correction 17): check K10, J and E are quadratic forms, so every finite set of wholes is fixed by its pairs; the joint charge is s(|Σ_{one sense} √n_k e^{iφ_k}|² − |Σ_{the other} √n_k e^{iφ_k}|²).

**Weakened by me:** nothing beyond the check's narrowings. One word added beside correction 6's pointer: LF-6's To E-4 now says the attraction "is not given by this route alone" (it was "by this route"), as the candidates add.

## 3. The cards

- **LF-2 · `offset_zero_on_region_iff_factor_const`** (GENERAL; restated): unchanged statement; its reading is a factor that is a function of place alone (correction 2); its tests now meet both sides (the check's members, carried into the scratch as `example`s); instances: `two_point_offset`, the check's `lf2_left_fails_nonconst`. Freeze: now.
- **LF-4 · `like_pair`, `mirror_pair`, `circular_iff_no_mirror_cross`, `circular_mirror_no_interference`, with `phase_keeps`, `mirror_reverses`, `circular_floor`** (GENERAL; restated): no declaration is named `charge_pair_cross_terms` (correction 21); the freeze names these seven or the Lean writer adds one conjunction under that name. Premises of its reading widened: CIRC for the circular clauses, REFL only for (ii) read as charges (correction 8). The `Kc` docstring now reads ω·K(m). Added as an instance: the complete like cancellation exactly when a + b e^{iφ} = 0 (section 7), by substitution into `like_pair`, with the check's `like_full_cancel` as its member. Freeze: now.
- **New cards: none.** LF-6 item 5 is mathematics inside LF-4 (iv) and M-1 (its measure-zero step for a difference of two sums is not in this scratch; M-1's cores are stated for one sum). **CANDIDATE LF-C1** (section 16) carries its exact condition (E-4 (i)'s signs exactly when 0 < A < R; E-4 (ii)'s equal sizes exactly when A = R/2; the parts add by an identity, the filter's part plus the factor's part on the filtered share) and gets no card: it is not a result until A and R are derived.
- **G8:** N = 2, S = 0, W = 0, T = 0, unchanged.

## 4. The Lean

- The fixed scratch `LEAN\patterns_codex2\derive_local_factor\DeriveLocalFactor.lean` (304 lines, SHA-256 `bc5c0444c290a70d6bfc4025fda372c341116ce7027cec0ba7b7f28ec778c35b`; the same in `scripts_lf\` and in `fix_local_factor\`): two docstrings corrected (correction 21); carried from the check, `reversal_ratio_common_iff` and `mixed_part_sign` (from `CheckLocalFactor.lean`) and LF-2's two members (from `DeriveLocalFactor_members.lean`, as `example`s); no statement of the first version changed.
- Compiled as a copy in `LEAN\patterns_codex2\fix_local_factor\` with `lake -d LEAN\patterns env lean DeriveLocalFactor.lean`: **exit 0**, no error, no warning, no `sorry`; `#print axioms` for all **11** statements: `propext`, `Classical.choice`, `Quot.sound` only (`compile_fix.log`, SHA-256 `8365dc9d72b4b6e923552e04c26d5d73504e3ed42ccb030750550a8c637fefed`). The check's own file, copied there unchanged as `CheckLocalFactor_copy.lean`: exit 0, its 4 statements on the same three axioms (`compile_check_copy.log`).
- **Specific, for the author (the gate):** the check's `like_full_cancel` (a = b = 1, φ = π) is a specific case by the number test. It is cited only as a substitution into `like_pair` and not carried into the scratch. The same holds for `lf2_left_fails_nonconst` (two places on ℝ, an instance of LF-2's (⇒) step). The members (the factors 1 and 1 + y², and `mixed_part_sign` at 3, 1, 1) are non-emptiness tests, as the derivation's own `example` is, and carry no result.

## 5. Text checks

`reviews\FIX-DERIVE-LOCAL-FACTOR_work\verify_fix.py` (run as `python -I -B -X utf8 verify_fix.py`; output `verify_fix_output.txt`): **143 checks, ALL CHECKS PASS.** Every new text of `corrections.json` appears once (32 texts; correction 21 has none). No replaced text remains, an old text standing only inside a new text that contains it. The old words of the carried edits are gone, and the remaining "REFL and CIRC" stand only in two notes' "Claimed:". Each of the fix's own 24 key texts appears once, and every correction 1 to 22 has a note. There is no listed word in our own sentences on the 109 added or changed lines. The nine quotations of msg_113, msg_114, msg_115, msg_925 and msg_926 are exact against their archive files, and msg_115 is quoted whole. The Lean is consistent across its three copies.

Read by hand:
- On the added or changed lines, two quoted stretches are not in an archive. Neither is the author's: SEQ_AUDIT's W-F line, and a catalog search string in section 18's table.
- One line has an odd number of quotation marks: msg_962's own text, unchanged.
- The project's tools give these results. `check_words.py`: 0 hits in our own sentences. `check_quotations.py`: 36 stretches not found against 31 before the fix; each of the 5 new ones is text between two quotations on an added line, not a quotation. `check_L.py`: every mention beside the no-difference sentence. `check_numbers.py`: APPROX 0; the new CHOICE hits are read one by one (quantifiers such as "every two places", "one value" for constancy, the class "one mode at one place", the check's own words, and `like_full_cancel` flagged above).

**Found and left unchanged (outside the 22 corrections):** section 19 E6, a line of the first version, states Einstein–Maxwell's premise in that theory's own words, and the check passed it (no straw figure). It holds one of the listed words twice (the one for a thing that holds energy between charges), so it is listed here for the controller to decide; it is the comparison side, never a premise of this derivation.

## 6. For the author

- Shown: two opposite charges whose waves on the electric space are circular cancel in charge and keep all their energy at every phase, whatever operation makes a charge's reverse, and Granularity's test on that space pushes like charges apart and leaves opposite charges alone, which is the observed sign of the difference.
- Not yet understood: what makes opposite charges attract, which is observed; that the derivation does not yet reach it is a gap in what is derived, never a conflict with the observation.
- Open: route (a) through M3,1's curvature (open, not closed, stopping where you set aside where a potential energy's rest-energy equivalent sits), routes (c), (d) and (e) under P-WAVE-KEPT, and the candidate in which the filter's push, with a common part that draws charges together and is smaller than the push, gives the observed signs.
