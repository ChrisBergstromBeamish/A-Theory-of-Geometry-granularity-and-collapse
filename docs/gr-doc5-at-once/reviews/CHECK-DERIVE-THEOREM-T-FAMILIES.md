# CHECK-DERIVE-THEOREM-T-FAMILIES · the independent check of `derive\DERIVE-THEOREM-T-FAMILIES.md` (`gr-doc5-at-once` a5, O4)

**State: DONE.** Sunday 6 December 2026, read from 06:55 PST, scripts and Lean 07:00 to 07:15 PST, written from 07:16 PST (by `date`). GR_PROMPT.md read; PROOF_GATE.md read; physics items 7 to 14 as handed by the harness. THEORY_COMMON was not in this brief's read-first list and was not read. Template: T2 of `specs\THEORY_STEP_BRIEFS.md` with the eight points of T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, the standing addition of 6 December (objections with their places) and the standing additions of `specs\SERIES_WAVE_1_MESSAGES.md` (no sub-agents: none spawned; no search outside the named folders). I did not write the derivation. **13 verdicts: 8 AGREE, 5 AGREE AFTER CORRECTION, 0 DOES NOT AGREE; 6 corrections.** The slip: exactly the eight replacements told, in four runs; no path, formula or Lean text changed; one side effect, every line ending of the file is now CRLF (section 1). Own script `check_tf.py`: 13 lines, ALL TRUE, exact arithmetic (sympy); the deriver's script rerun: output identical to its stored output. Lean: the three cards copied into `LEAN\patterns_codex2\check_theorem_t_families\` and compiled unchanged, exit 0, no `sorry`, every statement and witness on `propext`, `Classical.choice`, `Quot.sound` only; four statements of mine added and compiled (section 4). No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`; no derivation, SPEC or page edited.

Paths: GR = `GR\`; TR = GR`theory_repo\`. Scripts and logs: `TR\docs\gr-doc5-at-once\reviews\CHECK-DERIVE-THEOREM-T-FAMILIES_work\`.

---

## 1. The slip (section 11, item 4 of the derivation): the diff

**Method.** The deriver's own session file (`agent-a3c214902137c3065.jsonl`, the agent "Derive Theorem T in the families' times") holds every tool call that touched the file. `slip_extract.py` took them out in order (`calls.json`); `slip_replay.py` started from the deriver's one Write of the file (67 992 characters), re-ran the four Python runs' replacement lines exactly as they stand in that file (not retyped) and applied the thirteen later Edit calls, each found exactly once. **The replay equals the file on disk, character for character, once line endings are set aside** (`slip_replay_output.txt`; the file's sha256 now `04a688eedc9b5df0a6fbc56ff4053412988ceb18a922da86b90d7167c5b42696`).

**The eight replacements, in four runs** (line numbers of the file as it stands):

| Run (session time, UTC) | Line | Old | New |
|---|---|---|---|
| 1 (14:52:25) | 50 | `firstOrder_test` | `tiltDeriv_test` |
| 1 | 256 | `firstOrder_test` | `tiltDeriv_test` |
| 1 | 192 | "so parts and entry together keep Σ_a P_a(−∞)-type constant in every time." | "so the total of parts and entry is Σ_a P_a at a reference moment t₀ of A's time (the integrals taken from t₀, with their orientation), the same at every moment of every time." |
| 2 (14:52:36) | 144 | "TF-2 [the list's first word, as a verb] it as a change of momentum" | "TF-2 takes it as a change of momentum" |
| 2 | 192 | "is [the same word, past participle] in the parts' total exactly when" | "is in the parts' total exactly when" |
| 2 | 192 | "where the entry's total [the same word, as a verb] it with the opposite sign" | "where the entry's total holds it with the opposite sign" |
| 3 (14:53:16) | 232 | "every family's time keeps the parts' momenta (TF-3 (A), converse; TF-2 (a) with LB): there nothing singles out a moment, in either description." | "the time of every family that does not change in time keeps the parts' own momenta (TF-3 (A), converse); where nothing is exchanged, every uniform-tilt time of a grid keeps them (TF-2 (a) with LB): there nothing singles out a moment among those times, in either description. (A family whose own moments change in time at a part's place reads even a part held there as changing its momentum: TF-4.)" |
| 4 (14:53:38) | 325 | the checks paragraph's list-word sentence | "three hits of the list's first word on the first run, each reworded); 2 in the author's quoted words (msg_611 and msg_724, his words, kept as he wrote them" |

Two references to a renamed Lean step and six rewordings, as told. Each run keeps the number of lines, and each changed line keeps its backslashes (0 before and after in runs 1 to 3; 3 and 3 in run 4); the 7 backslashes the file gained since the first Write came from later Edit calls, not from the runs. No path, formula or Lean name other than the rename was touched; the rename matches the card file (`tiltDeriv_test`, line 105 of `TheoremTFamilies.lean`). Run 3's new sentence is also a correction of content (it narrows "every family's time" to the classes that carry it); I checked it: it AGREES with TF-3 (A)'s converse, TF-2 (a) and TF-4.

**Side effect, not told:** Python's text-mode write on Windows turned every line ending into CRLF (325 of 325 lines; `file` reports "with CRLF line terminators"; DERIVE-ONSET.md, written by the file tools only, has LF). No character of content changed. If the controlling session wants LF back, that is a whitespace-only change with no effect on any check.

---

## 2. The premise table and the law list, audited before recomputing (point 1)

- Every premise has a label; every use of conservation names its axiom (A3.2 for ε_a = fE; A3.4's momentum clause as the antecedent (E_T), examined in each time and never assumed). A3.1 and A3.3 are not used, and nothing says otherwise.
- Nothing comes in silently of the list in point 1: no one number for the amount of energy is carried between observers; no zero divergence is used; general relativity's description enters only in section 7, labelled IMPORT on the comparison side (the metric g = −C²f²dt² + h only in the bridge, as agreement, script (13); my C13); no straightest paths; no delay in our own description; no place singled out (L appears only in "there is no difference between inside and outside L"); paper 1 nowhere; older documents of this project are cited at their checked state.
- **MU's state is out of date** (correction 5): DERIVE-MOMENTUM-UNITS now reads "State: CHECKED AND FIXED" (06:57 PST). Its fixed MU-1 reads P = Bᵀp + E_Aω, ω = 0 in T_A, which is exactly the form used here (ω = 0), and MU-2's E_A∇k matches P + ε∇k of section 2 (ω = ∇k = −σ). A4 (IMPORT) still stands behind its route 1.
- **HOLD-P's form** (correction 6): the table states HOLD-P as "the bodies and light hold all the momentum" and uses it as "the parts' total is the whole". The step between the two needs that light, where it holds momentum, is among the N parts at distinct places; a holder at other places is an entry of 5.6 (c). This form is what TF-1 to TF-4 test, and it is the form general relativity's (F) bears on (verdict 11).
- **A hypothesis unnamed** (correction 4): TF-1's R_a uses ∂_tσ_T and Dσ_T, so T must be twice continuously differentiable; the derivation does not say so. A number of continuous derivatives passes the number test.
- Law list: complete for what is used (SR-P, MU with A4, HOLD-P, CB-T*, SYM, ISO, CONN, the comparison side). Unreviewed laws and imports by result, as the derivation lists them: SR-P (TF-0, TF-2, TF-3's still step), MU with A4 behind it (reading (A)'s ε_a, P_a), HOLD-P (TF-1 to TF-4), CB-T*, SYM, ISO, CONN (TF-5). No law is offered to be imposed.

---

## 3. The verdicts

| # | Statement | Verdict | Carried by (mine) |
|---|---|---|---|
| 1 | Section 2: the member's own momentum p_O = M_u(p − Eu/C²) and its conversion P − εσ_u, for every family; P − εσ_T as the grid components of −ε dt + P·dx in (T, x) | AGREE | C1 (boost matrix, d = 1 to 4), C2 (symbolic B, d = 1 to 3; rational B, d = 4), C7 |
| 2 | TF-0: the tilt map is one to one from velocities below C onto admissible tilts; every admissible time is exactly one family's moments; (ii) a time exactly when the form is closed (still arrangement, family not changing in time); (iv) one uniform velocity: a time exactly where d(Bᵀu₀/f) = 0 | AGREE | C3 (both directions, d = 1 to 4), C4 (Frobenius, d = 2, 3; converse), C5 (d = 2 to 4, both directions) |
| 3 | TF-1: in T part a's momentum is P_a − ε_aσ_T; the total is kept exactly when Σ_a R_a/Ṫ_a = 0 at every moment; the third piece is the change of the tilt along the path | AGREE AFTER CORRECTION (correction 4: T twice continuously differentiable) | C6 (generic members, d = 1 to 3; an exact member with three parts and a tilt that differs from place to place: dΠ/ds = Σ R_a/Ṫ_a) |
| 4 | TF-2: uniform-tilt families u_w = C²fB⁻ᵀw; (E_w) is D11's word for word; T (a) to (c), T1 and C-16 carry over by substitution into GL-1 to GL-3 | AGREE | C7 (the tilt w at every place; the rates in t − w′·y are (K − ėw′)/(1 − w′·v), ė/(1 − w′·v), so the bounded class is closed under the change); GL-1's class read in `AtOnceCycles.lean` (every finite-dimensional inner-product space, continuous worldlines) |
| 5 | TF-2b: for bounded exchanges, T1 in every number of distance coordinates, one included, with no SR-P | AGREE (both directions; stronger than published, section 6) | C8; Lean `bounded_exchange_iff`, `bounded_exchange_one_coordinate` |
| 6 | TF-3: open sets (along the place) of the times T₀ + k | AGREE AFTER CORRECTION (correction 1: the row's general-T₀ clause gives the momentum rate, not the momentum, the same at every moment) | C9; Lean `card_left_side_with_constant_rates`, `still_parts_keep_total_every_offset` |
| 7 | TF-4: open sets along the moment and the place: in reading (A) never where any part holds energy; in (B) exactly when no part's momentum changes | AGREE | C10 (the tilt −λ∇_xη/(1 + λ∂_tη), the derivative −ηK + ε∇_xη; a held part reads −εσ(t, x_a), which changes) |
| 8 | 5.6, the general counterexamples (a) to (d) | AGREE AFTER CORRECTION (correction 2, on (c) in reading (A)) | C9 for (a), (b); C11 for (c) |
| 9 | T1 as the instance: one clock rate and the same rulers, uniform tilt = uniform velocity, P − εw = Bᵀ(p − Eu/C²), ‖w‖ < 1/C exactly when ‖u‖ < C | AGREE | C13 |
| 10 | TF-5: no family singled out; NU-7 not decided; on CB-T* T_C's moments are exactly one family's, u_C = −C²fB⁻ᵀ∇k_C on SYM, so NU-7 reduces to NU-1; DT-10 (f) decides | AGREE | C12; TF-0 |
| 11 | Physics item 8 (section 7): GR keeps (RS) by giving the clocks and rulers momentum, which denies HOLD-P; DT-10 and absorber recoil decide | AGREE AFTER CORRECTION (correction 3: his (8) has a second entry beside t^λ_σ) | section 5 below |
| 12 | The premise table and the law list | AGREE AFTER CORRECTION (corrections 5, 6) | section 2 |
| 13 | The gate (G1 to G10) and the three cards | AGREE | section 4 |

The numbers of distance coordinates named with my checks (d = 1 to 4) are the members my scripts compute; the statements are carried for every d by the derivation's arguments (linear algebra, the derivative of a composite function, Frobenius's condition, each written for any d) and by the Lean cards (every finite dimension ≥ 1). The members carry no claim.

### Notes on the verdicts

- **TF-2b (verdict 5), both directions, carefully.** (⇒) GL-1 (a) holds for every finite-dimensional inner-product space with no condition on the dimension (its Lean statement has `[FiniteDimensional ℝ E]` only); near part a, with the test functions Ψ = α(t)g(y − x_a(t)), the part's term is ∫[(α′g(0) − αg′(0)·ẋ)K + ė αg′(0)] dt (C8, generic members), so g(0) = 1, g′(0) = 0 gives K constant and g(0) = 0 gives ė⟨u, v⟩ = ⟨K, u⟩⟨ẋ, v⟩; compact support makes the constant zero, and then ė = 0. Nothing uses two dimensions or "momentum zero where the velocity is zero". (⇐) K = ė = 0 gives (E_w) for every w. Both are compiled together as `bounded_exchange_iff`; the card applies at E = ℝ (`bounded_exchange_one_coordinate`, compiled). **The bounded duration is needed, and only it, in one coordinate:** K = c, ė = cẋ meets the local balance for every Ψ, the integrand being c·d/dt[Ψ(t, x(t))] (C8): so the published premise row "with one distance coordinate, K v = ė is the work law itself and gives nothing" is right for T (b) at any duration, and TF-2b is right for T1 on bounded exchanges; the two do not compete. Member (not load bearing): two parts held at 0 and 1 with K₁ = −K₂ = t²(1 − t)² on [0, 1] keep (E_0) and fail (E_w) at its first moment, w/30.
- **TF-3 (verdict 6).** The card's right side for a part that holds something is "stays at one place with ε_a and k_a the same at every moment": the **rate** k_a. The table row (line 46) writes "its energy and momentum ... the same at every moment". A member shows the difference: parts held at distinct places with constant energies and constant momentum rates that add to zero meet the card's left side (`card_left_side_with_constant_rates`) and keep the total, read in reading (A) as P₀ + (s − λη(z))k + λεg, at every moment of every time T₁ + λη for every λ (`still_parts_keep_total_every_offset`, compiled; C9 to every order in λ), while each part's momentum changes. In a still arrangement with T₀ = T_A, SR-P with MU gives P = 0 for a held part, so K = 0 there and the derivation's conclusion "nothing that holds energy moves and nothing is exchanged" stands as written (section 5.4 step 4 already says ε′_a and K′_a). Only the row's clause for every T₀ of any arrangement is narrowed (correction 1); this narrowing is told here under physics item 9: the card carries the rate, and the member above keeps the total while the momenta change.
- **TF-3 step 2.** The derivative of the crossing at λ = 0 is −η(x_b(s)) (C9, implicit derivative); it needs only that T₁ + λη is a time (increasing along every worldline), which the class assumes, and continuous worldlines.
- **5.6 (c) (verdict 8).** In reading (B) the countermodel holds exactly, in a time whose tilt differs from place to place (C11: parts and entry give Σ_a P_a(t₀) at every moment). In reading (A) the same entry (momentum only) does not keep the total at a nonuniform tilt: a part moving freely changes its reading by TF-1's third piece, εk′(x_a)·v ≠ 0 in C11's member, and the entry holds nothing for it. An entry that holds, at each event of each part's worldline, the opposite of that part's energy and momentum keeps the total of parts and entry (zero) in every time, in both readings (C11). So "every conclusion fails without HOLD-P" stands, with that entry named (correction 2).
- **C-16 at N clock rates.** The change between uniform-tilt times of one grid keeps the bounded class (C7), so the transitive argument through TF-2 (a) and TF-2b goes through, in every number of distance coordinates. AGREE (part of verdict 4).

---

## 4. The Lean (point 2), with a witness for each card

Copied unchanged (sha256 equal to the derivation's: `0af81770…afc56`, `191fa4ff…76ce`) into `LEAN\patterns_codex2\check_theorem_t_families\` and compiled from `LEAN\patterns_codex2`:

| File | Command | Result |
|---|---|---|
| `TheoremTFamilies.lean` | `lake env lean` | exit 0; 6 warnings (deprecation, unused section variables); no error, no `sorry` |
| `BoundedEveryDimension.lean` | `lake -d LEAN\gemini env lean` | exit 0; no warning |
| `CheckTF3.lean` (the card file with my two statements appended) | `lake env lean` | exit 0 (a first run failed on one rewrite of mine, fixed: `smul_zero` twice) |
| `CheckTF2b.lean` (TF-2b's file with my two statements appended) | `lake -d LEAN\gemini env lean` | exit 0 |

`#print axioms`, every one `[propext, Classical.choice, Quot.sound]`: `exists_test_function`, `kept_along_every_place_direction_iff`, `kept_along_every_event_direction_iff`, `member_place`, `member_event`, `bounded_exchange_every_dimension`, `member_bounded`, and mine `card_left_side_with_constant_rates`, `still_parts_keep_total_every_offset`, `bounded_exchange_iff`, `bounded_exchange_one_coordinate`.

**Witnesses.** TF-2b: `member_bounded` (its conclusion holds by itself; its proof term meets every hypothesis of the card, so the class is not empty), with `bounded_exchange_iff`'s (⇐) (zero rates meet the left side for every worldlines at distinct places) and `bounded_exchange_one_coordinate` (the card at E = ℝ). TF-3: `member_place`, and `card_left_side_with_constant_rates` (a member with nonzero constant rates). TF-4: `member_event`. Each statement matches its words in section 8 of the derivation; every class is general (any finite set of parts, any finite dimension ≥ 1, any open region; the 1 in `ContDiff ℝ 1` is a number of derivatives).

**The gate.** G1 to G9 as the derivation reports them: N = 3, S = W = T = 0; G2 searched as the derivation lists it; G3 GENERAL; G4 pass (V any open set; no place named); G6 both directions for TF-3, TF-4 (and, with my `bounded_exchange_iff`, TF-2b); G7 each needed. G10: GENERAL, all thirteen statements checked here.

---

## 5. Physics item 8: is general relativity's premise stated as it holds it? (verdict 11)

The derivation's statement of (RS), (F) and (F′) is without a straw figure for the clocks and rulers: (F′) is quoted from his line (8) and t^λ_σ of (8a) (p. 846), and the burden is placed on it with the observation that decides (absorber recoil, 4 (c)) and the onset tests (DT-10 (a), (e)). **It is incomplete in one place.** His (8) keeps the total of T^λ_σ, "den Energietensor der Materie" (pp. 846 to 847; `GR\doc3\EXHIBIT.md` line 52), and t^λ_σ together. For an exchange between separated parts by any force but gravity, general relativity (IMPORT, comparison side) has what carries that force hold momentum at the places between the parts while it is carried, as an entry of T^λ_σ, not of t^λ_σ. So general relativity keeps (RS) by two entries beside the parts, not one: t^λ_σ for gravity, and the carrier's entry of T^λ_σ for every other force. Both deny HOLD-P in the form used here (the N parts hold all the momentum); the second denies HOLD-P itself wherever what carries the exchange is not light. Which entries he places in T^λ_σ is not in the exhibit's lines, and that is said. The observation named, a calibrated absorber's recoil with every other transfer accounted for (4 (c)), decides both: "whether anything but the parts and light takes up momentum". DT-10 (f) decides which family's moments T_C's are; DT-10 (a), (e) decide whether a change acts at once. None is made. Correction 3 gives the text. The burden stays on general relativity's premise; nothing in this correction weakens a result of the derivation.

---

## 6. Objections, each with the place that answers it

The derivation's own list U1 to U13 (section 10) is attached by reference; each answer was checked against its place and holds (U3 now also by `bounded_exchange_iff`). The objections this check raised itself:

| # | Objection | The place that answers it |
|---|---|---|
| K1 | "TF-2b's one coordinate reads against the published row 'with one distance coordinate, K v = ė ... gives nothing'." | Derivation 5.3 ("What it adds"); section 3 above: the row is for T (b) at any duration (C8: K = c, ė = cẋ meets the local balance); TF-2b uses the bounded duration |
| K2 | "The reading (A) momentum P − εσ is a coordinate artefact." | Section 2 of the derivation (the member's own reading, C1, C2); reading (B) carried beside it; U1 |
| K3 | "TF-3's step from an open set to the card uses an approximation." | 5.4 step 2: an exact derivative at λ = 0 of a quantity that is the same at every moment for every λ near 0; C9 also keeps all orders for the member of correction 1 |
| K4 | "TF-3 shows each held part's momentum unchanged in any T₀." | It shows the rate unchanged (card); correction 1; the still-arrangement conclusion stands (SR-P with MU) |
| K5 | "5.6 (c) shows the failure without HOLD-P only in reading (B)." | Correction 2 (the entry opposite to each part's energy and momentum; C11) |
| K6 | "Section 7 makes general relativity's entry the clocks and rulers alone." | Correction 3 (his T^λ_σ beside t^λ_σ); 4 (c) decides both |
| K7 | "The uniform-velocity family across places of different clock rate is what the page's NU-6 meant, and TF-2 changes the question." | TF-0 (iv) answers NU-6's second sentence for that family (a time exactly where d(Bᵀu₀/f) = 0); TF-2 adds the uniform-tilt families, which always have a time; U2 |
| K8 | "Something singles out the falling family." | TF-5; C12: the falling family is u_C exactly where ∇k_C = −σ_fall; U6 |

No objection is answered by a new proof of its own case: each is an instance of a statement above or on file.

---

## 7. Corrections, numbered (place, old words, new words, why)

**Correction 1.** Section 1, row TF-3 (line 46).
Old: "every part either holds no energy and no momentum rate at any moment or stays at one place with its energy and momentum (read in T₀ + k₀) the same at every moment;"
New: "every part either holds no energy and no momentum rate at any moment or stays at one place with its energy and its momentum rate (read in T₀ + k₀) the same at every moment, the rates of the parts that stay adding to zero (T₀ + k₀ is itself in the set);"
Why: the card `kept_along_every_place_direction_iff` gives the rate; parts held at distinct places with constant rates adding to zero keep the total in every time of the class while their momenta change (`still_parts_keep_total_every_offset`, C9). The still-arrangement clause that follows is unchanged. Narrowing told (physics item 9).

**Correction 2.** Section 5.6 (c) (line 192).
Old: "(A model choice for a countermodel, UNTRACED, as T2's is; never a premise.) So TF-1 to TF-4 test HOLD-P together with A3.4's momentum clause in each time."
New: "(A model choice for a countermodel, UNTRACED, as T2's is; never a premise.) In reading (A), at times whose tilt differs from place to place, an entry that holds momentum alone does not keep the total: a part that moves freely across places of different tilt changes its reading by TF-1's third piece, and the entry holds nothing for it. An entry that holds, at each event of each part's worldline, the opposite of that part's energy and momentum there keeps the total of parts and entry (zero) the same at every moment of every time, in both readings (the same model choice, UNTRACED; never a premise). So TF-1 to TF-4 test HOLD-P together with A3.4's momentum clause in each time."
Why: the heading says "every conclusion fails"; the text carried it for reading (B) only (C11).

**Correction 3.** Section 7, two places.
(a) Point 1 (line 228). Old: "It holds that the total of the parts and of what the clocks and rulers hold is kept, that the exchange is carried at the speed of light, and that the choice of time carries no physical content."
New: "It holds that the total of the parts, of what carries an exchange between them while it is carried (for every force but gravity an entry of his energy tensor of matter T^λ_σ in (8), \"den Energietensor der Materie\", pp. 846 to 847, `doc3/EXHIBIT.md` line 52; which entries he places in it is not in the exhibit's lines), and of what the clocks and rulers hold (t^λ_σ) is kept, that the exchange is carried at the speed of light, and that the choice of time carries no physical content."
(b) Point 3, the bullet (F′) (line 240). Old: "General relativity keeps (RS) by giving the clocks and rulers an entry (the denial of HOLD-P); section 5.6 (c) shows that such an entry keeps reading (B)'s total in every time."
New: "General relativity keeps (RS) by two entries beside the parts: the clocks and rulers' t^λ_σ, for exchanges through gravity, and, for every other force, what carries the exchange between the parts, an entry of T^λ_σ. Both deny HOLD-P in the form used here (the N parts hold all the momentum); the second denies HOLD-P itself wherever what carries the exchange is not light. Section 5.6 (c) shows that such an entry keeps the total in every time, in both readings; 4 (c) decides whether anything but the parts and light takes up momentum."
Why: physics item 8 asks the premise as general relativity holds it; his (8) has both entries.

**Correction 4.** Section 5.1, the statement (line 120), and row TF-1 (line 43).
Old (5.1): "**Statement.** For every arrangement, every grid, every admissible time T with tilt σ_T, and every N parts at distinct places (REG):"
New: "**Statement.** For every arrangement, every grid, every admissible time T with tilt σ_T, T twice continuously differentiable (R_a uses the derivatives of σ_T), and every N parts at distinct places (REG):"
Old (row): "every admissible time T with tilt σ_T and every N parts at distinct places:"
New: "every admissible time T with tilt σ_T (T twice continuously differentiable) and every N parts at distinct places:"
Why: a hypothesis unnamed (point 4). Narrowing of the class by a number of derivatives, told.

**Correction 5.** MU's state (the fix is done).
(a) Premise table, row MU (line 80). Old: "**UNCHECKED** at its state line, its check on file and its fix under way (DERIVE-MOMENTUM-UNITS; its route 1 rests on A4, IMPORT)"
New: "DERIVED, CHECKED AND FIXED (DERIVE-MOMENTUM-UNITS, its state line of 6 December 2026, 06:57 PST; its route 1 rests on A4, IMPORT; its fixed MU-1, P = Bᵀp + E_Aω with ω = 0 in T_A, is the form used here)"
(b) Law list (line 97). Old: "| MU-1 in A's time (with A4 behind its route 1) | UNCHECKED derivation at its state line (check on file, fix under way); A4 IMPORT | ε_a and P_a, and through them reading (A)'s P_a − ε_aσ | the mathematics does not need it (section 2); to the author: listed until its fix is checked |"
New: "| MU-1 in A's time (with A4 behind its route 1) | DERIVED, CHECKED AND FIXED (06:57 PST); A4 IMPORT | ε_a and P_a, and through them reading (A)'s P_a − ε_aσ | the mathematics does not need it (section 2); to the author: listed for A4 (IMPORT) |"
(c) Section 9 (line 272). Old: "- MU-1 in A's time (E_A = fE, P = Bᵀp), which gives ε_a and P_a, is UNCHECKED at its state line (its check on file, its fix under way); the mathematics does not need it (section 2), and reading (B) needs no tilt term."
New: "- MU-1 in A's time (E_A = fE, P = Bᵀp), which gives ε_a and P_a, is CHECKED AND FIXED (06:57 PST) and rests through its route 1 on A4 (IMPORT); the mathematics does not need it (section 2), and reading (B) needs no tilt term."
Why: the state on file at 06:57 PST.

**Correction 6.** Premise table, row HOLD-P (line 76).
Old: "| HOLD-P | The bodies and light hold all the momentum | HYPOTHESIS, never written as settled (GR_PROMPT §2) | the reading \"the parts' total is the whole\" in TF-1 to TF-4; without it: section 5.6 (c) |"
New: "| HOLD-P | The bodies and light hold all the momentum | HYPOTHESIS, never written as settled (GR_PROMPT §2) | the reading \"the parts' total is the whole\" in TF-1 to TF-4, in the form: the N parts, at distinct places, hold all the momentum (light, where it holds momentum, is among the N parts; a holder at other places is an entry of 5.6 (c)); without it: section 5.6 (c) |"
Why: the step from the hypothesis to the reading was silent; it is the form correction 3 bears on.

---

## 8. Published places of Document 5 (`GR\doc5\page_visible.txt`) stated narrower or wider than the derivation (for the next-release list; after the fix)

Narrower than the derivation:
1. Line 37 (3.4): "which N parts at distinct places, with two or more distance coordinates, meet only with no exchange": for exchanges of bounded duration, every number of distance coordinates (TF-2b; `bounded_exchange_iff`).
2. Lines 956 to 959 (the premise row "Two or more distance coordinates; distinct places", for T (b), (c)): right for T (b) at any duration; T1 for bounded exchanges does not need it (TF-2b). Line 2212 ("Bounded duration; periodic motion; two or more distance coordinates", the classes of Theorem T): the same.
3. Line 37 and 3.4 (i) as a whole: Theorem T and T1 for the linear times of A's description; the derivation carries them for the uniform-tilt families at N clock rates (TF-2, C-16), for the families that do not change in time (TF-3, any duration, every number of distance coordinates, both readings) and for all families (TF-4).
4. Line 150 (E3, point 4): "for parts that exchange momentum over a bounded interval": TF-3 carries it for any duration in its class.
5. Line 1959 (NU-6, second sentence): "The times of observers in uniform motion across a region where the clock rates differ are not written.": now written (TF-0 (iv): a time exactly where d(Bᵀu₀/f) = 0; TF-2 for the uniform-tilt families).
6. Line 119 and E2, and line 150's "that entry is the premise of E2": general relativity's entry is named as the clocks and rulers' alone; his (8) also has the carrier's entry of T^λ_σ for every force but gravity (correction 3). This states his premise narrower than he holds it; the burden on it is unchanged.

Wider than the derivation: none found.

---

## 9. What is not yet understood (exact statements)

- Which k_C, so which family's moments T_C's are (NU-1, NU-7): not named by A3.1 to A3.4, the bridge, B2, B3 or TF-0 to TF-4; DT-10 (f) decides at the sites measured; none made.
- In the uniform-tilt class: exchanges that neither end nor repeat; periodic exchanges in one distance coordinate.
- Whether one family's time keeps the total of a given motion through places of different clock rate: TF-1's rate condition for the motion that occurs, which needs what acts in that time; T3's form for a time whose tilt differs from place to place is not derived.
- Whether his t^λ_σ, or a carrier's entry of T^λ_σ, takes up exactly what the parts exchange, on a solution: not computed (NU-13); 4 (c) decides whether anything but the parts and light takes up momentum.

## 10. For the author (told, no question)

1. TF-2b is checked in both directions and compiled as an equivalence: for exchanges of bounded duration, T1 holds in one distance coordinate too, with no use of special relativity at a place. Stronger than the published 3.4 and its premise row; for the next release.
2. Physics item 8: general relativity keeps "no time singled out" by two entries beside the parts, the clocks and rulers' (for gravity) and what carries every other force (his energy tensor of matter), not by the first alone; the burden stays on that premise, and the absorber's recoil decides both (correction 3).
3. Narrowed, told under physics item 9: TF-3's row for any T₀ gives each held part's momentum rate, not its momentum, the same at every moment (the still-arrangement conclusion, nothing that holds energy moves and nothing is exchanged, is unchanged); TF-1 names that T is twice continuously differentiable.
4. Worked examples, toy calculations, specific statements: none in the derivation; the members in my scripts are checks, not load bearing.

## 11. Files

- This report: `TR\docs\gr-doc5-at-once\reviews\CHECK-DERIVE-THEOREM-T-FAMILIES.md`.
- `CHECK-DERIVE-THEOREM-T-FAMILIES_work\`: `check_tf.py` (sha256 `9031372d…eeace`) and `check_tf_output.txt` (`cbeea027…037f1`), 13 lines, ALL TRUE; `debug_c6_c8.py` (the run that showed two first failures of C6 and C8 to be two spellings of one derivative in sympy, then replaced by generic polynomial members); `deriver_rerun_output.txt` (identical to the stored output); `slip_extract.py`, `calls.json`, `slip_show.py`, `slip_replay.py` (`e0190239…d27a3`), `slip_replay_output.txt`; copies of `CheckTF3.lean` (`f7db5bfb…a2fc`), `CheckTF2b.lean` (`c19b1863…57e0`), the four compile logs and `exits.txt`.
- Lean: `LEAN\patterns_codex2\check_theorem_t_families\` (the two cards unchanged, `CheckTF3.lean`, `CheckTF2b.lean`, the two `.lean.part` files of my additions, the logs).
