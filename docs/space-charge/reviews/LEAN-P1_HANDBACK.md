# LEAN-P1 · hand-back: the Lean of the electric charge space (cards c1 to c5 of `space-charge`)

**State (4 December 2026, 15:12 PST).** THEORY_COMMON read; GR_PROMPT.md read. DONE: items 1 to 3 of the brief, all five cards, in the order c4, c3, c1, c2, c5 of list (c) (c5 was built with c4, item 2). Every new module builds, `#print axioms` shows `propext`, `Classical.choice`, `Quot.sound` only, and `lake env leanchecker` exits 0 on each. No `sorry`, `admit`, `axiom`, `native_decide`. No existing file of the Lean root changed. NEXT (not mine): the controller's freeze rows and verification; the independent Lean review (T5); the physics derivations (T6).

Lean root `LEAN\patterns\` (ROOT below). Brief: `GR-Dec 3\specs\WAVE_1445_MESSAGES.md`, section LEAN-P1. Read: the preamble and my section; THEORY_COMMON and its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS.md and COMMON_RULES' Words, the article template, GR_PROMPT); THEORY_STEP_BRIEFS T4 with the series file's T2 and `LEAN-W3_MESSAGE.md` as model; the SPEC whole; FROZEN.json; the Codex file; the electric Lean the cards call (`Patterns\Analysis\Electric.lean` whole; `reflection_reverses`, `dirichlet_spectrum`, the A.131 target and proof, `Pilot\P\Lemmas.lean`, parts of `Pilot\P\Constants.lean`); SEL-01 (`SELECTORS_v0.1.md`, sections 1 and 2); the standing-wave axiom file (its axiom and Lean sections); the quark freeze's manifest and spec. About 4,000 lines in all.

## 1. Where the files are, and why there

| File | Module | What |
|---|---|---|
| `ROOT\Patterns\Math\SpaceChargeMath.lean` | `Patterns.Math.SpaceChargeMath` | item 1: the four frozen theorems of pure mathematics, namespace `PureMath`, statements unchanged |
| `ROOT\Patterns\Spaces\Common.lean` | `Patterns.Spaces.Common` | item 2: c4 and c5, statements for every internal space |
| `ROOT\Patterns\Spaces\Charge.lean` | `Patterns.Spaces.Charge` | item 3: c3, c1, c2 on K_Q |
| `TR\docs\space-charge\reviews\LEAN-P1_tests.lean` | scratch (not in the root) | the cards' tests and a member of each new class (`lake env lean`, exit 0) |

The library is `Patterns` (its root prefix covers `Patterns.*`, so each new module builds as a module target). **The new modules are NOT in the root import file `Patterns.lean`, and `lakefile.toml` is unchanged**: both are pinned by the quark freeze (`quarks\reports\freeze.json`; `Patterns.lean` sha256 `3d7b82a0…` equal to the freeze before and after). Adding them to `Patterns.lean`, or a new `[[lean_lib]]`, is a new freeze edition: the controller's step. The freeze spec's glob `Patterns/**/*.lean` will pick the three files up at the next refreeze unless that refreeze lists files by name (as edition 10 did for the electric page modules). Copies of `Patterns.lean`, `lakefile.toml`, `lake-manifest.json` as they were: `TR\docs\space-charge\history\lean_before_LEAN-P1_2026-12-04\` (no existing file was changed, so nothing else needed a copy). A read-only check of all 194 files the quark freeze pins: every file in ROOT unchanged; one changed outside ROOT, `RULES\PHYSICS_RULES.md` (not touched by me; for the controller).

## 2. Per card

### Item 1 · the pure mathematics: DONE
`PureMath.eq_of_isPreconnected_of_mem_zmultiples` (l. 22), `PureMath.coord_eq_of_sum_rows` (l. 37), `PureMath.exists_agree_ne_of_dual` (l. 52), `PureMath.coord_fixed_iff_mem_span` (l. 63). `tools\freeze_hash.py` on the placed file gives the four hashes of `plan\FROZEN.json` exactly (`d2573b02…`, `5c3ca574…`, `f39a3fe6…`, `775ec95f…`). Only the module docstring differs from the Codex file.

### c4 `turning_const_of_whole`: DONE (`Patterns.Spaces.turning_const_of_whole`, Common l. 50)
In words: on any internal space, a turning that is a whole number of steps `s > 0` at every reading of a preconnected set of readings and changes continuously there has one value on the whole set. Applies `PureMath.eq_of_isPreconnected_of_mem_zmultiples` (docstring says so). Hypotheses as the card (`0 < s`; the mathematics needs only `s ≠ 0`, and is placed for any caller). One proof for every space (it is also `attr-standing-waves`' C4). Member: the zero turning on all of ℝ with `s = 1` (tests file).

### c5 `fixed_of_rowspan`, `needed_of_dual`: DONE (Common l. 84, l. 116)
`fixed_of_rowspan`: if the unit vector of constant `i` is `∑ a ∈ A, w a • r a`, two values of the constants that agree on every observation of `A` agree on `i` (applies `PureMath.coord_eq_of_sum_rows`). `needed_of_dual`: a vector zero on every row of `A` and nonzero at `i` gives, for every `θ`, a `θ'` that agrees on `A` and differs at `i`: `A` does not fix `i`, so an observation outside `A` that is needed to fix `i` cannot be dropped (applies `PureMath.exists_agree_ne_of_dual`). Rows and constants are real (the table's rational rows are read in ℝ). **The card's test, A.116 as an instance: DONE** in the tests file: `Pilot.Fixes.Constants.κQ`'s statement follows from `fixed_of_rowspan` with the table's rows, `A = {voltage}`, the weight `w_κQ`. Member of `needed_of_dual`'s class: two constants, one observation of the first (tests file).
Notes: (a) A.113 to A.115 (`L_Q`, `v_Q`, `α_Q` not fixed) are `needed_of_dual` with the constraint rows among `A`; (b) A.121 to A.123 state a different form (a partner differing on the dropped observation's OWN reading: `Pilot.Lin.row_needed`), not `needed_of_dual`; the docstring says so; (c) `PureMath.coord_fixed_iff_mem_span` (the exact criterion over a field) is placed and cited in `fixed_of_rowspan`'s docstring; no card applies it, so no physics theorem was added for it.

### c3 `mirror_modal`: DONE, in the general case (Charge l. 63)
In words: for EVERY map `M` of the value plane with `ε(Mx, My) = −ε(x, y)` and `|Mx|² = |x|²`, and every modal wave `x` of the Form at any constants, `M` applied to every mode is again a modal wave (finite energy) with `J_Q(Mx) = −J_Q(x)` and `E_Q(Mx) = E_Q(x)`. The card's mirror of the two values, `(a, b) ↦ (a, −b)`, meets both conditions by A.31 (`reflection_reverses`): shown in the tests file. **The card's test "a circle of sense + goes to −": DONE** (tests file: a lowest circular wave with `J > 0` goes to a lowest circular wave, by A.46, with `J < 0` at the same energy). The antiparticle reading (AS-P11, UNTRACED; question b6) is not a hypothesis.

### c1 `clockChange_modal`: DONE, the mathematics; the physical reading waits on b5 (Charge l. 145)
In words: for every clock rate `f > 0` (CU-E1, `dτ_Q = f dt`) and every modal wave `x` (inertia `μ`, speed `v`, length `L`), the wave read on `t` is the modal wave `y` of inertia `μ/f`, speed `f v`, same `L`, same displacements, velocities times `f`; per mode: frequency times `f`, Lagrangian per unit `t` times `f`, evolution over `t` equal to evolution over `f t` (velocities times `f`), momentum kept, energy times `f`, turning kept; totals: `E′_Q = f E_Q`, `J′_Q = J_Q`, `κJ′_Q = κJ_Q`. The docstring names the wait on b5 (which clock `τ_Q` keeps) and gives the reading that would follow if `τ_Q` is the platform observer's clock (A3.2's conversion), as conditional. **The card's tests: DONE** (tests file): `f = 1` gives `x` back; one mode gives A.131's statement (`Targets.clockChange`, copied) for every `ω > 0`. Lemma inside: `evolveMode_clock` (l. 92, one mode, every frequency including 0).

### c2 `select_form_electric`, `electric_form_not_unique`: DONE, in the general case (Charge l. 471, l. 526)
The selector's targets (SEL-01 §2, `Meets`) are stated on the modal carrier for EVERY inertia and spectrum: `FormTargets μ ω` (l. 264), nine targets: (T1) lowest frequency positive and least; (T2) each mode returns after `2π/ω_n`; (T3) at every positive energy, three lowest-mode waves with turnings `+J_*`, `−J_*`, `0`; (T4) every real turning has a lowest-mode wave; (T5) free evolution keeps finite energy, energy and turning; (T6) `∑|J_n|` converges and `ω_1|J| ≤ E`; (T7) the energy is not negative and is zero only for the zero wave; (T8) the turn integral is `2πJ`; (T9) `exp(i∮Θ/s) = 1 ⟺ J ∈ sℤ` for every `s > 0`.
- **New general theorem (not on the card): `formTargets_of_spectrum`** (l. 329): every `μ > 0` and every spectrum with a positive least lowest frequency meets T1 to T9. It carries A.17's, A.43's and A.53's proofs once for every spectrum, because candidate 5 needs them on its own spectrum (G2: no library result covered a spectrum other than `nπv/L`).
- **`select_form_electric`**: at every `L, α, v > 0` the Form (`μ = αL/2`, `ω_n = nπv/L`) meets T1 to T9; every nonzero Dirichlet profile has `v²λ = ω_n²` for some `n` (A.6 called); and on the article's own carrier (`ModalState`) the energy, turning and turn integral are those of the targets.
- **`electric_form_not_unique`**: for every `Ω₀ > 0` and every `L, α, v > 0`, candidate 5 (`ω̃_n² = (nπv/L)² + Ω₀²`, `restSpectrum`, l. 492) meets T1 to T9; its spectrum is the same profiles' (A.6 called); `ω̃_n² − n²ω̃_1² = (1 − n²)Ω₀²` for every `n`, nonzero for every `n ≠ 1`; the Form has `ω_n² = n²ω_1²` at every constants; so for every `v′, L′ > 0` and `n ≠ 1` the ratios differ. A general counterexample on the whole class (gate 5a). **The card's test, `5/2 ≠ 4`: DONE** as the instance `n = 2, L = π, v = 1, Ω₀ = 1` (tests file). Lemma inside: `firstMode_readings` (l. 291).

## 3. What says less than its card, or than its source

Against the cards: nothing. c1 takes fewer hypotheses than its card (`0 < μ, v, L` not needed, not taken); c3 is stated for every map with the two conditions (the card's mirror is a member); c2 proves the ratio difference for every `n ≠ 1` and every `Ω₀ > 0` (the card's `5/2` is one instance).
Against SEL-01's fuller sketch (`Meets T c`, `SameForm`, `electricForm p`), three things are NOT carried, each said in the docstrings:
1. `SameForm` and the candidate family are not formalized; the difference proved is the frequency ratio, which SEL-01 says `SameForm` preserves.
2. Candidate 5's spectrum enters as the definition `restSpectrum` (the spectrum of its equation `ü = v²u″ − Ω₀²u` on A.6's profiles, RECONSTRUCTED in SEL-01); its equation is not derived from its action in Lean.
3. The targets are read on modal data; the identification with the line's data of finite energy is the gap `W.TRACE.QCFIGE` (A.12 covers `C¹` data).

## 4. Names (every name that differs from, or is added to, a card)

Card names kept: `turning_const_of_whole`, `fixed_of_rowspan`, `needed_of_dual`, `mirror_modal`, `clockChange_modal`, `select_form_electric`, `electric_form_not_unique`. Full names: `Patterns.Spaces.<c4, c5 names>`, `Patterns.Spaces.Charge.<c1, c2, c3 names>`. Added: the theorem `formTargets_of_spectrum`; the lemmas `evolveMode_clock`, `firstMode_readings`; the definitions `FiniteEnergy`, `spectralEnergy`, `spectralJ`, `turnIntegral`, `firstMode`, `evolveX`, `evolveV`, `FormTargets`, `restSpectrum` (all in `Patterns.Spaces.Charge`). In `Charge.lean`, `L` is the length `L_Q` of the electric line (the module docstring says so), not the `L` of Part I; `check_L.py`: REGION 0.

G8 for these files: general proofs N = 8 theorems on five cards plus one general theorem added (`formTargets_of_spectrum`), with 2 lemmas inside; S = 0; W = 0; T = 0. The tests file's numeric cases (`f = 1`, the A.116 data, `5/2`) are the cards' tests in a scratch file, not in any document.

## 5. Build, kernel check, axioms, hashes

- `lake build Patterns.Math.SpaceChargeMath`: "Build completed successfully (18292 jobs)", first build 2 min 30 s.
- `lake build Patterns.Spaces.Common`: "Build completed successfully (18294 jobs)".
- `lake build Patterns.Spaces.Charge` (last run 15:11 PST): "Build completed successfully (18296 jobs)". Warnings only from the style linter (`show`), none in the statements.
- `lake env leanchecker Patterns.Math.SpaceChargeMath`, `… Patterns.Spaces.Common`, `… Patterns.Spaces.Charge`: no output, exit code 0 each (about 22 s each).
- `#print axioms` for all 14 theorems and lemmas of the three modules: `[propext, Classical.choice, Quot.sound]`.
- `lake env lean LEAN-P1_tests.lean`: exit 0 (no error; no warning after one unused simp argument was removed).
- Checks: `check_words.py` 0 hits on the three files; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 4 in `Charge.lean`, all four read as not values (the zero vector of a mode, `firstMode X n = 0`, twice; the end condition `X L = 0` of a profile, twice); `check_L.py` REGION 0 (list: `LEAN-P1_check_L.md`).
- sha256: `SpaceChargeMath.lean` c5e43458234c0bbcef0c30913ec260f8809d59c4df0f789bb36c821da6351ea6; `Common.lean` 4327a9d90e733cf4b70cc746c19763605bf157e64bf1bd03d8ad76da8bd25ebe; `Charge.lean` 91ead1a2613649277f0eaa914ad17800de757bc3c9725c7da5589d51e248115f; `LEAN-P1_tests.lean` e141e65dba40527327e84a480051acdf7d136c2dd1fbe8709408f6ebabbb9633 (all four as built and checked last, 15:11 PST).
- Statement hashes (`tools\freeze_hash.py`), for the controller's rows in `plan\PROOFS.json` (these statements were "to state", not frozen, when I wrote them): `turning_const_of_whole` 383cc407…e0fc741; `fixed_of_rowspan` 147708d8…e4693a; `needed_of_dual` c28dce8b…66c386; `mirror_modal` 79e51266…dfcf0a; `clockChange_modal` 9d76d602…b2aa13; `formTargets_of_spectrum` f3383c7b…00a34; `select_form_electric` 2675883f…3d9fc9c; `electric_form_not_unique` 9c9de863…33c92 (full hashes: run the tool on the files).

## 6. Premises and laws the new statements rest on

| Premise | Label | Where it enters |
|---|---|---|
| The electric Form (P1 to P4, P6) | UNTRACED, selected (SEL-01) | the carrier `ModalState` (c1, c3, c2); c2 is about it, not on it |
| The standing-wave axiom | AXIOM (msg_1047) | the physical reading of `hwhole` (c4) and of T9 (c2); not inside any proof |
| CU-E1, `dτ_Q = f dt` | UNTRACED | `hf` (c1); which clock `τ_Q` is waits on b5 |
| P5, `q = κ_Q J_Q` | DEFINITION | the reading of `κ J` (c1, c3) |
| The rows of the observations (table on file) | OBSERVED / IMPORT / UNTRACED as at the SPEC's 3.11 | the reading of `r` (c5) |
| Candidate 5's action | EXPLANATION (an alternative, SEL-01) | `restSpectrum` (c2) |

Laws met: none used. Established physics: no statement tests any of Einstein's objects; c1's reading (charge read the same at every clock rate, the electric energy converted by the clock rate) bears on the premise in the SPEC's block "Exactly where this goes against established physics" (charge enters the source only through an energy set by q); agreement with the textbook invariance of charge is not a result.

## For Codex (pure mathematics, passes the division test; not done here)

1. The Euler–Lagrange equation of `S = (α/2)∫∫(|u̇|² − v²|u′|² − Ω₀²|u|²)` on `[0, L]` with fixed ends is `ü = v²u″ − Ω₀²u`, and its separated solutions on `sin(nπξ/L)` have `ω̃_n² = v²(nπ/L)² + Ω₀²` (closes point 2 of section 3; source SEL-01 §1, candidate 5).
2. `W.TRACE.QCFIGE`: the identification of `H¹₀ × L²` data on the line with summable modal data, carrying energy, turning and free evolution (closes point 3; source SEL-01 §1 "What establishes sufficiency", §2 line 13).

## For the author

None new. c1's physical reading waits on the SPEC's question b5, already with the author.
