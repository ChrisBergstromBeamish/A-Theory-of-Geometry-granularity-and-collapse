# DERIVE-GC · `collapse-minimum-step` a2: the general counterexamples GC-1 to GC-4, the class of GC-2 written exactly, GC-1's composition, every SPECIFIC instance on file by substitution, and the published page's two wider sentences

**State:** CHECKED (CHECK-DERIVE-GC) and FIXED (the fix line below). As first written, UNCHECKED (written for its independent check, CHECK-GC, template T2): Sunday 6 December 2026, started 03:50 PST, Lean 03:58 to 04:16 PST, check script 04:14 PST, written from 04:20 PST (by `date`; the finishing time and the file checks are in the last paragraph of section 17). THEORY_COMMON read; GR_PROMPT.md read (nothing here converts a reading between observers: every statement is about each observer's own class, on its own clock and rulers, and holds for every observer's constants; no mathematics of general relativity is a premise; its side appears only in section 13, labelled). Template T1 of `specs\THEORY_STEP_BRIEFS.md`. Pure mathematics, written by a Claude agent in Codex's place (SPEC a2). Scratch Lean: `LEAN\patterns_codex2\derive_gc\DeriveGC.lean` (1397 lines; 30 statements print their axioms, every one `propext`, `Classical.choice`, `Quot.sound` only; no `sorry`; exit 0, no warning), compiled with `lake -d LEAN\patterns env lean DeriveGC.lean` run in that folder (it imports `MinimumScale.LeastStep` and `MinimumScale.InsideSource` from the built `patterns` root); copied with its log into `derive\scripts_gc\` (sha256 of `DeriveGC.lean` `e5ae4973d3e37c76efd04280f56fd619260fb8a208db9cd782f9536b18d8deb8`, of `DeriveGC_compile.log` `5a12e9fe5dd6539e7fa9a876c7fa206d7ba41a35c3ee708cd0d20ee762b95958`). Check script: `scripts_gc\gc_checks.py` (sympy exact; mpmath at 50 digits), 17 lines, every one True, and "ALL TRUE" (`gc_checks_output.txt`). No other file changed; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`. Its next steps then: CHECK-GC (T2), now done as CHECK-DERIVE-GC, then the freeze (T3) of the cards of section 8, then the scrub (a3) with section 7.

**Fix:** FIX-DERIVE-GC, Sunday 6 December 2026, started 04:58 PST, written from 05:03 PST (by `date`), by a Claude agent (Opus); the brief: the project manager's message FIX-DERIVE-GC (dated in it 6 December 2026, about 05:02 PST). CHECK-DERIVE-GC done: 54 rows (40 AGREE, 14 AGREE AFTER CORRECTION, 0 DOES NOT AGREE); corrections 1 to 13 applied in the checker's words, none weakening a result, each with a short note at its place (‘*Fix N*’, N the check's number; section 19 lists the places). msg_1104 is quoted word for word from the archive and its "follows" is narrowed, told with what was claimed, what stands and why (4.4). The checker's 28 witnesses are carried in by name and file (8.1) and into the scratch Lean (its section I); the cards are restated (section 8); the check's four objections and its list of what is not yet understood are carried in (sections 18 and 9); its five release texts are carried verbatim for the next-release list (section 16, H-GC6), the author's sentences unchanged. The state before the fix: `DERIVE-GC.md.before_fix` beside this file; `DeriveGC.lean.before_fix`, `compile.log.before_fix` and `DeriveGC_compile.log.before_fix` beside their files. The scratch Lean as fixed (section 17): no statement or proof changed, docstrings corrected, the checker's Lean appended byte for byte; 1949 lines; exit 0, no warning, 125 axiom lines, all `propext`, `Classical.choice`, `Quot.sound`. Checks run after the fix: `reviews\FIX-DERIVE-GC_work\verify_fix.py` (section 17). Next: the freeze (T3) of c4, c4b, c6, c7 as restated, then the scrub (a3).

**Read** (about 2 600 lines; large files by headings and named parts): `PHYSICS_RULES.md` (items 7 to 14) and `PROOF_GATE.md`, whole; `specs\THEORY_STEP_BRIEFS.md` whole (T1, T2, the standing addition); `specs\THEORY_COMMON.md` whole; `docs\collapse-minimum-step\SPEC.md` whole; `docs\object-granularity\SPEC.md` 3.5; `docs\object-granularity\derive\DERIVE-TICK.md` (state, sections 1 to 6, 13 to 17) and `DERIVE-STEP-OBS.md` (state, read list, section 8), both as checked and fixed; `docs\granularity-the-grain\SPEC.md` (g2, C10-7, H3, by search); `ROOT-L\minimum-scale\MinimumScale\LeastStep.lean` whole, `Pairing.lean` (lines 1 to 120, 150 to 318), `InsideSource.lean` (1 to 30, 130 to 262); `ROOT-L\reports\unified\axioms_premises\LEAST_STEP_v0.1.md` sections 4 and 5; `docs\object-granularity\reviews\check_derive_grain_premise_scripts\CheckGrain.lean` (1 to 265); `SCR\derive_tick\DeriveTick.lean` (1 to 300, 530 to 649); the published page `PUB\general-relativity\Bridge\Minimum-Collapse-Step\Minimum-Collapse-Step.md` (lines 170 to 210, 370 to 560, 654 to 680) and its line in `PUB\general-relativity\README.md` (line 51); the catalog (six searches, section 10). Not opened: the first paper, its work packages, any Downloads folder.

**What this file is.** A working derivation in the general case. Every statement is for every packet (any mode type, any mode measure: a finite or countable family is the sum measure `Measure.count`, any other measure covers a continuous family), every number of modes, every sequence of packets and of steps, every threshold, and every observer's class: the observer's own comparison speed C, unit s, cap E_cap and threshold bound η_max are universally quantified in every statement, so each holds on every observer's own instruments (N observers, N places, N clocks). M^{3,1} is written with one time coordinate and three distance coordinates, the case the author allows (msg_1198); no statement uses the three except through `Space`. No place is singled out: there is no difference between inside and outside L, and L enters no statement. The page's "bounded region" enters no hypothesis of any statement here: GC-4 shows it matters only through the Form it carries and the cap it may supply.

---

## 0. The task, the author's words, what is settled

**The task (SPEC a2, quoted).** "DERIVE-GC (T1; pure mathematics, For Codex, a Claude agent in its place while Codex is out): GC-2 and GC-3 in the general case with GC-2's class written exactly; GC-4 (ii) in the general case; GC-1's composition written out; then CHECK (T2). Hints: none needed; LS section 5 is the one-packet form." The brief adds: prove each in Lean where possible; show each SPECIFIC instance on file (`ms26_needs_inside`, `route_not_least`, `ms41_facts`, the independence models, MS (37) to (40)) as a substitution, line by line, so that the scrub (a3) can replace them; and say whether GC-4 carries the published page's wider sentences ("a bounded region and Planck's constant give no smallest step"; the converse of (16)) and exactly what holds.

**The author's words** (HINT; they say where to look, nothing rests on them):
- The author (3 December 2026, on counterexamples): "The counter example has to be a general case. But, you can add an none load bearing illustrative, toy examples and toy calculation of a simple counter example that illustrated the generatic counter-example."
- The author (3 December 2026, msg_1198): "Every lean proof must prove that it is general. If it is NOT general, then we need to (a) find all the references to it, (b) find the general proof, (c) replace (a) with (b) and then (c) scrub this lean proof and all references to it from our documents."
- The author (2 December 2026, msg_1103): "Actually, we can probably prove it by saying that granularity provies all the possibilities, and granularity provides the minimum step. So, if collapse uses granularity, then collapse happens on the minimum steps."
- The author (2 December 2026, msg_1104): "We're already shown/proven both of those statements. So, the AXiom about the minimum step for collapse follows."
- The author (2 December 2026, msg_1102): "If we can't prove it, we will just have to label it as "An AXIOM that cannot be proven true or false. It is something that just is". Either way, it's one of our fundamental axioms." Adopted: the author (2 December 2026, msg_1107): "I'm happy to adopt all 16 items above."

**Settled and built on** (each cited, none re-derived): the least step's general Lean (`ms25_strict`, `least_step_exists`, `least_step_bound`, `Nearest`, `least_step`; `object-granularity` 3.5); `pure_time`, `common_frequency` (public 1.2.0); DERIVE-TICK's TK-1, TK-2, TK-4 and its band family (checked and fixed); CHECK-DERIVE-GRAIN-PREMISE's L3 and its scaling definitions (the starts of `granularity-the-grain`'s g2); `class_floor_strict` (CHECK-DERIVE-TICK). NEAREST is the author's AXIOM (registry 2.2); how the collapse selects is out of scope (msg_955) and nothing here touches it.

---

## 1. The results

Notation in section 2. Lean names are those of `DeriveGC.lean`.

- **R1 (GC-1, the space part of every floor needs CB-INSIDE; section 3).** For every packet with Q, E > 0, every η < 1, C > 0 and every passing step at one moment (x₀, 0): x₀ ≠ 0; for every λ > 0 the packet P^λ with wave vectors λk_j (same coefficients and frequencies) has the same action, energy and shares and passes (x₀/λ, 0), of length ‖x₀‖/λ; P^λ fails CB-INSIDE for every λ ≥ ‖x₀‖E/((1 − η)QC); so for every ℓ > 0 some P^λ passes a step at one moment shorter than ℓ and fails CB-INSIDE (`space_floor_needs_inside`). For every observer's class, every packet of it (A1, A6, A7) with such a step gives, for every ℓ > 0, a packet meeting A1 and A6 that passes a step shorter than ℓ and fails CB-INSIDE; at ℓ = (1 − η_max)sC/E_cap every hypothesis of `ms26` and of `least_step_bound` but CB-INSIDE holds and the step lies below the floor (`space_floor_needs_inside_class`). For every passing step (x₀, t₀), P^λ passes (x₀/λ, t₀): the space part of every passing step has no floor without CB-INSIDE, and the time part is untouched (`space_part_needs_inside`). The composition is written out in 3.3.
- **R2 (GC-2, the route's hypotheses do not give NEAREST, with its class exactly; section 4).** For every sequence of packets meeting CB-INSIDE, A1, A6, A7, every sequence of passing steps σ_k and every k₀ at which σ_{k₀} is longer than some passing step of P_{k₀}: the configurations c₀ + Σ_{i<k} σ_i meet every hypothesis of `least_step_bound`, its strict floor at every k, and fail NEAREST (`route_hypotheses_not_nearest`). **The class, exactly:** for every sequence of packets with A8 at every k, some configurations meet SUCC-OPT and fail NEAREST if and only if some packet of the sequence has two passing steps of different combined length (`not_nearest_iff`); every configurations meeting SUCC-OPT meet NEAREST if and only if every passing step of every packet of the sequence has one and the same combined length (`nearest_forced_iff`). A1, A6, A7 and CB-INSIDE enter neither side. The class is not empty in general: three whole classes of packets have two passing lengths (K-a, K-b, K-c: `two_lengths_of_interior`, `two_lengths_of_unbounded`, `two_lengths_of_flat`), and every packet of DERIVE-TICK's band family with zero wavenumber, action nħ and energy at most the cap is a member meeting every route hypothesis; MS (41)'s packet is one of them. What more GC-2 needs: A8 at every k, and one packet of the sequence with two passing lengths; nothing else. A8 at every k cannot be dropped from the equivalence: one sequence breaks it without A8 (`w_A8_needed`, 4.2). The other side of each equivalence is met by a whole class too: packets with A8 whose every passing step has one combined length exist (W-OUTSIDE-K, 4.2), and on the constant sequence of any of them the route's hypotheses force NEAREST. *Fix 1: an open item has an answer; a strengthening.*
- **R3 (GC-2 (b), "nothing admissible lies between" does not give NEAREST; section 4.3).** A3's translate of a packet has the same pairing (`translate_pairing`), so "nothing admissible lies strictly between successive configurations" reads: no passing step s of P_k leaves step_k − s passing. On every packet whose pairing has modulus |cos Θ| for an additive Θ (every packet with half its action at each of two points of wave vector and frequency, by hand; in Lean the band family with zero wavenumber), it holds at every passing step for every 0 ≤ η < 1/2 (`between_of_cos`), exactly: when Θ takes every real value, it holds at η exactly when η < 1/2 (`between_iff_of_cos`; the threshold confirmed by an independent route, the check's arc argument, 4.3 item 4). So on every sequence of such packets, configurations with a non-least step meet it and fail NEAREST (`between_not_nearest`).
- **R4 (GC-3, NEAREST is consistent with the route's hypotheses; section 4.4).** For every sequence of packets meeting CB-INSIDE, A1, A6, A7 and A8 at every k, and every start, the configurations whose every step is a least passing step meet every hypothesis of `least_step_bound`, its strict floor, NEAREST, and `least_step`'s equality (`nearest_consistent`). With R2: on every sequence of GC-2's class, NEAREST is independent of the route's hypotheses; LS section 5's one-packet independence is its instance (section 7).
- **R5 (GC-4 (i), no cap, no floor; section 5.1).** For every packet with a passing step s₀ and every λ > 0, the packet with wave vectors and frequencies λ times P's and the same coefficients has the same action and shares, energy λE, meets CB-INSIDE exactly when P does, and passes s₀/λ of length d(s₀)/λ (`no_floor_without_cap`); so A1, A3, A4 and CB-INSIDE with no cap give no floor (`no_floor_without_cap_class`). Every packet with a passing step in time alone shorter than ℓ has E > (1 − η)QC/ℓ (`short_step_energy`): the cap is exactly what the scaling removes.
- **R6 (GC-4 (ii), a Form on any domain; section 5.2).** For every Form whose frequencies are unbounded above, every action Q > 0 (Q = ħ included), every C > 0, every 0 ≤ η < 1 and every ℓ > 0, a packet of the Form with action Q and positive energy passes a step in time alone shorter than ℓ; CB-INSIDE is not used (`bounded_form_no_floor`). **Exactly:** the packets of a Form with action Q have a positive floor on their passing steps in time alone if and only if the Form's frequencies are bounded above (`form_floor_iff`); the floor is then at least 2·arccos(η)/ω_max (TK-1's top form, `form_top_floor`), with no action floor (A1) and no cap used. The packets of a Form with action Q have one common energy cap if and only if the Form's frequencies are bounded above (`form_cap_iff`, with E ≤ ω_max·Q, `form_energy_bound`). On file: no Form on file has a top frequency (every registered free Form has a discrete spectrum unbounded above; 5.2), and a floor exists exactly when a top frequency does, so on every Form on file GC-4 (ii) gives no floor in time without a cap. *Fix 5: it decides the right side of the equivalence on file.*
- **R7 (the page's wider sentences; section 6).** "A bounded region and Planck's constant alone give no smallest step": GC-4 carries it in general for every Form without a top frequency, on any domain; the exact statement is that a bounded region and ħ give a positive floor on the step in time (a lower bound over the packets of the class) exactly when the region's Form has a top frequency or the class has an energy cap, and with neither none (*Fix 2: "least step" became "floor"; whether the least step is attained depends on which frequencies the Form holds*); with a top frequency the floor needs neither ħ nor a cap. The converse of (16): GC-4 does not carry it (it is a different statement); exactly, at a step a the converse holds at every threshold if and only if B(a) = |A(a)|, which holds if and only if ψ̄ψ_a has one phase almost everywhere where it is not zero (by hand, 6.2); and for every packet with finitely many modes realized as in (15) on mode functions of unit norm with pairwise disjoint supports, A(a) is the packet's pairing and B(a) = 1 at every step, so the converse fails at every passing step at every η < 1 (`disjoint_modes_pairing`, `disjoint_modes_overlap_one`, `converse_16_fails`).
- **R8 (the SPECIFIC Lean on file, as instances; section 7).** `ms26_needs_inside`, `ms41_facts` and `route_not_least` are each proved again in `DeriveGC.lean`, with the identical statement (checked by `type_of%`), by substitution into the general statements above and DERIVE-TICK's; LS section 5's two independence models are GC-2 and GC-3 at one constant sequence; MS (37) to (40) are GC-4 (ii) at the modes n and 3n of (37). Nothing they carried is left without a general carrier, so the scrub (a3) can replace every reference to them.

---

## 2. Notation and the class (DEFINITION; from MS and the SPEC)

- **Packet** P (`MS.Packet`, `Pairing.lean` 34 to 43): coefficients b_j ∈ ℂ, wave vectors k_j, frequencies ω_j ≥ 0 over a mode measure μ; Q = ∫|b_j|² dμ, E = ∫ω_j|b_j|² dμ, shares p_j = |b_j|²/Q. Occupied mode: b_j ≠ 0.
- **Pairing** A(x, t) = ∫ p_j e^{i(k_j·x − ω_j t)} dμ (A3, `canonical_pairing`); A(0, 0) = 1 when Q > 0 (`pairing_zero`).
- **Passing steps** Pass(P, η) = {(x, t) : |A(x, t)| ≤ η} (A4, `LeastStep.Pass`). **Combined length** d(x, t) = ‖x‖ + C|t| (`LeastStep.d`; msg_996).
- **Configurations** cfg : ℕ → M^{3,1}; step k: cfg(k + 1) − cfg(k). `cfgOf c₀ σ k = c₀ + Σ_{i<k} σ_i` has step σ_k (`cfgOf_step`).
- **The route's hypotheses** (as `least_step_bound` takes them): SUCC-OPT (every step k passes for P_k at η), CB-INSIDE for every P_k (`ReadInside C`: ω_j² − C²‖k_j‖² ≥ 0 for every mode), A1 (Q_k = n_k s, n_k ≥ 1), A6 (0 < E_k ≤ E_cap), A7 (η ≤ η_max < 1), s > 0, C > 0. **Its floor:** (1 − η_max)sC/E_cap.
- **NEAREST** (`Nearest C η cfg P•`): for every k and every s ∈ Pass(P_k, η), d(step_k) ≤ d(s).
- **A8** at k: Pass(P_k, η) is not empty.
- **K** (two passing lengths): the packets P with s₁, s₂ ∈ Pass(P, η) and d(s₁) < d(s₂).
- **Translate** (A3's configuration reached by the step a): the packet with coefficients b_j e^{iθ_j(a)}, θ_j(a) = k_j·x − ω_j t, and the same wave vectors and frequencies (`translate`).
- **Form** S (the SPEC's word, GC-4 (ii) and card c6: "a Form (mode family)"): any set of modes, each a wave vector and a frequency ≥ 0. Every registered free Form on file (`MinimumScale.Forms`, `InternalWaveSpeed`), read as the set of its modes' wave vectors and frequencies on the observer's instruments, is an instance; a Form given by its frequencies alone (the page's 5.9: "a fixed bounded wave domain" with standing modes) is the set of every (k, ω) with ω among them, the wave vectors being immaterial to a step in time alone. A packet is **of the Form** when almost every occupied mode (k_j, ω_j) lies in S (`OfForm`). Its frequencies are **bounded above** when some M has ω ≤ M for every mode of S; the least such M is its **top frequency** ω_max.
- **Scalings** (the starts of g2, copied from `CheckGrain.lean`): P^λ = `scaleSpace P λ` (wave vectors λk_j); `scaleTime P λ d` (frequencies λω_j, coefficients d·b_j); P_λ = `scaleBoth P λ` = `scaleTime (scaleSpace P λ) λ 1`.

---

## 3. GC-1: the space part of the floor needs CB-INSIDE

### 3.1 Statement (a): per packet, and for every observer's class

For every packet P (any mode measure) with 0 < Q, 0 < E, every η < 1, every C > 0, and every (x₀, 0) ∈ Pass(P, η) (`space_floor_needs_inside`):
1. x₀ ≠ 0;
2. for every λ > 0: Q(P^λ) = Q, E(P^λ) = E, every share of P^λ is P's, (x₀/λ, 0) ∈ Pass(P^λ, η), and d(x₀/λ, 0) = ‖x₀‖/λ;
3. for every λ > 0 with ‖x₀‖/λ ≤ (1 − η)QC/E, P^λ fails CB-INSIDE;
4. for every ℓ > 0 there is λ > 0 with d(x₀/λ, 0) < ℓ, (x₀/λ, 0) ∈ Pass(P^λ, η), and P^λ failing CB-INSIDE.

**Class form** (`space_floor_needs_inside_class`): for every observer's class (s > 0, C > 0, E_cap, η ≤ η_max < 1) and every packet of it (A1, A6) with (x₀, 0) ∈ Pass(P, η): for every ℓ > 0 there are a packet P′ and x with P′ meeting A1 and A6, (x, 0) ∈ Pass(P′, η), d(x, 0) < ℓ, and P′ failing CB-INSIDE. At ℓ = (1 − η_max)sC/E_cap this is every hypothesis of `ms26` and of `least_step_bound` but CB-INSIDE, with the step below their floor: without CB-INSIDE the floor in space does not hold on the class.

### 3.2 Statement (b): the space part of every passing step

For every packet, every (x₀, t₀) ∈ Pass(P, η) and every λ > 0: Q(P^λ) = Q, E(P^λ) = E, (x₀/λ, t₀) ∈ Pass(P^λ, η), ‖x₀/λ‖ = ‖x₀‖/λ (`space_part_needs_inside`). The time part is kept; the space part has no floor without CB-INSIDE, whatever the time part. It is g2 at d = 1, λ_x = λ, λ_t = 1 at every time (`scaleSpace_pairing`), of which L3 is the case t = 0.

### 3.3 GC-1's composition, written out

The SPEC's card c5: "a call chain, no new proof (G2). *Calls:* L3 `no_space_floor_without_inside` (g2's instance) and `ms25_strict` (contrapositive)". The chain, step by step, each step a call or algebra:

1. **(The pairing of P^λ; L3, g2.)** (λk_j)·(x/λ) = k_j·x, and P^λ has P's coefficients and frequencies, so its shares and phases at (x/λ, t) are P's at (x, t): A^λ(x/λ, t) = A(x, t). At t = 0 this is L3's third conjunct; at every t, `scaleSpace_pairing`. Hence Pass(P^λ, η) = {(x/λ, t) : (x, t) ∈ Pass(P, η)}.
2. **(What P^λ keeps; L3.)** Q(P^λ) = Q and E(P^λ) = E (`rfl`: neither reads a wave vector). So A1 and A6 hold for P^λ exactly when they hold for P; A7 is not about the packet. The class's every hypothesis but CB-INSIDE is kept.
3. **(The length; L3.)** ‖x₀/λ‖ = ‖x₀‖/λ, so d(x₀/λ, 0) = ‖x₀‖/λ.
4. **(x₀ ≠ 0; `pairing_zero`.)** A(0, 0) = ∫p_j dμ = 1 > η, so (0, 0) does not pass; hence x₀ ≠ 0 and ‖x₀‖ > 0.
5. **(CB-INSIDE fails; `ms25_strict`, contrapositive.)** If P^λ met CB-INSIDE, `ms25_strict` on P^λ at (x₀/λ, 0) would give (1 − η)QC/E < ‖x₀‖/λ (its Q and E are P's). So for every λ with ‖x₀‖/λ ≤ F := (1 − η)QC/E, P^λ fails CB-INSIDE.
6. **(Below every ℓ.)** Put m = min(ℓ, F) > 0 and λ = 2‖x₀‖/m > 0 (step 4). Then d(x₀/λ, 0) = m/2 < ℓ and m/2 ≤ F, so step 5 applies.
7. **(The class form.)** With A1, 0 < s gives Q ≥ s > 0 (`action_floor`); A6 gives 0 < E; A7 gives η < 1. Steps 1 to 6 give P′ = P^λ with A1 and A6 kept (step 2).

No step needs a hypothesis on the mode measure, the number of modes or the wave vectors. `ms25_strict` is used only as a contrapositive; nothing here proves a floor.

**Non-empty in general.** The class of (a) is every packet with a passing step at one moment. In Lean (`duo_space_pass`, `w_gc1`, CHECK-DERIVE-GC), for every two wave vectors k_a ≠ k_b at one frequency, every Q > 0 and every η ∈ [0, 1): (*Fix 10: part of a GAP is closed; the Lean holds one mode at each wave vector, the packet `duoPacket`; for any number of modes at each, by hand as before*) every packet with half its action at each of two wave vectors k_a ≠ k_b at one frequency has |A(x, 0)| = |cos((k_b − k_a)·x/2)| (the computation of TK-2 with k_j·x in place of −ω_j t), so (x, 0) passes at η whenever (k_b − k_a)·x = 2·arccos(η); MS (44) is the case k_b = −k_a. In Lean, the instance's packet P₁ (section 7.1) is one member.

*Instances of GC-1:* `ms26_needs_inside` (7.1, line by line); MS (44)'s spatial pair (a member of the class, above).

---

## 4. GC-2, its class exactly, GC-2 (b), and GC-3

### 4.1 GC-2 (`route_hypotheses_not_nearest`)

For every sequence of packets P_k (any mode measure, one for the whole sequence, as `least_step_bound` takes it; packets on different mode measures are carried to one by the disjoint union of their mode types, each packet's coefficients zero off its own part, which changes no action, energy, share, pairing or CB-INSIDE: by hand) (*Fix 8: the Lean takes one μ for the sequence*) meeting CB-INSIDE, A1, A6, A7 with s, C > 0, every sequence of steps σ with σ_k ∈ Pass(P_k, η) for every k, every k₀ and every s₁ ∈ Pass(P_{k₀}, η) with d(s₁) < d(σ_{k₀}), and every start c₀: cfg = `cfgOf c₀ σ` has cfg(0) = c₀; every step passes (SUCC-OPT); every step is longer than (1 − η_max)sC/E_cap (by `least_step_bound`); and NEAREST fails (at k₀, by s₁).

*Proof.* `cfgOf_step` gives step_k = σ_k, so SUCC-OPT is hσ; `least_step_bound` applies with every hypothesis given; NEAREST at k₀ would give d(σ_{k₀}) ≤ d(s₁), against d(s₁) < d(σ_{k₀}). ∎

### 4.2 GC-2's class, written exactly (`not_nearest_iff`, `nearest_forced_iff`)

For every sequence of packets P_k with A8 at every k (any mode measure, one for the whole sequence; no other hypothesis) (*Fix 8*):

(∃ cfg: SUCC-OPT and not NEAREST) **if and only if** (∃ k, ∃ s₁, s₂ ∈ Pass(P_k, η): d(s₁) < d(s₂)).

(∀ cfg: SUCC-OPT implies NEAREST) **if and only if** (∀ k, ∀ s₁, s₂ ∈ Pass(P_k, η): d(s₁) = d(s₂)).

*Proof.* (⇒ of the first) The failure of NEAREST gives k and s ∈ Pass(P_k, η) with d(s) < d(step_k), and step_k passes. (⇐) Choose σ_k ∈ Pass(P_k, η) at every k (A8), put s₂ in place of σ_{k₀}, and apply 4.1's argument. The second follows from the first by the order of ℝ. ∎

So **GC-2's class is exactly** the sequences with A8 at every k and at least one packet in K. Where A8 fails at some k, no configurations meet SUCC-OPT at all. The hypotheses A1, A6, A7 and CB-INSIDE restrict which packets the sequence holds; they never restrict which passing step is taken, and they enter neither side of either equivalence. Packets with A8 whose every passing step has one combined length exist (CHECK-DERIVE-GC, W-OUTSIDE-K, by hand): an atom of share p₀ at (0, ω₀) beside wave vectors of a rotation-invariant measure whose transform takes its least value m₁ < 0 on one sphere ‖x‖ = r₁ only, and frequencies symmetric about ω₀ on [0, 2ω₀] whose transform lies in [0, 1] and equals 1 at t = 0 only, with p₀ + (1 − p₀)m₁ > 0; at η* = p₀ + (1 − p₀)m₁ its passing set is the sphere {(x, 0) : ‖x‖ = r₁}, and it meets CB-INSIDE when every frequency is at least C times the largest wave number. On the constant sequence of any such packet the route's hypotheses give NEAREST, exactly by the second equivalence; so both sides of each equivalence are met by whole classes, and msg_1104's 'follows' is carried exactly on the sequences whose every passing set has one combined length. *Fix 1: an open item has an answer; a strengthening.* (The check's reason, its section 3: A(x, t) = e^{−iω₀t}(p₀ + (1 − p₀)φ₁φ₂), φ₁(‖x‖) the transform of the wave vectors' measure and φ₂(t) that of the frequencies', and since 0 ≤ φ₂ ≤ 1 and m₁ < 0, φ₁φ₂ ≥ m₁ with equality exactly at t = 0, ‖x‖ = r₁. A1, A6, A7 and CB-INSIDE do not exclude the class: it meets them too. One member is checked at 50 digits, a check of one member and not a carrier (G8): the shell ‖k‖ = κ, φ₁ = sin(κr)/(κr), least value at κr₁ = u₁ = 4.49340945790906417530788092728032208221558387229, m₁ = cos u₁ = −0.21723362821122165740827932556247073422304491543559; the triangle on [ω₀ − a, ω₀ + a], φ₂ = (sin(at/2)/(at/2))²; p₀ = 1/2; η* = 0.39138318589438917129586033721876463288847754228221 (50 digits shown; `check_gc_numbers.py` S1 to S8, ALL TRUE).)

**A8 at every k cannot be dropped** (CHECK-DERIVE-GC section 4; *Fix 1*). (⇒) of `not_nearest_iff` uses no A8: a failure of NEAREST at k gives the two lengths at k. (⇐) needs a passing step at every k to build the configurations. `w_A8_needed` (`CheckGC_extra.lean`, carried into the scratch's section I) gives a sequence, `pkA8 ħ` (the band member on [0, 1], then packets of one frequency), whose first packet has two passing lengths while no configurations pass at step 1, so the right side holds and the left fails; the same sequence makes the left side of `nearest_forced_iff` true by vacuity with its right side false. A8 at the one k where the lengths differ is not enough. The class this one sequence stands for is every sequence with two passing lengths at one k and no passing step at another: by the sentence above, no configurations meet SUCC-OPT on it; and every packet whose occupied modes all sit at one point (k, ω) has |A| = 1 at every step, so at every η < 1 it has no passing step (in Lean: CHECK-ADDITIONS-1's `a8_class_breaks`, `one_point_norm_one`, `one_point_pass_empty`). `pkA8` is a test that the class is not empty; it carries nothing (G8). *(Fix-A1 23; Lean file `LEAN\patterns_codex2\check_additions_1\CheckAdditions1.lean`)*

**What more GC-2 needs** (the SPEC's "names what more it needs"): A8 at every k (UNTRACED), and one packet of the sequence in K. Nothing else.

*Instances of GC-2 and its class:* LS section 5's model with every step (0, 3π/(2Ω)) (7.4); `route_not_least`'s conjuncts (1) to (4) and `ms41_facts` as the facts that put MS (41)'s packet in the class (7.2, 7.3).

**Whole classes inside K** (each GENERAL; each with C > 0 where it uses d):
- **K-a** (`two_lengths_of_interior`): every packet with a step s₀ where |A(s₀)| < η strictly. The pairing is continuous in the step (`continuous_pairing`: the step inside `least_step_exists`'s proof, stated), so a neighbourhood of s₀ passes, and the step with the same displacement and time part |t₀| + δ/2 passes and is longer. In particular, at every η > 0, every packet with a zero of its pairing.
- **K-b** (`two_lengths_of_unbounded`): every packet whose passing set is not bounded: beside any step there is a longer passing one (d bounds the step in the product norm).
- **K-c** (`two_lengths_of_flat`): every packet whose occupied wave vectors are all orthogonal to one direction u ≠ 0 (wave vectors in a plane, along one line, the class P∥ of SO-INTERVAL, or zero), with a passing step s₀: every s₀ + r·u passes, and some of them are longer.

**Members meeting every route hypothesis, in general.** For every n ≥ 1, every 0 ≤ ω_lo < ω_hi with (ω_lo + ω_hi)nħ/2 ≤ E_cap, every η ∈ [0, 1), any mode measure and any number of modes at each end: every packet of DERIVE-TICK's band family F(ω_lo, ω_hi) with zero wavenumber and action nħ meets A1 (n), A6, CB-INSIDE (zero wave vectors), A8 (TK-2: it passes at 2·arccos(η)/(ω_hi − ω_lo)) and lies in K (K-c, every u). The constant sequence of any such packet is in GC-2's class at every η < 1. MS (41)'s packet is the member n = 1, ω_lo = Ω, ω_hi = 3Ω, two modes (section 7.2). *Witnesses carried in (CHECK-DERIVE-GC, section 8.1):* `w_route` puts this family in Lean, for every n ≥ 1, ħ > 0, 0 ≤ ω_lo < ω_hi, E_cap ≥ (ω_lo + ω_hi)nħ/2, 0 ≤ η ≤ η_max < 1 and C > 0 (the steps (e₀, τ) fail NEAREST, and some configurations meet NEAREST); `w_Ka`, `w_Kb`, `w_Kc` meet the hypotheses of K-a, K-b and K-c.

### 4.3 GC-2 (b): "nothing admissible lies between" does not give NEAREST

LS section 5 (step 6) read `MATH_PASS_v0.1.md` line 82's proposal, "no admissible configuration lies strictly between successive collapse configurations k and k + 1", as a candidate for NEAREST, and `route_not_least`'s conjunct (5) showed one packet on which it holds without NEAREST. The general statement:

1. **The configuration between.** A configuration reached from cfg(k) by a passing step s carries A3's translate of P_k by s. Its pairing is P_k's (`translate_pairing`: A3 keeps every |b_j|, so Q and every share are kept), so its passing steps are P_k's (`pass_translate`). "Nothing admissible lies strictly between" at k is therefore: **NB(k)**: for every s ∈ Pass(P_k, η), step_k − s ∉ Pass(translate(P_k, s), η) = Pass(P_k, η).
2. **The class.** Every packet whose pairing has modulus |cos Θ(s)| with Θ a real function of the step (`Θ` in the Lean) that is additive, Θ(a − b) = Θ(a) − Θ(b). By hand: every packet with half its action at each of two points (k_a, ω_a) ≠ (k_b, ω_b) (any mode measure, any number of modes at each point) has A(s) = e^{iθ_a(s)}(1 + e^{i(θ_b − θ_a)(s)})/2, so |A| = |cos Θ| with Θ(x, t) = ((k_b − k_a)·x − (ω_b − ω_a)t)/2, additive and onto ℝ. Conversely (by hand), for Θ linear and not zero these are all of them: |A(s)|² is the Fourier transform of the difference measure of the shares carried to the points (k_j, ω_j), and cos² Θ = (1 + cos 2L)/2 is that of the measure with half at 0 and a quarter at each of ±v (v the vector of 2L); by the uniqueness of the Fourier transform of a finite measure, the differences of the occupied points lie in {0, ±v}, which allows at most two points (three would give a difference ±2v), each with half the action. So the "two" is produced by the mathematics: the class is exactly the packets with half the action at each of two points. An additive Θ with |cos Θ| = |A| is linear: |A| is continuous, so e^{2iΘ} is a character of M^{3,1} whose real part is continuous, hence it is continuous and equal to e^{iw·s}; 2Θ − w·s is then additive with values in 2πℤ, so it is zero (by hand). So the Lean's class (Θ additive) is this class. *Fix 11: the converse was stated for a linear Θ, the Lean takes an additive one.* In Lean: DERIVE-TICK's band family with zero wavenumber, Θ(x, t) = (ω_hi − ω_lo)t/2 (`family_norm_band` with `pairing_of_k_zero`); and, for one mode at each of the two points with any wave vectors, `duo_norm` (CHECK-DERIVE-GC): ‖A(x, t)‖ = |cos(((k_b − k_a)·x − (ω_b − ω_a)t)/2)|, with GC-2 (b)'s exact threshold on every such packet with ω_a ≠ ω_b (`w_between`). *Fix 10.*
3. **The statement** (`between_of_cos`). On every packet of the class and every 0 ≤ η < 1/2: for every s₂, s ∈ Pass(P, η), s₂ − s ∉ Pass(P, η). *Proof.* With a = cos Θ(s₂), b = cos Θ(s), p, q the sines: |a|, |b| ≤ η; cos Θ(s₂ − s) = ab + pq; |pq| = √((1 − a²)(1 − b²)) ≥ 1 − η²; so |cos Θ(s₂ − s)| ≥ (1 − η²) − η² = 1 − 2η², and 1 − 2η² − η = (1 − 2η)(1 + η) > 0. ∎
4. **The threshold is exact** (`between_iff_of_cos`). When Θ takes every real value: NB holds on P at η ≥ 0 if and only if η < 1/2. At η ≥ 1/2, the steps with Θ = π/3 and Θ = 2π/3 and their difference (Θ = π/3) all have |cos Θ| = 1/2 ≤ η. The number 1/2 is produced by the mathematics (the root of (1 − 2η)(1 + η)). **Confirmed by an independent route** (CHECK-DERIVE-GC section 8, the arcs of the passing phases): with α = arccos η ∈ [π/3, π/2] the passing phases are α ≤ Θ ≤ π − α (mod π); differences of two of them fill [−(π − 2α), π − 2α] (mod π), which meets [α, π − α] exactly when π − 2α ≥ α, that is α ≤ π/3, that is η ≥ cos(π/3) = 1/2. So "nothing admissible between" holds exactly for 0 ≤ η < 1/2 (when Θ is onto ℝ), and at η = 1/2 the steps Θ = π/3, 2π/3 break it. The bound |cos Θ(s₂ − s)| ≥ 1 − 2η² of item 3 is valid (T6) and its root is exactly 1/2 (T1, T2); the 50-digit scans T4 and T5 agree on both sides (`check_gc_numbers.py`, ALL TRUE). In Lean (CHECK-DERIVE-GC), `w_between_not_nearest` meets item 5's hypotheses on every band member at every 0 ≤ η < 1/2.
5. **GC-2 (b)** (`between_not_nearest`). On every sequence of packets of the class, at every 0 ≤ η < 1/2, every configurations stepping by passing steps meet NB at every k, and those with a step longer than some passing step of the packet before fail NEAREST. So NB does not give NEAREST, on a general class. The other reading LS gave, "nearer than", is NEAREST itself.

*Instance of GC-2 (b):* `route_not_least`'s conjunct (5) (7.3), at Θ(x, t) = Ωt and η = 0.

### 4.4 GC-3 (`nearest_consistent`)

For every sequence of packets meeting CB-INSIDE, A1, A6, A7 and A8 at every k, with s, C > 0, and every start c₀: there is cfg with cfg(0) = c₀, SUCC-OPT, every step longer than (1 − η_max)sC/E_cap, NEAREST, and d(step_k) = inf d(Pass(P_k, η)) at every k.

*Proof (a call chain).* `least_step_exists` (C > 0, A8) gives at each k a least passing step σ_k; cfg = `cfgOf c₀ σ`; NEAREST is σ_k's minimality (the definition `Nearest`); `least_step_bound` and `least_step` give the floor and the equality. ∎

**GC-2 and GC-3 together.** On every sequence of GC-2's class that meets the route's hypotheses, some configurations meet them and NEAREST and others meet them and fail it: NEAREST is independent of them there, in general. On the sequences where every passing set has one length, the route's hypotheses give it (4.2). This is LS section 5's "relative to what is on file, the case of msg_1102 holds" in the general case, with the exact place where it holds and where it does not.

*Instance of GC-3:* LS section 5's model with every step (0, π/(2Ω)) (7.4).

**The ALARM (physics item 7), stated as on 2 December, now in general.** The author's msg_1104 reads "So, the AXiom about the minimum step for collapse follows." *His side:* msg_1103, msg_1104 (HINT). *The other side:* 4.1 and 4.2, on mathematics and on the Lean definitions of the route's hypotheses (A3, A4 inside `Pass`, UNTRACED as physics; SUCC-OPT, UNTRACED). No import and no unreviewed law beyond those the route itself uses enters. *What conflicts:* only the word "follows" for "each step is a least step"; the bound his two statements give is a theorem (`least_step_bound`). His label holds NEAREST: "An AXIOM that cannot be proven true or false. It is something that just is" (msg_1102; adopted msg_1107). The author was told this on 2 December and in the SPEC's "For the author"; nothing new is asked.

**The alarm, sharpened by the check (Fix 1; physics item 9: what was claimed, what stands, why).** msg_1104, word for word from the archive (`chris_words_2026-11-12\msg_1104_2026-12-02_both_statements_already_proven_so_the_axiom_follows.txt`; its first line is his own phrase of msg_1103, quoted back): the author (2 December 2026, msg_1104): "granularity provies all the possibilities, and granularity provides the minimum step." and "We're already shown/proven both of those statements. So, the AXiom about the minimum step for collapse follows."
- *What was claimed:* that the axiom about the minimum step for the collapse (NEAREST: each step is a least passing step) follows from the two statements of msg_1103, on every sequence the route admits.
- *What stands:* it follows exactly on the sequences of packets with A8 at every k whose every passing set has one combined length (`nearest_forced_iff`). That class is not empty: W-OUTSIDE-K (4.2) is a whole class of such packets, and it meets A1, A6, A7 and CB-INSIDE; on the constant sequence of any of them the route's hypotheses force NEAREST. On every sequence with A8 at every k and two passing lengths at one k (GC-2's class: K-a, K-b, K-c, the whole band family, MS (41)'s packet among them) NEAREST is independent of the route's hypotheses (GC-2, GC-3), and his label holds it.
- *Why:* `not_nearest_iff` and `nearest_forced_iff` are equivalences, both directions in Lean, and both sides of each are met by whole classes (CHECK-DERIVE-GC section 4); A1, A6, A7 and CB-INSIDE enter neither side, so the route's hypotheses exclude neither class.
- So msg_1104's "follows" is narrowed to exactly that class. This narrows the reach of his word, not any mathematics: no statement of this file is weakened, and the class on which "follows" holds is new (a strengthening of the 2 December alarm, which had no such class). It is told to him, not asked (section 15 item 1).

---

## 5. GC-4: what a bounded region and Planck's constant give

### 5.1 GC-4 (i): every packet; no cap, no floor

For every packet P, every s₀ ∈ Pass(P, η) and every λ > 0 (`no_floor_without_cap`): P_λ (wave vectors and frequencies λ times P's, the same coefficients) has Q(P_λ) = Q, the same shares, E(P_λ) = λE, CB-INSIDE exactly when P has it, s₀/λ ∈ Pass(P_λ, η), and d(s₀/λ) = d(s₀)/λ.

**Class form** (`no_floor_without_cap_class`): for every packet meeting A1 and CB-INSIDE with a passing step, and every ℓ > 0, a packet meeting A1 and CB-INSIDE passes a step shorter than ℓ (λ = (d(s₀) + 1)/ℓ). So A1 (Planck's constant as the action), A3, A4 and CB-INSIDE with no cap give no floor.

*Carrier.* g2 at d = 1, λ_x = λ_t = λ (`granularity-the-grain`, proposed; C10-7): cited, no new proof. In the scratch it is the composition of the copied `scaleTime` (at d = 1) after `scaleSpace` (`scaleBoth`), with `scaleTime_Q`, `scaleTime_E`, `scaleTime_pairing` and `scaleSpace_pairing`; CB-INSIDE by (λω_j)² − C²‖λk_j‖² = λ²(ω_j² − C²‖k_j‖²).

**The energy is what the cap removes** (`short_step_energy`). For every packet with Q, E > 0 and every η: a passing step in time alone with C|t| < ℓ forces E > (1 − η)QC/ℓ (`pure_time`). So every packet with action ħ and a step in time alone shorter than ℓ/C has energy above (1 − η)ħC/ℓ; with a cap the floor returns: (1 − η_max)ħ/E_cap from `pure_time`, never reached, and every pure-time passing step at least (5/4) times it, by `class_floor_strict` (CHECK-DERIVE-TICK), on every Form. *Fix 4: `class_floor_strict` gives "<" for the floor and "≤" for the 5/4 bound.*

*Instances of GC-4 (i):* none SPECIFIC on file; L2 and L3 (CHECK-DERIVE-GRAIN-PREMISE) are g2's other instances. *Witnesses carried in (CHECK-DERIVE-GC):* `w_gc4i` and `w_short_energy` meet the hypotheses of `no_floor_without_cap_class` and `short_step_energy` on the band members, every action, every η ∈ [0, 1].

### 5.2 GC-4 (ii): every Form, on any domain

**Statement** (`bounded_form_no_floor`). For every Form S (every mode a wave vector and a frequency ≥ 0) whose frequencies are unbounded above, every Q > 0, every C > 0, every 0 ≤ η < 1 and every ℓ > 0: there are a packet P of the Form and t with Q(P) = Q, E(P) > 0, (0, t) ∈ Pass(P, η) and d(0, t) = C|t| < ℓ.

*Proof.* Take any mode (k_a, ω_a) of S, then a mode (k_b, ω_b) of S with ω_b > ω_a + 2C·arccos(η)/ℓ (unbounded above); Δ = ω_b − ω_a > 0. The packet with half the action Q at each of the two modes (`duoPacket`) is of the Form, has Q, E = (ω_a + ω_b)Q/2 > 0, and lies in DERIVE-TICK's band family F(ω_a, ω_b) (`duoPacket_facts`), so TK-2 gives |A(0, t)| = η exactly at t = 2·arccos(η)/Δ (`family_attains_band`); and C·t < ℓ because Δ > 2C·arccos(η)/ℓ. A step in time alone touches no wave vector, so CB-INSIDE is not used. ∎

**Exactly** (`form_floor_iff`). For every Form S, every Q > 0 and every 0 ≤ η < 1: there is τ > 0 with τ ≤ |t| for every passing step (0, t) at η of every packet of S with action Q (every mode type in Lean's `Type`, every mode measure; the bounds themselves, `form_top_floor` and `form_energy_bound`, hold for every mode type) (*Fix 12: exactness*) **if and only if** the frequencies of S are bounded above. (⇐) With every frequency of S at most M, TK-1's top form gives |t| ≥ 2·arccos(η)/max(M, 1) (`form_top_floor`; no action floor (A1), no cap and no CB-INSIDE used); in fact 2·arccos(η)/ω_max for the top frequency, attained by half the action at 0 and half at ω_max when S holds both (DERIVE-TICK R2). (⇒) Otherwise `bounded_form_no_floor` gives a step below every τ.

**The energies** (`form_energy_bound`, `form_cap_iff`). Every packet of a Form whose frequencies are at most ω_max has E ≤ ω_max·Q. The packets of S with action Q have one common energy cap if and only if S's frequencies are bounded above (one mode of frequency ω, all the action on it, has E = ωQ).

**The case analysis, for the packets of a Form with action ħ, in time alone** (each case GENERAL; together they cover every Form and every class):
- the class has a cap E_cap (A6): a floor (1 − η_max)ħ/E_cap, never reached, with every pure-time passing step at least (5/4)(1 − η_max)ħ/E_cap (`class_floor_strict`), whatever the Form (*Fix 4*);
- no cap, and the Form has a top frequency ω_max: a floor 2·arccos(η)/ω_max (TK-1), with neither ħ nor a cap used;
- no cap and no top frequency: no floor (GC-4 (ii)), on any domain; every Form on file is in this case when the class has no cap (*Fix 5*, the paragraph "The bounded region." below).

For a step with a displacement a bound on the wave vectors is needed in addition: on a Form whose wave vectors are at most K and frequencies at most ω_max, every passing step has d ≥ arccos(η)/max(K, ω_max/C) (by hand: every phase lies within K‖x‖ + ω_max|t|, and Lemma W, `window`, at m = 0); on a Form with unbounded wave vectors two modes at one frequency pass a step in space below every length (`duo_space_pass`, CHECK-DERIVE-GC). CB-INSIDE is one such bound, ‖k_j‖ ≤ ω_max/C, and the one among the route's hypotheses (GC-1); with it the composition of `ms25_strict` with `form_energy_bound` gives d > (1 − η)C/ω_max (by hand from the two Lean statements). *Fix 3: on a Form, "needed" was wider than the mathematics; GC-1 stays exact for the class of the route, whose wave vectors nothing else bounds (the check's scripts F1, F2).*

**The bounded region.** No statement of 5.1 or 5.2 names a region. A bounded domain enters only through which Form it carries and whether it supplies a cap: (37)'s interval carries a Form with no top frequency, so it gives no floor; and so does every registered free Form on file: each spectrum is discrete and unbounded above (SPEC-DISC; `Mode.factor`: nπ, |k + 1/2|, √(l(l + 2)), n, n√F; DERIVE-ISPEED 4.1 and its 'no Form on file has a top frequency'), so on each of them GC-4 (ii) gives no floor in time without a cap; a top frequency of a class (K-X.13, NOT FIXED) would come from an admission, not from the Form; a domain whose Form has a top frequency gives one without ħ. *Fix 5: a discrete spectrum is not a top frequency.*

*Instance of GC-4 (ii):* MS (37) to (40) (7.5, line by line). *Witnesses carried in (CHECK-DERIVE-GC):* `w_gc4ii_unb` (the Form `S_unb`, zero wave vector and every whole frequency) meets `bounded_form_no_floor` and shows both left sides of `form_floor_iff` and `form_cap_iff` fail; `w_gc4ii_bdd` (the Form `S_bdd`, frequencies in [0, 1]) shows both hold and meets `form_top_floor`. Both directions of each equivalence are met.

---

## 6. The published page's two wider sentences

### 6.1 "A bounded region and Planck's constant alone give no smallest step"

Where it stands: the page's line in `PUB\general-relativity\README.md` (line 51: "It shows what a causal boundary adds and what it does not: a bounded region and Planck's constant alone give no smallest step."); 5.9's title ("Why a boundary and \(h\) alone do not close the proof") and its closing sentence ("This is a counterexample to deriving a uniform phase-separation time from bounded domain size and \(Q=\hbar\) alone."); 6.3 row 3 ("Finite region size alone guarantees a finite common phase-energy cap." "No; equations (37)–(40) exhibit the missing restriction."); Section 8 ("Prove boundary plus \(h\) alone forces a minimum step." "Not valid in the stated mathematical class; the additional energy/phase restrictions are necessary to this route."). Its carrier on the page: one two-mode family on one Form, (37) to (40) (SPEC PS 11: WIDER than its carrier).

**Does GC-4 carry it in general? Yes, at its exact strength, and that strength is stated here.**
- *The sentence as a statement "X does not imply Y"* (a bounded region and Q = ħ do not imply a floor; *Fix 2, carried here by the fixer beyond the check's three places; "floor" is the stronger statement: no positive floor gives no positive least step, and not conversely, CHECK-ADDITIONS-1 `no_floor_no_least`, `floor_without_least`*) *(Fix-A1 22; Lean file `LEAN\patterns_codex2\check_additions_1\CheckAdditions1.lean`)*: carried by a general counterexample class, every Form with no top frequency on any domain (GC-4 (ii), R6), for every η ∈ [0, 1), with or without CB-INSIDE, in time alone and so in d; every registered free Form on file is such a Form (*Fix 5*). GC-4 (i) carries the part "Planck's constant without a cap" for every packet.
- *What holds exactly:* a bounded region and ħ give a positive floor on the step in time (a lower bound over the packets of the class) **exactly when** the region's Form has a top frequency or the class has an energy cap (5.2, the case analysis). Read as "no bounded region with ħ ever gives a floor", the sentence would be wider than the mathematics: a Form with a top frequency gives one, and needs neither ħ nor a cap for it. *Fix 2: `form_floor_iff` carries a lower bound; whether the class's least step is attained depends on which frequencies the Form holds (DERIVE-TICK R2).*
- *6.3 row 3, exactly* (`form_cap_iff`): the packets of a Form with action ħ have one common energy cap exactly when the Form's frequencies are bounded above; (37)'s Form has none, so (37) to (40) is an instance.
- *Section 8's "the additional energy/phase restrictions are necessary to this route", exactly:* one of two restrictions is necessary and each is sufficient for the floor in time: an energy cap on the class (with A1), or a top frequency of the Form; for a step with a displacement a bound on the wave vectors is needed as well; CB-INSIDE is one, the one among the route's hypotheses (GC-1; 5.2). *Fix 3.*

*The release texts* that follow the page's sentences of 6.1 and 6.2 (CHECK-DERIVE-GC section 7; the author's sentences stay as they are; each is for his yes) are carried verbatim in section 16, H-GC6.

### 6.2 The converse of (16)

The page (lines 199 to 203): its sentence after (16) says that B(a) ≤ η implies |A(a)| ≤ η, and then: "The converse need not hold: complex phases may cancel while occupied regions overlap." (with (15) A(a) = ∫ψ̄ψ_a dμ and (16) |A(a)| ≤ ∫|ψ||ψ_a| dμ = B(a); the realization: "suppose the same normalized comparison configurations can be realized as functions ... in a common orthonormal basis and measure"). Its carrier: none general (SPEC PS 8: "the converse: one example (MS (44))", WIDER than its carrier).

**Does GC-4 carry it? No.** GC-4 is about a least step; the converse of (16) is about the literal overlap B against the phase pairing A at one step. It needs its own general statement, given here (card c7, conditional on the rebuilt page keeping the clause).

**What holds exactly:**
1. **(16) itself**, for every realization: |∫ψ̄ψ_a| ≤ ∫|ψ̄ψ_a| = B(a) (the norm of an integral is at most the integral of the norm; Mathlib's `norm_integral_le_integral_norm`).
2. **When the converse holds** (by hand; mathematics; no Lean). For a step a, put f = ψ̄ψ_a ∈ L¹. The implication "|A(a)| ≤ η ⇒ B(a) ≤ η" holds at every threshold η if and only if B(a) = |A(a)| (if B(a) > |A(a)|, every η ∈ [|A(a)|, B(a)) passes a at A4 while B(a) > η; such η < 1 because B(a) ≤ ‖ψ‖‖ψ_a‖ = 1 by Cauchy and Schwarz). And B(a) = |A(a)| if and only if f = e^{iα}|f| almost everywhere for one real α. *Proof.* If f = e^{iα}|f| a.e., |∫f| = ∫|f|. Conversely let |∫f| = ∫|f|. If ∫f = 0 then ∫|f| = 0 and f = 0 a.e. Otherwise put α = arg ∫f; then ∫(|f| − Re(e^{−iα}f)) = ∫|f| − |∫f| = 0 with a nonnegative integrand, so Re(e^{−iα}f) = |f| a.e., and with |e^{−iα}f| = |f| this forces Im(e^{−iα}f) = 0 a.e., that is f = e^{iα}|f| a.e. ∎ So **the converse holds at a step exactly where ψ̄ψ_a has one phase almost everywhere on the set where it is not zero**, and fails at every other step for a whole interval of thresholds.
3. **The general counterexample** (Lean, GENERAL; `disjoint_modes_same_modulus`, `disjoint_modes_overlap_one`, `disjoint_modes_pairing`, `converse_16_fails`). For every packet with finitely many modes (any number N, any shares), every measure space, every mode functions χ_j of unit norm with pairwise disjoint supports (an orthonormal family, so inside (15)'s hypothesis), ψ = Σ_j c_j χ_j with ∫|ψ|² = 1 and ψ_a = Σ_j c_j u_j χ_j with |u_j| = 1 (A3's phases at the step a, u_j = e^{iθ_j(a)}): at every point |ψ_a| = |ψ|; A(a) = ∫ψ̄ψ_a = Σ_j |c_j|² u_j, which for c_j = b_j/√Q is Σ_j p_j e^{iθ_j(a)}, the packet's pairing (in Lean: `finite_link` of CHECK-DERIVE-GC for every packet on a finite mode type; `counting_pairing` for one indexed by ℕ) (*Fix 9: the link was by hand; it is now a Lean statement on the standard axioms*); and B(a) = 1. So **at every threshold η < 1, every passing step of every such packet has |A(a)| ≤ η < 1 = B(a)**: the converse fails on the whole passing set. The occupied regions of ψ and ψ_a coincide while the phases cancel to |A| ≤ η: the page's words, in general. For a countable mode family the same pointwise argument holds (by hand; the Lean is for every finite N).
4. **Instances.** MS (44)'s pair ±k at one frequency, realized on two disjointly supported unit mode functions, has A(π/(2k), 0) = 0 and B = 1 (item 3 at N = 2). In Lean (CHECK-DERIVE-GC): `w_c7` and `w_converse_16`, on the two disjoint unit mode functions `chi2` (`chi2_disj`, `chi2_one`) with coefficients 1/√2 and phases 1 and −1, give A = 0 and B = 1, so the converse fails at that passing step at every η < 1; a test that c7's hypotheses can be met, carrying nothing. Which realization a physical packet has is (15)'s premise, UNTRACED as physics; nothing here chooses one.

*Instance:* item 4 (MS (44)); no SPECIFIC Lean on file.

---

## 7. Each SPECIFIC instance on file, from its general statement, line by line

Each is shown for the scrub (a3, PROOF_GATE point 9). The three Lean statements are proved again in `DeriveGC.lean` with the identical statement, and the three `example`s with `type_of%` check that each instance's type is the original's: `ms26_needs_inside` (`InsideSource.lean` 188), `ms41_facts` and `route_not_least` (`LeastStep.lean` 238, 264). These instance proofs are not cards and carry no result; they show that nothing the SPECIFIC Lean carried is left without a general carrier.

### 7.1 `ms26_needs_inside` is GC-1 (a)'s class form

| `ms26_needs_inside`'s item | GC-1's item | Substitution |
|---|---|---|
| the packet (the sum measure `Measure.count` on `Bool`; b = 1, ω = 1, k_true = 8e₀, k_false = 0) | P^λ, 3.1 item 2 | P := P₁ (b = 1, ω = 1, k_true = e₀, k_false = 0), λ := 8; P₁ meets CB-INSIDE at C = 1, its mode `true` on the boundary (1 − 1·1 = 0; `P₁_facts`) |
| x = (π/8)e₀, t = 0 | (x₀/λ, 0) | x₀ := πe₀: P₁'s phases there are π and 0, its pairing (e^{iπ} + 1)/2 = 0, so (x₀, 0) ∈ Pass(P₁, 0) (`P₁_facts`) |
| 0 < s, 0 < c | the class's constants | s := 2, C := 1 |
| A1: Q = n·s | 3.3 step 2 (Q kept) | Q(P₁) = 2 = 1·2, n := 1 |
| A4: ‖A(x, t)‖ ≤ η | 3.1 item 2 | η := 0 |
| A6: 0 < E ≤ cap | 3.3 step 2 (E kept) | E(P₁) = 2, E_cap := 2 |
| A7: η ≤ η_max < 1 | the class | η_max := 0 |
| ¬ ReadInside c | 3.1 item 3 | ‖x₀‖/λ = π/8 ≤ (1 − 0)·2·1/2 = 1 |
| ‖x‖ + c\|t\| < (1 − η_max)sc/cap | 3.1 item 2 with ℓ := the floor | π/8 < 1 (π/8 = 0.39269908169872415480783042290993786052464617492189, 50 digits shown; `gc_checks.py` C5) |

Lean: `ms26_needs_inside_instance` (from `space_floor_needs_inside_class` at ℓ = 1; its witness takes GC-1's λ = 2π of 3.3 step 6, the original's takes λ = 8 by items 2 and 3: both are substitutions into GC-1).

### 7.2 `ms41_facts` is the band family's member facts

| Conjunct | General statement | Substitution |
|---|---|---|
| MS (41)'s packet | DERIVE-TICK's member `pairPacket Q ω_lo ω_hi` | Q := ħ, ω_lo := Ω, ω_hi := 3Ω; `ms41_eq_pair` is `rfl` |
| Q = ħ | `pairPacket_facts` (TK-2's member lemma `pairPacket_in_family`, here with 0 ≤ Q) | Q := ħ |
| E = 2ħΩ | the same | (Ω + 3Ω)ħ/2 = 2ħΩ |
| ReadInside c | `readInside_of_k_zero` (every packet with zero wave vectors, every C) | k = 0 |

Lean: `ms41_facts_instance`.

### 7.3 `route_not_least` is DERIVE-TICK's TK-2 and TK-4 with GC-2 (b)

| Conjunct | General statement | Substitution |
|---|---|---|
| (1) (0, 3π/(2Ω)) passes at η = 0 | TK-2 (`family_norm_band`) with `pairing_of_k_zero`: \|A(x, t)\| = \|cos((ω_hi − ω_lo)t/2)\| | ω_lo := Ω, ω_hi := 3Ω: \|A(x, t)\| = \|cos(Ωt)\|; cos(3π/2) = 0 |
| (2) (0, π/(2Ω)) passes at η = 0 | TK-2's attainment (`family_attains_band`; DERIVE-TICK R2) | 2·arccos(0)/(3Ω − Ω) = π/(2Ω) |
| (3) it is the least passing step | TK-4 (`time_part_band`): every passing (x, t) has \|t\| ≥ 2·arccos(η)/(ω_hi − ω_lo) | η := 0: \|t\| ≥ π/(2Ω), so d(x, t) ≥ Cπ/(2Ω) = d(0, π/(2Ω)) |
| (4) d(0, 3π/(2Ω)) = 3·d(0, π/(2Ω)) | algebra | — |
| (5) no passing s leaves (0, 3π/(2Ω)) − s passing | GC-2 (b), `between_of_cos` | Θ(x, t) := Ωt (additive), η := 0 < 1/2 |

Lean: `route_not_least_instance`. Conjunct (2)'s zero is exactly DERIVE-TICK's sharp band floor, attained (SPEC PS 12).

### 7.4 LS section 5's two independence models are GC-2 and GC-3

| LS's model | General statement | Substitution |
|---|---|---|
| "Let the collapse take s = (0, 3π/(2Ω))" at every step: the route's hypotheses hold and NEAREST fails | GC-2 (4.1) | P_k := MS (41)'s packet for every k; σ_k := (0, 3π/(2Ω)); c₀ := 0; k₀ := 0; s₁ := (0, π/(2Ω)); A1 with s := ħ, n := 1; A6 with any E_cap ≥ 2ħΩ; A7 with η := η_max := 0; CB-INSIDE, passing and d(s₁) < d(σ₀) from 7.2 and 7.3 |
| "A model with every step (0, π/(2Ω)) satisfies every statement on file and NEAREST" | GC-3 (4.4) | the same P_k, with A8 from 7.3 (2); LS's choice is one of GC-3's (7.3 (3) gives its NEAREST directly) |
| "nothing admissible strictly between" (LS step 5, step 6) | GC-2 (b) (4.3) | 7.3 (5) |

Lean: `independence_models_instance` (both models, every C > 0, every E_cap ≥ 2ħΩ).

### 7.5 MS (37) to (40) are GC-4 (ii)

| The page | GC-4 (ii) | Substitution (`gc_checks.py` C4, sympy, exact) |
|---|---|---|
| (37): χ_n on an interval of length w (the page writes L for this length of its example; it is unrelated to L = 2G𝓜/C², and there is no difference between inside and outside L), ω_n = cnπ/w | a Form with frequencies unbounded above | S := {(k_n, ω_n) : n ≥ 1}; the wave vectors are immaterial in time alone |
| "two modes n and 3n with equal action weights and total packet action Q = ħ" | the packet with half the action at each of two modes of S | (k_a, ω_a) := mode n, (k_b, ω_b) := mode 3n, Q := ħ |
| (38): E_n = (ħ/2)(ω_n + ω_{3n}) = 2nπħc/w | E = (ω_a + ω_b)Q/2 (`duoPacket_facts`) | — |
| (39): A_n(t) = e^{−2iω_n t}cos(ω_n t) | TK-2's family formula at ω_lo = ω_n, ω_hi = 3ω_n | — |
| (40): t_n = π/(2ω_n) = w/(2nc) → 0 | the passing step 2·arccos(η)/Δ at η = 0, Δ = 2ω_n | its combined length C·t_n = w/(2n) is below every ℓ once n > w/(2ℓ) |
| "The positive energy grows without bound." | `short_step_energy`; `form_cap_iff` | E_n > (1 − 0)ħC/ℓ for every passing step shorter than ℓ |

### 7.6 Already general, called (no change)

`common_frequency` (a floor gives no successor; MS (44)'s remark on time translation and the ground doublet are its instances); L2 `no_class_floor_without_action_floor` (the class floor needs A1; held with Theorem 4.4 by `granularity-the-grain`).

---

## 8. The cards (each statement in words and in Lean; the axioms; the holder)

All in `LEAN\patterns_codex2\derive_gc\DeriveGC.lean`, namespace `MinimumScale.MS.GCScratch`, importing `MinimumScale.LeastStep` and `MinimumScale.InsideSource`; compiled with `lake -d LEAN\patterns env lean DeriveGC.lean` (exit 0, no warning). **Every statement's axioms: `propext`, `Classical.choice`, `Quot.sound`** (30 lines in `DeriveGC_compile.log`, none other). *As fixed (FIX-DERIVE-GC; section 17):* the same file, its statements and proofs unchanged, its module docstring and six docstrings of declarations corrected (corrections 7, 8, 9, 11, 12; section I named; and in the module docstring and `P₁`'s, one listed word of the measure's name replaced by "the sum measure `Measure.count`", as this file writes it), with section I added, which carries in byte for byte the checker's `CheckGC_extra.lean` (its 28 witnesses of 8.1 and its `#same_type` command) and `CheckGC_axioms.lean`; 1949 lines, sha256 `6433c931b4d8a0f3a8e5792842cae9ed631735adb02ff49f66d4ec67ccef164b`; compiled as a copy in `LEAN\patterns_codex2\fix_gc\`: exit 0, no warning, no `sorry`, 125 axiom lines, every one `[propext, Classical.choice, Quot.sound]`, and `Expr.equal = true` for each of the three instances against the SPECIFIC statement on file. Pure mathematics: no general relativity and nothing against textbook physics in the statements (CODEX_CLAUDE_DIVISION 4a); their reading as physics carries the labels of section 11. Holder: `collapse-minimum-step` (SPEC 3.5). Section A of the file holds local copies, word for word except that six of them (`scaleTime`, `scaleTime_Q`, `scaleTime_E`, `scaleTime_pairing`, `scaleSpace`, `no_space_floor_without_inside`) leave out the binder `{μ : Measure ι}`, which the file's `variable` line supplies (the statements are the same), of DERIVE-TICK's TK-1 (`pure_time_band`, `pure_time_top`, with Lemma W), TK-2 (`family_pairing_band`, `family_norm_band`, `family_attains_band`), TK-4 (`time_part_band`, `pairing_of_k_zero`), `pairPacket`, and of CHECK-DERIVE-GRAIN-PREMISE's `scaleTime`, `scaleTime_Q`, `scaleTime_E`, `scaleTime_pairing`, `scaleSpace`, L3: copies so the file compiles on its own, each naming its source; not new proofs, not carded here. *Fix 7: exactness (`compare_copies.py` of the check).*

**The cards, restated as fixed.** Each card below keeps its statements; what the fix adds is in its line *As fixed*. N = 4 new general cards (c4, c4b, c6, c7; c6 and c7 conditional), two call chains (c5, GC-4 (i)), S = 0, W = 0, T = 0 (G8, section 10).

- **c4 · NEAREST-IND (GC-2, GC-3; NEW, GENERAL; For Codex at the freeze).**
  - *Words:* 4.1, 4.2, 4.4.
  - *Lean:* `route_hypotheses_not_nearest : cfgOf c0 σ 0 = c0 ∧ (∀ k, cfgOf c0 σ (k + 1) - cfgOf c0 σ k ∈ LeastStep.Pass (Pk k) η) ∧ (∀ k, (1 - ηmax) * s * c / cap < LeastStep.d c (cfgOf c0 σ (k + 1) - cfgOf c0 σ k)) ∧ ¬ LeastStep.Nearest c η (cfgOf c0 σ) Pk` on `hσ`, `hs₁`, `hlt : LeastStep.d c s₁ < LeastStep.d c (σ k₀)`, `hIn`, `hA1`, `hA6`, `hA7`, `hs`, `hc`; `nearest_consistent : ∃ cfg, cfg 0 = c0 ∧ (SUCC-OPT) ∧ (the floor) ∧ LeastStep.Nearest c η cfg Pk ∧ ∀ k, LeastStep.d c (cfg (k + 1) - cfg k) = sInf (LeastStep.d c '' LeastStep.Pass (Pk k) η)` on `hA8 : ∀ k, (LeastStep.Pass (Pk k) η).Nonempty` and the route's hypotheses; `not_nearest_iff`; `nearest_forced_iff` (both on `hA8` alone); the class witnesses `two_lengths_of_interior`, `two_lengths_of_unbounded`, `two_lengths_of_flat`; helpers `cfgOf`, `cfgOf_zero`, `cfgOf_step`, `continuous_pairing`.
  - *Pseudo code:* GC-2: `cfgOf_step`; `least_step_bound`; NEAREST at k₀ by s₁. GC-3: `choose` on `least_step_exists`; `Nearest` by minimality; `least_step_bound`; `least_step`. The class: `not_forall`; a choice of passing steps with s₂ at k₀.
  - *Test:* `independence_models_instance` and `route_not_least_instance` return as substitutions (7.3, 7.4).
  - *G2 notes:* `continuous_pairing` is CHECK-DERIVE-GRAIN-PREMISE's `ovl_continuous` at p = share (`pairing_eq_ovl`), and the step inside `least_step_exists`'s proof: the freeze calls one of them rather than carding it.
  - *As fixed:* the sequence is on one mode measure, as `least_step_bound` takes it, and packets on different mode measures are carried to one by hand (*Fix 8*). Both sides of each equivalence are met by whole classes: two lengths by K-a, K-b, K-c and the band family (`w_route`); one length by W-OUTSIDE-K, by hand (*Fix 1*; its Lean not yet understood, section 9). A8 at every k cannot be dropped (`w_A8_needed`). Witnesses: `pp_pass`, `w_route`, `pkA8`, `one_freq_no_pass`, `w_A8_needed`, `w_Ka`, `w_Kb`, `w_Kc` (8.1).
- **c4b · BETWEEN (GC-2 (b); NEW, GENERAL; needed for the scrub of `route_not_least`'s conjunct (5) and LS step 6).**
  - *Lean:* `translate`, `translate_pairing : (translate P a).pairing x t = P.pairing x t`, `pass_translate`, `between_of_cos : ∀ s₂ ∈ LeastStep.Pass P η, ∀ s ∈ LeastStep.Pass P η, s₂ - s ∉ LeastStep.Pass P η` on `hΘ : ∀ a b, Θ (a - b) = Θ a - Θ b`, `hP : ∀ s, ‖P.pairing s.1 s.2‖ = |Real.cos (Θ s)|`, `0 ≤ η < 1 / 2`; `between_iff_of_cos` (with `Function.Surjective Θ`: the iff with `η < 1 / 2`); `between_not_nearest`.
  - *Test:* `route_not_least_instance`'s conjunct (5).
  - *As fixed:* the additive class of `between_of_cos` is the linear class, by hand (*Fix 11*); the two-point modulus with any wave vectors is in Lean for one mode at each point (`duo_share`, `duo_pairing`, `duo_norm`), with the exact threshold on every such packet with ω_a ≠ ω_b (`w_between`; *Fix 10*); the threshold 1/2 is confirmed by the check's independent route (4.3 item 4). Witnesses: `duo_share`, `duo_pairing`, `duo_norm`, `w_between`, `w_between_not_nearest` (8.1).
- **c5 · `space_floor_needs_inside` (GC-1; a call chain, G2).** *Calls:* L3 and `ms25_strict` (3.3). *Lean:* `space_floor_needs_inside`, `space_floor_needs_inside_class`, and `space_part_needs_inside` (g2's instance at λ_t = 1, d = 1, through `scaleSpace_pairing`; the freeze calls g2 once placed); helper `pairing_zero` (CHECK-DERIVE-GRAIN-PREMISE's `ovl_zero` at p = share). *Test:* `ms26_needs_inside_instance`. *Where:* the controller's, once C10-7 places g2 (SPEC H3). *As fixed:* exact for the class of the route, whose wave vectors nothing else bounds; on a Form, any bound on the wave vectors serves, and CB-INSIDE is the one among the route's hypotheses (5.2; *Fix 3*). The class of (a) is in Lean for every two wave vectors at one frequency (*Fix 10*). Witnesses: `e0`, `norm_e0`, `duo_space_pass`, `w_gc1`, `w_space_part` (8.1).
- **GC-4 (i) (no card; g2's instance; call chain).** *Lean:* `scaleBoth`, `no_floor_without_cap`, `no_floor_without_cap_class`, `short_step_energy`. Held with g2 by `granularity-the-grain` (C10-7); cited here. *As fixed:* with a cap, the floor (1 − η_max)ħ/E_cap is never reached and every pure-time passing step is at least (5/4) times it (*Fix 4*). Witnesses: `w_gc4i`, `w_short_energy` (8.1).
- **c6 · `bounded_form_no_floor` (GC-4 (ii); NEW, GENERAL; conditional on the rebuilt page keeping the bounded-region clause, SPEC c6).** *Lean:* `OfForm`, `duoPacket`, `duoPacket_facts`, `bounded_form_no_floor : ∃ (P : Packet (Measure.count : Measure (Fin 2))) (t : ℝ), (∀ j, (P.k j, P.ω j) ∈ S) ∧ P.Q = Q ∧ 0 < P.E ∧ ((0 : Space), t) ∈ LeastStep.Pass P η ∧ LeastStep.d c ((0 : Space), t) < ℓ` on `hunb : ∀ M : ℝ, ∃ p ∈ S, M < p.2`; `form_top_floor`; `form_floor_iff`; `form_energy_bound`; `form_cap_iff`. *Pseudo code:* the SPEC's ("two modes of equal share; the pairing's modulus |cos(Δω t/2)|; a zero below ℓ/C for Δω large; `pure_time` needs no CB-INSIDE"), with TK-2's attainment at every η in place of the zero. *Test:* MS (37) to (40) (7.5). The two-mode packet is the existential witness of a statement over every Form; `form_floor_iff` quantifies over every packet of the Form (every mode type in Lean's `Type`, every mode measure; the two bounds hold for every mode type, 5.2; *Fix 12*). *As fixed:* no Form on file has a top frequency, so every Form on file is in the class of `bounded_form_no_floor`, and none of them has a floor in time without a cap (5.2; *Fix 5*). *G2 note (Fix 6):* GC-4 (ii) is the general statement of DERIVE-ISPEED 4.1's; one statement can hold both at the freeze (H-GC4). Witnesses: `S_unb`, `S_unb_nonneg`, `S_unb_unb`, `S_bdd`, `S_bdd_nonneg`, `w_gc4ii_unb`, `w_gc4ii_bdd` (8.1).
- **c7 · CONVERSE-16 (NEW, GENERAL; conditional on the rebuilt page keeping the converse clause of (16)).** *Lean:* `disjoint_modes_same_modulus`, `disjoint_modes_overlap_one`, `disjoint_modes_pairing`, `converse_16_fails : η < ∫ X, ‖∑ j, c j * χ j X‖ * ‖∑ j, c j * u j * χ j X‖ ∂ν` on `hdisj`, `hu : ∀ j, ‖u j‖ = 1`, `hnorm`, `η < 1`; and `finite_link : ∑ j, ((‖P.b j / (Real.sqrt P.Q : ℂ)‖ ^ 2 : ℝ) : ℂ) * phasor (P.phase x t j) = P.pairing x t` for every packet on a finite mode type with Q > 0 (CHECK-DERIVE-GC; *Fix 9*). The equality case of 6.2 item 2 is by hand (GAP for its Lean). *As fixed:* the link of the realization to the packet's pairing is in Lean (`finite_link`). Witnesses: `chi2`, `chi2_disj`, `chi2_one`, `w_c7`, `w_converse_16` (8.1).
- **Instance proofs (no card, no result):** `P₁`, `P₁_facts`, `ms26_needs_inside_instance`, `readInside_of_k_zero`, `ms41_eq_pair`, `ms41_facts_instance`, `route_not_least_instance`, `independence_models_instance`, and the three `example`s of section H of the file.

### 8.1 The checker's 28 witnesses, carried in (no card, no result)

Written by the checker in `docs\collapse-minimum-step\reviews\CHECK-DERIVE-GC_work\CheckGC_extra.lean` (sha256 `bf258074e234113d845b51a46668b645df3d4f1de20a2fafc956d5696843225e`; also in `LEAN\patterns_codex2\check_gc\`), namespace `MinimumScale.MS.GCScratch.Check`, and carried byte for byte into section I of the fixed scratch; each on `propext`, `Classical.choice`, `Quot.sound` only (`compile_fix.log`). They show that no hypothesis set is empty; most are families over every value of their constants; they carry no result. Definitions beside them: `e0`, `pkA8`, `S_unb`, `S_bdd`, `chi2`.

| # | Witness | What it shows | Where used |
|---|---|---|---|
| 1 | `norm_e0` | ‖e₀‖ = 1 | helper |
| 2 | `pp_pass` | every band member `pairPacket Q ω_lo ω_hi` (0 ≤ ω_lo < ω_hi, Q > 0) passes (x, 2·arccos(η)/(ω_hi − ω_lo)) at every η ∈ [0, 1] and every displacement x | 4.2 |
| 3 | `w_route` | for every n ≥ 1, ħ > 0, 0 ≤ ω_lo < ω_hi, E_cap ≥ (ω_lo + ω_hi)nħ/2, 0 ≤ η ≤ η_max < 1, C > 0: the constant sequence of `pairPacket (nħ) ω_lo ω_hi` meets every hypothesis of GC-2 and GC-3; the steps (e₀, τ) fail NEAREST, and some configurations meet NEAREST | 4.2, c4 |
| 4 | `one_freq_no_pass` | the packet with both modes at one frequency has no passing step at η = 0 | 4.2 |
| 5 | `w_A8_needed` | on `pkA8 ħ` the right side of `not_nearest_iff` holds and its left side fails: A8 at every k cannot be dropped | 4.2, c4 |
| 6 | `w_Ka` | the band member on [0, 1] is in K-a at η = 1/2 | 4.2 |
| 7 | `w_Kb` | the band member on [0, 1] has an unbounded passing set at η = 0 | 4.2 |
| 8 | `w_Kc` | the band member on [0, 1] is flat along e₀ and in K | 4.2 |
| 9 | `duo_share` | every two-point packet has share 1/2 at each mode | 4.3 |
| 10 | `duo_pairing` | its pairing, for any wave vectors | 4.3 |
| 11 | `duo_norm` | ‖A(x, t)‖ = \|cos(((k_b − k_a)·x − (ω_b − ω_a)t)/2)\| for any wave vectors | 4.3 item 2, c4b |
| 12 | `w_between` | GC-2 (b)'s exact threshold η < 1/2 on every two-point packet with ω_a ≠ ω_b, any wave vectors | 4.3, c4b |
| 13 | `duo_space_pass` | the two-point packet at one frequency, k_a ≠ k_b, passes ((2·arccos(η)/‖k_b − k_a‖²)(k_b − k_a), 0) | 3.3, 5.2, c5 |
| 14 | `w_gc1` | for every Q > 0, ω > 0, k_a ≠ k_b, 0 ≤ η < 1, C > 0 the two-point packet meets every hypothesis of `space_floor_needs_inside_class` (MS (44)'s pair is k_b = −k_a) | 3.3, c5 |
| 15 | `w_gc4i` | `no_floor_without_cap_class`'s hypotheses met on the band members, every action | 5.1 |
| 16 | `S_unb_nonneg` | the Form `S_unb` (zero wave vector, every whole frequency) has frequencies ≥ 0 | 5.2 |
| 17 | `S_unb_unb` | its frequencies are unbounded above | 5.2 |
| 18 | `S_bdd_nonneg` | the Form `S_bdd` (frequencies in [0, 1]) has frequencies ≥ 0 | 5.2 |
| 19 | `w_gc4ii_unb` | `bounded_form_no_floor` met on `S_unb`; both left sides of `form_floor_iff` and `form_cap_iff` fail | 5.2, c6 |
| 20 | `w_gc4ii_bdd` | on `S_bdd` both left sides hold, and `form_top_floor` is met | 5.2, c6 |
| 21 | `w_short_energy` | `short_step_energy` met on the band member on [0, 1] | 5.1 |
| 22 | `finite_link` | for every packet on a finite mode type with Q > 0, Σ_j \|b_j/√Q\|² e^{iθ_j(a)} is the packet's pairing at a | 6.2, c7 |
| 23 | `chi2_disj` | the two mode functions `chi2` have disjoint supports | 6.2 |
| 24 | `chi2_one` | each has unit norm | 6.2 |
| 25 | `w_c7` | with coefficients 1/√2 and phases 1 and −1: A = 0 and B = 1 | 6.2, c7 |
| 26 | `w_between_not_nearest` | `between_not_nearest` met on every band member at every 0 ≤ η < 1/2 | 4.3, c4b |
| 27 | `w_space_part` | `space_part_needs_inside` met on the band members | 3.2, c5 |
| 28 | `w_converse_16` | the converse of (16) fails at that passing step at every η < 1 | 6.2, c7 |

With them, the checker's `#same_type` command (carried in too) gives `Expr.equal = true` and `Expr.eqv = true` for `ms26_needs_inside`, `ms41_facts` and `route_not_least` against their re-proofs of section 7 (`compile_fix.log`). The members with chosen numbers (`pkA8`, `S_unb`, `S_bdd`, `chi2`, and the band member on [0, 1]) are tests that hypotheses can be met; each is listed to the author (G8, section 15).

---

## 9. What is shown and what is not yet shown

**Shown** (each by the Lean of section 8, or by hand where so marked): R1 to R8 as stated in section 1, at the strength stated there; every hypothesis of each is named in its statement.

**Not yet shown** (each exactly; nothing is offered to close it):
- The class W-OUTSIDE-K in Lean (it needs the transform of a measure on a sphere); by hand. *Fix 1: the item it replaces, whether such packets exist, has its answer (4.2).*
- The equality case of (16) (6.2 item 2) in Lean; it is proved by hand here.
- c7 for a countably infinite mode family in Lean; by hand by the same pointwise argument. Its link to the packet's pairing is in Lean for every finite mode type (`finite_link`, *Fix 9*).
- The two-point family's modulus |cos Θ| with any wave vectors is in Lean for one mode at each point (`duo_norm`, `w_between`, CHECK-DERIVE-GC); for any number of modes at each point and any mode measure, by hand. *Fix 10.*
- The floor on d for a step with a displacement on a Form with a top frequency under CB-INSIDE (5.2) as one Lean statement; it is the composition of `ms25_strict` and `form_energy_bound`.
- Which Form a physical bounded domain carries, and whether it has a top frequency: K-X.13 (NOT FIXED); DERIVE-TICK R3 lists the declared domains on file.
- Which realization of (15) a physical packet has: (15)'s premise, UNTRACED as physics.
- A3, A4, A6, A7, A8, CB-INSIDE and SUCC-OPT as physics: UNTRACED (the law list); GC-1 to GC-4 say what each premise supplies, not whether it holds.

**The check's list of what is not yet understood** (CHECK-DERIVE-GC section 10, carried in word for word; it overlaps the list above and adds correction 3's floor):
- W-OUTSIDE-K in Lean (the transform of a measure on a sphere is not in the scratch); by hand here.
- The equality case of (16) in Lean; c7 for an infinite family of modes indexed by ℕ in Lean; the two-point modulus for any number of modes at each point in Lean (each by hand).
- Correction 3's floor d ≥ arccos(η)/max(K, ω_max/C) on a Form as one Lean statement (by hand from `window`).
- Which Form a physical bounded domain carries, and a class's top frequency: K-X.13, NOT FIXED.
- A3, A4, A6, A7, A8, CB-INSIDE, SUCC-OPT as physics: UNTRACED (the law list); GC-1 to GC-4 say what each premise supplies, not whether it holds.

---

## 10. The gate (PROOF_GATE G1 to G10) and the number test

- **G1, claim.** SPEC 3.5 GC-1 to GC-4 and a2; the published page's PS 8 (the converse of (16)) and PS 11 (a bounded region and ħ) as listed in the SPEC's next-release list.
- **G2, not already proved.** Searched: `LeastStep.lean` (whole), `Pairing.lean`, `InsideSource.lean`, `CheckGrain.lean` (L1, L2, L3, the scalings), `DeriveTick.lean` (TK-1 to TK-8), CHECK-DERIVE-TICK's statements by name (`class_floor_strict`, `family_attains_ae`), `StepObs.lean` by its card list; the catalog: "the route hypotheses allow a non least passing step so NEAREST does not follow" (nearest: MSG:1102; OBJ:GRANULARITY:SUCC-OPT; LEAST_STEP_v0.1 line 110), "a bounded domain whose mode frequencies are unbounded gives no least time step" (GRN-20; MSG:996; K-X.13), "phase cancellation pairing zero while occupied supports overlap converse of the overlap bound" (COLLAPSE_DOMAIN_DERIVATION O-iii; MIN-1 sources_found; QVET2 FG-b1), "nothing admissible lies between successive collapse configurations" (GRN-20; LEAST_STEP_v0.1 line 100; MSG:715); `--lean-uses Nearest` and `--lean-uses ReadInside Pass` (0 declarations returned for these names). No general statement of GC-2, GC-2 (b), GC-4 (ii) or the converse of (16) is on file. GC-3, GC-1 and GC-4 (i) are call chains (cited). Copies and the two helpers named in c4 and c5 are cited to their holders. Added to the searches (*Fix 6*): DERIVE-ISPEED 4.1 (line 79, the infimum of τ_a over the waves of a space is 0) and 4.3 (line 84, no class floor without an action floor), both by substitution into TK-2 on the Forms on file; GC-4 (ii) is the general statement of the first, and both are instances of one statement the freeze can hold (H-GC4).
- **G3, general.** Every packet, mode measure, number of modes, sequence, step, threshold, Form, measure space and observer's constants. Numbers that appear: 1/2 (produced by the mathematics: the root of (1 − 2η)(1 + η), exact by `between_iff_of_cos`), π/3 and 2π/3 (the witnesses of that exactness, produced by cos = 1/2), 2 and π/2 = arccos 0 (produced), the two modes of `duoPacket` (the existential witness of a statement over every Form, the least that has a beat; never a carrier); the values in section 7 (8, π/8, Ω, 3Ω, n, 3n, 2, 1) are the SPECIFIC statements' own, shown as instances for the scrub. Every step is exact. One time coordinate and three distance coordinates: the case the author allows; GC-2, GC-3 and c7 do not use the three. *As fixed:* the numbers the fix brings in are the checker's tests (the one member of W-OUTSIDE-K, p₀ = 1/2 with its 50-digit values; `pkA8`'s band [0, 1] and frequency 1; `S_bdd`'s frequencies in [0, 1]; `chi2`'s coefficients 1/√2 and phases 1 and −1), each a member of a general statement, listed under G8; and the mathematics' own (π/3 and 1/2 in the independent route of 4.3 item 4; u₁, the first positive root of tan u = u, in the member's transform).
- **G4, no special place.** No hypothesis or conclusion names a region; L is not used (there is no difference between inside and outside L); "bounded region" is the page's phrase, and GC-4 shows it enters no statement.
- **G5, not one objection.** GC-2 answers the alarm of msg_1104 in the general case, never by one packet.
- **G6, not weaker.** Each SPECIFIC statement is proved again from the general ones with the identical type (section 7), so nothing it showed is lost; GC-2 (b) keeps `route_not_least`'s conjunct (5); c7 replaces one example by a whole class and an exact condition.
- **G7, needed.** c4 carries GC-2 and GC-3 and "GC-2's class written exactly"; c4b carries the scrub of conjunct (5) and of LS step 6; c5 and GC-4 (i) are call chains; c6 is needed only if the rebuilt page keeps the bounded-region clause (SPEC c6); c7 only if it keeps the converse clause of (16).
- **G8, reported.** New general statements: c4 four (`route_hypotheses_not_nearest`, `nearest_consistent`, `not_nearest_iff`, `nearest_forced_iff`) with three class witnesses; c4b four (`translate_pairing`, `between_of_cos`, `between_iff_of_cos`, `between_not_nearest`); c6 six, conditional; c7 four, conditional; call chains c5 and GC-4 (i) (with `space_part_needs_inside` and `short_step_energy` as g2's and `pure_time`'s instances). Specific S = 0; worked examples W = 0; toy calculations T = 0; thought experiments 0. Instance proofs for the scrub: four, with three type checks; they are not cards. *As fixed:* no new card; the checker's 28 witnesses (8.1) are carried in as tests that hypotheses can be met, not cards. Those with chosen numbers (`pkA8`, `S_unb`, `S_bdd`, `chi2`, the band member on [0, 1]) and the one member of W-OUTSIDE-K checked at 50 digits (4.2) are listed to the author (section 15), each a test of a general statement and none a carrier; `w_A8_needed`'s sequence stands for the general class named in 4.2.
- **G9, physics proof.** One short physics derivation per frozen card (T6), For Codex after the freeze.
- **G10, reviewed.** CHECK-GC's brief carries G1 to G9 and asks GENERAL or SPECIFIC for every result cited.

---

## 11. Premise table

| # | Premise | Label | Rests on it |
|---|---|---|---|
| P1 | The packet (A2): modes over a mode measure, ω_j ≥ 0, finite action and first moment | DERIVED per free family (SPEC P3); UNTRACED for an interacting pattern | everything |
| P2 | A3: the candidate is the translate; the pairing | UNTRACED (home X-20, NOT FIXED) | every statement read as one on successors; `translate` |
| P3 | A4: a successor passes when \|A\| ≤ η | UNTRACED | Pass |
| P4 | A1: Q = nħ, n ≥ 1 | DERIVED on the standing-wave axiom through `calibrated_packet`, with K-X.7 UNTRACED and CAL OBSERVED as the anchor | GC-1's class form; GC-2, GC-3; GC-4 (i) class form; GC-4 (ii) at Q = ħ |
| P5 | A6: 0 < E ≤ E_cap | UNTRACED (E_cap NOT FIXED, K-M3.6) | GC-1's class form; GC-2, GC-3; GC-4: its absence is the hypothesis |
| P6 | A7: η ≤ η_max < 1 | UNTRACED (K-M3.5) | GC-1, GC-2, GC-3 |
| P7 | A8: a passing successor exists | UNTRACED | GC-2's class; GC-3 |
| P8 | CB-INSIDE (MS A5) | UNTRACED for a physical packet | GC-2, GC-3, GC-4 (i) as hypotheses; GC-1: its absence |
| P9 | SUCC-OPT | UNTRACED (M-5, X-20 NOT FIXED) | reading cfg as collapse configurations |
| P10 | NEAREST | AXIOM, the author's label (msg_1102, msg_1107; registry 2.2) | the subject of GC-2, GC-3; a premise of none |
| P11 | C, the comparison speed | IMPORT (RP premise 2), relabelled to SA-6 by `units-distance-velocity` a1 | d; CB-INSIDE |
| P12 | A Form; a packet of the Form | DEFINITION (here; the SPEC's "a Form (mode family)", c6; every registered free Form is an instance) | GC-4 (ii) |
| P13 | (37)'s modes on an interval | DEFINITION of the page's example ("solely as a mathematical example") | 7.5 only |
| P14 | (15): a realization on a common orthonormal basis | HYPOTHESIS of the page; UNTRACED as physics | 6.2 |
| P15 | Mode functions of unit norm with disjoint supports | HYPOTHESIS of c7's class | c7 |
| P16 | The Lean on file: `ms25_strict`, `least_step_exists`, `least_step_bound`, `Nearest`, `least_step`, `pure_time`, `action_floor`, `common_frequency`, `counting_pairing` | DERIVED (ROOT-L; public 1.2.0 for the last four) | calls |
| P17 | The copies: TK-1, TK-2, TK-4, `pairPacket` (DERIVE-TICK, checked and fixed); L3 and the scalings (CHECK-DERIVE-GRAIN-PREMISE) | DERIVED (scratch, checked) | calls |
| P18 | g2, the general scaling statement | to freeze (`granularity-the-grain`, C10-7) | GC-1 (b), GC-4 (i) |
| P19 | `class_floor_strict` | DERIVED (CHECK-DERIVE-TICK's scratch) | 5.1, 5.2 (the capped case) |
| P20 | The author's words | HINT | narrative only |
| P21 | Mathlib | mathematics | every Lean statement |

---

## 12. Law list

| Law met | Label | What rests on it | Verdict |
|---|---|---|---|
| A3, A4 | UNTRACED | every statement read as one on successors | on the author's law list (OPL-0055, OPL-0056); as statements about functions of a packet, GC-1 to GC-4 and c7 rest on no law |
| A6, A7, A8 | UNTRACED | the floors; GC-2's class; GC-3 | on the law list (OPL-0058 to OPL-0060) |
| CB-INSIDE | UNTRACED | the space part of every floor | on the law list; GC-1 shows it is needed there and nowhere in time |
| SUCC-OPT | UNTRACED | reading configurations as collapse configurations | on the law list (with M-5, X-20) |
| NEAREST | AXIOM, the author's label | nothing here; GC-2 and GC-3 are about it | the author's (registry 2.2) |
| (15) as physics | UNTRACED (the page's "suppose") | 6.2 read as physics | listed |

**Unreviewed laws, UNTRACED premises and imports, by result:** GC-1: A3, A4 (the passing test), A1, A6, A7 for the class form. GC-2, GC-3: SUCC-OPT, A8, with A1, A6, A7, CB-INSIDE as the hypotheses of `least_step_bound` they speak about. GC-2 (b): A3 (the translate), A4. GC-4: A3, A4, A1 (Q = ħ); A6 named by its absence. c7: (15). C read as C: IMPORT (P11), in d and CB-INSIDE only. No result rests on a law outside this list.

---

## 13. Physics item 8: the premises of general relativity these touch, and where they stop holding

- **P-CONT, the continuum** (a body's successive positions can lie arbitrarily close; SPEC physics item 8; comparison side, IMPORT, never a premise). *What the mathematics shows:* on each observer's own instruments P-CONT stops holding for the collapse configurations of a class with an energy cap (with A1, A3, A4, A6, A7, SUCC-OPT; `least_step_bound`, `class_floor_strict`), and, in time, for those of a Form with a top frequency (TK-1, with A3, A4, SUCC-OPT; no Form on file has one, so on the Forms on file the place is located by a cap: 5.2, *Fix 5*); GC-4 shows that a bounded region and ħ do not by themselves locate where it stops holding, and GC-1 that in space a bound on the wave vectors is needed as well, CB-INSIDE being the one among the route's hypotheses (*Fix 3*). *The burden* is on P-CONT wherever a cap or a top frequency holds, not on this document. *The observation that could decide:* the minimum-scale README's (line 156), "successive collapse configurations of one registered particle, their displacement measured on one observer's registered rulers, compared with the floor for its class"; for CB-INSIDE, `Pairing.lean`'s: "Timing an indexed mode and measuring its wavelength on independently registered rulers tests CB-INSIDE for that mode." Neither has data on file.
- **GR2′, ω² ≥ C²‖k‖² for every mode as every local observer reads it** (general relativity's local clause, as `Pairing.lean` 151 to 156 states it): not used. GC-1 shows that the space part of the floor needs CB-INSIDE for the packet's own modes as each observer reads them on its own instruments; CB-INSIDE is an UNTRACED premise of this theory, not GR2′ imported.
- **NEAREST, GC-2 (b), c7:** no premise of general relativity speaks of which passing step is taken, of steps between configurations, or of the phase pairing against the literal overlap; none is touched.
- Agreement with general relativity is never a result here, and none is claimed.

**Exactly where this goes against established physics (bridge first).** E3 of the SPEC (the quantum speed limits of Mandelstam and Tamm, and of Margolus and Levitin; IMPORT, comparison only). *Bridge:* a least time of the form ħ over an energy, or π over a band of frequencies. *Extension:* on the packets of a Form, a floor in time exactly when the Form has a top frequency or the class has a cap (5.2), derived from the mode-sum pairing with no Hamiltonian, on each observer's own clock; without both, no floor, on any domain. *Decides:* a7 (SPEC). E5 (standard quantum theory: no least displacement between successive configurations): *extension* 3.1 of the SPEC on its premises; GC-4 says exactly which premise is needed for a floor; *decides:* a7's first observation.

---

## 14. No watering down (physics item 9), the alarm, and the strength of each statement

- Nothing here is weaker than a carrier on file: each SPECIFIC statement is re-proved with its identical type from the general ones (section 7).
- Strengthenings over the SPEC's wording, kept: GC-2 is an exact equivalence (the SPEC asked for a sufficient class); GC-2 needs two passing lengths at one k only, with A8 at every k (the SPEC's "each with two passing steps of different combined length" is more than needed, and its statement did not name A8: listed for the controller, H-GC2); GC-1 (b) widens L3 to every time; GC-4 (ii) is an exact equivalence, at every η ∈ [0, 1), not only at a zero; 6.3 row 3 is an exact equivalence (`form_cap_iff`).
- Where the page's words are wider than the mathematics (listed, not changed): "a bounded region and Planck's constant alone give no smallest step", read as "never", is wider than GC-4: a Form with a top frequency gives a floor (6.1). Read as "do not imply", it is carried in general.
- The alarm on msg_1104 (4.4) stands as told on 2 December, now in general; the author's label holds NEAREST.
- *As fixed (FIX-DERIVE-GC; told, each with what was claimed, what stands and why, at its place):* msg_1104's "follows" is narrowed to exactly the sequences whose every passing set has one combined length, a class now shown to exist (4.4, *Fix 1*); "least step" became "floor" where the carrier gives a lower bound (R7, 6.1, section 15; *Fix 2*); "CB-INSIDE is needed in space" became "a bound on the wave vectors is needed", on a Form (5.2, 6.1, section 13; *Fix 3*); "never reached" moved from the 5/4 bound to the floor (5.1, 5.2; *Fix 4*); "any mode measures" became one mode measure for the sequence, with the by-hand carriage of different measures to one (4.1, 4.2; *Fix 8*); "every mode type" became every mode type in Lean's `Type` (5.2, c6; *Fix 12*). No mathematical result is weakened: each change makes a sentence say exactly what its carrier carries, and corrections 1, 5, 9, 10 and 11 add results.

---

## 15. For the author

**(b): none.** No question is new.

**Told, nothing asked.**
1. NEAREST against the route's hypotheses, in the general case: they force each step to be a least one exactly on the sequences of packets whose every passing step has one length; on every sequence with two passing lengths somewhere (MS (41)'s is one) NEAREST is independent of them (GC-2, GC-3; 4.2), and on the sequences whose every passing set has one combined length, which exist, they do force it (*Fix 1*). So your "So, the AXiom about the minimum step for collapse follows." (msg_1104) holds exactly on that class (4.4). Your label holds it: the author (2 December 2026, msg_1102): "If we can't prove it, we will just have to label it as "An AXIOM that cannot be proven true or false. It is something that just is". Either way, it's one of our fundamental axioms."
2. Your page's "a bounded region and Planck's constant alone give no smallest step" holds in general for every region whose waves have no top frequency; a region whose waves have a top frequency gives a positive floor on the step in time without ħ and without a cap (6.1); no Form on file has a top frequency (*Fix 2*, *Fix 5*). Your text is not changed; the sentence is listed with this strength for the next release.
3. Your page's "The converse need not hold: complex phases may cancel while occupied regions overlap." now has a general carrier: it holds at a step exactly where the product of the two configurations has one phase, and it fails at every passing step of every packet whose modes sit on separate regions (6.2). Your text is not changed.

**Specific cases.** None new. The instance proofs of section 7 show that `ms26_needs_inside`, `ms41_facts`, `route_not_least` and LS's two models (all flagged SPECIFIC in `object-granularity` 3.5's gate) are substitutions into general statements, so the scrub (a3) can replace them as your msg_1198 asks. *As fixed (G8):* the check's witnesses with chosen numbers (`pkA8`, `S_unb`, `S_bdd`, `chi2`, the band member on [0, 1]) and the one member of W-OUTSIDE-K checked at 50 digits are tests that hypotheses can be met, listed here as point 5a asks; they carry nothing.

**Release texts (for your yes).** Five texts of the check follow your page's sentences and change none of them; they are carried word for word in section 16 (H-GC6) for the next-release list.

---

## 16. For the controller

- **H-GC1, the freeze (T3) after CHECK-GC:** rows for c4, c4b (new, general), c6 and c7 (conditional), c5 and GC-4 (i) (call chains of L3, g2 and `ms25_strict`), each with the Lean statement of `DeriveGC.lean`.
- **H-GC2, SPEC 3.5's GC-2 wording:** "for every sequence of packets ... each with two passing steps of different combined length" could read "with A8 at every k and two passing steps of different combined length at one k", and the class is then exact (4.2). Listed, not applied.
- **H-GC3, the SPEC's list (c):** c7 (CONVERSE-16, conditional) is new; c4b (BETWEEN) is new under c4. The SPEC's PS 8 row ("the converse: one example (MS (44))") and PS 11 row can name 6.2 and 6.1 as their general carriers once frozen.
- **H-GC4, G2 duplicates to resolve at the freeze:** `continuous_pairing` = `ovl_continuous` at p = share and the step inside `least_step_exists`; `pairing_zero` = `ovl_zero` at p = share; `scaleSpace_pairing` and `no_floor_without_cap` = g2's instances; `pairPacket_facts` = DERIVE-TICK's `pairPacket_in_family` with 0 ≤ Q. None is to be frozen as a statement of its own here. GC-4 (ii) is the general statement of ISPEED 4.1's; one statement can hold both at the freeze: for every Form with frequencies unbounded above and every δ > 0 there are two of its modes such that, for every Q > 0, the packet with half of Q at each passes a step in time alone below δ, with E = (ω_a + ω_b)Q/2; `bounded_form_no_floor` (Q fixed first) and ISPEED 4.3 (E fixed by choosing Q after the modes) are its instances. *Fix 6: G2.*
- **H-GC5, the scrub (a3):** the references to replace, as found while reading (not a full search): `LeastStep.lean`'s docstrings of `route_not_least`, `least_step_bound` ("It does not say that a step is a least step: `route_not_least`") and `Nearest` ("It is independent of the route's hypotheses (`route_not_least`, ...)"); `InsideSource.lean`'s Finding paragraph (`ms26_needs_inside`); `object-granularity` 3.5's gate line; LS section 5 (steps 5 and 6); the published page's (41) to (43) and (37) to (40) as worked examples (they stay on version 1.0, SPEC d3). The instance proofs of section 7 are the replacement's evidence.
- **H-GC6, the release texts for the next-release list** (CHECK-DERIVE-GC section 7, carried verbatim; the author's sentences stay as they are; each text follows his sentence, is listed for him, and is not applied):
  1. After README line 51's "a bounded region and Planck's constant alone give no smallest step." (and after the page's line 15, "A causal boundary and Planck's constant alone do not establish those conditions."): "Exactly: the packets of a Form with action ħ have a positive lower bound on their step in time if and only if the Form's frequencies are bounded above, and no Form on file has frequencies bounded above; a Form whose frequencies are at most ω_max gives the bound 2·arccos(η)/ω_max without ħ and without a cap, and an energy cap on the class gives (1 − η_max)ħ/E_cap on every Form."
  2. After 5.9's "This is a counterexample to deriving a uniform phase-separation time from bounded domain size and \(Q=\hbar\) alone.": "It is one member of a general counterexample: on every Form whose frequencies are unbounded above, on any domain and at every threshold η in [0, 1), two of its modes with half of the action ħ at each pass a step in time alone shorter than any given length, and the read-inside premise is not used."
  3. 6.3 row 3, in place of its result cell "No; equations (37)–(40) exhibit the missing restriction." (listed for his yes): "No. The packets of a Form with action ħ have one common energy cap if and only if the Form's frequencies are bounded above; equations (37)–(40) are one instance."
  4. Section 8, in place of the status cell "Not valid in the stated mathematical class; the additional energy/phase restrictions are necessary to this route." (listed for his yes): "Not valid in the stated mathematical class. For the step in time an energy cap on the class (with the action floor) or a top frequency of the Form is needed, and each suffices; for a step with a displacement a bound on the wave vectors is needed as well, and the read-inside premise is one."
  5. After 5.2's "The converse need not hold: complex phases may cancel while occupied regions overlap.": "Exactly: at a step \(a\) the converse holds at every threshold if and only if \(\overline\psi\,\psi_a\) has one phase almost everywhere where it is not zero. On every realization whose mode functions have pairwise disjoint supports, \(B(a)=1\) at every step, so at every threshold \(\eta<1\) the converse fails at every passing step."

## For Codex

1. The Lean of c4, c4b, c6 and, if kept, c7 from the frozen statements (pure mathematics; the scratch proofs compile and may be copied); the equality case of (16) (6.2 item 2) and c7 for a countable family; the two-point family's modulus for any number of modes at each point (4.3 item 2; one mode at each point is in Lean, `duo_norm`, *Fix 10*); W-OUTSIDE-K (4.2) and correction 3's floor on a Form (5.2) as Lean statements; the checker's witnesses of 8.1 may be copied.
2. Their physics derivations (T6), one per frozen card.

---

## 17. Scripts and checks

- `scripts_gc\DeriveGC.lean` (copy of the scratch; sha256 above), `scripts_gc\DeriveGC_compile.log` (30 lines, each `[propext, Classical.choice, Quot.sound]`).
- *As fixed (FIX-DERIVE-GC):* `scripts_gc\DeriveGC.lean` and the scratch `LEAN\patterns_codex2\derive_gc\DeriveGC.lean` are the fixed file (1949 lines, sha256 `6433c931b4d8a0f3a8e5792842cae9ed631735adb02ff49f66d4ec67ccef164b`; section 8); built by `reviews\FIX-DERIVE-GC_work\build_fixed_lean.py` from the scratch with its docstrings corrected and the checker's two files appended byte for byte; compiled as the copy `LEAN\patterns_codex2\fix_gc\DeriveGC_fix_copy.lean` with `lake -d LEAN\patterns env lean DeriveGC_fix_copy.lean`, run in that folder: exit 0, no warning, no error, no `sorry`, 125 axiom lines, each `[propext, Classical.choice, Quot.sound]`, the three `SAME_TYPE` lines `Expr.equal = true` (`compile_fix.log`, sha256 `a6121d0770652d8f8783052738b77b4266677cc8e1bd49dc1322a98fb2e79415`, copied as `scripts_gc\DeriveGC_compile.log` and as `derive_gc\compile.log`). Before the fix: `DeriveGC.lean.before_fix`, `DeriveGC_compile.log.before_fix` and `compile.log.before_fix` beside their files. `gc_checks.py` is unchanged; the check's numbers are in its `check_gc_numbers.py` and output (T1 to T6, S1 to S8, F1, F2 and the rest: ALL TRUE). The confirmation of the fix: `reviews\FIX-DERIVE-GC_work\verify_fix.py` and its output.
- `scripts_gc\gc_checks.py` (sha256 `76af9f0bb3b75dbc5d3788c2fad5d3462b41fe821086453cfe3fd6af811331fa`), output `gc_checks_output.txt` (sha256 `a6936ae7cad8bc52da3c6d2733de4e30dd10e9cb5816e79e48621002ca42b72e`): C1 the factorization of 1 − 2η² − η; C2 the exactness witnesses π/3, 2π/3; C3 20 000 sampled pairs for `between_of_cos`; C4a to C4c MS (38) to (40) as GC-4 (ii)'s substitution (sympy, exact); C5a to C5d `ms26_needs_inside`'s numbers (π/8 to 50 digits); C6a to C6d `route_not_least`'s; C7, C8 the passing time 2·arccos(η)/Δ at 50 digits; C9 500 random packets on disjoint mode functions, B = 1 ≥ |A|. Every line True; "ALL TRUE". They carry nothing.

**File checks** (04:27 PST, by `date`). `GR\project\tools\check_words.py`: 0 in our own sentences (4 in Lean names, each `Measure.count`, one of them in this paragraph). `check_numbers.py`: APPROX 0; CHOICE 4, each the phrase naming the class of GC-2 (b), which 4.3 item 2 shows is produced exactly by the mathematics; VALUE 13, each a substitution into g2 or L3, an instance value of section 7, the formula of the passing time, or a version label of LEAST_STEP; none a chosen case. `check_L.py`: every REGION mention of L stands beside the statement that there is no difference between inside and outside L (none apart from it); the FORMULA mentions are the folder name ROOT-L; the OTHER mentions are L¹ (the integrable functions), the page's length in (37) (written w here) and G4's line. Every quotation of the author (six, two of them repeated in part in 4.4 and section 15) found word for word in the archives (msg_1102, msg_1103, msg_1104, msg_1107; msg_1198, whose archive breaks the line before its second "(c)"; PROOF_GATE's quotation of 3 December, 09:51), by a script run in the session. About 11 700 words (`wc -w`). Finished 04:28 PST (by `date`).

**File checks after the fix** (FIX-DERIVE-GC, 05:17 PST, by `date`). `check_words.py`: 0 in our own sentences (5 in Lean names, each `Measure.count`). `check_L.py`: REGION 5, each beside the statement that there is no difference between inside and outside L; FORMULA 6 (the folder name ROOT-L and L = 2G𝓜/C² beside (37)'s w); OTHER 4. `check_quotations.py`: it lists stretches between quotation marks that are our own words (pairs it misreads around nested quotation marks, the release texts and the page's sentences), of the same kind as those it listed before the fix; every quotation of the author is exact by the explicit check of `verify_fix.py` (Q). About 17 500 words (`wc -w`).

---

## 18. Unfounded objections, each with the place that answers it (the standing addition)

1. "GC-2 shows that the collapse does not take the least step." 4.4: GC-2 says the route's hypotheses do not give NEAREST; GC-3 shows they allow it; NEAREST is the author's AXIOM (msg_1102, msg_1107). Nothing here is about how the collapse selects (msg_955).
2. "NEAREST follows once Granularity provides all the possibilities and the least step." 4.2: it follows exactly on sequences whose every passing set has one combined length; on GC-2's class it does not.
3. "The counterexample is one packet, MS (41)." 4.2: the class is written exactly, with three whole classes inside K and the whole band family meeting every route hypothesis; MS (41) is one member (7.2 to 7.4).
4. "GC-2's configurations are not physical collapse configurations." 4.1: GC-2 is about the route's hypotheses as `least_step_bound` takes them; whatever excludes those configurations is a further premise, which is what NEAREST is (section 9).
5. "Nothing admissible between successive configurations gives NEAREST." 4.3: on every packet with |A| = |cos Θ| at every η < 1/2 it holds without NEAREST; the threshold is exact.
6. "The configuration between has a different packet, so its passing steps differ." 4.3 item 1: A3's translate has the same pairing (`translate_pairing`).
7. "A bounded region with ħ always gives a floor", or "never does." 5.2: exactly when the Form has a top frequency or the class a cap.
8. "GC-1 shows the space floor is false." 3.1: GC-1 shows CB-INSIDE is needed; with it `ms25_strict` holds.
9. "CB-INSIDE is general relativity's local clause imported." Section 13: GR2′ is not used; CB-INSIDE is an UNTRACED premise of the packet.
10. "The converse of (16) holds for physical packets." 6.2: it holds at a step exactly where ψ̄ψ_a has one phase; on disjoint mode functions it fails at every passing step; which realization is physical is (15)'s premise.
11. "The scaled packets have energy without bound, so they show nothing." 5.1: GC-4 is the class without a cap, and `short_step_energy` shows the energy must grow; with a cap the floor returns.
12. "Two-mode packets are a chosen case." 5.2: the statement is over every Form; the two-mode packet is the existential witness; `form_floor_iff` quantifies over every packet of the Form.
13. "The threshold 1/2 is a chosen number." 4.3 item 4: the mathematics produces it and `between_iff_of_cos` makes it exact.
14. "The instance proofs make the SPECIFIC Lean general." Section 7: they show it is an instance; the scrub then replaces every reference (PROOF_GATE point 9).
15. "The local copies are new proofs." Section 8: copies, each naming its source, cited and not carded.
16. "η = 0 is special." Every general statement holds for every η in its range; η = 0 enters only the instances on file.
17. "The bounded region is a special place, so GC-4 fails the gate." G4: no statement names a region; the region enters only through its Form and its cap.

*Added by the check (CHECK-DERIVE-GC correction 13; Fix 13):*

18. "On some packets the route's hypotheses force NEAREST, so 'follows' holds in general." 4.2 with correction 1: exactly on the sequences whose every passing set has one combined length.
19. "A Form with a top frequency gives a floor on every step." 5.2 with correction 3: in time; with a displacement, a bound on the wave vectors as well.
20. "The Forms on file have a top frequency because their spectra are discrete." 5.2 with correction 5: discrete and unbounded above.
21. "CB-INSIDE is necessary for every floor in space." Correction 3: any bound on the wave vectors serves; CB-INSIDE is the one among the route's hypotheses.

---

## 19. The fix (FIX-DERIVE-GC): each correction of CHECK-DERIVE-GC and where it stands

Every correction is applied in the checker's words, with a short note ‘*Fix N*’ at its place (N the check's number).

| Fix | What changed | Places in this file |
|---|---|---|
| 1 | Packets with A8 whose every passing step has one combined length exist (W-OUTSIDE-K); on them the route's hypotheses force NEAREST; msg_1104's "follows" is carried exactly on that class; A8 at every k cannot be dropped (`w_A8_needed`) | R2; 4.2 (last paragraph and "A8 at every k cannot be dropped"); 4.4 (the alarm, sharpened); section 9 first item; section 14; section 15 item 1; c4 |
| 2 | "least step" became "floor" (a lower bound over the packets of the class) | R7; 6.1 first and second bullets; section 14; section 15 item 2 |
| 3 | In space the bound needed is on the wave vectors; CB-INSIDE is one, the one among the route's hypotheses | 5.2 ("For a step with a displacement"); 6.1 fourth bullet; section 13 (P-CONT); section 14; c5 |
| 4 | `class_floor_strict`: the floor is never reached; every pure-time passing step is at least 5/4 times it | 5.1; 5.2 first case; GC-4 (i) card; section 14 |
| 5 | No Form on file has a top frequency; on every Form on file GC-4 (ii) gives no floor in time without a cap | R6; 5.2 ("The bounded region."); 6.1 first bullet; section 13; section 15 item 2; c6 |
| 6 | G2: DERIVE-ISPEED 4.1 and 4.3 added to the searches; one statement can hold both at the freeze | section 10 (G2); section 16 (H-GC4); c6 |
| 7 | The copies of section A: word for word except six that leave out the binder `{μ : Measure ι}` | section 8; the Lean's module docstring |
| 8 | One mode measure for the whole sequence; packets on different measures carried to one by hand | 4.1; 4.2; c4; section 14; the Lean docstring of `route_hypotheses_not_nearest` |
| 9 | The link of c7's realization to the packet's pairing is in Lean (`finite_link`) | 6.2 item 3; c7; section 9; the Lean docstring of `disjoint_modes_pairing` |
| 10 | The two-point modulus with any wave vectors in Lean for one mode at each point; GC-1's class in Lean | 3.3 ("Non-empty in general"); 4.3 item 2; section 9 fourth item; c4b; c5; For Codex 1 |
| 11 | An additive Θ with \|cos Θ\| = \|A\| is linear, so the Lean's class is the linear class | 4.3 item 2; c4b; the Lean docstring of `between_of_cos` |
| 12 | "every mode type" is every mode type in Lean's `Type`; the bounds hold for every mode type | 5.2 (`form_floor_iff`); c6; section 14; the Lean docstrings of `form_floor_iff` and `form_cap_iff` |
| 13 | Four objections added | section 18, items 18 to 21 |

**The brief's further items, each applied:** the threshold η < 1/2 confirmed by the check's independent route, cited (R3; 4.3 item 4); msg_1104 quoted word for word from the archive, with what was claimed, what stands and why (4.4); the checker's 28 witnesses carried in, by name and file (8.1, and each card's line *As fixed*), and into the scratch Lean's section I; the cards restated (section 8); the check's list of what is not yet understood (section 9) and its four objections (section 18); the five release texts verbatim (section 16, H-GC6).
