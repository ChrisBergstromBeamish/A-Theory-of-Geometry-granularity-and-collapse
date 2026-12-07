# DERIVE-SPAN · In two or more distance coordinates, the outcomes of a change that the earlier state does not fix span every direction of the parts' velocities for every body whose momentum in the named time is not zero, and for every body of three or more parts at any momentum; only a body of two parts whose momentum is zero has the confined span, exactly ε₁z₁ + ε₂z₂ = 0

**State: CHECKED AND FIXED, Sunday 6 December 2026, fixed 21:43 to 22:03 PST (by `date`).** THEORY_COMMON read; GR_PROMPT.md read. Checked by CHECK-HOLD-G (`reviews\CHECK-HOLD-G.md`): SPAN-G (a) agrees; (b) agrees for d ≥ 2 and after correction for d = 1; (c) agrees as stated (its open item kept); "Document 5's H4 is now derived" agrees after correction; no statement does not agree. Its three corrections applied in its words, each marked [Fix Cn] where it places it; its two narrowings (for d = 1, n = 2 one direction only when the other point of O is a possible outcome; Theorem B2's common outcomes on COL-OPEN with Document 5's own-state hypothesis) said in section 13 with what, where and why; COL-OPEN named as a hypothesis Document 5's COL does not hold; the places left as written are listed there. The card's gate line carries the check's re-gate: (a) GO (POSSIBLE), (b) GO (LIKELY); its statements do not change. Scripts after the fixes: `scripts_span\span_checks.py` "all predicted checks pass", output byte-identical to the stored one; the check's `r281_span_check.py` 65 PASS, "all checks pass", byte-identical to the check's output, stored as `scripts_span\check_hold_g_r281_rerun_after_fix_output.txt`. `check_words.py` (22:01 PST, and again after this state line was written): 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words (this file and the card). Copies before the fix: `.before_fix.md` beside this file and the card. No sub-agent, no Codex, no `lake build`; no file changed but this file, its card and the stored outputs section 13 names. **As first written:** DONE, Sunday 6 December 2026, written between 20:39 and 20:55 PST (by `date` at both ends), by HOLD-DERIVE-G (the 2026 Laptop). THEORY_COMMON read; GR_PROMPT.md read (the derivation uses A3.1 and A3.4 as the change keeps them, D7 of `GR-Dec 3\doc5\derive\ATONCE_GENERAL.md`; every amount is in the one observer's units of Document 5's setting, as section 6 says). Template T1 of `specs\THEORY_STEP_BRIEFS.md` with its model `GR-Dec 3\specs\DERIVE-RALL_MESSAGE.md`; `PROOF_GATE.md`, `PREMISE_RULE.md`, `specs\PRE_PROOF_GATE.md` whole. The row: R281 SPAN (`plan\OPEN_PROOFS_REGISTER.json`; member FCE08 of `force-carrying-excitation`, held by `gr-doc5-at-once`, its NU-5 and premise P10, H4); what the gate found owed: `reviews\PRE-PROOF-GATE-W1.json` (check 1 HOLD: "the general proof for every body in motion is not written"; pseudo code step 2: "the derivation for every body (owed; shown on exact instances only, CHECK-ATONCE k2)"). Checks: `scripts_span\span_checks.py`, output `scripts_span\span_checks_output.txt` (exact algebra (A1) to (A6); 50-digit spans (B) for d = 1 to 4, n = 2 to 4, momentum zero and not zero; an open patch only (C); one distance coordinate (D); "all predicted checks pass"). The card: `TR\proof_cards\R281_SPAN.md`, updated in place. No Lean written; no page, register, FROZEN file or registry changed. **Next:** the independent check (T2); then the card to the freeze.

---

## 0. The result in brief

1. **SPAN-G (a), the row's statement and more.** In every number d ≥ 2 of distance coordinates (three the case the author allows), for every body of n ≥ 2 parts of any rest amounts, every momentum P and amount of energy E of its parts for which a change is possible at all (E above the least value E₀ = √(C²|P|² + (Σμ_a)²C⁴) that the momentum allows), and every set of outcomes that holds an open part of the outcomes the conservation laws allow: the differences of the outcome velocity lists span every direction of the parts' velocities **exactly when P ≠ 0 or n ≥ 3**. So every body whose momentum in the named time is not zero has the full span, in every way it can come apart, two parts included and equal rest amounts included; and so has every body of three or more parts, at zero momentum too.
2. **SPAN-G (b), the one confined case, exactly.** For n = 2 and P = 0 the span is {z : ε₁z₁ + ε₂z₂ = 0}, ε_a the parts' energies after the change (the same at every outcome), in every number of distance coordinates.
3. **One distance coordinate (SPAN-G (c)).** Two parts: two outcomes, one direction. Three or more parts at zero momentum: the full span. Three or more parts in motion: the only candidate direction missing is λ_a = cμ_a, and it is missing on no instance checked; that it is missing for no momentum is not shown here.
4. **What it gives Document 5.** H4 (full span), a hypothesis of Corollary A1, Theorem B2 and Theorem C that `ATONCE_GENERAL.md` held "on exact instances only", is DERIVED for every body of the class above, on special relativity at a place (SA-5, IMPORT reduced) and the hypothesis that the possible outcomes hold an open part of the conserved set (COL-OPEN). With it, Corollary A1 reads: at every moment at which such a body can change in a way its earlier state does not fix, what acts on each of its parts is exactly −∇_a𝒰 of the arrangement at that moment (on V0, H1, H2, NL as Document 5 states them). [Fix C3] COL-OPEN is a hypothesis Document 5's COL does not hold; when H4's rows in ATONCE_GENERAL cite SPAN-G, COL-OPEN joins its premise table. H4 stays false for a body of two parts at zero momentum (SPAN-G (b)), as Document 5 already says. Corollary A2's confined span occurs exactly for the two-part changes of a body whose momentum in the named time is zero: now shown for every such body, not on instances. Section 4.7.
5. **Physics item 8.** The premise of the comparison side under test in Document 5 is that a change has a front at the speed of light. SPAN-G removes "exact instances only" from the carrier of Corollary A1 and Theorem B2, so their conclusions against that premise hold for every body of the class. Section 7.

**Unreviewed laws and imports any result rests on:** SA-5 (special relativity at a place, IMPORT reduced to its anchors on the axioms page) for v = C²p/ε, ε² = C²|p|² + μ²C⁴; COL-OPEN (HYPOTHESIS on the options Granularity provides; section 6); for its use in Document 5, the hypotheses Document 5 already names (V0, H1 with HOLD-E, H2, NL), unchanged.

---

## 1. The setup, and the author's words (each a HINT)

**The row, word for word** (register R281): "Every body whose momentum in the named time is not zero has outcomes of a change the earlier state does not fix that span every direction of its parts' velocities (with special relativity at a place)." Its "missing": "Shown on exact instances only (CHECK-ATONCE k2); the general proof for every body in motion is not written." Corollary A1 as it stands (`ATONCE_GENERAL.md` section 3): "Exact instances; the reason in general: for a body in motion the parts' energies after the change depend on the direction of the outcome, so no fixed linear relation holds; its general proof is not written."

**The setup, unchanged** (Document 5's D1, D7, word for word where quoted): "A body is any group K ⊂ A of parts (any shape, any number of parts)"; "At T₀ the parts of a body k take other velocities (their places do not jump); after T₀ the same law acts in both. The change keeps the amount of energy and the momentum (the Collapse obeys conservation)"; "S_k(T₀) is the span of the differences of the velocity lists of k's parts just after T₀ over all possible outcomes." "At every moment" means every moment of the named time (Document 5 section 1, "The time").

- The author (7 November 2026, RL-586, as Document 5's premise table quotes it): "Collapse happens everywhere isntantaneously."
- Registry 2.1 (the author's entry): the collapse moves content and never removes it; the collapse obeys conservation; how it works is out of scope. The author (30 November 2026, msg_919, in registry 2.2): "collapse can only choose between options that granularity provides". So which outcomes are possible is a statement about the options (COL-OPEN, section 6); which outcome is drawn never enters.

**The class of every statement:** every number d of distance coordinates (d ≥ 2 for (a); every d for (b); d = 1 for (c)), every number n ≥ 2 of parts, every set of rest amounts μ_a > 0, every momentum P and every amount E > E₀, every set of outcomes holding an open part of the conserved set; every body of every arrangement (other bodies enter only through Document 5's theorems, not here); every moment. No number of parts, no chosen rest amount, no chosen direction; no place singled out; L nowhere.

## 2. Definitions (DEFINITION; SA-5 IMPORT)

- E: the space of a part's momenta and velocities, a real inner-product space of finite dimension d (the distance coordinates). C > 0 the unit of speed (registry 3.2).
- Part a of body k: rest amount μ_a > 0; momentum p_a ∈ E; own energy ε_a(p_a) = √(C²|p_a|² + μ_a²C⁴); velocity v_a(p_a) = C²p_a/ε_a(p_a), with |v_a| < C (SA-5, special relativity at a place, IMPORT reduced to its anchors).
- **The conserved set** (the shell) of the change: O(P, E) = {p = (p_a) : Σ_a p_a = P, Σ_a ε_a(p_a) = E}, P and E the momentum and the own energy of k's parts just before the change. The change keeps both (D7: A3.4 for the momentum; A3.1 for the energy, with the potential energy unchanged because the places do not jump, and light holding its amount, NL). So the state just before, p_b, lies in O, and every outcome lies in O.
- E₀ = √(C²|P|² + M²C⁴), M = Σμ_a: the least value of Σε_a on {Σp_a = P}, reached exactly when every part moves with one velocity. O has more than one point exactly when E > E₀ (a change is possible at all).
- **The outcomes** Out ⊆ O: the possible outcomes of the change. **COL-OPEN:** Out holds a nonempty open part of O. **The span:** S_k = span{v(p′) − v(p_b) : p′ ∈ Out}, v(p) the list (v_a(p_a)).
- **The annihilator.** For λ = (λ_a) ∈ Eⁿ, F_λ(p) = Σ_a ⟨λ_a, v_a(p_a)⟩. λ vanishes on S_k exactly when F_λ takes one value on Out ∪ {p_b}.

## 3. The general statement (SPAN-G)

For every d, n ≥ 2, μ_a > 0, P, E > E₀, and every Out ⊆ O(P, E) meeting COL-OPEN, with p_b ∈ O(P, E):

- **(a)** If d ≥ 2 and (P ≠ 0 or n ≥ 3): S_k = Eⁿ.
- **(b)** If n = 2 and P = 0: ε₁(p′₁) and ε₂(p′₂) take the same values e₁, e₂ at every point of O, and S_k = {z : e₁z₁ + e₂z₂ = 0} (dimension d) for d ≥ 2; for d = 1, O has two points and S_k is that one direction [Fix C1] when the other point of O is a possible outcome (COL-OPEN on a set of two points allows the outcomes {p_b} alone, and then S_k = {0}).
- **(c)** If d = 1: for n = 2, O has exactly two points and S_k is one direction (for every P) [Fix C1] when the other point of O is a possible outcome (COL-OPEN on a set of two points allows the outcomes {p_b} alone, and then S_k = {0}); for n ≥ 3 and P = 0, S_k = Eⁿ; for n ≥ 3 and P ≠ 0, every λ vanishing on S_k has the form λ_a = cμ_a, and c = 0 unless Σ_aμ_a v_a(p_a) is constant on O.

## 4. The derivation

### 4.1 The dual statement

1. S_k = Eⁿ exactly when the only λ vanishing on S_k is 0 (finite dimension; mathematics: a proper subspace lies in the kernel of a nonzero functional, Mathlib `Submodule.exists_dual_map_eq_bot_of_lt_top`).
2. λ vanishes on S_k exactly when F_λ is constant on Out ∪ {p_b}. By 4.2 (COL-OPEN and analyticity), F_λ constant on Out gives F_λ constant on all of O, p_b included. So: **S_k = Eⁿ exactly when no nonzero λ has F_λ constant on O.** [DERIVED]

### 4.2 The conserved set is a connected analytic surface, and an open part decides

3. On the affine space 𝒜 = {Σp_a = P} (dimension (n − 1)d), Φ(p) = Σε_a(p_a) is real-analytic and strictly convex (each ε_a is, since μ_a > 0), with one critical point, its least value E₀. So for E > E₀, O = {Φ = E} ∩ 𝒜 is a regular level set: a real-analytic surface of dimension (n − 1)d − 1, the boundary of the compact convex set {Φ ≤ E} ∩ 𝒜, which has interior points in 𝒜. It is homeomorphic to a sphere of that dimension, so connected whenever (n − 1)d ≥ 2, that is, except for n = 2, d = 1 (mathematics: convex bodies; regular values).
4. F_λ is real-analytic on O (v_a is analytic in p_a). An analytic function constant on a nonempty open part of a connected analytic surface is constant on all of it (the identity theorem; mathematics). [DERIVED]

### 4.3 Two parts in motion (Lemma S2): d ≥ 2, n = 2, P ≠ 0

5. Name the frame in which the pair's momentum is zero by its velocity V = C²P/E (|V| < C, V ≠ 0) and its own amounts: in it the outcomes are p₁* = q·u, p₂* = −q·u for every unit vector u, with q > 0 fixed by the energy (E > E₀) and e*_a = √(C²q² + μ_a²C⁴) fixed. Write u = s·V̂ + √(1 − s²)·m with s ∈ [−1, 1] and m a unit vector across V̂ (one exists because d ≥ 2: `exists_across`, General/Scale.lean:954). SA-5's change of readings along V gives, with γ = (1 − |V|²/C²)^(−1/2):
   ε₁ = γ(e*₁ + q|V|s), ε₂ = γ(e*₂ − q|V|s);
   p₁ = γ(qs + |V|e*₁/C²)V̂ + q√(1 − s²)m, p₂ = γ(−qs + |V|e*₂/C²)V̂ − q√(1 − s²)m.
   These are points of O (the momenta add to P and the energies to E at every s, and each part keeps its rest amount: script (A1), (A2), exact). Every point of O is of this form.
6. **The transverse part.** At fixed s ∈ (−1, 1), the outcomes with m and with −m both lie in O; F_λ equal at both gives ⟨λ₁, m⟩/ε₁(s) = ⟨λ₂, m⟩/ε₂(s), so ⟨λ₁, m⟩ε₂(s) = ⟨λ₂, m⟩ε₁(s) for every s. Both sides are affine in s; equating the constant terms and the coefficients of s gives ⟨λ₁, m⟩e*₂ = ⟨λ₂, m⟩e*₁ and −⟨λ₁, m⟩ = ⟨λ₂, m⟩, so ⟨λ₁, m⟩(e*₁ + e*₂) = 0: ⟨λ₁, m⟩ = ⟨λ₂, m⟩ = 0, for every unit m across V̂. So λ₁ and λ₂ lie along V̂ (script (A3)).
7. **The part along the motion.** With λ_a = l_a V̂, F_λ(s) = l₁f₁(s) + l₂f₂(s), with f₁(s) = C²(qs + |V|e*₁/C²)/(e*₁ + q|V|s) and f₂(s) = C²(−qs + |V|e*₂/C²)/(e*₂ − q|V|s). Each is a ratio of affine functions of s whose determinant is q·e*_a·(C² − |V|²)/C², not zero (script (A4)); f₁ has its pole at s = −e*₁/(q|V|) < −1 and f₂ at s = e*₂/(q|V|) > 1 (e*_a > qC > q|V|), two different points. F_λ constant on s ∈ [−1, 1] makes l₁f₁ + l₂f₂ − c a rational function zero on an interval, hence zero; its poles must cancel, and they are at different points, so l₁ = l₂ = 0 and c = 0 (script (A5): the only solution). [DERIVED]

So for two parts in motion, F_λ constant on O forces λ = 0, in every d ≥ 2, for every rest amounts (equal ones included), every q > 0 and every V ≠ 0.

### 4.4 Two parts at zero momentum: the confined span, exactly (SPAN-G (b))

8. With P = 0, V = 0 and the outcomes are q·u, −q·u for every unit u, with ε₁ = e₁, ε₂ = e₂ the same at every outcome. F_λ = C²q⟨λ₁/e₁ − λ₂/e₂, u⟩; it takes one value at u and −u exactly when λ₁/e₁ = λ₂/e₂. So the λ vanishing on S_k are exactly (e₁w, e₂w), w ∈ E, and S_k = {z : e₁z₁ + e₂z₂ = 0} (the outcomes reach it: for d ≥ 2 the differences C²q(u/e₁, −u/e₂) − C²q(u′/e₁, −u′/e₂) span it; for d = 1 the two outcomes give its one direction [Fix C1] when the other point of O is a possible outcome (COL-OPEN on a set of two points allows the outcomes {p_b} alone, and then S_k = {0})). [DERIVED; script (A6) and (B)]

### 4.5 Three or more parts (SPAN-G (a) for n ≥ 3), d ≥ 2, any momentum

9. Fix two parts a ≠ b. The set L = {p ∈ 𝒜 : p_a + p_b = 0} and the set L′ = {p ∈ 𝒜 : μ_b p_a = μ_a p_b} (where v_a = v_b, since p/μ = γv fixes v) are affine subspaces of 𝒜 of dimension (n − 1)d − d, smaller than the dimension (n − 1)d − 1 of O when d ≥ 2. So neither holds a nonempty open part of O, and the open part of O inside Out holds a point p* with p*_a + p*_b ≠ 0 and v_a(p*_a) ≠ v_b(p*_b).
10. Keep every other part at its momentum at p*, and let a and b change with their momentum Q = p*_a + p*_b ≠ 0 and their energy e = ε_a(p*_a) + ε_b(p*_b) kept: the pair's conserved set lies inside O, and holds more than one point because v_a ≠ v_b at p* (the pair is above its own least energy). F_λ constant on O makes ⟨λ_a, v_a⟩ + ⟨λ_b, v_b⟩ constant on the pair's set (the other terms do not change). By Lemma S2 (4.3, with Q ≠ 0), λ_a = λ_b = 0.
11. Every part belongs to some pair, so λ = 0, and S_k = Eⁿ (4.1). This holds at P = 0 as well: a body at rest coming apart into three or more parts has the full span. [DERIVED; script (B), (C)]

### 4.6 One distance coordinate (SPAN-G (c))

12. d = 1, n = 2: 𝒜 is a line, O two points (step 3 with (n − 1)d − 1 = 0); S_k is one direction [Fix C1] when the other point of O is a possible outcome (COL-OPEN on a set of two points allows the outcomes {p_b} alone, and then S_k = {0}).
13. d = 1, n ≥ 3: write p_a = μ_aC sinh θ_a. F_λ constant on O makes every point of O a critical point of F_λ on O, so (Lagrange; mathematics) λ_a/μ_a = cosh²θ_a(α cosh θ_a + β sinh θ_a) for all a, with α, β depending on the point. For every pair a, b, O holds points with θ_a = θ_b (the pair merged into one part of rest amount μ_a + μ_b gives a conserved set of fewer parts, not empty), and the constraints are independent there (not all θ are equal, as E > E₀); there λ_a/μ_a = λ_b/μ_b. So λ = c(μ_a)_a.
14. With λ = cμ, F = cC Σμ_a tanh θ_a. At zero momentum: choose a part a with μ_a ≠ M − μ_a (one exists for n ≥ 3: if every part had half the total rest amount, n would be 2). The two points of O where every other part moves with one velocity are the outcomes of a two-part change of rest amounts μ_a and M − μ_a; their rapidities in the frame of zero momentum are ±α for part a and ∓β for the others, with K := μ_a sinh α = (M − μ_a) sinh β > 0, and F₊ − F₋ = 2cC[μ_a tanh α − (M − μ_a) tanh β] = 2cCK(cosh β − cosh α)/(cosh α cosh β), zero exactly when cosh α = cosh β, that is when μ_a = M − μ_a. So c = 0, and with 4.2's identity theorem (O is connected for n ≥ 3) S_k = Eⁿ. In motion (rapidity ψ of the frame of zero momentum), F₊ − F₋ = 4cCK(cosh α − cosh β)(cosh 2ψ − 2cosh α cosh β − 1)/((cosh 2ψ + cosh 2α)(cosh 2ψ + cosh 2β)) with K = μ_a sinh α; it can vanish at one value of ψ for a given grouping, so this argument gives c = 0 except on a set of momenta it does not exclude. On every instance of the script, c = 0 (script (D): Σμ_a v_a varies on O at zero momentum and in motion). [DERIVED as stated]

### 4.7 What SPAN-G gives Document 5 (each a call, no new proof beyond SPAN-G)

- **H4 is derived** for every body of the class of SPAN-G (a), on SA-5 and COL-OPEN. [Fix C3] COL-OPEN is a hypothesis Document 5's COL does not hold; when H4's rows in ATONCE_GENERAL cite SPAN-G, COL-OPEN joins its premise table. H4 stays false for a body of two parts at zero momentum (SPAN-G (b)), as Document 5 already says. Corollary A1 (`at_once_from_energy`'s second conjunct, with `hspan` supplied by SPAN-G): at every moment at which such a body can undergo a change its earlier state does not fix, F_a(T) = −∇_a𝒰(x(T)) for every part a of the body (on V0, H1 with HOLD-E, H2, NL, as Document 5 states them).
- **Theorem B2**: its hypothesis "full spans" holds for every body whose momentum in the named time is not zero and every body of three or more parts, at every moment at which they can change.
- **Corollary A2**: the confined span is exactly SPAN-G (b): two-part changes of a body whose momentum in the named time is zero, with coefficients e₁, e₂ the parts' energies after the change; Document 5's "shown on exact instances, its general proof for every body in motion not written" is now written. Its statement on moments where the momentum stays zero is unchanged.
- **Theorem B's outcome set fixed by the body's own state** (CHECK-ATONCE correction 17): O(P, E) is fixed by k's own momentum, energy and rest amounts. [Fix C2] With COL-OPEN and Document 5's hypothesis on COL that the outcome set of a change is fixed by the changing body's own state (ATONCE_GENERAL, Theorem B2's hypotheses; CHECK-ATONCE correction 17), the outcomes common to α and β are that one set, and it holds an open part of O whenever k's momentum and energy are the same in both.

## 5. Conservation (A3.1 to A3.4) and the units

A3.1: the change keeps the amount of energy of k's parts (Σε_a), the potential energy being unchanged because the places do not jump (D7, with H1, HOLD-E: the bodies and light hold all of it; NL: light holds its amount in flight). A3.4: the change keeps the momentum (Σp_a = P), used as "the total momentum is the same", never its clause that every change acts at once (Document 5's own care). A3.2 and A3.3: not used; every energy and momentum is in the one observer's units of Document 5's setting, as D1 to D7 write them. The setting in which each part's energy enters at the clock rate at its own place (Document 5 at N clock rates, `gr-doc5-at-once` NR-6 and O2) is not this derivation's: section 8.

## 6. Premise table and law list

| # | Premise | Label | Where used |
|---|---|---|---|
| P1 | ε² = C²\|p\|² + μ²C⁴, v = C²p/ε; the change of readings along a velocity V at a place | IMPORT reduced to its anchors (SA-5, the axioms page) | 2; 4.3 step 5 |
| P2 | The change keeps Σp_a and Σε_a; places do not jump | DERIVED from A3.1 and A3.4 with D7 (registry 2.1: the collapse obeys conservation), H1 with HOLD-E (HYPOTHESIS; the session's form), NL (H5, HYPOTHESIS, UNTRACED) | 2 (the shell) |
| P3 | COL-OPEN: the possible outcomes of the change hold a nonempty open part of the conserved set | HYPOTHESIS on the options Granularity provides (registry 2.2's msg_919 says where to look: HINT); how the collapse draws among them is out of scope (registry 2.1) | 4.1, 4.2 |
| P4 | d ≥ 2 distance coordinates | the allowed case (three) and every d ≥ 2; d = 1 is SPAN-G (c) | 4.3 step 5, 4.5 step 9 |
| P5 | μ_a > 0; E > E₀ | hypotheses carried in the statement (MATH) | 3 |
| M | Finite-dimensional duality; real-analytic level sets of a strictly convex function; the identity theorem for analytic functions; rational functions with distinct poles; Lagrange multipliers | mathematics | 4 |

**Without COL-OPEN:** S_k is the span of the outcomes there are; if the possible outcomes are finitely many, k of them give at most k directions, and the full span needs at least nd outcomes besides the state before, placed so that no nonzero F_λ takes one value on all of them. The mathematics then decides the span outcome set by outcome set.

**Law list.** SA-5's relations (IMPORT reduced, already on the axioms page and on Document 5's law list): what rests on them is the form of the velocities; criterion: on the axioms page's list for the author's review (unchanged). No other law is met or introduced. No IMPORT beyond SA-5.

## 7. Exactly where this goes against established physics (bridge, then extension)

- **Premise under test (the comparison side, Document 5):** what acts on a body at a moment is fixed by what the other bodies were a light-time earlier: a change has a front at the speed of light.
- **What SPAN-G changes in the carrier:** Corollary A1 (what acts at a moment is −∇𝒰 of the arrangement at that moment) and Theorem B2 (under a delayed law, no body acts on another through the potential energy) rested on H4 "in the exact instances checked". They now rest on H4 for every body of SPAN-G (a): every body in motion in the named time and every body of three or more parts, on COL-OPEN. So the burden on the premise is carried for every such body, not for instances.
- **Bridge:** SA-5 at a place is special relativity's own kinematics; the span is a property of that kinematics on the conserved set (no general relativity enters).
- **The observation that could decide:** Document 5's: whether a body's motion responds to a change of a distant body (a decay, the Collapse) before light could cross between them, at the level of what acts on it. None on file.

## 8. What is not yet understood, exactly (physics item 10)

1. **One distance coordinate, three or more parts, momentum not zero** (SPAN-G (c)): whether Σ_aμ_a v_a is constant on O for some momentum. Shown not constant at zero momentum and on every instance checked; not shown for every momentum.
2. **Document 5 at N clock rates** (`gr-doc5-at-once` NR-6, O2): where each part's energy enters the amount at the clock rate at its own place, the conserved set is {Σp_a = P, Σf_aε_a = E′} with f_a the clock rates at the parts' places; whether SPAN-G holds on that set is not derived here (Lemma S2's form uses one clock for both parts).
3. **COL-OPEN's link to the options Granularity provides:** whether, for a change of a body, the configurations Granularity allows give outcomes holding an open part of the conserved set is not derived on file; nothing here says how the collapse draws among them (registry 2.1).

Searched (archive): `git grep -l -i --no-index -E "every direction|span|outcomes? of (a|the) (decay|change)|decay products|come apart"` in both archives: msg_1256, msg_1410, msg_342, msg_358, msg_466, msg_470, msg_524; none is on the span of outcomes (each is on wording or on the papers' sections).
Catalog: searched "outcomes of a change span every direction of the parts velocities for a body in motion"; nearest: DER:doc5/ATONCE_GENERAL:H4 (GR\doc5\derive\ATONCE_GENERAL.md:334, the hypothesis itself); DER:doc5/ATONCE_GENERAL:h4b7fe0aa (line 405, its row in section 10); DER:doc5/ATONCE_GENERAL:h96b4f697 (line 123, Corollary A1). Also "full span special relativity two body decay moving parent"; nearest: the same line 123, MSG:1198, SPEC:collapse-decay:F.1. None holds a general proof; SPAN-G is new.

## 9. The Lean obligation (the card, `TR\proof_cards\R281_SPAN.md`)

`span_every_direction` (ROOT-G, a new general file beside `Proofs/General/AtOnce.lean`, for example `Proofs/General/Span.lean`), stated so that it supplies `at_once_from_energy`'s `hspan`:

for every finite-dimensional real inner-product space E with 2 ≤ finrank ℝ E, every n, C > 0, μ : Fin n → ℝ with 0 < μ a, P : E, Etot > √(C²‖P‖² + (Σμ_a)²C⁴), Out ⊆ shell C μ P Etot holding a nonempty relatively open part of it, p_b ∈ shell C μ P Etot, and (3 ≤ n ∨ P ≠ 0): every z : Fin n → E lies in Submodule.span ℝ ((fun p => vel C μ p − vel C μ p_b) '' Out).

With `shell C μ P Etot = {p | Σ a, p a = P ∧ Σ a, √(C²‖p a‖² + μ_a²C⁴) = Etot}` and `vel C μ p a = (C² / √(C²‖p a‖² + μ_a²C⁴)) • p a`. Its companion (b), `span_confined_two_parts`: for n = 2 and P = 0, the span equals {z | e₁ • z 0 + e₂ • z 1 = 0}. Chance: POSSIBLE (elementary throughout; size L for the boost algebra and the construction of p* for n ≥ 3); a form with Out = shell (every outcome of the conserved set possible) avoids the identity theorem and is the easier first statement.

## 10. Gate lines G1 to G10

- G1: `force-carrying-excitation` 3.3 (i) (Corollary A1's full span); `gr-doc5-at-once` NU-5, P10 (H4).
- G2: searched the catalog and both roots by name (the gate's run stands; `at_once_from_energy` takes the span as a hypothesis; CHECK-ATONCE k2 holds instances only): nothing on file gives it.
- G3: GENERAL: every d ≥ 2, every n ≥ 2, every rest amounts, every P, E > E₀, every outcome set meeting COL-OPEN. The number test: the thresholds d ≥ 2 and n ≥ 3 are produced by the mathematics (SPAN-G (b), (c) show what happens below them); the allowed case d = 3 is inside d ≥ 2.
- G4: no place; L nowhere.
- G5: not an objection.
- G6: stronger than the instances it replaces (k2 (S1) to (S3) are instances of (a) and (b)); and it adds bodies of three or more parts at zero momentum and the exact confined span.
- G7: needed: Corollary A1's full span for every body in motion, `force-carrying-excitation` 3.3 (i).
- G8: N = 2 proposed (`span_every_direction`, `span_confined_two_parts`), S = 0, W = 0, T = 0; the script's instances are checks, in no document.
- G9: this file is the physics derivation for both.
- G10: the checker's brief carries G1 to G9.

## 11. For the author (told, not asked; plain words; not load bearing)

When a moving body comes apart, the ways it can come apart point the parts' velocities in every direction there is, whatever the parts' sizes; so do the ways any body can come apart into three or more parts. Only a body that is not moving, coming apart into two parts, is limited: its two parts always share the momentum equally and oppositely. So Document 5's result, that what acts on each part at a moment is fixed by the arrangement at that moment, now holds for every such body, not only for the examples computed before.

## 12. For the controller; for Codex; files

**For the controller.** `ATONCE_GENERAL.md` (Corollary A1's last sentence, section 0 item 3, the premise table's H4 row, section 10's H4 row), `gr-doc5-at-once` NU-5 and P10, and `force-carrying-excitation`'s FCE08 say "exact instances; the general proof not written": after this file's check, each can cite SPAN-G (a), (b) with COL-OPEN named. Not edited here.

**For Codex.** The Lean of section 9 is pure mathematics (special relativity's kinematics on a conserved set), which the division gives to Codex once frozen; its physics reading (Corollary A1) stays Claude's.

**Files.** This file; `scripts_span\span_checks.py` and `scripts_span\span_checks_output.txt` (exact algebra and 50-digit numerics; the roots on the conserved set polished to 10⁻⁴⁵); the card `TR\proof_cards\R281_SPAN.md`. Precision: no number of physics is computed; the checks are of steps, not load bearing.

## 13. Corrections applied

FIX-HOLD-G, Sunday 6 December 2026, from 21:43 PST (by `date`). Source: `TR\reviews\CHECK-HOLD-G.md`, its corrections R281-1 to R281-3 for this file (its section 6), its narrowings 3 and 4 (its section 8) and its re-gate of the card (its section 7). The check has no statement that does not agree; for this file: SPAN-G (a) AGREE; SPAN-G (b) AGREE for d ≥ 2, AGREE AFTER CORRECTION for d = 1 (R281-1); SPAN-G (c) AGREE as stated (its open item kept), R281-1 for n = 2; "Document 5's H4 is now derived" AGREE AFTER CORRECTION (R281-2, R281-3). Each change stands where the check places it, in the check's words, marked [Fix Cn], n the number of the check's correction R281-n. Copies before the fix, beside each file: `DERIVE-SPAN.before_fix.md` (sha256 `b631283e…7b3f`), `TR\proof_cards\R281_SPAN.before_fix.md` (`74fb7344…8f39`); the card after the fix: `81c65ea9…1d0f`.

- **[Fix C1]** Section 3 (b) and (c), section 4.4, section 4.6 step 12: "when the other point of O is a possible outcome (COL-OPEN on a set of two points allows the outcomes {p_b} alone, and then S_k = {0})", added after each "one direction" for d = 1, n = 2.
- **[Fix C2]** Section 4.7, last bullet: the check's new sentence (COL-OPEN with Document 5's hypothesis on COL that the outcome set of a change is fixed by the changing body's own state; the outcomes common to α and β are that one set).
- **[Fix C3]** Section 0 item 4 and section 4.7, first bullet: kept, and the check's three added sentences (COL-OPEN is a hypothesis Document 5's COL does not hold; it joins H4's premise table when ATONCE_GENERAL cites SPAN-G; H4 stays false for a body of two parts at zero momentum). In section 0 item 4 they stand after the sentence on Corollary A1, so that "With it" keeps its reference to H4.
- **The card.** Its statements do not change (the check compiled both as the card writes them). Its gate line carries the check's re-gate: (a) GO (POSSIBLE); (b) GO (LIKELY), d ≥ 2 as the card has it. Its "Updated in place" paragraph says what changed.

**Physics item 9, in so many words: what was narrowed, where, why, and where the mathematics derives it.** The premise of general relativity a narrower wording would assume: none (the premise under test, a change with a front at the speed of light, keeps its burden; section 7 unchanged).
1. **d = 1, n = 2 (C1; the check's narrowing 3).** What: "one direction" holds only when the other point of O is a possible outcome. Where: section 3 (b), (c), 4.4, 4.6 step 12. Why: COL-OPEN on a set of two points allows the outcomes {p_b} alone, and then S_k = {0}. Derived: step 3 (O two points for n = 2, d = 1) with COL-OPEN's definition (section 2).
2. **Theorem B2's common outcomes (C2; the check's narrowing 4).** What: the common outcomes hold an open part of O on COL-OPEN with Document 5's own-state hypothesis, not on COL-OPEN alone. Where: section 4.7, last bullet. Why: COL-OPEN for each of two histories gives each an open part of O, and two open parts of O need not meet. Derived: with the outcome set fixed by k's own state, the two histories have one outcome set (ATONCE_GENERAL, Theorem B2's hypotheses).
- C3 names a premise (COL-OPEN against Document 5's COL); it narrows nothing: H4 stays derived for every body of SPAN-G (a) on SA-5 and COL-OPEN.

**Strengthenings:** none placed in this file by the check.

**Left as written** (a sentence that states a corrected result at a place the check does not name, or a place the check names in a file this fix may not change; listed, not changed):
- C1: section 0 item 2 ("For n = 2 and P = 0 the span is {z : ε₁z₁ + ε₂z₂ = 0} ..., in every number of distance coordinates", d = 1 included without the clause); section 0 item 3 ("Two parts: two outcomes, one direction").
- C3: the hand-back `TR\reviews\HOLD-DERIVE-G_HANDBACK.md`, section 2 item 4 (named by the check; not a file of this fix); section 11 (for the author: "now holds for every such body", without COL-OPEN); section 7's "SPAN-G removes "exact instances only" from the carrier", whose next bullet names COL-OPEN.

**Candidates for the next check:** the places listed above.

**Not corrections, not carried in:** none.

**The scripts, re-run.** `python -I -B -X utf8 scripts_span\span_checks.py` (21:48 PST): exit 0, "span_checks: all predicted checks pass", its output byte-identical to the stored `scripts_span\span_checks_output.txt` (sha256 `20cd1a5e…9733`), kept. No line is added: correction 1 is the definition of COL-OPEN on a set of two points; corrections 2 and 3 name hypotheses. The check's `reviews\CHECK-HOLD-G_work\r281_span_check.py`, run again (21:48 PST): exit 0, 65 PASS, "all checks pass", byte-identical to the check's stored output; stored beside this file's script as `scripts_span\check_hold_g_r281_rerun_after_fix_output.txt` (`1e16d31f…16c8`; the check's own output untouched). No Lean compiled: the card's statements do not change (the check compiled them: `reviews\CHECK-HOLD-G_work\lean\R281Card.lean`). `GR\project\tools\check_words.py`: see the state line.
