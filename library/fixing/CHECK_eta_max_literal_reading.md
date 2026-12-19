# CHECK: η_max on the author's literal reading of registry entry 2.7, against the Collapse's condition C2

Friday 18 December 2026. Written by Claude. A read-only check: this is the only file written. No Lean run, no web. MAP_B's GRN-015 (l.121) left this open: "It is not yet understood whether the literal reading of entry 2.7, which the author chose on 6 December (msg_1483), gives η_max = 0 for every packet the Collapse's C2 admits."

## The question

The files hold two statements about one number, η_max, the largest |A| allowed over a class of steps in the minimum collapse step (A7):

1. Registry entry 2.7, the session's note v0.10 (`engine_no_textbook\data\roots.json`, l.20694): "the author reads it literally (msg_1483): no interference at any relative phase, at other places in time as in space. On that reading DERIVE-EPSILON-FLOOR (section 5, Fix C2) gives A4 with eta_max = 0."
2. The Granularity file, K-M3.5 (`OBJECT_GRANULARITY_v0.3_candidate.md`, l.268; 4 December 2026), state "NOT FIXED": "η_max = 0 "for literal orthogonality" in the same pairing (MS A7); otherwise "the separation margin throughout the class" (II-gran App. D)"; with the Collapse file's X-17, which K-M3.5 holds: "η_max = 0 "by derivation" only for literal disjoint canonical support, which C2 excludes".

Does η_max = 0 hold for every packet that C2 admits, or does C2 exclude exactly the case in which η_max = 0 can hold?

## The answer

**THEY AGREE.**

On the literal reading as statement 1 cites it, the interference of a configuration with its shifted copy is 2·Re(e^{iφ}A), and it is zero at every relative phase φ exactly when A = 0; so every step that passes has |A| = 0, and η_max = 0 holds for every packet, whatever C2 says about the wave. C2 (the wave is nonzero at every place of the observable universe) excludes something stronger: that the wave and its shifted copy occupy places that do not overlap. A = 0 does not need that, because A is a sum of complex numbers that cancel while both waves are nonzero everywhere; the route C2 closes (X-17) is not the route statement 1 uses, and statement 2 nowhere says η_max ≠ 0.

What this does not settle (section 7): whether a packet C2 admits has any step at all that passes on the literal reading. That is a question for registry 2.6 (a next step exists), not for η_max; for waves whose value at a place is one complex number the files do not decide it.

---

## 1. Symbols

From GRN-20 (l.87 to l.102, the formulas at l.91), MS §3.2 and §5.1 to §5.2 (`Minimum-Collapse-Step.md` l.100 to l.205) and II-C (`II-collapse.md` l.562 to l.567); a symbol introduced in this check is marked "(here)".

- A packet: N occupied components, j = 1, …, N, N any finite number ≥ 1 (MS l.167 extends to infinite families; Lemmas 1 and 3 below do not use N). Canonical coefficients b_j ∈ ℂ, b_j ≠ 0; Q = Σ_j |b_j|² > 0; mode data (k_j, ω_j), k_j ∈ ℝ³, ω_j ≥ 0 (A2).
- The shares: w_j = |b_j|²/Q, so
  w_j > 0,  Σ_j w_j = 1  (MS (8), (9));  w_max = max_j w_j (here).
- A step a = (Δx, Δt) and its phases:
  θ_j(a) = k_j·Δx − ω_jΔt  (MS (12)).
- The pairing:
  A(a) = Σ_j w_j e^{iθ_j(a)},  A(0) = 1,  |A(a)| ≤ 1  (MS (13), (14); GRN-20 l.91).
- A4: a step passes only if |A(a)| ≤ η, with 0 ≤ η < 1. A7: η ≤ η_max < 1 throughout the class (MS l.107, l.110).
- A realization (MS (15), l.188 to l.197; II-C l.562): a set Y with a measure μ; the values at a place lie in W = ℂ^m with inner product ⟨·,·⟩_W, m ≥ 1 the number of internal directions at a place (here); functions χ_1, …, χ_N : Y → W, orthonormal:
  ∫⟨χ_j(y), χ_l(y)⟩_W dμ(y) = δ_jl;
  ψ = Σ_j (b_j/√Q)χ_j,  ψ_a = Σ_j (b_j e^{iθ_j(a)}/√Q)χ_j,  ⟨f, g⟩ = ∫⟨f(y), g(y)⟩_W dμ(y).
  The Collapse file writes its joint wave with an argument i beside the place r, Ψ(i, r) = Σ_λ b_λ(i) φ_λ(r) (COL-13, l.93), and its carrier has one block for each of several spaces (Layer 1, l.21); it does not say what i ranges over, so the files leave m open.
- Occupied support and occupied overlap:
  S(f) = {y ∈ Y : f(y) ≠ 0} (here);  B_occ(a) = ∫|ψ(y)| |ψ_a(y)| dμ(y)  (MS (16); II-C l.565).
- U: the observable universe, the set in C2 (COL-13), with U ⊆ Y.

## 2. The two statements, at their places, word for word

- Entry 2.7 (roots.json l.20694): "It compares a wave with itself one step before and one step after: a configuration the Collapse registers does not interfere with its own past and its own future". The note of statement 1 follows it (quoted above).
- The author's word, msg_1483 (6 December 2026; `chris_words_2026-11-12\msg_1483_2026-12-06_entry_2_7_literal_minimum_distance_in_x_y_z_and_t.txt`, l.5 and l.7): "I mean this quite literally. Granularity enforces a minium distance in m3. M1 is no difference." and "The wave function can't interfere with itself at different locations on m3. It also can't interfere with itself on other locations on m1."
- DERIVE-EPSILON-FLOOR, section 5, Fix C2 (l.149): "The interference term of the configuration with its translate at relative phase φ is 2·Re(e^{iφ}A), zero at every φ exactly when A = 0. Read so, every registered change has A = 0: A4 holds with η_max = 0, κ = π/2 for every observer, and ε_O = (π/2)ħ/T_O = h/(4T_O) exactly, attained. Read as "distinguishable" only (|A| < 1 for each change), it gives no uniform margin, and the equivalence above applies. The entry's words do not say which; nothing here chooses." msg_1483 is the author's answer to that open choice (MAP_B l.115).
- K-M3.5 and X-17: quoted in the question. X-17 as it stood before CO-8b (`OBJECT_COLLAPSE_v0.1.before_CO-8b_2026-12-02.md`, l.484): "= 0 "by derivation" only for literal disjoint canonical support, which C2 excludes".
- The sources they quote. MS A4 (l.107): "Literal disjoint occupied support implies η=0 only when support and A use the same comparison pairing." MS A7 (l.110): "Automatic for the literal orthogonality consequence η=0; otherwise must be derived or supplied." II-C A7 (l.468): "**UNTRACED** generally. A class with literal disjoint support in the canonical pairing gives η_max=0 by derivation."

## 3. C2 exactly, and "disjoint canonical support"

C2, as the Collapse file states it (COL-13, l.93): "∀X, ∀x in the observable universe, ψ_X(x) ≠ 0 (17 Oct, settled)". Its label there: "HINT"; its state: "PROSE ONLY". The file's other places for it: l.107 ("separation by disjoint supports, which C2 excludes (AUDIT_B B-6)"), l.313 (M-10, "disjoint supports are excluded by C2 (AUDIT_B B-6)"), l.490 (X-23, C2's dependence, NOT FIXED). Applied to the two configurations a step compares, both of them waves the Collapse registers:

  ψ(x) ≠ 0 and ψ_a(x) ≠ 0 for every x ∈ U.  (C2)

"Disjoint canonical support" in the files' own words is II-C's "literal disjoint support in the canonical pairing" (l.468): "canonical" names the coefficients b_j of the pairing (MS (7), l.124 to l.129, b_j = √(Iω_j) a_j, set against the raw coefficients a_j at MS l.135), and "support" is the occupied support (MS l.188, "To connect with literal occupied overlap"). In symbols:

  μ(S(ψ) ∩ S(ψ_a)) = 0  ⟺  B_occ(a) = 0,

because |ψ(y)||ψ_a(y)| ≥ 0 at every y and > 0 exactly on S(ψ) ∩ S(ψ_a), and the integral of a nonnegative function is zero exactly when the function is zero μ-almost everywhere.

## 4. The general computation

### 4.1 A is the overlap of the realization, and does not involve the values ψ(x)

For every orthonormal family χ_j and every m ≥ 1, A(a) = ⟨ψ, ψ_a⟩ and both configurations have norm one.

  ⟨ψ, ψ_a⟩ = Σ_j Σ_l conj(b_j) b_l e^{iθ_l}/Q · ⟨χ_j, χ_l⟩ = Σ_j |b_j|² e^{iθ_j}/Q = Σ_j w_j e^{iθ_j} = A(a);
  ‖ψ‖² = ‖ψ_a‖² = Σ_j |b_j|²/Q = 1.

So A is fixed by the shares w_j and the phases θ_j alone. C2 is a statement on the values ψ(x), that is, on the χ_j.

### 4.2 Lemma 1 (the step of Fix C2): no interference at any relative phase ⟺ A = 0

At relative phase φ ∈ ℝ the superposed configuration has

  ‖ψ + e^{iφ}ψ_a‖² = ‖ψ‖² + ‖ψ_a‖² + 2Re⟨ψ, e^{iφ}ψ_a⟩ = 2 + 2Re(e^{iφ}A),  so the interference term is I(φ) = 2Re(e^{iφ}A).

It is zero at every φ exactly when A = 0.

  ⟹: φ = 0 gives Re A = 0; φ = π/2 gives Re(iA) = −Im A = 0. ⟸: A = 0 gives I(φ) = 0 at every φ.

So on entry 2.7 read literally with this term, a step passes only if A(a) = 0, that is |A(a)| ≤ 0: A4 holds at η = 0, and A7 at η_max = 0, for every class.

  passes(a) ⇒ A(a) = 0 ⇒ sup over passing a of |A(a)| = 0 = η_max.

A packet with no step at which A = 0 has no passing step on this reading; "|A| ≤ 0 at every passing step" then holds with no step to test (its existence question is section 7.2).

### 4.3 Lemma 2: the values |A| takes, for every N and every shares

(a) At every step, |A| lies between 2w_max − 1 and 1.

  |A| ≤ Σ_j w_j |e^{iθ_j}| = 1;  with m an index of w_max: |A| ≥ w_m − Σ_{j≠m} w_j = w_m − (1 − w_m) = 2w_max − 1.

(b) Real phases θ_1, …, θ_N with A = 0 exist exactly when N ≥ 2 and w_max ≤ 1/2.

  ⟹: A = 0 with (a) gives 2w_max − 1 ≤ 0; N = 1 has w_max = 1.
  ⟸: w_max ≤ 1/2 is w_max ≤ 1 − w_max = Σ_{j≠m} w_j; apply the polygon lemma with r_j = w_j.

Polygon lemma: if N ≥ 2 and r_1 ≥ r_2 ≥ … ≥ r_N > 0 with r_1 ≤ r_2 + … + r_N, there are real φ_j with Σ_j r_j e^{iφ_j} = 0.

  Step 0. For a, b > 0, g(γ) = |a + b e^{iγ}| is continuous on [0, π], g(0) = a + b, g(π) = |a − b|; so each ρ ∈ [|a − b|, a + b] is g(γ) for some γ, and a + b e^{iγ} = ρe^{iβ} for a real β.
  N = 2: r_1 ≥ r_2 and r_1 ≤ r_2 give r_1 = r_2; take φ = (0, π).
  N = 3: r_1 ≥ r_2 ≥ r_2 − r_3 and r_1 ≤ r_2 + r_3, so step 0 with ρ = r_1 gives r_2 + r_3e^{iγ} = r_1e^{iβ}; take φ_1 = 0, φ_2 = π − β, φ_3 = π − β + γ; the sum is r_1 − r_1 = 0.
  N ≥ 4, by induction: put ρ = r_{N−1} + r_N (the two at one phase). The N − 1 lengths r_1, …, r_{N−2}, ρ meet the hypothesis: if r_1 ≥ ρ, then r_1 ≤ r_2 + … + r_{N−2} + ρ; if ρ > r_1, then ρ ≤ r_1 + r_2 ≤ r_1 + … + r_{N−2}, since r_{N−1} ≤ r_1, r_N ≤ r_2 and N − 2 ≥ 2. Close them; give r_{N−1} and r_N the phase found for ρ. ∎

So whether a packet can have a step with A = 0 is fixed by its shares (w_max ≤ 1/2) and by whether its mode data reach a closing phase vector at some step, θ_j(a) = k_j·Δx − ω_jΔt. Neither involves the values ψ(x).

### 4.4 Lemma 3: C2 excludes disjoint canonical support

|A| is at most the occupied overlap (MS (16)).

  |A| = |∫⟨ψ(y), ψ_a(y)⟩_W dμ| ≤ ∫|⟨ψ(y), ψ_a(y)⟩_W| dμ ≤ ∫|ψ(y)||ψ_a(y)| dμ = B_occ  (Cauchy–Schwarz in W).

With C2 and μ(U) > 0, B_occ > 0 at every step of every packet: X-17's "which C2 excludes" holds.

  B_occ(a) ≥ ∫_U |ψ||ψ_a| dμ > 0: the integrand is positive at every point of U (both factors nonzero by C2) and U has positive measure.

The one hypothesis here, μ(U) > 0, is not stated in the files read; with μ(U) = 0, C2 excludes nothing that μ measures.

The inequality goes one way: B_occ = 0 gives A = 0, and A = 0 does not give B_occ = 0. MS l.203: "The converse need not hold: complex phases may cancel while occupied regions overlap." II-C l.567: "Conversely the colour profiles e^{ihθ}, e^{−ihθ} for half-odd-integer h have A=0 and B_occ=1."

### 4.5 Lemma 4: with two internal directions at a place, C2 puts no condition on A

Let m ≥ 2, u_1, u_2 ∈ W orthonormal, N ≥ 2, any shares and any mode data. Take χ_1(y) = e^{ik_1·y}u_1/√V on a region Y ⊇ U of volume V, and χ_2, …, χ_N with values in the span of u_2, orthonormal among themselves (plane waves of distinct wavevectors, or of distinct four-wavevectors in the mean over M3,1, DERIVE-SHIFT-OVERLAP 5.4). Then χ_1(y) ⊥ χ_j(y) in W at every y for j ≥ 2, and C2 holds for ψ and ψ_a at every place of U and at every step:

  |ψ(y)|² = w_1/V + |Σ_{j≥2}(b_j/√Q)χ_j(y)|² ≥ w_1/V > 0;
  |ψ_a(y)|² = w_1/V + |Σ_{j≥2}(b_je^{iθ_j(a)}/√Q)χ_j(y)|² ≥ w_1/V > 0  (Pythagoras in W; |e^{ik_1·y}| = 1).

Meanwhile A(a) = Σ_j w_j e^{iθ_j(a)} (4.1) is whatever the shares and phases make it. So C2 allows every share vector here, and for every N ≥ 2 and every shares with w_max ≤ 1/2, C2 admits packets with a step at which A = 0 (Lemma 2(b), with mode data that reach the closing phases).

### 4.6 The answer, proved

(i) On the literal reading with the interference term of Lemma 1, every passing step of every packet has A = 0, so η_max = 0. This uses neither C2 nor the supports. So η_max = 0 holds for every packet C2 admits.

  Lemma 1: passes(a) ⇒ A(a) = 0; no hypothesis on ψ(x).

(ii) C2 excludes B_occ = 0 (Lemma 3). The η_max = 0 of (i) rests on A = 0, which C2 does not exclude.

  |A| ≤ B_occ, one way only (Lemma 3); C2 with A = 0 at a step: Lemma 4, and the instance of section 5.

(iii) Statement 2 says η_max is NOT FIXED, gives η_max = 0 "for literal orthogonality" in the same pairing, and names the one case for which the files then derived it, disjoint canonical support, which C2 excludes. It does not say η_max > 0 for any packet, and it does not say that A = 0 is excluded. Its first clause comes from MS A7, "Automatic for the literal orthogonality consequence η=0; otherwise must be derived or supplied." If "literal orthogonality" there is A = 0 in the pairing, statement 1 is that clause; if it is the orthogonality that disjoint support gives (MS A4, l.107), statement 1 is the "otherwise" branch, supplied by entry 2.7 read literally and derived by Lemma 1. On either reading the two statements hold together.

(iv) X-17's "by derivation only for literal disjoint canonical support" names, with its source (II-C l.468: A7 "UNTRACED generally"; the disjoint class "by derivation"), the one class for which the files of 4 December derive η_max = 0 with no further premise; Lemma 3 confirms that C2 excludes it. Fix C2 (6 December) adds a premise that row did not have, entry 2.7 read literally, and derives η_max = 0 from it through A = 0, not through supports. "No premise gives η_max = 0 outside disjoint support" is not in X-17's words; it would be false (Lemma 1 with the instance of section 5).

## 5. Smallest concrete instance (an INSTANCE; the proof is section 4)

The packet of MS (41) as GRN-20 gives it (l.99): "two modes, equal shares, k = 0, frequencies Ω and 3Ω, Q = ħ, E = 2ħΩ". So N = 2, w_1 = w_2 = 1/2, k_1 = k_2 = 0, ω_1 = Ω, ω_2 = 3Ω.

At the step a = (0, π/(2Ω)) the pairing is zero (GRN-20 l.99: "the step (0, π/(2Ω)) passes" at η = 0).

  θ_1 = −π/2, θ_2 = −3π/2;  A = (e^{−iπ/2} + e^{−3iπ/2})/2 = (−i + i)/2 = 0.

Realized with two internal directions, both configurations are nonzero at every place, so C2 holds.

  W = ℂ², u_1 = (1, 0), u_2 = (0, 1); Y a region of volume V with U ⊆ Y; χ_j = u_j/√V (orthonormal through u_1 ⊥ u_2);
  ψ(y) = (u_1 + u_2)/√(2V),  ψ_a(y) = (−i u_1 + i u_2)/√(2V);
  |ψ(y)|² = 1/V > 0,  |ψ_a(y)|² = 1/V > 0 at every y.

The supports overlap fully, and the configurations are orthogonal.

  ⟨ψ(y), ψ_a(y)⟩_W = (−i + i)/(2V) = 0 at every y, so A = ∫0 dμ = 0;
  B_occ = ∫ (1/√V)(1/√V) dμ = V/V = 1;
  E/Q = (Ω + 3Ω)/2 = 2Ω; with Q = ħ, E = 2ħΩ.

So C2 holds, B_occ = 1, A = 0, and the step passes at η = 0. Exact arithmetic throughout. (Corroboration, not load bearing: a sympy and mpmath script, 11 checks, 11 PASS, kept in the session's scratchpad as `eta_check.py`.)

## 6. What DERIVE-EPSILON-FLOOR's Fix C2 proves, and on what

Read: the working original, `theory_repo\docs\object-granularity\derive\DERIVE-EPSILON-FLOOR.md` (state line l.1: "CHECKED AND FIXED, Sunday 6 December 2026"); Fix C2 at l.149, its note at l.335. It proves:

(a) The interference term of the configuration with its translate at relative phase φ is 2Re(e^{iφ}A). Hypothesis: the configuration and its translate realized in one orthonormal basis and measure, with A their overlap (MS (15)); 4.1 and the first line of Lemma 1.
(b) It is zero at every φ exactly when A = 0. Mathematics (Lemma 1).
(c) On entry 2.7 read so, every registered change has A = 0, so A4 holds with η_max = 0. Given the reading.
(d) κ = π/2 and ε_O = (π/2)ħ/T_O = h/(4T_O), attained. On its premises P1 to P6 (A1, A2, A3, A4, REG-PURE, REG-WINDOW; l.66 to l.71), attained by the packet `duo`(ħ, 0, Δ) at Δ = π/T_O, equal shares at frequencies 0 and Δ (l.125).

Whether its hypotheses are packets C2 admits. (a) to (c) put no condition on the values ψ(x), so they hold for every packet, those C2 admits included (4.1, Lemma 1). The attaining packet of (d) is given by shares and frequencies only; realized with two internal directions it is C2-admitted (Lemma 4; section 5's computation with frequencies 0 and Δ). Realized with one internal direction and one spatial profile for both modes (distinct only as four-wavevectors), its value is zero at every place at the moments t with Δt ≡ π + α_2 − α_1 (mod 2π), α_j the phase of b_j, which C2 excludes if C2's places include moments (X-6, l.473: "past, present and future"). Fix C2 uses disjoint supports nowhere.

## 7. Where the clash X-17 names is real, and what the agreement does not settle

### 7.1 The place-by-place reading

If "no interference" is read at each place, it is ⟨ψ(y), ψ_a(y)⟩_W = 0 at μ-almost every y.

  2Re(e^{iφ}⟨ψ(y), ψ_a(y)⟩_W) = 0 for every φ ⟺ ⟨ψ(y), ψ_a(y)⟩_W = 0 (Lemma 1 at the point y).

For values that are complex numbers (m = 1) this is disjoint support, which C2 excludes: on that reading, with m = 1, no step of any packet C2 admits passes. This is the case X-17 names.

  m = 1: conj(ψ(y))ψ_a(y) = 0 a.e. ⟺ μ(S(ψ) ∩ S(ψ_a)) = 0 ⟺ B_occ = 0, excluded by Lemma 3.

Statement 1 is not this reading: it cites Fix C2, whose term is the integrated 2Re(e^{iφ}A); and DERIVE-SHIFT-OVERLAP 5.1 (l.152), cited by the same row's note v0.11, sets the pointwise reading aside: "Excluded, DERIVED on E26 and NZ, wherever the region on which the wave is nonzero meets each of its shifts in positive volume." With m ≥ 2 the place-by-place reading does not force disjoint support: in section 5, ⟨ψ(y), ψ_a(y)⟩_W = 0 at every y while C2 holds.

### 7.2 Whether a packet C2 admits has a passing step on the literal reading

This is registry 2.6's question ("Wherever it acts, a next step exists", as DERIVE-SHIFT-OVERLAP l.152 quotes it), not η_max's.

(a) Without C2: a packet with N = 1, or with one share above one half, has no passing step on the literal reading. MS l.139 gives the one-frequency case: "Its amplitude overlap remains one for every delay."

  Lemma 2(a): |A| ≥ 2w_max − 1 > 0 at every step.

(b) With values that are complex numbers (m = 1), every packet that could reach A = 0 has a zero wherever U holds a point at which its phases close, and there C2 excludes it.

  Lemma 5. w_max ≤ 1/2 ⇒ the amplitudes √w_j close a polygon: Σ_{j≠m} √w_j ≥ (Σ_{j≠m} w_j)^{1/2} = (1 − w_max)^{1/2} ≥ (1/2)^{1/2} ≥ w_max^{1/2}  (since (Σ a_j)² ≥ Σ a_j² for a_j ≥ 0); then the polygon lemma.
  With χ_j(x) = e^{ik_j·x}/√V and α_j the phase of b_j: ψ(x) = (1/√V) Σ_j √w_j e^{i(α_j + k_j·x)} = 0 at every x ∈ U where (α_j + k_j·x) mod 2π is a closing phase vector up to one common rotation.

INSTANCE (m = 1, N = 2). A = 0 forces w_1 = w_2 = 1/2 (Lemma 2(b)), and orthonormality at one moment needs k_1 ≠ k_2; the wave is then zero on a family of planes.

  ψ(x) = (e^{i(α_1 + k_1·x)} + e^{i(α_2 + k_2·x)})/√(2V) = 0 ⟺ (k_2 − k_1)·x + α_2 − α_1 ≡ π (mod 2π): planes spaced 2π/|k_2 − k_1|.

If U holds a segment of length 2π/|k_2 − k_1| along k_2 − k_1, the phase along it runs over an interval of length 2π and meets π (mod 2π), and C2 fails. With unequal shares C2 can hold, but then no step reaches A = 0.

  |ψ(x)| ≥ |√w_1 − √w_2|/√V > 0;  |A| ≥ |w_1 − w_2| > 0 at every step.

So for this family, C2 and the literal reading together leave no passing step.

**Not yet understood:** whether the value of a registered configuration at a place, in A3's comparison, has one internal direction or several, and which wavevectors k_j its occupied modes carry. The places that would have to state it: the Collapse file's X-20 (l.487; the physical pairing of the old and new wave, NOT FIXED; "stopped at [the missing physical pairing and transport of that complete pattern]", II-C l.575) and M-7 (l.310; the external spatial phase of a pattern, NOT FIXED); the Granularity file's K-M3.4 (l.267) for k_j against ω_j ("Not yet understood"). Neither statement 1 nor statement 2 says that a step exists, so this leaves the verdict as it is.

## 8. What rests on what

| Premise | Place | Label in the files |
|---|---|---|
| A(a) = Σ_j w_j e^{iθ_j}, from A3's same-mode comparison | GRN-20 l.87, l.91; MS l.106 | the implication DERIVED; A3 to A7 UNTRACED (GRN-20 l.87); A3 labelled REGISTRY 2.7 in DERIVE-EPSILON-FLOOR's P3 (l.68, Fix C1); its measure, the pairing, X-20 NOT FIXED |
| A4 and A7 | GRN-20 l.87, l.102; K-M3.5 l.268 | UNTRACED; η and η_max NOT FIXED |
| The pairing realized as an overlap, MS (15) | MS l.188 to l.197; II-C l.562, l.575 | a supposition in MS ("suppose …"); II-C: "constructed on the registered domains", the universal identification "stopped at [the missing physical pairing and transport of that complete pattern]" |
| Entry 2.7 | roots.json l.20694 | the registry (kind "just-is"); the author's words msg_1475, msg_1476 |
| The literal reading | msg_1483 | the author's word, msg_1483 (6 December 2026); HINT under rule 7 ("The author's words are HINT and carry nothing (msg_993)", Granularity file l.5) |
| The interference taken over the whole wave | DERIVE-EPSILON-FLOOR l.149; DERIVE-SHIFT-OVERLAP l.152 to l.157; roots.json note v0.11 | the pointwise reading's exclusion DERIVED there on E26 and NZ (both HINT); both files are an assistant's derivations, CHECKED AND FIXED; the step itself retraced here (Lemma 1) |
| C2 | COL-13, l.93 | HINT; PROSE ONLY; "(17 Oct, settled)"; its dependence theorem X-23 NOT FIXED |
| C2 excludes disjoint supports | Collapse file l.107, l.313 (AUDIT_B B-6, not read); X-17 | DERIVED here (Lemma 3) on μ(U) > 0 |
| μ(U) > 0 | none found | UNTRACED here |
| m, the internal directions at a place, and the k_j | COL-13's Ψ(i, r) (its form only); K-M3.4; M-7 | NOT FIXED; not yet understood |
| X-17's derived case | II-C l.468 | A7 "UNTRACED generally"; the disjoint class "by derivation" |
| K-M3.5's "for literal orthogonality" | MS l.110 | MS A7's status column |
| Lemmas 1 to 5 and the polygon lemma | sections 4 and 7 | mathematics, DERIVED here |

Rule 7's list for this check: no new premise is introduced; the answer rests on A3, A4 and A7 (UNTRACED), on MS (15)'s realization, and on μ(U) > 0 (UNTRACED here). Imports: none.

The premise of general relativity this touches, as GRN-20 names it (l.102): "space and time as a continuum in which a body's successive positions can lie arbitrarily close". On the literal reading η_max = 0, so MS (26)'s floor is (1 − η_max)ħc/E_cap = ħc/E_cap, the largest its factor allows; GRN-20 puts the burden on that premise, and the observation it names is not on file: "successive collapse configurations of one registered particle, their displacement measured on one observer's registered rulers, compared with the floor for its class" (l.102).

## 9. What was read, and what was not

Read: MAP_B's GRN-015 (l.109 to l.121); the Granularity v0.3 candidate, l.1 to l.130 and l.255 to l.278; the Collapse v0.3 candidate, l.1 to l.110, l.145 to l.150, l.190 to l.196, l.300 to l.319, l.470 to l.499, and its C2 mentions at l.541, l.578, l.892; DERIVE-EPSILON-FLOOR (the theory_repo working original, not the copy under `gr_section_msg1879`), l.1 to l.155 and l.253 to l.345; roots.json row 2.7 (l.20681 to l.20695); msg_1483's file. What these cite: MS (`general-relativity\Bridge\Minimum-Collapse-Step\Minimum-Collapse-Step.md`) l.60 to l.209; II-C (`wp47_four_part_sequence\appendices\II-collapse.md`) l.468 and l.558 to l.575; the Collapse file's before_CO-8b copy, row X-17 (l.484); DERIVE-SHIFT-OVERLAP (`theory_repo\docs\object-collapse\derive\`), l.1 and l.146 to l.186.

Not read: AUDIT_B B-6; principles C2 in the principles draft; registry entry 2.6 itself; `THINGS_THAT_JUST_ARE.md` (read through roots.json); CHECK-EPSILON-FLOOR; II-gran App. D; the rest of DERIVE-SHIFT-OVERLAP; any Lean.

Written by Claude.
