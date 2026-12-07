**State (Sun 6 Dec 2026, 21:53 to 22:07 PST, by `date`; FIX-HOLD-A, Claude, Opus): DONE.** THEORY_COMMON read (and its read-first list; GR_PROMPT.md read: R585 uses A3.2 and `moving_observer_reads`, R592 A3.1 to A3.3). DONE: CHECK-HOLD-A's fifteen corrections applied to R554, R581, R585, R592 and their four cards, in the check's words, each marked [Fix R5xx-n] where the check places it, except R554-3 (its places are a page part and the Lean draft's docstrings: listed below, not edited); its three narrowings N1 to N3 applied where it places them, none added; a section "Corrections applied" in each derivation (R554 §12; R581, R585, R592 §10), in the form of DERIVE-COLOUR-OC-COMPUTE §12; each state line CHECKED AND FIXED; each card's gate line "re-gate: GO (CHECK-HOLD-A)"; the two `sorry` statements of R585 taken from the checker's scratch and compiled again; the four derivation scripts and the check's four scripts run again (all exit 0; every output byte-identical to the stored one except r554's run-time line); `check_words.py` clean on the eight changed files. NEXT: the gate run again on the four cards; R554-3's places to the page pass and the Lean fix round; the Lean statement of `turn_law` into the R585 card. Not done, by the brief: no registry, FROZEN.json, register, page or root file edited; no `lake build`; no sub-agent, no Codex. Read about 300 KB, most of it the check, the four derivations, the four cards, the checker's Lean and the model sections.

# FIX-HOLD-A: hand-back

## Files

- Changed: `docs\attr-exclusion\derive\DERIVE-EXC-THIRD-CENTRE.md`, `docs\attr-handedness\derive\DERIVE-MIRROR-LIFT.md`, `docs\attr-magnetism\derive\DERIVE-REST-AXES.md`, `docs\attr-magnetism\derive\DERIVE-ORBITAL-SLOPE.md`; `proof_cards\R554_exc_third_centre.md`, `R581_mirror_lift.md`, `R585_rest_axes_transport.md`, `R592_orbital_slope.md`.
- Copies before the fix, beside each: `<name>.before_fix.md` (eight), made before any change (21:55:48 PST). sha256 before: DERIVE-EXC-THIRD-CENTRE `2e5dcf59…8893`, DERIVE-MIRROR-LIFT `78469342…c5da`, DERIVE-REST-AXES `3e68370e…ab28`, DERIVE-ORBITAL-SLOPE `201cf38c…8f1b`; cards R554 `964cfb21…65d1`, R581 `5e81227a…7659`, R585 `bd2fe09b…719e`, R592 `1a54012d…55d3`. After: see the last section.
- Written new: the Lean in `LEAN\patterns_codex2\fix_hold_a\` (`FixR554.lean` to `FixR592.lean`, each the checker's file with only the namespace and one header line changed, checked by diff; `run.sh`, `runs.txt`, each `_compile_output.txt`); the script runs in `reviews\FIX-HOLD-A_work\` (byte-identical copies of the eight scripts, run there so that no stored output and nothing of the check's folder is rewritten; their `_output.txt`, `_stdout.txt`, `runs.txt`). The derivation scripts and their stored outputs are unchanged.

## Per derivation

**R554** (R554-1, R554-2, R554-4, R554-5 applied; R554-3 listed). R554-1 the true form in §7 rows 1 and 2 ("of which two have degrees that differ by at most 2j"; "two of whose degrees differ"); R554-2 §6 step 3 (the second interval condition; completeness); R554-4 §0 item 4 and §7 (the two readings: "read for some second family it is true, and weaker than TC-3"); R554-5 §8 (narrowing N1). Card: gate line only (statement unchanged).

**R581** (R581-1 to R581-3). R581-1 §4 "The step to the claim" (the turn by g₀; completeness); R581-2 §7 and the card's Gap line (the route through `LinearIsometryEquiv.reflections_generate_dim`, size S to M); R581-3 §7 and the card (Mathlib holds the generation by reflections). No narrowing.

**R585** (R585-1 to R585-5; §3.9). R585-1 §2's sentence, the premise row COMPAT-P (UNTRACED), the law list, the card's input line; R585-2 §7 item 2; R585-3 §8 (narrowing N3, with R585-1, R585-2); R585-4 §0 and §4 TA-4 (review pending; U stays dX/dτ); R585-5 row k (the SPEC's restatement UNTRACED beside the author's words HINT). §3.9: the card's Root line records the checker's proofs of `rest_axes_transport` and `spin_transport_kept`, compiled again.

**R592** (R592-1, R592-2). R592-1 the naming of E (title, §0 OS-1's line and "The factor" with the sentence on H/C², §8, "For the author" item 1, the card's output); R592-2 §8 (narrowing N2).

## The narrowings (physics item 9: what, where, why), each in the check's words; none of my own

1. **N1 (R554-5).** What: the sentence that the sector of a pair bound about a centre "comes from the kind's exchange sign … and the anchor's OBSERVED sign of the change". Where: DERIVE-EXC-THIRD-CENTRE §8. Why: the anchor carries only the sign of the change of the one-in-each-port reading for free pairs at a two-port mixer; under the mixture reading it bounds the share on one side of ½, reads no pure sector and no bound pair; §9 calls the selection not yet understood. Premise of general relativity assumed: none. TC-1 to TC-3 keep full strength.
2. **N2 (R592-2).** What: where OS-1 goes against established physics, and the item on general relativity. Where: DERIVE-ORBITAL-SLOPE §8. Why: established relativity's own moment of a moving point charge equals OS-1 at every speed; the difference is only against the slow-motion statement; with one clock rate over the laboratory no premise of general relativity is tested. Premise assumed: none. OS-1 and both factors keep full strength.
3. **N3 (R585-3, with R585-1, R585-2).** What: "nothing in TA-1 to TA-5 rests on" the Levi-Civita premise; the a2 clause read without a label on compatibility. Where: DERIVE-REST-AXES §2, §7, §8; the card's input line. Why: TA-1 to TA-3 rest on compatibility (∇g = 0), half of that premise; the direct comparison in one observer's units breaks the relations (B3); nothing on file derives that the theory's readings are compared compatibly where clock rates and rulers vary. TA-0 to TA-5 as mathematics keep full strength; the flat clauses (i), (ii) and the planar rates do not depend on COMPAT-P.

## Placements to know (my reading, said in each "Corrections applied")

- **R554-4:** in §0 the clause goes after the parenthesis of counterexamples that belongs to "is false when it is read for every second family"; in §7 those words do not stand, the same content stands as "The universal reading is false …", and the clause ends that sentence.
- **R592-1:** the old naming did not stand in §0 OS-1's line nor in the card's output; the check's naming is added at each (after "γ E*"; after "every speed below C"). In §0 "The factor" it stood in other words and is replaced.
- **R585-4:** the check's parenthesis is added beside the item's own "(… PROVED, REVIEW PENDING)", which is kept.
- **R581-3:** in §7 the clause follows the parenthesis "(the gap R575 names for the larger group)" that belongs to the kept words.
- **`turn_law`:** the check's re-gate says "GO once its Lean statement is written into the card"; it gives no statement, so none is written.

## For the page pass and the Lean fix round (R554-3; NOT edited)

- Named by the check: `docs\attr-exclusion\parts\p07_s5.html` line 31; `docs\attr-exclusion\codex_draft\AttrExclusion.lean` docstrings at lines 374 to 375 and 977 to 978. New words in each: "two orbital families about a third centre whose degrees differ by at most 2j, with invariants in both sectors".
- Found by search, not named by the check: `attr-exclusion.html` line 759 and `renders\dark_s5.html`, `renders\light_s5.html` line 236 (the same row); `codex_draft\CODEX_REPLY.md` lines 458, 1061 (copies of the docstrings); `OPEN_PROOFS.json` line 75, `SPEC.md` line 38, the page's 2.3 (`parts\p04_s2.html` line 7) (all in §7's table); `parts\p05_s3.html` line 59 and `parts\p09_s7.html` line 36 ("a third centre" opening both sectors, false for one family); `parts\p05_s3.html` line 57 and `parts\p09_s7.html` line 152 (the class named, no sign claimed).

## Left as written (places the check does not name; each listed in its derivation's section, with candidates for the next check)

R554: the card's "Claim carried" line (the old condition wording) and Anchor line (the sign "selects a sector"); "For the author" item 1. R581: §0 item "Then" and the card's step 6 (the lift only, not the turn by g₀); the hand-back of HOLD-DERIVE-A "For Codex" item 2. R585: §0's "What is new", §2's "That class is the a2 clause's …", §4 "Where clock rates differ", §6 row 1, the card's Gate verdict text (each the a2 reading without COMPAT-P); the card's input line on TA-4; §7 item 1 ("msg_694, HINT"); §4 "Scratch Lean", §9's chance, the card's step 3 and Mathlib line (`Matrix.trace_mul_comm` against the checker's `flow_zero`). R592: §3's A3.3 sentence, §4 "The factor", §5 A5, §6's table ("the moving amount"); HOLD-DERIVE-A's hand-back (R592 row, item 4, section 6).

## Lean: the cards' statements compiled again (`lake env lean` from `LEAN\patterns`; no `lake build`)

- `FixR554.lean` (21:57:44 to 21:57:53 PST): exit 0, no `sorry`, no warning. `exc_third_centre`: for every group G, representations ρE, ρW, equivariant ιa, ιb with πa ιa = id, πa ιb = 0, πb ιb = id, invariant u ≠ 0 with comm u = ε • u: for s = ±1, `map ιa ιb u + s • map ιb ιa u` is nonzero, invariant, with comm-eigenvalue s·ε. Axioms `propext`, `Classical.choice`, `Quot.sound` (also `exc_equal_degree`).
- `FixR581.lean` (21:57:54 to 21:58:02 PST): exit 0, no `sorry`, no warning. The card's eight: `mirror_lift_group` (ML-1, ML-2) on `propext`; `winding_kept` (ML-4) on none; `sq_eq_one_iff_of_det_one` (ML-3), `bloch_su2`, `rot_det`, `bloch_phase`, `mirror_reading`, `mirror_reading_O3` (ML-5, with `hcov`) on the three standard; the checker's `half_turn_reverses` on the three standard; `reflections_generate_dim` found.
- `FixR585.lean` (21:58:03 to 21:58:11 PST): exit 0, no `sorry`, no error, nine linter warnings (as the checker's log). `rest_axes_transport` (for every n, m, open preconnected I, symmetric g, Γ with g′ = Γᵀg + gΓ, U with g(U,U) = −C², the transport of e: Ω skew on I ⟺ g(U, eᵢ) = 0 and g(eᵢ, eⱼ) = δᵢⱼ on I, given them at τ₀) and `spin_transport_kept` (F g-skew, every κ: g(s, U) = 0, g(s, s) = 1 on I, given them at τ₀): PROVED, on `propext`, `Classical.choice`, `Quot.sound` only.
- `FixR592.lean` (22:06:15 to 22:06:23 PST, after waiting for a gap in another agent's Lean runs): exit 0, no `sorry`, no warning. `orbital_slope`: for every C > 0, E* > 0, q, W0, X, O, p, B, δ, with E = √(E*² + C² π·π), V = (C²/E) π, π = p − (q/2) B × (X − O): `HasDerivAt (fun t => √(E*² + C² π(B + tδ)·π(B + tδ)) + W0) (−(q/2) δ·((X − O) × V)) 0`, `V·V < C²`, `π = (E/C²) V`, `E √(1 − V·V/C²) = E*`. Axioms `propext`, `Classical.choice`, `Quot.sound`.

## Scripts (copies byte-identical to the originals, run in `reviews\FIX-HOLD-A_work\`, 21:59:13 to 22:02:31 PST)

Derivations: `third_centre_checks.py`, `mirror_lift_checks.py`, `rest_axes_checks.py`, `orbital_slope_checks.py`: exit 0, every line as derived, outputs byte-identical to the stored ones. The check's: `r554_third_centre_check.py` exit 0 (260 and 3952 cases, 0 disagreements; output equal to the check's but for the run-time line, 21.1 s there, 20.5 s here); `r581_mirror_lift_check.py`, `r585_rest_axes_check.py`, `r592_orbital_slope_check.py` exit 0, outputs byte-identical to the check's.

## Unreviewed laws and imports the results rest on

R554: EX-P05, M1 (UNTRACED); no IMPORT. R581: P13 (a) to (c), P4 (UNTRACED); no IMPORT. R585: P8, T1, P7 (instance), S-I through row 50, and now COMPAT-P (UNTRACED) for the a2 clause; no IMPORT. R592: P7, IP3, BIND (UNTRACED); ACTION (IMPORT). Nothing of the first paper.

## For the author

The check sends its three narrowings to you (its section 7 and "For the author" 2 to 4); they are applied, in its words, and listed above (N1, N2, N3). Nothing is asked.

## For Codex

None.

## Hashes after the fix (sha256, 22:06 PST)

DERIVE-EXC-THIRD-CENTRE `f9dc19bc…77aa`; DERIVE-MIRROR-LIFT `3b851fc1…c2ed`; DERIVE-REST-AXES `d012b91f…a714`; DERIVE-ORBITAL-SLOPE `44cb3d5e…a6ee`; cards R554 `d5d36d4a…acab`, R581 `0e281234…69fe`, R585 `1e00db84…1b57`, R592 `1d70189d…e4c4`. Lean: FixR554 `a2089b66…bc1d`, FixR581 `a33b5914…6dec`, FixR585 `806aacf2…31da`, FixR592 `73522498…dab5`. `check_words.py` on the eight files and this hand-back: 0 in our own sentences, 0 in Lean names; 2 in the author's quoted words (DERIVE-REST-AXES, msg_694, brought in by R585-5).

## Tokens

About 190 000 (an estimate: no meter is available to this agent).
