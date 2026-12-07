**State, Sun 6 Dec 2026, 03:31 PST (by `date`): DONE.** FIX-SPIN-BRIDGE.

Read first:
- `RULES\PHYSICS_RULES.md` (rules 7 to 14) and `PROOF_GATE.md` (whole);
- the draft `docs\space-spin\codex_draft\SpinS1.lean` (module note, lines 1100 to 1780, the GAP comments and the axiom list) and `DRAFT_REPLY.md` (whole), with `reviews\FIX-DRAFT-SPACE-SPIN_HANDBACK.md` (whole);
- the check `docs\space-spin\reviews\CHECK-SPIN-BRIDGE.md` (whole) and its `CHECK-SPIN-BRIDGE_work\check_tail.lean` (whole);
- `docs\space-spin\SPEC.md` line 49 (read only).

**Headline.** CB1 to CB9 are applied in the checker's words. CHECK-SPIN-BRIDGE's Lean B3 to B6 is in the draft's section "The bridge", word for word, with its names (27 theorems and lemmas, 7 definitions, 2 instances; only the namespace `SpaceSpin.CheckBridge` is dropped). The corrected file compiles: exit 0, **166 theorems and lemmas, 165 on `propext`, `Classical.choice`, `Quot.sound` only, one on `sorryAx`: GAP 1 (`round_character_spectrum_smooth_exhaustion`), on which nothing else depends.** **GAP 6 is closed:** the Pilot's leaf `round_carrier_closed` is proved (`B5d_round_carrier_closed`), existence on the Pilot's carrier as a type is proved (`B6a_existence`), and the frozen goal on that carrier holds exactly when GAP 1 does (`B6c_goal_iff_gap1`, `B6d_goal_iff_draft_gap`). No carrier change is needed. The bridge's words now carry the sign and the place: at every point of S³, −Δ_K(F ∘ toLp) = negRoundLap F. No statement of the draft changed; nothing is weaker; no STOP.

# FIX-SPIN-BRIDGE: CHECK-SPIN-BRIDGE's corrections applied to `space-spin`'s Lean draft

T = `TR\`. Lean folder: `LEAN\patterns_codex2\fix_spin_bridge\` (new). Work folder: `T\reviews\FIX-SPIN-BRIDGE_work\` (new).
- Never `lake build`. Nothing written in `patterns`, `patterns_codex` or `gemini`. The SPEC was not edited.
- No Downloads folder was opened or listed. No search ran from `HOME` or a drive root.

## 0. Backups and hashes

| File | sha256 |
|---|---|
| `docs\space-spin\codex_draft\SpinS1.lean.before_bridgefix` | `3f4e26813f98ae20d2a88d0925890de36f4a71a43fbde3e5ebed8ed52081adac` (= the file the check read) |
| `docs\space-spin\codex_draft\DRAFT_REPLY.md.before_bridgefix` | `9893881b16f015e924e78d7858781e50940707ee7d62d7250e89948a8c482f71` |
| `reviews\FIX-DRAFT-SPACE-SPIN_HANDBACK.md.before_bridgefix` | `1c88a755a67d49140fd442c231e5380a0454f7150f29e8da99bce1bd3eabfe8d` |
| `SpinS1.lean` (corrected; 3,103 lines) | `87859825b53a0c8697fdacc08f362049d12e3465dc2072bea1544e6711e1604d` |
| `DRAFT_REPLY.md` (corrected; 339 lines) | `f4ed6b9a61727436a0d70131e1c234f3c7ca271f5af22a42b811acf278484ea6` |
| `check_tail.lean` (the checker's Lean, source of the carried code) | `d1beda007119d193766251adcebd0b7a98bdac08d612522db73da91883fc10e0` |

The T `.lean` file is byte-identical to the compiled copy `fix_spin_bridge\SpinS1.lean` (`cmp`). The reply's §5 block is the final run's output byte for byte (`splice_reply.py` checks it). Full diffs: `FIX-SPIN-BRIDGE_work\SpinS1.lean.diff`, `DRAFT_REPLY.md.diff`, `FIX-DRAFT-SPACE-SPIN_HANDBACK.md.diff`.

## 1. Each correction and its place

Line numbers are those of the corrected `SpinS1.lean` and `DRAFT_REPLY.md`.

| Id | Place in the Lean | Place in the reply | Other place | Applied |
|---|---|---|---|---|
| CB1 (sign and place of the bridge) | module note 46 to 52; `roundLaplacian` docstring 212 to 214; section note 1309 to 1328; bridge docstring 1502 to 1503 | §1 line 19; §2 row of `round_character_spectrum_poly` (55); row of the bridge (70); §4 G2 (145) | FIX-DRAFT hand-back: headline and §9 | The checker's new words: "at every point of the three-sphere, the draft's `Δ_K` is minus the Pilot's operator (`−Δ_K = negRoundLap`)"; "On that carrier, at every point of `S³`, `−Δ_K` is the Pilot's operator"; "at every point of `S³`, it is minus the Pilot's operator"; "so `−Δ_K` is the Pilot's operator there, at every point of the three-sphere"; "−Δ_K and negRoundLap are proved equal at every point of `S³`, where the eigen-equations are read"; "whose negative the bridge proves equal to the Pilot's operator at every point of `S³` on the goal's own carrier"; "`−Δ_K` and the Pilot's `negRoundLap` are proved equal on the Pilot's carrier at every point of `S³` (C2)"; hand-back: "−Δ_K is the Pilot's `negRoundLap` at every point of S³" and "is proved in Lean to be minus the operator the frozen spectrum goal is written on, at every point of the sphere". The Lean statement was right and is unchanged. |
| The S³ hypothesis of the ambient identity (brief) | module note 43 to 44; section note 1315 to 1316; `roundLaplacian_eq_ambient` docstring 1449 to 1452 | §1 line 19; §2 row of `roundLaplacian_eq_ambient` | — | "The hypothesis `S3 z` is needed: the identity holds on `S³` and fails off it (R1 of CHECK-SPIN-BRIDGE, at 50 digits; off `S³` the form `|w|²Δ_{ℝ⁴}F − D²F(w)(w, w) − 3 DF(w) w` holds there, not a Lean statement)." The 3 is named as produced by the mathematics (the frame vectors of S³ ⊂ ℝ⁴). |
| CB2 (a) | `pilot_leftTurn_eigen` docstring 1656 | §2 row (status "Instance of `leftTurn_eigen` (this file)") | — | The docstring begins "Instance of `leftTurn_eigen` (this file)." |
| CB2 (b) | the same docstring; section note 1322 to 1323 | §2 row of `pilot_leftTurn_eigen` | FIX-DRAFT hand-back §2 | "every turn carries every eigenfunction of the Pilot's operator to an eigenfunction of Δ_K on S³ with the same λ". |
| CB2 (c), the stronger form | 1670 to 1735: `leftTurnE`, `act_contDiff`, `act_smul`, `act_ne_zero`, **`B3a_turn_in_carrier`**, **`B3b_pilot_turn_eigen`** | §2 new row; Narrowed item 6 | — | Carried word for word (section 2 below). The turn result now holds on the Pilot's carrier in the Pilot's form. |
| CB3 (GAP 6 not open) | module note 98 to 103 (G8), 105 to 123 (GAPs); GAP 1 docstring 1166 to 1168; `round_character_spectrum_poly` docstring 1301 to 1303; section note 1324 to 1326; `PilotSmoothExhaustion` docstring 1746 to 1748; `smoothExhaustion_iff_pilot` docstring 1828 to 1829; **the B4 to B6 block 1833 to 2195**; the GAP 6 comment, now "CLOSED", 2923 to 2934; `#print axioms` 3036 to 3068 | §2 four new rows; §3 GAP 1, the "Closed: GAP 6" paragraph (137), the last line of §3; §4 G8 | FIX-DRAFT hand-back §2 and §4 item 6 | The checker's text, word for word, everywhere GAP 6 stood: "The frozen goal on the Pilot's carrier as a type is GAP 1 and nothing else. `round_carrier_closed` is proved (B5d of CHECK-SPIN-BRIDGE). Existence on that carrier as a type is proved (B6a). `round_character_spectrum_goal PCar PL ↔ PilotSmoothExhaustion ↔ SmoothExhaustion` (B6c, B6d). At the origin, Mathlib's Laplacian within `{y ≠ 0}` is its Laplacian (B5a), and it is 0 there on every degree-zero function (B5b)." The `PilotSmoothExhaustion` docstring adds: "By `B6c` it is also the leaf `rcs_exhaustion` on the carrier type, the origin included." G8 updated (section 3). |
| CB4 (the "nearest" sentence) | inside the closed GAP 6 comment, 2932 to 2934 | §3, the hunt paragraph (128) | FIX-DRAFT hand-back §4, the hunt | "from Mathlib's `ContinuousLinearEquiv.iteratedFDerivWithin_comp_right` (`Mathlib/Analysis/Calculus/ContDiff/Basic.lean` line 430), which needs no smoothness, with the Laplacian's formula in any orthonormal basis (B4a of CHECK-SPIN-BRIDGE)". The old "not in Mathlib (nearest: `ContinuousLinearMap.iteratedFDeriv_comp_right` … line 455 …)" is gone from both files. |
| CB5 | — | §4 G2 (145): the Pilot's own `def` is unchanged, for its root's writer | FIX-DRAFT hand-back §8 | "Proved by CHECK-SPIN-BRIDGE (B4, B5, about 200 lines with docstrings, three standard axioms); no carrier change is needed (B6c)." The Pilot root was not touched. |
| CB6 | `radial_derivs_zero` docstring 1467 to 1469 | §2 row of `radial_derivs_zero` | — | "unchanged along the ray through `x` (`F (t • x) = F x` for every `t > 0`)". |
| CB7 (the C11-5 clause) | — | — | not applied (the SPEC) | The corrected clause is in section 5 below, for the next consistency pass. |
| CB8 | — | Narrowed item 6 (160) | FIX-DRAFT hand-back §5 item 6 | "the type-level goal on the Pilot's carrier is GAP 1 (B6c, B6d); the narrowing on that carrier is lifted except for GAP 1 itself", with the class of the carried results per the check's §9 (exact for `negRoundLap_eigen_iff`, existence and exhaustion; `pilot_leftTurn_eigen` on S³, its Pilot form now carried). |
| CB9 | — | §3, the hunt paragraph | FIX-DRAFT hand-back §4 | "GAP 6 is closed by CHECK-SPIN-BRIDGE (B5d, B6); GAP 1 has no candidate." |

The FIX-DRAFT hand-back carries a dated note at its top naming these corrections; its old text is in its `.before_bridgefix`. The reply also says, in §1 and §3, that the sign agrees with the eigenvalue ℓ(ℓ + 2) ≥ 0 (R3 of the check), that "Gaps 2 to 5" (not 6) are comments, and that the Narrowed item 1 narrowing has GAP 1 as its only reason.

## 2. The Lean carried in (B3 to B6 of CHECK-SPIN-BRIDGE)

- **Where.** B3 directly after `pilot_leftTurn_eigen` (its subject). B4 to B6 after `smoothExhaustion_iff_pilot`, before `end Bridge` (B6c and B6d need `PilotSmoothExhaustion` and `smoothExhaustion_iff_pilot`). Both blocks sit in `namespace SpaceSpin`, inside the section `Bridge` (which opens `Filter Topology Laplacian`, as the checker's tail did).
- **Words.** `carry_check.py` splits `check_tail.lean` into its blocks and finds each declaration block byte for byte in the corrected draft: **36 of 36 carried word for word** (27 theorems and lemmas, 7 definitions, 2 instances), **0 missing or changed**. Only the section headers were set to the draft's levels, with the source named.
- **Names kept:** `B3a_turn_in_carrier`, `B3b_pilot_turn_eigen`, `B4a_laplacianWithin_rot`, `B4b_negRoundLap_char`, `B4c_negRoundLap_degree_zero`, `B4d_negRoundLap_smooth`, `B4e_round_carrier_closed_iff_origin`, `B5a_laplacianWithin_punctured`, `B5b_laplacian_zero_of_degree_zero`, `B5c_negRoundLap_zero`, `B5d_round_carrier_closed`, `B6a_existence`, `B6b_exhaustion`, `B6c_goal_iff_gap1`, `B6d_goal_iff_draft_gap`, and the helpers `leftTurnE`, `act_contDiff`, `act_smul`, `act_ne_zero`, `rotE`, `rotE_apply`, `fderivWithin_punctured`, `twoE`, `PCar` (with `PCar.zero_val`, `PCar.smul_val`, `PCar.mk`, `PCar.mk_val`, `PCar.ext'` and the instances `Zero`, `SMul ℝ`), `PL`, `zeroAt0`, `zeroAt0_mem`, `negRoundLap_congr_off`, `char_zero_of_origin`. No name clashed with the draft's.
- **Not carried: B0, B1, B2.** B1 restates K1 = `full_turn_sign_character` by one call, B2 restates K3 by one call of `constant_test`, and B0 is `SmoothExhaustion = type_of% @round_character_spectrum_smooth_exhaustion := rfl`. Each repeats a draft statement (G2, G7); no correction asks for them. B0 was rechecked in the scratch file (section 3): it compiles.
- **Statements of the draft:** `carry_check.py` compares old and new with comments and docstrings dropped: 0 removed, 0 changed, 34 named declarations added (the 27 and 7 above; the 2 instances are the only other addition).

## 3. Theorem numbers and axioms

- **Compile.** `lake env lean fix_spin_bridge/SpinS1.lean`, run from `LEAN\patterns_codex2\`. Final run 03:29:39 to 03:29:53 PST: **exit 0**. The one diagnostic besides the axiom lines is `1169:8: warning: declaration uses 'sorry'` (`run_final.txt`). Two earlier runs of the same copy (03:24:28, 03:26:01) also exited 0; the last two edits were comment-only.
- **`#print axioms` on every theorem and lemma: 166 lines.** The printed names equal the declared names, in order (`audit_run.py`, `audit_output.txt`).
  - 165 print `[propext, Classical.choice, Quot.sound]`, the 27 carried among them.
  - `round_character_spectrum_smooth_exhaustion` (GAP 1, line 1169) prints `[propext, sorryAx, Classical.choice, Quot.sound]`.
  - `#print axioms` is transitive, so nothing proved depends on GAP 1. **Only the GAP 1 theorem uses `sorryAx`.**
- **The carried definitions and instances** (`leftTurnE`, `rotE`, `twoE`, `PCar`, `PCar.mk`, `PL`, `zeroAt0`, `instZeroPCar`, `instSMulRealPCar`) print the three standard axioms (`defs_run.txt`, from the scratch `fix_spin_bridge\SpinS1Defs.lean` = the copy before the two comment-only edits plus these lines and B0's `rfl`; exit 0).
- **The code.** One `sorry`. No `axiom`, `admit`, `native_decide`, `implemented_by`, `opaque` or `unsafe`.
- **Gate numbers (G8) added by this round: 27 theorems and lemmas, all general in the sense of the number test (N = 27, S = 0, W = 0, T = 0).**
  - **7 general statements:** `B3a_turn_in_carrier`, `B4a_laplacianWithin_rot`, `B4b_negRoundLap_char`, `B5a_laplacianWithin_punctured`, `B5b_laplacian_zero_of_degree_zero`, `B5d_round_carrier_closed`, `B6c_goal_iff_gap1` (the checker's six of CB3, and B3a).
  - **1 instance with no chosen number:** `B3b_pilot_turn_eigen` (of `leftTurn_eigen`, in the Pilot's form).
  - **1 equivalence:** `B6d_goal_iff_draft_gap` (`B6c_goal_iff_gap1` with `smoothExhaustion_iff_pilot`).
  - **18 steps inside proofs:** the rest, `B6a_existence` and `B6b_exhaustion` among them (the two leaves on the carrier type, steps of B6c, as CB3 lists them).
  - The `2` of `twoE` and the `π/k` of `char_zero_of_origin` sit inside proofs; no carried statement has a chosen number. G4: the origin is the origin of the chart ℂ² ⊃ S³, not a place in M³, and B6 shows that the statement does not depend on it.
  - The draft's totals: 166 theorems and lemmas; W = 2 (`doublet_test`, `constant_test`) and S = 2 (`axial_projection`, `axial_weight_range`) unchanged, each waiting for the author by name; T = 0; GAPs: one Lean `sorry` (GAP 1) and four comments (GAPs 2 to 5).
- **Other Lean runs.** At the start of each of my runs, another session's `lake.exe` and `lean.exe` were alive (other folders; not started by me). My runs were not affected (exit 0 each time, 13 to 18 seconds). The scratch run was first started from the folder `fix_spin_bridge` instead of `patterns_codex2`; that call wrote only its own output file, which the call from `patterns_codex2` then replaced.

## 4. The GAP list

1. **GAP 1, S1 (ii), exhaustion on smooth functions** (`round_character_spectrum_smooth_exhaustion`, the one `sorry`). For every k ∈ ℤ, every real λ and every C^∞ F on ℝ⁴ of character k, nonzero somewhere on S³, with −Δ_K F = λF on S³: λ = ℓ(ℓ + 2), ℓ = |k| + 2h for some h. Proved on the polynomial functions. **At full strength: the frozen goal `round_character_spectrum_goal` on the Pilot's carrier, as a type, holds exactly when GAP 1 does** (`B6c_goal_iff_gap1`: goal ↔ `PilotSmoothExhaustion`; `B6d_goal_iff_draft_gap`: goal ↔ `SmoothExhaustion`, the `sorry`'s own statement). Missing: μ with Green's identity; density of the polynomials in L²(S³, μ); piece (3), pure algebra from `lapT_degree_drop`. No candidate (the check's hunt and the previous one).
2. **GAP 2, S1 (iii), the identification.** Unchanged.
3. **GAP 3, S1 (iv), completeness.** Unchanged.
4. **GAP 4, S1 (v), the rest.** Unchanged.
5. **GAP 5, S2 (i), (ii) for the whole wave Φ,** on S-POS (OPL-0179, UNTRACED). Unchanged; CANDIDATE `ObjectGeometry.modal_energy_sum`.
6. **GAP 6: CLOSED.** The frozen goal on the Pilot's carrier as a type is GAP 1 and nothing else (B5d, B6a, B6c, B6d, carried). No change of carrier is needed.

## 5. The C11-5 clause, for the next consistency pass (CB7; not applied)

`docs\space-spin\SPEC.md` line 49, card S1, the parenthesis after "Laplace–Beltrami operator Δ_K". Three replacements, in the checker's words:

1. Old: "is joined to it by C2 of CHECK-DRAFT-SPACE-SPIN". New: "is proved equal to minus it at every point of S³ on that carrier, −Δ_K(F ∘ toLp) = negRoundLap F (`SpaceSpin.roundLaplacian_eq_negRoundLap`; C2 of CHECK-DRAFT-SPACE-SPIN; FIX-DRAFT-SPACE-SPIN; checked by CHECK-SPIN-BRIDGE)".
2. Old: "with the open leaf `round_carrier_closed`". New: "with the leaf `round_carrier_closed` (proved, B5d of CHECK-SPIN-BRIDGE, carried into the draft)". (Its Lean name in the draft: `SpaceSpin.B5d_round_carrier_closed`. This replacement's condition, "once CB3 is carried into the draft", is now met.)
3. Old: "Code: (1) GAP: Δ_K". New: "Code: (1) Δ_K: `SpaceSpin.roundLaplacian`, with −Δ_K = `negRoundLap` on S³ (`roundLaplacian_eq_negRoundLap`)".

The parenthesis then reads, whole:

> "(the frozen goal's carrier and operator are on file: `Pilot.MF.Carrier.SmoothRightChar`, `negRoundLap`, built from Mathlib's Euclidean Laplacian, with the leaf `round_carrier_closed` (proved, B5d of CHECK-SPIN-BRIDGE, carried into the draft); the draft's great-circle Δ_K is proved equal to minus it at every point of S³ on that carrier, −Δ_K(F ∘ toLp) = negRoundLap F (`SpaceSpin.roundLaplacian_eq_negRoundLap`; C2 of CHECK-DRAFT-SPACE-SPIN; FIX-DRAFT-SPACE-SPIN; checked by CHECK-SPIN-BRIDGE))"

Why (the check's words): G2, one holder; a statement's words neither wider nor narrower than its carrier.

## 6. Premises, laws, rule 8, no watering down

- **Premises.** No premise is added. The carried Lean uses Mathlib, the Pilot's definitions and the draft only: pure mathematics, DERIVED. The Form (GEO-S-1, A1) stays UNTRACED. No conservation axiom (A3.1 to A3.4) is used.
- **Law list:** none new. The unreviewed laws and imports of the draft are unchanged and none is used by the carried proofs: the Form, the spin Form's premise A3, S-POS and M1 (UNTRACED), and the variation (IMPORT).
- **PHYSICS_RULES item 8.** No premise of general relativity is touched, and the first paper appears nowhere. Agreement of the spectrum with the representation theory of SU(2) is not a result (CHECK-DRAFT-SPACE-SPIN §8 stands).
- **Rule 9. Weakened: nothing.** No statement changed (section 2). CB1, CB2 (a, b) and CB6 bring words to their Lean statements, which were already right. CB2 (c), CB3, CB5, CB8 and CB9 make the result stronger: a GAP called open is closed, a narrowing is lifted, and the turn result now holds in the Pilot's form.
- **Rule 10.** Nothing is imposed; where a derivation stops (GAPs 1 to 5), the text says what is not yet understood. **Rule 11.** Every value is exact; the only numbers quoted are the check's (50 digits, its R1).
- **Words.** A scan of the text added to the three files finds none of the task's list. The scan of the whole Lean prose (`audit_output.txt`) has two older hits, earlier text that names mathematics (kept under N5 of FIX-DRAFT-SPACE-SPIN).

## 7. For the project manager

- **SERIES-ALIGN-12 or later:** the C11-5 clause of section 5.
- **The Pilot's leaf `round_carrier_closed`:** proved in the draft. The Pilot's own `def` in `patterns` is unchanged; whether it gets the proof or a pointer is for the writer of that root (CB5).
- **Choices made** (none weakens anything):
  - B0, B1 and B2 not carried (section 2).
  - The FIX-DRAFT-SPACE-SPIN hand-back was corrected in place (headline, §2, §4, §5 item 6, §6, §8, §9), because the check names its places; it carries a dated note, and its old text is `.before_bridgefix`.
  - B3 placed after `pilot_leftTurn_eigen`, B4 to B6 after `smoothExhaustion_iff_pilot`.
- **What stays open:** GAP 1, and with it the frozen goal on its own carrier; GAPs 2 to 5.
- **Waiting for the author by name (unchanged):** `doublet_test` and `constant_test` (W); `axial_projection` and `axial_weight_range` (S).
- **Files.** `LEAN\patterns_codex2\fix_spin_bridge\`: `SpinS1.lean` (= T's), `SpinS1.orig.lean` (the file before this round), `SpinS1Defs.lean` (scratch), `run1.txt`, `run_final.txt`, `defs_run.txt`, `audit_output.txt`. `T\reviews\FIX-SPIN-BRIDGE_work\`: the three diffs, `run_final.txt`, `defs_run.txt`, `audit_output.txt`, `carry_check_output.txt`, and the scripts `audit_run.py` (copied from FIX-DRAFT-SPACE-SPIN), `carry_check.py`, `splice_reply.py`.

## 8. For the author

The spin space's frozen spectrum goal now waits on one statement only: that a smooth wave of winding k has no eigenvalue other than ℓ(ℓ + 2); the open question about the centre point of ℂ² is settled in Lean and adds nothing. The draft's round Laplacian is proved in Lean to be minus the goal's operator at every point of the sphere, the usual sign that makes the eigenvalues ℓ(ℓ + 2) zero or positive.
