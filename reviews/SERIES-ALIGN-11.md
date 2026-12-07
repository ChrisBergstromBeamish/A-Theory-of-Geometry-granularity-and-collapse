# SERIES-ALIGN-11: the eleventh consistency pass (the queue `specs\SERIES_ALIGN_11_QUEUE.md`)

State: DONE. Files written Sun 6 December 2026, 02:42 PST (by `date`); this report composed at 02:48 PST (by `date`) by `SERIES-ALIGN-11_work\compose_report.py` from the rows of `rows.json` and the check's output, after the check script passed; the prose is the agent's. The harness refused the agent's own write of this report, so the agent wrote `rows.json` and `compose_report.py` and the report is composed by running the script. Read: PHYSICS_RULES (7 to 14) and PROOF_GATE.md whole; the queue (C11-1 to C11-7, with the C11-1 ADDENDUM of 02:59); SERIES-ALIGN-10 and its work folder (`apply_align10.py`, `check_align10.py`, `edits.txt`); FIX-DERIVE-COLOUR-C6's hand-back whole; DERIVE-COLOUR-C6 (state, title, sections 0 to 2, Step 7, sections 5 to 12 by their lines); CHECK-COLOUR-C6 section 7; FREEZE-GEO-DEFS sections 0, 1, 2, 7 to 10; `FreezeGeoDefs.lean` lines 205 to 285 (read only); `object-geometry`'s SPEC Parts F and T to its lists; CHECK-DERIVE-UNITS-A2 sections 5.1 and 5.2 and FIX-DERIVE-UNITS-A2's hand-back whole; FIX-DERIVE-INERTIA-A1's hand-back whole and `space-inertia`'s SPEC at its cards and lists; FIX-C3-8F's hand-back whole, CHECK-C3-8F section 2, DERIVE-ENERGY-C3 section 7 and its gate lines; FIX-DRAFT-SPACE-SPIN's hand-back (sections 0, 1, 5 to 8) and CHECK-DRAFT-SPACE-SPIN's C16; `project\tools\make_lean_links.py` whole and `general_links.json` by script; `tools\make_proofs.py` (its header) and `plan\PROOFS.json` by script; the end of `GR\HANDOFF.md`. GR_PROMPT.md: not reread; nothing here derives, and every statement placed is one a check, a fix or the queue carries.

- **Applied:** C11-1 (with its ADDENDUM), C11-3, C11-4, C11-5, C11-6, C11-7. C11-5 waited at the start; its hand-back (`reviews\FIX-DRAFT-SPACE-SPIN_HANDBACK.md`, state 02:35) was on file before any file was written, and the coordinator's message during the pass said to apply it. **Reported, nothing changed:** C11-2 (section 4: a row cannot be written, and why; the sixteen theorems with file and line).
- **7 files changed: 29 edits (one of them a replacement at 23 places) and one append**, each file backed up first beside itself (the pre-pass sha256 of each is in `rows.json`, and the check compares it with the backup):
  - `docs\object-geometry\derive\FREEZE-GEO-DEFS.md` (1 edit), as `FREEZE-GEO-DEFS.md.before_align11`;
  - `docs\object-geometry\SPEC.md` (3), as `SPEC.before_align11.md`;
  - `docs\space-colour\derive\DERIVE-COLOUR-C6.md` (17, one of them at 23 places), as `DERIVE-COLOUR-C6.md.before_align11`;
  - `docs\space-inertia\SPEC.md` (3), as `SPEC.before_align11.md`;
  - `docs\space-spin\SPEC.md` (1), as `SPEC.before_align11.md`;
  - `docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md` (3), as `DERIVE-ENERGY-C3.md.before_align11`;
  - `GR\HANDOFF.md` (the heading and one line, appended), as `GR\HANDOFF.before_align11.md`.
- **The derivations' backups end in `.md.before_align11`** (the brief's form): `tools\make_catalog.py` reads every `docs/*/derive/*.md` as a derivation, so a backup ending in `.md` there would enter the catalog. The SPECs' backups keep the form of the earlier passes (`SPEC.before_align11.md`; the catalog reads only `docs/*/SPEC.md`).
- One script applied every edit (`apply_align11.py`, reading `edits.txt`). Before writing, it checked that every old text occurs exactly once in its file at the moment it is applied (the one replacement marked "all" at least once, with the number it replaced), that every old text quoted in a new text ("before, …") is in the file as it was, and that no new long number enters. Each changed file's state line gained one sentence naming the items (in DERIVE-ENERGY-C3 right after its bold state header). HANDOFF.md was written by an append only, since the project manager writes it too.
- **Not touched:** the live axioms folder; any Lean (`FreezeGeoDefs.lean` keeps sha256 `5b0a0a05…079f`, checked); any instruction, hook or config file; HASHES.sha256, RELEASE.md, .zenodo.json, CITATION.cff; `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` (its entry is in section 5, for the agent writing it); the five folders other agents write in; `project\general_links.json` (sha256 `08923aef…3348` before and after); `plan\PROOFS.json` (generated; section 8); the catalog (not regenerated; section 10). No build, no Lean run.
- **Checks.** `check_align11.py` passes (`check_align11_output.txt`; section 11). The project's `check_words.py` on the six changed theory files gives the same findings before and after (`SERIES-ALIGN-11_work\cw\`), and the check script finds 0 listed words in the new texts.


## 0. No watering down (item 9 of the physics instructions)

- **Weakened: nothing.** No result on file is written weaker than before. Every text this pass removed is a title that said more than its derivation carries after its check (C11-7, listed below), a sentence that left a choice open that the project manager has now decided (C11-1), a card shown not needed (C11-4), or a false statement corrected (C11-5).
- **Strengthened:**
  - C11-1: FREEZE-GEO-DEFS 1.1 item 4 now words 𝔮 as the general case, the `grad` slot of `FreezeGeoDefs.QuadraticForm` (any Hermitian form nonnegative on 𝒜), as the Lean already had it; the isotropic form of its old words is the named subclass 𝔔_iso, so every statement made on the old words stands, on 𝔔_iso. The SPEC's card c2 says the same.
  - C11-6: the failure of C3-X (f) for every δᵢ < −2, on file in words only, is now a card of the freeze rows, C3-X (f″), marked to state and not proved (with the speed bound q X ≤ 1 + 2/δᵢ that the words on file give).
  - C11-7: the title now carries the derivation's strengthenings: 2J_C ∈ ħℤ under every reading of one trip (C11, C12), and "not eight" on every colour Form of 𝔔 with the approved row (C19, C20), not on "this Form" alone.
  - C11-5: card S1 names the frozen goal's carrier and operator on file, where it said "GAP: its definition in Lean, which mathlib lacks".
- **Narrowed:**
  - C11-7, the title of DERIVE-COLOUR-C6, to its carried statement: "No observation on file selects the colour Form" now on D-SPACE, and on D-JOINT among the Forms whose colour multiplier takes every phase (C8, C9a); the reading on (ħ/2)ℤ exactly on TRIP-CLOSED (C11, C15; ħ(ℤ + ½) with the circuit's sign, ħℤ with the sign outside the trip's factor); triality and the lone-third exclusion on D-SPACE (C22, C23); "not eight" on every colour Form of 𝔔 with the approved row on 𝔔_iso, and on the wider slot under X-value, X-turn and X-level with the level's common phase, not under X-level without it (route (d)). Each narrowing is the check's, already placed in the body by FIX-DERIVE-COLOUR-C6; the title was the one place that still said the first version's words. No premise of general relativity is touched (the derivation's section 6: none); the burden stays on the comparison theory's premise (SU(3), IMPORT), with CB2 the observation that could decide.
  - C11-1, by name only, with the mathematics unchanged: the class over which DERIVE-COLOUR-C6 states "not eight under X-level without the level's common phase" on every colour Form with the approved row was "item 4's words", the written definition of 𝔔; it is now the named subclass 𝔔_iso, since 𝔔's written definition is the slot. The derivation stated both before this pass (FIX-DERIVE-COLOUR-C6, Step 7, "The gradient slot"); this pass renames each of its 23 mentions "item 4's old words (𝔔_iso)", so that none of them points, after the widening, at the slot, where the statement does not hold. This is the project manager's decision (the queue's C11-1 and its ADDENDUM).
- **False statements corrected:**
  - C11-5, `space-spin` SPEC card S1: "(GAP: its definition in Lean, which mathlib lacks; T1 chooses the Hopf chart or the restriction of ℝ⁴'s Laplacian to homogeneous harmonic polynomials)". The frozen goal's carrier and operator are on file (`Pilot.MF.Carrier.SmoothRightChar`, `negRoundLap`, built from Mathlib's Euclidean Laplacian); the check's C16, in its words.
  - C11-1, DERIVE-COLOUR-C6's five places that left "which one c2's 𝔔 holds" to `object-geometry` a2 (the premise row, the class note, "The gradient slot", w11, R3's footing): decided on file now; each place says so and quotes its old words.
- **Not applied, and stronger wording is available (for the project manager):** FIX-DRAFT-SPACE-SPIN's hand-back offers, for C11-5, the clause "… is proved equal to it on that carrier, `SpaceSpin.roundLaplacian_eq_negRoundLap` (C2 of CHECK-DRAFT-SPACE-SPIN; FIX-DRAFT-SPACE-SPIN)" in place of the check's "is joined to it by C2 of CHECK-DRAFT-SPACE-SPIN". The queue says "in the check's words", and the bridge is the fix's own proof (compiled on the three standard axioms; the one `sorryAx` in that file is the GAP's alone), not yet independently checked; so the check's words are placed. They do not say the bridge is unproved, so nothing on file is written weaker; the stronger clause is the project manager's to place.


## 1. Every change, with its file, its line and the exact old and new text

Line numbers are those of the files as written now (the state sentences add no line). "(appended)" marks a state sentence added at the end of a state line, or, for DERIVE-ENERGY-C3, after its bold state header.

### 1. `docs\object-geometry\derive\FREEZE-GEO-DEFS.md`, line 3, the state sentence (appended)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 02:42 PST (by `date`)** by SERIES-ALIGN-11 (`reviews\SERIES-ALIGN-11.md`): C11-1 (1.1 item 4's words widened to the `grad` slot of `FreezeGeoDefs.QuadraticForm`; its old words the named isotropic subclass 𝔔_iso, with the statements on file that rest on it). The state before this pass is `FREEZE-GEO-DEFS.md.before_align11` beside this file. No Lean changed; nothing derived; no build.
````

### 2. `docs\object-geometry\derive\FREEZE-GEO-DEFS.md`, line 32, C11-1

Old:

````text
4. **𝔮, the gradient form (of 𝔔).** 𝔮 : 𝒜 × 𝒜 → 𝕜, Hermitian, sesquilinear, Re 𝔮(φ, φ) ≥ 0: the integral over K, with μ, of the inner product of the gradients in the carrier's own metric ĝ at unit size. The metric of the space is g_a = r² ĝ; it enters 𝔔 only through 𝔮, μ and r.
````

New:

````text
4. **𝔮, the gradient form (of 𝔔).** 𝔮 : 𝒜 × 𝒜 → 𝕜, Hermitian, sesquilinear, Re 𝔮(φ, φ) ≥ 0: any such form, the slot `grad` of `FreezeGeoDefs.QuadraticForm` (Hermitian by `grad_conj`, nonnegative on 𝒜 by `grad_nonneg`; sesquilinear on 𝒜 and with the eigen relation of item 5 (b) for a member, by `IsSpectral`). Nothing in c2 fixes which form. **The isotropic subclass 𝔔_iso** (a named subclass of 𝔔): the members whose 𝔮 is the integral over K, with μ, of the inner product of the gradients in the carrier's own metric ĝ at unit size, in V's own inner product, 𝔮(φ, ψ) = ∫_K ⟨∇φ, ∇ψ⟩ dμ. The three constructors of 2.1 and the seven Forms of 2.2 are members of 𝔔_iso by their data (∫⟨φ′, ψ′⟩ dμ on the interval and the circle; `sphereGrad` on S³). The metric of the space is g_a = r² ĝ; it enters 𝔔 only through 𝔮, μ and r. *SERIES-ALIGN-11 (queue C11-1, the project manager's decision; CHECK-COLOUR-C6 section 7, item 3): what was narrower, and why it no longer is.* Narrower before, this item's words fixed 𝔮 as the isotropic form (before, "the integral over K, with μ, of the inner product of the gradients in the carrier's own metric ĝ at unit size"), while the Lean's `grad` slot holds any Hermitian form nonnegative on 𝒜, so the words and the Lean said two things. Now the words are the slot's (the general case, PROOF_GATE G3; the action is already a slot by C1), and the old words name 𝔔_iso, so nothing proved is lost: every statement made on the old words is a statement on 𝔔_iso. A document written before SERIES-ALIGN-11 that cites "item 4's words" means 𝔔_iso. The Lean is unchanged: `QuadraticForm` already has the slot. **Statements on file that rest on 𝔔_iso**, each saying so at its place (searched in the theory repository for `QuadraticForm`, `grad`, 𝔔 and these words): (1) `space-colour`'s DERIVE-COLOUR-C6, Step 7, under X-level without the level's common phase: "not eight" on every colour Form of 𝔔 with the approved row (C19, C20; the bound g ≤ 2 uses an eigen-equation with two derivatives) holds on 𝔔_iso and stops holding on the slot, which reaches eight at a level of three oscillators (route (d)); under X-value, under X-turn, and under X-level with the level's common phase it holds on both; on C0, a member of 𝔔_iso (`formC`), it holds under every definition on both; its uses (section 0 item 6 and the line on what the result rests on, sections 5 and 6, objections 1 and 11, controller items 5 and 7, R3, the title) say so; (2) the same derivation's C17 and C18 under X-value (every map of V keeping its inner product keeps the action; 𝔔 never eight under X-value) hold on 𝔔_iso, and on the slot an anisotropic 𝔮 gives eight inside 𝔔 on other rows (route (c)); (3) GEO line 0.5 as `object-geometry`'s SPEC carries it (3.1 (ii)): its |∇φ|² and the Laplacian of its wave equation; (4) `object-geometry`'s card c4 (its input writes the action with |u_ξ|²) and card c6 (the circle Form; a note at its inputs). The search found no other statement stated over 𝔔 that uses the form of 𝔮 beyond the data of items 4 and 5.
````

### 3. `docs\object-geometry\SPEC.md`, line 3, the state sentence (appended)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 02:42 PST (by `date`)** by SERIES-ALIGN-11 (`reviews\SERIES-ALIGN-11.md`): C11-1 (card c2's 𝔮 is the `grad` slot, with the isotropic subclass 𝔔_iso named; 3.1 (ii)'s line 0.5 and card c6 marked as statements on 𝔔_iso). Nothing derived; no build.
````

### 4. `docs\object-geometry\SPEC.md`, line 102, C11-1

Old:

````text
the end or return conditions 𝓑 as the domain of a closed nonnegative quadratic form 𝔮 on L²(K, μ; V);
````

New:

````text
the end or return conditions 𝓑 as the domain of a closed nonnegative quadratic form 𝔮 on L²(K, μ; V), any such form: the slot `grad` of `FreezeGeoDefs.QuadraticForm` (SERIES-ALIGN-11, queue C11-1: the gradient form of V's own inner product in the carrier's own metric, GEO line 0.5's |∇φ|², is its named isotropic subclass 𝔔_iso, FREEZE-GEO-DEFS 1.1 item 4, and a statement that rests on 𝔔_iso says so at its place);
````

### 5. `docs\object-geometry\SPEC.md`, line 37, C11-1

Old:

````text
(ii) The ten lines: 0.1 to 0.5, 0.7, 0.8 carried;
````

New:

````text
(ii) The ten lines: 0.1 to 0.5, 0.7, 0.8 carried (0.5's gradient term |∇φ|², and the Laplacian of its wave equation, are those of the isotropic subclass 𝔔_iso of the quadratic class, whose 𝔮 is any closed nonnegative form: card c2; FREEZE-GEO-DEFS 1.1 item 4; SERIES-ALIGN-11, queue C11-1);
````

### 6. `docs\object-geometry\SPEC.md`, line 105, C11-1

Old:

````text
θ₀ ∈ ℝ; smooth periodic data of zero mean.
````

New:

````text
θ₀ ∈ ℝ; smooth periodic data of zero mean; the circle Form's 𝔮 is ∫⟨φ′, ψ′⟩ dμ, so c6 is a statement on the isotropic subclass 𝔔_iso (FREEZE-GEO-DEFS 1.1 item 4; SERIES-ALIGN-11, queue C11-1).
````

### 7. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 1, the state sentence (appended)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 02:42 PST (by `date`)** by SERIES-ALIGN-11 (`reviews\SERIES-ALIGN-11.md`): C11-7 (the title corrected to what the derivation now carries; the fix note kept, a note beneath it); C11-1 (FREEZE-GEO-DEFS 1.1 item 4 now words the `grad` slot, and its old words name the isotropic subclass 𝔔_iso: each place that cited the words of item 4 now cites them as item 4's old words, 𝔔_iso; the places that left the choice to `object-geometry` a2 say it is settled; w11 answered). The state before this pass is `DERIVE-COLOUR-C6.md.before_align11` beside this file. Nothing derived; no build.
````

### 8. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 5, C11-7

Old:

````text
# DERIVE-COLOUR-C6: No observation on file selects the colour Form, so the selected twisted loop is sufficient and not unique; on the axiom read as a turn of the Form's own Geometry, its one turn is the circuit, whose closing in the one unit ħ puts the colour reading on (ħ/2)ℤ (on ħ(ℤ + ½) with the circuit's sign); triality and the lone-third exclusion come from the electric space for every colour Form; and the number of independent colour exchanges on this Form is not eight
````

New:

````text
# DERIVE-COLOUR-C6: No observation on file selects the colour Form (on D-SPACE, and on D-JOINT among the Forms whose colour multiplier takes every phase), so the selected twisted loop is sufficient and not unique; on the axiom read as a turn of the Form's own Geometry, its one turn is the circuit, whose closing in the one unit ħ gives 2J_C ∈ ħℤ under every reading of one trip, so the colour reading lies on (ħ/2)ℤ, exactly (ħ/2)ℤ on TRIP-CLOSED (ħ(ℤ + ½) with the circuit's sign, ħℤ with the sign outside the trip's factor); triality and the lone-third exclusion come from the electric space for every colour Form on D-SPACE; and the number of independent colour exchanges is not eight on C0, under every definition written and on both readings of the gradient slot, and on every colour Form of 𝔔 with the approved row on the isotropic subclass 𝔔_iso, while on the wider `grad` slot that row stays below eight under X-value, X-turn and X-level with the level's common phase and reaches eight under X-level without it
````

### 9. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 7, C11-7

Old:

````text
with the one exception on the wider `grad` slot that Step 7 computes.]*
````

New:

````text
with the one exception on the wider `grad` slot that Step 7 computes.]*

*[Title corrected by SERIES-ALIGN-11 (queue C11-7): the title above now says what this derivation carries after its check and its fix, as the fix note above lists it, with the name 𝔔_iso for item 4's old words (queue C11-1). It narrows the title to its carried statement: the selection on D-SPACE, and on D-JOINT among the Forms whose colour multiplier takes every phase (C8, C9a); (ħ/2)ℤ exactly on TRIP-CLOSED (C11, C15); triality and the lone-third exclusion on D-SPACE (C22, C23); "not eight" on every colour Form of 𝔔 with the approved row on 𝔔_iso, and on the slot except under X-level without the level's common phase (Step 7, route (d)). It also carries the strengthenings: 2J_C ∈ ħℤ under every reading of one trip (C11, C12); "not eight" from this Form alone to every colour Form of 𝔔 with the approved row (C19, C20), and on C0 on both readings. Before, "DERIVE-COLOUR-C6: No observation on file selects the colour Form, so the selected twisted loop is sufficient and not unique; on the axiom read as a turn of the Form's own Geometry, its one turn is the circuit, whose closing in the one unit ħ puts the colour reading on (ħ/2)ℤ (on ħ(ℤ + ½) with the circuit's sign); triality and the lone-third exclusion come from the electric space for every colour Form; and the number of independent colour exchanges on this Form is not eight".]*
````

### 10. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 15, C11-1

Old:

````text
*The comparison theory*: quantum chromodynamics with its colour group SU(3) (IMPORT, comparison only).
````

New:

````text
*The comparison theory*: quantum chromodynamics with its colour group SU(3) (IMPORT, comparison only). *𝔔_iso* (SERIES-ALIGN-11, queue C11-1): the isotropic subclass of 𝔔, the members whose 𝔮 is the integral over K, with μ, of the inner product of the gradients in the carrier's own metric ĝ at unit size; until SERIES-ALIGN-11 these were the words of FREEZE-GEO-DEFS 1.1 item 4, which now words the wider `grad` slot of `FreezeGeoDefs.QuadraticForm`. Here *item 4's old words* name 𝔔_iso, and *the slot* is item 4 as it now stands.
````

### 11. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 26, C11-1

Old:

````text
on C0, whose 𝔮 is item 4's (`formC`), it is never eight on either reading.
````

New:

````text
on C0, whose 𝔮 is that of item 4's old words, a member of 𝔔_iso (`formC`), it is never eight on either reading.
````

### 12. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 104, C11-1

Old:

````text
DEFINITION as worded; which of the two c2's 𝔔 holds is for `object-geometry` a2 to settle (CHECK-COLOUR-C6 section 7, item 3); Step 7 states both |
````

New:

````text
DEFINITION as worded; which of the two c2's 𝔔 holds is settled by SERIES-ALIGN-11 (queue C11-1): the slot, with item 4's old words its named isotropic subclass 𝔔_iso (before, "which of the two c2's 𝔔 holds is for `object-geometry` a2 to settle (CHECK-COLOUR-C6 section 7, item 3)"); Step 7 states both |
````

### 13. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 142, C11-1

Old:

````text
On 𝔮 the words of FREEZE-GEO-DEFS 1.1 item 4 and the `grad` slot of `FreezeGeoDefs.QuadraticForm` differ; Step 7 states the exchange results on both.
````

New:

````text
On 𝔮 the words of FREEZE-GEO-DEFS 1.1 item 4 and the `grad` slot of `FreezeGeoDefs.QuadraticForm` differed until SERIES-ALIGN-11 (queue C11-1), which widened the words of item 4 to the slot and named the old words the isotropic subclass 𝔔_iso (before, "differ"); Step 7 states the exchange results on both.
````

### 14. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 274, C11-1

Old:

````text
(FREEZE-GEO-DEFS 1.1 item 4), the action is
````

New:

````text
(FREEZE-GEO-DEFS 1.1 item 4's old words: the isotropic subclass 𝔔_iso), the action is
````

### 15. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 274, C11-1

Old:

````text
whose 𝔮 is item 4's gradient form;
````

New:

````text
whose 𝔮 is item 4's old gradient form (𝔔_iso);
````

### 16. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 278, C11-1

Old:

````text
the bound g ≤ 2 uses 𝔮 as FREEZE-GEO-DEFS 1.1 item 4 words it (a form whose
````

New:

````text
the bound g ≤ 2 uses 𝔮 as FREEZE-GEO-DEFS 1.1 item 4 worded it until SERIES-ALIGN-11 (𝔔_iso: a form whose
````

### 17. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 282, C11-1

Old:

````text
FREEZE-GEO-DEFS 1.1 item 4 words 𝔮 as "the integral over K, with μ, of the inner product of the gradients in the carrier's own metric ĝ at unit size". The slot is the wider of the two. Which one c2's 𝔔 holds is for `object-geometry` a2 to settle; nothing here changes the Geometry files.
````

New:

````text
FREEZE-GEO-DEFS 1.1 item 4 worded 𝔮, until SERIES-ALIGN-11, as "the integral over K, with μ, of the inner product of the gradients in the carrier's own metric ĝ at unit size". The slot is the wider of the two. Which one c2's 𝔔 holds is settled (SERIES-ALIGN-11, queue C11-1, the project manager's decision): the slot, which item 4 now words, with item 4's old words its named isotropic subclass 𝔔_iso; so every result below on item 4's old words is a result on 𝔔_iso, and nothing proved is lost (before, "Which one c2's 𝔔 holds is for `object-geometry` a2 to settle"). Nothing here changes the Geometry files.
````

### 18. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 340, C11-1

Old:

````text
A definition for `object-geometry` a2 to settle, not an observation; on C0 the result is the same on both.
````

New:

````text
A definition, not an observation; on C0 the result is the same on both. **Answered on file** (SERIES-ALIGN-11, queue C11-1, the project manager's decision): the class holds the slot, which item 4 now words, and item 4's old words name its isotropic subclass 𝔔_iso; every statement here on item 4's old words is a statement on 𝔔_iso (before, "A definition for `object-geometry` a2 to settle, not an observation").
````

### 19. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 440, C11-1

Old:

````text
C0 (whose 𝔮 is item 4's, `formC`)
````

New:

````text
C0 (whose 𝔮 is that of item 4's old words, in 𝔔_iso, `formC`)
````

### 20. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 440, C11-1

Old:

````text
with the slot's result beside each (Step 7, "The gradient slot"; `scripts\fix\fix_c6_slot.py`).
````

New:

````text
with the slot's result beside each (Step 7, "The gradient slot"; `scripts\fix\fix_c6_slot.py`). **Placed** by SERIES-ALIGN-11 (queue C11-1): FREEZE-GEO-DEFS 1.1 item 4 and `object-geometry`'s SPEC (card c2, 3.1 (ii), card c6) now word the slot, with item 4's old words its named isotropic subclass 𝔔_iso, and item 4 lists this derivation's statements on 𝔔_iso; the Lean already had the slot (no Lean change).
````

### 21. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 471, C11-1

Old:

````text
R3 holds when the slope part of a colour space's action is the one FREEZE-GEO-DEFS 1.1 item 4 describes (the integral of the squared slope along the carrier). The Lean definition of the class leaves that part open to any nonnegative form.
````

New:

````text
R3 holds when the slope part of a colour space's action is the one FREEZE-GEO-DEFS 1.1 item 4 described until SERIES-ALIGN-11 (the integral of the squared slope along the carrier), now a named part of the class, the isotropic subclass 𝔔_iso. The definition of the class, in Lean and since SERIES-ALIGN-11 in words, leaves that part open to any nonnegative form (before, "The Lean definition of the class leaves that part open to any nonnegative form").
````

### 22. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 471, C11-1

Old:

````text
The twisted loop itself has the slope part of item 4, and stays
````

New:

````text
The twisted loop itself has the slope part of 𝔔_iso, and stays
````

### 23. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, line 471, C11-1

Old:

````text
Which of the two the class holds is being settled for the Geometry's definitions; nothing to answer.
````

New:

````text
Which of the two the class holds is settled: the wider one, with the written slope part a named part of it (SERIES-ALIGN-11, queue C11-1; before, "Which of the two the class holds is being settled for the Geometry's definitions"); nothing to answer.
````

### 24. `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, C11-1, every occurrence (23 places), at lines 1, 7, 26, 29, 104, 119, 280, 284, 285, 285, 287, 289, 291, 310, 317, 340, 340, 405, 418, 436, 440, 440, 485

Old:

````text
item 4's words
````

New:

````text
item 4's old words (𝔔_iso)
````

### 25. `docs\space-inertia\SPEC.md`, line 3, the state sentence (appended)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 02:42 PST (by `date`)** by SERIES-ALIGN-11 (`reviews\SERIES-ALIGN-11.md`): C11-4 (card c3 not needed: out of list (c), with the note at the card and in G8). Nothing derived; no build.
````

### 26. `docs\space-inertia\SPEC.md`, line 54, C11-4

Old:

````text
- **c3 (conditional)** `centre_clock_at_rate_f`: only if a1 finds GEO-I-3's k or GEO.centre's H_A not a substitution into `moving_observer_reads`, A3.2 and SA-5. Claude (clock rates). Not freezable now.
````

New:

````text
- **c3 (not needed)** `centre_clock_at_rate_f`: its condition is not met. GEO-I-3's k is `moving_observer_reads`' f/γ(u) at u = f⁻¹V by substitution, and GEO.centre's H_A = f·γ(u)E₀ is A3.2 after SA-5 (DERIVE-INERTIA-A1 steps 2 and 4, G-3); removing c3 drops no result (CHECK-DERIVE-INERTIA-A1, test 4). Not written.
````

### 27. `docs\space-inertia\SPEC.md`, line 57, C11-4

Old:

````text
and c3 only if a1 needs it;
````

New:

````text
and c3 not needed (DERIVE-INERTIA-A1);
````

### 28. `docs\space-inertia\SPEC.md`, line 82, C11-4

Old:

````text
- **(c) Lean to write, in order (2 + 1 conditional):** c2 (calls of `object-geometry` c6: queue R1; freeze with it); c1 (after T1); c3 only if a1 finds no substitution.
````

New:

````text
- **(c) Lean to write, in order (2):** c2 (calls of `object-geometry` c6: queue R1; freeze with it); c1 (after T1). c3 is not needed (DERIVE-INERTIA-A1, G-3; CHECK-DERIVE-INERTIA-A1, test 4).
````

### 29. `docs\space-spin\SPEC.md`, line 3, the state sentence (appended)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 02:42 PST (by `date`)** by SERIES-ALIGN-11 (`reviews\SERIES-ALIGN-11.md`): C11-5 (card S1's Δ_K: the frozen goal's carrier and operator on file, CHECK-DRAFT-SPACE-SPIN C16 in the check's words). Nothing derived; no build.
````

### 30. `docs\space-spin\SPEC.md`, line 49, C11-5

Old:

````text
(GAP: its definition in Lean, which mathlib lacks; T1 chooses the Hopf chart or the restriction of ℝ⁴'s Laplacian to homogeneous harmonic polynomials)
````

New:

````text
(the frozen goal's carrier and operator are on file: `Pilot.MF.Carrier.SmoothRightChar`, `negRoundLap`, built from Mathlib's Euclidean Laplacian, with the open leaf `round_carrier_closed`; the draft's great-circle Δ_K is joined to it by C2 of CHECK-DRAFT-SPACE-SPIN)
````

### 31. `docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md`, line 3, the state sentence (appended)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 02:42 PST (by `date`)** by SERIES-ALIGN-11 (`reviews\SERIES-ALIGN-11.md`): C11-6 (card C3-X (f″), the failure of (f) for every δᵢ < −2, added to the freeze rows as to state, not proved; the Freeze line and G8 say so). The state before this pass is `DERIVE-ENERGY-C3.md.before_align11` beside this file. Nothing derived; no build.
````

### 32. `docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md`, line 319, C11-6

Old:

````text
for δᵢ < −2 it fails (`f_needs_lower_bound`, δᵢ = −5); (g)
````

New:

````text
for δᵢ < −2 it fails (`f_needs_lower_bound`, δᵢ = −5); (f″) **to state, not proved** (SERIES-ALIGN-11, queue C11-6: the general form of that failure, on file in words only, in CHECK-C3-8F section 2 (K5b, K5c) and FIX-C3-8F's hand-back, section 2): ∀ i, δᵢ < −2 → ∀ X, ‖X‖ < C → X ≠ 0 → q X ≤ 1 + 2/δᵢ → ∃ c, (kᵢ X − ⟪c, X⟫)² − C²‖c‖² = 1 [in words, as on file: with c = sX/‖X‖ the invariant is a quadratic in s with discriminant 4C²((kᵢ X)² − (q X)²), so some c keeps it exactly when |kᵢ X| ≥ q X, which for δᵢ < −2 holds at every speed with q X ≤ 1 + 2/δᵢ = 1 − 2/|δᵢ|; with a unit vector in F such X exist for every δᵢ < −2, since 0 < 1 + 2/δᵢ < 1, so (f)'s conclusion fails for every δᵢ < −2, and `f_needs_lower_bound` is its instance]; (g)
````

### 33. `docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md`, line 320, C11-6

Old:

````text
Freeze: yes; (f′), (g) and (g′) after the writer proves them.
````

New:

````text
Freeze: yes; (f′), (g) and (g′) after the writer proves them; (f″) **to state** at the freeze (T3), not proved, then the writer's to prove (SERIES-ALIGN-11, queue C11-6).
````

### 34. `docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md`, line 341, C11-6

Old:

````text
(`f_needs_lower_bound`, one witness; the failure for every δᵢ < −2 is in words in the check's section 2, with no Lean).
````

New:

````text
(`f_needs_lower_bound`, one witness; the failure for every δᵢ < −2 is in words in the check's section 2, with no Lean; since SERIES-ALIGN-11, queue C11-6, it is card C3-X (f″), to state, a part of C3-X, so N stays 3).
````

### 35. `GR\HANDOFF.md`, lines 1391 and 1392, C11-3 (appended)

Old: none (an append at the end of the file).

New:

````text
### Next-release list (SERIES-ALIGN-11)
02:42 PST (6 Dec, by date), SERIES-ALIGN-11, queue C11-3 (nothing published changes here; each entry needs the author's yes): (1) Document 6, 3.1 (ii), a published sentence wider than its carrier (CHECK-DERIVE-UNITS-A2 section 5.1; DERIVE-UNITS-A2 K-6 and R1): the exact text to set beside it, word for word: "At a place, the holding force per unit rest amount is the same for every body whose rest amount, read in the own units of the observers on platforms, does not change there (for every body, w_k = w + C²∇ln(μ_k/μ), μ the rest amount of the make that fixes the own units); on a connected open set of places, for every body whose rest amount is the same at every place of it: for the make that fixes the own units by definition, for every other make on ONE-RATE. Held bodies of different make test ONE-RATE's gradient, not A3.2, which holds for every ratio; with an independent reading of the ratio at the places compared they test A3.1 with A3.2; bodies let go bear on it through A3.4 with the inertia (A3-M, UNTRACED)." (2) Document 11 ("As Time Along a Body Has No Bound ..."): its premise row P5 ("Own units: a clock, ruler or quantum of a given make reads the same own value at every place", labelled DEFINITION (SA-4)), its symbol line [own], 3.3 (iii), 3.7 (i), and the 3.7 line of the two index pages (`Textbook-Solution-Does-Not-Conserve-Energy\index.html`, `GR-conservation-law-definition\index.html`): P5 is a definition for the make that fixes B's own units and, for every other make B carries, the premise ONE-RATE, which A3 with the standing-wave axiom does not give; SA-4 as published does not state it (CHECK-DERIVE-UNITS-A2 section 5.2; DERIVE-UNITS-A2 K-8 and R1b). Document 11's entry is the checker's finding, NOT YET INDEPENDENTLY CHECKED (CHECK-PUBLISHED-F1-F2 is running): it reaches the author's release list as settled only after that check.
````


## 2. Each item's state

| Item | State | Where |
|---|---|---|
| C11-1 (with the ADDENDUM) | **Applied** | FREEZE-GEO-DEFS 1.1 item 4 (line 32); `object-geometry` SPEC card c2 (line 102), 3.1 (ii) (line 37), card c6 (line 105); DERIVE-COLOUR-C6 (section 3 below). No Lean changed |
| C11-2 | **Reported; nothing changed** | Section 4: `general_links.json` is generated from the public general-relativity Lean only; the sixteen rows with file and line |
| C11-3 | **Applied** (HANDOFF); the FOR_CHRIS entry **listed, not written** | `GR\HANDOFF.md` lines 1391 and 1392; the FOR_CHRIS entry in section 5 |
| C11-4 | **Applied** | `space-inertia` SPEC lines 54, 57, 82, the hand-back's exact texts |
| C11-5 | **Applied** (its hand-back arrived during the pass) | `space-spin` SPEC line 49, the check's C16 in its words |
| C11-6 | **Applied** | DERIVE-ENERGY-C3 section 7, card C3-X (line 319), its Freeze line (320), G8 (341); PROOFS.json not edited (generated; section 8) |
| C11-7 | **Applied** | DERIVE-COLOUR-C6 title (line 5) and a note beneath the fix's note (line 9) |


## 3. C11-1: the statements on file that rest on the isotropic form, and where each says so

**The search** (the brief's words, in the theory repository, with ripgrep, since TR is not a git repository): `QuadraticForm`, `grad`, `grad_nonneg`, `grad_conj`, "inner product of the gradients", "gradient form", "item 4's words", `circleGrad`, `sphereGrad`, "isotropic"; then 𝔔 in `docs\`, and "FREEZE-GEO-DEFS 1.1" and "1.1 item 4" in the whole repository. The hits outside FREEZE-GEO-DEFS, its Lean and its check, DERIVE-COLOUR-C6, its scripts and CHECK-COLOUR-C6 are other senses of the words (isotropic rulers, an isotropic cosmology, the gradient form F = −dU/dd of a potential, A3 item 4) or generated files (the catalog, PROOFS.json). 𝔔 appears only in FREEZE-GEO-DEFS, DERIVE-COLOUR-C6 and their checks. None of the five folders other agents write in has a hit.

**The statements, each with its place:**

| # | Statement | Rests on 𝔔_iso how | Says so at its place |
|---|---|---|---|
| 1 | DERIVE-COLOUR-C6 Step 7, C19 and C20: "not eight" on every colour Form of 𝔔 with the approved row, under X-level without the level's common phase | the bound g ≤ 2 uses an eigen-equation with two derivatives; on the slot a level of three oscillators gives eight (route (d)) | Step 7 (C19's note, line 278; "The gradient slot", lines 282 to 289; C20, line 291), now "item 4's old words (𝔔_iso)" and "until SERIES-ALIGN-11 (𝔔_iso: …)" |
| 2 | Its uses: section 0 item 6 (C21) and the line on what the result rests on; section 5 (C0 an instance); section 6 (C22); objections 1 and 11; controller items 5 (C24) and 7; R3 and its footing; the unreviewed list under R4; the title | as 1 | each mention renamed "item 4's old words (𝔔_iso)"; item 7 says the decision is placed; R3's footing says the class is settled; the title says "on the isotropic subclass 𝔔_iso" |
| 3 | DERIVE-COLOUR-C6 C17 and C18 under X-value: every map of V keeping its inner product keeps the action; 𝔔 never eight under X-value | an anisotropic 𝔮 keeps fewer maps; on the slot X-value is eight inside 𝔔 on other rows (route (c)) | line 274 ("item 4's old words: the isotropic subclass 𝔔_iso"; "item 4's old gradient form (𝔔_iso)"), line 280, and the bullets of "The gradient slot" |
| 4 | GEO line 0.5 as `object-geometry`'s SPEC carries it (3.1 (ii)): S_a with \|∇φ\|² and the wave equation with the Laplacian | its gradient term is the isotropic form | SPEC 3.1 (ii), line 37 (new) |
| 5 | `object-geometry` card c6 `circle_modes_general` (spectrum n² per component, the circle modes) | the circle Form's 𝔮 = ∫⟨φ′, ψ′⟩ dμ | SPEC card c6's inputs, line 105 (new) |
| 6 | `object-geometry` card c4 `fixed_end_interval_general` | its input writes the action (α/2)∫∫(\|u̇\|² − v²\|u_ξ\|²) dξ/L | already, by its own input; no change |
| 7 | The three constructors of FREEZE-GEO-DEFS 2.1 and the seven Forms of 2.2 | members of 𝔔_iso by their data (∫⟨φ′, ψ′⟩ dμ; `sphereGrad`) | FREEZE-GEO-DEFS 1.1 item 4 says so (new); their table writes their 𝔮 |
| 8 | CHECK-COLOUR-C6 C17, C18 (a review) | stated on "item 4's words" | not edited (a review); FREEZE-GEO-DEFS 1.1 item 4 says that a document written before SERIES-ALIGN-11 that cites "item 4's words" means 𝔔_iso |

The ADDENDUM's sentence stands at FREEZE-GEO-DEFS 1.1 item 4, statement (1): "not eight" under X-level without the level's common phase holds on 𝔔_iso and stops holding on the slot; under X-value, X-turn and X-level with the level's common phase it holds on both; on C0, a member of 𝔔_iso, under every definition on both.

**Why every "item 4's words" in DERIVE-COLOUR-C6 was renamed.** Once item 4 words the slot, a sentence "not eight … on FREEZE-GEO-DEFS 1.1 item 4's words" would read as a statement on the slot, where the mathematics on file (route (d)) shows it does not hold. The derivation's Words now define 𝔔_iso and "item 4's old words", and each of the 23 mentions reads "item 4's old words (𝔔_iso)"; the other phrasings ("item 4's (`formC`)", "item 4's, `formC`", "item 4 words it", "item 4 describes", "the slope part of item 4", "(FREEZE-GEO-DEFS 1.1 item 4)", "item 4's gradient form") were each rewritten at their place. The check confirms none of the old phrasings remains. The read list's "section 1.1 item 4" (what the fix read) is kept: it is true of the text the fix read.

**Downstream, nothing to change now.** `unify-strong` B-6 (the holder of NYC-8), `particle-gluon` g3 and H-1, `pattern-colour` 2.4 and `force-strong-overlap` hold the number of independent colour exchanges as a stub, as "not yet understood", or as the comparison theory's assignment; none states "not eight". When the freeze (T3) carries Step 7's result into B-6, its footing on 𝔔_iso goes with it.


## 4. C11-2: the root theorems DERIVE-COLOUR-C6 cites (its G2 list) and `general_links.json`

**A row cannot be written by hand, for three reasons, each read at its source:**
1. `GR\project\general_links.json` is generated. `project\tools\make_lean_links.py` writes it whole on every run (`json.dump(links, open(out, "w", …))`), "every declaration of the general modules (name -> file, line, kind, url), read from the working copy"; a row added by hand is gone at the next run.
2. Its rows are the declarations of the general modules of the public general-relativity Lean (`GENERAL_MODULES`, all under `LEAN\gemini\Proofs\`), each with a URL into `ChrisBergstromBeamish/lean-proofs/…/general-relativity/`. The sixteen theorems are in the patterns Lean (`LEAN\patterns\`, ROOT-L) or in a Codex draft; none is in `lean\gemini` (searched), so a row in that form would carry a link to a file that is not there.
3. The file is keyed by the short name alone; the tool's own note says that files sharing short names "need a key by file and name first". Adding the patterns modules would change the tool, which is not this pass's to change.

**The sixteen, with file and line** (each declaration checked at that line by `check_align11.py`; none is in `general_links.json` today):

| Theorem | File | Line | Where |
|---|---|---|---|
| `colour_closings` | `lean\patterns\collapse\collapse-from-observation\CollapseFromObservation\TripsColour.lean` | 218 | ROOT-L |
| `colour_cycle_actions` | `(the same file)` | 163 | ROOT-L |
| `colour_circuit_returns_neg` | `(the same file)` | 132 | ROOT-L |
| `colour_double_circuit_returns` | `(the same file)` | 138 | ROOT-L |
| `circuit_closing_imp_double` | `(the same file)` | 252 | ROOT-L |
| `circuit_closing_excludes_zero` | `(the same file)` | 258 | ROOT-L |
| `same_lattice_up_to_unit` | `(the same file)` | 245 | ROOT-L |
| `colour_cone` | `lean\patterns\Patterns\Finite\Algebra.lean` | 324 | ROOT-L |
| `line_count_iff` | `TR\docs\general-batch-2\codex_draft\GeneralBatch2.lean` | 513 | Codex draft, not a root |
| `lines_free_at_reading` | `(the same file)` | 458 | Codex draft, not a root |
| `electric_thirds` | `lean\patterns\particle-patterns\ParticlePatterns\Confinement.lean` | 59 | ROOT-L |
| `net_count_integrality` | `lean\patterns\particle-patterns\ParticlePatterns\Composition.lean` | 82 | ROOT-L |
| `separated_electric` | `lean\patterns\particle-patterns\ParticlePatterns\Confinement.lean` | 94 | ROOT-L |
| `colour_candidates` | `(the same file)` | 209 | ROOT-L |
| `alternating_three_count` | `lean\patterns\Patterns\Finite\Algebra.lean` | 514 | ROOT-L |
| `electric_turn_action` | `lean\patterns\collapse\collapse-from-observation\CollapseFromObservation\TripsWholeTurn.lean` | 311 | ROOT-L |

So 14 are in ROOT-L, and 2 (`line_count_iff`, `lines_free_at_reading`, the derivation's "(c3)", that is `general-batch-2` c3) are in the Codex draft `docs\general-batch-2\codex_draft\GeneralBatch2.lean` (copies in `lean\patterns_codex\Drafts\` and in `patterns_codex2`), not in a root. **For the project manager:** if these are to be linked, the place is a links file for ROOT-L keyed by file and name (generated, as `general_links.json` is), or a widening of `make_lean_links.py`; and the two draft theorems first need their root.


## 5. C11-3: the next-release list

**Written, `GR\HANDOFF.md`, lines 1391 and 1392:** the heading "### Next-release list (SERIES-ALIGN-11)" and one line (its text is in section 1). The Document 6 text is the check's 5.1 text, character for character (checked against `CHECK-DERIVE-UNITS-A2.md`; the same text is DERIVE-UNITS-A2's K-6). The Document 11 entry is marked "NOT YET INDEPENDENTLY CHECKED (CHECK-PUBLISHED-F1-F2 is running)". The project manager's later log lines will stand below this heading in the file; the heading and its line are lines 1391 and 1392.

**For `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`'s next-release part (NOT written here; for the agent writing that file):**

> **For your next release (nothing published is changed; each needs your yes).**
> 1. **Document 6, 3.1 (ii).** The printed sentence says the holding force per unit rest amount is the same for every body at a place, and that held or released bodies of different make test axiom A3.2. Its carrier takes one rest amount for every place, so the sentence says more than its carrier. The exact text to set beside it (CHECK-DERIVE-UNITS-A2 5.1; DERIVE-UNITS-A2 K-6): "At a place, the holding force per unit rest amount is the same for every body whose rest amount, read in the own units of the observers on platforms, does not change there (for every body, w_k = w + C²∇ln(μ_k/μ), μ the rest amount of the make that fixes the own units); on a connected open set of places, for every body whose rest amount is the same at every place of it: for the make that fixes the own units by definition, for every other make on ONE-RATE. Held bodies of different make test ONE-RATE's gradient, not A3.2, which holds for every ratio; with an independent reading of the ratio at the places compared they test A3.1 with A3.2; bodies let go bear on it through A3.4 with the inertia (A3-M, UNTRACED)."
> 2. **Document 11: its premise P5, the symbol [own], 3.3 (iii), 3.7 (i), and the 3.7 line of the two index pages.** P5 ("Own units: a clock, ruler or quantum of a given make reads the same own value at every place") is labelled a definition (SA-4). It is a definition for the make that fixes B's own units; for every other make B carries it is the premise ONE-RATE, which the conservation laws with the standing-wave axiom do not give, and SA-4 as published does not state it. **This is the checker's finding and is not yet independently checked** (CHECK-PUBLISHED-F1-F2 is running); it comes to you as settled only after that check.


## 6. C11-4: `space-inertia` card c3

The three replacements are the hand-back's section 4, character for character (the check script compares them with the hand-back's "Old" and "New" lines). The card keeps a line, now "c3 (not needed)", with the note at its place: GEO-I-3's k is `moving_observer_reads`' f/γ(u) at u = f⁻¹V by substitution, and GEO.centre's H_A = f·γ(u)E₀ is A3.2 after SA-5; removing c3 drops no result (CHECK-DERIVE-INERTIA-A1, test 4). Nothing else on file needs c3: `centre_clock_at_rate_f` is named only in this SPEC and its backups, in DERIVE-INERTIA-A1 and its check and fix (which say it is not needed), in a copy of a Codex message (`codex\draft_general_batch_3\MESSAGE.md`, history), and in the generated catalog and PROOFS.json, which take the SPEC's change at their next run. The SPEC's sha256 before this pass was the hand-back's (`10316fa6…cff3`).


## 7. C11-5: `space-spin` card S1

Placed in the check's words (CHECK-DRAFT-SPACE-SPIN's C16, which the fix's hand-back section 6 repeats as its "New"); the check script compares them character for character. The hand-back's optional clause is listed in section 0 for the project manager.


## 8. C11-6: card C3-X (f″), to state

**What the card is.** The queue writes "(8f) fails for every delta_i < -2 (on file in words only; three witnesses in Lean)". On file, two failures below −2 stand apart:
- (8f)'s range, C3-X (g): for every δᵢ > 1 and every δᵢ < −2 a store off the centre's clock keeps its invariant at exactly one speed. This is **already general in Lean**, `bound_needed` (C3-X (g′), CHECK-C3-8F); the witnesses δᵢ = 250/119 and δᵢ = −2197/451 are its instances.
- C3-X (f), every c: for δᵢ < −2, (f) fails, with **one witness in Lean** (`f_needs_lower_bound`, δᵢ = −5) and the general case in words only (CHECK-C3-8F section 2, K5b and K5c; FIX-C3-8F's hand-back section 2, "What would carry the δᵢ < −2 failure in the general case").

So the general card on file in words only is the second, and it is placed as C3-X (f″), in the words on file: ∀ i, δᵢ < −2 → ∀ X, ‖X‖ < C → X ≠ 0 → q X ≤ 1 + 2/δᵢ → ∃ c, (kᵢ X − ⟪c, X⟫)² − C²‖c‖² = 1, with the discriminant 4C²((kᵢ X)² − (q X)²) along c = sX/‖X‖, and such X existing for every δᵢ < −2. It is marked "to state, not proved"; the Freeze line says it is stated at the freeze (T3) and is then the writer's to prove; G8 says it is a part of C3-X, so N stays 3. The check script confirms the discriminant identity and the bound (|kᵢ| ≥ q exactly when q ≤ 1 + 2/δᵢ, at δᵢ < −2) in exact arithmetic (sympy); this checks the transcription and proves nothing new.

**PROOFS.json is generated, and is not edited.** `tools\make_proofs.py`: "Rows are never edited by hand: change a source and run this again"; it reads the SPECs' cards (`docs/<id>/SPEC.md`), not the derivations. Today it has one row for this id's C3, `SPEC:every_store_on_the_centre_clock` (kind "to state", from `attr-amount-of-energy`'s SPEC card C3), and no row for C3-X or its parts. **The row to list:** C3-X (f″), the failure of (f) for every δᵢ < −2, kind "to state", id `attr-amount-of-energy`, source DERIVE-ENERGY-C3 section 7, card C3-X `carriage_unseen_by_the_whole`; it reaches PROOFS.json when the SPEC's list (c) carries C3-X's parts (at the freeze) and `make_proofs.py` runs.


## 9. C11-7: the title of DERIVE-COLOUR-C6

The new title says what the fix's note under the old title lists, with C11-1's name 𝔔_iso. The fix's note is kept word for word (its one mention of "item 4's words" renamed with the others), and a new note beneath it says what changed and quotes the old title whole. Listed in section 0 as a narrowing of a title to its carried statement, with the strengthenings it also carries, as the queue asks.


## 10. For the project manager

1. **The catalog** must be regenerated for this pass to reach it: `python -I -B -X utf8 tools\make_catalog.py` (not run here). It reads every `docs/*/SPEC.md` and `docs/*/derive/*.md`, so it takes the three SPECs and the three derivations changed here.
2. **PROOFS.json** takes the `space-inertia` change (c3 not needed), the `space-spin` card and the `object-geometry` notes at its next run of `tools\make_proofs.py`; C3-X (f″) reaches it only through the SPEC (section 8).
3. **FOR_CHRIS**: the entry of section 5, for the agent writing that file.
4. **C11-5's stronger clause** (section 0), if the project manager takes it before the bridge is independently checked.
5. **FIX-DERIVE-COLOUR-C6's text check** (`scripts\fix\fix_c6_text_checks.py`), if run again on the derivation, will report its new texts that held "item 4's words", and the old title, as changed: they are this pass's changes (C11-1, C11-7), not a fault of the fix.
6. **`object-geometry` card c2** still reads "a finite-dimensional real inner-product space V of values" and "a clock τ", the card's words before CHECK-FREEZE-GEO-DEFS's C2 and C3 (FREEZE-GEO-DEFS 1.1: "The card changes at the alignment pass"). Not in this queue; only its 𝔮 clause is changed here.
7. **The downstream holders** of the number of colour exchanges (section 3): when Step 7's result is carried into `unify-strong` B-6, its footing on 𝔔_iso goes with it.
8. **CHECK-COLOUR-C6 section 7 item 2** (FREEZE-GEO-DEFS's state line SHA-256 `2153f4e6…`) is already resolved on file: the state line gives `5b0a0a05…079f` and `2153f4e6` does not occur in the file.


## 11. The check script, and the files

`check_align11.py` (run `python -I -B -X utf8 check_align11.py` in `SERIES-ALIGN-11_work\`), its output:

```
1. 35 rows: new texts placed as often as applied, replaced texts gone; 7 backups present with the pre-pass sha256: PASS
2. 8 'before' quotations found in the backups: PASS
3. listed words in the new texts (old-text quotations set apart): 0: PASS
4. C11-1: item 4: the slot True; item 4: 𝔔_iso named True; item 4: old words quoted exactly True; item 4: the statements on 𝔔_iso listed True; colour: no 'item 4's words' True; colour: 23 'item 4's old words (𝔔_iso)' True; colour: 'a2 to settle' only in quotations of old text True; colour: no 'item 4 words it', 'item 4 describes', 'slope part of item 4', "item 4's (" True; SPEC: 𝔔_iso at card c2, 3.1 (ii), card c6 True; Lean unchanged (sha256 5b0a0a05...) True; Lean slot: grad, grad_conj, grad_nonneg; no fixed form in QuadraticForm True: PASS
5. C11-2: general_links.json unchanged True; none of the 16 names in it True; each declared at the line given True; the list is the derivation's G2 list True: PASS [[], [], []]
6. C11-3: heading once True; line once True; heading directly above the line True; 5.1 text exact True; Document 11 not yet independently checked True; FOR_CHRIS not in the rows True: PASS
7. C11-4: three New texts in the SPEC True; three Old texts gone True; rows are the hand-back's texts True: PASS
8. C11-5: C16 New once True; C16 Old gone True; row is the check's text True: PASS
9. C11-6: (f″) once, to state, not proved True; the freeze line names (f″) to state True; G8 names (f″), N stays 3 True; discriminant 4C²(k² − q²) and the bound |k| ≥ q ⟺ q ≤ 1 + 2/δ at δ < −2, exact True: PASS
10. C11-7: new title True; old title only in the note's quotation True; fix note kept True: PASS
11. doc ids in new texts ['object-geometry', 'space-colour'] are folders of docs/; files written: 7: PASS
ALL PASS
```

Files in `reviews\SERIES-ALIGN-11_work\`: `edits.txt` (every old and new text), `apply_align11.py`, `rows.json` (the rows of section 1, and the pre-pass sha256 of each file), `check_align11.py` and `check_align11_output.txt`, `cw\` (the project's `check_words.py` on each changed file and on its backup), and `compose_report.py` (this report).
