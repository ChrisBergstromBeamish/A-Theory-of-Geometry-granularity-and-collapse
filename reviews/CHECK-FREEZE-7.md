# CHECK-FREEZE-7: the independent check of the proposed round-7 freeze (60 rows of plan\FROZEN_PROPOSED_ROUND7.json)

**State:** DONE, Monday 7 December 2026, 03:38 PST (by `date`; begun Sunday 6 December 23:17 PST, stopped at a usage limit, resumed 03:20), the 2026 Laptop. Model opus. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template); GR_PROMPT.md read (R585 uses A3.2's conversion through the comparison premise; R266 and R281 touch the clock rate and the at-once circumstance); PHYSICS_RULES.md (rules 7 to 14, handed at the start); PROOF_GATE.md and `specs\PRE_PROOF_GATE.md` whole. Model: CHECK-FREEZE-6 (its form, its scripts). I did not write the proposal. Read: the proposal and its `_how_to_read`; FREEZE-PREP-7.md and its work folder (step1_assemble.py, the `src` files); every FP7 scratch file whole; the cards R488, R524, R526, R723, R554, R581, R585 (both), R592, R266, R281, R282, R286, R545 at their Inputs, Output, pseudo code and gate lines; CHECK-HOLD-P sections 0 to 4 and 8; DERIVE-REST-AXES (premise table, law list, sections 2, 4 TA-5, 7, state lines) as it stood at 23:27 and 03:21 PST (unchanged since 23:24:47); DERIVE-FORM-KEPT sections 0 and 6 (state: CHECKED AND FIXED, 23:26); CHECK-FORM-KEPT sections 0, 8, 8a, 9; DERIVE-APART 3.3; the pages and SPECs searched for (c) and for R723's set sentence; SPEC `space-charge-coupling` e2 and 3.6, `quark-down` c2, `space-charge` c5, `granularity-the-grain` 2.2 and 3.6; the placed modules at the lines used. About 550 kB, large files by headings and the lines used. **Nothing edited** outside my two folders: FROZEN.json, the proposal, every card, every derivation and every root file unchanged. No `lake build`; no sub-agents; no Codex; no Downloads folder; no recursive search from the home folder or a drive root; Python as `python -I -B -X utf8`. The project manager's note on (f) (COMPAT-P after CFK-9) is answered in 3 (f) and 4.1.

## 0. In brief

- **Verdicts on the 60 rows:** FREEZE AS PROPOSED 50, FREEZE AFTER CORRECTION 3, DO NOT FREEZE 7.
- **FREEZE AFTER CORRECTION (3), labels only; no statement text and no hash changes:**
  1. **R585 `turn_law` (row 46):** the statement is right, general and at TA-5's full strength (checked by hand, section 3 (f)); its docstring, `premises` and `compat_p` fields call COMPAT-P "UNTRACED (not derived on file …)". Since FIX-FORM-KEPT (23:24 to 23:26 PST, after FREEZE-PREP-7 ended at 23:16) DERIVE-REST-AXES labels COMPAT-P DERIVED on FORM's premises, for comparisons through own units (premise table row COMPAT-P after P-1; law list after CFK-9). The old label is weaker than the files (rule 9). Corrected docstring: section 4.1 and `CHECK-FREEZE-7_work\turn_law_docstring_corrected.txt`.
  2. **R585 `rest_axes_transport` (row 44) and `spin_transport_kept` (row 45):** the same stale label in their rows' `premises` and `gate` fields (their docstrings do not carry it). Corrected field text: section 4.2.
- **DO NOT FREEZE (7):** R723's four measured-input instances (decision (b); its reason is right for two of them and not for the two set statements: section 3 (b)); R266 (a) `clock_rate_exists` (held, as proposed: Mathlib gap L); `time_part_bound` and W2's general form `definitions_alone_do_not_exclude_general` (decision (c): no page or SPEC line states either; the page's "and not otherwise" is carried by the iff, section 3 (c)).
- **Hashes:** all 59 statements recompute (`sha256_full` and v1) by `tools\freeze_hash.py`'s own functions, and again by the tool run as a program (`--json`, `--json --v1`) on my scratch files: 59 of 59. Every definition block's own hash recomputes and stands in its file.
- **Texts in files:** all 59 found by name in their `file_frozen`, one declaration each, character for character, and in the checker's or fixer's source the preparer copied (the expected differences only: R545 without (iii); R900 against the draft's finite form; the new texts `registered_sector`, `forward_inverse`, `turn_law` against the preparer's `src` files, EXACT).
- **The six unchecked PLACE proofs (decision (a)):** read whole and recomputed by hand: AGREE, all six (section 3 (a)).
- **Not empty:** a member meeting every hypothesis compiled for every row that has hypotheses (section 5).
- **Points (a) to (h):** section 3. Where a decision is wrong or needs more: (b)'s reason for `delta_class_qd_set` and `delta_class_qd_set_hadd`; (c) for W2 (the page keeps "and not otherwise", but the iff carries it); (f) the label; (h) the line number (`bloch` is at AttrHandedness.lean:96, not 77).

## 1. How the check was made

- `check_rows.py`: hashes, texts in `file_frozen` and in the sources, definition blocks (section 2). `hashes.py`: the tool run as a program. `assemble.py`: my scratch files from byte copies of the preparer's (themselves checked against the checkers' and fixers' files), only the namespace renamed, my section added (members, instance calls, the general R723 form); R581's eight statements WITH their proofs in the placed module's namespace; R286's two statements WITH their proofs on the placed definitions (`CF7_WWW_ctx.lean`, written by hand from the checker's text). `compose_json.py`: the JSON. Fragments: `frag\`. All in `reviews\CHECK-FREEZE-7_work\`.
- Every statement read against its card, its derivation and its check, as mathematics (sections 3, 5); the six proofs with no check read whole.
- Lean: `LEAN\patterns_codex2\check_freeze_7\` (patterns root) and `LEAN\gemini_scratch\check_freeze_7\` (gemini root), each file by `run_one.sh` (`lake -d <root> env lean <file>`, run from the patterns_codex2 scratch folder, log by absolute path beside the file). My runs were one at a time. Another agent's `leanchecker` replays ran in the patterns root without a gap from 03:20; my first launch waited for a gap that did not come, so from 03:28 my runs went beside those replays (they only read built files; no run of mine failed on a root module). No file was written in either root (checked). Never `lake build`.

| Run (scratch) | Root | What | PST | Exit | Errors | `sorry` | Axioms |
|---|---|---|---|---|---|---|---|
| CF7_R488 | patterns | R488's six with proofs; `unit_rest_admits_one_by_call`; members | 03:36:55 | 0 | 0 | 0 | standard |
| CF7_R524 | patterns | R524's eight with proofs, `registered_sector` (statement); `eqp4_efforts_balance_by_call`; `colour_J_power`'s call; members (the zero `Field`) | 03:30:03 | 0 | 0 | 1 (`registered_sector`) | standard, `sorryAx` for `registered_sector` only |
| CF7_R526 | patterns | R526's twelve with proofs; `forward_inverse_three`; members | 03:28:57 | 0 | 0 | 0 | standard |
| CF7_R723 | patterns | R723's eight with proofs; `hadd_run_qd_set_general` (statement) and its instance; members | 03:29:10 | 0 | 0 | 1 (the general form) | standard |
| CF7_R554 | patterns | R554 with proof; member | 03:29:19 | 0 | 0 | 0 | standard |
| CF7_R592 | patterns | R592 with proof; member | 03:29:28 | 0 | 0 | 0 | standard |
| CF7_R545 | patterns | R545 (i), (ii) with proof | 03:29:37 | 0 | 0 | 0 | standard |
| CF7_R581 | patterns | R581's eight with proofs (standalone) | 03:29:45 | 0 | 0 | 0 | standard; `mirror_lift_group` propext; `winding_kept` none |
| CF7_R581_ctx | patterns | the same eight WITH proofs inside `Stage1.AttrHandedness` on the placed `bloch`; members | 03:29:54 | 0 | 0 | 0 | the same |
| CF7_R585 | patterns | R585's two with proofs, `turn_law` (statement); members of all three | 03:30:13 | 0 | 0 | 1 (`turn_law`) | standard, `sorryAx` for `turn_law` only |
| CF7_StepTime | patterns | R282's three with proofs; members | 03:30:24 | 0 | 0 | 0 | standard |
| CF7_WWW | patterns | R286's two with proofs (byte-copied definitions); members | 03:30:30 | 0 | 0 | 0 | standard |
| CF7_WWW_ctx | patterns | R286's two WITH proofs on the placed definitions | 03:30:39 | 0 | 0 | 0 | standard |
| CF7_R900 | patterns | R900 with proof; member; (vi) without `Summable` | 03:30:47 | 0 | 0 | 0 | standard |
| CF7_R266 | gemini | R266 (a), (b) (statements); member of (b) | 03:30:55 | 0 | 0 | 2 (the two statements) | – |
| CF7_R281 | gemini | R281 (a), (b) (statements); members of both | 03:37:25 | 0 | 0 | 2 (the two statements) | – |

Two first runs failed on my own member proofs, not on any row: CF7_R488 at 03:28:31 (a `simp` that did not close Fin 2's product; fixed), CF7_R281 at 03:36:33 and 03:37:05 (two Mathlib names absent in this version, `EuclideanSpace.norm_single`, `EuclideanSpace.single_apply`; the norm taken from `EuclideanSpace.orthonormal_single`). "Standard" = `propext`, `Classical.choice`, `Quot.sound`.

## 2. Hashes and texts

- `check_rows.py` (`check_rows_out.json`, `.txt`): for each of the 59 statements, the whole cut and the v1 cut by `freeze_hash.py`'s functions (imported by path, unchanged): the whole cut reproduces the statement; `sha256_full` and `sha256` recompute, 59 of 59. 58 rows have the two equal; `eqp4_efforts_balance` differs (depth-0 `let`s), both recompute. The statement is in `file_frozen` by name, once, character for character, at `file_line` (59 of 59), and in the source the preparer copied: FixR488 / CheckR488, FixR524 / CheckR524, RegisteredSector (the modal and EQP4 rows), FixR526 / CheckR526, FixR723 / CheckR723, FixR554 / CheckExcThirdCentre, FixR581 / CheckMirrorLift, FixR585 / CheckRestAxes, FixR592 / CheckOrbitalSlope, R266Card (fix and check copies), R281Card, StepTimeCheck, WWWCheck: EXACT; `registered_sector`, `forward_inverse`, `turn_law`, `uniform_turning_receiver_readings` EXACT against the preparer's `src` files. Every definition block (restReturn; regProfile, regProfileDeriv, profOverlap, kEnergyAt; ecExp, forward, coeff, displayRows; su2, rot; bil, app, etaForm, frameTurn, frameSetting; HasWeakGrad, InD12, WeakSol; eps, vel, shell; WithinOwnWhole; antisymmetricProjection) recomputes its own hash and stands in its file.
- `hashes.py` (`hashes_out.json`): `tools\freeze_hash.py` run as a program on my 16 scratch files, `--json` and `--json --v1`: every row's two hashes found under its name, 59 of 59.
- The holder row: FROZEN.json rows [1], [2], [3] recompute their `sha256_full`.
- `assemble.py`: my scratch files are byte copies of the FP7 files with only "FreezePrep7" renamed and my section added; 106 statement checks, every statement of each source unchanged in the copy.

## 3. The project manager's decisions

**(a) The six PLACE rows with no independent check: checked here, AGREE, all six.**
- `forward_inverse` (R526 (ii)): five `rfl` unfoldings of `forward`, then `field_simp`. By hand: 2πp₀/(2π) = p₀; p₀(np₁/p₀)/n = p₁; 2(p₂(np₁/p₀)²A²/2)/((np₁/p₀)²A²) = p₂; 2π/(2π/p₄) = p₄; Kp₃p₄/(Kp₄) = p₃. The card's g = −F_z(0)/(q q_s λ C η) is the fifth with K = −q q_s λ C. Told (rule 9): `hp` at entries 2 and 3 (κ_E, g) is not used; the text with p₀, p₁, p₄ ≠ 0 only is true (`forward_inverse_three`, compiled). The card's class is "every constant nonzero", so the proposed text is the card's; the stronger text is the project manager's choice.
- `uniform_turning_receiver_readings` (R900): (ii) the chain rule along (id, const) times J, and F_z = −J∂_zΩ by definition; (iv) at J = 0 U and F_z vanish and every setting map gives a constant; (v) the call of `receiver_centre_fixed_controls`; (vi) F_z linear in J, `tsum_neg` and `tsum_mul_right` (neither needs summability), `field_simp` at J_Q ≠ 0; (vi′) F_z(−J)(−ζ) = J∂_zΩ(−ζ) against −F_z(J)(ζ) = J∂_zΩ(ζ), so equal exactly when J = 0 or ∂_zΩ(−ζ) = ∂_zΩ(ζ); (vii) a rewrite. True; matches SPEC e1 (ii), (iv) to (vii) and CHECK-FREEZE-6 point 7's list.
- `forced_pair_turn_rate`: d/dt κn(xy′ − yx′) = κn(xÿ − yẍ); with κÿ = F sin na − κω²y and κẍ = F cos na − κω²x this is nF(x sin na − y cos na) = −F·n(−x sin na + y cos na); the proof's `linear_combination −(n x)·ey + (n y)·ex` checked term by term.
- `free_pair_turn_rate`: the call of `forced_pair_turn_rate` at F = 0, a = 0 (an instance by call).
- `eqp4_efforts_balance`: Uz·z_a − (Ua + Uz z_a) − Ub = −(Ua + Ub), and Ua + Ub = −Gn sin n(a − b)·S + Gn sin n(a − b)·S = 0. The proof on file is `ring`; proved here as the call of `efforts_balance_general` (N = M = 1) and that cancellation (`eqp4_efforts_balance_by_call`).
- `eqp4_tau_a_is_derivative`: the product rule on G cos n(a′ − b) · sin(η z(a′)), with (cos n(a′ − b))′ = −n sin n(a − b) and (sin η z)′ = η cos(ηz)·n(−x sin na + y cos na): the stated derivative.

**(b) Instance rows: right, with one reason to correct.**
- R488 `parity_excludes_constant` is proved by the call of `one_space_differs_excluded` (on file). `unit_rest_admits_one` is proved directly on file (`simp`); proved here as the call of `constant_admits_all_iff` (c = 1) and `joint_admits_iff` (M = {c}) (`unit_rest_admits_one_by_call`, the same statement): the writer places that proof. R524 `free_pair_turn_rate` by call (on file); `eqp4_efforts_balance` by call (here); `eqp4_tau_a_is_derivative` is an instance of Mathlib's chain rule, and its proof is those calls: its row's `instance_of` ("the efforts' definition at EQP4") names a definition, not a theorem, and should name the chain rule. R282 `nearest_common_frequency_no_time_part` is the call of `nearest_of_time_invariant_options` (on file; its steps `pairing_shift`, `pass_iff_time_zero` go with it).
- R723's four rows: DO NOT FREEZE, as decided. The reason "the general statement carries them" is right for `delta_nucleon_keeps_iff` (`nucleon_keeps_iff` at r = 2, P = 1, by substitution and a cast) and in effect for `kept_iff` (the `omega` arithmetic of the substituted equation 2N = 6 + 3k₀). **It is not right for `delta_class_qd_set` and `delta_class_qd_set_hadd`.** The general rows give, by substitution, each family's q_d = (2 + k₀ − N)/N and which NUCLEON-ADD keeps (SPEC `quark-down` c2's counterexample as it is worded); they do not give "the q_d allowed are exactly the rationals strictly between −1 and 0" (DERIVE-ROUTE-B-COUNTER §0 item 3 and Step 3), a statement about infinitely many rationals that no script can show (the scripts checked N ≤ 400). No page or SPEC line states it today (searched `quark-down` SPEC and parts: "rational", "between −1 and 0", "strictly between", "2N/3", "3 ∣ N": none), so leaving the two rows out loses no claim. If a page states it, its carrier is the general form, every integer reading r ≥ 1 and every run of m ≥ r + 2 readings: `(∃ N k₀ qu Q, H_ADD N qu x Q ∧ k₀ + (m − 1) ≤ N ∧ Q k₀ = r) ↔ ∃ y : ℚ, (y : ℝ) = x ∧ −1 < y ∧ y < 0` (true by hand: q_d = (r + k₀ − N)/N lies in [(r − N)/N, (r − m + 1)/N] ⊂ (−1, 0); and −p/q in lowest terms is reached at N = tq, k₀ = t(q − p) − r for t = max(r, m)). It elaborates (`hadd_run_qd_set_general`, `sorry`), and `delta_class_qd_set_hadd` is its instance at r = 2, m = 4 (compiled by `simpa`).

**(c) `time_part_bound` and W2's general form: neither is a row.**
- `time_part_bound` (|t| > (1 − η)Q/E − ‖x‖/c): searched `granularity-the-grain` SPEC and every part, `collapse-minimum-step` SPEC and parts, every docs `.md`, `.html`, `.json` and the specs and plan folders, for the name, "time part" with "bound", "1 − η" and `ms25_strict`. SPEC 2.2 states the pure-time floor (`pure_time`), 2.3 the length (1 − η)QC/E (`ms25_strict` through `distinguishable_placements`, frozen in round 6); page (iii) states that "a step with a displacement may have no time part" (rows 52, 53). No line states this bound: DO NOT FREEZE (G7; ONE-LINE from `ms25_strict`).
- W2's general form: the page keeps "and not otherwise" (`geometry-where-when-what` p06_s3.html line 58: "Inside and Between exclude each other for every pair of wholes if every whole's parts share one support (reading (a)), and not otherwise (DERIVE-APART 3.3)"; DERIVE-APART 3.3: the exclusion "follows if every whole's parts share one support … and does not follow otherwise"). In the page's setting, the four candidates, every comparison meets WITHIN-OWN, and the clause is the "only if" of `excludes_iff_oneSupport`: when the two parts are not on one support, the data under which every history passes and the comparison "apart := not on one support" meet WITHIN-OWN and give both relations. W2's form says something else: the definitions alone, with no WITHIN-OWN, never exclude, for every pair, on one support or not; no page or SPEC states that (searched "definitions alone", "do not exclude", "does not exclude": only unrelated lines). So W2 is not needed (G7): DO NOT FREEZE. If the project manager reads the clause as the definitions-alone statement, the text is sound (hashes recompute; proved here on the placed definitions). One point for the page, not for this freeze: the iff's support condition is "the two parts on one support with each other" (card W3′'s reading); the page says "every whole's parts share one support" (each part a multiple of the whole). The iff gives "if" from the page's reading (through `oneSupport_of_two_shares`) and "not otherwise" in its own reading; whether the page's sentence should name the pairwise reading is the page's.

**(d) R900 keeps its `Summable` hypotheses: right.** They are not used by the proof (checked: (vi) holds without them, compiled); without them Lean's `tsum` of a non-summable family is 0, so (vi) and (vii) would speak of states whose J_Q has no value, as CHECK-FREEZE-6 point 3 found for R523. The class is the page's: states of finite J_Q.

**(e) `colour_J_power` as an instance of `loop_J_power`: right.** Compiled: the call at σ = −1 gives `colour_J_power`'s placed statement (Variation.lean:1050) character for character. No Lean file calls `colour_J_power` (searched the patterns root). For the writer: `loop_J_power` with `dx_scaled`, `dt_scaled` must stand before line 1050 of Variation.lean so that `colour_J_power`'s proof can become the call; the five citing places (C524-9) move to the general statement with the instance named.

**(f) R585 `turn_law`: the statement right, general and at full strength; its label of COMPAT-P not.**
- *Against DERIVE-REST-AXES TA-5:* σ = (Λ⁻¹s) in the space components, with Λ⁻¹ = ηΛᵀg from `hframe` (differentiable where Λ, g are; σ agrees with it on the open I). Differentiating Λ⁻¹s and substituting `hs`: the multiples of U go into the time component (Λ⁻¹U = Ce₀ by `hΛU`), and the space components are −(Λ⁻¹(Λ′ + ΓΛ))_ss σ + κ(Λ⁻¹FΛ)_ss σ: conjunct 1. The derivative of ΛᵀgΛ = η is zero on the open I; with `hcomp` it is (Λ′ + ΓΛ)ᵀgΛ + Λᵀg(Λ′ + ΓΛ) = MᵀΛᵀgΛ + ΛᵀgΛM = Mᵀη + ηM = 0, so the space block of M is skew (η is 1 there): conjunct 2. ηN + Nᵀη = Λᵀ(gF + Fᵀg)Λ = 0 by `hF`: conjunct 3. No symmetry of g, no C ≠ 0 is used (the told widenings are right), every n.
- *Against DERIVE-FORM-KEPT and CHECK-FORM-KEPT (the comparison premise):* the statement takes COMPAT as `hcomp`, a hypothesis of the class, and holds for every compatible Γ, so it is neither weaker nor stronger for any reading of the comparison. Where COMPAT follows: for every comparison through some family's own units, and only those (FK-1 (a), (c), on FORM's premises: row 50 (ii) on SR-1's line, (L); S-I with E-R, A3-M, A-1e, L-1e UNTRACED; SA-2's linearity; msg_609 HINT; `form_kept_iff`, `own_frames_compatible`, PROVED in scratch, not placed). Where it stops: the conversion through one observer's units keeps the form exactly where the clock rate, the tilt and the rulers on that observer's grid do not change along the path (FK-2, after CFK-3); there `hcomp` fails and the statement says nothing (and DERIVE-REST-AXES section 7 shows a skew generator relative to that comparison is the law of no packet). Which comparison through own units a free spin follows, with a totally antisymmetric torsion of n(n − 1)(n − 2)/6 components that no free path fixes (FK-5 (c), on FREE's class and with FREE-ZERO): not yet understood; it decides only which turn is called zero.
- *The label:* the docstring says "COMPAT-P, UNTRACED (not derived on file; it is the metric-compatibility half of general relativity's Levi-Civita premise) [Fix R585-1]". The files now say DERIVED, on premises partly UNTRACED (row COMPAT-P after P-1; law list and state line after CFK-9, checked at 23:27 and 03:21 PST: unchanged since 23:24:47). Writing "not derived on file" of a result the files derive is a weakening (rule 9). Writing "DERIVED" with no premises would be stronger than the files. The corrected docstring (section 4.1) carries the label at the files' strength: DERIVED on FORM's premises, each named with its label, for comparisons through own units; the conversion through one observer's units outside, exactly where FK-2 says; the free spin's comparison not yet understood. Verdict: FREEZE AFTER CORRECTION (docstring, `premises`, `compat_p`; the statement and both hashes unchanged). The same stale field in rows 44 and 45.
- *Rule 8:* the premise of general relativity touched is the Levi-Civita premise. Its first half is derived for comparisons through own units and stops for the conversion through one observer's units wherever f, the tilt or the rulers change along the path; its second half (no torsion) is used by nothing here. The burden sits on the premise that the one comparison is the Levi-Civita one.

**(g) R286: right.** `excludes_iff_oneSupport` is stronger than W3 (W3 is its "if" composed with `oneSupport_of_two_shares`), and it is proved here WITH its proof on the placed definitions (`CF7_WWW_ctx.lean`: c3's `GranularityOver`, `Whole`, `Parts`, `Inside`, `Between` from FreezeGeoDefs.lean, `OneSupport`, `OwnHistories` from GeometryWhereWhenWhat.lean). `WithinOwnWhole` is new and needed: the frozen `WithinOwnW` (GeometryWhereWhenWhat.lean:203) is on Decay's `Granularity W`, not on c3's `GranularityOver`; no name clash. W2 covers every finite index and either test, but by (c) it is not frozen.

**(h) R581 uses the placed `bloch`: right.** The placed `Stage1.AttrHandedness.bloch` has the copy's text exactly (checked by script); it stands at line 96 today (the rows' note says 77). The eight statements are compiled here WITH their proofs inside the placed module's namespace and opens (`CF7_R581_ctx.lean`), where the preparer's context file had `sorry`: `bloch` resolves to the placed one and the proofs go through. Only `su2` and `rot` are new; no clash.

## 4. The corrections

### 4.1 `turn_law`: the docstring, corrected

The statement text, its two hashes (`70e71d3edb5daaa5…`) and the five definition blocks are unchanged. The docstring above it becomes (the second paragraph is the change; the rest as proposed):

```text
/-- **TA-5, `turn_law`** (card `proof_cards/R585_rest_axes_transport.md`, its second statement;
`docs/attr-magnetism/derive/DERIVE-REST-AXES.md` TA-5). For every form `g` of the clocks and
rulers along the path, every comparison `Γ` that keeps it (COMPAT, `hcomp`: g′ = Γᵀ g + g Γ), every
frame `Λ` along the path with `Λᵀ g Λ = η` and `Λ (C, 0, …, 0) = U`, every setting `F` skew for
`g`, every coefficient `κ` and every spin `s` carried by the projected-generator transport (TA-3's),
written `s = Λ (0, σ)`: `σ′ = W σ` with `W = −(Λ⁻¹ DΛ)_ss + κ (Λ⁻¹ F Λ)_ss`, and both blocks are
skew (a turn). Every number of distance coordinates `n`; no special place.

Premises (labels of the derivation's premise table and law list, DERIVE-REST-AXES section 3 as
fixed by FIX-FORM-KEPT): COMPAT (`hcomp`) is a hypothesis of the class, carried in the statement
(not a law of the theory). Its reading for the comparison through the platform observers' own
units (the components of readings in their own units kept) is **COMPAT-P, DERIVED**
(DERIVE-FORM-KEPT FK-1 (a); `form_kept_iff` with M = 0 and `own_frames_compatible`, PROVED in
scratch, not placed) on FORM's premises (row 50 (ii) on SR-1's line, (L); S-I with E-R, A3-M, A-1e
and L-1e UNTRACED; SA-2's linearity; msg_609 HINT): every comparison through some family's own
units keeps the form, and only those (FK-1 (c)). The comparison by conversion through one
observer's units is outside that class: it keeps the form exactly where the clock rate, the tilt
and the rulers on that observer's grid do not change along the path (FK-2), and so is not a member
of `hcomp`'s class wherever they change. Which comparison through own units a free spin follows
(T1, UNTRACED; on FREE's class and with FREE-ZERO, a totally antisymmetric torsion of
n(n − 1)(n − 2)/6 components at each event, which no free path fixes, FK-5 (c)): not yet
understood; the choice decides only which turn is called zero, and no clause here depends on it.
`κ` is P8's coefficient (κ = k q/M_I; P8 UNTRACED, under test); TA-5 holds for every `κ`. T1
(UNTRACED) enters only the reading "Ω = 0 is no turn". No equation of motion of the centre is used
(P7 enters the planar instance only).

Pseudo code of the card, steps 6 and 7, word for word:
  6. TA-5: D s = (DΛ)(0, σ) + Λ(0, σ'); apply Λ⁻¹; the space components (algebra).
  7. the planar instance: substitution into TA-5 (`rest_axes_checks.py` A3 is its exact check).
(For the writer, from the derivation's section 4: Λ⁻¹ = η Λᵀ g by `hframe`, so σ = η Λᵀ g s is
differentiable where `g`, `Λ`, `s` are; Λ⁻¹ U = C e₀, so the multiples of `U` in the transport
fall out of the space components; the derivative of Λᵀ g Λ = η on the open `I` is zero, which
with `hcomp` is Mᵀ η + η M = 0 for M = Λ⁻¹ DΛ; and η N + Nᵀ η = Λᵀ (g F + Fᵀ g) Λ = 0 for
N = Λ⁻¹ F Λ by `hF`.) -/
```

### 4.2 Rows 44, 45, 46: the `premises` field (and rows 44, 45's `gate` D clause, row 46's `compat_p`)

`premises` of all three: "COMPAT (`hcomp`, g' = Γᵀ g + g Γ): a hypothesis of the class, carried. Its reading for the comparison through the platform observers' own units: COMPAT-P, DERIVED (DERIVE-FORM-KEPT FK-1 (a); form_kept_iff with M = 0 and own_frames_compatible, PROVED in scratch, not placed) on FORM's premises (row 50 (ii) on SR-1's line, (L); S-I with E-R, A3-M, A-1e and L-1e UNTRACED; SA-2's linearity; msg_609 HINT); every comparison through some family's own units keeps the form, and only those (FK-1 (c)); the conversion through one observer's units keeps it exactly where the clock rate, the tilt and the rulers on that observer's grid do not change along the path (FK-2). P8 (UNTRACED, under test) for κ; T1 (UNTRACED) the reading 'Ω = 0 is no turn' and which comparison through own units a free spin follows (not yet understood, FK-5 (c)); S-I through row 50 for the reading g = η in own units; no IMPORT". Rows 44, 45 `gate`, clause D: "COMPAT carried as `hcomp`; the a2 reading names COMPAT-P (DERIVED on FORM's premises, DERIVE-FORM-KEPT FK-1 (a))". Row 46 `compat_p`: "COMPAT-P, DERIVED on FORM's premises for comparisons through own units (DERIVE-FORM-KEPT FK-1 (a)), named in the docstring as the premise of the a2 reading; the statement carries COMPAT as `hcomp`".

## 5. The 60 rows

Index = the proposal's row index. "Card" = against the card, the derivation (each CHECKED AND FIXED) and the check. Member: a member meeting every hypothesis, compiled in my scratch ("closed": the statement has no hypothesis to meet). FAP = FREEZE AS PROPOSED, FAC = FREEZE AFTER CORRECTION, DNF = DO NOT FREEZE.

| # | Row | Statement | Kind | Card | General | Member | Root, module | Verdict |
|---|---|---|---|---|---|---|---|---|
| 0 | R488 | `joint_admits_iff` | PLACE | SAME (Output 1) | GENERAL | ι = Fin 2, u = 1, M = {1} | ROOT-L, SpaceColour (+ DomainReadings import) | FAP |
| 1 | R488 | `constant_admits_all_iff` | PLACE | SAME (2) | GENERAL | c = 1 | the same | FAP |
| 2 | R488 | `constant_excluded` | PLACE | SAME (3) | GENERAL | products 1, −1 | the same | FAP |
| 3 | R488 | `one_space_differs_excluded` | PLACE | SAME (3a, C488-6) | GENERAL | (1, 1), (1, 2) | the same | FAP |
| 4 | R488 | `parity_excludes_constant` | PLACE | SAME (4) | INSTANCE of 3, by call | (1, −1), (1, 1) | the same | FAP |
| 5 | R488 | `unit_rest_admits_one` | PLACE | SAME (5) | INSTANCE of 1 and 0 | u = 1 | the same | FAP; writer places the call proof (3 (b)) |
| 6 | R524 | `loop_J_power` | PLACE | SAME ((iv-1), C524-7) | GENERAL (σ² = 1) | zero Field, σ = 1 | ROOT-L, Analysis/Variation (before line 1050) | FAP |
| 7 | R524 | `one_profile_reading_zero` | PLACE | SAME ((iv-5)) | GENERAL | h = cos | ROOT-L, Stage1/SpaceChargeCoupling (new with R523) | FAP |
| 8 | R524 | `registered_effort_identity` | PLACE | (iv-2) for every C¹ h, v (wider); the sum over profiles is linearity | GENERAL | h = v = cos | the same | FAP |
| 9 | R524 | `efforts_balance_general` | PLACE | SAME ((iv-3), C524-1) | GENERAL (every N, M) | N = 2, M = 3 | the same | FAP |
| 10 | R524 | `forced_pair_turn_rate` | PLACE | SAME ((iv-6)); proof read (3 (a)) | GENERAL | all 0 | the same | FAP |
| 11 | R524 | `free_pair_turn_rate` | PLACE | SAME; call of 10 | INSTANCE of 10, by call | all 0 | the same | FAP |
| 12 | R524 | `eqp4_efforts_balance` | PLACE | SAME ((iv-4), SPEC e2 (iv)) | INSTANCE of 9 | closed | the same | FAP; writer places the call proof |
| 13 | R524 | `eqp4_tau_a_is_derivative` | PLACE | SAME ((iv-4)) | INSTANCE of Mathlib's chain rule | closed | the same | FAP; `instance_of` names the chain rule |
| 14 | R524 | `registered_sector` | WRITE | SAME as card (i) to (iii) and SPEC e2 in content; true by hand (section 6 item 3) | GENERAL | κ = 1, ν = 0, n = 1, F = 0, zero Field | the same | FAP (told: SPEC e2's finite-energy class) |
| 15 | R526 | `forward_monomial` | PLACE | SAME (C526-1) | GENERAL | p = 1 | the same (+ Finite.Ranks) | FAP |
| 16 | R526 | `ecExp_is_ecDesign` | PLACE | SAME | GENERAL | closed | the same | FAP |
| 17 | R526 | `display_fibre_iff` | PLACE | SAME (iii-b); c, κ, g any sign | GENERAL | all 1 | the same | FAP |
| 18 | R526 | `display_equation_iff` | PLACE | SAME (iii-c) | GENERAL | η = 1 | the same | FAP |
| 19 | R526 | `display_second_derivative` | PLACE | SAME | GENERAL | z′ = id | the same | FAP |
| 20 | R526 | `display_energy` | PLACE | SAME | GENERAL | η = 1 | the same | FAP |
| 21 | R526 | `display_rows_rank` | PLACE | SAME (iii-d) | GENERAL | closed | the same | FAP |
| 22 | R526 | `display_rows_kernel` | PLACE | STRONGER (kernel exactly the span) | GENERAL | closed | the same | FAP |
| 23 | R526 | `omega_row_in_span` | PLACE | SAME | GENERAL | closed | the same | FAP |
| 24 | R526 | `forward_rows_rank4` | PLACE | SAME | GENERAL | closed | the same | FAP |
| 25 | R526 | `source_envelope_change` | PLACE | SAME (iii-e) | GENERAL | d = 1 | the same | FAP |
| 26 | R526 | `forward_inverse` | PLACE | SAME (ii); proof read (3 (a)) | GENERAL | n = A = K = 1, p = 1 | the same | FAP (told: hp 2, 3 unused) |
| 27 | R723 | `hadd_run_shares` | PLACE | SAME (1) | GENERAL | N = 3, k₀ = 0, r = 2 | ROOT-L, Stage1/QuarkDown (new) | FAP |
| 28 | R723 | `hadd_run_readings` | PLACE | SAME (2) | GENERAL | the same | the same | FAP |
| 29 | R723 | `hadd_run_exists` | PLACE | SAME (3) | GENERAL | N = 3 | the same | FAP |
| 30 | R723 | `nucleon_keeps_iff` | PLACE | SAME (4) | GENERAL | P = 1 | the same | FAP |
| 31 | R723 | `delta_class_qd_set` | PLACE | SAME (5) | SPECIFIC (measured inputs) | – | – | DNF (3 (b); its general form named) |
| 32 | R723 | `delta_class_qd_set_hadd` | PLACE | SAME (5′) | SPECIFIC | – | – | DNF (3 (b)) |
| 33 | R723 | `delta_nucleon_keeps_iff` | PLACE | SAME (6) | SPECIFIC | – | – | DNF (carried by 30 by substitution) |
| 34 | R723 | `kept_iff` | PLACE | SAME (6, C723-6) | SPECIFIC | – | – | DNF |
| 35 | R554 | `exc_third_centre` | PLACE | SAME | GENERAL | trivial group, E = ℂ, W = ℂ², u = 1 ⊗ 1 | ROOT-L, Stage1/AttrExclusion | FAP |
| 36 | R581 | `mirror_lift_group` | PLACE | SAME (ML-1, ML-2) | GENERAL | closed | ROOT-L, Stage1/AttrHandedness (placed `bloch`) | FAP |
| 37 | R581 | `sq_eq_one_iff_of_det_one` | PLACE | SAME (ML-3) | GENERAL | w = 1 | the same | FAP |
| 38 | R581 | `winding_kept` | PLACE | SAME (ML-4) | GENERAL | G = Unit | the same | FAP |
| 39 | R581 | `bloch_su2` | PLACE | SAME (ML-5a) | GENERAL | closed | the same | FAP |
| 40 | R581 | `rot_det` | PLACE | SAME (ML-5b) | GENERAL | closed | the same | FAP |
| 41 | R581 | `bloch_phase` | PLACE | SAME | GENERAL | s = 1 | the same | FAP |
| 42 | R581 | `mirror_reading` | PLACE | SAME (ML-5) | GENERAL | α = 1, β = 0, ε = 1, s = 1 | the same | FAP |
| 43 | R581 | `mirror_reading_O3` | PLACE | SAME (ML-5, COVER as `hcov`) | GENERAL | R = 1, α = 1, β = 0 | the same | FAP |
| 44 | R585 | `rest_axes_transport` | PLACE | SAME (TA-1, TA-2) | GENERAL | g = η, Γ = 0, U = (1, 0), e = (0, 1) | ROOT-L, Stage1/AttrMagnetism (+ `variable {n m : ℕ}`) | FAC (fields, 4.2) |
| 45 | R585 | `spin_transport_kept` | PLACE | SAME (TA-3) | GENERAL | F = 0, κ = 0, s = (0, 1) | the same | FAC (fields, 4.2) |
| 46 | R585 | `turn_law` | WRITE | SAME as TA-5, wider in three named ways | GENERAL | n = 1, Λ = 1, σ = (1) | the same (needs row 44's context) | FAC (docstring, fields, 4.1) |
| 47 | R592 | `orbital_slope` | PLACE | SAME | GENERAL (three distance coordinates, allowed) | C = Es = 1, q = 2 | the same | FAP |
| 48 | R266 | `clock_class_needs_continuous_density` | WRITE | SAME (b) | GENERAL (allowed case) | U = univ, f = 1, h = 1, ρ = 0 | ROOT-G, Proofs/General/ClockExists (new) | FAP |
| 49 | R266 | `clock_rate_exists` | WRITE | SAME (a) after C8 | GENERAL | – | – | DNF (held: Mathlib gap L) |
| 50 | R281 | `span_every_direction` | WRITE | SAME (a) | GENERAL | ℝ², n = 3, rest 3/4, momenta (x, −x, 0) | ROOT-G, Proofs/General/Span (new) | FAP |
| 51 | R281 | `span_confined_two_parts` | WRITE | SAME (b) | GENERAL for its class | ℝ², (x, −x) | the same | FAP |
| 52 | R282 | `nearest_of_time_invariant_options` | PLACE | the general form of card (a) | GENERAL | steps 0, Opt = {0} | ROOT-L, Stage1/GranularityTheGrainChains | FAP |
| 53 | R282 | `nearest_common_frequency_no_time_part` | PLACE | SAME (a); call of 52 | INSTANCE of 52, by call | `standing 1 1 1`, η = ‖pairing 0 0‖ | the same | FAP |
| 54 | R282 | `time_part_bound` | PLACE | SAME (b) | GENERAL | – | – | DNF (3 (c)) |
| 55 | R286 | `excludes_iff_oneSupport` | PLACE | STRONGER than W3 | GENERAL | the whole 0, parts (0, 0) | ROOT-L, Stage1/GeometryWhereWhenWhat (+ FreezeGeoDefs import) | FAP |
| 56 | R286 | `definitions_alone_do_not_exclude_general` | PLACE | SAME (W2, C3) | GENERAL | the same | – | DNF (3 (c)) |
| 57 | R900 | `uniform_turning_receiver_readings` | PLACE | SAME as SPEC e1 (ii), (iv) to (vii); proof read (3 (a)) | GENERAL | Ω = 0, ι = ℕ | ROOT-L, Stage1/SpaceChargeCoupling | FAP |
| 58 | R545 | `antisymmetric_repeated_zero` | PLACE | the source's (i), (ii) byte for byte | GENERAL | closed | ROOT-L, Stage1/AttrExclusion section C6 (+ antisymmetricProjection) | FAP |
| 59 | R888 to R890 | space-charge c5, the one holder | HOLDER | rows [1] to [3]; Spaces/Common's two theorems are their ℝ calls (read) | GENERAL | – | ROOT-L, Math/SpaceChargeMath (placed) | FAP |

## 6. For the project manager (nothing changed here)

1. Apply the three label corrections (section 4): `turn_law`'s docstring; rows 44 to 46's `premises`; rows 44, 45's `gate` D clause; row 46's `compat_p`.
2. The writer's proofs for instances: `unit_rest_admits_one` and `eqp4_efforts_balance` as the calls compiled here (`unit_rest_admits_one_by_call`, `eqp4_efforts_balance_by_call`); `colour_J_power` as the call of `loop_J_power` at σ = −1, with `loop_J_power`, `dx_scaled`, `dt_scaled` before Variation.lean:1050; row 13's `instance_of` to name the chain rule.
3. `registered_sector` (row 14), told (rule 9): SPEC e2's In line asks "any finite-energy mean-zero data" for (i) to (iii); the text is on the class `Field` (the card's input line; C524-4's first class). The modal rows carry the rate of the turn reading for finite-energy data, not the split (i) to (iii), so the row's `fixed_in_this_freeze` sentence "finite-energy data are carried through the modal form" is wider than what the modal rows carry: the page states (i) to (iii) on `Field`, or a finite-energy form is still to be written. Checked by hand: ⟨h_r, h_r⟩ = 1 for n ≥ 1; ⟨h_r, w_θθ⟩ = −n²z by two periodic integrations by parts; the energy's cross terms vanish because ż = ⟨h_r, w_t⟩ and ⟨h_r′, w_θ⟩ = n²z; w_⊥'s conjunct is κ(w_tt − ν²w_θθ) − F h_r = 0. "F not asked continuous" adds no solution (heq on `Field` makes F·h_r continuous).
4. R723: the reason in 3 (b) for rows 31, 32; the general form `hadd_run_qd_set_general` if a page ever states "exactly the rationals in (−1, 0)".
5. Contexts the rows do not carry (as CHECK-FREEZE-6 point 1 asked for R220): `turn_law` needs row 44's `variable {n m : ℕ}` and `open Matrix`; `registered_sector` and rows 7 to 13 need `open MeasureTheory intervalIntegral Set Filter Topology`, `open Patterns.Analysis.Variation` and, for 10 to 13, `open Real`; rows 15 to 26 `open Patterns.Finite.Ranks Matrix`; rows 27 to 30 `open Quarks.Core.H`; rows 52, 53 `variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}`, `open MeasureTheory MinimumScale.MS MinimumScale.MS.LeastStep` and the steps `pairing_shift`, `pass_iff_time_zero`; row 55 `variable {I Fr : Type} {W : I → Type} {X : Type}` and the opens of `CF7_WWW_ctx.lean`, with `trivialData`, `whole_trivialData`, `not_between_of_oneSupport` as steps; row 57 R523's definitions and the draft's `hasDerivAt_along`; row 58 section C6's `variable {V}` and the module's `variable {H}`.
6. R581's module note: `bloch` is at AttrHandedness.lean:96 today.
7. The holder row: SPEC `space-charge` c5's citation (Pilot's two lemmas) and R888's note change on your word, as proposed.

## 7. Premises, laws, and the working rules

- **Premise table:** every statement checked here is mathematics; its physical premises enter as hypotheses or definitions with their sources' labels, as the rows' `premises` fields give them, audited against the cards and derivations: R488 D-JOINT (DEFINITION, EP-12), PRODUCT-RETURN, T1/T2/T3 (UNTRACED), OTHERS-EQUAL, OTHERS-ONE (hypotheses), B (IMPORT); R524, R526 EQP2 to EQP4 (UNTRACED), canonical evolution (IMPORT, `heq`), EQP5 (UNTRACED); R723 H-ADD, NUCLEON-ADD (UNTRACED); R554 EX-P05, M1 (readings); R581 P13 (a), (b), P4 (UNTRACED), COVER (`hcov`, mathematics); R585 COMPAT (hypothesis), COMPAT-P (DERIVED on FORM's premises, partly UNTRACED: the correction), P8, T1 (UNTRACED); R592 P7, IP3, BIND (UNTRACED), ACTION (IMPORT); R266 law (P) (DERIVED in Document 6 on H-P; L5 OBSERVED), A3.1, A3.2; R281 SA-5 (IMPORT reduced), A3.1, A3.4 with D7, COL-OPEN (hypothesis); R282 NEAREST (registry 2.2), A4, SUCC-OPT, CB-INSIDE; R286 ONE-SUPPORT, WITHIN-OWN, dens NOT FIXED; R900 as R523; R545 EX-P05, EX-P06 (readings). One label found wrong: COMPAT-P (section 3 (f)). **Laws introduced by this check: none. Unreviewed laws or imports a verdict here rests on: none** (each verdict rests on the mathematics and the scratch runs).
- **Rule 8:** R585: the Levi-Civita premise, as 3 (f). R266 (b): the clause "a clock rate of two continuous derivatives for every arrangement" fails wherever the density read jumps. R281: Document 5's at-once circumstance on SA-5 and COL-OPEN. No row places a causal boundary, carries one number for the amount of energy between observers, or uses an approximation.
- **Rule 9:** this check weakens nothing. The corrections restore COMPAT-P's label to the files' strength. Told: `forward_inverse`'s unused `hp` entries; R900's unused `Summable` (kept on the decision); `registered_sector`'s class against SPEC e2. Not written as narrowings: the two DNF rows of (c), which carry no claim a page states.
- **Rule 12:** G3, G4 read on all 59: no special place; the numbers are the mathematics' (2π, √2, σ² = 1, η's signature, five constants of the Form, n = 2 and P = 0 as SPAN-G's exception) or the allowed three distance coordinates; R723's four are the specific ones and are not frozen. Members are not worked examples: they show the hypotheses can be met, carry no result and appear in no document.
- **Words:** WORDS.md held.

## 8. For the author

Nothing is asked.

## 9. Tokens

About 330,000 tokens (an estimate from the session, both parts; the harness's own count is not visible to this agent).
