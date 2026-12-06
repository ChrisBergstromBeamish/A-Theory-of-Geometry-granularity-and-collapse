# SPEC · `space-charge` · The electric charge space (K_Q)

**State (4 December 2026, 11:32 PST).** THEORY_COMMON read; GR_PROMPT.md read. DONE: this specification (T0 with its PORT part), written as the pattern for the six other internal-space documents. NEXT: the controller's read; the author's answers under "For the author"; the frozen edition; then T1 for list (c). Nothing derived; no other file changed. **Changed Sat 5 Dec 2026, 22:04 PST (by `date`)** by SERIES-ALIGN-2 (`reviews\SERIES-ALIGN-2.md`): 3.3's ROLLS-OCCUR at the input that collapses; b6 out of list (b), answered on file; secondary (5) points to `unit-electric-charge`; the joint register cited at `lib-anchors`. Nothing derived. **Changed Sat 5 Dec 2026, 23:01 PST (by `date`)** by SERIES-ALIGN-3 (`reviews\SERIES-ALIGN-3.md`): S1 (c1 the K_Q instance of `object-geometry` c1), F4 (c5 a citation of `Pilot.P.Lemmas`), N1 (card c6 `modal_spectrum_realizable` held here). Nothing derived; no build. **Changed Sat 5 Dec 2026, 23:26 PST (by `date`)** by SERIES-ALIGN-4 (`reviews\SERIES-ALIGN-4.md`): G4 (the general class of `ordinary_action_counterexample` held here). Nothing derived; no build. **Changed Sun 6 Dec 2026, 00:08 PST (by `date`)** by SERIES-ALIGN-6 (`reviews\SERIES-ALIGN-6.md`): PS3. Nothing derived; no build.

**Sources.** ROOT = `LEAN\patterns\`: `wf\pages\electric\article\Electric_Charge_Article_v0.2.html` (Sections 1 to 7; Appendix A by its 132 short forms) and `ARTICLE_NOTES_v0.2.md`; `wf\specs\electric\SPEC_NOTES_v0.1.md`; `wf\rounds\r1\AUTHOR_REPLIES.md`; `wf\views\lists.md`; `Pilot\P\Constants.lean`. AX: `PRINCIPLES_DRAFT_v0.6.md`, `OBJECT_GEOMETRY_v0.1.md` (K_Q blocks; "How the spaces sit together"), `DEFINITIONS_ATTRIBUTES_v0.1.md`, `AXIOM_STANDING_WAVES_v0.5.md`, `OBJECT_GRANULARITY_v0.1.md` (GRN-U), `CONSISTENCY_GEOMETRY_v0.3.md`. The surveys' Part III, 11 blocks (`plan\02_MAP.md` not yet on file). Edition: THEORY_COMMON §2; no K_Q result cites G3, AN-5, SA-6, EP-1 or EP-2 (where the page v0.4 is ahead); if 2.14 cites G3 or AN-5, it cites both forms.

---

## Part F · functional (not load bearing)

**Working title.** *The Electric Charge Space (K_Q): On Its Selected Form, Charge Is a Kept Turning With an Energy Floor, and, on the Standing-Wave Axiom, a Wave That Makes Its Own Trips Carries Only Whole Steps κ_Q ħ.*

**What it builds.** (1) K_Q from the library, with the Form its selector finds sufficient and not unique. (2) For every wave of that Form: the turning and the energy are kept, E_Q ≥ ω₁|J_Q|, one trip has action 2πJ_Q, and, on the standing-wave axiom, a wave that makes its own trips has J_Q ∈ ħℤ, every whole step realized; q = κ_Q J_Q by definition. (3) The five constants and what would fix each, what is not yet understood, and what this space gives Part I's account of gravity.

**Points** (2.k, 3.k, 4.k, 5.k are one point).
- 2.1 The space and its Form: a line [0, L_Q], ends held, two values at each point, a wave law with constants v_Q and α_Q; selected, sufficient, not unique.
- 2.2 The wave law and its standing waves: the n-th has n − 1 still points and n times the lowest frequency; the modes are orthogonal; the energy is the sum of the modes' energies.
- 2.3 The turning J_Q and the energy E_Q are kept between collapses (the wave law) and in every collapse (A3 item 5).
- 2.4 Charge is the turning times one constant, by definition: the attribute with the observed characteristics Q1 to Q6.
- 2.5 Two signs and an occupied zero; the mirror of the two values reverses the charge and keeps the energy.
- 2.6 The least energy for a given charge, reached only by the lowest circular wave; every energy above it occurs at the same charge; zero energy only for the zero wave.
- 2.7 One trip round the turn has action 2πJ_Q; the turn alone returns every wave and selects no value.
- 2.8 On the standing-wave axiom, a wave that makes its own trips turns in whole units of s = ħ, one unit for every space; every whole step has a wave; a whole turning that changes continuously does not change between collapses.
- 2.9 A lone wave whose turning is not whole cancels itself (D-SPACE); on D-JOINT it could pass with other spaces carrying the phase; which is physical is not yet understood. Listed common case: the thirds.
- 2.10 Inside one whole, a part's share of the turning lies in a range set by the action budget.
- 2.11 The five constants: κ_Q fixed (Millikan 1916); s_Q = ħ by the axiom, tested by Millikan 1913; L_Q, v_Q, α_Q not fixed; three named measurements, none can be dropped; a spectrum gives only v_Q/L_Q.
- 2.12 On a clock of rate f the energy is read times f; the turning and the charge are read unchanged.
- 2.13 What is not yet understood (list (b)).
- 2.14 What this space gives the account of gravity in Part I (below).

**Pictures.** The summary's three figures (the line drawn rising from one place "apart from the sheet only to show it"; the animated modes turning one way, the other, or swinging; the value plane end-on); Figure A (the floor); Figure B (trips adding in step, caption widened to any J). Figure C moves to `pattern-charge`. Optional for 2.12: E against f with J flat. No picture adds a claim.

---

## Part T · technical (load bearing)

Notation as v0.2 §6. Labels in full; "DEF" is the file `DEFINITIONS_ATTRIBUTES_v0.1.md`; card numbers are Appendix A's.

| k | (G) general statement | Hypotheses, labels | Library | Lean on file | (I) |
|---|---|---|---|---|---|
| 3.1 | K_Q = [0, L_Q]; u ∈ ℝ²; S_Q = (α_Q/2)∫∫(\|u̇\|² − v_Q²\|u_ξ\|²); u(0) = u(L_Q) = 0; E_Q < ∞ | P1–P4, P6 UNTRACED, selected; the variation as physics IMPORT | GEO-Q-1 to Q-4, Q-f; SEL-01 l. 15 | inputs `LinePositive`, `ActionConstantsPositive`; selector: none (c2) | none |
| 3.2 | stationary S_Q ⟹ ü = v²u_ξξ on [0,T]×[0,L]; Dirichlet spectrum λ = (nπ/L)²; orthogonality; energy = Σ modal energies | P1, P3, P4 | GEO-Q-3, Q-4; GEO.Q.spectrum | A.5 (re-audit), A.6, A.10, A.12 (C¹ data) | none |
| 3.3 | ∀ modal x, ∀τ: E_Q, J_Q constant; J̇_Q = 0 on the interval; totals kept in every collapse | the Form; A3 item 5 AXIOM; ROLLS-OCCUR at the input that collapses, `RollsOccurAt passes Occurs b`, UNTRACED (over every input vector, with A3 read per roll, it forces every conserved reading to zero: CHECK-DRAFT-COLLAPSE-DECAY C1, K1; implied by the universal form, so the row only gets stronger, K4a) | GEO-Q-7, GEO-X-20 (Q-l) | A.17, A.15; `collapse_keeps_of_conservation` | none |
| 3.4 | q = κ_Q J_Q, κ_Q > 0; Q-1 (Q1–Q6); q_p > 0; Q = q/e | DEFINITION (the author, 2 December 2026: "we can define the list of characteristics"); QD1, QD2 DECISION (AN-8) | DEF Q-1; GEO-Q-6 | `ChargeReadout` (relabel); A.28 | A.27 |
| 3.5 | three senses at equal E; ε(Mx, My) = −ε(x, y), \|Mx\| = \|x\|; whole wave J_Q(Mx) = −J_Q(x), E_Q(Mx) = E_Q(x) | mathematics; the antiparticle as M: AS-P11 UNTRACED | GEO.Q.senses; DEF Q2, Q3a | A.29–A.31; whole wave: c3 | none |
| 3.6 | ∀ modal x: ω₁\|J_Q\| ≤ E_Q, equality ⟺ lowest circular wave; (∃A, B) ⟺ \|J\| ≤ I; zero energy ⟹ zero wave; E_Q ≥ ω₁\|q\|/κ_Q | 0 < μ, v, L; ω₁ NOT FIXED | GEO.Q.floor; GRN K-Q.8 | A.43, A.46, A.48, A.50 | none |
| 3.7 | ∮Θ = 2πJ_Q; R₂π = id, every x returns for every J_Q | TURN-Q UNTRACED, selected on D-SPACE | GEO-Q-8, GEO.Q.turn | A.53, A.54 | none |
| 3.8 | own return ⟺ J_Q ∈ sℤ ⟺ q ∈ Δℤ, Δ = κ_Q s; ∀m ∃ modal y realizing mΔ; s = ħ; continuous J in sℤ is constant | the standing-wave axiom AXIOM; ANCHOR-EXT, CAL OBSERVED; the step relation UNTRACED; D-SPACE | GEO-X-6, GEO.Q.whole; GRN "The values allowed" (holder); AN-1 with GEO Q-e, X-h (two holders: cite both) | A.55, A.56, A.58; `wave_exists_iff_wholeTurn`; Q1d: c4 | none |
| 3.9 | D-SPACE: J ∉ sℤ ⟹ own return fails; a whole passes ⟺ its total ∈ sℤ; D-JOINT: Π_a u_a = 1 | as 3.8; TRIP-DOMAIN not yet understood (EP-12) | CONFINE-1; AXW TRIP-DOMAIN | A.55; `joint_support` | thirds: A.59–A.62 |
| 3.10 | I = ΣE_n/ω_n converges, \|J_Q\| ≤ I; (J − I)/2 ≤ j ≤ (J + I)/2, each j realized; ε(x + y, p + q) with cross terms | the Form | GRN K-Q.11; DEF Q4c, Q5b | A.63, A.64, A.74, A.65 | A.66 (worked example: D3) |
| 3.11 | Agree(θ) ⟹ Agree(θ + k) for k orthogonal to every row on file; L_Q, v_Q, α_Q not fixed; κ_Q fixed by the voltage row, s_Q by oil and voltage; c_len, c_mode, c_energy each needed; κ = 2π/S_V | CU-P01/P12 OBSERVED; L5, L6, L8 IMPORT; the step relation UNTRACED; κ_Q's uncertainty undecided (D5) | GEO Q-a to Q-l; AN-1, AN-7, AN-8 | `fits_shift` (`lib-anchors`', the joint register; cited) with A.112–A.123; A.97, A.104, A.105, A.108, A.124–A.129 | the observations on file |
| 3.12 | to write: ∀ modal x, f > 0: E′_Q = f·E_Q, J′_Q = J_Q, P′_n = P_n, q′ = q. "the exact data will be provided with the output of lean proof clockChange_modal." | dτ_Q = f dt (CU-E1, UNTRACED); τ_Q's identification MISSING; A3 item 2 | GEO-Q-5, Q-g; DEF QB1 | A.131, one mode | A.131 |
| 3.13–3.14 | the open statements (list (b)); what is on file for the index's sentence (below) | | DEF l. 132; A3 items 1, 2 | A.43, A.48, A.131 | |

**Function cards to write** (list (c); in → out · pseudo code · test · freeze).
- **c1 `clockChange_modal`** (2.12): **the K_Q instance of `object-geometry` c1 (ii), `modal_totals_kept`**, which holds `clock_change_canonical` for every internal space (queue S1; the coordinator's message of 5 December; cited, not restated, and not counted here). The instance: 0 < f; 0 < μ, v, L; modal x; CU-E1; out: 3.12. Code: a call of `object-geometry` c1 (ii) with q = ω, c = f (and q = J_Q, q = 1, c = 1 for the readings), through A.131 on each mode. Test: f = 1 gives x; one mode gives A.131. Freeze: yes, with that card.
- **c2 `select_form_electric`, `electric_form_not_unique`** (2.1; SEL: "DERIVED in this file; Lean to write"). Out: the Form meets every target; candidate 5 does too, with ω₂²/ω₁² = 5/2 ≠ 4. Code: one call per target (A.6, A.17, A.43, A.53, A.56). Test: 5/2 ≠ 4. Freeze: yes.
- **c3 `mirror_modal`** (2.5). Out: Mx modal, J_Q(Mx) = −J_Q(x), E_Q(Mx) = E_Q(x). Code: A.31 per mode; tsum_neg. Test: a circle of sense + goes to −. Freeze: yes.
- **c4 `turning_const_of_whole`** (2.8, Q1d). In: s > 0; J continuous on a preconnected set, values in sℤ. Out: J constant. Code: J/s continuous and integer-valued. Test: a jump is excluded. Freeze: yes.
- **c5 `fixed_of_rowspan`, `needed_of_dual`** (2.11): **a citation, not a card of its own** (queue F4; `space-flavour` H4): the statements are `Pilot.P.Lemmas.coord_fixed_of_combination` and `Pilot.P.Lemmas.row_needed`, GENERAL on file (G2); this document calls them. Their content, for the reader: rows r_a, weights with Σw_a r_a = e_i (or a dual vector); agreement on those rows fixes θ_i (or the observation cannot be dropped). Test: A.116 as an instance. Needed (G7) under THEORY_COMMON §4's instance requirement (A.116–A.123 now do this step inline). Freeze: nothing to freeze (on file).
- **c6 `modal_spectrum_realizable`** (on this document's modal coordinates; it serves `bsm-new-particles` 2.5 and 3.5; **held here for the series**, moved whole from `bsm-new-particles` card c1 by SERIES-ALIGN-3, queue N1: it is the electric space's spectrum of signed modal readings, and this document comes earlier; `bsm-new-particles` 3.5 and `quark-up` 3.3 cite it). *Name:* `Patterns.Finite.Modal.modal_spectrum_realizable` (new file, ROOT-L; imports `Patterns.Analysis.Electric`, `Patterns.Finite.Algebra` and Mathlib only). *Inputs:* ι with `[DecidableEq ι]`; S : Finset ι, S.Nonempty; μ : ℝ, 0 < μ; ω : ι → ℝ, ∀ n, 0 < ω n; J : ι → ℝ; E : ℝ. *Output:* (i) (∃ X V : ι → ℝ × ℝ, (∀ n ∈ S, `modeJ` μ (X n) (V n) = J n) ∧ Σ_{n∈S} `modeEnergy` μ (ω n) (X n) (V n) = E) ↔ Σ_{n∈S} ω n · |J n| ≤ E; (ii) with `[Fintype ι] [Nonempty ι]`: ∀ F : Finset (ι → ℤ), ∃ r ∉ F, Even (Σ_i r i). *Pseudo code:* (i →) `mode_bound` at each n, then `Finset.sum_le_sum`; (i ←) fix n₀ ∈ S, δ := E − Σ ω|J| ≥ 0; at n ≠ n₀ take |J n| as the action, at n₀ take |J n₀| + δ/ω n₀; each by `single_mode_realizable`, carried to `modeJ`, `modeEnergy` through X = (A, 0), V = (0, ωB) (an identity: μ·det = μωAB, energy μω²(A² + B²)/2); add by `Finset.sum_erase_add`; (ii) r := 2k at one index and 0 elsewhere, k above every value in F. *Test case:* possible; it worked when E = Σ ω|J| gives circular modes (`mode_bound_eq_iff`), and ω n = nω₁, J n = J_* r n give III-search's floor E_* Σ n|r_n| with `partner_floors`' 11 and 3 by substitution. *Freeze now:* yes. *Writer:* Codex (pure mathematics on modal coordinates; not general relativity; nothing against textbook physics). Needed (G7) for 2.5's "at every energy" at every signature; G2: the catalog finds the two halves per mode and the "≥" summed, no joint statement (`single_mode_realizable` is used by no declaration).

---

## The 132 cards through the proof gate, by class

| Class | Cards | Verdict | Goes to |
|---|---|---|---|
| Results over every state of the Form, or every value of its constants | 1, 2, 5, 6, 10–12, 14, 15, 17, 25, 26, 28–31, 43, 46, 48, 50, 53–56, 58, 63–65, 74, 97, 104, 105, 108, 109, 124–129 (40) | GENERAL; one cited per claim (wave law: 5 of 1, 2, 5; spectrum: 6 of 6, 11) | Section 4 |
| Lemmas inside those results | 3, 4, 7–9, 13, 16, 18–24, 32, 37, 41, 44, 45, 47, 51, 52, 57, 67, 85 (25) | GENERAL; no physics proof of their own | Appendix A |
| On the design of the observations on file | 98–103, 111–123 (19) | GENERAL in the constants; INSTANCES of `fits_shift` and of the row step (c5, a citation of `coord_fixed_of_combination`, `row_needed`: queue F4) | 4.11 |
| Instances by a chosen number | 27 (unit convention), 33 (of 32), 49 (of 57), 59, 60, 62 (of 55), 61 (of 48, 55), 66 (of 63), 110 (of 109) (9) | INSTANCE; a listed common case, one sentence each | Section 4 list |
| Read-backs of listed data; arithmetic on source numbers | 38–40, 42, 71, 72, 75–84, 86–94, 96, 107, 130 (28); 34–36, 68–70, 73 (7); 95 (1); 106 (1) | SPECIFIC by the number test ("the measured values of a chosen object"); checks of observations, not claims of the theory | `pattern-charge`; `quark-attributes`; `pattern-colour`; the anchors file (D3) |
| Comparison only | 132 | IMPORT, comparison | out of the chain |
| Specific, no general statement on file | 131 (one mode) | SPECIFIC | replaced by c1 |
| Specific, its general class held here (SERIES-ALIGN-4, queue G4; `object-granularity` For the controller 4) | `Patterns.Finite.Algebra.ordinary_action_counterexample` (one pair of circular actions, 2s/3 and s/3: their sum s lies in sℤ, their difference s/3 does not) | SPECIFIC by the number test | its general class, to state here (gate point 5a): every pair of circular actions whose ordinary sum lies in sℤ while their signed difference does not; the pair on file is its member |
| Cited by no specification before (SERIES-ALIGN-6, queue PS3; `particle-standing-waves` For the controller 4): the electric lowest mode and its realization | InternalWaveSpeed `electric_whole` (every μ, v, L, s > 0, every m ≠ 0 and every electric modal state with J = m·s on CU-P11, UNTRACED: \|m\|·s·ω₁ ≤ E, with equality exactly at a first circular mode); `electric_realization` (every μ, w > 0 and J, E with \|J\|·w ≤ E: a first-mode ellipse with that J and that E; DERIVED on the electric Form); `trip_electric_minimum` (every finite electric wave making its own value-plane trips has circulation m·s with \|m\|·s·w ≤ E; a call of `electric_whole_turn`; ANCHOR-EXT provisional OBSERVED, TURN-Q and the route extension UNTRACED) | GENERAL, each on its named hypotheses (`trip_electric_minimum` a call chain, G2) | here (listed) |

G8: N = 4 cards, 5 theorems (c2, c3, c4; c6 held here for the series, queue N1); c1 is the K_Q instance of `object-geometry` c1 (counted there, queue S1); c5 a citation of `Pilot.P.Lemmas` (queue F4); S = 0, W = 1 only on the author's yes to A.66, T = 0. "First order" stands only in gap 37 (set aside): if it returns, it fails G3. No special place (G4).

---

## The four lists

- **(a) Solvable now (5):** the reviews of the 47 cards "PROVED, review pending" and the re-audit of A.5, A.15, A.105; build `main` ("NOT COMPILED (R04)") and relabel include lines 01 to 07 (selector; DEF Q-1; the axiom); bring labels and lines to the edition (GEO Q-a to Q-k now at lines 477 to 487; Q-e a pointer to AN-1; K-Q.5 a pointer to TRIP-DOMAIN; PRINCIPLES v0.6; DEF's "BLOCKED" on gaps 10, 28, 29, 41: cite the proved Lean); the established-physics block; nine physics derivations (2.2, 2.3, 2.5, 2.6, 2.7, 2.8, 2.10, 2.11, 2.12). After D3: move the read-back cards and v0.2's 2.11.
- **(b) Not solvable without a hint (6):** b1 the Form (gap 42); b2 the phase of one trip; b3 a finite sum of modes (gaps 32 to 34); b4 a composite's charge (Q5c); b5 τ_Q's clock; b7 the index's sentence. In full below. b6 the antiparticle (Q3b) has left the list: it is answered on file (QVET_1 SC-b6: msg_937, msg_940, msg_941), a task DT-6 (`attr-antiparticle`, list (b) and a2); its answer is cited under "For the author". Not this document's: the electric force (Q6a, Q6b, QB2), to `force-electrostatic-overlap`. Waits on observation, no question (the author, 30 November 2026: "The science can tell us"): TRIP-DOMAIN, stated on both domains.
- **(c) Lean to write, in order (6):** c4, c3, c1 (calls of `object-geometry` c1: queue S1), c2, c5 (a citation of `Pilot.P.Lemmas`: queue F4), c6 (moved here from `bsm-new-particles`: queue N1); all freezable now; c1's physical reading waits on b5.
- **(d) Set aside by the author (3):** gap 31 (2 December 2026: "set it aside."); gaps 37 and 38 (2 December 2026: "yes to both"); gap 40's covariance clause waits on 37. `views\lists.md` still shows (d) "None".

---

## What exists and what must change (PORT)

| Section | Carries over | Rebuilt | Retired or moved |
|---|---|---|---|
| Claim box, header | | claim in words and mathematics; Requires (A2, the axiom, A3 item 5, DEF Q-1, SEL-01, AN-1, AN-8) · already proved · proves here (c2–c4, c6; c1 the instance of `object-geometry` c1, c5 a citation: queue S1, F4, N1) · exports (GEO.Q.spectrum, conserve, floor, senses, turn, whole) | v0.2's "sample" lines |
| 1 Intro | the published "Electric Charge at a Glance", word for word, with the author's three changes by name: "orthogonal" out, "tiny" stays, the date line (2 December 2026: "I'm happy to adopt all 16 items above.") | v0.2's 17 other changed sentences: LISTED (D2) | "orthogonal" for spaces |
| 2 Points | v0.2's 2.1–2.8, 2.10, 2.12 | 2.9 general first; 2.12 general; 2.14 new | 2.11 census; Q6 items |
| 3 Mathematics | 3.1–3.8, 3.10 | labels to the edition; two holders cited | 3.11 |
| 4 Cards | the first three classes | short forms per point | 38 cards (table) |
| 5 Status | statuses; plans quoted from files | after (a) | |
| 6 Definitions | v0.2's table | lines to today's GEO | |
| 7 Rest | 7.1 premises, 7.2 laws, 7.3 selector | 7.5 becomes the block below | 7.4 (v15 hints), 7.6, 7.8, 7.9 to secondary documents |

Nothing found that rests on the first paper; the v15 Geometry stays hints only.

---

## The line to `pattern-charge`; the index's sentence

**The line.** A statement over the waves of K_Q (readings, floor, the image Δℤ, the share range, the space's constants) is this document's. A statement that names a particle, a listing row or a measured particle value is `pattern-charge`'s (the census, the 548 pairs, K = {−2, …, 2} against Δℤ, the searches), `quark-attributes`' (uud, udd, the Δ quartet) or the anchors file's. `pattern-charge` cites 3.11 and does not prove it again. The intro's one census sentence stays and links there.

**The index's sentence**, "Each refines its space and says how it sharpens the account of gravity above" (the author, 4 December 2026: "Refine the internal spaces, and explain how this sharpens our explanation of gravity above."). Refine: this SPEC. Sharpen: no file writes it for K_Q. On file: (i) DEF l. 132: E_Q, an entry of the complete amount 𝓜 (A3 item 1), is not set by q; (ii) q is read the same at every clock rate while E converts by f (A.131, one mode; A3 item 2); (iii) Document 6's roadmap (the author, 3 December 2026: "charged particles expending outwards"), every potential energy of N bodies added in once (STUB). The statement: b7.

## Exactly where this goes against established physics

- **Premise (Einstein–Maxwell, IMPORT):** charge enters the gravitational source only through an energy set by q. **The mathematics:** on the selected Form, with P5 a definition, E_Q ≥ ω₁|q|/κ_Q and every larger energy occurs at the same q (A.43, A.48); the burden is on the premise. **Deciding observation:** DO-8 (two tagged preparations, same whole charge, different owned electric-wave energy); none on file.
- Comparisons that carry nothing (IMPORT): the path-integral phase e^{iS/ħ} and Bohr–Sommerfeld have the axiom's form; Coulomb's bilinear form is "not used as a characteristic here" (DEF QB2).

## Secondary documents; the pattern for six

Secondary: (1) the construction page "Electric Charge from an Internal Standing Wave" (published 28 November; words to check); (2) the selector SEL-01 as a reader page; (3) the gaps and proof sketches (v0.2 §7.8, §7.9; round r1); (4) hints from the earlier Geometry (v0.2 §7.4); (5) `unit-electric-charge`, the index document since msg_1353 (its a8), in place of the old page "The Unit of Electric Charge" (source of CU-E1).

For each of the six other spaces, the same skeleton: the Form from its selector (only K_Q's is written: GEO-X-5); the attribute's definition (DEF Parts 2 to 7); whole values through the space's turn (PROSE ONLY for C, F, I, G, E: GEO-X-15); the constants from GEO Layer 3 (each space's own) and the joint register, `lib-anchors`' (`Pilot\P\Constants.lean`; `fits_shift`, stated on `Pilot.Fits.Constants`, serves all seven; cited, not held here: `pattern-overview` S3, PATTERN-SERIES-ALIGN item 1); the line to `pattern-<space>`; b7 for that space; the established-physics line from DEF's "Where this touches general relativity"; the gate by the same seven classes.

---

## For the author

**List (b)**, each in full:

- **b1.** On 2 December you wrote that the electric Form was chosen "using a consraint based approach". The selector finds it sufficient and not unique: the common-rest-frequency action meets every target too, with its second and first frequencies in squared ratio 5/2 instead of 4. Did you use a constraint that is not in the selector's list and that tells the two apart, and if so, what was it?
- **b2.** You wrote that the standing-wave axiom is one "which we can prove with geometry". Proved so far: one trip round the electric turn has action 2πJ_Q, and the existence reading alone gives no phase. Which part of the Geometry did you have in mind for the proof that one trip multiplies the wave by e^(iA/s)?
- **b3.** On 2 December you asked for "the PREMISE and proof that the universe if fundamentally granular". On the electric line the modal sums are proved on smooth waves; for every wave of finite energy they need a statement that makes a wave a finite sum of modes (the Granularity file's top frequency, not yet fixed). What does "granular" fix on the electric line: a largest frequency, a least length, a finite number of modes in a whole, or something else?
- **b4.** When particles form one whole (an atom, a nucleus, a hadron), the whole's charge is the sum of the parts' only if the cross terms ε(x, q) + ε(y, p) vanish, and no file says how a whole's electric wave is formed. What is the setup: one electric wave for the whole, each part keeping its own, or another?
- **b5.** The electric space has its own clock τ_Q, and no file identifies it with a clock of M3,1. Which clock does a particle's electric wave keep time by: that of the observer on a platform at its place, the particle's own clock when it moves, or another?
- **b6, answered on file, not asked** (QVET_1 SC-b6; `attr-antiparticle`, list (b) and its "Listed, no question" (4)). Which distance carries G4's imaginary factor in the electric space: your words of 30 November 2026, "We don't get to make this decision. It's what the math and observations tell us." (msg_937), "I was kind of envisioning it as an imaginary internal space. I think the fact that the two pairs anhillate themselves into energy is a huge clue and constraint that we can use to answer questions" (msg_940) and "It's just the same as regular matter, but with the change in one distance. Let's also run this thru granularity and collapse and see if it generates the annihilation. That's the best way to check it." (msg_941). So it is a task for the mathematics, with the annihilation of a pair as the constraint (QVET_1 DT-6, from `INT_ANTI-P2.md` R6 and R8).
- **b7.** (Survey B's question 2 asks the same for the series.) For the electric charge space, should "how it sharpens the account of gravity" say that the electric wave's energy is an entry of the complete amount of energy that the charge does not set, that the charge is read the same at every clock rate while its energy converts by the clock rate, and how Document 6's charged particles moving outwards use this, or did you mean something else?

**Decisions:**

- **D1.** Is the electric article (v0.2: seven sections, cards in an appendix) the template the six other spaces follow? A hold on file waits on it.
- **D2.** v0.2 changed 17 more sentences of the published intro to today's files, each with its file and strength (ARTICLE_NOTES_v0.2 §3). Do they go in, or does the published wording stay with the 17 listed beside it?
- **D3.** 37 cards are read-backs of listed data or arithmetic on source numbers, specific by the number test. Do they move, as checks of observations, to `pattern-charge`, `quark-attributes`, `pattern-colour` and the anchors file? And does the three-mode example (shares 2/3, 2/3, −1/3 in one whole) stay as a marked worked example?
- **D4.** Are the results the seven spaces share (whole values, the floor, the constants) proved once on a general internal space, each space an instance (this needs the Form in general, now prose only), or each on its own space's Form, as now?
- **D5.** κ_Q rests on Millikan's 1916 slopes at four digits with no printed uncertainty ("perhaps as much as 1 per cent" for lithium). What uncertainty does it carry?
