# FIX-DERIVE-ISPEED · hand-back

**State:** DONE, Sunday 6 December 2026, started 03:22 PST, written 03:30 to 03:46 PST (by `date`), by a Claude agent (Opus). The brief: the project manager's message FIX-DERIVE-ISPEED (6 December 2026, about 03:25 PST). Read: PHYSICS_RULES (items 7 to 14), PROOF_GATE whole, GR_PROMPT whole, DERIVE-ISPEED whole with its script and scratch Lean, CHECK-DERIVE-ISPEED whole with its work files, the author's msg_855, msg_864, msg_865, msg_871, msg_878, msg_1042, msg_1047, msg_1381 and msg_1408 whole in the archive. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.

**Files.**
- The derivation, fixed: `docs\object-granularity\derive\DERIVE-ISPEED.md` (378 lines). Before the fix: `DERIVE-ISPEED.md.before_fix` beside it.
- The scratch Lean, fixed: `LEAN\patterns_codex2\derive_ispeed\DeriveIspeed.lean` (284 lines, sha256 `3425d1f742bbf20fbeff807649ef0fdfffbcf0d5d9c6992f3e50f67e072a3542`), the same file in `derive\scripts_ispeed\DeriveIspeed.lean`, compiled as the copy `LEAN\patterns_codex2\fix_derive_ispeed\DeriveIspeedFixCopy.lean` with its log `compile_fix.log`. Before the fix: `DeriveIspeed.lean.before_fix` and `compile.log.before_fix` beside each.
- The derivation's script, fixed at B4 (correction 19): `derive\scripts_ispeed\ispeed_checks.py` and `ispeed_checks_output.txt` (27 checks, ALL TRUE; run log `ispeed_checks_run_fix.log`). Before the fix: `.before_fix` beside each.
- The confirmation script: `reviews\FIX-DERIVE-ISPEED_work\verify_fix.py` and `verify_fix_output.txt`.

## 1. Each correction and its place

Every correction is applied in the checker's words, with a short note ‘*Fix N*’ at its place; section 21 of the derivation lists the places again.

| Fix | What changed | Places |
|---|---|---|
| 1 | The reading of the author's phrase as A4's inequality is named a reading (the superposition reading, UNTRACED), not one condition with A4 | R1; section 3; section 16 (law list) |
| 2 | ‘or none at all (one frequency)’ now names both causes (one shared frequency; one frequency with a share above (1 + η)/2) | R2 |
| 3 | The class floor: ‘exactly where the space has an action floor’ now names the admission the counterexample needs; none on file restricts it | R2; 4.3; section 8 note 1; section 13 item 6 |
| 4 | ‘or of one family on the sphere’ struck (K_S has H-FLOOR) | 5.2 |
| 5 | The Killing bound and what rests on it stated on 𝔔_iso; on 𝔔 it fails (K3); every Form on file is in 𝔔_iso | ‘What this file is’; the line before R1; R3; section 2; 5.1; 5.2; section 15 first row; section 16 |
| 6 | R3's title: a positive floor for every passing displacement; the least length exists only where a passing displacement exists | R3; 5.2 |
| 7 | `ReadInside d_a` is DERIVED on 𝔔_iso; CB-INSIDE (c read as C on M^{3,1}) unchanged, UNTRACED | R3; 5.2; G6; For the controller 3 and 4 |
| 8 | Each family keeps 𝒜 (on K_S: left turns, the right circle, their combinations) | 5.1; section 15 |
| 9 | ‘The floors’ became the energy floors; the band floors' ratio depends on the wave | R4 (i); 7.1 |
| 10 | The ratio of a wave's own least steps: every split of the action on the two-mode families; +∞ on an open class on every circle; above d(N − 2)(1 − 1/(2N)) on a family on the circles with return +1 | R4 (iii); 7.3; section 13 item 1; section 20 objection 12 |
| 11 | The sphere: ‘along the axial turn’ kept wherever used; over every family the pair (1, 3) falls below v_S once η > 0.10329188668127178395 | R4 (iii); 7.3; section 8 (K_S); section 13 item 2 |
| 12 | R5 and section 6: no reading given as the author's; the return read as the axiom's ‘in step’ is a reading | R5; section 6; new 6.1 |
| 13 | ‘No result conflicts with a hint of the author’ does not hold; ALARM 1 becomes the told item of section 6.1 (three readings, none chosen) | 6.1; section 18 (alarm check, For the author 1, For the controller 1 and 5); objection 5 |
| 14 | Premise 1 is Kaluza–Klein's and PRODUCT-ISO's, not general relativity's; the decider is not performable on file | section 11; section 16 |
| 15 | Premise 2 withdrawn as stated, restated in the check's words | section 11 |
| 16 | Premise 3 withdrawn as stated | section 11 |
| 17 | c5-1 is `internal_readInside` (with `killing_bound`); `internal_combined_floor` is a call | R3; 5.2; section 12; G2; G7; section 17 |
| 18 | U-2 is a call of c5-1 and c5-2, not a card | section 12; G7; For the controller 2 |
| 19 | The search wave's ratio is 4.25374202863113396746549899598 (30 digits shown), not 4.25361305361; the script's B4 refines the crossings | section 13 item 1; section 19; `ispeed_checks.py` B4 |
| 20 | G3 names 𝔔_iso | G3 |
| 21 | Four premise rows: the superposition reading; the reading of ‘past and future’; the admission G_a; msg_1381 | section 15; section 0 |
| 22 | ‘every reading’ → every frequency reading (`form_symmetry`) and every datum (`speed_not_forced`, `onFile_no_tagged_pair`) | R4 (iv); 7.4 |
| 23 | ‘past and future’ is the author's; ‘not interfering with its own past and future’ is the SPEC's; reading it as A4 is an interpretation | section 0 |
| 24 | State and fix lines; the specific items reported to the author (G8) | state line; fix line; G8; For the author 3 |

**The brief's items beyond the 24, each applied:** msg_864, msg_865 and msg_871 quoted exactly and in full (each paragraph in order, with the session's words each answers), and msg_1047 quoted as approved (section 0); msg_1381's two sentences and msg_1408's words in section 0; ALARM 1 asks nothing (section 6.1); the checker's Lean and witnesses carried in and cited by name and file (section 12, section 19); the cards restated (section 12); the check's unfounded objections, its 12 judged and its 4 new (section 20), and its list of what is not yet understood (section 13, with the check's item numbers in brackets).

**Where I went past the checker's words, and why (told):**
- Correction 10's ends of the η intervals were written with their last digit cut (0.13206614889813531193601872663, 0.17249902210607867432759442251). Physics item 11: the derivation carries the 30-digit values from the check's own output, 0.132066148898135311936018726638 and 0.172499022106078674327594422514, and says so at the place.
- The check writes ‘SPEEDC’ and cites `SpeedFix.lean` lines 196 and 202; the label on file is SPEED-C, and in the file as it stands the PRODUCT-EXT docstring is at line 198 and the PRODUCT-ISO docstring (`OneSpeedProduct`) at line 204. The derivation uses SPEED-C and lines 198 and 204.
- The brief quotes msg_1408 with ‘unnecessary’; the archive has ‘unnecesary’. The derivation quotes the archive.
- The check's statement 9 refinement of the near return (|A| = 0.999999830176887 at T = 1091.740992222, 15 digits shown) and its D3 (the return on every grid of ticks) are carried in section 6; neither is a numbered correction.
- One listed word stands outside the author's quotations: in the catalog's search string of section 13 (its third search, the words as that search was typed), the word after ‘Killing’, the mathematical name of a vector on the carrier, not a thing of physics; changing it would misreport the search. The confirmation script allows exactly that string, once.

## 2. Physics item 9: what was narrowed, where, and why

Nothing mathematical was weakened. Each narrowing below is told at its place with what was claimed, what stands and why.
1. **R1 and section 3.** Claimed: the author's phrase and A4 are one condition, no premise added. Stands: the mathematics (the largest interference share is |A_P|, both directions). Why: identifying his words with that superposition is a reading put in by hand; it is now a premise of its own (UNTRACED).
2. **R3's title.** Claimed: the least length exists on every space with a displacement. Stands: the positive floor s + d_a|τ| > (1 − η)Q d_a/E for every passing displacement. Why: some waves have no passing displacement (one shared index; the check's class with ratio +∞).
3. **R4 (i).** Claimed: ‘the floors’ stand in the ratio d_a. Stands: the energy floors do, exactly. Why: the sharp band floors stand in a ratio that depends on the wave (on a circle, indices −3 and 1 give d/2).
4. **Section 11, Premise 1.** Claimed: a premise of general relativity. Stands: every result of R3 and R4, and where the premise stops holding (wherever d_a ≠ C). Why: general relativity has no internal dimensions; the premise is Kaluza–Klein's and PRODUCT-ISO's. Its decider is named and exact, and cannot be performed with any observation on file.
5. **Section 11, Premises 2 and 3.** Claimed: two premises of relativity stop holding (one number carried to the internal tick; a continuum of readings on internal dimensions). Stands: section 10, R2 and R3 whole. Why: neither relativity holds either premise as stated.
6. **Section 18, the alarm check.** Claimed: no result conflicts with a hint of the author. Stands: every result. Why: under reading (ii) his words fail for every wave on file; the alarm is now told (section 6.1), and no reading is chosen.
7. **Cards.** Claimed: c5-1 is `internal_combined_floor`; U-2 is a card to freeze. Stands: the statements. Why: by G2 and G7 both are calls.

**Strengthened, not weakened:** the ratio of a wave's own least steps is now shown unbounded on every circle (it had been ‘not derived’); the 𝔔_iso qualifier makes IS-2 hold exactly where it holds.

## 3. Physics item 8: section 11 as rewritten (Premises 1 to 3)

**Premise 1 (not general relativity's): one speed C relating time and length in every dimension, internal ones included.**
- **Whose premise it is.** The textbook Kaluza–Klein premise (IMPORT, comparison side only): one metric on M^{3,1} × K with one invariant speed, so every internal mode of a free wave has ω² = C²(|k|² + λ/r²), that is d_a = C. On file it is PRODUCT-ISO (UNTRACED), whose own Lean docstring reads ‘UNTRACED Geometry premise (PRODUCT-ISO), this unit's, not general relativity's’ (`InternalWaveSpeed\SpeedFix.lean`, the docstring of `OneSpeedProduct`, line 204), and SPEED-C, the author's guess (msg_860, HINT).
- **General relativity's own premise here.** General relativity has no internal dimensions. Its premise is one metric on M^{3,1}, with one speed C the same in every direction of M^{3,1} (`units-distance-velocity` E4; PRODUCT-EXT, `SpeedFix.lean` line 198; the author, msg_878). So no premise of general relativity is touched here beyond that one metric on M^{3,1}. R6 and R7 put C only on M^{3,1}, through CB-INSIDE read as C (UNTRACED; IMPORT relabelled SA-6), and the derivation shows no place where that premise stops holding on M^{3,1} and claims none.
- *Touched by:* R3, R4, R6, R7. *What the mathematics shows:* on every internal space of 𝔔_iso with a displacement keeping its Form, the energy floors stand in the ratio d_a, the Form's own speed, exactly (IS-3); for every one-direction wave on a circle its least steps stand in that ratio exactly (IS-4); no step carries C; the per-axis bound of M^{3,1} does not depend on C (R6); C enters only the combined length of M^{3,1}.
- **Where PRODUCT-ISO and the Kaluza–Klein premise stop holding:** on every internal space whose Form has d_a ≠ C. Nothing on file fixes d_a (only d_a/r_a is read); the burden is on the premise. On the intervals there is no least length per least time step at all.
- **Observation that could decide:** a tagged pair on one internal space with a displacement, or the least length and least time step of one one-direction wave, read on the same rulers and clock as C, gives d_a; d_a ≠ C on any space decides against the premise for that dimension. **It cannot be performed with any observation on file:** it needs an internal size read on the rulers of M^{3,1}, and how an internal length is read on those rulers is row X-m, not yet understood (`speed_not_forced`, `ledger_cannot_force_speed`, `onFile_no_tagged_pair`).

**Premise 2, withdrawn as stated.** General relativity's premise in focus is one number for the amount of energy of the source in every observer's law (GR_PROMPT section 1). It is not a statement about a local clock: the comparison side's own reading of a local clock by another observer on a platform converts by the ratio of the clock rates (IMPORT, comparison only). So section 10 does not show this premise stopping; what the two descriptions differ in, the function that gives the clock rate (here from the integral of f · dr, the bridge), is not computed in the derivation.

**Premise 3, withdrawn as stated.** No premise of special or general relativity says that a wave's configurations are distinguishable at every separation; the comparison side's bounds on the time to become orthogonal (IMPORT) hold on a continuous M^{3,1}. The floors of R2 and R3 are results about A4 read on the internal spaces, the theory's own; they mark no place where a continuum premise of relativity stops holding.

Agreement with general relativity is not a result anywhere in it.

## 4. The cards, as corrected (section 12 of the derivation)

- **c5-1 `internal_readInside`** (with `killing_bound`): on 𝔔_iso (`hkill` stands for KILL-CS on 𝔔_iso), every packet with `P.k j = (n j/(r*M)) • u`, `P.ω j = d*√(λ j)/r` and `|n j| ≤ M*√(λ j)` has `P.ReadInside d`. Test: `ms25_strict` with c := d and this card gives `internal_combined_floor` (a call, not frozen). Freeze: now. GAP: KILL-CS in Lean.
- **c5-2 `one_direction_least`** (with `one_direction_phase`, `one_direction_pairing`, `one_direction_space_time`, `one_direction_attained`): as written. Freeze: now.
- **c5-3 `commensurate_return`** (with `pairing_norm_one_of_phases`, `turn_return`): as written. Freeze: now. GAP: Dirichlet's simultaneous theorem.
- **c5-4 `sphere_secant_gt`**: as written; it carries R4 (iii) on the sphere along the axial turn. Freeze: now.
- **U-2**: a call of c5-1 and c5-2 in `units-distance-velocity`, not a card; its step 2 waits on row X-m.
- **Owed Lean, carried by hand from the check:** the class with ratio +∞ on every circle; the family's step (ii) (N | 2k); the matrix-coefficient formula (cos α ± i cos θ sin α)^ℓ on S³.
- Gate: N = 4 new general proofs, S = 0, W = 0, T = 0; the specific items are listed to the author (section 6 below).

## 5. The Lean result

`lake -d LEAN\patterns env lean DeriveIspeedFixCopy.lean`, run in `LEAN\patterns_codex2\fix_derive_ispeed\`: exit 0, no error, no warning, no `sorry`, 4.2 s. 24 declarations: the 13 of the first version, statements and proofs unchanged, docstrings corrected (𝔔_iso; c5-1's statement; the call; `ReadInside d` apart from CB-INSIDE); and, carried in from the checker's `CheckIspeed.lean` (sha256 `101fe0ba6abd3ed4fdb6d84045647b48eed26b35bd5adc21bd4bb49d8e4c593b`) as the checker wrote them, `u₀`, `u₀_norm`, `twoMode`, `twoMode_Q`, `twoMode_E`, `twoMode_share`, `twoMode_phase`, `twoMode_pairing_pi`, `mInt`, `internal_combined_floor_hyps_met`, `one_direction_return_hyps_met` (with the import of `MinimumScale.Geometric` that file compiled with). `#print axioms` on the 13 and on `twoMode_pairing_pi` and the two witnesses: `propext`, `Classical.choice`, `Quot.sound` only, every one.

## 6. Confirmation (`verify_fix.py`)

The script's result is in `verify_fix_output.txt` (the number of checks passed is in the summary line below). It confirms: every new text of the 24 corrections appears exactly once in the derivation; every replaced text was in the version before the fix and none remains; no listed word appears in the derivation or in this file, outside the author's quoted words, Lean names in code type and the one search string named in section 1; every quotation of the author is exact against both archive copies, and msg_864, msg_865 and msg_871 are quoted whole (their paragraphs, in order, are the whole message body); the 30-digit ratio 4.25374202863113396746549899598 is the checker's output, the fixed script's B4 output and the derivation's, and every other number carried from the check is in its output; the Lean copy is the fixed scratch file byte for byte, and its log is clean.

**Summary line:** 157 of 157 checks pass, ALL PASS (03:44 PST). The project's own tools on both files: `check_words.py` 0 in our own sentences, 0 in the author's quoted words; `check_quotations.py` lists one line only, the SPEC's own sentence of 3.8 (quoted as the SPEC's, not the author's), the same single line it listed before the fix.

## 7. For the author

1. On every internal space that has a displacement keeping its Form (the four circles and the spin sphere), the floors that a wave's not interfering with its neighbouring configurations gives to its least length and its least time step stand in the ratio d_a, that space's own internal speed, exactly, and C appears nowhere in it.
2. A single wave's own ratio of least length to least time step has no upper limit on any circle, so only the floors carry the fixed ratio d_a.
3. ‘One speed C in every dimension’ is Kaluza–Klein's premise (on file, PRODUCT-ISO), not general relativity's, which has no internal dimensions; it stops holding on every space whose d_a is not C, and no observation on file can decide it yet, because that needs an internal size read on the rulers of M3,1.

**Told, not asked (ALARM 1 of the check; nothing to answer).** Your words “it can't interfere with itself in the past and future” (msg_865) and “the wave function cannot interfere with the past and future versions of itself” (msg_871) give three statements, and the mathematics decides each; none is chosen. (i) Not interfering with its configurations at t + 1 and t − 1: it can hold, and it gives every internal space a floor for its least time step and, on the circles and the spin sphere, for its least length. (ii) Not interfering with every past and future configuration: it fails for every wave on file, because every wave comes back arbitrarily close to itself at some whole multiple of every tick. (iii) Its trips adding in step, the approved standing-wave axiom's own mathematics (msg_1047): it holds for every admitted wave and gives no least step. Your later words of msg_1381 are listed beside the three. This is told under the project manager's decision on your msg_1408.

**Specific items (G8; not load bearing):** the derivation's search wave (ratio 4.25374202863113396746549899598); the check's members of the class with ratio +∞ (equal shares at m, −2m, 3m, and at ½, −5/2, 3/2); its members of the family without bound (shares 0.56, 0.2, 0.24 at −2, N, −N, N = 15, 31, 63, 127); the spin pair (1, 3) over every family.

**Unreviewed laws and imports the results rest on:** A3 and A4 on the internal spaces, A6 and A7, QUAD and the isotropic form, the superposition reading, the Forms' selections, PROD-OV (R7 only), CB-INSIDE with c read as C (R6, R7 on M^{3,1}), all UNTRACED; the Form's evolution and the Kaluza–Klein premise (comparison only), IMPORT. None is general relativity's.
