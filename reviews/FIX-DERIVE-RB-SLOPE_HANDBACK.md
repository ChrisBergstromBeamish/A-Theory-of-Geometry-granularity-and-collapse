# FIX-DERIVE-RB-SLOPE · hand-back

**State:** DONE, Sunday 6 December 2026, 04:31 to 04:50 PST (by `date`). The one fix round of `docs\gr-doc12-real-systems\derive\DERIVE-RB-SLOPE.md` after its independent check `docs\gr-doc12-real-systems\reviews\CHECK-DERIVE-RB-SLOPE.md` (14 statements: 9 AGREE, 5 AGREE AFTER CORRECTION, 0 DOES NOT AGREE; 14 corrections, none of which weakens a result). Read first: `PHYSICS_RULES.md` (items 7 to 14) and `PROOF_GATE.md`, whole; the derivation whole, its `scripts_rb\` outputs and its scratch Lean; the check whole, its `CHECK-DERIVE-RB-SLOPE_work\` outputs (`ck1`, `ck2`, `ck2b`, `ck4`, `ck5`) and its Lean (`check_rb_slope\RbSlopeCheck2.lean`); `doc2\EXHIBIT.md` A.2; REV-16 line 2057.

**Backups:** `derive\DERIVE-RB-SLOPE.md.before_fix` (sha256 `0c0fd41126f6a1e004e81cb59f2524ab0beb1cb4ebba5ab59456824e1ed7cb74`, the version the check read) and `LEAN\patterns_codex2\derive_rb_slope\RbSlope.lean.before_fix` (sha256 `b3dd3736fa76d1774fae41926e7b25d7b86e419dc0bd390fefdd290ce2078f96`). The corrected derivation: 462 lines, sha256 `46a20205f55647f2a2627ebbe403e72b45b5524b77f97a94b58ce6a74a76c201`. The corrected scratch Lean: 833 lines, sha256 `ba1c2bd1ac45bf70c739655a5abb1d69293756505cfc4a98866f90c385e68ca8`.

**What was done.** All 14 corrections applied in the checker's words (each new text found verbatim in the check, then once in the derivation), each with a note headed **[Fix N]** at its place; where the check's reasons reach a place it did not list, the correction is carried there with a note marked "carried". The brief's items on physics item 8, the cards and the Lean are in notes headed **[Check, …]**. A new section 14 of the derivation lists the corrections and their places, and its STATE line now reads CHECKED AND FIXED. No other file changed: not REV-16, not the page, not the SPEC, not the check, nothing in `patterns`, `patterns_codex` or `gemini`; no `lake build`; no git command; no web request; no sub-agent.

## 1. Each correction and its place

| N | What | Place(s) in `DERIVE-RB-SLOPE.md` |
|---|---|---|
| 1 | G-RB4 shows that only ONE of G12.2's two conditions cannot be dropped: 1 − (1 + γ_P)·u_* − K·u_*² > 0. It shows nothing about 1 + γ_P > K·u_*. | section 0 item 4; section 6 row 2; U-RB11; carried to G-RB4's conclusion (section 3), section 9 (shown, item 7), section 12 item 2 |
| 2 | Exports (page, HTML line 363): the exact text for the next release, word for word (section 3 below) | section 6, after "Told in so many words"; section 12 item 2 points to it |
| 3 | REV-16 line 2057: the exact new text, carried for the controlling session | section 1 (after the paragraph on REV-16); section 12 item 4. REV-16 itself is NOT changed (it is not in this round's backup list) |
| 4 | R_M over the band: the earlier figures hold on the sub-interval of the least miss only | sections 4.1 and 4.2 |
| 5 | The four conditions over the whole band (least at γ_e) | sections 4.1 and 4.2 |
| 6 | "below every on-file value of its own threshold" | section 5.4 |
| 7 | The imports the band result rests on: V4 (INPOP21a), V9 (JPL), read as area radii (P13). The 575.3100 ± 0.0015″ total (Park et al. 2017, Table 3; its ± the root-sum-square of the table's rows) is a quantity of the source's ephemeris: labelled IMPORT wherever it is used, and what rests on it is said | section 2 (law list); section 4.5; section 12 item 5; U-RB8; carried to section 0 item 6, P14, V11 (5.1), section 7 ("The observation that decides") |
| 8 | "Excluded for every slope" is carried, and each sentence that states it names its conditions: Mercury a probe about the Sun alone, round and still; the source's other rows kept; the limits on K of 3.5 (iv′); the nominal data | section 0 item 6; section 7 ("Where it stops holding"); section 12 item 1 (the check's words, plus "for every K up to 225186.791093158 within the limits of 3.5 (iv′)" after them, so the limits on K are named there too) |
| 9 | "above γ_e" → "from γ_e on" | section 0 item 1; section 6 (last paragraph); U-RB1; section 12 item 1; carried to P8 (section 2), section 7 and G7 (section 11). Only "far above γ_e" (slopes from 1/u_p, correct) remains |
| 10 | G8: N goes from 2 to 3 (G-RB1 (i), G-RB2, G-RB3); G-RB1 (ii) carries no sentence of the page (G7) | section 8 (G8 line); section 11, G7 and G8 |
| 11 | "64 sub-intervals" for the photosphere box | section 4.3 |
| 12 | Lower bounds shown cut, never rounded upward, with every digit the scripts give | section 0 item 3 (3.2773 × 10¹⁰); section 4.5's table (4.4996 × 10⁹, see 6.1 below); carried to every lower bound of 4.1 to 4.5 that the deriver's scripts printed rounded upward at the last digit |
| 13 | P10: R_S read as V3's photospheric radius (HYPOTHESIS) | section 2, P10 |
| 14 | The level written n, not with the letter of the project's name for 2G𝓜/C² | section 5.4 |

Also carried (the brief): **physics item 8**, form (b) is Einstein's printed (7a) (1915a, p. 835, "genau die Newtonschen"; `doc2\EXHIBIT.md` A.2), not a straw figure (section 7). **The cards**: part 2 of c7 inherits exactly c1's four hypotheses, and two of them, hΘa1 and hΘa2, serve R-a only (section 8, and the Lean docstring of part 2). The check's objections K1 to K10 are pointed to from section 10.

## 2. The numbers that changed (old → new)

Every new number is taken from the checker's script outputs (`CHECK-DERIVE-RB-SLOPE_work\ck*_output.txt`) or computed exactly, and checked digit for digit by `verify_fix.py` (section 5).

| Place | Old | New |
|---|---|---|
| 4.1, R_M per century | "at most 0.79462289173354″" (read as over the band) | at most 0.79462289173354″ on the sub-interval of the least miss; at most **0.794623030868920″** over the whole band (upper end 0.79462303086891902884556537687038492062…″, shown rounded upward); **0.79462296400853″** at γ_e with K = 225186.791093158 |
| 4.2, R_M per century | "at most 0.500591631724416″" | at most 0.500591631724416″ on the sub-interval of the least miss; at most **0.500591719160012″** over the whole band (upper end 0.50059171916001171309845451667327746765…″); **0.500591651901296″** at γ_e |
| 4.1, least over the band | y_m ≥ 0.975803771336151, y₀m ≥ 0.975803771568184, E₁ − D̄ ≥ 2.04097247127964, Π_lo ≥ 0.979346171403858 (lowest sub-interval) | kept as the lowest sub-interval's; over the whole band **y_m ≥ 0.975803720858356**, y₀m ≥ 0.975803721090388, E₁ − D̄ ≥ 2.04097247127964, **Π_lo ≥ 0.979346127062429** |
| 4.2, least over the band | y_m ≥ 0.984877372783099, Π_lo ≥ 0.987230738202941 | kept as the lowest sub-interval's; over the whole band y_m ≥ 0.984877321551912, Π_lo ≥ 0.987230694165721 |
| 4.5, photosphere band | 4.4997 × 10⁹ | **4.4996 × 10⁹** (lower end 4499689547.543311051161468409503403230…) |
| 0 item 3, R1 | 3.2773 × 10¹⁰ (already cut) | unchanged; full digits added: 753779299979/23 = 32773013042.5652173913043478… at 753780.3, 32773013564.449458203070949601060816431499… at γ_b |
| 4.1, miss (bound (i)) | 7 199 528 097.21209 | 7 199 528 097.21208 (lower end 7199528097.2120889706…) |
| 4.1, bound (ii) | 7 350 223 688.69506 | 7 350 223 688.69505 (…69505872…) |
| 4.1, with 0.0009″ | 11 999 213 495.3535 | 11 999 213 495.3534 (…3534816…) |
| 4.2, bound (ii) | 4 558 087 119.99734 | 4 558 087 119.99733 (…9973398…) |
| 4.3, photosphere box (64 sub-intervals) | 4 498 758 330.75982 | 4 498 758 330.7598 (the script's 15-digit rounding has an unknown direction; with 256 sub-intervals the check gives 4498758330.7638656399…) |
| 4.4, R-a domain | 7 199 520 450.41861 | 7 199 520 450.41860 (…4186060450…) |
| 4.5, turn at the photosphere | 6 749 577.30121497″ | 6 749 577.30121496″ (…3012149665…) |
| 4.5, against the total, 1.6 R_S | 7 199 173 210.47876 | 7 199 173 210.47875 (…4787556372…) |
| 4.5, against the total, photosphere | 4 499 334 660.80998 | 4 499 334 660.80997 (…8099777178…) |
| G8 | N = 2 | N = 3 |

No bound changed: each display now shows the same bound at or below the value the interval arithmetic gives.

## 3. The Exports release text (page, HTML line 363; for the next-release list)

Word for word from the check's correction 2 (the release is the author's; SPEC d1: N5 is not held by msg_1389). Old:

```html
<dt>4. Exports</dt><dd>G12.1 to G12.3: for every rulers that tends to 1 at infinite distance, the light time's coefficient, the turn of a ray and the turn of a bound orbit, each with its exact bound in the second coefficient (<a href="#r35-all">3.5 (iv′)</a>). The table of the systems
```

New (the rest of the line unchanged):

```html
<dt>4. Exports</dt><dd>G12.1 to G12.3, for every rulers Y = 1 − γ_P·u + u²·k(u) that tends to 1 at infinite distance, k measurable: the light time's coefficient, exactly 1 + γ_P (G12.1); the turn of each ray whose closest approach u₀ is at most u_*, exactly, and, with |k| ≤ K on (0, u_*], enclosed with its exact bound in the second coefficient when 1 + γ_P &gt; K·u_* and 1 − (1 + γ_P)·u_* − K·u_*² &gt; 0, and bounded above when γ_P ≤ −1 and K·u_*² &lt; 1 (G12.2); the turn of a bound orbit between u_a and u_p, exactly, and, with |k| ≤ K on [u_a, u_p], within R_M of the family member's with the same slope when γ_P &gt; −1 and four conditions of positivity hold (G12.3) (<a href="#r35-all">3.5 (iv′)</a>). The table of the systems
```

It states both conditions of G12.2 because the Lean that carries it (`light_turn_enclosure`) states both; G-RB4 shows only that 1 − (1 + γ_P)·u_* − K·u_*² > 0 cannot be dropped. The SPEC's next-release list was not edited in this round; the text is ready for it.

## 4. The Lean

- **Carried from the check:** `const_rulers_least_at_end` (a step, general in γ, K, u, t), `band_bc_member` (γ = 753780.5, K = 225000: Y > u on (0, u*], the class condition fails), `band_ce_member` (γ = 753781.5: Y > 0 on (0, u*], Y(u*) ≤ u*), `none_from_ge_member` (γ = 753782: every k with |k(u*)| ≤ 225000 gives Y(u*) ≤ 0), from `LEAN\patterns_codex2\check_rb_slope\RbSlopeCheck2.lean`, into the scratch in a namespace `CheckRbSlope`. They show rulers of the class below γ_e and none from γ_e on. Statements unchanged (checked by `verify_fix.py`); in the proofs `ht0` is written `_ht0` and `push_neg` is written `push Not`, which clears the checker's two linter warnings. The three members' docstrings begin "Instance of". The checker's `#check` lines were not carried (they print and prove nothing).
- **One docstring changed:** part 2 (`mercury_cassini_every_bounded_rulers_every_slope`) now says that hΘa1 and hΘa2 serve only the R-a conjunct. No statement of the first version changed.
- **Compiled as a copy:** `LEAN\patterns_codex2\fix_rb_slope\RbSlopeFix.lean` (identical to the fixed scratch), with `lake -d LEAN/gemini env lean fix_rb_slope/RbSlopeFix.lean` from `patterns_codex2`: 28 s, **exit 0, no error, no warning**; no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by` or `unsafe`. `#print axioms` for all **18** statements: **[propext, Classical.choice, Quot.sound]** and nothing else (`RbSlopeFix_output.txt`, sha256 `ec149ec12c827c67220e6b1dce8aec55c04d26441f177ac5557f592c39c08821`; a copy in `FIX-DERIVE-RB-SLOPE_work\`).
- **The gate:** the three members are instances at the C of the metre (non-emptiness tests); they carry no result of their own and add nothing to N.

## 5. Text checks

`reviews\FIX-DERIVE-RB-SLOPE_work\verify_fix.py` (run as `python -I -B -X utf8 verify_fix.py`; output `verify_fix_output.txt`): **210 checks, ALL CHECKS PASS.**
- Every new text is the checker's (found verbatim in the check) and appears in the derivation once, or twice where the check says "the same in" a second place.
- No replaced text remains, and each was in the version the check read. REV-16's old sentence and the page's old Exports text stand only as the quoted "Old:" of Fix 3 and Fix 2.
- No listed word is on any of the 104 added or changed lines of the derivation or the 84 of the Lean. The whole-file totals are 0 before and 0 after.
- Every number taken from the checker's outputs matches them digit for digit: lower bounds cut, upper bounds rounded upward, and prefixes where "…" follows. The four edges of correction 3 are the exact edges rounded at seven decimals.
- A sweep of the 127 numbers with 7 or more significant digits on the added lines leaves 7 for reading by hand. Three are pieces of sha256 strings. Four are values computed exactly and checked above (753779299979, its quotient by 23, R1 at γ_b cut at 42 digits, and 10 452.45668894…).
- The Lean: the four carried statements are the checker's, and every statement of the first version is unchanged.

Project tools (`GR\project\tools\`, outputs in the work folder):
- `check_words.py`: 0 hits, both on the derivation and on the Lean.
- `check_L.py`: REGION 2, both beside the no-difference sentence; FORMULA 2; OTHER 0 (it was FORMULA 5, OTHER 3 before correction 14).
- `check_numbers.py`: APPROX 1 and CHOICE 5, all on lines of the first version; VALUE 244.
- `check_local_links.py`: 0 problems.

## 6. Found, and said in so many words

1. **4.4997 × 10⁹ is itself rounded upward (physics item 11).** The bound at the photosphere is 4 499 689 547.543…, so 4.499689… × 10⁹. Cut at five significant digits that is **4.4996** × 10⁹; 4.4997 × 10⁹ stands 10 452.45668894… standard uncertainties above the bound. The brief ("They read 4.4997×10⁹") and the check's correction 12 carry the derivation's own slip. I applied the principle that both state ("never rounded upward") and the brief's digit-for-digit check, so the derivation now reads 4.4996 × 10⁹, with a note at the place. 3.2773 × 10¹⁰ is a true cut and stands. Any message or page that shows "4.4997 × 10⁹" (the brief, the controlling session's notes) should read 4.4996 × 10⁹, or 4.49 × 10⁹ at three digits.
2. **The same kind of display, carried (correction 12).** The deriver's scripts print 15 significant digits rounded. Eight lower bounds of sections 4.1 to 4.5 had their last digit rounded upward against the check's 80-digit lower ends, and they are now cut. A ninth, the photosphere box with 64 sub-intervals, has no 80-digit value, so it is cut one digit shorter. The figures "at the lowest sub-interval" inside the check's correction 5 text, and the 0.79462289173354″ and 0.500591631724416″ of correction 4, are kept in the checker's words; their last digit is the deriver's 15-digit rounding, and its direction is not checked here.
3. **"0.500591719160012″ replaces 0.500591631724416″" (the brief).** This is applied as the check's correction 4 words it: over the band the bound is 0.500591719160012″, and the old figure stays, qualified as the sub-interval's.
4. **A slip in correction 3's text, for whoever applies it to REV-16.** Its four edges (753780.9092410 and the others) show 13 significant digits, seven after the point, yet the text says "seven significant digits shown". "Seven decimals shown" would match what is shown. The text is carried word for word, with this note.
5. **Not changed by this round, for the controlling session:** REV-16 line 2057 (the text is ready, section 1 of the derivation); the page's Exports line and the SPEC's next-release list (the text is in section 3 above).
6. **One mention of L left, as in the first version and not among the 14 corrections.** In G-RB4's proof, step 2 (derivation line 111), L names a Lipschitz constant, "Y − u ≤ ε + L(u_* − u)"; `check_L.py` lists it as FORMULA. Correction 14's reason applies to it too (another letter, say Λ′ or c₃). It is left for the controlling session.

**Weakened (physics item 9):** nothing. Corrections 1, 7 and 8 name a condition or an import that a sentence had dropped. Correction 9 widens sentences to what the mathematics carries. The display changes of 6.1 and 6.2 change no bound. **Unreviewed laws and imports the band result rests on:** the hint R, special relativity at a place, Table 3's GE row (P14), the Sun's G𝓜 through INPOP21a (V4), Mercury's a and e through JPL (V9) read as area radii (P13), and Mercury read as a probe about the Sun alone, round and still (B-1). The comparison with the 575.3100″ total also rests on the source's ephemeris (IMPORT, V11). **Alarm:** none.

## 7. For the author

The independent check confirmed the steep-slope result: wherever the published statement was silent, Mercury's orbit alone misses the one fixed number by more than seven billion standard uncertainties, and from γ_e on there are no rulers of the class at all, which the Lean now shows with the three standard axioms only. All fourteen corrections are in and none weakens a result: they name the conditions and imports some sentences had left out (Mercury alone, round and still; the source's other rows; the limits on K; the nominal data; the ephemeris behind the 575.3100″ total), and they print every lower bound cut, so the photosphere's now reads 4.4996 × 10⁹ rather than 4.4997 × 10⁹. The exact new Exports sentence for the next release is in section 3 above, and releasing it is your choice.

## 8. Files

- The derivation: `TR\docs\gr-doc12-real-systems\derive\DERIVE-RB-SLOPE.md` (and `.before_fix`).
- The scratch Lean: `LEAN\patterns_codex2\derive_rb_slope\RbSlope.lean` (and `.before_fix`); compiled copy and output in `LEAN\patterns_codex2\fix_rb_slope\`.
- Work folder `TR\reviews\FIX-DERIVE-RB-SLOPE_work\`: `verify_fix.py`, `verify_fix_output.txt`, `RbSlopeFix_output.txt`, `check_words_output.txt`, `check_L_output.txt`, `check_L_report.md`, `check_numbers_output.txt`, `check_local_links_output.txt`.
