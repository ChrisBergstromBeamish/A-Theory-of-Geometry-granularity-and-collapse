**State (Sun 6 Dec 2026, 21:30 to 21:46 PST, by `date`; FIX-HOLD-P, Claude, Opus).** THEORY_COMMON read (GR_PROMPT.md not opened: none of the four derivations uses a statement of conservation, a clock rate, gravity or a causal boundary, as the check says too). DONE: CHECK-HOLD-P's corrections applied to R488, R524, R526, R723 and their four cards, in the check's words, each marked [Fix Cn] where the check places it; a section 12 "Corrections applied" in each derivation, in the form of DERIVE-WINDOW-T section 20; each state line CHECKED AND FIXED; each card's gate line "re-gate: GO (CHECK-HOLD-P)"; the four derivation scripts and the check's four scripts run again (all ALL CHECKS PASS, every output byte-identical to the stored one); the card statements compiled again in `LEAN\patterns_codex2\fix_hold_p\` with `lake env lean` (standard axioms only, no `sorry`); `check_words.py` clean (0 in our own sentences) on all eight changed files. NEXT: the gate run again on the four cards; C524-9 with the controller. Not done, by the brief: no registry, FROZEN.json or register edited; no `lake build`; no sub-agent, no Codex. Read about 250 KB, most of it the check, the four derivations, the four cards, the checker's Lean and the two model sections.

# FIX-HOLD-P: hand-back

## Files

- Changed: `docs\space-colour\derive\DERIVE-COLOUR-OC-COMPUTE.md`, `docs\space-charge-coupling\derive\DERIVE-REGISTERED-SECTOR.md`, `docs\space-charge-coupling\derive\DERIVE-RECEIVER-ROWS.md`, `docs\quark-down\derive\DERIVE-ROUTE-B-COUNTER.md`; `proof_cards\R488_COLOUR-OC-COMPUTE.md`, `R524_registered_sector.md`, `R526_receiver_rows_from_forward.md`, `R723_route_b_counter.md`.
- Copies before the fix, beside each: `<name>.before_fix.md` (eight; hashes in each section 12).
- Written new: the Lean in `LEAN\patterns_codex2\fix_hold_p\` (`FixR488.lean` to `FixR723.lean`, the checker's files with only the namespace and header comment changed; each `_compile_output.txt` beside it); the script outputs of this run in `reviews\FIX-HOLD-P_work\` (the four derivation scripts' and the check's four). The derivation scripts and their stored outputs are unchanged (byte-identical outputs).

## Per derivation

**R488** (C488-1 to C488-6; no narrowing). C488-1 T1's label; C488-2 the iff (strengthening); C488-3 the 73 roster rows attributed, and named rows, not distinct wholes; C488-4 the instance; C488-5 SP3; C488-6 in the card (`one_space_differs_excluded` GENERAL; (4), (5) its instances). Card compiled: `joint_admits_iff`, `constant_admits_all_iff`, `constant_excluded`, `one_space_differs_excluded`, `parity_excludes_constant`, `unit_rest_admits_one`.

**R524** (C524-1 to C524-8; C524-9 for the controller, not applied). Widenings: the identity at every instant whether or not the marks move (C524-1); every C¹ mean-zero periodic profile carried by its mark (C524-2). Narrowings: C524-3, C524-4 (below). C524-5 a slip; C524-6 a label; C524-7, C524-8 in the card. Card compiled: `loop_J_power` (σ² = 1; both loops as instances), `one_profile_reading_zero`, `registered_effort_identity`, `efforts_balance_general`.

**R526** (C526-1 to C526-4). Narrowing C526-2 (below). C526-1, C526-3 in the card; C526-4 the table's conditions. Card compiled: the ten theorems of the check's file, among them `forward_monomial` and `ecExp_is_ecDesign` (five linter warnings, no error).

**R723** (C723-1 to C723-6). Narrowings C723-1, C723-3 (below); C723-2 the line where the agreement enters; C723-4 widening; C723-5, C723-6 in the card. Card compiled: the eight theorems, among them `delta_class_qd_set_hadd` and `kept_iff`.

## The narrowings (physics item 9: what, where, why), each in the check's words

1. **C524-3** (R524 §0 item 3; Step 3's "The family"): the balance holds at one instant exactly when 𝒟U = 0 at that state; over every motion exactly when 𝒟U = 0 at every state reached (U unchanged by every common turn where the amounts take every value). Why: invariance is sufficient at one instant, not necessary.
2. **C524-4** (R524 §0's opening sentence, §3, §7): item 1 carried for `Field` solutions with any continuous forcing, and for finite-energy data under a forcing on finitely many harmonics; finite-energy data under infinitely many harmonics not yet written (route: the exchange of derivative and modal sum). Why: wider than Step 1 carries.
3. **C526-2** (R526 §0 (iii-b), Step 4): "written on data both changes keep (the display x = ηz, the angles θ, the controls)". Why: κ_E z² is kept by both changes yet depends on κ_E alone at fixed z.
4. **C723-1** (R723 §6): the readings do not carry the Δ whole's number of shares; the proton's three shares are NUCLEON-ADD's premise. Why: the old sentence was wider than the mathematics.
5. **C723-3** (R723 Step 4): the two directions of SA-8's test, in place of "only through that premise". Why: both directions computed; part widening.

No narrowing of my own. No premise of general relativity is assumed by any narrower wording (the check, 1.6, 2.6, 3.6, 4.6).

## Placements to know (my reading, said in each section 12)

- **C524-4:** the old words stand in §0's opening sentence, which is the class of items 1 to 3 (items 4 and 5 state their own class); replaced there, the wave equation kept where the check's "…" stands. Items 2 and 3 keep everything they held before (their forcings lie on finitely many harmonics for EQP3's profiles).
- **C524-3 in the card:** the card has no "What it shows" line and no sentence on the balance's condition; nothing changed there.
- **C488-2, C488-3 and C524-2, C524-3 at some named places:** the old words stood there in other words; replaced by the check's new words, said place by place.
- **The check's section 5 objections:** carried into each section 11, marked [Fix §5], because the check places them there ("added by this check to each derivation's section 11"). FIX-FOUR-DISTANCE did not carry a check's added objections; here the check names the place.
- **C524-9** (`colour_J_power` cited as an instance on the space-colour pages): for the controller; its files are outside this fix.

## Left as written (listed in each section 12; the main ones)

R488: the 73 rows attributed to OC-11 (§2's row, the card's inputs); the number of general statements (§8, §10 G8, the card's Name line); card step 8; the card's Test case. R524: Step 1's "every finite-energy solution", §8's gap line, G3, objection 4; §6 and objection 3 (the old balance condition); EQP5's rows for the no-work clause; "held marks" in the title and headings; §8 item 1's proof; card step 7's "zero by periodicity"; (iv-2)'s "= n z_2". R526: §3's definition of *other*, Step 6's last sentence, §6, §7, the card's (iii-a, iii-b) parenthesis; the rows "the controller's work", "the force on the display"; the card's (ii) "R_E = C/(2 pi)". R723: §2's H-ADD and NUCLEON-ADD rows (the uud content and the unit gap); "at consecutive positions"; §8's and the card's number of statements.

## Scripts

Derivations (21:35 to 21:36 PST): `colour_oc_compute.py`, `registered_sector.py`, `receiver_rows.py`, `route_b_counter.py`: exit 0, ALL CHECKS PASS, outputs byte-identical to the stored ones; no line added (each correction is carried by a line of the check's scripts or by the compiled Lean). The check's `r488_check.py`, `r524_check.py`, `r526_check.py`, `r723_check.py` (21:36 to 21:39 PST): exit 0, ALL CHECKS PASS, outputs byte-identical to the check's. Lean (21:31 to 21:32 PST): 28 theorems, each on `propext`, `Classical.choice`, `Quot.sound` only.

## Unreviewed laws and imports the results rest on (unchanged)

R488: D-JOINT (DEFINITION, EP-12), PRODUCT-RETURN, Q-READ, M1 = OPL-0177, TRIP-SIGN, TRIP-CLOSED (UNTRACED), B (IMPORT, one sentence). R524, R526: EQP2 to EQP4 (UNTRACED), canonical evolution (IMPORT); EQP5 (UNTRACED) for the efforts' reading and, after C524-6, the no-work clause. R723: H-ADD, NUCLEON-ADD, DN_exhaust (UNTRACED). No item of A3; nothing of the first paper.

## For the author

None.

## For Codex

None.

## Tokens

About 170 000 (an estimate: no meter is available to this agent).
