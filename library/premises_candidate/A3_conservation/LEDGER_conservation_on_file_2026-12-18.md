# Ledger: what the files on disk say about conservation (axiom A3)

18 December 2026. A reader's ledger, written for the lead before axiom A3 is restated as a formal premise (brief `BRIEF_conservation_premise.md` in this folder). Read only. Nothing here is derived, judged or reworded. Every quotation is copied exactly, spelling mistakes included; where a quotation is shortened, "..." marks the cut. The leading indentation of a quoted line is left out. Each entry gives its file and line, or its message number, date and line.

**Conventions.**
- Paths start at `GR\` unless a drive is given. Short names:
  - **A3F** = `theory_repo\library\edition1_candidate\A3_AND_P0_v0.7_candidate.md`, the one holder of A3's text (its line 1: "it is not the source of truth until the author says so").
  - **PR** = `theory_repo\library\edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md` (its line 3: "it is not the source of truth until the author says so").
  - **RJ** = `engine_no_textbook\data\roots.json`.
  - **GRP** = `RULES\GR_PROMPT.md`.
  - **REF** = `theory_repo\library\THREE_OBJECTS_NUMERICALLY_DEFINED.md`.
  - **OBS** = `engine_no_textbook\trial1\fixing\OBSERVATIONS_ON_FILE_v0.1.md`; **RAS** = `engine_no_textbook\trial1\fixing\readings\READ_AT_SOURCE.json`.
  - **SRO** = `theory_repo\docs\object-collapse\sources\SOURCE-ROLLS-OCCUR.md` (its line 3: "Eleven sources read at source"); checked by `CHECK-SOURCE-ROLLS-OCCUR.md` in the same folder; the corrections are applied (SRO lines 365 onward).
  - **MG** = `theory_repo\docs\momentum\derive\MOMENTUM_GENERAL.md` (A3F line 13 cites it).
  - **CL** = `engine_no_textbook\trial1\premise_collapse\LEDGER_collapse_on_file_2026-12-18.md`. **CM** = `engine_no_textbook\trial1\premise_collapse\COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.1.md` (its line 3: "Not yet checked."). **OC** = the Collapse object file, quoted here only as CL or REF quote it. **GEO** = `engine_no_textbook\trial1\premise_geometry\GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.6.md`.
  - **MEM-1** to **MEM-8** = the notes in `HOME\.claude\projects\C--Users-user\memory\`: `collapse-obeys-conservation-out-of-scope.md`, `conservation-accounting-first.md`, `momentum-from-collapse-and-granularity.md`, `changes-at-once.md`, `terminology-amount-of-energy-not-count.md`, `laws-are-red-flags.md`, `anchors-are-not-derived.md`, `gravity-chain-built-together-two-premises.md`.
  - **B** = the message archive `RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\` (2,081 files today). A message is cited by its number, date and line.
  - **GEM** = `LEAN\gemini`; **CFO** = `LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\`. Neither repository has a commit, so every search was `git grep --no-index` inside it. No Lean was run.
  - **GEM-X1**, **GEM-X2**, **GEM-X3**: three files in GEM's folder `Proofs` whose subfolder name and file name hold a word this work does not use. GEM-X1 holds `entries_count_once` (line 300). GEM-X2 holds `forces_sum_zero` (line 165) and `momentum_conserved` (line 190). GEM-X3 holds `abbrev E3 := Fin 3 → ℝ` (line 186).
- Labels: [HIS MESSAGE]: the author's own words in a message of B. [HIS MESSAGE, as X quotes it]: his words as another file quotes them; the message file was not opened. [REGISTER]: A3F, PR, RJ (written by assistants; candidates). [OBJECT FILE]: OC, here only through CL or REF. [LEAN]: a Lean statement or a Lean module's text. [AN ASSISTANT'S DOCUMENT]: every other file (GRP, REF, OBS, SRO, MG, CL, CM, GEO, the MEM notes). The site pages quoted through CL name no writer; none of the five labels names them, so they get the last label, with that note.
- Kind: **mathematics** (a formula, or a statement with a proof or a Lean name), **prose**, or **both**.
- Words. A source's sentence that holds one of the five words or phrases the brief bars from quotation is not quoted; its place is in section 13. A quoted sentence that holds "law", "laws" or "count" (or "counted", "counts") is quoted as it stands; those places are in section 11.

---

## 1. What "conserved" means

**E1.** A3F line 5, the row A3. [REGISTER]. Prose.
> | A3 | **The conservation laws,** defined in the note under this table: the complete count, read by each frame and converted to one frame's units, the same at every place and every moment; momentum at every moment; charge and the signed baryon count.[^a3] | gravity paper, Sections 2 and 4; the census |

**E2.** A3F line 7, the head of the note. [REGISTER]. Prose.
> [^a3]: **What "conserved" means here (msg_976).**

**E3.** RJ lines 20230, 20244, 20262, 20278, 20296 and 20313, the rows "A3", "A3.1" to "A3.5" ("kind": "axiom"; "file": A3F; "line": 5, 8, 9, 10, 11, 14). [REGISTER]. Each row's "text" is A3F's line word for word, and each row's "sha256" is the SHA-256 of that line (both checked by a program for this ledger). The "lean" lists: A3, none; A3.1, `entries_count_once`, `potential_energy_counted_once`, `complete_amount`; A3.2, `toA`; A3.3, `ConservedOn`, `LawOfGravityOn`, `conservedOn_iff_law_holds_amountRead`; A3.4, `momentum_conserved`, `one_condition`; A3.5, `collapse_keeps_of_conservation`. The row A3.4 ends at A3F line 11; A3F line 13 (the note beside item 4, E47) is in no row.

**E4.** PR line 31 and line 56. [REGISTER]. Prose.
> | A3 | **The conservation laws.** Held in one file, `A3_AND_P0_v0.7_candidate.md`: its row A3 and the note under it (items 1 to 5; general relativity's version; where it falls short, item by item). This file does not restate them.[^a3] | gravity paper, Sections 2 and 4; the census |
> [^a3]: **A3: one holder.** The text of A3, its row and its note "What "conserved" means here (msg_976)" with items 1 to 5, general relativity's version and where it falls short item by item, is held by `A3_AND_P0_v0.7_candidate.md` alone. Where this file or another names "A3 item n", "A3.n" or "the note to A3", it means that file's text.

**E5.** msg_976, 1 December 2026, `msg_976_2026-12-01_axiom_defines_conservation_GR_version_incorrect_premise.txt`, line 3, its first sentence. [HIS MESSAGE]. Prose. (Its other two sentences: E138.)
> In or AXIOM, we'll define conservation laws properly so that it's clear that GR's version of conservation laws is incomplete and violates them.

**E6.** msg_1150, 3 December 2026, `msg_1150_2026-12-03_conserved_means_the_amount_of_energy_does_not_change_we_cannot_create_or_destroy_energy.txt`, lines 5 to 8. [HIS MESSAGE]. Prose. Line 5 is his quotation of a line of the main page's pseudo code (the file's line 3), which the session wrote; lines 6 to 8 are his.
> include the_count     // "conserved" means: the count is the same at every place
> As a human, it's not obvious what this means.
> Can we restate this so it's obvious that our definition is correct? maybe
> include the_count     // "conserved" means: the amount of energy doen't change (we can't create or destroy energy)

**E7.** msg_1692 and msg_1693, 9 December 2026, `msg_1692_1693_2026-12-09_premises_as_list_write_here_first.txt`, lines 4 to 8 and line 11. [HIS MESSAGE]. Prose. Line 4 opens with the archive's bracket "[quoting the session's premises paragraph]"; the words after it are his.
> I'd prefer something like: the total amount of energy of a closed system, every kind added in once, does not change; energy cannot be created or destroyed.
> The speed of light is C,
> - etc.
> Basically, a list of statements we can use to build the lean proof structure.
> yes, but we can write it here, and copy it back to the requirements page later

**E8.** msg_1685 as the file of msg_1686 quotes it, and msg_1686, 9 December 2026, `msg_1686_2026-12-09_yes_conservation_split.txt`, lines 1 and 4. [HIS MESSAGE, as the msg_1686 file quotes it] for msg_1685; [HIS MESSAGE] for msg_1686. Prose.
> As expected, codex didn't like our definition of conservation laws. I wonder if we can use a definition we both agree with here. We can replace it with something like "Energy cannot be created or destroyed".

msg_1686, whole: "yes". It answers "Shall I put this split into the page?"; the split, in the file's line 1, is the session's: "Conservation: the amount of energy, every kind added in once, does not change: energy cannot be created or destroyed. / Premise (A3): each observer's law holds the amount as that observer reads it. / Consequence (Test 1, proved)".

**E9.** msg_1706, 9 December 2026, lines 4 and 7 to 14. [HIS MESSAGE] for line 4; lines 7 to 14 are the requirements page as he pasted it, the session's text [AN ASSISTANT'S DOCUMENT]. Prose. The file's lines 16 and 17, inside his paste, hold a word this work does not use.
> This part feels redundant:
> What a theory of relativity derived from the conservation laws must do
> A theory derived from the conservation laws has the same four requirements. It must meet them from the conservation laws and the premises stated with them.
> Conservation. The total amount of energy of a closed system, every kind added in once, does not change: energy cannot be created or destroyed.
> Premise (A3). Each observer's law holds the amount of energy as that observer reads it: 𝓜/f for an observer on a platform.
> Consequence (Test 1, proved). For observers on platforms at one moment, one fixed number is the amount in all their laws exactly where the integral of f·dr between their places is zero.

**E10.** msg_947, 1 December 2026, line 5; msg_948, 1 December 2026, line 3. [HIS MESSAGE]. Prose.
> No piece is lost --> this is easy to prove logically. Honestly, I don't even think we need it. Maybe start by defining what you mean by lost.

msg_948, whole: "please do this". It answers the session's question (file line 1): "is "lost" in the content sense, a total going down, what you mean by lost?".

**E11.** msg_1151, 3 December 2026, line 5. [HIS MESSAGE]. Prose.
> I think we need to stop using "count". It's too vauge. Can we say something like "The amount of energy is not constant" or someting like that?

**E12.** msg_2107, 17 December 2026, line 5, its last two sentences. [HIS MESSAGE]. Prose.
> Let's also include very detailed definitions of conservation laws, and make sure the definition that Eintein used is on the banned list. It's important that we use our full definition of conservation in the relativity section.

**E13.** msg_1285, 4 December 2026, line 5. [HIS MESSAGE]. Prose.
> good. Also, make sure they agents have the handoff doc which explains the definition of conservation they have to use, when the definition of conservation Einstein used is correct, and when it fails.

**E14.** msg_1578, 7 December 2026, line 4. [HIS MESSAGE]. Prose.
> It sounds like the prose in 1 is wrong because it doesn't agree with conservation laws as defined by our physics and the prose in 2 is correct because it agrees with conservation laws as defined by our physics ? If that's right then we can adopt prose 2, but this is why prose can never be load bearing. It's too wasy for errors to creep in.

**E15.** GRP lines 79 and 81. [AN ASSISTANT'S DOCUMENT] (installed on his yes, msg_1255, as GRP line 3 says; msg_1255 was not opened). Prose. Its four lines A3.1 to A3.4 are E18, E31, E41 and E48; GRP has no line A3.5.
> ## 4. The definition every computation in this project uses
> Axiom A3 of the axioms page, in full:

**E16.** MEM-5 line 19. [AN ASSISTANT'S DOCUMENT]. Both.
> - "Conserved" in two layers, the plain one first: the amount of energy does not change, we cannot create energy and we cannot destroy it; so it has to come out the same whoever adds it up and wherever he stands. Then the exact statement: f(r)·m(r) = 𝓜 at every r.

---

## 2. The complete amount: which energies are entries, each once (item 1)

**E17.** A3F line 8, item 1. [REGISTER]. Both.
> 1. **The complete count.** Every energy is counted: the rest energy, the energy of motion, and every potential energy, the binding of a bound arrangement included. Each is counted once, as one entry (`general-relativity-lean-proofs`: `entries_count_once`, `potential_energy_counted_once`). Mathematics: 𝓜 = (1/C²)·Σ_{e ∈ 𝓔} E_e, where 𝓔 is the set of every entry of the arrangement: the rest energy of each of the N bodies, the energy of motion of each, and every potential energy of the arrangement, the binding of a bound arrangement included (its entry negative). Each entry is in 𝓔 exactly once, E_e is its value in A's units (item 2), and no entry is given a place (`Proofs/General/Source.lean`, `complete_amount`).

**E18.** GRP line 83. [AN ASSISTANT'S DOCUMENT]. Both.
> - **A3.1** Every form of energy is added in once, every potential energy included, and the complete amount 𝓜 is the same at every moment (`complete_amount`, General/Source.lean).

**E19.** GEM `Proofs\General\Source.lean`: lines 94 to 97 (`completeAmount`), 130 to 137 (`complete_amount`, its statement), 165 to 171 (`complete_amount_measure`, its statement), and the module text, lines 66 to 69 and 78 to 84. [LEAN]. Both.
> noncomputable def completeAmount {ι : Type*} (C : ℝ) (s : Finset ι) (E : ι → ℝ) : ℝ :=
> (∑ e ∈ s, E e) / C ^ 2

> theorem complete_amount {ι κ : Type*} [DecidableEq κ] (C : ℝ) (s : Finset ι) (E : ι → ℝ) (t : Finset κ)
> (σ σ' : ι → κ → ℝ) (hσ : ∀ e ∈ s, ∑ j ∈ t, σ e j = 1)
> (hσ' : ∀ e ∈ s, ∑ j ∈ t, σ' e j = 1) :
> ∑ j ∈ t, pieceAmount C s E σ j = completeAmount C s E ∧
> ∑ j ∈ t, pieceAmount C s E σ j = ∑ j ∈ t, pieceAmount C s E σ' j ∧
> ∀ π : ι → κ, (∀ e ∈ s, π e ∈ t) →
> ∑ j ∈ t, pieceAmount C s E (fun e j => if π e = j then 1 else 0) j =
> completeAmount C s E := by

> theorem complete_amount_measure {α : Type*} [MeasurableSpace α] (C : ℝ) (E : SignedMeasure α)
> {ι : Type*} [Countable ι] (A : ι → Set α) (hA : ∀ i, MeasurableSet (A i))
> (hd : Pairwise (Function.onFun Disjoint A)) (hU : ⋃ i, A i = Set.univ) :
> HasSum (fun i => E (A i) / C ^ 2) (E Set.univ / C ^ 2) ∧
> ∀ {κ : Type*} [Countable κ] (B : κ → Set α), (∀ j, MeasurableSet (B j)) →
> Pairwise (Function.onFun Disjoint B) → ⋃ j, B j = Set.univ →
> ∑' i, E (A i) / C ^ 2 = ∑' j, E (B j) / C ^ 2 := by

> * `completeAmount`, `pieceAmount`: DEFINITION (axiom A3, item 1: the complete amount, every form of
> energy entered in A's units, `𝓜 = E/C²`).
> * `hσ`, `hσ'`: each entry added in once (its shares add up to one): DEFINITION (axiom A3, item 1:
> every entry once).
> * The value of each entry: in particular the exact amount of a potential energy of a grouping of
> bodies, as a function of their amounts and places, past what the premises on file fix (AUDIT-6-A,
> 6.2-A; not yet understood).
> * Where the rest-energy equivalent of a potential energy sits: not yet understood (the author,
> msg_1214). The statement holds for every sharing, so it places no entry.

**E20.** GEM-X1, lines 297 to 302, `entries_count_once` (SB-9). [LEAN]. Both.
> /-- **SB-9.** Three entries, three point masses: the two bodies and the potential energy between
> them, each with its mass equivalent (`U₁₂/c²` negative for a bound pair). Their lengths add up to
> the length of the whole count, `2G(E₁ + E₂ + U₁₂)/c⁴`, with the potential energy in it once. -/
> theorem entries_count_once (G c E₁ E₂ U₁₂ : ℝ) :
> 2 * G * (E₁ / c ^ 2) / c ^ 2 + 2 * G * (E₂ / c ^ 2) / c ^ 2 + 2 * G * (U₁₂ / c ^ 2) / c ^ 2 =
> 2 * G * ((E₁ + E₂ + U₁₂) / c ^ 2) / c ^ 2 := by ring

**E21.** GEM `Proofs\HiddenStaticConstant\Damage.lean`, lines 59 to 65 (`potential_energy_counted_once`, T6.2a), and lines 13 to 18 of its module text. [LEAN]. Both.
> /-- T6.2a. The potential energy is counted once, wherever it sits: with any shares `σ₁, σ₂` of
> its mass equivalent placed at the bodies and the rest at a third place, the counts add up to the
> complete count `(E₁ + E₂ + U₁₂)/c²`. -/
> theorem potential_energy_counted_once (S : Setting) (E₁ E₂ U σ₁ σ₂ : ℝ) :
> (E₁ / S.c ^ 2 + σ₁) + (E₂ / S.c ^ 2 + σ₂) + (U / S.c ^ 2 - σ₁ - σ₂) =
> (E₁ + E₂ + U) / S.c ^ 2 := by
> ring

> Every count here is a complete count: the mass equivalent of every energy, the potential
> energies included. Where two or more bodies appear, the potential energy between them is an
> entry of the count, counted once (the paper's Section 4, "Anything as a point mass"; the file's
> CS-A22: `𝓜 = (E₁ + E₂ + U₁₂)/c²`). Where it sits is not derived, so it is kept as a free scalar
> (the author, msg_811: "it's acceptable to show that the math holds with any value of k or
> f(k)"), and the order at which its place matters is stated exactly (T6.2c).

**E22.** GEM `Proofs\HiddenStaticConstant\Basic.lean`, lines 31 to 33 and 44 to 57 (D1, `Setting`). [LEAN]. Both.
> The count `Setting.M` is the complete count throughout (the author, 29 November 2026, msg_826:
> "make sure we use the mass equivalent of all sources of potential energy"): every theorem here
> is about that complete count.

> /-- D1. A's constants: `G` (fixed by Newton's law far away), `c`, and the count `M` (𝓜_enc)
> inside the closed surface, in A's units. `M` is the complete count: the mass equivalent of every
> energy inside the surface, each counted once — the rest energies, the kinetic energies, and the
> mass equivalent of every source of potential energy (gravitational, electric and any other), the
> binding energy of a bound arrangement included (the paper's Section 4, "Anything as a point
> mass"; the file's CS-A22: `𝓜 = (E₁ + E₂ + U₁₂)/c²`, with `U₁₂/c²` negative for a bound pair).
> No rest energy alone stands where the count belongs. -/
> structure Setting where
> G : ℝ
> c : ℝ
> M : ℝ
> hG : 0 < G
> hc : 0 < c
> hM : 0 < M

**E23.** msg_826, 29 November 2026, `msg_826_2026-11-29_lean_proof_use_mass_equivalent_of_all_potential_energy.txt`, line 3. [HIS MESSAGE]. Prose.
> for the conservation based GR lean proof, make sure we use the mass equivalent of all sources of potential energy.

**E24.** msg_129, 16 November 2026, line 1, its first three sentences, and line 7. [HIS MESSAGE]. Prose. Lines 4 and 6 hold a word this work does not use.
> I might need your help managing a process. The general idea is to use conservation of mass energy laws to derive GR. We want to show that the two are equivalent.
> 4. All the types of gravitational potential energy, and how they have a mass equivalent. List the types.

**E25.** msg_1214, 3 December 2026, line 6. [HIS MESSAGE]. Prose. (Line 5 is his quotation of the session's line "> Where a potential energy's rest-energy equivalent sits (the alarm).")
> For now, we don't know how the universe encodes the rest energy. We can forshadow that we have a manuscript in progress to show how, but for now, we just know that the curvature is determined by the potential energy's rest-energy equivalent. The full proof will require several hundred pages and additional physics.

**E26.** msg_811, 29 November 2026, line 7. [HIS MESSAGE]. Prose. (E21's module text quotes it.)
> So, it's acceptable to show that the math holds with any value of k or f(k). a scalar or function.

**E27.** RL-531, 6 November 2026, as MEM-2 line 11 quotes it. [HIS MESSAGE, as MEM-2 quotes it]. Prose.
> "This is why I wanted to include the conservation of energy derivations of GR. I think we can use the same ideas to correct our math. Basically, in GR we accounted for the mass equivalent of all potential energy stored in the system. Angular momentum is something we accounted for."

**E28.** msg_1775, 9 December 2026, line 6. [HIS MESSAGE]. Prose.
> Step 1: both Observers moved from A to B. both scenerios, we converted 4 joules of electrostatic potential energy into kinetic energy by moving the charged particles from an area of higher potential to lower potential energy. There is no difference in either scenerio, and energy is conserved.

**E29.** MG line 121, 3.3 (2), its second to fourth sentences. [AN ASSISTANT'S DOCUMENT]. Both.
> A3.1 adds every entry once, every potential energy included, and keeps the complete amount 𝓜 the same at every moment; so in each option the potential energies between the bodies add up to C²𝓜 − D(o). Their rest-energy equivalents are not placed (the author, 3 December 2026: "For now, we don't know how the universe encodes the rest energy."). So X is the centre of the bodies' own amounts; the centre of the complete amount is not defined here, and nothing is computed for it.

---

## 3. Each frame's reading and its conversion to one frame's units (item 2)

**E30.** A3F line 9, item 2. [REGISTER]. Both.
> 2. **Each frame's reading, converted.** Each frame reads energies in its own units. An energy E that the observer on a platform at the place x reads at the moment T comes to f(T, x)·E in the units of the observer A at infinite distance, where f(T, x) is the clock rate there at that moment (the gravity paper's statement 1; `toA`).

**E31.** GRP line 84. [AN ASSISTANT'S DOCUMENT]. Both.
> - **A3.2** A reading belongs to the observer who makes it. An energy E read at a place comes to f · E in the units of A, the observer at infinite distance, with f the clock rate at that place.

**E32.** GEM `Proofs\HiddenStaticConstant\Basic.lean`, lines 64 to 69 (D3 `toA`, D4 `countRead`) and lines 80 to 81 (D7). [LEAN]. Both.
> /-- D3. Statement 1: an energy that the frame held at `r` reads as `E` counts `f r * E` in A's
> units. -/
> def toA (f : ℝ → ℝ) (r E : ℝ) : ℝ := f r * E

> /-- D4. Statement 2, by conversion: the count as the frame held at `r` reads it, `𝓜_enc / f r`. -/
> noncomputable def countRead (S : Setting) (f : ℝ → ℝ) (r : ℝ) : ℝ := S.M / f r

> /-- D7. The clock rate is set to 1 far away, where clocks agree with A's. -/
> def FarNormalized (f : ℝ → ℝ) : Prop := Tendsto f atTop (𝓝 1)

**E33.** REF lines 1567, 1569 and 1570, COL-011. [AN ASSISTANT'S DOCUMENT], quoting OC and an earlier wording of A3 item 2. Both.
> - Value: (i) dτ = f_lab dT; ω_T = fω_u, E_T = fE_u, ω_TΔT = ω_uΔu, E/ω invariant (OC l.333).
> - Premise: A3, the author's AXIOM (OC l.632; msg_963, msg_966): item 2 for (i), "An energy E that the frame at a place reads counts f·E in the units of the far frame A, where f is the clock rate there" (`A3_AND_P0_v0.5.md`, item 2, as OC l.333 quotes it, "stated in A3 as defined"); item 4 for (ii) (OC l.334).
> - Derived in: (i) is also derived in the Geometry file: "is DERIVED in the Geometry file (GEO-E01, GEO.clockConvert)" (OC l.333).

**E34.** PR line 40, footnote [^a1], its first three sentences. [REGISTER]. Both.
> - **The size of a frame** (item 10; msg_1005; the frame-independence axiom, local, msg_1002, alert 2). A frame of reference is a set of places with zero work between any two of them, `∫ s in x..y, F s = 0`; where a force acts, it is one place. A frame is connected, with zero work along every path inside it (the author's yes to item 5 of the one list at the stop, msg_1107; the exact form of `MATH_PASS_v0.1.md`, line 302: "a frame is path-connected, with zero work along every path in it").

**E35.** PR line 41, its first two sentences; msg_1009, 1 December 2026, line 3. [REGISTER]; [HIS MESSAGE]. Prose.
> - **The frame of the calculation** (item 10's last sentence, as the author's later word leads: msg_1009, "we cannot rename it."). It keeps its name.
> This is a misunderstanding, we cannot rename it. What do you mean by the far frames grid? I think you're trying to describe a mathematical construct which does not exist..

**E36.** msg_1848, 10 December 2026, line 5. [HIS MESSAGE]. Prose.
> Every calculation is from the frame of reference it's made in. I think you're forgetting this when you decide. Our conservation laws can give you the answer to your question. Do you see how to answer it now?

**E37.** msg_607, 25 November 2026, line 4. [HIS MESSAGE]. Prose.
> 2. Yeah, I think that is correct. I think the general restatement is "For any frames that don't require an observer at rest in the frame to move to, then there is no redshift and we can keep the same clocks, rulers and mass". If a force is required, the redshift/clocks/rulers/mass can be calculated using conservation laws.

**E38.** msg_938, 30 November 2026, lines 3 and 4 (line 3 is the session's line he quotes). [HIS MESSAGE]. Prose.
> What isn't understood yet is what sets an antiparticle's internal clock.
> I think we need to extend our idea of relativity. From conservation of mass energy, if we get a spontanious pair/anti-par, the clock would be calculated from conservation laws.

**E39.** MG line 119, 3.3 (1), its first two sentences. [AN ASSISTANT'S DOCUMENT]. Both.
> **(1) Do the amounts depend on the option? (the SPEC's obligation (1)).** By A3.2, an energy E that the observer on the platform at x reads comes to f(x)·E in the units of A, the observer at infinite distance (where f = 1 in every option).

---

## 4. The same total at every place and every moment (item 3)

**E40.** A3F line 10, item 3. [REGISTER]. Both.
> 3. **The same total, at every place and every moment.** The amount of energy that the law of gravity of each observer on a platform holds, converted to A's units, is the same amount at every place and at every moment: f(T, x)·m(T, x) = 𝓜 at every moment T and every place x, where m(T, x) is the amount that the law of gravity of the observer on a platform at x holds at T (the acceleration that holds that observer is what that observer's law gives with m(T, x); no form of the law is assumed). Where f ≠ 0 this is m(T, x) = 𝓜/f(T, x) (`Proofs/ConservationGeneral.lean`: `ConservedOn`, `LawOfGravityOn`, `conservedOn_iff_law_holds_amountRead`).

**E41.** GRP line 85. [AN ASSISTANT'S DOCUMENT]. Both.
> - **A3.3** Each observer's law of gravity holds the amount of energy AS THAT OBSERVER READS IT: m = 𝓜/f for an observer on a platform (for an observer in motion, 𝓜·γ/f: `moving_observer_reads`), so that f · m = 𝓜 at every moment and place (`ConservedOn`, `conservedOn_iff_law_holds_amountRead`, ConservationGeneral.lean).

**E42.** GEM `Proofs\ConservationGeneral.lean`, lines 18 to 23, 69 to 70 and 92 to 94 (module text), 124 to 129 (`ConservedOn`), 131 to 133 (`amountRead`), 158 to 164 (`LawOfGravityOn`), 168 to 174 (`conservedOn_iff_law_holds_amountRead`, its statement). [LEAN]. Both. Lines 3, 11 and 12 hold a word this work does not use.
> Axiom A3, item 3 (the definition every step of the documents uses) says: the amount of energy
> that each observer's law of gravity holds, converted into the units of the observer A at infinite
> distance, is the same number `𝓜` at every place. `CountCloses` (Basic.lean, line 85) writes it for
> a round, still arrangement along the radius. Here it is written for any arrangement and every moment:
> * `ConservedOn S f m D`: `f p * m p = 𝓜` at every moment and place `p = (T, x)` of a set `D`.

> * `ConservedOn`: DEFINITION. Axiom A3, item 3, with the conversion `f · E` into A's units that
> `toA` (Basic.lean, D3) writes; only its domain is widened, from `r > r₀` to any `D`.

> * `LawOfGravityOn Λ m g D`: DEFINITION of the form only: the acceleration that holds the observer
> at `p` is what its law `Λ p` gives with the amount `m p` it holds. No form of `Λ` is assumed:
> not the inverse square, not a sum over bodies.

> def ConservedOn (S : Setting) (f m : ℝ × E3 → ℝ) (D : Set (ℝ × E3)) : Prop :=
> ∀ p ∈ D, f p * m p = S.M

> noncomputable def amountRead (S : Setting) (f : ℝ × E3 → ℝ) (p : ℝ × E3) : ℝ := S.M / f p

> def LawOfGravityOn (Λ : ℝ × E3 → ℝ → E3 →L[ℝ] ℝ) (m : ℝ × E3 → ℝ)
> (g : ℝ × E3 → E3 →L[ℝ] ℝ) (D : Set (ℝ × E3)) : Prop :=
> ∀ p ∈ D, g p = Λ p (m p)

> theorem conservedOn_iff_law_holds_amountRead (S : Setting) (f m : ℝ × E3 → ℝ)
> (D : Set (ℝ × E3)) (hf : ∀ p ∈ D, f p ≠ 0) :
> ConservedOn S f m D ↔ ∀ p ∈ D, m p = amountRead S f p := by

**E43.** GEM `Proofs\HiddenStaticConstant\Basic.lean`, lines 76 to 78 (D6) and 83 to 86 (D8). [LEAN]. Both.
> /-- D6. A frame's law of gravity, holding the count `m r`: `g_hold r = G * m r / r²`. -/
> def LawOfGravity (S : Setting) (m gHold : ℝ → ℝ) (r₀ : ℝ) : Prop :=
> ∀ r, r₀ < r → gHold r = S.G * m r / r ^ 2

> /-- D8. The count closes: the count in each frame's law, converted to A's units, is the one
> count. A definition only: L2.6–L2.10 say what the premises give for it. -/
> def CountCloses (S : Setting) (f m : ℝ → ℝ) (r₀ : ℝ) : Prop :=
> ∀ r, r₀ < r → toA f r (m r) = S.M

**E44.** msg_824, 29 November 2026, `msg_824_2026-11-29_q1_we_dont_get_to_decide_math_and_conservation_laws_decide.txt`, lines 1 and 3. Line 1 is the archive's head, giving the question; line 3 is [HIS MESSAGE]. Prose.
> Chris, 29 Nov 2026 (about 17:20 PST by the machine clock), word for word, answering Q1 of the PROOF-2 contract (is "the count closes" = each frame's mass in its own law of gravity, converted back to A's units with that frame's own clock factor f, comes out as the one count M_enc, definition D8).
> Q1:My answer is probably yes, but I usually say "We don't get to decide. The math, and conservation laws decide". I answered this way to avoid Codex twisting and reframing my answers. So, it is how I will also answer now.

(The split of E8 and the page text of E9 also state item 3's clause as "Premise (A3)".)

---

## 5. Momentum at every moment; changes are at once (item 4)

**E45.** A3F line 11, item 4. [REGISTER]. Both. The parenthesis after "the same at every moment" opens with a Lean file path that holds a word this work does not use; it is cut with "...".
> 4. **Momentum, at every moment.** Changes are at once. At every moment, the forces taken at that moment add to zero: for N bodies, with p_i(T) the momentum of body i and F_i(T) the force on it, each force set by where the energy is at the same moment T, Σ_i F_i(T) = 0 at every moment T; with dp_i/dT = F_i (A4), Σ_i p_i(T) is then the same at every moment (..., `momentum_conserved`; that the forces are set at the same moment and add to zero: Document 5, "Conservation Requires That Changes Are Instantaneous", stub "at-once"). MOMENTUM-1 (`one_condition`, `collapse/collapse-from-observation/CollapseFromObservation/Momentum.lean`): at an overlap event Granularity's filter keeps the centre of energy, and the moment about every origin, exactly when the overlap's mean place is the centre of energy. Linear and angular by one condition (msg_1096: "I forgot that there are two types of momentum. Both using the same logic."). What gives the condition is not yet understood. The author's aim (msg_1095): momentum as a consequence of the Collapse and Granularity ("Personally, it think it is a natural consequence of collapse and granularity."). Central result 11 states it with its hypotheses.

**E46.** A3F line 1, its sentences on item 4. [REGISTER]. Prose.
> **Change 5 DECIDED** (the author's msg_1435, 6 December 2026; marked by SERIES-ALIGN-19): this file as the one holder of A3, with item 4's sentences on MOMENTUM-1 word for word. One addition since 4 December: a note beside item 4's sentence "Linear and angular by one condition", giving its class in the author's words and citing the N-body form the mathematics gives (the edition's `CHANGES.md`, A-4). The sentences of item 4 are unchanged.

**E47.** A3F line 13, the note beside item 4. [REGISTER]. Both.
> *Beside the sentence "Linear and angular by one condition" (change 5, decided by the author's msg_1435; added by SERIES-ALIGN-19, 6 December 2026). The sentence stands above word for word as version 0.6 wrote it; what follows is stated beside it, never in its place.* (i) **Its class, in the author's words.** The author (msg_1435, 6 December 2026): "This is for a collision of two particles. In nature, two particles often collide, which means this is OK." The class in the mathematics: two bodies with options at one moment, every removed option having the two at one place (an overlap); there one condition, X_R = X₀, keeps both the centre of energy and the moment about every point, for every joint odds (`docs\momentum\derive\MOMENTUM_GENERAL.md`, 3.4 (3)). Here X₀ is the centre of energy, X_R the energy-scaled mean place of the removed options, x̄_a the mean place of body a, m_a its mean place over the removed options and 𝓔_a its amount of energy (MOMENTUM_GENERAL, section 2). (ii) **The N-body form the mathematics gives, cited here and not added as a premise.** The author (3 December 2026, msg_1192): "Also, we shouldn't have one body, or two bodies. It should always by N bodies." For N bodies, in two or more coordinates, the moment about every point is zero exactly when X_R = X₀ and S = Σ_a 𝓔_a (x̄_a − X₀) ∧ (m_a − X₀) = 0 (3.4 (2)), and the two conditions together keep both; for every N of 3 or more the second does not follow from the first (3.4 (4), (4′); checked in `docs\momentum\reviews\CHECK-MOM.md`), and for two bodies on whole-history options it does not follow at a moment at which a removed history has the two apart (3.4 (3)). Its premises, with their labels (MOMENTUM_GENERAL, section 9, item 1): no IMPORT and no unreviewed law; FILTER-ODDS in its 0/1 form, DERIVED on UNTRACED premises; OVERLAP-REMOVED (on ONE-MODE and PHASE-DENSITY) and APART-PASSES, UNTRACED; AMOUNT-FIXED, a hypothesis. Not yet understood: whether the odds the Collapse and Granularity give contain, for N of 3 or more, a member that keeps the centre of energy with S ≠ 0. His later words (msg_1435) lead and neither is dropped: the sentence stands, for a collision of two particles, and the N-body form stands beside it.

**E48.** GRP line 86 and lines 67 to 71 (Test 3). [AN ASSISTANT'S DOCUMENT]. Both.
> - **A3.4** Momentum is conserved at every moment, and every change acts at once.

> - **Test 3, every change acts at once (A3.4).**
> - dP/dT = Σ_a F_a(T) = 0 at every moment T, with every force read at that same T.
> - A statement in which body b's response to body a depends on a's state at T − d_ab/C gives Σ_a F_a(T) ≠ 0 after a change the earlier state does not fix.

(Line 70, the third item of Test 3, is entered by place: it speaks of the comparison side and of Theorems B, B2 and B′ with their hypotheses. Line 71: "What an instrument registers comes after the light time (the author, msg_1515).")

**E49.** GEM-X2, lines 47 to 55 (`Premise6Law`, its docstring and statement), 161 to 168 (`forces_sum_zero`, MV-4) and 186 to 192 (`momentum_conserved`, MV-5). [LEAN]. Both.
> /-- Premise 6, as it enters the law of gravity of the frame at `x` at the moment `T`: the gradient
> it holds is built from each body's place `X T a` and amount of energy `M T a` at that same `T`. A
> hypothesis form of the premise; the premise's own words are in the module header. -/

> /-- **MV-4.** The amount of energy `B` of the arrangement at the moment `T` is one function of where
> the bodies are at that `T`; nothing outside the closed surface acts, so shifting every body by the
> same step `u` does not change it. Then the forces `Fᵢ = −c² ∂B/∂xᵢ` add up to zero, in every
> direction, for any number of bodies, at every strength, whatever terms `B` has beyond Newton's. -/
> theorem forces_sum_zero {n : ℕ} (c : ℝ) (B : (Fin n → E3) → ℝ) (P : Fin n → E3)
> (B' : (Fin n → E3) →L[ℝ] ℝ) (hB : HasFDerivAt B B' P)
> (hshift : ∀ u : E3, ∀ t : ℝ, B (P + t • fun _ => u) = B P) (u : E3) :
> ∑ i, -(c ^ 2 * B' (Pi.single i u)) = 0 := by

> /-- **MV-5.** Each body's momentum changes by the force on it, `dpᵢ/dT = Fᵢ(T)` (`hp`: IMPORT,
> A4); with `Σᵢ Fᵢ(T) = 0` at every moment (`hF`: MV-4, `forces_sum_zero`, with forces as the
> derivative of an amount, IMPORT, msg_925; the amount at the moment `T`: STUB-D5-2), the total
> momentum `P = Σᵢ pᵢ` does not change, for every number of bodies. -/
> theorem momentum_conserved {n : ℕ} (p F : Fin n → ℝ → E3)
> (hp : ∀ i T, HasDerivAt (p i) (F i T) T) (hF : ∀ T, ∑ i, F i T = 0) (T₁ T₂ : ℝ) :
> ∑ i, p i T₁ = ∑ i, p i T₂ := by

**E50.** CFO `Momentum.lean`, lines 48 to 53 (module text) and 448 to 467 (`one_condition`). [LEAN]. Both.
> ## What is not shown here
> The toy has places and odds, and no motion. "Momentum" here is the statement that the centre of
> energy, and the moment about every point, do not jump at the event. The step from a centre's
> offset to an acceleration is a gap on file (M-6). The spin part (the internal space K_S) is not in
> this module. Why the overlap's mean place would be the centre of energy is not derived here.

> /-- **The headline, `one_condition`.** For two bodies with product odds on a finite set of places
> in ℝ³, positive rest energies, an overlapped share `0 < ρ < 1`, and Granularity's filter removing
> the overlapped options: the centre of energy is kept ⟺ the moment of the energy-weighted shifts
> is zero about every origin ⟺ the overlap's mean place is the centre of energy. -/
> theorem one_condition {pA pB : ι → ℝ} {P₀ P₁ g : ι × ι → ℝ} {EA EB : ℝ}
> (x : ι → Fin 3 → ℝ)
> (normA : ∑ i, pA i = 1) (normB : ∑ j, pB j = 1)
> (product : ∀ o, P₀ o = pA o.1 * pB o.2)
> (apart : ∀ o : ι × ι, o.1 ≠ o.2 → g o = 1)
> (overlapped : ∀ i, g (i, i) = 0)
> (filt : ∀ o, P₁ o = P₀ o * g o / ∑ b, P₀ b * g b)
> (hρ0 : 0 < overlapShare pA pB) (hρ1 : overlapShare pA pB < 1)
> (hEA : 0 < EA) (hEB : 0 < EB) :

**E51.** PR line 32 (the row A4) and line 59 (footnote [^a4], its first item). [REGISTER]. Both.
> | A4 | **The laws we use,** such as F = ma, Planck's relation, special relativity at each place, and Newton's law at infinite distance. The full list, with the premises of general relativity flagged, is in the appendix.[^a4] | various |
> - F = ma, as dpᵢ/dT = Fᵢ: the hypothesis `hp` of MV-5 `momentum_conserved`. IMPORT.

**E52.** PR lines 246 and 247, central result 5. [REGISTER]. Both. Line 248 holds a word this work does not use.
> 5. **Forces act at once.** Forces taken at the same moment cancel exactly, so momentum is kept; a force that waited for light breaks the conservation of momentum.
> - **Math:** For N bodies: with every force taken at the moment T, Σ_i F_i(T) = 0, and Σ_i p_i is kept (A3 item 4). With the force on body i from the energy at body j taken at the earlier moment T − d_ij/C, d_ij their separation, Σ_i F_i(T) is not zero and Σ_i p_i changes, for the class of arrangements that Document 5, "Conservation Requires That Changes Are Instantaneous", states (still to come; stub "at-once").

**E53.** PR line 270, line 272 (its last clause) and line 273, central result 11. [REGISTER]. Both.
> 11. **At an overlap the odds skew away from each other, and one condition keeps both the centre of energy and the moment about every point** (msg_1095, msg_1096; MOMENTUM-1).
> ... no conservation premise and no law of mechanics is used.
> - **Not yet understood:** what gives the condition x_ov = X₀. Nothing on file ties the spread of a body's position odds to its rest energy, and nothing makes successive collapse steps a walk. For Gaussian odds the condition reads E_A σ_A² = E_B σ_B² (`overlap_centre_iff`, `minimum-scale/MinimumScale/LeastStep.lean`; the overlap's mean enters there as a formula, and the integral behind it is not in Lean). "Kept" means only that the centre of energy and the moment about every point do not jump at the event: the step from an offset to an acceleration is a gap on file (the Collapse file, M-6, NOT FIXED), the spin part of angular momentum is not covered, and one event with two bodies and one overlap is treated.

**E54.** MG line 69; line 141; line 151, its bold first sentence. [AN ASSISTANT'S DOCUMENT]. Both.
> **Not used anywhere** (the class line forbids them as premises of a momentum statement): A3.4 (momentum at every moment), C4 (the collapse moves content and never removes it), registry entry 2.1, A4 (dp/dT = F, IMPORT), NEAREST, any force as the slope of an energy. A3.1 is used only in 3.3 (2), to say where a change of the bodies' own amounts goes; A3.2 only for units (3.3 (1)).
> **M(O) = 0 for every O ⟺ X_R = X₀ and S = 0.**
> **(4) For every N ≥ 3 the second condition does not follow: the general counterexample (card M-4b).**

**E55.** msg_1095, 2 December 2026, lines 6 to 10. [HIS MESSAGE]. Prose.
> 1. 3: Please explain more. We need to show how momentum is conserved. Personally, it think it is a natural consequence of collapse and granularity. You can just run a toy calculation where the overlaps for the internal dimensions are non-zero. It will either
> (a) results in fusion (unlikely)
> (b) result in the probability density function skewing away.
> Basically, there will be virtually zero valid collapse options where the particles overlap. So, we can derive momentum from what we already have. Let's just check that it works, and obeys conservation laws (momentum and energy).

**E56.** msg_1096, 2 December 2026, file `msg_1096_to_1097_2026-12-02_both_momenta_same_logic_and_the_article_template.txt`, lines 3 and 5. [HIS MESSAGE]. Prose. Line 3 gives the session's question: "when you wrote "momentum", did you mean linear momentum, angular momentum, or both by the same route?".
> I forgot that there are two types of momentum. Both using the same logic.

**E57.** msg_1435, 6 December 2026, file `msg_1434_1436_2026-12-06_engine_first_pass_axiom_change5_two_particles_nicer_nothing_changes.txt`, lines 8 and 9. Line 8 is the session's question, which he quotes; line 9 is [HIS MESSAGE]. Prose.
> Axiom change 5. It would gather A3 into one holder and copy its momentum sentences word for word. One of them is "Linear and angular by one condition", which holds for two bodies at one moment but not for three or more. Default: nothing changes; version 0.6 stays the source.
> This is for a collision of two particles. In nature, two particles often collide, which means this is OK.

**E58.** msg_1192, 3 December 2026, lines 5 and 6. Line 5 is the session's sentence, which he quotes; line 6 is [HIS MESSAGE]. Prose.
> For one round body we have a published proof that gives the ruler. Between bodies it's still open.
> This shouldn't be hard. In both instances, it's just f dot dr. Also, we shouldn't have one body, or two bodies. It should always by N bodies.

**E59.** msg_296, 20 November 2026, line 3. [HIS MESSAGE]. Prose.
> Something has happenned. I think you're drifting into assuming GR is correct and either watering down our comclusions or dismissing them. Our solutions obey momentum and we proved that there is no shared event horizon.

**E60.** msg_246, 19 November 2026, line 7, its last sentence. [HIS MESSAGE]. Prose.
> It also needs to obey conservation laws (energy, momentum, etc)

**E61.** msg_434, 22 November 2026, lines 3 and 5. Line 3 is the session's line, which he quotes; line 5 is [HIS MESSAGE]. Prose.
> I mean one thing: the clock rates and rulers at a far place change in a rhythm, some time after the source changed.
> I don't think so. I think they all change instantanously. The reason it looks that way is because we're observing them thru light. And the signal takes time to reach us. It's a very small, but very important difference. Just because we observe the clocks changing 10 seconds after the source changed doesn't mean that it took 10 seconds for the clock to change.

**E62.** msg_609, 25 November 2026, lines 8 and 9. [HIS MESSAGE]. Prose.
> Gaps 3. Sure. Let's close it after we've solved the other two. I think the solution is that the rulers are updated instantaniously (not transferred via information carried by light and at the speed of light).
> We can prove that the latter interpretation violates conservation laws.

**E63.** msg_610, 25 November 2026, line 4. [HIS MESSAGE]. Prose.
> This is the reverse of what I meant. I meant that a clock and a ruler made of light carry do NOT carry the result to every clock and ruler. Requiring this would violate conservation mass energy. We need to derive the premise that they do NOT by using conservation laws. This premise (and the proof) will go in the beginning with the other premises

**E64.** msg_611, 25 November 2026, lines 1 and 3. Line 1 is the archive's head, giving the three questions; line 3 is [HIS MESSAGE]. Prose.
> ... It answers the three questions of my reply of about 11:45 (after RL-1407): 1. point 4 restated (every clock and ruler changes at once when the count moves, and light does not carry the change); 2. the premise the proof needs (the bodies hold all the momentum; clocks and rulers hold none); 3. at once in whose time (the time that the frames with no force share, which is A's time carried inward):
> I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes.

**E65.** msg_718, 28 November 2026, line 4. [HIS MESSAGE]. Prose.
> In our explanation, the interactions are immediate. We proved this with conservation laws. It would be impossible to have a late response.

**E66.** msg_1206, 3 December 2026, line 9, its first three sentences. [HIS MESSAGE]. Prose. The fourth sentence holds a word this work does not use.
> 5. Show, via conservation laws that changes to a mass propagate instantaneously. Explicitly state the full and complete definition of conservation laws here. The idea that the changes propagate instantaneously goes against establish physics.

**E67.** msg_1480, 6 December 2026, file `msg_1479_1480_2026-12-06_one_event_distance_does_not_matter_instantaneous.txt`, line 8. [HIS MESSAGE]. Prose. (Line 7, which he quotes, is the session's.)
> It wouldn't matter how far apart they are. Like forces, this happens instantaneously.

**E68.** msg_1515, 7 December 2026, lines 4 to 13. Lines 4 and 5 are the session's reading, which he quotes; lines 6 to 13 are [HIS MESSAGE]. Prose.
> what exists changes at once everywhere, including at the instrument;
> the instrument's own reading is local, and a delay appears only when a particle must come from the source.
> This might be a clearer way of explaining it.
> Let's assume object 1 moves and it is one light second away from the instrument.
> (a) In this scenerio, the movement of object 1 would immediately effect the wave function of the instrument.
> (b) BUT, the instrument wouldn't record the movement until a second later.
> (c) Also, the change in ruler/scale/clock/grain would immediately change.
> In this scenerio, (a) and (c) would be incredibly small, but they would be non-zero and instantaneous.

**E69.** msg_1719, 9 December 2026, line 8. [HIS MESSAGE]. Prose.
> This is a very important part. Does our math prove that it has to be Instantaneous, or just that both sets of information arrive at the same time.

**E70.** msg_1999, 15 December 2026, line 30. [HIS MESSAGE]. Prose.
> Ask a agent to use this thought experiment to derive why all forces (not just gravity) need to be instantaneous. It's basic logic from the though experiments. The derivation won't be that hard. It also needs to do the minimum lean proof chain. It's extremely important to use only general proofs (no specific examples).

**E71.** msg_754, 28 November 2026, line 3. [HIS MESSAGE]. Prose.
> Appendix C needs to be the proof that all information is transferred instantaniously. We have the proof. Just add it here.

**E72.** msg_801, 29 November 2026, line 3, and from line 7 (a block he pasted; the archive's line 1: "it reads as another AI's advice with a copy-paste prompt; he pasted it as the change he wants"). [HIS MESSAGE] for line 3; the paste is another AI's text. Both.
> Here's one change we need to make to the documents
> ... where $T$ is tied to the closed system's zero-momentum frame (matching far observer A), forces/counts evaluate at common $T$, and total momentum stays conserved ($d\mathbf{P}/dT = 0$) from a translation-invariant count $B$.

**E73.** msg_1397, 5 December 2026, lines 1 and 3. Line 1 is the archive's head; line 3 is [HIS MESSAGE]. Prose.
> ... 1. does a free observer read the amount against the free observers' shared time (the "at once" time of msg_611); ...
> 1. Yes, because it seems like this is what I previously said.

**E74.** msg_841, 29 November 2026, as CL E46 quotes it. [HIS MESSAGE, as CL quotes it]. Prose.
> I don't know, but my guess it "no". We've shown in granularity and collapse that all frames of reference share a global clock.

**E75.** msg_1507, 7 December 2026, lines 4 and 5. Line 4 is his quotation of the session's question; line 5 is [HIS MESSAGE]. Prose.
> >and what carries momentum
> We're answering this question right now with the document about "matter". We've already discussed this question in other places. So, no we can't do this until we mention our current understangs of what carries momentum. Let's just flag 6 as a questions to surface after our next round of proofs.

**E76.** OC COL-9, its ALERT C-A, and COL-10, as CL E50, E51 and E52 quote them. [OBJECT FILE, as CL quotes it]. Both.
> **COL-9. At once, on a closed account.** (T): Y_A(X^h, T_h) − Y_A(X^{h−1}, T_{h−1}) = 0, Y_A = (E_A, P_A). "If the second change occurs later, the intermediate residual is d. Thus compensation by −d is required at the **same** T, wherever the two participants are." ... State: **DEFINED** on one named observer's clock T.
> C1-2D §1.3, "Conservation is enforced by a checked complete balance, not used to assert that it uniquely requires instantaneous global collapse."; against A3 item 4 (v0.5), "Momentum, at every moment. Changes are at once. The forces at one moment add to zero.", ... No equation contradicts another; EP-9 holds the question open as N8.
> **COL-10. The moment shared by separated bodies.** No equation names whose time T is across bodies between which a force acts (FR-6: such a frame is one place). ... State: **MISSING** ... What T reads across separated bodies stays to define; the observation named on file is clocked onsets at separated sites (central result 5).

**E77.** REF lines 1562 and 1568, COL-011 (ii). [AN ASSISTANT'S DOCUMENT]. Both.
> - What: two items in one row. (i) The conversion of an apparatus clock to the event time T. (ii) The zero residual of (T) at each reading of a closed account, Y_A = (E_A, P_A). In OC's words "The conversion of an apparatus clock to T (function)"; "The zero residual of (T) at each reading of a closed account (zero)".
> (ii) Y_A(X^h, T_h) − Y_A(X^{h−1}, T_{h−1}) = 0 (OC l.334).

**E78.** CM lines 262 and 266, N14a and N14b. [AN ASSISTANT'S DOCUMENT]. Both.
> **N14a (MATHEMATICS, a later compensation leaves a residual; OC COL-9).** Let d be a nonzero vector of a real vector space (for example energy and momentum together, OC's Y_A = (E_A, P_A)), Y₀ a vector, and T₁, T₂ real numbers. Let a closed system have the total Y(T) = Y₀ + d·[T ≥ T₁] − d·[T ≥ T₂], where [·] is 1 when the condition holds and 0 otherwise: a change d at the reading T₁ at one participant and the change −d at the reading T₂ at another. Then Y(T) = Y₀ for every T exactly when T₁ = T₂.
> **N14b (NOT FIXED).** Whose time T is across separated bodies: OC TM-3, "T across separated bodies, NOT FIXED"; OC COL-10, "No equation names whose time T is across bodies between which a force acts (FR-6: such a frame is one place)"; REF COL-012, "State: NOT FIXED". One T* for a whole correlated configuration: OC TM-4, NOT FIXED; REF COL-013, "State: NOT FIXED".

**E79.** MEM-4 line 42 (its last sentence) and line 50 (its first two sentences). [AN ASSISTANT'S DOCUMENT]. Prose.
> SO: POINT 4 = every clock and ruler changes at once when the count moves, and light does not carry the change; ITS PREMISE (now Chris's, still a premise that conservation does not give) = the bodies hold all the momentum, clocks and rulers hold none; ITS TIME = the time that the frames with no force share (A's time carried inward).
> **CORRECTION, 6 Dec 2026 (CHECK-DERIVE-T, checked at source):** the line above ("ITS TIME = the time that the frames with no force share") overstates msg_611. His words: "(3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes."

**E80.** MEM-3 line 47, its last sentence. [AN ASSISTANT'S DOCUMENT]. Prose.
> **How to apply:** A3.4 keeps what the v0.5 source has (linear momentum, reworded for N bodies and every moment); angular momentum appears only as a theorem to derive or a stub (AUDIT-6-D M-6; Document 5's STUB-D5-4).

**E81.** msg_1695, 9 December 2026, line 8 (in a block he pasted: "Codex's words, not his", line 1) and line 21. [HIS MESSAGE] for line 21; line 8 is Codex's text. Prose.
> Instantaneous changes need a derivation	A task for the theorem review. This page can identify instantaneous changes as a result to establish. My substantive qualification remains: conservation alone does not imply them; the derivation must use the stated premises.
> We're going to need to create a third page specifically dedicated to the conservation proof. Let's build that stub now.

**E82.** GRP lines 27 to 30, circumstance 2 and Theorems S, B and B2 of `General/AtOnce.lean` (by place; they stand in GRP's section on Einstein's definition). [AN ASSISTANT'S DOCUMENT]. One line from line 29:
> That is a HYPOTHESIS, never to be written as settled: without it, an entry given to the clocks and rulers can take up the missing amount, and Einstein's printed law of 25 November 1915 has such an entry (his (8) and (8a), p. 846).

**E83.** msg_721, 28 November 2026, line 3. [HIS MESSAGE]. Prose.
> the collapse premise (everywhere at once, separately in each internal dimension) is required by conservation mass energy laws

---

## 6. Charge and the signed baryon number, kept in every collapse (item 5)

**E84.** A3F line 14, item 5. [REGISTER]. Both.
> 5. **Charge and the signed baryon count.** The totals of the readings are kept in every collapse (C4; `collapse_keeps_of_conservation`).

**E85.** PR lines 189 to 194 (C4), lines 251 to 255 (central result 6) and line 266 (central result 10). [REGISTER]. Both.
> **C4. The collapse moves content and never removes it.** It follows from the conservation axiom (msg_955, msg_963).
> - Lean: `CollapseFromObservation/ConservationAxiom.lean`, `collapse_keeps_of_conservation`, from A3 and A5.
> - Level 2:
> - it cannot be proved without the axiom for a wave spread over several options (`CollapseAxiom.lean`, `dice_does_not_imply_keeps`); from a definite state it holds with no axiom (`dice_keeps_on_whole`);
> - the wave spans only options with the same conserved totals (`ConservationAxiom.lean`, `faces_agree_of_conservation`);
> - in a decay, the daughters' totals add up to the parent's (`TotalsKept.lean`, `decay_totals_kept`).

> 6. **That the collapse keeps every conserved total cannot be proved from the other premises on the collapse; it comes from the conservation axiom.**
> - With the dice premise, a collapse from a definite state keeps every total by itself.
> - From a wave spread over several options, every roll keeps the totals exactly when every option the wave occupies carries the same totals. Nothing else on file gives that, and the conservation axiom does.
> - So, with the axiom, a wave only ever spans options with the same conserved totals.
> - **Lean:** `CollapseAxiom.lean` (`dice_keeps_on_whole`, `keeps_on_every_roll_iff`, `dice_does_not_imply_keeps`) and `ConservationAxiom.lean` (`face_condition_of_conservation`, `collapse_keeps_of_conservation`, `faces_agree_of_conservation`); reviewed, edited, and checked by leanchecker.

> 10. **Decays are the collapse separating a particle's internal spaces,** among the options granularity leaves (msg_968; DECAY-C). A particle is stable exactly when no separated option carries its conserved totals.

**E86.** CFO `ConservationAxiom.lean`, lines 17 to 20 (module text), 60 to 67 (`Conservation`), 69 to 76 (`RollsOccurAt`) and 86 to 96 (`collapse_keeps_of_conservation`). [LEAN]. Both.
> * AXIOM, the conservation laws (`Conservation`): every pair of an input and an outcome that occurs
> keeps every conserved total; for the collapse, such a pair is one roll. The author's premise
> (msg_955, msg_963; axiom A3 of the axioms draft, msg_966); the per-roll formal reading is
> UNTRACED.

> def Conservation (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop)
> (Conserved : (Fin n → ℝ) → Prop) : Prop :=
> ∀ q, Conserved q → ∀ b c, Occurs b c → wtotal q c = wtotal q b

> def RollsOccurAt (passes : Fin n → Prop) (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop)
> (b : Fin n → ℂ) : Prop :=
> ∀ c, Roll passes b c → Occurs b c

> theorem collapse_keeps_of_conservation (passes : Fin n → Prop)
> (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop) (Conserved : (Fin n → ℝ) → Prop)
> (hax : Conservation Occurs Conserved) (b : Fin n → ℂ) (hocc : RollsOccurAt passes Occurs b)
> {q : Fin n → ℝ} (hq : Conserved q) (c : Fin n → ℂ) (hc : Roll passes b c) :
> wtotal q c = wtotal q b :=

**E87.** CFO `CollapseAxiom.lean`, lines 298, 301, 305 to 306, 312 to 313, 317 to 318, 323 to 324 and 457 to 459. [LEAN]. Both.
> def wtotal (q : Fin n → ℝ) (b : Fin n → ℂ) : ℝ := ∑ i, q i * Complex.normSq (b i)
> def SharesSumOne (b : Fin n → ℂ) : Prop := ∑ i, Complex.normSq (b i) = 1
> def WholeShares (c : Fin n → ℂ) : Prop :=
> ∀ j, Complex.normSq (c j) = 0 ∨ Complex.normSq (c j) = 1
> def OnDice (passes : Fin n → Prop) (b c : Fin n → ℂ) : Prop :=
> ∀ j, c j ≠ 0 → passes j ∧ b j ≠ 0
> def Roll (passes : Fin n → Prop) (b c : Fin n → ℂ) : Prop :=
> SharesSumOne c ∧ WholeShares c ∧ OnDice passes b c
> def FaceCondition (passes : Fin n → Prop) (q : Fin n → ℝ) (b : Fin n → ℂ) : Prop :=
> ∀ j, passes j → b j ≠ 0 → q j = wtotal q b
> theorem dice_does_not_imply_keeps :
> ¬ ∀ (passes : Fin 2 → Prop) (b : Fin 2 → ℂ), SharesSumOne b →
> ∀ c, Roll passes b c → wtotal ![0, 1] c = wtotal ![0, 1] b := by

**E88.** OC ten lines 6, COL-14, X-10, X-11 and X-13, as CL E124 to E127 quote them. [OBJECT FILE, as CL quotes it]. Both.
> 6. **Keeps every conserved total** (A3 on each outcome): wtotal q c = wtotal q b, wtotal q b = Σ_j q_j|b_j|²; ⟺ ∀ j, passes(j) ∧ b_j ≠ 0 ⇒ q_j = wtotal q b.
> **COL-14. It keeps every conserved total** (C4). ... State: **DEFINED**, on `Roll`, retired (RC-6): "to be restated on the author's model once the collapse is fully defined".
> | X-10 | The conserved totals (list) | held by A3, `A3_AND_P0_v0.6.md`, A3's row (a pointer; ...) | A3: the complete energy count, momentum at every moment, charge, the signed baryon count (...) | COL-14 |
> | X-11 | How each conserved total is read on a space, COUNT-FORM (function) | NOT FIXED | "For each internal space, derive from the Geometry the comparison basis, each mode's reading and its orientation, and show that the collapse's form is diagonal there" (TOTALS-KEPT Appendix D); the observed conservations constrain it | C4's level-2 lines |
> | X-13 | The face condition on the faces the Geometry gives (relation) | FIXED, by A3 | `face_condition_of_conservation`; ... | C4 |

**E89.** REF line 1433; lines 1695 to 1703 (COL-022); lines 1727 to 1729 (COL-024). [AN ASSISTANT'S DOCUMENT]. Both.
> 9. Conservation, on A3: wtotal q c = wtotal q b, wtotal q b = Σ_j q_j|b_j|²; equivalently ∀ j, passes(j) ∧ b_j ≠ 0 ⇒ q_j = wtotal q b (OC l.26; COL-14, l.258).
> ### COL-022: how each conserved total is read on a space
> - What: the reading of each conserved total on a space, wtotal q b = Σ_j q_j|b_j|² (OC COL-15, l.260); in OC's words "How each conserved total is read on a space, COUNT-FORM (function)".
> - State: NOT FIXED
> - Would be fixed by: No file names an observation that would fix it. ...
> - The files say: OC l.478, X-11: "NOT FIXED". OC l.260, COL-15: "Lean reads content as each conserved modal total wtotal q b = Σ_j q_j|b_j|² (COUNT-FORM)" and "Label: HINT; COUNT-FORM UNTRACED." and "State: **PROSE ONLY** (the word)."
> - State: GIVEN BY THE MATHEMATICS
> - Value: ∀ j, passes(j) ∧ b_j ≠ 0 ⇒ q_j = wtotal q b, with wtotal q b = Σ_j q_j|b_j|² (OC l.26, l.258).
> - Derived in: OC COL-14 (l.258), Theorem 1: Lean `face_condition_of_conservation` (CFO\ConservationAxiom.lean:80), from `Conservation` (A3, the author's AXIOM, msg_963, msg_966) and `RollsOccurAt` at the input b ...

**E90.** CM lines 401 and 403, N22f and N22g. [AN ASSISTANT'S DOCUMENT]. Prose.
> **N22f (NOT FIXED).** (1) The setting of N22a to N22e is `Roll`, of which OC says: "Retired as physics (RC-6: "the textbook projection collapse, which the author's model rules out")"; ...
> **N22g (NOT STATED ON FILE).** On the 16, the readings q_j of energy, momentum, charge and the signed baryon number on the modes of E × G/H. No file of this premise gives them; the Geometry's files name the electric winding n of a harmonic of G/H (GEO S2, DIFFERENCE (5)), not the four readings.

**E91.** msg_918, 30 November 2026, lines 1 and 3. Line 1 is the archive's head, with the session's line he quotes; line 3 is [HIS MESSAGE]. Prose.
> ... Quoting my line on DECAY-C's counter-model ("If the counter-example holds, your Geometry doesn't yet force charge to be conserved in every decay. The missing piece is what makes each piece of charge carry through.") and answering:
> It has to be conserved because the probabilities of where it goes add up to one, and there's no possible way for it _not_ do be conserved.

**E92.** msg_666, 26 November 2026, lines 3 and 4; msg_667, 26 November 2026, lines 1 and 3. [HIS MESSAGE]; msg_667 line 1 is the archive's head, giving the question his "1. yes" answers. Prose.
> We also need these docs.
> One doc showing how the geometry obeys the contratins from baryon numbers
> ... answering the four questions on the baryon-number document (1. may the document anchor on baryon number conservation, as an observation the geometry must obey, with a try at deriving it from the geometry in an appendix; ...
> 1. yes

**E93.** OBS lines 51 and 52, rows O-018 and O-019. [AN ASSISTANT'S DOCUMENT]. Both.
> | O-018 | OC-1 (OBS:145), AN-8 | "The census roster: 41 reported whole charges Q = q/e, all integers, 0 alarms; AMS lithium." | 41; 0 alarms. Census edition 5 charge labels over 1196 rows: 939 "IMPORT", 247 "OBSERVED via daughters, on charge conservation (named premise)", 9 "OBSERVED", 1 "NOT-GIVEN" (CEN-0159 f_0(2330)) | census edition 5 (PDG 2026 database) | LISTED ONLY: CEN | THROUGH A MODEL
> | O-019 | OC-2, OC-3, OC-4 (OBS:146-148) | "Reported charges, charge balances, signed flavour transfers and daughter tracks on covered events"; "No observed reaction or decay has changed the total baryon count (BN-P05, msg_667)." | no number on file | census; PDG decay-mode nodes `UNI-53\pd\pdg_decay_modes.csv` | LISTED ONLY | THROUGH A MODEL: "Tracks and charges direct; identifications I1."; "Direct counts; signed B is IMPORT." |

**E94.** SRO lines 324, 330, 355 to 358 (anchor items 1 and 3; label rows 14, 15, 16a, 16b). [AN ASSISTANT'S DOCUMENT], a reading at source, checked. Both.
> 1. **Energy and momentum, kept in the single Compton event (OBSERVED; [Fix C13] time and angle carried at different strengths: in time per event, in angle as the excess).** In single photon-electron scattering events, the recoil electron and the scattered quantum appear together and in the directions that energy and momentum kept in that one event fix:
> 3. **Charge (OBSERVED bound, one channel).** [Fix C12] No signal found; 90% C.L. upper limit of 379 signal events; mean lifetime for e → γν above 6.6×10²⁸ yr (90% C.L.) (S8).
> | 14 | Each of 89 events: electron and photon within ±1.5×10⁻⁸ s; s.d. 5.5×10⁻⁹ s; mean offset −5.0×10⁻⁹ s | OBSERVED | S7 pp. 24, 27-28 |
> | 15 | e → γν: mean lifetime > 6.6×10²⁸ yr (90% C.L.) | OBSERVED (bound); IMPORT where the Monte Carlo efficiency 0.264, the quenching model and the statistical construction enter | S8 |
> | 16a | [Fix C13] The conserved totals energy and momentum kept in each single Compton event, per event in time: observed for each of 89 measured events, ±1.5×10⁻⁸ s (S7, with C11) | OBSERVED | S7 |

(Row 16b gives the angle as "OBSERVED as the excess (S4, S6a, S6c)"; line 336 onward: "Totals other than energy, momentum and electric charge (baryon number, lepton number) are not tested by these sources. Charge is anchored here for one channel (e → γν) only.")

**E95.** The site pages 9.4 lines 335 and 336 and 9.6 lines 343 and 345, as CL E130 and E132 quote them. [AN ASSISTANT'S DOCUMENT; site pages that name no writer, as CL quotes them]. Both.
> Impose conservation on every supported history separately. In one observer’s units, count energy, linear and angular momentum, charge and signed baryon number as required by the model. ... On corresponding complete accounts the requirement is
> Y(H⁺_λ, t) = Y(H⁻, t)   for every supported λ and every t.
> Apply the model’s conservation premises to the actual incoming wave, in one observer’s units, including every participant. Sum each additive reading over the pieces in each group, then over groups. That counts electric charge, signed baryon number and momentum exactly once. Energy also includes interactions between groups.
> E_in = Σ_i E_i + Σ_J, |J| ≥ 2 B_J

**E96.** OC COL-33, its passage on angular momentum, as CL E133 quotes it. [OBJECT FILE, as CL quotes it]. Both.
> on each branch Q′ = Q, Δ(S + L) = 0 (angular momentum, ALERT C-B ...). **The spin part stays a difference for the author, not settled here:** central result 11, "the spin part of angular momentum is not covered"; C1-2D, "conserving the complete local energy and full vector angular momentum at each event"; Δ(S + L) = 0 with CE's S adds a kept quantity beyond A3's list, ...

**E97.** MEM-1 lines 13 and 15. [AN ASSISTANT'S DOCUMENT]. Prose.
> - Conservation laws are the premise (energy and momentum: the gravity paper's two laws; charge and the others: OBSERVED anchors). Never ask a run to derive a conservation law from the collapse, or "nothing is lost" from granularity or routes.
> - Still usable and provable: every conserved total is the same before and after in every outcome; the collapse acts as finely as granularity allows (2.2), at all times (2.3), choosing only among granularity's options.

---

## 7. Conservation as an axiom: what can and cannot be proved, and what is derived from it

**E98.** msg_956, 1 December 2026, `msg_956_2026-12-01_collapse_obeying_conservation_is_unprovable_axiom.txt`, lines 3, 4 and 6. Line 3 is his quotation of the session's line; lines 4 and 6 are [HIS MESSAGE]. Prose.
> "probably also end up deriving part of conservation laws"
> To clarify, my belief that we'd derive them is because we'd show that there is no mechanism for energy to be gained  or lost.
> That said, I supppose collapse good break conservation laws because it decides where the matter goes. So, I think we can actually prove that "It's impossible to prove that collapse must to obey conservation laws. This statement is unprovable, and needs to be made an axiom"

**E99.** msg_955, 1 December 2026, lines 3 to 5 and 7. Line 3 is the session's question, which he quotes; lines 4, 5 and 7 are [HIS MESSAGE]. Prose.
> One question for you. Is "the collapse moves content and never removes it" part of registry entry 2.1 ("the collapse itself", just is)? If yes, "nothing is lost" stops there, and no card should ever try to derive it again.
> yes. We can just say that conservation laws require this. Isn't that a simple proof?
> Conservation laws require collapse to moves content and never removes it. --> Collapse obeys conservation.
> We might want to put a note saying "How collapse works is out of scope of this document". Personally, I think this (explaining collapse) is where mysticism enters into the picture. At the very least, it's not something we can or should attempt to solve as we build these papers.

**E100.** msg_963, 1 December 2026, lines 3 and 4. [HIS MESSAGE]. Prose.
> Let's put a list of laws (such as F=MA) and conservation laws that we are using under axioms in the premise document.
> If conservation laws are an AXIOM, then we can prove the premise that collapse keeps everything by using the AXIOM of conservation laws. This is how I'd like to structure it.

**E101.** msg_966, 1 December 2026, line 3. [HIS MESSAGE]. Prose.
> Agreed on the axioms.

**E102.** msg_935, 30 November 2026, as CL E18 quotes it. [HIS MESSAGE, as CL quotes it]. Prose.
> Let's define what the collapse is. A particle takes all possible paths. I think when we work out what actually happens, and how granularity elliminated options, then we'll show that it follows that nothing can possibly be lost.

**E103.** msg_722, 28 November 2026, lines 1 (its head, in part), 4 and 5. Lines 4 and 5 are [HIS MESSAGE]. Prose.
> ... 2: do energy and momentum conservation enter particle events from the gravity paper's premises, or as observations used as anchors; ...
> 2.  I expect the premises,
> But, we should derive it directly from granularity, collapse and geometry. I'll sketch out the proof for you if you'd like.

**E104.** msg_737, 28 November 2026, line 3, its second sentence. [HIS MESSAGE]. Prose.
> We can also reference the derivations of the conservation laws directly from the geometry.

**E105.** msg_64, 13 November 2026, lines 1 and 3. Line 1 is the session's question; line 3 is [HIS MESSAGE]. Prose.
> May the run be anchored on the conservation of energy? I recommend yes, with the anchor named beside every result that uses it.
> yes to both.

**E106.** msg_126, 16 November 2026, line 1. [HIS MESSAGE]. Prose.
> 1. Yes, conservation of mass energy laws are ok.

**E107.** msg_609, 25 November 2026, line 6, its second and third sentences. [HIS MESSAGE]. Prose.
> I'm pretty sure it does, and we can just ask Codex to do the proof. The reason is that EVERYTHING in the paper needs to be directly derived from conservation laws. It's the only way we can make sure we don't smuggle in an error.

**E108.** msg_612, 25 November 2026, line 3, its last two sentences. [HIS MESSAGE]. Prose.
> WHat I can say is that we don't get to choose. Conservation of mass energy will tell us what is true.

**E109.** msg_704, 27 November 2026, lines 4 and 8. [HIS MESSAGE]. Prose.
> These are decisions we don't get to make.
> Conservation mass energy has already given us the answer

**E110.** msg_710, 27 November 2026, line 4. [HIS MESSAGE]. Prose.
> It seems like we can add these primises and derive them with conservation laws

**E111.** msg_728, 28 November 2026, line 3, its second and third sentences. [HIS MESSAGE]. Prose.
> We need to make sure every obligation can be proved to follow directly from conservation laws. If the obligation does not follow from conservation laws, then we can add it to a list of "Obligations that we are not required to follow".

**E112.** msg_1504, 7 December 2026, line 5. [HIS MESSAGE]. Prose.
> I think it's a widening of the conservation axiom, but we'll see what the math says. I wonder if we can use it to prove the grain being frame of reference dependend? I think there should be a conservation AXIOM to support each new GR article in this section Part IV: The three objects: Geometry, Granularity and Collapse. This is a gut feeling because it seems to be a pattern. If so, we can tie in the new GR objects with conservation laws which would be very elegant. I'd like to try to do this.

**E113.** msg_1508, 7 December 2026, line 7, answering "(4) is my restatement of his conservation pattern for Part IV right" (the archive's head, line 1). [HIS MESSAGE]. Prose.
> 4. My answer is the same as (3). It can be summarize as "I think so".

**E114.** msg_1456 and msg_1457, 6 December 2026, line 4 of each; SRO line 5. [HIS MESSAGE]; SRO [AN ASSISTANT'S DOCUMENT]. Prose.
> let me know if you see a path, but collapse is very strange to me. We can try to keep deriving, but I think we're pretty close to fixing it observations and saying "it just is". Can you see any anchors to for this derivation? I don't. the roll happens at the wave that collapses
> agreed. anchor it on the 1925 experiments, read at source
> **Premise anchored.** Register row R692, ROLLS-OCCUR; Collapse list question 4 (`library/COLLAPSE_LIST_FOR_THE_AUTHOR.md`): "When a wave collapses, a roll the dice allow occurs at that very wave (the input that collapses), and the conservation axiom A3 is read roll by roll there, never over every possible input at once." Operative content: the conserved totals are kept in each single event, not only on average over many events.

**E115.** RL-847, RL-853 and RL-855, 12 November 2026, as MEM-6 lines 25, 27 and 28 quote them. [HIS MESSAGE, as MEM-6 quotes it]. Prose.
> "Here is my general idea about laws. I think a law can be seen as. We have figured out a relationsihp, but we can't explain why. So, we'll just create a law. In our physics, I don't think it's like that. We've explained everything as a result of geometry, granularity and collapse. We have anchors, and conservation laws, but I don't think we have much else."
> "But, there is a rule that says these are anchored from observation which means they're OK to use."
> "yes, but we might be able to anchor physics to conservation laws of all frames of reference are valid. The Agent should ask me before it does the latter."

**E116.** msg_2139, 18 December 2026, `msg_2139_2026-12-18_a_list_of_allowed_textbook_physics_start_with_f_dot_dr_and_conservation_laws.md`, lines 3 to 13. [HIS MESSAGE]. Prose. (Line 1, the archive's head: his answer to "(A) keep that form as the statement of the claim, or (B) state the claim through work along paths (f dot dr)".)
> I think the solution is to provide a list of allowed textbook physics. This is physics that doesn't disagree with our work. A good example is
> - conservation laws,
> - newtonian mechanics (except for r=0).
> We might need to split the textbook physics into two groups
> what is allowable and does not contradict our physics.
> what is not allowed
> I think we should keep all textbook physics in the "not allowed" and then we can make individual exceptions
> we can start with  through work along paths (f dot dr) and all conservation laws.

**E117.** msg_2140, 18 December 2026, lines 3 and 4. Line 3 is the lead's sentence, which he quotes; line 4 is [HIS MESSAGE]. Prose.
> On every closed surface of equal clock rate, the mean holding force times the surface's area is 4πG times the energy inside.
> Right away, I can tell you that this is not good. I think we should go over the proof chain ourselves. we don't need clock rates and general relativity for gravity. We don't need 4πG  either.

**E118.** msg_2163, 18 December 2026, line 3. [HIS MESSAGE]. Prose.
> "laws" is another word that is a red flag and a trip wire. Law, or "laws" means "we don't understand something. So, we said it's a law. Essentially, it's a signal that there is a gap in our knowledge.

**E119.** CFO `ConservationAxiom.lean`, lines 41 to 44 and 50 to 51 (module text). [LEAN]. Prose.
> **The axiom is needed.** HAPPENS, WHOLE-OPTIONS and the dice clause do not give keeping on every
> roll (COLLAPSE-AXIOM, `dice_does_not_imply_keeps`), so they do not give the face condition. On
> whole inputs keeping needs no axiom (`dice_keeps_on_whole`); the axiom carries the inputs that
> occupy several faces.
> No Lean `axiom` declaration is used. The conservation axiom enters as a stated hypothesis, so
> `#print axioms` stays at propext, Classical.choice and Quot.sound.

**E120.** GRP line 5, its last two sentences. [AN ASSISTANT'S DOCUMENT]. Prose.
> The mathematics below is load bearing. The prose only explains it. Where this file says "not yet shown", that is the state of the proofs, not a doubt about the idea: do not fill the gap with a standard result, and do not claim it either.

**E121.** What is derived from A3 on file, by place, one line each (each touches general relativity's side; none is examined here). [REGISTER] and [AN ASSISTANT'S DOCUMENT]. Both.
- PR line 277, central result 12: "12. **The clock step follows from the conservation laws** (v0.6)." (Lean `clockStep_from_conservation`, `Proofs/General/Clock.lean`, PR line 283.)
- GRP lines 90 and 91: "- The clock step, C²∇f = f·w, from A3.1 and A3.2 (`clockStep_from_conservation`, General/Clock.lean)." and "- The bridge between any places P and Q: Γ = exp(−W/C²), with W the integral of f · dr between them, is the ratio of the clock rates and of the amounts read, and the factor of the rulers along the relative motion (`bridge_between_two_places`, General/Scale.lean)." (GRP line 92 holds a Lean path with a word this work does not use.)
- PR line 148, G3: "**G3. Gravity is conservation acting on clocks and rulers.** Gravity acts on light only through clocks and rulers."
- PR line 290, central result 13, its mathematics with "f·m = 𝓜 at P and at Q (A3.3)".
- PR line 2, the note of 7 December 2026: "κ_P(Q) of CB-1 is Q's clock rate in P's own law, written with the amount P reads (m_P = 𝓜/f_P, A3.3)".
- PR line 359: "- **What the conservation axiom adds:** the premises other than conservation do not force the count to close (`HiddenStaticConstant/Basic.lean`, `countCloses_not_forced`). The conservation axiom (A3) does, and then the power is 1 (`HiddenStaticConstant/CountPower.lean`, `countCloses_power_iff`, `update_power_forces_one`)."
- CFO `ConservationAxiom.lean` (E86) and PR C4 and central result 6 (E85): the collapse keeps every conserved total, from A3.

**E122.** His words that a result comes from conservation, by place, one line each. [HIS MESSAGE]. Prose.
- msg_1810, 9 December 2026, line 4: "Agreed. Let's ask an agent to derive curvature from conservation laws."
- msg_1669, 8 December 2026, line 4: "Our conservation laws answer that question for us,"
- msg_1840, 10 December 2026, line 4: "I feel like we need to show this in a minimum proof chain that says "Conservation laws and relativity require a discontinuous universe"."
- msg_631, 25 November 2026, line 3: "A. Also, this premise is a direct consequence of conservation laws. We've already proved this."

**E123.** msg_1467, 6 December 2026, as MEM-7 line 22 quotes it. [HIS MESSAGE, as MEM-7 quotes it]. Prose.
> "I really feel like we just need to see, and accept what the observations are. These observations are anchors, and constraints on the physics and math."

---

## 8. What the whole is that the totals belong to

**E124.** The words for the whole in A3F: item 1 (E17), "the set of every entry of the arrangement: the rest energy of each of the N bodies"; item 4 (E45), "for N bodies". [REGISTER]. Prose. A3F does not use the words "closed system", "closed surface" or "observable universe".

**E125.** msg_1692 (E7): "the total amount of energy of a closed system, every kind added in once, does not change; energy cannot be created or destroyed." [HIS MESSAGE]. Prose.

**E126.** GEM `Proofs\HiddenStaticConstant\Basic.lean` lines 44 and 45 (E22: "the count `M` (𝓜_enc) inside the closed surface, in A's units"); GEM `Proofs\General\Source.lean` lines 40 to 42. [LEAN]. Prose.
> instance with one share equal to `1`), and every `C`. No body, number of bodies, place, region or
> form of energy is named. The pieces are any parts: for the documents, the insides of closed
> surfaces that divide a region.

**E127.** REF lines 1706 to 1718, COL-023. [AN ASSISTANT'S DOCUMENT]. Prose.
> ### COL-023: the scope of a face
> - What: whether a face of the collapse is one space or the whole closed system; in OC's words "The scope of a face: one space or the whole closed system (choice)".
> - State: SET BY A PREMISE
> - State before: NOT FIXED
> - Value: the totals are kept for the whole closed system, every kind added in once.
> - Premise: the author's wording of 9 December 2026 (msg_1692, msg_1693): "the total amount of energy of a closed system, every kind added in once, does not change; energy cannot be created or destroyed."
> - Settled for now: accepted by the author on 18 December 2026 (msg_2170), on the lead's suggestion. That wording is taken as the answer to the question of the scope: each internal space on its own, or the whole closed system. It does not name the internal spaces: this is the lead's reading of it, for him to correct.
> - The files say: OC l.479, X-12: "NOT FIXED". OC l.577: "Must settle whether A3 applies per space or to the closed system, and each space's kept reading. Rests on it: C4's level-2 lines, result 10, the per-space keeping."

**E128.** OC X-12, as CL E127 quotes it. [OBJECT FILE, as CL quotes it]. Both.
> | X-12 | The scope of a face: one space or the whole closed system (choice) | NOT FIXED | the per-space reading contradicts "the observation that a parent at rest decays into daughters that move apart" (...) | ... |

**E129.** msg_2170, 18 December 2026, line 3. [HIS MESSAGE]. Prose.
> I think we've done a good job for the fixing. For now, I'll accept you suggestions for open questions so we can close it out and continue.

**E130.** msg_932, 30 November 2026, lines 1 (the session's question, in the archive's head), 3 and 5. [HIS MESSAGE] for lines 3 and 5. Prose.
> ... answering "Does your "the remaining particles" mean that every piece of the parent remains? If yes, it becomes your premise, and conservation rests on your words alone." ...
> Yes. Essentially, imagine a world with only one particle. After the decay, all standing waves/energy needs to be part of a valid particle. In thoery, it could decay into more then two particles, but all the energy needs to be part of a valid particle.
> Now, in the real world, other particles exist, but it's extremely unlikely that you would have both decay and fusion or two particles decaying and the remains forming a 3rd particle in one clock cycle. Even if we did, the same idea would apply.

**E131.** msg_801's paste (E72): "where $T$ is tied to the closed system's zero-momentum frame (matching far observer A)". Another AI's text, pasted by him.

**E132.** GRP line 94, its first sentence in part. [AN ASSISTANT'S DOCUMENT]. Prose.
> In every computation: name the observer of every amount; convert by the clock rate (and by γ for an observer in motion) whenever an amount read by one observer is used by another; work in the general case (N bodies of arbitrary shape, N places, N clocks, no approximation); take no mathematics of general relativity as a premise.

**E133.** OC ten lines 7 and REF line 1434 ("on a closed account"), as CL E49 and REF quote them. [OBJECT FILE, as CL quotes it]. Both.
> 7. **At once.** Y_A(X^h, T_h) − Y_A(X^{h−1}, T_{h−1}) = 0 on a closed account: a jump d is met by −d at the same T, wherever the other participant is.

**E134.** The observable universe, where the files read name it: PR line 177, C2 ("**C2. The collapse makes everything in the observable universe dependent.**"), and the site pages as CL lines 262 to 267 quote them (for example 9.6: "Scope of Collapse. Each collapse applies to the entire observable universe within the causal boundary for all time, from −∞ to +∞. A single outcome specifies a whole history."). [REGISTER]; [AN ASSISTANT'S DOCUMENT, site pages as CL quotes them]. Prose. These are said of the collapse. No file read here says that the totals of A3 belong to the observable universe.

---

## 9. The comparison side: general relativity's version and P0 (place and one line each)

**E135.** A3F line 16, "**General relativity's version (comparison side, IMPORT).**", and lines 18 to 22, "**Where general relativity's version falls short, item by item:**" (against 1 to against 4). [REGISTER]. Both. Not examined here.

**E136.** A3F lines 24 to 36: "## Top-level premise (proved)" and "**P0. General relativity's version of the conservation laws is incorrect.**", with its Lean. [REGISTER]. Both. Not examined here.

**E137.** PR lines 87 to 97 (P0, held there too, as A3F line 1 says), lines 243 to 245 (central result 4: "**Einstein's equations use an incomplete definition of conservation and do not agree with the complete conservation laws as properly stated.**"), and lines 325 to 406 ("## General relativity and the conservation laws: one constant where a function belongs (msg_973)"). [REGISTER]. Both. Not examined here.

**E138.** msg_976, 1 December 2026, line 3, its second and third sentences. [HIS MESSAGE]. Prose.
> Then, we'll put a top level premise that "GR's version of conservation laws is incorrect". I think this is the best way to prevent drift.

**E139.** msg_975, 1 December 2026, line 8, its third sentence. [HIS MESSAGE]. Prose.
> If you recall, when we did the previous proof, GR obeys conservation laws as GR defines them, but GR's definition is wrong.

**E140.** msg_1233, 3 December 2026, line 6. [HIS MESSAGE]. Prose.
> I prefer: "Einstein's equations use an incomplete definition of conservation and do not agree with a complete Conservation laws as properly stated"

**E141.** msg_1246, 3 December 2026, line 8 (lines 14 and 16 hold a word this work does not use). [HIS MESSAGE]. Prose.
> Eisnseins conservation law only applies in certain situations. Some are "all frames of reference are at rest", the integral of f dot dr has to be zero between all objects in the frame of reference" and the case in doc 5 that violates conservation laws. I'm not sure how to explain that one. You'll have to help me.

**E142.** msg_1121, 3 December 2026, line 10 (line 6 holds a word this work does not use). [HIS MESSAGE]. Prose.
> Step #1: Prove that Einstein used the wrong conservation law. Did we do this?

**E143.** msg_1151, 3 December 2026, line 8. [HIS MESSAGE]. Prose.
> We need to show that the amount of energy is not consistent anywhere. It's only consistent if there is no f dot dr between ALL parts of the system, which is basically just a point. It's an extremely isolated place where it works.

**E144.** msg_819, 29 November 2026, lines 3 and 4 (line 3 is the session's line he quotes). [HIS MESSAGE]. Prose.
> conservation alone does not give Einstein's equations, and Lean has a counterexample.
> The counter example is probably the proof that we need.

**E145.** GRP sections 1 to 3b (lines 7 to 77), Einstein's definition and its circumstances, by place. [AN ASSISTANT'S DOCUMENT]. One line, line 48: "- Never use ∇_μ T^μν = 0 as a proof that energy is conserved, and never write that an arrangement "conserves energy because its divergence is zero"."

**E146.** Messages whose names speak of conservation and whose words speak of general relativity, of its derivation or of pages about it, one line each. [HIS MESSAGE]. Prose.
- msg_118, 16 November 2026, line 3: "So is #1. For #1 we need to explain that it's the wave function (probably) m3,1 that causes GR that must obey conservation laws."
- msg_376, 22 November 2026, line 3: "Let's focus on the important part. Conservation laws require GR to create red shifting as the particle falls inside the event horizon."
- msg_490, 23 November 2026, line 3: "Can you work with codex to reconcile this with our conservation of mass energy derivation."
- msg_506, 23 November 2026, line 3: "go. Also, how does the speed of the curvature approach compare to the conservation laws approach?"
- msg_517 and msg_518, 24 November 2026, line 3: "what about curvature vs conservation mass-energy" (msg_518 ends with "?").
- msg_521, 24 November 2026, line 3: "I meant to ask, will that approach speed up our conservation based calculation?"
- msg_527, 24 November 2026, line 3: "B" (Codex to write "a complete derivation from conservation in the 17 parts of Section 2", the archive's head).
- msg_568, 24 November 2026, line 3: "What does our conservation mass energy formulas predict? Can you update the table?"
- msg_573, 24 November 2026, line 7: "Predicted Redshift (Conservation Mass-Energy)".
- msg_604, 25 November 2026, line 3: "Please continue. I think we need to do our conservation based derivation of this if it's not done yet and we should do it pretty quickly."
- msg_608, 25 November 2026, lines 3 and 4: "1. Yes - but make sure this is in agreement with conservation laws." and "2. Yeah, just dervive it from conservation laws."
- msg_613, 25 November 2026, line 4: "What does conservation mass energy say?"
- msg_617, 25 November 2026, line 4: "Can you explain? As before, what do conservation laws, our existing premisies and the math say?"
- msg_625, 25 November 2026, line 3: "yes (as long as this is what conservation laws and the math say)".
- msg_627, 25 November 2026, line 5: "As a further point, the conservation of energy derivation doesn't have a singularity at L."
- msg_628, 25 November 2026, line 11: "Any inherited edges must exist in the conservation derived formulas."
- msg_640, 25 November 2026, line 8: "4. Conservation of mass energy derivation of GR".
- msg_983, 1 December 2026, line 3: "Can we prove this from conservation laws?" (on "Special relativity at one place gives the ruler 1/f").
- msg_985, 1 December 2026, line 3: "go."
- msg_1018, 1 December 2026, line 3: "Sure." (to the title "Reconciling the Schwarzschild Solution with Conservation of Energy", the session's, line 1).
- msg_1258, 4 December 2026, line 5: "I think we're going to reframe is as a project where we used conservation laws to speed up GR calculations and the nicely calculation is a test case." (Lines 13, 19, 22 and 36 hold a word this work does not use.)
- msg_1289, 4 December 2026, line 7: "to https://github.com/ChrisBergstromBeamish/general-relativity/GR-conservation-law-definition".
- msg_1678, 9 December 2026, line 5: "Our goal here is to state the requirements of a theory of general relativity as simply as possible, and sketch out the requirments for a theory of relatvity derived from conservation laws."
- msg_1841, 10 December 2026, line 4: "Let's change the name of this page to "Causal Boundary Calculation using conservation laws"".
- msg_1951, 13 December 2026, line 3: "Our definition of conservation is ___ and Einstein used ____."
- msg_1954, 13 December 2026, line 3: "We can ask it to prove that GR obeys the conservation laws as phrased."
- msg_1960, 13 December 2026, line 11: "I think the Conservation Bridge Companion is a good way of explaining the differences."
- msg_2009, 15 December 2026, line 20: "3. Edit this page so we explain that we can conservation laws can decided for us, and  Schwarzschild's solution violates conservation laws."

---

## 10. Items 1 to 5 (and the row), clause by clause: whose words stand behind each clause

"His words" names a message of B whose words say the clause or say what it rests on; "only an assistant's document" means no message read here says it. A document is not a source. The clauses are copied without their bold marks.

**The row (E1).**
- "The conservation laws, defined in the note under this table": his words msg_976 (E5: "we'll define conservation laws properly"), msg_966 (E101), msg_963 (E100).
- "the complete count": the completeness, his words msg_826 (E23: "all sources of potential energy"); the word "count": only an assistant's document (he asked to stop using it, msg_1151, E11).
- "read by each frame and converted to one frame's units": msg_824 (E44, "probably yes" to D8, which is the conversion with "that frame's own clock factor f"); msg_1848 (E36) on each calculation's frame. The conversion's form: only an assistant's document.
- "the same at every place": msg_824 (E44, as above); msg_1686 (E8, "yes" to a page split whose "Premise (A3)" is the session's wording). His own plain statement in msg_1150 (E6) replaced the session's "the same at every place" with "doen't change".
- "and every moment": msg_1150 (E6), msg_1692 (E7).
- "momentum at every moment": msg_296 (E59), msg_246 (E60), msg_1095 (E55); "at every moment": the paste of msg_801 (E72, another AI's text).
- "charge and the signed baryon count": charge, msg_918 (E91); baryon number, msg_666 and msg_667 (E92); "signed": only an assistant's document (OBS O-019: "signed B is IMPORT").

**Item 1 (E17).**
- "Every energy is counted": msg_1692 (E7, "every kind added in once"); msg_826 (E23).
- "the rest energy, the energy of motion": named kinds, only an assistant's document (E22 lists them); msg_1775 (E28) names potential and kinetic energy in one example.
- "and every potential energy": msg_826 (E23); msg_129 line 7 (E24); RL-531 (E27, as MEM-2 quotes it).
- "the binding of a bound arrangement included": only an assistant's document (E20, E22: "the binding energy of a bound arrangement included").
- "Each is counted once, as one entry": msg_1692 (E7, "every kind added in once").
- "Mathematics: 𝓜 = (1/C²)·Σ_{e ∈ 𝓔} E_e": only an assistant's document (E19); "mass equivalent" in msg_826 (E23) is his word for dividing by C².
- "the rest energy of each of the N bodies": "N bodies", msg_1192 (E58).
- "(its entry negative)": only an assistant's document (E20, E22).
- "E_e is its value in A's units (item 2)": only an assistant's document.
- "no entry is given a place": msg_1214 (E25, "we don't know how the universe encodes the rest energy"); msg_811 (E26, "the math holds with any value of k or f(k)").

**Item 2 (E30).**
- "Each frame reads energies in its own units": msg_1848 (E36, "Every calculation is from the frame of reference it's made in."); msg_607 (E37).
- "An energy E that the observer on a platform at the place x reads ... comes to f(T, x)·E in the units of the observer A at infinite distance": cited by A3F to "the gravity paper's statement 1" (not read); his "probably yes" to D8, msg_824 (E44). The formula: only an assistant's document (E32, Lean D3, radial and without a moment).
- "at the moment T": only an assistant's document.
- "where f(T, x) is the clock rate there at that moment": only an assistant's document.

**Item 3 (E40).**
- "The amount of energy that the law of gravity of each observer on a platform holds, converted to A's units, is the same amount at every place": msg_824 (E44); msg_1686 (E8, his "yes" to the session's "Premise (A3): each observer's law holds the amount as that observer reads it").
- "and at every moment": msg_1150 (E6), msg_1692 (E7), for the amount; for the amount that each observer's Λ holds, only an assistant's document.
- "f(T, x)·m(T, x) = 𝓜 at every moment T and every place x": only an assistant's document (E42).
- "where m(T, x) is the amount that the law of gravity of the observer on a platform at x holds at T (the acceleration that holds that observer is what that observer's law gives with m(T, x); no form of the law is assumed)": only an assistant's document (E42, `LawOfGravityOn`).
- "Where f ≠ 0 this is m(T, x) = 𝓜/f(T, x)": only an assistant's document (E42).

**Item 4 (E45, E47).**
- "Momentum, at every moment.": msg_296 (E59), msg_246 (E60), msg_1095 (E55, "We need to show how momentum is conserved.").
- "Changes are at once.": msg_434 (E61), msg_609 (E62), msg_610 (E63), msg_611 (E64), msg_718 (E65), msg_1206 (E66), msg_1480 (E67), msg_1515 (E68), msg_754 (E71), msg_1999 (E70).
- "At every moment, the forces taken at that moment add to zero": msg_1480 (E67, "Like forces, this happens instantaneously."); msg_1999 (E70, "why all forces (not just gravity) need to be instantaneous"). The formula Σ_i F_i(T) = 0: only an assistant's document (E48, E49).
- "for N bodies": msg_1192 (E58).
- "each force set by where the energy is at the same moment T": the paste of msg_801 (E72, another AI's text: "forces/counts evaluate at common $T$"); otherwise only an assistant's document (E49, `Premise6Law`).
- "with dp_i/dT = F_i (A4)": msg_963 (E100, "a list of laws (such as F=MA) ... under axioms"); msg_966 (E101). Its label IMPORT: only an assistant's document (E51).
- "Σ_i p_i(T) is then the same at every moment": only an assistant's document (E49).
- The MOMENTUM-1 sentence: only an assistant's document (E50); his hint behind it is msg_1095 (E55).
- "Linear and angular by one condition": only an assistant's document; his msg_1096 (E56) says "Both using the same logic.", and his msg_1435 (E57) says "This is for a collision of two particles."
- "What gives the condition is not yet understood.": only an assistant's document.
- "The author's aim (msg_1095): ...": his words, msg_1095 (E55), quoted.
- "Central result 11 states it with its hypotheses.": only an assistant's document.
- The note beside it (E47): its two quotations are his (msg_1435, msg_1192); its mathematics, only an assistant's document (MG).

**Item 5 (E84).**
- "Charge and the signed baryon count.": as the row's last clause.
- "The totals of the readings are kept in every collapse": msg_955 (E99, "Collapse obeys conservation."), msg_963 (E100, "prove the premise that collapse keeps everything by using the AXIOM of conservation laws"), msg_956 (E98). "The totals of the readings" (the form wtotal): only an assistant's document (E86, E89: "COUNT-FORM UNTRACED").
- "(C4; `collapse_keeps_of_conservation`)": only an assistant's document (E85, E86).

---

## 11. Quoted places that hold "law", "laws" or "count"

Each is quoted as it stands. "L" marks "law" or "laws", "C" marks "count" or its forms.
- A3F: E1 (row A3: L, C); E17 (item 1: C, and the Lean names `entries_count_once`, `potential_energy_counted_once`); E40 (item 3: L, and `LawOfGravityOn`); E45 (item 4: "(A4)", the row A4 being "The laws we use"); E47 (L: "no unreviewed law"); E84 (item 5: C). A3F lines 16 to 36 (E135, E136): L.
- RJ (E3): its "text" entries carry the same words as A3F.
- PR: E4 (L), E51 (L), E53 (L: "no law of mechanics"), E121 (L in central result 12's head; C in PR line 359), E137 (L).
- GRP: E41 (L), E82 (L: "Einstein's printed law").
- Lean: E20, E21, E22, E32, E42, E43, E126 (C, in names and text: `countRead`, `CountCloses`, "the count"); E42, E43 (L: `LawOfGravityOn`, `LawOfGravity`, "law of gravity"); E49 (L: "law of gravity", `Premise6Law`); E86 (L: "the conservation laws").
- His messages: E5, E8 (msg_1685), E9 (the paste: L), E12, E14, E24, E36, E37, E38, E44, E55, E60, E62, E63, E65, E66, E83, E98, E99, E100, E106, E107, E110, E111, E115, E116, E118, E122, E138, E139, E140, E141, E142, E146 (every line that holds "conservation laws" or "conservation law"); E6 and E11 (C: "the_count", "count"); E44 (C, in the archive's head); E64 (C, in the session's question he answers); E72 (C: "forces/counts", "count $B$", in the pasted text).
- Assistants' documents: E33 (C: "counts f·E", in the wording of v0.5 that REF quotes), E79 (C), E88 (C: "the complete energy count", "COUNT-FORM", "signed baryon count"), E89 (C: "COUNT-FORM"), E93 (C: "total baryon count", "Direct counts"), E95 (C: "count energy", "counts electric charge"), E97 (L).

---

## 12. Places where two entries say different things

Each pair side by side; nothing is decided here.

1. **What "conserved" is in his plain words, and the line he replaced.** E6, line 5 (the session's pseudo code): "the count is the same at every place" | E6, line 8 (his): "the amount of energy doen't change (we can't create or destroy energy)"; E7 (his): "the total amount of energy of a closed system, every kind added in once, does not change".
2. **Conservation and A3's item 3 as one premise or two.** A3F (E1, E40): one axiom whose third item is f·m = 𝓜 | E8 (the split he said "yes" to) and E9 (the page he pasted): "Conservation" (his words) and "Premise (A3): each observer's law holds the amount as that observer reads it" as two statements.
3. **The time in item 1.** A3F item 1 (E17) names no moment | GRP A3.1 (E18): "and the complete amount 𝓜 is the same at every moment"; MG (E29): "keeps the complete amount 𝓜 the same at every moment".
4. **The text of item 2.** A3F v0.7 (E30): "An energy E that the observer on a platform at the place x reads at the moment T comes to f(T, x)·E" | REF COL-011 quoting v0.5 (E33): "An energy E that the frame at a place reads counts f·E in the units of the far frame A, where f is the clock rate there" | GRP (E31): "An energy E read at a place comes to f · E in the units of A" | Lean `toA` (E32): `f r * E`, a function of a radius r with no moment.
5. **Observers in motion.** A3F item 3 (E40): observers on platforms only | GRP A3.3 (E41): "(for an observer in motion, 𝓜·γ/f: `moving_observer_reads`)".
6. **The text of item 4.** A3F v0.7 (E45): "At every moment, the forces taken at that moment add to zero: for N bodies, ..." | A3 item 4 v0.5 as OC quotes it (E76): "Momentum, at every moment. Changes are at once. The forces at one moment add to zero." | GRP A3.4 (E48): "Momentum is conserved at every moment, and every change acts at once."
7. **A3.5 "in full".** GRP line 81 (E15): "Axiom A3 of the axioms page, in full:" followed by A3.1 to A3.4 only | A3F (E84) and RJ (E3): item 5.
8. **"At once" as part of the axiom, or derived from conservation.** A3F item 4 (E45): "Changes are at once." stated in the axiom | his msg_609, msg_610, msg_718, msg_1206, msg_1999 (E62, E63, E65, E66, E70): at once to be proved, or proved, "with conservation laws" | MEM-4 (E79): "still a premise that conservation does not give" | C1-2D §1.3 as OC quotes it (E76): "Conservation is enforced by a checked complete balance, not used to assert that it uniquely requires instantaneous global collapse." | Codex's paste in msg_1695 (E81): "conservation alone does not imply them" | GRP (E82): Theorem B's main hypothesis "a HYPOTHESIS, never to be written as settled".
9. **Whose time T is.** A3F items 2 to 4: "the moment T", one T for every place | OC COL-10 (E76): "No equation names whose time T is across bodies between which a force acts" and CM N14b (E78): "NOT FIXED" | the session's question 3 and his yes, msg_611 (E64), and msg_1397 (E73): the time the free observers share | MEM-4's correction (E79): that reading "overstates msg_611" | msg_841 (E74): "all frames of reference share a global clock".
10. **Linear and angular by one condition.** A3F item 4 (E45): "Linear and angular by one condition" | A3F line 13 and MG (E47, E54): for N bodies the moment needs a second condition, S = 0, which for N ≥ 3 does not follow from the first | msg_1435 (E57): "This is for a collision of two particles. In nature, two particles often collide, which means this is OK." | msg_1192 (E58): "It should always by N bodies."
11. **Angular momentum in the list.** A3F row (E1): energy, momentum, charge, signed baryon number | the site page 9.4 (E95): "count energy, linear and angular momentum, charge and signed baryon number" | OC COL-33 (E96): "Δ(S + L) = 0 with CE's S adds a kept quantity beyond A3's list" | RL-531 (E27): "Angular momentum is something we accounted for." | MEM-3 (E80): "angular momentum appears only as a theorem to derive or a stub".
12. **Whether conservation is derived or an axiom.** msg_722, 28 November (E103): "we should derive it directly from granularity, collapse and geometry"; msg_737 (E104): "the derivations of the conservation laws directly from the geometry"; msg_935, 30 November (E102): "then we'll show that it follows that nothing can possibly be lost"; msg_918, 30 November (E91): charge "has to be conserved because the probabilities of where it goes add up to one" | msg_955, msg_956, msg_963, 1 December (E98 to E100): "This statement is unprovable, and needs to be made an axiom" | RL-853 (E115): "these are anchored from observation"; MEM-1 (E97): "charge and the others: OBSERVED anchors" | msg_1095, 2 December (E55): "So, we can derive momentum from what we already have." | msg_1504, 7 December (E112): "a widening of the conservation axiom".
13. **Charge kept because the odds add to one.** msg_918 (E91) | Lean `dice_does_not_imply_keeps` with its module text (E87, E119): "HAPPENS, WHOLE-OPTIONS and the dice clause do not give keeping on every roll".
14. **The scope of the whole.** REF COL-023 (E127): "SET BY A PREMISE", the whole closed system, accepted msg_2170 | OC X-12 (E128): "NOT FIXED" | A3F (E124): "the arrangement", "N bodies"; Lean Basic D1 (E126): "inside the closed surface".
15. **The sign of 𝓜.** A3F item 1 (E17): entries may be negative, no sign is stated for 𝓜 | Lean `Setting` (E22): `hM : 0 < M`.
16. **One symbol 𝓜, two Lean objects.** A3F items 1 and 3 use one 𝓜 | Lean: `completeAmount` (E19) and `Setting.M` (E22, used by `ConservedOn`, E42); a search of GEM (`git grep --no-index`) finds `completeAmount` in no file but `Proofs\General\Source.lean`, so no Lean statement read here joins the two.
17. **The words "law of gravity" in Lean.** `LawOfGravityOn` (E42): "No form of `Λ` is assumed" | `LawOfGravity`, D6 (E43): `g_hold r = G * m r / r²`.
18. **The word "count".** A3F (E1, E17, E84) and Lean names | msg_1151 (E11): "I think we need to stop using "count". It's too vauge." | MEM-5: Lean names "rename them in a later release" (msg_1160, as MEM-5 line 26 quotes it).

---

## 13. Places not quoted because of a word

Each holds one of the five words or phrases the brief bars from quotation:
- A3F line 11, the Lean path at the start of a parenthesis (cut with "..." in E45).
- GEM-X1, GEM-X2, GEM-X3: their paths (given only through these names); GEM-X2's module header; GEM `Proofs\ConservationGeneral.lean` lines 3, 11 and 12 (its imports).
- PR lines 6, 92, 153, 156, 159, 174, 248, 301, 364, 371, 374, 377, 381, 385, 393, 401 and 402 (Lean paths or sentences that hold the word).
- GRP lines 19, 38, 92, 107 and 116.
- msg_129, lines 4 and 6. msg_1121, line 6. msg_1206, line 9, its fourth sentence. msg_1246, lines 14 and 16. msg_1258, lines 13, 19, 22 and 36. msg_1706, lines 16 and 17 of his paste. msg_1233, line 8 (the session's note).
- SRO's quotations of Bohr, Kramers and Slater (S1) that hold the word; SRO line 377 (C6).
- MEM-4 line 14 (RL-586, its first sentence).
- OBS line 273 (O-065 to O-067's note).

---

## 14. What was not read

- The gravity paper (its "statement 1", which A3F item 2 cites; its Sections 2 and 4, which the row A3 cites as its source) and "the census".
- Document 5, "Conservation Requires That Changes Are Instantaneous" (cited by A3F item 4 and PR central result 5), its stub "at-once", and its Lean `General/AtOnce.lean` (named in GRP).
- `docs\momentum\reviews\CHECK-MOM.md` (cited by A3F line 13); MG was read in lines 1 to 187 only (sections 0 to 3.5 (a)); its sections 3.5 (b) onward and 4 to 10 were not read.
- `MATH_PASS_v0.1.md`, `SECONDARY_AXIOMS_v0.6.md`, the edition's `CHANGES.md` and `FOR_THE_AUTHOR.md`, `DECISIONS.md`.
- OC itself (quoted only through CL and REF); the site pages (only as CL quotes them); C1-2D and CE.
- In REF: only lines 1415 to 1439, 1558 to 1571, 1690 to 1731 and 1870 to 1894, and the lines a search for "conserv" found.
- In PR: only lines 1 to 70, 139 to 198, 228 to 307 and 315 to 407, and the lines a search for "A3" or "conserv" found.
- In GRP: read whole.
- In OBS: only the head (lines 1 to 30) and the rows and notes a search for energy, momentum, charge, baryon and conservation found.
- The readings of RAS: the list of 24 readings; the reading files were searched for "conserv" only.
- SRO: lines 1 to 48 and 322 to 383 read; its sections S2 to S8 in between only through their summary lines.
- Lean: in GEM, the files and lines named in E19 to E22, E32, E42, E43 and E49, and the uses of `LawOfGravityOn`, `toA`, `ConservedOn` and `completeAmount` that a search found; in CFO, `ConservationAxiom.lean` whole, `CollapseAxiom.lean` lines 285 to 469, `Momentum.lean` lines 1 to 62 and 150 to 495. No other Lean file was opened, and none was run.
- Archive B: the 75 files whose names hold "conserv" were read whole, and in addition msg_64, msg_666, msg_667, msg_754, msg_790, msg_801, msg_811, msg_826, msg_932, msg_947, msg_948, msg_966, msg_1095, msg_1096_to_1097, msg_1192, msg_1206, msg_1214, msg_1397, msg_1434_1436, msg_1456, msg_1457, msg_1458, msg_1479_1480, msg_1507, msg_1515, msg_1692_1693, msg_1719, msg_1999, msg_2069, msg_2140, msg_2163, msg_2170, msg_81 and msg_296. Not opened: msg_1255, msg_1160, msg_925, msg_1102, msg_1107, msg_1467 and the RL messages (quoted only as other files quote them). msg_837 ("keep conserving tokens") speaks of tokens, not of physics.
- The archive `GR-Dec 3\chris_words\`: not opened.

*Written by Claude (writer of the conservation ledger, 18 December 2026). Quotations are the files'; every number is copied as printed.*
