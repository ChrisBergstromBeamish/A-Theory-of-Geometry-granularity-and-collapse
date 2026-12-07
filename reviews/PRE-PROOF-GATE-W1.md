# PRE-PROOF-GATE-W1: the pre-proof gate on list B's first 33 WRITE rows

**State:** DONE, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop). Brief: `specs/PRE_PROOF_GATE.md` whole (its last section, 'The card stays with the proof', msg_1463, applied), with `RULES/PROOF_GATE.md`, `specs/THEORY_STEP_BRIEFS.md` T0 and its standing additions, and the physics rules 7 to 14. Scope: the rows of `reviews/MIN-CHAIN-BATCH-B.json` with verdict WRITE, sorted by row number, the first 33 (R262 to R501). Each row read at its register row (`plan/OPEN_PROOFS_REGISTER.json`), the Lean it calls read in `LEAN/patterns/` (reading only), the SPEC cards named, `plan/FROZEN.json`, and Mathlib's source by name (`.lake/packages/mathlib`, grep only). Nothing compiled; no `lake`; no proof written; no Lean, page, SPEC, register or FROZEN file edited; no sub-agents. Tokens: about 300,000 (estimated from the session; the harness's figure was not visible to this agent).

Outputs: this file; `reviews/PRE-PROOF-GATE-W1.json` (one object per statement: the eight checks, the card, the verdict); 33 cards `proof_cards/<row>_<statement name>.md` (the author's msg_1463); the scripts in `reviews/PRE-PROOF-GATE-W1_work/` (`cards_a.py`, `cards_b.py` the card data, `gen_w1.py` the renderer, `find_decls.py`, `find_frag.py` the name searches).

## 1. The numbers

| Gate verdict | Rows |
|---|---|
| GO | 25 |
| HOLD | 7 |
| REWRITE | 1 |

| Check 7 | Rows |
|---|---|
| LIKELY | 20 |
| POSSIBLE | 6 |
| BLOCKED | 7 |

Split rows (a GO or REWRITE part and a HOLD part): 3 (R265, R271, R501). The one REWRITE (R271) is LIKELY once rewritten.

## 2. Findings that change the plan

- **Two of the audit's Mathlib gaps are not gaps.** (a) R262: Mathlib holds the simultaneous Dirichlet theorem, `Real.exists_pi_nat_abs_mul_sub_lt` (NumberTheory/DiophantineApproximation/Basic.lean:166); the audit had 'only the one-number form'. (b) R272 and R279 (19): the gradient and the volume on S³ that the audit found missing are the frozen Hopf-coordinate definitions `sphereDensity` and `sphereMeasure` (FreezeGeoDefs.lean); KILL-CS stated with the carrier's orthonormal derivatives as data needs no manifold theory, and statement 19's integrals are box integrals with the density sin η cos η.
- **The interval's Parseval work is on file.** `Pilot.MA.AuxP.sine_parseval` and `cosine_parseval` (Pilot/MA/ProofsParseval.lean:127, 219; statements in Pilot/MA/Leaves.lean:33, 45) are proved: the scalar completeness of the sine system and of the mean-zero cosine system on [0, L]. R271's interval instance calls them (size M to S); the audit planned to redo them from `fourierBasis`.
- **R271's general step, as the audit words it, is not true (REWRITE).** 'For every member of the quadratic class whose eigenmodes form a Hilbert basis of L², every finite-energy datum is the energy-norm limit of its truncations' fails on a whole class: IsSpectral.eigen fixes grad(e_j, ψ) only, so on 𝒜 = span{e_j} + ℝφ₀ the value grad(φ₀, φ₀) can be any number above Σ λ_j‖coord_j φ₀‖² with every hypothesis met. The form to write (GEN-PARSEVAL): the gradient form factors through a linear D into an inner-product space, and Parseval holds both for the modes and for D e_j/√λ_j. Every Form on file has the factorisation (D the derivative; on S³ the orthonormal derivatives).
- **R276 does not wait on DT-3 (R485).** The frozen ModesComplete is on the admitted C¹ core; the half-whole Fourier system on the sign-reversing circle is complete there by Mathlib's Parseval applied to e^(iθ/2)·g. DT-3 (whether every physical wave is a finite sum of modes) bears on the use beyond the core.
- **Three statements gain a hypothesis the general case needs.** R494: Ω ≠ 0 (at Ω = 0 every sum is constant and the 'only if' direction fails; on the Form Ω_F = πv_F/L_F > 0). R447: 0 < N (family_inverse_goal asks 0 < shares). R428: the isometry is stated for a symmetric N in every inner-product space (LinearMap.IsSymmetric), so the completeness the audit's route through selfAdjoint.expUnitary needs is not asked: wider, not narrower.
- **R268's root is named twice on file.** The SPEC's card F-2 says the gemini root (a new general file, restating filtered_mean); MIN-CHAIN-BATCH-B lists it ROOT-L, where filtered_mean already is. The card works in either; the controller decides.
- **R267's SPEC card is out of date against today's statement.** SPEC E-4 keeps target (ii) as a GAP line until DO-11 is on file; DO-11 is on file (OV-6, SOURCE-DO11: Feldker et al. 2013, Millikan 1911), and the register's column after_overlap says write (ii) as the product of the charges. The card follows the register; the SPEC is not edited here.
- **Three rows split.** R265 and R271: the C¹ core is GO; 'every finite-energy datum' beyond the core waits on a2's energy domain (T1; Mathlib has no H¹, so a2 defines it, the energy-norm completion of the core being the Mathlib-ready form). R501: (i) to (iii) GO; (iv) waits on T1 (a3) for its statement.

## 3. The HOLD list, grouped by what each waits on

**A derivation owed first (T1; no card can be followed before it):**
- R266 CLOCK-EXIST: derivation owed (Document 6: not yet understood) and Mathlib gap (elliptic existence, L); ROOT-G.
- R281 SPAN: derivation owed (DERIVE first, Claude; Part I's root).
- R282 STEP-TIME: derivation owed (the time part of a step with a displacement).
- R286 WWW: derivation owed (DERIVE-WWW not on file; the reading the files carry).
- R488 COLOUR-OC-COMPUTE: derivation owed (the computation DERIVE-COLOUR-C6 w9 on OC-10, OC-11).

**A Mathlib gap of size L (the harmonic decomposition on S³):**
- R275 MEMBER-SPHERE: Mathlib gap: harmonic decomposition on S³ (GAP 2 multiplicity, GAP 3 completeness), size L; after R475.
- R470 SPIN-MULTIPLET: waits on R275 (Mathlib gap: harmonic decomposition on S³) and R475.

**HOLD parts of GO or REWRITE rows:**
- R265 CIRCLE-COMPLETE: Part (b), the energy domain beyond the C¹ core: HOLD (a2's definition, T1; Mathlib has no H¹).
- R271 INTERVAL-COMPLETE: Part (b), every finite-energy datum beyond the C¹ core: HOLD (a2's energy domain, T1; Mathlib has no H¹).
- R501 INERTIA-ADMITTED: Part (iv): HOLD (its statement is owed by T1, a3).

No HOLD waits on an open question of the author's (the Collapse list after his answers of 6 December) or on an observation not yet read: the only row of the 33 the Collapse list names is R474 (C19 INTERTWINE), and that is a hypothesis of its use, not of its statement.

## 4. The REWRITE list

- R271 INTERVAL-COMPLETE: Write the general step as GEN-PARSEVAL: for every Q with IsSpectral and a linear D into an inner-product space with grad = ⟪D·, D·⟫ on the admitted profiles, Parseval for the modes (a) and for the normalised images D e_j/√λ_j, λ_j > 0, (b) give ModesComplete. Then the interval instance by sine_parseval and cosine_parseval (on file); the circle (R265), the twisted circle (R276) and R697 are substitutions.

## 5. The order the cards set

- R271 (GEN-PARSEVAL, rewritten) → R265, R276 (and R697) → R273, R274; R273 → R501 (with R463).
- R268 → R284; R268 → R267's test.
- R475 → R473; R475 → R275 (HOLD) → R470 (HOLD).
- Independent now: R262, R270, R272, R279, R428, R440, R447, R469, R474, R492, R493, R494, R495, R496, R497.

## 6. Every statement

Checks 1 to 8 in order: P PASS, F FAIL, H HOLD.

| Row | Statement | Verdict | Check 7 | Checks 1-8 | Card |
|---|---|---|---|---|---|
| R262 | ALMOST-PERIODIC | GO | LIKELY | PPPPPPPP | `proof_cards/R262_ALMOST-PERIODIC.md` |
| R265 | CIRCLE-COMPLETE | GO | LIKELY | PPPPPPPP | `proof_cards/R265_CIRCLE-COMPLETE.md` |
| R266 | CLOCK-EXIST | HOLD | BLOCKED | HPPPPHHP | `proof_cards/R266_CLOCK-EXIST.md` |
| R267 | E4-STRUCT | GO | LIKELY | PPPPPPPP | `proof_cards/R267_E4-STRUCT.md` |
| R268 | F2 | GO | LIKELY | PPPPPPPP | `proof_cards/R268_F2.md` |
| R270 | GRAIN-NUMBER | GO | LIKELY | PPPPPPPP | `proof_cards/R270_GRAIN-NUMBER.md` |
| R271 | INTERVAL-COMPLETE | REWRITE | LIKELY | PFPPPPPP | `proof_cards/R271_INTERVAL-COMPLETE.md` |
| R272 | KILL-CS | GO | LIKELY | PPPPPPPP | `proof_cards/R272_KILL-CS.md` |
| R273 | MEMBER-CIRCLE | GO | LIKELY | PPPPPPPP | `proof_cards/R273_MEMBER-CIRCLE.md` |
| R274 | MEMBER-INTERVAL | GO | LIKELY | PPPPPPPP | `proof_cards/R274_MEMBER-INTERVAL.md` |
| R275 | MEMBER-SPHERE | HOLD | BLOCKED | PPPPPPHP | `proof_cards/R275_MEMBER-SPHERE.md` |
| R276 | MEMBER-TWISTED | GO | POSSIBLE | PPPPPPPP | `proof_cards/R276_MEMBER-TWISTED.md` |
| R279 | RATIO-CIRCLE | GO | POSSIBLE | PPPPPPPP | `proof_cards/R279_RATIO-CIRCLE.md` |
| R281 | SPAN | HOLD | BLOCKED | HPPPPHHP | `proof_cards/R281_SPAN.md` |
| R282 | STEP-TIME | HOLD | BLOCKED | HPPPPHHP | `proof_cards/R282_STEP-TIME.md` |
| R284 | TILT-STRICT | GO | LIKELY | PPPPPPPP | `proof_cards/R284_TILT-STRICT.md` |
| R286 | WWW | HOLD | BLOCKED | HPPPPHHP | `proof_cards/R286_WWW.md` |
| R428 | SPIN-TURN-ISO | GO | LIKELY | PPPPPPPP | `proof_cards/R428_SPIN-TURN-ISO.md` |
| R440 | PARITY-JOINT | GO | LIKELY | PPPPPPPP | `proof_cards/R440_PARITY-JOINT.md` |
| R447 | DELTA-INVERSE | GO | LIKELY | PPPPPPPP | `proof_cards/R447_DELTA-INVERSE.md` |
| R469 | SL-EULER | GO | POSSIBLE | PPPPPPPP | `proof_cards/R469_SL-EULER.md` |
| R470 | SPIN-MULTIPLET | HOLD | BLOCKED | PPPPPPHP | `proof_cards/R470_SPIN-MULTIPLET.md` |
| R473 | SQUASHED | GO | POSSIBLE | PPPPPPPP | `proof_cards/R473_SQUASHED.md` |
| R474 | TURN-SIGNS | GO | LIKELY | PPPPPPPP | `proof_cards/R474_TURN-SIGNS.md` |
| R475 | LAPLACE-BELTRAMI | GO | POSSIBLE | PPPPPPPP | `proof_cards/R475_LAPLACE-BELTRAMI.md` |
| R488 | COLOUR-OC-COMPUTE | HOLD | BLOCKED | HPPPPHHP | `proof_cards/R488_COLOUR-OC-COMPUTE.md` |
| R492 | PHASE-SAFE | GO | LIKELY | PPPPPPPP | `proof_cards/R492_PHASE-SAFE.md` |
| R493 | CARRIED-ACTION | GO | LIKELY | PPPPPPPP | `proof_cards/R493_CARRIED-ACTION.md` |
| R494 | TAG-SHARE | GO | LIKELY | PPPPPPPP | `proof_cards/R494_TAG-SHARE.md` |
| R495 | TIMING-INVARIANT | GO | LIKELY | PPPPPPPP | `proof_cards/R495_TIMING-INVARIANT.md` |
| R496 | PROFILE-MATRIX | GO | LIKELY | PPPPPPPP | `proof_cards/R496_PROFILE-MATRIX.md` |
| R497 | FREE-QUAD | GO | LIKELY | PPPPPPPP | `proof_cards/R497_FREE-QUAD.md` |
| R501 | INERTIA-ADMITTED | GO | POSSIBLE | PPPPPPPP | `proof_cards/R501_INERTIA-ADMITTED.md` |

## 7. Words, limits and what was not done

- Nothing is weakened: every statement keeps the strength of its register row and of the audit's general form; where a hypothesis is added (R447's 0 < N, R494's Ω ≠ 0) the statement without it is false, and each is said at its place. R428's isometry is stated more widely than the audit's route.
- No statement here says the internal spaces are orthogonal or that they are not (msg_1446); 'orthogonal' and 'orthonormal' appear only of modes or derivatives within one space.
- Every premise in the cards carries its label (MATH for a hypothesis of a pure mathematical statement; DEFINITION; AXIOM; OBSERVED; IMPORT; UNTRACED). The UNTRACED and IMPORT premises met at the uses, not in the statements: H-ADD and DELTA-EXHAUST (R447), MX-P03/P04, MX-P05, MX-P06 (R493 to R495), P1 to P3 of the Forms, P6 the drive (R496), M-3 and F-3 under DO-11 (R267), MS A3, A4 (R282). Laws: none is introduced; A4's special relativity at a place (R281) and Newton's law at infinite distance (R266) are named as A4.
- Not done: no proof, no compile (no scratch file was needed: every Mathlib name was found in the source by grep), no edit of a SPEC (R267's and R268's SPEC notes are reported here, not applied).
