# CHECK-PUBLISHED-F1-F2 · The independent check of findings F1 and F2 on published documents

**State (Sunday 6 December 2026, written 02:31 PST, by `date`).** GR_PROMPT.md read; PHYSICS_RULES (rules 7 to 14, handed at start), PROOF_GATE.md read whole; THEORY_STEP_BRIEFS T2 with T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points), the standing addition of 6 December 00:13 (section 12 below) and the search limits of `specs\SERIES_WAVE_1_MESSAGES.md` (01:15, 01:52). I did not make the findings. DONE: every printed text found by my own script in the published clone (`SITES\general-relativity`, HEAD 5f7e2ce, 5 December 22:04) and compared line by line with the local copies in GR-Dec 3 (identical text for Documents 6, 11 and the axioms page); the Lean carrier read in the gemini root and in the public lean-proofs clone at the tags Document 6 links (`gr-site-v2.23.0`, `gr-site-v2.24.0`: `probeEntry` takes one `μ : ℝ` in both); the checker's three statements read; my own Lean (21 statements, my own proofs, Part I's `Clock.lean` imported and called, never re-proved; `lake -d LEAN\gemini env lean CheckPublishedF1F2.lean`, exit 0, no `sorry`, axioms `propext`, `Classical.choice`, `Quot.sound` only, 22 deprecation warnings and no other) and my own script (21 checks, ALL PASS: sympy exact on generic functions of three distance coordinates, mpmath at 60 digits, 300 closed tours in exact rationals). About 330 KB read, most at the lines used. VERDICTS: **F1 AGREE AFTER CORRECTION** (the finding is right; its replacement's second sentence is wider than the mathematics in "not A3.2" and leaves out a true wider statement, the loop test; its first sentence leaves out three true wider statements). **F2 AGREE** (independently checked; the class is exact), with four additions: SA-4's own source lists GR3 as not included; eleven more places of Document 11 carry the same premise; the derivation's fix of the 3.7 table cell misquotes the page; and part of n9 is now computed. Nothing published changed; the derivation not touched. NEXT: the fix round of DERIVE-UNITS-A2 takes CP-1 to CP-7 (section 10); the release texts (sections 4 and 5) go to the author. `check_words.py` on this file: its only hits are the names of items of the working list (rule 8, rule 9, rules 7 to 14); no other listed word. `check_numbers.py`: APPROX 0; VALUE 7 (outputs of test functions in section 3, which carry no claim, and a file version); CHOICE 21 (labels and the numbers of places listed, pointwise statements "at one place", the pair inside "the same for every body", and quotations of the carrier and of general relativity's premises); the release texts of 4.6 and 5.7 use no chosen number.

---

## 0. Verdicts

| # | Statement | Verdict | Where |
|---|---|---|---|
| F1 | Document 6, 3.1 (ii), first printed sentence, is wider than its carrier; its class is bodies whose rest amount does not change at the place (pointwise), the same at every place of a connected open set | AGREE (the pointwise and connected classes recomputed in Part I's own definitions); widened by CP-1 | 4.1 |
| F1′ | The second printed sentence is wider than its carrier | AGREE | 4.2 |
| F1-R1a | "At a place, the holding force per unit rest amount is the same for every body whose rest amount, read in the own units of the observers on platforms, does not change there" | AGREE AFTER CORRECTION: exact for (i)'s holding force; the pairwise and the per-direction statements, true and wider, are left out; "whatever its value" keeps the printed "does not depend on it" in sight | 4.3 |
| F1-R1b | "(for every body, w_k = w + C²∇ln(μ_k/μ), μ the rest amount of the make that fixes the own units)" | AGREE | 4.3 |
| F1-R1c | "on a connected open set of places, for every body whose rest amount is the same at every place of it" | AGREE AFTER CORRECTION: the clause as written holds on every open set; "connected" is needed only for "exactly"; on every open set the exact class is "the same near each place of it" | 4.3 |
| F1-R1d | "for the make that fixes the own units by definition, for every other make on ONE-RATE" | AGREE | 4.3 |
| F1-R2a | "Held bodies of different make test ONE-RATE's gradient, not A3.2, which holds for every ratio" | AGREE AFTER CORRECTION: exact AT A PLACE; without "at a place" it is wider than the mathematics: held bodies carried round a closed path test A3.1 with A3.2 | 4.4 |
| F1-R2b | "with an independent reading of the ratio at the places compared they test A3.1 with A3.2" | AGREE (D4 recomputed); its clock instance rests on CLOCK-PROBE, AXW, PURE, NO-COLL | 4.4 |
| F1-R2c | "bodies let go bear on it through A3.4 with the inertia (A3-M, UNTRACED)" | AGREE AFTER CORRECTION (words: name what "it" is) | 4.4 |
| F1-S | The check's support, 5.1: "held observations of bodies of different make, alone, cannot fail A3.2: any holding reading w_k is met by ρ_k with C²∇ln ρ_k = w_k − w" | DOES NOT AGREE as written: only readings whose difference integrates to zero round every closed path are met (`nonzero_loop_meets_no_balance`; checks F1-g, F1-h) | 4.4 |
| F1-C | The replacement contains the printed sentences as special cases | AGREE: sentence 1 at μ′ = 0, any value; sentence 2 through R2b with the ratio read as the same at every place | 4.5 |
| F2 | Document 11's P5 is a definition only for the make that fixes B's own units; for every other make B carries it is ONE-RATE, which A3 with the standing-wave axiom does not give; SA-4 as published does not state it | AGREE (independently checked) | 5.1 |
| F2-s2 | "...which A3 with the standing-wave axiom does not give (step 7)" | AGREE AFTER CORRECTION: "and does not exclude" (a model each way, recomputed) | 5.2 |
| F2-s3 | "3.7 (i)'s first sentence holds as printed for readings in the make that fixes B's own units; for every reading that compares two makes it rests on ONE-RATE ... where ∫(w_k − w_inst)·dr = 0 between the places of B's path" | AGREE; the transfer at each event is (L)'s clause A-2 (AXIOM, core; its split UNTRACED) | 5.3 |
| F2-s4 | "SA-4 as published ... does not state P5" | AGREE, and stronger: SA-4's source names one make and lists GR3 under "Not included" | 5.1 |
| F2-s5 | "Whether, without ONE-RATE, a reading of B that compares two makes marks Z is not computed (n9)" | AGREE AFTER CORRECTION: for every surface at places of platforms it is now computed (no jump, for an arrangement every part of which is still; a reading that is the same on one side and different on the other neither given nor excluded); at Z it stays not computed | 5.4 |
| F2-K8 | The derivation's fix note to K-8: "the local copy prints the column 'Without it' with the cell '(a) no own reading to compare between places'" | DOES NOT AGREE with the page: line 895 prints With it "(i), (a)" and Without it "no own reading to compare between places"; the checker's first rendering was right | 5.5 |
| F2-W | The printed cell "Without it: no own reading to compare between places" | says LESS than the mathematics (rule 9 on the published page): without ONE-RATE, own readings in one make compare by definition, and readings that compare different makes compare by exp(∫(w_k − w_inst)·dr/C²) | 5.6 |

---

## 1. The printed texts, word for word

All from the published clone; the local copy in GR-Dec 3 prints the same text at the same lines (`extract_texts.py`: "text identical line by line: True" for Documents 6, 11 and the axioms page). Paths: SITE = `...\general-relativity\Relativity\Textbook-Solution-Does-Not-Conserve-Energy\`.

**Document 6** (SITE `Document_6_The_Conservation_Laws_Give_the_Field_Equations.html`; local `GR-Dec 3\` same name)
- Line 576, 3.1 (ii), id `r61-ii`, heading line 575 "(ii) The same holding force for every body": "The holding force per unit rest amount is the same for every body at a place: the conclusion of (i) holds for every rest amount of the probe and does not depend on it. The observations of bodies of different make held or let go at a place are a test that axiom A3.2 passes or fails."
- Line 577: "Carried by (i), for every μ ≠ 0; no proof of its own."
- Line 573, (i)'s carrier line: "... Class every clock rate, every work reading, every set of moments and places, every rest amount μ ≠ 0. ..."

**Document 11** (SITE `Document_11_As_Time_Along_a_Body_Has_No_Bound_Where_the_Clock_Rate_Is_Zero_and_Runs_the_Other_Way_Past_It_in_Every_Continued_Account_of_an_Observer_in_Free_Motion.html`; local the same name in GR-Dec 3)
- Line 632, the symbol (section 3's label line): "[own] read by a clock, ruler or quantum of a given make on its own instruments, the same number at every place (SA-4)"; line 1265 (definitions): "[A], [P], [C], [own], [def] | whose reading a quantity is | ... read on the object's own instruments; ..."
- Line 1432, P5: "P5 | Own units: a clock, ruler or quantum of a given make reads the same own value at every place | DEFINITION (SA-4) | (A3 item: empty) | 3.3 (ii), (iii); 3.7"
- Line 895, 3.7's hypothesis table, columns Hypothesis | Label | With it | Without it: "Own units: a clock, ruler or quantum of a given make reads the same own value at every place | DEFINITION (SA-4) | (i), (a) | no own reading to compare between places"
- Line 719, 3.3 (iii): "B's own account. B's own clock, rulers and the quanta it carries read their own make values [own]." Its carrier, line 721: "... special relativity at a place IMPORT, reduced (L2); own units DEFINITION (SA-4)."
- Line 869, 3.7 (i): "At the place of Z, B's own clock, rulers and quanta read their own make values [own], as at every place. Nothing in B's own readings marks Z, A's own surface, or any observer's own surface. The observers on platforms that B passes just before Z move relative to B at a speed that tends to C (γ_B = e_B/f without bound), and none is at Z." Carrier, line 870: "Carried by DEFINITION own units (SA-4); the carrier's own account (carrier_at_place PROVED)."
- Line 328 (the claim box, "In mathematics"): "3.7 Own units: a clock, a ruler or a quantum of a given make reads the same own value at every place; with 3.2, 3.3 and 3.6."
- Further places that carry the same premise, not named in the finding: line 342 (Requires: "SA-4 (own units)"); line 541 (section 1, not load bearing: "B's own clock, rulers and quanta read their own values at Z as everywhere: nothing in B's own readings marks Z or any observer's surface."); line 620 (2.7: "No reading of an object's own instruments marks any surface it passes."); line 878 (3.7 (iii)'s carrier: "own units DEFINITION"); line 883 (3.7 (iv): "(a) no reading of an object's own instruments marks any surface it passes, A's Z, any observer's own surface and its own included ((i));"); line 1118 (the chain: "include own_units, special_relativity_at_a_place — SA-4; SA-5 (IMPORT, reduced)"); line 1170 ("3.7 Own units, and the results of 3.3 and 3.6 | no Lean statement of its own"); line 1412 (appendix: "Premises: own units (SA-4); ... Read as a statement that no reading of the object's own instruments marks the surface it passes, they hold for every object and every surface."); line 1497 (A.7: "no such reading marks any surface it passes"); line 1513 (listed under "Shown with no hypothesis past Z": "no reading of an object's own instruments marks any surface (3.7 (i))").
- Line 2044, a related use, NOT checked here: the docstring of `registration_edge_of_every_observer` shown on the page: "`ε` and `E_cap` are own readings, the same number in every observer's own units (DEFINITION, SA-4, for `ε` through Planck's constant; for `E_cap` by its definition as one symbol for every observer's own units, CHECK-BOUNDARY C5)."

**The two index pages** (`...\general-relativity\GR-conservation-law-definition\index.html` and SITE `index.html`), line 421 in each: "3.7 Own units: a clock, a ruler or a quantum of a given make reads the same own value at every place; with 3.2, 3.3 and 3.6."

**The axioms page v0.4** (SITE `AXIOMS_GR_v0.4.html`; local the same name in GR-Dec 3)
- Line 79, SA-4: "A reading belongs to the observer who makes it. What an observer reads is what his own clocks and rulers give at his own place. A value at another place is the reading of the observer there, converted. At the place p: dτ = f(p) · dt and dℓ = B(p) · dx. An energy E read there comes to f(p) · E in A's units."
- Line 77, FD: "... Inside a frame, N clocks of the same make, at N places of it, run at the same rate. ..."
- SA-4's source, `LEAN\patterns\reports\unified\axioms_premises\SECONDARY_AXIOMS_v0.6.md` (a working file, not published), line 321: "A frame's readings are what its own clocks and rulers of one make give at its own places."; lines 326 to 328: "**Not included:** ... "every clock at one place runs at one rate, whatever it is made of" (GR3);"; line 332: "**Derivable:** it is a definition."

**The Lean carrier** (`LEAN\gemini\Proofs\General\Clock.lean`, identical to the lean-proofs clone's HEAD; the same at the tags `gr-site-v2.23.0` and `gr-site-v2.24.0` that Document 6 links):
- Lines 115 to 119: `noncomputable def probeEntry (S : Setting) (f : ℝ × E3 → ℝ) (μ : ℝ) (p : ℝ × E3) : ℝ := μ * S.c ^ 2 * f p` (one number μ for every place).
- Lines 130 to 132: `def BalanceOn ... (μ : ℝ) (D) : Prop := ∀ p ∈ D, HasFDerivAt (fun y : E3 => probeEntry S f μ (p.1, y)) ((f p * μ) • w p) p.2`.
- Line 330 (323 at v2.23.0): `clockStep_from_conservation ... (μ : ℝ) (hμ : μ ≠ 0) (D) (hbal : BalanceOn S f w μ D)`.
- The checker's statements (`...\docs\units-distance-velocity\reviews\check_derive_units_a2_scripts\CheckUnitsA2.lean`, identical to its working copy): `same_holding_iff_ratio_stationary` (line 82; one place, W₁ = W₂ ⟺ the derivative of ln(fμ₁) − ln(fμ₂) is zero), `same_holding_on_connected_iff` (line 102; open preconnected set), `balance_for_every_ratio_anySpace` (line 180). Read; each says what the check says it says. None is called by my Lean.

---

## 2. The premises, audited before any recomputation

| Id | Premise as used | Label | Where |
|---|---|---|---|
| A3.1, A3.2 | The complete amount the same at every moment; an energy read at a place comes to f·E in A's units | AXIOM (axioms page; DEFINITION in `Clock.lean`) | F1, F2 |
| MOMENT | Configurations at one moment compared; the holder's work the only exchange | AXIOM A3.4 with the stub at-once, HINT for the named time | F1, F2 |
| SA-4 | A reading belongs to its observer; own clocks and rulers of ONE make (source v0.6, line 321) | DEFINITION | F2 |
| CLASS | Each make's rest amount, read in the own units, is a function of the place at the moment (DERIVE-UNITS-A2, section 2) | DEFINITION of the class | F1 loop test, F2 |
| AXW | A wave exists exactly when J = n·s | AXIOM | F2 step 7 |
| A-2 | (L)'s clause: at one event, frames in uniform relative motion have the same constants and body functions | AXIOM (core, msg_1007); its split into clauses UNTRACED | F2 (B's readings from the platforms' at each event) |
| CLOCK-PROBE, PURE, NO-COLL | A clock of make k ticks with a pure mode carrying a fixed share of the make's rest energy; J = E/ω; the whole numbers kept | DEFINITION; mathematics on the Form; HYPOTHESIS | the clock form of D1 only |
| A3-M | The inertia clause | UNTRACED | bodies let go only |
| ONE-RATE | The ratio of two makes' rest amounts, read in the own units, the same at every place | PREMISE under examination; no step called DERIVED uses it | throughout |
| GR1, GR3, the paper's A1 | Equal fall with one universal G and λ_G = 0; one clock rate for every make at a place; one metric for every observer | IMPORT, comparison side only | section 6 |

Nothing comes in silently of the kinds the template lists: no one number for the amount of energy carried between observers; no zero divergence; no description of a region taken from general relativity; no straightest paths; no delay; no place singled out (L does not occur; Z is named by f = 0, as Document 11 names it; there is no difference between inside and outside L); no older document used as a source (CLOCKSTEP and SECONDARY v0.6 are cited only as the places where P3 and SA-4's source stand).

**Law list.** (a) "The holding force per unit rest amount is the same for every body at a place" (Document 6): investigated; passes criterion 1 for bodies whose rest amount does not change at the place, and for the make that fixes the own units by definition; for every other make it is ONE-RATE's energy form. To the author (section 11). (b) P5 of Document 11: a definition for one make; ONE-RATE for every other. To the author. (c) "No reading of an object's own instruments marks any surface it passes" (Document 11, seven places): a law; passes for readings in one make; for readings that compare different makes it rests on ONE-RATE (section 5.4). To the author. (d) ONE-RATE: stays on the list. (e) GR1, GR3: general relativity's premises, never used.

**Unreviewed laws and imports my results rest on:** for F2's readings of B, (L)'s clause A-2 (its split UNTRACED); for D1's clock form, CLOCK-PROBE; for bodies let go, A3-M (UNTRACED). Otherwise none.

---

## 3. Recomputation, my own

**Lean** (`CheckPublishedF1F2.lean`; working copy `LEAN\patterns_codex2\check_published_f1_f2\`, copy in `reviews\CHECK-PUBLISHED-F1-F2_work\`). How: `lake -d LEAN\gemini env lean CheckPublishedF1F2.lean` from my folder (no `lake build`, nothing written in any root); imports `Mathlib` and `Proofs.General.Clock` from the gemini root's existing build; exit 0; each of the 21 statements prints `[propext, Classical.choice, Quot.sound]`; sha256 3c18068075b3954e48209c1425592233321dce8f6a232608cdcba7dedf415556. Statements:

| Name | What it proves | Class |
|---|---|---|
| `carrier_reading_independent_of_value` | Part I's `BalanceOn` with μ₁ holds exactly when with μ₂ (μ₁, μ₂ ≠ 0): the printed first sentence, in its carrier's class (a call of `balanceOn_iff_clockStepOn`) | GENERAL |
| `varying_rest_amount_reading` | In Part I's definitions: a body with rest amount μ(y) meeting A3.1 with A3.2 at p has the reading W = w + (C²/μ)·μ′ | GENERAL (E3, the allowed case) |
| `varying_rest_amount_same_iff`, `..._along_iff` | W = w exactly when μ′ = 0; along v, exactly when μ′v = 0 | GENERAL |
| `reading_from_clock_step` | The same in every real normed space | GENERAL |
| `pair_reading_difference`, `pair_same_along_iff` | Two bodies: W₁ − W₂ = C²·D(ln μ₁ − ln μ₂); the same along v exactly when that derivative along v is zero | GENERAL |
| `zero_deriv_iff_locally_const`, `zero_deriv_iff_const_connected`, `entries_log_ratio` | On every open set: derivative zero ⟺ the same near each place; on a connected open set ⟺ the same at every place | GENERAL |
| `same_holding_open_iff_locally_same_ratio`, `same_holding_connected_iff_same_ratio` | On every open set (connected or not), the same holding force at every place ⟺ the ratio the same near each place; on a connected open set ⟺ the same at every place | GENERAL |
| `closed_path_reading_integral_zero`, `nonzero_loop_meets_no_balance` | Round every closed path on which a body meets A3.1 with A3.2, the integral of its holding reading is zero; a reading with a nonzero integral round a closed path meets the balance for no positive rest amount that is a function of the place | GENERAL |
| `balance_scaled`, `every_reading_met_at_a_place` | Every ratio gives a member; at one place every covector W₂ is the reading of a body ρ·μ, ρ > 0 | GENERAL |
| `step7_neither_gives_nor_excludes`, `axw_kept`, `closed_tour_telescopes` | Step 7, a model each way (ρ ≡ 1; every ρ > 0, the ratio differing wherever ρ does); J = E/ω kept; A3.1 on every closed tour | GENERAL |
| `markRatio`, `marking_member` | For every differentiable σ: a member whose ratio is 1 where σ ≤ 0 and above 1 where σ > 0 | GENERAL (every surface σ = 0, every arrangement, every make) |
| `cross_make_ratio_continuous_along_path` | Where both makes meet the balance, the ratio of their entries along every continuous path is continuous: no jump, with or without ONE-RATE | GENERAL |

**Script** (`check_published_f1_f2.py`, run `python -I -B -X utf8 check_published_f1_f2.py`, output `check_published_f1_f2_output.txt`, ALL CHECKS PASS (21); the test functions test identities and carry no claim; numbers shown to 30 digits, computed at 60):

| Check | What | Result |
|---|---|---|
| F1-a, F1-b, F1-c | W = w + C²∇ln μ for generic f, μ; along v zero exactly when ∇μ·v = 0; a rest amount μ₀ the same at every place needs w, whatever μ₀ | pass |
| F1-d | W₁ − W₂ = C²∇ln(μ₁/μ₂) | pass |
| F1-e | μ = μ₀·exp(φ), φ with every quadratic and cubic coefficient symbolic and gradient zero at p: the same reading at p, a different one elsewhere | pass |
| F1-f | An open set of two pieces, ratio 1 on one and 2 on the other: gradient zero on the set, ratio not the same at every place | pass |
| F1-g, F1-h | curl(C²∇ln ρ) = 0 for every ρ; round a closed loop the gradient part integrates to −2.3·10⁻⁶² (zero at 60 digits) and a part with curl to 0.753982236861550377231034411987 = 2κ × area | pass |
| F1-i | At one place every covector is met by ρ = exp((W₂ − W)·(r − p)/C²) | pass |
| F1-j | D4: ln(ρ(Q)/ρ(P)) = ∫Δw·dr/C² on a straight and a curved path: both −0.00283610080149075535218799723309 | pass |
| F1-k | D5: the ratio of two makes' shifts is ρ(P)/ρ(Q); Γ = f_P/f_Q cancels | pass |
| F2-a, F2-b | Step 7: ρ ≡ 1 keeps W; every ρ gives W + C²∇ln ρ; (ρE)/(ρω) = E/ω | pass |
| F2-c | 300 closed tours, 2 to 10 places, 2 to 6 makes, exact rationals: work + final entry = first entry; 271 end with another entry, the difference taken as work | pass |
| F2-d | A3.4: the entry a function of the probe's place relative to the arrangement; the two forces add to zero | pass |
| F2-e | B's cross-make reading changes along its path by exp(∫(w_k − w_inst)·dr/C²) (0.997167917133067323423065973572 on the test path); constant with ONE-RATE | pass |
| F2-f, F2-g, F2-h | h(s) = exp(−1/s) and four derivatives tend to 0 at 0⁺; the marking member meets the balance with W + C²h′(σ)∇σ; along a path crossing σ = 0 the reading is exactly 1 on one side (13 samples) and above 1 at every sample on the other (28) | pass |
| F2-i, F2-j | Changing the make that fixes the own units divides every ratio by ρ_k: the own units fix ONE make; a make read on an instrument of its own make reads 1 everywhere and compares no two makes | pass |

---

## 4. F1: Document 6, 3.1 (ii)

### 4.1 The first printed sentence against its carrier

The carrier, (i), is `clockStep_from_conservation` on `BalanceOn S f w μ D`, with `probeEntry` taking ONE rest amount μ for every place (section 1). "For every μ ≠ 0" ranges over the value of that one number. `carrier_reading_independent_of_value` proves exactly what the carrier gives: for bodies whose rest amount, read in the own units, is the same at every place of D, the reading does not depend on its value. The sentence says "every body". For a body whose rest amount changes with the place, `varying_rest_amount_reading` (in Part I's own definitions) gives W = w + (C²/μ)·μ′. **So the printed sentence is wider than its carrier: AGREE.** The exact class: at a place, (i)'s reading exactly when μ′ = 0 there (`varying_rest_amount_same_iff`); along a direction, exactly when μ′v = 0 (`..._along_iff`); on a connected open set at every place exactly when the rest amount is the same at every place of it. A rest amount that is stationary at a place and not the same elsewhere needs (i)'s reading at that place (F1-e): the pointwise class is wider than the connected-set class, as the check says.

### 4.2 The second printed sentence against its carrier

"The observations of bodies of different make held or let go at a place are a test that axiom A3.2 passes or fails." The carrier is (i) for every constant μ. Bodies of different make held at a place: every reading a second make shows there is met by A3.1 with A3.2 with some ratio (`every_reading_met_at_a_place`). So at a place the observation can fail only P3 for every make (ONE-RATE's gradient), not A3.2. **AGREE: wider than its carrier.**

### 4.3 The replacement, first sentence

- **R1a.** Exact for "(i)'s holding force". Left out, and true: (1) the pairwise form, which is what "the same for every body" says read as a relation among bodies: two bodies need the same holding force per unit rest amount along a direction at a place exactly when the ratio of their rest amounts does not change along it there (`pair_same_along_iff`; F1-d); two bodies whose rest amounts both change, with the same logarithmic gradient, need the same holding force as each other and not (i)'s; (2) the per-direction form; (3) the printed "does not depend on it" is kept only implicitly. AGREE AFTER CORRECTION (CP-1).
- **R1b.** w_k = w + C²∇ln(μ_k/μ): `varying_rest_amount_reading`, `reading_from_clock_step`; F1-a. AGREE. It is A3.1 with A3.2 for every body, C²∇(f·μ_k) = f·μ_k·w_k, with no per-make premise.
- **R1c.** "On a connected open set of places, for every body whose rest amount is the same at every place of it": the clause states only "for every body whose rest amount is the same", which holds on every open set, connected or not; "connected" is needed only for "exactly". The exact class on every open set: the bodies whose rest amount is the same near each place of it (`same_holding_open_iff_locally_same_ratio`; F1-f shows two pieces with different constant ratios). AGREE AFTER CORRECTION (CP-1).
- **R1d.** For the make that fixes the own units by definition (P3-ONE); for every other make "the same at every place" is ONE-RATE for that pair in its energy form; between places it holds exactly where ∫(w_k − w)·dr = 0 (DERIVE-UNITS-A2, H3). AGREE.

### 4.4 The replacement, second sentence, and the check's support

- **R2a.** "Held bodies of different make test ONE-RATE's gradient, not A3.2, which holds for every ratio." At a place: exact (`every_reading_met_at_a_place`). Without "at a place" it is wider than the mathematics. Round every closed path at a moment on which a body meets A3.1 with A3.2, the integral of its holding reading is zero (`closed_path_reading_integral_zero`), and a reading with a nonzero integral round a closed path meets A3.1 with A3.2 for no rest amount that is a function of the place (`nonzero_loop_meets_no_balance`; F1-g, F1-h: 2κ × area ≠ 0). So held bodies carried round closed paths, of one make or of several, ARE a test that A3.1 with A3.2 pass or fail, with no reading of the ratio. The derivation's own step 6c says the same ("no closed cycle of carrying either make returns energy"). AGREE AFTER CORRECTION (CP-1).
- **The check's support (5.1):** "So held observations of bodies of different make, alone, cannot fail A3.2: any holding reading w_k is met by ρ_k with C²∇ln ρ_k = w_k − w." DOES NOT AGREE as written: a reading w_k is met by a ratio exactly when w_k − w integrates to zero round every closed path (for every ρ, curl(C²∇ln ρ) = 0, F1-g); computation in F1-h and the two Lean statements above. Corrected: CP-2.
- **R2b.** D4: Δln ρ = ∫Δw·dr/C², recomputed on two paths (F1-j). AGREE. Its clock instance (D1, clocks side by side) rests on CLOCK-PROBE, AXW, PURE, NO-COLL.
- **R2c.** "Bodies let go bear on it": "it" is ONE-RATE's gradient. AGREE AFTER CORRECTION (words).

### 4.5 Is the printed sentence a special case of the replacement, so that nothing proved is lost?

Yes. Sentence 1: a rest amount the same at every place has μ′ = 0 at every place, whatever its value, so it needs (i)'s reading (`varying_rest_amount_same_iff` at μ′ = 0; F1-c; with `carrier_reading_independent_of_value` for the value). Sentence 2: with ONE-RATE read as the ratio being the same at every place, R2b's test is the printed test (a difference of holding readings then fails A3.1 with A3.2). Nothing proved is lost.

### 4.6 The release text I would set beside each printed sentence

Beside "The holding force per unit rest amount is the same for every body at a place: the conclusion of (i) holds for every rest amount of the probe and does not depend on it.":

> For every body, axioms A3.1 and A3.2 give C²∇ₓ(f·μ_k) = f·μ_k·w_k, with μ_k its rest amount read in the own units of the observers on platforms; so w_k = w + C²∇ₓln(μ_k/μ), with w the reading of (i) and μ the rest amount of the make that fixes the own units. At a place, bodies need the same holding force per unit rest amount along a direction exactly when the ratios of their rest amounts do not change along it there, and a body needs the holding force of (i), whatever the value of its rest amount, exactly when its rest amount does not change there. On every open set of places, a body needs it at every place exactly when its rest amount is the same near each place of the set; on a connected open set, exactly when its rest amount is the same at every place of it: for the make that fixes the own units by definition, for every other make on ONE-RATE.

Beside "The observations of bodies of different make held or let go at a place are a test that axiom A3.2 passes or fails.":

> At a place, held bodies of different make test ONE-RATE's gradient, not A3.2: A3.1 with A3.2 hold for every ratio of rest amounts, and every holding reading that another make shows at a place is met by such a ratio. Carried round a closed path at a moment, held bodies of every make test A3.1 with A3.2: the integral of each make's holding reading round the path is zero, each make's rest amount being a function of the place. With an independent reading of the ratio at the places compared, held bodies test A3.1 with A3.2 between places: Δln(μ_k/μ_k′) = ∫(w_k − w_k′)·dr/C². Bodies let go bear on ONE-RATE's gradient only through A3.4 with the inertia (A3-M, UNTRACED).

Carrier line beside "Carried by (i), for every μ ≠ 0; no proof of its own.": "(i) for every constant μ ≠ 0 (`balanceOn_iff_clockStepOn`); for a rest amount that changes with the place, A3.1 with A3.2 (DERIVE-UNITS-A2, step 6; Lean statements to be frozen from `varying_rest_amount_reading`, `pair_same_along_iff`, `same_holding_open_iff_locally_same_ratio`, `nonzero_loop_meets_no_balance`, `every_reading_met_at_a_place`, scratch, not yet in the library)."

---

## 5. F2: Document 11's P5 and its sentences

### 5.1 The finding

The own units at a place are one scale per place, fixed by one make (SA-4's source, line 321: "of one make"; F2-i: changing the make that fixes them divides every ratio by ρ_k, so the old make then reads 1/ρ_k). For that make, P5 is a definition. A make read on an instrument of its own make reads 1 everywhere and compares no two makes (F2-j). For any other make k that B carries, "reads the same own value at every place" on B's instruments is ρ_k = μ_k/μ_inst the same along B's path: ONE-RATE for the pair. B's ratio at each event is the platform's at that place by (L)'s clause A-2 (DERIVE-UNITS-A2, H2), so along B's path it changes by exp(∫(w_k − w_inst)·dr/C²) between places of platforms (F2-e). **AGREE.** SA-4 as published does not state P5; more, its source lists GR3 under "Not included" (lines 326 to 328), and the published FD states sameness only for "N clocks of the same make" inside a frame. So P5's label "DEFINITION (SA-4)" cites a definition whose source excludes the GR3 content P5 carries for a second make.

### 5.2 Step 7, recomputed: A3 with the standing-wave axiom neither gives nor excludes ONE-RATE

`step7_neither_gives_nor_excludes` (every real normed space, every arrangement through f, every set of places, every make meeting its balance): (a) ρ ≡ 1 gives a member: ONE-RATE holds; (b) every ρ > 0 with a derivative gives a member with the reading W + (C²/ρ)·ρ′, and wherever ρ(x) ≠ ρ(y) the ratio differs between x and y: ONE-RATE fails. On every member: AXW (`axw_kept`, F2-b), A3.1 on every closed tour (`closed_tour_telescopes`, F2-c, 300 tours), A3.4's momentum with the entry read relative to the arrangement (F2-d), A3.3 (the probe enters at zero rest amount). A model each way: the derivation's "does not give" is exact, and "does not exclude" is shown as well (CP-4 adds it to R1b).

### 5.3 3.7 (i)'s first sentence and 3.3 (iii)

They hold as printed for readings in the make that fixes B's own units; for every reading that compares different makes they rest on ONE-RATE along B's path, which between places of platforms holds exactly where ∫(w_k − w_inst)·dr = 0 between them (step 6 with A-2 at each event). AGREE.

### 5.4 3.7 (i)'s second sentence: what the mathematics gives without ONE-RATE

"Nothing in B's own readings marks Z, A's own surface, or any observer's own surface." Readings in the make that fixes B's own units mark nothing (a definition). For a reading that compares different makes, two things are computed here for every surface at places of platforms (f > 0), and neither needs ONE-RATE:
- **No jump.** Where both makes meet the balance, the ratio along every continuous path is continuous (`cross_make_ratio_continuous_along_path`): a reading that compares different makes has no jump at any surface there, with ONE-RATE or without it. Class: an arrangement every part of which is still, or one moment; at a place, how ρ_k changes in time while the arrangement changes is not fixed (DERIVE-UNITS-A2, n4), so beyond that class the statement waits on n4.
- **The same on one side, different on the other: neither given nor excluded.** For every differentiable σ, the member `markRatio σ` = exp(g(σ)) (g zero for arguments at most zero, positive above) meets every premise of step 7 and makes the cross-make reading exactly 1 on the side σ ≤ 0 and above 1 at every place where σ > 0 (`marking_member`; F2-f to F2-h); ρ ≡ 1 makes it the same everywhere. So whether such a reading singles out a given surface at places of platforms (A's own surface and each observer's own surface where they lie at such places) is not decided by A3 with the standing-wave axiom; on ONE-RATE it does not.
- **At Z**, where no platform is and A-2's transfer is not defined, neither is computed: n9 stands for Z.

### 5.5 The derivation's fix note to K-8 (the 3.7 table cell)

Its note: "the check writes the hypothesis table's cell as "Without it: no own reading to compare between places"; the local copy prints the column "Without it" with the cell "(a) no own reading to compare between places", which is quoted here." The page's HTML, line 895: `<td>(i), (a)</td><td>no own reading to compare between places</td>`: "(a)" belongs to "With it". DOES NOT AGREE; the checker's first rendering was right (CP-3).

### 5.6 The printed "Without it" says less than the mathematics

"no own reading to compare between places": without ONE-RATE for a second make, readings in the make that fixes B's own units still compare between places (a definition), and a reading that compares different makes compares by exp(∫(w_k − w_inst)·dr/C²) between places of platforms (F2-e), with no jump there (5.4). Rule 9 on the published page: the cell is weaker than the mathematics. Listed for the author.

### 5.7 The release text I would set beside each printed sentence

- **[own]** (line 632): "[own] read on the object's own instruments, of the make that fixes its own units (SA-4): for that make the same number at every place by definition; for a clock, ruler or quantum of another make, the same number at every place of the path on ONE-RATE for that pair, and otherwise changed along the path by exp(∫(w_k − w_inst)·dr/C²) between the places of platforms it passes (DERIVE-UNITS-A2, step 6, with (L)'s clause A-2 at each event)." Line 1265 the same in short.
- **P5** (line 1432), two rows: "P5 | Own units: a clock, ruler or quantum of the make that fixes the object's own units reads the same own value at every place | DEFINITION (SA-4) | | 3.3 (ii), (iii); 3.7" and "P5′ | ONE-RATE: a clock, ruler or quantum of any other make that the object carries, read on its own instruments, reads the same value at every place of its path | PREMISE: A3 with the standing-wave axiom neither gives nor excludes it (DERIVE-UNITS-A2, step 7); between places of platforms it holds exactly where ∫(w_k − w_inst)·dr = 0 between them | | 3.3 (iii); 3.7 (i), (iv) (a), for readings that compare different makes".
- **3.7's hypothesis table** (line 895), two rows: "Own units, the make that fixes B's own units | DEFINITION (SA-4) | (i), (a) for readings in that make | —" and "ONE-RATE for every other make B carries | PREMISE (A3 with the standing-wave axiom neither gives nor excludes it) | (i), (a) for readings that compare different makes | such a reading changes along B's path by exp(∫(w_k − w_inst)·dr/C²) between places of platforms, with no jump there for an arrangement every part of which is still; whether it is the same on one side of a given surface and different on the other is not decided by A3 with the axiom; at Z not computed".
- **3.3 (iii)** (line 719): "B's own account. B's own clock and rulers, of the make that fixes B's own units, read their own values by definition; a quantum or an instrument of another make that B carries reads its make value on B's own instruments on ONE-RATE for that pair along B's path, and otherwise a value that changes along the path by exp(∫(w_k − w_inst)·dr/C²) between the places of platforms B passes." Carrier (line 721): "... own units DEFINITION (SA-4) for the make that fixes B's own units; ONE-RATE, a PREMISE, for readings that compare different makes."
- **3.7 (i)** (line 869), first sentence: "At the place of Z, B's own clock and rulers read their own values, as at every place (a definition); a quantum or an instrument of another make that B carries does so on ONE-RATE for that pair along B's path." Second sentence: "Nothing in B's readings in the make that fixes its own units marks Z, A's own surface, or any observer's own surface. A reading that compares different makes B carries marks none of them on ONE-RATE; without ONE-RATE, at places of platforms it has no jump at any surface (for an arrangement every part of which is still), and A3 with the standing-wave axiom neither gives nor excludes one that is the same on one side of a given surface there and different on the other; at Z it is not computed." Third sentence unchanged. Carrier (line 870): "DEFINITION own units (SA-4) for readings in one make; ONE-RATE (PREMISE) for readings that compare different makes; the carrier's own account (carrier_at_place PROVED)."
- **3.7 line** of both index pages (line 421) and of Document 11 (line 328): "3.7 Own units: a clock, a ruler or a quantum of the make that fixes the object's own units reads the same own value at every place (a definition); one of another make does so on ONE-RATE, which A3 with the standing-wave axiom neither gives nor excludes; with 3.2, 3.3 and 3.6."
- **The seven "marks" sentences** (lines 541, 620, 883, 1412, 1497, 1513, and 869 above): "no reading of an object's own instruments in the make that fixes its own units marks any surface it passes; with ONE-RATE, no reading that compares different makes it carries does either (3.7 (i) says what holds without it)". At line 1513 the item moves from "Shown with no hypothesis past Z" to: "shown for readings in one make; for readings that compare different makes, on ONE-RATE".
- **Requires** (line 342): "SA-4 (own units, one make); ONE-RATE for readings that compare different makes (a premise; DERIVE-UNITS-A2)". **The chain** (line 1118): add "hypothesis one_rate — readings that compare different makes".
- **Beside SA-4** on the axioms page (offered; the page is the author's): "Own units are fixed by one make. That a clock, ruler or quantum of another make reads the same value at every place is ONE-RATE, which this definition does not state."

---

## 6. Rule 8: the premise of general relativity each finding touches

- **F1 touches GR1** ("Equal fall, with one universal G and λ_G = 0", axioms v0.1 Part 6) in its held form, **and GR3 between places** in its energy form: under A3.1 with A3.2, the same holding force per unit rest amount for two makes at every place of a connected open set is ONE-RATE for that pair (`same_holding_connected_iff_same_ratio`). Document 6's printed sentence wrote GR1's held form for every make as a consequence of A3.2; its carrier gives it only for rest amounts the same at every place. **Where it stops holding, by this mathematics:** at every place where the ratio of two makes' rest amounts changes along a direction (`pair_same_along_iff`, exact); A3 with the standing-wave axiom allow such places for every arrangement and every pair of makes (step 7); on file, on the K_G Form wherever λ_G·(h_e(x) − h_e(y)) ≠ 0 with X-m (both NOT FIXED; DERIVE-UNITS-A2, S2). The burden is on GR1's universal form.
- **F2 touches GR3** ("every clock at one place runs at one rate, whatever it is made of", SA-4's "Not included") **and the paper's A1** (one metric shared by every observer): P5 for every make is GR3 between the places of B's path. **Where it stops holding:** wherever ∫(w_k − w_inst)·dr ≠ 0 between places of B's path; A3 with the standing-wave axiom do not give GR3's universal form (step 7). The burden is on GR3.
- **What could decide** (none read in on file): clocks of different make side by side on platforms at places of different clock rate (D1: ratio (n_k′/n_k)·ρ_kk′, on CLOCK-PROBE); clocks of different make carried together by a body in free motion through places of different clock rate (their ratio changes by exp(∫(w_k − w_inst)·dr/C²), F2-e); held bodies of different make at a place (D3: holding forces differ by C²∇ln ρ_kk′); held bodies carried round a closed path (new: the loop integral of each make's holding reading, zero by A3.1 with A3.2); the joint test D4; lines of different makes from one source (D5: shift ratio ρ_kk′(P)/ρ_kk′(Q), F1-k). Bodies let go only through A3-M (UNTRACED).
- **Not touched:** the step by which general relativity merges the observers' values into one causal boundary. 3.7 (i) speaks of each observer's own surface; nothing here merges them.

---

## 7. Rule 9: each narrowing, exact or not

- **F1, sentence 1.** The check's replacement narrows the printed sentence to its carrier's class correctly, and leaves out three true wider statements: the pairwise form, the per-direction form, and every open set (not only connected). Leaving them out would be watering down; CP-1 puts them in. With CP-1 the narrowing is exact.
- **F1, sentence 2.** The check's replacement is wider than the mathematics in "not A3.2" (true at a place only), and leaves out the true wider statement that held bodies carried round closed paths test A3.1 with A3.2. CP-1 makes it exact.
- **F2.** The finding's class is exact. Left out, true and wider: "nor excludes"; no jump for every make at places of platforms (still arrangements); the computed status of a reading that is the same on one side of a surface and different on the other. CP-4, CP-5 put them in. With them the narrowing of P5 and of the seven "marks" sentences is exact.
- **The published "Without it" cell** says less than the mathematics (5.6).
- **Narrowings of published sentences, said in so many words:** Document 6's 3.1 (ii) (both sentences) and Document 11's [own], P5, 3.7's table row, 3.3 (iii), 3.7 (i), 3.7 (iv) (a), the 3.7 line (claim box and both index pages), and the "marks" sentences at lines 541, 620, 1412, 1497, 1513: each is narrowed to what its carrier gives, with the rest stated as resting on ONE-RATE, a named premise. Nothing proved is removed (4.5; for F2, every reading in one make keeps the printed statement).

---

## 8. Point 7 of the template: both directions

- **Toward the textbook.** Equal fall and one clock rate for every make are general relativity's premises GR1 and GR3. Document 6 took GR1's held form in as a consequence of A3.2, and Document 11 took GR3 along B's path in as a definition. Both findings name it; this check confirms both.
- **"Cannot" conclusions.** "Held observations ... cannot fail A3.2": premises listed (A3.1, A3.2, MOMENT, the class); it holds at a place and not round closed paths (CP-2). "A3 with the axiom does not give ONE-RATE": a whole class, every arrangement, every ρ; it stands, and "does not exclude" stands beside it.
- **Toward the author's sentences.** Document 11's reading of his sentences (3.7 (iv) (a)) rests, for readings that compare different makes, on ONE-RATE; for readings in one make it is a definition. That is reported, not bent either way.

---

## 9. The gate, G1 to G10

G1: each statement carries a line of section 0. G2: Part I's `balanceOn_iff_clockStepOn` is called, not re-proved; no library statement gives the varying-rest-amount reading, the loop test, every open set or the marking member (searched: `Clock.lean`, `ConservationGeneral.lean`, the checker's and the deriver's scratch). G3: every statement is over every real normed space of places (or Part I's E3, the allowed case, with its any-space twin `reading_from_clock_step`), every clock rate, rest amount, reading, path, open set and surface; "two bodies" is the pair inside "the same for every body" (equality among N bodies is equality of every pair: a number inside a transitive argument, required by it). G4: no place singled out; L does not occur (there is no difference between inside and outside L). G5: the objections are answered by general statements. G6: the corrected texts show at least what the printed and the proposed texts showed (4.5). G7: each Lean statement carries a sentence of a release text. G8: N = 21 scratch statements, all GENERAL; S = 0; W = 0; T = 0 (the script's test functions test identities; they are not worked examples and no sentence cites them as a reason). G9: no physics proof is written here. G10: this report is the review.

---

## 10. Corrections (for the fix round of DERIVE-UNITS-A2 and for CHECK-DERIVE-UNITS-A2's reader)

- **CP-1** · DERIVE-UNITS-A2 K-6 (exact text), section 0 item 8, R1; CHECK-DERIVE-UNITS-A2 5.1 last paragraph. Old: the exact text "At a place, the holding force per unit rest amount is the same for every body whose rest amount ... bodies let go bear on it through A3.4 with the inertia (A3-M, UNTRACED)." New: the two release texts of 4.6, both sentences. In section 0 item 8 and R1, old "held bodies of different make test ONE-RATE's gradient, not A3.2" (R1: "read ONE-RATE's gradient, not A3.2, which holds for every ratio"), new "at a place, held bodies of different make test ONE-RATE's gradient, not A3.2, which holds for every ratio; carried round closed paths they test A3.1 with A3.2". Why: 4.3, 4.4 (`pair_same_along_iff`, `same_holding_open_iff_locally_same_ratio`, `nonzero_loop_meets_no_balance`, `every_reading_met_at_a_place`). Widenings, plus one narrowing of an overstatement ("not A3.2" without "at a place").
- **CP-2** · CHECK-DERIVE-UNITS-A2 5.1 (the reader of the check). Old: "So held observations of bodies of different make, alone, cannot fail A3.2: any holding reading w_k is met by ρ_k with C²∇ln ρ_k = w_k − w." New: "So, at a place, held observations of bodies of different make cannot fail A3.2: every holding reading of a second make at one place is met by a ratio (`every_reading_met_at_a_place`, CHECK-PUBLISHED-F1-F2); a reading w_k is met by a ratio between places exactly when w_k − w integrates to zero round every closed path, and one with a nonzero integral meets none (`nonzero_loop_meets_no_balance`), so held bodies carried round closed paths test A3.1 with A3.2." Why: 4.4.
- **CP-3** · DERIVE-UNITS-A2 K-8, the bracketed fix note. Old: "the local copy prints the column "Without it" with the cell "(a) no own reading to compare between places", which is quoted here." and in K-8's text "whose column "Without it" reads "(a) no own reading to compare between places"". New: "the page prints With it "(i), (a)" and Without it "no own reading to compare between places" (line 895), as the check rendered it". Why: 5.5.
- **CP-4** · K-8 and R1b. After "which A3 with the standing-wave axiom does not give (step 7)" add "and does not exclude (ρ ≡ 1 meets every premise)"; add: "SA-4's source (SECONDARY v0.6, SA-4) names one make and lists GR3 under "Not included"; the published FD states sameness only for clocks of the same make inside a frame"; add the further places of Document 11 of section 1 (lines 328, 342, 541, 620, 878, 883, 1118, 1170, 1412, 1497, 1513) and the related use at line 2044 (not checked). Why: 5.1, 5.2.
- **CP-5** · n9. Old: "Whether, without ONE-RATE, a reading of B (Document 11) that compares two makes marks Z: ... Not computed." New: "At places of platforms it is computed: such a reading has no jump at any surface, with or without ONE-RATE, for an arrangement every part of which is still (`cross_make_ratio_continuous_along_path`), and A3 with the standing-wave axiom neither give nor exclude one that is the same on one side of a given surface and different on the other (`marking_member`); at Z, where no platform is, neither is computed." Why: 5.4.
- **CP-6** · Section 10's list of unfounded objections: add items 15 to 20 of section 12 below.
- **CP-7** · Section 6, "What could decide": add "(D7) held bodies of any make carried round a closed path at a moment: the integral of each make's holding reading round it is zero by A3.1 with A3.2 (`closed_path_reading_integral_zero`); a nonzero integral fails them, with no reading of the ratio."

None of these weakens a result. CP-1's "at a place" narrows an overstatement of the check's own replacement and widens what is shown to be tested; CP-3 restores a quotation.

---

## 11. What is not yet understood (exact; nothing offered to close it)

- At Z, where no platform is, the value of a reading of B that compares different makes, without ONE-RATE (n9, at Z).
- How the ratio of two makes' rest amounts changes in time at a place while the arrangement changes (DERIVE-UNITS-A2, n4); the no-jump statement of 5.4 holds for an arrangement every part of which is still and waits on it otherwise.
- Line 2044 of Document 11: whether "`ε` ... the same number in every observer's own units (DEFINITION, SA-4 ...)" carries the same premise for the make of Granularity's smallest transition: it is a definition if that make fixes the own unit of energy, and ONE-RATE otherwise. Not checked here.

---

## 12. For the author (listed; nothing to answer unless you choose to)

1. **Document 6, 3.1 (ii), for your next release.** Both printed sentences are wider than their carrier (`probeEntry` takes one rest amount for every place). The release texts are in 4.6. They narrow the printed sentences to what the carrier and the mathematics give, and they widen the check's proposal in three places (bodies compared along a direction; every open set; held bodies round closed paths test A3.1 with A3.2). The printed sentence is the case of a rest amount that is the same at every place.
2. **Document 11, P5 and the sentences that rest on it, for your next release.** P5 is a definition for the make that fixes the object's own units; for every other make it is the premise ONE-RATE, which the conservation laws with the standing-wave axiom neither give nor exclude. SA-4's own source names one make and lists GR3 as not included. Twenty-one printed places carry it (section 1: nineteen lines of Document 11 and the 3.7 line of each index page); the release texts are in 5.7. Said in so many words (rule 9): each is narrowed to readings in one make, with readings that compare different makes stated on ONE-RATE; nothing shown for readings in one make is removed.
3. **One printed cell says less than the mathematics:** 3.7's "Without it: no own reading to compare between places" (5.6).
4. **Computed here, newly:** at places of platforms, a reading that compares different makes has no jump at any surface, with or without ONE-RATE (still arrangements); whether it is the same on one side of a surface and different on the other is neither given nor excluded by the conservation laws with the axiom.

**For Codex:** none (clock rates, GR1, GR3 and published findings are Claude's).

**Unfounded objections, with the place that answers each** (the standing addition). Items 1 to 14 of DERIVE-UNITS-A2 section 10 were read; each answer holds at its place, with item 2 read with CP-1 (round closed paths held bodies do test A3.1 with A3.2). Added here:

15. "P5 is a definition: SA-4 says a reading belongs to its observer, so every make's own value is the same everywhere": 5.1 (SA-4's source names one make and lists GR3 as not included; F2-i: the own units fix one make).
16. "(i) holds for every rest amount μ ≠ 0, so for every body": 4.1 (`probeEntry` takes one μ for every place; `varying_rest_amount_reading`).
17. "A3.2 holds for every ratio, so held bodies can never fail it": 4.4 (true at a place; round closed paths, `nonzero_loop_meets_no_balance`).
18. "The pointwise class, or every open set, weakens the finding": 4.3 (each is wider than the connected class: F1-e, F1-f).
19. "Without ONE-RATE, B's readings jump at the surfaces it passes": 5.4 (`cross_make_ratio_continuous_along_path`: no jump at places of platforms, still arrangements).
20. "The marking member is one chosen case": 5.4 (`marking_member`: every differentiable σ, every arrangement, every make, every real normed space).

---

## 13. Files

- This report: `TR\reviews\CHECK-PUBLISHED-F1-F2.md`.
- Scripts and outputs: `...\theory_repo\reviews\CHECK-PUBLISHED-F1-F2_work\`: `extract_texts.py` with `extract_texts_output.txt` (the printed texts, file and line, and the comparison with the local copies); `check_published_f1_f2.py` with `check_published_f1_f2_output.txt` (21 checks, ALL PASS); `CheckPublishedF1F2.lean` with `CheckPublishedF1F2_output.txt` (21 statements, exit 0, three standard axioms).
- Working copies: `LEAN\patterns_codex2\check_published_f1_f2\` (the same six files). No other file changed; nothing published changed; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.
