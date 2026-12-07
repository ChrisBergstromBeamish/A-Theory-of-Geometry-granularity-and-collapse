**State: DONE (Sunday 6 December 2026, started 20:14 PST, script and scratch Lean 20:20 to 20:36 PST, text 20:37 to 20:44 PST, by `date`).** THEORY_COMMON read; GR_PROMPT.md read (the derivation carries no amount of energy from one observer to another; the only use of conservation is A3.1 as a stated hypothesis of one class statement, E9; A3.2 to A3.4 are not used; every reading is in the particle's own frame, msg_1485, and the change of readings at a place enters only as the phase identity E10). Template T1 of `specs\THEORY_STEP_BRIEFS.md` with its model `GR\specs\DERIVE-RALL_MESSAGE.md`. Verdict: **S does not follow from the author's entries as he words them and the three objects alone. It follows, exactly and in the general case, on one premise more: that what entry 2.7 sets to zero at a step is the old packet's pairing with its own translate by that step (A3's comparison, UNTRACED as mathematics; for the bell-curve example also FLAT-STEP, UNTRACED). From 2.6 and 2.7 in his words, with no premise on what the Collapse leaves, nothing about bell-curve or unequal waves follows; with "every mode keeps its share" (KEEP-SHARES, UNTRACED) in place of A3's comparison, the unequal example follows and the bell-curve example fails.** No card (pre-proof gate checks 3 and 5). Checks: `scripts\step_every_wave_checks.py`, 21 lines, 21 PASS (exact with sympy, 60 digits with mpmath; COR lines carry nothing). Scratch Lean `LEAN\patterns_codex2\derive_step_every_wave\StepEveryWave.lean`: 4 statements, `lake env lean` exit 0, each on `propext`, `Classical.choice`, `Quot.sound` only; nothing placed, no `lake build`. No sub-agent, no Codex. No other file changed. Next: an independent check (template T2).

# DERIVE-STEP-EVERY-WAVE · does every wave have a step? Entry 2.7 read literally, entry 2.6, and what the Collapse's next configuration is

TR = `TR\`; GR = its parent; REG = `RULES\PHYSICS_SPRINT_ONE_v0.1\THINGS_THAT_JUST_ARE.md` (v0.10, read, never edited); MSL = `LEAN\patterns\minimum-scale\MinimumScale\`; AX = `LEAN\patterns\reports\unified\axioms_premises\`; SCR = `LEAN\patterns_codex2\derive_step_every_wave\`.

---

## 0. The answers in brief

1. **Q1, does S follow?** Not from entries 2.1 to 2.7 as the author words them and the three objects alone. S follows on four premises: entry 2.7 read literally (his), entry 2.6 (his), mathematics, and **A3's comparison**: the quantity entry 2.7 sets to zero at a step X is the old packet's pairing with its own translate by X, A_P(X) = ∫ p_j e^{iθ_j(X)} dμ (UNTRACED as mathematics: central insight 18; the session's wording of item (a), "the comparison with the old configuration shifted by one step", to which the author wrote "Agreed" in msg_1474; the registry's pointer "(A3's comparison, X-20)"). The unequal two-mode example needs nothing more (no FLAT-STEP: it holds for any phases). The bell-curve example needs **FLAT-STEP** too (the phases bilinear in the step, UNTRACED). Written out: section 3.
2. **Q2, the examples and the zeros.** The unequal two-mode wave is admissible on file (MS's class, A1 on the whole packet, the standing-wave axiom on each component). The bell curve depends on its form: a Gaussian law in all four directions puts a positive share at negative frequency and is outside MS's packet class; a Gaussian spread of wave vectors at one frequency is a packet but is not read inside the causal boundary (CB-INSIDE fails); a Gaussian spread of wave vectors with every mode inside or on the boundary is admissible, and no zero of its pairing was found (corroboration). The two-mode pairing: |A|² = (p₁ − p₂)² + 2p₁p₂(1 + cos Δθ) ≥ (p₁ − p₂)², so **it never reaches zero when the shares differ, at any step and with any phases; with equal shares it is zero exactly on the parallel hyperplanes (ω₁ − ω₂)τ − ⟨k₁ − k₂, s⟩ ≡ π (mod 2π) of M3,1**, read in the particle's own frame, nonempty exactly when the two four-wavevectors differ. Which packets have a zero, exactly, by class: section 4.5 (atom above one half: none; infinitely divisible laws, Gaussians among them: none; finite laws with independent differences: exactly when no share exceeds one half; equally spaced laws: exactly when a polynomial has a root on the unit circle, so "no share above one half" is necessary and not sufficient; dense phase maps: |A| can come arbitrarily close to zero with no zero). A criterion for every share law is not yet understood (a question of mathematics).
3. **Q3, the next configuration on file.** On file the Collapse leaves an **outcome**: an option is a label of the collapse's event with what the collapse would leave there and the wave's part there (DERIVE-OPT, checked and fixed; the home GRN-OPT; msg_919). A shift of the same packet enters only through the minimum step's mathematics: MS A3 (`canonical_pairing`'s hypothesis `next j = P.b j * phasor (P.phase x t j)`) with SUCC-OPT (`hSucc`), both UNTRACED. In the Lean, NEAREST does not put the step among the passing successors and holds vacuously on a packet with no passing step (`nearest_of_pass_empty`, scratch); SUCC-OPT is what leaves no step (`not_succOpt_of_pass_empty`, scratch). **The premise that makes the options shifts is SUCC-OPT with A3.**
4. **Q4.** S does not follow naturally from the author's entries; it follows on A3's comparison, which his latest word on it (msg_1486, "Not really") does not take as his meaning. **No card.** What does follow from 2.6 and 2.7 in his words, with any next configuration: wherever the Collapse acts, among the configurations it may leave there is one whose overlap with the configuration one step before is zero. That is the two entries joined (ONE-LINE; no proof). What is not yet understood: what the Collapse may leave (COL-4, M-12, the event's outcomes), and the physical pairing of old and new (X-20).
5. **Q5, physics item 8.** Section 7: quantum mechanics' premise that a state need never become distinguishable from its own earlier state, and general relativity's premise of configurations arbitrarily close (P-CONT), stop holding on 2.7 read literally at every registered step, on every reading. With A3's comparison (reading T) a packet whose zero set is empty has no step at all; with KEEP-SHARES (reading K) only a configuration with one mode above half the share has none. FLAT-STEP is special relativity's own chart. The merge is not touched. No deciding observation is on file; the kind is named.

---

## 1. ALARM: S, the author's words, and S's premises with their labels (before any computation)

**S** (CHECK-FOUR-DISTANCE, section 14, item 2): "Read literally, entry 2.7 means a wave whose overlap with itself never reaches zero has no step Granularity allows: for example two components of unequal size, or a smooth bell-shaped spread. With entry 2.6 (a next step exists wherever the Collapse acts), the Collapse acts only on waves whose overlap does reach zero somewhere."

**The author's words, word for word, each a HINT** (read at `GR\chris_words\`):
- msg_1474 (6 December 2026), to item 2 of the open list (the archive's header: "what the Collapse compares: (a) the comparison with the old configuration shifted by one step; (b) distinguishable, a threshold eta below 1; (c) a next step exists"): "Agreed, but I don't know if we can derive them, this is more just like logic. For example, life can't exist if there isn't a next step. So, if collapse is allowed to choose that, then life can't exist."
- msg_1475, to "Is "not interfering with its own past and future" the right reading for how the Collapse compares a wave with itself one step earlier?": "Yes, and also with itself on step in the future."
- msg_1476, to "add (c) to the registry as entry 2.6, with your reason in your words? And should (a) go in too, as logic rather than a derivation?": "yes"
- msg_1483: "I mean this quite literally. Granularity enforces a minium distance in m3. M1 is no difference." … "The wave function can't interfere with itself at different locations on m3. It also can't interfere with itself on other locations on m1. But, we really need to take the distance as the square of all 4 dimensions." … "The point is that it's a minimum distance in x,x,y and t, not x,y,z."
- msg_1485: "This needs to be consistent with GR. So, it needs to be in the frame that moves with the particle. All values must be in units of the frame of reference that they're measured in. Reletivity taught us this, and we can't stop applying the logic when we're no longer talking about relativity."
- msg_1486, to S as put to him ("… this means the Collapse acts only on waves whose overlap with a shifted copy of themselves reaches zero somewhere. Nothing on file says this yet. Is that what you mean?"): "Not really, but if it follow naturally and we can write a lean proof to prove it, then we can adopt it."

S reads against msg_1486. Its premises, each with its label:

| # | Premise | Label | Whose | S needs it for |
|---|---|---|---|---|
| P1 | Registry 2.7: "a configuration the Collapse registers does not interfere with its own past and its own future" | REGISTRY (the author's entry: msg_1475, msg_1476) | his entry | both examples |
| P1r | 2.7 read literally: no interference at any relative phase, in time as in space | HINT (msg_1483) | his reading | both |
| P1g | 2.7's parenthesis "(A3's comparison, X-20; …)" | UNTRACED (the session's pointer inside his entry; PREMISE_RULE item 5) | the session's | see P4 |
| P2 | No interference at every relative phase φ ⟺ the overlap ⟨ψ⁻, ψ⁺⟩ is zero (the cross term is 2Re(e^{iφ}⟨ψ⁻, ψ⁺⟩)) | mathematics | — | both |
| P3 | The overlap is the mode pairing A(−, +) = Σ_j conj(b⁻_j) b⁺_j/√(Q⁻Q⁺) (X-20's form, MS A4's pairing) | UNTRACED (X-20 NOT FIXED: "the physical identification of old with new is not on file") | the session's | both |
| **P4** | **A3's comparison: at a step X the new configuration compared is the old packet's own translate, b⁺_j = b⁻_j e^{iθ_j(X)}, so the overlap is A_P(X) = ∫ p_j e^{iθ_j(X)} dμ** (equivalently, on SUCC-OPT, the step taken is a passing successor of the packet) | **UNTRACED** as mathematics (central insight 18: "A3, A4 and SUCC-OPT UNTRACED"; MS A3; `canonical_pairing`'s `hA3`). Hints toward it: msg_1474's "Agreed" to the list whose item (a) the session worded "the comparison with the old configuration shifted by one step"; the one list's item 2 (the session's words, adopted in msg_1107), "a step is the move of the whole wave configuration"; msg_868's paste ("compares the same particle's previous wave configuration with its proposed next configuration"); msg_1483's "itself at different locations". Hints that leave room: msg_919, registry 2.1 ("It moves content"), COL-4, M-12. The latest word on S itself: msg_1486 | the session's (with his agreement to its wording) | **both** |
| P5 | Registry 2.6: "Wherever it acts, a next step exists" | REGISTRY (msg_1474, msg_1476) | his entry | the "acts only on" half |
| P5g | 2.6's gloss "at least one passing next configuration of the packet (A8 …)" | UNTRACED (A8's form on file is `(Pass P η).Nonempty`, which is defined through P4) | the session's | not needed: P5 in his words suffices once P4 is taken |
| P6 | FLAT-STEP: θ_j(X) = ⟨k_j, x⟩ − ω_j t, bilinear over a finite step in one chart | UNTRACED (CHECK-FOUR-DISTANCE section 4, point 1) | the session's | the bell-curve example only |
| P7 | The particle's own frame for x and t (registry 2.2, v0.10) | REGISTRY (msg_1485) | his entry | the reading of shares; not the existence of a zero (E10 with SHARE-M) |
| P8 | SHARE-M: the shares are the same for every reader | UNTRACED | the session's | only to carry a zero set from the own frame to other readers |
| P9 | The examples as configurations: two modes of unequal shares; a Gaussian law | MS's packet class (UNTRACED as physics), A1 (DERIVED with CAL OBSERVED), CB-INSIDE (UNTRACED) | — | admissibility (section 4.1) |
| P10 | Characteristic functions: the triangle inequality, the Gaussian transform, infinitely divisible laws have no zero, the polygon lemma | mathematics | — | the classes of section 4 |

**What the table says.** The author's own items are P1, P1r, P5, P7. The mathematics is P2, P10. UNTRACED: P1g, P3, P4, P5g, P6, P8. The brief's examples of UNTRACED premises map so: SUCC-OPT is P4's second form; FLAT-STEP is P6; "η = 0 taken from the literal reading" is P1r (his) joined to P2 (mathematics) and P3 (UNTRACED): as a composite it is UNTRACED because of P3. **S's conclusion needs P4.** By physics item 7 and PREMISE_RULE item 8, S decides nothing against msg_1486: the conflict is the author's hint against P4 (and, for the bell-curve example, against P6). Never is S a reason to tell him an idea of his fails.

---

## 2. The setup in the author's words, and the notation

The setup, as he gives it: the Collapse compares a wave "with itself one step before and one step after" (registry 2.7; msg_1475); it does so "quite literally" (msg_1483): "The wave function can't interfere with itself at different locations on m3. It also can't interfere with itself on other locations on m1."; the distance of a step is measured "in the frame that moves with the particle" (msg_1485); "a next step" always exists (msg_1474, registry 2.6); "collapse can only choose between options that granularity provides" (msg_919); and the one list's item 2, in the list's own words, "In the minimum collapse step a step is the move of the whole wave configuration between two successive collapses", which he adopted with the other fifteen (msg_1107: "I'm happy to adopt all 16 items above.").

**Notation (MS's packet, MSL `Pairing.lean` lines 34 to 55).** A configuration on M3,1 is a packet P: a mode measure μ on an index set, coefficients b_j, wave vectors k_j, frequencies ω_j ≥ 0 (`nonneg_ω`), action Q = ∫‖b_j‖² dμ > 0, shares p_j = ‖b_j‖²/Q. Its **share law** ν is the law of the four-wavevector K_j = (k_j, ω_j) under the shares. A step is X = (x, t) ∈ M3,1, read in the particle's own frame (P7). The **pairing** with the translate by X is A_P(X) = ∫ p_j e^{iθ_j(X)} dμ, with θ_j(X) = ⟨k_j, x⟩ − ω_j t on FLAT-STEP (`Packet.pairing`). The **zero set** Z(P) = {X : A_P(X) = 0}; on the literal reading it is `Pass P 0` (MSL `LeastStep.lean` line 54).

**Three readings of "the configuration one step after"**, each kept as a hypothesis:
- **T (translate):** the next configuration is the old packet translated by the step (P4: A3 with SUCC-OPT). Then the overlap with the past is A_P(X).
- **K (shares kept, phases free):** the configurations the Collapse may leave include every configuration that keeps each mode's share ‖b_j‖² and changes the phases in any way (KEEP-SHARES, UNTRACED). T's translates are among them (their phases are θ_j(X)).
- **O (outcomes):** the Collapse leaves an outcome among the options Granularity passes, an option being a label of the event with what the collapse would leave there and the wave's part there (DERIVE-OPT D-2; GRN-OPT). Which outcomes an event offers is not fixed (COL-4, M-12).

---

## 3. Q1: does S follow, and from what

**Theorem S-T (DERIVED on P1, P1r, P2, P4, P5 and mathematics; the bell-curve instance also on P6).** On reading T with the literal reading: the steps the Collapse may take from a packet P are exactly Z(P). If Z(P) = ∅, P has no step. With registry 2.6 in the author's words, wherever the Collapse acts on P, Z(P) ≠ ∅.

*Proof.* (i) By P2, a configuration does not interfere with its own past at any relative phase exactly when ⟨ψ⁻, ψ⁺⟩ = 0. (ii) By P4 (with P3's normalization, `canonical_pairing`), ⟨ψ⁻, ψ⁺⟩ at the step X is A_P(X). So by P1, P1r a step X is allowed exactly when A_P(X) = 0, that is X ∈ Z(P). The comparison "one step after" gives the same set: on T the configuration P′ after the step keeps every share and every four-wavevector, so A_{P′} = A_P as functions of the step; the configuration after the next step X′ is compared with P′ through A_{P′}(X′) = A_P(X′), and its comparison with the one before through conj(A_{P′}(−X)) = A_P(X). So every step of the history lies in the one set Z(P). (iii) If Z(P) = ∅ there is no allowed X. (iv) Registry 2.6, "Wherever it acts, a next step exists": an action on P with Z(P) = ∅ would leave no step, so where the Collapse acts, Z(P) ≠ ∅ (logic). ∎ In Lean terms, with `Pass P 0 = Z(P)`: `not_succOpt_of_pass_empty` (scratch, SCR, compiled): SUCC-OPT fails at the first packet whose passing set is empty.

**Its instances, the two examples of S.**
- *Two modes of unequal shares:* the heavier mode carries a share above one half, so by Z1 (section 4.2) A_P(X) ≠ 0 at every step. This instance does **not** need FLAT-STEP: Z1 holds for any phases.
- *A bell-curve spread:* by Z2 (section 4.2) A_P(X) = e^{i⟨m, X⟩ − q(X)/2}, never zero. This instance **needs FLAT-STEP** (a Gaussian law of linear phases).

**Without P4.** Take reading K or O. The configuration the Collapse leaves is not fixed to be the translate, so the overlap is X-20's A(−, +) with a b⁺ that is not b⁻ translated. Then S does not follow:
- on K, every bell-curve law has a configuration it may leave with zero overlap (section 4.6: phase 0 on half the share, π on the other half; every share, so Q, E and the momentum ∑k_j‖b_j‖², is kept: E8a, E8b); only configurations with one mode above half the share have none;
- on O, nothing about either example is decided until the event's outcomes are known (section 4.7).

So S's conclusion rests on P4 exactly. P5's gloss (A8) is not needed once P4 is taken; without P4, P5 in his words says only that some step exists.

**What S-T says with registry 2.3.** On T the share law is the same at every step, so Z(P_k) = Z(P_0) for every k: the class of packets the Collapse can act on is closed under its own steps. With registry 2.3 ("It happens at all times") and the Collapse acting on every configuration (registry 2.1, COL R16), S-T reads: **every configuration that exists has a nonempty zero set**; every packet of the classes of section 4.5 with an empty zero set would not be one. This is the mathematics of P4 with the entries, stated without choosing it.

**The frame (msg_1485).** Each mode's phase ⟨k, x⟩ − ωt is the same number for every reader at the place, for every step (E10, exact; CHECK-FOUR-DISTANCE V2). So Z(P) is one set of events for every reader whenever the shares are the same for every reader (SHARE-M, P8). Without SHARE-M, the shares that decide are the particle's own frame's (P7).

---

## 4. Q2: the examples, their admissibility, and which configurations have a zero

### 4.1 Are the examples admissible on file?

- **Two modes of unequal shares.** Yes. MS's packet class admits any shares (MSL `Pairing.lean` lines 34 to 44); A1 is a floor on the whole packet ("No per-mode integrality enters", `action_floor`; the Granularity file, line 552, MS §3.2: "There is no requirement that every individual mode have action ħ. The weights of coherent components may be fractional"). If each mode's action were a whole multiple of the unit, unequal shares still occur (n₁ ≠ n₂). The standing-wave axiom (AX `AXIOM_STANDING_WAVES_v0.5.md`): one trip multiplies each component by e^{2πiJ_j/s} = 1 when each J_j is whole, so a family of admitted standing waves returns to itself and passes (`WaveExists` on each component); C-DOMAIN (GRN-P07, UNTRACED) admits "all admitted finite coefficient families, including their two-mode projective slices". Read in the particle's own frame: the mean wave vector p₁k₁ + p₂k₂ is zero.
- **A bell-curve spread on M3,1.** The standing-wave axiom tests trips round the closed turns of the Geometry, which are the internal spaces' turns; it says nothing of a spread over M³ + M¹. So:
  - a Gaussian law in all four directions puts the share erfc(m_ω/(√2 s_ω))/2 > 0 at negative frequency (E7b): **outside MS's packet class** (`nonneg_ω`);
  - a Gaussian law of wave vectors at one frequency W is a packet, with share √(2/π)·u·e^{−u²/2} + erfc(u/√2) > 0 above ‖k‖ = W/C (u = W/(C s), E7c): **not read inside the causal boundary** (CB-INSIDE, UNTRACED, fails);
  - a Gaussian law of wave vectors with ω = √(W² + C²‖k‖²) (or ω = C‖k‖) has every mode inside or on the boundary: **admissible** on every premise on file.

### 4.2 The general statements (each over every packet of its class)

**Z1, the atom bound (DERIVED, mathematics; no FLAT-STEP).** For every packet P with Q > 0, every step X and every measurable set S of modes on which the translate's phase is one number θ₀, with share s = ∫_S p_j dμ: |A_P(X)| ≥ 2s − 1. *Proof:* A_P(X) = s e^{iθ₀} + ∫_{S^c} p_j e^{iθ_j} dμ and the second term has modulus at most 1 − s. ∎ Lean: `pairing_atom_bound` and `pairing_ne_zero_of_heavy_set` (scratch, SCR; general mode measure; three standard axioms). *Consequence:* if ν has an atom K₀ with ν({K₀}) > 1/2, take S = {j : K_j = K₀}; every phase that is a function of the four-wavevector and the step is one number on S, so **Z(P) = ∅**. Instances: every two-mode packet of unequal shares (E1: |A|² = (2p − 1)² + 2p(1 − p)(1 + cos Δθ), least value (2p − 1)² over all phases; E2 corroborates the bound on 4 000 random families); every packet with one four-wavevector (|A| = 1 at every step). On pure delays alone, one common frequency already gives |A(0, t)| = 1 whatever the wave vectors (`common_frequency`, `Pairing.lean` line 246).

**Z2, Gaussian and infinitely divisible laws (DERIVED on FLAT-STEP; mathematics).** If ν is Gaussian with mean m and covariance Σ, A_P(X) = e^{i⟨m, X⟩ − XᵀΣX/2} (E7a in one direction; the product in four), so |A| = e^{−q(X)/2} > 0. More generally, **if ν is infinitely divisible, Z(P) = ∅**: if φ = φ_nⁿ for every n, then |φ_n|² = |φ|^{2/n} tends to the indicator of {φ ≠ 0}, a limit of characteristic functions continuous at 0, hence a characteristic function, hence continuous and equal to 1 everywhere. The one-frequency Gaussian of 4.1 (a Gaussian times a point law) is infinitely divisible.

**Z3, finite laws with independent differences (DERIVED on FLAT-STEP).** Let ν = Σ_{j=1}^N p_j δ_{K_j} with K_j − K_1 (j ≥ 2) linearly independent (so N − 1 is at most the number of coordinates; one time and three distance coordinates, the specific case the author allows). Then **Z(P) ≠ ∅ ⟺ max_j p_j ≤ 1/2**. *Proof:* ⟹ is Z1. ⟸: the polygon lemma gives phases θ_j with Σ p_j e^{iθ_j} = 0; the map X ↦ (θ_j(X) − θ_1(X))_{j≥2} is onto ℝ^{N−1}, so some X has θ_j(X) − θ_1(X) = θ_j − θ_1, and A_P(X) = e^{i(θ_1(X) − θ_1)} Σ p_j e^{iθ_j} = 0. ∎ *Polygon lemma:* shares p_1, …, p_N ≥ 0 with sum 1 and each at most 1/2 close a polygon. Merge the two smallest sides while more than three remain (the two smallest of N ≥ 4 sides sum to at most 2/N ≤ 1/2); close the last three as a triangle (each side at most half the perimeter, so the triangle inequalities hold); for N = 2, p_1 = p_2 = 1/2 with opposite phases. ∎ E3 (603 share vectors, 60 digits), E4 (300 random laws, a zero found every time).

**Z4, equally spaced laws (DERIVED on FLAT-STEP).** Let K_j = K_0 + jΔ, j = 0, …, M, Δ ≠ 0 (a ladder of whole-unit frequencies with equally spaced wave vectors is an instance). Then A_P(X) = e^{iθ_0(X)} Σ_j p_j z^j with z = e^{i⟨Δ, X⟩}, and z covers the unit circle: **Z(P) ≠ ∅ ⟺ Σ_j p_j z^j has a root of modulus one.** For three points: p_2 z² + p_1 z + p_0 = 0 with z = e^{iθ} gives, after multiplying by z̄, (p_0 + p_2) cos θ + p_1 = 0 and (p_2 − p_0) sin θ = 0; so **Z(P) ≠ ∅ ⟺ (p_0 = p_2 ≥ 1/4) or p_1 = 1/2** (E5a exact on 861 share vectors; E5b the same by the quadratic formula, exactly). *A general counterexample (the whole class):* every three-point equally spaced law with p_0 ≠ p_2, p_1 ≠ 1/2 and every share below 1/2 has no zero (E5c: the class is not empty). So "no share above one half" is necessary for a zero (Z1) and not sufficient when the differences are dependent.

**Z5, dense phase maps (DERIVED on FLAT-STEP).** If the map X ↦ (θ_j(X) − θ_1(X))_j mod 2π has a dense image, inf_X |A_P(X)| = max(0, 2 max_j p_j − 1) (density with the polygon lemma), and still Z(P) can be empty. *A general counterexample (the whole class):* three equal shares at frequencies 0, W, ρW, no wave vectors, every W > 0, every irrational ρ. The zeros of 1 + u + v with |u| = |v| = 1 are only {u, v} = {e^{2πi/3}, e^{−2πi/3}} (E6a), which would need ρ = (3n ∓ 1)/(3m ± 1), rational; so Z(P) = ∅, while |A| comes arbitrarily close to zero (E6b corroborates for ρ = √2: least |A| on [0, T] is 8.30065 × 10⁻³, 1.00475 × 10⁻³, 2.73305 × 10⁻⁴ at WT = 10², 10³, 10⁴, six digits shown, double precision, not load bearing). On the literal reading such a packet has no step; at every threshold η > 0 it has one.

**Z6, products (DERIVED, mathematics).** A share law that is a product with additive four-wavevectors pairs as the product of the factors' pairings (E11), so its zero set is the union of the factors' zero sets.

### 4.3 The brief's two-mode overlap, exactly, in the particle's own frame

The overlap Σ_j |c_j|² e^{i(ω_j τ − ⟨k_j, s⟩)} (the brief's form; |·| is the same as |A_P|) has

|overlap|² = p₁² + p₂² + 2p₁p₂ cos((ω₁ − ω₂)τ − ⟨k₁ − k₂, s⟩) = (p₁ − p₂)² + 2p₁p₂(1 + cos((ω₁ − ω₂)τ − ⟨k₁ − k₂, s⟩)) (E1a, exact).

- **p₁ ≠ p₂:** never zero, at every step (s, τ) and for any phases, |overlap| ≥ |p₁ − p₂| (E1b). Without FLAT-STEP the same bound holds for any phases the step gives the two modes.
- **p₁ = p₂ = 1/2:** zero exactly where (ω₁ − ω₂)τ − ⟨k₁ − k₂, s⟩ ≡ π (mod 2π): a family of parallel hyperplanes of M3,1, empty exactly when k₁ = k₂ and ω₁ = ω₂ (one four-wavevector). In the particle's own frame equal shares force k₂ = −k₁, so the zeros are (ω₁ − ω₂)τ − 2⟨k₁, s⟩ ≡ π: at rest (k₁ = 0) a step in time alone, τ = π/|ω₁ − ω₂| first; at one frequency (ω₁ = ω₂) a step in space alone, 2⟨k₁, s⟩ ≡ π; otherwise mixed (LEAST_STEP §4 lists the least of these).

### 4.4 Bell-curve spreads, every case

| Spread | In MS's class? | Inside the boundary? | Zero of the pairing (on T, FLAT-STEP) | Carrier |
|---|---|---|---|---|
| Gaussian in all four directions | no (negative frequencies, E7b) | no | none | Z2, E7a |
| Gaussian wave vectors, one frequency | yes | no (E7c) | none | Z2 |
| Gaussian wave vectors, ω = √(W² + C²‖k‖²) | yes | yes | none found on r ≤ 30C/W, t ≤ 30 to 80/W, spreads s = 0.5, 1, 2 (units W/C) | E12b (COR; the detector finds zeros where they exist, E12a) |
| Gaussian wave vectors, ω = C‖k‖ | yes | on the boundary | none: a zero needs h(a) = h(b) and R(a) = R(b) with a = t − r, b = t + r (h(u) = u e^{−u²/2}, R(u) = √(2/π)∫₀^∞ k e^{−k²/2} cos(ku) dk), and R(a) − R(b) > 0 on the whole curve | E12c (COR, 30 digits) |

### 4.5 Which configurations have a zero (reading T, the literal reading)

| Class of share law ν | Z(P) | Premises beyond P1, P1r, P2, P4 | Carrier |
|---|---|---|---|
| an atom above one half (every two-mode packet of unequal shares; one four-wavevector) | empty | none (any phases) | Z1; scratch Lean; E1, E2 |
| infinitely divisible (Gaussians among them) | empty | FLAT-STEP | Z2; E7a |
| Gaussian wave vectors inside the boundary | none found | FLAT-STEP | E12b, E12c (COR) |
| finite, differences independent | nonempty ⟺ every share ≤ 1/2 | FLAT-STEP | Z3; E3, E4 |
| two points, equal shares, distinct four-wavevectors | nonempty: parallel hyperplanes | FLAT-STEP | 4.3; E1 |
| finite, equally spaced | nonempty ⟺ a root of Σ p_j z^j on the unit circle (three points: p_0 = p_2 ≥ 1/4 or p_1 = 1/2) | FLAT-STEP | Z4; E5 |
| finite, dense phase map | inf |A| = max(0, 2p_max − 1); zero not guaranteed | FLAT-STEP | Z5; E6 |
| a product of laws | union of the factors' zero sets | FLAT-STEP | Z6; E11 |
| every other share law | **not yet understood** (no criterion on file for the zeros of a characteristic function on ℝ⁴) | | |

### 4.6 Reading K: a zero-overlap configuration that keeps every share

**Theorem K (DERIVED on KEEP-SHARES, P2, P3; mathematics).** For a configuration with share measure p·μ on its modes, there are phases α_j with ∫ p_j e^{iα_j} dμ = 0 **exactly when no single mode carries more than half the share**.
*Proof.* ⟹: Z1 with S one mode. ⟸: split the share measure into its atoms a_1 ≥ a_2 ≥ … (sum S_a) and its atomless part (mass c = 1 − S_a). The atomless part reaches every complex number of modulus r ≤ c (phase ψ on a subset of share (c + r)/2, ψ + π on the rest). The atoms reach every modulus in [max(0, 2a_1 − S_a), S_a]: for finitely many by the polygon lemma and the connected image of the torus; for countably many by the compactness of the product of circles, the sum being continuous there. Since a_1 ≤ 1/2, max(0, 2a_1 − S_a) ≤ c, so the atoms can make a vector the atomless part cancels. ∎ (The finite case is E3; the countable case is derived here by hand and not scripted.)
- *Instances:* every bell-curve law (atomless): a zero-overlap configuration exists, e.g. phase 0 on one half of the share and π on the other (E8a, exact); every two-mode packet of unequal shares: none.
- *What K keeps:* every ‖b_j‖², so Q (A1's whole units), E, the momentum ∑k_j‖b_j‖² and every reading diagonal in the modes (E8b). On such readings Granularity's whole-turn test passes the new configuration exactly when it passes the old one (the argument of DERIVE-OPT item 7, `reading_translate`, which uses only the ‖b_j‖²).

### 4.7 Reading O: outcomes

An option is an outcome (DERIVE-OPT D-2). K's configurations are outcomes of one kind; whether an event offers them is not fixed (COL-4: "values out of scope, form not yet fixed"; M-12, NOT FIXED). Two facts on O:
- *Outcomes on the same two modes that keep Q and E* (Q by A1, E by A3.1 where the configuration exchanges nothing, a stated hypothesis): with ω₁ ≠ ω₂ the shares are forced (E9, determinant ω₂ − ω₁), so Z1 applies and an unequal two-mode configuration has no zero-overlap outcome on those two modes.
- *Outcomes on other modes:* the whole is kept, not each mode (R644 `whole_kept_not_each_mode`, a general counterexample, gate GO); an outcome on other whole-unit modes may have zero overlap; whether the event offers one, and whether it passes, is not yet understood.

---

## 5. Q3: what the Collapse's next configuration is on file, and which premise makes the options shifts

**The Lean, read.**
- `Pass P η = {s | ‖P.pairing s.1 s.2‖ ≤ η}` (MSL `LeastStep.lean` line 54): "the steps `(x, t)` whose translate (A3, `canonical_pairing`) A4 distinguishes from the old configuration … A4: UNTRACED". The translate is `canonical_pairing`'s hypothesis `hA3 : ∀ j, next j = P.b j * phasor (P.phase x t j)` (`Pairing.lean` lines 77 to 79); the file's header: "A3 specifies the candidate coefficients, A4 tests this pairing".
- `Nearest c η cfg Pk := ∀ k, ∀ s ∈ Pass (Pk k) η, d c (cfg (k + 1) - cfg k) ≤ d c s` (line 397): it compares lengths; it does **not** put the step in `Pass`. Scratch `nearest_of_pass_empty`: if every packet's passing set is empty, `Nearest` holds for every sequence of configurations. So NEAREST, registry 2.2's mathematics, forces nothing on a packet with no passing step.
- `least_step` (line 407) takes `hSucc : ∀ k, cfg (k + 1) - cfg k ∈ Pass (Pk k) η` (SUCC-OPT, "UNTRACED; M-5 and X-20, NOT FIXED") beside `hNear`; `least_step_exists` (line 166) takes `hA8 : (Pass P η).Nonempty` (A8, "UNTRACED"). Scratch `not_succOpt_of_pass_empty`: SUCC-OPT fails at the first packet with an empty passing set. That is S's "no step", and it is SUCC-OPT's, not NEAREST's.

**The derivations that define a step.**
- `LEAST_STEP_v0.1.md` §3 (2): "a pair (x, t) ∈ S_η(P), the displacement in M3,1 between a pattern's configuration and a candidate successor that is the same configuration translated (A3) and distinguishable from it (A4)"; §5 step 2: "that this shift is MIN-1's translate (A3) passing A4 is X-20 (… "The physical pairing of the old and new wave", NOT FIXED), with M-5. Label: UNTRACED."
- COL-17, with the one list's item 2 that the author adopted (msg_1107); the list's words: "In the minimum collapse step a step is the move of the whole wave configuration between two successive collapses." It says what a step is (a move of the whole configuration, not the place an observation lands); it does not say the configuration arrives with every coefficient kept but for the move's phases. The Collapse also sets what is there after (COL-4, form not yet fixed) and the centre for t + 1 (COL-17; msg_871); what the collapse at T sets at frame t + 1 is M-12, NOT FIXED.
- DERIVE-OPT (checked, fixed), item 1: "An option of a collapse is one label o of the collapse's event, together with what the collapse would leave there and the collapsing wave's part there"; item 7: "‘Passing successor’ (A4 …, `Pass P η`) and `passes` are two different predicates on two different types; SUCC-OPT joins them."
- X-20 (the Collapse file, NOT FIXED): A_a(−, +) = Σ_j conj(b⁻_aj) b⁺_aj/√(Q⁻_a Q⁺_a), "the physical identification of old with new is not on file".
- Central insight 18: "what it compares (A3: the old configuration against the translate of the packet by the step, X-20), when it registers a change (A4 …), that its options are passing successors (SUCC-OPT), and that a passing successor exists (A8)"; "Each of the four: NOT YET UNDERSTOOD (A3, A4 and SUCC-OPT UNTRACED …)". Since then A8 is registry 2.6 in the author's words, and (a) is registry 2.7 with the pointer "A3's comparison".

**Answer.** On file the Collapse's next configuration is **a new configuration it leaves among the options Granularity passes** (DERIVE-OPT; GRN-OPT; msg_919; registry 2.1 to 2.3), with its form not yet fixed (COL-4, M-12). **A shift of the same packet enters through MS A3 (the candidate coefficients are the translate's) with SUCC-OPT (the passing successors are the options)**, both UNTRACED, and through the session's wording of entry 2.7's comparison (P1g, P4). Registry 2.2's measure d = ‖x‖ + c|t| ("the step in space plus c times the step in time") is defined for a translate directly; for an outcome that is not a translate, which point's move d measures (the centre, COL-17, msg_871) is not yet understood.

---

## 6. Q4: does S, or a corrected form, follow naturally?

**Verdict: no.** S follows from the author's entries only with P4, which is UNTRACED as mathematics and which his latest word on S (msg_1486) does not take as his meaning. The later word leads where the mathematics does not reach (PREMISE_RULE item 8; THEORY_COMMON 5): here the mathematics reaches exactly to "S ⟺ P4, given the entries" (section 3), so the conflict is placed on P4 (and on P6 for the bell-curve example). Nothing is offered to close it.

**What follows from 2.6 and 2.7 in his words, with any next configuration (S′):** wherever the Collapse acts, among the configurations it may leave there is one whose overlap with the configuration one step before is zero (and, at the next step, with the one after). It is the two entries joined, on P2 and P3: ONE-LINE (minimum-chain audit, msg_1441), no proof. Its content waits on what the Collapse may leave (section 4.7).

**No card.** The pre-proof gate (`specs\PRE_PROOF_GATE.md`): check 3 (on the chain) fails, no claim of a page or SPEC carries S since msg_1486; check 5 (anchor) fails, S's chain ends at P4, UNTRACED. For information only, not a card: the part of S-T that carries the unequal example (Z1 and the empty-passing-set lemmas) compiles in the general case (any mode measure) as scratch Lean on Mathlib's Bochner integral (`integral_add_compl`, `setIntegral_congr_fun`, `integral_smul_const`, `norm_integral_le_integral_norm`). Not compiled: Z2 (it would need the characteristic function of a Gaussian measure on a Euclidean space) and Z3 (the polygon lemma, a finite induction).

---

## 7. Q5: physics item 8, the premises of established physics this touches and where each stops holding

| Premise (IMPORT, comparison side) | Where it stops holding, and on what | The observation that could decide |
|---|---|---|
| Quantum mechanics: between registrations a state evolves by a unitary group and need never become distinguishable from its own earlier state; registration needs distinguishable pointer states, not distinguishable successive states of the system. (Its mathematics agrees with Z1 for two levels of unequal population: never distinguishable from its earlier self. Agreement is not a result.) | On 2.7 read literally, every registered step is at zero overlap. On reading T it stops holding at every packet whose zero set is empty (no registered step at all) and at every step of the others; on reading K only at configurations with one mode above half the share. Conditional on P3 and on P4 (T) or KEEP-SHARES (K), all UNTRACED | None on file. The kind: "successive collapse configurations of one registered particle, their displacement measured on one observer's registered rulers, compared with the floor for its class" (MSL `LeastStep.lean` lines 35 to 37), read for a configuration whose share law has an atom above one half |
| General relativity's P-CONT: configurations arbitrarily close; a body's successive positions can lie arbitrarily close | As in DERIVE-FOUR-DISTANCE (every zero has phase-law variance at least π²/4 = 2.4674011002723396547086227499690377838284248518102, fifty digits shown). This file adds, on T: a packet with an empty zero set has no step at all, and its zero set is the same at every step | as above |
| Special relativity's one inertial chart over a finite step (FLAT-STEP is it, CHECK-FOUR-DISTANCE §8) | On special relativity's own premises Z2 to Z6 are exact, so on its premises a bell-curve wave read literally has no step on T. On our side they are conditional on FLAT-STEP | none named |
| The proper time of a body (msg_1485's frame) | Not a difference: the zero set is one set of events for every reader (E10) on SHARE-M | — |
| The merge (the step in focus) | Not touched | — |

Nothing here puts the burden on the document; each line names the premise of established physics and where the mathematics departs from it, conditional on the premises named.

---

## 8. Premise table and law list

**Premises** (every use of conservation named): P1 to P10 of section 1; A1 (DERIVED with CAL OBSERVED) in 4.1 and 4.6; A3.1 as a hypothesis of E9 only ("where the configuration exchanges nothing"); A3.2 to A3.4 not used (the momentum ∑k_j‖b_j‖² is kept among K's configurations by K's definition); KEEP-SHARES (UNTRACED) for reading K; CB-INSIDE (UNTRACED) only to classify admissibility; MS's packet class (`nonneg_ω`; UNTRACED as physics); NEAREST (the author's AXIOM, registry 2.2) read, not used.

**Laws met**, each with its label and what rests on it:

| Law | Label | What rests on it | Criterion |
|---|---|---|---|
| A3's comparison (P4): the configuration compared is the old packet's own translate | UNTRACED | S, S-T, NU-8 of DERIVE-FOUR-DISTANCE | to the author's law list (already there as SUCC-OPT, collapse-minimum-step SPEC) |
| SUCC-OPT: the step taken is a passing successor | UNTRACED (M-5, X-20) | `least_step_bound`, `least_step`, S | as above |
| FLAT-STEP | UNTRACED | the bell-curve instance; Z2 to Z6 | law list (CHECK-FOUR-DISTANCE) |
| X-20's pairing as the physical overlap (P3) | UNTRACED (NOT FIXED) | every reading | law list |
| KEEP-SHARES | UNTRACED | reading K | named here; not proposed |
| SHARE-M | UNTRACED | carrying Z(P) between readers | law list |
| Registry 2.6, 2.7 (as he words them) | REGISTRY | S′ | just is |
| "A characteristic function of an infinitely divisible law has no zero" | mathematics | Z2 | free (PREMISE_RULE item 12) |

---

## 9. What is not yet understood (exact statements; nothing offered to close them)

1. **NU-1.** Whether what entry 2.7 compares at a step is the old packet's own translate (P4), or the configuration the Collapse leaves against the old one (X-20's A(−, +) with a b⁺ that is not a translate). S holds on the first and does not follow on the second.
2. **NU-2.** Which configurations an event offers (the outcomes of DERIVE-OPT D-2; COL-4; M-12), and what each must keep beyond the wholes (R644: not each mode).
3. **NU-3.** The physical pairing of an old and a new configuration (X-20).
4. **NU-4.** A criterion for the zeros of A_P for every share law on ℝ⁴ (a question of mathematics; section 4.5 gives the classes on file). In particular, whether a Gaussian spread of wave vectors with ω = √(W² + C²‖k‖²) has a zero anywhere: none found (E12b), not proved.
5. **NU-5.** Registry 2.2's d for an outcome that is not a translate: which point's move it measures.
6. **NU-6.** FLAT-STEP (CHECK-FOUR-DISTANCE section 12, item 1), unchanged.

---

## 10. Unfounded objections, each with the place that answers it

1. *"S is derived on entries 2.6 and 2.7 alone."* No: it needs P4 (section 3, "Without P4").
2. *"NEAREST forbids a packet with no passing step."* No: NEAREST holds vacuously there (`nearest_of_pass_empty`); SUCC-OPT is what leaves no step (`not_succOpt_of_pass_empty`).
3. *"A bell-curve wave has no allowed next configuration on any reading."* No: on reading K one exists (Theorem K, E8a). Only on T is there none.
4. *"An unequal two-mode wave can never be followed by a configuration of zero overlap."* Only where every share is kept (T, K, or outcomes on the same two modes keeping Q and E, E9). On other modes the question is open (4.7; R644).
5. *"A Gaussian law of four-wavevectors is an admissible packet."* No: negative frequencies (E7b); with one frequency, not inside the boundary (E7c).
6. *"Inside the boundary a bell-curve packet surely has zeros."* None found (E12b, E12c, with a detector shown to find zeros where they exist, E12a).
7. *"The zero set depends on the observer."* The phases are the same for every reader at the place (E10); on SHARE-M one zero set; otherwise the particle's own frame decides (msg_1485).
8. *"No share above one half is enough for a zero."* Only with independent differences (Z3); the equally spaced class with p_0 ≠ p_2, p_1 ≠ 1/2 has none (Z4, E5c).

---

## 11. Strength against the carriers, and what other files say

- This file's statements are exactly as strong as their carriers: S-T on P4 (and P6 for Z2 to Z6); Theorem K on KEEP-SHARES; S′ on the entries. No statement is weaker than an earlier one on file.
- **For the controlling session (I changed none of these files):** DERIVE-FOUR-DISTANCE 0.2 and NU-8 ([Fix C19]) and CHECK-FOUR-DISTANCE correction 19 write S as "DERIVED on P3, P4 and registry 2.6"; their premise list lacks A3's comparison or SUCC-OPT (this file's P4), and, for "every Gaussian law of four-wavevectors", FLAT-STEP; that law is also outside MS's packet class (E7b). "With any phases" holds where both shares are kept. Registry 2.6's gloss "(A8 …)" and 2.7's "(A3's comparison, X-20 …)" carry P4 inside the author's entries (PREMISE_RULE item 5); the registry is his and is not edited.

---

## 12. For the author (told, not asked; plain words; not load bearing)

1. Your "Not really" stands. S follows only on one sentence the session wrote: that what entry 2.7 compares at a step is the wave and an exact shifted copy of itself. Your "Agreed" of msg_1474 was to the list that worded it so ("the comparison with the old configuration shifted by one step"). On that sentence the mathematics gives S exactly; a scratch Lean of the unequal example compiles in the general case, and the bell-curve example also needs the flat chart (FLAT-STEP, not yet traced) and the Gaussian transform in Lean. Without that sentence, entries 2.6 and 2.7 say nothing about bell-curve or unequal waves.
2. On file, what the Collapse leaves is an outcome among Granularity's options, not a shifted copy. The shifted copy comes from the minimum-step mathematics only.
3. If the Collapse may leave a wave with its parts' phases rearranged, every part keeping its size, then a bell-curve wave always has a next configuration it does not overlap. Only a wave with one part larger than all the others together has none.

## 13. For Codex

None. No claim needs a new proof; the open mathematics of NU-4 serves no stated claim.

## 14. The gate lines (PROOF_GATE G1 to G10) and the minimum-chain audit

- G1 to G7: no new proof is proposed. The four scratch statements are general (any mode measure, any step, any set of modes; any sequence of configurations); none is a card or placed. Minimum-chain verdicts: `nearest_of_pass_empty`, `not_succOpt_of_pass_empty`: NOT NEEDED (they explain the Lean on file; no claim states them); `pairing_atom_bound`, `pairing_ne_zero_of_heavy_set`: NOT NEEDED until a page states S-T or Theorem K.
- G3, the number test: every statement is over its whole class. Z4's three-point criterion and Z5's three-share class are general counterexamples (whole classes, every spacing, every W, every irrational ratio), each pointing to its general statement (Z4's root criterion; Z5's infimum). "One time coordinate and three distance coordinates" appears only in Z3's bound on the number of independent differences, the specific case the author allows.
- G4: no place singled out; L appears nowhere.
- G8: new proofs N = 0, S = 0; worked examples W = 0; toy calculations T = 0. The double-precision lines (E6b, E12) are corroboration, not load bearing, and not computed at full precision (THEORY_STEP_BRIEFS, standing addition of 15:12 PST).
- G10: a reviewer of this file gets G1 to G9 and section 10.

## 15. Files, checks, and what was read

- This file: `TR\docs\object-collapse\derive\DERIVE-STEP-EVERY-WAVE.md`.
- Script: `TR\docs\object-collapse\derive\scripts\step_every_wave_checks.py` (SHA-256 `468fbd2b3c3779f2e4f470a74d0ea49489e76b7321694b0b817c5658638de4fb`), output `step_every_wave_checks_output.txt` (SHA-256 `dfc706d0dad46e28a87609e362976fae35b0b364cb943616cc42318f840d5110`): 21 lines, 21 PASS, about 17 seconds. EXACT lines: E1a, E1b, E5a, E5b, E5c, E6a, E7a, E7b, E7c, E8a, E8b, E9, E10, E11; 60 digits: E3, E4; COR: E2, E6b, E12a, E12b, E12c. On its first full run E12b (240 quadrature nodes) showed ten winding cells at s = 2 in the corner r between 27 and 28, t between 23 and 25 (units C/W, 1/W), where |A| recomputed at 30 digits is of order 10⁻⁷, not zero: too few nodes for the phase there. The number of nodes now follows the largest phase on the grid, and every winding cell is recomputed at 30 digits before it is taken as a zero.
- Scratch Lean: `SCR\StepEveryWave.lean` (SHA-256 `9d1bf0d2437caa1f50c063e185fa79d0ca6522870fef95fbd605f1c5b8717e47`, 91 lines), compiled from `LEAN\patterns` with `lake env lean`: exit 0, no error, no warning, no `sorry`; `compile.log` (SHA-256 `75f56903c8d42697f867558b3584f54f6ecd30858f7e08417d8872e845285095`): each of the four statements on `propext`, `Classical.choice`, `Quot.sound` only.
- Catalog (THEORY_COMMON 2a), five searches:
  - `Catalog: searched "a packet whose pairing with its translate never reaches zero has no allowed step"; nearest: canonical_pairing, DERIVE-GC:R3, DERIVE-OPT:h52c29285` (none states it).
  - `Catalog: searched "the collapse's next configuration is the same packet translated, successors as options"; nearest: LEAST_STEP_v0.1#h0af4a227, PRINCIPLES:h5eaf3aef, MSG:1102` (read: LEAST_STEP §3 and §5; COL-17; DERIVE-OPT items 1 and 7).
  - `Catalog: searched "zeros of the characteristic function of the share law, atom larger than one half, unequal shares"; nearest: GEOMETRY:E-h, MSG:1043, AtOnceCycles.periodic_every_time_no_exchange` (none relevant).
  - `Catalog: searched "a next step exists wherever the collapse acts, passing successor exists A8"; nearest: MSG:1102, MSG:1107, PRINCIPLES:h5eaf3aef` (A8 as `(Pass P η).Nonempty`: collapse-minimum-step SPEC P8, UNTRACED).
  - `Catalog: searched "Gaussian wave packet overlap with shifted copy never zero"; nearest: momentum SPEC, MSG:660, MSG:1381` (msg_1381 read; nothing on zeros).
  - Archive (`git grep` in both folders of his words): "next configuration", "shifted", "translate", "whole configuration", "interfere with itself": msg_864, msg_865, msg_868, msg_871, msg_1042, msg_1107, msg_1474 to msg_1476, msg_1483, msg_1486 (each read). QVET_1 and QVET_2: nothing on the translate.
- Read (about 3 000 lines; large files by headings and named parts): PHYSICS_RULES 7 to 14, PREMISE_RULE, PROOF_GATE, GR_PROMPT, PHYSICS_IRON_MAN_PROTOCOL, WORDS, COMMON_RULES (Words), THEORY_COMMON, THEORY_STEP_BRIEFS (T1 and the standing additions), PRE_PROOF_GATE, DERIVE-RALL_MESSAGE; CHECK-FOUR-DISTANCE whole; DERIVE-FOUR-DISTANCE (state, 0.2, NU-8); DERIVE-EPSILON-FLOOR (Fix C2); DERIVE-OPT (state, 0.1 to 0.9); REG whole; the author's msg_1474, 1475, 1476, 1483, 1485, 1486, 919, 917, 1102, 1103, 1107/1108, 864, 865, 868, 871, 996, 1381; the stop list's item 2; AX `AXIOM_STANDING_WAVES_v0.5.md` whole, `LEAST_STEP_v0.1.md` §1 to §5, the Granularity file's GRN-OPT, the Collapse file's COL-12, COL-17, X-20, M-5, M-12 (by line); central insight 18 (`CENTRAL_INSIGHTS_v0.8.md`); MSL `Pairing.lean` and `LeastStep.lean` whole; cards R644, R648. Not opened: the first paper, any Downloads folder, any fetched folder.
- Checks on this file (`GR\project\tools`, 20:43 PST): `check_words.py` 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words; `check_numbers.py` APPROX 0, CHOICE 6 and VALUE 13, each read: "the three objects" as a name, "one observer to another", the three-point and two-point classes of Z4 and 4.3 (whole classes, G3 above), version labels and section numbers, E6b's and E12's corroboration values (not load bearing), and π²/4 at fifty digits from DERIVE-FOUR-DISTANCE; `check_quotations.py` against both archives: every quotation of the author's words found; the 31 strings it lists are spans between two quotations or the words of the registry, the one list, DERIVE-OPT and the Collapse file, each named as such; `check_local_links.py` 0 problems.
