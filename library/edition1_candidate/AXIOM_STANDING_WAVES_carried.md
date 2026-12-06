**Carried into the candidate edition of 4 December 2026, as it is.** This is the text of `AXIOM_STANDING_WAVES_v0.5.md` (folder of the axioms), unchanged byte for byte below the line of dashes; its sha256 is in the edition's `MANIFEST.json`. The standing-wave axiom is part of the core (the author's "yes", msg_1047), and no change to it was asked for. Its own header still links the version 0.5 core and says "Until v0.5 is assembled, this file is the axiom's place"; those words are carried as they stand (the edition's `CHANGES.md` lists them).

---

Core: [PRINCIPLES_DRAFT_v0.5.md](PRINCIPLES_DRAFT_v0.5.md) (this axiom stands in its axiom table by its name, without a number: the author, msg_1107, item 3 of the one list at the stop) · Level 2: [SECONDARY_AXIOMS_v0.5.md](SECONDARY_AXIOMS_v0.5.md) · Level 3: [RETIRED_CONSTRUCTS_v0.1.md](RETIRED_CONSTRUCTS_v0.1.md) · Level 4: [OBSERVATIONS_v0.1.md](OBSERVATIONS_v0.1.md)

# The standing-wave axiom (2 December 2026)

**Status: an axiom of the core, by the author's word.** Its wording and its math were confirmed by him on 2 December 2026 (msg_1047: "yes"). Until v0.5 is assembled, this file is the axiom's place, and every brief that concerns whole units, standing waves or granularity cites it.

## The author's words (word for word; each a HINT that says where to look, rule 7)

- 30 November 2026 (msg_855), to "The documents have the test, a wave returning to itself after a whole turn in whole units. They don't have why complete waves must pass it.": "If it's not a proper stanging wave, then you have constructive and destructive interference. The wave function can't exist."
- 30 November 2026 (msg_865), on the domain: "The science can tell us, but we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future. There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave) can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea."
- 2 December 2026 (msg_1042), to "What isn't derived: why one trip adds exactly that phase.": "If it didn't, the wave would interfere with itself. This is essentially one of our most fundanental premises AXIOM (which we can prove with geometry). CAn you check that we've included this axiom in our doc?" and "It's a bit of a red flag that the agents didn't realize it."
- 2 December 2026 (msg_1047), to the wording below: "yes".

## The axiom (the wording he confirmed)

**Only standing waves exist.** A wave that makes trips round a closed turn of its Geometry exists only if its trips add in step. Otherwise it interferes with itself and cancels.

**Math (load bearing, msg_993).** One trip multiplies the wave by e^(iA/s), with no loss. A is the trip's action (A = 2πJ for a turn with reading J), and s is the unit fixed by Planck's action. The wave exists ⟺ e^(2πiJ/s) = 1 ⟺ J = n·s, with n an integer.

## The Lean

In `LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\TripsWholeTurn.lean` (with `Admission.lean`):

| Part of the axiom | In Lean | Name |
|---|---|---|
| One trip multiplies the wave by e^(iA/s), the same for every trip, with no loss | the hypothesis `TripPhase s A R` (its docstring calls it TRIP-PHASE) | `TripPhase` |
| The trips of a wave round its turn are routes, every trip number open | the structure `TripRoutes` (ROUTE-TURN; the adding of routes is ANCHOR-EXT, OBSERVED) | `TripRoutes` |
| The wave exists exactly when its trips add in step | the definition `WaveExists` (EXIST-READING) with `waveExists_iff` | `WaveExists` |
| The wave exists ⟺ e^(2πiJ/s) = 1 | theorem, on the three above | `wave_exists_iff_wholeTurn` |
| ⟺ J = n·s | theorem | `wave_exists_iff_int`, `wholeTurn_iff` |
| A trip that loses size leaves no wave at any J | theorem | `no_wave_of_lossy` |
| The action of one trip round the electric turn is 2πJ_Q | theorem (geometry of the electric values' plane) | `electric_turn_action` |
| For the electric space: the wave exists ⟺ e^(2πiJ_Q/s) = 1 | theorem | `electric_whole_turn` |

**What the Lean labels say (changed 2 December 2026, 19:31 PST).** Until that day the docstrings of that file, and of `TripsCycles.lean`, `TripsColour.lean` and `TripsFibreData.lean`, labelled TRIP-PHASE, ROUTE-TURN and EXIST-READING "UNTRACED". By the author's word they are the parts of this axiom, and the docstrings now label them "AXIOM (the standing-wave axiom, msg_1047)", in 18 places. Only comments and docstrings changed: with those removed, each file is byte for byte what it was; each changed module was built again and passed the kernel check (`collapse\collapse-from-observation\reports\AXIOM-LABELS\RESULT.md`). Every other premise named in the same lists keeps its own label (ANCHOR-EXT, TRIP-SIGN, TRIP-DOMAIN, TURN-Q, C-LIFT and C-DOMAIN among them). (The controller's edit, after the Lean writer's report; the sentence it replaces read: "The docstrings change when the library is next opened (the library is frozen for the quark sequence; no proof changes).")

## What the mathematics shows about the axiom's two halves

- The half "the wave exists exactly when its trips add in step" selects nothing by itself: the electric turn returns the wave's data exactly for every real J_Q (`electric_turn_returns`), and if a trip added only what the turn returns, every J would pass (`tripPhase_not_implied`, at J_Q = 1/2 with s = 1).
- So the axiom's math holds both halves: the phase of one trip is its action over s, and the trips must add in step. The wording the author confirmed has both.

## The proof from the Geometry (the author: "which we can prove with geometry")

- **Proved:** the action of one trip round the electric turn is ∮Θ = 2πJ_Q (`electric_turn_action`).
- **Proof to write:** from the Geometry, that the phase one trip adds is that action over s. Where the documents stand: the Granularity document derives its tensor from the wave's own canonical geometry (G05 to G14) and reaches the whole values on the premise C-LIFT, the single-valued phase comparison of a complete wave (G18 to G21). C-LIFT is this axiom in that document's words.
- The unit s is fixed by Planck's action (anchor AN-1, `ANCHORS_v0.2.md`; the registry's entry 3.1).

## What rests on it

- Central principle G1 ("Only standing waves exist") is this axiom; G2 (granularity follows from the Geometry) takes its whole values from it.
- Charge in thirds that close only in threes, and the separated share (CONFINE-1); central result 8; the minimum collapse step (MIN-1, its A1: Q = nħ).
- On the electric charge page: include line 07 (CU-P11's whole-turn clause), and through it main's lines 18, 19, 41 to 45, 55, 56 and 59.

These were stated "on untraced premises". They are now stated on this axiom.

## What this axiom does not settle (each stays at its own label)

- **Which turn reads an attribute** (for electric charge, the turn of the values' plane; the documents' TURN-Q). It is part of the space's Form, so it belongs to the space's selector (`V05_CHANGES_PENDING.md`, item 16).
- **Which waves make their own trips** (the documents' TRIP-DOMAIN and the two domains D-SPACE and D-JOINT). **TRIP-DOMAIN: this file is its home** (msg_1101; `WHO_HOLDS_WHAT_v0.1.md`, section 7, Q4): it is the domain of this axiom's own statement, the trips being its `TripRoutes`. The Geometry file's X-n, the Granularity file's K-X.1 and the Collapse file's X-8 point here. The author's words on it are msg_865, above: a standing wave in all internal dimensions, with the single-space case allowed for. Which domain is physical is not yet understood (`SECONDARY_AXIOMS_v0.5.md`, Part 5, EP-12).
  - **TRIP-DOMAIN, the text moved in from the object files** (the fix round CO-8b, 2 December 2026; placed by the controller at 20:41 PST from the writers' handoff files, whole and unchanged; the entries it came from are now pointers to this home):
    - *From the Granularity file's GRN-4, "The trip domain":* (a) G1 GRN-P07 (C-DOMAIN): "Apply C-LIFT to complete packets and to all admitted finite coefficient families, including their two-mode projective slices. Fractional coherent components and general classical comparison fields remain allowed." G1-2D's reason for (a): "C-DOMAIN excludes only inadmissible completed packets; it preserves comparison amplitudes needed by V1." / "No probability theorem is lost by overextending admission."; "Retaining arbitrary classical comparison amplitudes is also what preserves the additive-channel-volume proof used by D2 and C1." (b) D-SPACE `DSpace u := ∀ a, u a = 1` and D-JOINT `DJoint whole := whole = 1` (`DomainReadings.lean` 20, 24). (c) `Decay.Complete` with the test inside (`Decay.lean` 64). (d) The electric page: "'complete packet' has no definition" (FORM gap 44). Label: UNTRACED. State: DEFINED TWICE (DA T-04; quoted in "Differences inside the files"). "Which domain is physical is not yet understood" (EP-12).
    - *From the Granularity file's row K-Q.5, "the domain: which electric waves make their own trips (choice)", state NOT FIXED:* what would fix it: "Derive the measurable action phase of the complete value-plane turn. Identify a primitive whole by a signed charge reading and an independent circulation or energy/frequency reading. Test another complete family and a recombined fractional-share preparation." (II-gran App. D). EP-12: a found fractional charge whose opposite phase is carried by another space would select D-JOINT; on disk, OC-6: Lee et al. 2002, 1.7 × 10⁷ drops, none with residual charge between 0.15 e and 0.85 e, which "does not decide between the domains". What rests on it: FORM gap 44; main lines 18, 19, 41 to 45.
    - *From the Geometry file's row X-n, "the trip domain: which waves make their own trips (choice)", its last column:* "The science can tell us" (msg_865). Free fractional-charge searches find none (OC-6; central result 8); which domain is physical is not yet understood. Rests: G1, G2, CONFINE-1, central result 8.
    - *From the Collapse file's row X-8, "The domain of the filter, D-SPACE or D-JOINT (TRIP-DOMAIN) (choice)", state NOT FIXED* (placed at 20:43 PST): data named: "a resolved count of whole units per part for a two-unit preparation through a distinguishing photon" (COLLAPSE-1 Part 3); not on file. What rests on it: C5; G1's domain; EP-12.
- **A turn that returns the wave to σ times itself** (TRIP-SIGN): no result uses it with σ ≠ 1.

## ADMISSIBLE: the word "admissible" (this file is its home)

Its home since msg_1101 (`WHO_HOLDS_WHAT_v0.1.md`, section 7, Q8). The Geometry file's D-3 and its lines on "admissible", and the Granularity file's GRN-9, point here; the standing waves themselves stay the Geometry's.

- **The author's words** (msg_30, 12 November 2026, word for word), to "Question 6: should the math use two words: "admissible" for a standing wave that can exist, even if it later decays, and "stable" for one that does not decay?": "yes, this is good."
- **Math (load bearing, msg_993).** "Can exist" is this axiom's `WaveExists` (EXIST-READING). So a standing wave is admissible exactly when its trips add in step: `WaveExists` ⟺ e^(2πiJ/s) = 1 ⟺ J = n·s, with n an integer (`waveExists_iff`, `wave_exists_iff_wholeTurn`, `wave_exists_iff_int`). An admissible wave may later decay. msg_30's second word, "stable" (one that does not decay), is not defined in this file.
- **The three senses on file** (`WHO_HOLDS_WHAT_v0.1.md`, row 20), each kept under its own name:
  1. a solution of Form_a on 𝓑_a (the Geometry file's GEO-E06; ORTH I-OD);
  2. "can exist", this axiom's `WaveExists`: the sense of msg_30, and the one this section names;
  3. `CollapseAxiom.Admissible`, a property of a collapse map (DA T-42; the Granularity file's GRN-9).
- **Still to write:** G2's link theorem, which joins the first sense to the second (the principles draft, G2).

## Comparison (IMPORT, standard physics only; it carries nothing)

The textbook path-integral phase e^(iS/ħ) and the Bohr–Sommerfeld condition have the same form as this axiom's math. They are not premises here.

## The registry

Not entered in `THINGS_THAT_JUST_ARE.md`: that registry lists what "just is", and the author says of this axiom that it can be proved with geometry. Whether it gets an entry there is his to say.

## Changes, 2 December 2026, the correction round (CO-7)

The file as it was: `AXIOM_STANDING_WAVES_v0.5.before_CO-7_2026-12-02.md`. The author's words for these changes, word for word from the archive: msg_1101, to the report on who holds what: "yes to all four recommendations and your interpretation as everything that happens." (the trip domain and the word "admissible" were among the five holders put to him as "applied unless you say no", and he did not say no); msg_1108, to items 17 to 32 of the one list at the stop (item 30, the holders): "Let's do all these as well."

| No. | Where | Kind | Old text, in short | New text, in short | Source |
|---|---|---|---|---|---|
| 1 | "What this axiom does not settle", the line "Which waves make their own trips" | HOME | "... (the documents' TRIP-DOMAIN and the two domains D-SPACE and D-JOINT). The author's words on it are msg_865, above: ..." | Adds: "**TRIP-DOMAIN: this file is its home** (msg_1101; `WHO_HOLDS_WHAT_v0.1.md`, section 7, Q4): it is the domain of this axiom's own statement, the trips being its `TripRoutes`. The Geometry file's X-n, the Granularity file's K-X.1 and the Collapse file's X-8 point here." The rest of the line is unchanged, with "Which domain is physical is not yet understood" | STOP item 30 (msg_1108); WHW section 7, Q4 (answer (a)); task CO-7, section 2 (TRIP-DOMAIN) and section 5, SMALL item 3 |
| 2 | New section "ADMISSIBLE: the word "admissible" (this file is its home)", after "What this axiom does not settle" | HOME | (none: the file had no entry for the word) | ADMISSIBLE: msg_30's exchange quoted from the archive (`msg_30_root_q6_two_words_yes.txt`); "can exist" is this axiom's `WaveExists`, so admissible ⟺ `WaveExists` ⟺ e^(2πiJ/s) = 1 ⟺ J = n·s; the three senses on file named (WHW row 20), each under its own name; G2's link theorem still to write; the Geometry file's D-3 and the Granularity file's GRN-9 point here. WRITTEN HERE from WHW row 20 and section 7 (Q8), DRAFT B.2, msg_30, and this file's table of the Lean | STOP item 30 (msg_1108); WHW section 7, Q8 (answer (a)); task CO-7, section 2 (ADMISSIBLE) and section 5, SMALL item 3 |
| 3 | "What this axiom does not settle", under the line on TRIP-DOMAIN (the controller, the fix round CO-8b, 2 December 2026, 20:41 PST) | HOME; MOVED | (none: the home held the name, msg_865, EP-12 and "not yet understood") | a sub-block with the text moved in whole and unchanged from the Granularity file's GRN-4 and K-Q.5 and from the last column of the Geometry file's X-n; the citation of EP-12 names `SECONDARY_AXIOMS_v0.5.md`, Part 5 | the second consistency check (`CONSISTENCY_GRANULARITY_v0.2.md`, H-3: the trip domain held in two places); task `TASK_FIX_ROUND_CO-8b.md`; the writers' handoff files `co8b_grn_text_for_TRIP-DOMAIN.md` and `co8b_geo_text_for_TRIP-DOMAIN.md` in `...\wp50_close_out_2026-12-02\`; a script confirmed GRN-4's text and K-Q.5's cells stand in this file character for character |

**(a) Weaker than before:** none. No sentence of the file was removed or narrowed; which trip domain is physical stays "not yet understood", as before.

**(b) Stronger than before:** none in the physics. Row 2 gives the word "admissible" one meaning in this file, the author's (msg_30), on this axiom's own statement; no label and no result changes.

**(c) Not applied, with the reason:** none of this file's items. By the task's order, the paragraph "What the Lean labels still say" is not changed in this round (the controller changes it after the Lean writer reports).

**Seen by the writer, then changed by the controller (2 December 2026, 19:28 PST):** header line 1 linked `PRINCIPLES_DRAFT_v0.4.md` and `SECONDARY_AXIOMS_v0.4.md`; it now links v0.5 of each and says that this axiom stands in the axiom table by its name, without a number (msg_1107). "The proof from the Geometry" pointed to "anchor AN-1, `ANCHORS_v0.1.md`"; it now points to `ANCHORS_v0.2.md`, AN-1's home (v0.1 is kept). Kind: CROSS-REFERENCE.
