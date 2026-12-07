# FIX-DERIVE-JOIN · hand-back: the check's 19 corrections applied to DERIVE-JOIN

**State: DONE.** Sunday 6 December 2026, started 04:41 PST; the fixed Lean compiled at about 04:47 PST; the derivation fixed by about 05:00 PST; the checks run from 05:00 PST (all by `date`; the finishing time is at the end). PHYSICS_RULES items 7 to 14 and `PROOF_GATE.md` read; the derivation, its Lean and scripts; the check whole, with its scripts, logs and witnesses. No sub-agent. Not opened: the first paper, any Downloads folder.

GR = `GR\`; TR = `GR\theory_repo\`; DER = `TR\docs\gr-doc10-causal-boundary\derive\`; CHK = `TR\docs\gr-doc10-causal-boundary\reviews\`; WORK = `TR\reviews\FIX-DERIVE-JOIN_work\`.

**The one thing for the author:** S1, the question in section 7 below (his yes or no, by name).

---

## 1. Files

- `DER\DERIVE-JOIN.md`: fixed (319 lines before, 382 after; sha256 `8334ec64247c6458bea9dc0b3fbea9b802b240a737e1576636c579be3b5b8745`). Backup: `DER\DERIVE-JOIN.md.before_fix` (sha256 `aa7e1acbe6f72c750772a8ffe074dd0a72249e5bd411f650f7b8c79aaafe3962`, the deriver's file).
- `DER\scripts_join\Join.lean`: the fixed Lean, a copy of `LEAN\patterns_codex2\fix_join\Join.lean` (sha256 `d6487fdc914560ad458e9c9cea19bf1387dee6137e34c569f9eff34a3380d435`); log `DER\scripts_join\Join_output.txt`. Backups: `Join.lean.before_fix` (sha256 `bed20c05f7aa4022ef0bbf1ce4947e87fe69e21aee1bd687cf5b1b366546653f`, the deriver's), `Join_output.txt.before_fix`.
- `WORK\verify_fix.py` and `verify_fix_output.txt` (the confirming script, section 8); `WORK\numbers_without_toy_switch.py` and `check_numbers_no_toy_switch.txt`; `check_words_output.txt`, `check_L_output.md`, `check_L_stdout.txt`, `check_numbers_output.txt`, `check_numbers_before_fix.txt`.
- Markdown written with the file-writing tools only. No other file changed. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.

---

## 2. Each correction and its place (DERIVE-JOIN.md as fixed)

Every correction is applied in the checker's words, with a note at its place that begins "FIX-DERIVE-JOIN, correction".

| # | Correction (CHECK-DERIVE-JOIN section 9) | Place | Kind |
|---|---|---|---|
| 1 | 0.1's thresholds for observers on platforms; an observer in motion has ψ_P (5.5) | 0.1, item 1; note there and at 5.1 | narrowed |
| 2 | JOIN-0 a step, not a card; JOIN-I2 a conjunct of JOIN-I; N = 2, S = 1 | 9 (c4.1, freeze), 12 G8; carried to 5.1, 6.1, 9 (opening, c4.5), 12 G1, G3, G7, 14 (controller); the Lean | the gate |
| 3 | JOIN-1 (iv): OE-4 (i) at every place, and OE-4 (ii) with its converse added | 5.2 (iv); carried to 0.2 (b), 9 (opening), 12 G6 | sharpened |
| 4 | Strict bounds: 1 − t\* = t_J² < (ε/E_cap)², t_J < ε/E_cap | 0.3; 6.1 (a); 6.2; the Lean (a) (4 (e)); carried to 10, shown 2 | sharpened |
| 5 | JOIN-I (b) to (e) for observers on platforms | 0.3; 6.1 (opening, (b)); carried to 10, shown 2; 11.1; 14 (reported) | narrowed |
| 6 | The observer at infinite distance: never one set for E_cap > ε; vacuously at E_cap = ε (W5) | 6.3 | corrected |
| 7 | A round arrangement with its amount inside a sphere: t\*'s join only if its own surface holds no place off Σ (W3); JOIN-I's inequalities in the whole round class (W2) | 6.3 | narrowed; the toy listed |
| 8 | 5.4's third counterexample replaced by W3's general class | 5.4 | replaced (DOES NOT AGREE) |
| 9 | 5.3: the check line cited did not test P10; the computation given | 5.3 | corrected |
| 10 | 5.4's first counterexample: members on file round; W4 without P10 | 5.4 | completed |
| 11 | Physics item 8: general relativity's premise in its own terms; JOIN-I (e)'s uses name their class; labels travel with "E_cap/ε finite"; the decider | 0.5 (a), (b); 8.1 (c); 8.3 (d), (e); 8.4 (f); carried to 6.1 (e) | written in its own terms; narrowed; completed |
| 12 | msg_43: a meeting is not a join; the observer his preceding sentence names; both readings | 11.1 | corrected |
| 13 | The centre: the class statement in place of general relativity's premise | 11.2; 14 (reported) | narrowed; premise taken out |
| 14 | msg_179 at t\*: only at places strictly inside its own surface | 11.3, with msg_179's first point quoted exactly | narrowed |
| 15 | c4.4's pseudo code: (c), (d) through c4.2 (v); (f) calls c4.3 | 9 (c4.4); 6.1 (d); the Lean | the instance requirement |
| 16 | Premise numbering: P11 (the page's P12) | 5.5; law list; carried to 10, not yet shown 3 | corrected |
| 17 | Premise row P17: the class f > 0; general relativity's premise where F < 0 named, never used | section 4, the table | added |
| 18 | S1: observers on platforms; "a specific proof ... flagged as SPECIFIC", with yes and with no | 14, S1 | narrowed; the allowed form |
| 19 | J13 to J17 | 13 | added |

**Added at the brief's request.** Section 6.4, the checker's witnesses W1 to W6, each by theorem name (`CheckJoin.W1_nonempty_and_strict` to `CheckJoin.W6_threshold_observer`) and file (`LEAN\patterns_codex2\check_join\JoinCheck.lean`, sha256 `759576a55d76fa1bb4f677ba8e536c10b7d72b72e86f8c558e58d15b510c3af6`, and its copy `CHK\CHECK-DERIVE-JOIN_work\JoinCheck.lean`), with W3's class written out; section 13, the check's objections X1 to X17; section 10, the check's five items of what is not yet understood; section 14, S1 in the form of FOR_CHRIS 9.2 item 1, and the toy calculation listed; the up-set note at 0.2 (c) and in section 10 (only U is an up-set; the join is an interval; no sentence of the file said the join is an up-set, and section 10's ambiguous wording is now exact).

---

## 3. Physics item 9: told in so many words

- **Weakened: nothing.** No result of the derivation is taken back.
- **Narrowed, each a sentence wider than its carrier** (what was claimed, what stands, why; written at each place):
  1. 0.1 and JOIN-0's edge: claimed for every observer, observers in motion included; stands for observers on platforms; an observer in motion has ψ_P of 5.5, since CB-L3 (M) carries a direction factor.
  2. JOIN-I (b) to (e), 0.3, 11.1, 14 and S1: claimed among all observers; stands among observers on platforms; the Lean's ψ = ρ·s is CB-L3 (R)'s edge.
  3. JOIN-I (e)'s uses in 0.5 and 8.3 (c): claimed with no class; stands in the one-point case, and in T1.4's whole round class for every observer whose registration edge holds a place (W2 (d)); for an arbitrary distribution it rests on T1.4's general statement, not yet understood.
  4. msg_179 at t\*: claimed at or above the threshold; stands above t\* at every place on or inside the own surface, and at t\* only at places strictly inside it, since quanta of energy E_cap from t\*'s own surface arrive with exactly ε and register (D9; W6).
  5. 6.3's round arrangement: claimed that JOIN-I carries over whole; stands for JOIN-I's φ and ψ, for t\*'s join only when its own surface holds no place off Σ (W3), and for JOIN-I's inequalities in the whole round class (W2). A shell can break t\*'s join: one toy calculation, SPECIFIC, listed for the author.
  6. The centre (11.2, 14): claimed "no observer on a platform where f ≤ 0"; stands as the class statement (places with f > 0; law (T) where f = 0 with an amount inside; nothing stated where F < 0). Where F < 0 the sentence rested on general relativity's premise, FREEZE-GEO-DEFS section 7, item 4 (one clock rate per event; f is complex where F < 0), taken in silently; it is taken out.
- **Strengthened:** the bounds are strict, 1 − t\* = t_J² < (ε/E_cap)² and t_J < ε/E_cap (W1, and the fixed Lean); JOIN-1 (iv) carries the converse of OE-4 (ii); JOIN-I's inequalities hold in T1.4's whole round class (W2).
- **Replaced:** 5.4's third counterexample (DOES NOT AGREE as carried: the one-point case has no observer whose surfaces meet without being one set) by W3's general class, on which the conclusion holds.
- **Unreviewed laws and imports the results rest on:** L1 (H-P, through law (T)), L3 (D8), L6 (premise 4) for JOIN-I and W2; L2, L5 for 5.5; none for JOIN-1, JOIN-2, W3, W4.

## 4. Physics item 8, as corrected

- General relativity's single surface rests on the merge (α_i = β_i, A's number laid over every place) and on the zero kind; each stops holding by the mathematics: the first wherever a net force is needed between an observer and A, the second wherever E_cap/ε is finite (given D8, HINT; ε anchored by Planck's constant; 𝓜_max a defined symbol, msg_1247, HINT; STOP 2 not on file).
- General relativity states neither ε nor E_cap. Its premise is "no smallest registered energy"; "E_cap/ε without bound" is its image here. Written that way at 0.5 and 8.1.
- The decider (the largest redshift factor at which any quantum from a place is registered) can be performed in principle, but decides one way only (every registered factor z gives E_cap/ε ≥ z; the zero kind is only ever bounded below), and none is on file. Written so at 8.4 (a) and in 0.5's note. The burden stays on general relativity's premise.

---

## 5. The cards, as corrected (card c4)

- **c4.0** OE-4 `own_length_and_registration`: placed, no new proof (holder `unify-gravity` UG-1).
- **c4.1** `own_and_edge_as_thresholds` (JOIN-0): a step in c4.2's file, GENERAL; not a card of the minimum set (its conjuncts are rearrangements of `own_length_surface_of_every_observer`, F10.3 `own_surface_at_own_place` and the definition `onOrBeyond`; PROOF_GATE point 7, G2); not frozen as a statement of its own.
- **c4.2** `join_of_own_surface_and_registration_edge` (JOIN-1): GENERAL; new.
- **c4.3** `join_on_a_stretch` (JOIN-2): GENERAL with P10 named; new.
- **c4.4** `join_one_point_amount` (JOIN-I): INSTANCE of c4.2 (ii), (v) and c4.3; SPECIFIC (round class, one point amount, observers on platforms); conjuncts (a) to (f), (f) the former c4.5; waits on S1.
- **c4.5** `join_on_a_stretch_one_point` (JOIN-I2): folded into c4.4 as its conjunct (f), calling c4.3; no longer a theorem of its own.
- **The gate's numbers:** N = 2 (c4.2, c4.3); S = 1 (c4.4); W = 0; T = 0 written in the derivation, one cited from the check (`CHK\CHECK-DERIVE-JOIN_work\toy_shell.py`, illustrating W3, SPECIFIC, listed for the author). W1 to W6 are the check's proofs, cited; where W2 and W3 go at the freeze is for T3.
- **Freeze:** c4.2 and c4.3 after this fix (T3); c4.4 only with the author's yes to S1.

## 6. The Lean

- `LEAN\patterns_codex2\fix_join\Join.lean`, compiled with `lake env lean fix_join/Join.lean` from `LEAN\patterns_codex2\` (about 04:47 PST, 27 seconds): exit 0, no error, no warning, no `sorry`, first try. `#print axioms` for each of the four theorems (`own_and_edge_as_thresholds`, `join_of_own_surface_and_registration_edge`, `join_on_a_stretch`, `join_one_point_amount`): `[propext, Classical.choice, Quot.sound]`, the standard axioms only. Copied, with its log, into `DER\scripts_join\`.
- Changes: (a) carries `1 - tStar ρ = tJ ρ ^ 2`, `0 < 1 - tStar ρ`, `1 - tStar ρ < 1 / ρ ^ 2`, `tJ ρ < 1 / ρ` (correction 4 (e)); (c) and (d) go through the exact failures of U and D in `join_of_own_surface_and_registration_edge` (v), so the instance computes only the root (correction 15); (f) is the former `join_on_a_stretch_one_point`, calling `join_on_a_stretch` (correction 2); docstrings name observers on platforms, JOIN-0 as a step, and that only U is an up-set. (e) stays direct algebra on the merged surface; its general form is W2 (d). The choice between one point amount and the round class (correction 15) waits on S1: the statement is for one point amount.

---

## 7. The author's item

In the form of FOR_CHRIS 9.2 item 1 (worked examples and specific proofs awaiting his yes by name), as section 14 of the derivation now carries it:

- **S1.** A specific proof went in on your msg_43; the proof gate's point 5 asks your yes by name for it: c4.4 `join_one_point_amount` (JOIN-I, with JOIN-I2 as its conjunct (f)). Your words, exactly as the derivation found them: The author (msg_43, 13 November 2026; `ARC\msg_43_2026-11-13_yes_yes_and_the_sections_to_add.txt`, line 10): "I'm also interested in including the fact that the frame of reference of a photon leaving the black hole keeps changing. So it looks like it would actually escape, but this escape could not be witnessed by an observer on the surface of the black hole (because it couldn't observe it passing thru the edge of it's observable universe). On the special case of a point mass black hole, the observable universe and event horizone of the black hole share the same boundary, but this is the only case."
- **The question, in full:** In your msg_43 case, exactly one clock rate of observer on a platform, t\* = ρ(√(ρ²+4) − ρ)/2 with ρ = E_cap/ε, has its own surface equal to the edge of what it registers; may this result, or its round-class form, stay as a flagged specific proof? (Yes: c4.4 is frozen as an instance of c4.2 and c4.3, for one point amount or for T1.4's whole round class with one point amount as its case of equality, W2. No: c4.2 and c4.3 stand alone, and one point amount becomes one line of the common specific cases, with no Lean of its own.)
- Listed with it, no question: one toy calculation (`CHK\CHECK-DERIVE-JOIN_work\toy_shell.py`, SPECIFIC, not load bearing), a still point amount with a round shell around it, where t\*'s own surface is two spheres and the join is lost (illustrating W3).

## 8. The checks (section 7 of the brief)

`WORK\verify_fix.py`, run with `python -I -B -X utf8` (05:00 PST and again after this file was written; output `WORK\verify_fix_output.txt`): **all OK.** It confirms: the check gives 19 corrections, 36 old texts and 40 new texts (read from the check itself); every new text appears exactly once; no replaced text remains (in corrections 10, 11 (f), 17 and 19 the old text stays once, inside its own new text, as the check's "New" keeps it); each of the fix's own consistency edits appears once and its replaced text is gone; the brief's question, section 6.4, W3's class, the check's objections and its list appear once, and W1 to W6 are cited by name and file; no listed word appears in our own sentences of the derivation or of this hand-back (code spans, Lean names and the author's exact words left out); every quotation is exact (the deriver's 35, rerun; msg_179's first point as line 5 and msg_43's words as line 10 of their archive files; the documents quoted: Document 6's "on the edge itself", FREEZE-GEO-DEFS item 4's sentence, PROOF_GATE point 7's sentence); a scan of every stretch between quotation marks near a marker against both archives finds none new with the fix that is not the author's exact words; and the Lean (copy equal, exit 0, no error, no warning, no `sorry`, four theorems with the standard axioms, backups equal to the deriver's files).

The project's tools on the fixed derivation: `check_words.py` 0 in our own sentences (21 in the author's quoted words); `check_L.py` every mention of L as a place near the sentence that there is no difference between inside and outside L (0 not near); `check_numbers.py` APPROX 0. **A finding about the tool:** in Markdown, `check_numbers.py` treats every line after one holding the capitalized words that name a toy calculation as inside a toy box; correction 8's words (the checker's) put them in 5.4, so the tool set aside every later line. `WORK\numbers_without_toy_switch.py` runs the same tool with that switch off, in memory: the CHOICE and VALUE hits the fix adds are quantifiers and conclusions ("exactly one clock rate", "at most one surface", "the one clock rate t/ρ"), the allowed one point amount, W3's class ("places of two different clock rates", a condition on every arrangement), general relativity's premise named ("one clock rate per event", "single surface"), section labels (0.1, 0.3, 0.5) and t = 1, A's units; none is a chosen case that carries a result.

## 9. Not done, and why

- The choice of form for c4.4 (one point amount or the round class) is the author's (S1).
- `join_checks.py` (the deriver's sympy checks) is unchanged: its line I_one_minus_tStar tests the identity ρ²(1 − t\*) = t\*², from which the strict bound follows with t\* < 1; only its comment writes the non-strict form. The strict bounds are the check's C3 to C7 and W1, and are in the fixed Lean.
- The deriver's attribution of the msg_04 prompts to the first paper's document stands at 1 and 11.2 with the check's remark at 11.2 (the message itself does not say so); at 14 it is replaced (correction 13 (b)).

---

## 10. For the author

1. In your point-amount case, among the observers on platforms exactly one clock rate, t\* = ρ(√(ρ²+4) − ρ)/2 with ρ = E_cap/ε, has its own surface equal to the edge of what it registers, and it sits strictly below A's clock rate, 1 − t\* = t_J² < (ε/E_cap)², at every finite E_cap/ε.
2. An observer's own surface and the edge of what it registers are one surface exactly when the whole own surface lies on the one surface of equal clock rate t/ρ on which Λ/R = E_cap/ε, so two surfaces that meet are not yet one, and any amount of energy placed so that part of that observer's own surface lies at another clock rate breaks the join.
3. General relativity's single surface, both every observer's causal boundary and every observer's edge of observation, rests on two premises at once, the merge of every observer's value into A's and no smallest registered energy, and the mathematics shows each stops holding: the first wherever a net force is needed to reach A, the second wherever E_cap/ε is finite.

**Finished** 05:02 PST, Sunday 6 December 2026 (by `date`; the last run of `verify_fix.py`, 05:01 PST: 146 of 146 OK).
