# DRAFT_REPLY · General batch 3 (HAND, MIX, INERTIA), Lean first

**Written by** DRAFT-BATCH-3-CLAUDE, a Claude agent running Codex's task word for word (Codex is out of usage until 10 December; the author's word, 28 November 2026, msg_776: "If we run out of codex, we can use Claude agents to run the prompts until usage hits 90%"). **Time** (by `date`): Saturday 5 December 2026, 23:23 PST. **Unchecked:** a different Claude agent checks this draft.

**This edition** (FIX-DRAFTS-6, a Claude agent; Sunday 6 December 2026, by `date`) carries the corrections of CHECK-DRAFT-GENERAL-BATCH-3 (D1 to D13), in the checker's words. It changes no proved statement except one binder's name (`hP6det` in C3, D3's label) and adds six declarations:
- HAND C5 (i) at its whole class, `boosted_norm_eigen` (every bounded `N`, every real λ: neither `N² = 1` nor λ = ±1), with `eigen_exp` and `boosted_norm_first_form_iff_unit` (C5 (i) as first written holds exactly on unit eigenvectors): the checker's K1b, K1, K1c, a strengthening;
- MIX c1's EQP4 test in the card's own form, `Modes.eqp4_rate_zero` and `Modes.eqp4_circulation_kept`: the checker's K4, K4b;
- one named GAP, `wu_abstract_multiplet`: HAND C9 on the abstract J multiplet, the step the first draft used and did not formalize (D8). It is a true statement Mathlib lacks; it is `sorry`, and no theorem uses it.

The first draft is backed up beside this file as `GeneralBatch3.lean.before_fix6` (SHA-256 `59e1055c3f46e6a05983edce82ec977f30d8cdf8e525d2a0c98676f46b715345`), and the first reply as `DRAFT_REPLY.md.before_fix6`.

**The file:** `T\docs\general-batch-3\codex_draft\GeneralBatch3.lean` (2,774 lines, 113 theorems and lemmas, SHA-256 `aaaa95e0072687d5dd6fcbb503336aa870ee83da2cc804b122c7694abb0b596c`); it is also in full in section 6. The working copy, the Peano scratch file and the parts dropped from Codex's partial file are in `LEAN\patterns_codex2\batch3_claude\`; this edition's compiled copy is `LEAN\patterns_codex2\fix_drafts_6\GeneralBatch3.lean`.

**How it was checked:** `lake env lean batch3_claude/GeneralBatch3.lean`, run from `LEAN\patterns_codex2\`, where `ParticlePatterns.Handedness`, `Patterns.Analysis.{Spectra,Electric,Flavour}` and `Patterns.Finite.Algebra` are built. There was no `lake build` and only one Lean process ran at a time. Exit 0. The output is the 107 `#print axioms` lines only: no error, no warning, no `sorry`. Every theorem depends on `[propext, Classical.choice, Quot.sound]` and nothing else. This edition was compiled the same way, as `lake env lean fix_drafts_6/GeneralBatch3.lean` (Sunday 6 December 2026, 00:07:36 to 00:08:01 PST): exit 0; the output is the 113 axiom lines and one warning, ``declaration uses `sorry` ``, at the GAP. 112 theorems depend on `[propext, Classical.choice, Quot.sound]` only; the GAP `wu_abstract_multiplet` depends on those and `sorryAx`.

**Read:** the task, `MESSAGE.md` (the common block and the three specifications), Codex's partial file, and the Lean roots in `patterns_codex2`: the statements of `Handedness.lean`, `Targets.lean` (T2, T4), `AntiParityDecide.lean` (`phaseFactor`), `Spectra.lean` (`profile_overlap`, `profiles_orthogonal`), `Electric.lean` (`modeEnergy`, `modeJ`, `oscillator_invariants`), `Flavour.lean` (`two_mode_circulation_conserved`), `Finite/Algebra.lean` (`doublet_vector_square`), and Mathlib's ODE, smooth-approximation and Arzelà–Ascoli files. No other folder was read.

---

## 1. GAPs and STOPs

- **GAP: one, named, `wu_abstract_multiplet` (this edition; item 2 below). STOP: none.** Codex's file had one GAP, `local_peano` (MIX c1). It needed Peano's local existence theorem, which Mathlib does not hold: Mathlib has only Picard–Lindelöf, and a C¹ generator gives a field that is only continuous. The GAP is now closed. `Peano.peano_exists` proves Peano's theorem for every finite-dimensional real normed space, in five steps:
  1. truncate the field to a bounded continuous field that equals it on a cylinder;
  2. approximate that uniformly by C¹ fields (`Continuous.exists_contDiff_approx`);
  3. solve each approximation by Picard–Lindelöf on one common window;
  4. take a uniformly convergent subsequence (`BoundedContinuousFunction.arzela_ascoli`);
  5. pass to the limit in the integral equation by dominated convergence.

  It is pure mathematics with standard axioms only. c1 is proved unconditionally.
- **One statement false as written (HAND C5 (i)), proved false and replaced by its true form.** As first written, C5 (i) says `‖exp(sηN/2)u_λ‖² = e^{sλη}` for every `u_λ` with `N u_λ = λ u_λ`. This is false: `u_λ = 0` satisfies the eigen-equation and gives 0. More widely: on the λ eigenspace the statement as first written holds exactly when ‖u_λ‖ = 1 (K1c), so every non-unit eigenvector is a counterexample. The proved form, with ‖u_λ‖², holds for every u_λ in the eigenspace; it needs neither `N² = 1` nor `λ = ±1` (K1b). This edition states K1b as `boosted_norm_eigen`, C5 (i) at its whole class, and K1c as `boosted_norm_first_form_iff_unit`. `boosted_norm_false_at_zero` proves the false case. The proved form is `‖exp(sηN/2)u_λ‖² = e^{sλη}‖u_λ‖²`, which gives exactly `e^{sλη}` on unit eigenvectors, and that is the case the shares use. This corrects the In list, not the physics.
- **Three statements rest on a named input or on a mathematical identification. They are listed here so the checker sees them. None weakens a result.**
  1. **MIX c6, the row for the colour contrast `Z_C`.** Its row ("conjugated by `S`, kept by the exchange") is proved from two named inputs:
     - `hP09`: `Z_C` is given by its two real quadratures, each symmetric in its inputs;
     - `hAS`: the partner operation keeps the even quadrature and reverses the odd one.

     The Z_C clauses of `hP09` and the last two clauses of `hAS` are the consequences of Z_C's definition on file (MX, 'Colour': Z_C = (\|d₊\|² + \|d₋\|²) + i(\|d₊\|² − \|d₋\|²), d_± the two directions' contributions to the pairing; DEFINITION), derived in the checker's K3; the one premise left is MX's own, the use of this contrast as a transition quadrature (UNTRACED, 'an assumption of the example'). The other four rows are proved from their definitions (`B_Q`, `D_C`, `c†d`, the timing comparison).
  2. **HAND C9: the J multiplet of `J_f ⊗ 1` is realized as the slot-symmetric states of `2J` doublets.** In this realization `J_f` sits on the `2J − 2` other slots and the lepton triplet on `{e, l}`. Identifying an abstract J multiplet with this realization is standard mathematics (the symmetric power of `2J` doublets is the spin-J multiplet, and it is the stretched part of `J_f ⊗ 1`). EMPTY DERIVATION (mathematics, not formalized): that the J multiplet of J_f ⊗ 1, with the operators J_f and T, is this realization (the stretched multiplet has multiplicity one and is Sym^{2J}). The card's statement on the abstract multiplet rests on it; everything stated on the realization is proved.

     **This edition makes it a named GAP**, because it is a true statement Mathlib lacks (Mathlib has no Casimir operator, no projection theorem and no decomposition of spin multiplets). `wu_abstract_multiplet` states the card on the abstract multiplet: for every real `J ≥ 1`, every finite-dimensional complex triple `F` (`J_f = J − 1`) and `T` (spin 1) with the brackets `[X₀, X₁] = iX₂` (cyclic) and `F·F = J_f(J_f + 1)`, `T·T = 2`, and every matrix `ρ` with `J²ρ = ρJ² = J(J + 1)ρ` (`J_a = F_a ⊗ 1 + 1 ⊗ T_a`): `⟨T_a⟩ = ⟨J_a⟩/J`. It is `sorry`, and no theorem uses it. Before it was written it was tested numerically (FIX-DRAFTS-6's `gap_check.py`): 220 random `ρ`, J = 1 to 6 in halves, one and two copies of `J_f`, Hermitian and non-Hermitian triples, worst residual 6.5 × 10⁻¹³; a control on a multiplet that is not the stretched one fails, as it must. Two routes close it: formalize the identification, or prove the projection theorem the card's Code names (`J(J + 1)⟨T_a⟩ = ⟨J_a (J·T)⟩` on the J² eigenspace, `J·T = J + 1` there).
  3. **HAND §3.4, "an observer who overtakes reverses h".** It is along one line: with A = exp(rN/2) and η + r < 0 the changed momentum lies on the axis −p̂, W = 1, and h′ = −h on every doublet (the checker's K2). It rests on P6 along one line only (SR-1's), not on C4. It is not in C3's Out, so it is not drafted; the SPEC's C3 should carry it (H2). The proof: `K2_overtake_reverses` in `LEAN\patterns_codex2\check_general_batch_3\k_block.lean`, proved on the three standard axioms and replayed in `leanchecker` by the check.
- **Watering down: none.** Each card is stated at the specification's strength or stronger. The strengthenings, each proved:
  - C2 is an equivalence (existence and uniqueness).
  - C3 (i) is an equivalence: exactly two actions.
  - C3 (ii) takes the specification's own hypotheses (`H > 0`, `E > 0`, `det P = 1`) and constructs η. Codex had assumed `cosh η = H/E` and `sinh η = k/E` as hypotheses.
  - C9 holds for every density and every one-slot operator. Codex had one axis and diagonal entries.
  - c2 holds for every `μ_n ≠ 0`, every `A_n, Ω_n` and every θ.
  - c5 holds for every real `A_j`.
  - c6 (ii) uses unit profiles.
  - INERTIA c2 adds the `2n` distinct zeros on one turn.
  - This edition: C5 (i) at its whole class (`boosted_norm_eigen`): every bounded `N`, every real λ, every vector of the eigenspace.

## 2. The theorem and premise register, card by card

Labels follow the premise rule. Every physical premise enters as a named hypothesis, or as an input the docstring names. None is used inside a proof as a law; every proof step is mathematics (DERIVED). The one statement without a proof is the named GAP `wu_abstract_multiplet` (C9 below).

### attr-handedness (HAND)

| Card | Theorem | Point | Status | Premises (labels) |
|---|---|---|---|---|
| C5a | `exp_involution` | 3.4, 3.5 | PROVED | none (mathematics) |
| C1 | `handed_reading` | 3.1, 3.2 | PROVED | `hP4`: S_i = (Q/2)u†σ_iu (P4: spin M1, A1 to A4; DEF S-1): UNTRACED. `p`: centre momentum (P7): UNTRACED. `hP13`: mirror lift S ↦ (det R)RS (P13): UNTRACED |
| C2 | `one_phase_on_any_clock` | 3.3 | PROVED (iff), for every clock rate `q` continuous at every real time, every real `ω₀`, every initial doublet `u₀` and every history `u` defined at every real time | `u′ = −iω₀qu`, the centre's proper-time action (spin G2): UNTRACED. `q`: a named continuous function only. `q = f/γ` is Claude's (general relativity) and not used |
| C3 | `HandBoost.two_boost_actions` | 3.2 to 3.4 | PROVED | The brackets read as the Lorentz algebra: IMPORT P6. `hP6`, frame action P′ = APA†: IMPORT P6. The doublet on which W acts (M1): UNTRACED. `det P = 1`, read as H² = C²\|p\|² + E_rest², is the energy–momentum relation of local special relativity: part of P6's IMPORT (AS-L, until C4). The definition of `W` carries the congruence P ↦ A P A† (P6, IMPORT) in every clause of (ii), not only where `hP6` names P′. (This edition names the hypothesis `det P = 1` as `hP6det`.) |
| C5 | `boosted_shares` | 3.5, 3.8 | PROVED | Squared norms read as event shares: the settled entry 2a, with P15(b): UNTRACED. Neutrino use of the electron response (P15(c)): UNTRACED. β = tanh η = v/C: local special relativity (IMPORT until C4; on the law list as AS-L). Its class: every involution `N` with a unit eigenvector of each sign (every `N = p̂·σ` has both, C1); clause (i) alone holds for every involution and every eigenvector (`boost_norm`), and for every bounded `N` (K1b, next row) |
| C5 (i), its whole class | `boosted_norm_eigen` | 3.5 | PROVED (this edition; the checker's K1b) | none (mathematics): every bounded `N` on a complex Banach space, every real λ, every vector of the λ eigenspace; neither `N² = 1` nor λ = ±1 |
| C5 (i) as first written: where it holds | `boosted_norm_first_form_iff_unit` | C5 (i) as first written | PROVED (this edition; the checker's K1c): it holds exactly at unit eigenvectors | none |
| C5, false case | `boosted_norm_false_at_zero` | C5 (i) as first written | PROVED (false case) | none |
| C6 | `time_lifts_general` | 3.7 | PROVED | JOINT-CLOCK (HAND-1): UNTRACED. `clock_rephase` (E2) called |
| C8 | `mirror_form_general` | 3.6 | PROVED | LEADING-CP when applied: UNTRACED (here it is the left side of the equivalence) |
| C9 | `wu_from_polarization` | page §11, in general | PROVED, on the realization: every matrix `ρ` on `2J` doublets invariant under every relabelling of the slots | `hP14b`, the channel in the J multiplet (P14(b)): UNTRACED; its nuclear spins: IMPORT. `hRead`, electron reading 1 + P∥⟨σ_e⟩·d (page §11; P15(b)): UNTRACED. EMPTY DERIVATION (mathematics, not formalized): that the J multiplet of J_f ⊗ 1, with the operators J_f and T, is this realization (the stretched multiplet has multiplicity one and is Sym^{2J}). The card's statement on the abstract multiplet rests on it; everything stated on the realization is proved |
| C9, the abstract multiplet | `wu_abstract_multiplet` | the card's In and Out | **GAP** (this edition; `sorry`; no theorem uses it): a true statement Mathlib lacks (§1, item 2) | `hP14b`, `ρ` in the J multiplet of `J_f ⊗ 1` (P14(b)): UNTRACED; its nuclear spins `J`, `J_f`: IMPORT. `hF`, `hFf`, `hT`, `hTt`: what a spin-`J_f` triple and a spin-1 triple are (mathematics) |

Lemmas inside these proofs, all DERIVED (mathematics):
- C1: `bloch_eq`, `dot_self_three`, `dot_self_pos`, `unitDir_sq`, `dot_orth`, `handed_core`.
- C3: `HandBoost.generator_pairs`, `generator_examples`, `push_det`, `root_det`, `W_special`, `W_comp`, `axisExp_add`, `axisExp_pos`, `axisExp_root`, `axisExp_collinear`, `momentum_det`.
- C5: `eigen_exp` (this edition; the checker's K1), `boost_norm`, `share_formula`, and `HandResponse.intensity_formula`, `gain_disk`, `total_zero`, `beta_complement`, `response_formula`, `ppar_formula`, `response_rigidity`, `family_rigidity`.
- C9: `Wu.slotOp_relabel`, `expect_slot_symm`, `symmetric_density`, `expect_smul`, `expect_add`, `expect_sum`.

Instances (tests), each proved by applying its card:

| Test | Instance |
|---|---|
| C5a: `z = sη/2` gives B_s, `z = −it/2` gives C-K_S | `exponential_tests` |
| C1: `det R = −1` reverses h, a rotation keeps it | `handed_orientations` |
| C2: a constant rate (q = f/γ is Claude's) | `constant_clock` |
| C3: both signs satisfy the brackets | `HandBoost.opposite_generator_test` |
| C3: collinear A gives W = 1 | `HandBoost.collinear_test` |
| C5: s = −1 gives P∥ = −tanh η | `negative_branch` |
| C6: k = quarter s gives HAND-1's `time_lifts` | `quarter_lifts` |
| C6 (forward lift): HAND-1's T2, as `continued_step` | `continued_step_instance` |
| C8: Λ = {±1} gives HAND-1's target T4, as `mirror_form` | `two_bin_form` |
| C9: J = 5, J_f = 4 gives 1/5 | `wu_five` |

### attr-mixing (MIX)

| Card | Theorem | Point | Status | Premises (labels) |
|---|---|---|---|---|
| c1 | `Modes.separable_motion_keeps_each_circulation` | 3.4 | PROVED (unconditional), on motions near each time | J_n as signed circulation and Σ J_n as the kept total (P07, EQP4): UNTRACED, entering through `total`. A motion of `G` is defined here as a solution of Hamilton's equations of `G` near each time (mathematics); reading it as how the charge modes move is P07 with EQP4 (UNTRACED) |
| c2 | `Modes.fixed_energy_path_to_partner` | 3.4 | PROVED | J_n read as circulation (P07): UNTRACED. Dh read as the partner (P08, AS-P11): UNTRACED |
| c3 | `Modes.neutral_at_every_time_iff` | 3.4 | PROVED | The tuple as charge values and the rates (P07; rates IMPORT): UNTRACED |
| c4 | `Modes.uniform_coupling_keeps_total` | 3.5 | PROVED | The sum as the total circulation, K on P07's carrier: UNTRACED. No construction has such a K |
| c5 | `odd_phase_difference` | 3.6 | PROVED | P11 (two routes, signed filters), P12 (registration): UNTRACED, assumed |
| c6 (i), (ii) | `partner_and_exchange_table` | 3.6 | PROVED (the `Z_C` row from two named inputs that are consequences of Z_C's definition on file, §1) | `hP07`, `hP09`, `hP10`, `hP02`, `hAS` (P07, P09, P10, P02, the AS-P11 partner operation): each UNTRACED, except the Z_C clauses of `hP09` and the last two clauses of `hAS`: the consequences of Z_C's definition (MX, 'Colour'; DEFINITION), derived in the checker's K3. The use of this contrast as a transition quadrature: UNTRACED, MX's own |
| c7 (i) | `reverse_difference_identity` | 3.6 | PROVED | Amplitudes and squared moduli as shares (P02 to P04): UNTRACED |
| c7 (ii) | `reverse_difference_two_modes` | 3.6 | PROVED | as c7 (i) |
| c7 (iii) | `reverse_difference_fourier` | 3.6 | PROVED | as c7 (i) |

Lemmas inside these proofs, all DERIVED (mathematics):
- Peano: `Peano.trunc_continuous`, `trunc_norm_le`, `trunc_eq`, `peano_exists`, and `Modes.peano_local_existence` (its ℝ⁴ instance).
- c1: `Modes.hasDerivAt_J`, `isolate_modal_rates`.
- c2: `energy_eq_modeEnergy`, the bridge to the library's `Electric.modeEnergy` and `modeJ`.
- c3: `square_relation`, `cos_independent`, `neutral_at_every_time_iff_all`.
- c4: `generator_apply`, `exists_motion`, `component_derivs`, `modeJ_deriv`, `symmetric_total_torque`, `total_constant`, `mode_constant_iff`.
- c5: `pairDifference`, `cis_pair`.
- c6: `overlap_swap`, `unit_profiles_every_argument`.
- c7: `pair_reverse_identity`, `fourier_direction`, `fourier_conj`, `fourier_unitary`, `fourier_coeff_row`, `fourier_coeff_exp`, `fourier_disparity` (general over N and the offset d).

Instances (tests), each proved by applying its card:

| Test | Instance |
|---|---|
| c1: free motion (it gives the J clause of `oscillator_invariants`; that theorem's energy clause is not c1's) and, in a second mode, the term λ(t)J alone with C¹ λ | `Modes.oscillator_and_lambdaJ_instance`, with its step lemmas `free_oscillator_test` and `lambdaJ_test` |
| c1, EQP4's test in the card's form: the generator E_n + λ(t)J_n in ONE mode, with ANY λ, keeps J_n (this edition; the checker's K4, K4b, checked directly, not by applying c1) | `Modes.eqp4_rate_zero`, `Modes.eqp4_circulation_kept` |
| c2: the three meson tuples (K⁰, B_d, B_s) stay at total zero | `Modes.neutral_meson_paths` |
| c3: the opposite-pair case | `Modes.opposite_pair_frequency_test` |
| c3: K⁰'s tuple forces \|f₁\| = \|f₃\|, and likewise for B_d, B_s | `Modes.neutral_meson_rates` |
| c4: K = (5/2, 3/2; 3/2, 5/2) gives the library's `two_mode_circulation_conserved`, word for word | `Modes.two_mode_circulation_instance` |
| c5: two routes | `odd_phase_two_route_test` |
| c6: B_Q = (1 + i)/4 | `closed_product_unit_test` |
| c7: N = 3 gives Im(b₀b̄₁) = −√3/18 | `fourier_n3_pair` |

### space-inertia (INERTIA)

| Card | Theorem | Point | Status | Premises (labels) |
|---|---|---|---|---|
| c2 | `circle_profiles_any_phase` | 3.2, 3.5 | PROVED | none used. The Form of K_I (IP1, IP2, IP4: UNTRACED, selected) only names the class. `Spectra.profile_overlap` called. Instance of `object-geometry` c6 `circle_modes_general` (ii) at V = ℝ (the K_I instance; `space-inertia` c2 cites c6 since 5 December, 23:01 and 23:26 PST), with two clauses c6 (ii) does not yet carry: the zero mean angular current and the distinctness of the 2n zeros |

- Lemmas inside the proof, all DERIVED (mathematics): `circleSin_shift`, `circleCS`, `circle_core`, `circle_nodes_interval`, `circle_node_injective`.
- Instance (the test θ₀ = 0): `profiles_orthogonal_instance`, the library's `Spectra.profiles_orthogonal`, re-pointed.

**Law list for these results.** Each item names the unreviewed law or import a result rests on.
- **Local special relativity in every direction** (IMPORT until C4; on the author's law list as AS-L). C3's reading of the brackets and of `P′ = APA†` rests on it, and so do C3's `det P = 1` (the energy–momentum relation, `hP6det`) and C5's β = v/C and (iv).
- **CS-P11** is not used here; it is used only by 3.2 of MIX, which is not in this batch.

No other law is used. Every other premise is UNTRACED, and each is listed above as a named hypothesis.

**Proof gate.**
- G3: no general statement uses a number. The numbers 5/2 and 3/2, J = 5, N = 3, θ₀ = 0, s = −1 and the meson tuples occur only in the cards' own tests.
- G4: no place is singled out; L does not occur.
- G7: Codex's extras that no card point needs were dropped (§4).
- G8 for this draft: N = 18 general card theorems (HAND 8, MIX 9 with c7 in its three clauses, INERTIA 1), plus one false-case theorem (C5 (i)) and the general lemmas listed above, Peano's theorem among them; S = 0; W = 6 (`wu_five`, `neutral_meson_paths`, `neutral_meson_rates`, `two_mode_circulation_instance`, `fourier_n3_pair`, `closed_product_unit_test`: the SPECs' own tests, each waiting for the author's yes by name before it enters a document, HAND d4, MIX d2); I = 14; T = 0.
- This edition adds: two general statements, C5 (i) at its whole class and where its first form holds (`boosted_norm_eigen`, `boosted_norm_first_form_iff_unit`, with the step `eigen_exp`); two instances, c1's EQP4 test (`eqp4_rate_zero`, `eqp4_circulation_kept`), so I = 16; and one named GAP, `wu_abstract_multiplet` (C9 on the abstract multiplet), so GAP = 1. W stays 6.
- The six worked examples (W) are fine in a draft. None of them goes into a published page without the author's yes by name.

## 3. Short notes for the later conversion to mathematics in words (one per point)

- **C5a.** For every element N of a complex Banach algebra with N² = 1, the exponential series splits into even and odd powers. This gives exp(zN) = cosh z + sinh z N.
- **C1.**
  - N = p̂·σ is Hermitian, has trace zero and squares to 1.
  - u†σ_iu are the three components of a unit vector (the doublet's Bloch vector). So h = u†Nu = (2/Q)S·p̂ lies in [−1, 1], and both ±1 are eigenvalues.
  - An orthogonal R keeps lengths, so the direction of Rp is R p̂. With S′ = (det R)RS, (RS)·(Rp̂) = S·p̂, so h′ = (det R)h.
- **C2.** e^{iω∫q}u is constant exactly when u′ = −iωqu, so the solution is unique and equals e^{−iω∫₀ᵗq}u₀. Conversely, that function solves the equation. It is one phase on both components, at any continuous rate.
- **C3.**
  - The first bracket system forces K_i = cσ_i; the second forces c² = −1/4. Exactly two actions: K_i = ±(i/2)σ_i.
  - With det P = 1 and H, E > 0: P = cosh η + sinh η N with η = arsinh(k/E), so P = exp(ηN), its positive root is exp(ηN/2), and tanh η = k/H.
  - W = L(Ap)⁻¹AL(p) is special unitary because W W† = L(Ap)⁻¹ A P A† L(Ap)⁻¹ = 1. The middle factors cancel in compositions. A collinear exp(rN/2) commutes with the axis, so W = 1.
- **C5.**
  - (i) On an eigenvector, exp(sηN/2) acts as e^{sλη/2}. This holds for every bounded N and every eigenvalue (the series acts term by term on the eigenvector), so ‖exp(sηN/2)u‖² = e^{sλη}‖u‖² on the whole eigenspace.
  - (ii) The two intensities differ by 2 sinh η (‖v₊‖² − ‖v₋‖²) and add to 2(S cosh η + 2 Re⟨v₋,v₊⟩). This gives P∥ = Gβ/(1 + b√(1−β²)). Cauchy–Schwarz gives G² + b² ≤ 1. Equality with −β at two speeds of different √(1−β²) forces b = 0, then G = −1.
  - (iii) The projectors pick a_± on the eigenvectors, so W(±) = |F|²|a_±|².
  - (iv) Rationalize 1 − √(1−ε²).
- **C6.** Rephasing (ω/k, k) gives the same laboratory phase for every k ≠ 0. The two lifts ((−w)/k, k) and (w/k, −k) both give the reversed phase, and −k ≠ k.
- **C8.** The mirror condition says W(−σ, −λ) = W(σ, λ). So W(+1, ·) determines W, and its even and odd parts under λ ↦ −λ are m and b.
- **C9.** On a density invariant under relabelling the 2J slots, swapping slots i and j shows that every one-slot operator has the same expectation on every slot. Then:
  - ⟨J⟩ is (2J/2) times one slot's ⟨σ⟩;
  - ⟨T⟩ is two slots' halves, that is, one slot's ⟨σ⟩.

  So ⟨T⟩ = ⟨σ_e⟩ = ⟨J⟩/J. This agrees with the projection-theorem coefficient [J(J+1) + 2 − J_f(J_f+1)]/(2J(J+1)) = 1/J at J_f = J − 1. Substituting into the electron reading gives b_Wu = P∥, unique when ⟨J⟩ ≠ 0. On the abstract J multiplet the same statement is the named GAP `wu_abstract_multiplet` (§1, item 2).
- **Peano.** Truncate, approximate, solve, extract, pass to the limit (§1).
- **c1.** dJ_n/dt depends on mode n only. Set every other mode at its origin, where its rate vanishes, and use a motion through that state (Peano). Then each modal rate vanishes at every state and time, and every J_n is constant along every motion.
- **c2.** Along cos θ h + sin θ Dh the energy is unchanged (cos² + sin² = 1) and J_n(θ) = J_n(0)(cos²θ − sin²θ). At θ = π/2 the state is Dh.
- **c3.** Group the terms by |f_n|. Differentiating twice and subtracting w² times the sum removes one frequency at a time. This shows the cosines of distinct nonnegative frequencies are independent.
- **c4.**
  - dJ_n/dt = −Σ_k K_nk det(X_n, X_k). For symmetric K the sum over n vanishes.
  - Conversely, the motion from X_n = e_n, X_k = e_k with zero velocity shows that a nonzero K_nk changes J_n.
- **c5.** Expand both moduli. The diagonal terms cancel, and each pair contributes cos(a + b) − cos(a − b) = −2 sin a sin b.
- **c6.** The partner operation conjugates the charge plane, so the closed product is conjugated. Reversing the loop conjugates each overlap. Relabelling colour by S keeps a Hermitian sum. The identity on spin and timing keeps their overlaps, and exchange conjugates them. The three unit profiles (1, 0), (1, 1)/√2 and (1, e^{iψ} − 1) normalized give closed product c e^{iψ} with c > 0.
- **c7.** Expanding both moduli and pairing (m, n) with (n, m) leaves 4 Σ Im(b_m b̄_n) sin((ω_m − ω_n)τ).
  - For two modes, row orthogonality gives b₁ = −b₀, so every Im(b_m b̄_n) is zero.
  - For the N-point Fourier table (N ≥ 3) at τ = −2π/(NΩ), one amplitude is a full geometric sum, 0, and the other is a unit phase, so the difference is −1.
- **INERTIA c2.** Translating θ by θ₀ is a period shift. `profile_overlap` gives the cosine overlaps for every pair of phases. The sine profile is the cosine shifted a quarter wave, φ_nφ_n′ is the cosine–sine product, and the zeros of cos are the odd multiples of π/2. Of these, exactly 2n lie on one turn, and they are distinct.

## 4. What came from Codex's partial file

Codex's file had 1,625 lines and 67 theorem lines. It compiled (re-run here at the start) with one warning, the `sorry` of `local_peano`. Nothing of it was trusted unread: every statement was read against its card, and the result is below.

**Kept (statement and proof, at most docstring or label edits):**
- HAND:
  - `exp_involution`, `spin`, `bloch`, `sigma`;
  - the whole of `HandBoost` except the card: `J`, `bracket`, `epsilonAction`, `generator_pairs`, `generator_examples`, `push`, `W`, `push_det`, `root_det`, `W_special`, `W_comp`, `axisExp`, `axisExp_add`, `axisExp_pos`, `axisExp_root`, `axisExp_collinear`, `momentumMatrix`;
  - `HandResponse.strength`, `gain`, `overlap`, `intensity`, `response`, `intensity_formula`, `gain_disk`, `total_zero`, `beta_complement`, `response_formula`;
  - `mirror_form_general`, `quarter_lifts`.
- MIX:
  - `Modes.V`, `State`, `det`, `J`, `rate`, `hasDerivAt_J`, `canonical`, `isolate_modal_rates`;
  - `reflected`, `circular`, `mixed`, `energy`;
  - `square_relation`, `cos_independent`;
  - all of c4's machinery and the card: `Axis`, `force`, `generator`, `generator_apply`, `Motion`, `exists_motion`, `modeJ`, `torque`, `component_derivs`, `modeJ_deriv`, `symmetric_total_torque`, `total_constant`, `mode_constant_iff`, `uniform_coupling_keeps_total`;
  - `free_oscillator_test`, `lambdaJ_test`, `oscillator_and_lambdaJ_instance`;
  - `mesonReadings`, `mesonSlots`, `neutral_meson_paths`, `neutral_meson_rates`, `benchmarkK`;
  - `cis`, `pairDifference`, `cis_pair`, `odd_phase_difference`, `odd_phase_two_route_test`;
  - `overlap`, `closedProduct`, `overlap_swap`, `closed_product_unit_test`;
  - the Fourier definitions, `fourier_direction`, `fourier_conj`, `fourier_unitary`, `fourier_coeff_row`, `fourier_coeff_exp`, `fourier_disparity`, `fourier_n3_pair`.
- INERTIA: `circleCos`, `circleSin`, `circlePair`, `circleSin_shift`, `circleCS`, `circle_nodes_interval`, `circle_node_injective`.

**Kept under a new name or place:**
- `circle_profiles_any_phase` → `circle_core`, which the new card calls;
- MIX's b-form `reverse_difference_identity` → `pair_reverse_identity`;
- `unit_closed_product_arguments` → `unit_profiles_every_argument`, which the card now calls;
- MIX's all-reals form of c3 → `neutral_at_every_time_iff_all`;
- the inner `boost` → `boost_norm`;
- the share step → `share_formula`.

**Fixed (Codex's statement or proof changed):**
- `time_lifts_general`: added the forward lift (`clock_rephase`), so that HAND-1's `continued_step` is its instance.
- `fixed_energy_path_to_partner`: the energy conjunct now reads E_n(θ) = E_n(0), as the card states, together with its value.
- `partner_and_exchange_table`: (ii) now uses unit profiles (stronger), and its docstring states that the `Z_C` row is carried by named inputs.
- `separable_motion_keeps_each_circulation`: added "dJ_n/dt = 0 along every motion at every instant"; it no longer rests on a `sorry`.
- `response_rigidity`: two `linarith` steps were made explicit (positivity of the interval points).
- Tests adjusted to the new cards: `exponential_tests`, `handed_orientations`, `constant_clock`, `opposite_generator_test`, `collinear_test`, `opposite_pair_frequency_test`. `two_bin_form` now proves HAND-1's target `T4` itself.

**Rewritten:**
- `handed_reading`. Codex's hypothesis `p = ρ • n` was labelled UNTRACED P7, but it is mathematics. It is replaced by the card's forms: p ≠ 0 with p̂ = p/|p|, S_i = (Q/2)u†σ_iu, u†u = 1. Codex's proof survives as `handed_core`.
- `one_phase_on_any_clock`: now an equivalence.
- `two_boost_actions`:
  - (i) is an equivalence in the card's form ∃ s = ±1;
  - (ii) takes the card's hypotheses (H > 0, E > 0, det P = 1) and constructs η, where Codex had assumed it;
  - adds tanh η = k/H and the collinear W = 1.
- `boosted_shares`: one card with (i) to (iv). Codex's (iii) was only ‖F a₊‖² = ‖F a₋‖², with no operator; (ii) was in separate lemmas.
- `boost_zero_input` → `boosted_norm_false_at_zero`: the exact false case.
- `wu_from_polarization`:
  - Codex had one axis, diagonal entries, and a conjunct `(P · …)·J = P` that is true of any number.
  - Now: every invariant density, every one-slot operator, and b_Wu = P∥ with existence and uniqueness from a named reading. `wu_five` follows.
- `negative_branch`: now states P∥ = −tanh η.
- `local_peano` (a `sorry`) → `peano_local_existence`, proved from the new `Peano.peano_exists`.
- MIX c7 restated on the transition reading of a table U: `transition`, `reverse_difference_identity`, `reverse_difference_two_modes` (Codex's `two_mode_reversal`, which had been mislabelled "Instance"), and `reverse_difference_fourier`.

**New:**
- the `Peano` section;
- `len`, `unitDir`, `bloch_eq`, `dot_self_three`, `dot_self_pos`, `unitDir_sq`, `dot_orth`;
- `momentum_det`;
- `HandResponse.Ppar`, `ppar_formula`, `family_rigidity`;
- the `Wu` namespace;
- `continued_step_instance`;
- `energy_eq_modeEnergy`;
- the c3 card in the card's `w ≥ 0` form;
- `two_mode_circulation_instance` (the library theorem re-pointed);
- `transition`;
- the INERTIA card bundling the zeros on one turn;
- `profiles_orthogonal_instance` (the library theorem re-pointed).

**Dropped (G7: no card point needs them):**
- `benchmark_nonconstant`, a specific case that is not a card test;
- `fourier_self_inverse`, `fourier_even_offset`;
- `fourier_adjacent_test`, which `reverse_difference_fourier` replaces;
- `circle_zero_phase_test`, which `profiles_orthogonal_instance` replaces.

Their text is kept in `batch3_claude\dropped_from_codex.lean`.

## 5. The last `lake env lean` output, word for word

This edition. Command, run from `LEAN\patterns_codex2\`: `lake env lean fix_drafts_6/GeneralBatch3.lean` (Sunday 6 December 2026, 00:07:36 to 00:08:01 PST). Exit 0. The output is the 113 axiom lines and one warning, at the named GAP `wu_abstract_multiplet`, the one theorem whose axioms include `sorryAx`.

```text
fix_drafts_6/GeneralBatch3.lean:1342:8: warning: declaration uses `sorry`
'GeneralBatch3.Peano.trunc_continuous' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Peano.trunc_norm_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Peano.trunc_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Peano.peano_exists' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.exp_involution' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.bloch_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.dot_self_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.dot_self_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.unitDir_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.dot_orth' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.handed_core' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.handed_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.one_phase_on_any_clock' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.generator_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.generator_examples' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.push_det' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.root_det' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.W_special' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.W_comp' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.axisExp_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.axisExp_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.axisExp_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.axisExp_collinear' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.momentum_det' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.two_boost_actions' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.opposite_generator_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.collinear_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.boost_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.share_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.intensity_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.gain_disk' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.total_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.beta_complement' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.response_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.ppar_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.response_rigidity' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.family_rigidity' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.boosted_shares' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.boosted_norm_false_at_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.eigen_exp' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.boosted_norm_eigen' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.boosted_norm_first_form_iff_unit' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.time_lifts_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.mirror_form_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.slotOp_relabel' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.expect_slot_symm' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.symmetric_density' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.expect_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.expect_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.expect_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.wu_from_polarization' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.wu_abstract_multiplet' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'GeneralBatch3.exponential_tests' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.handed_orientations' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.constant_clock' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.negative_branch' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.quarter_lifts' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.continued_step_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.two_bin_form' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.wu_five' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.hasDerivAt_J' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.isolate_modal_rates' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.peano_local_existence' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.separable_motion_keeps_each_circulation' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.energy_eq_modeEnergy' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.fixed_energy_path_to_partner' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.square_relation' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.cos_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.neutral_at_every_time_iff_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.neutral_at_every_time_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.generator_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.exists_motion' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.component_derivs' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.modeJ_deriv' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.symmetric_total_torque' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.total_constant' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.mode_constant_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.uniform_coupling_keeps_total' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.free_oscillator_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.lambdaJ_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.oscillator_and_lambdaJ_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.eqp4_rate_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.eqp4_circulation_kept' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.neutral_meson_paths' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.opposite_pair_frequency_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.neutral_meson_rates' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.two_mode_circulation_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.pairDifference' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.cis_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.odd_phase_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.overlap_swap' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.unit_profiles_every_argument' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.partner_and_exchange_table' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.pair_reverse_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.reverse_difference_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.reverse_difference_two_modes' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_direction' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_conj' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_unitary' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_coeff_row' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_coeff_exp' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_disparity' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.reverse_difference_fourier' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_n3_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.odd_phase_two_route_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.closed_product_unit_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circleSin_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circleCS' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circle_core' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circle_nodes_interval' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circle_node_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circle_profiles_any_phase' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.profiles_orthogonal_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The first draft's run, by DRAFT-BATCH-3-CLAUDE, as the first reply printed it. Command, run from `LEAN\patterns_codex2\`: `lake env lean batch3_claude/GeneralBatch3.lean`. Exit 0. It is the axiom output of every theorem of the first draft.

```text
'GeneralBatch3.Peano.trunc_continuous' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Peano.trunc_norm_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Peano.trunc_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Peano.peano_exists' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.exp_involution' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.bloch_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.dot_self_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.dot_self_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.unitDir_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.dot_orth' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.handed_core' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.handed_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.one_phase_on_any_clock' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.generator_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.generator_examples' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.push_det' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.root_det' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.W_special' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.W_comp' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.axisExp_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.axisExp_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.axisExp_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.axisExp_collinear' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.momentum_det' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.two_boost_actions' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.opposite_generator_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandBoost.collinear_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.boost_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.share_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.intensity_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.gain_disk' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.total_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.beta_complement' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.response_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.ppar_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.response_rigidity' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.HandResponse.family_rigidity' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.boosted_shares' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.boosted_norm_false_at_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.time_lifts_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.mirror_form_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.slotOp_relabel' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.expect_slot_symm' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.symmetric_density' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.expect_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.expect_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Wu.expect_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.wu_from_polarization' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.exponential_tests' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.handed_orientations' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.constant_clock' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.negative_branch' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.quarter_lifts' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.continued_step_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.two_bin_form' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.wu_five' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.hasDerivAt_J' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.isolate_modal_rates' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.peano_local_existence' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.separable_motion_keeps_each_circulation' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.energy_eq_modeEnergy' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.fixed_energy_path_to_partner' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.square_relation' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.cos_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.neutral_at_every_time_iff_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.neutral_at_every_time_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.generator_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.exists_motion' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.component_derivs' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.modeJ_deriv' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.symmetric_total_torque' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.total_constant' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.mode_constant_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.uniform_coupling_keeps_total' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.free_oscillator_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.lambdaJ_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.oscillator_and_lambdaJ_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.neutral_meson_paths' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.opposite_pair_frequency_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.neutral_meson_rates' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.Modes.two_mode_circulation_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.pairDifference' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.cis_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.odd_phase_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.overlap_swap' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.unit_profiles_every_argument' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.partner_and_exchange_table' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.pair_reverse_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.reverse_difference_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.reverse_difference_two_modes' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_direction' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_conj' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_unitary' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_coeff_row' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_coeff_exp' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_disparity' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.reverse_difference_fourier' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.fourier_n3_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.odd_phase_two_route_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.closed_product_unit_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circleSin_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circleCS' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circle_core' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circle_nodes_interval' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circle_node_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.circle_profiles_any_phase' depends on axioms: [propext, Classical.choice, Quot.sound]
'GeneralBatch3.profiles_orthogonal_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 6. Complete file

Byte for byte the file `T\docs\general-batch-3\codex_draft\GeneralBatch3.lean` (2,774 lines, SHA-256 `aaaa95e0072687d5dd6fcbb503336aa870ee83da2cc804b122c7694abb0b596c`).

```lean
import Mathlib
import Patterns.Analysis.Spectra
import Patterns.Analysis.Electric
import Patterns.Analysis.Flavour
import Patterns.Finite.Algebra
import ParticlePatterns.Handedness

/-!
# General batch 3: the general pure-mathematics cards of `attr-handedness` (HAND),
`attr-mixing` (MIX) and `space-inertia` (INERTIA)

Draft finished by a Claude agent (5 December 2026) from Codex's partial file
`GeneralBatch3.partial_codex.lean`, on the task `codex_tasks/DRAFT_GENERAL_BATCH_3.md`.
This edition carries the corrections D1 to D13 of CHECK-DRAFT-GENERAL-BATCH-3 (FIX-DRAFTS-6,
6 December 2026).

Every card is stated over its whole class: every finite number of parts, every value of
the constants, no place singled out, no approximation. Each physical premise enters as a
named hypothesis whose docstring carries its label (DERIVED, OBSERVED, EXPLANATION, HINT,
IMPORT, UNTRACED). The cases follow their general theorem, each with a docstring that
begins "Instance of", and each proved by applying it. MIX c1's EQP4 test
(`Modes.eqp4_rate_zero`, `Modes.eqp4_circulation_kept`) is checked directly, as the
checker's K4 and K4b are.

Not drafted here: HAND C4 and C7 and MIX c6 (iii) (Claude's, by the division), and INERTIA c3
(written only if a1 finds no substitution); INERTIA c1 (it waits on its derivation, T1). No row
compares with general relativity.

One named GAP and no STOP. Every theorem is proved except the GAP `wu_abstract_multiplet`
(HAND C9 on the abstract J multiplet of `J_f ⊗ 1`, the step `wu_from_polarization` does not
carry; `sorry`), which no theorem uses. MIX c1 needs a motion through every state of a
continuous (not Lipschitz) field; Mathlib holds Picard–Lindelöf only, so Peano's local
existence theorem is proved here (`Peano.peano_exists`) from Mathlib's smooth approximation,
Picard–Lindelöf and Arzelà–Ascoli.
-/

section PeanoSection
open Set Filter Topology Metric MeasureTheory
open scoped BoundedContinuousFunction

/-! ## Peano's local existence theorem (mathematics, used by MIX c1) -/

namespace GeneralBatch3.Peano


/-- Truncation of a vector to norm at most `M`. -/
noncomputable def trunc {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] (M : ℝ) (v : E) : E :=
  (M / max M ‖v‖) • v

section
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- DERIVED (mathematics): the truncation is continuous. -/
lemma trunc_continuous {M : ℝ} (hM : 0 < M) : Continuous (trunc M : E → E) := by
  unfold trunc
  exact (continuous_const.div (continuous_const.max continuous_norm)
    (fun v => (lt_of_lt_of_le hM (le_max_left _ _)).ne')).smul continuous_id

/-- DERIVED (mathematics): the truncation has norm at most `M`. -/
lemma trunc_norm_le {M : ℝ} (hM : 0 < M) (v : E) : ‖trunc M v‖ ≤ M := by
  unfold trunc
  have hpos : 0 < max M ‖v‖ := lt_of_lt_of_le hM (le_max_left _ _)
  rw [norm_smul, Real.norm_eq_abs, abs_of_pos (div_pos hM hpos), div_mul_eq_mul_div,
    div_le_iff₀ hpos]
  exact mul_le_mul_of_nonneg_left (le_max_right _ _) hM.le

/-- DERIVED (mathematics): the truncation keeps every vector of norm at most `M`. -/
lemma trunc_eq {M : ℝ} (hM : 0 < M) {v : E} (hv : ‖v‖ ≤ M) : trunc M v = v := by
  unfold trunc
  rw [max_eq_left hv, div_self hM.ne', one_smul]
end

/-- DERIVED (mathematics): Peano's local existence theorem. For every finite-dimensional real
normed space `E`, every continuous time-dependent vector field `F` on `E` and every initial
time and state, a solution passes through that state at that time and solves the equation on
a neighbourhood of that time. Proof: truncate `F` to a bounded continuous field `G` equal to
`F` on a cylinder; approximate `G` uniformly by C¹ fields (`Continuous.exists_contDiff_approx`);
solve each by Picard–Lindelöf on one common window; extract a uniformly convergent subsequence
(Arzelà–Ascoli); pass to the limit in the integral equation (dominated convergence). -/
theorem peano_exists {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
    (F : ℝ → E → E) (hF : Continuous (Function.uncurry F)) (t₀ : ℝ) (x₀ : E) :
    ∃ z : ℝ → E, z t₀ = x₀ ∧ ∀ᶠ u in 𝓝 t₀, HasDerivAt z (F u (z u)) u := by
  have : ProperSpace E := FiniteDimensional.proper ℝ E
  -- a bound of the field on the cylinder
  set K : Set (ℝ × E) := Icc (t₀ - 1) (t₀ + 1) ×ˢ closedBall x₀ 1 with hKdef
  have hKc : IsCompact K := isCompact_Icc.prod (isCompact_closedBall x₀ 1)
  obtain ⟨C, hC⟩ := hKc.exists_bound_of_continuousOn hF.continuousOn
  set M : ℝ := max C 0 + 1 with hMdef
  have hM1 : 1 ≤ M := by have := le_max_right C 0; linarith
  have hM : 0 < M := by linarith
  have hFK : ∀ p ∈ K, ‖Function.uncurry F p‖ ≤ M := fun p hp =>
    (hC p hp).trans (by have := le_max_left C 0; linarith)
  -- the truncated field
  set G : ℝ × E → E := fun p => trunc M (Function.uncurry F p) with hGdef
  have hG : Continuous G := (trunc_continuous hM).comp hF
  have hGb : ∀ p, ‖G p‖ ≤ M := fun p => trunc_norm_le hM _
  have hGF : ∀ p ∈ K, G p = Function.uncurry F p := fun p hp => trunc_eq hM (hFK p hp)
  -- smooth approximations
  have happrox : ∀ m : ℕ, ∃ g : ℝ × E → E, ContDiff ℝ 1 g ∧
      ∀ p, dist (g p) (G p) < 1 / ((m : ℝ) + 1) := by
    intro m
    obtain ⟨g, hg, hd, -⟩ := hG.exists_contDiff_approx (n := 1)
      (ε := fun _ => 1 / ((m:ℝ) + 1)) continuous_const (fun _ => by positivity)
    exact ⟨g, hg, hd⟩
  choose g hgC hgd using happrox
  set L : ℝ := M + 1 with hLdef
  have hL : 0 < L := by linarith
  have hgb : ∀ m p, ‖g m p‖ ≤ L := by
    intro m p
    have h1 : dist (g m p) (G p) < 1 / ((m:ℝ) + 1) := hgd m p
    have h2 : 1 / ((m:ℝ) + 1) ≤ 1 := by
      rw [div_le_one (by positivity)]; linarith [(Nat.cast_nonneg m : (0:ℝ) ≤ m)]
    have h3 : ‖g m p‖ ≤ ‖G p‖ + dist (g m p) (G p) := by
      rw [dist_eq_norm]
      calc ‖g m p‖ = ‖G p + (g m p - G p)‖ := by rw [add_sub_cancel]
        _ ≤ ‖G p‖ + ‖g m p - G p‖ := norm_add_le _ _
    linarith [hGb p]
  -- the time window
  set h : ℝ := 1 / (2 * L) with hhdef
  have hh : 0 < h := by positivity
  have hLh : L * (2 * h) = 1 := by rw [hhdef]; field_simp
  have h2h : 2 * h ≤ 1 := by
    rw [hhdef]; rw [show 2 * (1 / (2 * L)) = 1 / L by field_simp]
    rw [div_le_one hL]; linarith
  -- Picard–Lindelöf for each smooth approximation, on one common window
  have hsol : ∀ m, ∃ α : ℝ → E, α t₀ = x₀ ∧ ∀ t ∈ Icc (t₀ - 2*h) (t₀ + 2*h),
      HasDerivWithinAt α (g m (t, α t)) (Icc (t₀ - 2*h) (t₀ + 2*h)) t := by
    intro m
    obtain ⟨Kl, hKl⟩ := ((hgC m).contDiffOn (s := Icc (t₀ - 2*h) (t₀ + 2*h) ×ˢ closedBall x₀ 1)).exists_lipschitzOnWith
      one_ne_zero ((convex_Icc _ _).prod (convex_closedBall _ _))
      (isCompact_Icc.prod (isCompact_closedBall _ _))
    have ht₀ : t₀ ∈ Icc (t₀ - 2*h) (t₀ + 2*h) := ⟨by linarith, by linarith⟩
    have hPL : IsPicardLindelof (fun t x => g m (t, x)) (tmin := t₀ - 2*h) (tmax := t₀ + 2*h)
        ⟨t₀, ht₀⟩ x₀ 1 0 ⟨L, hL.le⟩ (Kl * 1) := by
      refine ⟨fun t ht => ?_, fun x _ => ?_, fun t _ x _ => ?_, ?_⟩
      · exact hKl.comp (LipschitzWith.prodMk_left t).lipschitzOnWith (fun x hx => ⟨ht, hx⟩)
      · exact ((hgC m).continuous.comp (continuous_id.prodMk continuous_const)).continuousOn
      · exact hgb m _
      · change L * max (t₀ + 2 * h - t₀) (t₀ - (t₀ - 2 * h)) ≤ (1 : ℝ) - 0
        rw [show t₀ + 2 * h - t₀ = 2 * h by ring, show t₀ - (t₀ - 2 * h) = 2 * h by ring,
          max_self, hLh]; norm_num
    obtain ⟨α, hα0, hα⟩ := hPL.exists_eq_forall_mem_Icc_hasDerivWithinAt
      (x := x₀) (mem_closedBall_self le_rfl)
    exact ⟨α, hα0, hα⟩
  choose α hα0 hα using hsol
  set J2 : Set ℝ := Icc (t₀ - 2*h) (t₀ + 2*h) with hJ2def
  have hcont : ∀ m, ContinuousOn (α m) J2 := fun m s hs => (hα m s hs).continuousWithinAt
  have hderiv : ∀ m, ∀ s ∈ Ioo (t₀ - 2*h) (t₀ + 2*h), HasDerivAt (α m) (g m (s, α m s)) s :=
    fun m s hs => (hα m s (Ioo_subset_Icc_self hs)).hasDerivAt (Icc_mem_nhds hs.1 hs.2)
  have hlip : ∀ m, ∀ s ∈ J2, ∀ s' ∈ J2, ‖α m s - α m s'‖ ≤ L * ‖s - s'‖ := by
    intro m s hs s' hs'
    exact (convex_Icc _ _).norm_image_sub_le_of_norm_hasDerivWithin_le
      (f' := fun t => g m (t, α m t)) (hα m) (fun x _ => hgb m _) hs' hs
  have ht₀J : t₀ ∈ J2 := ⟨by linarith, by linarith⟩
  have hball : ∀ m, ∀ s ∈ J2, α m s ∈ closedBall x₀ 1 := by
    intro m s hs
    rw [mem_closedBall, dist_eq_norm, ← hα0 m]
    have hs2 : ‖s - t₀‖ ≤ 2*h := by
      rw [Real.norm_eq_abs, abs_le]; constructor <;> linarith [hs.1, hs.2]
    calc ‖α m s - α m t₀‖ ≤ L * ‖s - t₀‖ := hlip m s hs t₀ ht₀J
      _ ≤ L * (2*h) := by gcongr
      _ = 1 := hLh
  -- Arzelà–Ascoli on the inner window
  set I : Set ℝ := Icc (t₀ - h) (t₀ + h) with hIdef
  have hI2 : I ⊆ J2 := Icc_subset_Icc (by linarith) (by linarith)
  have hIo : I ⊆ Ioo (t₀ - 2*h) (t₀ + 2*h) := fun s hs => ⟨by linarith [hs.1], by linarith [hs.2]⟩
  have ht₀I : t₀ ∈ I := ⟨by linarith, by linarith⟩
  have : CompactSpace I := isCompact_iff_compactSpace.mp isCompact_Icc
  let u : ℕ → (I →ᵇ E) := fun m =>
    BoundedContinuousFunction.mkOfCompact ⟨I.domRestrict (α m), ((hcont m).mono hI2).domRestrict⟩
  have hu : ∀ m (s : I), u m s = α m s := fun m s => rfl
  have hAs : ∀ (f : I →ᵇ E) (s : I), f ∈ range u → f s ∈ closedBall x₀ 1 := by
    rintro f s ⟨m, rfl⟩
    exact hball m s (hI2 s.2)
  have hEq : Equicontinuous ((↑) : range u → I → E) := by
    intro s₀
    rw [Metric.equicontinuousAt_iff]
    intro ε hε
    refine ⟨ε / L, div_pos hε hL, fun s hs f => ?_⟩
    obtain ⟨m, hm⟩ := f.2
    rw [← hm, dist_eq_norm]
    show ‖α m s₀ - α m s‖ < ε
    have hds : ‖(s₀ : ℝ) - s‖ < ε / L := by
      rw [← dist_eq_norm, dist_comm]; exact hs
    calc ‖α m s₀ - α m s‖ ≤ L * ‖(s₀ : ℝ) - s‖ := hlip m s₀ (hI2 s₀.2) s (hI2 s.2)
      _ < L * (ε / L) := by gcongr
      _ = ε := by field_simp
  have hAc := BoundedContinuousFunction.arzela_ascoli (closedBall x₀ 1)
    (isCompact_closedBall x₀ 1) (range u) hAs hEq
  obtain ⟨xb, -, φ, hφ, hlim⟩ := hAc.tendsto_subseq (fun m => subset_closure (mem_range_self m))
  have hle : t₀ - h ≤ t₀ + h := by linarith
  set X : ℝ → E := Set.IccExtend hle xb with hXdef
  have hXc : Continuous X := xb.continuous.Icc_extend'
  have hXI : ∀ s (hs : s ∈ I), X s = xb ⟨s, hs⟩ := fun s hs => Set.IccExtend_of_mem hle xb hs
  -- pointwise convergence on the inner window
  have hpt : ∀ s (hs : s ∈ I), Tendsto (fun m => α (φ m) s) atTop (𝓝 (X s)) := by
    intro s hs
    rw [hXI s hs]
    exact ((continuous_eval_const (⟨s, hs⟩ : I)).tendsto xb).comp hlim
  -- the integral equation of each approximation
  have hint_id : ∀ m, ∀ t ∈ I, α m t = x₀ + ∫ s in t₀..t, g m (s, α m s) := by
    intro m t ht
    have hsubI : uIcc t₀ t ⊆ I := uIcc_subset_Icc ht₀I ht
    have hc : ContinuousOn (fun s => g m (s, α m s)) (uIcc t₀ t) :=
      (hgC m).continuous.comp_continuousOn (continuousOn_id.prodMk ((hcont m).mono (hsubI.trans hI2)))
    have hFTC := intervalIntegral.integral_eq_sub_of_hasDerivAt
      (fun s hs => hderiv m s (hIo (hsubI hs))) hc.intervalIntegrable
    rw [hFTC, hα0 m]; abel
  -- the limit field
  set f : ℝ → E := fun s => G (s, X s) with hfdef
  have hfc : Continuous f := hG.comp (continuous_id.prodMk hXc)
  have hlimint : ∀ t ∈ I, Tendsto (fun m => ∫ s in t₀..t, g (φ m) (s, α (φ m) s)) atTop
      (𝓝 (∫ s in t₀..t, f s)) := by
    intro t ht
    have hsubI : uIcc t₀ t ⊆ I := uIcc_subset_Icc ht₀I ht
    apply intervalIntegral.tendsto_integral_filter_of_dominated_convergence (fun _ => L)
    · apply Eventually.of_forall
      intro m
      exact (((hgC (φ m)).continuous.comp_continuousOn (continuousOn_id.prodMk
        ((hcont (φ m)).mono (hsubI.trans hI2)))).mono uIoc_subset_uIcc).aestronglyMeasurable
        measurableSet_uIoc
    · exact Eventually.of_forall fun m => ae_of_all _ fun s _ => hgb _ _
    · exact intervalIntegrable_const
    · refine ae_of_all _ fun s hs => ?_
      have hsI : s ∈ I := hsubI (uIoc_subset_uIcc hs)
      have h1 : Tendsto (fun m => G (s, α (φ m) s)) atTop (𝓝 (G (s, X s))) :=
        (hG.tendsto _).comp (tendsto_const_nhds.prodMk_nhds (hpt s hsI))
      have h2 : Tendsto (fun m => dist (g (φ m) (s, α (φ m) s)) (G (s, α (φ m) s))) atTop (𝓝 0) :=
        squeeze_zero (fun _ => dist_nonneg) (fun m => (hgd (φ m) _).le)
          ((tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).comp hφ.tendsto_atTop)
      rw [tendsto_iff_dist_tendsto_zero]
      have h1' := tendsto_iff_dist_tendsto_zero.mp h1
      refine squeeze_zero (fun _ => dist_nonneg) (fun m => dist_triangle _ (G (s, α (φ m) s)) _) ?_
      simpa using h2.add h1'
  have hXint : ∀ t ∈ I, X t = x₀ + ∫ s in t₀..t, f s := by
    intro t ht
    have h2 : Tendsto (fun m => α (φ m) t) atTop (𝓝 (x₀ + ∫ s in t₀..t, f s)) :=
      ((hlimint t ht).const_add x₀).congr (fun m => (hint_id (φ m) t ht).symm)
    exact tendsto_nhds_unique (hpt t ht) h2
  have hXball : ∀ t ∈ I, X t ∈ closedBall x₀ 1 := fun t ht =>
    isClosed_closedBall.mem_of_tendsto (hpt t ht)
      (Eventually.of_forall fun m => hball _ t (hI2 ht))
  refine ⟨X, ?_, ?_⟩
  · simpa using hXint t₀ ht₀I
  · filter_upwards [Ioo_mem_nhds (show t₀ - h < t₀ by linarith) (show t₀ < t₀ + h by linarith)]
      with t ht
    have htI : t ∈ I := Ioo_subset_Icc_self ht
    have hD : HasDerivAt (fun v => x₀ + ∫ s in t₀..v, f s) (f t) t :=
      ((hfc.integral_hasStrictDerivAt t₀ t).hasDerivAt).const_add x₀
    have hEv : X =ᶠ[𝓝 t] fun v => x₀ + ∫ s in t₀..v, f s := by
      filter_upwards [Ioo_mem_nhds ht.1 ht.2] with v hv
      exact hXint v (Ioo_subset_Icc_self hv)
    have hK : (t, X t) ∈ K := ⟨⟨by linarith [htI.1], by linarith [htI.2]⟩, hXball t htI⟩
    have hft : f t = F t (X t) := hGF (t, X t) hK
    rw [← hft]
    exact hD.congr_of_eventuallyEq hEv

end GeneralBatch3.Peano

end PeanoSection

noncomputable section
open scoped BigOperators ComplexConjugate
open Real Matrix Finset
open scoped Matrix
namespace GeneralBatch3

/-! ## attr-handedness (HAND) -/

/-- HAND C5a `exp_involution` (§§3.4, 3.5). DERIVED (mathematics): in every complex Banach
algebra, an involution `N` (`N² = 1`) has `exp(zN) = cosh z · 1 + sinh z · N` for every
complex `z`. Proof: the even and odd terms of the exponential series. -/
theorem exp_involution {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A]
    (N : A) (hN : N ^ 2 = 1) (z : ℂ) :
    NormedSpace.exp (z • N) = Complex.cosh z • (1 : A) + Complex.sinh z • N := by
  have he (k : ℕ) : N ^ (2 * k) = 1 := by rw [pow_mul, hN, one_pow]
  have ho (k : ℕ) : N ^ (2 * k + 1) = N := by rw [pow_succ, he, one_mul]
  apply (NormedSpace.exp_series_hasSum_exp' (𝕂 := ℂ) (z • N)).unique
  apply HasSum.even_add_odd
  · simpa only [smul_pow, he, smul_smul, div_eq_inv_mul] using
      (Complex.hasSum_cosh z).smul_const (1 : A)
  · simpa only [smul_pow, ho, smul_smul, div_eq_inv_mul] using
      (Complex.hasSum_sinh z).smul_const N

/-- Two-by-two complex matrices, the operators on one doublet. -/
abbrev M := Matrix (Fin 2) (Fin 2) ℂ

/-- `n·σ` for a vector `n` in three distance coordinates. -/
def spin (n : Fin 3 → ℝ) : M :=
  !![(n 2 : ℂ), (n 0 : ℂ) - (n 1 : ℂ) * Complex.I;
     (n 0 : ℂ) + (n 1 : ℂ) * Complex.I, -(n 2 : ℂ)]

/-- The Pauli matrix `σ_i`. -/
def sigma (i : Fin 3) : M := spin (Pi.single i 1)

/-- The vector of the three readings `u†σ_iu`, in closed form. -/
def bloch (u : Fin 2 → ℂ) : Fin 3 → ℝ :=
  ![2 * ((star (u 0)) * u 1).re, 2 * ((star (u 0)) * u 1).im,
    Complex.normSq (u 0) - Complex.normSq (u 1)]

/-- Euclidean length in three distance coordinates. -/
def len (p : Fin 3 → ℝ) : ℝ := Real.sqrt (p ⬝ᵥ p)

/-- The direction `p̂ = p / |p|`. -/
def unitDir (p : Fin 3 → ℝ) : Fin 3 → ℝ := (len p)⁻¹ • p

/-- DERIVED (mathematics): `u†σ_iu` is the `i`th entry of `bloch u`. -/
lemma bloch_eq (u : Fin 2 → ℂ) (i : Fin 3) :
    star u ⬝ᵥ (sigma i *ᵥ u) = ((bloch u i : ℝ) : ℂ) := by
  fin_cases i <;> apply Complex.ext <;>
    simp [sigma, spin, bloch, Matrix.mulVec, dotProduct, Fin.sum_univ_two,
      Complex.mul_re, Complex.mul_im, Complex.normSq_apply] <;> ring

/-- DERIVED (mathematics): `p·p` in coordinates. -/
lemma dot_self_three (p : Fin 3 → ℝ) : p ⬝ᵥ p = p 0 ^ 2 + p 1 ^ 2 + p 2 ^ 2 := by
  simp [dotProduct, Fin.sum_univ_three]; ring

/-- DERIVED (mathematics): `p·p > 0` for every `p ≠ 0`. -/
lemma dot_self_pos {p : Fin 3 → ℝ} (hp : p ≠ 0) : 0 < p ⬝ᵥ p := by
  rw [dot_self_three]
  by_contra h
  push Not at h
  have h0 : p 0 ^ 2 = 0 := by nlinarith [sq_nonneg (p 0), sq_nonneg (p 1), sq_nonneg (p 2)]
  have h1 : p 1 ^ 2 = 0 := by nlinarith [sq_nonneg (p 0), sq_nonneg (p 1), sq_nonneg (p 2)]
  have h2 : p 2 ^ 2 = 0 := by nlinarith [sq_nonneg (p 0), sq_nonneg (p 1), sq_nonneg (p 2)]
  apply hp
  funext i
  fin_cases i
  · simpa using h0
  · simpa using h1
  · simpa using h2

/-- DERIVED (mathematics): `p̂` is a unit vector for every `p ≠ 0`. -/
lemma unitDir_sq {p : Fin 3 → ℝ} (hp : p ≠ 0) :
    unitDir p 0 ^ 2 + unitDir p 1 ^ 2 + unitDir p 2 ^ 2 = 1 := by
  have hpos := dot_self_pos hp
  have hl : len p ^ 2 = p ⬝ᵥ p := Real.sq_sqrt hpos.le
  have hl0 : len p ≠ 0 := by
    intro h; rw [h] at hl; linarith
  have : unitDir p 0 ^ 2 + unitDir p 1 ^ 2 + unitDir p 2 ^ 2 = (len p)⁻¹ ^ 2 * (p ⬝ᵥ p) := by
    rw [dot_self_three]; simp [unitDir]; ring
  rw [this, ← hl]
  field_simp

/-- DERIVED (mathematics): an orthogonal `R` keeps the length of every vector. -/
lemma dot_orth (R : Matrix (Fin 3) (Fin 3) ℝ) (hO : Rᵀ * R = 1) (p : Fin 3 → ℝ) :
    (R *ᵥ p) ⬝ᵥ (R *ᵥ p) = p ⬝ᵥ p := by
  rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.mulVec_mulVec, hO,
    Matrix.one_mulVec]

/-- The core algebra of `handed_reading`, on a unit direction `n`. -/
lemma handed_core (u : Fin 2 → ℂ)
    (hu : Complex.normSq (u 0) + Complex.normSq (u 1) = 1)
    (Q : ℝ) (hQ : 0 < Q) (n S S' : Fin 3 → ℝ)
    (hn : n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2 = 1)
    (hP4 : S = (Q/2) • bloch u) (R : Matrix (Fin 3) (Fin 3) ℝ)
    (hO : Rᵀ * R = 1) (hP13 : S' = R.det • (R *ᵥ S)) :
    spin n * spin n = 1 ∧ (spin n).IsHermitian ∧ (spin n).trace = 0 ∧
    star u ⬝ᵥ ((spin n) *ᵥ u) = (((2/Q)*(S ⬝ᵥ n) : ℝ) : ℂ) ∧
    (2/Q)*(S ⬝ᵥ n) ∈ Set.Icc (-1) 1 ∧
    (∀ e : ℂ, e^2 = 1 → ∃ v ≠ 0, spin n *ᵥ v = e • v) ∧
    (2/Q)*(S' ⬝ᵥ (R *ᵥ n)) = R.det*((2/Q)*(S ⬝ᵥ n)) := by
  have hc : (n 0 : ℂ)^2 + (n 1 : ℂ)^2 + (n 2 : ℂ)^2 = 1 := by exact_mod_cast hn
  have hS : 2/Q*(S ⬝ᵥ n) = bloch u ⬝ᵥ n := by
    rw [hP4, smul_dotProduct, smul_eq_mul]; field_simp
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · ext a b
    fin_cases a <;> fin_cases b <;> simp [Matrix.mul_apply, Fin.sum_univ_two, spin]
      <;> grind +ring [Complex.I_mul_I]
  · ext a b; fin_cases a <;> fin_cases b <;> simp [Matrix.conjTranspose_apply, spin]
    ring
  · simp [Matrix.trace, Fin.sum_univ_two, spin]
  · rw [hS]; apply Complex.ext <;>
      simp [Matrix.mulVec, dotProduct, Fin.sum_univ_succ, bloch, spin,
        Complex.mul_re, Complex.mul_im, Complex.normSq_apply] <;> ring
  · have hb : (bloch u 0)^2 + (bloch u 1)^2 + (bloch u 2)^2 = 1 := by
      calc
        _ = (Complex.normSq (u 0) + Complex.normSq (u 1))^2 := by
          simp [bloch, Complex.mul_re, Complex.mul_im, Complex.normSq_apply]; ring
        _ = 1 := by rw [hu]; norm_num
    rw [hS]; simp only [Set.mem_Icc, dotProduct, Fin.sum_univ_three]
    constructor
    · nlinarith [sq_nonneg (bloch u 0+n 0), sq_nonneg (bloch u 1+n 1), sq_nonneg (bloch u 2+n 2)]
    · nlinarith [sq_nonneg (bloch u 0-n 0), sq_nonneg (bloch u 1-n 1), sq_nonneg (bloch u 2-n 2)]
  · intro e he
    have hd : (spin n - e • (1 : M)).det = 0 := by
      simp [Matrix.det_fin_two, spin]; grind +ring [Complex.I_mul_I]
    obtain ⟨v,hv,hh⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hd
    exact ⟨v,hv,sub_eq_zero.mp (by simpa only [Matrix.sub_mulVec, Matrix.smul_mulVec,
      Matrix.one_mulVec] using hh)⟩
  · rw [hP13, smul_dotProduct, smul_eq_mul, ← Matrix.vecMul_transpose R S,
      ← Matrix.dotProduct_mulVec, Matrix.mulVec_mulVec, hO, Matrix.one_mulVec]; ring

/-- HAND C1 `handed_reading` (§§3.1, 3.2). For every unit doublet `u` (`u†u = 1`), every
`Q > 0`, every centre momentum `p ≠ 0` in three distance coordinates and every `R ∈ O(3)`:
(i) `N = p̂·σ` has `N² = 1`, `N† = N`, `tr N = 0`; the reading `h = u†Nu` equals
`(2/Q) S·p̂` and lies in `[−1, 1]`; `+1` and `−1` are each an eigenvalue of `N`;
(ii) `R p ≠ 0`, `(Rp)^ = R p̂`, and after `R` the reading is `(det R) · h`.

Premises (named hypotheses): `hP4`, the rotation charge `S_i = (Q/2) u†σ_iu` of the
doublet (P4: spin M1, A1 to A4; DEF S-1's OPL-0177): UNTRACED. The centre momentum `p`
(P7: spin G2, inertia IP1 to IP4): UNTRACED, entering as the input `p`. `hP13`, the lift
`S ↦ (det R) R S` of the physical mirror (P13): UNTRACED. Every other step is mathematics
(DERIVED); the Pauli algebra is E3's (`doublet_vector_square` gives the same unit length). -/
theorem handed_reading (u : Fin 2 → ℂ) (hu : star u ⬝ᵥ u = 1) (Q : ℝ) (hQ : 0 < Q)
    (S : Fin 3 → ℝ) (hP4 : ∀ i, (S i : ℂ) = (Q / 2 : ℂ) * (star u ⬝ᵥ (sigma i *ᵥ u)))
    (p : Fin 3 → ℝ) (hp : p ≠ 0)
    (R : Matrix (Fin 3) (Fin 3) ℝ) (hO : Rᵀ * R = 1)
    (S' : Fin 3 → ℝ) (hP13 : S' = R.det • (R *ᵥ S)) :
    spin (unitDir p) * spin (unitDir p) = 1 ∧ (spin (unitDir p)).IsHermitian ∧
    (spin (unitDir p)).trace = 0 ∧
    star u ⬝ᵥ (spin (unitDir p) *ᵥ u) = (((2 / Q) * (S ⬝ᵥ unitDir p) : ℝ) : ℂ) ∧
    (2 / Q) * (S ⬝ᵥ unitDir p) ∈ Set.Icc (-1) 1 ∧
    (∀ e : ℂ, e ^ 2 = 1 → ∃ v ≠ 0, spin (unitDir p) *ᵥ v = e • v) ∧
    R *ᵥ p ≠ 0 ∧ unitDir (R *ᵥ p) = R *ᵥ unitDir p ∧
    (2 / Q) * (S' ⬝ᵥ unitDir (R *ᵥ p)) = R.det * ((2 / Q) * (S ⬝ᵥ unitDir p)) := by
  have hu' : Complex.normSq (u 0) + Complex.normSq (u 1) = 1 := by
    have h := congrArg Complex.re hu
    simp only [dotProduct, Fin.sum_univ_two, Pi.star_apply, Complex.add_re, Complex.mul_re,
      Complex.star_def, Complex.conj_re, Complex.conj_im, Complex.one_re] at h
    rw [Complex.normSq_apply, Complex.normSq_apply]; linarith
  have hS : S = (Q / 2) • bloch u := by
    funext i
    have h := hP4 i
    rw [bloch_eq] at h
    simp only [Pi.smul_apply, smul_eq_mul]
    exact_mod_cast h
  have hRp : R *ᵥ p ≠ 0 := by
    intro h
    apply hp
    have : Rᵀ *ᵥ (R *ᵥ p) = p := by rw [Matrix.mulVec_mulVec, hO, Matrix.one_mulVec]
    rw [← this, h, Matrix.mulVec_zero]
  have hlen : len (R *ᵥ p) = len p := by rw [len, len, dot_orth R hO]
  have hdir : unitDir (R *ᵥ p) = R *ᵥ unitDir p := by
    rw [unitDir, unitDir, hlen, Matrix.mulVec_smul]
  obtain ⟨c1, c2, c3, c4, c5, c6, c7⟩ :=
    handed_core u hu' Q hQ (unitDir p) S S' (unitDir_sq hp) hS R hO hP13
  exact ⟨c1, c2, c3, c4, c5, c6, hRp, hdir, by rw [hdir]; exact c7⟩

/-- HAND C2 `one_phase_on_any_clock` (§3.3). For every clock rate `q` continuous at every
real time, every real `ω₀`, every initial doublet `u₀` and every history `u` defined at every
real time: `u` solves `u(0) = u₀`, `u′ = −iω₀ q u` exactly when
`u(t) = exp(−iω₀ ∫₀ᵗ q) u₀` at every `t` (existence and uniqueness), so both components
advance by one phase at any changing rate.

Premises: `q` is a named continuous function and nothing more (the clock factor
`q = f/γ` is Claude's, general relativity: not used here). The equation of motion
`u′ = −iω₀ q u`, the centre's proper-time action (spin G2): UNTRACED, entering as the
left side of the equivalence. DERIVED: the integrating factor. -/
theorem one_phase_on_any_clock {q : ℝ → ℝ} (hq : Continuous q) (ω : ℝ) (u₀ : Fin 2 → ℂ)
    (u : ℝ → Fin 2 → ℂ) :
    (u 0 = u₀ ∧ ∀ t j, HasDerivAt (fun x => u x j) (-Complex.I * ω * q t * u t j) t) ↔
      ∀ t, u t = Complex.exp (-Complex.I * ω * (∫ x in (0:ℝ)..t, q x)) • u₀ := by
  constructor
  · rintro ⟨hInitial, hG2⟩ t
    let a : ℝ → ℂ := fun x => Complex.I * ω * (∫ y in (0:ℝ)..x, q y)
    funext j
    have d (x : ℝ) : HasDerivAt (fun y => Complex.exp (a y) * u y j) 0 x := by
      have da := ((hq.integral_hasStrictDerivAt 0 x).hasDerivAt.ofReal_comp.const_mul
        (Complex.I * ω)).cexp
      convert da.mul (hG2 x j) using 1
      ring
    have h := is_const_of_deriv_eq_zero (fun x => (d x).differentiableAt)
      (fun x => (d x).deriv) t 0
    have h0 : a 0 = 0 := by simp [a]
    rw [h0, Complex.exp_zero, one_mul, hInitial] at h
    change u t j = Complex.exp _ * u₀ j
    rw [← h, ← mul_assoc, ← Complex.exp_add]
    simp [a, neg_mul]
  · intro h
    refine ⟨by simpa using h 0, fun t j => ?_⟩
    have hu : (fun x => u x j) =
        fun x => Complex.exp (-Complex.I * ω * (∫ y in (0:ℝ)..x, q y)) * u₀ j := by
      funext x; rw [h x]; rfl
    rw [hu, h t]
    have da := ((hq.integral_hasStrictDerivAt 0 t).hasDerivAt.ofReal_comp.const_mul
      (-Complex.I * ω)).cexp
    convert da.mul_const (u₀ j) using 1
    simp only [Pi.smul_apply, smul_eq_mul]
    ring

namespace HandBoost

/-- Half the Pauli matrix on the specified axis. -/
def J (i : Fin 3) : M := (1/2 : ℂ) • sigma i
/-- Matrix commutator. -/
def bracket (A B : M) := A * B - B * A
/-- The contraction `Σ_k ε_{ijk} V_k`. -/
def epsilonAction (V : Fin 3 → M) (i j : Fin 3) : M :=
  ![![0, V 2, -V 1], ![-V 2, 0, V 0], ![V 1, -V 0, 0]] i j

/-- DERIVED (mathematics): every triple of complex two-by-two matrices satisfying the two
bracket systems is `±i J`. -/
theorem generator_pairs (K : Fin 3 → M)
    (hJ : ∀ i j, bracket (J i) (K j) = Complex.I • epsilonAction K i j)
    (hK : ∀ i j, bracket (K i) (K j) = -Complex.I • epsilonAction J i j) :
    (∀ i, K i = Complex.I • J i) ∨ (∀ i, K i = -Complex.I • J i) := by
  have hz := hJ 2 2
  have h01 := congrFun (congrFun hz 0) 1
  have h10 := congrFun (congrFun hz 1) 0
  norm_num [epsilonAction, J, sigma, spin, Pi.single_apply, bracket, Matrix.mul_apply,
    Fin.sum_univ_two] at h01 h10
  simp [Matrix.vecMul, dotProduct, Fin.sum_univ_two] at h01 h10
  have ht := congrArg Matrix.trace (hJ 0 1)
  simp only [bracket, Matrix.trace_sub, Matrix.trace_mul_comm (J 0) (K 1), sub_self,
    Matrix.trace_smul] at ht
  simp [epsilonAction, Matrix.trace, Fin.sum_univ_two] at ht
  let c := K 2 0 0
  have hZ : K 2 = c • sigma 2 := by
    ext a b
    fin_cases a <;> fin_cases b <;> simp [sigma, spin, c] <;> grind +ring
  have hX := hJ 1 2
  have hY := hJ 0 2
  rw [hZ] at hX hY
  have hxy : ∀ i : Fin 3, K i = c • sigma i := by
    intro i
    fin_cases i
    · ext a b
      have h := congrFun (congrFun hX a) b
      fin_cases a <;> fin_cases b <;>
        norm_num [epsilonAction, bracket, J, sigma, spin, Pi.single_apply,
          Matrix.mul_apply, Fin.sum_univ_two] at h ⊢ <;> grind +ring [Complex.I_mul_I]
    · ext a b
      have h := congrFun (congrFun hY a) b
      fin_cases a <;> fin_cases b <;>
        norm_num [epsilonAction, bracket, J, sigma, spin, Pi.single_apply,
          Matrix.mul_apply, Fin.sum_univ_two] at h ⊢ <;> grind +ring [Complex.I_mul_I]
    · exact hZ
  have hh := congrFun (congrFun (hK 0 1) 0) 0
  rw [hxy 0, hxy 1] at hh
  norm_num [epsilonAction, bracket, J, sigma, spin, Pi.single_apply, Matrix.mul_apply,
    Fin.sum_univ_two] at hh
  have hsign : (c - Complex.I/2) * (c + Complex.I/2) = 0 := by
    grind +ring [Complex.I_mul_I]
  rcases mul_eq_zero.mp hsign with hs | hs
  · left
    intro i
    rw [hxy, J, smul_smul, sub_eq_zero.mp hs]
    congr 1
    ring
  · right
    intro i
    rw [hxy, J, smul_smul]
    congr 1
    grind +ring

/-- DERIVED (mathematics): either common sign `s` with `s² = −1` satisfies both bracket
systems. -/
theorem generator_examples (s : ℂ) (hs : s^2 = -1) (i j : Fin 3) :
    bracket (J i) (s • J j) = Complex.I • epsilonAction (fun k ↦ s • J k) i j ∧
    bracket (s • J i) (s • J j) = -Complex.I • epsilonAction J i j := by
  constructor <;> ext a b <;> fin_cases i <;> fin_cases j <;> fin_cases a <;> fin_cases b <;>
    norm_num [epsilonAction, bracket, J, sigma, spin, Pi.single_apply, Matrix.mul_apply,
      Fin.sum_univ_two] <;>
    grind +ring [Complex.I_mul_I]

open scoped MatrixOrder ComplexOrder
/-- Congruence action `X ↦ A X A†` of a change of observer on a Hermitian matrix. -/
def push (A P : M) := A * P * Aᴴ
/-- The doublet map `W = L(Ap)⁻¹ A L(p)` built from the positive square roots. -/
def W (A P : M) := (CFC.sqrt (push A P))⁻¹ * A * CFC.sqrt P
/-- DERIVED (mathematics): a determinant-one congruence keeps a unit determinant. -/
theorem push_det (A P : M) (hA : A.det = 1) (hP : P.det = 1) :
    (push A P).det = 1 := by simp [push, Matrix.det_mul, Matrix.det_conjTranspose, hA, hP]
/-- DERIVED (mathematics): determinant of the positive square root. -/
theorem root_det (P : M) (hp : P.PosSemidef) (hd : P.det = 1) : (CFC.sqrt P).det = 1 := by
  rw [hp.det_sqrt, hd, RCLike.sqrt_one]
/-- DERIVED (mathematics): `W` is special unitary for every positive determinant-one `P`. -/
theorem W_special (A P : M) (hp : P.PosSemidef) (hA : A.det = 1) (hP : P.det = 1) :
    W A P ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ := by
  let Q := push A P
  have hq : Q.PosSemidef := hp.mul_mul_conjTranspose_same A
  have hdq := root_det Q hq (push_det A P hA hP)
  have hunit : IsUnit (CFC.sqrt Q).det := hdq ▸ isUnit_one
  have hL : (CFC.sqrt P)ᴴ = CFC.sqrt P := (CFC.sqrt_nonneg P).posSemidef.isHermitian.eq
  have hL' : (CFC.sqrt Q)ᴴ = CFC.sqrt Q := (CFC.sqrt_nonneg Q).posSemidef.isHermitian.eq
  apply Matrix.mem_specialUnitaryGroup_iff.mpr
  constructor
  · apply Matrix.mem_unitaryGroup_iff.mpr
    change (((CFC.sqrt Q)⁻¹ * A) * CFC.sqrt P) * (((CFC.sqrt Q)⁻¹ * A) * CFC.sqrt P)ᴴ = 1
    simp only [Matrix.conjTranspose_mul, Matrix.conjTranspose_nonsing_inv, hL, hL']
    calc
      _ = (CFC.sqrt Q)⁻¹ * (A * ((CFC.sqrt P)^2) * Aᴴ) * (CFC.sqrt Q)⁻¹ := by
        simp only [sq, Matrix.mul_assoc]
      _ = (CFC.sqrt Q)⁻¹ * (CFC.sqrt Q * CFC.sqrt Q) * (CFC.sqrt Q)⁻¹ := by
        rw [CFC.sq_sqrt P hp.nonneg, ← sq, CFC.sq_sqrt Q hq.nonneg]
        rfl
      _ = 1 := by simp only [← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hunit,
          Matrix.one_mul, Matrix.mul_nonsing_inv _ hunit]
  · change (((CFC.sqrt Q)⁻¹ * A) * CFC.sqrt P).det = 1
    simp [Matrix.det_mul, Matrix.det_nonsing_inv, hdq, hA, root_det P hp hP]
/-- DERIVED (mathematics): ordered composition `W(BA, p) = W(B, Ap) W(A, p)`. -/
theorem W_comp (B A P : M) (hp : P.PosSemidef) (hA : A.det = 1) (hP : P.det = 1) :
    W (B * A) P = W B (push A P) * W A P := by
  have he : push (B * A) P = push B (push A P) := by
    simp [push, Matrix.mul_assoc]
  have hd := root_det _ (hp.mul_mul_conjTranspose_same A) (push_det A P hA hP)
  have hu : IsUnit (CFC.sqrt (push A P)).det := hd ▸ isUnit_one
  simp only [W, he]
  symm
  calc
    _ = (CFC.sqrt (push B (push A P)))⁻¹ * B *
        (CFC.sqrt (push A P) * (CFC.sqrt (push A P))⁻¹) * A * CFC.sqrt P := by
          simp only [Matrix.mul_assoc]
    _ = _ := by simp only [Matrix.mul_nonsing_inv _ hu, Matrix.mul_one, Matrix.mul_assoc]
open scoped MatrixOrder ComplexOrder Matrix.Norms.L2Operator
/-- Exponential along a fixed matrix axis, with real rapidity. -/
def axisExp (N : M) (t : ℝ) : M := NormedSpace.exp (t • N)
/-- DERIVED (mathematics): composition along one axis. -/
theorem axisExp_add (N : M) (t r : ℝ) : axisExp N (t + r) = axisExp N t * axisExp N r := by
  unfold axisExp
  rw [add_smul, Matrix.exp_add_of_commute _ _ (((Commute.refl N).smul_left t).smul_right r)]
/-- DERIVED (mathematics): the exponential of a Hermitian matrix is positive. -/
theorem axisExp_pos (N : M) (hN : N.IsHermitian) (t : ℝ) : 0 ≤ axisExp N t := by
  exact ((hN.smul (IsSelfAdjoint.all t)).isSelfAdjoint).exp_nonneg
/-- DERIVED (mathematics): the positive square root is the exponential at half rapidity. -/
theorem axisExp_root (N : M) (hN : N.IsHermitian) (t : ℝ) :
    CFC.sqrt (axisExp N t) = axisExp N (t/2) := by
  apply (CFC.sqrt_eq_iff _ _ (axisExp_pos N hN _) (axisExp_pos N hN _)).mpr
  rw [← axisExp_add, show t/2 + t/2 = t by ring]
/-- DERIVED (mathematics): a change along the same axis acts as the identity on the
doublet, at every rapidity of either sign. -/
theorem axisExp_collinear (N : M) (hN : N.IsHermitian) (t r : ℝ) :
    W (axisExp N (r/2)) (axisExp N t) = 1 := by
  have hh : (axisExp N (r/2))ᴴ = axisExp N (r/2) :=
    (axisExp_pos N hN _).posSemidef.isHermitian.eq
  have hp : push (axisExp N (r/2)) (axisExp N t) = axisExp N (r+t) := by
    rw [push, hh, ← axisExp_add, ← axisExp_add]
    congr 1
    ring
  rw [W, hp, axisExp_root _ hN, axisExp_root _ hN, Matrix.mul_assoc, ← axisExp_add,
    show r / 2 + t / 2 = (r+t)/2 by ring]
  exact Matrix.nonsing_inv_mul _ ((Matrix.isUnit_iff_isUnit_det _).mp (Matrix.isUnit_exp _))
/-- `P(p) = (H 1 + k N)/E`, with `k = C|p|` along the unit axis `N = p̂·σ`. -/
def momentumMatrix (H E k : ℝ) (N : M) : M :=
  ((H/E : ℝ) : ℂ) • (1 : M) + ((k/E : ℝ) : ℂ) • N

/-- DERIVED (mathematics): `det P = (H/E)² − (k/E)²` on a unit axis. -/
theorem momentum_det (H E k : ℝ) (n : Fin 3 → ℝ) (hn : n 0^2 + n 1^2 + n 2^2 = 1) :
    (momentumMatrix H E k (spin n)).det = (((H/E)^2 - (k/E)^2 : ℝ) : ℂ) := by
  have hc : (n 0 : ℂ)^2 + (n 1 : ℂ)^2 + (n 2 : ℂ)^2 = 1 := by exact_mod_cast hn
  simp [momentumMatrix, spin, Matrix.det_fin_two]
  linear_combination (-(k : ℂ)^2 / (E : ℂ)^2) * hc +
    ((E : ℂ)⁻¹ ^ 2 * (k : ℂ) ^ 2 * (n 1 : ℂ) ^ 2) * Complex.I_sq

/-- HAND C3 `two_boost_actions` (§§3.2 to 3.4).
(i) For every triple `K` of complex two-by-two matrices: `[J_i, K_j] = iε_{ijk}K_k` and
`[K_i, K_j] = −iε_{ijk}J_k` hold exactly when `K_i = s(i/2)σ_i` for one `s = ±1`: exactly two
boost actions on the doublet.
(ii) For every unit axis `n`, every `H > 0`, `E > 0`, `k` with `det P = 1`, where
`P = (H 1 + k n·σ)/E`: with `η = arsinh(k/E)`, `cosh η = H/E`, `sinh η = k/E`,
`tanh η = k/H`; `P` is positive definite, `P = exp(ηN)` and `L = P^{1/2} = exp(ηN/2)`; for
every `A ∈ SL(2,ℂ)` acting by `P′ = A P A†`, `W = L(Ap)⁻¹ A L(p)` is unitary with
`det W = 1`, and `W(BA, p) = W(B, Ap) W(A, p)` for every `B`; every change along the same
axis, `A = exp(rN/2)`, gives `W = 1`.

Premises (named hypotheses): the brackets of (i), read as the Lorentz algebra of changes
of observer: IMPORT P6 (C4, Claude's, would derive them); `hP6`, the frame action
`P′ = A P A†`: IMPORT P6; the identification of the doublet on which the action is read:
M1, UNTRACED (it enters only through reading `W` as acting on `u`). `det P = 1`, read as
H² = C²|p|² + E_rest², is the energy–momentum relation of local special relativity: part of
P6's IMPORT (AS-L, until C4). The definition of `W` carries the congruence P ↦ A P A† (P6,
IMPORT) in every clause of (ii), not only where `hP6` names P′. The hypothesis `det P = 1`
is named `hP6det` for that label. Every step is mathematics (DERIVED). -/
theorem two_boost_actions :
    (∀ K : Fin 3 → M,
      ((∀ i j, bracket (J i) (K j) = Complex.I • epsilonAction K i j) ∧
        (∀ i j, bracket (K i) (K j) = -Complex.I • epsilonAction J i j)) ↔
      ∃ s : ℂ, (s = 1 ∨ s = -1) ∧ ∀ i, K i = (s * (Complex.I / 2)) • sigma i) ∧
    (∀ (n : Fin 3 → ℝ), n 0^2 + n 1^2 + n 2^2 = 1 → ∀ H E k : ℝ, 0 < E → 0 < H →
      (hP6det : (momentumMatrix H E k (spin n)).det = 1) →
      Real.cosh (Real.arsinh (k/E)) = H/E ∧ Real.sinh (Real.arsinh (k/E)) = k/E ∧
      Real.tanh (Real.arsinh (k/E)) = k/H ∧
      (momentumMatrix H E k (spin n)).PosDef ∧
      momentumMatrix H E k (spin n) = axisExp (spin n) (Real.arsinh (k/E)) ∧
      CFC.sqrt (momentumMatrix H E k (spin n)) = axisExp (spin n) (Real.arsinh (k/E) / 2) ∧
      (∀ A P' : M, A.det = 1 → (hP6 : P' = push A (momentumMatrix H E k (spin n))) →
        W A (momentumMatrix H E k (spin n)) ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ ∧
        ∀ B : M, W (B * A) (momentumMatrix H E k (spin n)) =
          W B P' * W A (momentumMatrix H E k (spin n))) ∧
      ∀ r : ℝ, W (axisExp (spin n) (r/2)) (momentumMatrix H E k (spin n)) = 1) := by
  refine ⟨fun K => ⟨fun ⟨hJ, hK⟩ => ?_, fun ⟨s, hs, hK⟩ => ?_⟩, ?_⟩
  · rcases generator_pairs K hJ hK with h | h
    · refine ⟨1, Or.inl rfl, fun i => ?_⟩
      rw [h i, J, smul_smul]; congr 1; ring
    · refine ⟨-1, Or.inr rfl, fun i => ?_⟩
      rw [h i, J, smul_smul]; congr 1; ring
  · have hKJ : K = fun k => (s * Complex.I) • J k := by
      funext k; rw [hK k, J, smul_smul]; congr 1; ring
    have hs2 : (s * Complex.I) ^ 2 = -1 := by
      rcases hs with rfl | rfl <;> simp [Complex.I_sq]
    subst hKJ
    exact ⟨fun i j => (generator_examples _ hs2 i j).1,
      fun i j => (generator_examples _ hs2 i j).2⟩
  · intro n hn H E k hE hH hdet
    let N := spin n
    have hN : N.IsHermitian := by
      ext a b
      fin_cases a <;> fin_cases b <;> simp [N, Matrix.conjTranspose_apply, spin]
      ring
    have hc : (n 0 : ℂ)^2 + (n 1 : ℂ)^2 + (n 2 : ℂ)^2 = 1 := by exact_mod_cast hn
    have hsq : N ^ 2 = 1 := by
      ext a b
      fin_cases a <;> fin_cases b <;> simp [N, sq, Matrix.mul_apply, Fin.sum_univ_two, spin]
        <;> grind +ring [Complex.I_mul_I]
    have hreal : (H/E)^2 - (k/E)^2 = 1 := by
      have h := hdet
      rw [momentum_det H E k n hn] at h
      exact_mod_cast h
    set η := Real.arsinh (k/E) with hη
    have hsh : Real.sinh η = k/E := Real.sinh_arsinh _
    have hch : Real.cosh η = H/E := by
      rw [hη, Real.cosh_arsinh]
      have : 1 + (k/E)^2 = (H/E)^2 := by linarith
      rw [this, Real.sqrt_sq (by positivity)]
    have hth : Real.tanh η = k/H := by
      rw [Real.tanh_eq_sinh_div_cosh, hsh, hch]
      field_simp
    have he : momentumMatrix H E k N = axisExp N η := by
      rw [momentumMatrix, ← hch, ← hsh, axisExp, RCLike.real_smul_eq_coe_smul (K := ℂ),
        exp_involution _ hsq, Complex.ofReal_cosh, Complex.ofReal_sinh]
      rfl
    have hd : (momentumMatrix H E k N).det = 1 := hdet
    have hpos : (momentumMatrix H E k N).PosSemidef := he ▸ (axisExp_pos N hN η).posSemidef
    refine ⟨hch, hsh, hth, hpos.posDef_iff_det_ne_zero.mpr (hd ▸ one_ne_zero), he,
      he ▸ axisExp_root N hN η, ?_, ?_⟩
    · intro A P' hA hP6
      refine ⟨W_special _ _ hpos hA hd, fun B => ?_⟩
      rw [hP6]
      exact W_comp _ _ _ hpos hA hd
    · intro r
      rw [he]
      exact axisExp_collinear N hN η r

/-- Instance of `two_boost_actions`: both common signs `s = ±1` give boost generators
`K_i = ±(i/2)σ_i` satisfying both bracket systems. -/
theorem opposite_generator_test (s : ℂ) (hs : s = 1 ∨ s = -1) :
    (∀ i j, bracket (J i) ((fun k => (s * (Complex.I / 2)) • sigma k) j) =
      Complex.I • epsilonAction (fun k => (s * (Complex.I / 2)) • sigma k) i j) ∧
    (∀ i j, bracket ((fun k => (s * (Complex.I / 2)) • sigma k) i)
      ((fun k => (s * (Complex.I / 2)) • sigma k) j) = -Complex.I • epsilonAction J i j) :=
  (two_boost_actions.1 _).mpr ⟨s, hs, fun _ => rfl⟩

/-- Instance of `two_boost_actions`: the test "collinear A gives W = 1", at every rapidity
`r` of the change and every momentum on the axis. -/
theorem collinear_test (n : Fin 3 → ℝ) (hn : n 0^2 + n 1^2 + n 2^2 = 1) (H E k : ℝ)
    (hE : 0 < E) (hH : 0 < H) (hdet : (momentumMatrix H E k (spin n)).det = 1) (r : ℝ) :
    W (axisExp (spin n) (r/2)) (momentumMatrix H E k (spin n)) = 1 :=
  (two_boost_actions.2 n hn H E k hE hH hdet).2.2.2.2.2.2.2 r

end HandBoost

/-! ### HAND C5: the boosted shares -/

/-- DERIVED (mathematics): the norm of an eigenvector of an involution after
`exp(t N)`, at every `t`. -/
lemma boost_norm {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    [CompleteSpace E] (N : E →L[ℂ] E) (hN : N^2 = 1) (u : E) (l : ℝ)
    (hl : l = 1 ∨ l = -1) (hEig : N u = (l:ℂ) • u) (t : ℝ) :
    ‖NormedSpace.exp ((t:ℂ) • N) u‖^2 = Real.exp (2*l*t)*‖u‖^2 := by
  rw [exp_involution N hN, add_apply]
  simp only [smul_apply, one_apply_eq_self, hEig, smul_smul]
  rw [← add_smul]
  have h : Complex.cosh t + Complex.sinh t * (l:ℂ) = Complex.exp ((l*t:ℝ):ℂ) := by
    rcases hl with rfl|rfl
    · simp [Complex.cosh_add_sinh]
    · simp [← sub_eq_add_neg, Complex.cosh_sub_sinh]
  rw [h, ← Complex.ofReal_exp, norm_smul, Complex.norm_real, Real.norm_eq_abs,
    abs_of_pos (Real.exp_pos _), mul_pow, sq (Real.exp _), ← Real.exp_add]
  congr 2; ring

/-- DERIVED (mathematics): the unpolarized share formula, for both signs. -/
lemma share_formula (s l η : ℝ) (hs : s = 1 ∨ s = -1) (hl : l = 1 ∨ l = -1) :
    Real.exp (s*l*η)/(Real.exp (s*l*η)+Real.exp (-(s*l*η))) = (1+s*l*Real.tanh η)/2 := by
  rcases hs with rfl|rfl <;> rcases hl with rfl|rfl <;>
    simp only [one_mul, neg_one_mul, neg_neg, Real.tanh_eq] <;>
    field_simp [show 0 < Real.exp η+Real.exp (-η) by positivity,
      show 0 < Real.exp (-η)+Real.exp η by positivity] <;> ring

namespace HandResponse

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
open scoped ComplexInnerProductSpace
/-- Sum of the two squared source norms. -/
def strength (u v : E) := ‖u‖^2 + ‖v‖^2
/-- `G`: the signed difference of source strengths over their sum. -/
def gain (u v : E) := (‖v‖^2 - ‖u‖^2) / strength u v
/-- `b`: the real part of the source correlation over the total source strength. -/
def overlap (u v : E) := 2 * (inner ℂ u v).re / strength u v
/-- `I_λ = ‖e^{−λη/2} v₋ + e^{λη/2} v₊‖²` with `t = λη`, `u = v₋`, `v = v₊`. -/
def intensity (u v : E) (t : ℝ) := ‖(Real.exp (-t/2) : ℂ) • u + (Real.exp (t/2) : ℂ) • v‖^2
/-- `P∥ = (I₊ − I₋)/(I₊ + I₋)` at rapidity `t`. -/
def Ppar (u v : E) (t : ℝ) :=
  (intensity u v t - intensity u v (-t)) / (intensity u v t + intensity u v (-t))
/-- The response curve `Gβ/(1 + b√(1 − β²))` in the speed variable `β`. -/
def response (G b β : ℝ) := G * β / (1 + b * Real.sqrt (1 - β^2))
/-- DERIVED (mathematics): expansion of the squared norm on every complex inner product
space. -/
theorem intensity_formula (u v : E) (t : ℝ) :
    intensity u v t = Real.exp (-t) * ‖u‖^2 + 2 * (inner ℂ u v).re + Real.exp t * ‖v‖^2 := by
  have he (x : ℝ) : Real.exp (x/2)^2 = Real.exp x := by
    rw [sq, ← Real.exp_add, show x / 2 + x / 2 = x by ring]
  have hcross : Real.exp (-t/2) * Real.exp (t/2) = 1 := by
    rw [← Real.exp_add, show -t / 2 + t / 2 = 0 by ring, Real.exp_zero]
  rw [intensity, norm_add_sq (𝕜 := ℂ)]
  simp only [inner_smul_left, inner_smul_right, norm_smul, Complex.norm_real, Real.norm_eq_abs,
    abs_of_pos (Real.exp_pos _), mul_pow, he, RCLike.re_to_complex, Complex.conj_ofReal,
    Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul,
    sub_zero]
  grind +ring
/-- DERIVED (mathematics): `G² + b² ≤ 1`, from the complex Cauchy–Schwarz inequality. -/
theorem gain_disk (u v : E) (hs : 0 < strength u v) :
    gain u v ^ 2 + overlap u v ^ 2 ≤ 1 := by
  have ha : |(inner ℂ u v).re| ≤ ‖u‖ * ‖v‖ :=
    (Complex.abs_re_le_norm _).trans (norm_inner_le_norm _ _)
  have hh := sq_le_sq' (neg_le_of_abs_le ha) (le_of_abs_le ha)
  rw [gain, overlap, div_pow, div_pow, ← add_div, div_le_one (by positivity : 0 < strength u v ^ 2)]
  unfold strength
  nlinarith

/-- DERIVED (mathematics): the exact cases where the normalization `I₊ + I₋` is zero. -/
theorem total_zero (u v : E) (t : ℝ) :
    intensity u v t + intensity u v (-t) = 0 ↔
    ((u = 0 ∧ v = 0) ∨ (t = 0 ∧ u + v = 0)) := by
  by_cases h : t = 0
  · subst t
    simp [intensity]
    rintro rfl rfl
    simp
  have hex : Real.exp (-t/2) ≠ Real.exp (t/2) := fun he ↦ h (by
    have := Real.exp_injective he
    linarith)
  have hsum : (Real.exp (-t/2) : ℂ) + (Real.exp (t/2) : ℂ) ≠ 0 := by
    exact_mod_cast (by positivity : Real.exp (-t/2) + Real.exp (t/2) ≠ 0)
  constructor
  · intro hh
    have hp : intensity u v t = 0 := by
      have : 0 ≤ intensity u v (-t) := sq_nonneg _
      have : 0 ≤ intensity u v t := sq_nonneg _
      linarith
    have hm : intensity u v (-t) = 0 := by linarith
    simp only [intensity, sq_eq_zero_iff, norm_eq_zero, neg_neg] at hp hm
    have hf : ((Real.exp (-t/2) : ℂ) + (Real.exp (t/2) : ℂ)) • (u + v) = 0 := by
      simp only [smul_add, add_smul]
      linear_combination (norm := abel) hp + hm
    have hh' : u + v = 0 := (smul_eq_zero.mp hf).resolve_left hsum
    have huv : v = -u := eq_neg_of_add_eq_zero_right hh'
    have hf' : ((Real.exp (-t/2) : ℂ) - (Real.exp (t/2) : ℂ)) • u = 0 := by
      rw [sub_smul, sub_eq_add_neg]
      rw [huv, smul_neg] at hp
      exact hp
    have hu : u = 0 := (smul_eq_zero.mp hf').resolve_left (sub_ne_zero.mpr (by exact_mod_cast hex))
    exact Or.inl ⟨hu, by simp [huv, hu]⟩
  · rintro (⟨rfl,rfl⟩ | ⟨hh, _⟩)
    · simp [intensity]
    · contradiction
/-- DERIVED (mathematics): `√(1 − tanh² t) = 1/cosh t`. -/
theorem beta_complement (t : ℝ) :
    Real.sqrt (1 - Real.tanh t ^ 2) = 1 / Real.cosh t := by
  have hc := Real.cosh_pos t
  have he : 1 - Real.tanh t ^ 2 = (1 / Real.cosh t)^2 := by
    rw [Real.tanh_eq_sinh_div_cosh]
    field_simp
    nlinarith [Real.cosh_sq_sub_sinh_sq t]
  rw [he, Real.sqrt_sq (by positivity)]
/-- DERIVED (mathematics): the normalized signed reading of the family on its exact nonzero
normalization domain. -/
theorem response_formula (u v : E) (t : ℝ) (hs : 0 < strength u v)
    (hI : intensity u v t + intensity u v (-t) ≠ 0) :
    (intensity u v t - intensity u v (-t)) / (intensity u v t + intensity u v (-t)) =
    response (gain u v) (overlap u v) (Real.tanh t) := by
  have hdiff : intensity u v t - intensity u v (-t) =
      2 * Real.sinh t * (‖v‖^2 - ‖u‖^2) := by
    rw [intensity_formula, intensity_formula, neg_neg, Real.sinh_eq]
    ring
  have hsum : intensity u v t + intensity u v (-t) =
      2 * (strength u v * Real.cosh t + 2 * (inner ℂ u v).re) := by
    rw [intensity_formula, intensity_formula, Real.cosh_eq, strength, neg_neg]
    ring
  have hz : strength u v * Real.cosh t + 2 * (inner ℂ u v).re ≠ 0 :=
    fun he ↦ hI (by rw [hsum, he, mul_zero])
  have hc := Real.cosh_pos t
  have hd : 1 + (2 * (inner ℂ u v).re / strength u v) * (1 / Real.cosh t) ≠ 0 := by
    intro he
    apply hz
    field_simp at he
    linarith
  rw [hdiff, hsum, response, beta_complement, Real.tanh_eq_sinh_div_cosh, gain, overlap]
  field_simp
/-- DERIVED (mathematics): `P∥ = Gβ/(1 + b√(1 − β²))`, `β = tanh η`, at every rapidity,
for every pair of sources not both zero. -/
theorem ppar_formula (u v : E) (hs : 0 < strength u v) (t : ℝ) :
    Ppar u v t = response (gain u v) (overlap u v) (Real.tanh t) := by
  by_cases ht : t = 0
  · subst ht; simp [Ppar, response]
  · apply response_formula u v t hs
    intro h
    rcases (total_zero u v t).mp h with ⟨rfl, rfl⟩ | ⟨h0, _⟩
    · simp [strength] at hs
    · exact ht h0
/-- DERIVED (mathematics): on every nondegenerate interval of speeds in `[0, 1]`,
`Gβ/(1 + b√(1 − β²)) = −β` exactly when `G = −1` and `b = 0`. -/
theorem response_rigidity (G b l r : ℝ) (hl : 0 ≤ l) (hr : r ≤ 1) (hlr : l < r) :
    (∀ β ∈ Set.Ioo l r, response G b β = -β) ↔ G = -1 ∧ b = 0 := by
  constructor
  · intro h
    let x := (2*l + r)/3
    let y := (l + 2*r)/3
    have hx : x ∈ Set.Ioo l r := ⟨by dsimp [x]; linarith, by dsimp [x]; linarith⟩
    have hy : y ∈ Set.Ioo l r := ⟨by dsimp [y]; linarith, by dsimp [y]; linarith⟩
    have hxy : x < y := by dsimp [x,y]; linarith
    have hx0 : 0 < x := lt_of_le_of_lt hl hx.1
    have hy0 : 0 < y := lt_of_le_of_lt hl hy.1
    have hy1 : y < 1 := lt_of_lt_of_le hy.2 hr
    have hcalc (z : ℝ) (hz : z ∈ Set.Ioo l r) :
        G = -(1 + b * Real.sqrt (1 - z^2)) := by
      have eq := h z hz
      have hp := hl.trans_lt hz.1
      unfold response at eq
      have hd : 1 + b * Real.sqrt (1-z^2) ≠ 0 := by
        intro hd
        rw [hd, div_zero] at eq
        linarith
      have hh := (div_eq_iff hd).mp eq
      exact (mul_left_cancel₀ hp.ne' (show z * G = z * -(1 + b * Real.sqrt (1-z^2)) by linarith))
    have hne : Real.sqrt (1-y^2) < Real.sqrt (1-x^2) := by
      apply Real.sqrt_lt_sqrt
      · nlinarith [mul_nonneg (sub_nonneg.mpr hy1.le) (show 0 ≤ 1+y by linarith)]
      · nlinarith [mul_pos (sub_pos.mpr hxy) (show 0 < x+y by linarith)]
    have hb : b * (Real.sqrt (1-x^2) - Real.sqrt (1-y^2)) = 0 := by
      linarith [hcalc x hx, hcalc y hy]
    have hb' := (mul_eq_zero.mp hb).resolve_right (sub_ne_zero.mpr hne.ne')
    exact ⟨by simpa [hb'] using hcalc x hx, hb'⟩
  · rintro ⟨rfl,rfl⟩ β hβ
    simp [response]
/-- DERIVED (mathematics): the same rigidity read on the family itself: `P∥(η) = −tanh η`
for every rapidity whose speed lies in a nondegenerate interval of `[0, 1]` exactly when
`G = −1` and `b = 0`. -/
theorem family_rigidity (u v : E) (hs : 0 < strength u v) (lo hi : ℝ) (hlo : 0 ≤ lo)
    (hhi : hi ≤ 1) (hlh : lo < hi) :
    (∀ t, Real.tanh t ∈ Set.Ioo lo hi → Ppar u v t = -Real.tanh t) ↔
      gain u v = -1 ∧ overlap u v = 0 := by
  rw [← response_rigidity (gain u v) (overlap u v) lo hi hlo hhi hlh]
  constructor
  · intro h β hβ
    have hβ1 : β ∈ Set.Ioo (-1:ℝ) 1 := ⟨by linarith [hβ.1], by linarith [hβ.2]⟩
    have := h (Real.artanh β) (by rw [Real.tanh_artanh hβ1]; exact hβ)
    rwa [ppar_formula u v hs, Real.tanh_artanh hβ1] at this
  · intro h t ht
    rw [ppar_formula u v hs]
    exact h _ ht

end HandResponse

open HandResponse in
/-- HAND C5 `boosted_shares` (§§3.5, 3.8). For every involution `N` on a complex Banach
space with a unit eigenvector of each sign (every `N = p̂·σ` has both, C1), every `η`,
`s = ±1`:
(i) every eigenvector `u_λ` (`N u_λ = λ u_λ`, `λ = ±1`) has
`‖exp(sηN/2) u_λ‖² = e^{sλη} ‖u_λ‖²`; on an unpolarized input of unit eigenvectors the
shares are exactly `(1 ± s tanh η)/2` (clause (i) alone holds for every involution and
every eigenvector: `boost_norm`; for every bounded `N`: K1b). K1b is stated in this file as
`boosted_norm_eigen`, C5 (i) at its whole class;
(ii) for every pair of source vectors `v₋, v₊` (not both zero) in every complex inner
product space, the family `I_λ = ‖e^{−λη/2}v₋ + e^{λη/2}v₊‖²` has
`P∥ = Gβ/(1 + b√(1 − β²))` at every rapidity, `G² + b² ≤ 1`, and `P∥ = −β` on a
nondegenerate interval of speeds in `[0, 1]` exactly when `G = −1` and `b = 0`;
(iii) for every `a₊, a₋, F`, the operator `F(a₊Π₊ + a₋Π₋)` gives `W(±) = |F|²|a_±|²` on the
unit eigenvectors, so `|a₊| = |a₋|` gives `W(h) = W(−h)` (the general counterexample to
"the exports force a preference");
(iv) for every `ε ∈ (0, 1]`, `β = √(1 − ε²)` gives `(1 − β)/2 = ε²/(2(1 + β)) > 0`.

Premises (named hypotheses): reading the squared norms as event shares, the settled entry
2a (`odds_eq_share_of_physical_volume`), with the transition sampling one amplitude or such
a family (P15(b)): UNTRACED; the electron response used for a neutrino in (iv) (P15(c)):
UNTRACED; `β = tanh η = v/C` rests on local special relativity (law list, IMPORT until C4).
None of these is used inside the proof: every step is mathematics (DERIVED). -/
theorem boosted_shares {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] [CompleteSpace E]
    (N : E →L[ℂ] E) (hN : N ^ 2 = 1) (s η : ℝ) (hs : s = 1 ∨ s = -1)
    (u : E) (l : ℝ) (hl : l = 1 ∨ l = -1) (hEig : N u = (l : ℂ) • u)
    (up um : E) (hup : N up = up) (hum : N um = -um) (hnp : ‖up‖ = 1) (hnm : ‖um‖ = 1)
    {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V] (vm vp : V)
    (hv : 0 < strength vm vp) (lo hi : ℝ) (hlo : 0 ≤ lo) (hhi : hi ≤ 1) (hlh : lo < hi)
    (F ap am : ℂ) (ε : ℝ) (hε : ε ∈ Set.Ioc 0 1) :
    ‖NormedSpace.exp (((s * η / 2 : ℝ) : ℂ) • N) u‖ ^ 2 = Real.exp (s * l * η) * ‖u‖ ^ 2 ∧
    ‖NormedSpace.exp (((s * η / 2 : ℝ) : ℂ) • N) up‖ ^ 2 /
        (‖NormedSpace.exp (((s * η / 2 : ℝ) : ℂ) • N) up‖ ^ 2 +
          ‖NormedSpace.exp (((s * η / 2 : ℝ) : ℂ) • N) um‖ ^ 2) = (1 + s * Real.tanh η) / 2 ∧
    ‖NormedSpace.exp (((s * η / 2 : ℝ) : ℂ) • N) um‖ ^ 2 /
        (‖NormedSpace.exp (((s * η / 2 : ℝ) : ℂ) • N) up‖ ^ 2 +
          ‖NormedSpace.exp (((s * η / 2 : ℝ) : ℂ) • N) um‖ ^ 2) = (1 - s * Real.tanh η) / 2 ∧
    (∀ t, Ppar vm vp t = response (gain vm vp) (overlap vm vp) (Real.tanh t)) ∧
    gain vm vp ^ 2 + overlap vm vp ^ 2 ≤ 1 ∧
    ((∀ t, Real.tanh t ∈ Set.Ioo lo hi → Ppar vm vp t = -Real.tanh t) ↔
      gain vm vp = -1 ∧ overlap vm vp = 0) ∧
    ‖(F • (ap • ((1/2 : ℂ) • (1 + N)) + am • ((1/2 : ℂ) • (1 - N)))) up‖ ^ 2 =
      ‖F‖ ^ 2 * ‖ap‖ ^ 2 ∧
    ‖(F • (ap • ((1/2 : ℂ) • (1 + N)) + am • ((1/2 : ℂ) • (1 - N)))) um‖ ^ 2 =
      ‖F‖ ^ 2 * ‖am‖ ^ 2 ∧
    (‖ap‖ = ‖am‖ →
      ‖(F • (ap • ((1/2 : ℂ) • (1 + N)) + am • ((1/2 : ℂ) • (1 - N)))) up‖ ^ 2 -
      ‖(F • (ap • ((1/2 : ℂ) • (1 + N)) + am • ((1/2 : ℂ) • (1 - N)))) um‖ ^ 2 = 0) ∧
    (1 - √(1 - ε^2)) / 2 = ε^2 / (2 * (1 + √(1 - ε^2))) ∧ 0 < (1 - √(1 - ε^2)) / 2 := by
  have hB (w : E) (m : ℝ) (hm : m = 1 ∨ m = -1) (hw : N w = (m : ℂ) • w) :
      ‖NormedSpace.exp (((s * η / 2 : ℝ) : ℂ) • N) w‖ ^ 2 = Real.exp (s * m * η) * ‖w‖ ^ 2 := by
    rw [boost_norm N hN w m hm hw]; congr 2; ring
  have hupE : N up = ((1:ℝ) : ℂ) • up := by simp [hup]
  have humE : N um = ((-1:ℝ) : ℂ) • um := by simp [hum]
  have bp := hB up 1 (Or.inl rfl) hupE
  have bm := hB um (-1) (Or.inr rfl) humE
  rw [hnp, one_pow, mul_one] at bp
  rw [hnm, one_pow, mul_one] at bm
  have hsp := share_formula s 1 η hs (Or.inl rfl)
  have hsm := share_formula s (-1) η hs (Or.inr rfl)
  have hPp : ((1/2 : ℂ) • (1 + N)) up = up := by
    simp only [smul_apply, add_apply,
      one_apply_eq_self, hup]
    rw [← two_smul ℂ up, smul_smul]; norm_num
  have hMp : ((1/2 : ℂ) • (1 - N)) up = 0 := by
    simp [hup]
  have hPm : ((1/2 : ℂ) • (1 + N)) um = 0 := by
    simp [hum]
  have hMm : ((1/2 : ℂ) • (1 - N)) um = um := by
    simp only [smul_apply, sub_apply,
      one_apply_eq_self, hum, sub_neg_eq_add]
    rw [← two_smul ℂ um, smul_smul]; norm_num
  have Tp : ‖(F • (ap • ((1/2 : ℂ) • (1 + N)) + am • ((1/2 : ℂ) • (1 - N)))) up‖ ^ 2 =
      ‖F‖ ^ 2 * ‖ap‖ ^ 2 := by
    simp only [smul_apply, add_apply, hPp, hMp,
      smul_zero, add_zero, norm_smul, hnp, mul_one, mul_pow]
  have Tm : ‖(F • (ap • ((1/2 : ℂ) • (1 + N)) + am • ((1/2 : ℂ) • (1 - N)))) um‖ ^ 2 =
      ‖F‖ ^ 2 * ‖am‖ ^ 2 := by
    simp only [smul_apply, add_apply, hPm, hMm,
      smul_zero, zero_add, norm_smul, hnm, mul_one, mul_pow]
  have hsqrt := Real.sq_sqrt (show 0 ≤ 1-ε^2 by nlinarith [hε.1,hε.2])
  have hpos := Real.sqrt_nonneg (1-ε^2)
  refine ⟨hB u l hl hEig, ?_, ?_, fun t => ppar_formula vm vp hv t, gain_disk vm vp hv,
    family_rigidity vm vp hv lo hi hlo hhi hlh, Tp, Tm, ?_, ?_, ?_⟩
  · rw [bp, bm, show s * -1 * η = -(s * 1 * η) by ring, hsp]; ring
  · rw [bp, bm, add_comm, show s * 1 * η = -(s * -1 * η) by ring, hsm]; ring
  · intro h; rw [Tp, Tm, h]; ring
  · field_simp; nlinarith
  · nlinarith [sq_pos_of_pos hε.1]

/-- DERIVED (mathematics): C5 (i) as first written, `‖exp(sηN/2)u_λ‖² = e^{sλη}` for every
`u_λ` with `N u_λ = λ u_λ`, is false: `u_λ = 0` satisfies the eigen-equation and gives `0`.
The proved form carries `‖u_λ‖²` (unit eigenvectors give `e^{sλη}` exactly). More widely: on
the λ eigenspace the statement as first written holds exactly when ‖u_λ‖ = 1 (K1c), so every
non-unit eigenvector is a counterexample. The proved form, with ‖u_λ‖², holds for every u_λ
in the eigenspace; it needs neither `N² = 1` nor `λ = ±1` (K1b). In this file K1c is
`boosted_norm_first_form_iff_unit` and K1b is `boosted_norm_eigen`, both below. -/
theorem boosted_norm_false_at_zero {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    [CompleteSpace E] (N : E →L[ℂ] E) (s l η : ℝ) :
    ¬ ∀ u : E, N u = (l : ℂ) • u →
      ‖NormedSpace.exp (((s * η / 2 : ℝ) : ℂ) • N) u‖ ^ 2 = Real.exp (s * l * η) := by
  intro h
  have h0 := h 0 (by simp)
  simp only [map_zero, norm_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true,
    zero_pow] at h0
  exact (Real.exp_pos _).ne' h0.symm

/-- DERIVED (mathematics): for every bounded operator `N` on a complex Banach space (no
involution needed), every complex `c`, every `u` with `N u = c u` (the zero vector included)
and every complex `z`: `exp(zN) u = e^{zc} u`. The checker's K1 (CHECK-DRAFT-GENERAL-BATCH-3),
statement word for word; its proof, with Mathlib's current names `mul_apply_eq_comp` and
`smul_apply` for the deprecated `ContinuousLinearMap.mul_apply` and `.smul_apply`. -/
theorem eigen_exp {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] [CompleteSpace E]
    (N : E →L[ℂ] E) (c : ℂ) (u : E) (hu : N u = c • u) (z : ℂ) :
    NormedSpace.exp (z • N) u = Complex.exp (z * c) • u := by
  have hpow : ∀ n : ℕ, ((z • N) ^ n) u = (z * c) ^ n • u := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ, mul_apply_eq_comp, smul_apply, hu,
        map_smul, map_smul, ih, smul_smul, smul_smul, pow_succ]
      congr 1
      ring
  have h1 := (ContinuousLinearMap.apply ℂ E u).hasSum
    (NormedSpace.exp_series_hasSum_exp' (𝕂 := ℂ) (z • N))
  have h2 := (NormedSpace.exp_series_hasSum_exp' (𝕂 := ℂ) (z * c)).smul_const u
  rw [← Complex.exp_eq_exp_ℂ] at h2
  refine h1.unique ?_
  convert h2 using 1
  funext n
  simp only [ContinuousLinearMap.apply_apply, smul_apply, hpow, smul_smul,
    smul_eq_mul]

/-- HAND C5 (i) at its whole class (§3.5), the strongest true form. DERIVED (mathematics):
for every bounded `N` on a complex Banach space, every real `λ`, every `u_λ` with
`N u_λ = λ u_λ` (every vector of the eigenspace, zero included) and every real `s, η`:
`‖exp(sηN/2) u_λ‖² = e^{sλη} ‖u_λ‖²`. Neither `N² = 1` nor `λ = ±1` is needed; inside the
card's class (`N = p̂·σ`, an involution) every eigenvector is zero or has `λ = ±1`, so the
clause (i) of `boosted_shares` and `boost_norm` are its cases. The checker's K1b, statement
word for word; its proof, calling `eigen_exp` for K1. Premises: none (the reading of the
squared norms as shares is `boosted_shares`'s, not used here). -/
theorem boosted_norm_eigen {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    [CompleteSpace E] (N : E →L[ℂ] E) (l : ℝ) (u : E) (hu : N u = (l : ℂ) • u) (s η : ℝ) :
    ‖NormedSpace.exp (((s * η / 2 : ℝ) : ℂ) • N) u‖ ^ 2 = Real.exp (s * l * η) * ‖u‖ ^ 2 := by
  rw [eigen_exp N (l : ℂ) u hu, norm_smul,
    show ((s * η / 2 : ℝ) : ℂ) * (l : ℂ) = ((s * η / 2 * l : ℝ) : ℂ) by push_cast; ring,
    Complex.norm_exp_ofReal, mul_pow, sq (Real.exp _), ← Real.exp_add]
  congr 2
  ring

/-- DERIVED (mathematics): where C5 (i) as first written holds. For every bounded `N`, every
real `λ`, every `u_λ` with `N u_λ = λ u_λ` and every real `s, η`:
`‖exp(sηN/2) u_λ‖² = e^{sλη}` exactly when `‖u_λ‖ = 1`. So the statement as first written
fails at every non-unit eigenvector (zero included) and holds at every unit one. The
checker's K1c, statement word for word; its proof, calling `boosted_norm_eigen` for K1b. -/
theorem boosted_norm_first_form_iff_unit {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    [CompleteSpace E] (N : E →L[ℂ] E) (l : ℝ) (u : E) (hu : N u = (l : ℂ) • u) (s η : ℝ) :
    ‖NormedSpace.exp (((s * η / 2 : ℝ) : ℂ) • N) u‖ ^ 2 = Real.exp (s * l * η) ↔ ‖u‖ = 1 := by
  rw [boosted_norm_eigen N l u hu s η]
  constructor
  · intro h
    have h1 : ‖u‖ ^ 2 = 1 := mul_left_cancel₀ (Real.exp_pos _).ne' (h.trans (mul_one _).symm)
    exact (pow_eq_one_iff_of_nonneg (norm_nonneg u) two_ne_zero).mp h1
  · intro h
    rw [h]
    ring

open ParticlePatterns.Handedness
open ParticlePatterns.AntiParityDecide (phaseFactor)

/-- HAND C6 `time_lifts_general` (§3.7). For every complex rate `w`, every nonzero clock
derivative `k` and every laboratory time `t`: the two lifts of one reversal,
`((−w)/k, k)` and `(w/k, −k)`, give the reversed laboratory phase `phaseFactor w 1 (−t)`;
the two lifts differ (`−k ≠ k`); and the forward lift `(w/k, k)` keeps the phase
(`clock_rephase`, E2, called). Premise: JOINT-CLOCK, the product in `phaseFactor` read as
one clock: UNTRACED (HAND-1). DERIVED (mathematics). -/
theorem time_lifts_general (w k : ℂ) (hk : k ≠ 0) (t : ℝ) :
    phaseFactor ((-w)/k) k t = phaseFactor w 1 (-t) ∧
    phaseFactor (w/k) (-k) t = phaseFactor w 1 (-t) ∧ -k ≠ k ∧
    phaseFactor (w/k) k t = phaseFactor w 1 t := by
  have negTime : phaseFactor (-w) 1 t = phaseFactor w 1 (-t) := by
    unfold phaseFactor
    push_cast
    congr 1
    ring
  refine ⟨(clock_rephase _ _ hk t).trans negTime, ?_, ?_, clock_rephase _ _ hk t⟩
  · unfold phaseFactor
    rw [mul_neg, div_mul_cancel₀ _ hk, mul_one]
    push_cast
    congr 1
    ring
  · intro h
    exact hk (by linear_combination (norm := ring_nf) -h / 2)

/-- HAND C8 `mirror_form_general` (§3.6, every spin). For every set `Λ` of projections with
an involution `λ ↦ −λ` (`rev`) and every two-sign function `W` (`false` is `σ = +1`,
`true` is `σ = −1`): `W(−σ, −λ) = W(σ, λ)` for all `σ, λ` exactly when
`W(σ, λ) = m(λ) + σ b(λ)` with `m` even and `b` odd. Premise: the leading mirror symmetry
itself, when applied to a decay (LEADING-CP), is UNTRACED; here it is the left side of the
equivalence. DERIVED (mathematics): the even and odd parts of `W(+1, ·)`. -/
theorem mirror_form_general {Λ : Type*} (rev : Λ → Λ) (hInv : Function.Involutive rev)
    (W : Bool → Λ → ℝ) :
    (∀ s l, W (!s) (rev l) = W s l) ↔ ∃ m b : Λ → ℝ,
      (∀ l, m (rev l) = m l) ∧ (∀ l, b (rev l) = -b l) ∧
      ∀ s l, W s l = m l + (if s then -1 else 1) * b l := by
  constructor
  · intro h
    refine ⟨fun l => (W false l + W false (rev l))/2,
      fun l => (W false l - W false (rev l))/2, ?_, ?_, ?_⟩
    · intro l; dsimp; rw [hInv]; ring
    · intro l; dsimp; rw [hInv]; ring
    · intro s l; cases s <;> simp only [Bool.false_eq_true, ↓reduceIte]
      · ring
      · rw [← h true l]; simp; ring
  · rintro ⟨m,b,hm,hb,h⟩ s l
    rw [h, h, hm, hb]; cases s <;> simp

/-! ### HAND C9: the Wu asymmetry from the parent polarization -/

namespace Wu

/-- Product-basis configurations of `n` doublets. -/
abbrev Cfg (n : ℕ) := Fin n → Bool

/-- The one-slot operator `O` acting on slot `i` of `n` doublets (identity elsewhere). -/
def slotOp {n : ℕ} (i : Fin n) (O : Matrix Bool Bool ℂ) : Matrix (Cfg n) (Cfg n) ℂ :=
  fun x y => if ∀ k, k ≠ i → x k = y k then O (x i) (y i) else 0

/-- The expectation `tr(ρ A)` in a density `ρ`. -/
def expect {n : ℕ} (ρ A : Matrix (Cfg n) (Cfg n) ℂ) : ℂ := (ρ * A).trace

/-- Relabelling of the slots by a permutation. -/
def relabel {n : ℕ} (p : Equiv.Perm (Fin n)) : Cfg n ≃ Cfg n where
  toFun x := x ∘ p
  invFun x := x ∘ p.symm
  left_inv x := by funext k; simp
  right_inv x := by funext k; simp

/-- DERIVED (mathematics): relabelling moves the slot of a one-slot operator. -/
lemma slotOp_relabel {n : ℕ} (p : Equiv.Perm (Fin n)) (i : Fin n) (O : Matrix Bool Bool ℂ)
    (x y : Cfg n) : slotOp i O (x ∘ p) (y ∘ p) = slotOp (p i) O x y := by
  unfold slotOp
  simp only [Function.comp]
  have hiff : (∀ k, k ≠ i → x (p k) = y (p k)) ↔ (∀ k, k ≠ p i → x k = y k) := by
    constructor
    · intro h k hk
      have := h (p.symm k) (by intro e; apply hk; rw [← e]; simp)
      simpa using this
    · intro h k hk
      exact h (p k) (by intro e; exact hk (p.injective e))
  simp only [hiff]

/-- DERIVED (mathematics): in every density invariant under relabelling the slots, every
one-slot operator has the same expectation on every slot. -/
lemma expect_slot_symm {n : ℕ} (ρ : Matrix (Cfg n) (Cfg n) ℂ)
    (hρ : ∀ (p : Equiv.Perm (Fin n)) x y, ρ (x ∘ p) (y ∘ p) = ρ x y)
    (O : Matrix Bool Bool ℂ) (i j : Fin n) :
    expect ρ (slotOp i O) = expect ρ (slotOp j O) := by
  unfold expect
  simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply]
  let p := Equiv.swap i j
  refine Fintype.sum_equiv (relabel p) _ _ (fun x => ?_)
  refine Fintype.sum_equiv (relabel p) _ _ (fun y => ?_)
  show ρ x y * slotOp i O y x = ρ (x ∘ p) (y ∘ p) * slotOp j O (y ∘ p) (x ∘ p)
  rw [hρ, slotOp_relabel]
  simp [p, Equiv.swap_apply_right]

/-- DERIVED (mathematics): every pure state of the slot-symmetric multiplet gives a density
invariant under relabelling. -/
lemma symmetric_density {n : ℕ} (ψ : Cfg n → ℂ)
    (hψ : ∀ (p : Equiv.Perm (Fin n)) x, ψ (x ∘ p) = ψ x) :
    ∀ (p : Equiv.Perm (Fin n)) x y,
      (fun x y => ψ x * conj (ψ y) : Matrix (Cfg n) (Cfg n) ℂ) (x ∘ p) (y ∘ p) =
      (fun x y => ψ x * conj (ψ y) : Matrix (Cfg n) (Cfg n) ℂ) x y := by
  intro p x y; simp [hψ]

/-- DERIVED (mathematics): linearity of the expectation. -/
lemma expect_smul {n : ℕ} (ρ A : Matrix (Cfg n) (Cfg n) ℂ) (c : ℂ) :
    expect ρ (c • A) = c * expect ρ A := by
  simp [expect, Matrix.trace_smul]

/-- DERIVED (mathematics): additivity of the expectation. -/
lemma expect_add {n : ℕ} (ρ A B : Matrix (Cfg n) (Cfg n) ℂ) :
    expect ρ (A + B) = expect ρ A + expect ρ B := by
  simp [expect, Matrix.mul_add, Matrix.trace_add]

/-- DERIVED (mathematics): the expectation of a finite sum. -/
lemma expect_sum {n : ℕ} (ρ : Matrix (Cfg n) (Cfg n) ℂ) (A : Fin n → Matrix (Cfg n) (Cfg n) ℂ) :
    expect ρ (∑ i, A i) = ∑ i, expect ρ (A i) := by
  simp [expect, Matrix.mul_sum, Matrix.trace_sum]

end Wu

open Wu in
/-- HAND C9 `wu_from_polarization` (the page's §11 in general). For every `J ≥ 1`
(`n = 2J` doublets, so every integer and half-integer `J`), `J_f = J − 1`, the electron and
neutrino slots `e ≠ l`, every matrix `ρ` on `2J` doublets invariant under every relabelling
of the slots (it contains every density of the slot-symmetric states, which realize the J
multiplet of `J_f ⊗ 1` with `J_f` on `2J − 2` slots and the lepton triplet on `{e, l}`),
and every one-slot operator `O_a` (every axis, every component):
`⟨T_a⟩ = ⟨J_a⟩/J` and `⟨σ_{e,a}⟩ = ⟨J_a⟩/J` (so `2s_e = T` there); the projection-theorem
coefficient `[J(J+1) + 2 − J_f(J_f+1)]/(2J(J+1))` is `1/J`; and with the electron reading
`1 + P∥ ⟨σ_e⟩·d` along every direction `d`, the reading is `1 + P∥ (⟨J⟩/J)·d`, and its
coefficient `b_Wu` is `P∥` (unique when `⟨J⟩ ≠ 0`).

Premises (named hypotheses): `hP14b`, the channel, the parent and the daughter with the
lepton triplet in the J multiplet of `J_f ⊗ 1` (P14(b)): UNTRACED; its nuclear spins:
IMPORT. `hRead`, the electron's reading of its spin along `d` with strength `P∥` (the
page's §11; P15(b)): UNTRACED. EMPTY DERIVATION (mathematics, not formalized): that the J
multiplet of J_f ⊗ 1, with the operators J_f and T, is this realization (the stretched
multiplet has multiplicity one and is Sym^{2J}). The card's statement on the abstract
multiplet rests on it; everything stated on the realization is proved. That statement is
the named GAP `wu_abstract_multiplet` below, not proved in Lean. Every step of this theorem
is DERIVED (mathematics): relabelling symmetry. -/
theorem wu_from_polarization {n : ℕ} (e l : Fin n) (hel : e ≠ l)
    (ρ : Matrix (Cfg n) (Cfg n) ℂ)
    (hP14b : ∀ (p : Equiv.Perm (Fin n)) x y, ρ (x ∘ p) (y ∘ p) = ρ x y)
    (O : Fin 3 → Matrix Bool Bool ℂ) (Ppar : ℂ) (reading : (Fin 3 → ℝ) → ℂ)
    (hRead : ∀ d, reading d = 1 + Ppar * ∑ a, (d a : ℂ) * expect ρ (slotOp e (O a))) :
    2 ≤ n ∧
    (∀ a, expect ρ ((1/2 : ℂ) • (slotOp e (O a) + slotOp l (O a))) =
      expect ρ ((1/2 : ℂ) • ∑ i, slotOp i (O a)) / ((n : ℂ) / 2)) ∧
    (∀ a, expect ρ (slotOp e (O a)) =
      expect ρ ((1/2 : ℂ) • ∑ i, slotOp i (O a)) / ((n : ℂ) / 2)) ∧
    ((n : ℂ) / 2 * ((n : ℂ) / 2 + 1) + 2 - ((n : ℂ) / 2 - 1) * ((n : ℂ) / 2 - 1 + 1)) /
      (2 * ((n : ℂ) / 2 * ((n : ℂ) / 2 + 1))) = 1 / ((n : ℂ) / 2) ∧
    (∀ d, reading d = 1 + Ppar * ∑ a, (d a : ℂ) *
      (expect ρ ((1/2 : ℂ) • ∑ i, slotOp i (O a)) / ((n : ℂ) / 2))) ∧
    (∀ b : ℂ, (∃ d : Fin 3 → ℝ, ∑ a, (d a : ℂ) *
        (expect ρ ((1/2 : ℂ) • ∑ i, slotOp i (O a)) / ((n : ℂ) / 2)) ≠ 0) →
      (∀ d, reading d = 1 + b * ∑ a, (d a : ℂ) *
        (expect ρ ((1/2 : ℂ) • ∑ i, slotOp i (O a)) / ((n : ℂ) / 2))) → b = Ppar) := by
  have hn2 : 2 ≤ n := by
    by_contra h
    push Not at h
    interval_cases n
    · exact e.elim0
    · exact hel (Subsingleton.elim e l)
  have hnc : (n : ℂ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by omega)
  have hn1 : (n : ℂ) / 2 + 1 ≠ 0 := by
    intro h
    have := congrArg Complex.re h
    simp at this
    linarith [(Nat.cast_nonneg n : (0:ℝ) ≤ n)]
  have hJ : (n : ℂ) / 2 ≠ 0 := div_ne_zero hnc two_ne_zero
  have parent (a : Fin 3) : expect ρ ((1/2 : ℂ) • ∑ i, slotOp i (O a)) =
      (n : ℂ) / 2 * expect ρ (slotOp e (O a)) := by
    rw [expect_smul, expect_sum]
    simp only [expect_slot_symm ρ hP14b (O a) _ e, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul]
    ring
  have elec (a : Fin 3) : expect ρ (slotOp e (O a)) =
      expect ρ ((1/2 : ℂ) • ∑ i, slotOp i (O a)) / ((n : ℂ) / 2) := by
    rw [parent]; field_simp
  refine ⟨hn2, fun a => ?_, elec, ?_, fun d => ?_, fun b ⟨d₀, hd₀⟩ hb => ?_⟩
  · rw [← elec, expect_smul, expect_add, expect_slot_symm ρ hP14b (O a) l e]; ring
  · rw [div_eq_div_iff (mul_ne_zero two_ne_zero (mul_ne_zero hJ hn1)) hJ]; ring
  · rw [hRead d]; simp only [← elec]
  · have h1 := hRead d₀
    have h2 := hb d₀
    simp only [← elec] at hd₀ h2
    have : (b - Ppar) * ∑ a, (d₀ a : ℂ) * expect ρ (slotOp e (O a)) = 0 := by
      linear_combination h1 - h2
    exact sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_right hd₀)

/-- GAP, named: HAND C9 on the abstract J multiplet (the card's In and Out, with its Code's
projection theorem). For every real `J ≥ 1`, `J_f = J − 1`, every finite-dimensional complex
triple `F` (the nucleus, `J_f`) and `T` (the lepton triplet) with the brackets
`[X₀, X₁] = iX₂`, `[X₁, X₂] = iX₀`, `[X₂, X₀] = iX₁` and `F·F = J_f(J_f + 1)`, `T·T = 2`,
with `J_a = F_a ⊗ 1 + 1 ⊗ T_a` on `J_f ⊗ 1`, and every matrix `ρ` with
`J²ρ = ρJ² = J(J + 1)ρ` (it contains every density of the J multiplet, with any number of
copies of `J_f`): `⟨T_a⟩ = ⟨J_a⟩/J` for every `a`.

NOT PROVED IN LEAN (`sorry`); no theorem uses it. It is the step `wu_from_polarization` does
not carry: that theorem proves the card on the realization, and its EMPTY DERIVATION (the
identification of this multiplet with the slot-symmetric states) is what would carry it here.
True mathematics that Mathlib lacks: Mathlib has no Casimir operator, no projection
(Wigner–Eckart) theorem and no decomposition of spin multiplets (`Algebra/Lie/Sl2.lean` holds
sl₂ triples and primitive vectors only). Two routes close it: formalize the identification;
or prove the projection theorem the card's Code names, `J(J + 1)⟨T_a⟩ = ⟨J_a (J·T)⟩` on the
J² eigenspace, with `J·T = [J(J + 1) + 2 − J_f(J_f + 1)]/2 = J + 1` there.

Premises (named hypotheses): `hP14b`, the channel, the parent and the daughter with the
lepton triplet in the J multiplet of `J_f ⊗ 1` (P14(b)): UNTRACED; its nuclear spins `J`,
`J_f`: IMPORT. `hF`, `hFf`, `hT`, `hTt` say what a spin-`J_f` triple and a spin-1 triple are
(mathematics). -/
theorem wu_abstract_multiplet {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ]
    [DecidableEq κ] (J : ℝ) (hJ : 1 ≤ J) (F : Fin 3 → Matrix ι ι ℂ)
    (hF : F 0 * F 1 - F 1 * F 0 = Complex.I • F 2 ∧ F 1 * F 2 - F 2 * F 1 = Complex.I • F 0 ∧
      F 2 * F 0 - F 0 * F 2 = Complex.I • F 1)
    (hFf : F 0 * F 0 + F 1 * F 1 + F 2 * F 2 = (((J - 1) * J : ℝ) : ℂ) • (1 : Matrix ι ι ℂ))
    (T : Fin 3 → Matrix κ κ ℂ)
    (hT : T 0 * T 1 - T 1 * T 0 = Complex.I • T 2 ∧ T 1 * T 2 - T 2 * T 1 = Complex.I • T 0 ∧
      T 2 * T 0 - T 0 * T 2 = Complex.I • T 1)
    (hTt : T 0 * T 0 + T 1 * T 1 + T 2 * T 2 = (2 : ℂ) • (1 : Matrix κ κ ℂ))
    (ρ : Matrix (ι × κ) (ι × κ) ℂ)
    (hP14b :
      (∑ a, (Matrix.kronecker (F a) (1 : Matrix κ κ ℂ) +
          Matrix.kronecker (1 : Matrix ι ι ℂ) (T a)) *
        (Matrix.kronecker (F a) (1 : Matrix κ κ ℂ) +
          Matrix.kronecker (1 : Matrix ι ι ℂ) (T a))) * ρ = ((J * (J + 1) : ℝ) : ℂ) • ρ ∧
      ρ * (∑ a, (Matrix.kronecker (F a) (1 : Matrix κ κ ℂ) +
          Matrix.kronecker (1 : Matrix ι ι ℂ) (T a)) *
        (Matrix.kronecker (F a) (1 : Matrix κ κ ℂ) +
          Matrix.kronecker (1 : Matrix ι ι ℂ) (T a))) = ((J * (J + 1) : ℝ) : ℂ) • ρ) :
    ∀ a : Fin 3, (ρ * Matrix.kronecker (1 : Matrix ι ι ℂ) (T a)).trace =
      (ρ * (Matrix.kronecker (F a) (1 : Matrix κ κ ℂ) +
        Matrix.kronecker (1 : Matrix ι ι ℂ) (T a))).trace / (J : ℂ) := by
  sorry

/-- Instance of `exp_involution`: `z = sη/2` gives the boost action `B_s`, and
`z = −it/2` gives the clock phase (CHECK-DRAFT-ATTR-STANDING-WAVES's card C-K_S). -/
theorem exponential_tests {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A]
    (N : A) (hN : N^2=1) (s η t : ℝ) :
    NormedSpace.exp (((s*η/2 : ℝ) : ℂ) • N) =
      Complex.cosh ((s*η/2 : ℝ) : ℂ) • (1:A) + Complex.sinh ((s*η/2 : ℝ) : ℂ) • N ∧
    NormedSpace.exp ((-Complex.I*t/2) • N) =
      Complex.cosh (-Complex.I*t/2) • (1:A) + Complex.sinh (-Complex.I*t/2) • N :=
  ⟨exp_involution N hN _, exp_involution N hN _⟩

/-- Instance of `handed_reading`: a mirror (`det R = −1`, e.g. `R = −1`) reverses the
reading, a rotation (`det R = 1`) keeps it, on the same UNTRACED P4 and P13 data. -/
theorem handed_orientations (u : Fin 2 → ℂ) (hu : star u ⬝ᵥ u = 1) (Q : ℝ) (hQ : 0 < Q)
    (S : Fin 3 → ℝ) (hP4 : ∀ i, (S i : ℂ) = (Q / 2 : ℂ) * (star u ⬝ᵥ (sigma i *ᵥ u)))
    (p : Fin 3 → ℝ) (hp : p ≠ 0) (R : Matrix (Fin 3) (Fin 3) ℝ) (hO : Rᵀ * R = 1)
    (S' : Fin 3 → ℝ) (hP13 : S' = R.det • (R *ᵥ S)) :
    (R.det = -1 → (2/Q)*(S' ⬝ᵥ unitDir (R *ᵥ p)) = -((2/Q)*(S ⬝ᵥ unitDir p))) ∧
    (R.det = 1 → (2/Q)*(S' ⬝ᵥ unitDir (R *ᵥ p)) = (2/Q)*(S ⬝ᵥ unitDir p)) := by
  have h := (handed_reading u hu Q hQ S hP4 p hp R hO S' hP13).2.2.2.2.2.2.2.2
  constructor <;> intro hd <;> simpa [hd] using h

/-- Instance of `one_phase_on_any_clock`: a constant clock rate `q`. -/
theorem constant_clock (q ω : ℝ) (u : ℝ → Fin 2 → ℂ)
    (hG2 : ∀ t j, HasDerivAt (fun x => u x j) (-Complex.I * ω * q * u t j) t) (t : ℝ) :
    u t = Complex.exp (-Complex.I * ω * (t*q : ℝ)) • u 0 := by
  simpa using (one_phase_on_any_clock (q := fun _ => q) continuous_const ω (u 0) u).mp
    ⟨rfl, hG2⟩ t

/-- Instance of `boosted_shares` (its test "s = −1 gives −β"): on the branch `s = −1` the
unpolarized shares of the two unit eigenvectors differ by exactly `−tanh η`: `P∥ = −β`. -/
theorem negative_branch {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] [CompleteSpace E]
    (N : E →L[ℂ] E) (hN : N^2=1) (η : ℝ) (up um : E) (hup : N up = up) (hum : N um = -um)
    (hnp : ‖up‖ = 1) (hnm : ‖um‖ = 1) :
    ‖NormedSpace.exp (((-1 * η / 2 : ℝ) : ℂ) • N) up‖ ^ 2 /
        (‖NormedSpace.exp (((-1 * η / 2 : ℝ) : ℂ) • N) up‖ ^ 2 +
          ‖NormedSpace.exp (((-1 * η / 2 : ℝ) : ℂ) • N) um‖ ^ 2) -
    ‖NormedSpace.exp (((-1 * η / 2 : ℝ) : ℂ) • N) um‖ ^ 2 /
        (‖NormedSpace.exp (((-1 * η / 2 : ℝ) : ℂ) • N) up‖ ^ 2 +
          ‖NormedSpace.exp (((-1 * η / 2 : ℝ) : ℂ) • N) um‖ ^ 2) = -Real.tanh η := by
  have hupE : N up = ((1:ℝ) : ℂ) • up := by simp [hup]
  have h := boosted_shares N hN (-1) η (Or.inr rfl) up 1 (Or.inl rfl) hupE up um hup hum
    hnp hnm (V := ℂ) 0 1 (by simp [HandResponse.strength]) 0 1 le_rfl le_rfl zero_lt_one
    0 0 0 1 ⟨one_pos, le_rfl⟩
  rw [h.2.1, h.2.2.1]; ring

/-- Instance of `time_lifts_general`: `k = quarter s` gives HAND-1's `time_lifts`. -/
theorem quarter_lifts (s : Bool) (w : ℂ) (t : ℝ) :
    phaseFactor ((-w)/quarter s) (quarter s) t = phaseFactor w 1 (-t) ∧
    phaseFactor (w/quarter s) (quarter (!s)) t = phaseFactor w 1 (-t) ∧
    quarter (!s) ≠ quarter s := by
  rw [(quarter_conjugation s).1]
  have h := time_lifts_general w _ (quarter_ne_zero s) t
  exact ⟨h.1, h.2.1, h.2.2.1⟩

/-- Instance of `time_lifts_general` (its forward lift): HAND-1's `continued_step`, the
target `T2` at `k = ±i`. -/
theorem continued_step_instance (w t d : ℝ) (hd : 0 < d) :
    ParticlePatterns.Targets.HAND1.T2 phaseFactor w t d := by
  refine ⟨by linarith, fun k hk => ?_⟩
  have nz : k ≠ 0 := by rcases hk with rfl | rfl <;> simp
  exact ⟨by push_cast; ring, (time_lifts_general (w : ℂ) k nz t).2.2.2,
    (time_lifts_general (w : ℂ) k nz (t + d)).2.2.2⟩

/-- Instance of `mirror_form_general`: `Λ = {±1}` gives HAND-1's `mirror_form` (its target
`T4`). -/
theorem two_bin_form (W : Bool → Bool → ℝ) : ParticlePatterns.Targets.HAND1.T4 W := by
  have h := mirror_form_general Bool.not (by intro b; cases b <;> rfl) W
  unfold ParticlePatterns.Targets.HAND1.T4
  constructor
  · intro hs
    obtain ⟨m,b,hm,hb,hw⟩ := h.mp hs
    refine ⟨m false,b false,?_⟩
    have hm' := hm false
    have hb' := hb false
    simp only [Bool.not_false] at hm' hb'
    intro s l; rw [hw]; cases s <;> cases l <;> simp [hm',hb']
  · rintro ⟨m,b,h⟩ s l; rw [h,h]; cases s <;> cases l <;> rfl

open Wu in
/-- Instance of `wu_from_polarization`: `J = 5`, `J_f = 4` (ten doublets) gives the page's
factor `1/5` on the UNTRACED P14(b). -/
theorem wu_five (e l : Fin 10) (hel : e ≠ l) (ρ : Matrix (Cfg 10) (Cfg 10) ℂ)
    (hP14b : ∀ (p : Equiv.Perm (Fin 10)) x y, ρ (x ∘ p) (y ∘ p) = ρ x y)
    (O : Fin 3 → Matrix Bool Bool ℂ) (a : Fin 3) :
    expect ρ (slotOp e (O a)) = expect ρ ((1/2 : ℂ) • ∑ i, slotOp i (O a)) / 5 := by
  have h := (wu_from_polarization e l hel ρ hP14b O 0 (fun _ => 1) (fun _ => by simp)).2.2.1 a
  rw [h]; norm_num

/-! ## attr-mixing (MIX) -/

namespace Modes
open Filter

/-- One value plane. -/
abbrev V := ℝ × ℝ
/-- One mode's state `(X_n, P_n)`. -/
abbrev State := V × V

/-- `det(x, p) = x₁p₂ − x₂p₁`. -/
def det (x p : V) : ℝ := x.1*p.2-x.2*p.1
/-- `J_n = det(X_n, P_n)`. -/
def J (z : State) : ℝ := det z.1 z.2
/-- The rate of `J` at the state `z` moving with velocity `w`. -/
def rate (z w : State) : ℝ := det w.1 z.2 + det z.1 w.2

/-- DERIVED (mathematics): `dJ/dt` along a differentiable curve is its `rate`. -/
theorem hasDerivAt_J {z : ℝ → State} {w : State} {t : ℝ} (h : HasDerivAt z w t) :
    HasDerivAt (fun u => J (z u)) (rate (z t) w) t := by
  unfold J rate det
  have xp : HasDerivAt (fun u => (z u).1.1) w.1.1 t := by simpa using h.hasFDerivAt.fst.fst.hasDerivAt
  have xq : HasDerivAt (fun u => (z u).1.2) w.1.2 t := by simpa using h.hasFDerivAt.fst.snd.hasDerivAt
  have pp : HasDerivAt (fun u => (z u).2.1) w.2.1 t := by simpa using h.hasFDerivAt.snd.fst.hasDerivAt
  have pq : HasDerivAt (fun u => (z u).2.2) w.2.2 t := by simpa using h.hasFDerivAt.snd.snd.hasDerivAt
  convert (xp.mul pq).sub (xq.mul pp) using 1
  ring

/-- The motion of a generator `H`: Hamilton's equations `Ẋ = ∂H/∂P`, `Ṗ = −∂H/∂X`. -/
def canonical (H : State → ℝ) (z : State) : State :=
  let L := fderiv ℝ H z
  ((L ((0,0),(1,0)), L ((0,0),(0,1))),
   (-L ((1,0),(0,0)), -L ((0,1),(0,0))))

/-- DERIVED (mathematics): if the modal rates add to zero on every choice of states, each
modal rate is zero (set every other mode at its origin). -/
theorem isolate_modal_rates {ι : Type*} [Fintype ι] (F : ι → State → State)
    (h : ∀ z : ι → State, ∑ i, rate (z i) (F i (z i)) = 0) :
    ∀ i z, rate z (F i z) = 0 := by
  classical
  intro i z
  let q k := if k = i then z else (0 : State)
  have hsum := h q
  rw [sum_eq_single i] at hsum
  · simpa [q] using hsum
  · intro k _ hk
    simp [q,hk,rate,det]
  · simp

/-- Instance of `Peano.peano_exists` (mathematics): one planar position–momentum pair,
`ℝ⁴`. Through every state `q` at every time `t` passes a motion of every continuous
time-dependent field, defined near `t`. -/
theorem peano_local_existence (F : ℝ → State → State) (hF : Continuous F.uncurry)
    (t : ℝ) (q : State) : ∃ z : ℝ → State, z t = q ∧
      ∀ᶠ u in nhds t, HasDerivAt z (F u (z u)) u :=
  Peano.peano_exists F hF t q

/-- MIX c1 `separable_motion_keeps_each_circulation` (§3.4). For every finite set of
modes, each a planar pair `(X_n, P_n)` with `J_n = det(X_n, P_n)`, and every generator
`G = Σ_n G_n(X_n, P_n, t)` with each `G_n` jointly C¹ in state and time: if
`d(Σ_n J_n)/dt = 0` along every motion of `G` (`total`), then the rate of every `J_n`
vanishes at every state and time, so `dJ_n/dt = 0` along every motion, and each `J_n` is
constant along every motion of its mode. A motion is a solution of Hamilton's equations on
an open interval of times (the hypothesis `total` and step (2) use motions near each time
t); every motion at every real time is one. Whether the card holds when only motions at
every real time enter the hypothesis is not decided here: a C¹ generator's motions can end
in finite time, and step (2) then has no motion to use.

Premises: the identification of `J_n` with the signed circulation of mode `n` and of
`Σ_n J_n` with the kept total charge (P07, with EQP4 `pattern-charge-coupling`'s):
UNTRACED; both enter only through `total`. A motion of `G` is defined here as a solution of
Hamilton's equations of `G` near each time (mathematics); reading it as how the charge modes
move is P07 with EQP4 (UNTRACED). DERIVED: (1) `dJ_n/dt` is mode `n`'s own rate; (2) every
other mode set at its origin, where `J_k`'s gradient is zero; (3) so the rate of mode `n`
vanishes at every state; (4) sum. Step (2) needs a motion through every chosen state: the
canonical field of a C¹ generator is continuous, and Peano's theorem
(`peano_local_existence`, proved above) gives one. -/
theorem separable_motion_keeps_each_circulation {ι : Type*} [Fintype ι]
    (H : ι → ℝ → State → ℝ) (smooth : ∀ i, ContDiff ℝ 1 (H i).uncurry)
    (total : ∀ t (z : ι → ℝ → State), (∀ᶠ u in nhds t, ∀ i,
      HasDerivAt (z i) (canonical (H i u) (z i u)) u) →
      HasDerivAt (fun u => ∑ i, J (z i u)) 0 t) :
    (∀ i t q, rate q (canonical (H i t) q) = 0) ∧
    (∀ i (z : ℝ → State) t, HasDerivAt z (canonical (H i t) (z t)) t →
      HasDerivAt (fun u => J (z u)) 0 t) ∧
    ∀ i (w : ℝ → State), (∀ t, HasDerivAt w (canonical (H i t) (w t)) t) →
      ∀ t u, J (w t) = J (w u) := by
  classical
  have through (t : ℝ) (q : ι → State) : ∃ z : ι → ℝ → State, (∀ i, z i t = q i) ∧
      (∀ᶠ u in nhds t, ∀ i, HasDerivAt (z i) (canonical (H i u) (z i u)) u) := by
    have field (i : ι) : Continuous (fun u : ℝ × State => canonical (H i u.1) u.2) := by
      have d : Continuous (fun u : ℝ × State => fderiv ℝ (H i u.1) u.2) := by
        have h : ContDiffOn ℝ (0+1) (H i).uncurry (Set.univ ×ˢ Set.univ) := (smooth i).contDiffOn
        simpa using (ContDiffOn.fderiv_right isOpen_univ h).continuousOn
      exact ((d.clm_apply continuous_const).prodMk (d.clm_apply continuous_const)).prodMk
        ((d.clm_apply continuous_const).neg.prodMk (d.clm_apply continuous_const).neg)
    choose z hq hz using fun i => peano_local_existence (fun u => canonical (H i u)) (field i) t (q i)
    exact ⟨z,hq,Filter.eventually_all.mpr hz⟩
  have vanish (i : ι) (t : ℝ) (s : State) : rate s (canonical (H i t) s) = 0 := by
    apply isolate_modal_rates (fun k => canonical (H k t)) _ i s
    intro q
    obtain ⟨z,hq,hd⟩ := through t q
    simpa only [hq] using (HasDerivAt.fun_sum (u := Finset.univ)
      (fun k _ => hasDerivAt_J (hd.self_of_nhds k))).unique (total t z hd)
  refine ⟨vanish, fun i z t hz => by simpa [vanish] using hasDerivAt_J hz, ?_⟩
  intro i w hw t u
  have hd (a : ℝ) : HasDerivAt (fun b => J (w b)) 0 a := by
    simpa [vanish] using hasDerivAt_J (hw a)
  exact is_const_of_deriv_eq_zero (fun a => (hd a).differentiableAt) (fun a => (hd a).deriv) t u

/-- The reflection `D(x, y) = (x, −y)` on both value planes. -/
def reflected (z : State) : State := ((z.1.1,-z.1.2),(z.2.1,-z.2.2))
/-- The circular endpoint `X = A(1, 0)`, `P = μAΩ(0, s)`. -/
def circular (A μ Ω s : ℝ) : State := ((A,0),(0,μ*A*Ω*s))
/-- The path `cos θ z + sin θ Dz`. -/
def mixed (z : State) (θ : ℝ) : State := cos θ • z + sin θ • reflected z
/-- The modal energy `|P|²/(2μ) + μΩ²|X|²/2`. -/
def energy (μ Ω : ℝ) (z : State) : ℝ :=
  (z.2.1^2+z.2.2^2)/(2*μ) + μ*Ω^2*(z.1.1^2+z.1.2^2)/2

/-- DERIVED (mathematics): `energy` and `J` are the library's `Electric.modeEnergy` and
`Electric.modeJ` (P07's carrier) at the velocity `V = P/μ`. -/
theorem energy_eq_modeEnergy (μ Ω : ℝ) (hμ : μ ≠ 0) (z : State) :
    energy μ Ω z = Patterns.Analysis.Electric.modeEnergy μ Ω z.1 (μ⁻¹ • z.2) ∧
    J z = Patterns.Analysis.Electric.modeJ μ z.1 (μ⁻¹ • z.2) := by
  constructor
  · simp only [energy, Patterns.Analysis.Electric.modeEnergy, Patterns.Analysis.Electric.nsq,
      Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    field_simp
  · simp only [J, det, Patterns.Analysis.Electric.modeJ, Patterns.Analysis.Electric.eps,
      Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    field_simp

/-- MIX c2 `fixed_energy_path_to_partner` (§3.4). For every finite set of modes, every
`μ_n ≠ 0`, every `A_n, Ω_n` and `s_n = ±1`, on the circular endpoint
`h: X_n = A_n(1, 0), P_n = μ_n A_n Ω_n(0, s_n)` and the reflection `D(x, y) = (x, −y)`:
along `cos θ h + sin θ Dh`, at every `θ`, every modal energy is constant
(`E_n(θ) = E_n(0) = μ_n A_n² Ω_n²`), `J_n(θ) = J_n(0) cos 2θ`, the path starts at `h` and
reaches `Dh` at `θ = π/2`, and the total is `(Σ_n J_n(0)) cos 2θ` (so a tuple of total zero
stays at zero). Premises: `J_n` read as the signed circulation (P07): UNTRACED; `Dh` read
as the partner (P08, AS-P11's partner operation): UNTRACED; neither is used inside the
proof. DERIVED (mathematics): substitution and `cos² + sin² = 1`. -/
theorem fixed_energy_path_to_partner {ι : Type*} [Fintype ι] (A μ Ω s : ι → ℝ)
    (hμ : ∀ i, μ i ≠ 0) (hs : ∀ i, s i^2 = 1) :
    let h := fun i => circular (A i) (μ i) (Ω i) (s i)
    (∀ i θ, energy (μ i) (Ω i) (mixed (h i) θ) = energy (μ i) (Ω i) (h i) ∧
      energy (μ i) (Ω i) (h i) = μ i * A i^2 * Ω i^2) ∧
    (∀ i θ, J (mixed (h i) θ) = J (h i) * cos (2*θ)) ∧
    (∀ i, mixed (h i) 0 = h i ∧ mixed (h i) (π/2) = reflected (h i)) ∧
    ∀ θ, ∑ i, J (mixed (h i) θ) = (∑ i, J (h i)) * cos (2*θ) := by
  dsimp only
  have hJ (i : ι) (θ : ℝ) : J (mixed (circular (A i) (μ i) (Ω i) (s i)) θ) =
      J (circular (A i) (μ i) (Ω i) (s i)) * cos (2*θ) := by
    simp [J,det,mixed,circular,reflected,smul_eq_mul,cos_two_mul]
    linear_combination - (μ i * (A i)^2 * Ω i * s i) * (sin_sq_add_cos_sq θ)
  have hE (i : ι) (θ : ℝ) : energy (μ i) (Ω i) (mixed (circular (A i) (μ i) (Ω i) (s i)) θ) =
      μ i * A i^2 * Ω i^2 := by
    simp [energy,mixed,circular,reflected,smul_eq_mul]
    field_simp [hμ i]
    linear_combination (norm := ring_nf) (A i)^2 * (Ω i)^2 *
      (cos θ^2 - 2*cos θ*sin θ + sin θ^2) * (hs i) +
      2 * (A i)^2 * (Ω i)^2 * (sin_sq_add_cos_sq θ)
  have h0 (i : ι) : mixed (circular (A i) (μ i) (Ω i) (s i)) 0 =
      circular (A i) (μ i) (Ω i) (s i) := by simp [mixed]
  refine ⟨fun i θ => ⟨by rw [hE, ← hE i 0, h0], by rw [← hE i 0, h0]⟩, hJ,
    fun i => by simp [mixed], ?_⟩
  · intro θ
    simp only [hJ, ← sum_mul]

/-- DERIVED (mathematics): a cosine sum that vanishes at every time keeps vanishing after
two derivatives (the squared frequencies enter). -/
theorem square_relation (S : Finset ℝ) (c : ℝ → ℝ)
    (h : ∀ t : ℝ, ∑ a ∈ S, c a * cos (a*t) = 0) (t : ℝ) :
    ∑ a ∈ S, c a * a^2 * cos (a*t) = 0 := by
  have h₁ (u : ℝ) : ∑ a ∈ S, (-c a * a) * sin (a*u) = 0 := by
    have d : HasDerivAt (fun t : ℝ => ∑ a ∈ S, c a * cos (a*t))
        (∑ a ∈ S, (-c a * a) * sin (a*u)) u := by
      apply HasDerivAt.fun_sum
      intro a _
      convert (((hasDerivAt_id u).const_mul a).cos.const_mul (c a)) using 1 <;> simp
      ring
    rw [show (fun t : ℝ => ∑ a ∈ S, c a * cos (a*t)) = fun _ => 0 from funext h] at d
    exact d.unique (hasDerivAt_const _ _)
  have d : HasDerivAt (fun u : ℝ => ∑ a ∈ S, (-c a * a) * sin (a*u))
      (∑ a ∈ S, -(c a * a^2 * cos (a*t))) t := by
    apply HasDerivAt.fun_sum
    intro a _
    convert (((hasDerivAt_id t).const_mul a).sin.const_mul (-c a*a)) using 1 <;> simp
    ring
  rw [show (fun u : ℝ => ∑ a ∈ S, (-c a * a) * sin (a*u)) = fun _ => 0 from funext h₁] at d
  simpa using d.unique (hasDerivAt_const _ _)

/-- DERIVED (mathematics): `t ↦ cos(wt)` for distinct `w ≥ 0` are linearly independent. -/
theorem cos_independent (S : Finset ℝ) (hn : ∀ a ∈ S, 0 ≤ a) (c : ℝ → ℝ)
    (h : ∀ t : ℝ, ∑ a ∈ S, c a * cos (a*t) = 0) : ∀ a ∈ S, c a = 0 := by
  classical
  induction S using Finset.induction_on generalizing c with
  | empty => simp
  | @insert b S hb ih =>
    have adjusted (t : ℝ) : ∑ a ∈ S, (c a * (a^2-b^2)) * cos (a*t) = 0 := by
      have hs := square_relation (insert b S) c h t
      have ht := congrArg (fun z : ℝ => z*b^2) (h t)
      simp only [sum_insert hb, add_mul, sum_mul, zero_mul] at hs ht
      calc
        _ = (∑ a ∈ S, c a*a^2*cos (a*t)) - ∑ a ∈ S, c a*cos (a*t)*b^2 := by
          rw [← sum_sub_distrib]
          exact sum_congr rfl (fun _ _ => by ring)
        _ = 0 := by linarith
    have hs := ih (fun a ha => hn a (mem_insert_of_mem ha)) (fun a => c a*(a^2-b^2)) adjusted
    have hz : ∀ a ∈ S, c a = 0 := by
      intro a ha
      apply (mul_eq_zero.mp (hs a ha)).resolve_right
      intro hab
      have ha' := hn a (mem_insert_of_mem ha)
      have hb' := hn b (mem_insert_self _ _)
      have hne : a ≠ b := fun e => hb (e ▸ ha)
      have he : a^2 = b^2 := by linarith
      rw [sq_eq_sq_iff_abs_eq_abs, abs_of_nonneg ha', abs_of_nonneg hb'] at he
      exact hne he
    intro a ha
    rcases mem_insert.mp ha with rfl | ha
    · have ht := h 0
      simpa [hb, sum_eq_zero hz] using ht
    · exact hz _ ha

/-- DERIVED (mathematics): the form of c3 with every real `a` (for `a < 0` both sides
are empty sums). -/
theorem neutral_at_every_time_iff_all {ι : Type*} [Fintype ι] (r f : ι → ℝ) :
    (∀ t : ℝ, ∑ i, r i * cos (f i*t) = 0) ↔
      ∀ a : ℝ, ∑ i with |f i| = a, r i = 0 := by
  classical
  let S := univ.image (fun i => |f i|)
  let c := fun a : ℝ => ∑ i with |f i| = a, r i
  have grouped (t : ℝ) : ∑ a ∈ S, c a*cos (a*t) = ∑ i, r i*cos (f i*t) := by
    rw [← sum_fiberwise_of_maps_to (t := S) (g := fun i => |f i|)
      (fun i _ => mem_image_of_mem _ (mem_univ i)) (fun i => r i*cos (f i*t))]
    apply sum_congr rfl
    intro a _
    unfold c
    rw [sum_mul]
    apply sum_congr rfl
    intro i hi
    rw [← (mem_filter.mp hi).2]
    rcases le_or_gt 0 (f i) with hp | hn
    · rw [abs_of_nonneg hp]
    · rw [abs_of_neg hn, neg_mul, cos_neg]
  constructor
  · intro h a
    by_cases ha : a ∈ S
    · exact cos_independent S (by
        intro b hb
        obtain ⟨i, _, rfl⟩ := mem_image.mp hb
        exact abs_nonneg _) c (fun t => (grouped t).trans (h t)) _ ha
    · apply sum_eq_zero
      intro i hi
      exact (ha ((mem_filter.mp hi).2 ▸ mem_image_of_mem _ (mem_univ i))).elim
  · intro h t
    rw [← grouped]
    exact sum_eq_zero (fun a _ => by simp [c, h])

/-- MIX c3 `neutral_at_every_time_iff` (§3.4). For every finite tuple of values `r_n` and
every real rates `f_n`: `Σ_n r_n cos(f_n t) = 0` at every `t` exactly when, for every
`w ≥ 0`, the `r_n` with `|f_n| = w` add to zero. Premises: the tuple read as the charge
values of the modes and the rates as their rates (P07; the rates IMPORT): UNTRACED; not
used inside the proof. DERIVED (mathematics): linear independence of `t ↦ cos(wt)` for
distinct `w ≥ 0`, by eliminating the squared frequencies one at a time. -/
theorem neutral_at_every_time_iff {ι : Type*} [Fintype ι] (r f : ι → ℝ) :
    (∀ t : ℝ, ∑ i, r i * cos (f i*t) = 0) ↔
      ∀ w : ℝ, 0 ≤ w → ∑ i with |f i| = w, r i = 0 := by
  rw [neutral_at_every_time_iff_all]
  constructor
  · intro h w _; exact h w
  · intro h a
    rcases le_or_gt 0 a with ha | ha
    · exact h a ha
    · apply Finset.sum_eq_zero
      intro i hi
      have h1 := (Finset.mem_filter.mp hi).2
      have h2 := abs_nonneg (f i)
      linarith

variable {ι : Type*} [Fintype ι]
/-- Positions and velocities of every mode along one value direction. -/
abbrev Axis (ι : Type*) := (ι → ℝ) × (ι → ℝ)
/-- The coupling force `−Σ_k K_nk q_k`. -/
def force (K : ι → ι → ℝ) (q : ι → ℝ) (i : ι) : ℝ := -∑ j, K i j*q j

/-- The first-order generator of `Ẍ = −K X`. -/
def generator (K : ι → ι → ℝ) : Axis ι →L[ℝ] Axis ι :=
  let L : (ι → ℝ) →L[ℝ] (ι → ℝ) :=
    ContinuousLinearMap.pi (fun i => -(∑ j, K i j • ContinuousLinearMap.proj j))
  (ContinuousLinearMap.snd ℝ _ _).prod (L.comp (ContinuousLinearMap.fst ℝ _ _))
/-- DERIVED (mathematics): the generator in components. -/
theorem generator_apply (K : ι → ι → ℝ) (z : Axis ι) :
    generator K z = (z.2,force K z.1) := by
  ext i <;> simp [generator,force]

/-- A motion of `Ẍ = −K X` along one value direction, at every time. -/
def Motion (K : ι → ι → ℝ) (z : ℝ → Axis ι) : Prop :=
  ∀ t, HasDerivAt z (generator K (z t)) t
/-- DERIVED (mathematics): through every state passes a motion (the matrix exponential). -/
theorem exists_motion (K : ι → ι → ℝ) (z : Axis ι) :
    ∃ w : ℝ → Axis ι, Motion K w ∧ w 0 = z := by
  let L := generator K
  refine ⟨fun t => NormedSpace.exp (t • L) z, ?_, by simp⟩
  intro t
  simpa [L, mul_apply_eq_comp] using
    (hasDerivAt_exp_smul_const' L t).clm_apply (hasDerivAt_const t z)

/-- `J_n = det(X_n, Ẋ_n)` from the two value directions `x`, `y`. -/
def modeJ (x y : Axis ι) (i : ι) := x.1 i*y.2 i-y.1 i*x.2 i
/-- The rate `X_n^{(1)} F_n^{(2)} − X_n^{(2)} F_n^{(1)}` of `J_n`. -/
def torque (K : ι → ι → ℝ) (x y : ι → ℝ) (i : ι) :=
  x i*force K y i - y i*force K x i

/-- DERIVED (mathematics): the component derivatives of a motion. -/
theorem component_derivs {K : ι → ι → ℝ} {w : ℝ → Axis ι} (hw : Motion K w) (t : ℝ) (i : ι) :
    HasDerivAt (fun u => (w u).1 i) ((w t).2 i) t ∧
    HasDerivAt (fun u => (w u).2 i) (force K (w t).1 i) t := by
  have h := hw t
  rw [generator_apply] at h
  have h₁ : HasDerivAt (fun u => (w u).1) (w t).2 t := by simpa using h.hasFDerivAt.fst.hasDerivAt
  have h₂ : HasDerivAt (fun u => (w u).2) (force K (w t).1) t := by simpa using h.hasFDerivAt.snd.hasDerivAt
  exact ⟨hasDerivAt_pi.mp h₁ i,hasDerivAt_pi.mp h₂ i⟩

/-- DERIVED (mathematics): `dJ_n/dt = −Σ_k K_nk det(X_n, X_k)`. -/
theorem modeJ_deriv {K : ι → ι → ℝ} {x y : ℝ → Axis ι}
    (hx : Motion K x) (hy : Motion K y) (t : ℝ) (i : ι) :
    HasDerivAt (fun u => modeJ (x u) (y u) i) (torque K (x t).1 (y t).1 i) t := by
  obtain ⟨x₁,x₂⟩ := component_derivs hx t i
  obtain ⟨y₁,y₂⟩ := component_derivs hy t i
  unfold modeJ torque
  convert (x₁.mul y₂).sub (y₁.mul x₂) using 1
  ring

/-- DERIVED (mathematics): for symmetric `K` the rates add to zero. -/
theorem symmetric_total_torque (K : ι → ι → ℝ) (hK : ∀ i j, K i j = K j i) (x y : ι → ℝ) :
    ∑ i, torque K x y i = 0 := by
  simp only [torque,force,mul_neg,mul_sum,sum_sub_distrib,sum_neg_distrib,sub_eq_zero]
  congr 1
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  rw [hK j i]
  ring

/-- DERIVED (mathematics): for symmetric `K` the total is constant on every motion. -/
theorem total_constant {K : ι → ι → ℝ} (hK : ∀ i j, K i j = K j i)
    {x y : ℝ → Axis ι} (hx : Motion K x) (hy : Motion K y) (t u : ℝ) :
    ∑ i, modeJ (x t) (y t) i = ∑ i, modeJ (x u) (y u) i := by
  have h (v : ℝ) : HasDerivAt (fun w => ∑ i, modeJ (x w) (y w) i) 0 v := by
    simpa [symmetric_total_torque K hK] using HasDerivAt.fun_sum (u := univ)
      (fun i _ => modeJ_deriv hx hy v i)
  exact is_const_of_deriv_eq_zero (fun v => (h v).differentiableAt) (fun v => (h v).deriv) t u

/-- DERIVED (mathematics): one `J_n` is constant on every motion exactly when its row of
`K` is zero off the diagonal. -/
theorem mode_constant_iff (K : ι → ι → ℝ) (i : ι) :
    (∀ x y, Motion K x → Motion K y → ∀ t u, modeJ (x t) (y t) i = modeJ (x u) (y u) i) ↔
    ∀ j, j ≠ i → K i j = 0 := by
  classical
  constructor
  · intro h j hji
    let p : ι → ℝ := fun k => if k = i then 1 else 0
    let q : ι → ℝ := fun k => if k = j then 1 else 0
    obtain ⟨x,hx,hxi⟩ := exists_motion K (p,0)
    obtain ⟨y,hy,hyi⟩ := exists_motion K (q,0)
    have hd := modeJ_deriv hx hy 0 i
    have hc := funext (fun t => h x y hx hy t 0)
    rw [hc] at hd
    have hh := hd.unique (hasDerivAt_const _ _)
    simpa [hxi,hyi,torque,force,p,q,Ne.symm hji] using hh
  · intro h x y hx hy t u
    have hf (v : ι → ℝ) : force K v i = -K i i * v i := by
      unfold force
      rw [sum_eq_single i]
      · ring
      · intro j _ hj
        simp [h j hj]
      · simp
    have hd (w : ℝ) : HasDerivAt (fun a => modeJ (x a) (y a) i) 0 w := by
      convert modeJ_deriv hx hy w i using 1
      simp only [torque,hf]
      ring
    exact is_const_of_deriv_eq_zero (fun w => (hd w).differentiableAt) (fun w => (hd w).deriv) t u
/-- MIX c4 `uniform_coupling_keeps_total` (§3.5). For every finite set of modes and every
real symmetric coupling `K` acting the same on both value directions,
`Ẍ_n = −Σ_k K_nk X_k`, with `J_n = det(X_n, Ẋ_n)` (the planar motion is the pair `x, y`
of its two value directions): `Σ_n J_n` is constant along every motion; and every `J_n` is
constant along every motion exactly when `K_nk = 0` for `n ≠ k`. Premises: the sum read as
the total circulation, and such a `K` read on P07's carrier: UNTRACED; no construction on
file has such a `K`. DERIVED (mathematics): `dJ_n/dt = −Σ_k K_nk det(X_n, X_k)`, symmetry of
`K` against antisymmetry of `det`; the converse on actual motions, built by the matrix
exponential of the first-order system. -/
theorem uniform_coupling_keeps_total (K : ι → ι → ℝ) (hs : ∀ i j, K i j = K j i) :
    (∀ x y, Motion K x → Motion K y → ∀ t u,
      ∑ i, modeJ (x t) (y t) i = ∑ i, modeJ (x u) (y u) i) ∧
    ((∀ i x y, Motion K x → Motion K y → ∀ t u,
      modeJ (x t) (y t) i = modeJ (x u) (y u) i) ↔ ∀ i j, i ≠ j → K i j = 0) := by
  refine ⟨fun _ _ hx hy => total_constant hs hx hy,?_⟩
  constructor
  · intro h i j hij
    exact (mode_constant_iff K i).mp (h i) j hij.symm
  · intro h i
    exact (mode_constant_iff K i).mpr (fun j hji => h i j hji.symm)

/-- DERIVED (mathematics): the modal rate of the free oscillator vanishes (a step of the
c1 instance below). -/
theorem free_oscillator_test (μ Ω : ℝ) (z : State) :
    rate z (canonical (energy μ Ω) z) = 0 := by
  let I := hasFDerivAt_id (𝕜 := ℝ) z
  have hd := ((((I.snd.fst.pow 2).add (I.snd.snd.pow 2)).mul_const ((2*μ)⁻¹)).add
    ((((I.fst.fst.pow 2).add (I.fst.snd.pow 2)).const_mul (μ*Ω^2)).mul_const ((2:ℝ)⁻¹)))
  unfold canonical
  rw [show fderiv ℝ (energy μ Ω) z = _ from (by
    convert hd.fderiv using 2
    funext w
    simp [energy,div_eq_mul_inv])]
  simp [rate,det,smul_eq_mul]
  ring

/-- DERIVED (mathematics): the modal rate of `λ(t)J` vanishes, for every time dependence
(a step of the c1 instance below). -/
theorem lambdaJ_test (l : ℝ → ℝ) (t : ℝ) (z : State) :
    rate z (canonical (fun q => l t * J q) z) = 0 := by
  let I := hasFDerivAt_id (𝕜 := ℝ) z
  have hd := ((I.fst.fst.mul I.snd.snd).sub (I.fst.snd.mul I.snd.fst)).const_mul (l t)
  unfold canonical
  rw [show fderiv ℝ (fun q => l t * J q) z = _ from hd.fderiv]
  simp [rate,det,smul_eq_mul]
  ring

/-- Instance of `separable_motion_keeps_each_circulation`: free motion (it gives the J clause
of `oscillator_invariants`; that theorem's energy clause is not c1's) and, in a second mode,
the term `λ(t)J` alone with C¹ `λ`. EQP4's generator `E_n + λ(t)J_n` in ONE mode, with ANY
`λ`, is the checker's K4, K4b (in this file `eqp4_rate_zero` and `eqp4_circulation_kept`,
below). Each of the two modes here keeps its canonical `J_n`. -/
theorem oscillator_and_lambdaJ_instance (μ Ω : ℝ) (l : ℝ → ℝ) (hl : ContDiff ℝ 1 l) :
    let H : Bool → ℝ → State → ℝ := fun i t z => if i then l t * J z else energy μ Ω z
    ∀ i (w : ℝ → State), (∀ t, HasDerivAt w (canonical (H i t) (w t)) t) →
      ∀ t u, J (w t) = J (w u) := by
  dsimp only
  let H : Bool → ℝ → State → ℝ := fun i t z => if i then l t * J z else energy μ Ω z
  have smooth (i : Bool) : ContDiff ℝ 1 (H i).uncurry := by
    cases i <;> simp [H,J,det,energy] <;> fun_prop
  apply (separable_motion_keeps_each_circulation H smooth ?_).2.2
  intro t z hd
  have vanish (i : Bool) : rate (z i t) (canonical (H i t) (z i t)) = 0 := by
    cases i
    · exact free_oscillator_test μ Ω _
    · exact lambdaJ_test l t _
  simpa [vanish] using HasDerivAt.fun_sum (u := Finset.univ)
    (fun i _ => hasDerivAt_J (hd.self_of_nhds i))

/-- MIX c1's EQP4 test at the card's strength (SPEC 3.4: "any time dependence"): one mode
whose generator is the free energy plus `λ(t)J` (in ONE generator, as EQP4 has it), with ANY
time dependence `λ` (no regularity): the rate of `J` vanishes at every state and time. The
checker's K4 (CHECK-DRAFT-GENERAL-BATCH-3), statement word for word; its proof, with
Mathlib's current name `add_apply` for the deprecated `ContinuousLinearMap.add_apply`. It is
checked directly from the two steps above, not by applying c1. Premises: none (EQP4's
generator is the input; its reading is P07 with EQP4, UNTRACED, as in c1). -/
theorem eqp4_rate_zero (μ Ω : ℝ) (l : ℝ → ℝ) (t : ℝ) (z : Modes.State) :
    Modes.rate z (Modes.canonical (fun q => Modes.energy μ Ω q + l t * Modes.J q) z) = 0 := by
  have hE : DifferentiableAt ℝ (Modes.energy μ Ω) z := by
    unfold Modes.energy
    fun_prop
  have hJ : DifferentiableAt ℝ (fun q => l t * Modes.J q) z := by
    unfold Modes.J Modes.det
    fun_prop
  have hsplit : Modes.canonical (fun q => Modes.energy μ Ω q + l t * Modes.J q) z =
      Modes.canonical (Modes.energy μ Ω) z + Modes.canonical (fun q => l t * Modes.J q) z := by
    simp only [Modes.canonical, fderiv_fun_add hE hJ, add_apply,
      Prod.mk_add_mk, neg_add]
  have hlin : ∀ w₁ w₂ : Modes.State,
      Modes.rate z (w₁ + w₂) = Modes.rate z w₁ + Modes.rate z w₂ := by
    intro w₁ w₂
    simp only [Modes.rate, Modes.det, Prod.fst_add, Prod.snd_add]
    ring
  rw [hsplit, hlin, Modes.free_oscillator_test, Modes.lambdaJ_test, add_zero]

/-- MIX c1's EQP4 test, the kept circulation: `J` is constant along every motion (at every
real time) of the one generator `E + λ(t)J`, for every `λ`. The checker's K4b, statement
word for word; its proof, calling `eqp4_rate_zero` for K4. -/
theorem eqp4_circulation_kept (μ Ω : ℝ) (l : ℝ → ℝ) (w : ℝ → Modes.State)
    (hw : ∀ t, HasDerivAt w
      (Modes.canonical (fun q => Modes.energy μ Ω q + l t * Modes.J q) (w t)) t) (t u : ℝ) :
    Modes.J (w t) = Modes.J (w u) := by
  have hd (a : ℝ) : HasDerivAt (fun b => Modes.J (w b)) 0 a := by
    have h := Modes.hasDerivAt_J (hw a)
    rwa [eqp4_rate_zero] at h
  exact is_const_of_deriv_eq_zero (fun a => (hd a).differentiableAt) (fun a => (hd a).deriv) t u

/-- The three meson tuples times `J_*` (AS-P11, UNTRACED). -/
def mesonReadings (j : ℝ) : Fin 3 → Fin 5 → ℝ :=
  ![![-j,0,j,0,0], ![-j,0,0,0,j], ![0,0,-j,0,j]]
/-- The two occupied modes of each meson tuple. -/
def mesonSlots : Fin 3 → Fin 5 × Fin 5 := ![(0,2),(0,4),(2,4)]

/-- Instance of `fixed_energy_path_to_partner`: the K⁰, B_d and B_s tuples
`(−1, 0, +1, 0, 0)`, `(−1, 0, 0, 0, +1)`, `(0, 0, −1, 0, +1)` times `J_*` (AS-P11,
UNTRACED); each has total zero and stays at zero at every angle. -/
theorem neutral_meson_paths (k : Fin 3) (j : ℝ) (A μ Ω s : Fin 5 → ℝ)
    (hμ : ∀ i, μ i ≠ 0) (hs : ∀ i, s i^2 = 1)
    (hr : ∀ i, J (circular (A i) (μ i) (Ω i) (s i)) = mesonReadings j k i) (θ : ℝ) :
    ∑ i, J (mixed (circular (A i) (μ i) (Ω i) (s i)) θ) = 0 := by
  rw [(fixed_energy_path_to_partner A μ Ω s hμ hs).2.2.2 θ]
  simp only [hr]
  fin_cases k <;> simp [mesonReadings,Fin.sum_univ_succ]

/-- Instance of `neutral_at_every_time_iff`: two opposite values `a, −a` (`a ≠ 0`) stay
neutral at every time exactly when their rates have equal magnitude. -/
theorem opposite_pair_frequency_test {a p q : ℝ} (ha : a ≠ 0) :
    (∀ t : ℝ, a*cos (p*t) + (-a)*cos (q*t) = 0) ↔ |p| = |q| := by
  let f : Fin 2 → ℝ := ![p,q]
  let r : Fin 2 → ℝ := ![a,-a]
  have hpair := neutral_at_every_time_iff r f
  constructor
  · intro h
    have h' : ∀ t, ∑ i, r i*cos (f i*t) = 0 := by simpa [r,f,Fin.sum_univ_two] using h
    have h'' := hpair.mp h' |p| (abs_nonneg p)
    by_contra ne
    simp [r,f,sum_filter,Fin.sum_univ_two,Ne.symm ne,ha] at h''
  · intro h t
    have h' : cos (p*t) = cos (q*t) := by
      rw [← cos_abs (p*t), ← cos_abs (q*t), abs_mul, abs_mul,h]
    rw [h']
    ring
/-- Instance of `neutral_at_every_time_iff` (the test: K⁰'s tuple forces `|f₁| = |f₃|`):
for each of the three meson tuples, the two occupied modes need the same rate magnitude. -/
theorem neutral_meson_rates (k : Fin 3) (j : ℝ) (hj : j ≠ 0) (f : Fin 5 → ℝ) :
    (∀ t : ℝ, ∑ i, mesonReadings j k i * cos (f i*t) = 0) ↔
      |f (mesonSlots k).1| = |f (mesonSlots k).2| := by
  have h (a b : Fin 5) := opposite_pair_frequency_test (a := -j) (p := f a) (q := f b) (neg_ne_zero.mpr hj)
  fin_cases k
  · simpa [mesonReadings,mesonSlots,Fin.sum_univ_succ] using h 0 2
  · simpa [mesonReadings,mesonSlots,Fin.sum_univ_succ] using h 0 4
  · simpa [mesonReadings,mesonSlots,Fin.sum_univ_succ] using h 2 4

/-- The coupling `(5/2, 3/2; 3/2, 5/2)` of the library's two-mode theorem. -/
def benchmarkK (i j : Fin 2) : ℝ := if i = j then 5/2 else 3/2

/-- Instance of `uniform_coupling_keeps_total`: `K = (5/2, 3/2; 3/2, 5/2)` gives the
library's `Flavour.two_mode_circulation_conserved`, word for word, re-pointed. -/
theorem two_mode_circulation_instance {X₁a X₁b X₂a X₂b V₁a V₁b V₂a V₂b : ℝ → ℝ}
    (h1a : ∀ t, HasDerivAt X₁a (V₁a t) t) (h1b : ∀ t, HasDerivAt X₁b (V₁b t) t)
    (h2a : ∀ t, HasDerivAt X₂a (V₂a t) t) (h2b : ∀ t, HasDerivAt X₂b (V₂b t) t)
    (k1a : ∀ t, HasDerivAt V₁a (-(5 / 2) * X₁a t - 3 / 2 * X₂a t) t)
    (k1b : ∀ t, HasDerivAt V₁b (-(5 / 2) * X₁b t - 3 / 2 * X₂b t) t)
    (k2a : ∀ t, HasDerivAt V₂a (-(3 / 2) * X₁a t - 5 / 2 * X₂a t) t)
    (k2b : ∀ t, HasDerivAt V₂b (-(3 / 2) * X₁b t - 5 / 2 * X₂b t) t) (t : ℝ) :
    HasDerivAt (fun t => (X₁a t * V₁b t - X₁b t * V₁a t) + (X₂a t * V₂b t - X₂b t * V₂a t))
      0 t := by
  let x : ℝ → Axis (Fin 2) := fun t => (![X₁a t, X₂a t], ![V₁a t, V₂a t])
  let y : ℝ → Axis (Fin 2) := fun t => (![X₁b t, X₂b t], ![V₁b t, V₂b t])
  have mk (X₁ X₂ V₁ V₂ : ℝ → ℝ)
      (h1 : ∀ t, HasDerivAt X₁ (V₁ t) t) (h2 : ∀ t, HasDerivAt X₂ (V₂ t) t)
      (k1 : ∀ t, HasDerivAt V₁ (-(5 / 2) * X₁ t - 3 / 2 * X₂ t) t)
      (k2 : ∀ t, HasDerivAt V₂ (-(3 / 2) * X₁ t - 5 / 2 * X₂ t) t) :
      Motion benchmarkK (fun t => (![X₁ t, X₂ t], ![V₁ t, V₂ t])) := by
    intro t
    rw [generator_apply]
    refine HasDerivAt.prodMk (hasDerivAt_pi.mpr fun i => ?_) (hasDerivAt_pi.mpr fun i => ?_)
    · fin_cases i
      · simpa using h1 t
      · simpa using h2 t
    · fin_cases i
      · convert k1 t using 1 <;> simp [force, benchmarkK, Fin.sum_univ_two]
        ring
      · convert k2 t using 1 <;> simp [force, benchmarkK, Fin.sum_univ_two]
        ring
  have hc := (uniform_coupling_keeps_total benchmarkK
    (fun i j => by simp [benchmarkK, eq_comm])).1 x y (mk _ _ _ _ h1a h2a k1a k2a)
    (mk _ _ _ _ h1b h2b k1b k2b)
  have hf : (fun t => (X₁a t * V₁b t - X₁b t * V₁a t) + (X₂a t * V₂b t - X₂b t * V₂a t)) =
      fun _ => ∑ i, modeJ (x 0) (y 0) i := by
    funext u
    rw [← hc u 0]
    simp [modeJ, Fin.sum_univ_two, x, y]
    ring
  rw [hf]
  exact hasDerivAt_const _ _

end Modes

/-- `e^{ix}`. -/
def cis (x : ℝ) : ℂ := Complex.exp ((x : ℂ) * Complex.I)

/-- DERIVED (mathematics): the finite interference identity; equal diagonal intensities cancel. -/
theorem pairDifference {ι : Type*} [Fintype ι] [LinearOrder ι]
    (x y : ι → ℂ) (diag : ∀ i, Complex.normSq (x i) = Complex.normSq (y i)) :
    Complex.normSq (∑ i, x i) - Complex.normSq (∑ i, y i) =
    2 * ∑ i, ∑ j, if i < j then (x i * conj (x j) - y i * conj (y j)).re else 0 := by
  let D (i j : ι) := (x i * conj (x j) - y i * conj (y j)).re
  have expand (v : ι → ℂ) : Complex.normSq (∑ i, v i) =
      ∑ i, ∑ j, (v i * conj (v j)).re := by
    calc
      _ = ((∑ i, v i) * conj (∑ i, v i)).re := by rw [Complex.mul_conj, Complex.ofReal_re]
      _ = _ := by simp [Finset.sum_mul_sum, map_sum, Complex.re_sum]
  have sym i j : D i j = D j i := by simp [D, Complex.mul_re]; ring
  have split i j : D i j =
      (if i < j then D i j else 0) + (if j < i then D j i else 0) := by
    rcases lt_trichotomy i j with h|rfl|h
    · simp [h, h.not_gt]
    · simp only [D, lt_irrefl, ↓reduceIte, add_zero, Complex.mul_conj, diag, sub_self, Complex.zero_re]
    · simp [h, h.not_gt, sym i j]
  rw [expand, expand, ← Finset.sum_sub_distrib]
  simp_rw [← Finset.sum_sub_distrib, ← Complex.sub_re]
  change (∑ i, ∑ j, D i j) = _
  calc
    _ = _ := Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => split i j
    _ = _ := by
      simp_rw [Finset.sum_add_distrib]
      rw [Finset.sum_comm (f := fun i j => if j < i then D j i else 0)]
      ring

/-- DERIVED (mathematics): `e^{ia} conj(e^{ib}) = e^{i(a−b)}`. -/
theorem cis_pair (a b : ℝ) : cis a * conj (cis b) = cis (a-b) := by
  unfold cis
  rw [← Complex.exp_conj, ← Complex.exp_add]
  congr 1
  push_cast
  simp
  ring

/-- MIX c5 `odd_phase_difference` (§3.6). For every finite family of routes with real
strengths `A_j` (in particular `A_j ≥ 0`), even phases `δ_j` and odd phases `φ_j`:
`|Σ A_j e^{i(δ_j+φ_j)}|² − |Σ A_j e^{i(δ_j−φ_j)}|² =
−4 Σ_{j<k} A_j A_k sin(δ_j − δ_k) sin(φ_j − φ_k)`. Premises: the two sums read as a
reaction and its mirror-reversed partner through two or more routes (P11 two routes and
signed filters, P12 transition registration): UNTRACED, assumed; not used inside the proof.
DERIVED (mathematics): expand both moduli; `cos(a + b) − cos(a − b) = −2 sin a sin b`. -/
theorem odd_phase_difference {ι : Type*} [Fintype ι] [LinearOrder ι]
    (A δ φ : ι → ℝ) :
    Complex.normSq (∑ j, (A j : ℂ) * cis (δ j + φ j)) -
      Complex.normSq (∑ j, (A j : ℂ) * cis (δ j - φ j)) =
    -4 * ∑ j, ∑ k, if j < k then
      A j * A k * sin (δ j - δ k) * sin (φ j - φ k) else 0 := by
  have prod (u v : ℝ) (a b : ℝ) :
      (((u:ℂ)*cis a) * conj ((v:ℂ)*cis b)).re = u*v*cos (a-b) := by
    rw [map_mul, Complex.conj_ofReal, show (↑u*cis a)*(↑v*conj (cis b)) =
      ↑(u*v)* (cis a * conj (cis b)) by push_cast; ring, cis_pair]
    simp only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero, cis, Complex.exp_ofReal_mul_I_re]
  rw [pairDifference]
  · rw [show (-4:ℝ) = 2 * (-2) by norm_num, mul_assoc]
    congr 1
    simp_rw [Finset.mul_sum]
    apply Finset.sum_congr rfl; intro i _
    apply Finset.sum_congr rfl; intro j _
    split_ifs <;> simp only [Complex.sub_re, prod, mul_zero]
    rw [show δ i + φ i - (δ j + φ j) = (δ i-δ j)+(φ i-φ j) by ring,
      show δ i - φ i - (δ j - φ j) = (δ i-δ j)-(φ i-φ j) by ring,
      cos_add (δ i-δ j) (φ i-φ j), cos_sub (δ i-δ j) (φ i-φ j)]
    ring
  · intro i; simp only [Complex.normSq_eq_norm_sq, norm_mul, cis, Complex.norm_exp_ofReal_mul_I]

/-- The Hermitian overlap `Σ_i x̄_i y_i`. -/
def overlap {ι : Type*} [Fintype ι] (x y : ι → ℂ) := ∑ i, conj (x i) * y i
/-- The closed product `⟨x,y⟩⟨y,z⟩⟨z,x⟩` of three profiles. -/
def closedProduct {ι : Type*} [Fintype ι] (x y z : ι → ℂ) :=
  overlap x y * overlap y z * overlap z x

/-- DERIVED (mathematics): conjugate symmetry of the overlap. -/
theorem overlap_swap {ι : Type*} [Fintype ι] (x y : ι → ℂ) :
    overlap y x = conj (overlap x y) := by simp [overlap, mul_comm]

/-- DERIVED (mathematics): the closed product of three unit profiles on two modes takes
every principal argument `ψ ∈ (−π, π]`, and only these. -/
theorem unit_profiles_every_argument (ψ : ℝ) :
    (∃ x y z : Fin 2 → ℂ, overlap x x = 1 ∧ overlap y y = 1 ∧ overlap z z = 1 ∧
      closedProduct x y z ≠ 0 ∧ (closedProduct x y z).arg = ψ) ↔ ψ ∈ Set.Ioc (-π) π := by
  constructor
  · rintro ⟨x, y, z, _, _, _, _, rfl⟩
    exact ⟨Complex.neg_pi_lt_arg _, Complex.arg_le_pi _⟩
  · intro hψ
    let r (u : ℂ) := (Real.sqrt (1 + Complex.normSq u))⁻¹
    let f (u : ℂ) : Fin 2 → ℂ := ![↑(r u), ↑(r u) * u]
    have hpos (u : ℂ) : 0 < 1 + Complex.normSq u := by linarith [Complex.normSq_nonneg u]
    have hr (u : ℂ) : 0 < r u := inv_pos.mpr (Real.sqrt_pos.mpr (hpos u))
    have hpair (u v : ℂ) : overlap (f u) (f v) =
        ↑(r u * r v) * (1 + conj u * v) := by
      simp [overlap, f, Fin.sum_univ_two]; ring
    have hu (u : ℂ) : overlap (f u) (f u) = 1 := by
      rw [hpair, ← Complex.normSq_eq_conj_mul_self]
      norm_cast
      unfold r
      have h := hpos u
      have hs := Real.mul_self_sqrt h.le
      field_simp
      nlinarith
    let w := cis ψ - 1
    let c := (r 0 * r 1 * (r 1 * r w) * (r w * r 0))
    have hc : 0 < c := mul_pos (mul_pos (mul_pos (hr 0) (hr 1)) (mul_pos (hr 1) (hr w))) (mul_pos (hr w) (hr 0))
    have hval : closedProduct (f 0) (f 1) (f w) = ↑c * cis ψ := by
      simp only [closedProduct, hpair, map_zero, map_one, mul_zero, one_mul, add_zero,
        mul_one, w, c, Complex.ofReal_mul]
      ring
    refine ⟨f 0, f 1, f w, hu _, hu _, hu _, ?_, ?_⟩
    · rw [hval]; exact mul_ne_zero (by exact_mod_cast hc.ne') (Complex.exp_ne_zero _)
    · rw [hval, Complex.arg_ofReal_mul hc _, cis, Complex.arg_exp_mul_I, toIocMod_eq_self]
      simpa only [show -π + 2 * π = π by ring] using hψ

/-- MIX c6 (i), (ii) `partner_and_exchange_table` (§3.6). (i) For every input, the five
rows: the charge plane's closed product `B_Q = ⟨x,y⟩⟨y,z⟩⟨z,x⟩` of three profiles is
conjugated by the partner operation `D` and by reversing the loop; the colour pairing `D_C`
is kept by `D`, which acts on colour by the marked exchange `S`, and conjugated by exchanging
its inputs; the spin overlap `c†d` is kept by `D` (identity on spin) and conjugated by the
exchange; the ordered flavour timing comparison likewise; the colour contrast `Z_C` is
conjugated by `D` and kept by the exchange. (ii) `arg B_Q` takes every value: for every
`ψ ∈ (−π, π]` three unit profiles on two modes have `arg B_Q = ψ`, and no other value is a
principal argument.

Premises (named hypotheses): `hP07`, the charge reading `B_Q` on the charge profiles
(P07); `hP09`, the colour pairing as the overlap of colour profiles (P09), and the colour
contrast `Z_C` given by its two real quadratures, each symmetric in its inputs; `hP10`, the
spin overlap (P10); `hP02`, the ordered timing comparison at a reference mode (P02); `hAS`,
the partner operation of AS-P11 on each carrier (conjugation on the charge plane, `S` on
colour, the identity on spin and timing, the contrast's odd quadrature reversed). Each is
UNTRACED, with one exception. The Z_C clauses of `hP09` and the last two clauses of `hAS`
are the consequences of Z_C's definition on file (MX, 'Colour': Z_C = (|d₊|² + |d₋|²) +
i(|d₊|² − |d₋|²), d_± the two directions' contributions to the pairing; DEFINITION), derived
in the checker's K3; the one premise left is MX's own, the use of this contrast as a
transition quadrature (UNTRACED, 'an assumption of the example'). DERIVED (mathematics)
from these. (iii), the same rows under G4's continued coordinate, is Claude's: not
drafted. -/
theorem partner_and_exchange_table {X C Q F : Type*} [Fintype C] [Fintype Q]
    (D : X → X) (charge : X → Q → ℂ) (colour : X → C → ℂ) (S : Equiv.Perm C)
    (spinor : X → Fin 2 → ℂ) (timing : X → F → ℂ) (ref : F)
    (B : X → X → X → ℂ) (DC spinPair TF Z : X → X → ℂ)
    (even odd : X → X → ℝ)
    (hP07 : ∀ x y z, B x y z = closedProduct (charge x) (charge y) (charge z))
    (hP09 : (∀ x y, DC x y = overlap (colour x) (colour y)) ∧
      (∀ x y, Z x y = (even x y : ℂ) + (odd x y : ℂ)*Complex.I) ∧
      (∀ x y, even x y = even y x) ∧ (∀ x y, odd x y = odd y x))
    (hP10 : ∀ x y, spinPair x y = overlap (spinor x) (spinor y))
    (hP02 : ∀ x y, TF x y = conj (timing x ref) * timing y ref)
    (hAS : (∀ x i, charge (D x) i = conj (charge x i)) ∧
      (∀ x i, colour (D x) i = colour x (S i)) ∧
      (∀ x, spinor (D x) = spinor x) ∧ (∀ x, timing (D x) = timing x) ∧
      (∀ x y, even (D x) (D y) = even x y) ∧ (∀ x y, odd (D x) (D y) = -odd x y)) :
    (∀ x y z, B (D x) (D y) (D z) = conj (B x y z) ∧ B z y x = conj (B x y z) ∧
      DC (D x) (D y) = DC x y ∧ DC y x = conj (DC x y) ∧
      spinPair (D x) (D y) = spinPair x y ∧ spinPair y x = conj (spinPair x y) ∧
      TF (D x) (D y) = TF x y ∧ TF y x = conj (TF x y) ∧
      Z (D x) (D y) = conj (Z x y) ∧ Z y x = Z x y) ∧
    (∀ ψ : ℝ, (∃ x y z : Fin 2 → ℂ, overlap x x = 1 ∧ overlap y y = 1 ∧ overlap z z = 1 ∧
      closedProduct x y z ≠ 0 ∧ (closedProduct x y z).arg = ψ) ↔ ψ ∈ Set.Ioc (-π) π) := by
  obtain ⟨hq,hc,hs,ht,he,ho⟩ := hAS
  obtain ⟨hd,hz,hse,hso⟩ := hP09
  have cp x y : overlap (charge (D x)) (charge (D y)) = conj (overlap (charge x) (charge y)) := by
    simp [overlap,hq]
  constructor
  · intro x y z
    simp only [hP07, closedProduct, cp, hd, hP10, hP02, hz, hs, ht, he, ho,
      map_mul, map_add, Complex.conj_ofReal, Complex.conj_I, Complex.ofReal_neg,
      RingHomCompTriple.comp_apply, RingHom.id_apply]
    refine ⟨trivial, ?_, ?_, overlap_swap _ _, trivial, overlap_swap _ _, trivial, by ring, by ring, ?_⟩
    · rw [overlap_swap (charge y) (charge z), overlap_swap (charge x) (charge y), overlap_swap (charge z) (charge x)]; ring
    · simpa [overlap,hc] using Equiv.sum_comp S (fun i => conj (colour x i)*colour y i)
    · rw [hse y x,hso y x]
  · exact unit_profiles_every_argument

/-- DERIVED (mathematics): the reversed-difference identity for every finite family of
coefficients `b_m` and rates `ω_m`. -/
theorem pair_reverse_identity {ι : Type*} [Fintype ι] [LinearOrder ι]
    (b : ι → ℂ) (ω : ι → ℝ) (t : ℝ) :
    Complex.normSq (∑ i, b i * cis (-ω i*t)) -
      Complex.normSq (∑ i, conj (b i) * cis (-ω i*t)) =
      4 * ∑ i, ∑ j, if i < j then (b i * conj (b j)).im * sin ((ω i-ω j)*t) else 0 := by
  rw [pairDifference]
  · rw [show (4:ℝ)=2*2 by norm_num,mul_assoc]
    congr 1; simp_rw [Finset.mul_sum]
    apply Finset.sum_congr rfl; intro i _
    apply Finset.sum_congr rfl; intro j _
    split_ifs <;> try exact (mul_zero _).symm
    let z := b i * conj (b j)
    let x := (ω i-ω j)*t
    have phase : cis (-ω i*t)*conj (cis (-ω j*t)) = cis (-x) := by
      rw [cis_pair]; congr 1; dsimp [x]; ring
    have h (a c : ℂ) : (a*cis (-ω i*t))*conj (c*cis (-ω j*t)) =
        (a*conj c)*cis (-x) := by rw [map_mul,← phase]; ring
    rw [h,h,show conj (b i)*conj (conj (b j))=conj z by rw [map_mul]]
    change (z * cis (-x) - conj z * cis (-x)).re = 2*(z.im*sin x)
    simp only [Complex.sub_re, Complex.mul_re, Complex.conj_re, Complex.conj_im,
      cis, Complex.exp_ofReal_mul_I_im, Real.sin_neg]; ring
  · intro i; simp only [Complex.normSq_eq_norm_sq,norm_mul,Complex.norm_conj]

/-- The transition reading `P_{α→β}(τ) = |Σ_m U_βm Ū_αm e^{−iω_m τ}|²` of a table `U`. -/
def transition {ι : Type*} [Fintype ι] (U : Matrix ι ι ℂ) (ω : ι → ℝ) (α β : ι) (τ : ℝ) : ℝ :=
  Complex.normSq (∑ m, U β m * conj (U α m) * cis (-ω m * τ))

/-- MIX c7 (i) `reverse_difference_identity` (§3.6). For every finite band, every table `U`
(in particular every unitary one), every rows `α, β`, every rates and every `τ`, with
`b_m = U_βm Ū_αm`: `P_{α→β}(τ) − P_{β→α}(τ) = 4 Σ_{m<n} Im(b_m b̄_n) sin((ω_m − ω_n)τ)`.
Premises: the amplitudes and their squared moduli read as transition shares (P02 to P04;
P04's general form is `wf-born-rule`'s C1, C2): UNTRACED; not used inside the proof.
DERIVED (mathematics): expand; pair `(m, n)` with `(n, m)`. -/
theorem reverse_difference_identity {ι : Type*} [Fintype ι] [LinearOrder ι]
    (U : Matrix ι ι ℂ) (ω : ι → ℝ) (α β : ι) (τ : ℝ) :
    transition U ω α β τ - transition U ω β α τ =
      4 * ∑ m, ∑ k, if m < k then ((U β m * conj (U α m)) * conj (U β k * conj (U α k))).im *
        sin ((ω m - ω k) * τ) else 0 := by
  have e : transition U ω β α τ =
      Complex.normSq (∑ m, conj (U β m * conj (U α m)) * cis (-ω m * τ)) := by
    unfold transition
    congr 1
    apply Finset.sum_congr rfl
    intro m _
    simp only [map_mul, Complex.conj_conj]
    ring
  rw [e]
  exact pair_reverse_identity (fun m => U β m * conj (U α m)) ω τ

/-- MIX c7 (ii) (general over every two-mode table): for every unitary two-by-two table
(`U U† = 1`), every distinct rows `α ≠ β`, every rates and every `τ`: `Σ_m b_m = 0`, hence
the reversed difference is zero at every `τ`. -/
theorem reverse_difference_two_modes (U : Matrix (Fin 2) (Fin 2) ℂ) (hU : U * Uᴴ = 1)
    (α β : Fin 2) (hab : β ≠ α) (ω : Fin 2 → ℝ) (τ : ℝ) :
    (∑ m, U β m * conj (U α m)) = 0 ∧ transition U ω α β τ - transition U ω β α τ = 0 := by
  let b := fun i => U β i * conj (U α i)
  have hs : ∑ i, b i = 0 := by
    simpa [b, Matrix.mul_apply,Matrix.conjTranspose_apply,Matrix.one_apply,hab] using
      congrFun (congrFun hU β) α
  refine ⟨hs, ?_⟩
  rw [reverse_difference_identity]
  have hb : b 1 = -b 0 := by rw [Fin.sum_univ_two] at hs; linear_combination hs
  change 4*(∑ i, ∑ j, if i < j then (b i * conj (b j)).im * sin ((ω i-ω j)*τ) else 0) = 0
  simp [Fin.sum_univ_two, hb, Complex.mul_im]
  left; ring

/-! ### Reversal for the normalized Fourier table -/

section FourierTable
open Complex (I normSq isPrimitiveRoot_exp)
/-- The primitive root with positive Fourier sign. -/
def fourierRoot (N : ℕ) : ℂ := Complex.exp (2 * (Real.pi : ℂ) * I / N)
/-- Coefficient of the reciprocal row pair with cyclic offset `d`. -/
def fourierCoeff (N d m : ℕ) : ℂ := (fourierRoot N ^ d) ^ m / N
/-- Finite amplitude at frequencies `(m + 1)Ω`. -/
def fourierAmp (N : ℕ) (b : ℕ → ℂ) (Ω t : ℝ) : ℂ :=
  ∑ m ∈ range N, b m * Complex.exp (↑(-((m + 1 : ℕ) : ℝ) * Ω * t) * I)

/-- DERIVED (mathematics): the `d`th power of the primitive root. -/
lemma fourier_direction (N d : ℕ) :
    fourierRoot N ^ d = Complex.exp (↑(2 * Real.pi * d / N : ℝ) * I) := by
  unfold fourierRoot
  rw [← Complex.exp_mul_natCast]
  congr 1
  push_cast
  ring

/-- DERIVED (mathematics): conjugation inverts a root of unity. -/
lemma fourier_conj (N d : ℕ) : conj (fourierRoot N ^ d) = (fourierRoot N ^ d)⁻¹ := by
  rw [fourier_direction, ← Complex.exp_conj, ← Complex.exp_neg]
  simp [map_ofNat]

/-- The positive-sign Fourier table on `Fin N`, with entries of modulus `1/√N`. -/
def fourierMatrix (N : ℕ) : Matrix (Fin N) (Fin N) ℂ :=
  fun i m => (fourierRoot N ^ i.val) ^ m.val / (Real.sqrt N : ℝ)

/-- DERIVED (mathematics): the `N`-point Fourier table is unitary, for every `N ≥ 1`
(each pairwise row overlap is a geometric series). -/
theorem fourier_unitary {N : ℕ} (hN : 0 < N) :
    fourierMatrix N ∈ Matrix.unitaryGroup (Fin N) ℂ := by
  have hpr : IsPrimitiveRoot (fourierRoot N) N := isPrimitiveRoot_exp N hN.ne'
  have hn : (N : ℂ) ≠ 0 := by exact_mod_cast hN.ne'
  have hsq : (↑(Real.sqrt N) : ℂ) * ↑(Real.sqrt N) = N := by
    exact_mod_cast Real.mul_self_sqrt (Nat.cast_nonneg N : (0 : ℝ) ≤ N)
  apply Matrix.mem_unitaryGroup_iff.mpr
  ext i j
  let p := fourierRoot N ^ i.val
  let q := fourierRoot N ^ j.val
  have hp : p ^ N = 1 := by
    rw [show p ^ N = (fourierRoot N ^ N) ^ i.val by rw [← pow_mul, ← pow_mul, Nat.mul_comm],
      hpr.pow_eq_one, one_pow]
  have hq : q ^ N = 1 := by
    rw [show q ^ N = (fourierRoot N ^ N) ^ j.val by rw [← pow_mul, ← pow_mul, Nat.mul_comm],
      hpr.pow_eq_one, one_pow]
  have hq0 : q ≠ 0 := pow_ne_zero _ (hpr.ne_zero hN.ne')
  have row (m : Fin N) : fourierMatrix N i m * (star (fourierMatrix N)) m j =
      (p * q⁻¹) ^ m.val / N := by
    change (p ^ m.val / _) * conj (q ^ m.val / _) = _
    rw [map_div₀, map_pow, show conj q = q⁻¹ from fourier_conj _ _, Complex.conj_ofReal,
      div_mul_div_comm, hsq, mul_pow]
  rw [Matrix.mul_apply, Finset.sum_congr rfl (fun m _ => row m),
    ← Finset.sum_div, Fin.sum_univ_eq_sum_range]
  by_cases h : i = j
  · subst j
    have he : p = q := rfl
    rw [he, mul_inv_cancel₀ hq0, Matrix.one_apply_eq]
    simp [hn]
  · have hx : p * q⁻¹ ≠ 1 := fun he => h (Fin.ext (hpr.pow_inj i.isLt j.isLt ((mul_inv_eq_one₀ hq0).mp he)))
    have ha : (p * q⁻¹)^N = 1 := by simp [mul_pow, inv_pow, hp, hq]
    rw [geom_sum_eq hx, ha, sub_self, zero_div, zero_div, Matrix.one_apply_ne h]

/-- DERIVED (mathematics): the coefficients `b_m` of the rows `0, d` of the Fourier table. -/
theorem fourier_coeff_row {N : ℕ} [NeZero N] (d m : Fin N) :
    fourierCoeff N d.val m.val =
      fourierMatrix N d m * conj (fourierMatrix N 0 m) := by
  have hsq : (↑(Real.sqrt N) : ℂ) * ↑(Real.sqrt N) = N := by
    exact_mod_cast Real.mul_self_sqrt (Nat.cast_nonneg N : (0 : ℝ) ≤ N)
  simp only [fourierCoeff, fourierMatrix, Fin.val_zero, pow_zero, one_pow, map_div₀,
    map_one, Complex.conj_ofReal, div_mul_div_comm, mul_one, hsq]

/-- DERIVED (mathematics): the exponential form of each coefficient. -/
theorem fourier_coeff_exp (N d m : ℕ) : fourierCoeff N d m =
    Complex.exp (↑(2 * Real.pi * d * m / N : ℝ) * I) / N := by
  unfold fourierCoeff
  rw [fourier_direction, ← Complex.exp_mul_natCast]
  congr 2
  push_cast
  ring

/-- DERIVED (mathematics), general over `N` and the offset `d`: for every `d` with `N ∤ 2d`
and every `Ω ≠ 0`, the reversed difference of the rows `0` and `d` of the Fourier table takes
the value `−1` at `τ = −2πd/(NΩ)`. -/
theorem fourier_disparity {N d : ℕ} (hN : 0 < N) (hd : ¬ N ∣ 2 * d)
    {Ω : ℝ} (hΩ : Ω ≠ 0) :
    ∃ t : ℝ, normSq (fourierAmp N (fourierCoeff N d) Ω t) -
      normSq (fourierAmp N (fun m => conj (fourierCoeff N d m)) Ω t) = -1 := by
  let θ : ℝ := 2 * Real.pi * d / N
  let q := fourierRoot N ^ d
  have hq : q = Complex.exp (↑θ * I) := fourier_direction N d
  have hqn : ‖q‖ = 1 := hq ▸ Complex.norm_exp_ofReal_mul_I θ
  have hq0 : q ≠ 0 := hq ▸ Complex.exp_ne_zero _
  have hN0 : (N : ℂ) ≠ 0 := by exact_mod_cast hN.ne'
  have hphase (m : ℕ) : Complex.exp (↑(-((m + 1 : ℕ) : ℝ) * Ω * (-θ / Ω)) * I) = q ^ (m + 1) := by
    rw [hq, ← Complex.exp_natCast_mul]
    congr 1
    push_cast
    have hΩc : (Ω : ℂ) ≠ 0 := by exact_mod_cast hΩ
    field_simp
  have hs (p : ℂ) : fourierAmp N (fun m => p ^ m / N) Ω (-θ / Ω) =
      (∑ m ∈ range N, (p * q) ^ m) * (q / N) := by
    unfold fourierAmp
    rw [Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro m _
    rw [hphase, pow_succ, mul_pow]
    ring
  have hpr : IsPrimitiveRoot (fourierRoot N) N := isPrimitiveRoot_exp N hN.ne'
  have hmul : q * q = fourierRoot N ^ (2 * d) := by simp [q, two_mul, pow_add]
  have hne : q * q ≠ 1 := by rw [hmul]; exact fun h => hd (hpr.dvd_of_pow_eq_one _ h)
  have hpow : (q * q) ^ N = 1 := by
    rw [hmul, ← pow_mul, Nat.mul_comm, pow_mul, hpr.pow_eq_one, one_pow]
  have hzero : ∑ m ∈ range N, (q * q) ^ m = 0 := by rw [geom_sum_eq hne, hpow, sub_self, zero_div]
  have hf : fourierAmp N (fourierCoeff N d) Ω (-θ / Ω) = 0 := by
    change fourierAmp N (fun m => q ^ m / N) _ _ = _
    rw [hs, hzero, zero_mul]
  have hh : (fun m => conj (fourierCoeff N d m)) = fun m => q⁻¹ ^ m / N := by
    funext m
    simp [fourierCoeff, q, fourier_conj]
  have hr : fourierAmp N (fun m => conj (fourierCoeff N d m)) Ω (-θ / Ω) = q := by
    rw [hh, hs, inv_mul_cancel₀ hq0]
    simp
    field_simp
  refine ⟨-θ / Ω, ?_⟩
  rw [hf, hr, Complex.normSq_eq_norm_sq q, hqn]
  norm_num

/-- MIX c7 (iii) (general over every `N ≥ 3`): the `N`-point Fourier table is unitary and,
with `ω_m = (m + 1)ω_F`, `ω_F ≠ 0`, the reversed difference between its rows `0` and `1`
takes the value `−1` at some `τ`: it is not zero as a function of `τ`. -/
theorem reverse_difference_fourier {N : ℕ} [NeZero N] (hN : 3 ≤ N) {Ω : ℝ} (hΩ : Ω ≠ 0) :
    fourierMatrix N ∈ Matrix.unitaryGroup (Fin N) ℂ ∧
    ∃ τ : ℝ, transition (fourierMatrix N) (fun m => ((m : ℕ) + 1 : ℝ) * Ω) 0 ⟨1, by omega⟩ τ -
      transition (fourierMatrix N) (fun m => ((m : ℕ) + 1 : ℝ) * Ω) ⟨1, by omega⟩ 0 τ = -1 := by
  obtain ⟨τ, hτ⟩ := fourier_disparity (N := N) (d := 1) (by omega)
    (Nat.not_dvd_of_pos_of_lt (by decide) (by omega)) hΩ
  refine ⟨fourier_unitary (by omega), τ, ?_⟩
  have hrow (m : Fin N) : fourierMatrix N ⟨1, by omega⟩ m * conj (fourierMatrix N 0 m) =
      fourierCoeff N 1 m.val := (fourier_coeff_row ⟨1, by omega⟩ m).symm
  have hph (m : Fin N) : cis (-(((m : ℕ) + 1 : ℝ) * Ω) * τ) =
      Complex.exp (↑(-(((m : ℕ) + 1 : ℕ) : ℝ) * Ω * τ) * I) := by
    unfold cis; congr 2; push_cast; ring
  have s1 : (∑ m : Fin N, fourierMatrix N ⟨1, by omega⟩ m * conj (fourierMatrix N 0 m) *
      cis (-(((m : ℕ) + 1 : ℝ) * Ω) * τ)) = ∑ m ∈ Finset.range N, fourierCoeff N 1 m *
      Complex.exp (↑(-(((m + 1 : ℕ)) : ℝ) * Ω * τ) * I) := by
    rw [Finset.sum_range]
    apply Finset.sum_congr rfl
    intro m _
    rw [hrow, hph]
  have s2 : (∑ m : Fin N, fourierMatrix N 0 m * conj (fourierMatrix N ⟨1, by omega⟩ m) *
      cis (-(((m : ℕ) + 1 : ℝ) * Ω) * τ)) = ∑ m ∈ Finset.range N, conj (fourierCoeff N 1 m) *
      Complex.exp (↑(-(((m + 1 : ℕ)) : ℝ) * Ω * τ) * I) := by
    rw [Finset.sum_range]
    apply Finset.sum_congr rfl
    intro m _
    rw [← hrow, hph, map_mul, Complex.conj_conj]
    ring
  have e1 : transition (fourierMatrix N) (fun m => ((m : ℕ) + 1 : ℝ) * Ω) 0 ⟨1, by omega⟩ τ =
      normSq (fourierAmp N (fourierCoeff N 1) Ω τ) := by
    unfold transition fourierAmp
    exact congrArg Complex.normSq s1
  have e2 : transition (fourierMatrix N) (fun m => ((m : ℕ) + 1 : ℝ) * Ω) ⟨1, by omega⟩ 0 τ =
      normSq (fourierAmp N (fun m => conj (fourierCoeff N 1 m)) Ω τ) := by
    unfold transition fourierAmp
    exact congrArg Complex.normSq s2
  rw [e1, e2]; exact hτ

/-- Instance of `fourier_coeff_exp` (the c7 test `N = 3`): `Im(b₀ b̄₁) = −√3/18` for the
rows `0, 1` of the three-point table. -/
theorem fourier_n3_pair : ((fourierCoeff 3 1 0) * conj (fourierCoeff 3 1 1)).im =
    -Real.sqrt 3 / 18 := by
  rw [fourier_coeff_exp, fourier_coeff_exp]
  norm_num [Complex.mul_im, Complex.div_ofNat_im, Complex.div_ofNat_re, Complex.exp_im]
  norm_num [map_ofNat, Complex.div_ofNat_im, Complex.exp_im, Complex.div_ofNat_re, Complex.mul_I_re, Complex.mul_I_im]
  rw [show 2 * Real.pi / 3 = Real.pi - Real.pi / 3 by ring, Real.sin_pi_sub, Real.sin_pi_div_three]
  ring

end FourierTable

/-- Instance of `odd_phase_difference`: two routes give MX §13's boxed line. -/
theorem odd_phase_two_route_test (A δ φ : Fin 2 → ℝ) :
    Complex.normSq ((A 0 : ℂ) * cis (δ 0 + φ 0) + (A 1 : ℂ) * cis (δ 1 + φ 1)) -
      Complex.normSq ((A 0 : ℂ) * cis (δ 0 - φ 0) + (A 1 : ℂ) * cis (δ 1 - φ 1)) =
    -4 * (A 0 * A 1 * sin (δ 0 - δ 1) * sin (φ 0 - φ 1)) := by
  simpa [Fin.sum_univ_two] using odd_phase_difference A δ φ

/-- Instance of `partner_and_exchange_table` (its test `B_Q = (1 + i)/4`): three unit
charge profiles with that closed product; reversing the loop conjugates it. -/
theorem closed_product_unit_test :
    let r : ℂ := ↑(Real.sqrt 2 / 2)
    let x : Fin 2 → ℂ := ![1, 0]
    let y : Fin 2 → ℂ := ![r, r]
    let z : Fin 2 → ℂ := ![r, Complex.I * r]
    overlap x x = 1 ∧ overlap y y = 1 ∧ overlap z z = 1 ∧
      closedProduct x y z = (1 + Complex.I) / 4 ∧
      closedProduct z y x = conj ((1 + Complex.I) / 4) := by
  let r : ℂ := ↑(Real.sqrt 2 / 2)
  let x : Fin 2 → ℂ := ![1, 0]
  let y : Fin 2 → ℂ := ![r, r]
  let z : Fin 2 → ℂ := ![r, Complex.I * r]
  change overlap x x = 1 ∧ overlap y y = 1 ∧ overlap z z = 1 ∧
      closedProduct x y z = _ ∧ closedProduct z y x = _
  have hr : r ^ 2 = 1 / 2 := by
    have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)
    have hh : (Real.sqrt 2 / 2)^2 = 1 / 2 := by nlinarith
    simpa [r] using congrArg Complex.ofReal hh
  have hc : conj r = r := Complex.conj_ofReal _
  have hval : closedProduct x y z = (1 + Complex.I) / 4 := by
    simp [closedProduct, overlap, x, y, z, Fin.sum_univ_two, hc]
    linear_combination (1 + Complex.I) * (r^2 + 1/2) * hr
  refine ⟨by simp [overlap,x,Fin.sum_univ_two], ?_, ?_, hval, ?_⟩
  · simp [overlap, y, Fin.sum_univ_two, hc]
    linear_combination 2 * hr
  · simp [overlap, z, Fin.sum_univ_two, hc]
    grind +ring [Complex.I_mul_I]
  · rw [← hval]
    unfold closedProduct
    rw [overlap_swap y z, overlap_swap x y, overlap_swap z x, map_mul, map_mul]
    ring

/-! ## space-inertia (INERTIA) -/

/-! ### Normalized circle profiles and their nodes -/

open Patterns.Analysis.Spectra (profile_overlap)

/-- The degree-`n` normalized cosine profile with origin `a`. -/
def circleCos (n : ℕ) (a t : ℝ) : ℝ := √2 * cos (n * (t - a))
/-- The corresponding normalized sine profile. -/
def circleSin (n : ℕ) (a t : ℝ) : ℝ := √2 * sin (n * (t - a))
/-- Full-circle overlap with normalized measure `dt/(2π)`. -/
def circlePair (f g : ℝ → ℝ) : ℝ := 1 / (2 * π) * ∫ t in (0 : ℝ)..(2 * π), f t * g t

/-- DERIVED (mathematics): the sine profile is the cosine profile shifted a quarter wave. -/
lemma circleSin_shift {k : ℕ} (hk : 0 < k) (a : ℝ) :
    circleSin k a = circleCos k (a + π / (2 * k)) := by
  funext t
  have hk' : (k : ℝ) ≠ 0 := by exact_mod_cast hk.ne'
  rw [circleSin, circleCos, show (k : ℝ) * (t - (a + π / (2 * k))) = k * (t - a) - π / 2 by
    field_simp; ring, cos_sub_pi_div_two]

/-- DERIVED (mathematics): cosine and sine profiles of every two positive degrees are orthogonal. -/
lemma circleCS {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (a : ℝ) :
    circlePair (circleCos n a) (circleSin m a) = 0 := by
  rw [circleSin_shift hm]
  unfold circlePair circleCos
  rw [profile_overlap hn hm]
  split_ifs with h
  · subst m
    have hn' : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
    rw [show (n : ℝ) * (a - (a + π / (2 * n))) = -(π / 2) by field_simp; ring,
      cos_neg, cos_pi_div_two]
  · rfl

/-- DERIVED (mathematics): the overlaps, the current and the zero set on the line. -/
theorem circle_core {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (a : ℝ) :
    circlePair (circleCos n a) (circleCos m a) = (if n = m then 1 else 0) ∧
    circlePair (circleSin n a) (circleSin m a) = (if n = m then 1 else 0) ∧
    circlePair (circleCos n a) (circleSin m a) = 0 ∧
    (∫ t in (0 : ℝ)..(2 * π), circleCos n a t * deriv (circleCos n a) t) = 0 ∧
    (∀ t, circleCos n a t = 0 ↔ ∃ j : ℤ, t = a + (2 * j + 1) * π / (2 * n)) := by
  have hn' : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  refine ⟨?_, ?_, circleCS hn hm a, ?_, ?_⟩
  · simpa [circlePair, circleCos] using profile_overlap hn hm a a
  · rw [circleSin_shift hn, circleSin_shift hm]
    unfold circlePair circleCos
    rw [profile_overlap hn hm]
    split_ifs with h
    · subst m; simp
    · rfl
  · have hd (t : ℝ) : deriv (circleCos n a) t = -(n : ℝ) * circleSin n a t := by
      have h := (((hasDerivAt_id t).sub_const a).const_mul (n : ℝ)).cos.const_mul (√2)
      unfold circleCos circleSin
      simp only [id_eq] at h
      rw [h.deriv]
      ring
    simp_rw [hd, show ∀ t : ℝ, circleCos n a t * (-(n : ℝ) * circleSin n a t) =
        -(n : ℝ) * (circleCos n a t * circleSin n a t) from fun t => by ring]
    rw [intervalIntegral.integral_const_mul]
    have h := circleCS hn hn a
    unfold circlePair at h
    have h0 := (mul_eq_zero.mp h).resolve_left (by positivity)
    rw [h0, mul_zero]
  · intro t
    rw [circleCos, mul_eq_zero, or_iff_right (by positivity : √(2 : ℝ) ≠ 0), cos_eq_zero_iff]
    apply exists_congr
    intro j
    constructor <;> intro h <;> field_simp at h ⊢ <;> linarith

/-- DERIVED (mathematics): on the turn `[a, a + 2π)` the zeros are the `2n` points
`a + (2j + 1)π/(2n)`, `j = 0, …, 2n − 1`. -/
theorem circle_nodes_interval {n : ℕ} (hn : 0 < n) (a t : ℝ) :
    (t ∈ Set.Ico a (a + 2 * π) ∧ circleCos n a t = 0) ↔
      ∃ j : Fin (2 * n), t = a + (2 * (j : ℝ) + 1) * π / (2 * n) := by
  have hden : 0 < (2 * n : ℝ) := by positivity
  have hz := (circle_core hn hn a).2.2.2.2 t
  constructor
  · rintro ⟨⟨hl, hu⟩, h⟩
    obtain ⟨j, rfl⟩ := hz.mp h
    have l : 0 ≤ ((2 * (j : ℝ) + 1) * π / (2 * n)) := by linarith
    have u : (2 * (j : ℝ) + 1) * π / (2 * n) < 2 * π := by linarith
    have lp : 0 ≤ (2 * (j : ℝ) + 1) * π := by
      simpa only [zero_mul] using (le_div_iff₀ hden).mp l
    have up := (div_lt_iff₀ hden).mp u
    have lr : 0 ≤ 2 * (j : ℝ) + 1 := nonneg_of_mul_nonneg_left lp pi_pos
    have ur : 2 * (j : ℝ) + 1 < 4 * n := by
      apply lt_of_mul_lt_mul_right (α := ℝ) (a := π) _ pi_pos.le
      nlinarith only [up]
    have li : 0 ≤ 2 * j + 1 := by exact_mod_cast lr
    have ui : 2 * j + 1 < 4 * (n : ℤ) := by exact_mod_cast ur
    have hj : 0 ≤ j := by omega
    refine ⟨⟨j.toNat, by omega⟩, ?_⟩
    have hc : (j.toNat : ℝ) = (j : ℝ) := by exact_mod_cast Int.toNat_of_nonneg hj
    simp only [hc]
  · rintro ⟨j, rfl⟩
    constructor
    · constructor
      · exact le_add_of_nonneg_right (by positivity)
      · apply add_lt_add_right
        apply (div_lt_iff₀ hden).mpr
        have hj : (j : ℝ) + 1 ≤ 2 * n := by exact_mod_cast j.isLt
        nlinarith [mul_nonneg (sub_nonneg.mpr hj) pi_pos.le, pi_pos]
    · exact hz.mpr ⟨(j.val : ℤ), by simp⟩

/-- DERIVED (mathematics): distinct indices give distinct zeros. -/
theorem circle_node_injective {n : ℕ} (hn : 0 < n) (a : ℝ) :
    Function.Injective (fun j : Fin (2 * n) => a + (2 * (j : ℝ) + 1) * π / (2 * n)) := by
  intro i j h
  have hden : (2 * n : ℝ) ≠ 0 := by positivity
  have hh := add_left_cancel h
  have hnum := (div_left_inj₀ hden).mp hh
  have hij := mul_right_cancel₀ pi_ne_zero hnum
  apply Fin.ext
  exact_mod_cast (show (i.val : ℝ) = (j.val : ℝ) by linarith)

/-- INERTIA c2 `circle_profiles_any_phase` (§§3.2, 3.5; over GEO.circle.spectrum's class,
so K_G at frozen F_G and K_E cite it). For all degrees `n, m ≥ 1` and every phase `θ₀ = a`,
with `φ_n = √2 cos n(θ − θ₀)`, its sine partner, and the measure `dθ/(2π)` on one turn:
`⟨φ_n, φ_m⟩ = δ_nm`; the same for the sine partners; zero between a cosine and a sine
profile; `∫ φ_n φ_n′ dθ = 0` (zero mean angular current); `φ_n = 0` exactly at
`θ₀ + (2j + 1)π/(2n)`, `j ∈ ℤ`, and on the turn `[θ₀, θ₀ + 2π)` exactly at the `2n` distinct
points `j = 0, …, 2n − 1`. Premises: none used; the Form of K_I (IP1, IP2, IP4: UNTRACED,
selected) only names the class. DERIVED (mathematics) from the library's
`Spectra.profile_overlap` (called). Instance of `object-geometry` c6 `circle_modes_general`
(ii) at V = ℝ (the K_I instance; `space-inertia` c2 cites c6 since 5 December, 23:01 and
23:26 PST), with two clauses c6 (ii) does not yet carry: the zero mean angular current and
the distinctness of the 2n zeros. -/
theorem circle_profiles_any_phase {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (a : ℝ) :
    circlePair (circleCos n a) (circleCos m a) = (if n = m then 1 else 0) ∧
    circlePair (circleSin n a) (circleSin m a) = (if n = m then 1 else 0) ∧
    circlePair (circleCos n a) (circleSin m a) = 0 ∧
    (∫ t in (0 : ℝ)..(2 * π), circleCos n a t * deriv (circleCos n a) t) = 0 ∧
    (∀ t, circleCos n a t = 0 ↔ ∃ j : ℤ, t = a + (2 * j + 1) * π / (2 * n)) ∧
    (∀ t, (t ∈ Set.Ico a (a + 2 * π) ∧ circleCos n a t = 0) ↔
      ∃ j : Fin (2 * n), t = a + (2 * (j : ℝ) + 1) * π / (2 * n)) ∧
    Function.Injective (fun j : Fin (2 * n) => a + (2 * (j : ℝ) + 1) * π / (2 * n)) :=
  ⟨(circle_core hn hm a).1, (circle_core hn hm a).2.1, (circle_core hn hm a).2.2.1,
    (circle_core hn hm a).2.2.2.1, (circle_core hn hm a).2.2.2.2,
    circle_nodes_interval hn a, circle_node_injective hn a⟩

/-- Instance of `circle_profiles_any_phase` (its test `θ₀ = 0`): the cosine–sine overlap at
equal degree is the library's `Spectra.profiles_orthogonal`, re-pointed (degree `0`, where the
sine profile is zero, is immediate). -/
theorem profiles_orthogonal_instance (n : ℕ) :
    1 / (2 * π) * ∫ θ in (0:ℝ)..(2 * π), (√2 * cos (n * θ)) * (√2 * sin (n * θ)) = 0 := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp
  · have h := (circle_profiles_any_phase hn hn 0).2.2.1
    simpa [circlePair, circleCos, circleSin] using h

end GeneralBatch3

/-! ## Axioms of every theorem -/

#print axioms GeneralBatch3.Peano.trunc_continuous
#print axioms GeneralBatch3.Peano.trunc_norm_le
#print axioms GeneralBatch3.Peano.trunc_eq
#print axioms GeneralBatch3.Peano.peano_exists
#print axioms GeneralBatch3.exp_involution
#print axioms GeneralBatch3.bloch_eq
#print axioms GeneralBatch3.dot_self_three
#print axioms GeneralBatch3.dot_self_pos
#print axioms GeneralBatch3.unitDir_sq
#print axioms GeneralBatch3.dot_orth
#print axioms GeneralBatch3.handed_core
#print axioms GeneralBatch3.handed_reading
#print axioms GeneralBatch3.one_phase_on_any_clock
#print axioms GeneralBatch3.HandBoost.generator_pairs
#print axioms GeneralBatch3.HandBoost.generator_examples
#print axioms GeneralBatch3.HandBoost.push_det
#print axioms GeneralBatch3.HandBoost.root_det
#print axioms GeneralBatch3.HandBoost.W_special
#print axioms GeneralBatch3.HandBoost.W_comp
#print axioms GeneralBatch3.HandBoost.axisExp_add
#print axioms GeneralBatch3.HandBoost.axisExp_pos
#print axioms GeneralBatch3.HandBoost.axisExp_root
#print axioms GeneralBatch3.HandBoost.axisExp_collinear
#print axioms GeneralBatch3.HandBoost.momentum_det
#print axioms GeneralBatch3.HandBoost.two_boost_actions
#print axioms GeneralBatch3.HandBoost.opposite_generator_test
#print axioms GeneralBatch3.HandBoost.collinear_test
#print axioms GeneralBatch3.boost_norm
#print axioms GeneralBatch3.share_formula
#print axioms GeneralBatch3.HandResponse.intensity_formula
#print axioms GeneralBatch3.HandResponse.gain_disk
#print axioms GeneralBatch3.HandResponse.total_zero
#print axioms GeneralBatch3.HandResponse.beta_complement
#print axioms GeneralBatch3.HandResponse.response_formula
#print axioms GeneralBatch3.HandResponse.ppar_formula
#print axioms GeneralBatch3.HandResponse.response_rigidity
#print axioms GeneralBatch3.HandResponse.family_rigidity
#print axioms GeneralBatch3.boosted_shares
#print axioms GeneralBatch3.boosted_norm_false_at_zero
#print axioms GeneralBatch3.eigen_exp
#print axioms GeneralBatch3.boosted_norm_eigen
#print axioms GeneralBatch3.boosted_norm_first_form_iff_unit
#print axioms GeneralBatch3.time_lifts_general
#print axioms GeneralBatch3.mirror_form_general
#print axioms GeneralBatch3.Wu.slotOp_relabel
#print axioms GeneralBatch3.Wu.expect_slot_symm
#print axioms GeneralBatch3.Wu.symmetric_density
#print axioms GeneralBatch3.Wu.expect_smul
#print axioms GeneralBatch3.Wu.expect_add
#print axioms GeneralBatch3.Wu.expect_sum
#print axioms GeneralBatch3.wu_from_polarization
#print axioms GeneralBatch3.wu_abstract_multiplet
#print axioms GeneralBatch3.exponential_tests
#print axioms GeneralBatch3.handed_orientations
#print axioms GeneralBatch3.constant_clock
#print axioms GeneralBatch3.negative_branch
#print axioms GeneralBatch3.quarter_lifts
#print axioms GeneralBatch3.continued_step_instance
#print axioms GeneralBatch3.two_bin_form
#print axioms GeneralBatch3.wu_five
#print axioms GeneralBatch3.Modes.hasDerivAt_J
#print axioms GeneralBatch3.Modes.isolate_modal_rates
#print axioms GeneralBatch3.Modes.peano_local_existence
#print axioms GeneralBatch3.Modes.separable_motion_keeps_each_circulation
#print axioms GeneralBatch3.Modes.energy_eq_modeEnergy
#print axioms GeneralBatch3.Modes.fixed_energy_path_to_partner
#print axioms GeneralBatch3.Modes.square_relation
#print axioms GeneralBatch3.Modes.cos_independent
#print axioms GeneralBatch3.Modes.neutral_at_every_time_iff_all
#print axioms GeneralBatch3.Modes.neutral_at_every_time_iff
#print axioms GeneralBatch3.Modes.generator_apply
#print axioms GeneralBatch3.Modes.exists_motion
#print axioms GeneralBatch3.Modes.component_derivs
#print axioms GeneralBatch3.Modes.modeJ_deriv
#print axioms GeneralBatch3.Modes.symmetric_total_torque
#print axioms GeneralBatch3.Modes.total_constant
#print axioms GeneralBatch3.Modes.mode_constant_iff
#print axioms GeneralBatch3.Modes.uniform_coupling_keeps_total
#print axioms GeneralBatch3.Modes.free_oscillator_test
#print axioms GeneralBatch3.Modes.lambdaJ_test
#print axioms GeneralBatch3.Modes.oscillator_and_lambdaJ_instance
#print axioms GeneralBatch3.Modes.eqp4_rate_zero
#print axioms GeneralBatch3.Modes.eqp4_circulation_kept
#print axioms GeneralBatch3.Modes.neutral_meson_paths
#print axioms GeneralBatch3.Modes.opposite_pair_frequency_test
#print axioms GeneralBatch3.Modes.neutral_meson_rates
#print axioms GeneralBatch3.Modes.two_mode_circulation_instance
#print axioms GeneralBatch3.pairDifference
#print axioms GeneralBatch3.cis_pair
#print axioms GeneralBatch3.odd_phase_difference
#print axioms GeneralBatch3.overlap_swap
#print axioms GeneralBatch3.unit_profiles_every_argument
#print axioms GeneralBatch3.partner_and_exchange_table
#print axioms GeneralBatch3.pair_reverse_identity
#print axioms GeneralBatch3.reverse_difference_identity
#print axioms GeneralBatch3.reverse_difference_two_modes
#print axioms GeneralBatch3.fourier_direction
#print axioms GeneralBatch3.fourier_conj
#print axioms GeneralBatch3.fourier_unitary
#print axioms GeneralBatch3.fourier_coeff_row
#print axioms GeneralBatch3.fourier_coeff_exp
#print axioms GeneralBatch3.fourier_disparity
#print axioms GeneralBatch3.reverse_difference_fourier
#print axioms GeneralBatch3.fourier_n3_pair
#print axioms GeneralBatch3.odd_phase_two_route_test
#print axioms GeneralBatch3.closed_product_unit_test
#print axioms GeneralBatch3.circleSin_shift
#print axioms GeneralBatch3.circleCS
#print axioms GeneralBatch3.circle_core
#print axioms GeneralBatch3.circle_nodes_interval
#print axioms GeneralBatch3.circle_node_injective
#print axioms GeneralBatch3.circle_profiles_any_phase
#print axioms GeneralBatch3.profiles_orthogonal_instance
```
