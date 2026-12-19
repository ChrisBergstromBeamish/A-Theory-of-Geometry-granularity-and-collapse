# The three objects, fully numerically defined: the Geometry, Granularity and the Collapse

**The one reference file.** Version 0.2, 18 December 2026. Written by Claude from the files on disk.

**The fixing work is closed for now** (the author, 18 December 2026, msg_2170: "I think we've done a good job for the fixing. For now, I'll accept you suggestions for open questions so we can close it out and continue."). This file is where it stands. What was settled, and what is left, is in [`fixing/README.md`](fixing/README.md).

**This version is not yet fully numerically defined.** It lists every number, choice and table of the three objects and says, for each, whether it is fixed, by what, and what would fix it if it is not. The file is complete when no entry is left in one of the four states NOT FIXED, NOT STATED ON FILE, FILES DISAGREE or FIXED ON FILE, NOT RE-CHECKED, and no entry rests on something that the files label IMPORT or UNTRACED. The two lines below are read by a program, which refuses the file if they do not agree with the entries.

Totals: numbers 135; fixed and tested 0; fixed on file, not re-checked 8; given by the mathematics 13; set by the definition of the units 4; set by a premise 21; a definition 2; free by result 3; not fixed 60; not stated on file 15; files disagree 9

Complete: no

## Why this file exists

The author, 18 December 2026:

- msg_2164: "We have discussions about how we fixed the geometry from data about particles. We can fix the geometry that way. It might be useful to do this for once and all and create the fully numerically defined geometry, granularity and collapse."
- msg_2166: "We need the fully numerically defined three objects as one individual file as a reference in Github. We should have pointers to this file at the end of axoims doc."

The plan that fills this file in, and where that work stands today: [`fixing/README.md`](fixing/README.md). The premises in formal form: [`premises_candidate/README.md`](premises_candidate/README.md).

## How to read an entry

Every number, choice or table has one entry. Its name says which part it belongs to:

| Name | Part |
|---|---|
| GEO-0nn | the Geometry: space and time |
| INT-0nn | the Geometry: the internal space |
| PTH-0nn | the sum over paths (premise 2: "a particle takes all possible paths") |
| GRN-0nn | Granularity |
| UNI-0nn | units and constants |
| COL-0nn | the Collapse |
| OBS-nnn | an observation that an entry names |

An entry is a list of labelled lines. `What` says what the number is. `State` is one of the ten states below. The other lines depend on the state. `The files say` quotes the file's own words with their place. `Test on file` gives a test that an earlier file reports.

## The ten states

| State | What it means | What the entry must give |
|---|---|---|
| FIXED AND TESTED | An observation fixes the number and a second observation, held out, tests it. Both were read at their source, at full text. | Value, Uncertainty, Unit, Fixed by, Tested by, Test result |
| FIXED ON FILE, NOT RE-CHECKED | An earlier file gives the value and names the observation that fixed it. The observation has not yet been read again at its source under the standard of the plan, and no held-out test has been run under it. | Value, Uncertainty, Unit, Fixed by |
| GIVEN BY THE MATHEMATICS | The value follows by mathematics from the object's definition or from other entries. | Value, Derived in |
| SET BY THE DEFINITION OF THE UNITS | The value is a defining value of a unit. | Value, Unit, Defined in |
| SET BY A PREMISE | A premise or axiom of the theory sets the value. The premise's own observed lines stand in its formal file. | Value, Premise |
| A DEFINITION | The entry names an object and claims nothing. | Defined in |
| FREE BY RESULT | A file shows that no reading fixes this combination. | Shown in |
| NOT FIXED | A file says it is not fixed. | Would be fixed by |
| NOT STATED ON FILE | No file states it. | Would be fixed by |
| FILES DISAGREE | Two files give different values, states or choices. | The files say (each version, with its place) |

**IMPORT and UNTRACED.** Some entries are given by the mathematics, or set by a premise, and the files themselves label the thing they rest on IMPORT (taken from outside the theory) or UNTRACED (not yet traced to the three objects or to a raw observation). Such an entry keeps its state and says so in its own text. It is not done: what is imported or not traced carries nothing, and the program does not let the file call itself complete while one remains.

The observation that tests a number is never one that fixes it. An observation's entry says how its source was read (`full text`, `abstract only`, `compilation only`, `named only`, `from memory`) and whether the number is `RAW` or came `THROUGH A MODEL`, with the model named.

## What this file is, and what it is not

- It is made from two inventories finished on 18 December 2026: [`fixing/TO_FIX_v0.1.md`](fixing/TO_FIX_v0.1.md) (everything left to fix) and [`fixing/OBSERVATIONS_ON_FILE_v0.1.md`](fixing/OBSERVATIONS_ON_FILE_v0.1.md) (every observation on disk). Each row of the first is one entry here, in the same order and with the same number (F-GRN-12 is GRN-012).
- No number has been fixed anew. One held-out test has been made (COL-015, the muon's mean life), and it comes out apart. No entry has the state FIXED AND TESTED.
- Every value is given at every digit its file prints. Nothing is rounded.
- The Geometry is the site's 16 (the author, msg_2159, 18 December 2026): x, y, z, ct and 12 internal directions, 1 for electric charge, 3 for spin and 8 for colour. The object files of Granularity and of the Collapse were written on 2 December on seven internal spaces, which that decision supersedes; their rows for each internal space have not yet been rewritten on the 16. The superseded internal constants are listed in section 1.7 of the first inventory and are not entries here.
- Nothing from general relativity fixes anything here, and neither does a textbook result that the theory does not derive.

## How this file changes

After each step of the plan the entries change state: an entry leaves NOT FIXED when an observation fixes it, and reaches FIXED AND TESTED when its held-out test has been run. The numbers are given whichever way a test comes out. The earlier versions of this file stay in the repository's log of changes.

| Version | Date | What changed |
|---|---|---|
| 0.1 | 18 December 2026 | made from the two inventories; nothing fixed anew |
| 0.2 | 18 December 2026 | (1) Twenty-four sources read at their sources; the observations behind the muon's mean life, the charged leptons' rest energies, the running quark values, the Z's quantities, the H1 cross sections and the pion–proton cross sections carry what the readings found. (2) The first held-out test, written into COL-015: the muon's mean life from a separate experiment lies 2.90 of the uncertainties together above the value on file. (3) The open questions settled for now on the author's word (msg_2170); each entry they touch has a line "Settled for now" and, where its state changed, a line "State before". Changed states: UNI-003, UNI-005 and UNI-007 from FILES DISAGREE to NOT FIXED; UNI-004 from FILES DISAGREE to SET BY THE DEFINITION OF THE UNITS; GRN-015 and INT-012 from FILES DISAGREE to SET BY A PREMISE; GRN-009 and COL-023 from NOT FIXED to SET BY A PREMISE. No number was fixed anew, and none is yet fixed and tested. |

# The three objects, fully numerically defined, version 0.1: part A, the Geometry (space and time, the internal space) and the sum over paths

18 December 2026. Part A of three; the lead joins the parts into one file. Made from `TO_FIX_v0.1.md` (rows F-GEO, F-INT, F-PTH) and `OBSERVATIONS_ON_FILE_v0.1.md`, in the form that `engine_no_textbook\tools\check_three_objects.py` reads. Nothing is fixed here that the files do not fix; each state is the one the files support, with their words and places.

Short names. Every path below starts at `GR\` unless it starts with a drive.
GEOM = `engine_no_textbook\trial1\premise_geometry\GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.4.md` (items N…, sentences S…, "section 11" = its list of what no file states; "l." = its line). TO_FIX cites version 0.3; GEOM v0.4 line 3: "no item's name changed".
P2 = `engine_no_textbook\trial1\premise2\PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.6.md` (items M…).
SW = `engine_no_textbook\trial1\premise_standing_wave\STANDING_WAVE_AXIOM_MATH_UNDER_EACH_SENTENCE_v0.3.md`.
OG = `theory_repo\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md` (rows of its Layer 3 tables).
AN = `LEAN\patterns\reports\unified\axioms_premises\ANCHORS_v0.2.md`; CONST = `doc6\reference\CONSTANTS.md`.
INV = `engine_no_textbook\trial1\fixing\OBSERVATIONS_ON_FILE_v0.1.md`.
The site: repository `SITES\yang-mass-gap`, HEAD 0e90ef7 (checked today). Page names as in TO_FIX: 2.5, 2.6, 4.0 to 4.6, Inputs.json, L2M (`docs\yang-mills-bridge\length-to-mass.html`), dimensions (`docs\yang-mills-bridge\dimensions.html`), 9.1, 9.2, 9.10. "l." is the line of the HTML source; quotations are from the text with the tags removed, subscripts written with "_" and superscripts with "^" where the page uses tags for them, as TO_FIX does.

## The Geometry: space and time

The object in mathematics, as on file.

- The events form the set E = ℝ × ℝ³; each event is named by four real numbers, one of time and three of place (GEOM N1a, MODEL PREMISE, from A1).
- The coordinate functions on E are t (or s = ct) and x, y, z (GEOM N1b, N4a). For every real c ≠ 0, (x, y, z, t) ↦ (x, y, z, ct) is a linear bijection of ℝ⁴ with determinant c, so t and s = ct name the same set E (GEOM N4b); c is the speed C of the register's A6 (GEOM N4c).
- The change from the order (t, x, y, z) to the order (x, y, z, ct) has determinant −c; for c > 0 the two orders give opposite orientations (GEOM S4, DIFFERENCE, v0.4).
- The chart premise: E carries the topology and smooth structure for which X ↦ (t, x, y, z) is a diffeomorphism onto ℝ⁴ (GEOM N3b). No file states it (GEOM section 11, item 1). Without it, for every whole number d ≥ 1 a bijection E → ℝ^d makes E a manifold of dimension d (GEOM N3b).
- On the chart premise, dim(E × G/H) = 4 + 12 = 16 (GEOM N3b, N5b); at a fixed place, {(x₀, y₀, z₀)} × ℝ × G/H has dimension 13 (GEOM N5b).
- The Geometry is the set E × G/H; its points are pairs (X, ξ), an event and an internal point (GEOM N3a and N7, MODEL PREMISE, by the author's decision of 18 December, msg_2159, GEOM S3).
- A path in the 16 is γ = (γ_E, γ_K) in E × G/H; nothing restricts how γ_E moves in t (GEOM N24a); γ is continuous exactly when γ_E and γ_K are (GEOM N24a′). The map E × G → E × G/H is a covering with nine sheets (GEOM N24b).
- On the class of arrangements that do not change in time: ĝ = −C²f²dT² + h with h positive definite, one time direction and three distance directions wherever f > 0 (OG 1-b, l.455, central result 14). Beyond that class no metric of E is on file (GEOM section 11, item 2).
- One body: f(r) = √(1 − L/r) and B(r) = 1/√(1 − L/r) for r > L, with L = 2G𝓜/C² (OG 1-j, l.463; M3-f, l.440; 1-k, l.464). In the limit of infinite distance, f → 1 (OG 1-g, l.460; the normalization of GEO-009).
- At one event κ = 1/C² > 0 (OG 1-c, l.456); for a moving frame λ = 1 (OG 1-h, l.461); in 𝓜/fⁿ, n = 1 (OG 1-i, l.462).
- No file states: the topology, the smooth structure or the orientation of E (GEOM section 11, item 1; OG M3-b to M3-d); a metric of E beyond the class of arrangements that do not change in time (GEOM section 11, item 2); a metric on E × G/H that joins the internal directions to those of E (GEOM section 11, item 8).
- Row F-GEO-20 (the moment "at once" between separated bodies) is a pointer, held by the Collapse (F-COL-12; OG 1-l, l.465). It is not an entry here.

### GEO-001: the dimension of space

- What: the number of place coordinates of an event: E = ℝ × ℝ³ has three (GEOM N1a, N1b).
- Inventory id: F-GEO-01
- Kind: a number
- Where it enters: OG M3-a (l.435); GEOM N1a, N3b, N5b (dim E = 4; dim E × G/H = 16).
- State: SET BY A PREMISE
- Value: 3
- Premise: A1, row A1 of the register (`theory_repo\library\edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md`, line 29, as GEOM S1 copies it: "Where and when: M3,1. Space and time."), as GEOM N1a (l.53, MODEL PREMISE) states it: "The events form the set E = ℝ × ℝ³. Every event is named by four real numbers: one of time and three of place."
- The files say: OG M3-a (l.435): "dimension (choice)", "FIXED", "3, exact (A1; CB-0's ℝ³)". GEOM S1, DIFFERENCE (l.59): "In the files, "M3,1" says that there are three directions of place and one of time (the object file, line 133: on file A1's "3,1" is "a count of dimensions")."
- Note: GEOM N3b (l.84) on the chart premise (GEO-003, GEO-019): "Without it the set E has no dimension".

### GEO-002: the dimension of time

- What: the number of time coordinates of an event: E = ℝ × ℝ³ has one (GEOM N1a, N1b).
- Inventory id: F-GEO-02
- Kind: a number
- Where it enters: OG 1-a (l.454); GEOM N1a, N3b, N5b.
- State: SET BY A PREMISE
- Value: 1
- Premise: A1, as for GEO-001 (register line 29; GEOM N1a, MODEL PREMISE).
- The files say: OG 1-a (l.454): "dimension (choice)", "FIXED", "1, exact (A1; CB-0's t ∈ ℝ)".

### GEO-003: the topology of the events

- What: the topology of the set of events E, and with it the product topology of E × G/H.
- Inventory id: F-GEO-03
- Kind: a choice
- Where it enters: OG M3-b (l.436); GEOM section 0 ("A path needs a topology on its space"), N1c, N3b, N24a, N24a′, section 11 item 1. Every path and every dimension of E uses one.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OG M3-b (l.436): "It is not yet understood what fixes it: nothing on file names an observation. Nothing on file rests on another topology."
- The files say: OG M3-b (l.436): "NOT FIXED", "on file only as the stand-ins ℝ³ (CB-0, draft) and `Fin 3 → ℝ`". GEOM section 11, item 1 (l.422): "NOT STATED ON FILE: the topology, the smooth structure and the orientation of E." GEOM N3b (l.84): "The chart premise is NOT STATED ON FILE (section 11, item 1)"; and "in Mathlib the type `ℝ × (Fin 3 → ℝ)` of the site's Lean (his article page, line 448) carries the product topology, which is the topology of the chart premise; the page shows no smooth structure on it."
- Note: OG labels the item NOT FIXED and GEOM labels it NOT STATED ON FILE; both say that no file fixes it. GEOM's proofs that need a topology take the chart premise of N3b.

### GEO-004: the smooth structure of the events

- What: the smooth structure of E (and so of E × G/H), under which derivatives in t, x, y, z are taken.
- Inventory id: F-GEO-04
- Kind: a choice
- Where it enters: OG M3-c (l.437); GEOM N3b, section 11 item 1; every derivative on file.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OG M3-c (l.437): "Not yet understood what fixes it. Every derivative (the clock step, FD's continuous F) uses it as mathematics."
- The files say: OG M3-c (l.437): "NOT FIXED", "SA-2 gives regularity only "where a step names it"; Lean's derivatives use ℝ's standard structure, not stated as physics". GEOM section 11, item 1 (l.422): "NOT STATED ON FILE: the topology, the smooth structure and the orientation of E."

### GEO-005: the orientation of the events

- What: an orientation of E.
- Inventory id: F-GEO-05
- Kind: a choice
- Where it enters: OG M3-d (l.438); GEOM section 11 item 1; GEOM S4, DIFFERENCE.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OG M3-d (l.438): "Not yet understood what fixes it. Nothing on file rests on it."
- The files say: OG M3-d (l.438): "NOT FIXED", "no statement on file". GEOM section 11, item 1 (l.422): "That chart also gives E an orientation, the one of its coordinate order; no file chooses it as a premise. (v0.4) For c > 0 the site's order (x, y, z, ct) gives the opposite orientation, since the change between the two orders has determinant −c (S4, DIFFERENCE)."

### GEO-006: an order of t

- What: whether the time coordinate t carries an order, and which.
- Inventory id: F-GEO-06
- Kind: a choice
- Where it enters: OG 1-e (l.458).
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OG 1-e (l.458): "Not yet understood whether one is needed or what would fix it. Nothing on file rests on it."
- The files say: OG 1-e (l.458): "an order of t (choice)", "NOT FIXED", "CB-0 uses "no order on t"".
- Note: GEOM N24a (l.402): "Nothing here restricts how γ_E moves in t: it may go up, go down, rest or turn." P2 M2b (MODEL PREMISE): "For every i ∈ ι, U goes both ways in i. In particular for i = t."

### GEO-007: the signature of a metric of E beyond one event

- What: the signature of A1's "3,1" beyond one event. On the class of arrangements that do not change in time the files give ĝ = −C²f²dT² + h with h positive definite.
- Inventory id: F-GEO-07
- Kind: a choice
- Where it enters: OG 1-b (l.455); GEOM N1c, section 11 item 2.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OG 1-b (l.455): "Beyond that class (arrangements that change in time; metrics with a term joining the time and a place: REV-9 §3.4) not yet understood what fixes it. Not to be settled from general relativity's one metric (RC-10). Nothing on file rests on a global signature (SA-4)."
- The files say: OG 1-b (l.455): "NOT FIXED beyond the class of arrangements that do not change in time; carried on that class (errata, 5 December 2026): central result 14 (`still_metric_curvature`, `clock_curv`; REV-9: GENERAL for arrangements that do not change in time) gives ĝ = −C²f²dT² + h with h positive definite, so one time direction and three distance directions wherever f > 0, with the rulers of central result 13"; "stated nowhere before central results 13 and 14 (PRINCIPLES_DRAFT_v0.6), and there only on that class; on file A1's "3,1" is a count (CB-0; `Fin 4 → ℝ`)". GEOM section 11, item 2 (l.424): "NOT STATED ON FILE: a metric on E (its signature) beyond the class of arrangements that do not change in time." … "Beyond it: none."
- Note: on the class of arrangements that do not change in time the signature is given by mathematics (central result 14; Lean `still_metric_curvature`, `clock_curv`); NOT FIXED is the state beyond that class, as OG 1-b has it. GEOM section 11 item 2 adds: "the one time direction needs C·f ≠ 0".

### GEO-008: κ at one event

- What: κ at one event, the number of OG row 1-c; on file κ = 1/C². Its sign rests on O-MOTION, which "excludes the Galilean case (SR-1 3.4)" (INV section 2).
- Inventory id: F-GEO-08
- Kind: a number
- Where it enters: OG 1-c (l.456); registry 3.2; Lean `hκc`.
- State: GIVEN BY THE MATHEMATICS
- Value: κ = 1/C² > 0
- Derived in: OG 1-c (l.456), by the lemmas SR-L5, SR-L6 and SR-L11 with the observation O-MOTION (OBS-164) for the sign; registry 3.2; Lean `hκc`. The number C is row F-UNI-02 (part B).
- The files say: OG 1-c (l.456): "κ at one event (number)", "FIXED", "κ = 1/C² > 0 (SR-L5, SR-L6, SR-L11 with O-MOTION, OBSERVED; registry 3.2, `hκc`)". ROOTS row OC-45 (O-MOTION), as TO_FIX quotes it: it fixes "The sign κ > 0, not its value". INV section 2: "O-164: "The sign κ > 0, not its value; it excludes the Galilean case (SR-1 3.4).""
- Note: the sign rests on an observation (OBS-164), the form 1/C² on the lemmas. OG calls the row FIXED.

### GEO-009: the normalization of the clock at infinite distance

- What: the normalization of the clock factor f: f → 1 in the limit of infinite distance from every body. The files write this as "f → 1 far away". The author's word on it (msg_1162, 3 December 2026): "N=1 ONLY in the special case at infinity or where there is a path of f dot dr where the integral is zero".
- Inventory id: F-GEO-09
- Kind: a convention
- Where it enters: OG 1-g (l.460); OG GEO-T-2 (l.131); GEO-012 (f(r) → 1 as r → ∞).
- State: A DEFINITION
- Value: f → 1 in the limit of infinite distance (the files' words: "f → 1 far away")
- Defined in: SA-7 (`SECONDARY_AXIOMS_v0.2.md`), Lean `FarNormalized`, labelled DEFINITION in OG 1-g (l.460); AN (l.97): "It is a choice of unit (`SECONDARY_AXIOMS_v0.2.md`, SA-7)."
- The files say: OG 1-g (l.460): "far normalization (convention)", "FIXED", "f → 1 far away (`FarNormalized`, SA-7, DEFINITION); choosing A marks no frame (SA-7's one-line derivation, not in Lean)". AN (l.97): "Not an anchor: the far normalization f → 1 (`FarNormalized`). It is a choice of unit (`SECONDARY_AXIOMS_v0.2.md`, SA-7)." 9.2 l.430: "Normalize f to approach one at infinite distance."

### GEO-010: the scale λ of a moving frame's clocks and rulers

- What: λ, the "scale λ of a moving frame's clocks and rulers" (OG 1-h).
- Inventory id: F-GEO-10
- Kind: a number
- Where it enters: OG 1-h (l.461); Lean `scale_closed_by_unmarked`.
- State: GIVEN BY THE MATHEMATICS
- Value: λ = 1
- Derived in: OG 1-h (l.461): by L-7 with L-4, Lean `scale_closed_by_unmarked`; a second closure on file, SR-L26.
- The files say: OG 1-h (l.461): "FIXED", "λ = 1, by L-7 with L-4 (`scale_closed_by_unmarked`); the alternative closure, one Planck's action in both frames (SR-L26)".
- Note: AN-1 (through ROOTS, as TO_FIX quotes it): "SR-L26: ħ read in two frames in relative motion tests the scale λ = 1, not ħ's value." No such reading is on file.

### GEO-011: the power n of f in 𝓜/fⁿ

- What: the power n of the clock factor f in OG's "count 𝓜/fⁿ" (OG 1-i).
- Inventory id: F-GEO-11
- Kind: a number
- Where it enters: OG 1-i (l.462); Lean `update_power_forces_one`, `countCloses_power_iff`, `redshift_fixes_power`.
- State: GIVEN BY THE MATHEMATICS
- Value: n = 1
- Derived in: OG 1-i (l.462): from A3, Lean `update_power_forces_one` and `countCloses_power_iff`.
- The files say: OG 1-i (l.462): "power n in the count 𝓜/fⁿ (number)", "FIXED", "n = 1, by A3 (`update_power_forces_one`, `countCloses_power_iff`). The observation that would fix n alone: SURF, whose computed outcomes for n = 0 and for n = 1 are held by AN-5 (`ANCHORS_v0.2.md`, the observation that tests it); not yet made".
- Note: AN-5 (l.89): "SURF: a surface spectral line of a compact body with L/R measured without general relativity. At L/R = 0.3445 it is 20.8% for n = 0 against 23.5% for n = 1 (`redshift_fixes_power`). Not yet made." INV section 2, on the clocks at two heights (OBS:76): "these readings do not decide between the two accounts, or between n = 0 and n = 1."

### GEO-012: the one-body clock and radial ruler

- What: the clock factor f(r) and the radial ruler B(r) outside one body, with L = 2G𝓜/C² (GEO-014), and with them the odds' local factor for gravity of one body, w = 1/f.
- Inventory id: F-GEO-12
- Kind: a function
- Where it enters: OG 1-j (l.463), M3-f (l.440); OG l.392 (the Collapse file's M-3, moved to OG); AN-5 (l.89).
- State: GIVEN BY THE MATHEMATICS
- Value: f(r) = √(1 − L/r), r > L; B(r) = 1/√(1 − L/r), r > L; w = 1/f
- Derived in: OG 1-j (l.463), "(OB-6)", where OB-6 is the Lean theorem `oneBody_clock` (OG l.392: "OB-6 `oneBody_clock`"); OG M3-f (l.440) for B and w; AN-5 (l.89): "Then outside L, F = f² = 1 − L/r (OB-6 `oneBody_clock`; `L_fixed_by_newton_far`)". The number L of a named body is GEO-014 (NOT FIXED).
- The files say: OG 1-j (l.463): "one-body clock (function)", "FIXED", "f(r) = √(1 − L/r), r > L (OB-6)". OG M3-f (l.440): "B(r) = 1/√(1 − L/r), r > L; sideways rulers A's (premise 4). The local factor: w = 1/f, f = √(1 − L/r) for r > L (GEO-X-19, with the Collapse file's M-3 moved there)".
- Test on file: OG 1-j (l.463): "Tested by clocks at two heights (OBS AN-5): Pound and Rebka 1960, −(5.13 ± 0.51) × 10⁻¹⁵ over two-way 148 ft = 45.1104 m; Chou 2010, (4.1 ± 1.6) × 10⁻¹⁷ over 33 cm; Bothwell 2022, −9.8 (2.3) × 10⁻²⁰ per mm; against the general clock rate with no expansion, f(h₁)/f(h₂) = exp(−W/C²), W the integral of f · dr between the heights (`bridge_between_two_places`)" (OBS-124, OBS-125, OBS-126, OBS-127), recomputed "on the premise that w = g = 9.796 m/s² at every step of each path (the one value on file, Bothwell et al.'s, “rounding to 4 digits”; the change of g along each path and the values at the other two sites are not on file)" (OBS-129): "Pound and Rebka's rising minus falling reads 2 sinh(g h/C²) = 4.916817047119368548472204816414349153144 × 10⁻¹⁵ with h = 74 ft = 22.5552 m exactly (the factor 0.3048 m/ft IMPORT); Chou et al.'s raise reads exp(g · 0.33 m/C²) − 1 = 3.596841583203411298006884020870974984998 × 10⁻¹⁷; Bothwell et al.'s gradient reads d ln f/dℓ = w/C² exactly, 1.089951994910124616157738529565110587779 × 10⁻¹⁹ per mm. The readings lie 0.4180057899620224539760689874228447977570, 0.3144740104978679387456974869556406343762 and 0.4780521517831505050336457807178721207771 standard errors from them (the third below; 40 significant digits shown)"; "They read the clock step with g read at each site and no amount 𝓜 inside, and they do not decide between the accounts".
- Note: the test reads the general clock rate between two heights with g read at the site, not the one-body f(r) with a value of L. TO_FIX D-20 touches the test's numbers, not f: OBSERVATIONS_v0.1.md l.74 (as AC2 quotes it) gives "0.2, 0.3 and 0.5"; AC2 C7: "DOES NOT AGREE: none of the three evaluates to 0.2 (Pound and Rebka 0.42, Chou 0.31, Bothwell 0.48, at two digits)".

### GEO-013: the rulers between bodies

- What: the rulers h between the places of several bodies, and with them the odds' local factor w_i = √det h_i for several bodies and the local factor for the forces other than gravity of one body.
- Inventory id: F-GEO-13
- Kind: a function
- Where it enters: OG M3-g (l.441); the Collapse file's M-4 (a pointer to this row, as TO_FIX gives it); central results 7 and 13.
- State: NOT FIXED
- Would be fixed by: OG M3-g (l.441): "R7's rulers between two bodies; then "the clock at the place where an accelerometer at rest reads zero, with the arrangement named by measurements" (PR §4 item 4); TWO, not yet made. For the other forces (GEO-X-19): electric, AN-6, to register; strong and weak, not yet understood what fixes it." INV section 4: "DO-3 TWO: … NOT YET MADE. UNI-31: "TWO: no such series exists.""
- The files say: OG M3-g (l.441): "NOT FIXED beyond the class of arrangements that do not change in time; carried on that class (errata, 5 December 2026): the rulers between any places of N bodies of any arrangement by the bridge of central result 13 (iii) (`bridge_between_two_places`; REV-9: GENERAL for arrangements that do not change in time), h from the integral of f · dr, and with them the odds' local factor w_i = √det h_i for those bodies (`wf-born-rule` C2; GEO-X-19); the local factor for the other forces stays as the last column says; for an arrangement that changes in time, a derivation task by THEORY_COMMON 2a's method (point amounts whose setup changes at each step; `object-geometry` a4), not carried yet".
- Note: on the class of arrangements that do not change in time the files give the rulers by mathematics (central result 13 (iii), Lean `bridge_between_two_places`). NOT FIXED is the state for arrangements that change in time and for the local factor of the other forces, as OG M3-g has it.

### GEO-014: L of a named body

- What: L = 2G𝓜/C² for a named body, the length in f(r) and B(r).
- Inventory id: F-GEO-14
- Kind: a number per body
- Where it enters: OG 1-k (l.464); AN-5 (l.89); CONST section 3.3; GEO-012. OG 1-k: "Rests: every numerical clock, ruler and boundary of that body."
- State: NOT FIXED
- Would be fixed by: OBS-123. AN-5 (l.89): "Named from memory: the period and radius of an orbit give G𝓜." CONST (l.152): "G·𝓜_inside(S) = lim_{a → ∞} 4π² a³ / T(a)²."; CONST (l.160): "Each arrangement's G𝓜 is fixed by its own orbit, by the mathematics above."
- The files say: OG 1-k (l.464): "NOT FIXED on file", "L = 2G𝓜/C², fixed per body by Newton's law far away (AN-5, P9 `NewtonFarAway`)", ""An orbit's period and radius give G𝓜" (OBS AN-5, MEMORY): no number for a named body is on file." CONST (l.160): "No value for a chosen arrangement is carried."
- Note: AN-5 (l.89) flags: "L1's one universal G is GR1 (flag as AN-4)." The word "law" in OG 1-k marks a place where something is not understood (L1). G is row F-UNI-05 (part B), where TO_FIX D-01 lists a disagreement.

### GEO-015: the placement of internal points

- What: the placement ι_{a,T} of internal points in the events, one function for each preparation.
- Inventory id: F-GEO-15
- Kind: a function
- Where it enters: OG M3-h (l.442); GEO-M3-4. OG M3-h: "Rests: particle size, node separation, daughter locations."
- State: NOT FIXED
- Would be fixed by: OG M3-h (l.442), quoting IIG Appendix D: "Resolve external positions or moments at independently identified internal nodes, phases or orientations". No such reading is on file.
- The files say: OG M3-h (l.442): "placement ι_{a,T} of internal points (function per preparation)", "NOT FIXED", "none on file".

### GEO-016: the internal space over each event: the product E × G/H

- What: how the internal space stands over each event: the set E × G/H, the same G/H over every event (GEOM N3a, N7).
- Inventory id: F-GEO-16
- Kind: a choice
- Where it enters: GEOM N2b, N3a, N7, N16a, N24a, section 11 item 3.
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: GEOM section 11, item 3 (l.426): "NOT STATED ON FILE, in part: how the internal space stands over each event. Found: a product E × G/H, through Φ(X, ξ) (dimensions line 220); "Assume a separable free wave law on flat M^3,1 times the internal space." (Article 4.1 line 282 / 95); "The model uses a product bundle." (his article page, Lean, line 441; writer not named). Not stated, in the source files (v0.2): the product as a premise of the Geometry rather than of the site's wave equation. This file itself takes the product as a MODEL PREMISE (N2b, N3a, N7). The site's sentence "Assume a separable free wave law" names a "law", which marks a gap. For flavour, inertia and the two couplings there is no space to attach." GEOM S3, DIFFERENCE (l.86): the option's words "do not name the group H or the quotient G/H, nor (v0.4) the product G, the product with E, a smooth structure, or how the internal directions are identified."
- Note: GEOM N2b (l.66) is labelled "MODEL PREMISE, chosen by the author on 18 December, S3": "Over every event the internal space is G/H (S7 to S10). The Geometry is the set E × G/H." The author's own word is "1." (msg_2159); the product with E is in the site's pages, not in the option's words (GEOM S3, DIFFERENCE).

### GEO-017: a metric on E × G/H that joins the internal directions to those of E

- What: a metric on E × G/H with terms that join the twelve internal directions to the four of E, or the statement that there is none.
- Inventory id: F-GEO-17
- Kind: a table (a metric)
- Where it enters: GEOM section 11 items 5 and 8; GEOM S13 to S15, DIFFERENCE (3).
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: GEOM section 11, item 8 (l.436): "NOT STATED ON FILE: a metric on E × G/H that joins the internal directions to the four directions of E, or says that there is none." GEOM section 11, item 5 (l.430): "Between G/H and E: not stated; "The projection fixes no angle between spaces." (9.2 line 428)." GEOM S13 to S15, DIFFERENCE (3) (l.275): "The site's free wave equation joins the two through a speed v (9.2 line 413). That equation is not part of the Geometry and is not taken up here".

### GEO-018: whether the internal Geometry is the same at every event

- What: whether the metric on G/H (R_S, R_C, R_E, or the 56 numbers of GEOM N15a) is the same at every event.
- Inventory id: F-GEO-18
- Kind: a choice
- Where it enters: GEOM section 11 item 4; GEOM S7, DIFFERENCE (3); OG X-m (l.629).
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it. OG X-m (l.629): "Not yet understood what fixes it; msg_58's question ("can be expressed in geometry and show up as curvature") is open."
- The files say: GEOM section 11, item 4 (l.428): "NOT STATED ON FILE: whether the internal Geometry is the same at every event. The set G/H is the same: Φ(X, ξ) takes ξ ∈ G/H at every X. That the metric (R_S, R_C, R_E, or the 56 numbers of N15a) is the same at every event is not stated as a premise. 9.2 lines 412 and 413 use one R and one A for every X; the bridge index line 275 speaks of "the fixed symmetric internal geometry"." OG X-m (l.629): "whether a Form's metric or constants vary with x beyond F_G (RL-147 item 7, "the same everywhere?")", "NOT FIXED", "only F_G depends on x on file (GEO-G-1); CURV-M31 is a hypothesis".
- Note: OG's row is written on the seven internal spaces of 2 December (F_G is a constant of one of them), which the author's decision of 18 December supersedes for the internal spaces (GEOM N2a).

### GEO-019: the dimension of the Geometry E × G/H

- What: dim(E × G/H) = dim E + dim G/H.
- Inventory id: F-GEO-19
- Kind: a number
- Where it enters: GEOM N3b, N5b, N18a, N27a; dimensions l.217 ("16 arguments for the wave"); the author's decision of 18 December ("The site's 16", GEOM S3).
- State: GIVEN BY THE MATHEMATICS
- Value: 16 = 4 + 12
- Derived in: GEOM N3b (l.84) and N5b (l.108), with dim G/H = 12 (GEOM N9f; INT-002), on the chart premise of N3b, which no file states (GEO-003, GEO-004).
- The files say: GEOM N3b (l.84): "Let E carry the topology and smooth structure for which X ↦ (t, x, y, z) is a diffeomorphism from E onto ℝ⁴, so that the four coordinates form one chart of all of E (the **chart premise**). Then E × G/H has dimension 4 + 12 = 16." GEOM N5b (l.108): "So, with the chart premise of N3b (v0.2), dim(E × G/H) = 4 + 12 = 16."
- Note: GEOM N3b (l.84): "Without it the set E has no dimension". GEOM N5c (l.112): "So the "twelve internal coordinates" are coordinates on parts of G/H." TO_FIX D-07 ("13D"): dimensions l.217 "Here 13D means the twelve internal coordinates and one time coordinate at a fixed spatial point." against OG l.41 "13 (4 outside, 9 inside)"; GEOM S5, DIFFERENCE (2) (l.114): "By S3 the second is superseded for the internal spaces."

## The Geometry: the internal space

The object in mathematics, as on file.

- G = SU(2) × SU(3) × U(1), in the site's order spin, colour, electric; g = (S, U, u), u = e^{iθ} (GEOM section 0). 𝔤 = su(2) ⊕ su(3) ⊕ iℝ (GEOM section 0, N6a).
- ζ = exp(2πi/3) = −1/2 + i·√3/2 exactly; h₁ = (diag(ζ, ζ⁻¹), ζI₃, 1); h₂ = (I₂, ζI₃, ζ); H = ⟨h₁, h₂⟩ (GEOM section 0, N9a, N9b).
- h₁h₂ = h₂h₁, h₁³ = h₂³ = e, and h₁^a h₂^b = (diag(ζ^a, ζ^{−a}), ζ^{a+b}·I₃, ζ^b) (GEOM N9c); H ≅ ℤ/3 × ℤ/3 and |H| = 9 (GEOM N9d).
- H acts on G on the right without fixed points; each point of G/H has nine representatives (GEOM N9e). G/H is a smooth manifold of dimension 12 and π : G → G/H a covering with nine sheets (GEOM N9f); G/H is compact and path-connected (GEOM N9g).
- H is not a product of subgroups of the three factors (GEOM N9h); as a bare manifold G/H is diffeomorphic to (SU(2)/⟨Δ⟩) × SU(3) × U(1), Δ = diag(ζ, ζ⁻¹), by a map that mixes the coordinates and does not commute with left multiplication by G (GEOM N9h(c)). G acts on G/H on the left, transitively; H is not normal in G (GEOM N9i).
- For h = h₁^a h₂^b every path in G from e to h moves in spin if 3 does not divide a, in colour if 3 does not divide a + b, and in the electric factor if 3 does not divide b (GEOM N11c); no h ≠ e needs one factor only (GEOM N11d).
- T_ξ(G/H) has dimension 12; iℝ, su(2) and su(3) split it as 1 + 3 + 8, and the split is the same at all nine representatives (GEOM N25b, N26a, N26b).
- The metrics on G/H that left multiplication keeps are the Ad(H)-invariant inner products on 𝔤: a family of 1 + 10·11/2 = 56 real numbers (GEOM N15a). In it: the orthogonal product metric B(Y, Y) = R_S²·Σ_j s_j² + R_C²·Σ_a c_a² + R_E²·φ² (GEOM N13a, N15a(iii)); and Article 4.1's M = αI₁₂ + YYᵀ, which joins colour directions to the electric one (GEOM N15b). Which member is the Geometry's: NOT FIXED (GEOM N15c); R_S, R_C, R_E: NOT FIXED (GEOM N15d).
- The wave: Φ : E × G/H → V (GEOM N16a); a map on G/H is a map on G unchanged by H (GEOM N16b); for χ : H → U(1), F is χ-twisted when F(gh) = χ(h)·F(g) (GEOM N17a); the homomorphisms are χ(h₁^a h₂^b) = x^a·y^b with x³ = y³ = 1 (GEOM N17b). Which kind of wave: NOT FIXED (GEOM N17d).
- Copies: for n ≡ 2 (mod 3) and ρ_n(S, U, u) = uⁿ·(S ⊗ U) on ℂ² ⊗ ℂ³, W = {w : ρ_n(h)w = w for all h ∈ H} = e₂ ⊗ ℂ³, of complex dimension 3, and the functions g ↦ Σ_j w_j†·ρ_n(g⁻¹)·v_j form a space of complex dimension 18 (GEOM N18b). A change of copy basis is an invertible complex 3 × 3 matrix on the copy index (GEOM N27c); which matrix: NOT FIXED (GEOM N27d).
- The 16 arguments are 4 + 1 + 3 + 8, with none for flavour or inertia (GEOM N27a, MODEL PREMISE). No file states: the number of copies of the Geometry as a whole (GEOM N27e), "the response of the whole" (GEOM N27f), a meaning of "carried by" (GEOM N26c).
- Superseded: the register's footnote to A2 and the Geometry object file of 2 December (OG) write the internal Geometry as seven internal spaces, one per attribute ("Geometry = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E"; "13 (4 outside, 9 inside)"). The author's decision of 18 December (msg_2159: the site's 16: x, y, z, ct and 12 internal directions, 1 for electric charge, 3 for spin, 8 for colour) supersedes those spaces; GEOM N2a (l.64): "By the author's decision of 18 December (S3) this is superseded for the internal spaces." OG's per-space rows (TO_FIX section 1.7) have not been rewritten on the 16 and are not entries here.

### INT-001: the covering group G and the identification H

- What: G = SU(2) × SU(3) × U(1) and the identification g ~ gh for h ∈ H = ⟨h₁, h₂⟩, h₁ = (diag(ζ, ζ⁻¹), ζI₃, 1), h₂ = (I₂, ζI₃, ζ), ζ = exp(2πi/3); the internal space G/H.
- Inventory id: F-INT-01
- Kind: a choice
- Where it enters: GEOM section 0, S3, N2b, N3a, N9a to N9i and every later item; 4.1 l.265 to 268; 9.2 l.338 to 343 (GEOM S9); 4.3 l.262 to 264; 4.6 l.267 to 269.
- State: SET BY A PREMISE
- Value: G = SU(2) × SU(3) × U(1); ζ = exp(2πi/3) = −1/2 + i·√3/2; h₁ = (diag(ζ, ζ⁻¹), ζI₃, 1); h₂ = (I₂, ζI₃, ζ); H = ⟨h₁, h₂⟩ = {h₁^a h₂^b : a, b ∈ {0, 1, 2}}, |H| = 9 (GEOM N9d)
- Premise: the author's decision of 18 December, msg_2159, "1." (GEOM S3), with A2 as he approved it on 18 December (GEOM section 12, S26: "Electric charge, spin and colour are carried by 12 internal directions: 1 for electric charge, 3 for spin and 8 for colour."), taken as GEOM N2b and N3a (MODEL PREMISE). G and H themselves come from the site's pages (GEOM S3, DIFFERENCE, below).
- The files say: GEOM S3 (l.80): the option chosen, "The site's 16: x, y, z, ct and 12 internal directions (1 charge, 3 spin, 8 colour), with flavour, inertia and the two couplings carried without coordinates of their own." GEOM S3, DIFFERENCE (l.86): "The option's words give the dimensions 1, 3 and 8; they do not name the group H or the quotient G/H, nor (v0.4) the product G, the product with E, a smooth structure, or how the internal directions are identified. Those come from the site's pages (S7 to S10), which the option names as "the site's". The words of the option are the session's; the author's own word is "1."." 4.1 l.274: "The choice of H supplies three copies." … "We chose the subgroup before counting."
- Note: TO_FIX D-06: OG Layer 1 (2 December, msg_1067) "Geometry = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E", "13 (4 outside, 9 inside)", against GEOM S3 and N2b (18 December, msg_2159); GEOM N2a (l.64): "By the author's decision of 18 December (S3) this is superseded for the internal spaces." 4.2 compares H with other subgroups K of G: l.352 "There must be exactly three spin-½ colour triplets at n = 2 and exactly three at n = −1."; l.356 "Requiring the absence of even a single specified exotic label, a spin-one colour singlet of charge e/3, selects H uniquely from this list." The second sentence is a requirement the page sets; it names no observation.

### INT-002: the dimension of G/H

- What: dim G/H.
- Inventory id: F-INT-02
- Kind: a number
- Where it enters: GEOM N5a, N9f, N25b, N26a; GEO-019.
- State: GIVEN BY THE MATHEMATICS
- Value: 12
- Derived in: GEOM N9f (l.167), with N6a (dim SU(2) = 3, dim SU(3) = 8, dim U(1) = 1) and N5a (l.106).
- The files say: GEOM N9f (l.167): "π is a covering map with nine sheets, and dim G/H = dim G = 12." GEOM N5a (l.106): "dim U(1) + dim SU(2) + dim SU(3) = 1 + 3 + 8 = 12 = dim G = dim G/H." 9.2 l.343 (GEOM S9): "This finite identification leaves 3 + 8 + 1 = 12 internal directions."
- Note: GEOM N5c (l.110): "There is no homeomorphism from G/H onto an open subset of ℝ¹²."

### INT-003: the metric on G/H

- What: which Ad(H)-invariant inner product B′ on 𝔤 gives the Geometry's metric on G/H: one member of the family of 1 + 10·11/2 = 56 real numbers (GEOM N15a).
- Inventory id: F-INT-03
- Kind: a table (an inner product on 𝔤)
- Where it enters: GEOM N13a, N13b, N15a to N15d; every frequency of the site's wave equations; INT-004, INT-005, INT-019, INT-028.
- State: FILES DISAGREE
- The files say: GEOM N15c (l.271): "(NOT FIXED). Which metric of the family N15a is the Geometry's." The pages use different members (TO_FIX D-08, D-23). The orthogonal product metric: dimensions l.228 "Take the orthogonal product metric of Article 4.3, section 2."; 4.3 l.267 "Give a unit generator in each factor length R_S, R_C or R_E per radian, with all reference directions orthogonal."; L2M l.314 "Fix the orthogonal quotient metric, the internal wave speed v and zero frequency offset." One length: 9.2 l.398 "For a scalar product metric with equal reference radii R and generators normalized by 2 tr(T_aT_b) = δ_ab, keep the full derivative before taking its norm." Metrics that join directions: 4.1 l.290 and 291 "m = (p + q)/3, D = diag(r) − mI₃," "Y = (0, D, m/2), M = αI₁₂ + YY^T." (GEOM N15b: "So M and M⁻¹ join colour directions to the electric one."); 4.1 l.397 "Y(z, t) = (2(2t/3 − z̄)T₃, diag(z) − z̄I₃, t/3)."; 4.2 l.482 "(12/73)I₁₂ + YY^T, Y = (0, diag(−1, 0, 1), ½)."; 4.3 l.340 "Take a length R and set R²M = I₁₂ + yyᵀ, where y has spin entries (0, 0, 1), eight colour entries all equal to 1 and electric entry ⅓."
- Test on file: 4.1 l.227: "A triangle test proves that every invariant metric on this space fails the joint fit under the scalar Laplacian wave law, however the two sets of eigenvectors are oriented." (GEOM N15c: "the word "law" there marks a gap"); 9.2 l.402: "Even a general invariant metric in the scalar test fails the two fitted quark spectra together." Both compare with the quark values of OBS-072.
- Note: GEOM S13 to S15, DIFFERENCE (5) (l.275): "Taking a metric for a calculation, as S13 and S14 do, is not choosing the Geometry's metric; no file does the second (N15c)."

### INT-004: the lengths R_S, R_C, R_E

- What: the lengths per generator radian of the orthogonal product metric, B(Y, Y) = R_S²·Σ_j s_j² + R_C²·Σ_a c_a² + R_E²·φ² (GEOM N13a); a unit generator path of angle θ has length R_S·θ, R_C·θ or R_E·θ (GEOM N13b(ii)).
- Inventory id: F-INT-04
- Kind: three numbers
- Where it enters: GEOM N13a, N13b, N15d; 4.3 l.267, l.487, l.563 to 565; dimensions l.228, l.235; L2M l.310, l.332, l.408 (INT-028).
- State: NOT FIXED
- Would be fixed by: 4.3 l.565: "To obtain lengths in metres we must independently fix a speed, or supply a calibrated length." L2M l.302: "The stronger claim that the distance equals our geometric prediction would also require an independent value for the colour length and speed." For an internal speed, OG X-l (l.628): "an internal speed registered on the same rulers and clock as C" (SPEED-3 A-MEASURE; DO-12); INV section 4: DO-12 "It would register AN-3 and the internal speeds." none on file.
- The files say: GEOM N15d (l.273): "(NOT FIXED). R_S, R_C, R_E. Dimensions line 235 prints: "At v = c, a hypothetical 10 meV neutral partner fixes R_S ≈ 17.1 μm per radian. The electron then gives R_E ≈ 1.16 pm per radian." and "Their frequencies leave v/R_C undetermined". These rest on a hypothetical partner and a chosen v, and the page prints them rounded. Nothing on file fixes the three lengths from an anchor." 4.3 l.564: "For v = c and E₀ = 10 meV it gives R_S ≈ 17.1 μm per radian. The three alternatives for R_E are approximately 1.16 pm, 5.60 fm and 0.333 fm per radian respectively. One common radius cannot take all three values. In this example the colour radius is unmeasurable with leptons alone." 4.3 l.487: "At v = c the electron alone gives at least 1.158 pm per radian for the electric direction. A neutral energy of 10 meV would require at least 9.866 μm per radian along the spin axis. These are conditional lower bounds on the pure directions, distinct from the optimized quotient lengths."
- Note: TO_FIX D-14 sets 4.3 l.564 against l.487; the page calls the second pair "conditional lower bounds on the pure directions, distinct from the optimized quotient lengths", so the two are not two values of one number, and neither is a fixed value. 4.3 l.565: "Multiplying the speed and every radius by the same positive factor leaves all the frequencies invariant."

### INT-005: the numbers of Article 4.1's metric: α, p, q, m

- What: the numbers of the inverse metric M = αI₁₂ + YYᵀ, Y = (0, D, m/2), D = diag(r) − mI₃, r = (0, p, q) of 4.1 (GEOM N15b).
- Inventory id: F-INT-05
- Kind: numbers
- Where it enters: 4.1 l.287 to 294; GEOM N15b; 4.2 l.446 and l.482.
- State: FIXED ON FILE, NOT RE-CHECKED
- Value: α = 12/73; p = √(506² − 1); q = √(140,098² − 1); m = (p + q)/3 (4.1 l.287 to 290). GEOM N15b: YᵀY = (961757576262 − 46·√5025314059104105)/36 exactly, with p² + q² = 19627705638 and p²q² = 5025314059104105, and 26624907266 < YᵀY < 26624907267. 4.1 l.317: "m ≈ 46,868".
- Uncertainty: not stated on file. The four values are exact expressions of the rounded targets 506 and 140,098 (4.1 l.240: "We use the rounded triple (1, 506, 140,098) as the target of an inverse problem."); the uncertainties of the inputs (OBS-072) are not carried into them.
- Unit: pure number (4.1 l.341: "Set κ = 1 so that frequencies are expressed in X units.")
- Fixed by: OBS-072, THROUGH A MODEL: the running Yukawa values in the modified minimal subtraction scheme at 1 TeV (OBS-072's Kind), read through the page's comparison premise (4.1 l.240): "Take ω = κX with a common positive constant κ." The fit (4.1 l.240): "Dividing by the up value gives (1, 505.6911, 140,097.5610) for the up sector. We use the rounded triple (1, 506, 140,098) as the target of an inverse problem." α makes the lowest up value one (l.287: "Set α = 12/73 to make this one."); p and q come from 506 and 140,098 (l.288); m follows (l.290). The page: "Two input ratios have fixed two continuous parameters." (l.294); "The target fixes the overall unit and two continuous shape parameters." … "No down-type value enters the fitted inverse metric." (l.461). So two numbers, p and q, come from two ratios of the three up-type values of one table.
- The files say: 4.1 l.287: "Set α = 12/73 to make this one."; l.288: "r = (0, p, q), p = √(506² − 1), q = √(140,098² − 1)."; l.290: "m = (p + q)/3, D = diag(r) − mI₃,"; l.294: "Two input ratios have fixed two continuous parameters. Choosing the lightest rate to vanish and taking both other roots positive are design choices. The construction works for any ordered ratios above one, so agreement within the up sector has no independent predictive content."
- Test on file: the down-type values of OBS-072, held out (4.1 l.240: "The down values enter only after the fit."): 4.1 l.306: "The predicted highest-to-lowest down ratio is 1.00725. The comparison gives 1,037.78. Fitting the unrounded up inputs still gives a down ratio below 1.008." Predictions not compared with a reading, 4.2 l.446: "The spin-3/2 partner of the lightest up mode would have frequency √(109/73) ≈ 1.222. The neutral spin-one singlet has frequency √(24/73) ≈ 0.573. Neither number was fitted."
- Note: no file makes this metric the Geometry's (INT-003, FILES DISAGREE; TO_FIX D-08 and D-23). 4.1 l.316: "It gives no absolute internal length." On the held-out test: the down-type values were kept out of the fit, and they are not a separate observation from the up-type values. Both come out of one calculation in the source, from shared inputs and the same running (OBS-072, read at full text on 18 December 2026). The page's test stands as printed; what it tests against is a second set of evolved values, not a second reading.

### INT-006: the internal wave speed v

- What: v, the internal wave speed in the site's rest frequency ω_j = v√λ_j/R (9.2 l.387); and SPEED-C, v_a = C for an internal speed (OG X-l).
- Inventory id: F-INT-06
- Kind: a number
- Where it enters: GEOM N13a (with the lengths R); OG X-l (l.628); 4.3 l.248, l.487, l.563 to 565, l.757; 4.5 l.241; L2M l.310, l.323, l.408 and 409; INT-004, INT-028.
- State: NOT FIXED
- Would be fixed by: OG X-l (l.628): "an internal speed registered on the same rulers and clock as C" (SPEED-3 A-MEASURE; DO-12). INV section 4: DO-12 "It would register AN-3 and the internal speeds." none on file.
- The files say: OG X-l (l.628): "SPEED-C, v_a = C for an internal speed (relation)", "NOT FIXED", "a HINT (msg_860), a named hypothesis (`SpeedC`)", "Rests on it if adopted: every internal size from its frequency (`indexed_inverses`)." The pages take examples: 4.3 l.487 "At v = c the electron alone gives at least 1.158 pm per radian for the electric direction."; 4.3 l.564 "For v = c and E₀ = 10 meV it gives R_S ≈ 17.1 μm per radian."; 4.3 l.757 "At v = c even x = 1 eV needs at least 139 nm per radian."; L2M l.323 "Assume c and v are fixed positive speeds and that there is no frequency offset."; 4.5 l.241 names "a common internal wave speed v_int" with no value.
- Note: 4.1 l.279 takes the common wave speed into the units; that sentence holds a refused word and is not quoted here. 4.3 l.565: "Multiplying the speed and every radius by the same positive factor leaves all the frequencies invariant."

### INT-007: the values and the kind of the wave

- What: the set V of values of the wave Φ and its kind: real, complex, χ-twisted complex on G, or a complex one-form with a twist (GEOM N16a, N17a to N17d).
- Inventory id: F-INT-07
- Kind: a choice among four
- Where it enters: GEOM N16a, N17d; every wave of the site's pages; INT-008, INT-021.
- State: FILES DISAGREE
- The files say: GEOM N17d (l.312): "(NOT FIXED). The values and the kind of the wave: real (a, its first sentence); complex (b; Article 4.1 line 250 / 63 also speaks of "the complex scalar functions"); a χ-twisted complex function on G (c); a complex one-form with a twist (d). The site uses each in a different place, and S3 does not choose." The four places (GEOM S17; TO_FIX D-24): (a) 9.2 l.412 "Use a real scalar Φ or one real component of a free complex scalar."; (b) 4.3 l.238 "A scalar assigns a single complex number to a point."; (c) 4.3 l.300 "Allow a single flat complex line with return rule F(gh₁) = ζ⁻¹F(g) and F(gh₂) = F(g)."; (d) 9.2 l.345 "Choose one complex scalar F and one complex one-form β."
- Note: GEOM N17c (l.308): "If χ ≠ 1, a χ-twisted F that is also unchanged by H is zero. For every χ, |F| is unchanged by H, so |F| is a map on G/H."

### INT-008: the return phase χ of each wave

- What: the homomorphism χ : H → U(1) with F(gh) = χ(h)·F(g): whether the wave is unchanged on every return (χ = 1) or twisted; nine choices, χ(h₁) = x and χ(h₂) = y with x³ = y³ = 1 (GEOM N17a, N17b).
- Inventory id: F-INT-08
- Kind: a choice among nine
- Where it enters: GEOM N17a to N17c, N17e, N18b, section 11 item 7; 9.2 l.345; 4.3 l.300; 4.6 l.270 and 271.
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: GEOM section 11, item 7 (l.434): "Not stated: which closed paths the wave must close on (the trip domain; in the standing-wave file `premise_standing_wave\STANDING_WAVE_AXIOM_MATH_UNDER_EACH_SENTENCE_v0.2.md` it is N9a, NOT FIXED there), and whether the wave is unchanged on every return (χ = 1) or twisted (N17d)." The pages choose per wave: 9.2 l.345 "Take F unchanged on both returns. Take β unchanged on h₂ and multiplied by ζ⁻¹ on h₁."; 4.6 l.271 "R_h₁* F = F, R_h₁* β = ζ⁻¹β"; 4.3 l.300 "F(gh₁) = ζ⁻¹F(g) and F(gh₂) = F(g)".
- Note: 4.6 l.274 says that its choice of paths, waves and definition is a model premise; that sentence holds a refused word and is not quoted. GEOM N17c: the reading of 9.2's twist of β as R_h*β = χ(h)·β "is this file's; the page does not write it."

### INT-009: the closed paths the wave must close on (the trip domain)

- What: the set Λ of closed paths of the Geometry (joint trips) on which the wave must close (SW N9, N9a).
- Inventory id: F-INT-09
- Kind: a set
- Where it enters: SW N9, N9a; GEOM section 11 item 7; GEOM N11c, N11d; PTH-012; row F-GRN-03 (part B).
- State: NOT FIXED
- Would be fixed by: TO_FIX row F-GRN-03 quotes the Granularity object file, row K-Q.5, as naming "EP-12's deciding observation; OC-6, Lee et al. 2002" (OBS-004, OBS-005), and OG X-n as naming "the sentence on free fractional-charge searches". INV section 2 on Lee et al. 2002 (OBS:150): "CONFINE-1 (CONF-O1 `search_yield`, CONF-E3); the thirds' closing (gap 17); TURN-Q; D-JOINT. The searches agree with the closing, and a finite count gives no lattice theorem (AUDIT_B)."
- The files say: SW N9a (l.86): "(NOT FIXED). The set Λ: which joint trips are closed paths of the Geometry." GEOM section 11, item 7 (l.434): "NOT STATED ON FILE, in part: which closed paths go round more than one internal space. For the three factors: stated on the site (9.1 line 328, 9.2 line 351, Article 4.3 line 297 / 111) and proved here (N11c, N11d). Not stated: which closed paths the wave must close on". GEOM N11d (l.218): "So a closed path of G/H whose lift does not close in G moves in at least two of the three factors."
- Note: the same set is row F-GRN-03 (part B) and row F-PTH-12 (PTH-012).

### INT-010: the winding n and the labels of each particle sector

- What: the electric winding n (n = 3Q/e) and the labels k, j, (a, b) given to each sector: for the quarks the pair n = −1 and n = +2, for the leptons n = −3 and n = 0.
- Inventory id: F-INT-10
- Kind: discrete labels
- Where it enters: GEOM N18b (copies only for n ≡ 2 mod 3), N27b; 4.4 l.237 and 241; 9.2 l.361; 4.6 l.305 to 311; 4.3 l.612.
- State: GIVEN BY THE MATHEMATICS
- Value: quarks: k = −1, n = −1 + 3r with r = 0: "weights −1 and +2, hence charges −⅓ and +⅔ in units of e" (4.4 l.241); leptons: n = −3 and n = 0 (4.3 l.612; 4.6 l.306, the pair (−3, 0) with charges (−1, 0))
- Derived in: 4.4 l.237: "This fixes k = −1 and permits every n = −1 + 3r with integer r."; 4.4 l.241: "This forces r = 0. The lower and upper waves have weights −1 and +2, hence charges −⅓ and +⅔ in units of e. The next pair (+2, +5) closes perfectly, but on two axes the labels (1, 2) cost five instead of one. This comparison uses no mass data."; 9.2 l.361: "Minimizing m² + (m + 1)² allows only m = −1 or 0 on every component. Thus r = 0, giving charges −e/3 and 2e/3. The minimization is an extra selection rule."; 4.6 l.311: "We supplied the integer return, a one-unit weak step, and a minimum over the pair. No measured mass, electric root or preferred colour representation entered." It uses H (INT-001), n = 3Q/e (INT-011), the one-unit weak step (4.6 l.273: "Assigning weak partners to that step is a premise.") and the minimum (INT-022, a model premise).
- The files say: 4.3 l.612: "In the convention n = 3Q/e, with e positive, the three charged leptons have n = −3 and the three neutrinos have n = 0."; 4.2 l.308: "An electron has n = −3 and is a colour singlet [5]." ([5] is the PDG, TO_FIX section 2.2.)
- Test on file: 2.6 section 01: "Put the measured electric charges of the up and down quarks in a sealed envelope."; section 03: "We can open the envelope. The results agree with the standard up-type and down-type assignments. [1]" The inventory has no row for the assignments of 2.6's [1].
- Note: the lepton labels of 4.2 l.308 and 4.3 l.612 are read from the observed charges (4.2 cites the PDG); 4.6's table (l.305 to 309) lists the lepton pair among the candidate pairs its calculation gives. TO_FIX's words "no particle data" hold for the quark pair (4.4 l.241; 4.6 l.311). 2.6's first route takes "the observed assignments of the electron and its neutrino" (section 01).

### INT-011: the unit of the electric label, n = 3Q/e

- What: the convention n = 3Q/e between the electric winding n and the charge Q, e the positive elementary charge.
- Inventory id: F-INT-11
- Kind: a convention
- Where it enters: GEOM section 0, S2 DIFFERENCE (5); 4.2 l.257; 4.3 l.274, l.612; 4.4 l.237; 2.5 section 04; 2.6 section 03.
- State: SET BY A PREMISE
- Value: n = 3Q/e
- Premise: a convention that the files call a choice: 4.2 l.257: "We adopt n = 3Q/e, where e is the positive elementary charge. This convention fixes the unit and sign of the circle generator."; 2.5 section 04: "In the second expression we use the series convention that three winding units equal one positive elementary charge. That normalisation is a choice."; 2.6 section 03: "The factor three in n = 3Q is a choice of units."
- The files say: GEOM section 0 (l.38): "in the quoted n = 3Q/e it is the positive charge unit, which is not part of the mathematics here." GEOM S2, DIFFERENCE (5) (l.73), quoting 9.2 l.347: "Write the electric factor as exp(−inθ), with n = 3Q/e and e the positive charge unit."
- Note: the unit of charge e is row F-UNI-08 (part B); AN-8 (AN l.94) labels its reference: "The reference: UNTRACED (QS-10B), IMPORT (AS-P02)." Which quantity the circle carries is INT-012 (FILES DISAGREE).

### INT-012: what the U(1) circle carries: electric charge or hypercharge

- What: whether the U(1) factor of G is the electric circle or the hypercharge circle.
- Inventory id: F-INT-12
- Kind: a choice of two
- Where it enters: GEOM S7 to S9 (9.1 "U(1)_electric", 9.2 "U(1)_charge"); 2.5 section 04; 2.6 sections 01 to 03.
- State: SET BY A PREMISE
- State before: FILES DISAGREE
- Value: electric charge.
- Premise: axiom A2 as the author approved it on 18 December 2026 (msg_2160, msg_2162): "1 for electric charge".
- Settled for now: accepted by the author on 18 December 2026 (msg_2170), on the lead's suggestion. The approved wording is taken strictly. Article 2.6 uses the same circle for hypercharge; that route is then not the Geometry's as approved. The article is not changed; rebuilding its route waits on the author's word.
- The files say: 2.6 section 02: "For a single construction across the transition, use the abelian circle for the integer hypercharge weight y in the unbroken theory." … "It is a modelling choice about the common geometry."; 2.6 formula (1), as TO_FIX section 2.8 gives it: "y = 3Y_W, t = 2T_W³, n = 3Q, 2n = 3t + y"; TO_FIX D-16, from 2.6: "y_h = 3", "y_q = 1", "y_u = 4", "y_d = −2". Against: 2.5 section 04, an electric circle: "In the second expression we use the series convention that three winding units equal one positive elementary charge."; TO_FIX D-16, from 2.5: "YW=1/3" for the left quark doublet, right-handed "4/3 and −2/3". 2.6's own second route (section 03): "Replace the hypercharge circle by an electric angle φ and impose two extra identifications on the product of spin, colour and electric spaces." 9.1 l.324 and 326 (GEOM S7): "U(1)_electric"; 9.2 l.340 (GEOM S9): "U(1)_charge".

### INT-013: the normalization of the generators

- What: the normalization 2 tr(T_iT_j) = δ_ij of the generators, and which generator of U(1) is the electric direction (i or i/√2).
- Inventory id: F-INT-13
- Kind: a convention
- Where it enters: GEOM N13a, N13a′, S13 to S15 DIFFERENCE (4); 4.1 l.279; 4.3 l.267, l.274; L2M l.332, l.466.
- State: FILES DISAGREE
- The files say: GEOM N13a (l.246): "The electric direction is the generator i itself, with θ in radians, as Article 4.1 line 279 / 92 has it ("give the electric angle unit weight"); the normalization 2 tr(TT) = 1 is used for spin and colour only." 4.1 l.279: "Normalize Hermitian spin and colour generators by 2 tr(T_αT_β) = δ_αβ in each defining representation, and give the electric angle unit weight." GEOM S13 to S15, DIFFERENCE (4) (l.275): "S14 normalizes "the Hermitian generators by 2 tr(T_iT_j) = δ_ij in each defining representation". Read literally for U(1), this gives the generator 1/√2, a unit generator i/√2 of length R_E per unit of its parameter, and, for the Laplacian of that metric, the harmonic e^{inθ} the value n²/(2R_E²). N13a takes the generator i itself, which gives n²/R_E², the term the site writes (Article 4.3 line 274 / 88; N13a′(ii); v0.4: the Laplacian named)." L2M l.466: "For the fundamental SU(3) representation this metric is one sixth of the previous metric, giving ρ = 9/2 and the same 9/40 threshold." (TO_FIX D-15.)

### INT-014: the equation of the wave and the frequency read as a rest energy

- What: the equation the wave obeys on G/H (and on E × G/H), and the identification of an internal frequency ω with a rest energy, mc² = ℏω.
- Inventory id: F-INT-14
- Kind: a function
- Where it enters: GEOM S1 and S16, DIFFERENCE; every frequency of the site's pages; INT-005, INT-015, INT-017, INT-018, INT-019, INT-028.
- State: FILES DISAGREE
- The files say: GEOM S16, DIFFERENCE (3) (l.295): "How Φ changes with X is given on the site by a free wave equation (9.2 line 413; Article 4.1 line 283 / 96; Article 4.3 line 252, where the linked copy, line 66, writes y for the internal point). That equation is not part of the Geometry, and it is not taken up here (v0.2: the site calls it a "law", which marks a gap; S1, DIFFERENCE)." The pages use different equations (TO_FIX D-25): 4.1 l.279, a free scalar equation with the Laplacian of the metric (the sentence holds a refused word and is not quoted); 4.1 l.283 "(∂_t² − c²∇_x² + ℒ_q)Φ = 0, ℒ_qf_j = ω_j²f_j." and l.285 "E² = c²|p|² + ℏ²ω_j², m_jc² = ℏω_j."; 4.3 l.248 "mc² = hf = ℏvκ and λ_eff = 2π/κ = v/f." with l.249 "Equating that frequency to a geometric vibration with common speed is one trial law."; 4.3 l.399 to 808, the Hodge, rough, directional and three-scalar forms, among them l.782 "K_n = X + (n²/9)Y." and l.800 and 801 "ℏ²∂_t²F + U F = 0," "U = (4/3)X S² + Y q² + γC²I₃."; 4.4 l.299 "K = 𝒟^†𝒟, ℏ² ∂_t²Φ + KΦ = 0 (at rest)."; 4.4 l.377 "K_Λ = 𝒟^†𝒟 + Λ²P."; 4.6 l.335 "𝒮 Ψ = (A + B + D) Ψ = 0, upper partner = T Ψ."; 4.6 l.776 to 798, a fourth-order equation (TO_FIX's place; not quoted here); L2M l.249 "mc² = ℏω₀"; L2M l.333 "ω_r² = n²ν_E² + j(j + 1)ν_S² + C(a,b)ν_C²,C(a,b) = (a² + ab + b² + 3a + 3b)/3."
- Test on file: 4.5 l.257: "Using the tabulated W and Z mass parameters, 80.3625 and 91.1879 GeV in units with c = 1, gives approximately −1,857 GeV². The sign rules out this common free scalar law even if we reserve the neutral row entirely for the Z." (OBS-071); 4.3 l.453 to 455: "f_highest / f_middle ≤ √(37/7) ≈ 2.299 (rough law)", "f_τ / f_μ ≈ 16.82 (charged data)", "No common rescaling can repair the discrepancy." (OBS-069); 4.1 l.306 (INT-005).
- Note: the pages' word "law" (4.3 l.249, 4.5 l.257) marks a place where something is not understood (GEOM S1, DIFFERENCE).

### INT-015: the quark stiffness matrices A and B of Article 4.4

- What: A = diag(a₁, a₂, a₃) and B = V diag(b₁, b₂, b₃) V^† on the copy index z, the positive square roots of the up-type and down-type squared-energy matrices, realized on one scalar function through 𝒟 = [(N + 1)ℛ(A) + (2 − N)ℛ(B)]/3 (4.4 l.287 to 298).
- Inventory id: F-INT-15
- Kind: tables
- Where it enters: 4.4 l.286 to 309; INT-014 (K = 𝒟^†𝒟); INT-020.
- State: FIXED ON FILE, NOT RE-CHECKED
- Value: A = diag(a₁, a₂, a₃), B = V diag(b₁, b₂, b₃) V^† (4.4 l.287 and 288), with a and b proportional to X = 10⁶y: u 6.15, c 3,110, t 861,600; d 13.5, s 268, b 14,010 (4.4 l.258 to 263; 4.1 l.237 and 238); V the CKM matrix with θ_12 = 0.22704, θ_23 = 0.04275, θ_13 = 0.00377, δ = 1.139 (radians; 4.4 l.316 to 318); "B₁₃/E_∗ ≈ 19.65694 − 47.83528i" (4.4 l.309)
- Uncertainty: the inputs as printed: "6.15 ± 0.14", "3,110 ± 50", "861,600 ± 4,300", "13.5 ± 0.2", "268 ± 3", "14,010 ± 90" (4.1 l.237 and 238; 4.4 l.258 to 263); "0.22704 ± 0.00082", "0.04275 ± 0.00042", "0.00377 ± 0.00008", "1.139 ± 0.023" (4.4 l.318). 4.4 l.265: "We use the published central entries throughout." No uncertainty is printed for B₁₃/E_∗.
- Unit: energy in the unit E_∗ (4.4 l.309: "Take energy unit E_∗ so the input numbers are X = 10⁶y."); angles in radians
- Fixed by: OBS-072, THROUGH A MODEL: the modified minimal subtraction scheme at 1 TeV; 4.4 l.265: "The authors use 2024 PDG inputs, quark mixing information from UTfit and two-loop Standard Model evolution above the Z scale." 4.4 l.286: "For the running-parameter comparison take them proportional to the six X values at the same scale."; l.308: "Taking V to be the Cabibbo–Kobayashi–Maskawa (CKM) matrix fits the complex overlap, including its phase." Six values and four mixing parameters of one table go in, and the matrices hold them by construction (l.302: "At n = −1 the first term vanishes and the second gives B. At n = 2 the reverse happens and we obtain A. This works even when A and B fail to commute.").
- Test on file: 4.4 l.331 to 333: "J = Im(V_udV_csV_us^*V_cd^*)" "= c_12c_23c_13²s_12s_23s_13 sin δ ≈ 3.2063 × 10^−5." "Table 2 separately reports J = (3.23 ± 0.08) × 10^−5. The calculation lies within that interval. This is a check on the fitted parameters and conventions." (the same table, OBS-072)
- Note: 4.4 l.361: "The quotient supplies the copy count, while the six levels and the relative basis enter the coefficients explicitly." 4.4 l.308: "With degenerate energies the basis within a repeated level remains a choice." The calculated moduli (4.4 l.326 to 328, "Only the display is rounded.", l.323): u 0.974330, 0.225093, 0.003770; c 0.224955, 0.973432, 0.042737; t 0.008744, 0.042002, 0.999079. E_∗ has no value in a physical unit (INT-016).

### INT-016: the conversion from X to an energy or a frequency (E_∗ of 4.4, κ of 4.1)

- What: the conversion of the dimensionless X = 10⁶y into an energy or a frequency in a physical unit: E_q = E_∗X_q (4.4 l.266) and ω = κX (4.1 l.240).
- Inventory id: F-INT-16
- Kind: a number
- Where it enters: 4.4 l.266, l.309; 4.1 l.240, l.341; INT-005, INT-015.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it.
- The files say: 4.4 l.266: "Set the model energy target E_q = E_∗X_q with the same positive energy unit E_∗ for all six."; 4.4 l.309: "Take energy unit E_∗ so the input numbers are X = 10⁶y."; 4.1 l.240: "Take ω = κX with a common positive constant κ."; 4.1 l.341: "Set κ = 1 so that frequencies are expressed in X units."
- Note: within each page E_∗ and κ are set to one in X units (the sentences above); no value in a physical unit is printed. 4.6 l.542: "No on-shell mass is obtained by multiplying these running numbers by an unrelated low-energy vacuum scale."

### INT-017: the added energy scale Λ of Article 4.4

- What: Λ > 0 in K_Λ = 𝒟^†𝒟 + Λ²P, P = (J² − ¾)² + (C₂ − 4/3)² + [(N + 1)(N − 2)]² (4.4 l.375 to 377).
- Inventory id: F-INT-17
- Kind: a number
- Where it enters: 4.4 l.375 to 382.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. 4.4 l.383: "The question of why higher excitations would be physically absent remains open."
- The files say: 4.4 l.375: "Introduce one additional energy scale Λ > 0 and change the law to"; l.377: "K_Λ = 𝒟^†𝒟 + Λ²P."; l.382: "Every scalar mode outside the selected subspace has energy at least 5Λ/4. Choose Λ above four fifths of the heaviest fitted energy." … "Its separation is adjustable."
- Note: the word "law" in l.375 marks a place where something is not understood.

### INT-018: the lepton constants of Article 4.3

- What: ρ, X, Y of the directional-stiffness form, ℰ[F] = (4ρ/3) Σ_j ‖D_jF‖² + ⟨Z, (X − ρI)Z⟩ + (1/9)⟨∂_θF, diag(Y₁, Y₂, Y₃, Y₃) ∂_θF⟩ (4.3 l.779 and 780); and γ, X, Y of the three-scalar form, U = (4/3)X S² + Y q² + γC²I₃ (4.3 l.801); with the unitary matrix V in each.
- Inventory id: F-INT-18
- Kind: numbers and tables
- Where it enters: 4.3 l.779 to 808; INT-014; INT-020.
- State: FIXED ON FILE, NOT RE-CHECKED
- Value: directional stiffness: "Y = U†(C − N)U, X = U†N U" (4.3 l.785), with "C = diag(E_e², E_μ², E_τ²) and N = V diag(E₁², E₂², E₃²) V†" (l.784), "0 < ρ < the smallest eigenvalue of X" (l.781), the page's script "rho=D('1e-5')"; three scalars: "X = V diag(x₁², x₂², x₃²) V†," "Z = diag(E_e², E_μ², E_τ²), Y = Z − X." (l.804 and 805), "Here γ is positive" (l.802)
- Uncertainty: not stated on file for the constants; the charged rest energies carry "0.51099895069(16)", "105.6583755(23)", "1776.93(9)" MeV (OBS-069)
- Unit: energy squared (4.3 l.781: "All three coefficients have energy-squared units."; l.802: "all in units of energy squared"); the unit of the script's ρ is not stated on file
- Fixed by: OBS-069 (the three charged rest energies) and OBS-073 (the splittings and the mixing matrix), THROUGH A MODEL: OBS-069, not stated on file which; OBS-073, NuFIT 6.1's fit ("See Esteban et al., JHEP 12 (2024) 216 for the fit methodology."). 4.3 l.784: "Choose any positive neutrino spectrum from the data family whose largest energy ε is below the electron’s, and any unitary matrix V."; l.786: "Taking V to be the observed mixing matrix thus reproduces the relative basis by construction."; l.808: "This construction fits six energies by introducing them into the kinetic coefficients." Six energies and one mixing matrix go in; the lightest neutral energy and the ordering (INT-024), U, ρ and γ are choices.
- The files say: 4.3 l.820: "The six energies and a mixing matrix can be fitted. Extra spin states remain."; l.808: "It explains neither their values nor the visibility of the extra waves."
- Note: consequences the page draws, with no reading compared: l.792 "Consequently at ε ≤ 1 eV there is an additional spin-3/2 charged wave within 7.83 × 10⁻⁶ eV of each fitted charged energy, using the conservative denominator E_e."; l.807 "At ε ≤ 1 eV this puts an extra spin-3/2 wave within 3.92 × 10⁻⁶ eV of each charged energy." 4.3 l.781 calls the form "a new nonnegative wave law"; the word marks a place where something is not understood.

### INT-019: the lengths a, b, c₀ and η of the lepton directions

- What: the lengths of ds² = a²(σ₁² + σ₂²) + b²(σ₃ + η dθ)² + c₀² dθ² (4.3 l.399).
- Inventory id: F-INT-19
- Kind: numbers
- Where it enters: 4.3 l.399 to 407.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. 4.3 l.406: "Changing the lengths cannot fix either problem."
- The files say: 4.3 l.400: "Here a, b and c₀ are positive lengths per radian and η is real."; l.405: "κ² = λ + q_n², λ + q_n², μ + q_n²."
- Test on file: 4.3 l.406: "The gap μ − λ = b²/a⁴ + 1/(2a²) is positive and independent of charge. Two charged leptons would have identical masses. Two neutrinos would also coincide, leaving only one independent nonzero squared-mass gap." against the three distinct charged rest energies (OBS-069).

### INT-020: the mixing matrix on the copy index

- What: an invertible complex 3 × 3 matrix M on the copy index, w′_k = Σ_j M_jk·w_j, unitary when both bases are orthonormal (GEOM N27c); on the site U_u†U_d (9.2 l.402).
- Inventory id: F-INT-20
- Kind: a table
- Where it enters: GEOM N27c, N27d; 4.4 l.305 to 318; 4.3 l.693, l.784 to 786; 4.6 l.540, l.543; INT-015, INT-018.
- State: NOT FIXED
- Would be fixed by: the pages take it from observation as an input: 4.4 l.308: "Taking V to be the Cabibbo–Kobayashi–Maskawa (CKM) matrix fits the complex overlap, including its phase." with θ_12, θ_23, θ_13, δ of OBS-072 (4.4 l.316 to 318); 4.3 l.786: "Taking V to be the observed mixing matrix thus reproduces the relative basis by construction." with NuFIT 6.1 (OBS-073; 4.3 l.693; 4.6 l.543).
- The files say: GEOM N27d (l.490): "(NOT FIXED). Which matrix. 9.2 line 402: "Their numerical mixing and the energies are inputs." No file fixes the entries of the mixing matrix, or the two bases, from the Geometry." 4.4 l.316 to 318, the cells of the table "Mixing angles and CP phase in radians, with the source’s 1σ intervals.": θ_12 "0.22704 ± 0.00082", θ_23 "0.04275 ± 0.00042", θ_13 "0.00377 ± 0.00008", δ "1.139 ± 0.023".
- Test on file: the J check of INT-015 (4.4 l.331 to 333).
- Note: GEOM S27, DIFFERENCE (3) (l.496): "N27c is a change of basis: it writes the same wave in other coefficients and changes nothing. A map that changes the wave from one copy to another is a different thing; no file of the Geometry states one, and N27c does not give it." GEOM N27c (l.488): "The page's T, which is to identify the two, is not defined in this file, so whether the two bases are bases of one space W is not stated here."

### INT-021: the number of copies of the Geometry

- What: how many copies (the dimension of the copy space W) the Geometry has as a whole.
- Inventory id: F-INT-21
- Kind: a number
- Where it enters: GEOM N18b, N27b, N27e; 4.1 l.274; 4.3 l.244, l.816 to 820; 4.6 l.327; 4.5 l.403.
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: GEOM N27e (l.492): "(NOT STATED ON FILE). How many copies the Geometry has. The site finds three in two sectors: the scalar sector of N18b ("The choice of H supplies three copies.", Article 4.1 line 274 / 87) and the lepton sector of twisted one-forms ("exactly three independent spin-½ patterns survive at each lepton charge with the chosen return phase", Article 4.3 line 239 / 53). In the scalar sector with n not ≡ 2 (mod 3) there are none (N18b). The kind of wave is NOT FIXED (N17d), and no file states one number of copies for the Geometry as a whole." 4.6 l.327: "We have three copies per allowed lepton charge." 4.3 l.244: "Permit a response along colour while keeping the wave unchanged under physical colour rotations, and the count rises from three to eleven." 4.3 table l.816 to 820, by kind of wave: "Ordinary scalar" 0; "Scalar with one chosen phase" 1; "One-form, same phase, colour invariant" 11; "Also zero response in all eight colour directions" 3; "Same three profiles with direction-dependent stiffness" 3.
- Test on file: 4.5 l.403: "If all eleven were light neutrinos with full weak coupling, they would produce over three times the measured invisible width." … "The experiment distinguishes the coupling strengths, but leaves that choice of geometry open." (OBS-088)

### INT-022: the definition of "elementary"

- What: the waves the pages call elementary: the lowest compatible joint internal harmonics of a particle and its weak partner.
- Inventory id: F-INT-22
- Kind: a choice
- Where it enters: 4.2 l.496; 4.3 l.245; 4.6 l.236, l.274; INT-010.
- State: SET BY A PREMISE
- Value: "the lowest compatible joint internal harmonics" (4.2 l.496; 4.3 l.245; 4.6 l.236)
- Premise: 4.2 l.496, "The definition used in Article 4.6.": "Requiring all three and keeping the complete minimizing space is a model premise." 4.6 l.274 says the same of its choice of paths and of this definition; that sentence holds a refused word and is not quoted.
- The files say: 4.6 l.236: "In this model, elementary matter consists of the lowest compatible joint internal harmonics."; 4.3 l.245: "In this model we give that name to the lowest compatible joint internal harmonics of a particle and its weak partner."; 9.2 l.361: "The minimization is an extra selection rule."
- Note: 4.3 l.794: "The definition of elementary matter leaves the physical status of higher excitations open."

### INT-023: the lepton orientation and the sign of the chirality

- What: the numbers r₋, r₊ of the lepton orientation, and the sign s of the charged current (left-handed or right-handed branch).
- Inventory id: F-INT-23
- Kind: choices
- Where it enters: 4.6 l.374, l.412, l.431 to 433.
- State: FIXED ON FILE, NOT RE-CHECKED
- Value: r₋ = 3, r₊ = 0 (4.6 l.374); the left-handed branch, "giving the charged-current projector (1 − γ₅)/2" (4.6 l.433); "Measured ratio ≈ 1.97 Left ≈ 1.97 Right ≈ 0.55." (l.432)
- Uncertainty: exact for r₋ and r₊ (whole numbers); for the ratio, not stated on file (4.6 l.433: "This comparison uses central values to discriminate two pure choices. It cannot exclude every small additional current.")
- Unit: pure number
- Fixed by: OBS-045, THROUGH A MODEL: not stated on file which (the inventory); the page reads it through "σ(P)/σ(0) = 1 − sP", "Neglecting electron mass" (4.6 l.431). 4.6 l.433: "The observed slope chooses the left-handed branch, giving the charged-current projector (1 − γ₅)/2." … "Its orientation is an observation." r₋ and r₊ come from mathematics, 4.6 l.374: "9(⅙) − ½r₋ + ½r₊ = 0, r₋ + r₊ ≤ 3." and "r₋ = 3, r₊ = 0." (from the mixed anomaly, as TO_FIX gives it).
- Note: 4.6 l.412, the place TO_FIX names as the test: "This independent test holds the observed lepton charges fixed. It relaxes the common handedness assumed in the preceding count." It introduces the H1 comparison of l.431 to 433, the same reading that fixes the sign; no second reading is on file.

### INT-024: the neutrino option, the ordering and the lightest energy

- What: Dirac or Majorana neutrinos; the ordering of the neutral rest energies (normal or inverted); the lightest neutral rest energy.
- Inventory id: F-INT-24
- Kind: choices and a number
- Where it enters: 4.6 l.527, l.543; Inputs.json; 4.3 l.672 to 685; INT-018.
- State: FILES DISAGREE
- The files say: 4.6 l.527: "Choose the Dirac neutrino option here."; 4.6 l.543: "As one low-energy example, choose normal ordering and a lightest rest energy 10 meV. With the Article 4.3 splittings the masses in meV are approximately 10.00, 13.24 and 51.10." … "The lightest value and ordering are choices."; Inputs.json: "assumptions": "Dirac, normal ordering, lightest mass chosen", "m1_eV": 0.01. Against (TO_FIX D-18): 4.0 l.370: "Try the two possible orderings."; 4.3 keeps both orderings: l.669, cells "Normal (NO), Δ_31" and "+2.511 × 10^−3"; l.670, cells "Inverted (IO), Δ_32" and "−2.483 × 10^−3"; l.677 "Illustration with x = 10 meV in each ordering."
- Test on file: 4.3 l.716: "Effective beta endpoint energy 13.39 meV. Below the 450 meV comparison limit." (OBS-062; 4.3 l.688: "The KATRIN Collaboration, Science 388 (2025) reports E_β = m_βc² < 0.45 eV at 90% confidence.")

### INT-025: the response of the whole (inertia) as mathematics

- What: "the response of the whole" as mathematics of the Geometry: what "the whole" is, as a set of waves or of points, and what responds to what.
- Inventory id: F-INT-25
- Kind: a definition
- Where it enters: GEOM N18c, N27f, section 11 item 10; A2 as approved (GEOM S27).
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: GEOM N27f (l.494): "(NOT STATED ON FILE). "The response of the whole" as mathematics: what "the whole" is, as a set of waves or of points, and what responds to what. Looked for in: the pages listed at the head of section 11 (see N18c). The only formula the pages read give for inertia is "For a closed massive whole use m = E_rest/C², including binding once." (9.2 line 320); it is not mathematics of the Geometry, and this file does not use it."

### INT-026: mathematics for the last two attributes of A2's earlier list

- What: mathematics of the Geometry for the last two attributes of A2's earlier list (9.1 l.328: "require response laws").
- Inventory id: F-INT-26
- Kind: a definition
- Where it enters: GEOM N18a, N18c, section 11 item 10; GEOM S27, DIFFERENCE (5).
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: GEOM section 11, item 10 (l.440): "NOT STATED ON FILE: mathematics of the Geometry for inertia and for the two couplings ("the response of the whole", "response laws"; N18c; v0.2: the word "laws" there marks a gap)." GEOM N18a (l.332): "None of them belongs to flavour, inertia or the last two attributes of A2's list." GEOM S27, DIFFERENCE (5) (l.496): "The wording leaves out the last two attributes of the earlier list of A2. The mathematics has nothing for them either (N18a, N18c)". 9.2 l.321 (GEOM S19): "Free fall and the external source still require their own laws."
- Note: the full sentence of 9.1 l.328 on these two attributes is not quoted here (see the hand-back). The words "laws" mark a place where something is not understood.

### INT-027: a mathematical meaning of "encoded" and of "carried by"

- What: a definition, as mathematics, of "encoded" (A2 of the register) and of "carried by" (A2 as approved on 18 December).
- Inventory id: F-INT-27
- Kind: definitions
- Where it enters: GEOM section 11 item 9; N26c; S2 DIFFERENCE (5).
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: GEOM section 11, item 9 (l.438): "NOT STATED ON FILE: a mathematical definition of "encoded" in A2." GEOM N26c (l.470): "(NOT STATED ON FILE). A mathematical meaning of "carried by". On the site, the numbers of charge, spin and colour describe how the wave depends on the internal point (S2, DIFFERENCE (5); dimensions line 228). No file defines "carried by" further."
- Note: GEOM N26a and N26b give the split 1 + 3 + 8 of the internal directions at each point; GEOM S26, DIFFERENCE (4): "no mathematics here links the names to the subspaces (N26c)".

### INT-028: the first colour frequency ω₀ and the length ℓ₀

- What: ω₀ = √3 v/R_C, the lowest colour frequency at electric winding n = 0, and ℓ₀ = c/ω₀ = cR_C/(√3 v), Δ₀ = ℏc/ℓ₀, m₀ = Δ₀/c² (L2M l.317, l.408 and 409).
- Inventory id: F-INT-28
- Kind: numbers
- Where it enters: L2M l.223, l.310, l.317, l.408 and 409, l.531; 9.10 l.389.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. L2M l.531: "The test becomes predictive when the scale and a lower bound for the rate both have independent derivations."
- The files say: L2M l.408: "Let ω₀ > 0 be a proposed lower rest frequency fixed by the internal geometry. For our electrically neutral colour comparison on the quotient, take ω₀ = √3 v/R_C."; l.409: "ℓ₀ = c/ω₀ = cR_C/(√3 v), Δ₀ = ℏc/ℓ₀, m₀ = Δ₀/c²."; l.531: "Choosing R_C afterwards to reproduce a measured gap would make the match automatic."; l.503: "This is a comparison in specified units. It gives no independent calibration of ω₀."
- Note: ω₀ is a function of v (INT-006) and R_C (INT-004), both NOT FIXED. 9.10 l.389: "In the electrically neutral example of §8.16, this frequency is √3 v/R_C for colour radius R_C and internal speed v."

### INT-029: the constants the site takes for the interaction between waves

- What: v, g, g′, λ at tree level, g_s, and the Yukawa matrices Y_u, Y_d, Y_e at 1 TeV.
- Inventory id: F-INT-29
- Kind: numbers
- Where it enters: 4.5 l.363 to 374; 4.6 l.538 to 543; Inputs.json.
- State: FIXED ON FILE, NOT RE-CHECKED
- Value: "v = (√2 G_F)^−½ = 246.2197 GeV", "g = 2m_W/v = 0.65277", "g′ = 2√(m_Z² − m_W²)/v = 0.35005", "λ = m_H²/(2v²) = 0.12914" (4.5 l.369 to 372); "α_s = 0.1180 ± 0.0009 gives g_s = √(4πα_s) ≈ 1.218" (4.5 l.374); "10⁶Y_u = diag(6.15, 3110, 861600)", "10⁶Y_d = V_CKM diag(13.5, 268, 14010)", "10⁶Y_e = diag(2.8227, 594.65, 10101)" (4.6 l.539 to 541); "gₛ = 1.0583, g = 0.63811 and g′ = √(3/5) × 0.467453" (4.6 l.542)
- Uncertainty: not stated on file for the inferred parameters and the Yukawa entries; the inputs carry "1.1663785(6) × 10⁻⁵ GeV⁻²", "80.3625 ± 0.0077 GeV", "91.1879 ± 0.0020 GeV", "125.13 ± 0.11 GeV", "0.1180 ± 0.0009" (OBS-071), and the ± of OBS-072
- Unit: GeV for v; pure number for g, g′, λ, g_s and the Yukawa matrices (4.6 l.538: "The following three charged-fermion Yukawa matrices are dimensionless.")
- Fixed by: OBS-071, THROUGH A MODEL: the lowest-order formulas of 4.5 (4.5 l.364: "Use the quoted resonance masses directly in the lowest-order formulas."; the inventory: model not stated on file); OBS-072, THROUGH A MODEL: the modified minimal subtraction scheme at 1 TeV with "two-loop Standard Model evolution above the Z scale" (4.4 l.265). 4.5 l.366: "Electroweak inputs and the parameters they fix at tree level": four inputs, G_F, m_W, m_Z, m_H, fix four parameters, v, g, g′, λ; α_s fixes g_s (l.374). 4.6 l.542: "These values and gₛ = 1.0583, g = 0.63811 and g′ = √(3/5) × 0.467453 come from Antusch, Hinze and Saad, Table 2 in the modified minimal subtraction scheme."
- On the held-out width: the Z's invisible width, which the site keeps out of its fit, is not a separate observation from the Z's other quantities: the LEP and SLD report computes it from the total width, the peak cross section and the leptonic width (OBS-088, read on 18 December 2026). The site's figure is the Group's average, not the report's.
- Test on file: 4.5 l.383: "Each light species contributes 165.88 MeV. Three give 497.65 MeV and four would give 663.54 MeV. The PDG summary table gives 499.3 ± 1.5 MeV for the invisible width." and "The same formula gives 83.89 MeV for one charged lepton, compared with 83.984 ± 0.086 MeV assuming lepton universality." (OBS-088, held out: Inputs.json "held_out_Z_invisible_width_MeV": [499.3, 1.5]); 4.5 l.390: "At tree level g_V = −0.05333 and g_A = −½, giving 0.2109. The tabulated value is 0.1515 ± 0.0019." (OBS-088)
- Note: 4.5 l.315: "This is an additional physical law." The word marks a place where something is not understood. The two values of g and of g′ on file are at different orders and scales (tree level from on-shell masses, 4.5; the modified minimal subtraction scheme at 1 TeV, 4.6); 4.5 l.374: "Relating the two calculations beyond tree level requires matching conventions and evolution between scales." 4.5 l.374 also prints "s_W² = 1 − m_W²/m_Z² = 0.22334 and e = 0.30849 at this order".

## The sum over paths

The object in mathematics, as on file.

- The setting (P2 section 0): Ω, a finite nonempty set of points; ι, a finite set of coordinates; for each i ∈ ι a signed step δ_i : Ω × Ω → ℝ with δ_i(ω, ω) = 0 and δ_i(ω, ω′) = −δ_i(ω′, ω); U : Ω × Ω → ℂ, the step table; ℏ > 0, a real constant.
- A path of n steps is a map γ : {0, 1, …, n} → Ω; its index k is not a coordinate (P2 M1).
- What a path adds: φ_U[γ] = ∏_{k=1}^{n} U(γ(k), γ(k−1)), and 1 for n = 0 (P2 M3a). The sum over all paths: G_n(b, a) = Σ{φ_U[γ] : γ ∈ Path_n, γ(0) = a, γ(n) = b} = (Uⁿ)(b, a) (P2 M3b, M3c). The odds: P_n(b | a) = |G_n(b, a)|²/Z_n(a), Z_n(a) = Σ_b |G_n(b, a)|² (P2 M3d).
- MODEL PREMISE: for every i ∈ ι, U goes both ways in i, t included (P2 M2b, M11b). The tested formula (Level 1) is forward only in t (P2 M2c).
- Turns: turns_i(γ) is the number of sign changes of the nonzero steps of γ in i (P2 M4); with turn factors τ_i, φ_{U,τ}[γ] = φ_U[γ]·∏_i τ_i^{turns_i(γ)} (P2 M5a); this sum is a step-by-step composition on Ω × {+, −, ∅} (P2 M6).
- Standing for a trip table C: Cψ = ψ (P2 M7d). For unitary C, (1/R)·Σ_{r<R} C^r = P + E_R with P the projection onto {Cψ = ψ} and ‖E_R‖ ≤ 2/(R·g) (P2 M7e). Stable for C: Cψ = ψ, the meaning the author chose (P2 M17a).
- A collapse is a point o ∈ Ω; the wave from it after n steps is ψ_n^o(b) = G_n^τ(b, o), and ψ_0^o is 1 at o and 0 elsewhere (P2 M8, M8a).
- Instances (P2 section 0): Level 1, Ω = X × {0, 1, …, M} with tables K_k; Level 2, a finite set of events with ι = {x, y, z, t}; Level 3, a finite set of pairs (event, internal point).
- In the Geometry, a path in the 16 is a continuous γ = (γ_E, γ_K) in E × G/H (GEOM N24a); on a finite subset of E × G/H every continuous path is constant (GEOM S24, DIFFERENCE (3), v0.4).
- No file states: the finite set and the step table of Level 3 (GEOM N24d); the sizes and phases of the paths in the continuum sums of M15 (P2 S15, DIFFERENCE (3)).
- ℏ: P2 gives no value (P2 section 0). The value on file is AN-1's ħ, row F-UNI-01 (part B). Row F-PTH-04 is, in TO_FIX's totals, "value held by AN-1", a pointer; it is not an entry here.

### PTH-001: the finite set Ω of points at Level 3

- What: Ω, "a finite nonempty set: the points" (P2 section 0); at Level 3 "a finite set of pairs (event, internal point)" (P2 section 0).
- Inventory id: F-PTH-01
- Kind: a set
- Where it enters: P2 section 0, M1, M3a to M3d, M8; GEOM N24c, N24d, section 11 item 11.
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: GEOM N24d (l.412): "(NOT STATED ON FILE). A finite set of points of G/H, and a step table on E × G/H, for that file's Level 3. Looked for in: the site pages read for this file, and the premise-2 file. The site's article 8.13 ("A finite-grid energy estimate") was not read."
- Note: P2's mathematics holds for every finite Ω: "The mathematics is written for the general setting, for every number of points, steps and coordinates." (P2 section 0). GEOM S24, DIFFERENCE (3) (l.414): "on a finite set F ⊂ E × G/H every continuous path [0, 1] → F is constant."

### PTH-002: the step table U at Level 3

- What: U : Ω × Ω → ℂ, "the step table: U(ω′, ω) is what one step from ω to ω′ adds" (P2 section 0), on the points of E × G/H.
- Inventory id: F-PTH-02
- Kind: a table
- Where it enters: P2 section 0, M3a to M3c, M2b; GEOM N24c, N24d.
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: GEOM N24d (l.412): "A finite set of points of G/H, and a step table on E × G/H, for that file's Level 3." (NOT STATED ON FILE). GEOM N24c (l.410): "What a path adds, and the sum over all paths, are defined (v0.3: its items M3a and M3b) in the file `premise2\PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.5.md` (same folder tree; its Level 3: "a finite set of pairs (event, internal point)"). This file gives only the set the paths run in."
- Note: at Level 1 the step table is the measured tables K_k (P2 section 0; PTH-015).

### PTH-003: the coordinates ι at Level 3

- What: ι, "the coordinates" (P2 section 0); at Level 3 "the four coordinates of the event and the internal coordinates".
- Inventory id: F-PTH-03
- Kind: a set
- Where it enters: P2 section 0, M2a, M2b, M4, M5a; GEOM N5c.
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: P2 section 0 (l.28): "**Level 3 (all coordinates).** Ω is a finite set of pairs (event, internal point). ι holds the four coordinates of the event and the internal coordinates." GEOM N5c (l.110 to 112): "There is no homeomorphism from G/H onto an open subset of ℝ¹²." … "So the "twelve internal coordinates" are coordinates on parts of G/H."
- Note: TO_FIX marks the state "(this reader)": no file read for it names the internal coordinates of Level 3. P2 M8a (l.120): "for a coordinate without values the point is still one point, with no number attached. The number of coordinates is |ι|; no number such as 16 is used by the mathematics."

### PTH-005: the turn factors τ_i of the place coordinates

- What: τ_i = ρ_i·e^{iθ_i}, the factor a turn in place coordinate i adds: φ_{U,τ}[γ] = φ_U[γ]·∏_{i∈ι} τ_i^{turns_i(γ)} (P2 M5a).
- Inventory id: F-PTH-05
- Kind: numbers
- Where it enters: P2 M5a, M5b, M6; S5 DIFFERENCE.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it.
- The files say: P2 M5b (l.84): "(NOT FIXED). The numbers τ_i. In the tested formula (M3f) there is no separate turn factor: it is M5a with τ_i = 1 for the place coordinates, and what a turn in a place coordinate adds is inside the measured tables K." P2 S5, DIFFERENCE (l.86): "For the place coordinates the file shows only that τ = 1 with the measured tables K agrees with the measurement; it does not show that another τ would disagree."
- Test on file: the agreement of the tested formula, with τ_i = 1 and the measured tables K (PTH-015; OBS-111, OBS-112).

### PTH-006: the turn factor τ_t in t

- What: τ_t, the factor a turn in t adds (P2 M5a with i = t).
- Inventory id: F-PTH-06
- Kind: a number
- Where it enters: P2 M5a, M5b, M11c.
- State: NOT FIXED
- Would be fixed by: P2 M11c (l.172): "for N = 2, G_2^τ((a, 0), (a, 0)) = τ/2, so the complex value of the wave back at step 0 after two steps fixes τ (its size alone fixes only the size of τ: τ = 1 and τ = −1 give the same size)"; "The complex values of the wave over the steps of t can fix τ, and do at N = 2." No file names a reading of those values.
- The files say: P2 M5b (l.84): "For i = t nothing on file fixes τ_t. See M11c: in the form written there, the Schrödinger wave does not fix τ_t." P2 M11c (l.172): "So: at a step of t where the wave is not zero, its dependence on place is that of V^j for every τ, and does not fix τ."
- Note: M11c rests on three choices of the lead's (PTH-008 to PTH-010). P2 M11c (l.172): "for N = 3, τ = 0 and τ = −2 give the same wave".

### PTH-007: the turn factors τ_i of the internal coordinates

- What: τ_i for the internal coordinates i of Level 3 (P2 M5a: "Given τ_i ∈ ℂ for i ∈ ι").
- Inventory id: F-PTH-07
- Kind: numbers
- Where it enters: P2 M5a, M5b, M6.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it.
- The files say: P2 M5b (l.84): "(NOT FIXED). The numbers τ_i." No file read here gives one for an internal coordinate (TO_FIX).
- Note: the internal coordinates of Level 3 are not stated on file (PTH-003).

### PTH-008: the step back in t: V⁻¹ or V

- What: what a step back in t is: V⁻¹ (P2 M16a) or the same table V (P2 M16b), V the unitary step forward in t.
- Inventory id: F-PTH-08
- Kind: a choice of two
- Where it enters: P2 M11c, S16, M16a, M16b; PTH-006, PTH-011.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it.
- The files say: P2 S11, DIFFERENCE (l.174): "M11c rests on three choices of the lead's, none of them the author's words: the step back in t is V⁻¹; the turn factor does not depend on the place; a step in t and a step in place are taken together as one table." P2 M16a (l.234): "For every invertible V and every n ≥ 0: (V⁻¹)ⁿ·Vⁿ = 1. So for the trip "n steps forward, then n steps back, each step back being V⁻¹", every vector ψ has Cψ = ψ." P2 S16, DIFFERENCE (l.239): "The sentence does not say what a step back in t is. With M16a every wave passes the test, so the test selects nothing. (v0.4) With M16b, which waves pass depends on V: if V^(2n) = 1 every wave passes, and if no eigenvalue μ of V has μ^(2n) = 1 only the zero wave passes."

### PTH-009: whether the turn factor depends on the place

- What: whether τ_t is one number or a function of the place.
- Inventory id: F-PTH-09
- Kind: a choice
- Where it enters: P2 M11c.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it.
- The files say: P2 S11, DIFFERENCE (l.174): "M11c rests on three choices of the lead's, none of them the author's words: the step back in t is V⁻¹; the turn factor does not depend on the place; a step in t and a step in place are taken together as one table."

### PTH-010: whether a step in t and a step in place are one table

- What: whether a step in t and a step in place are taken together as one step table.
- Inventory id: F-PTH-10
- Kind: a choice
- Where it enters: P2 M11c.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it.
- The files say: P2 S11, DIFFERENCE (l.174), as for PTH-009: "a step in t and a step in place are taken together as one table" is one of the "three choices of the lead's, none of them the author's words".

### PTH-011: the meaning of "stable" and of "standing"

- What: which meaning a valid standing or stable wave has: M7d, Cψ = ψ for a trip table C, or M9b, Φ_{−n} = Φ_n for all n.
- Inventory id: F-PTH-11
- Kind: a choice of two
- Where it enters: P2 M7d, M9b, M9 DIFFERENCE, M17a, M17b, M18.
- State: SET BY A PREMISE
- Value: P2 M17a (l.243): "a vector ψ is **stable for C** when Cψ = ψ: one trip leaves the whole wave as it is (M7d, the meaning the author chose)"
- Premise: the author's choice of 18 December, as P2 section 4 (l.230) states it: "S16 is the lead's sentence, which the author chose of two; S17 to S19 are the author's own words (18 December 2026)."; S17, the author's words: "it needs to be stable."
- The files say: P2 M9, DIFFERENCE (l.144): "Two meanings of "standing" are in this file and neither follows from the other: M7d (one trip leaves the wave as it is, Cψ = ψ) and M9b (the same at step −n as at step n). Which one "a valid standing wave" means is not settled by this file."
- Note: the author's choice sets "stable" (M17a); P2 does not say in words that it also settles "standing", and the sentence of M9 above stands in version 0.6. The trip table C is PTH-012 (NOT FIXED).

### PTH-012: the trip table C and the trips the wave makes

- What: the trip table C, "what one whole trip adds, for example C = U^m" (P2 M7d), and which trips the wave makes (the set Λ of SW N9a).
- Inventory id: F-PTH-12
- Kind: a table and a set
- Where it enters: P2 M7d, M7e, M17a, M18; SW N9, N9a; INT-009.
- State: NOT FIXED
- Would be fixed by: as INT-009: TO_FIX row F-GRN-03 quotes the Granularity object file, row K-Q.5, as naming "EP-12's deciding observation; OC-6, Lee et al. 2002" (OBS-004, OBS-005).
- The files say: SW N9a (l.86): "(NOT FIXED). The set Λ: which joint trips are closed paths of the Geometry." P2 M7d (l.109): "Let C be a square complex matrix on a finite set (what one whole trip adds, for example C = U^m)."
- Note: the same set is row F-GRN-03 (part B) and INT-009.

### PTH-013: the sizes and phases of the paths in the continuum sums

- What: the sizes and phases the paths have in the continuum sums of P2 M15 (M15a: equal positive sizes; M15b: phases e^{imr²/(2ℏt)}), and the step from the finite sum to these integrals.
- Inventory id: F-PTH-13
- Kind: a function
- Where it enters: P2 M15a, M15b, S15 DIFFERENCE.
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: P2 S15, DIFFERENCE (l.224): "(1) "Exactly" holds for M15a and M15b, which are integrals in the continuum. (v0.2) Neither integrand is derived in this file from the finite sum of section 1; that step is not written." … "(3) The sentence does not say which sizes and phases the paths have; M15a is one choice."

### PTH-014: how the continuous paths in E × G/H relate to the finite-step paths

- What: the relation between the continuous paths γ = (γ_E, γ_K) in E × G/H (GEOM N24a) and the finite-step paths γ : {0, …, n} → Ω of P2 (P2 M1).
- Inventory id: F-PTH-14
- Kind: a relation
- Where it enters: GEOM N24a to N24d, S24 DIFFERENCE (3); P2 M1.
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it.
- The files say: GEOM S24, DIFFERENCE (3) (l.414): "What such a path adds is not written in this file (N24c); (v0.2) nor is any sum or measure over the paths of E × G/H, nor (v0.3) how the continuous paths here relate to the finite-step paths of the premise-2 file. (v0.4) They cannot be the same paths: on a finite set F ⊂ E × G/H every continuous path [0, 1] → F is constant."
- Note: the last sentence is new in GEOM v0.4; TO_FIX quotes version 0.3.

### PTH-015: the tested instance (Level 1)

- What: the instance of the setting that was measured: one direction of space, 17 equally spaced places, M = 5 steps, single photons of 795 nm, with the formula φ_j = ∏_k K(x_k, t_k; x_{k−1}, t_{k−1}) and P = |Σ_j φ_j|² (P2 M3f).
- Inventory id: F-PTH-15
- Kind: numbers
- Where it enters: P2 M3f, M10c to M10e, M14; PTH-005.
- State: FIXED ON FILE, NOT RE-CHECKED
- Value: "one direction of space, 17 places, M = 5 steps, single photons of 795 nm" (P2 M3f); "17 equally spaced places from −48.72 μm to 48.72 μm, steps of size 1 and phase π(Δx)²/(λ·Δz) with λ = 795 nm, Δz = 15 mm" (P2 M10c); "Δx = 97.44 μm and Δz = 15 mm, (Δx)⁴/(8Δz³) = 3.338761039… × 10⁻¹² m" (P2 M14); paths of 5 steps from the middle place: "17⁵ = 1,419,857" (P2 M10d); to each end place "17⁴ = 83,521" (P2 M10e)
- Uncertainty: not stated on file for the settings; the numbers of places, steps and paths are whole numbers
- Unit: μm, nm and mm as printed; pure number for the numbers of places, steps and paths
- Fixed by: OBS-111 and OBS-112, THROUGH A MODEL for the single steps: "The method's equations (10) to (24) are quantum mechanics applied to the apparatus." (WEN:25, as INV quotes it). P2 M3f (l.66): "Wen and others, Sci. Adv. 12(35), eaeh1011 (2026), read in full text (figures and supplement not read). In Level 1 with one direction of space, 17 places, M = 5 steps, single photons of 795 nm". The experiment's own figures (INV, O-111): "λ=795 nm", "x∈[−48.72,μm,48.72,μm] (N = 17)", "τ=5ϵ=75 mm/c (M = 5)", "ϵ=tk−tk−1=15 mm/c". P2 M10c (l.155): the phases of the instance are "Calculated by the lead from the formula of M3f, not from the experiment's data".
- The files say: P2 M3f (l.70): "What was registered: camera readings. The size and phase of each single step K come from those readings through a pointer method. Each ϕ_j is a product calculated from measured steps."
- Test on file: P2 M3f (l.70): "The five-step distribution was measured directly and "Figure 3 demonstrates excellent agreement" between it and |Σ_j ϕ_j|². Printed numbers: single steps, fidelity 98.5%, error (8.17 ± 3.50)%; postulate I, 4.45% and 94.4% (the Introduction prints 94.9%); postulate II, 17.4% scatter of the sizes (18.0% in a simulation of the measured noise) and fidelity 94.7%." P2 M10e (l.159): "the directly measured five-step distribution agrees with |Σ_j ϕ_j|², the sum being over all 17⁴ = 83,521 paths to each end place (17⁵ over the 17 end places)."
- Note: the instance is forward only in t (P2 M2c); M2b for i = t "is the part of the premise that goes beyond the tested formula" (P2 M2c). INV (O-112, WEN:34): Rq and Fp1 compare the reconstruction "with THEORY, not with the direct camera distribution". P2 S10, DIFFERENCE (1) (l.161): "It did not compare the camera with a sum that leaves the turn-backs out".

### PTH-016: m and h in the flow, and momentum

- What: the real numbers m ≠ 0 and h > 0 in j(x) = (ℏ/(m·h))·Im(conj(ψ(x))·ψ(x + h)), which P2 M13c takes "as a DEFINITION here"; and momentum.
- Inventory id: F-PTH-16
- Kind: numbers; a definition
- Where it enters: P2 M13c; S13 DIFFERENCE.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it.
- The files say: P2 M13c (l.197): "(v0.2) Here m ≠ 0 and h > 0 are real numbers, and H is invertible as in M12b." … "For neighbouring places with H(x, x + h) = −κ: J(x, x + h) = (2κ/ℏ)·Im(conj(ψ(x))·ψ(x + h)), which equals the j above for every ψ exactly when κ = ℏ²/(2·m·h), and is another multiple of it for another κ." P2 S13, DIFFERENCE (l.200): ""Momentum" in the sentence is carried here only by M13c, which takes the textbook's expression for the flow as a definition; momentum has no definition of its own in this file."
- Note: for momentum the state on file is NOT STATED ON FILE: P2 gives it no definition of its own. The expression for j is taken from the textbook as a definition (P2 M13c's heading), not derived in P2.


Part B of the reference file "The three objects, fully numerically defined", version 0.1: the rows F-GRN-01 to F-GRN-31 and F-UNI-01 to F-UNI-13 of TO_FIX_v0.1.md. Written by Claude (writer B), 18 December 2026, read only, from the brief `fixing\BRIEF_reference_parts.md`. Nothing here is fixed anew, strengthened or weakened.

Short names of the files (paths under `GR\` unless written in full). TO_FIX = `engine_no_textbook\trial1\fixing\TO_FIX_v0.1.md`. OBSI = `engine_no_textbook\trial1\fixing\OBSERVATIONS_ON_FILE_v0.1.md`. SW = `engine_no_textbook\trial1\premise_standing_wave\STANDING_WAVE_AXIOM_MATH_UNDER_EACH_SENTENCE_v0.4.md` (its items and lines are those of v0.3; only N5b changed). OR = `theory_repo\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`. OG = `theory_repo\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`. AN = `LEAN\patterns\reports\unified\axioms_premises\ANCHORS_v0.2.md`. AC2 = `theory_repo\library\ANCHORS_candidate2.json`. CONST = `doc6\reference\CONSTANTS.md`. ROOTS = `engine_no_textbook\data\roots.json`. Site pages by TO_FIX's numbers (9.2, 9.3, 9.9, 9.10, L2M), under `SITES\yang-mass-gap\docs\`, lines of the HTML source. "l." = line.

## Granularity

The object in mathematics, as on file.

- The setting (SW §0, l.11 to l.14): X a finite nonempty set; a wave is ψ ∈ ℂ^X; a trip table is a unitary X × X complex matrix C, C†C = 1; s > 0 is the unit; A is the real action of a trip; J = A/(2π).
- A wave ψ ≠ 0 exists for C when Cψ = ψ (SW N1, DEFINITION, l.20). R trips add to R·ψ for every R ≥ 1 exactly when Cψ = ψ (SW N2, l.26).
- A part with Cψ = μψ, μ ≠ 1, has |μ| = 1 and Σ_{r<R} C^r ψ = ((1 − μ^R)/(1 − μ))·ψ, of norm at most 2‖ψ‖/|1 − μ| for every R (SW N3a, l.32); the average (1/R)Σ_{r<R} C^r ψ tends to the orthogonal projection of ψ onto {χ : Cχ = χ} (SW N3b, l.35).
- MODEL PREMISE: Cψ = e^(iA/s)·ψ for a wave that makes a trip of action A (SW N4, l.42); |e^(iA/s)| = 1 (SW N4a, l.44).
- MATHEMATICS: with A = 2πJ, ψ exists for C ⟺ e^(2πiJ/s) = 1 ⟺ J = n·s for an integer n (SW N6, l.58; Lean `wave_exists_iff_wholeTurn`, `wave_exists_iff_int`, `wholeTurn_iff`).
- Several turns (SW §2, l.64; N7a, l.68; N9, l.81): a product wave ψ = ⊗_a ψ_a with C_a ψ_a = u_a ψ_a; the joint trip T^p makes p_a trips round each turn a; ψ exists for every T^p with p ∈ Λ ⟺ Π_a u_a^(p_a) = 1 for every p ∈ Λ. Each turn alone (D-SPACE): u_a = 1 for every a; all turns together (D-JOINT): Π_a u_a = 1; the first implies the second and not conversely (SW N7b, l.70). The set Λ is NOT FIXED (SW N9a, l.86).
- The wave domain of a space a: 𝒲_a = {(b_j) : E_a = Σ_j ω_{aj}|b_j|² < ∞}, with I_a = Σ_j |b_j|² ≤ E_a/ω_{a,min} (OR l.13); Granularity's output on a: 𝒜_a = {w ∈ 𝒲_a | G_a(w)} (OR l.14), with G_a defined on spin and electric only (OR GRN-1, l.218).
- Packet action and energy: Q = Σ_j |b_j|², E = Σ_j ω_j|b_j|² (OR l.15; GRN-2, l.220).
- Spin: ω_j = Ω√(ℓ_j(ℓ_j + 2)), ℓ = 1, 3, 5, … (OR GRN-40, l.154); a two-form at each point of ℂP^{D−1}, 𝖦_Q = Q da, (𝖦_Q)_{AB} = 2Q Im[(∂_A u)†∂_B u]; on the doublet 𝖦_Q = (Q/2) sin θ dθ∧dφ (OR GRN-41, l.156); ∫_{S²}𝖦_Q = 2πQ for every Q > 0 (OR l.17; `sphere_period`); on C-LIFT (the axiom) and C-DOMAIN, e^{2πiQ/s*} = 1 ⟺ Q = n s*, Q_min = s* (OR GRN-42, l.158).
- Spin least energy: ω₀ = √3 Ω, E − ω₀s* = Σ_j(ω_j − ω₀)|b_j|² + ω₀(n − 1)s* ≥ 0, E_min = √3 Ω s* (OR GRN-43, l.160).
- Electric: ∮Θ = 2πJ_q (`signed_turn_integral`, `electric_turn_action`); 𝒜_q^turn = {b ∈ 𝒲_q | J_q/s_q ∈ ℤ} (OR GRN-31, l.136); ω₁|J_Q| ≤ E_Q, least energy over nonzero returning charges ω₁s_q (OR GRN-32, l.138).
- The minimum step (OR GRN-20, l.87 to l.102): with w_j = |b_j|²/Q, θ_j = k_j·Δx − ω_jΔt and A(a) = Σ_j w_j e^{iθ_j}, a step passes at threshold η when |A| ≤ η < 1 (A4). On A4 and CB-INSIDE (ω_j² − c²‖k_j‖² ≥ 0): (1 − η)Qc/E < ‖x‖ + c|t| (`ms25_strict`); on A1, A6, A7 as well: (1 − η_max)sc/cap < d(cfg(k + 1) − cfg k) for successive collapse configurations (`least_step_bound`); a least passing step exists when a passing successor exists (`least_step_exists`), of size d_min(P, η) = κ_P(η)·Qc/E.
- Pure time: (1 − η)Q/E ≤ |t| on A4, without CB-INSIDE (OR GRN-25, l.118; `pure_time`).
- On every clock dτ = f dt, f > 0: H_t = fE, ω_t = fω_ℓ, H_t/ω_t = Q, H_tT_t = 2πQ, so E = n s* ω for a complete packet of one frequency ω (OR GRN-26, l.120).
- The unit: one s = s* = s_q = ħ for every space, by the axiom (OR GRN-5, l.226; Layer 1 item 9, l.21).
- The seven internal spaces. OR is written space by space on the seven internal spaces of 2 December (its compact line, l.30: a ∈ {M3, 1, Q, S, C, F, I, G, E}). The author's decision of 18 December (msg_2159: the site's 16: x, y, z, ct and 12 internal directions, 1 for electric charge, 3 for spin, 8 for colour) supersedes those spaces. OR's per-space rows (K-Q, K-S, K-C, K-F, K-I, K-G, K-E; TO_FIX's compact table in section 1.4) have not been rewritten on the 16, and they are not entries here. The two receiver spaces of 2 December are written below as K_G and K_E.

### GRN-001: s, the unit of the whole values, one for every space

- What: s > 0, the unit in the axiom's whole values: a wave exists ⟺ e^(2πiJ/s) = 1 ⟺ J = n·s, n ∈ ℤ (SW N6). One unit for every space: s = s* = s_q = ħ (OR GRN-5).
- Inventory id: F-GRN-01
- Kind: a number; a choice (one unit for every space, or one per space)
- Where it enters: SW S5 (l.48), N5b (l.52), N6 (l.58); OR Layer 1 item 9 (l.21), GRN-5 (l.226), K-Q.6 (l.309), K-X.2 (l.442, a pointer to AN-1), K-X.11 (l.451); every whole value: Q = n s* (OR GRN-42), J_q = m s_q (OR GRN-31); the floor of the minimum step through Q = nħ (OR Exports GRN.calibrated, l.64).
- State: SET BY THE DEFINITION OF THE UNITS
- Value: s = ħ = h/(2π). h = 6.62607015 × 10⁻³⁴ J s exactly; ħ = 1.0545718176461563912624280033 × 10⁻³⁴ J s (AN-1's 40-digit evaluation, 29 significant digits shown). In erg s: h = 6.62607015 × 10⁻²⁷ erg s; ħ = 1.0545718176461563912624280033 × 10⁻²⁷ erg s.
- Uncertainty: exact (AN-1: "its uncertainty is zero by the SI definition")
- Unit: J s
- Defined in: the SI, 26th CGPM (2018), Resolution 1, as CONST §4 (l.173) quotes it: "the Planck constant h is 6.626 070 15 × 10–34 J s," with "exact (a defining constant)" and anchor "DEFINITION: the kilogram". AN-1 (AN l.85): "h = 6.62607015 × 10⁻³⁴ J s exactly (SI defining value, IMPORT; its uncertainty is zero by the SI definition)".
- Premise: one unit for every space, by the standing-wave axiom. SW S5 (l.48): "A is the trip's action (A = 2πJ for a turn with reading J), and s is the unit fixed by Planck's action." OR GRN-5 (l.226): "One unit, by the axiom (AN-1); the equations of this file keep their symbols s_q, s_Q, s*." Read as one unit for every space on the author's word of 2 December 2026 (msg_1090; OR l.226).
- The files say: AN-1 (AN l.85): "One unit, s = ħ, by the standing-wave axiom: "s is the unit fixed by Planck's action" (`AXIOM_STANDING_WAVES_v0.5.md`, the axiom's math)"; "Planck's action: OBSERVED, used as the anchor (msg_874); its number is SI's defining value of h (I2, IMPORT)."; "Millikan 1916 (stopping potentials against spectral lines) and Millikan 1913 (oil-drop timings and voltages) do not fix it: in the object files' words (the Granularity file's K-Q.6), "ħ fixes, by the axiom; Millikan's two routes test it" (last column)." OR K-Q.6 (l.309): "Millikan's value is a test of the unit, not a second definition". SW N5b (v0.4, l.52): "So the observed lines of this axiom test the unit. The number of the unit, h = 6.62607015 × 10⁻³⁴ J s exactly, is a defining value of the SI, which the register labels IMPORT." OR premise table (l.830 and l.831): "CAL, s* = ħ | OBSERVED, used as the anchor (msg_874)"; "SI defining values of h and c | IMPORT (I2, OPL-0382)".
- Test on file: Millikan 1916 (OBS-157, OBS-158) and Millikan 1913 (OBS-001, OBS-002), as AN-1 (AN l.85) prints them: "the two routes for s_Q are the published-charge route, 1.04549264 × 10⁻²⁷ erg s, and drops 1–57 with the sodium slope, 1.04587872 × 10⁻²⁷ erg s, "with propagated uncertainty 0.00568 × 10⁻²⁷ erg s under the stated apparatus assumptions"; no uncertainty for the published-charge route is given in the source quoted. They lie 0.86093497799148987475% and 0.82432485874311616493% below ħ". Millikan 1916's printed h values: "h = 6.569 × 10^-27 erg. sec." (sodium, OBS-158) and "h = 6.584^-27 [sic: printed without the 10] erg. sec." (lithium, OBS-160), as OBSI prints them. Held out on file: the lithium sets (OBS-159, OBS-160) and drop 58 (OBS-003) (OBSI section 3). The files print other digits for the two routes (TO_FIX D-03; OR l.889, erratum E19): each version is quoted under UNI-001.
- Note: Versions 0.1 to 0.3 of the standing-wave document said that Millikan 1916 fixes s; corrected in its version 0.4 on 18 December 2026 (the inventory's disagreement D-02). Still on file and not changed: OBSI section 2 quotes the older `OBSERVATIONS_v0.1.md`, line 32, on Millikan 1916: "The number it fixes. s* = ħ"; and TO_FIX D-22 sets the library against the general-relativity site's Summary pages (28 to 30 November, as AC2 lists them): "s_Q "Fixed" "By Millikan's oil-drop charge step together with κ_Q"; s_S "Not yet fixed"", with AC2 F2.1: "the site pages (28 to 30 November) are behind the library; they are pages to rebuild from the library, not sources for it." OR GRN-5 (l.226): "A direct comparison of the spin step with the electric step is not on file." and "`unitSize : I → ℝ` stays as the Lean names it: it allows a unit per dimension, a HIDDEN CHOICE in the Lean (DA T-55); by the axiom every value of it is ħ." The scale of the unit inside the trip predicate is free by result (GRN-007).

### GRN-002: A, the action of one trip

- What: the real number A in Cψ = e^(iA/s)ψ, with J = A/(2π) (SW §0, N4, N5a); on the electric turn A = ∮Θ = 2πJ_q (OR K-Q.2).
- Inventory id: F-GRN-02
- Kind: a function (of the wave and of the trip)
- Where it enters: SW S5, N4, N6; OR K-X.7 (J = Q); OR GRN-2 (the packet action Q against the trip action); `calibrated_packet` (OR l.64).
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it. OR K-X.7 (l.447), "J = Q, a packet's cycle reads its action (identification)": "NOT FIXED (UNTRACED)", "not yet understood what fixes it; nothing on file names the data".
- The files say: SW DIFFERENCE under S5 (l.54): ""The trip's action" has no definition in this file: A is a given real number. For the electric turn the Lean on file proves that the action of one trip is 2πJ_Q (`electric_turn_action`)." OR GRN-2 (l.220): "State: DEFINED TWICE with the trip action A = ∮Θ (DA T-07): they differ on one electric wave (GRN.ordinary_vs_signed); "No result applies both to one electric wave, so this is not an alarm" (DA), with which this file agrees."
- Note: on the electric space the files give the trip action by mathematics: ∮Θ = 2πJ_q, OR K-Q.2 (l.305), FIXED, `El` `signed_turn_integral` 339, `Trips` `electric_turn_action` 311. On spin the period is ∫_{S²}𝖦_Q = 2πQ (OR K-S.2). OR U-6 item 4 (l.584): "J = Q, the packet's cycle reading its action (`calibrated_packet`'s `hcycle`): UNTRACED."

### GRN-003: Λ, which joint trips are closed paths of the Geometry

- What: the set Λ of lists p = (p_a) of trips for which a product wave must satisfy Π_a u_a^(p_a) = 1 (SW N9); its two readings on file are D-SPACE (u_a = 1 for every a) and D-JOINT (Π_a u_a = 1) (SW N7a).
- Inventory id: F-GRN-03
- Kind: a set (a choice)
- Where it enters: SW N9 (l.81), N9a (l.86), the DIFFERENCE under N9 (l.88); OR K-X.1 (l.441) and K-Q.5 (l.308), both pointers to TRIP-DOMAIN in `AXIOM_STANDING_WAVES_v0.5.md`; OR GRN-4 (l.224); every whole value (OR "What this object does not define", item 1, l.745); OG X-n and OC X-8 (as TO_FIX gives them).
- State: NOT FIXED
- Would be fixed by: OR K-Q.5 (l.308) names, among the row's data as it stood before the round CO-8b, "EP-12's deciding observation; OC-6, Lee et al. 2002" (OBS-004, OBS-005), and says that these data "are saved whole, for the controller to place in the home, in `...\PHYSICS_SPRINT_ONE_v0.1\wp50_close_out_2026-12-02\co8b_grn_text_for_TRIP-DOMAIN.md`" (not opened here). For which cycles are trips, OR K-X.1 (l.441) quotes II-gran App. C row 1: "Recombine the two components while controlling their relative phase ... Independent rounding would change the recombination." Not yet understood: OR GRN-4 (l.224): "Which domain is physical is not yet understood" (EP-12).
- The files say: SW N9a (l.86): "(NOT FIXED). The set Λ: which joint trips are closed paths of the Geometry." OBSI section 2 on Lee 2002: "CONFINE-1 (CONF-O1 `search_yield`, CONF-E3); the thirds' closing (gap 17); TURN-Q; D-JOINT. The searches agree with the closing, and a finite count gives no lattice theorem (AUDIT_B)." (OBS:150).
- Note: SW N9 (l.82, l.83) shows what Λ decides: if Λ holds each single trip round one turn, the condition is D-SPACE; if Λ holds only the list with every p_a = 1 and its repetitions, the condition is D-JOINT. On the quotient G/H of 18 December, TO_FIX (F-GRN-03) quotes GEOM N11c/N11d: "a closed path of G/H whose lift does not close in G moves in at least two of the three factors". The symbol Λ is used on file for other things as well (GRN-017; F-INT-17 of part A).

### GRN-004: the phase one trip adds, A/s, and no loss per trip

- What: one trip multiplies the wave by the factor e^(iA/s) (SW N4), and that factor has size one, |e^(iA/s)| = 1, ‖u‖ = 1 (SW N4a; OR K-X.4).
- Inventory id: F-GRN-04
- Kind: a relation (two relations)
- Where it enters: SW N4 (l.42), N4a (l.44), N6; OR K-X.3 (l.443), K-X.4 (l.444); OR Exports GRN.exists and GRN.lossy (l.56, l.57).
- State: SET BY A PREMISE
- Value: Cψ = e^(iA/s)·ψ, with |e^(iA/s)| = 1 for real A and s > 0.
- Premise: the standing-wave axiom, its sentence S4: "One trip multiplies the wave by e^(iA/s), with no loss." (SW l.40; N4, MODEL PREMISE, l.42), as the author confirmed it on 2 December 2026 (msg_1047; SW l.5). OR K-X.3 and K-X.4: "FIXED by the AXIOM".
- The files say: SW DIFFERENCE under S4 (l.46): "N1 alone does not give it: the Lean on file proves that "the wave exists exactly when its trips add in step" selects nothing unless the trip's factor is e^(iA/s) (`tripPhase_not_implied`). So N4 is a premise of its own inside the axiom." OR K-X.3 (l.443): "its derivation from the Geometry is "Proof to write" (AXIOM)". OR K-X.4 (l.444): ""COLLAPSE-DEF D3 derives TRIP-PHASE's no-loss" (principles draft, G1)". OR U-6 item 1 (l.581): "From the Geometry, that one trip adds the phase A/s: "Proof to write" (AXIOM). The Geometry alone returns the data at every real J (`electric_turn_returns`; `tripPhase_not_implied`)."
- Note: given the factor, SW N4a (l.44) proves |e^(iA/s)| = 1 and, for a unitary C, |μ| = 1 for every eigenvalue (MATHEMATICS); OR Exports GRN.lossy (l.57): "‖u‖ < 1 ⇒ no wave at any J" (`Trips` `no_wave_of_lossy`), mathematics.

### GRN-005: TRIP-SIGN, σ = 1

- What: the sign σ of the trip's phase in the Lean of the trips (`Trips` = `TripsWholeTurn.lean`), taken as σ = 1.
- Inventory id: F-GRN-05
- Kind: a choice
- Where it enters: OR K-X.5 (l.445); `TripRoutes`.
- State: SET BY A PREMISE
- Value: σ = 1
- Premise: TRIP-SIGN, a choice in the header of `Trips`, which OR K-X.5 (l.445) gives as "FIXED by use".
- The files say: OR K-X.5 (l.445): "TRIP-SIGN σ = 1 (choice) | FIXED by use | "No result of this module uses it with σ ≠ 1" (`Trips` header)".

### GRN-006: the sense of trips, n ∈ ℕ

- What: the number of trips is taken as a natural number n ∈ ℕ (one sense of going round).
- Inventory id: F-GRN-06
- Kind: a choice
- Where it enters: OR K-X.6 (l.446); `TripRoutes`.
- State: SET BY A PREMISE
- Value: n ∈ ℕ
- Premise: a choice inside the Lean, which OR K-X.6 (l.446) labels "FIXED in Lean (HIDDEN CHOICE, DA T-56)".
- The files say: OR K-X.6 (l.446): "`signed_trip_limit` (`Act` 83): "The opposite orientations have the same integer selection"".
- Note: by `signed_trip_limit` the other sense gives the same whole values, so the choice changes no whole value (OR l.446, as quoted).

### GRN-007: the scale of the unit inside the trip predicate

- What: the factor d > 0 by which s and J can be scaled together in the trip predicate: TripPhase (d·s) (2π(d·J)) R ⟺ TripPhase s (2πJ) R.
- Inventory id: F-GRN-07
- Kind: a number
- Where it enters: OR K-X.12 (l.452); `wholeTurn_iff`.
- State: FREE BY RESULT
- Shown in: OR K-X.12 (l.452): "`trip_scale` (`Act` 101): TripPhase (d·s) (2π(d·J)) R ⟺ TripPhase s (2πJ) R for every d > 0, "Trip data by themselves supply no SI calibration"; `wholeTurn_iff` holds for every s ≠ 0".
- The files say: OR K-X.12, last column: "K-X.11 fixes it". OR l.457: "the math is free in its scale (K-X.12)".
- Note: K-X.11 is s* = ħ, a pointer to AN-1: GRN-001 and UNI-001.

### GRN-008: a finite admitted census, or a top frequency ω_max

- What: the statement that makes a physical wave a finite sum of modes: a finite admitted census, or a top frequency ω_max (OR K-X.13, l.453; GRN-U, l.465).
- Inventory id: F-GRN-08
- Kind: a number
- Where it enters: OR K-X.13 (l.453), GRN-U (l.463 to l.612); the tick (OR K-1.7, a pointer to the Collapse file's TM-5); the electric gaps 32 to 34 (OR l.748).
- State: NOT FIXED
- Would be fixed by: OR K-X.13 (l.453) names GC-INT's test G.T06, "Vacuum census": "Finite full constrained oscillator census or valid complete packing certificate. An additional admitted mode defeats an exhaustive list; nondetection does not prove finiteness." No file names an observation that would fix the number. OR GRN-U (l.465): "The files do not derive it (U-9); K-X.13 is NOT FIXED."
- The files say: OR K-X.13 (l.453): "B15 OPEN". OR U-9 (l.610): "TRIP-DOMAIN is not yet understood; GC-G: "Finiteness is required, not derived."" Site 9.10 l.364: "In particular the cutoff used to approximate an overlap cannot supply a physical clock period π/ωmax."
- Note: OR U-4 (l.546) shows that S-BAND (each occupied band's own cycle a trip, Q_n ∈ sℤ_{≥0}) would bound the mode number, n ≤ E_Q/(ω₁s); OR l.560: "S-BAND is not offered here; which trips count is TRIP-DOMAIN, not yet understood." See GRN-030.

### GRN-009: whether "granularity" also names the wave's change

- What: whether Granularity names only the admission (form A, the spin two-form) or also the change of the wave in time (forms B and C: a series in ψ) (OR K-X.14; T-2, l.636 to l.649).
- Inventory id: F-GRN-09
- Kind: a choice
- Where it enters: OR K-X.14 (l.454); GRN-T (l.614 onward).
- State: SET BY A PREMISE
- State before: NOT FIXED
- Value: Granularity is the constraint on what is possible; it does not name how the wave changes from one moment to the next.
- Premise: the author's word of 1 December 2026 (msg_995), to the reading "the constraint on what's possible": "This is the correct one, but make sure it's what the math tells us." The Granularity object file (R-2): "msg_995 leads; forms B and C are not rewritten."
- Settled for now: accepted by the author on 18 December 2026 (msg_2170): msg_995 is followed. His condition stands with it: "make sure it's what the math tells us"; no file has yet shown this from the mathematics.
- Would be fixed by: No file names an observation that would fix it. OR K-X.14 (l.454) gives it as "the author's (forms B and C against form A)".
- The files say: OR l.649: "K-X.14 stays NOT FIXED." OR R-2 (l.773): "msg_995 leads; forms B and C are not rewritten." OR K-X.14: "Home of carrying motion to the next moment: COL-17, the Collapse file, pointing to registry 2.3 (WHW row 18, msg_871)."

### GRN-010: the tie from `passes` and `Decay.Granularity.values` to 𝒜_a

- What: the function that would give the free predicate `passes : Fin k → Prop` and the Lean value sets `Decay.Granularity.values` from Granularity's output 𝒜_a.
- Inventory id: F-GRN-10
- Kind: a function
- Where it enters: OR K-X.15 (l.455); C3's `positive_odds_iff`; DECAY-C (OR GRN-6, l.228; GRN-OPT, l.240).
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OR K-X.15 (l.455): "DA T-09: "to define how (c) and (d) come from (a)"".
- The files say: OR "Defined twice", item 1 (l.761): "How (c) and (d) come from (a) is not written."

### GRN-011: the components of forms B and C

- What: the kernel G₁(z, z′) and the projector P of form B, or the entry functions of 𝖳[ψ, ψ̄; η] of form C (OR T-2, l.638).
- Inventory id: F-GRN-11
- Kind: functions
- Where it enters: OR K-X.10 (l.450); GRN-T, T-2 and T-4 (l.676).
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OR K-X.10 (l.450): "the Geometry's connection, metric and tilts in math (Geometry PROSE ONLY, DA T-28)".
- The files say: OR T-4, the row "Every space together" (l.676): "No: the full Geometry is not yet written in math". OR T-2 (l.644), form C: "Neither convention supplies the function's physical values."
- Note: on the Geometry of 18 December the metric on G/H is not fixed (TO_FIX F-INT-03, part A).

### GRN-012: registry 2.2's second clause, "no finer than an internal space", in mathematics

- What: a mathematical statement of the clause "no finer than an internal space" of registry entry 2.2 (msg_917).
- Inventory id: F-GRN-12
- Kind: a relation
- Where it enters: OR K-X.8 (l.448, a pointer to the registry, entry 2.2); GRN-8 (l.232); U-3 (d) (l.519).
- State: NOT STATED ON FILE
- Would be fixed by: No file names an observation that would fix it. OR K-X.8 (l.448): "Its second clause, "no finer than an internal space": no mathematics on file (G2, `PRINCIPLES_DRAFT_v0.6.md`); nothing on file names the data."
- The files say: OR GRN-8 (l.232), what the definition must settle: "whether "no finer than an internal space" is a statement about the collapse's options (D-SPACE against per-dimension `localReturn`) or about the waves".
- Note: the first clause, "as finely as granularity allows", is NEAREST (GRN-027). The clause names an internal space, and was written on the seven spaces of 2 December; no file read here restates it on the 16 of 18 December.

### GRN-013: what an option is; the filter `passes`

- What: the definition of an option of a collapse, the options passed to the collapse, and the filter `passes` with 0 < odds(o) ⟺ passes(o) ∧ b_o ≠ 0 (`positive_odds_iff`, `DefinedOptions.lean` 216).
- Inventory id: F-GRN-13
- Kind: a definition
- Where it enters: OR GRN-OPT (l.240 to l.250); the Collapse file's M-5 (a pointer to it).
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. The Collapse file's M-5, as OR quotes it (l.248): "a definition, not data: it must settle whether C3's and F1's options are one set (DEFINITIONS_AUDIT T-10)".
- The files say: OR GRN-OPT (l.250): "State: **DEFINED TWICE** (the options, COL-6 (a) and (b)); what an option is, to define (DA T-10; the Collapse file's M-5 points here since CO-8b); the filter, HIDDEN CHOICE (GRN-6)."

### GRN-014: CB-INSIDE, the bound A5 of the minimum step

- What: A5 of the minimum step, restated as CB-INSIDE: ω_j² − c²‖k_j‖² ≥ 0 for every mode j of the registered packet, read on external rulers; for c > 0 the same as ‖k_j‖ ≤ ω_j/c (`readInside_iff`).
- Inventory id: F-GRN-14
- Kind: a relation
- Where it enters: OR GRN-20 (l.87), K-M3.4 (l.267); `ms26`'s hypothesis `hIn`; (MS 21), (MS 22), (MS 25), (MS 26), (MS 29), (MS 33); the Collapse file's M-8 (a pointer to it).
- State: NOT FIXED
- Would be fixed by: OR GRN-20 (l.87): "Timing an indexed mode and measuring its wavelength on independently registered rulers tests CB-INSIDE for that mode." OR K-M3.4 (l.267): ""derive the relevant spatial phase relation or a bound on k̄" (MS §6.4 item 3); for light, equality in the optical comparison (PH-P08, IMPORT)". Not yet understood (OR K-M3.4): "what fixes each mode's external wavenumber k_j against its frequency ω_j for a general registered packet ("the arbitrary external gradient K at fixed internal history"), and what fixes MIN-1's c against C beyond RP premise 2."
- The files say: OR K-M3.4 (l.267): "NOT FIXED (UNTRACED)". Site 9.9 l.320: "Assume C‖kj‖ ≤ ωj on the occupied modes. This condition concerns dispersion. The size of the causal domain alone cannot establish it."
- Note: the premise of general relativity it touches, in OR's words (l.87): "The premise of general relativity this touches is its local clause, GR2′ (A2 with A3's locally measured c): every mode and every body in every local frame satisfies ω² ≥ c²|k|², and none is beyond. No step rests on it: MIN-1 uses only its packet's own modes as one observer reads them. This physics holds that a frame's causal boundary belongs to the frame; the burden is on the universal form." CB-INSIDE is needed for space and not for time: `pure_time` holds for every packet; `ms26_needs_inside` gives a two-mode packet that fails CB-INSIDE and has a displacement below the floor (OR l.87).

### GRN-015: η and η_max, the thresholds of the minimum step

- What: η, the bound |A(a)| ≤ η < 1 on a packet's pairing (A4), and η_max, its bound over the observer's class, η ≤ η_max < 1 (A7) (OR GRN-20; U-3 (b), l.517).
- Inventory id: F-GRN-15
- Check on file: `fixing\CHECK_eta_max_literal_reading.md` (18 December 2026, by a Claude helper; not yet checked by a second reader). Its verdict: the two versions agree. On the author's literal reading the interference term is 2·Re(e^{iφ}A), zero at every relative phase φ exactly when A = 0, so η_max = 0 for every packet; the Collapse's condition C2 (the wave is nonzero at every place of the observable universe) excludes disjoint occupied supports, which that reading does not use. Not settled by it: whether a packet that C2 admits has any step that passes on the literal reading (the question of registry entry 2.6). The state of this entry is left as it is until the check has a second reader.
- Kind: numbers
- Where it enters: (MS 25), (MS 26), (MS 32) (OR GRN-20, l.87 to l.96); `ruler_floor`, d ≥ √(2(1 − η_max))/Λ (OR GRN-21, l.104); OR K-M3.5 (l.268); the Collapse file's X-17 (a pointer to it); ROOTS row 2.7.
- State: SET BY A PREMISE
- State before: FILES DISAGREE
- Value: η_max = 0, and so η = 0 for every packet of the class.
- Premise: registry entry 2.7 read literally, by the author's word of 6 December 2026 (msg_1483): "I mean this quite literally. Granularity enforces a minium distance in m3. M1 is no difference." On that reading DERIVE-EPSILON-FLOOR (section 5, Fix C2) gives η_max = 0: the interference term is 2·Re(e^{iφ}A), which is zero at every relative phase φ exactly when A = 0.
- Settled for now: accepted by the author on 18 December 2026 (msg_2170). His later word decides between the two files, and the check on file finds that it does not clash with the Collapse's condition C2. That check has one reader. Not settled by it: whether a packet that C2 admits has any step that passes.
- The files say: OR K-M3.5 (l.268), state NOT FIXED: "η_max = 0 "for literal orthogonality" in the same pairing (MS A7); otherwise "the separation margin throughout the class" (II-gran App. D); "No physical value of an energy cap or separation margin is fixed by counting packets." (II-gran §4)", and from the Collapse file's X-17: "η_max = 0 "by derivation" only for literal disjoint canonical support, which C2 excludes". ROOTS row 2.7 (roots.json l.20694, registry entry 2.7 of `THINGS_THAT_JUST_ARE.md` l.55): "The session's note (v0.10): the author reads it literally (msg_1483): no interference at any relative phase, at other places in time as in space. On that reading DERIVE-EPSILON-FLOOR (section 5, Fix C2) gives A4 with eta_max = 0." Site 9.10 l.310 (resolved spin directions of the proton example): "Choose η = 1/√3." Site 9.3 l.417, the interactive panel's threshold at "Allowed overlap η0.50".
- Note: OR K-M3.5 (l.268) quotes the deciding observation from II-C Appendix D: "Supply transport of the same complete wave and its measured occupied density to a common comparison space, then calculate b⁺, A, and sup_accepted\|A\| on the declared class. Test near-aligned preparations as well as phase-orthogonal ones." OR l.276: "(26) depends on η_max and E_D^cap only through (1 − η_max)/E_D^cap." OR l.96: "η < 1 cannot be dropped: at η = 1 the step (0, 0) passes (LS2 section 5)."

### GRN-016: E_D^cap, the energy cap of an observer class

- What: E_D^cap, the cap 0 < E ≤ E_D^cap < ∞ on the packets of one observer's class (A6; OR U-3 (b), l.517).
- Inventory id: F-GRN-16
- Kind: a number (per observer class)
- Where it enters: (MS 26), (MS 32) (OR GRN-20); OR K-M3.6 (l.269); the Collapse file's X-18 (a pointer to it).
- State: NOT FIXED
- Would be fixed by: OR K-M3.6 (l.269): "a positive-energy density ε₊ and the accessible volume: E_D^cap ≤ ε_max V_max (MS (35))"; from the Collapse file's X-18 (II-C Appendix D): "Identify the positive phase energy in A's units throughout I and bound every coupled positive store, incoming contribution and negative remainder on that class. Test the bound against independently measured input work, spectra and recipient energies."
- The files say: OR K-M3.6 (l.269): "NOT FIXED (UNTRACED)"; ""No numerical observable-universe energy budget has been supplied or inferred here." (MS §6.1). Not on file."; "No measured physical laboratory or regional A6 is supplied". Site 9.10 l.348: "The cap and threshold need independent justification." Site 9.3 l.416: "The observer’s cap, registration window and threshold still need physical values."

### GRN-017: Λ, the class-wide gradient bound

- What: Λ in quad g a ≤ Λ²d², which with `literal_separation` gives d ≥ √(2(1 − η_max))/Λ (`ruler_floor`, OR GRN-21, l.104).
- Inventory id: F-GRN-17
- Kind: a number
- Where it enters: OR K-M3.7 (l.270); `Geo` `ruler_floor` 280.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OR K-M3.7 (l.270): "not yet understood what fixes it ("their physical source is not yet understood", `minimum-scale\README.md` premise table)".
- The files say: OR K-M3.7: "NOT FIXED (UNTRACED, P6)".
- Note: this Λ is not the Λ of GRN-003.

### GRN-018: one step common to every observer and epoch

- What: whether the least step ℓ = (1 − η_max)ħc/E_D^cap is one value for every observer and every epoch (OR K-M3.8; U-8, l.604).
- Inventory id: F-GRN-18
- Kind: a choice (discrete)
- Where it enters: OR K-M3.8 (l.271); RL-570's grain; U-8 (l.595 to l.604).
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OR K-M3.8 (l.271): "Nothing on file names the data that would fix it."
- The files say: OR K-M3.8: ""Not derived" (MS §6.3); B30, B31 OPEN." OR U-8 (l.604): "a common ℓ for every observer and epoch is "Not derived" (MS §6.3), and how ℓ_F changes from frame to frame is not on file."

### GRN-019: the travelling spin band, L_x and N

- What: the length L_x and the mode number N of the travelling spin band's example domain, k_n = 2πn/L_x (OR K-M3.9).
- Inventory id: F-GRN-19
- Kind: numbers
- Where it enters: OR K-M3.9 (l.272); II-gran (13); OR GRN-22 (l.106).
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OR K-M3.9 (l.272): ""N defines the example domain" (II-gran §4); FX k_n = 2πn/L_x".
- The files say: OR GRN-22 (l.106): "Label: conditional on FC-WAVE, FC-SECTOR (UNTRACED), PH-P07, PH-P08 (IMPORT, Maxwell), PH-P09 (UNTRACED)."

### GRN-020: s_γ, the whole optical action

- What: s_γ = |q_e|(dV_stop/dν)/(2π), the action of light read under the stopping-energy conversion (OR K-M3.10).
- Inventory id: F-GRN-20
- Kind: a number
- Where it enters: OR K-M3.10 (l.273); II-gran (14), (15).
- State: NOT FIXED
- Would be fixed by: OR K-M3.10 (l.273): "s_γ = |q_e|(dV_stop/dν)/(2π) under the stopping-energy conversion (II-gran §4): Millikan 1916 stopping voltages against line frequency (OBSERVED raw readings, through L5, IMPORT; AN-7), with "an independent charge and absorber response"" (OBS-157, OBS-158).
- The files say: OR K-M3.10: "NOT FIXED (PH-P09)". OR GRN-22 (l.106): "For light the transverse comparison gives the action tensor and both polarizations, with a separately identifiable physical closing still required."
- Note: (this reader) the expression has the form of AN-1's published-charge route, "(4.774e-10 esu)(4.128e-15 V s)/(300 x 2 pi)" (AC2 l.228), which the files use as a test of s = ħ (UNI-001).

### GRN-021: a packet's amplitude scale d in A4

- What: the factor d > 0 by which a packet's amplitudes can be scaled, with Q and E scaled by d², in the pairing test A4.
- Inventory id: F-GRN-21
- Kind: a number
- Where it enters: OR K-M3.11 (l.274); Exports GRN.no_floor_alone (l.68).
- State: FREE BY RESULT
- Shown in: OR K-M3.11 (l.274): "(P.rescale d).pairing = P.pairing for every d > 0, with Q and E scaled by d² (`Pair` `rescaled_comparison` 290)"; OR Exports (l.68): "rescaling keeps every pairing" (`rescaled_comparison`, `smaller_action_same_pairing`).
- The files say: OR K-M3.11, last column: "A4's normalized overlap cannot by itself fix a positive action." Site 9.10 l.348: "Scaling amplitudes alone leaves the overlap unchanged."

### GRN-022: E = n s* ω on every clock

- What: for a clock dτ = f dt, f > 0: H_t = fE, ω_t = fω_ℓ, H_t/ω_t = Q, H_tT_t = 2πQ, so E = n s* ω on both clocks for a complete packet of one frequency ω (OR GRN-26, l.120). The row holds two items of OR: the complete spin packet (K-1.2) and the same on the other six spaces of 2 December (K-1.3).
- Inventory id: F-GRN-22
- Kind: functions
- Where it enters: OR GRN-26 (l.120), K-1.2 (l.287), K-1.3 (l.288); A4 of the principles draft.
- State: GIVEN BY THE MATHEMATICS
- Value: for a complete spin packet only: H_t/ω_t = Q, H_tT_t = 2πQ for dτ = f dt, f > 0 (OR K-1.2), so E = n s* ω for a complete packet of one frequency ω. On the other six spaces of 2 December: NOT FIXED (OR K-1.3).
- Derived in: G1 G34 to G37 and II-gran, "Cycle and clock", as OR GRN-26 (l.120) and K-1.2 (l.287, "FIXED (DERIVED, G36–G37)") give them. No Lean. The spin readings it uses are derived on premises OR labels UNTRACED: GRN-40 (l.154), "DERIVED on spin A1–A3 and S-POS (OPL-0378, 0379, 0178, 0179: UNTRACED)"; with a gravity-derived f, on RP premise 5 (OR premise table, l.837: IMPORT).
- The files say: OR GRN-26 (l.120): "Label: DERIVED for a complete spin packet on the stated positive-clock domain; "Using a gravity-derived f makes that application conditional on [RP premise 5 ...]". No Lean." OR GRN-26: "The relation H_t/ω_t = Q has one ω_t; no statement for a packet of several frequencies is made here". OR K-1.3 (l.288), NOT FIXED: ""Planck's E = ħω carried to every internal mode. Not derived (gap 4)." (SECONDARY Part 6). Would follow from each space's closing (K-C.1, K-F.1, K-I.1, K-G.1, K-E.1, K-Q.7)."
- Note: the row holds two states of OR; this entry is written in the state of the spin packet, and the other six spaces stay NOT FIXED as quoted. The test OR names, not made: "Simultaneous measurements of a mode's energy and frequency on two registered clocks test the equal conversion factor." (OR K-1.4, l.289, from II-gran App. C).

### GRN-023: the registered clock ratio f

- What: f in dτ = f dt, the ratio of two registered clocks, a number for each comparison (OR K-1.4).
- Inventory id: F-GRN-23
- Kind: a number (per comparison)
- Where it enters: OR K-1.4 (l.289); G36 to G37 (GRN-022).
- State: NOT FIXED
- Would be fixed by: OR K-1.4 (l.289): ""Simultaneous measurements of a mode's energy and frequency on two registered clocks test the equal conversion factor." (II-gran App. C); "A registered time ratio suffices"".
- The files say: OR "What time (1) needs to be unique" (l.294): "Open: the tick as an equation and its size; f per comparison. Known: the action per cycle, 2πQ, is the same on every clock."
- Note: where f is the clock of one body, the Geometry object file gives f(r) = √(1 − L/r), r > L, with L of a named body not fixed (TO_FIX F-GEO-12 and F-GEO-14, part A).

### GRN-024: η and E in the pure-time bound

- What: η and E in (1 − η)Q/E ≤ |t| (MS (32), `pure_time`), and in its class form |Δt| ≥ (1 − η_max)ħ/E_cap (OR l.91).
- Inventory id: F-GRN-24
- Kind: numbers
- Where it enters: OR K-1.5 (l.290); GRN-25 (l.118); site 9.10 l.347.
- State: FILES DISAGREE
- The files say: OR K-1.5 (l.290): "η and E in the pure-time bound (numbers) | NOT FIXED | as K-M3.5, K-M3.6". For η, the two versions of GRN-015: OR K-M3.5 (l.268), NOT FIXED, "η_max = 0 "for literal orthogonality" in the same pairing (MS A7); otherwise "the separation margin throughout the class""; ROOTS row 2.7 (roots.json l.20694): "On that reading DERIVE-EPSILON-FLOOR (section 5, Fix C2) gives A4 with eta_max = 0." For E: OR K-M3.6 (l.269), NOT FIXED, ""No numerical observable-universe energy budget has been supplied or inferred here." (MS §6.1)". Site 9.10 l.347: "τO = (1 − ηmax,O)ℏ/Ecap,O, ℓO = CτO." with l.348: "The cap and threshold need independent justification."
- Note: TO_FIX gives this row as NOT FIXED; its disagreement D-11 on η_max touches η here through OR's "as K-M3.5", so the state is FILES DISAGREE. The cap E stays NOT FIXED on every file read (GRN-016).

### GRN-025: a floor on free periods

- What: whether the free periods T_ℓ of the spin spectrum have a positive lower bound at fixed complete action.
- Inventory id: F-GRN-25
- Kind: a number
- Where it enters: OR K-1.6 (l.291), GRN-27 (l.122); U-5, row "Spin spectrum" (l.569).
- State: GIVEN BY THE MATHEMATICS
- Value: no floor: "At fixed complete action, T_ℓ → 0 through odd ℓ → ∞." (G35)
- Derived in: G1 G35 and II-gran, as OR GRN-27 (l.122, "DERIVED. State: DEFINED") and K-1.6 (l.291, "FIXED: none") give it; G1 line 118 ("the periods have no floor"). The spin spectrum it uses is derived on premises OR labels UNTRACED: GRN-40 (l.154), "DERIVED on spin A1–A3 and S-POS (OPL-0378, 0379, 0178, 0179: UNTRACED)"; G1-2D, as OR quotes it there: "A3 selects the continuum as exact; this is not a finite-range identity."
- The files say: OR U-5 (l.569): ""At fixed complete action, T_ℓ → 0 through odd ℓ → ∞. Thus the action floor coexists with arbitrarily short free periods on the unbounded spectrum." (II-gran, G35)".
- Note: it rests on the unbounded spin spectrum ω_j = Ω√(ℓ_j(ℓ_j + 2)), with no top frequency on file (GRN-008); OR U-5 gives "no" to "Removed by a form on file?" for this row.

### GRN-026: the size of the least step, d_min(P, η) = κ_P(η)·Qc/E

- What: the least combined length d(s) = ‖x‖ + c|t| among the passing steps of a packet P at threshold η (OR GRN-20, new results, item 3, l.98), and the coefficient of the floor printed on site 9.9 (l.327 to l.335).
- Inventory id: F-GRN-26
- Kind: numbers (per packet)
- Where it enters: OR GRN-20 (l.95 to l.102); site 9.9 l.322 to l.335.
- State: GIVEN BY THE MATHEMATICS
- Value: d_min(P, η) = κ_P(η)·Qc/E with κ_P(η) > 1 − η (OR l.98). At η = 0 (OR l.98): II-collapse's MS (41) packet, κ = π; the spin pair √3Ω, √15Ω, κ = π(√3 + √15)/(2(√15 − √3)) = π(3 + √5)/4 = 4.11239817295252652713607619826 (30 significant digits shown); the isotropic shell on the causal boundary (cκ = Ω), κ = π; the ±k pair, κ = πΩ/(2c‖k‖) ≥ π/2; pure time: every zero of A(0, t) has |t| ≥ (π/2)Q/E.
  Site 9.9, with M = max over u > 0 of (1 − cos u)/u: "u★ ≈ 2.331122, M ≈ 0.724611." (l.328); "d ≥ (1 − η)QC/(ME), 1/M ≈ 1.380050." (l.330); "|t| ≥ (1 − η)Q/(ME) > (5/4)(1 − η)Q/E." (l.335).
- Derived in: OR GRN-20, new results, item 3 (l.98): "Values at η = 0, from LS section 4 (derived there, with the checks of `m2a_checks.py`; in Lean only the ratio for MS (41))": `ms41_facts`, `route_not_least` (LeastStep.lean, namespace `MinimumScale.MS.LeastStep`); the bound κ_P(η) > 1 − η from item 1 (`ms25_strict`). The premises of items 1 to 5 as OR lists them (l.102): "SUCC-OPT, `hSucc` (UNTRACED ...); A4, CB-INSIDE, A6, A7, A8 (UNTRACED); A1 (DERIVED, with CAL OBSERVED); NEAREST, in `least_step` only." Site 9.9 l.327: "Differentiation gives a unique maximum on (0,π) at tan(u/2) = u."; l.331: "This coefficient is best possible if the modes can be chosen freely under the dispersion inequality."
- The files say: OR l.98: "κ_P(η) depends only on the packet's mode pattern (shares, frequency ratios, c|k_j|/ω_j and directions) and on η"; "So for pure time, κ ≥ π/2 at η = 0, where MS (32) has 1." OR l.102: "on the same data, "do the displacements cluster at one value d_min = κ_P Qc/E, or spread over S_η above it?" separates the least step from the bound (LS section 10, item 1, as LS2 section 7 quotes it). No such observation is on file."
- Note: the files print two floors (TO_FIX D-13): OR "(1 − η)Q/E ≤ |t| (MS (32) …)" and "(1 − η)Qc/E ≤ ‖x‖ + c|t|"; site 9.3 l.391 "|t| > (1 − η)Q/E when x = 0"; site 9.10 "|t| > τ = (1 − η)Q/E at x = 0" (as TO_FIX quotes l.340); against site 9.9 l.335 above and l.334: "It strengthens the earlier five-quarters estimate." Each is a lower bound; this part does not settle between them. A number for a named packet needs Q, E and η: η is in FILES DISAGREE (GRN-015) and the cap is not fixed (GRN-016). The premise of general relativity the step touches, in OR's words (l.102): "space and time as a continuum in which a body's successive positions can lie arbitrarily close. On their labelled premises the theorems exclude it for successive collapse configurations; the burden is on the premise, which general relativity takes as given (LS2 section 7)." Site 9.9 l.340 to l.349 works one electron preparation ("E0 = meC² ≈ 0.510999 MeV", "L = C/ω0 ≈ 0.386159 pm", least steps "4πL/3 ≈ 1.618 pm", "2πL ≈ 2.426 pm", "4πL ≈ 4.853 pm"); l.352: "These are comparison scales for the chosen preparation."

### GRN-027: NEAREST, the least step itself

- What: NEAREST, A5's clause "as finely as granularity allows": of all the next configurations Granularity allows, the collapse takes one at the least d = ‖x‖ + c|t| (OR premise table, l.835; Lean `MinimumScale.MS.LeastStep.Nearest`, `least_step`).
- Inventory id: F-GRN-27
- Kind: a relation
- Where it enters: OR GRN-20, new results, item 5 (l.100); K-X.8, K-X.9 (l.448, l.449, pointers); site 9.3, 9.9.
- State: FILES DISAGREE
- The files say: OR GRN-20 item 5 (l.100): "its statement, its label (the author's, msg_1102, adopted msg_1107) and `least_step` stand there. It is independent of the route's hypotheses"; "That independence, relative to what is on file, is what makes it an axiom (the note to A5, `PRINCIPLES_DRAFT_v0.6.md`)." OR l.457: "DEFINED as NEAREST, label AXIOM in the author's words (msg_1102)". OR premise table (l.835): "the author's label (msg_1102, adopted msg_1107): "An AXIOM that cannot be proven true or false. It is something that just is"". Site 9.9 l.357: "The axiom NEAREST selects a least passing step." Site 9.3 l.389: the sentence there holds a refused word and is not quoted (TO_FIX D-12 quotes it); it calls NEAREST an earlier selection and says that selecting the least step needs one more premise beyond those of that page.
- Note: OR GRN-20 item 4 (l.99): the author's route gives the bound and not the least step; on MS (41)'s packet at η = 0 the step (0, 3π/(2Ω)) passes and is exactly three times the least passing step (0, π/(2Ω)) (`route_not_least`, `ms41_facts`).

### GRN-028: the action floor Q ≥ ℏ for a complete packet

- What: Q ≥ ℏ for a complete packet, with Q = n s*, n ≥ 1 (OR GRN-42; Exports GRN.calibrated: Q = nħ, n ∈ ℕ⁺, ħ ≤ Q).
- Inventory id: F-GRN-28
- Kind: a relation
- Where it enters: OR GRN-42 (l.158), Exports GRN.calibrated (l.64, `calibrated_packet`); MIN-1's A1; site L2M l.318, 9.2 l.394, 9.3 l.339 to l.340, 9.9 l.324, 9.10 l.346.
- State: FILES DISAGREE
- The files say: OR GRN-42 (l.158): Q = n s* "on C-LIFT (now the AXIOM's words, AXIOM, "The proof from the Geometry") and C-DOMAIN"; "Label: AXIOM on C-DOMAIN (GRN-P07, UNTRACED)". OR Exports (l.64): "GRN.calibrated | Q = nħ, n ∈ ℕ⁺, ħ ≤ Q (J = Q, s = ħ) | C | `Act` `calibrated_packet`". Site L2M l.318: "The extra postulate Q ≥ ℏ yields an energy floor." Site 9.3 l.339: "CAL sets s★ = ℏ by calibration." Site 9.2 l.394: "Identifying a packet’s action with one unit ℏ needs an admission rule." Site 9.10 l.346: "On the complete packet families of Article 30, the phase return and its calibration give Q = nℏ, n ≥ 1. Only Q ≥ ℏ is needed here."
- Note: J = Q, on which `calibrated_packet` rests, is NOT FIXED (OR K-X.7; GRN-002). MS §3.2, as OR quotes it (l.552): "There is no requirement that every individual mode have action ħ."

### GRN-029: η_col, the required fraction of action in the colour-dependent modes

- What: η_col in Q ≥ ℏ, Q_A = ∫_A dQ ≥ η_col Q, 0 < η_col ≤ 1, with A the harmonics varying in colour (site 9.10 l.386 to l.387; L2M l.407).
- Inventory id: F-GRN-29
- Kind: a number
- Where it enters: site 9.10 l.383 to l.389; L2M l.407.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it.
- The files say: L2M l.407: "A different proposal would require the action Dcol in the colour-dependent modes to be at least a fixed fraction ηcol of the total Q. That fraction is a condition on the packet itself. §8.11 gives a family with no common positive fraction and a positive lower energy edge." Site 9.10 l.383: "An arbitrarily small nonzero fraction alone gives no such guarantee in a family admitting arbitrarily soft, internally constant waves."

### GRN-030: σ, an action per occupied band

- What: σ > 0 in "action at least σ > 0 per occupied band", which would give ω ≤ E/σ in each band (site 9.10 l.364).
- Inventory id: F-GRN-30
- Kind: a number
- Where it enters: site 9.10 l.364; OR U-4, S-BAND (l.546).
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. Site 9.10 l.364: "Whether each band must complete its own action cycle remains open."
- The files say: site 9.10 l.364: "A separate rule demanding action at least σ > 0 per occupied band would force ω ≤ E/σ in each. That would make the sum finite here."
- Note: OR U-4 (l.546) writes the case σ = s as S-BAND and says (l.560): "S-BAND is not offered here; which trips count is TRIP-DOMAIN, not yet understood." OR (l.553) quotes II-gran Appendix C row 1, which lists "Assigning a quantum of action independently to each occupied classical coefficient" as a premise GT does not take, with the deciding observation: "Recombine the two components while controlling their relative phase ... Independent rounding would change the recombination."

## Units and constants

The object in mathematics, as on file.

- FUND-1 `three_fundamental` (AN l.81): "AN-1 to AN-3 together are enough to fix every unit. Each of the three is needed, and none follows from the other two."
- AN-1 (AN l.85): s* = ħ, "the unit of granularity's whole values: e^(2πiQ/s*) = 1 ⟺ Q = n s* (`wholeTurn_iff`; CAL; `GRANULARITY_DEFINITION.md`, section 6)"; ħ = h/(2π).
- AN-2 (AN l.86): C, the unit of every speed: "κ = 1/C² (SR-L19 `hκc`); L = 2G𝓜/C²; every formula holds speeds as V/C."
- AN-3 (AN l.87): the unit of length, from "One registered vibration", "NOT YET REGISTERED".
- The SI units as CONST §3.1 writes them (l.99, l.100): Δν_Cs = N_Cs s⁻¹, so 1 s = N_Cs/Δν_Cs; C = N_C m s⁻¹, so 1 m = (N_Cs/N_C)·C/Δν_Cs; a length read by light is a time read on a clock, ℓ = C·Δt (l.102).
- G (CONST §3.2, l.116 to l.121): F_t = G·K with K = ∫_test ∫_sources ρ_t(y) ρ_s(x) (x − y)/|x − y|³ dV_x dV_y, and G_lab = (n·F_t)/(n·K) for every direction n with n·K ≠ 0, on CONST's premise 1 (its table, P5, l.196). CONST l.83: "In every general statement on file G stands only inside the product G·𝓜". The orbit relation G·𝓜_inside(S) = lim_{a → ∞} 4π² a³/T(a)² (CONST l.152) belongs to part A (F-GEO-14).
- The charge per action (AN-7, AN l.91; OG Q-d, l.480): q = (b d/E)(1/t_g + 1/t_F) from Millikan 1913 with L6; dV/dν = 2π/κ_Q from Millikan 1916 with L5, κ_Q = 2π/S_V; e = κ_Q s*. OR premise table (l.827): "P5 (q = κ_qJ_q) | UNTRACED".
- The unit of charge (AN-8, AN l.92): e = q_p > 0, Q = q/e.
- α (AN-6, AN l.90): K = αħC/d, with F = αħC n_A n_B/d².
- λ_G (AN-9, AN l.93): the release difference −C²λ_G(s₁ − s₂)∇T_ee; on the receiver circle K_G of 2 December, F_G = 1 + λ_G 𝐞ᵀ𝒯𝐞 > 0 and ω_n²(H)/ω_n²(0) = 1 + λ_G H (OR GRN-65, l.202; K-G.5, l.410).
- The constants of AN-9, AN-10 and AN-11 and AC2's list of 24 are constants of the seven internal spaces of 2 December. The author's decision of 18 December (msg_2159: the site's 16: x, y, z, ct and 12 internal directions, 1 for electric charge, 3 for spin, 8 for colour) supersedes those spaces; these rows have not been rewritten on the 16.

### UNI-001: Planck's action ħ, the home of s* = ħ

- What: ħ = h/(2π), "Planck's action ħ (registry 3.1)", the number of the unit s* = ħ of every whole value (AN-1).
- Inventory id: F-UNI-01
- Kind: a number
- Where it enters: AN-1 (AN l.85) and the rows that point to it (OR K-Q.6, K-S.6, K-X.11, K-1.1, K-M3.2; the Geometry file's S-c and X-i; the Collapse file's X-19); ROOTS 3.1 and A6 (as TO_FIX gives them); AC2 AN-1; CONST §4 (l.173); ℏ in the phase of a path (TO_FIX F-PTH-04: "the value on file is AN-1's ħ").
- State: SET BY THE DEFINITION OF THE UNITS
- Value: h = 6.62607015 × 10⁻³⁴ J s exactly; ħ = h/(2π) = 1.0545718176461563912624280033 × 10⁻³⁴ J s (40-digit evaluation, 29 significant digits shown). In erg s: h = 6.62607015 × 10⁻²⁷ erg s; ħ = 1.0545718176461563912624280033 × 10⁻²⁷ erg s. With C (AN-2): ħc = hc/(2π) = 3.16152677349668998788973014158×10⁻²⁶ J m and ħc/√2 = 2.23553702044233556441443258561×10⁻²⁶ J m (40-digit evaluations, 30 significant digits shown). Shorter values on file, as AN-1 gives them: II-gran 1.05457181764616, II-M 1.0545718176461564; II-M 3.16152677350 and 2.23553702044.
- Uncertainty: exact (AN-1: "its uncertainty is zero by the SI definition"); ħc and ħc/√2 "exact from the SI values"
- Unit: J s (ħc and ħc/√2: J m)
- Defined in: the SI, 26th CGPM (2018), Resolution 1: "the Planck constant h is 6.626 070 15 × 10–34 J s," "exact (a defining constant)", anchor "DEFINITION: the kilogram" (CONST §4, l.173); CONST l.128 quotes BIPM: "It is defined by taking the fixed numerical value of the Planck constant h to be 6.626 070 15 x 10–34" "when expressed in the unit J s, which is equal to kg m2 s–1,". AN-1 (AN l.85): "its number is SI's defining value of h (I2, IMPORT)".
- The files say: AN-1 (AN l.85): "Planck's action: OBSERVED, used as the anchor (msg_874); its number is SI's defining value of h (I2, IMPORT). Millikan 1916 (stopping potentials against spectral lines) and Millikan 1913 (oil-drop timings and voltages) do not fix it: in the object files' words (the Granularity file's K-Q.6), "ħ fixes, by the axiom; Millikan's two routes test it" (last column)." AN-1, label column: "OBSERVED, used as the anchor (msg_874). The unit, one for every space: AXIOM (the standing-wave axiom, msg_1047); DEFINED: one unit (msg_1090). The SI value of h is a defining value (I2, IMPORT)."
- Test on file: Millikan's two routes, from Millikan 1916 (OBS-157, OBS-158) and Millikan 1913 (OBS-001, OBS-002). The files print different digits for them (TO_FIX D-03, and OR l.889); each version, none settled:
  AN-1 (AN l.85): "the two routes for s_Q are the published-charge route, 1.04549264 × 10⁻²⁷ erg s, and drops 1–57 with the sodium slope, 1.04587872 × 10⁻²⁷ erg s, "with propagated uncertainty 0.00568 × 10⁻²⁷ erg s under the stated apparatus assumptions"; no uncertainty for the published-charge route is given in the source quoted. They lie 0.86093497799148987475% and 0.82432485874311616493% below ħ = 1.0545718176461563912624280033 × 10⁻²⁷ erg s"; "ħ − 1.04549264 × 10⁻²⁷ erg s = 0.0090791776461563912624 × 10⁻²⁷ erg s; ħ − 1.04587872 × 10⁻²⁷ erg s = 0.0086930976461563912624 × 10⁻²⁷ erg s, which is 1.5304749377035900110 times the sodium-slope route's stated uncertainty 0.00568 × 10⁻²⁷ erg s. Times 2π the routes are 6.5690239944123968199 and 6.5714498065957927146 × 10⁻²⁷ erg s (40-digit evaluation)."
  AC2, correction C5 (AC2 l.227 to l.256), the published-charge route: expression "(4.774e-10 esu)(4.128e-15 V s)/(300 x 2 pi)", "6.569024e-27 erg s / (2 pi); 6.569024 = 102641/15625", value "1.045492640889294666153855894804367784549" (× 10⁻²⁷ erg s); maximum uncertainty (Millikan's ".5 per cent") "0.005227463204446473330769279474021838922745"; ħ minus the route "0.009079176756861725108572108497912960173772"; "over_bound": "1.736822699993180113210120711996180863398"; percent below ħ "16298900/18931629" = "0.8609348936639314028391323324580256669936"; times 2π "6.569024 exactly"; and (l.256) "the file's 0.86093497799148987475 %, 0.0090791776461563912624 and 6.5690239944123968199 are exact for the display, not for the route; they differ from the seventh significant digit". AC2's digit check (l.10480): "DIFFERS from the seventh significant digit: the file multiplied the 9-digit display by 2π (E14)".
  OR, the change notes of 2 December with erratum E19 (l.889), the sodium-slope route: "at full precision 0.8243245775970487338507102018266414001414 % ± 0.5384571761062842730520944555965618514269 % with Millikan's printed slope 4.128, his own reading, and 0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 % on the anchor route's slope from his raw observations (SERIES-ALIGN-5, queue D2): `SOURCE_FILE_ERRATA.md` E19".
  Millikan 1916's printed h, as AN-1 gives them: "6.569 × 10⁻²⁷ erg s (sodium) and 6.584 × 10⁻²⁷ erg s (lithium), four digits, are printed values, not the routes: they lie 0.86129709930704551928% and 0.63491857236072274303% below h = 6.62607015 × 10⁻²⁷ erg s"; "The lithium value is not one of the two routes." Held out on file: lithium (OBS-159, OBS-160) and drop 58 (OBS-003).
- Note: Versions 0.1 to 0.3 of the standing-wave document said that Millikan 1916 fixes s; corrected in its version 0.4 on 18 December 2026 (the inventory's disagreement D-02). AN-1 names a second route, not on file: "the spin action unit s_S = ħ (I3, taken as received, T435), tested by a registered packet comparison; a direct comparison of the spin step with the electric step is not on file (OBS AN-1)"; and "Separately, SR-L26: ħ read in two frames in relative motion tests the scale λ = 1, not ħ's value." TO_FIX D-22 (the general-relativity site's Summary pages: s_Q "Fixed" "By Millikan's oil-drop charge step together with κ_Q") is quoted under GRN-001. The inventory's O-156 (h as the SI fixes it) is marked DEFINITION there and is not an observation of this part.

### UNI-002: C, the unit of every speed

- What: C, "the unit of every speed" (registry 3.2; AN-2), with κ = 1/C², L = 2G𝓜/C², and every speed as V/C.
- Inventory id: F-UNI-02
- Kind: a number
- Where it enters: AN-2 (AN l.86); the Geometry file's 1-d and the Collapse file's M-11 (pointers); OR K-M3.1 (pointer); CONST §2 (l.62), §3.1, §4 (l.170, l.171); c in the minimum step d₊ = r + c|Δt| (AN-2).
- State: SET BY THE DEFINITION OF THE UNITS
- Value: 299 792 458 m s⁻¹, exact
- Uncertainty: exact (CONST l.170: "(exact)")
- Unit: m s⁻¹
- Defined in: the SI: 17th CGPM (1983), Resolution 1, in its present form 26th CGPM (2018), Resolution 1, as CONST §4 quotes them: ""299 792 458 m s-1"" with ""(exact)"" (l.170), and ""the speed of light in vacuum c is 299 792 458 m/s,"", "exact (a defining constant)" (l.171). AN-2 (AN l.86): "In m/s, 299 792 458, SI's defining value (I2, IMPORT)". CONST l.102: "So C has the value N_C m s⁻¹ with zero uncertainty, by construction."
- The files say: AN-2 (AN l.86), the observation column: "The author's anchor (msg_872). Its number: that light moves at the one speed K that composition leaves unchanged (O-LIGHT; SR-L17), read as the measured speed of light." CONST l.102: "The definition names no place: every observer who realizes the second with a caesium clock at its own place and the metre with light at its own place reads the speed of light there as N_C in its own units, by construction (label: DEFINITION)."
- Note: the label of the number differs between files (TO_FIX D-04), each quoted: AN-2 (AN l.86): "The number: OBSERVED, named from memory, sources not read in (gap D-5; of `OBSERVATIONS_v0.1.md`, its line 41, as the Geometry file's 1-d gives it)."; CONST §4: "DEFINITION"; AC2 C8 (l.310): "SI's defining value, DEFINITION (IMPORT), exact; read at its sources (BIPM; NIST SP 330 (2019) Table 1; NIST CODATA '(exact)')", with (l.321) "closed for the number; the three test readings stay named from memory". Also on file: the general-relativity site's Fundamental Units page, as AC2 quotes it (l.9016): "Even \(C\) is on the list: the observations on file do not force its value."; AC2's list of 24 holds a "C" on the inertia space, which AC2 (l.8833) describes as "the clock-comparison speed: it sets how much slower the centre's clock runs at a given speed" (UNI-011). Before 1983 the number was measured: CONST l.176 (OBS-148). Tests AN-2 names, from memory, not read in (OBS-151, OBS-152, OBS-153): "a body's speed against its energy near C (Bertozzi 1964, through H = γE₀); a moving clock's rate (Ives and Stilwell 1938, through q = √(1 − v²/C²)); light from fast sources (Alväger and others 1964). Fix on one, test on another." Deciding, in AN-2's words: "SPEED-2, a whole with positive rest energy at finite H with resolved ∣V∣ ≥ C. Not yet understood: whether the 3 × 10¹⁰ cm/s inside the volt conversion is C (QS-14)." The value in m s⁻¹ presupposes the SI metre, whose standing as the theory's unit of length is in FILES DISAGREE (UNI-003). The inventory's O-147 is marked DEFINITION there and is not an observation of this part.

### UNI-003: the unit of length

- What: the unit of length: AN-3, "One registered vibration: the size, "what small is"" (registry 3.3; msg_864), against the SI metre.
- Inventory id: F-UNI-03
- Kind: a number
- Where it enters: AN-3 (AN l.87); FUND-1 `three_fundamental`; OG M3-e (l.439), X-k; ROOTS 3.3 (as TO_FIX gives it); CONST §2 (l.62), §3.1 (l.93); every length in metres (OG M3-e).
- State: NOT FIXED
- State before: FILES DISAGREE
- Would be fixed by: the registering of one vibration (the anchor AN-3). AN-3's own words: "None named, because it is not registered. A candidate: an internal speed registered on the same rulers and clock as C (SPEED-3 A-MEASURE). Question 10 is with the author."
- Settled for now: accepted by the author on 18 December 2026 (msg_2170), on the lead's suggestion. Numbers are written in the SI's units, the metre and the second, which are defining values. The theory's own unit of length, one registered vibration (AN-3), stays not registered. This is the closure the anchors candidate already holds: "the SI second and metre stand beside AN-3, exact by definition; AN-3 stays NOT YET REGISTERED." So the two files no longer stand against each other: one names the unit in which numbers are written, the other the unit that is still to be fixed.
- The files say: AN-3 (AN l.87): "NOT YET REGISTERED"; "the unit of length, with AN-1 and AN-2 (`three_fundamental`)". OG M3-e (l.439): "NOT FIXED | AN-3, "one registered vibration": NOT YET REGISTERED (OBS AN-3); with AN-1 and AN-2 it fixes every unit (`three_fundamental`). The SI metre through C (its value is held by AN-2, `ANCHORS_v0.2.md`) is a defining value (IMPORT)". CONST l.62 (symbol C): "The definition of the metre (section 3.1). Exact."; CONST l.93 quotes BIPM: "The metre, symbol m, is the SI unit of length." "It is defined by taking the fixed numerical value of the speed of light in vacuum c to be 299 792 458" "when expressed in the unit m s–1, where the second is defined in terms of the caesium frequency ΔνCs."; CONST l.100: "1 m = (N_C)⁻¹ · C · 1 s = (N_Cs / N_C) · C / Δν_Cs." AC2 (l.9613): "closed **[C2]**: the SI second and metre stand beside AN-3, exact by definition; AN-3 stays NOT YET REGISTERED."
- Note: AN-3 (AN l.87), its test: "None named, because it is not registered. A candidate: an internal speed registered on the same rulers and clock as C (SPEED-3 A-MEASURE). Question 10 is with the author." OG M3-e (l.439): "A registered vibration; candidate SPEED-3 (a), a same-tag size and rate pair with the internal ruler registered on the same rulers and clock as C (OBS AN-3; DO-12). Not on file. Every length in metres rests on it." Site 4.3 l.565, as TO_FIX quotes it: "To obtain lengths in metres we must independently fix a speed, or supply a calibrated length."

### UNI-004: the unit of time; Δν_Cs

- What: the unit of time: in OG, it follows from the unit of length and C; in CONST, the SI second, from the caesium frequency Δν_Cs.
- Inventory id: F-UNI-04
- Kind: a number
- Where it enters: OG 1-f (l.459); CONST §3.1 (l.95, l.99), §4 (l.172); AC2 AN-3, "beside_it".
- State: SET BY THE DEFINITION OF THE UNITS
- State before: FILES DISAGREE
- Value: 9 192 631 770
- Unit: Hz
- Defined in: the SI: "ΔνCs is 9 192 631 770 Hz," "exact (a defining constant)" (`CONSTANTS.md`, as the first inventory's disagreement D-05 quotes it).
- Settled for now: accepted by the author on 18 December 2026 (msg_2170), on the lead's suggestion. Times are written in the SI second. See UNI-003 for the unit of length and for the anchor AN-3, which stays not registered.
- The files say: OG 1-f (l.459): "time unit (convention or number) | NOT FIXED | follows from the length unit (M3-e) and C (`three_fundamental`)". CONST §4 (l.172): ""the unperturbed ground state hyperfine transition frequency of the caesium 133 atom ΔνCs is 9 192 631 770 Hz," | exact (a defining constant) | Hz | DEFINITION: the second". CONST l.95 quotes BIPM: "The second, symbol s, is the SI unit of time. It is defined by taking the fixed numerical value of the caesium frequency ΔνCs," "the unperturbed ground-state hyperfine transition frequency of the caesium-133 atom, to be 9 192 631 770" "when expressed in the unit Hz, which is equal to s–1."; CONST l.99: "Δν_Cs = N_Cs s⁻¹,   so   1 s = N_Cs / Δν_Cs;". AC2 (l.9630): "closed **[C2]**: Δν_Cs is carried beside AN-3."; AC2 (l.9613): "the SI second and metre stand beside AN-3, exact by definition; AN-3 stays NOT YET REGISTERED."
- Note: TO_FIX gives this row as NOT FIXED in OG's words; its disagreement D-05 ("The units of length and time (F-UNI-03, F-UNI-04)") touches it, so the state is FILES DISAGREE. The inventory's O-154 (Δν_Cs) is marked DEFINITION there and is not an observation of this part.

### UNI-005: G

- What: G, in G·𝓜 and in L = 2G𝓜/C²; G_lab = (n·F_t)/(n·K) from a laboratory reading (CONST §3.2).
- Inventory id: F-UNI-05
- Kind: a number
- Where it enters: AN-4 (AN l.88); OG X-j (l.626, a pointer to AN-4); CONST §2 (l.63), §3.2, §4 (l.174, l.175); AC2 AN-4; every L = 2G𝓜/C² (OG X-j).
- State: NOT FIXED
- State before: FILES DISAGREE
- Would be fixed by: the theory computing the raw torsion-balance readings directly. The anchors candidate: "So G is NOT FIXED until our physics computes the raw torsion-balance readings directly".
- Settled for now: accepted by the author on 18 December 2026 (msg_2170). His later word decides between the two files. His yes of 3 December (msg_1225) carried the CODATA value; his answer of 8 December (msg_1598) is later, and by it "the value below is the comparison side's reading only and G is NOT FIXED" (the Geometry object file, row X-j). The CODATA value, "6.674 30 x 10-11 m3 kg-1 s-2" with "0.000 15 x 10-11 m3 kg-1 s-2", stands as the comparison side's reading.
- The files say: CONST §4 (l.174, 3 December 2026): "G | "6.674 30 x 10-11 m3 kg-1 s-2" | "0.000 15 x 10-11 m3 kg-1 s-2" | m³ kg⁻¹ s⁻² | OBSERVED: laboratory readings (section 3.2), joined by CODATA's adjustment"; l.175: ""2.2 x 10-5"; "6.674 30(15) x 10-11 m3 kg-1 s-2""; l.184: "The decision (the author, 3 December 2026, msg_1225: "yes"): G is carried exactly as CODATA 2022 prints it, with its printed standard uncertainty. No digit is cut and none is padded." CONST l.136: "This step is not yet understood. Until it is, N1 holds for G only as "G is the laboratory's reading"." OG X-j (l.626): "held by AN-4 (a pointer, not counted here; errata, 5 December 2026; since 8 December 2026, msg_1598, the value below is the comparison side's reading only and G is NOT FIXED): G = 6.674 30(15) × 10⁻¹¹ m³ kg⁻¹ s⁻², as CODATA 2022 prints it, with its printed standard uncertainty". AC2 (l.453): "The author, 8 December 2026 (msg_1598, '2. yes'): a value read through a model whose premises fail the tests here stands only as the comparison side's reading and decides nothing. So G is NOT FIXED until our physics computes the raw torsion-balance readings directly; the printed digits above are kept, as that reading". AC2 C6 (l.907): "since 8 December 2026 (the author's word) G is not fixed, its value the comparison side's reading only (lib-anchors AN-11: the 23 of the 27, G among them)". AN-4 (AN l.88, 2 December): "Cavendish 1798 torsion readings: a calibrated torsion contrast, G = κ_tor Δθ/ΔS, through the reductions L7 and L8 (IMPORT)", the number it fixes "the absolute gravitational normalization", no value. AC2 (l.462), listed and not edited: "G. Fixed by torsion-balance readings (Cavendish 1798)." (`AXIOMS_GR_v0.4.html`:97). The general-relativity site's Fundamental Units page, as OBSI section 2 quotes it: "The historical readings fix three: two constants of the electric space, \(\kappa_Q\) and \(s_Q\), and \(G\)".
- Note: the observations named: Cavendish 1798 (OBS-119, OBS-120), its experiment 17, held out (OBS-121), and CODATA 2022 (OBS-122). AN-4's flag, in its words (AN l.88): "**Flag (rule 8):** inside its reduction, one universal G sets the response of every energy. That is GR1, equal fall (`SECONDARY_AXIOMS_v0.2.md`, Part 6). The reduction also holds the shell step (L8)." AN-4's test: "No second observation on file tests G alone. Named candidates: a two-source torsion series (TWO); cG_tide (PILOT-P P7) for the receiver's own response λ_G, which G does not fix (`Unfixed.Constants.lamG`)." OBSI section 2: "Experiment 17 tests the repeatability of the same apparatus, not G against another kind of reading." (OBS:58).

### UNI-006: α, the electric strength

- What: α in K = αħC/d, with F = αħC n_A n_B/d² (AN-6).
- Inventory id: F-UNI-06
- Kind: a number
- Where it enters: AN-6 (AN l.90); DIST-1 DIST-S2; UNI-16.
- State: NOT FIXED
- Would be fixed by: AN-6 (AN l.90): "To register: a calibrated force between registered charge counts at a registered separation".
- The files say: AN-6 (AN l.90), label: "OBSERVED, used as the anchor. Provisional: every value-bearing extraction on file carries theory (review R14). The conventional α = ke²/(ħC) with the Hall value is L15 (IMPORT)." Second observation: "None named yet. Correction 17 asks UNI-16 to fix on one anchor and test on a second; the second is not named." OBSI section 4: "Not found: no public primary run with signed charges, separations, force, apparatus zero and covariance from one calibrated balance" (`FET\sections\EF.md`); "The recoil route (Morel et al. 2020) was not fetched: the author copy sits behind a bot check" (`FET\sections\ALPHA.md`).

### UNI-007: κ_Q, the charge per action, and the elementary charge e

- What: κ_Q in q = κ_Q J_Q (P5), read from the photoelectric slope as κ_Q = 2π/S_V with S_V = dV/dν; and e = κ_Q s* (AN-7; OG Q-d).
- Inventory id: F-UNI-07
- Kind: a number
- Where it enters: AN-7 (AN l.91); OG Q-d (l.480); AC2 AN-7; CONST-BASELINE; MIN-1; FUND-1 F4; SPEED-1 to SPEED-3 (AN-7); OR premise table, P5 (l.827).
- State: NOT FIXED
- State before: FILES DISAGREE
- Would be fixed by: the theory computing the raw readings behind the anchor AN-7 directly, without the relation that the files label IMPORT.
- Settled for now: accepted by the author on 18 December 2026 (msg_2170), on the lead's suggestion. The author's answer of 7 and 8 December (msg_1592: "let's do 2."; msg_1598: "2. yes"), by which a value read through a model whose premises fail the tests here is the comparison side's reading only, is taken to reach κ_Q as it reaches G. No file says so: this is the lead's reading of his answer, for him to correct. The values on file stand as the comparison side's readings.
- The files say: AN-7 (AN l.91): "Millikan 1913 oil drop: q = (b d/E)(1/t_g + 1/t_F), with L6. Millikan 1916 photoelectric slope: dV/dν = 2π/κ_Q, with L5."; the number it fixes: "s_Q and κ_Q; e = κ_Q s*"; label: "OBSERVED raw readings, fixed only through the reductions L5 and L6 (IMPORT) and the primitive-step identification (inventory 4.5)"; last column: "The 1916 reading fixes κ_Q, through L5. The unit is fixed by the standing-wave axiom, s* = ħ (AN-1), so e = κ_Q s*. The 1913 reading, through L6 and the primitive-step identification, then tests the unit; AN-1 holds the test's numbers." AN-11 (AN l.95), in the same file, lists as not yet fixed "the 24 of the Pilot and the rest of the 27 (κ_Q, λ_G and the Forms' constants among them)". OG Q-d (l.480): "FIXED, through IMPORT reductions | κ_Q = 2π/S_V (`Algebra.oil_voltage_inverse`, main line 59), S_V the stopping-voltage slope dV/dν. Millikan 1916 (OBS AN-1): 4.124 × 10⁻¹⁵ V s (Fig. 6), 4.131 × 10⁻¹⁵ V s (Table II), sodium printed 4.128 × 10⁻¹⁵ V s; lithium 4.141 and 4.134 × 10⁻¹⁵ V s. The source gives four digits and prints no uncertainty for the slopes ("perhaps as much as 1 per cent" for lithium). Through L5 (photoelectric relation, IMPORT) and a volt conversion with 3 × 10¹⁰ (L8; QS-14). Held out: lithium, 0.23% above sodium. An explicit decision on this uncertainty (RL-148, RL-151) is not on file." AC2 (l.697 to l.704), "not_placed": "kappa_Q_1e15_per_V_s": "1.522089463948543235689265205077278529165", "kappa_Q_half_per_cent_1e15": "0.007610447319742716178446326025386392645826", "e_1e-19_C": "44173801/27520000" = "1.605152652616279069767441860465116279070", with "CHECK-ANCHORS section 7, evaluated again; not a library value until the fix round places it". AC2 (l.9492): "resolved **[C6]** from the files: AN-7 stands; AN-11's naming of κ_Q is the line in error." The general-relativity site's Summary page, as TO_FIX section 2.18 gives it: κ_Q "Fixed" ("By Millikan's 1916 photoelectric measurement").
- Note: the observations named: Millikan 1916's sodium slope (OBS-158); Millikan 1913 (OBS-001, OBS-002); the lithium sets, held out (OBS-159, OBS-160). AN-7 also names a further test: a primary charge reading whose reduction does not use L6 (AN l.91; the sentence there holds a refused word and is not quoted). e = κ_Q s* takes s* from UNI-001.

### UNI-008: the unit of charge, the proton's charge

- What: the unit of charge e = q_p > 0, with Q = q/e (AN-8).
- Inventory id: F-UNI-08
- Kind: a convention
- Where it enters: AN-8 (AN l.92); OG Q-k (l.487); the whole charges and their modal sums; gap 17 (AN-8).
- State: SET BY A PREMISE
- Value: e = q_p > 0; Q = q/e
- Premise: the convention of the unit of charge: OG Q-k (l.487): "the unit of charge (convention) | FIXED | e = q_p > 0, Q = q/e (AN-8; the reference UNTRACED, QS-10B, IMPORT, AS-P02)"; AN-8 (AN l.92), label: "readings OBSERVED. The reference: UNTRACED (QS-10B), IMPORT (AS-P02)."; AC2 (l.720): "FIXED (a unit by convention)".
- The files say: AN-8 (AN l.92): "The observation that fixes it": "charge readings against the proton's charge"; "The number it fixes": "the unit in which the census's 41 whole charges are integers (0 alarms)" (OBS-018).
- Test on file: OG Q-k (l.487): "Tested: S016CMR, 1.000000000003 ± 0.000000000016 (OBS AN-8)" (OBS-012).
- Note: AN-8's second observation (AN l.92): "The reported neutrality bounds (AP-up-11, AP-up-12) test q_e = −q_p and q_n = 0 on their samples; AMS lithium (whole charges)." (OBS-020).

### UNI-009: λ_G, the receiver's own free-fall response

- What: λ_G, "the receiver's own free-fall response" (registry 3.5), in the release difference −C²λ_G(s₁ − s₂)∇T_ee (AN-9) and in F_G = 1 + λ_G 𝐞ᵀ𝒯𝐞 on the receiver circle K_G of 2 December (OR GRN-65, l.202).
- Inventory id: F-UNI-09
- Kind: a number
- Where it enters: AN-9 (AN l.93); OG G-d (l.581); OR K-G.5 (l.410); `Unfixed.Constants.lamG`.
- State: NOT FIXED
- Would be fixed by: AN-9 (AN l.93): "Named: a differential release of two bodies with different s_G in an independently measured varying tide (cG_tide, PILOT-P P7); a rotated held receiver, 1 + λ_Gχ/2. One fixes, another tests." OG G-d (l.581): "λ_G = [(ω_∥/ω_⊥)² − 1]/χ after subtracting the measured spatial moment (IIG line 697)". OR K-G.5 (l.410): ""ω_n²(H)/ω_n²(0) = 1 + λ_G H. Subtract one and divide by nonzero H. ... A second registered orientation tests the derived slope." (II-gran §4)".
- The files say: AN-9 (AN l.93): "not fixed. Named, not on disk: ALPHA-g 2023 (the fall of antihydrogen, to about 20%); the evidence folder's ALPHA entry is Morel 2020, a different experiment." (OBS-146); "a constant not yet fixed. General relativity's premise is λ_G = 0 (GR1), and the burden is on it." OG G-d (l.581): "On disk at abstract level: MICROSCOPE 2022, η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵, with η(Pt, Pt) = (0.0 ± 1.1) × 10⁻¹⁵ (OBS OC-25), and "no document works out what they bound on λ_G"" (OBS-131); "General relativity's premise λ_G = 0 (GR1) is not taken."
- Note: λ_G is a constant of the receiver circle K_G of the seven spaces of 2 December, superseded by the decision of 18 December; no file read here writes it on the 16.

### UNI-010: c/a of the spin readout

- What: the ratio c/a of the spin readout (AN-10; OG S-f), with a, b, c read from π⁺p elastic cross sections of one set at three angles (AC2 l.801 quotes `delta-spin\README.md`:179: "Within each set the first and last measured angles and the point nearest the midpoint in **cosine** fix $a,b,c$.").
- Inventory id: F-UNI-10
- Kind: a number
- Where it enters: AN-10 (AN l.94); OG S-f (l.505), on the spin space of 2 December; "the spin readout (4 named)" (AN-10).
- State: FIXED ON FILE, NOT RE-CHECKED
- Value: on the LH2 sets at 193.15 MeV: c/a = 3.05 (AN-10, AN l.94); 3.047653115850069760472466749395722403991 (AC2 C9, l.815, three angles 74.8, 110.9, 161.3). A second reduction on file, six-point least squares, LH2: 3.028191063831127289237737930289933178819 (AC2 l.851).
- Uncertainty: ± 0.09 (AN-10); σ 0.09182380443658743698060407621892937708300 (AC2 l.816; "point errors through the full a–c covariance; the common normalization cancels in the ratio; README: the first-order angle bound adds ±0.02", AC2 l.835); six-point least squares σ 0.06837584977555288375884556058506642280274 (AC2 l.852)
- Unit: pure number
- Fixed by: OBS-095, THROUGH A MODEL: the publication's corrections, in AN-10's words "OBSERVED after the publication's corrections (Bethe–Bloch energy loss, GEANT acceptance: I2, IMPORT)" (AN l.94), and the reduction that reads a, b, c from three angles of each set (three numbers from three readings in each set; AC2 l.801); the form in cos θ in which a, b and c enter is not stated in the lines read here. AN-10: "Pavan and others, π⁺p elastic cross sections: 107 values in 18 sets at seven energies"; "Both on file: fix on the LH2 sets and test on the CH2 sets, which agree within their bands."
- The files say: AN-10 (AN l.94): "c/a = 3.05 ± 0.09 (LH2) and 2.95 ± 0.12 (CH2) at 193.15 MeV; c > 0 in all 18 sets". OG S-f (l.505): "FIXED by AN-10 (`ANCHORS_v0.2.md`; OBS AN-10), which holds its values, with their uncertainties, sets and energy, and the label of the publication's corrections (Bethe–Bloch and GEANT, IMPORT)"; "the source gives three digits".
- Test on file: the CH2 sets of the same publication (OBS-095): "2.95 ± 0.12 (CH2) at 193.15 MeV" (AN-10); AC2 C9 (l.830, l.831): 2.952600301274255515568436530936736968201, σ 0.1162029144937880387877319152344937594830; six-point least squares CH2 2.967867336056036601492687017001071355731, σ 0.08800998905975961672010867241706964608575 (OBSI section 2); AN-10: "which agree within their bands".
- Note: c/a is a constant of the spin space of 2 December, superseded by the decision of 18 December; no file read here writes it on the 16.

### UNI-011: the constants not yet fixed (registry 3.5)

- What: the list of constants not yet fixed: "the 24 of the Pilot and the rest of the 27 (κ_Q, λ_G and the Forms' constants among them)" (AN-11), given by AC2 C6 (l.908 to l.933) as LQ, vQ, αQ, aC, νC, MC, LF, vF, IF, ΩS, sS, aI, vI, κI, C, aG, vG, κG, lamG, RE, cE, κE, g, η.
- Inventory id: F-UNI-11
- Kind: a table (a list)
- Where it enters: AN-11 (AN l.95); ROOTS A6 (as TO_FIX gives it); AC2 AN-11; the Forms (AN-11).
- State: NOT FIXED
- Would be fixed by: AN-11 (AN l.95): "each by its named observation, once read (FUND-1 `NotForced.<name>`; T506 to T512)"; "The candidate observations are not on file (D-CONSTANTS, inventory 4.16)." OBSI section 4: "The 24 not forced, with the readings that would fix them, are listed on the fundamental-units page (candidate2 pages.fundamental_units), for example spin "the beat between degrees three and one; the angular impulse of a complete flip of a one-action doublet"."
- The files say: AN-11 (AN l.95), second observation: "Correction 12 asks for a second observation for each; none is named yet." AC2 C6 (l.907): "the 24 of the Pilot (FUND-1 NotForced; λ_G among them); the other three of the 27 are anchored: κ_Q (AN-7), s_Q (AN-1), G (AN-4); since 8 December 2026 (the author's word) G is not fixed, its value the comparison side's reading only (lib-anchors AN-11: the 23 of the 27, G among them)".
- Note: the list is keyed to the seven spaces of 2 December, superseded by the decision of 18 December. Its "C" is, on AC2's inertia row (l.8833), "the clock-comparison speed"; its "η" is the electric receiver's "inverse amplitude" (TO_FIX section 1.7, E-a to E-e), not the η of GRN-015. AN-11's naming of κ_Q is part of the disagreement quoted under UNI-007.

### UNI-012: CA-1, the range of the between-particle overlap

- What: "The range of the between-particle overlap", a candidate anchor (AC2 CA-1, from `OBSERVATIONS_v0.1.md`:132).
- Inventory id: F-UNI-12
- Kind: a number
- Where it enters: AC2 candidate_anchors, CA-1 (l.954 to l.973); UNI-44, UNI-38 (as OBSI quotes them).
- State: NOT FIXED
- Would be fixed by: OBSI section 2, on the 2.2 MeV deuteron gamma line (OBS-063, OBS-064): "The range of the between-particle overlap: "The range inversion of plan section E needs NN or NUC" (UNI-44); "the range is fixed at UNI-44" (UNI-38)." Test named there: "NN (outside), or an independent photodisintegration threshold (not on disk)." (OBS:132)
- The files say: AC2 (l.957): "NOT PLACED (a candidate anchor)"; value (l.963): "λ_meas = 5.576 712 99 (99) × 10⁻¹³ m"; label (l.971): "OBSERVED through λ = 2d sin θ with the optically calibrated silicon spacing (IMPORT)". OBSI section 4: NUC.md "Still missing. The 1999 paper (not public), an independent photodisintegration threshold, and isotope differences."
- Note: the files hold the measured wavelength and give no value of the range.

### UNI-013: CA-2, p, the odds per attempt

- What: "p, the odds per attempt", a candidate anchor (AC2 CA-2, from `OBSERVATIONS_v0.1.md`:133).
- Inventory id: F-UNI-13
- Kind: a number
- Where it enters: AC2 candidate_anchors, CA-2 (l.976 to l.988); UNI-49 (as OBSI quotes it).
- State: NOT FIXED
- Would be fixed by: AC2 (l.986): "**DT.** Decay-time bins of one nuclide."; OBSI section 4: CA-2, DT, "OUTSIDE. Would fix "p, the odds per attempt: "derive the survival form, fix p on one nuclide, test on another" (UNI-49)." (OBS:133)".
- The files say: AC2 (l.979): "NOT PLACED (a candidate anchor; OUTSIDE)"; value (l.984): "none on file".

## Observations named by part B

Each from OBSI, its row as the inventory gives it; Read and Kind mapped as the brief says.


# The three objects, fully numerically defined, version 0.1: Part C, the Collapse

18 December 2026. Written by a Claude writer on `BRIEF_reference_parts.md`, from the rows F-COL-01 to F-COL-29 of `TO_FIX_v0.1.md` (its section 1.5), with `OBSERVATIONS_ON_FILE_v0.1.md`, the Collapse object file and the premise-2 file. Read only on every source. Nothing new is fixed here, nothing is strengthened and nothing is weakened. This part has no line of totals and no line "Complete:"; the lead writes them when the parts are joined.

Short names (paths start at `GR\` unless a full path is given):
- OC = `theory_repo\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` ("l." = its line).
- OR = `theory_repo\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`.
- P2 = `engine_no_textbook\trial1\premise2\PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.6.md`.
- AC2 = `theory_repo\library\ANCHORS_candidate2.json`.
- TO_FIX = `engine_no_textbook\trial1\fixing\TO_FIX_v0.1.md`; OBS file = `engine_no_textbook\trial1\fixing\OBSERVATIONS_ON_FILE_v0.1.md`.
- Site 9.3, 9.4 = `SITES\yang-mass-gap\docs\three-objects\03-object-granularity.html`, `04-object-collapse.html`, HEAD 0e90ef7; line numbers of the HTML source; subscripts written with "_" as TO_FIX writes them.

The author's standing words on the Collapse: "Collapse obeys conservation." (msg_955, OC l.527); how the collapse works is out of scope (OC l.7, l.279, l.571; msg_955). Nothing below derives its workings.

## The Collapse

**The object in mathematics, as on file.**

1. A collapse is an element o ∈ Ω (Ω the finite nonempty set of points); the wave from o after n steps is ψ_n^o(b) = G_n^τ(b, o) (P2 M8, DEFINITION, l.119).
2. ψ_0^o(b) = 1 if b = o and 0 otherwise; in Level 3, o is one event with one internal point; "no number such as 16 is used by the mathematics" (P2 M8a, MATHEMATICS, l.120).
3. The compact form: ℓ ∈ Λ_a(H⁻), X⁺ = 𝒞^{(a)}_{T*,ℓ}(H⁻), (u⁺_{b,d}, π⁺_{b,d}) = π_{b,d} X⁺ on all of K_{b,x_d}; in Lean `after T o z = fun i => component i T o (z i)` (OC l.15 to l.17). "Λ_a and 𝒞's values: how the collapse works, out of scope (msg_955)." (OC l.17)
4. The carrier: z ∈ Π_{i ∈ {M3,1, q, C, F, S, I, G, E}} (Frame → W_i), one block for M3,1 and one for each of seven internal spaces, on every frame (OC l.21).
5. The event: one event time T and one label o for every block and frame; component_i : ℝ → O → (Frame → W_i) → (Frame → W_i), so block i's output reads only block i (OC l.22; COL-5, l.243).
6. The filter: B_o = b_o if passes(o), else 0; ‖x‖² = Σ_i |x_i|² (OC l.23). What an option is, and passes(o), are held by Granularity, GRN-OPT (OC COL-6, l.245).
7. The odds: (a) odds(o) = h(‖B_o‖²/Σ_{o′}‖B_{o′}‖²), h(p) = p on three chance premises; (b) odds(i) = p_i w_i / Σ_j p_j w_j, w = √det h = 1/f on the held rulers; with every option passing and vol_i = V · p_i · w_i, (a) = (b) at every option exactly when REGION-ACTION holds (UNTRACED) (OC l.24; COL-7, l.247 to l.252).
8. Occurrence and the draw: Σ_o odds(o) = 1; Choice = {o // odds(o) > 0}; odds(o) > 0 ⟺ passes(o) ∧ b_o ≠ 0 (OC l.25; COL-1, l.235; COL-8, l.254). Which o is drawn is out of scope (COL-8).
9. Conservation, on A3: wtotal q c = wtotal q b, wtotal q b = Σ_j q_j|b_j|²; equivalently ∀ j, passes(j) ∧ b_j ≠ 0 ⇒ q_j = wtotal q b (OC l.26; COL-14, l.258).
10. At once: Y_A(X^h, T_h) − Y_A(X^{h−1}, T_{h−1}) = 0 on a closed account, Y_A = (E_A, P_A): "a jump d is met by −d at the same T, wherever the other participant is" (OC l.27; COL-9, l.121; A3 item 4).
11. Separately: SeparateMap C := ∃ c, ∀ x a, C x a = c a (x a); a map per dimension and a map per space reach the same candidates (COL-5, l.243; X-4, l.471).
12. The force: centre(p, w, x) = Σ_i p_i w_i x_i / Σ_i p_i w_i; the force is centre − c (COL-24, l.97).
13. Decay as first passage: S_n = q^n; S(u) = e^{−rpu} on a constant opportunity rate r and split share p; S(u) = q^{⌊u/Δ⌋} for opportunities Δ apart (COL-22, l.275).
14. CE's spin analyser: W = Γ(9Q/2 + n·S), 𝒜(τ) = ∫_{τ₀}^{τ} W(u) du, the event at the first ready τ with 𝒜 ≥ s* (COL-30, l.131); p_σ = ½ + σ n·S/Q (COL-33, l.165).
15. Out of scope by the author's word: which label is drawn; the values of 𝒞^{(a)}_{T,ℓ}; how daughters are assembled (COL-25, l.279; OC l.571).
16. Held by the other objects, so not entries here: free evolution between collapses (the Geometry, GEO-X-20; COL-18, l.271); the minimum step and its pure-time case (Granularity, GRN-20 and GRN-25; COL-19, l.127; COL-27, l.101); the options and the filter (GRN-OPT); ħ and C (AN-1, AN-2) (OC l.42).
17. The seven internal spaces: OC is written on the seven internal spaces of 2 December (l.21). The author's decision of 18 December, msg_2159 (GEOM S3, as TO_FIX l.25 quotes it): "The site's 16: x, y, z, ct and 12 internal directions (1 charge, 3 spin, 8 colour), with flavour, inertia and the two couplings carried without coordinates of their own." It supersedes those seven spaces. The Collapse's per-space rows (OC Layer 3: Q-, S-, C-, F-, I-, G-, E-; TO_FIX's compact table under 1.5) have not been rewritten on the 16. They are not entries of this part, except S-1 and S-2, which stand in row F-COL-29. Of the files read here only P2 M8 is written in a setting that holds the 16: in Level 3 the point o is one event with one internal point (P2 l.28, l.120).

### COL-001: a collapse is one point o of Ω

- What: A collapse is an element o ∈ Ω, Ω the finite nonempty set of points of P2's setting; the wave from o after n steps is ψ_n^o(b) = G_n^τ(b, o). Symbol: o.
- Inventory id: F-COL-01
- Kind: a definition
- Where it enters: P2 M8a (l.120), the wave at step 0; P2 M3b and M5a, which define G_n and G_n^τ (l.52, l.80).
- State: A DEFINITION
- Value: o ∈ Ω; ψ_0^o(b) = 1 if b = o and 0 otherwise. In Level 2, o is one event (x, y, z, t); in Level 3, o is one event with one internal point (P2 M8a, l.120).
- Defined in: the mathematics file of P2, "a particle takes all possible paths": item M8, labelled DEFINITION ("it names an object. Nothing is claimed.", P2 l.8), under the sentence S8 (P2 l.117).
- The files say: P2 l.117, S8: "A collapse is one point of x, y, z, t. In 16 D it is one point of all 16." P2 l.119, M8 (DEFINITION): "A collapse is an element o ∈ Ω. The wave from o after n steps is ψ_n^o(b) = G_n^τ(b, o)." P2 l.120, M8a (MATHEMATICS): "It has one value of each coordinate that has values (section 0); for a coordinate without values the point is still one point, with no number attached. The number of coordinates is |ι|; no number such as 16 is used by the mathematics."
- Note: P2 labels M8 DEFINITION, not MODEL PREMISE; TO_FIX writes "FIXED ON FILE (DEFINITION)". S8 is the lead's sentence to the author (P2 l.5), not the author's own words. P2's point o and OC's label o are two objects that share a letter; no file read here joins them.

### COL-002: the external block M3,1 is in the event

- What: whether the collapse acts on the external block M3,1 as well as on the internal spaces; in OC's words "The external block is in the event (choice)".
- Inventory id: F-COL-02
- Kind: a choice
- Where it enters: R4 (OC l.40) and COL-2 (OC l.237), as OC M-1's column "What rests on it" gives them (l.304); the carrier (OC l.21).
- State: SET BY A PREMISE
- Value: the event acts on M3,1 and on every internal space: z ∈ Π_{i ∈ {M3,1, q, C, F, S, I, G, E}} (Frame → W_i) (OC l.21; M-1, l.304).
- Premise: the author's definition of the collapse, msg_992, as OC l.527 quotes it: "We've already defined collapse. Don't use my restatement here. It was loosely defined as acting on every internal space and also m3,1 on particle in the causual boundary (past, present and future)."; with msg_76 and msg_885 (OC l.40, l.518, l.526). OC l.502 labels the author's words: "Each is a HINT (rule 7); none carries a result."
- The files say: OC l.304, M-1: "FIXED | every internal space "and also m3,1" (msg_992); the history's external block (DefinedOptions D1)". OC l.40: "**Earlier and different, 13 Nov 2026, 08:35 (msg_66):** "I don't think the collapse effects the internal dimensions, just m3,1." **Later, 14:42 (msg_76):** "Collapse has to happen on the internal dimensions as well as just m3,1." The later leads; msg_66 is kept beside it." OC l.586: "No result on file rests on msg_66."
- Note: The list of blocks is OC's seven internal spaces of 2 December, superseded for the internal spaces by msg_2159 (passage, item 17); this row is not rewritten on the 16.

### COL-003: the centre of the odds is a place in M3,1

- What: the centre of the odds, the mean of the places x_i of M3,1 with the factors p_i w_i; in OC's words "The centre is a place in M3,1 (convention)".
- Inventory id: F-COL-03
- Kind: a convention
- Where it enters: COL-24 (OC l.97), the force as centre − c; the export COL.offset (OC l.73).
- State: SET BY A PREMISE
- Value: centre(p, w, x) = Σ_i p_i w_i x_i / Σ_i p_i w_i, with x_i places of M3,1 (OC M-2, l.305; Lean `centre`, GEM\Odds\CurvedOdds.lean:297).
- Premise: the convention of OC M-2 (l.305), on the author's words msg_65, "The center is in m3,1" (OC l.99, l.517), which COL-26 labels HINT, the formula itself a definition: "Label: HINT; the definition mathematics." (OC l.99).
- The files say: OC l.305, M-2: "FIXED | centre(p, w, x) = Σ_i p_i w_i x_i / Σ_i p_i w_i (GEM\Odds\CurvedOdds.lean:297); msg_65". OC l.99: "State: **DEFINED.** A centre inside an internal space is not defined on file."
- Note: The factors p_i and w_i are held by the Geometry, GEO-X-19 (OC l.42): for one body w = 1/f, the home's state FIXED (OC M-3, l.306); for several bodies and for the other forces, the home's state NOT FIXED (OC M-4, l.307).

### COL-004: the step from the offset to an acceleration

- What: the function that takes the offset of the odds' centre to an acceleration; in OC's words "The step from the offset to an acceleration (function)".
- Inventory id: F-COL-04
- Kind: a function
- Where it enters: "F1's link to an acceleration (gap 3)" (OC M-6, l.309); COL-24 (l.97): "the step from offset to acceleration is gap 3".
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OC l.309: "P-TICK2, P-SPREAD-TICK, P-LOCAL-READ (UNTRACED) give −g at first order (ODDS-5); no data on file names what fixes them: not yet understood." Of MOMENTUM-1 (l.309): "what gives the condition is not yet understood); its toy has no motion, so it does not give this step".
- The files say: OC l.309, M-6: "NOT FIXED". OC l.109: "**Not defined here:** what the collapse sets at t + 1 (COL-17); w for several bodies and for the other forces; the step from offset to acceleration."
- Note: P-TICK2 (OC l.129): "the offset per collapse tick is an acceleration times the tick squared", acc = offset/τ²; the tick τ is COL-014.

### COL-005: the external spatial phase of a pattern

- What: the phase that a pattern carries along the external rulers; in OC's words "The external spatial phase of a pattern (function)".
- Inventory id: F-COL-05
- Kind: a function
- Where it enters: "COL-27 (a pointer; its home GRN-20); the spatial and mixed minimum step" (OC M-7, l.310).
- State: NOT FIXED
- Would be fixed by: OC l.310 quotes II-C Appendix D: "Obtain a spatial wave or measured translation phase in the external ruler, or a finite bound on Σ w_j|k_j|. Measure independent spatial and temporal phase changes for the same preparation." No such reading is on file.
- The files say: OC l.310, M-7: "NOT FIXED".
- Note: In that quotation w_j is the action share w_j = |b_j|²/Q, not the local factor (OC l.615).

### COL-006: the reach of one cycle, r < CΔt

- What: for Δt > 0, if the same piece's r/Δt is a finite SPEED-2 speed with positive rest energy, then r < CΔt (OC COL-28, l.103). Symbols r, Δt, C.
- Inventory id: F-COL-06
- Kind: a relation
- Where it enters: D7; msg_934 (OC M-9, l.312, "What rests on it"); COL-28 (l.103).
- State: GIVEN BY THE MATHEMATICS
- Value: r < CΔt, for Δt > 0, whenever the same piece's r/Δt is a finite SPEED-2 speed with positive rest energy.
- Derived in: OC COL-28 (l.103), from COLLAPSE-DEF D7; Lean `reach_of_clock_speed` (CFO\DefinedReach.lean:33). Derived on the IP3 clock q² = 1 − V²/C², which OC labels IMPORT ("local special relativity", l.103, l.644). C's number is held by AN-2 (OC M-11, l.314, a pointer; Part B, F-UNI-02).
- The files say: OC l.312, M-9: "FIXED, on an IMPORT | on the IP3 clock q² = 1 − V²/C² (IMPORT); its test: "the internal clock rate of an identified moving piece compared with √(1 − V²/C²), with V read by time of flight" (COLLAPSE-DEF Appendix C)". OC l.103: "Label: rests on the IP3 clock q² = 1 − V²/C² (IMPORT, local special relativity); OPL-0062's r ≤ cΔt stays an IMPORT. Lean: `reach_of_clock_speed` (CFO\DefinedReach.lean:33). State: **DEFINED** (on an IMPORT)."
- Note: The premise of this derivation is an IMPORT, by OC's own label. The test OC names (COLLAPSE-DEF Appendix C, quoted above) is not made and its readings are not on file. OC l.107 lists among the misuses "OPL-0062 r ≤ cΔt as a universal bound (an IMPORT, D7)".

### COL-007: the zero pairing of the photon's distinguished outcomes

- What: the zero ⟨φ_μ, φ_λ⟩ = 0 of the pairing of the photon's distinguished outcomes, which C5's "separate" step needs; in OC's words "a needed zero".
- Inventory id: F-COL-07
- Kind: a zero
- Where it enters: "C5's "separate" step (TAGS)" (OC M-10, l.313).
- State: NOT FIXED
- Settled for now: accepted by the author on 18 December 2026 (msg_2170): left as it is. No word of the author's and no mathematics on file says whether the zero pairing is a value of the Geometry's overlap or a condition of the Collapse's separate step. It is not yet understood.
- Would be fixed by: OC l.313, data named: "resolve both terminal actions in a single trial and compare the outgoing phase against a prepared reference"; "recombine the two components while controlling their relative phase, then resolve the terminal transfer in a separately prepared analyser" (COLLAPSE-1 Part 3). Neither reading is on file.
- The files say: OC l.313, M-10: "NOT FIXED | disjoint supports are excluded by C2 (AUDIT_B B-6)".
- Note: OC l.974: "M-10, the zero pairing of the photon's outcomes, stays a constant of this file until the author answers `FIX_LOG_2.md`'s question for him".

### COL-008: what the collapse at T sets at frame t + 1

- What: the function giving what the collapse at the event time T sets at the next frame t + 1 (the centre for t + 1); in OC's words "What the collapse at T sets at frame t + 1 (function)".
- Inventory id: F-COL-08
- Kind: a function
- Where it enters: C1; COL-17 (OC M-12, l.315; COL-17, l.95, "Motion carried to the next frame"); registry entry 2.3.
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OC l.315: "not yet understood what fixes it. msg_46's example (centres (0,0,−.56,−1), (0,0,0.5,0), (0,0,0.52,1) after the collapse; next centre (0,0,0.52); "I deliberately didn't move all +.5") and msg_76 ("We can fix the finer points of the collapse based on observed data from particle decay") point to decay data; none is named as fixing it".
- The files say: OC l.95, COL-17: "In Lean D_i(T, o, f) may depend on the frame f; "No supplied C06 rule chooses its displacement or phase" (PAP1-21, COLLAPSE-1 Part 1)." and "Which D is drawn is the draw, out of scope; what the collapse at T sets at frame t + 1 is to define."
- Note: OC l.537 sets RL-224's "yes" to an equal rigid move against msg_46, both kept; the rigid move stated as the author's model is listed among the misuses (OC l.560).

### COL-009: one event time T for every block and frame

- What: one event time T, read on one named observer's clock, shared by every block and every frame; in OC's words "One event time T for every block and frame (convention)".
- Inventory id: F-COL-09
- Kind: a convention
- Where it enters: COL-9 (OC TM-1, l.327; COL-9, l.121).
- State: SET BY A PREMISE
- Value: one T and one label o for every block and frame: `Event.after T o` (OC l.22, l.327).
- Premise: the convention of II-C's I03-TIME, "Fix observer A, a clock T" (OC l.327), built into the Lean type `Event` (CFO\Ownership.lean:348, :352; COL-4, l.241).
- The files say: OC l.327, TM-1: "FIXED | `Event.after T o`; I03-TIME: "Fix observer A, a clock T"". OC l.121: "State: **DEFINED** on one named observer's clock T."
- Note: Whose time T is across separated bodies is COL-012, NOT FIXED.

### COL-010: every frame, past and future

- What: the collapse acts at one event time T on every frame of each block, past and future; in OC's words "Every frame of the history (choice)".
- Inventory id: F-COL-10
- Kind: a choice
- Where it enters: COL-11 (OC TM-2, l.328; COL-11, l.125).
- State: SET BY A PREMISE
- Value: component_i acts on the whole of Frame → W_i at one event time T (OC COL-11, l.125); "One common label selects the outcome at all history times" (C1's Lean line, as OC l.125 quotes it).
- Premise: registry entry 2.3 (`THINGS_THAT_JUST_ARE.md`), "It happens at all times, and carries motion to the next frame" (as OC l.95 quotes it), labelled "REGISTRY 2.3 (just is)" (OC l.125); msg_871, "When we collapse at t, we also collapse at t+1, t-1, etc." (OC l.526).
- The files say: OC l.328, TM-2: "FIXED | registry 2.3; msg_871". OC l.125: "Label: REGISTRY 2.3 (just is); ALL-TIMES UNTRACED as a formalization. Lean: `Event` (CFO\Ownership.lean:348), `shiftHistory` (CFO\DefinedOptions.lean:85). State: **DEFINED.**"
- Note: OC l.537 keeps RL-617 ("only at a tick") beside msg_871 and registry 2.3 ("in all times"); OC l.588: "No result uses two of these on one object."

### COL-011: the conversion of an apparatus clock to T, and the zero residual of (T)

- What: two items in one row. (i) The conversion of an apparatus clock to the event time T. (ii) The zero residual of (T) at each reading of a closed account, Y_A = (E_A, P_A). In OC's words "The conversion of an apparatus clock to T (function)"; "The zero residual of (T) at each reading of a closed account (zero)".
- Inventory id: F-COL-11
- Kind: a function; a zero
- Where it enters: (i) COL-30 and every space's clock (OC TM-7, l.333); (ii) COL-9 (OC TM-8, l.334).
- State: SET BY A PREMISE
- Value: (i) dτ = f_lab dT; ω_T = fω_u, E_T = fE_u, ω_TΔT = ω_uΔu, E/ω invariant (OC l.333).
  (ii) Y_A(X^h, T_h) − Y_A(X^{h−1}, T_{h−1}) = 0 (OC l.334).
- Premise: A3, the author's AXIOM (OC l.632; msg_963, msg_966): item 2 for (i), "An energy E that the frame at a place reads counts f·E in the units of the far frame A, where f is the clock rate there" (`A3_AND_P0_v0.5.md`, item 2, as OC l.333 quotes it, "stated in A3 as defined"); item 4 for (ii) (OC l.334).
- Derived in: (i) is also derived in the Geometry file: "is DERIVED in the Geometry file (GEO-E01, GEO.clockConvert)" (OC l.333).
- The files say: OC l.333, TM-7: "FIXED | dτ = f_lab dT; ω_T = fω_u, E_T = fE_u, ω_TΔT = ω_uΔu, E/ω invariant (II-C §4), on RP premises 3 and 5 (IMPORT into II-C). ... "IMPORT into II-C" is the appendix's history". OC l.334, TM-8: "FIXED | Y_A(X^h, T_h) − Y_A(X^{h−1}, T_{h−1}) = 0 (A3 item 4)". OC l.121, COL-9: "If the second change occurs later, the intermediate residual is d. Thus compensation by −d is required at the **same** T, wherever the two participants are."
- Note: The row joins two items of different standing: (i) is stated in A3 as defined and derived in the Geometry file; (ii) is A3 item 4 itself. A difference that OC sets out for the author, not settled there (ALERT C-A, l.121): C1-2D §1.3, "Conservation is enforced by a checked complete balance, not used to assert that it uniquely requires instantaneous global collapse.", against A3 item 4 (v0.5), "Momentum, at every moment. Changes are at once. The forces at one moment add to zero."; OC: "No equation contradicts another; EP-9 holds the question open as N8." The value is not touched by it.

### COL-012: whose time T is across separated bodies

- What: which time T reads across separated bodies between which a force acts, the at-once moment; in OC's words "Whose time T is across separated bodies (convention)".
- Inventory id: F-COL-12
- Kind: a convention
- Where it enters: A3 item 4; C1; result 5; EP-9 (OC TM-3, l.329). The Geometry file's row 1-l and D-15 and the Granularity file's R-9 point here (OC l.123); so does TO_FIX F-GEO-20.
- State: NOT FIXED
- Would be fixed by: OC l.329: "data: "clocked onsets at separated sites" (central result 5; not made) and "the swapped-site onset comparison above, carried out by observers in relative motion" (lag sum 2d/C against zero; COLLAPSE-DEF Appendix C); not on file".
- The files say: OC l.329, TM-3: "NOT FIXED | the home of the at-once moment, with COL-10 (who holds what, Q1; msg_1101); the hint msg_611 (A's time carried inward; a conditional yes)". OC l.123, COL-10: "No equation names whose time T is across bodies between which a force acts (FR-6: such a frame is one place)." and "State: **MISSING** (agrees with T-18; the audit does not cite msg_611)." and "What T reads across separated bodies stays to define; the observation named on file is clocked onsets at separated sites (central result 5)."
- Note: General relativity's premise touched, as OC l.655 and l.657 name it: "*A change travels at the speed of light* (GR4; EP-9). The Collapse takes one T and compensation at the same T (COL-9); a waiting force changes the momentum (`delayed_force_changes_momentum`). Deciding: clocked onsets at separated sites; the swapped-site comparison gives a lag sum 2d/C for a retarded onset and zero for a common update (COLLAPSE-DEF Appendix C)." and "*"At once" at separated places has no frame-independent meaning.* The Collapse's T is one observer's clock; whose time it is across bodies is not yet fixed (TM-3). Deciding: the swapped-site comparison by observers in relative motion." The OBS file, section 4, lists DO-4 ONSET as deciding "GR4: a change between separated places is carried at c (EP-9)", NOT YET MADE. msg_611, to "at once in whose time (the time that the frames with no force share, which is A's time carried inward)": "If that is correct, then the answer to all three of them is yes." (OC l.522). The author: "I think they all change instantanously. The reason it looks that way is because we're observing them thru light." (msg_434, OC l.521). A sentence of RL-586 at OC l.512 holds a refused word and is not quoted.

### COL-013: one T* for a whole correlated configuration

- What: whether one event time T* serves a whole correlated configuration; in OC's words "One T* for a whole correlated configuration (choice)".
- Inventory id: F-COL-13
- Kind: a choice
- Where it enters: "I03-TIME's necessity" (OC TM-4, l.330); COL-9's stop on the necessity for the whole correlated configuration (l.121).
- State: NOT FIXED
- Would be fixed by: OC l.330: "Intermediate recipient readings and phase-sensitive comparisons distinguish the alternatives" (II-C Appendix D); "compare the onsets of the local physical changes (top recoil or probe torque, oscillator energy, pointer) at separated participants on registered clocks, with instrument latencies removed" (II-C Appendix C); "not on file".
- The files say: OC l.330, TM-4: "NOT FIXED". OC l.137: "**Not defined here:** whose time T is across separated bodies (COL-10); the collapse tick (COL-20); the necessity of one T* for a whole correlated configuration (I03-TIME's stop)."

### COL-014: the collapse tick τ

- What: the collapse tick τ; P-TICK2: "the offset per collapse tick is an acceleration times the tick squared", acc = offset/τ² (OC COL-20, l.129). Symbol τ.
- Inventory id: F-COL-14
- Kind: a number
- Where it enters: P-TICK2; ODDS-5; the one-cycle reach (OC TM-5, l.331); Lean `acc_of_candidates` (GEM\Odds\CurvedOdds.lean:607) "takes τ as data" (l.129). The Granularity file's K-1.7 points here (OR l.292), and so does TO_FIX F-GRN-31.
- State: NOT FIXED
- Would be fixed by: OC l.331: "Register the cycle against the observer's clock and identify r/Δt for the same piece in SPEED-2" (COLLAPSE-DEF Appendix D, F4). No such reading is on file.
- The files say: OC l.331, TM-5: "NOT FIXED | the home of the tick (who holds what, row 17; RL-617: "Yes, it's part of my Collapse"); ... its scale reference "stops at registry entry 3.3 (just is) and awaits registration" (D7)." OC l.129, COL-20: "τ is a free symbol. CE §1.2: "A universal minimum duration or global tick. Not claimed." C1-2D §06: "Thus the finite duration follows from an interaction rate and C-TRIG, not from a universal minimum time."" and "State: **MISSING** (agrees with T-21)." OR l.292, K-1.7: "RL-622: natural scale π/ω_max, "its scale needs omega_max, from the vacuum's energy, A7"; B53 OPEN."
- Note: TO_FIX section 3, D-10, sets the two scale references side by side (OC TM-5: registry entry 3.3; OR K-1.7: π/ω_max). Neither file gives a value, and both say it is not yet understood whether they name one scale: OC l.331, "whether that and D7's reference name one scale is not yet understood"; OR l.292, "whether that and RL-622's π/ω_max name one scale is not yet understood. Not a question for the author since CHECK-OBJ (its section 6): a derivation task, `FIX_LOG_2.md`, task T-2." The difference does not touch a value, so the state is NOT FIXED and D-10 stands here. ω_max is itself NOT FIXED (OR K-X.13; Part B).

### COL-015: λ_μ = r_μ p_μ for the stopped positive muon

- What: the one combination λ_μ = r_μ p_μ of the opportunity rate r_μ and the split share p_μ of the stopped positive muon, read as the inverse of its mean life: "mean 2.1969803(22) μs ..., inverse 455170.22(46) s⁻¹, the one combination λ_μ = r_μ p_μ" (OC COL-22, l.275). Symbol λ_μ.
- Inventory id: F-COL-15
- Kind: a number
- Where it enters: "(3) for that parent" (OC TM-10, l.336), that is S(u) = e^{−rpu} on a constant opportunity rate (II-C (3); OC l.275); "DY's numerical anchor" (l.336).
- State: FIXED ON FILE, NOT RE-CHECKED
- Settled for now: accepted by the author on 18 December 2026 (msg_2170), on the lead's suggestion: an entry whose held-out test has been made and comes out apart keeps its state, with the test written into it.
- Value: λ_μ = 10000000000000/21969803 s⁻¹ (AC2, candidate2 C11, "fraction"), exact as the inverse of 2.1969803 μs; its evaluation 455170.2170474628288656024817336778122225 s⁻¹ (AC2, l.6932, l.10806 to l.10809, 40 digits shown); OC displays λ_μ = 455170.22(46) s⁻¹ (l.336).
- Uncertainty: δλ = δτ/τ² = 0.4557958382714757267073926242370453603474 s⁻¹ (AC2, l.6933, l.10810); OC displays "(46)" (l.336). From the mean's printed "(22)" in "2.1969803(22) μs".
- Unit: s⁻¹
- Fixed by: OBS-075, THROUGH A MODEL: the exponential fit of the paper's Eq. (13), N(t) = N e^{−t/τ_μ} + C (read at full text on 18 December 2026; the paper prints the mean life and no decay rate, so λ_μ is the files' own inverse); the file's label is "MuLan, an evaluated value, IMPORT". OC l.336, TM-10: "FIXED, by an IMPORT anchor | mean 2.1969803(22) μs (MuLan, an evaluated value, IMPORT); λ_μ = 455170.22(46) s⁻¹ with δλ = δτ/τ² (II-C, C-decay); DY's numerical anchor". One combination from one observation: OC l.340, "for the muon only the product r_μ p_μ is fixed while neither factor is (TM-10, TM-11)".
- Test made: on 18 December 2026 the mean life of OBS-075 (MuLan 2013: 2 196 980.3 ± 2.2 ps) was set beside two other measurements, each read at its source. (1) OBS-901, FAST 2008, another experiment at the same laboratory with another beam line, target, detector and clock: 2 197 083 ± 32 (stat) ± 15 (syst) ps. The difference is +102.7 ps; FAST's two uncertainties together are 35.34 ps (the root of 32² + 15², shown at four digits), and with MuLan's 2.2 ps added the same way, 35.41 ps; the difference is 2.90 times that. (2) OBS-902, MuLan's own run of 2004 (Chitwood and others 2007), whose data are not in the 2013 value but which shares the beam line, the detector and the form of the fit: 2 197 013 ± 21 (stat) ± 11 (syst) ps. The difference is +32.7 ps; its two uncertainties together are 23.71 ps, with MuLan's 2.2 ps added 23.81 ps; the difference is 1.37 times that. All three values come through the same model: a fit of one falling exponential with one constant mean life, and a background. So the test compares three fits of that form; it does not test the form. The state of this entry is left as it is: the held-out value of the separate experiment lies 2.90 of its own uncertainties above the value on file, and the reading of 1/τ_μ as r_μ p_μ rests on a condition the files label UNTRACED (Note).
- The files say: OC l.275: "Stopped positive muon: mean 2.1969803(22) μs (MuLan, evaluated, IMPORT), inverse 455170.22(46) s⁻¹, the one combination λ_μ = r_μ p_μ." and "Label: first passage mathematics; (3) conditional on DY T3 (UNTRACED)". OC l.650, premise table: "MuLan's evaluated mean | IMPORT | TM-10". AC2, flag F5.2 (l.9928): "MuLan's value agrees at its source; **[C11]**: its entry is added after AN-11 for the anchors file."
- Note: The reading of 1/τ_μ as r_μ p_μ rests on II-C (3), S(u) = e^{−rpu}, "conditional on DY T3 (UNTRACED)" (OC l.275); which form the survival function has is COL-017, NOT FIXED. The inventory also lists the PDG 2026 mean life of the μ, OBS-076, "(2.1969811+-0.0000022)E-6" s; no Collapse file read here uses it for λ_μ. Its digits are those of the MuLan paper's own average of every entry of its Table V, MuLan's included ("2 196 981.1 ± 2.2 ps"), and the Particle Data Group's database on disk (`pdgall-2026.0.sqlite`, node S004T, read on 18 December 2026) shows that OBS-076 is the Group's average of eight measurements of which the MuLan measurement of OBS-075 is the first, so it is not a reading held apart from OBS-075. The seven other measurements in that average do not use MuLan's 2013 data, among them "(2.197083 +-0.000032 +-0.000015) E-6" s (Phys. Lett. B 663, 172, 2008; Barczyk and others, FAST); none of them has been read at its source.

### COL-016: r_μ and p_μ separately

- What: the opportunity rate r_μ and the split share p_μ of the stopped positive muon, each apart from the other; in OC's words "r_μ and p_μ separately (numbers)".
- Inventory id: F-COL-16
- Kind: numbers
- Where it enters: "a named parent's prediction" (OC TM-11, l.337).
- State: NOT FIXED
- Would be fixed by: OC l.337 quotes II-C Appendix D: "obtain separately calibrated opportunity and daughter counts against parent time. MuLan's primary positron time histograms, exposure and corrections are needed for an independent survival reduction"; "not on file ("No primary detector histogram, exposure and correction data are frozen here")".
- The files say: OC l.337, TM-11: "NOT FIXED". OC l.340: "Known relation: for the muon only the product r_μ p_μ is fixed while neither factor is (TM-10, TM-11)."
- Note: The product is COL-015.

### COL-017: the form of the survival function

- What: which of three forms the survival function of a decaying parent has; in OC's words "The survival law's form: constant rate, opportunities Δ apart, or a prepared phase (function)": S(u) = e^{−rpu}; S(u) = q^{⌊u/Δ⌋}; or a phase advanced per opportunity (OC COL-22, l.275).
- Inventory id: F-COL-17
- Kind: a choice of three
- Where it enters: "result 10's rates" (OC TM-12, l.338); COL-22 (l.275); COL-015.
- State: NOT FIXED
- Would be fixed by: OC l.338 quotes II-C Appendix C: "A survival curve resolved at the opportunity spacing, with tagged survival after each opportunity, decides between them for a named parent"; "not on file".
- The files say: OC l.338, TM-12: "NOT FIXED". OC l.275: "for opportunities Δ apart S(u) = q^{⌊u/Δ⌋}, with the same mean Δ/p (survival 1 against e^{−1/8} = 0.8824969025845954028648921 at age 1 s in the worked numbers; II-C gives "e^{-1/8}=0.88249690"; 40-digit evaluation, 25 significant digits shown); a phase advanced by 1/4 turn per opportunity with split interval [0, 0.02) leaves a permanent survivor fraction 0.92 (against 0.98ⁿ for a fresh phase)."
- Note: The OBS file, section 4, names CA-2, DT, "Decay-time bins of one nuclide.", OUTSIDE, which would fix "p, the odds per attempt: "derive the survival form, fix p on one nuclide, test on another" (UNI-49)." (OBS:133); not on disk. Part B holds CA-2 (TO_FIX F-UNI-13).

### COL-018: it occurs; one label; separate maps; where it acts; rejected labels have zero odds

- What: five items of the joint event, in OC's words: "It occurs; Σ odds = 1 (zero and normalization)"; "One label for every block and frame (convention)"; "Separate maps (choice)"; "Where it acts: every internal space and M3,1 (choice)"; "Rejected labels have zero odds (zero)" (OC X-1, X-2, X-3, X-5, X-9, l.468 to l.476).
- Inventory id: F-COL-18
- Kind: choices; zeros
- Where it enters: COL-1, COL-8, COL-5, R4 and COL-12 (OC l.468 to l.476, "What rests on it").
- State: SET BY A PREMISE
- Value: (X-1) Σ_{o passing} odds(o) = 1 and ∃ o, passes(o) ∧ 0 < odds(o) (OC COL-1, l.235).
  (X-2) one label o and one T for every block and frame: `shiftHistory D θ T o z = fun i f => centreShift (D i T o f) (θ i T o f) (z i f)` (OC COL-8, l.254).
  (X-3) SeparateMap C := ∃ c, ∀ x a, C x a = c a (x a) (OC COL-5, l.243).
  (X-5) every internal space and M3,1 (OC l.472).
  (X-9) ¬passes(o) ⇒ odds(o) = 0 (OC l.56).
- Premise: X-1: registry entry 2.1 (just is) and msg_933, "The odd some something happenning is 1 by definition" (OC l.468). X-2: the convention of the Lean types, `shiftHistory … T o …` and `Event.after T o` (OC l.469). X-3: msg_714, "Yes, and remember that our premise that it collapses everywhere at once and separately in each internal dimension" (OC l.524), with SEPARATE UNTRACED (OC l.243). X-5: msg_992 (OC l.472, l.527). X-9: the chance premise OC names "ChanceMerge", UNTRACED (OC l.56, l.248, l.635).
- Derived in: the sum of X-1 is a Lean theorem on the chance premises, `surviving_odds_sum_one` and `exists_positive_choice` (CFO\DefinedOptions.lean:221, :230; OC l.235); X-9 is the Lean theorem OC names at l.476 (CFO\DefinedOptions.lean:169).
- The files say: OC l.468, X-1: "FIXED | registry 2.1; msg_933 ("The odd some something happenning is 1 by definition")". OC l.469, X-2: "FIXED | `shiftHistory … T o …`; `Event.after T o`". OC l.470, X-3: "FIXED | msg_714; `SeparateMap`; built into `Event` (HIDDEN CHOICE, COL-5); results that use it depend on which basis the spaces have (A2's footnote, COL-5)". OC l.472, X-5: "FIXED | msg_992 (msg_66 kept beside it)". OC l.476, X-9: "FIXED | `zero_odds_of_merge`". OC l.235: "Label: occurrence REGISTRY 2.1 (just is; msg_892, msg_933); ChanceMerge, ChanceCertain UNTRACED."
- Note: X-3 is a HIDDEN CHOICE (OC l.243): "the structure entry `component : (i : S) → ℝ → O → (Frame → W i) → Frame → W i` lets block i's output read only block i's history, every correlation carried by the common label o (`separate_maps_obstruction`, CFO\Ownership.lean:500). No theorem statement that uses `Event` names this; it is msg_714's premise, built into the type." A2's footnote, as OC l.243 quotes it: "Results that use only totals and sizes stay the same under a change of basis. Results that use "the collapse acts separately on each internal space" and "no finer than an internal space" (registry 2.2) depend on which basis the spaces are. For those, the choice of basis is part of the physics." Which basis it is, OC l.243 says, "is not fixed on file (X-11's comparison basis)". The spaces of X-3 and X-5 are OC's seven of 2 December, superseded for the internal spaces by msg_2159 and not rewritten on the 16. The row joins premises (X-1 to X-5) with a theorem on a premise (X-9); SET BY A PREMISE holds of all five.

### COL-019: per space or per dimension

- What: whether the collapse has one map per internal space or one per dimension; in OC's words "Per space or per dimension (choice)".
- Inventory id: F-COL-19
- Kind: a choice
- Where it enters: msg_871, msg_968 (OC X-4, l.471, "What rests on it"); COL-5 (l.243); Layer 1, line 8 (l.28).
- State: FREE BY RESULT
- Shown in: OC X-4 (l.471): "both reach exactly the candidates: `some_map_iff_candidate`, `some_block_map_iff_candidate` (CFO\Decay.lean:199, :207)"; OC l.587: "In math both reach exactly the candidates (`some_map_iff_candidate`, `some_block_map_iff_candidate`): FREE BY RESULT on the interface, so no alarm."
- The files say: OC l.526, msg_871: "The collapse happens on either (a) every space, or (b) every dimension. So, if we have 26 dimensions, there would be 26 different collapses." msg_968: "This is just a natural result of the collapse acting on each dimension independently (but because there are no valid solutions where it acts on independent internal dimensions, it looks like it acts on internal spaces) based on what granularity allows."
- Note: The result is shown on OC's seven-space carrier; it is not rewritten on the 16.

### COL-020: the domain of the collapse

- What: the set of events on which the collapse acts; in OC's words "Its domain: the particles within the causal boundary, past, present and future (choice)".
- Inventory id: F-COL-20
- Kind: a choice
- Where it enters: COL-3; C1; C2 (OC X-6, l.473).
- State: FILES DISAGREE
- The files say: OC l.473, X-6: "NOT FIXED | "I think the cosmology work will be required in order for us to get the complete definition" (msg_992); no data named: not yet understood". OC l.239, COL-3: "No equation restricts the event's domain; the causal boundary is κ_P(Q) = 0 (CB-1), which the author asks to "include past, present and future"." and "State: **PROSE ONLY.**" Site 9.4 l.304: "Write B_P(t) for the region inside its causal boundary at t."; l.305: "𝒟_P = {(t, x) | −∞ < t < +∞, x ∈ B_P(t)}"; l.308: "The domain is a premise." and "Which readings to match and how to compare the histories across frames remain open."
- Note: TO_FIX section 3, D-19. The author's definition, msg_992 (OC l.527): "It was loosely defined as acting on every internal space and also m3,1 on particle in the causual boundary (past, present and future)." OC's note of 7 December (l.4) reads the causal boundary as each observer's own: "κ_P(Q) = 0 is where P's own calculation breaks down, which is R = Λ_P := 2G𝓜_inside/(C²f_P), each observer's own surface (`own_length_surface_of_every_observer`)". OC l.44: "the collapse's domain here (COL-3 with X-6; msg_992; its complete definition waits on the cosmology work)".

### COL-021: the odds function

- What: the odds of the options: (a) odds(o) = h(‖B_o‖²/Σ_{o′}‖B_{o′}‖²) with h(p) = p, the wave's action share among passing labels; (b) odds(i) = p_i w_i / Σ_j p_j w_j, the share times the local factor (OC COL-7, l.248, l.249). In OC's words "The odds function (function)".
- Inventory id: F-COL-21
- Kind: a function
- Where it enters: C3; F1; results 6, 7, 10 (OC X-7, l.474); COL-24, the force (l.97); the exports COL.share and COL.curved-odds (l.57, l.58).
- State: GIVEN BY THE MATHEMATICS
- Settled for now: accepted by the author on 18 December 2026 (msg_2170): the two forms of the odds on the site's pages 9.3 and 9.4 are read as one formula (the writer's reading of the first inventory's disagreement D-17). The lead has not checked that reading.
- Value: one odds, in form: odds(i) = p_i w_i / Σ_j p_j w_j = h(‖B_i‖²/Σ_j ‖B_j‖²), h(p) = p, at every option, with every option passing and vol_i = V · p_i · w_i, on REGION-ACTION, action (b i) = c * vol i for one c > 0 (OC l.24, l.252, l.583); w = √det h = 1/f on the held rulers, h there the metric (OC l.24, l.616).
- Derived in: OC COL-7 (l.252): `CollapseFromObservation.OddsJoin`, `c3_odds_eq_f1_odds_iff` (OddsJoin.lean:149): with every option passing, on the three chance premises (UNTRACED), a positive surviving action, V > 0, vol_i = V · p_i · w_i (`PhysVolOfOption`, OddsJoin.lean:85) and a positive total volume, (a) and (b) agree at every option exactly when REGION-ACTION holds; on REGION-ACTION, P-AA-SAMPLE is a theorem (`sampling_of_region_action`); report `LEAN\patterns\collapse\collapse-from-observation\reports\ODDS-JOIN\REPORT.md`. REGION-ACTION is UNTRACED, a named premise in `SECONDARY_AXIOMS_v0.6.md` beside P-AA-SAMPLE, and "its derivation from the Geometry is not yet understood" (l.252).
- The files say: OC l.474, X-7: "FIXED in form, on its premises: one odds since 2 December (V05 item 8, last note; msg_1075), by ODDS-JOIN `c3_odds_eq_f1_odds_iff` with every option passing, the physical volume of option i vol_i = V · p_i · w_i (`PhysVolOfOption`) and REGION-ACTION (UNTRACED); COL-7. Earlier: NOT FIXED (ALARM 1)" and "EP-11: "No deciding observation is named in the module"; the definition must settle DEFINITIONS_AUDIT's four points; since ODDS-JOIN, what remains is a derivation of REGION-ACTION from the Geometry (not yet understood)." The author, msg_1075 (OC l.252): "I am confident that they are correct. Also, there is a lean proof that shows it."
- Note: TO_FIX section 3, D-17, sets two site forms side by side. Site 9.3 l.380 to l.381: "For a finite experiment defined with a prior admission filter F and nonnegative weights w, the conditional rule gives" "P(R) = Σ_o in R F(o)w(o) / Σ_o F(o)w(o)." Site 9.4 l.330 to l.331, with "an admission mask m_i equal to zero or one", "coordinate shares p_i" and "positive volume factors v_i": "P_i = m_ip_iv_i / Z, Z = Σ m_jp_jv_j > 0." This writer's reading: the 9.4 form is the 9.3 form for one option with F = m and w = p·v, and both have the form (b); site 9.4 l.332 says "Agreement with calibrated channel actions requires proportionality by one common factor." and "Equal coordinate shares at volumes 1 and 2 give ⅓ and ⅔, while equal channel actions give halves.", which are OC's REGION-ACTION condition and OC's ALARM 1 example. So D-17 is carried here and does not set the state. Site 9.4 l.332 also says: "Thus the curvature claim needs a rule connecting curvature to v."; OC holds w = 1/f for one body at the Geometry's GEO-X-19, row M3-f (the home's state FIXED), and w for several bodies and the other forces NOT FIXED (row M3-g) (OC l.306, l.307). Two more forms on file: (c) CE's p_σ = ½ + σ n·S/Q (COL-7 (c), l.250); (d) a decay opportunity, p_a(H, v) = Σ_j w_j ∫_{T_{a,j}(H,v)} |φ_j|² dV_{0,j} (COL-7 (d), l.251; LT-P16 IMPORT, LT-P17 and LT-P18 UNTRACED). General relativity's premise touched, as OC l.658 names it: "*The chance is ∫|ψ|² over a flat volume, for every observer* (EP-11). The Collapse's odds (b) multiply each option's share by its own ruler factor, w = 1/f, and are strictly greater than the flat odds at an option whose clock is slower than the far clock (0 < f_i < 1) where the clock runs at the far rate (f_j = 1) at every other option and the wave has a share at the option and a share elsewhere" and "No deciding observation is named in the module."

### COL-022: how each conserved total is read on a space

- What: the reading of each conserved total on a space, wtotal q b = Σ_j q_j|b_j|² (OC COL-15, l.260); in OC's words "How each conserved total is read on a space, COUNT-FORM (function)".
- Inventory id: F-COL-22
- Kind: a function
- Where it enters: "C4's level-2 lines" (OC X-11, l.478).
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OC l.478 quotes TOTALS-KEPT Appendix D: "For each internal space, derive from the Geometry the comparison basis, each mode's reading and its orientation, and show that the collapse's form is diagonal there"; and "the observed conservations constrain it".
- The files say: OC l.478, X-11: "NOT FIXED". OC l.260, COL-15: "Lean reads content as each conserved modal total wtotal q b = Σ_j q_j|b_j|² (COUNT-FORM)" and "Label: HINT; COUNT-FORM UNTRACED." and "State: **PROSE ONLY** (the word)."
- Note: The comparison basis is the basis of A2's footnote (COL-018, Note). OC l.577: "Must settle whether A3 applies per space or to the closed system, and each space's kept reading."

### COL-023: the scope of a face

- What: whether a face of the collapse is one space or the whole closed system; in OC's words "The scope of a face: one space or the whole closed system (choice)".
- Inventory id: F-COL-23
- Kind: a choice of two
- Where it enters: "C4's level-2 lines; result 10" (OC X-12, l.479).
- State: SET BY A PREMISE
- State before: NOT FIXED
- Value: the totals are kept for the whole closed system, every kind added in once.
- Premise: the author's wording of 9 December 2026 (msg_1692, msg_1693): "the total amount of energy of a closed system, every kind added in once, does not change; energy cannot be created or destroyed."
- Settled for now: accepted by the author on 18 December 2026 (msg_2170), on the lead's suggestion. That wording is taken as the answer to the question of the scope: each internal space on its own, or the whole closed system. It does not name the internal spaces: this is the lead's reading of it, for him to correct.
- Would be fixed by: OC l.479: "the per-space reading contradicts "the observation that a parent at rest decays into daughters that move apart" (AUDIT_B B-4, with the inventory's AN14, the free neutron's channel, OBSERVED)". OC names this observation against one of the two readings and keeps the state NOT FIXED.
- The files say: OC l.479, X-12: "NOT FIXED". OC l.577: "Must settle whether A3 applies per space or to the closed system, and each space's kept reading. Rests on it: C4's level-2 lines, result 10, the per-space keeping."
- Note: The OBS file has no row in the words "a parent at rest decays into daughters that move apart"; the "AN14" of OC l.479 is the numbering of an earlier inventory, not of the OBS file.

### COL-024: the face condition on the faces the Geometry gives

- What: the face condition: at an input b at which every roll occurs, every conserved q takes the value wtotal q b on every passing occupied face; in OC's words "The face condition on the faces the Geometry gives (relation)".
- Inventory id: F-COL-24
- Kind: a relation
- Where it enters: C4 (OC X-13, l.480); the exports COL.keeps and COL.faces-agree (l.59, l.60).
- State: GIVEN BY THE MATHEMATICS
- Value: ∀ j, passes(j) ∧ b_j ≠ 0 ⇒ q_j = wtotal q b, with wtotal q b = Σ_j q_j|b_j|² (OC l.26, l.258).
- Derived in: OC COL-14 (l.258), Theorem 1: Lean `face_condition_of_conservation` (CFO\ConservationAxiom.lean:80), from `Conservation` (A3, the author's AXIOM, msg_963, msg_966) and `RollsOccurAt` at the input b (its content registry entry 2.1 with the dice clause, its formal reading UNTRACED); Theorem 2, `collapse_keeps_of_conservation` (:90); over a stated class of inputs, `rollsOccurAt_class_iff` (:225).
- The files say: OC l.480, X-13: "FIXED, by A3 | `face_condition_of_conservation`; its test: "Derive the faces and weights of one collapse, for example one decay, from the Geometry and granularity" (COLLAPSE-AXIOM CA-1)". OC l.258: "State: **DEFINED**, on `Roll`, retired (RC-6): "to be restated on the author's model once the collapse is fully defined"."
- Note: `RollsOccurAt` is written through `Roll`, which OC l.263 calls "Retired as physics (RC-6: "the textbook projection collapse, which the author's model rules out")". The faces and their factors for a real collapse are not on file; the test OC names (CA-1, quoted above) is not made. General relativity's premise touched, as OC l.656 names it: "*Keeping needs a local current: ∇_μT^{μν} = 0, a total changing only by a current through a boundary.* At a collapse the content moves at once with no current between the faces (COLLAPSE-AXIOM Appendix C). Deciding: branch-resolved, time-resolved onsets at both recipients of a split and at surfaces between them."

### COL-025: the outcome's form

- What: the form of what is there after the collapse, X⁺; five forms on file (OC COL-16, l.262 to l.269); in OC's words "The outcome's form (function)".
- Inventory id: F-COL-25
- Kind: a function
- Where it enters: C4; result 6; C5 (OC X-14, l.481).
- State: NOT FIXED
- Settled for now: accepted by the author on 18 December 2026 (msg_2170): left as it is. By the author's word of 1 December 2026 (msg_992) it is marked "not solvable until de have fully defined N5", which he ties to the cosmology work; nothing is chosen.
- Would be fixed by: No file names an observation that would fix it. OC l.481: "NOT FIXED (ALARM 2) | "mark anything related to N5 as not solvable until de have fully defined N5" (msg_992); no data named".
- The files say: OC l.262 to l.267, the five forms: (a) `Roll passes b c := SharesSumOne c ∧ WholeShares c ∧ OnDice passes b c`, "Retired as physics (RC-6: "the textbook projection collapse, which the author's model rules out")"; (b) `phaseMap θ b = (j ↦ b_j e^{iθ_j})`, "it empties no occupied mode (`no_mode_emptied`). COLLAPSE-FORM, UNTRACED."; (c) `centreShift D ϑ W (y) = e^{iϑ(y)} W(y − D)`; (d) "CE's reset b′ = P_σ b/√p_σ"; (e) "A placement of N whole units among k parts: C(N + k − 1, k − 1) of them, shares n_i/N". OC l.269: "State: **DEFINED TWICE** (five forms), **ALARM 2**. By his word "not solvable until de have fully defined N5" (msg_992); the mechanism inside is out of scope (msg_955)."
- Note: OC l.575: "**The outcome's form** (X-14; ALARM 2). The author: "not solvable until de have fully defined N5", with the cosmology work (msg_992)."

### COL-026: content; the tensor form

- What: two items: what "content" is, the conserved totals only or also the entries the collapse places; and the collapse as a tensor, not necessarily linear, written in notation only as D_tψ = Σ_{p,q} G_pq[η](ψ^{⊗p}, ψ̄^{⊗q}) (OC COL-23, l.277). In OC's words "Content (definition)"; "The tensor form, not necessarily linear (function)".
- Inventory id: F-COL-26
- Kind: a definition; a function
- Where it enters: "registry 2.1's wording" (OC X-15, l.482); "msg_122, W-0784" (OC X-16, l.483).
- State: NOT FIXED
- Would be fixed by: No file names an observation that would fix it. OC l.482: "DEFINITIONS_AUDIT T-47: whether it is the conserved totals only or also the entries the collapse places". OC l.483: "GC-T notation only, on hold; not yet understood".
- The files say: OC l.277: "GC-T page 1: "yes for the notation, not yet for the physics". The GC series is on hold; nothing here builds on it." and "X-16 stays NOT FIXED; COL-4 is this event map." W-0784 (OC l.511): "the granularity and collapse are tensors, but they are not necessarily linear."
- Note: The second sentence of msg_122 at OC l.520 holds a refused word and is not quoted.

### COL-027: the physical pairing of the old and new wave

- What: the pairing of a configuration before and after a collapse on space a, A_a(−, +) = Σ_j conj(b⁻_aj) b⁺_aj / √(Q⁻_a Q⁺_a) on space a's modes (OC X-20, l.487), and its physical identification; in OC's words "The physical pairing of the old and new wave (function)".
- Inventory id: F-COL-27
- Kind: a function
- Where it enters: MS A3, A4 (OC X-20, l.487); the Granularity file's K-M3.3 and the Geometry file's D-25 point here (l.487).
- State: NOT FIXED
- Would be fixed by: OC l.487 names "the data named at K-M3.5 of `OBJECT_GRANULARITY_v0.1.md`, to which X-17 points". At OR l.268, K-M3.5, those data are, quoting II-C Appendix D: "Supply transport of the same complete wave and its measured occupied density to a common comparison space, then calculate b⁺, A, and sup_accepted|A| on the declared class. Test near-aligned preparations as well as phase-orthogonal ones." No such reading is on file.
- The files say: OC l.487: "A_a(−, +) = Σ_j conj(b⁻_aj) b⁺_aj / √(Q⁻_a Q⁺_a) on space a's modes, "With the physical axes and modes registered on both sides" (II-C (1)); `MS.Packet.pairing` (MSL\Pairing.lean:54); the physical identification of old with new is not on file" and "(II-M Interface 1: "stopped at [the missing physical pairing and transport of that complete pattern]")".
- Note: OR l.812 says that II-C's A in K-M3.5 is not identified "with the Collapse file's pairing A_a(−, +) (its X-20)".

### COL-028: the one-to-two map; FIBRE-DATA; C2's dependence; the optical event; the position sampling of a decay

- What: five items, in OC's words: "One parent to separating daughters, the one-to-two map (function)"; "FIBRE-DATA and WHOLES-ARE-PARTS (relation)"; "C2's dependence: a collapse changes the odds of every wave it overlaps (relation)"; "The optical event (function)"; "The position sampling of a decay, LT-P16 to LT-P18 (function)" (OC X-21 to X-25, l.488 to l.492).
- Inventory id: F-COL-28
- Kind: functions; relations
- Where it enters: result 10 and COL-22 (X-21); C5 for one and for several units (X-22); C2 and F1's overlap (X-23); observation by light (X-24); (2) and every split share (X-25) (OC l.488 to l.492).
- State: NOT FIXED
- Would be fixed by: X-21 (l.488): "the data of I-5 (II-C Appendix D)", which OC l.424 gives as "Produce one supported 𝒞^{(a)}_{T,ℓ} from a one-centre preparation with complete outgoing waves, positions, centre momenta and any changed binding. Compare their subsequent resolved trajectories and tags."
  X-22 (l.489): "a resolved count of whole units per part for a two-unit preparation through a distinguishing photon" (COLLAPSE-1 Part 3); "not on file".
  X-23 (l.490): "a proof to write (principles C2), not data".
  X-24 (l.491): "Obtain the external optical mode coupling, source and receiver transitions, joint response classes, positive energy roots and clock of first eligible overlap. Coincident port readings, recoil and energy-resolved source/receiver readings test the same branch." (II-C Appendix D).
  X-25 (l.492): "Obtain the free reference evolution, the conserved physical volume and the sampling of the position outcome from the Geometry and Collapse of the parent's own spaces. Measure the proper volumes of matched regions of a spreading wave independently; their ratio tests conserved volume" (II-C Appendix D).
  None of these readings is on file.
- The files say: OC l.488 to l.492: each "NOT FIXED". OC l.273, COL-21: "FIBRE-DATA a missing relationship"; "`fibreData_not_implied` (:301)". OC l.93, COL-13: ""a collapse of one wave changes the odds of every wave it overlaps" is C2's "proof to write"".
- Note: OC l.571: "**Out of scope, by his word** (msg_955; registry 2.1, msg_892): which label is drawn; the values of 𝒞^{(a)}_{T,ℓ}; how daughters are assembled; how a pair's content passes into light". OC l.279, of CE and the selector handoff: "Both construct, for one apparatus, which label is drawn and the values after; whether that lies inside this entry is the author's to say." OC l.291: "Decay | first passage; one parent to daughters stopped at the one-to-two map | COL-22 | DEFINED / MISSING".

### COL-029: the C1 analyser's trigger threshold and branch measure

- What: two items of CE's spin analyser: "The trigger threshold (number)", 𝒜_c, the action at which the event triggers; "The phase measure that selects the branch (function)" (OC S-1, S-2, l.367, l.368).
- Inventory id: F-COL-29
- Kind: a number; a function
- Where it enters: τ* (S-1) and odds (c) (S-2) (OC l.367, l.368); COL-30 (l.131); COL-33 (l.165).
- State: SET BY A PREMISE
- Settled for now: accepted by the author on 18 December 2026 (msg_2170), on the lead's suggestion. The analyser builds, for one apparatus, which label is drawn. That is inside how the collapse works, which the author put out of scope (msg_955). So this entry is not among the numbers to fix.
- Value: 𝒜_c = s* = ħ = h/(2π), the number held by anchor AN-1 (OC S-1, l.367; Part B, F-UNI-01); the conditional measure of the phase χ is uniform, the branch + for a phase in [0, p₊) (OC S-2, l.368; COL-33, l.165); on site 9.4 l.346, "a phase fraction z uniform on [0, 1)".
- Premise: C-TRIG (UNTRACED) for S-1 and C-PHASE (UNTRACED) for S-2, premises of CE, the published *Collapse as a complete physical event* (`SITES\general-relativity\Bridge\Collapse\Collapse.html`; OC l.9, l.640); with V1 and C-VOL (UNTRACED) for the odds (OC l.250, l.369); s* = ħ by the standing-wave axiom, held by AN-1 (OC l.367, l.486).
- The files say: OC l.367, S-1: "FIXED, in CE | 𝒜_c = s* (C-TRIG, UNTRACED); s* = ħ = h/(2π), the one unit, held by anchor AN-1, `ANCHORS_v0.2.md` (who holds what, row 3), which carries h (the SI defining value, exact, IMPORT), ħ at every digit with II-M's 17-digit value, and CAL's label (OBSERVED, used as the anchor, msg_874)". OC l.368, S-2: "FIXED, in CE | the conditional measure of χ is uniform (C-PHASE: "geometry alone does not determine that preparation")". Site 9.4 l.345: "With readiness and capacity, the first crossing of ∫W dτ = s★ triggers the proposal."; l.346: "Biasing the crossing by z can change the counts."
- Note: For Q = s*, "4ΓQ ≤ W ≤ 5ΓQ, so 1/(5Γ) ≤ τ* − τ₀ ≤ 1/(4Γ); worked: τ* = 4/(19Γ)" (OC l.131). CE claims sufficiency: "The claim is sufficiency"; "the original smooth equations and G1 do not uniquely select them" (OC l.165). Both rows are spin rows of OC's seven-space layout (Layer 3, spin), superseded for the internal spaces by msg_2159 and not rewritten on the 16.

## The observations that the entries name

Each observation keeps the number it has in the inventory `fixing/OBSERVATIONS_ON_FILE_v0.1.md` (O-037 is OBS-037 here). Observations numbered from 701 are named by a file as fixing a number and are not in that inventory.

### OBS-001: Millikan 1913, the drop timings and voltages

- What was observed: "A Hipp chronoscope (reading to 0.002 second) timed a single oil drop, seen through a telescope, as it fell under gravity between two cross-hairs (time t_g) and as it rose between the same cross-hairs when a known potential difference was applied across two horizontal condenser plates (time t_F)" (CAL:25)
- Inventory id: O-001
- Value: Table XX, all 58 drops, 14 columns, at CAL lines 95-154 (also `CAL-T05_...csv`); the 16 sample drops, every t_g and t_F, Tables IV-XIX, CAL lines 168-562. Example, drop 6 (Table IV): "Duration of exp. = 45 min., Plate distance = 16 mm., Fall distance = 10.21 mm., Initial volts = 5,088.8. Final volts = 5,081.2. Temperature = 22.82° C., Pressure = 75.62 cm., Oil density = .9199" (CAL:204).
- Uncertainty: oil density ".9199 with an error of not more than one part in 10,000"; plates "16.00 mm." "correct to .01 mm."; "No numerical value of g or of ρ is printed in the paper" (CAL:33-43)
- Unit: seconds, volts, mm, ° C, cm (as printed)
- Source: Millikan, Phys. Rev. 2, 109-143 (1913)
- Quote: "The readings are OBSERVED." (OBS:91); what the files say it fixes: "The number it fixes. s_Q and κ_Q; e = κ_Q s*." (OBS:90); later, ANCHORS_v0.2.md:91: "The 1913 reading, through L6 and the primitive-step identification, then tests the unit; AN-1 holds the test's numbers."
- Read: full text
- Kind: RAW
- Where on disk: `LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md`, section 1, `CAL-T01` to `CAL-T21`; transcribed from the page images of the Caltech scan (the scan itself is not in the folder)

### OBS-002: Millikan 1913, the elementary charge as the paper reduces it

- What was observed: the elementary charge as the paper reduces it (CAL:579-592)
- Inventory id: O-002
- Value: "e^(2/3) = 61.13 × 10^-8 and b = .0006254"; "Mean of all numbers in last column = 61.138"; "Mean of first 23 numbers = 61.120"; after the viscosity correction "61.085 × 10^-8"; "e = 4.774 ± .009 × 10^-10" (esu); "N = 6.062 ± .012 × 10^23"
- Uncertainty: "the probable error ... is 16 in 61,000"; the ± is "2 parts in 1,000" from four factors "each of which introduces a maximum possible uncertainty of 0.1 per cent"
- Unit: esu (e)
- Source: Millikan 1913, pp. 139-140
- Quote: "e = 4.774 ± .009 × 10^-10" (CAL:579-592, as OBSI gives it)
- Read: full text
- Kind: THROUGH A MODEL: "L6 (Stokes's drag with the slip correction, IMPORT) and the primitive-step identification (inventory 4.5)" (OBS:91)
- Where on disk: `LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md`:579-592

### OBS-003: Millikan 1913, drop 58, held out

- What was observed: Table XX row 58
- Inventory id: O-003
- Value: "58 | 23.03 | 3,388.5 | 24.33 | .04196 | .008183 | 6-10 | 16.62 | 9.070 | 620.2 | .4439 | 7.810 | 84.83 | 61.14" (columns: No., Tem. ° C., P.D. (Volts), t_g (Sec.), V_1 cm./sec., (V_1+V_2)_0, n, a×10^5 cm., p (cm. Hg), 1/pa, l/a, e_1×10^10, e_1^(2/3)×10^8, e^(2/3)×10^8)
- Uncertainty: not stated on file
- Unit: as the columns print them
- Source: Millikan 1913, p. 135
- Quote: `CAL-T05_...csv` line 59: "held out (plan section C: drop 58)"; OBSI section 3: "UNI-17's anchor audit: "the charge scale can be fixed on Millikan and tested on drop 58 and lithium"" (OBS:92). OBSI section 2 quotes one more sentence of OBS:92 on drop 58; it holds a refused word and is not quoted.
- Read: full text
- Kind: THROUGH A MODEL: the reduction of OBS-002 for the a, e_1 and e^(2/3) columns; the inventory gives the temperature, volts, time and pressure columns as RAW ("The readings are OBSERVED", OBS:91)
- Where on disk: `LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md`:154; `UNI-14\cal\CAL-T05_...csv` line 59

### OBS-004: Lee et al. 2002, the drops and the empty window of residual charge

- What was observed: the residual charge of each of about 1.7 × 10^7 silicone oil drops of average diameter 20.6 µm, from drop positions read by a CCD camera at 10 frames per second, in a Millikan-type apparatus. (INV's quotation of the apparatus holds a refused word and is not copied; its place is INV row O-004.)
- Inventory id: O-004
- Value: Table I: set 1, 13 weeks, "3 377 477" drops, "12.1" mg; set 2, 17 weeks, "13 430 167" drops, "58.0" mg. "a final data sample of 1.7 × 10^7 drops of average diameter 20.6 µm. The total mass of the sample was 70.1 mg." "We did not find any drops with residual charge between 0.15 e and 0.85 e." (abstract window "0.18e ≤ |Qresidual| ≤ 0.82e"). Table II percent removed (set 1 / set 2): q 0.4 / 0.7; σq 6.0 / 0.3; χ2 4.7 / 2.4; vz 4.6 / 1.2; x 9.4 / 5.1; R 12.5 / 3.8; Total 22.3 / 8.7.
- Uncertainty: not stated on file
- Unit: drops (pure number); mg; e
- Source: Lee et al., Phys. Rev. D 66, 012002 (2002), arXiv:hep-ex/0204003v2
- Quote: "We did not find any drops with residual charge between 0.15 e and 0.85 e."
- Read: full text
- Kind: RAW
- Where on disk: `LEAN\patterns\evidence\_fetched\FRAC\lee_2002_arXiv_hep-ex0204003v2.pdf`; Table II at the page image of p. 9; also `UNI-05\frac\lee_2002_primary.json`
- Note: INV gives RAW, with the words "The zero count is OBSERVED." (OBS:150; `_fetched\sections\FRAC.md`).

### OBS-005: Lee et al. 2002, the charge peaks and the limit

- What was observed: the charge of each drop, and the width of the peaks at whole charges.
- Inventory id: O-005
- Value: "sharp peaks at integer numbers of charges and no drops further than 0.15 e from the nearest integer"; "The peaks have a Gaussian distribution with a standard deviation of 0.021 e."; limit "fewer than 1.17 × 10−22 fractional charge particles per nucleon in silicone oil with 95% confidence"
- Uncertainty: as printed: standard deviation 0.021 e; the limit at "95% confidence"
- Unit: e; per nucleon
- Source: Lee et al., Phys. Rev. D 66, 012002 (2002), arXiv:hep-ex/0204003v2
- Quote: "The peaks have a Gaussian distribution with a standard deviation of 0.021 e."
- Read: full text
- Kind: THROUGH A MODEL: the drag relation vx = QE/(6πηr) with the apparatus and radius calibrations (INV row O-005; its words for the first calibration hold a refused word and are not copied); the limit "is IMPORT as an evaluation, a confidence construction on that count"
- Where on disk: as OBS-004

### OBS-012: S016CMR, the antiproton's charge per rest energy against the proton's

- What was observed: "pbar/p CHARGE-TO-MASS RATIO, |q(pbar)/mass(pbar)|/(q(p)/mass(p))"
- Inventory id: O-012
- Value: "1.000000000003+-0.000000000016" (value 1.000000000002898, error 1.55864432592618e-11), 5 measurements; S016DMM "0.3+-1.6E-11"
- Uncertainty: "0.000000000016" (as printed with the value)
- Unit: pure number
- Source: PDG 2026
- Quote: AN-8 test: "PDG 2026 S016CMR compares the antiproton's charge per rest energy with the proton's" (OBS:100); "HAND-1's T and CPT comparison (CPT-TEST); L12 (CPT pairing, IMPORT); AN-8." (OBS:152)
- Read: compilation only
- Kind: THROUGH A MODEL: "Through the Penning-trap reduction (I2)." (OBS:152)
- Where on disk: `LEAN\patterns\evidence\UNI-56\pair\particle_antiparticle_pdg_nodes.csv`

### OBS-018: the census roster of whole charges

- What was observed: "The census roster: 41 reported whole charges Q = q/e, all integers, 0 alarms; AMS lithium."
- Inventory id: O-018
- Value: 41; 0 alarms. Census edition 5 charge labels over 1196 rows: 939 "IMPORT", 247 "OBSERVED via daughters, on charge conservation (named premise)", 9 "OBSERVED", 1 "NOT-GIVEN" (CEN-0159 f_0(2330))
- Uncertainty: not stated on file
- Unit: pure number
- Source: census edition 5 (PDG 2026 database)
- Quote: "The number it fixes. The unit in which the census's 41 whole charges are integers (0 alarms)." (AN-8, OBS:98); "Constraints on the Geometry (correction 11); TURN-Q; the whole charges; CONFINE-1 CONF-E1." (OBS:145)
- Read: compilation only
- Kind: THROUGH A MODEL: "Through the catalogue's identifications (I1) and the unit AN-8." (OBS:145)
- Where on disk: `LEAN\patterns\quarks\evidence\census-ed5\census.csv`

### OBS-020: the reported neutrality bounds

- What was observed: "Reported neutrality bounds (AP-up-11, AP-up-12)."
- Inventory id: O-020
- Value: no number on file
- Uncertainty: not stated on file
- Unit: not stated on file
- Source: not named beyond AP-up-11, AP-up-12
- Quote: "The neutrality bounds (OC-5) test q_e = −q_p and q_n = 0 on their samples, and AMS lithium tests the whole charges." (OBS:100)
- Read: named only
- Kind: THROUGH A MODEL: "Through each experiment's reduction."
- Where on disk: none; OBS marks it "CITED; not read in this pass"

### OBS-045: the H1 charged-current cross sections at two polarizations

- What was observed: "The H1 measurement, Table 12 , gives electron–proton cross sections of 66.5 and 33.7 picobarns at polarizations −0.258 and +0.360 with the same cuts."
- Inventory id: O-045
- Value: 66.5 pb at −0.258; 33.7 pb at +0.360; the page's "Measured ratio ≈ 1.97"
- Uncertainty: at the source (Table 12): 66.5 ± 1.0 (stat) ± 1.8 (syst) ± 1.8 (lumi) pb at P_e = (−25.8 ± 0.7)%; 33.7 ± 1.1 (stat) ± 0.9 (syst) ± 0.9 (lumi) pb at P_e = (+36.0 ± 1.0)%. The site's page prints the two values without their uncertainties. The paper prints no correlation between the two rows and no ratio; "≈ 1.97" is the page's.
- Unit: pb (picobarn); the polarizations are pure numbers
- Source: H1 Collaboration, JHEP 09 (2012) 061, arXiv:1206.7007, Eq. 7 (Eq. (2.7) in the journal) and Table 12
- Quote: "The H1 measurement, Table 12 , gives electron–proton cross sections of 66.5 and 33.7 picobarns at polarizations −0.258 and +0.360 with the same cuts."
- Read: full text
- Kind: THROUGH A MODEL: each cross section is (N − B)/(L·A)·C·(1 + Δ_QED) with the acceptance, background, efficiency and QED corrections taken from a simulation that is reweighted with a fit (H1PDF 2012) which includes these same data, and both are extrapolated to Q² > 400 GeV², y < 0.9 with one factor (1.070) taken from the Standard Model expectation; the polarizations come from the Compton polarimeters
- Where on disk: `fixing\readings\READING_h1_2012.md` (read 18 December 2026 from the TeX source of arXiv:1206.7007 v1, Sections 1 to 8 and Tables 1 to 12, compared with the journal's text for the parts used; the fetched files and their sha256 are named there). The site's page: `SITES\yang-mass-gap\docs\particle-reconstruction\Standard-Model-Reconstruction.html` (section "The sign measured at HERA").
- At the source: both values are for the electron beam, Q² > 400 GeV², y < 0.9. The paper prints no numbers of events. Its Eq. 7 is an expression it gives "in the Standard Model (SM)", not a reading. Rows of Table 12 whose events are not those of these two rows: e⁺p 17.3 ± 0.6 ± 0.6 ± 0.5 pb at (−37.0 ± 0.7)% and e⁺p 36.6 ± 0.8 ± 1.2 ± 1.0 pb at (+32.5 ± 0.7)%; they share the extrapolation factor, the simulation and the fit with the two rows above.

### OBS-062: KATRIN, the electron-based antineutrino mass

- What was observed: "KATRIN (BTSP): the listing's inferred limits and squared-rest-energy values."
- Inventory id: O-062
- Group node: S066MAE (the electron-based antineutrino's rest energy). Found by program on 18 December 2026: it is the node of the Particle Data Group's 2026 database, in its summary tables, whose value is "<0.45" eV; the Group labels it "BEST LIMIT: best limit among available data". The measurements behind it: `fixing/SOURCES_BEHIND_GROUP_VALUES_v0.1.md`.
- Value: "nubar MASS SQUARED (electron based)" "-0.14+0.13-0.15" eV² (value -0.1425647241003134, +0.1297105960282386, −0.1495559127151796), 16 measurements; "nubar MASS (electron based)" "<0.45" eV (90 per cent), 24 measurements. Site 4.3: "KATRIN Collaboration, Science 388 (2025) reports E β = m β c ² < 0.45 eV at 90% confidence"
- Uncertainty: as printed: +0.13 −0.15 eV²; the bound at 90 per cent
- Unit: eV² and eV
- Source: PDG 2026; KATRIN
- Quote: "KATRIN (BTSP): the listing's inferred limits and squared-rest-energy values."
- Read: compilation only
- Kind: THROUGH A MODEL: "Through the spectrum model (IMPORT)."
- Where on disk: `LEAN\patterns\evidence\UNI-48\btsp\katrin_pdg_nodes.csv`

### OBS-063: Dewey and Kessler 2000, the crystal orders, Bragg angles and rates of the 2.2 MeV line

- What was observed: "Table 4, crystal orders, Bragg angles and count rates" of the 2.2 MeV deuteron capture line
- Inventory id: O-063
- Value: six rows (A order, A angle deg, B order, B angle deg, peak s^-1, background s^-1): 1, 0.083, –2, 0.166, 1.02, 0.035; 1, 0.083, 2, 0.166, 0.78, 0.078; 1, 0.083, –3, 0.249, 0.21, 0.008; 1, 0.083, 3, 0.249, 0.18, 0.079; 2, 0.166, –1, 0.083, 0.90, 0.048; 2, 0.166, 2, 0.166, 0.29, 0.063
- Uncertainty: not stated on file
- Unit: degrees (angles); s^-1 (rates)
- Source: Dewey and Kessler, J. Res. NIST 105, 11 (2000) (GAMS4)
- Quote: "OBSERVED (approximate angles as printed; count rates as printed)" (`UNI-18\nuc\deuteron_gamma_wavelength.json`)
- Read: full text
- Kind: RAW
- Where on disk: `LEAN\patterns\evidence\_fetched\NUC\dewey_kessler_2000_JResNIST105_11.pdf`, page image of p. 20
- Note: the inventory: the file says it is "an account of the same GAMS4 measurement by two of its authors", and the 1999 paper "is behind the publisher's paywall and was not read".

### OBS-064: Dewey and Kessler 2000, the wavelength of the 2.2 MeV gamma ray

- What was observed: "The wavelength of the 2.2 MeV gamma ray"
- Inventory id: O-064
- Value: "λmeas = 5.576 712 99(99)×10−13 m"; "λ* = 5.73 409 78(99)×10−13" (no unit printed; "kept exactly as printed ... it looks like a misprint"); "S(d) = 2.388 170 07(42)×10−3 u and S(d)=2 224 566.14(41)eV"
- Uncertainty: "(99)" on λmeas, as printed
- Unit: m (λmeas)
- Source: Dewey and Kessler 2000
- Quote: "λmeas = 5.576 712 99(99)×10−13 m"
- Read: full text
- Kind: THROUGH A MODEL: "OBSERVED through Bragg's condition λ = 2d sinθ with the Si lattice spacing measured against an optical wavelength ... and the profile fit (dynamical diffraction theory broadened by a Gaussian)"; λ* "through the recoil correction"; S(d) "IMPORT as a conversion"
- Where on disk: `LEAN\patterns\evidence\_fetched\NUC\dewey_kessler_2000_JResNIST105_11.pdf`

### OBS-069: the charged lepton rest energies as Article 4.3 prints them

- What was observed: "rest energies and free-particle mean lives from the 2026 PDG lepton tables , pp. 1–2"
- Inventory id: O-069
- Group node: S003M (e MASS), S004M (mu MASS), S035M (tau MASS). Found by program on 18 December 2026: each is the one node of the Particle Data Group's 2026 database whose value is the one printed here ("0.51099895069+-0.00000000016", "105.6583755+-0.0000023", "1776.93+-0.09" MeV). The Group labels all three "OUR AVERAGE"; for the electron and the muon its list has one measurement in use, an adjustment of constants (Rev. Mod. Phys. 97, 025002, 2025); for the tau, ten. The measurements behind each: `fixing/SOURCES_BEHIND_GROUP_VALUES_v0.1.md`.
- Value: e− "0.51099895069(16)" MeV; μ− "105.6583755(23)" MeV; τ− "1776.93(9)" MeV; the page's check script: `charged_MeV = [("e", .51099895069, 1.6e-10), ("mu", 105.6583755, 2.3e-6), ("tau", 1776.93, .09)]`
- Uncertainty: as printed: (16), (23) and (9) in the last digits
- Unit: MeV
- Source: PDG 2026 lepton tables
- Quote: "rest energies and free-particle mean lives from the 2026 PDG lepton tables , pp. 1–2"
- Read: compilation only
- Kind: THROUGH A MODEL: for the electron and the muon, the adjustment of constants of 2022 (CODATA), the one row the Group uses; for the tau, the Group's average of ten measurements
- At the source: read on 18 December 2026 (`fixing\readings\READING_lepton_rest_energies.md`). The electron's and the muon's values go back to frequency comparisons in traps and in muonium, turned into MeV through the atomic unit and other constants; the adjustment's own report was not read. For the tau, the two measurements on which the Group's average leans most were read at full text: Belle II 2023, "1777.09 ± 0.08 ± 0.11" MeV, from the end point of a spectrum, with a correction of 0.40 ± 0.03 taken from a simulation; and BESIII 2014, "1776.91 ± 0.12" with "+0.10 −0.13" MeV, from the numbers of events at four collision energies near the threshold (0, 44, 153 and 974) set against a calculated cross section. Both come through a model. They are separate from each other in detector, method and energy calibration, and both take other values from the Group's tables as inputs. The ratios from the Group's printed digits, in exact arithmetic at twelve digits: 206.768282708 and 3477.36526191; the site prints "206.7683" and "3,477.3653".
- Where on disk: `SITES\yang-mass-gap\docs\particle-reconstruction\Lepton-Frequencies-and-Lengths.html`; the same digits are listed in the census (INV rows O-047 to O-049)

### OBS-071: the four electroweak inputs and α_s

- What was observed: "Take four inputs from the 2026 Particle Data Group physical constants and gauge and Higgs boson tables ."
- Inventory id: O-071
- Group node: S043M (W MASS), S044M (Z MASS), S126M (H MASS). Found by program on 18 December 2026: each is the one node of the Particle Data Group's 2026 database whose value is the one printed here ("80.3625 +-0.0077", "91.1879+-0.0020", "125.13+-0.11" GeV). The Group labels the W's value "OUR EVALUATION: not from direct measurement, but evaluated from measurements of related quantities", and the other two "OUR AVERAGE". No node was found for G_F or for α_s; they stand in the Group's review of constants. The measurements behind each: `fixing/SOURCES_BEHIND_GROUP_VALUES_v0.1.md`.
- Value: G_F "1.1663785(6) × 10⁻⁵ GeV⁻²"; m_W "80.3625 ± 0.0077 GeV"; m_Z "91.1879 ± 0.0020 GeV"; m_H "125.13 ± 0.11 GeV"; "α s = 0.1180 ± 0.0009" at m_Z (Inputs.json: "alpha_s_mZ": 0.118)
- Uncertainty: as printed: (6) in the last digit of G_F; ± 0.0077, ± 0.0020, ± 0.11 GeV; ± 0.0009
- Unit: GeV⁻² for G_F; GeV for the masses; pure number for α_s
- Source: PDG 2026 (rpp2026-sum-gauge-higgs-bosons.pdf; rpp2026-rev-phys-constants.pdf)
- Quote: "Take four inputs from the 2026 Particle Data Group physical constants and gauge and Higgs boson tables ."
- Read: named only
- Kind: THROUGH A MODEL: not stated on file which
- Where on disk: `SITES\yang-mass-gap\docs\particle-reconstruction\Bosons-and-the-Higgs.html` and `Inputs.json`; the W, Z and H digits are also listed in the census (INV row O-057)
- Note: the page: "Use the quoted resonance masses directly in the lowest-order formulas".

### OBS-072: the running Yukawa values, mixing and couplings at 1 TeV

- What was observed: "Running Yukawa parameters in the modified minimal subtraction scheme at 1 TeV"
- Inventory id: O-072
- Value: X = 10⁶ y: u "6.15 ± 0.14", c "3,110 ± 50", t "861,600 ± 4,300", d "13.5 ± 0.2", s "268 ± 3", b "14,010 ± 90"; leptons 10⁶ Y_e = diag(2.8227, 594.65, 10101); CKM (radians) θ12 "0.22704 ± 0.00082", θ23 "0.04275 ± 0.00042", θ13 "0.00377 ± 0.00008", δ "1.139 ± 0.023"; "J = (3.23 ± 0.08) × 10 −5"; gauge g1_GUT 0.467453, g2 0.63811, g3 1.0583
- Uncertainty: as printed for the quark values, the CKM parameters and J; not stated on file for the lepton values and the gauge couplings
- Unit: pure number (X = 10⁶y; the angles in radians)
- Source: Antusch, Hinze and Saad, arXiv:2510.01312v2, Table 2, first column
- Quote: "Running Yukawa parameters in the modified minimal subtraction scheme at 1 TeV"
- Read: full text
- Kind: THROUGH A MODEL: running in the modified minimal subtraction scheme to 1 TeV: "The authors use 2024 PDG inputs, quark mixing information from UTfit and two-loop Standard Model evolution above the Z scale." (Six-Quarks). At the source the chain is longer: the Particle Data Group's 2024 values, converted to values at the Z's rest energy by one program, then run to 1 TeV by a second, each step by sampling; the mixing values are the results of a fit (UTfit 2023).
- At the source: read at full text on 18 December 2026 from the TeX source of arXiv:2510.01312 version 2 (`fixing\readings\READING_antusch_2025.md`). Every central value the site prints stands in the paper's Table 2 at every digit. No entry of that table is a reading of an instrument; the paper calls them "evolved values". The paper prints uncertainties for the lepton values and for the three couplings too, which our files do not carry. The up-type and the down-type values are not separate from each other: one sampled calculation gives both, from shared inputs and the same running; the paper prints no correlations between them. Where the trail leaves the paper (the reader's tracing, in the Particle Data Group's database): the up quark's value goes back to the Group's evaluation of five lattice calculations and one sum-rule calculation; the top quark's to a value whose digits are those of the Group's row for the top quark's pole value from cross-section measurements. The paper does not single out 1 TeV among its eight scales, and nothing in it gives 506 or 140,098. One place where the site and the paper write a product differently (the site's page 4.6 has "V CKM diag(...)", the paper the conjugate transpose of V CKM) is recorded in the reading and not checked by the lead.
- Where on disk: printed on `Particle-Reconstruction.html`, `Particle-Constraints.html`, `Six-Quarks.html`, `Standard-Model-Reconstruction.html` and `Inputs.json` under `SITES\yang-mass-gap\docs\particle-reconstruction\`
- Note: TO_FIX D-21: 4.1 l.495 cites "arXiv:2510.01312v2, Table 2, p. 13", Inputs.json "https://arxiv.org/pdf/2510.01312v2#page=14".

### OBS-073: NuFIT 6.1, the neutrino splittings and mixing

- What was observed: "NuFIT 6.1 (2025) , lower panel with IceCube IC24 and Super-Kamiokande atmospheric data"
- Inventory id: O-073
- Value: Δ21 "7.537 × 10 −5" eV² [7.437, 7.631] × 10⁻⁵; NO Δ31 "+2.511 × 10 −3" [2.491, 2.532] × 10⁻³; IO Δ32 "−2.483 × 10 −3" [−2.503, −2.463] × 10⁻³; s12² "0.3088"; s13² "0.02248" (NO) or "0.02262" (IO); (s23², δCP) "(0.470, 212°)" or "(0.550, 274°)"
- Uncertainty: the bracketed 1σ intervals for the splittings ("The 1σ intervals refer to each ordering's local minimum."); not stated on file for the angles
- Unit: eV² for the splittings; pure number for sin²; degrees for δCP
- Source: NuFIT 6.1; Esteban et al., JHEP 12 (2024) 216
- Quote: "NuFIT 6.1 (2025) , lower panel with IceCube IC24 and Super-Kamiokande atmospheric data"
- Read: named only
- Kind: THROUGH A MODEL: NuFIT's global fit: "See Esteban et al., JHEP 12 (2024) 216 for the fit methodology."
- Where on disk: printed on `Lepton-Frequencies-and-Lengths.html`, `Standard-Model-Reconstruction.html` and `Inputs.json` under `SITES\yang-mass-gap\docs\particle-reconstruction\`

### OBS-075: the mean life of the stopped positive muon (MuLan)

- What was observed: the stopped positive muon's mean life, in the inventory's words "the stopped positive muon's mean life".
- Inventory id: O-075
- Value: 2.1969803 μs, as printed "mean 2.1969803(22) μs (MuLan, an evaluated value, IMPORT)"; at the source as the check read it, "2196980.3(2.2) ps".
- Uncertainty: (22) in the last two digits, as printed in "2.1969803(22) μs"; at the source "(2.2) ps".
- Unit: μs
- Source: MuLan, arXiv 1211.0960; Phys. Rev. D 87, 052003
- Quote: "mean 2.1969803(22) μs (MuLan, an evaluated value, IMPORT)"; at the source: "2196980.3(2.2) ps"
- Read: full text
- Kind: THROUGH A MODEL: a fit of N(t) = N e^{−t/τ_μ} + C (the paper's Eq. (13), run R06) and of its Eqs. (14) to (17) (run R07) to the time histogram of the registered positron coincidences, after the paper's corrections, and an average of the two runs
- Where on disk: `fixing\readings\READING_mulan_2013.md` (read 18 December 2026 from the TeX source of arXiv 1211.0960 v1, all of it; the fetched files and their sha256 are named there). Before that the value was known only from the abstract (`GR-Dec 3\theory_repo\library\CHECK-ANCHORS.md`:54).
- At the source: "τ_μ(MuLan) = 2 196 980.3 ± 2.1 (stat) ± 0.7 (syst) ps" (Eq. (22)); Table V: "2.196 9803 ± 0.000 0022" μs for R06+R07. The registered readings are positron coincidence times; the time histogram is plotted (Fig. 16a) and its bin contents are not printed. The paper prints no decay rate. The fitted form has no term for a fraction that never decays and none for a rate that changes with the time since the stop; the paper reports a scan of the fit's start time with "No evidence" of a dependence and prints no numbers for it. Other experiments' values in its Table V, not read: Barczyk and others (FAST) 2008, 2.197 083 ± 0.000 035 μs; Bardin 1984, 2.197 078 ± 0.000 073 μs; Giovanetti 1984, 2.196 95 ± 0.000 06 μs; Balandin 1974, 2.197 11 ± 0.000 08 μs; Duclos 1973, 2.197 3 ± 0.000 3 μs.
- Note: The inventory's second column: "NOT STATED (label: "MuLan, an evaluated value, IMPORT")". The inventory gives the display "λ_μ = 455170.22(46) s⁻¹" and the full evaluations 455170.2170474628288656024817336778122225 s⁻¹ and δλ 0.4557958382714757267073926242370453603474 s⁻¹.

### OBS-076: the mean life of the μ (PDG 2026)

- What was observed: in the inventory's words "μ mean life" (CEN-0011; S004T).
- Inventory id: O-076
- Value: 2.1969811 × 10⁻⁶ s, as printed "(2.1969811+-0.0000022)E-6" s, type AC
- Uncertainty: as printed, "+-0.0000022" in "(2.1969811+-0.0000022)E-6"
- Unit: s
- Source: PDG 2026
- Quote: "(2.1969811+-0.0000022)E-6"
- Read: compilation only
- Kind: THROUGH A MODEL: not stated on file which
- Where on disk: LISTED ONLY: CEN, `LEAN\patterns\quarks\evidence\census-ed5\census.csv`.
- Note: The inventory's second column: "NOT STATED". Named here only under COL-015's Note; it fixes nothing in this part. The Group's database (node S004T) shows it as the average of eight measurements, MuLan 2013 among them; one of the eight is a line for the negative muon ("(2.197025+-0.000155) E-6" s, Phys. Lett. 137B, 135, 1984).

### OBS-088: the Z invisible width and related Z readings

- What was observed: the Z invisible width and related Z readings: "The PDG summary table gives 499.3 ± 1.5 MeV for the invisible width"
- Inventory id: O-088
- Group node: S044W6 (the Z's width to invisible states), S044W4 (its width to a pair of charged leptons), S044AE (A(e)). Found by program on 18 December 2026: each is the one node of the Particle Data Group's 2026 database whose value is the one printed here ("499.3+-1.5" MeV, "83.984+-0.086" MeV, "0.1515+-0.0019"). The Group labels the first and the third "OUR AVERAGE" and the second "OUR FIT: from constrained or overdetermined multi-parameter fit of selected data". "500.5 ± 1.5" and "2.9963 ± 0.0074" are the 2026 value of no node; the page takes them from the Group's electroweak review. The measurements behind each: `fixing/SOURCES_BEHIND_GROUP_VALUES_v0.1.md`.
- Value: "499.3 ± 1.5 MeV" (Inputs.json: "held_out_Z_invisible_width_MeV": [499.3, 1.5]); "Table 10.4 lists a separate extraction assuming lepton universality, 500.5 ± 1.5 MeV"; "83.984 ± 0.086 MeV assuming lepton universality" (one charged lepton); "an effective light neutrino count of 2.9963 ± 0.0074"; "The tabulated value is 0.1515 ± 0.0019" (A_e)
- Uncertainty: as printed: ± 1.5, ± 1.5, ± 0.086 MeV; ± 0.0074; ± 0.0019
- Unit: MeV; pure number for the neutrino number and A_e
- Source: PDG 2026 summary table and electroweak review
- Quote: "The PDG summary table gives 499.3 ± 1.5 MeV for the invisible width."
- Read: compilation only
- Kind: THROUGH A MODEL: "Decay widths are extracted from data using fitted line shapes and assumptions about the channels." (4.5)
- At the source: the Group's "499.3+-1.5" MeV is its average of seven results (its database, node S044W6): the LEP and SLD report of 2006, results of ATLAS 2024 and CMS 2023, and four older LEP results. The LEP and SLD report was read on 18 December 2026 (`fixing\readings\READING_lep_zpole_2006.md`: the abstract, chapters 1 and 2, sections 7.1 and 7.2 and the summary). It prints "499.0 ± 1.5" MeV with lepton universality and "497.4 ± 2.5" MeV without (its Table 7.1), and none of the site's digits. It obtains the invisible width as a difference, in its words "Γ_inv = Γ_Z − (Γ_had + Γ_ee + Γ_μμ + Γ_ττ)", and says it "can be derived from the other parameters": so it is computed from the Z's total width, its peak cross section and its leptonic width, and is not measured apart from them. Its number of light neutrino kinds, "2.9840 ± 0.0082", is that width's ratio to the leptonic width divided by a ratio taken from the Standard Model. So the invisible width that the site holds out of its fit is not a separate observation from the other quantities of the Z. All of these come through the report's fit of a line form to about 200 cross sections and asymmetries for each experiment, which the report does not tabulate.
- Where on disk: printed on `index.html`, `Bosons-and-the-Higgs.html` and `Inputs.json` under `SITES\yang-mass-gap\docs\particle-reconstruction\`

### OBS-095: Pavan and others 2001, π⁺p elastic cross sections

- What was observed: "Pavan and others, π⁺p elastic cross sections: 107 values in 18 sets at seven energies"
- Inventory id: O-095
- Value: T = 141.15, 154.6, 168.8, 193.15, 218.1, 240.9, 267.3 MeV; 25.3 to 162.1 deg; every value at `DEL\III-delta\pavan2001_TRIUMF_piplus_p_dsdo.csv`. At 193.15 MeV: "10.03 mb/sr at 74.8°, 7.52 at 91.0° (the lowest), 25.04 at 161.3°"; CH2 "26.15 against 25.04 mb/sr at 161.3°" ("3.3 to 6.4 %" above LH2)
- Uncertainty: "point uncertainties 1.0 to 1.6 %; normalization uncertainty 2.5 %"
- Unit: mb/sr
- Source: Pavan et al., PRC 64, 064611 (2001)
- Quote: "The number it fixes. c/a = 3.05 ± 0.09 (LH2) and 2.95 ± 0.12 (CH2) at 193.15 MeV; c > 0 in all 18 sets." and "fix on the LH2 sets and test on the CH2 sets, which agree within their bands." (OBS:114-116)
- Read: full text
- Kind: THROUGH A MODEL: the paper's Eq. (2), with the effective solid angle and the pion-decay factor from a simulation (GEANT) and the energy loss from a calculation (read at full text on 18 December 2026; the two labels on file, which differ, are quoted under Note)
- Where on disk: `LEAN\patterns\evidence\UNI-41\del\III-delta\pavan2001_TRIUMF_piplus_p_dsdo.csv`; "Transcribed from: the authors' arXiv copy, Tables III to IX" (`DEL\III-delta\sources.md`:46); cross-checked against HEPData
- Note: the two labels on file: sources.md: "RAW-MEASURED"; OBS:115: "OBSERVED after the publication's corrections: Bethe–Bloch energy loss and GEANT acceptance (I2, IMPORT)".
- At the source: read at full text on 18 December 2026 from the authors' TeX source of arXiv:nucl-ex/0103006 (`fixing\readings\READING_pavan_2001.md`; all 972 table entries on disk agree with the TeX). No printed column of Tables III to IX is a reading registered by an instrument: each cross section comes through the paper's Eq. (2) with simulated or calculated factors (the effective solid angle from GEANT, with effects of 2 to 9%; hadronic losses up to 7%; pion decay; energy loss of about 2 MeV), and the paper prints none of the per-point yields. So neither label on file describes the tables: the whole table is THROUGH A MODEL. On the two targets at this energy the paper says: "In general, the agreement between the solid and liquid target results is good, within the ascribed normalization uncertainties, except at 193.2 MeV, where the solid target results were consistently larger than the liquid target results for both π⁺p and π⁻p." and "the source of the discrepancy is unclear". The normalization uncertainty of both sets was raised to 2.5% at this energy to bring them into agreement, and "the linear sum uncertainty (Σ) was arbitrarily set to double the 1σ uncertainty." So "agree within their bands" (the quotation above, from our own files) holds by the authors' choice of those bands. "3.3 to 6.4 %" and "1.0 to 1.6 %" are not printed in the paper; the reader's exact arithmetic on the printed values confirms both.

### OBS-111: Wen et al. 2026, the single steps and the camera distribution

- What was observed: "Camera readouts in these bases provided the expectation values."; "We measured all individual propagators in this region and the spatial distribution Pe(xp5,t5) ... without disturbing photons at intermediate times."
- Inventory id: O-111
- Value: "gc(2)≈0.234±0.015"; "λ=795 nm"; "x∈[−48.72,μm,48.72,μm] (N = 17)"; "τ=5ϵ=75 mm/c (M = 5)"; "ϵ=tk−tk−1=15 mm/c"; "a 15-μm slit"; "fidelity from 87.6 to 98.5%"; "R¯K=(8.17±3.50)%" over "17×5=85 combinations"; for Pe against the reconstruction "the text prints no number" ("Error bars are SE of 10 measurements")
- Uncertainty: as printed: ±0.015; ±3.50 %
- Unit: nm, μm, mm/c; percent; pure number
- Source: Wen et al., Sci. Adv. 12(35), eaeh1011 (2026), doi 10.1126/sciadv.aeh1011
- Quote: "We measured all individual propagators in this region and the spatial distribution Pe(xp5,t5) ... without disturbing photons at intermediate times."
- Read: full text
- Kind: THROUGH A MODEL: for the single-step values, "The method's equations (10) to (24) are quantum mechanics applied to the apparatus." (WEN:25)
- Where on disk: `GR\engine_no_textbook\trial1\premise2\source_wen_2026_pmc13510607_untrusted\fulltext.xml` and `fulltext.txt`; reading at `...\premise2\READING_wen_2026_sciadv_aeh1011.md`
- Note: INV gives RAW for the camera distribution: "Pe(xf,tf) can be read directly from ICMOS camera". Figures and Supplementary Materials were not read.

### OBS-112: Wen et al. 2026, the two postulate tests

- What was observed: the two postulate tests
- Inventory id: O-112
- Value: postulate I: "83,521 (174) paths"; "Rq=4.45%"; "Fp1=94.4%" (Results) and "94.9%" (Introduction), both as printed; postulate II: "1,419,857 (175) total paths"; "RP=17.4%"; simulated "RP=18.0%"; "Fp2=94.7%"
- Uncertainty: not stated on file
- Unit: percent; pure number for the numbers of paths
- Source: Wen et al., Sci. Adv. 12(35), eaeh1011 (2026)
- Quote: "Postulate 1 states that Pe(xf,tf) should match Pq(xf,tf) while differing from Pc(xf,tf)."
- Read: full text
- Kind: THROUGH A MODEL: "Calculated: each path's contribution, as the product of the measured single steps (equations 9 and 24). No path is observed."
- Where on disk: as OBS-111
- Note: INV (WEN:34): Rq and Fp1 compare the reconstruction "with THEORY, not with the direct camera distribution".

### OBS-119: Cavendish 1798, the torsion readings

- What was observed: "Through telescopes the observer read the arm's position against ivory scales divided to 20ths of an inch ... recording the extreme points of its swing and the times" (CAL:750)
- Inventory id: O-119
- Value: the table of results, p. 520, 29 rows, columns "Exper." "Mot. weight" "Mot. arm" "Do. corr." "Time vib." "Do. corr." "Density.", at CAL:773-803 (`CAL-T26_...csv`). The "Density." column in printed order: 5,5; 5,61; 4,88; 5,07; 5,26; 5,55; 5,36; 5,29; 5,58; 5,65; 5,57; 5,53; 5,62; 5,29; 5,44; 5,34; 5,79; 5,1; 5,27; 5,39; 5,42; 5,47; 5,63; 5,34; 5,46; 5,3; 5,75; 5,68; 5,85. Apparatus (CAL:756-767): "73,3 inches"; "36,65"; "38,3 inches"; scale arch "1/766"; "2439000 grains"; "10,64 spherical feet of water"; "8,85 inches"; ",9779 to 1"; seconds pendulum "39,14"; "41800000 feet"
- Uncertainty: not stated on file
- Unit: scale divisions, seconds, inches, grains; density with water = 1
- Source: Cavendish, Phil. Trans. 88, 469-526 (1798)
- Quote: "The number it fixes. The absolute gravitational normalization G, through the torsion contrast G = κ_tor Δθ/ΔS with the Earth's size and surface acceleration." (OBS:56)
- Read: full text
- Kind: THROUGH A MODEL: the reduction of OBS-120 for the "Do. corr." and "Density." columns; the inventory gives "Mot. arm" and "Time vib." as RAW ("the arm's deflections in scale divisions ... its times of vibration", OBS:55)
- Where on disk: `LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md`, section 3; transcribed from the Internet Archive page images (the scan itself is not in the folder)

### OBS-120: Cavendish 1798, the density of the Earth as the paper and Poynting reduce it

- What was observed: "the density of the earth" as the paper and Poynting reduce it
- Inventory id: O-120
- Value: "the density of the earth comes out 5,48 times greater than that of water"; Poynting 1894: "twenty-nine results with a mean value of D = 5·448 ± ·033"; corrected formula "N^2/(10844 B)" in place of "N^2/(10683 B)"
- Uncertainty: extremes "do not differ from the mean by more than ,38, or 1/14 of the whole"; Poynting "± ·033"
- Unit: pure number (water = 1)
- Source: Cavendish 1798, p. 521; Poynting 1894, p. 45
- Quote: "the density of the earth comes out 5,48 times greater than that of water"
- Read: full text
- Kind: THROUGH A MODEL: "G = κ_tor Δθ/ΔS ... through L7 and L8 (IMPORT)"; "**Flag (rule 8):** inside the reduction, one universal G sets the response of every energy. That is GR1" (OBS:56-57)
- Where on disk: `LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md`:807-829

### OBS-121: Cavendish 1798, experiment 17, held out

- What was observed: the two rows of experiment 17
- Inventory id: O-121
- Value: "17 | - to + | 5,78 | - | 7,2 | - | 5,68" and "17 | + to - | 5,64 | - | 7,3 | - | 5,85"
- Uncertainty: not stated on file
- Unit: as the columns of OBS-119
- Source: Cavendish 1798, p. 520
- Quote: "Experiment 17 tests the repeatability of the same apparatus, not G against another kind of reading." (OBS:58); `CAL-T26_...csv` lines 29-30: "held out (plan section C: experiment 17)"
- Read: full text
- Kind: THROUGH A MODEL: the "Density." column as OBS-120; the inventory gives "Mot. arm" and "Time vib." as RAW
- Where on disk: `LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md`:802-803; `UNI-14\cal\CAL-T26_...csv` lines 29-30

### OBS-122: CODATA 2022, the Newtonian constant of gravitation

- What was observed: "Newtonian constant of gravitation"
- Inventory id: O-122
- Value: "6.674 30 x 10-11 m3 kg-1 s-2"; "6.674 30(15) x 10-11 m3 kg-1 s-2"
- Uncertainty: standard uncertainty "0.000 15 x 10-11 m3 kg-1 s-2"; relative "2.2 x 10-5"
- Unit: m³ kg⁻¹ s⁻²
- Source: NIST, CODATA 2022
- Quote: "the comparison side's reading only" (candidate2 AN-4)
- Read: compilation only
- Kind: THROUGH A MODEL: "the laboratory readings (OBSERVED) reduced through Newton's kernel added up over the pieces of the apparatus on flat distances across it (UNTRACED), one universal G (GR1, IMPORT) and the force on a body read as the slope of an amount (IMPORT), joined by CODATA's least-squares adjustment (IMPORT, P9)" (candidate2 AN-4)
- Where on disk: `GR-Dec 3\doc6\reference\CONSTANTS.md`:174-175, as quoted in `ANCHORS_candidate2.json`

### OBS-123: orbits far from a body (named from memory)

- What was observed: "Newton's law far from the body (L1): an orbit's period and radius give G𝓜."
- Inventory id: O-123
- Value: no number on file: "NAMED, NO VALUE FOR A NAMED BODY ON FILE"; OBS names "the star redshift table (measured G M_sun)"
- Uncertainty: not stated on file
- Unit: not stated on file
- Source: not named
- Quote: "Newton's law far from the body (L1): an orbit's period and radius give G𝓜."
- Read: from memory
- Kind: THROUGH A MODEL: L1 with one universal G: "L1's one universal G is GR1 (flag as AN-4)."
- Where on disk: `LEAN\patterns\reports\unified\axioms_premises\OBSERVATIONS_v0.1.md`, line 63 (AN-5; "MEMORY")
- Note: the word "law" in the quotation marks a place where something is not understood (L1).

### OBS-124: Pound and Rebka 1960, the vertical baseline

- What was observed: "vertical baseline"
- Inventory id: O-124
- Value: "Our net operating baseline of 74 feet"; "two-way" baseline "148 feet"; "about 10 days of operation"
- Uncertainty: not stated on file ("the method of measuring it is not stated in the letter")
- Unit: feet
- Source: Pound and Rebka, PRL 4, 337-341 (1960)
- Quote: "Our net operating baseline of 74 feet"
- Read: full text
- Kind: RAW
- Where on disk: `LEAN\patterns\evidence\_fetched\PR\pound_rebka_1960_PRL4_337_scan.pdf`, page images

### OBS-125: Pound and Rebka 1960, the net fractional shift

- What was observed: "net fractional shift (difference between the shifts with gamma rays rising and falling ...)"
- Inventory id: O-125
- Value: "-(5.13 ± 0.51) ×10^-15"; Table I (units 10^-15): "Weighted average" −19.7 ± 0.8 (source at bottom), −15.5 ± 0.8 (source at top); "Mean shift" −17.6 ± 0.6; "Difference of averages" −4.2 ± 1.1; every row at `UNI-27\pr\pound_rebka_1960_tableI.csv`
- Uncertainty: ± 0.51 × 10^-15 as printed
- Unit: pure number (a fractional frequency shift)
- Source: Pound and Rebka 1960, pp. 339-340
- Quote: "net fractional shift (difference between the shifts with gamma rays rising and falling ...)"
- Read: full text
- Kind: THROUGH A MODEL: "OBSERVED through (1) the sensitivity calibration, which converts the counting-rate difference into a fractional frequency shift by an added constant source velocity (first-order Doppler relation of a moving source), and (2) the temperature correction, a coefficient calculated from the specific heat of a Debye lattice with Debye temperature 420 K" (`UNI-27\pr\pound_rebka_1960.json`)
- Where on disk: as OBS-124

### OBS-126: Chou et al. 2010, two clocks at two heights

- What was observed: "fractional frequency change between the two clocks when the Al-Mg clock was raised"; heights
- Inventory id: O-126
- Value: "(4.1 ± 1.6) × 10^-17"; "reduced χ2 = 0.87"; raised "33 cm"; "∆h ... = −17 cm"
- Uncertainty: ± 1.6 × 10^-17 as printed; the heights: "no uncertainty printed"
- Unit: pure number (a fractional frequency change); cm
- Source: Chou et al., Science 329, 1630-1633 (2010)
- Quote: "fractional frequency change between the two clocks when the Al-Mg clock was raised"
- Read: full text
- Kind: RAW
- Where on disk: `LEAN\patterns\evidence\_fetched\CLK\chou_2010_Science329_1630_NIST2447.pdf` (text layer; page images not viewed)
- Note: INV: "OBSERVED (a frequency ratio between two clocks, each locked to its ion's clock transition ...)"; heights "OBSERVED (ruler reading: laser level and platform height; no uncertainty printed)".

### OBS-127: Bothwell et al. 2022, the frequency gradient along the vertical

- What was observed: "weighted mean fractional frequency gradient along the vertical, 14 measurements over 10 days"
- Inventory id: O-127
- Value: "-1.00(12)×10-19/mm"; final "-9.8(2.3)×10-20/mm"; two regions "-1.30(18)×10-19/mm", after systematics "-1.28(27)×10-19/mm"
- Uncertainty: as printed: (12), (2.3), (18), (27)
- Unit: per mm
- Source: Bothwell et al., Nature 602, 420-424 (2022), arXiv:2109.12238v1
- Quote: "weighted mean fractional frequency gradient along the vertical, 14 measurements over 10 days"
- Read: full text
- Kind: THROUGH A MODEL: "OBSERVED through the per-pixel density-shift and second-order Zeeman corrections (applied in processing) and the time-of-flight pixel-size calibration"; the final value "through the Table 1 corrections"
- Where on disk: `LEAN\patterns\evidence\_fetched\SR\bothwell_arXiv_2109.12238v1.pdf` (preprint; "The published Nature text was not compared")

### OBS-129: the local free-fall acceleration quoted by Bothwell et al.

- What was observed: "local free-fall acceleration"
- Inventory id: O-129
- Value: "a=-9.796 m/s2" ("rounding to 4 digits")
- Uncertainty: not stated on file
- Unit: m/s²
- Source: USGS survey, quoted by Bothwell 2022
- Quote: "a=-9.796 m/s2"
- Read: compilation only
- Kind: RAW
- Where on disk: inside `LEAN\patterns\evidence\_fetched\SR\bothwell_arXiv_2109.12238v1.pdf`; the survey itself is not on disk
- Note: INV: "OBSERVED (a gravimetric survey value, as quoted ...)".

### OBS-131: MICROSCOPE 2022

- What was observed: "the electrostatic forces (differential electrostatic acceleration) required to keep the two test masses in equilibrium"
- Inventory id: O-131
- Value: "η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10^−15"; "η(Pt, Pt) = (0.0 ± 1.1) × 10^−15"; SUREF systematic bound "2.3 × 10^−15"
- Uncertainty: as printed in the values ("± 2.3 (stat) ± 1.5 (syst)"; "± 1.1")
- Unit: pure number
- Source: MICROSCOPE, PRL 129, 121102 (2022)
- Quote: "Gravity's ratio of coupling to inertia (ODDS-FACTOR, AUDIT_D); GR1. What they bound on λ_G is not worked out (AN-9)." (OBS:184)
- Read: abstract only
- Kind: THROUGH A MODEL: "MICROSCOPE through its differential electrostatic control signals; every η through a reduction with one G (GR1, IMPORT)" (OBS:184)
- Where on disk: `LEAN\patterns\evidence\UNI-26\ep\gravity_tests_EP.json` (OBS: "abstract level"); "the raw series is not on disk"
- Note: the block's own sentence on the measurement equation (OBSI line 194) holds a refused word and is not quoted.

### OBS-146: ALPHA-g 2023

- What was observed: "ALPHA-g 2023 (the fall of antihydrogen, to about 20%)"
- Inventory id: O-146
- Value: "to about 20%"
- Uncertainty: not stated on file
- Unit: percent
- Source: ALPHA-g 2023
- Quote: "GR1 and λ_G (AN-9), for a kind never before measured in fall." (OBS:259)
- Read: named only
- Kind: THROUGH A MODEL: not stated on file which
- Where on disk: none: "Status: CITED. No copy is on disk"

### OBS-148: the speed of light recommended in 1975

- What was observed: "C before 1983"
- Inventory id: O-148
- Value: "c = 299 792 458 metres per second." (recommended in 1975)
- Uncertainty: "± 4 x 10–9" (relative; "three standard deviations in the data considered")
- Unit: m s⁻¹
- Source: BIPM, 15th CGPM (1975), Resolution 2
- Quote: CONST l.108: "the excellent agreement among the results of wavelength measurements on the radiations of lasers" "locked on a molecular absorption line in the visible or infrared region"
- Read: compilation only
- Kind: THROUGH A MODEL: not stated on file which
- Where on disk: `GR-Dec 3\doc6\reference\CONSTANTS.md`:176 (and §3.1, l.104 to l.110)
- Note: CONST's anchor column (l.176): "OBSERVED: wavelengths and frequencies of laser light, C = λν".

### OBS-151: Bertozzi 1964, electrons timed against the heat they deliver

- What was observed: "electrons timed over a measured path against the heat they deliver"
- Inventory id: O-151
- Value: no number on file
- Uncertainty: not stated on file
- Unit: not stated on file
- Source: Bertozzi 1964
- Quote: "SR-1 4.3 gives three kinds (bodies, clocks, light), each through one derived formula: fix on one, test on another. None is read in." (OBS:42)
- Read: from memory
- Kind: THROUGH A MODEL: "through H = γE₀" (ANCHORS_v0.2:86)
- Where on disk: none (gap D-5)

### OBS-152: Ives and Stilwell 1938, lines of fast atoms

- What was observed: "lines of fast atoms"
- Inventory id: O-152
- Value: no number on file
- Uncertainty: not stated on file
- Unit: not stated on file
- Source: Ives and Stilwell 1938
- Quote: "SR-1 4.3 gives three kinds (bodies, clocks, light), each through one derived formula: fix on one, test on another. None is read in." (OBS:42)
- Read: from memory
- Kind: THROUGH A MODEL: "through q = √(1 − v²/C²)" (ANCHORS_v0.2:86)
- Where on disk: none (gap D-5)

### OBS-153: Alväger and others 1964, light from fast sources

- What was observed: "O-LIGHT: light's speed does not depend on its source's motion (Alväger and others 1964)."
- Inventory id: O-153
- Value: no number on file
- Uncertainty: not stated on file
- Unit: not stated on file
- Source: Alväger and others 1964
- Quote: "L2's clause (c) and the number of K (AN-2)." (OBS:225)
- Read: from memory
- Kind: RAW
- Where on disk: none ("MEMORY (gap D-5)")
- Note: the inventory's label: "Direct timing."

### OBS-157: Millikan 1916, the sodium readings

- What was observed: "for a series of potentials set on the metal with a potentiometer, a Dolezalek electrometer recorded the photocurrent as the deflection in mm. obtained in an illumination of 30 seconds" (CAL:618)
- Inventory id: O-157
- Value: sodium Table I, lines 5,461, 4,339, 4,047, 3,650, 3,126, 2,535, volts and "Def'n., mm.", every cell at CAL:635-641 (`CAL-T22_...csv`); for example 5,461: 2.257/28, 2.205/14, 2.152/7, 2.100/3; 2,535: -.0576/68, +.0576/38, +.1620/26, +.2670/16½, +.3720/8. Electrometer "2,500 mm. per volt"
- Uncertainty: electrometer "read to 0.2 mm."
- Unit: volts; mm (deflection); lines in Ångström units as printed
- Source: Millikan, Phys. Rev. 7, 355-388 (1916)
- Quote: OBS:32: "The number it fixes. s* = ħ" (an older file, superseded for AN-1 by ANCHORS_v0.2.md:85: "Millikan 1916 (stopping potentials against spectral lines) and Millikan 1913 (oil-drop timings and voltages) do not fix it"); ANCHORS_v0.2.md:91: "The 1916 reading fixes κ_Q, through L5."
- Read: full text
- Kind: RAW
- Where on disk: `LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md`, section 2; transcribed from the page images of the Caltech scan (scan not in the folder)
- Note: the inventory's label: "The readings are OBSERVED" in the sense of OBS:31 ("Raw readings: sodium Table I").

### OBS-158: Millikan 1916, the sodium slope and h as the paper reduces them

- What was observed: the sodium slope and h as the paper reduces them
- Inventory id: O-158
- Value: Fig. 6: "4.124 × ^-15 [sic: printed without the 10]", "h = 6.56 × 10^-27"; Table II nine slopes "4.11", "4.14", "4.10", "4.12", "4.24", "3.98", "4.04", "4.24", "4.21" ×10^-15, "Mean" "4.131 ×10^-15"; "4.128 × 10^-15" giving "h = 6.569 × 10^-27 erg. sec."; "ν_0 = 43.9 × 10^13"; contact E.M.F. "2.51 volts"; line 2,535 "V_0 for sodium was .52 volt", "ν = 118.2 × 10^13"
- Uncertainty: Fig. 6: "maximum uncertainty in the slope at about 1 in 200 or 0.5 per cent"; Table II: "uncertainties ... range from 1 per cent. to 4 per cent."
- Unit: V s (slopes); erg sec (h)
- Source: Millikan 1916, pp. 373-382
- Quote: "4.128 × 10^-15" giving "h = 6.569 × 10^-27 erg. sec."
- Read: full text
- Kind: THROUGH A MODEL: "L5 (the photoelectric relation) and the volt conversion with 3 × 10¹⁰ (L8; whether that is C is QS-14), all IMPORT" (OBS:33); with "e = 4.774 × 10^-10" from Millikan 1913
- Where on disk: `LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md`:643-705

### OBS-159: Millikan 1916, the lithium readings, held out

- What was observed: lithium Table III
- Inventory id: O-159
- Value: lines 4339, 4047, 3650, 3125, 2535, volts and "Def'n., mm.", every cell at CAL:670-681 (`CAL-T24_...csv`, each row marked "held out (plan section C: lithium)"); for example 2535: -6.000/3,500.0, +0.736/18.0, +0.777/10.5, +0.814/6.7, +0.873/4.0, +3.928/2.0 ("as printed"), +0.969/1.0, +1.019/0.5, +1.069/0.0, +6.000/0.0
- Uncertainty: not stated on file
- Unit: volts; mm (deflection)
- Source: Millikan 1916, p. 375
- Quote: "this tests the reading across two surfaces, not the reduction." (OBS:34)
- Read: full text
- Kind: RAW
- Where on disk: `LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md`:664-683
- Note: the inventory's label: "OBSERVED (Table III, lithium: potentiometer volts; electrometer deflection in mm). RESERVED: lithium is held out (plan section C)" (`UNI-14\cal\cal_tables.json`).

### OBS-160: Millikan 1916, the lithium slopes and h

- What was observed: the lithium slopes and h
- Inventory id: O-160
- Value: Fig. 8: "h/e = dV/dν = 4.141 × 10^-15", "∴ h = 6.588 × 10^-27"; Fig. 9: "dV/dν = (1.29 + .74)/((118.2 - 69.1)×10^13) = 4.134×10^-15", "h = ... = 6.58×10^-27"; mean "h = 6.584^-27 [sic: printed without the 10] erg. sec."; ν_0 "57 × 10^13" and "59.7×10^13"; V_0 "1.00 volt" and "1.29 volts"; contact E.M.F. "1.51 volts" (also printed "1.52 volts") and "1.11 volts"
- Uncertainty: "the uncertainty here being perhaps as much as 1 per cent."
- Unit: V s (slopes); erg sec (h)
- Source: Millikan 1916, pp. 376-383
- Quote: "this tests the reading across two surfaces, not the reduction." (OBS:34)
- Read: full text
- Kind: THROUGH A MODEL: as OBS-158: "L5 (the photoelectric relation) and the volt conversion with 3 × 10¹⁰ (L8; whether that is C is QS-14), all IMPORT" (OBS:33)
- Where on disk: `LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md`:687-705

### OBS-164: O-MOTION, a moving body brought to rest warms what stops it

- What was observed: "O-MOTION: a moving body brought to rest warms what stops it."
- Inventory id: O-164
- Value: no number on file
- Uncertainty: not stated on file
- Unit: not stated on file
- Source: everyday
- Quote: "O-MOTION: a moving body brought to rest warms what stops it."
- Read: named only
- Kind: RAW
- Where on disk: named in `LEAN\patterns\reports\unified\axioms_premises\OBSERVATIONS_v0.1.md`, line 224 (OC-45; "Everyday, OBSERVED"); no reading on disk
- Note: INV: RAW, "Direct (Joule's kind)."; what it fixes (INV section 2): "The sign κ > 0, not its value; it excludes the Galilean case (SR-1 3.4)."

Part A, written by Claude (writer A), 18 December 2026.

### OBS-901: the mean life of the positive muon, FAST 2008

- What was observed: the times of positrons from muons that came to rest in an active target of scintillator pixels, each timed from its own pion's arrival; 1.073 × 10^10 registered events of December 2006.
- Inventory id: none
- Value: 2.197 083 μs, as printed "τ_μ = 2.197 083 (32) (15) μs, where the first error is statistical and the second is systematic"; in the paper's own clock units, "2109.200 ± 0.031 TDC ticks"
- Uncertainty: (32) statistical and (15) systematic in the last two digits, as printed
- Unit: μs
- Source: Barczyk and others (FAST Collaboration), Phys. Lett. B 663, 172 (2008), arXiv:0707.3904
- Quote: "τ_μ = 2.197 083 (32) (15) μs, where the first error is statistical and the second is systematic"
- Read: full text
- Kind: THROUGH A MODEL: a fit of N(t) = f(t)(A e^(−t/τ_μ) + B e^(t/τ_μ) + C) to the histogram of the registered times, f(t) the clock's measured unevenness; the number of events is a tally of registered positron times
- Where on disk: `fixing\readings\READING_fast_2008.md` (read 18 December 2026 from the TeX source of arXiv:0707.3904 version 2, all of it; the journal's typeset text not read; the figures read through their text only)
- Note: not in the inventory of observations. It shares with OBS-075 the laboratory and its accelerator, and the form of the fit (one falling exponential with one constant mean life, and a background); the beam line, the beam, the target, the detector, the clock and the time origin are different. The fitted form has no term for a fraction that never decays. The bin contents are not printed.

### OBS-902: the mean life of the positive muon, MuLan's run of 2004

- What was observed: the times of positrons from muons stopped in a disk of AK-3, registered in a ball of 170 scintillator elements and timed from the beam's switch-off; 1.8 × 10^10 registered events of the run of 2004.
- Inventory id: none
- Value: 2.197 013 μs, as printed "τ_μ(MuLan) = 2.197 013(21)(11) μs"; the abstract prints "2.197 013(24) μs"
- Uncertainty: (21) statistical and (11) systematic in the last two digits, as printed; (24) together
- Unit: μs
- Source: Chitwood and others (MuLan Collaboration), Phys. Rev. Lett. 99, 032001 (2007), arXiv:0704.1981
- Quote: "τ_μ(MuLan) = 2.197 013(21)(11) μs"
- Read: full text
- Kind: THROUGH A MODEL: a fit of N(t) = F(t)[N₀ e^(−t/τ_μ) + B], F(t) = 1 + A cos(2πt/T + δ) e^(−t/τ_TDC) a factor for the clock electronics, after a spectrum for overlapping pulses is added back (left out, it would move the mean life by 67 ppm) and with +1 ppm applied after the fit
- Where on disk: `fixing\readings\READING_chitwood_2007.md` (read 18 December 2026 from the TeX source of arXiv:0704.1981 version 2, all of it, which its arXiv note calls the version as published; the journal's typeset page not seen)
- Note: not in the inventory of observations. Its data are not in the 2013 value of OBS-075, which is "the weighted average of the individual R06/R07 values"; it shares with OBS-075 the collaboration, the beam line, the detector ball, the time origin and the core of the fit. So it is a separate set of readings from the same apparatus, not a separate experiment. The fitted form has no term for a fraction that never decays.

*Written by Claude (a writer for the lead, 18 December 2026). Quotations are the files'; every number is copied as printed.*
