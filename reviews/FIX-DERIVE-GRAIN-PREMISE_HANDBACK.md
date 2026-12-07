# FIX-DERIVE-GRAIN-PREMISE · Hand-back

**State:** DONE, Sunday 6 December 2026, 01:24 to 01:36 PST (by `date`). Applied the 24 corrections of `docs\object-granularity\reviews\CHECK-DERIVE-GRAIN-PREMISE.md` to `docs\object-granularity\derive\DERIVE-GRAIN-PREMISE.md`, in the check's words. Backup first: `derive\DERIVE-GRAIN-PREMISE.md.before_fix` (sha256 `099021a6…2697`, identical to the file before the fix). Fixed file: sha256 `8d54ac4048817ff7c69a357a6dca8d98dcd1a75943963c45f3b4728e7b96d971`, 340 lines (63 lines changed or added, 41 removed). No other file edited: no spec, no Lean in any root, no review.

## Checks run

- A script (scratchpad `verify_fix.py`) finds each correction's new text exactly once and each old text gone, except two old phrases quoted on purpose inside the narrowing note of the ALARM (corrections 13: what was claimed).
- `project\tools\check_words.py`: 0 listed words in our own sentences, Lean names or his quoted words.
- `check_numbers.py`: only labels (section numbers 0.1, 0.6, version labels) and phrases already in the derivation; no chosen case of a result.
- Every quotation of his words compared byte for byte with its source: msg_83, msg_1048 (archive `wp10_gr\chris_words_2026-11-12\`), RL-569, RL-612, RL-613 (`design-engine-round-loop\DECISIONS.md`): all exact.

## What changed in the claims

1. **Stronger (corrections 1, 3, 4, 5, 9, 10, 22, 23).** For one pattern the grain exists, and is finite in every bounded region, on a finite positive action with A3 and A4 alone (no CB-INSIDE, no finite energy; the check's L1). Said plainly (0.1, section 3 "Its label", 4.4 new paragraph): Theorem 4.4 in its one-pattern form holds for every such wave, with or without the standing-wave axiom, so the one-pattern grain alone does not single out this theory. The premise's weight is on the class floor, in the check's words: CONT-O false on A1 (with K-X.7), A2, A3, A4, A6, A7 (CB-INSIDE for space), true without A1 (L2) or, in space, without CB-INSIDE (L3).
2. **Carrier replaced (correction 2):** the general family λω_j, b_j/√λ (L2) for "A1 keeps the class floor positive"; `smaller_action_same_pairing` kept only for "overlaps fix no action". **New 4.3 step 7 (correction 3):** the general family λk_j (L3) shows CB-INSIDE is needed for the class floor in space.
3. **Labels (corrections 5, 6, 7, 20):** A1 rests on K-X.7 (UNTRACED); A2 UNTRACED for interacting patterns; every ω_j ≥ 0 load bearing for the explicit bound (fails with signed frequencies); A4's weighting named.
4. **DOES NOT AGREE fixed (correction 12):** section 7's Navier–Stokes sentence.
5. **CONT and CONT-O defined (correction 18);** B54 row (21); section 5's relations (10); 4.5 (iii)'s domain (11); Poincaré solved (19); c4's two names (24).

## Consistency edits beyond the 24 (same direction, listed for review)

0.2 and 0.4 (scope "differ by a displacement alone"; S-BAND "not derived"; nothing shown for the Clay problems); section 3 "In words"; 4.4's heading and its premises sentence; section 8's GR2′ and "Extension" sentences; the B54 row on the Clay problems' status (the gap list's record); section 10 item 1 plus new items 9 (A4's weighting) and 10 (Navier–Stokes status), both from the check's section 12; premise table rows CB-INSIDE, SUCC-OPT, A3 and a new row for the check's Lean; law list rows CB-INSIDE and P-HIST; "For the author" law-list bullet and a new bullet on what the premise rests on; "For the controller" items 5 to 7 (G2 and G7 for L1 to L3; the gap list's B54 attribution; the minimum-scale README's `ms26_needs_inside`); section 15 cites the check's scripts with their sha256; a "Fixed" paragraph under the State line.

## No watering down (item 9): the five narrowings, each at its place

(12) section 7 Navier–Stokes; (13) 0.6 and section 14, the 8 November words; (15) 0.6 and section 14, the sense of Theorem 4.4; (16) 0.6 and section 14, msg_1048 "carried"; (17) section 8, P-HIST on A4 and SUCC-OPT. Each place says what was claimed, what now stands and why. The old line "Watering down: none" is replaced by the list. Nothing proved is lost; every theorem stands.

## The alarm: his own words, found

Searched with `git grep --no-index` in `GR-Dec 3\chris_words\` (no hit) and `wp10_gr\chris_words_2026-11-12\` (msg_83, msg_1048). Both begin on 12 November, so his earlier words were read in `DECISIONS.md` (the archive README's named place for them), rows RL-569, RL-612, RL-613.
- 7 November (RL-569), a question: "... how these don't apply (and might be a proof) of the fact that the universe is granular and not continious?" Does not make the claim.
- 8 November (RL-612), his own typed words, not cited before: "Agreed. It comes from granularity and also our work that shows that the universe cannot be continous. We're going to need to generate this prior proof as well because our current proof relies on it." Does not name the Clay problems.
- 8 November (RL-613): option label and text management's; no typed words.
- 13 November (msg_83): "They prove it. They show how a continous universe is impossible." Makes the claim.
- 2 December (msg_1048): asks for "the PREMISE and proof"; does not make the claim.

**Result: the alarm is not withdrawn.** It stands on his 13 November words only, which make the claim it answers; it no longer rests on 8 November.

## For the controller

- The gap list's B54 row quotes "They prove it" as Chris's (RL-613); it was option text. Listed in the derivation, not applied.
- Decide G2 and G7 for the check's L1 to L3, now cited in the derivation (G8's N = 3 unchanged until then).
- Freeze GP-3 with correction 9's (ii); c4 under one name.

## Sentences for the author

(a) For one pattern, the grain exists, and is finite in every bounded region, on a finite positive action with A3 and A4 alone, without the read-inside premise and without a finite energy; that part holds for every such wave, with or without the standing-wave axiom, so it does not single out this theory. The granular premise rests on the class floor: one floor for every pattern of each observer's class, τ_O in time and ℓ_O in space and time, which holds on A1 (your standing-wave axiom, with K-X.7, UNTRACED), A2, A3, A4, A6, A7 and, for space, the read-inside premise; without the axiom the class has no floor.

(b) The alarm stands, on your own words of 13 November: "They prove it. They show how a continous universe is impossible." The 8 November "They prove it" was an option whose text was management's, and it is no longer quoted as yours. Your 7 November words asked whether they "might be a proof", your 8 November words say "our work that shows that the universe cannot be continous" and "We're going to need to generate this prior proof", and your 2 December words ask for "the PREMISE and proof"; none of those three makes the claim. Against the 13 November claim: an open problem proves neither its statement nor its negation, and a settled one (the gap list records Navier–Stokes as "apparently settled", not verified) is a theorem about an equation on ℝ³ that bears on the universe only on the continuum premise under test. Theorem 4.4 is the proof you asked for, in the senses CONT and CONT-O.
