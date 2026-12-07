**State: CHECKED AND FIXED, Sunday 6 December 2026, fixed 21:55 to 22:07 PST (by `date`; FIX-HOLD-A).** THEORY_COMMON read; GR_PROMPT.md read (this derivation uses A3.1 to A3.3). Checked by CHECK-HOLD-A (`reviews\CHECK-HOLD-A.md`, section 4): OS-0, OS-1, the instances and closed orbits agree; "the factor" (the name of E) and section 8 agree after correction; none does not agree. Its two corrections R592-1 and R592-2 applied in its words, each marked [Fix R592-n] where it places it (R592-1 also in the card's output); one narrowing, the check's N2 (R592-2, section 8), and none added. Section 10 lists each change, the places left as written and the candidates for the next check. The unreviewed laws and imports the results rest on are unchanged: P7, IP3, BIND (UNTRACED); ACTION (IMPORT) for the Legendre form of H and instance (c). Scripts after the fix: `orbital_slope_checks.py` and the check's `r592_orbital_slope_check.py` exit 0, all True, each output byte-identical to the stored one. The card's statement compiled again (`LEAN\patterns_codex2\fix_hold_a\FixR592.lean`, no `sorry`, standard axioms only). The card's gate line: re-gate: GO (CHECK-HOLD-A). `GR\project\tools\check_words.py` after the fix: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words, on this file and on the card. NEXT: the gate run again on the card.

STATE as first written (HOLD-DERIVE-A), kept as the record: (Sun 6 Dec 2026, 21:06 PST by `date`; work from 20:17): DONE, first version, not yet checked (T2 owed). THEORY_COMMON read; GR_PROMPT.md read (the slope refers to the amount of energy the laboratory reads for a moving centre, A3.1 to A3.3). The statement at every speed is derived (OS-0, OS-1) and OS-1 is PROVED IN SCRATCH (`HoldDeriveA.Orbital.orbital_slope`, `LEAN\patterns_codex2\hold_derive_a\OrbitalSlope.lean`, `lake env lean` exit 0, no `sorry`, axioms `propext`, `Classical.choice`, `Quot.sound`). Checks: `scripts_orbital_slope\orbital_slope_checks.py` (sympy exact; mpmath at 50 digits), all True. Card: `TR\proof_cards\R592_orbital_slope.md` (updated in place). NEXT: the independent check (T2), then the gate again. No page, SPEC, register, registry or FROZEN file changed; no `lake build`.

# DERIVE-ORBITAL-SLOPE: the orbital slope of a charge at every speed is (q/2)(X − O) × V, that is q C² L/(2E) with E = γE* = H − W0, the centre's own amount (rest and motion) as the laboratory reads it, without the setting-independent entries J_QΩ and U_b [Fix R592-1]

Row R592 (`ORBITAL-SLOPE`, `docs\attr-magnetism\OPEN_PROOFS.json` row AMG11), the orbital case of claim C3 of `attr-magnetism` (SPEC 3.3 (I); list (a) a2: "the orbital slope at every speed in place of the low-speed Hamiltonian (G3)"). Template T1 of `specs\THEORY_STEP_BRIEFS.md`, in the form of `GR-Dec 3\specs\DERIVE-RALL_MESSAGE.md`. Written by HOLD-DERIVE-A (Claude), 6 December 2026.

**Read, with the version.** `THEORY_COMMON.md` and its read-first list; `PHYSICS_RULES.md` items 7 to 14; `GR_PROMPT.md` v0.1 (sections 3, 4); `specs\PRE_PROOF_GATE.md`; T1; `docs\attr-magnetism\SPEC.md` (state 6 Dec 05:02), 3.1, 3.3, the cards M1, M2, the lists; the earlier page `Attributes\Magnetism\Magnetism.md` (site clone; HINT until rebuilt), section 9 (its item 3, the low-speed slope) and its premise appendix A7 of the Handedness page (the centre reduction); the gate's entry for R592; the register row R592. About 0.2 MB. The first paper is not used.

---

## 0. The result in brief

Notation. A centre of charge J_Q (q = κ_Q J_Q, DEF Q-1) at place X with canonical momentum p, in a laboratory over which the integral of f · dr between every two parts is zero (SPEC 3.3's domain: one clock rate over the laboratory, its readings converted into A's units by that one f, A3.2). The comparison A = Ω dt − a·dX (P7). The kinetic momentum π = p − J_Q a. The amount of energy of the centre H = h(X, π) + J_Q Ω(X) + U_b(X), every entry once (A3.1), with the setting B entering only through a. The velocity is V = ∂H/∂p.

- **OS-0 (every setting, every kinetic entry; the derivative of a composition).** For every a(X, B) differentiable in the setting B and every kinetic entry h(X, π): at fixed place and canonical momentum, −∂H/∂B_k = J_Q V · ∂a/∂B_k, at every B and every speed. This is the derivative of a composition (`HasFDerivAt.comp`): no new proof (G2: ONE-LINE).
- **OS-1 (`orbital_slope`, the row's class: a uniform setting, IP3's kinetic entry, every speed).** With a uniform setting, J_Q a = (q/2) B × (X − O) for any origin O, and IP3's entry h = √(E*² + C² π·π) (M_I = E*/C²):

  −∇_B H = (q/2) (X − O) × V = (q C²/(2E)) (X − O) × π = (q/(2γ M_I)) L_O,

  with E = √(E*² + C² π·π) = γ E* = H − W0, the centre's own amount (rest and motion) as the laboratory reads it, without the setting-independent entries J_QΩ and U_b [Fix R592-1], V = C² π/E, |V| < C, π = γ M_I V, L_O = (X − O) × π the kinetic angular momentum about O. Exact, at every setting B (not only at B = 0), every speed below C, every place, every origin. PROVED IN SCRATCH.
- **The factor.** Referred to E/C² = γ M_I, with E = γE* = H − W0, the centre's own amount (rest and motion) as the laboratory reads it, without the setting-independent entries J_QΩ and U_b [Fix R592-1], the orbital factor is 1 at every speed: μ = q L/(2 E/C²). Referred to the rest amount E*/C² = M_I, it is E*/E = 1/γ. Against the complete amount H/C² (A3.1) the factor is (E + W0)/E. [Fix R592-1]
- **The page's form** μ_L = (q/2M_I) L, g_L = 1 "at low speed" is the limit V → 0 of the exact factor 1/γ (a limit, exact: script A7). It is not an instance by substitution (at V = 0 exactly, L = 0 too): it was an approximation, and the proof gate retires it; OS-1 replaces it at every speed.
- **Instances.** (a) A bound orbit at B = 0 (the page's case): μ_L = (q/(2γ M_I)) L with L = (X − O) × p. (b) A circular orbit of radius r at constant speed V about O: |μ| = q V r/2 = (q/(2γ M_I)) |L|. (c) A charge circling in the uniform setting itself (the planar bend of SPEC 3.3 (I), ω_c = qB/(γ M_I), on file): about the orbit's centre, μ = (q/2) r × V = −(γ M_I V²/(2B²)) B, opposite to B for either sign of q.
- **Closed orbits.** On every closed orbit the time mean of −∇_B H, (q/2)⟨(X − O) × V⟩, does not depend on the origin O (⟨V⟩ = 0); for a planar orbit it is q times the area swept per unit time along the orbit's normal (script B2). Not needed by the claim; no card.

---

## 1. What the gate says is owed

`reviews\PRE-PROOF-GATE-W2.json`, row R592: check 6 "HOLD: no statement at every speed; the derivation comes first (register)"; check 7 "POSSIBLE: to be re-assessed once stated"; card input "GAP: the statement from the derivation"; waits "the derivation T1 at every speed (no statement on file)". This derivation gives the statement at every speed (OS-1), its general frame (OS-0), its proof (scratch Lean) and the card.

## 2. The setup in the words on file, before any calculation

- The earlier page, section 9, item 3 (HINT): "**Charge circling in external space.** For uniform weak **B**, use **a** = (κ_Q/2)**B** × **X**. In a low-speed bound orbit with a setting-independent binding energy U(**X**), the Hamiltonian at fixed canonical momentum is H = |**p** − (q/2)**B** × **X**|²/(2M_I) + U(**X**) = H₀ − (q/2M_I) **B**·(**X** × **p**) + O(B²). The energy slope at zero setting is therefore **μ**_L = (q/2M_I)**L**, g_L = 1. This is exact for the stated linear slope at low speed."
- SPEC 3.3, (I): "the orbital slope μ_L = (q/2M_I)L, g_L = 1, on file at low speed only (G3; a2)". SPEC, PORT, Retired: "the low-speed Hamiltonian of §9 (3) (G3)"; and "'+ O(B²)' (the slope is a derivative)".
- The register, R592: "The orbital slope of a charge circling in a uniform setting at every speed, in place of the low-speed Hamiltonian at fixed canonical momentum (mu_L = (q/2M_I)L, g_L = 1, on file at low speed only)."
- SPEC 3.3, P7 class: "A = Ω dt − a·dX … L_int = −J_QΩ + J_Q **a**·**V**"; IP3: "**P** = γM_I**V**, M_I = E_*/C² (UNTRACED; `space-inertia`)"; the domain quoted above.
- The centre reduction (the Handedness page's A7, HINT): "p_i = E_*v_i/(c²q_t) … H = p·v + q_tE_* = E_*/q_t", with q_t = √(1 − v²/c²).

**The class, kept as the page set it:** the slope is the derivative of the centre's amount of energy with respect to the setting at fixed canonical momentum and place; the setting is uniform (a = (κ_Q/2)B × (X − O)); the binding is independent of the setting. The changes from the page are only these: no speed is assumed small, the derivative is taken at every B (not only at B = 0), the remainder "+ O(B²)" is not written (the slope is a derivative; nothing is truncated), and the origin O is any point.

## 3. Premises, laws, conservation

| Id | Statement | Label | Used in |
|---|---|---|---|
| P7 | the comparison on paths in M3,1, A = Ω dt − a·dX; L_int = −J_QΩ + J_Q a·V | UNTRACED, under test (SPEC 3.3) | OS-0, OS-1 |
| IP3 | the centre's kinetic entry: L₀ = −E* √(1 − V²/C²), so P = γ M_I V, M_I = E*/C², and h = √(E*² + C² π·π) | UNTRACED (`space-inertia`; IP1 to IP4) | OS-1 |
| UNIF | a uniform setting: J_Q a = (q/2) B × (X − O) for an origin O; then (∇ × a)/κ_Q = B | DEFINITION of the class (B a calibrated response, SPEC 3.1) | OS-1 |
| Q-1 | q = κ_Q J_Q | DEFINITION (DEF Q-1) | OS-1 |
| BIND | the binding U_b(X) and J_Q Ω(X) do not depend on the setting | UNTRACED (the page's "setting-independent binding energy"); a hypothesis carried in the statement (W0 in Lean) | OS-1 |
| SLOPE | the orbital slope is −∂H/∂B at fixed place and canonical momentum | DEFINITION (the page's "energy slope", carried to every B) | OS-0, OS-1 |
| ACTION | the centre's motion from the variation of an action (Legendre: p = ∂L/∂V, H = p·V − L) | IMPORT under the standing words (SPEC 3.3: "the force as the centre variation of an action"); used here for the Legendre step that writes H in p, and for the bend instance (c) | OS-1's H; instance (c) |
| DOMAIN | one clock rate over the laboratory (the integral of f · dr between every two parts is zero) | the class of SPEC 3.3 (`same_clock_iff_fdr_integral_zero`, PROVED, reviewed) | the reading in A's units |

**Law list.** P7 (UNTRACED, under test; load bearing for OS-0 and OS-1). IP3 (UNTRACED; load bearing for OS-1's γ). BIND (UNTRACED; a hypothesis of the class). ACTION (IMPORT under the standing words, as SPEC 3.3 lists it; it writes the amount of energy in the canonical momentum and gives the bend of instance (c); OS-1 as a statement about H does not need it once H is given, and the Lean takes H as given). No law is introduced. **Unreviewed laws and imports the results rest on:** P7, IP3, BIND; ACTION (IMPORT) for the Legendre form of H and for instance (c).

**Conservation.** A3.1: H is the centre's amount of energy with each entry once (the kinetic entry, J_Q Ω, the binding); the setting's entry is the term J_Q a inside π, not a separate amount held by a field (FIELDS F-3, F-5: B is a calibrated response). A3.2: one clock rate f over the laboratory converts every amount the laboratory reads into A's units by the same factor f, so A's slope is f times the laboratory's, with B the laboratory's calibrated response. A3.3: the amount the laboratory observer reads for the moving centre is E = γE*, the denominator of OS-1 (IP3 gives it; `moving_observer_reads` reads amounts at γ times between observers in relative motion, the same γ; consistent, not used as a premise). A3.4 is not used.

## 4. The derivation

**OS-0.** H depends on B only through π = p − J_Q a(X, B). At fixed X and p, ∂H/∂B_k = (∂h/∂π)·(−J_Q ∂a/∂B_k), and ∂h/∂π = ∂H/∂p = V. So −∂H/∂B_k = J_Q V·∂a/∂B_k. ∎ (The derivative of a composition; it holds for every kinetic entry h and every setting map a, uniform or not, at every speed; in a laboratory where the clock rates differ it holds with V = ∂H/∂p in the observer's own coordinates. No new proof.)

**The Legendre step (IP3 with P7).** L = −E* √(1 − V²/C²) − J_Q Ω − U_b + J_Q a·V gives p = ∂L/∂V = γ (E*/C²) V + J_Q a, so π = γ M_I V; and H = p·V − L = γ E* + J_Q Ω + U_b, with γ E* = √(E*² + C² π·π) because E*²/(1 − V²/C²) = E*² + C² γ² M_I² V². (Script A6, for every V with |V| < C.)

**OS-1.** For UNIF, J_Q ∂a/∂B_k = (q/2) e_k × (X − O), so by OS-0, −∂H/∂B_k = (q/2) V·(e_k × (X − O)) = (q/2) e_k·((X − O) × V) (the triple product is cyclic). With V = C² π/E (script A1): −∇_B H = (q C²/(2E)) (X − O) × π; and E = γ E* (script A3) gives (q/(2γ M_I)) L_O. |V| < C because V·V = C⁴ π·π/E² and E² = E*² + C² π·π > C² π·π. ∎ (Lean: the derivative along every direction δ of the setting, with the four conclusions; `orbital_slope`.)

**The factor.** μ := −∇_B H = q L_O/(2 E/C²): factor 1 against the moving amount; E*/E = √(1 − V²/C²) against the rest amount (script A5), which tends to 1 as V → 0 (script A7).

**Instances, by substitution.** (a) B = 0: π = p, L_O = (X − O) × p. (b) Circular orbit: V ⊥ (X − O), |X − O| = r, |L_O| = γ M_I V r, |μ| = q V r/2. (c) The bend: on P7 with IP3 and a uniform B ⊥ V, the centre circles at ω_c = qB/(γ M_I) (SPEC 3.3 (I), on file), radius r = γ M_I V/(|q| B); about the orbit's centre, (q/2) r × V points against B for either sign of q, with size |q| V r/2 = γ M_I V²/(2B).

**Scratch Lean** (`OrbitalSlope.lean`, sha256 `224c4440b7af3b9168d8cad034c704f5b508d1d9bbaee1cbfc1e3bfd4e850195`, the file as compiled at 20:49:54 PST, exit 0, no `sorry`). Statement: for every C > 0, E* > 0, q, W0, X, O, p, B, δ, with E and V given by their defining equations: `HasDerivAt (fun t => √(E*² + C² π(B + tδ)·π(B + tδ)) + W0) (−(q/2) δ·((X − O) × V)) 0`, `V·V < C²`, `π = (E/C²) V`, `E √(1 − V·V/C²) = E*`. Proof: π(B + tδ) = π − t w, w = (q/2) δ × (X − O); the polynomial in t; `HasDerivAt.sqrt`; `triple_product_permutation` twice; `field_simp`.

## 5. The checks (not load bearing)

`scripts_orbital_slope\orbital_slope_checks.py`, output beside it. A1 V = ∂H/∂p = C²π/E; A2 −∇_B H = (q/2)(X − O) × V at every B, X, O, p; A3 1/√(1 − V²/C²) = E/E* and π = γ(E*/C²) V; A4 −∇_B H = (q C²/(2E))(X − O) × π; A5 the factor against the rest amount is E*/E, against the moving amount 1; A6 the Legendre step for every V; A7 the limit 1 as V → 0 (all sympy, exact, True). B1 five random points at 50 digits: the largest difference between the numerical derivative and (q/2)(X − O) × V is 2.0 × 10⁻⁵¹. B2 a closed orbit (an ellipse with a vertical wobble, traversed at varying speed; trapezoid sum over 2000 points, exact for its trigonometric integrand up to the precision): the mean moment is (0, 0, 0.112) for two origins, the same to 2.2 × 10⁻⁵¹, and 0.112 = (q/2)(0.7)(0.4) exactly. Digits shown are rounded for display only.

## 6. What changes in the statement on file

| Place | On file | Now |
|---|---|---|
| register R592; `OPEN_PROOFS.json` AMG11; SPEC 3.3 (I) | "the orbital slope μ_L = (q/2M_I)L, g_L = 1, on file at low speed only" | OS-1: −∇_B H = (q/2)(X − O) × V = q C² L_O/(2E) at every speed, every setting, every place, every origin; factor 1 against the moving amount E/C², 1/γ against the rest amount. The low-speed form is its limit V → 0, retired as an approximation (G3); not weakened: OS-1 shows it and more |

## 7. Where the derivation stops (not yet understood)

- **P7 itself** (the charge comparison extended to paths in M3,1) is under test; whether the offset of a moving charge's odds over its whole history gives the V × B term is `unify-electrostatics` Q-4 (SPEC list (b), a task). OS-1 is conditional on P7 and IP3, by name.
- **The binding's independence of the setting** (BIND) is a hypothesis of the class; which bound waves meet it is not derived here.
- **The shift of a bound level when the setting is turned on slowly** equals the orbit's mean of −∂H/∂B at fixed actions by a theorem of Hamiltonian mechanics (the averaging of slowly changed systems); that theorem is not used and no claim here needs it.

Searched before writing these items: `catalog_search.py` "orbital magnetic moment of a charge circling at every speed q over 2 gamma M L" (nearest MSG:911, MSG:466, MSG:682: none states it), "energy slope in a uniform magnetic setting at fixed canonical momentum relativistic" (nearest MSG:805, MSG:925 (a force is the offset of the density centre: the slope here is not a force), `MOMENTUM_GENERAL` PHASE-DENSITY), "orbital g factor equal one at every speed with the moving amount of energy" (nearest `moving_observer_reads` and its copies: the γ of readings between observers, not the slope); `--lean-uses crossProduct HasDerivAt`: 0 declarations.

## 8. Exactly where this goes against established physics

- **The premise of established physics, as a premise.** Two statements of established physics (IMPORT, comparison only): the slow-motion factor g_L = 1 with the rest inertia, μ_L = (q/2M)L; and the moment of a moving point charge, (q/2) r × v, which for a circular orbit is the loop moment qVr/2 = qL/(2γM) at every speed. [Fix R592-2; narrowing N2]
- **What the mathematics shows.** At every speed the slope is q C² L/(2E), with E = γE* = H − W0, the centre's own amount (rest and motion) as the laboratory reads it, without the setting-independent entries J_QΩ and U_b [Fix R592-1]: the factor is 1 against E/C² and 1/γ against the rest amount (OS-1). Bridge: OS-1 agrees with the second at every speed and with the first only in the limit V → 0; agreement is no result. [Fix R592-2]
- **General relativity (PHYSICS_RULES.md item 8).** No premise of general relativity is tested in this class (one clock rate over the laboratory). The denominator γE* is the reading between observers in relative motion (A3.3, `moving_observer_reads`); established relativity carries the same γ. Writing E* there would give a slope wrong by γ at every speed; established physics writes the rest amount there only in its slow-motion form. [Fix R592-2; narrowing N2] The step by which general relativity merges the frames' values into one boundary is not touched.
- **The observation that could decide.** The same γ appears in the bend of SPEC 3.3 (I), ω_c = qB/(γ M_I), in the same class; for the orbital moment of fast charges, none named yet.

## 9. The Lean obligation and the gate lines

The card: `TR\proof_cards\R592_orbital_slope.md` (updated in place): `orbital_slope` (OS-1), PROVED IN SCRATCH. OS-0 is the derivative of a composition (`HasFDerivAt.comp`): ONE-LINE, no card. Chance: **LIKELY** (proved in scratch). Mathlib: `HasDerivAt.sqrt`, `hasDerivAt_id`, `hasDerivAt_pow`, `HasDerivAt.const_mul`, `HasDerivAt.add_const`, `crossProduct` (bilinear), `triple_product_permutation`, `Real.sqrt_div'`, `Real.sq_sqrt`, `Real.sqrt_sq`; no gap.

| Gate | `orbital_slope` (OS-1) |
|---|---|
| G1 claim | attr-magnetism C3's orbital case (SPEC 3.3 (I); list (a) a2) |
| G2 not already proved | none on file (section 7's searches); OS-0 is the derivative of a composition (ONE-LINE) |
| G3 general | every speed below C, every setting B, every place X, origin O, canonical momentum p, every direction δ, every setting-independent entry W0, every C > 0, E* > 0, q; the three distance coordinates are the allowed specific case (the cross product); the low-speed form leaves (an approximation) |
| G4 no special place | the origin O is any point; no region enters |
| G5 not one objection | the general form of the slope the page wrote at low speed |
| G6 not weaker | it shows the page's slope as its limit, and more (every speed, every B) |
| G7 needed | C3's orbital case has no statement at every speed without it |
| G8 reported | new proofs N = 1 (OS-1, general), S = 0, W = 0, T = 0 |
| G9 physics proof | one beside OS-1, when placed (T6) |
| G10 reviewed | the checker's brief carries G1 to G9 |

## For the author

1. The orbital slope at every speed is q C² L/(2E), E = γE* = H − W0, the centre's own amount (rest and motion) as the laboratory reads it, without the setting-independent entries J_QΩ and U_b [Fix R592-1]. Against that amount the orbital factor is exactly 1 at every speed; against the rest amount it is 1/γ. The page's low-speed form is the limit and leaves as an approximation (the proof gate). Listed for you; nothing is asked.

## 10. Corrections applied

FIX-HOLD-A, Sunday 6 December 2026, from 21:55 PST (by `date`). Source: `TR\reviews\CHECK-HOLD-A.md`, its corrections R592-1 and R592-2 (its section 6), its narrowing N2 (its section 7) and its re-gate (its section 9). The check finds no statement that does not agree: OS-0, OS-1, the instances and closed orbits AGREE; "the factor" and section 8 AGREE AFTER CORRECTION. Each change stands where the check places it, in the check's words, marked [Fix R592-n]. Copies before the fix, beside each file: `DERIVE-ORBITAL-SLOPE.before_fix.md` (sha256 `201cf38c…8f1b`), `TR\proof_cards\R592_orbital_slope.before_fix.md` (`1a54012d…55d3`); the hashes after the fix are in `TR\reviews\FIX-HOLD-A_HANDBACK.md`.

- **[Fix R592-1]** The old naming "E the amount of energy the laboratory reads for the moving centre" replaced by the check's "E = γE* = H − W0, the centre's own amount (rest and motion) as the laboratory reads it, without the setting-independent entries J_QΩ and U_b", at each place the check names: the title (the old words stood there); §0, OS-1's line (the old naming did not stand in that line itself: its "with E = √(E*² + C² π·π) = γ E*" defines E without naming it; the check's naming is added there, after "γ E*"); §0, "The factor" (the old naming stood there as "the amount of energy of the moving centre as the laboratory reads it"; replaced), and under it the check's added sentence "Against the complete amount H/C² (A3.1) the factor is (E + W0)/E."; §8, "What the mathematics shows" (the old words stood there); "For the author", item 1 (they stood there as "E = γE* the amount of energy …"); the card's output (the old naming did not stand there; the check's naming is added after "at every setting and every speed below C"). The check's reason: A3.1 makes H the complete amount; E = H − W0 (its script 5c).
- **[Fix R592-2] (narrowing N2)** §8: the first bullet's sentence after its heading, the second bullet's bridge sentence and the third bullet's sentences on the premise of one fixed amount, each replaced by the check's new words; the third bullet's last sentence ("The step by which general relativity merges the frames' values into one boundary is not touched.") kept.
- **The card** (`TR\proof_cards\R592_orbital_slope.md`): R592-1 in the output; its gate line marked "re-gate: GO (CHECK-HOLD-A)"; a line "Changes (FIX-HOLD-A)" added. Its Lean statement is unchanged.

**Physics item 9, in so many words.** One narrowing, the check's N2 (R592-2), in the check's words. What: where OS-1 goes against established physics, and the item on general relativity. Where: §8. Why: established relativity's own moment of a moving point charge equals OS-1 at every speed (the check's script 8b, comparison only); the difference is only against the slow-motion statement; in a laboratory with one clock rate no premise of general relativity is tested. The premise of general relativity the weaker wording assumes: none; the burden stays where the derivation put it for the slow-motion statement. OS-1, its factor 1 against γE*/C², its factor 1/γ against the rest amount, and the retirement of the slow-motion form keep their full strength. R592-1 names the amount E correctly (a name, not a narrowing; the result is unchanged with E = γE*). No narrowing is added here.

**Left as written** (a sentence that states a corrected result at a place the check does not name; listed, not changed):
- R592-1: §3, "Conservation" ("A3.3: the amount the laboratory observer reads for the moving centre is E = γE*"); §4, "The factor" ("factor 1 against the moving amount"); §5, A5 ("against the moving amount 1"); §6, the table ("factor 1 against the moving amount E/C²"); the hand-back of HOLD-DERIVE-A (its table's R592 row and "For the author" item 4), not a file of this fix. The catalog search words of §7 ("with the moving amount of energy") are a record of a search, not a statement.
- R592-2: the hand-back of HOLD-DERIVE-A, section 6 (R592: "the premise of one fixed amount of energy carried between observers … wrong by γ at every speed"), not a file of this fix.
- Out of date, not named: the state line as first written is kept below the new state line as the record.

**Candidates for the next check** (none applied):
1. From R592-1: §3's A3.3 sentence, §4's "The factor", §5's A5, §6's table: each says "the moving amount" for E without "without the setting-independent entries"; and whether §4's "The factor" also carries the sentence on H/C².

**Not corrections, not carried in:** the check's 4.6 objections; its section 10 (R592: P7 and BIND, unchanged from §7 here).

**The scripts, re-run** (byte-identical copies run in `TR\reviews\FIX-HOLD-A_work\`; outputs and `runs.txt` there). `python -I -B -X utf8 orbital_slope_checks.py` (22:00:14 to 22:00:17 PST): exit 0, all True (A1 to A7; B1, B2 as derived), output byte-identical to the stored `scripts_orbital_slope\orbital_slope_checks_output.txt` (sha256 `d5894ad2…153b`). The check's `r592_orbital_slope_check.py` (22:01:56 to 22:02:31 PST): exit 0, output byte-identical to the check's `r592_orbital_slope_check_output.txt` (`1b721b94…1d24`), among its lines 5c (the factor against H/C²) and 8b (the loop moment qVr/2, IMPORT, comparison only).

**Lean compiled again** (22:06:15 to 22:06:23 PST, by `date`; it waited for a gap in another agent's Lean runs): `LEAN\patterns_codex2\fix_hold_a\FixR592.lean`, the checker's `CheckOrbitalSlope.lean` with only the namespace and one header line changed, `lake env lean` from `LEAN\patterns`: exit 0, no `sorry`, no warning; `orbital_slope` (the card's statement) on `propext`, `Classical.choice`, `Quot.sound` only (output `FixR592_compile_output.txt` beside it).

**`GR\project\tools\check_words.py` after the fixes:** see the state line.
