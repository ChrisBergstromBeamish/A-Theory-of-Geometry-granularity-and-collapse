STATE (Sun 6 Dec 2026, 21:06 PST by `date`; work 20:17 to 21:06): DONE. HOLD-DERIVE-A wrote the four derivations the pre-proof gate (W2) found owed, with their scripts, updated the four proof cards in place, and checked the cards' statements in scratch Lean. THEORY_COMMON read; GR_PROMPT.md read. NEXT: an independent check (T2) of each derivation, then the gate again on R554, R581, R585, R592. Nothing else changed: no page, SPEC, register, registry, FROZEN.json or Lean root; no `lake build`; no sub-agents; no Codex.

# HOLD-DERIVE-A: hand-back

Brief: the controlling session's message (rows R554, R581, R585, R592 of `reviews\PRE-PROOF-GATE-W2.json` and `.md`). Read: `specs\THEORY_COMMON.md` and its read-first list (`PREMISE_RULE.md`, `PROOF_GATE.md`, `PHYSICS_IRON_MAN_PROTOCOL.md`, `WORDS.md`, COMMON_RULES "Words"; the article template by its headings only), `PHYSICS_RULES.md` items 7 to 14, `GR_PROMPT.md`, `specs\PRE_PROOF_GATE.md`, T1 of `specs\THEORY_STEP_BRIEFS.md` and its standing additions, `GR-Dec 3\specs\DERIVE-RALL_MESSAGE.md`; the three SPECs (`attr-exclusion`, `attr-handedness` in part, `attr-magnetism`), the gate's entries, the register rows, the OPEN_PROOFS rows, `SOURCE-EXCHANGE-SIGN.md` (sections 1 to 10), `GENERAL-FORMS-R545-R549.md`, the earlier pages' sections named in each derivation (HINT), DERIVE-HAND-C4 (state line, Step 6, premises), PROVE-ROW-50 (sections 1 to 4), and the Lean named in each derivation. About 1.2 MB in all.

## 1. The four rows

| Row | Derivation | Result | Card; chance |
|---|---|---|---|
| R554 `exc_third_centre` | `docs\attr-exclusion\derive\DERIVE-EXC-THIRD-CENTRE.md` | TC-1 (every group): two independent equivariant copies of one representation in the one-pattern space and one invariant u (swap sign ε) give invariant pair waves of both signs, ±ε. PROVED IN SCRATCH. TC-2: the numbers of invariants per sector for every W = ⊕ m_J V_J. TC-3 (the class the gate asked for: orbital families of degrees ℓ_a about a third centre, W = (⊕V_{ℓ_a}) ⊗ V_j): both sectors are open exactly when two families have \|ℓ_a − ℓ_b\| ≤ 2j; otherwise every invariant has the sign (−1)^{2j}. Recomputed exactly over 260 cases | `proof_cards\R554_exc_third_centre.md`; **LIKELY** (proved in scratch); Mathlib `TensorProduct.map_map`, `map_comm`, `map_zero_left`, `map_id`; no gap. TC-3's "only if" as Lean: BLOCKED (SU(2) representation theory), not needed by the claim |
| R581 `mirror_lift` | `docs\attr-handedness\derive\DERIVE-MIRROR-LIFT.md` | The four definitions (turn, lift, winding, readings). ML-1 (every group) equivariant lifts are U ↦ Uw; ML-2 involutive ⟺ w² = 1; ML-3 (det 1) w² = 1 ⟺ w = ±1; ML-4 lifts in the right circle keep every winding, the half-turn reverses it; ML-5 S′ = (det R) R S for every lift in the right circle, so `handed_reading`'s hypothesis `hP13` is derived on P13 (a) to (c) and P4. All PROVED IN SCRATCH | `proof_cards\R581_mirror_lift.md`; **LIKELY**; Mathlib `Matrix.det_fin_two`, `det_fin_three`, `det_smul`, `mul_self_eq_one_iff`, `Complex.normSq_eq_conj_mul_self`; the one gap COVER (SU(2) onto SO(3)) carried as `hcov` |
| R585 `rest_axes_transport` | `docs\attr-magnetism\derive\DERIVE-REST-AXES.md` | The a2 clause stated and derived: for every form g(τ) of the clocks and rulers along the path and every comparison Γ compatible with it (g′ = Γᵀg + gΓ), the triad's relations are kept exactly when Ω is skew (TA-1, TA-2), the spin's s·U and s·s are kept (TA-3), in any clock (TA-4: dτ/dt = f/γ, `moving_observer_reads`); the turn law on every path (TA-5), with the planar rates 1 + γ(k − 1), 1 − γ + kγβ² as an exact instance | `proof_cards\R585_rest_axes_transport.md`; **LIKELY**; TA-0 (`hasDerivAt_bil`) PROVED, TA-1 to TA-3 stated and elaborate (`sorry`); Mathlib `hasDerivAt_pi`, `HasDerivAt.sum`, `HasDerivAt.mul`, `IsOpen.is_const_of_deriv_eq_zero`; no gap |
| R592 `orbital_slope` | `docs\attr-magnetism\derive\DERIVE-ORBITAL-SLOPE.md` | At every speed, every setting, every place and origin: −∇_B H = (q/2)(X − O) × V = q C² L_O/(2E), E = γE* the amount of energy the laboratory reads for the moving centre; the orbital factor is exactly 1 against E/C² and 1/γ against the rest amount; the page's low-speed g_L = 1 is the limit V → 0 (an approximation, retired). PROVED IN SCRATCH. OS-0 (every setting map, every kinetic entry) is the derivative of a composition: ONE-LINE | `proof_cards\R592_orbital_slope.md`; **LIKELY**; Mathlib `HasDerivAt.sqrt`, `crossProduct`, `triple_product_permutation`; no gap |

Scratch Lean, all in `LEAN\patterns_codex2\hold_derive_a\`, compiled one at a time with `lake env lean` from `LEAN\patterns\` (script `run.sh`, log `runs.txt`); every proved theorem prints the standard axioms only:
- `ExcThirdCentre.lean` sha256 `6b2f7312f7c5a54b452b1499a19da2bf790a256896d872f644576dca94d9f1a7`: exit 0, 0 `sorry`.
- `MirrorLift.lean` sha256 `d592f2fce8f1e34454db332887e4516d1ced8a4392f0bb139d85335dd8b76434`: exit 0, 0 `sorry`.
- `OrbitalSlope.lean` sha256 `224c4440b7af3b9168d8cad034c704f5b508d1d9bbaee1cbfc1e3bfd4e850195`: exit 0, 0 `sorry`.
- `RestAxes.lean` sha256 `d776f84efc49f4348a6abec73829e6414af36b0fe39e5a40f85eab753cabf430`: exit 0, 2 `sorry` (the two main statements; the lemma TA-0 proved).

Scripts (not load bearing; all outputs as derived): `docs\attr-exclusion\derive\scripts_third_centre\third_centre_checks.py` (exact integers); `docs\attr-handedness\derive\scripts_mirror_lift\mirror_lift_checks.py` (sympy, exact); `docs\attr-magnetism\derive\scripts_rest_axes\rest_axes_checks.py` (sympy exact; mpmath 40 digits); `docs\attr-magnetism\derive\scripts_orbital_slope\orbital_slope_checks.py` (sympy exact; mpmath 50 digits). Each writes its `_output.txt` beside it.

## 2. Corrections to statements on file (each a false clause corrected to its true form; nothing weakened)

1. **R554.** "With a second orbital family about a third centre, rotation-invariant pair waves occur with both full-exchange signs, for every j" (register, `OPEN_PROOFS.json` EXC15, SPEC 3.3 "Boundary (general)", the page's 2.3) is false for families more than 2j apart (j = ½, s and d: 0 positive, 3 negative) and for one family about a third centre. True form: "whose degree differs from the first by at most 2j". The boundary claim (C3's hypotheses are needed) keeps full strength: for every j some third-centre class opens both sectors.
2. **R581.** "so a lift keeps the winding" (register, HAN23, SPEC 3.2, the page's 3.2) is false for lifts outside the right circle (the half-turn reverses it). True form: the involutive lifts (P13 (b)) are ±1 and keep it, and so does every lift in the right circle. The gate card's step "homotopic to the identity" does not carry the winding as the documents define it; removed from the card.
3. **R585.** The compatibility of the comparison with the form is g′ = Γᵀg + gΓ (the derivation's own first draft had the other sign; its script caught it before anything rested on it).
4. **R592.** The page's "the low-speed limit returns g_L = 1 as an instance" is a limit, not an instance; the low-speed form leaves as an approximation (G3) and the exact slope at every speed replaces it.

The pages, SPECs and register are not edited here; the corrections are for the controller and the builders.

## 3. What is not yet understood (nothing offered to close any of it)

- R554: which sector a kind's pairs occupy where rotation leaves both open (EX-P06, the Granularity of the joint pattern; SPEC 2.9); EX-P05 and M1 stay UNTRACED.
- R581: which lift the physical mirror is (P13, UNTRACED; the earlier page: "Distinguishing a physical mirror lift requires an independent internal reference or a construction that predicts its response").
- R585: what turns the axes that move with a packet (P8 and k, as SPEC 3.4 says); which compatible comparison a free spin follows where clock rates differ (T1): no TA statement depends on it, it decides only which turn is called zero. The rulers are not reported as not understood: an arrangement's comparison is computed by the bridge (f · dr, step by step), an instance computation not needed by C4.
- R592: P7 itself (under test; `unify-electrostatics` Q-4) and BIND (a hypothesis of the class).

## 4. Premises and laws (PHYSICS_RULES.md item 7), summary

Every result carries its premise table and law list in its derivation. The unreviewed laws and imports they rest on: R554: EX-P05, M1 (no IMPORT). R581: P13 (a) to (c), P4 (no IMPORT). R585: P8, T1 (a reading), P7 (the instance), S-I through row 50 (no IMPORT; the Levi-Civita comparison is an IMPORT not used). R592: P7, IP3, BIND; ACTION (IMPORT under the standing words) for the Legendre form of H and the bend instance. Conservation: R554, R581 use none of A3.1 to A3.4; R585 uses A3.2 (and A3.3 through `moving_observer_reads`); R592 uses A3.1, A3.2, A3.3. No law introduced by this run.

## 5. The numbers of the gate's G8 for the four cards

New proofs proposed: N = 5 general (`exc_third_centre`; `mirror_lift`; `rest_axes_transport` with `spin_transport_kept`; `turn_law`; `orbital_slope`), S = 0, W = 0, T = 0. Worked example held for the author: one (R554: two-electron levels about a nucleus as the deciding observation; not computed). OS-0 of R592 is ONE-LINE (no card).

## 6. PHYSICS_RULES.md item 8

R554, R581: no premise of general relativity touched. R585: general relativity's choice of one comparison (the Levi-Civita connection) for carried axes is shown to decide only which turn is called zero; TA-1 to TA-3 hold for every compatible comparison. R592: the premise of one fixed amount of energy carried between observers: the slope's denominator is the amount the laboratory reads, γE*; with the fixed number E* it is wrong by γ at every speed. None touches the step by which general relativity merges the frames' values into one boundary.

## 7. Checks run

`GR-Dec 3\project\tools\check_words.py` on the four derivations and the four cards: 0 hits in our own sentences in each (two first hits fixed by rewording: one in R554, one word repeated five times in R592). No author's words are quoted except as HINT with their source; no "Chris" in any file. Times: every time written was read from `date`.

## For the author

1. R554: "with a second orbital family about a third centre, both signs occur" holds only when the families' degrees differ by at most 2j; corrected to the true statement, nothing weakened (section 2, item 1).
2. R554: worked example held (gate point 5): the levels of two electrons about a nucleus as the observation deciding which sector such pairs occupy where rotation leaves both open; it waits for your yes by name.
3. R581: "a lift keeps the winding" holds for the involutive lifts (and every lift in the right circle), not for every lift; corrected; the claim keeps its strength because P13 makes the mirror an involution on the points (section 2, item 2).
4. R592: the orbital factor is exactly 1 at every speed against the amount of energy the laboratory reads for the moving centre (γE*/C²), and 1/γ against the rest amount; the low-speed form leaves as an approximation.

## For Codex (pure mathematics, by the division test; not done here, the brief says no Codex)

1. R585: the proofs of `rest_axes_transport` and `spin_transport_kept` in `RestAxes.lean` (algebra on finite sums and `IsOpen.is_const_of_deriv_eq_zero`; the pseudo code is in the card), and `turn_law` (TA-5).
2. R581: COVER, every R with RᵀR = 1 has g₀ ∈ SU(2) with `rot α β = R.det • R` (an explicit g₀ by the four cases of the largest diagonal entry), to remove `hcov`.
3. R554: TC-3's "only if" waits on the representation theory of SU(2) in Mathlib (the gap of R551, R572); not needed by the claim.

Tokens used: about 230,000 (an estimate from the size of this run's context; no counter is available to the agent).
