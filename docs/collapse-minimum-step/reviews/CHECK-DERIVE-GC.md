# CHECK-DERIVE-GC · the one independent check of DERIVE-GC (`collapse-minimum-step` a2: GC-1 to GC-4, the class of GC-2, the instances on file, the page's two wider sentences)

**State: DONE.** Sunday 6 December 2026, 04:28 to 04:58 PST (by `date`). Template T2 of `specs\THEORY_STEP_BRIEFS.md` with the eight points of template T1 of `..\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, and the standing additions (unfounded objections; no sub-agents: none spawned). PROOF_GATE read whole; THEORY_COMMON read (sections 3 to 8 whole, 0 to 2a by headings and by search); GR_PROMPT.md not opened: nothing in DERIVE-GC converts a reading between observers and no mathematics of general relativity is a premise (checked statement by statement). I did not write the derivation. **Verdicts: 54 rows; 40 AGREE, 14 AGREE AFTER CORRECTION, 0 DOES NOT AGREE. Corrections: 13** (section 9), none of them weakening: three make a "needed" or "least step" sentence exact, the rest add what the check found (a class outside K with A8, Lean for two by-hand items, a G2 sibling on file). Next: the controller applies the corrections to DERIVE-GC (one round), then the freeze (T3) of c4, c4b, c6, c7.

**Read** (about 3 000 lines): `PROOF_GATE.md` whole; T2 and T1 templates; `SERIES_WAVE_1_MESSAGES.md` (COMMON, the standing additions); `derive\DERIVE-GC.md` whole; `DeriveGC.lean` whole (1 397 lines); `SPEC.md` 3.5, the cards, the gate table, list (a); `object-granularity\SPEC.md` 3.5 with its gate line, 3.7, 3.8; `LeastStep.lean` whole; `Pairing.lean` 1 to 318; `InsideSource.lean` 170 to 244; `LEAST_STEP_v0.1.md` sections 4 and 5; the published page (5.2, 5.8 to 5.9, 6.1 to 6.4, 8) and README line 51; DERIVE-TICK and DERIVE-ISPEED by search (top frequency, discrete spectra, lines 79 to 111); `InternalWaveSpeed\Dispersion.lean` 1 to 75; `CheckTick.lean` (`class_floor_strict`); `CheckGrain.lean` and `DeriveTick.lean` by script (the copies). Not opened: the first paper, any Downloads folder.

---

## 1. The premises, audited before any recomputation

- **Labels.** The premise table (P1 to P21) labels every premise; I found no premise in use that is missing from it. A3, A4, A6, A7, A8, CB-INSIDE, SUCC-OPT are UNTRACED and enter as hypotheses only; NEAREST (the author's AXIOM) is the subject of GC-2 and GC-3 and a premise of none; C is IMPORT (P11) and enters only d and CB-INSIDE. No use of conservation is made, so none of A3.1 to A3.4 is named, and none needs to be.
- **What comes in silently** (T1 point 1): no single number carried from one observer to another (every statement quantifies the observer's own C, s, E_cap, η_max); no zero divergence; no description of a region by general relativity; no straightest paths; no delay ("at once" is not touched); no place singled out (L appears only as the page's interval length, written w, beside the statement that there is no difference between inside and outside L); no older document as a source: the published page and LEAST_STEP v0.1 are the objects whose sentences are tested, not carriers. Paper 1 is not used.
- **The pull, both directions** (T1 point 7). The "cannot" conclusions (no floor without a cap, no floor on a Form with no top frequency, no NEAREST from the route) each list their premises (A3, A4, the Form, SUCC-OPT) in sections 11 and 12; none rests on general relativity's description. The sentence of the author's that the derivation calls carried ("a bounded region and Planck's constant alone give no smallest step") is derived in GC-4 (ii), not put in by hand. The alarm on msg_1104 is stated with its premises; the check sharpens where it stands (correction 1).
- **The author's words** (T1 point 5): msg_1198 and the counterexample words of 3 December 09:51 match `PROOF_GATE.md` lines 18 and 20 word for word; msg_1102 and msg_1103 match `LeastStep.lean`'s docstring word for word; msg_1104's second sentence matches LEAST_STEP v0.1 line 88. msg_1104's first sentence and msg_1107 I found only in secondary files of TR (the Codex messages), where they match; the archive itself was not opened by me.

---

## 2. The Lean: compiled, axioms, hypotheses met, statements against their words

**Compiled.** The scratch copied unchanged to `LEAN\patterns_codex2\check_gc\DeriveGC_copy.lean` (sha256 `e5ae4973d3e37c76efd04280f56fd619260fb8a208db9cd782f9536b18d8deb8`, the derivation's) and compiled with `lake -d LEAN\patterns env lean`: exit 0, no warning, 30 axiom lines, every one `[propext, Classical.choice, Quot.sound]`; no `sorry`, `axiom`, `admit`, `native_decide`, `implemented_by` or `extern` in the file. My own file `check_gc\CheckGC.lean` (the copy, then my 28 theorems, then `#print axioms` for every theorem of the file, 95 more: the 64 of DeriveGC including helpers and copies, my 28, and the three SPECIFIC statements on file; 1 925 lines, sha256 `0fdea9d943b412c7789b99110f6d06b18e0c31f5b7db8e44ffbc6f1a2c0d2585`): exit 0, no warning, 125 axiom lines, all `[propext, Classical.choice, Quot.sound]`. Never `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.

**The copies of section A** (`compare_copies.py`): 20 of the 26 copied declarations are identical to `DeriveTick.lean` and `CheckGrain.lean` after whitespace; the other six (`scaleTime`, `scaleTime_Q`, `scaleTime_E`, `scaleTime_pairing`, `scaleSpace`, `no_space_floor_without_inside`) leave out the binder `{μ : Measure ι}`, which DeriveGC's `variable` line supplies, so each statement is the same; "word for word" is corrected (correction 7). `pairPacket_facts` is a restatement of `pairPacket_in_family` with 0 ≤ Q, as the file says.

**The 30 statements.** For each: the class in words, its strength against the derivation's words, and the witness (section 3) that meets its hypotheses. "Same" means neither weaker, nor stronger, nor a condition dropped.

| # | Statement | Class (in words) | Against its words | Witness | Verdict |
|---|---|---|---|---|---|
| 1 | `route_hypotheses_not_nearest` | every sequence of packets on one mode measure with CB-INSIDE, A1, A6, A7; every passing σ; every k₀, s₁ shorter | same as 4.1, but "any mode measures" reads wider than one μ for the sequence (correction 8) | `w_route` (every n, ħ, band, cap, η ≤ η_max < 1, c) | AGREE |
| 2 | `nearest_consistent` | the same, with A8 at every k | same as 4.4 (correction 8 for the measure) | `w_route` | AGREE |
| 3 | `not_nearest_iff` | every sequence with A8 at every k; any c, η | same as 4.2 | `w_route`'s sequence; `w_A8_needed` | AGREE |
| 4 | `nearest_forced_iff` | the same | same as 4.2 | both sides met: section 4 | AGREE |
| 5 | `two_lengths_of_interior` (K-a) | every packet, c > 0, a step with \|A\| < η | same | `w_Ka` | AGREE |
| 6 | `two_lengths_of_unbounded` (K-b) | every packet with an unbounded passing set, c > 0 | same | `w_Kb` (its hypothesis met) | AGREE |
| 7 | `two_lengths_of_flat` (K-c) | every packet with occupied wave vectors ⊥ u ≠ 0 and a passing step; any c | same | `w_Kc` | AGREE |
| 8 | `translate_pairing` | every packet, every step | same | none needed | AGREE |
| 9 | `between_of_cos` | every packet with \|A\| = \|cos Θ\|, Θ additive; 0 ≤ η < 1/2 | same as 4.3 item 3 | `w_between` | AGREE |
| 10 | `between_iff_of_cos` | the same with Θ onto ℝ; η ≥ 0 | same as 4.3 item 4 | `w_between` | AGREE |
| 11 | `between_not_nearest` | every sequence of such packets, a non-least passing step | same as 4.3 item 5 | `w_between_not_nearest` | AGREE |
| 12 | `space_floor_needs_inside` | every packet, Q, E > 0, η < 1, c > 0, (x₀, 0) passing | same as 3.1 items 1 to 4 | `w_gc1` | AGREE |
| 13 | `space_floor_needs_inside_class` | every observer's class, every packet of it with (x₀, 0) passing | same as 3.1's class form | `w_gc1` | AGREE |
| 14 | `space_part_needs_inside` | every packet, every passing (x₀, t₀), l > 0 | same as 3.2 | `w_space_part` | AGREE |
| 15 | `no_floor_without_cap` | every packet, every passing s₀, l > 0, any c | same as 5.1 | `w_gc4i` | AGREE |
| 16 | `no_floor_without_cap_class` | A1 and CB-INSIDE with a passing step, c > 0 | same | `w_gc4i` | AGREE |
| 17 | `bounded_form_no_floor` | every Form with frequencies ≥ 0 unbounded above; Q, c, ℓ > 0; 0 ≤ η < 1 | same as 5.2; every index of the witness in S (stronger than OfForm) | `w_gc4ii_unb` | AGREE |
| 18 | `form_top_floor` | every Form with frequencies ≤ ω_max > 0, every packet of it with Q > 0, any η | same | `w_gc4ii_bdd` | AGREE |
| 19 | `form_floor_iff` | every Form, Q > 0, 0 ≤ η < 1 | "every mode type" is every mode type in `Type` (correction 12) | both sides: `w_gc4ii_bdd`, `w_gc4ii_unb` | AGREE |
| 20 | `short_step_energy` | every packet, Q, E, c > 0, any η | same | `w_short_energy` | AGREE |
| 21 | `form_energy_bound` | every Form bounded by ω_max, every packet of it | same | through `w_gc4ii_bdd` | AGREE |
| 22 | `form_cap_iff` | every Form, Q > 0 | as row 19 (correction 12) | both sides | AGREE |
| 23 | `ms26_needs_inside_instance` | instance | type identical to `ms26_needs_inside` (section 6) | — | AGREE |
| 24 | `ms41_facts_instance` | instance | identical to `ms41_facts` | — | AGREE |
| 25 | `route_not_least_instance` | instance | identical to `route_not_least` | — | AGREE |
| 26 | `independence_models_instance` | LS section 5's two models at every C > 0, every E_cap ≥ 2ħΩ | same as 7.4 | ħ, Ω, c > 0 | AGREE |
| 27 | `disjoint_modes_same_modulus` | every finite family of pointwise disjoint mode functions, \|u_j\| = 1 | same | `w_c7` | AGREE |
| 28 | `disjoint_modes_overlap_one` | the same with ∫\|ψ\|² = 1 (unit norm of each χ_j not needed) | same; weaker hypothesis than its words | `w_c7` | AGREE |
| 29 | `disjoint_modes_pairing` | the same with each χ_j of unit norm | same; its identification with the packet's pairing was by hand, now in Lean (correction 9) | `w_c7` | AGREE |
| 30 | `converse_16_fails` | the same, every η < 1 | same | `w_converse_16` | AGREE |

---

## 3. The witnesses (no hypothesis set is empty)

All in `check_gc\CheckGC_extra.lean` (copied to `CHECK-DERIVE-GC_work\`), namespace `MinimumScale.MS.GCScratch.Check`, each on the three standard axioms. Most are families over every value of their constants; they carry no result.

- `pp_pass`: every band member `pairPacket Q ω_lo ω_hi` (0 ≤ ω_lo < ω_hi, Q > 0) passes (x, 2·arccos(η)/(ω_hi − ω_lo)) at every η ∈ [0, 1] and every displacement x.
- `w_route`: for every n ≥ 1, ħ > 0, 0 ≤ ω_lo < ω_hi, E_cap ≥ (ω_lo + ω_hi)nħ/2, 0 ≤ η ≤ η_max < 1, C > 0, the constant sequence of `pairPacket (nħ) ω_lo ω_hi` meets every hypothesis of rows 1 and 2; the steps (e₀, τ) fail NEAREST, and some configurations meet NEAREST.
- `w_A8_needed` (row 3, section 4): `pkA8 ħ` = the band member on [0, 1], then packets of one frequency.
- `w_Ka`, `w_Kb`, `w_Kc`: the band member on [0, 1] is in K-a at η = 1/2, has an unbounded passing set at η = 0, and is flat along e₀.
- `duo_share`, `duo_pairing`, `duo_norm`: for every two points (k_a, ω_a), (k_b, ω_b), any wave vectors, Q > 0: ‖A(x, t)‖ = |cos(((k_b − k_a)·x − (ω_b − ω_a)t)/2)|. This puts the derivation's by-hand modulus of 4.3 item 2 into Lean for one mode at each point.
- `w_between`: GC-2 (b)'s exact threshold on every such packet with ω_a ≠ ω_b, any wave vectors. `w_between_not_nearest`: row 11 on every band member, every 0 ≤ η < 1/2.
- `duo_space_pass`, `w_gc1`: for every Q > 0, ω > 0, k_a ≠ k_b, 0 ≤ η < 1, C > 0, the two-point packet at one frequency passes ((2·arccos(η)/‖k_b − k_a‖²)(k_b − k_a), 0) and meets every hypothesis of rows 12 and 13 (MS (44)'s pair is k_b = −k_a). This puts 3.3's by-hand "Non-empty in general" into Lean.
- `w_space_part`, `w_gc4i`, `w_short_energy`: rows 14 to 16 and 20 on the band members, every action, every η ∈ [0, 1].
- `S_unb` (zero wave vector, every whole frequency), `S_bdd` (frequencies in [0, 1]): `w_gc4ii_unb` meets row 17 and shows both left sides of rows 19 and 22 fail; `w_gc4ii_bdd` shows both hold and meets row 18.
- `finite_link`: for every packet on a finite mode type with Q > 0, Σ_j |b_j/√Q|² e^{iθ_j(a)} is the packet's pairing at a (c7's link, by hand in the derivation).
- `chi2`, `w_c7`, `w_converse_16`: two disjoint unit mode functions on `Fin 2`, coefficients 1/√2, phases 1 and −1: A = 0 and B = 1, so the converse of (16) fails at that passing step at every η < 1.
- **W-OUTSIDE-K (by hand; numerical check S1 to S8).** A class of packets with A8 outside K. Take an atom of share p₀ ∈ (0, 1) at (k, ω) = (0, ω₀); the rest, share 1 − p₀, with wave vectors and frequencies independent: the wave vectors by any rotation-invariant measure whose transform φ₁(‖x‖) takes its least value m₁ < 0 on one sphere ‖x‖ = r₁ only, the frequencies by any measure on [0, 2ω₀] symmetric about ω₀ whose transform φ₂(t) is real, lies in [0, 1] and equals 1 at t = 0 only; and p₀ + (1 − p₀)m₁ > 0. Then A(x, t) = e^{−iω₀t}(p₀ + (1 − p₀)φ₁φ₂), and since 0 ≤ φ₂ ≤ 1 and m₁ < 0, φ₁φ₂ ≥ m₁ with equality exactly at t = 0, ‖x‖ = r₁. At η* = p₀ + (1 − p₀)m₁ the passing set is {(x, 0) : ‖x‖ = r₁}: A8 holds and every passing step has the combined length r₁. CB-INSIDE holds when every frequency is at least C times the largest wave number (S8). One member, checked at 50 digits: the shell ‖k‖ = κ (φ₁ = sin(κr)/(κr), least value at κr₁ = u₁ = 4.49340945790906417530788092728032208221558387229, m₁ = cos u₁ = −0.21723362821122165740827932556247073422304491543559), the triangle on [ω₀ − a, ω₀ + a] (φ₂ = (sin(at/2)/(at/2))²), p₀ = 1/2: η* = 0.39138318589438917129586033721876463288847754228221 (50 digits shown). It is a check of one member, not a carrier.

---

## 4. GC-2's equivalence, both directions, and A8 at every k

- (⇒) of `not_nearest_iff` uses no A8: a failure of NEAREST at k gives the two lengths at k. (⇐) needs a passing step at every k to build the configurations. **A8 at every k cannot be dropped:** `w_A8_needed` gives a sequence whose first packet has two passing lengths while no configurations pass at step 1, so the right side holds and the left fails; the same sequence makes the left side of `nearest_forced_iff` true by vacuity with its right side false. A8 at the one k where the lengths differ is not enough. The derivation says "Where A8 fails at some k, no configurations meet SUCC-OPT at all": agreed, and the witness makes it a test.
- **Both sides of both equivalences are met by whole classes.** Two lengths: K-a, K-b, K-c and every band member (`w_route`). One length: W-OUTSIDE-K. So the derivation's open item ("Whether a packet with A8 can have every passing step of one length ... is not derived here") has an answer: yes, and on the constant sequence of any such packet the route's hypotheses give NEAREST (correction 1). This is a strengthening, and it sharpens the alarm on msg_1104: "follows" is carried exactly on the sequences whose every passing set has one combined length, a class that is not empty, and on no other.
- A1, A6, A7 and CB-INSIDE enter neither side: agreed; W-OUTSIDE-K meets them too, so the route's hypotheses do not exclude the one-length class.

---

## 5. GC-4 (ii)'s equivalence, both directions, and "top frequency" on each Form on file

- (⇐) `form_top_floor` is TK-1's top form called through OfForm; it uses Q > 0 only (no A1, no cap, no CB-INSIDE). (⇒) `bounded_form_no_floor` picks a mode and a second one with a frequency gap above 2C·arccos(η)/ℓ and calls TK-2's attainment; it uses no CB-INSIDE. Both directions are met (`w_gc4ii_bdd`, `w_gc4ii_unb`). The Lean's "every mode type" is every mode type in `Type`; the bound itself holds for every universe (correction 12).
- **What "top frequency" means, file by file.** DERIVE-GC: the least upper bound of the Form's frequencies; it exists exactly when they are bounded above, and it need not be one of them. DERIVE-TICK (section 2): a packet's top frequency, the least ω_hi bounding almost every occupied frequency; the Form's bounds every packet's. `object-granularity` 3.7 and DERIVE-TICK's open item 1: the top frequency of a class (K-X.13, NOT FIXED), which would come from an admission (S-BAND, G_a), not from a Form. These agree: GC-4 (ii) is the Form-level statement, and a class's top frequency enters it only through the Form or the admission. **A discrete spectrum is not a top frequency:** every registered free Form on file has a discrete spectrum unbounded above (SPEC-DISC; `Mode.factor`: nπ, |k + 1/2|, √(l(l + 2)), n, n√F; DERIVE-ISPEED 4.1, line 79, and line 83: "no Form on file has a top frequency"). So on every Form on file the right side of `form_floor_iff` fails, and GC-4 (ii) gives no floor in time without a cap. DERIVE-GC does not say this (correction 5); it decides the page's sentence on every Form on file.
- **"Least step" against "floor".** `form_floor_iff` carries a positive lower bound over the packets of the Form; a least step of the class (attained) needs in addition the frequencies that attain it (DERIVE-TICK R2: 0 and ω_max). For a Form whose frequencies approach ω_max without reaching it the floor is not attained. R7, 6.1 and section 15 write "a least step" where the carrier gives a floor (correction 2).
- **A step with a displacement on a Form.** 5.2, 6.1 and section 13 say that CB-INSIDE is needed in space. On a Form the exact statement is wider in one direction and narrower in the other: a bound on the Form's wave vectors is needed and, with a top frequency, sufficient. If every wave vector of the Form is at most K and every frequency at most ω_max, every phase lies within K‖x‖ + ω_max|t| ≤ max(K, ω_max/C)·d, so by Lemma W (`window`, m = 0) a step with max(K, ω_max/C)·d < arccos(η) does not pass: d ≥ arccos(η)/max(K, ω_max/C) (by hand; script F1). If the wave vectors are unbounded, two modes at one frequency pass a step in space below every length (`duo_space_pass`; F2). CB-INSIDE is one such bound (‖k_j‖ ≤ ω_max/C) and the one among the route's hypotheses; GC-1 is exact for the class of the route (its wave vectors bounded by nothing else). Correction 3.
- **G2.** DERIVE-ISPEED 4.1 (line 79: "the infimum of τ_a(P, η) over all waves of a space is 0") and 4.3 (line 84, the class without an action floor) are by-hand substitutions into TK-2 on the Forms on file; GC-4 (ii) is the general statement of the first, and both are instances of one statement the freeze can hold (correction 6). DERIVE-GC's G2 search does not list them.

---

## 6. The instances: the types, character for character

`#same_type` (a command of my file) compares the elaborated type of each SPECIFIC theorem on file with its re-proof: **`Expr.equal` = true** (binder names and annotations included) and `Expr.eqv` = true for all three, no universe levels on either side; the pretty-printed types, whitespace normalised, are identical character for character (`compare_types.py`: 191, 201 and 720 characters). The originals' axioms are the three standard ones.

| SPECIFIC on file | Re-proof | Identity | From |
|---|---|---|---|
| `Packet.ms26_needs_inside` (`InsideSource.lean` 188) | `ms26_needs_inside_instance` | identical | GC-1's class form at P₁ (k_true = e₀), x₀ = πe₀, s = 2, C = 1, E_cap = 2, η = η_max = 0, ℓ = 1; its witness λ = 2π gives d = 1/2 < 1 and 1 − 4π² < 0 (I1, I2); the original's λ = 8 is another substitution |
| `LeastStep.ms41_facts` (238) | `ms41_facts_instance` | identical | `ms41_eq_pair` (`rfl`), `pairPacket_facts`, `readInside_of_k_zero` |
| `LeastStep.route_not_least` (264) | `route_not_least_instance` | identical | TK-2, TK-2's attainment, TK-4, algebra, `between_of_cos` at Θ = Ωt, η = 0 |

LS section 5's two models: `independence_models_instance` (rows 1 and 2 at one constant sequence) and MS (37) to (40) (GC-4 (ii) at the modes n and 3n; M1 to M3 exact in sympy): agreed as substitutions. Nothing the SPECIFIC Lean carried is left without a general carrier.

---

## 7. The page's wider claims, and the release texts

**"A bounded region and Planck's constant alone give no smallest step."** Agreed: read as "a bounded region and Q = ħ do not imply a floor", GC-4 (ii) carries it in general, for every Form whose frequencies are unbounded above, on any domain, at every η ∈ [0, 1), with or without CB-INSIDE; and on file every registered Form is such a Form (section 5). Read as "no bounded region with ħ ever gives a floor", it says more than the mathematics: a Form with a top frequency gives one, 2·arccos(η)/ω_max, without ħ and without a cap. The page's "smallest step" is a floor over the class (correction 2).

**The converse of (16).** Agreed: GC-4 does not carry it; c7 does. At a step a the implication "|A(a)| ≤ η ⇒ B(a) ≤ η" holds at every threshold exactly when B(a) = |A(a)| (if B(a) > |A(a)|, every η in [|A(a)|, B(a)) is below 1 and breaks it), and B(a) = |A(a)| exactly when ψ̄ψ_a has one phase almost everywhere where it is not zero (the derivation's proof checked line by line; E1, E2). On disjoint unit mode functions B = 1 at every step and A is the packet's pairing (`finite_link`; C1, 400 random packets), so the converse fails at every passing step at every η < 1.

**Release texts** (for the next release; the author's sentences stay as they are; each text below follows his sentence and is listed for him, not applied):

1. After README line 51's "a bounded region and Planck's constant alone give no smallest step." (and after the page's line 15, "A causal boundary and Planck's constant alone do not establish those conditions."): "Exactly: the packets of a Form with action ħ have a positive lower bound on their step in time if and only if the Form's frequencies are bounded above, and no Form on file has frequencies bounded above; a Form whose frequencies are at most ω_max gives the bound 2·arccos(η)/ω_max without ħ and without a cap, and an energy cap on the class gives (1 − η_max)ħ/E_cap on every Form."
2. After 5.9's "This is a counterexample to deriving a uniform phase-separation time from bounded domain size and \(Q=\hbar\) alone.": "It is one member of a general counterexample: on every Form whose frequencies are unbounded above, on any domain and at every threshold η in [0, 1), two of its modes with half of the action ħ at each pass a step in time alone shorter than any given length, and the read-inside premise is not used."
3. 6.3 row 3, in place of its result cell "No; equations (37)–(40) exhibit the missing restriction." (listed for his yes): "No. The packets of a Form with action ħ have one common energy cap if and only if the Form's frequencies are bounded above; equations (37)–(40) are one instance."
4. Section 8, in place of the status cell "Not valid in the stated mathematical class; the additional energy/phase restrictions are necessary to this route." (listed for his yes): "Not valid in the stated mathematical class. For the step in time an energy cap on the class (with the action floor) or a top frequency of the Form is needed, and each suffices; for a step with a displacement a bound on the wave vectors is needed as well, and the read-inside premise is one."
5. After 5.2's "The converse need not hold: complex phases may cancel while occupied regions overlap.": "Exactly: at a step \(a\) the converse holds at every threshold if and only if \(\overline\psi\,\psi_a\) has one phase almost everywhere where it is not zero. On every realization whose mode functions have pairwise disjoint supports, \(B(a)=1\) at every step, so at every threshold \(\eta<1\) the converse fails at every passing step."

---

## 8. The threshold η < 1/2, recomputed; every claimed equivalence tested both ways

- **The threshold.** With α = arccos η ∈ [π/3, π/2] the passing phases are α ≤ Θ ≤ π − α (mod π); differences of two of them fill [−(π − 2α), π − 2α] (mod π), which meets [α, π − α] exactly when π − 2α ≥ α, that is α ≤ π/3, that is η ≥ cos(π/3) = 1/2. So "nothing admissible between" holds exactly for 0 ≤ η < 1/2 (when Θ is onto ℝ), and at η = 1/2 the steps Θ = π/3, 2π/3 break it: the derivation's 1/2 and witnesses, by an independent route. The derivation's bound |cos Θ(s₂ − s)| ≥ 1 − 2η² is valid (T6) and its root is exactly 1/2 (T1, T2); the 50-digit scans T4 and T5 agree on both sides.
- **4.3 item 2's converse (by hand), checked.** Uniqueness of the transform of the difference measure gives differences in {0, ±v}, at most two points, half the action at each: agreed. One addition: an additive Θ with |cos Θ| = |A| is linear (|A| is continuous, so e^{2iΘ} is a character with a continuous real part, hence continuous, hence e^{iw·s}; the additive map 2Θ − w·s takes values in 2πℤ and is therefore zero), so the Lean's additive class is the linear class (correction 11).
- **Both directions, each equivalence:** `not_nearest_iff` and `nearest_forced_iff` (section 4); `between_iff_of_cos` (T4, T5; `w_between` for every two-point packet); `form_floor_iff` and `form_cap_iff` (`w_gc4ii_bdd`, `w_gc4ii_unb`); `no_floor_without_cap`'s CB-INSIDE equivalence (algebra, λ²); 6.2's B = |A| equivalence (E1, E2). None broke.

---

## 9. Verdicts on the derivation's claims and cards (24 rows), and the corrections

| Row | Claim | Verdict | Correction |
|---|---|---|---|
| D1 | R1, 3.1 to 3.3 (GC-1, its composition, every time) | AGREE | — (exact for the route's class; see 3) |
| D2 | R2, 4.1, 4.2 (GC-2, its class as an equivalence) | AGREE AFTER CORRECTION | 1, 8 |
| D3 | R3, 4.3 (GC-2 (b), threshold 1/2) | AGREE AFTER CORRECTION | 10, 11 |
| D4 | R4, 4.4 (GC-3) | AGREE AFTER CORRECTION | 8 |
| D5 | R5, 5.1 (GC-4 (i)) | AGREE AFTER CORRECTION | 4 |
| D6 | R6, 5.2 (GC-4 (ii), the equivalence) | AGREE AFTER CORRECTION | 3, 4, 5, 12 |
| D7 | R7, 6.1 (bounded region plus ħ) | AGREE AFTER CORRECTION | 2, 3, 5 |
| D8 | R7, 6.2 (the converse of (16)) | AGREE AFTER CORRECTION | 9 |
| D9 | R8, section 7 (instances, identical types) | AGREE | — |
| D10 | the threshold η < 1/2 | AGREE | — |
| D11 | card c4 (NEAREST-IND) | AGREE | — |
| D12 | card c4b (BETWEEN) | AGREE | (10 adds Lean) |
| D13 | card c5 (call chain) | AGREE | — |
| D14 | GC-4 (i) (call chain) | AGREE | — |
| D15 | card c6 (conditional) | AGREE AFTER CORRECTION | 6 |
| D16 | card c7 (conditional) | AGREE AFTER CORRECTION | 9 |
| D17 | section 8 and the file: the copies | AGREE AFTER CORRECTION | 7 |
| D18 | section 9 (not yet shown) | AGREE AFTER CORRECTION | 1, 9, 10 |
| D19 | section 10 (the gate, G2) | AGREE AFTER CORRECTION | 6 |
| D20 | sections 11, 12 (premise table, law list) | AGREE | — |
| D21 | section 13 (physics item 8) | AGREE AFTER CORRECTION | 3, 5 |
| D22 | section 14 (no watering down) | AGREE | — |
| D23 | section 15 (for the author) | AGREE AFTER CORRECTION | 1, 2, 5 |
| D24 | section 18 (unfounded objections) | AGREE | 13 adds four |

With the 30 Lean rows of section 2: **40 AGREE, 14 AGREE AFTER CORRECTION, 0 DOES NOT AGREE.** No correction weakens a result; none needs the author (the release texts of section 7 are his to accept).

**The corrections** (id; place in `derive\DERIVE-GC.md`; old words; new words; why):

1. **4.2, last paragraph, and section 9, first bullet.** Old (4.2): "Whether a packet with A8 can have every passing step of one length (its passing set a single pair ±s₀, for example) is not derived here and no claim needs it; where it holds, the route's hypotheses do give NEAREST on that packet, exactly by the second equivalence." New: "Packets with A8 whose every passing step has one combined length exist (CHECK-DERIVE-GC, W-OUTSIDE-K, by hand): an atom of share p₀ at (0, ω₀) beside wave vectors of a rotation-invariant measure whose transform takes its least value m₁ < 0 on one sphere ‖x‖ = r₁ only, and frequencies symmetric about ω₀ on [0, 2ω₀] whose transform lies in [0, 1] and equals 1 at t = 0 only, with p₀ + (1 − p₀)m₁ > 0; at η* = p₀ + (1 − p₀)m₁ its passing set is the sphere {(x, 0) : ‖x‖ = r₁}, and it meets CB-INSIDE when every frequency is at least C times the largest wave number. On the constant sequence of any such packet the route's hypotheses give NEAREST, exactly by the second equivalence; so both sides of each equivalence are met by whole classes, and msg_1104's 'follows' is carried exactly on the sequences whose every passing set has one combined length." Section 9's bullet becomes: "The class W-OUTSIDE-K in Lean (it needs the transform of a measure on a sphere); by hand." Section 15 item 1 adds: "and on the sequences whose every passing set has one combined length, which exist, they do force it." *Why:* an open item has an answer; a strengthening.
2. **R7 (section 1), 6.1 second bullet, section 15 item 2.** Old: "give a least step in time exactly when" (R7, 6.1); "Read as "no bounded region with ħ ever gives a least step"" (6.1); "gives a least step in time without ħ and without a cap" (15). New: "give a positive floor on the step in time (a lower bound over the packets of the class) exactly when"; "Read as "no bounded region with ħ ever gives a floor""; "gives a positive floor on the step in time without ħ and without a cap". *Why:* `form_floor_iff` carries a lower bound; whether the class's least step is attained depends on which frequencies the Form holds (DERIVE-TICK R2).
3. **5.2, the paragraph "For a step with a displacement ..."; 6.1 fourth bullet; section 13, P-CONT.** Old (5.2): "For a step with a displacement the space part needs CB-INSIDE in addition (GC-1): with CB-INSIDE for every mode, the composition of `ms25_strict` with `form_energy_bound` gives d > (1 − η)C/ω_max on a Form with a top frequency (by hand from the two Lean statements; not stated as one Lean statement)." New: "For a step with a displacement a bound on the wave vectors is needed in addition: on a Form whose wave vectors are at most K and frequencies at most ω_max, every passing step has d ≥ arccos(η)/max(K, ω_max/C) (by hand: every phase lies within K‖x‖ + ω_max|t|, and Lemma W, `window`, at m = 0); on a Form with unbounded wave vectors two modes at one frequency pass a step in space below every length (`duo_space_pass`, CHECK-DERIVE-GC). CB-INSIDE is one such bound, ‖k_j‖ ≤ ω_max/C, and the one among the route's hypotheses (GC-1); with it the composition of `ms25_strict` with `form_energy_bound` gives d > (1 − η)C/ω_max (by hand from the two Lean statements)." Old (6.1): "for a step with a displacement CB-INSIDE is needed as well (GC-1)." New: "for a step with a displacement a bound on the wave vectors is needed as well; CB-INSIDE is one, the one among the route's hypotheses (GC-1; 5.2)." Old (13): "and GC-1 that in space CB-INSIDE is needed as well." New: "and GC-1 that in space a bound on the wave vectors is needed as well, CB-INSIDE being the one among the route's hypotheses." *Why:* on a Form, "needed" was wider than the mathematics.
4. **5.1, "The energy is what the cap removes"; 5.2, first case.** Old (5.1): "(1 − η_max)ħ/E_cap from `pure_time`, and (5/4) times it, never reached, by `class_floor_strict`". New: "(1 − η_max)ħ/E_cap from `pure_time`, never reached, and every pure-time passing step at least (5/4) times it, by `class_floor_strict`". Old (5.2): "a floor, at least (5/4)(1 − η_max)ħ/E_cap and never reached (`class_floor_strict`)". New: "a floor (1 − η_max)ħ/E_cap, never reached, with every pure-time passing step at least (5/4)(1 − η_max)ħ/E_cap (`class_floor_strict`)". *Why:* `class_floor_strict` gives "<" for the floor and "≤" for the 5/4 bound.
5. **5.2, "The bounded region." paragraph; 6.1 first bullet; section 13; section 15 item 2.** Add after "(37)'s interval carries a Form with no top frequency, so it gives no floor;": "and so does every registered free Form on file: each spectrum is discrete and unbounded above (SPEC-DISC; `Mode.factor`: nπ, |k + 1/2|, √(l(l + 2)), n, n√F; DERIVE-ISPEED 4.1 and its 'no Form on file has a top frequency'), so on each of them GC-4 (ii) gives no floor in time without a cap; a top frequency of a class (K-X.13, NOT FIXED) would come from an admission, not from the Form;". In 6.1's first bullet add: "; every registered free Form on file is such a Form". In section 15 item 2 add: "; no Form on file has a top frequency". *Why:* it decides the right side of the equivalence on file; a discrete spectrum is not a top frequency.
6. **Section 10, G2, and section 16, H-GC4; card c6.** Add to the list of searches: "DERIVE-ISPEED 4.1 (line 79, the infimum of τ_a over the waves of a space is 0) and 4.3 (line 84, no class floor without an action floor), both by substitution into TK-2 on the Forms on file." Add to H-GC4: "GC-4 (ii) is the general statement of ISPEED 4.1's; one statement can hold both at the freeze: for every Form with frequencies unbounded above and every δ > 0 there are two of its modes such that, for every Q > 0, the packet with half of Q at each passes a step in time alone below δ, with E = (ω_a + ω_b)Q/2; `bounded_form_no_floor` (Q fixed first) and ISPEED 4.3 (E fixed by choosing Q after the modes) are its instances." *Why:* G2.
7. **Section 8, the sentence on section A; the file's docstring line 18.** Old: "local copies, word for word, of". New: "local copies, word for word except that six of them (`scaleTime`, `scaleTime_Q`, `scaleTime_E`, `scaleTime_pairing`, `scaleSpace`, `no_space_floor_without_inside`) leave out the binder `{μ : Measure ι}`, which the file's `variable` line supplies (the statements are the same), of". *Why:* exactness (`compare_copies.py`).
8. **4.1 and 4.2 (each old text occurs once; `CHECK-DERIVE-GC_work\check_old_texts.py` finds every old text of this list in DERIVE-GC.md, the phrase of correction 12 twice).** Old: "(any mode measures)" and "(any mode measures; no other hypothesis)". New: "(any mode measure, one for the whole sequence, as `least_step_bound` takes it; packets on different mode measures are carried to one by the disjoint union of their mode types, each packet's coefficients zero off its own part, which changes no action, energy, share, pairing or CB-INSIDE: by hand)" and "(any mode measure, one for the whole sequence; no other hypothesis)". *Why:* the Lean takes one μ for the sequence.
9. **6.2 item 3; card c7; section 9.** Old: "which for c_j = b_j/√Q is Σ_j p_j e^{iθ_j(a)}, the packet's pairing (`counting_pairing`)". New: "which for c_j = b_j/√Q is Σ_j p_j e^{iθ_j(a)}, the packet's pairing (in Lean: `finite_link` of CHECK-DERIVE-GC for every packet on a finite mode type; `counting_pairing` for one indexed by ℕ)". Card c7 adds `finite_link` to its Lean. *Why:* the link was by hand; it is now a Lean statement on the standard axioms.
10. **Section 9, fourth bullet; 3.3 "Non-empty in general"; 4.3 item 2.** Old (9): "The two-point family's modulus |cos Θ| with nonzero wave vectors (4.3 item 2) in Lean; by hand by TK-2's computation with phases. The Lean class used is the band family with zero wavenumber." New: "The two-point family's modulus |cos Θ| with any wave vectors is in Lean for one mode at each point (`duo_norm`, `w_between`, CHECK-DERIVE-GC); for any number of modes at each point and any mode measure, by hand." In 3.3 replace "By hand:" by "In Lean (`duo_space_pass`, `w_gc1`, CHECK-DERIVE-GC), for every two wave vectors k_a ≠ k_b at one frequency, every Q > 0 and every η ∈ [0, 1):". *Why:* part of a GAP is closed.
11. **4.3 item 2, after "So the "two" is produced by the mathematics".** Add: "An additive Θ with |cos Θ| = |A| is linear: |A| is continuous, so e^{2iΘ} is a character of M^{3,1} whose real part is continuous, hence it is continuous and equal to e^{iw·s}; 2Θ − w·s is then additive with values in 2πℤ, so it is zero (by hand). So the Lean's class (Θ additive) is this class." *Why:* the converse was stated for a linear Θ, the Lean takes an additive one.
12. **R6 and 5.2 ("every mode type, every mode measure" in `form_floor_iff` and `form_cap_iff`).** New: "(every mode type in Lean's `Type`, every mode measure; the bounds themselves, `form_top_floor` and `form_energy_bound`, hold for every mode type)". *Why:* exactness.
13. **Section 18, add four objections.** (18) "On some packets the route's hypotheses force NEAREST, so 'follows' holds in general." 4.2 with correction 1: exactly on the sequences whose every passing set has one combined length. (19) "A Form with a top frequency gives a floor on every step." 5.2 with correction 3: in time; with a displacement, a bound on the wave vectors as well. (20) "The Forms on file have a top frequency because their spectra are discrete." 5.2 with correction 5: discrete and unbounded above. (21) "CB-INSIDE is necessary for every floor in space." Correction 3: any bound on the wave vectors serves; CB-INSIDE is the one among the route's hypotheses.

---

## 10. Not yet understood (exact)

- W-OUTSIDE-K in Lean (the transform of a measure on a sphere is not in the scratch); by hand here.
- The equality case of (16) in Lean; c7 for an infinite family of modes indexed by ℕ in Lean; the two-point modulus for any number of modes at each point in Lean (each by hand).
- Correction 3's floor d ≥ arccos(η)/max(K, ω_max/C) on a Form as one Lean statement (by hand from `window`).
- Which Form a physical bounded domain carries, and a class's top frequency: K-X.13, NOT FIXED.
- A3, A4, A6, A7, A8, CB-INSIDE, SUCC-OPT as physics: UNTRACED (the law list); GC-1 to GC-4 say what each premise supplies, not whether it holds.

## 11. For the author

Nothing is asked. Told: (i) the route's hypotheses give the least step exactly on the sequences whose every passing set has one combined length, and such packets exist (correction 1); on every other sequence that meets them, NEAREST stays independent, and your label holds it (msg_1102, adopted msg_1107). (ii) Five release texts (section 7) follow your sentences and change none of them; each is for your yes. (iii) PROOF_GATE G8: this report carries no new card. Its witnesses with chosen numbers (`pkA8`, `S_unb`, `S_bdd`, `chi2`, and the one member of W-OUTSIDE-K checked at 50 digits) are tests that hypotheses can be met, listed here as point 5a asks; they carry nothing.

## 12. Files

`CHECK-DERIVE-GC_work\`: `CheckGC.lean` (the compiled file), `CheckGC_extra.lean` (my 28 theorems and `#same_type`), `CheckGC_axioms.lean`, `compile_check.log` (exit 0, 125 axiom lines, the type identities), `compile_copy.log` (the unchanged copy: exit 0, 30 lines), `compare_copies.py` with output, `compare_types.py` with output ("ALL IDENTICAL"), `check_gc_numbers.py` with output (T1 to T6, M1 to M3, I1 to I3, S1 to S8, C1, E1, E2, F1, F2: "ALL TRUE"). The Lean scratch is also in `LEAN\patterns_codex2\check_gc\`.
