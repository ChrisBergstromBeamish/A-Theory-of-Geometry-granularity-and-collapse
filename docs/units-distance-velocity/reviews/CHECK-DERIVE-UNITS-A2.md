# CHECK-DERIVE-UNITS-A2 · The independent check of DERIVE-UNITS-A2 (each observer's units, their conversion, ONE-RATE)

**State (Sunday 6 December 2026, written 01:50 PST, by `date`).** GR_PROMPT.md read; PROOF_GATE.md and PREMISE_RULE.md read; template T1 of `specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points, in order) with the standing addition of 6 December 00:13 (section 15). DONE: the premise audit; every result recomputed with the checker's own script (`check_units_a2.py`, 33 checks, ALL CHECKS PASS: sympy exact on generic functions of three distance coordinates; path integrals at 60 digits with exact derivatives; exact rationals for 200 closed tours) and the checker's own Lean (`CheckUnitsA2.lean`, 11 statements, Mathlib only, no statement of the deriver's called, `lake -d LEAN\gemini env lean` exit 0, axioms `propext`, `Classical.choice`, `Quot.sound` only); copies of the deriver's script and Lean rerun for comparison (24 PASS; 12 statements, exit 0, the same three axioms). The published texts read in their local copies (Document 6, 3.1 (i) to (iii) and its Requires; Document 11, its symbol [own], P5, 3.3 (iii), 3.7 (i); `AXIOMS_GR_v0.4.html` SA-4; the two index pages), the Lean `Proofs\General\Clock.lean` (`probeEntry`, `BalanceOn`) and `Scale.lean`, `Motion.lean` (`bridge_between_two_places`, `carrier_at_place`), `doc6\derive\CLOCKSTEP_DERIVATION.md` (whole), `DERIVE-ENERGY-C3.md` (state, sections 0, 1, 6, steps 6 to 9), `SECONDARY_AXIOMS_v0.6.md` at the lines cited, the SPEC (3.3 to 3.6, cards), the author's archive at each quotation. About 450 KB read, most at the lines used. VERDICT: **AGREE AFTER CORRECTION**, 15 corrections (CU-1 to CU-15), one of them a further finding on published work (Document 11), one an alarm on msg_610 that the derivation called "no conflict". No result of the derivation is refuted; one summary sentence (C3, "stops store by store in motion") DOES NOT AGREE as written. NEXT: the fix of DERIVE-UNITS-A2 with CU-1 to CU-15; the freeze (T3) of U-1R in the form of CU-14. `check_words.py` on this report: 13 hits, every one the name of a working rule ("rule 8", "rule 9"); `check_numbers.py`: APPROX 0, CHOICE 15 (labels such as "eight points", a pointwise statement "at one place", what a ratio needs, "two places"), VALUE 4 (the outputs of test functions in the table of section 2, which carry no claim). I changed no file but this report and `reviews\check_derive_units_a2_scripts\`; working copies in `LEAN\patterns_codex2\check_derive_units_a2\`. No `lake build`; no root written; the deriver's folder untouched.

---

## 0. Verdicts, statement by statement

| # | Statement (as the brief and section 0 of the derivation give it) | Verdict | Where |
|---|---|---|---|
| V1 | 3.6 (i) to (iv) and 3.4 are substitutions, so card U-1 is not written | AGREE AFTER CORRECTION (CU-1, CU-3) | 4.1 |
| V2 | A3.2's factor is the clock rate exactly when Planck's action is one number for every observer | AGREE AFTER CORRECTION: an exact iff **given RATE** and in the reading "the same number in A's units" (CU-1, CU-2) | 4.2 |
| V3 | Each make k has its own clock rate f·μ_k; A3.1 with A3.2 gives each its own clock step | AGREE AFTER CORRECTION: the energy statement is derived with no per-make premise; "the rate of a clock of make k" needs one per-make identification, now labelled (CU-4) | 4.3 |
| V4 | ln(ρ_kk′(Q)/ρ_kk′(P)) = ∫_P^Q (w_k − w_k′)·dr/C², along every path; ONE-RATE ⟺ the integral is zero; on a connected open set ⟺ equal holding force per unit rest amount | AGREE (recomputed; the connected-set form now has a Lean carrier, CU-14) | 4.4 |
| V5 | With ONE-RATE every observer's units convert by f, γ and Γ alone; without it, one extra factor d_O = exp(−∫(w_v − w_inst)·dr/C²) | AGREE AFTER CORRECTION (CU-3 the rulers' class; CU-6 the length channel) | 4.5 |
| V6 | A3 with the standing-wave axiom does not give ONE-RATE (general counterexample, every ρ), and does not exclude it | AGREE AFTER CORRECTION: general, and it meets every hypothesis, but the derivation shows A3.1, A3.2, the moment and the axiom only; A3.3 and A3.4's momentum clause are added here (CU-5) | 4.6 |
| V7 | ONE-RATE stops holding wherever two makes need different holding forces per unit rest amount | AGREE (exact, pointwise; Lean `same_holding_iff_ratio_stationary`) | 4.7 |
| V8 | On the K_G Form it stops wherever λ_G·D ≠ 0 between different projected tides | AGREE AFTER CORRECTION: "exactly" also needs ν_G the same in the own units at the places compared (X-m, NOT FIXED) (CU-7) | 4.7 |
| V9 | It also stops store by store in motion (C3) | DOES NOT AGREE as written; corrected text CU-8 (C3's own (6d) proves that GR3 holds store by store when every entry is positive and each store keeps its own invariant) | 6 |
| V10 | What could decide (D1 to D6) | AGREE (D1, D5 recomputed); D6 AFTER CORRECTION (CU-8) | 8 |
| F1 | Document 6's 3.1 (ii) holds only for bodies whose rest amount, read in each observer's own units, is the same at every place | AGREE AFTER CORRECTION: right as the carrier's class on a connected set; the exact class is pointwise and wider; and the printed second sentence is also wider than its carrier (CU-10) | 5.1 |
| F2 | CLOCKSTEP's P3 is a definition for one make only; for every other make it is ONE-RATE | AGREE; CLOCKSTEP is a working file, and P3 reaches published text in Document 6 3.1 (ii) and, nearly word for word, in Document 11's P5, its symbol [own] and its 3.7 (i), which the derivation did not find (CU-11) | 5.2 |
| C3 | The C3 citation uses the corrected scope | DOES NOT AGREE: it cites C3 as UNCHECKED, with the "both sides" members only, and without the invariant scope or the (7c) case (CU-8, CU-9) | 6 |
| A1 | msg_610, reading U: "no conflict: a condition" | AGREE AFTER CORRECTION between places; in msg_610's own setting (frames in relative motion at one event) it is an alarm, not stated (CU-12) | 7 |

---

## 1. Point 1: the premises, audited before any recomputation

The premise table (section 1 of the derivation) and the law list were read row by row.

- **Labels right.** A3.1, A3.2 AXIOM; SA-4, RATE, P4 DEFINITION; MOMENT (A3.4 with the stub, HINT for the named time); AXW AXIOM; PURE mathematics on the Form with the Forms UNTRACED; NO-COLL a HYPOTHESIS of the class; BRIDGE, MOVE DERIVED with MOVE's IMPORT CS-P11 named; ONE-RATE a premise under examination, used by no step called DERIVED (checked: steps 5, 6, 7, 8 and (N1) to (N5) never use it; (W1) to (W4) say so). GR3 IMPORT on the comparison side only, never a premise (checked: no step uses it).
- **Nothing comes in silently** of the kinds the template lists: no one number for the amount of energy carried between observers (every amount is converted by f, γ, Γ); no zero divergence; no general relativity's description of a region; no straightest paths; no delay (every change at once, MOMENT); no place singled out, and L does not occur (there is no difference between inside and outside L); no older document used as a source (CLOCKSTEP is used only as the place where P3 stands, which is the finding).
- **Missing from the table** (each a correction):
  - **CLOCK-PROBE** (CU-4): that a clock of make k ticks with a pure mode whose energy is the make's rest energy, or a share of it that is the same at every place. Used in step 6b ("for a clock of make k it is, by step 8, the rate of that clock"), step 8's last sentence, section 6's GR3 sentence and D1. Not in the table; it is a per-make identification, a DEFINITION of "a clock of make k", and without it f_k is make k's energy rate, not a clock's rate (check K8).
  - **The rulers' carrier at every moment** (CU-3): step 4 cites `bridge_between_two_places` (iii), which its own docstring derives "for an arrangement every part of which is still" ("Part (iii) needs the work step, which is derived for an arrangement every part of which is still; at every moment it waits on B3 at every moment", `Scale.lean`). At a moment of an arrangement that changes, the carrier is `carrier_at_place` (Document 6, 3.3 (ii), (vii)), on special relativity at a place, IMPORT CS-P11, reduced.
  - **A3.3 and A3.4's momentum clause in step 7** (CU-5): the step claims "A3.1 to A3.4 with the standing-wave axiom" and checks A3.1, A3.2, the moment and the axiom only.
  - **C3's row** (CU-9): labelled UNCHECKED, while `DERIVE-ENERGY-C3.md` is checked (CHECK-DERIVE-ENERGY-C3, AGREE AFTER CORRECTION) and fixed (01:15 to 01:28 PST today), with the fixer's additions not yet independently checked; its premises omit CARRIED (HYPOTHESIS) and, on the invariant route, INV-STORE (carries A3-M for each store, UNTRACED).
- **Law list.** Complete for the laws met. ONE-RATE correctly stays on the list; "the holding force per unit rest amount is the same for every body at a place" correctly investigated and sent to the author; P3 for every make correctly flagged. To add: P5 of Document 11 ("Own units: a clock, ruler or quantum of a given make reads the same own value at every place", labelled DEFINITION (SA-4)), the same law in published form (CU-11).

---

## 2. Point 2: recomputation (own scripts, own Lean)

`check_units_a2.py` (33 checks, ALL PASS; output `check_units_a2_output.txt`):

| Check | What | Result |
|---|---|---|
| K1a, K1b | (f·E)(Δτ/f) = E·Δτ; with ONE nonzero action s, κ·s/f = s has the one solution κ = f | pass |
| K1c | **Without RATE the converse fails**: κ = 2f with durations by 1/(2f) keeps every action | pass (the iff needs RATE) |
| K1d | In motion: kept exactly when the energy factor is f/γ | pass |
| K2a to K2e | (B_k) in three coordinates with generic functions; its converse; ∇ln(μ₁/μ₂) = (w₁ − w₂)/C²; w_k = w_inst + C²∇ln ρ_k; each f·μ_k·w_k curl-free | pass |
| K2f to K2i | ln(ρ(Q)/ρ(P)) = ∫(w₁ − w₂)·dr/C² along a straight and a curved path (both −0.530991781429591488512798887627 to 30 digits shown, difference below 10⁻⁵⁰); zero round a closed loop; a chain of 8 links | pass |
| K3a | The counterexample in three coordinates: ρ·μ′ meets (B) with w′ + C²∇ln ρ, every ρ > 0 | pass |
| K3b | E and ω both times ρ keep J = E/ω = n·s | pass |
| K3c | A3.4's momentum: with ρ read relative to the arrangement, the forces on probe and arrangement add to zero | pass |
| K3d, K3e | 200 closed tours, 2 to 10 places, 2 to 6 makes, random ratios, conversions keeping the local energy: A3.1 exact in rationals; a tour can end with another local energy (2109/16016 of the start), the difference taken as work | pass |
| K4a | ω₁/ω₂ = (n₂/n₁)(E₁/E₂) | pass |
| K5a, K5b | energy channel d_O = y_A/y_O; length channel d_O(length) = d_O(period)·v_O/v_A | pass |
| K5c | d_O = ρ_v(A)/ρ_v(O) = exp(−∫_A^O (w_v − w_inst)·dr/C²), curved path, 60 digits | pass |
| K5d, K5e | (N3): member (a) ∫w_v = 0 and d_O = f_O/f_A while I(O, A) = −0.31407432 ≠ 0; member (b) I(O, A) = 0 while ∫w_v = 0.84729786 ≠ 0: (W3)'s condition neither necessary nor sufficient | pass |
| K6a, K6b | **Finding 1's exact class**: a body whose rest amount is not the same at every place needs the inst holding force per unit rest amount at the place where ∇ln μ_k = 0; everywhere the difference is C²∇ln(μ_k/μ_inst) | pass |
| K7a, K7b | K_G: with ν_G the same, ratio² − 1 = λ_G(h_x − h_y)/F(y); with ν_G not the same, ratio² = (ν_x/ν_y)²F(x)/F(y) | pass |
| K8 | f_k is the rate of a clock of make k exactly when its mode's energy is a share of μ_k that is the same at every place | pass |
| K9 | 3.4's ratio (C·Δτ/√h(u, u))/(Δτ/f) = C·f/√h(u, u) | pass |
| K10a, K10b | C3's (8f) identity on one line; (7c): an entry on the laboratory's clock and one on the centre's clock each keep their own invariant | pass |

`CheckUnitsA2.lean` (11 statements, own proofs, Mathlib only; output `CheckUnitsA2_output.txt`): `energy_factor_iff_action_kept` (the iff with one nonzero action, given RATE), `rate_needed` (without RATE, κ ≠ f keeps every action), `entry_log_ratio_hasFDerivAt` and **`same_holding_iff_ratio_stationary`** (any real normed space, one place: W₁ = W₂ ⟺ the derivative of ln(fμ₁) − ln(fμ₂) there is zero), **`same_holding_on_connected_iff`** (open preconnected set: W₁ = W₂ at every place ⟺ ln(fμ₁) − ln(fμ₂) the same at every place), `make_ratio_integral` (the path statement by the fundamental theorem of calculus, not through OB-2), **`balance_for_every_ratio_anySpace`** (the counterexample in every real normed space, `HasFDerivAt` form), `closed_tour_A31` (every closed tour with conversions keeping the local energy returns no energy, whatever the ratios), `mode_ratio_iff`, `anchor_units_iff_vibration_integral` ((N3)), `kg_ratio_iff`. All exit 0, `propext`, `Classical.choice`, `Quot.sound` only.

Comparison: the deriver's `a2_checks.py` (copy) gives the same 24 PASS lines as its stored output; its 12 scratch statements compile (copy, exit 0, the same three axioms). Two of its checks are weaker than their sentences: A2 tests the converse at one action only (κ·(f/f) = f), and C1 writes the derivative of the product by hand rather than deriving it; G1, G2 are identities of the definitions. My K1b, K3a and K7 recompute those three without the shortcut.

---

## 3. Point 3: the instance requirement

The derivation carries no worked example and no toy calculation (G8: W = 0, T = 0); its 50-digit runs are tests of identities and appear nowhere in its text. Nothing to check line by line. Every statement is over the class of section 2.

---

## 4. Point 4: strength, statement by statement

### 4.1 V1: 3.6 (i) to (iv) and 3.4 are substitutions

(i) is `unique_units` with O's readings; (ii) the one-line identity with RATE (4.2); (iii) SA-6's general form with `light_path`, and 3.4's ratio is the same algebra (K9); (iv) the rulers. U-1 is not needed: every conjunct is a call. Two corrections of strength: (ii) needs RATE named in section 0 (CU-1); (iv) as cited carries the bridge's class (still arrangements), and the derivation's section 2 claims every arrangement at a moment: at a moment of a changing arrangement the size conversion is `carrier_at_place` (Document 6, 3.3 (ii) and (vii): "At every moment, for places p and q with 0 < f(q) ≤ f(p) ... With special relativity at q"), with IMPORT CS-P11, reduced (CU-3). The card's "(iv), ONE-RATE as a named hypothesis" is exactly what step 9 supplies ((W2) with it, (N2) without it): the card is replaced, not dropped.

### 4.2 V2: is "A3.2's factor is the clock rate exactly when Planck's action is one number for every observer" an exact iff?

**Yes, given RATE, and no without it.**
- Forward (A3.2 with RATE ⟹ every action the same number in A's units): (f·E)(Δτ/f) = E·Δτ. Exact.
- Converse (RATE and one nonzero action kept ⟹ energy factor f): κ·s/f = s ⟹ κ = f. Exact; one action is enough, so "Planck's action" (s ≠ 0) is enough (K1b; Lean `energy_factor_iff_action_kept`).
- **Without RATE** the converse fails: an energy factor 2f with durations converted by 1/(2f) keeps every action (K1c; Lean `rate_needed`). So the iff is "given that durations of O's clock convert by 1/f_O". Step 2 says "given RATE"; section 0 item 1 drops it (CU-1).
- In motion the same iff holds with f/γ (K1d), which `moving_observer_reads` gives.
- **"One number for every observer" has two readings.** (a) Each observer reads s on its own instruments: that is AN-1's anchor (step 1), true by construction and equivalent to nothing. (b) The number O reads is the same number in A's units: this is what the iff is about. The author's msg_139 in full: "3. It's what the math says. Planck's constant stays the same in every frame / This is what we observe when we use the the ruler the photon uses. But, the ruler the photon uses changes .compared to the ruler from the far observer's frame." His next sentence reads (a) (each frame's own ruler), with the rulers changing between frames. Under A3.2 with RATE both hold, so nothing conflicts; but "msg_139's statement, here derived" holds for reading (b), and reading (a) is the anchor (CU-2).

### 4.3 V3: "Each make k has its own clock rate f·μ_k": derived, or a per-make premise smuggled?

- **(B_k) carries no per-make premise.** A3.2 enters make k's rest energy read at x as f(x)·μ_k(x)·C², with one factor f for every energy at the place; the holder's work converts by the same f; A3.1 with the moment gives C²∇(f·μ_k) = f·μ_k·w_k. The only make-dependent input is the reading μ_k(x), which is allowed to change with the place, so P3 for make k is dropped, not assumed (K2a, K2b; the converse K2b shows that every reading w that meets the balance is C²∇ln(f·μ_k)). f_k := f·μ_k/μ_k(A) is a name for make k's entry per unit of its rest amount at A. DERIVED.
- **"The rate of a clock of make k" is where a per-make identification enters.** Step 8 links frequencies to energies for pure modes with whole action. To read f_k as the rate of a clock of make k, the clock's mode must carry the make's rest energy, or a share of it that is the same at every place: with a share c(x), the clock runs at f·c·μ_k and f_k is its rate exactly when c is the same at every place (K8). That identification is not in the premise table. Label: **CLOCK-PROBE, DEFINITION of "a clock of make k"** (with AXW, PURE, NO-COLL). It is not smuggled into any energy statement; it is load bearing for the clock form only: step 6b's clock sentence, step 8's last sentence, section 6's "GR3 between places and the equal holding force ... are one statement under A3.1 with A3.2" (true in the energy form; in the clock form on CLOCK-PROBE and step 8's premises), and D1 (CU-4, CU-13).
- **"Its own" does not mean "different".** f_k = f·ρ_k/ρ_k(A) differs from f exactly where ρ_k is not the same, which A3 does not decide (step 7). The sentence "So every make has its own clock rate against A" is true as a definition; written beside step 7 it should say so (CU-4).
- Against whom: f_k(x)/f(A) is the rate of make k's clock at x against a clock of the same make at A's place, both in A's time (computed: f(x)ω_k(x)/(f(A)ω_k(A)) = f_k(x)/f(A) on step 8). "Against A's" in 6b is to be read so (CU-4).

### 4.4 V4: the make ratio along every path

Recomputed exactly (K2c) and at 60 digits on two paths with the same ends, a loop and an 8-link chain (K2f to K2i); proved again in Lean by a different route (`make_ratio_integral`). The connected-set statement ("on a connected open set ... exactly when w_k = w_k′ at every place") is true (Lean `same_holding_on_connected_iff`) and needs "connected": on two components, w_k = w_k′ everywhere with different constant ratios on each. The derivation's card U-1R has no conjunct for it, nor for the pointwise form that finding F1 needs: CU-14.

### 4.5 V5: the units with ONE-RATE and without it

d_O = ρ_v(A)/ρ_v(O) = exp(−∫_A^O (w_v − w_inst)·dr/C²): recomputed (K5a, K5c). (N3): d_O = f_O/f_A ⟺ ∫_A^O w_v·dr = 0 (Lean `anchor_units_iff_vibration_integral`); (W3)'s condition neither necessary nor sufficient for it on the class of step 7, with both members exhibited (K5d, K5e). (N4) unchanged items: right. Two corrections: "converted by f, γ and Γ alone" holds for clocks and energies at every moment, and for lengths on the carriers named in CU-3; "one extra factor" is exact for the energy and period channels of a pure mode (AXW, PURE, NO-COLL), and the length channel carries v_mode(O)/v_mode(A) besides (K5b; the derivation's (N1) says so, its section 0 item 6 does not: CU-6).

### 4.6 V6: the general counterexample, its generality and its hypotheses

- **General.** It is a whole class: every arrangement (it enters only through f), every moment, every make k′ whose probe meets its balance (the class is never empty: the make inst meets it), every ρ > 0 with a derivative. In every real normed space of places, in the form of Part I's `BalanceOn` (Lean `balance_for_every_ratio_anySpace`; the deriver's `balance_for_every_ratio` is on a path parameter only, CU-14). Gate 5a: passed.
- **Its hypotheses, one by one.**
  - A3.1, A3.2 at every place and moment, with MOMENT: shown (K3a; and every closed tour, any number of places and makes, returns no energy: K3d, Lean `closed_tour_A31`).
  - The standing-wave axiom: E and ω both times ρ, J = n·s unchanged: shown (K3b).
  - **A3.3** (f·m = 𝓜, every observer's reading of the complete amount): not mentioned by the derivation. It holds on every member: the probe enters at zero rest amount and changes neither f nor 𝓜 (CU-5).
  - **A3.4's momentum clause**: the derivation says "A3.4 enters only as the moment (MOMENT) and constrains no ρ" without showing it. It holds on every member whose ρ is read relative to the arrangement: a common displacement of everything changes no entry, so the forces on the probe and on the arrangement add to zero (K3c). It constrains how ρ moves with the arrangement, not ρ at a moment, and every ρ of the place at a moment is the value of such a member (CU-5).
  - The law each observer writes (law (T), on H-P, HINT) is not a hypothesis of step 7. Whether law (T) as the only coupling between a probe and the arrangement, with A3.4's momentum, restricts ρ is not computed by the derivation or here (n1 of section 13).
- **Does not exclude.** ρ ≡ 1 meets every premise: right.

### 4.7 V7, V8: where ONE-RATE stops holding

- (S4) pointwise: exact. Where w_k(x)(v) ≠ w_k′(x)(v), D ln ρ_kk′(x)(v) ≠ 0, so the ratio differs at neighbouring places along v (Lean `same_holding_iff_ratio_stationary`).
- (S2) K_G: the frequency ratio of one receiver at two places is (ν_G(x)/ν_G(y))·√(F_G(x)/F_G(y)) (K7b). "Fails exactly where λ_G·(h_e(x) − h_e(y)) ≠ 0" needs ν_G = v_G/a_G the same in the own units at both places (X-m, NOT FIXED) besides the K_G Form (UNTRACED) and λ_G ≠ 0 (NOT FIXED) (Lean `kg_ratio_iff`; CU-7). D: the frequency form needs no D; the energy and holding-force form needs D ≠ 0 (a wave that is not zero), as the derivation's "λ_G·D ≠ 0" says.
- (S1) and (S3) are "not excluded" and "not decided", not "stops": see 6 and CU-8.

---

## 5. The two findings on the published work

### 5.1 F1: Document 6, 3.1 (ii)

**The printed text** (local copy, `Document_6_The_Conservation_Laws_Give_the_Field_Equations.html`, item r61-ii), word for word: "The holding force per unit rest amount is the same for every body at a place: the conclusion of (i) holds for every rest amount of the probe and does not depend on it. The observations of bodies of different make held or let go at a place are a test that axiom A3.2 passes or fails." Carrier: "(i), for every μ ≠ 0; no proof of its own."

**Its carrier's class.** (i) is `clockStep_from_conservation` on `BalanceOn S f w μ D`, with `probeEntry S f μ p := μ * S.c ^ 2 * f p` and μ : ℝ one number (`Proofs\General\Clock.lean`, lines 115 to 119): every probe whose rest amount, read in the own units, is the same at every place of D. "Every rest amount μ ≠ 0" is every value of that one number, not a rest amount that changes with the place.

**The exact class of the first sentence** (DERIVED: (B_k); checks K2d, K6a, K6b; Lean `same_holding_iff_ratio_stationary`, `same_holding_on_connected_iff`). For every body of make k, w_k = w + C²∇ln ρ_k, ρ_k = μ_k/μ_inst. So:
- **at a place x, along a direction v**, a body needs the holding force per unit rest amount of (i) exactly when D ln ρ_k(x)(v) = 0: its rest amount, read in the own units, does not change there along v;
- **on a connected open set of places**, at every place exactly for the bodies whose rest amount, read in the own units, is the same at every place of the set (P3 for its make: for the make that fixes the own units a definition, for every other make ONE-RATE).

The derivation's finding ("holds only for bodies whose rest amount ... is the same at every place") is exact as the carrier's class on a connected set, and narrower than the mathematics pointwise: a body whose rest amount is not the same at every place still needs the same holding force at a place where its rest amount is stationary (K6a). Rule 9: the finding as worded narrows the printed sentence more than the mathematics does; CU-10 gives the exact class.

**The second sentence is also wider than its carrier.** A3.1 with A3.2 holds for every ratio ρ (step 7; Lean `balance_for_every_ratio_anySpace`). So held observations of bodies of different make, alone, cannot fail A3.2: any holding reading w_k is met by ρ_k with C²∇ln ρ_k = w_k − w. They test whether the rest amounts of the makes keep their ratio from place to place (ONE-RATE's gradient). With an independent reading of the ratio at the places compared (clocks of the makes side by side, D1), they test A3.1 with A3.2 (D4). Bodies let go bear on it only through A3.4 with the inertia (A3-M, UNTRACED). The derivation's K-6 says this in its discussion; its "exact text to set beside 3.1 (ii)" covers only the first sentence (CU-10).

**For the author's next release (rule 9, a published sentence wider than its carrier; listed, nothing changed here).** Exact text to set beside 3.1 (ii): "At a place, the holding force per unit rest amount is the same for every body whose rest amount, read in the own units of the observers on platforms, does not change there (for every body, w_k = w + C²∇ln(μ_k/μ), μ the rest amount of the make that fixes the own units); on a connected open set of places, for every body whose rest amount is the same at every place of it: for the make that fixes the own units by definition, for every other make on ONE-RATE. Held bodies of different make test ONE-RATE's gradient, not A3.2, which holds for every ratio; with an independent reading of the ratio at the places compared they test A3.1 with A3.2; bodies let go bear on it through A3.4 with the inertia (A3-M, UNTRACED)."

### 5.2 F2: CLOCKSTEP's P3, and where it is published

**The text.** `doc6\derive\CLOCKSTEP_DERIVATION.md`, Step 1: "That a probe of a given make reads the same rest amount μ in the own units of every place where it is held is the meaning of "his own units" in A3.2 and SA-4 (DEFINITION; anchor: Planck's relation in A4, OBSERVED). See doubt D3 in section 8." Table row P3, same words, DEFINITION. Step 6: "A3.2 converts every energy at a place by the same factor f(T, x). By Step 4, w = C²∇ₓ(ln f) for every probe, whatever its make." All quoted exactly in the derivation.

**The finding is exact.** The own units at a place are one scale per place; one make's rest amount can be fixed at every place by choosing that scale: a definition. For a second make k, "μ_k the same at every place" is then ρ_k = μ_k/μ_inst the same at every place: a statement about the world, ONE-RATE for the pair (k, the make that fixes the own units), in its energy form under A3.1 with A3.2; in its clock form on AXW, PURE, NO-COLL and CLOCK-PROBE (step 8); in its length form (rulers) with the mode's speed besides (step 5, n3). Step 7 shows A3 with the standing-wave axiom does not give it. (When the own unit of energy is fixed by s and the instrument clock, P3 for the instrument make itself holds on AXW, PURE, NO-COLL with CLOCK-PROBE; that is still "a definition for one make".)

**Where P3 is published.** CLOCKSTEP is a working file (it is not among the published copies; the published Lean `Clock.lean` names it as its derivation). P3 for every make reaches published text twice:
1. Document 6, 3.1 (ii), through Step 6 (5.1).
2. **Document 11** ("As Time Along a Body Has No Bound ...", local copy), not found by the derivation. Printed, word for word: the symbol line "[own] read by a clock, ruler or quantum of a given make on its own instruments, the same number at every place (SA-4)"; premise row "P5 | Own units: a clock, ruler or quantum of a given make reads the same own value at every place | DEFINITION (SA-4) | 3.3 (ii), (iii); 3.7"; the same row in 3.7's hypothesis table, with "Without it: no own reading to compare between places"; 3.3 (iii): "B's own clock, rulers and the quanta it carries read their own make values [own]."; 3.7 (i): "At the place of Z, B's own clock, rulers and quanta read their own make values [own], as at every place. Nothing in B's own readings marks Z, A's own surface, or any observer's own surface." The two index pages (`Textbook-Solution-Does-Not-Conserve-Energy\index.html` and `GR-conservation-law-definition\index.html`) print "3.7 Own units: a clock, a ruler or a quantum of a given make reads the same own value at every place; with 3.2, 3.3 and 3.6."

   The exact class: P5 is a DEFINITION for the make that fixes B's own units; for every other make of clock, ruler or quantum that B carries it is ONE-RATE along B's path, which A3 with the standing-wave axiom does not give (step 7). So 3.7 (i)'s first sentence holds as printed for readings in the make that fixes B's own units; for every reading that compares two makes it rests on ONE-RATE (by the derivation's 6c with H2's transfer from the platforms to B at each event: where ∫(w_k − w_inst)·dr = 0 between the places of B's path). SA-4 as published (`AXIOMS_GR_v0.4.html`: "A reading belongs to the observer who makes it. What an observer reads is what his own clocks and rulers give at his own place. A value at another place is the reading of the observer there, converted.") does not state P5. Whether, without ONE-RATE, a reading of B that compares two makes marks Z is not computed (n4). Rule 9: a published premise wider than its label; listed for the author (CU-11). This finding is the checker's and is not independently checked.

---

## 6. The C3 citation, against C3's corrected scope

**What the derivation cites.** Premise row: "C3 | GR3 can fail store by store while the whole obeys SA-5 | DERIVE-ENERGY-C3, UNCHECKED". (S3): "Store by store in motion: DERIVE-ENERGY-C3, step 8 and C3-X (UNCHECKED): stores whose clocks lie on both sides of the centre's leave every reading of the whole at SA-5's, so A-2 store by store is not tested by the whole's motion." Section 0 item 7: "It stops: ... store by store in motion (DERIVE-ENERGY-C3, UNCHECKED)." D6: "store by store in a moving whole: DO-7 (C3's)." n7: "GR3 store by store in motion (C3, UNCHECKED; DO-7)."

**C3 as it stands** (state line 01:28 PST; its section 0 item 8 and section 6, the fixer's words): "With every entry positive, or with every negative entry on the centre's clock, GR3 can fail store by store only where a store's own invariant breaks ((6d), (7b)); on C3-X every store off the centre's clock breaks it (8f). ... Where a negative entry rides off the centre's clock, the invariants can all hold while GR3 fails (7c): there a single store's own momentum, or its laboratory phase rate, decides." And: "The laboratory phase rate decides in every case."

**Verdict: the citation does not use the corrected scope.**
1. The label: C3 is checked (AGREE AFTER CORRECTION, 18 corrections applied); the fixer's additions ((8f), (7c)'s last sentences, the scope sentence) are not yet independently checked. I recomputed the two load-bearing identities of the scope (K10a: (8f) exactly; K10b: in (7c) an entry on the laboratory's clock and one on the centre's clock each keep their own invariant).
2. The members: "both sides of the centre's" is the every-entry-positive half; with a negative entry off the clock both clocks can lie on one side ((8e′)); and (7c), an off-clock part of zero net energy, is not mentioned.
3. The scope: the citation omits that, with every entry positive or every negative entry on the centre's clock, GR3 can fail store by store only where a store's own invariant breaks, so a single store's own energy and momentum decide there (DO-7); and that in (7c) the store's own momentum or its laboratory phase rate decides instead.
4. "Stops": C3 does not show that GR3 stops holding store by store; it shows that the whole's motion does not decide it. On C3's own (6d) (`invariant_store_C3`), with every entry positive and each store keeping its own invariant, every store rides the centre's clock: GR3 holds store by store there. So the summary "It also stops store by store in motion (C3)" DOES NOT AGREE as an unconditional statement. Corrected text: CU-8.
5. Its premises: C3's claim rests on γ-STORE (UNTRACED), VAR (IMPORT) and CARRIED (HYPOTHESIS), and its invariant route on INV-STORE (A3-M for each store, UNTRACED); the derivation's line names γ-STORE and VAR only (CU-9).

---

## 7. Point 5: the author's words

Every quotation compared with the archives (`GR-Dec 3\chris_words\`, `wp10_gr\chris_words_2026-11-12\`): msg_610, msg_139, msg_864, msg_872, msg_886, msg_887, msg_888, msg_1162, msg_1403: **exact**, each labelled HINT. Two points:
- msg_139: its next sentence (4.2) reads Planck's constant on each frame's own ruler; the derivation derives the converted reading. Both hold under A3.2 with RATE; name the reading (CU-2).
- **msg_610, reading U (an alarm, PREMISE_RULE item 8).** The line he answered was about frames in relative motion at one event (RL-1403 (D), quoted by the derivation: "Planck's relation with one constant in both frames gives clock 1/gamma, ruler along 1/gamma, ruler across unchanged ..."). In that setting, conservation held in every frame leaves each make's scale open (SR-L25, first and second), so requiring the same scale for every make violates no conservation law; and (L)'s clause A-2 requires it (the derivation's H2). Under reading U, "Requiring this would violate conservation mass energy" is therefore not derived in his own setting, and the mathematics there sets the hint against A-2's split into clauses. Premises of that result, with labels: SR-L25 (mathematics on a line, GENERAL); A3 in every frame (AXIOM); (L) (AXIOM, core, msg_1007), its anchor msg_609 (HINT), its split into A-1 to A-3 (UNTRACED). Since the split is UNTRACED, the result decides nothing: it is the hint against that premise, and is reported so. The derivation's R2 and (U2) say "No conflict: a condition", which is exact between places (the hint holds there exactly when some Form's constants depend on the place, NOT FIXED) and silent in motion (CU-12). No meaning of his words is changed here; both readings stay open.

---

## 8. Point 6: rule 8

- **The premise named:** GR3, "every clock at one place runs at one rate, whatever it is made of", with A1 (one metric for every observer), and GR1's equal fall written into a metric shared by every carrier. Stated as premises; never used.
- **The mathematics bears on it:** under A3.1 with A3.2, GR3 between places (energy form) and the equal holding force per unit rest amount of every make are one statement (6c; Lean `same_holding_on_connected_iff`); the clock form adds AXW, PURE, NO-COLL and CLOCK-PROBE (CU-13). A3 with the standing-wave axiom gives neither (step 7, general). The burden is on GR3: the derivation says so.
- **What decides:** D1 (frequency ratio (n_k′/n_k)·ρ_kk′, recomputed by K4a), D2, D3, D4 (Δln ρ = ∫Δw·dr/C²), D5 (shift ratio ρ_kk′(P)/ρ_kk′(Q); recomputed: the received frequency converts by Γ(P, Q) for every make, and Γ cancels in the ratio; on RAY's class, arrangements every part of which is still), D6 as corrected (CU-8). "None read in on file" is right. Named here from memory, not a source and not read in: comparisons of co-located clocks of different makes while the clock rate at their place changes (along the Earth's orbit) are reported in the literature; they are of D1's kind, and only their raw readings, with no standard theory inside, could be read in as OBSERVED.
- **Not touched:** the step by which general relativity merges the observers' values into one causal boundary. Right.

---

## 9. Point 7: the pull, in both directions

- **"Does not give", "cannot be derived" (step 7, the law list's ONE-RATE).** Premises listed: A3.1, A3.2, the moment, AXW, and (added here) A3.3 and A3.4's momentum clause. None is general relativity's description taken in silently; the conclusion is carried by a whole class (4.6). It stands.
- **Sentences of the author called shown.** msg_139: enters at step 2's line (f_O·E)(Δτ/f_O) = E·Δτ, from A3.2 with RATE: derived there, in reading (b) (CU-2). msg_610 (U1): "not carried by the conservation laws": derived at step 7 and by SR-L25; (U2): derived only where a Form's energy depends on the place, conditional on NOT FIXED constants; in motion, the alarm of section 7.
- **Toward the textbook.** No standard law fills a gap: PURE, CS-P11, the bridge's rulers and RAY are named with their labels. **Away from the textbook (rule 9).** One place states less than the mathematics: the derivation's finding F1 narrows the published sentence to "the same at every place" where the mathematics gives the wider pointwise class (CU-10). Nothing else is weaker than its carrier.

---

## 10. Point 8: each claimed equivalence, tried both ways by script

| Equivalence | Break attempted | Result |
|---|---|---|
| A3.2's factor = clock rate ⟺ action kept | drop RATE | breaks (K1c, `rate_needed`): RATE is a hypothesis of the iff (CU-1) |
| ONE-RATE between P and Q ⟺ ∫(w_k − w_k′)·dr = 0 | random members, two paths, a loop, a chain | holds (K2f to K2i, `make_ratio_integral`) |
| ratio the same on a set ⟺ w_k = w_k′ on it | a set of two components | needs "connected", which the derivation writes (`same_holding_on_connected_iff`) |
| clocks keep their ratio ⟺ ρ the same | a clock whose mode carries a share c(x) of the rest energy | breaks unless c is the same at every place: CLOCK-PROBE (K8; CU-4) |
| d_O = f_O/f_A ⟺ ∫w_v·dr = 0 | members of step 7 | holds (`anchor_units_iff_vibration_integral`); (W3)'s condition neither necessary nor sufficient (K5d, K5e) |
| K_G: ratio 1 ⟺ λ_G(h_x − h_y) = 0 | ν_G not the same at the two places | breaks: X-m needed (K7b; CU-7) |
| F1: same holding force ⟸⟹ rest amount the same at every place | a rest amount stationary at x only | "only" breaks pointwise (K6a; CU-10) |

---

## 11. The gate, G1 to G10, and GENERAL or SPECIFIC for each result cited

- G1 to G7: as section 8 of the derivation states them; checked. G3 holds after CU-3 (the rulers' class named) and CU-14 (the counterexample frozen in the place, not on a path parameter). G6: U-1R shows at least what U-1 was to show, by calls. G7: the pointwise and connected-set conjuncts are needed for 6c's second bullet and for CU-10's exact text; without them those statements have no Lean carrier.
- G8: N = 1 general (U-1R), S = 0, W = 0, T = 0. CU-14 widens U-1R's conjuncts; it adds no proof.
- GENERAL or SPECIFIC: the deriver's twelve scratch statements GENERAL (`balance_for_every_ratio` GENERAL in its class, a path parameter; its any-space form is the checker's `balance_for_every_ratio_anySpace`, GENERAL); `unique_units`, `three_anchors`, `classify`, `scale_orbit`, `calibrated_units` GENERAL; `indexed_vibration` GENERAL on SPEEDC; `clockStep_from_conservation`, `log_ratio_eq_integral`, `clock_ratio_eq_fdr_integral`, `light_path`, `fixed_amount_conserved_iff_fdr_zero` GENERAL; `bridge_between_two_places` GENERAL in its class (f and the amount read of the place alone; (iii) for still arrangements); `carrier_at_place` GENERAL (every moment; IMPORT CS-P11); `moving_observer_reads` GENERAL (review pending); SR-L25, SR-L26 GENERAL on a line; `ray_frequency_from_crests` GENERAL in its class (still arrangements); `warped_countermodel` a countermodel, cited only. No SPECIFIC result is cited. The checker's eleven statements: GENERAL.

---

## 12. Corrections (id, place, old words, new words, why)

**CU-1** · Section 0, item 1. Old: "and conversely A3.2's factor is the clock rate exactly when the action unit is shared (step 2; msg_139's statement, here derived)". New: "and conversely, given RATE (a duration Δτ of O's clock is Δτ/f_O of A's time), A3.2's factor is the clock rate exactly when one nonzero action, Planck's included, is the same number in A's units (step 2; without RATE the converse fails: an energy factor 2f with durations by 1/(2f) keeps every action; msg_139's statement, here derived in that reading)". Why: K1c, `rate_needed`.

**CU-2** · Step 2, after "For observers on platforms that statement is here DERIVED from A3.2 and, given RATE, equivalent to it." Add: "His next sentence, "This is what we observe when we use the the ruler the photon uses.", reads the constant on each frame's own instruments, which is AN-1's anchor (step 1); what is derived here is that the number is the same after conversion into A's units. Under A3.2 with RATE both hold." Why: the author's words in full (section 7).

**CU-3** · Step 4. Old: "Their value: the bridge's factor along the relative motion and none across it (`bridge_between_two_places` (iii); Document 6 3.3 (iii); for an observer in motion, MOVE's split)." New: "Their value: the bridge's factor along the relative motion and none across it (`bridge_between_two_places` (iii), Document 6 3.3 (iii), for an arrangement every part of which is still; at every moment of an arrangement that changes, `carrier_at_place`, Document 6 3.3 (ii) and (vii), for places with 0 < f(q) ≤ f(p), on special relativity at a place, IMPORT CS-P11, reduced; for an observer in motion, MOVE's split)." The same class in (W2), (W4), (N2) and in the unreviewed-laws line for step 4. Why: section 2 claims every arrangement at a moment; the bridge's own docstring limits (iii) to still arrangements.

**CU-4** · Section 1, a new row: "| CLOCK-PROBE | A clock of make k ticks with a pure mode that carries the make's rest energy, or a share of it that is the same at every place | DEFINITION of "a clock of make k" | step 6b's clock sentence, step 8's last sentence, section 6, D1 |". Step 6b. Old: "for a clock of make k it is, by step 8, the rate of that clock against A's." New: "for a clock of make k (CLOCK-PROBE, with AXW, PURE, NO-COLL) it is, by step 8, the rate of that clock against a clock of the same make at A's place; without CLOCK-PROBE, a clock whose mode carries a share c(x) of the rest energy runs at f·c·μ_k." Old: "So every make has its own clock rate against A, and A3.1 with A3.2 gives each its own clock step with its own work reading." New: "So every make has a clock rate of its own, f_k = f·ρ_k/ρ_k(A), and A3.1 with A3.2 gives each its own clock step with its own work reading; f_k differs from f exactly where ρ_k is not the same, which A3 does not decide (step 7)." Why: K8; the energy statement needs no per-make premise, the clock reading needs this one.

**CU-5** · Step 7, after "A3.4 enters only as the moment (MOMENT) and constrains no ρ." Replace that sentence by: "A3.3 (f·m = 𝓜 for every observer's reading of the complete amount) holds on every member: the probe enters at zero rest amount and changes neither f nor 𝓜. A3.4's momentum clause holds on every member whose ρ is read relative to the arrangement: a common displacement of everything changes no entry, so the forces on the probe and on the arrangement add to zero; it constrains how ρ moves with the arrangement, not ρ at a moment, and every ρ of the place at a moment is the value of such a member. A3.4's "every change acts at once" enters as the moment (MOMENT). The law each observer writes (law (T), on H-P, HINT) is not a premise of this step (n8)." Why: the claim names A3.1 to A3.4; K3c.

**CU-6** · Section 0, item 6. Old: "Without it: the same conversion with the one extra factor **d_O = exp(−∫_A^O (w_v − w_inst)·dr/C²)**, v the registered vibration, inst the make that fixes the own units;" New: "Without it: for the energy and period channels of a pure mode with whole action (AXW, PURE, NO-COLL), the same conversion with the one extra factor **d_O = exp(−∫_A^O (w_v − w_inst)·dr/C²)**, v the registered vibration, inst the make that fixes the own units; for the length channel, d_O times v_mode(O)/v_mode(A) (step 5; n3);" Why: (N1) carries it; K5b.

**CU-7** · Step 10 (S2). Old: "so against every make whose Form's constants do not depend on the place, ONE-RATE fails exactly where λ_G·(h_e(x) − h_e(y)) ≠ 0 (checks G1, G2)". New: "so, with ν_G = v_G/a_G the same number in the own units at the places compared (X-m, NOT FIXED), against every make whose Form's constants do not depend on the place, ONE-RATE fails exactly where λ_G·(h_e(x) − h_e(y)) ≠ 0 (checks G1, G2); with ν_G not the same, the ratio is (ν_G(x)/ν_G(y))·√(F_G(x)/F_G(y))". And its conditional line: "Conditional on λ_G ≠ 0 (NOT FIXED, AN-9), the K_G Form (UNTRACED) and X-m (NOT FIXED)." Why: K7b, `kg_ratio_iff`.

**CU-8** · Step 10: the heading "**Stops holding:**" becomes "**Stops holding, or is not decided:**". (S3). Old: "Store by store in motion: DERIVE-ENERGY-C3, step 8 and C3-X (UNCHECKED): stores whose clocks lie on both sides of the centre's leave every reading of the whole at SA-5's, so A-2 store by store is not tested by the whole's motion." New: "Store by store in motion (DERIVE-ENERGY-C3, checked and fixed; its fixer's additions (8f), (7c) and the scope sentence of its section 6 not yet independently checked): GR3's motion half is not decided store by store by any reading of the whole's motion: on C3-X the stores' clocks lie on both sides of the centre's (every entry positive) or, with a negative entry off the clock, on one side ((8e′)), and in (7c) an off-clock part of zero net energy is not seen, while every reading of the whole is SA-5's. With every entry positive, or with every negative entry on the centre's clock, GR3 can fail store by store only where a store's own invariant breaks ((6d), (7b); on C3-X every store off the centre's clock breaks it, (8f)), and with each store keeping it every store rides the centre's clock; in (7c) every entry keeps its own invariant while GR3 fails, and a single store's own momentum or its laboratory phase rate decides." Section 0 item 7. Old: "store by store in motion (DERIVE-ENERGY-C3, UNCHECKED)." New: "store by store in motion it is not decided by the whole's motion and can fail, only where a store's own invariant breaks when every entry is positive or every negative entry is on the centre's clock, and with every invariant kept in C3's case (7c) (DERIVE-ENERGY-C3, checked and fixed)." D6. Old: "store by store in a moving whole: DO-7 (C3's)." New: "store by store in a moving whole: DO-7, single stores' own energy and momentum (every entry positive, or every negative entry on the centre's clock); in C3's (7c) a single store's own momentum or its laboratory phase rate; the laboratory phase rate decides in every case (C3, section 6)." The brief's summary line "It also stops store by store in motion (C3)" is to read the same way. Why: section 6; C3's (6d) proves GR3 store by store on its class, so "stops" is false as an unconditional statement.

**CU-9** · Section 1, the C3 row. Old: "| C3 | GR3 can fail store by store while the whole obeys SA-5 | DERIVE-ENERGY-C3, UNCHECKED | step 10 (S3) |". New: "| C3 | GR3's motion half is not decided store by store by the whole's motion; with every entry positive or every negative entry on the centre's clock it can fail only where a store's own invariant breaks; in (7c) every invariant can hold while it fails | DERIVE-ENERGY-C3, checked (CHECK-DERIVE-ENERGY-C3, AGREE AFTER CORRECTION, CC-1 to CC-18 applied); the fixer's additions not yet independently checked | step 10 (S3) |". The unreviewed-laws line. Old: "S3 on C3 (UNCHECKED; γ-STORE UNTRACED, VAR IMPORT)." New: "S3 on C3 (checked; γ-STORE UNTRACED, VAR IMPORT, CARRIED HYPOTHESIS; its invariant route on INV-STORE, which carries A3-M for each store, UNTRACED)." The same label in the header line ("UNCHECKED, cited as such") and in n7. Why: section 6, items 1 and 5.

**CU-10** · Section 4 (K-6), section 0 item 8, section 10 R1: the exact class of Document 6's 3.1 (ii). Old (K-6's exact text): "for every body whose rest amount, read in the own units, is the same at every place (P3 for its make; for the make that fixes the own units a definition, for every other make ONE-RATE); for every body, w_k = w + C²∇ln ρ_k (DERIVE-UNITS-A2, step 6)". New: the exact text of section 5.1 of this report, both sentences. Old (section 0 item 8 and R1): "holds for every body whose rest amount, read in the own units, is the same at every place." New: "holds, at a place, for every body whose rest amount, read in the own units, does not change there; on a connected open set of places, exactly for the bodies whose rest amount is the same at every place of it." Why: K6a; `same_holding_iff_ratio_stationary`, `same_holding_on_connected_iff`; rule 9 (the finding narrowed the printed sentence more than the mathematics).

**CU-11** · Section 4, a new item K-8, and section 10, a new item beside R1: Document 11's P5, its symbol [own], its 3.3 (iii) and 3.7 (i), and the two index pages' 3.7 line, with the words and the exact class of section 5.2 of this report. Law list: P5 added beside "P3 for every make". Why: the same premise as P3 for every make, published, labelled DEFINITION (SA-4), while SA-4 as published does not state it.

**CU-12** · Section 5 (U2) and section 10 R2. After "This is a condition, not a conflict: ..." add: "In the setting of the line msg_610 answers (RL-1403 (D): frames in relative motion at one event), conservation held in every frame leaves each make's scale open (SR-L25 first and second), so requiring the same scale for every make violates no conservation law, and (L)'s clause A-2 requires it (H2). Under reading U this is the hint against A-2's split into clauses (UNTRACED; (L) AXIOM, core, msg_1007; its anchor msg_609 HINT): an alarm under PREMISE_RULE item 8, reported as the hint against that premise; the mathematics does not decide it." In R2, "No conflict" becomes "No conflict between places; in motion, the alarm above." Why: section 7.

**CU-13** · Section 6 (rule 8), GR3. Old: "**GR3 between places and the equal holding force of every make per unit rest amount are one statement under A3.1 with A3.2.**" New: "**GR3 between places, in its energy form (the rest amounts of the makes, read in the own units, keep their ratio), and the equal holding force of every make per unit rest amount are one statement under A3.1 with A3.2; in its clock form, on AXW, PURE, NO-COLL and CLOCK-PROBE besides (step 8).**" Why: K8.

**CU-14** · Section 7, card U-1R. Old: "(d) the general counterexample: for every ρ with a derivative and ρ ≠ 0, the probe ρ·μ₂ meets the balance with w₂ + c²ρ′/ρ;" New: "(d) the general counterexample, in every real normed space of places, in `BalanceOn`'s form: HasFDerivAt (f·μ₂) ((f x·μ₂ x/c²)•W₂) x and HasFDerivAt ρ ρ′ x with ρ x ≠ 0 give HasFDerivAt (f·(ρ·μ₂)) ((f x·(ρ x·μ₂ x)/c²)•(W₂ + (c²/ρ x)•ρ′)) x (scratch: `balance_for_every_ratio_anySpace`, CHECK-DERIVE-UNITS-A2); (a′) at one place: W₁ = W₂ ⟺ the derivative of ln(f·μ₁) − ln(f·μ₂) there is zero (`same_holding_iff_ratio_stationary`); (c′) on an open preconnected set: W₁ = W₂ at every place ⟺ ln(f·μ₁) − ln(f·μ₂) the same at every place (`same_holding_on_connected_iff`);" G7 line: add "(a′) and (c′) carry 6c's second bullet and K-6's exact text." Why: section 11; the scratch (d) is on a path parameter while step 7 and Part I's balance are in the place; 6c's second bullet had no carrier.

**CU-15** · Section 9, two new items: n8 and n9 of section 13 of this report. Why: two statements not yet understood that bear on the reach of step 7 and on Document 11.

None of these weakens a result. CU-3, CU-7 and CU-8 state a class or a condition that the carrier already has (CU-8 corrects an overstatement that C3's own (6d) refutes); CU-10 widens a narrowing; CU-1, CU-4, CU-13 name hypotheses already used; CU-5, CU-14 add carriers. Each narrowing (CU-3, CU-7, CU-8) is listed for the author in section 14.

---

## 13. What is not yet understood (exact; nothing offered to close it)

- **n8 (from 4.6).** Whether A3.4's momentum clause, with the law each observer writes (law (T), on H-P, HINT) as the only coupling between a probe and the arrangement, restricts ρ. On the members of step 7 the reaction to the term C²·f·μ·∇ln ρ of the force on the probe is carried by the arrangement through ρ's dependence on its configuration; law (T)'s sourcing is linear in the probe's amount (Document 6, 3.1 (vii)) and carries no such term. Not computed in the derivation or here.
- **n9 (from 5.2).** Whether, without ONE-RATE, a reading of B (Document 11) that compares two makes marks Z: it changes along B's path by exp(∫(w_k − w_inst)·dr/C²) on the platforms it passes, and no work reading is defined at Z, where there is no platform. Not computed.
- The derivation's n1 to n7 stand as written, n7 with CU-9's label.

---

## 14. For the author (listed; nothing to answer unless you choose to)

1. **Document 6, 3.1 (ii), for your next release** (rule 9: a published sentence wider than its carrier). Printed: "The holding force per unit rest amount is the same for every body at a place: the conclusion of (i) holds for every rest amount of the probe and does not depend on it. The observations of bodies of different make held or let go at a place are a test that axiom A3.2 passes or fails." Its carrier, `probeEntry`, takes one rest amount μ for every place. The exact statement: at a place, the same holding force per unit rest amount for every body whose rest amount, read in the own units, does not change there; on a connected open set, for the bodies whose rest amount is the same at every place of it (for the make that fixes the own units by definition, for every other make on ONE-RATE); and held bodies of different make test ONE-RATE's gradient, not A3.2. The full text to set beside it is in section 5.1. This narrows a printed sentence to what its carrier and the mathematics give; the replacement contains the printed sentence as the case of a rest amount that is the same at every place.
2. **Document 11, P5, [own], 3.3 (iii), 3.7 (i), and the 3.7 line of the two index pages** (rule 9; the checker's finding, not yet independently checked). "Own units: a clock, ruler or quantum of a given make reads the same own value at every place", labelled DEFINITION (SA-4), is a definition for the make that fixes B's own units and, for every other make B carries, the premise ONE-RATE, which the conservation laws with the standing-wave axiom do not give. SA-4 as published does not state it. Text in section 5.2.
3. **msg_610, an alarm under reading U.** In the setting of the line you answered (frames in relative motion at one event), conservation does not forbid the same scale for every make, and (L)'s clause A-2 requires it. Under reading U your sentence "Requiring this would violate conservation mass energy" stands against A-2's split into clauses, which is UNTRACED; the mathematics does not decide it. Between places your sentence holds exactly where some Form's constants depend on the place (λ_G ≠ 0 or X-m, both NOT FIXED). Neither reading of your words is chosen here.
4. **Narrowings made by this check** (rule 9, in so many words): CU-3 states that the size conversion of step 4 holds on the bridge's class for still arrangements and, at every moment, on `carrier_at_place` with special relativity at a place (IMPORT, reduced); CU-7 adds X-m to the K_G condition; CU-8 replaces "stops holding store by store in motion" by "not decided by the whole's motion, and can fail" (C3's own (6d) shows GR3 store by store holds when every entry is positive and each store keeps its own invariant). Each states the carrier's class; none removes a result.

**For Codex:** none (clock rates, GR3 and the published findings are Claude's).

---

## 15. Unfounded objections (the standing addition), with the place that answers each

The derivation's own list (section 10), checked: each answer holds at the place named.
1. "A3.2 converts every energy at a place by one f, so GR3 is inside A3": step 2, step 7, K-7 (here K3a, K3d, `balance_for_every_ratio_anySpace`, `closed_tour_A31`).
2. "The clock step was derived for every probe, so every probe falls alike": step 6a, K-6 (`probeEntry` takes one μ for every place); the let-go form needs A3-M.
3. "A ratio that changes with the place gives a machine that creates energy": step 7, checks C2, C3 (here 200 tours, K3d; `closed_tour_A31`).
4. "The standing-wave axiom fixes each clock's frequency": step 8 (it fixes E/ω, not E; K3b).
5. "Equal-release readings already show ONE-RATE": section 6, D3.
6. "Without ONE-RATE, s or C would change from place to place": steps 2, 3, 5, (N4).
7. "(L) gives ONE-RATE everywhere": (H2); SECONDARY v0.6, line 213 ("It gives nothing that joins the readings of frames at different places").
8. "The result depends on which make fixes the own units": 6d.
9. "This weakens Document 6": R1, G6 (with CU-10, the corrected class is wider than the derivation's wording).

Added by this check:

10. "Momentum conservation (action equals reaction) forces the same holding force per unit rest amount for every make": answered for A3 by CU-5 (K3c: on every member with ρ read relative to the arrangement, the forces add to zero); with law (T) as the only coupling, not yet understood (n8). Not an objection that refutes step 7.
11. "f_k is only a renaming: A3.2 has one f, so no make has a clock rate of its own": 6b with CU-4 (A3.2's one f converts every energy; f_k is make k's entry per unit rest amount, and on CLOCK-PROBE the rate of its clock).
12. "Document 6 already limited 3.1 (ii) to constant rest amounts by 'every μ ≠ 0'": 5.1 (that phrase ranges over the value of one number; the sentence says "every body").
13. "The counterexample is one chosen case": 4.6 (a whole class: every arrangement, every make that meets its balance, every ρ > 0, in every real normed space: `balance_for_every_ratio_anySpace`).
14. "C3 shows GR3 fails store by store, so ONE-RATE fails in motion": section 6 (C3 shows the whole's motion does not decide it; its (6d) proves GR3 store by store on its class).

---

## 16. Files

- This report: `T\docs\units-distance-velocity\reviews\CHECK-DERIVE-UNITS-A2.md`.
- Scripts and logs: `T\docs\units-distance-velocity\reviews\check_derive_units_a2_scripts\`: `check_units_a2.py` and `check_units_a2_output.txt` (33 checks, ALL CHECKS PASS; run `python -I -B -X utf8 check_units_a2.py`); `CheckUnitsA2.lean` and `CheckUnitsA2_output.txt` (11 statements, exit 0, `propext`, `Classical.choice`, `Quot.sound`; run `lake -d LEAN\gemini env lean CheckUnitsA2.lean`); `scan_doc11.py` (reads the published local copies by file-name prefix, used for sections 5.1 and 5.2).
- Working copies, with the copies of the deriver's script and Lean rerun for comparison: `LEAN\patterns_codex2\check_derive_units_a2\` (`deriver_copies\`).
