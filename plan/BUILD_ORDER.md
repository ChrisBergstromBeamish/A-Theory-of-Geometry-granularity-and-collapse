STATE (BUILD_ORDER, made by `tools\make_catalog.py`; do not edit by hand): 90 index entries; READY 11, BLOCKED 79; cycles 2. The data are in `plan\BUILD_ORDER.json` and `catalog\index_entries.jsonl`.

# The build order of the index, from the catalog

## How it is made

- **What an entry requires** is read from the files, never judged:
  - the plan's `waits_on` (`plan\DOCUMENTS.json`), where it names an index id;
  - a requirement the author stated in a message, recorded with its quotation in `catalog\stated_requirements.jsonl` (the program checks that the quotation is in the message);
  - a sentence of the entry's own SPEC, DRAFT or derivation that says it waits on, needs or comes after another id;
  - the library items its files cite (items of the three object files, constants, anchors, axioms): the entry requires the entry that holds them.
- **The Lean itself is recorded beside the order, not in it.** Where a declaration an entry holds uses, in its statement or its proof, a declaration another entry holds (`catalog\lean_deps_*.jsonl`, extracted in the built roots by the 2026 Laptop), the entry's row carries it as `uses_lean_of`, with the count. Both ends of such a use are on file and built, so no document waits on them; and at the grain of index entries the Lean is mutually dependent (in 29 pairs of entries each uses the other's Lean), while the declarations themselves are in order. The declaration-by-declaration edges are in `catalog\edges.jsonl`.
- **BLOCKED** means one of: a library item it cites is open in its own file (`to define`, `NOT FIXED`, `MISSING`, `PROSE ONLY`, `DEFINED TWICE`, `TWO HOLDERS`, or a constant whose state is not `FIXED`); a list (b) question of its SPEC is not answered on file; or an entry it requires AS A WHOLE (by the plan, by its own file or by the author's words) is BLOCKED or still holds open items of its own. Every blocker is listed by id.
- **Where a status is read** (`tools\plan_status.py`). An object constant is open by its own status line: the State cell of its row in the object file the plan names as the source (`plan\DOCUMENTS.json`, `path_prefixes` GEO, GRN, COL: the v0.1 files of THEORY_COMMON section 2), never by the history the row carries; a pointer row ("held by ... (a pointer; not counted here)") is counted at its holder. An anchor is open by its own state line. Each blocker below shows the line it was read from.
- **The entry's own SPEC decides.** An open item its list (d) sets aside by the author's word is not a blocker; it is listed under the entry with the (d) item (list (d) is read with its items on the (d) line, on lines of their own under it, as bullets or table rows, or numbered by position where their number is written and its items are not labelled). Its list (b) is read by the number it declares ("(n)", "Total: n", a number right after its bold head, "none"): the waits are its own items bN (each with the author's codes in its own words), the questions its "For the author" section labels itself (Q1, B-1), and the author's codes (`plan\04_QUESTIONS_FOR_CHRIS.md`) it names, read in its head, then its first sentence, then the whole line, until their number equals the number declared. A code it names only in clauses that say it does not block the document (decided, answered, applied, not blocking, does not bear, bears only through its holder) is never a wait, and "none new" whose every code is so named declares none. In a SPEC of two documents, the (b) line read is the one under the heading that names the entry's id (PLAN-TOOLS-3).
- **NOT READ** means no blocker is found, but the SPEC's list (b) is not in a form the program can read ("none new" naming a code with no words on whether it blocks; no reading that gives the declared number; two (b) lines, neither under a heading that names the id), or an entry it requires as a whole is NOT READ. The program lists why and does not guess.
- **Question codes** are read through one table (`tools\plan_status.question_table`): the author's list (`04_QUESTIONS_FOR_CHRIS.md`), the joined list (`02a_MISSING_AND_SECONDARY.md`, section (c)) and the surveys' own codes, which the plan's waits use ("A4 and A3 (A)" is survey A's A4 and A3, joined questions 16 and 15, the author's B8, by the crosswalk in `02_MAP.md`).
- **READY** means none of these. The order below is a valid order of the READY part: each READY entry comes after every entry it requires.
- **A cycle** is reported and never broken: its entries stand together in the order, to be built together.
- **The plan's other waits** (words of `waits_on` that name no index id, from the surveys of 3 and 4 December) are printed beside each entry. They are the surveys' reading and are not checked against later work, so they do not change the status. Where the entry's SPEC has a list (b) the program reads, that list decides its waits (T0: list (b) carries every question that blocks the document), and the join's other waits are printed as superseded by it; a wait for a hand-back or report that is on file is printed as met, with the file (PLAN-TOOLS-2).
- **An entry with no SPEC, DRAFT or derivation yet** shows only what the plan says of it. Its list grows when its specification is written.

## The order

| n | id | status | blockers (direct) | blocked through | requires (entries) | read from |
|---|---|---|---|---|---|---|
| 1 | `hk-setup` | READY | 0 | — | — | DRAFT, SPEC |
| 2 | `hk-testing` | READY | 0 | — | `hk-setup` | DRAFT, SPEC |
| 3 | `hk-gaps` | READY | 0 | — | `hk-setup` | SPEC |
| 4 | `gr-benchmark` | READY | 0 | — | — | DER, SPEC |
| 5 | `gr-definition` | READY | 0 | — | — | SPEC |
| 6 | `lib-requirements` | BLOCKED | 1 | — | — | SPEC |
| 7 | `lib-lean` | BLOCKED | 0 | `lib-requirements` | `gr-definition`, `lib-requirements` | SPEC |
| 8 | `hk-verification` | BLOCKED | 0 | `lib-lean` | `hk-setup`, `gr-benchmark`, `lib-lean` | SPEC |
| 9 | `wf-born-rule` (cycle) | BLOCKED | 3 | — | `object-geometry`, `object-granularity`, `object-collapse` | DER, SPEC |
| 10 | `force-gravity-overlap` (cycle) | BLOCKED | 2 | — | `wf-born-rule`, `force-strong-overlap`, `object-geometry`, `object-collapse`, `lib-axioms` | SPEC |
| 11 | `geometry-where-when-what` (cycle) | BLOCKED | 24 | — | `particle-standing-waves`, `objects-framework`, `object-geometry`, `object-granularity`, `object-collapse`, `collapse-decay`, `unify-strong`, `lib-axioms` | DER, SPEC |
| 12 | `force-weak-overlap` (cycle) | BLOCKED | 2 | — | `wf-born-rule`, `force-gravity-overlap`, `force-strong-overlap`, `space-spin`, `object-geometry`, `object-collapse` | SPEC |
| 13 | `force-strong-overlap` (cycle) | BLOCKED | 4 | — | `wf-born-rule`, `force-gravity-overlap`, `force-weak-overlap`, `attr-standing-waves`, `quark-attributes`, `object-geometry`, `object-collapse` | SPEC |
| 14 | `attr-standing-waves` (cycle) | BLOCKED | 5 | — | `force-gravity-overlap`, `geometry-where-when-what`, `object-geometry`, `object-collapse`, `lib-axioms` | REPLY, SPEC |
| 15 | `particle-standing-waves` (cycle) | BLOCKED | 5 | — | `attr-standing-waves`, `object-geometry`, `pattern-overview`, `lib-axioms` | SPEC |
| 16 | `quark-attributes` (cycle) | BLOCKED | 2 | — | `object-geometry`, `object-granularity`, `pattern-spin`, `lib-axioms` | SPEC |
| 17 | `space-charge` (cycle) | BLOCKED | 8 | — | `object-geometry`, `object-granularity`, `object-collapse`, `lib-axioms` | SPEC |
| 18 | `space-spin` (cycle) | BLOCKED | 7 | — | `attr-magnetism`, `object-geometry`, `object-granularity`, `object-collapse`, `build-particle-overview`, `pattern-spin` | SPEC |
| 19 | `space-colour` (cycle) | BLOCKED | 14 | — | `object-geometry`, `object-granularity`, `object-collapse`, `lib-axioms` | DER, SPEC |
| 20 | `attr-magnetism` (cycle) | BLOCKED | 1 | — | `space-charge`, `attr-antiparticle`, `object-geometry`, `object-collapse`, `lib-axioms` | REPLY, SPEC |
| 21 | `attr-antiparticle` (cycle) | BLOCKED | 1 | — | `object-geometry`, `object-collapse` | SPEC |
| 22 | `objects-framework` (cycle) | BLOCKED | 44 | — | `geometry-where-when-what`, `object-geometry`, `object-granularity`, `object-collapse`, `lib-axioms`, `lib-anchors` | DER, SPEC |
| 23 | `object-geometry` (cycle) | BLOCKED | 8 | — | `particle-standing-waves`, `object-granularity`, `object-collapse`, `lib-axioms` | DER, OBJ, SPEC |
| 24 | `object-granularity` (cycle) | BLOCKED | 13 | — | `space-charge`, `objects-framework`, `object-geometry`, `object-collapse`, `collapse-minimum-step`, `granularity-the-grain`, `build-particle-overview`, `lib-axioms` | DER, DER, DER, DER, DER, OBJ, SPEC |
| 25 | `object-collapse` (cycle) | BLOCKED | 6 | — | `wf-born-rule`, `object-geometry`, `object-granularity`, `lib-axioms` | DER, DER, OBJ, SPEC |
| 26 | `collapse-decay` (cycle) | BLOCKED | 8 | — | `space-spin`, `object-geometry`, `object-granularity`, `object-collapse`, `lib-axioms` | REPLY, SPEC |
| 27 | `collapse-minimum-step` (cycle) | BLOCKED | 6 | — | `object-granularity`, `lib-axioms` | DER, DER, SPEC |
| 28 | `granularity-the-grain` (cycle) | BLOCKED | 5 | — | `object-granularity`, `unify-gravity`, `lib-axioms` | SPEC |
| 29 | `unify-gravity` (cycle) | BLOCKED | 6 | — | `gr-definition`, `force-gravity-overlap`, `object-geometry`, `object-granularity`, `object-collapse` | SPEC |
| 30 | `unify-strong` (cycle) | BLOCKED | 2 | — | `wf-born-rule`, `force-gravity-overlap`, `force-weak-overlap`, `force-strong-overlap`, `attr-standing-waves`, `space-colour`, `object-geometry`, `object-collapse` | SPEC |
| 31 | `build-particle-overview` (cycle) | BLOCKED | 3 | — | `particle-standing-waves`, `space-colour`, `object-geometry`, `object-granularity`, `lib-axioms` | REPLY, SPEC |
| 32 | `pattern-overview` (cycle) | BLOCKED | 3 | — | `particle-standing-waves`, `space-spin`, `objects-framework`, `object-geometry`, `object-granularity`, `object-collapse` | SPEC |
| 33 | `pattern-spin` (cycle) | BLOCKED | 4 | — | `space-spin`, `object-geometry`, `object-granularity` | SPEC |
| 34 | `lib-axioms` (cycle) | BLOCKED | 5 | — | `object-geometry`, `object-granularity`, `object-collapse`, `lib-anchors` | AX, AX, AX, AX, SPEC |
| 35 | `lib-anchors` (cycle) | BLOCKED | 5 | — | `objects-framework`, `object-geometry`, `object-granularity`, `object-collapse` | SPEC |
| 36 | `gr-field-equations` | READY | 0 | — | `lib-axioms` | DER, DER, DER, DER, DER, DER, DER, DER, SPEC |
| 37 | `gr-compared-einsteins-definition` | READY | 0 | — | — | DER, DER, SPEC |
| 38 | `gr-compared-our-definition` | READY | 0 | — | `gr-benchmark` | DER, DER, SPEC |
| 39 | `force-carrying-excitation` | BLOCKED | 3 | `object-granularity` | `object-granularity`, `object-collapse` | SPEC |
| 40 | `gr-doc5-at-once` | BLOCKED | 5 | `force-carrying-excitation`, `object-collapse` | `gr-definition`, `force-carrying-excitation`, `object-geometry`, `object-collapse` | DER, DER, SPEC |
| 41 | `gr-doc9-round-star` | BLOCKED | 1 | — | `gr-benchmark` | DER, SPEC |
| 42 | `gr-doc10-causal-boundary` | BLOCKED | 2 | `unify-gravity` | `gr-field-equations`, `object-collapse`, `unify-gravity` | DER, DER, SPEC |
| 43 | `gr-doc11-beyond` | READY | 0 | — | `gr-field-equations` | DER, DER, DER, DER, SPEC |
| 44 | `gr-doc12-real-systems` | READY | 0 | — | `gr-definition`, `gr-field-equations` | DER, DER, DER, SPEC |
| 45 | `wf-curvature` | BLOCKED | 1 | — | `object-geometry`, `object-granularity` | SPEC |
| 46 | `force-electrostatic-overlap` | BLOCKED | 6 | `wf-born-rule`, `geometry-where-when-what`, `object-collapse` | `wf-born-rule`, `geometry-where-when-what`, `object-geometry`, `object-granularity`, `object-collapse`, `lib-axioms` | DER, DER, SPEC |
| 47 | `unit-electric-charge` | BLOCKED | 1 | — | `object-geometry`, `object-collapse`, `lib-axioms` | SPEC |
| 48 | `quark-up` | BLOCKED | 2 | `pattern-spin` | `object-granularity`, `pattern-spin` | REPLY, SPEC |
| 49 | `space-flavour` | BLOCKED | 13 | `object-geometry`, `build-particle-overview`, `quark-up` | `object-geometry`, `object-granularity`, `object-collapse`, `build-particle-overview`, `quark-up` | SPEC |
| 50 | `attr-amount-of-energy` | BLOCKED | 2 | — | `object-collapse`, `lib-axioms` | DER, SPEC |
| 51 | `pattern-flavour` | BLOCKED | 8 | `space-flavour`, `pattern-overview` | `space-flavour`, `object-geometry`, `object-granularity`, `object-collapse`, `pattern-overview` | SPEC |
| 52 | `particle-electron` | BLOCKED | 1 | `pattern-flavour` | `pattern-flavour` | SPEC |
| 53 | `particle-w` | BLOCKED | 0 | `force-carrying-excitation`, `attr-amount-of-energy`, `object-geometry`, `collapse-decay`, `particle-electron` | `force-carrying-excitation`, `attr-amount-of-energy`, `object-geometry`, `object-collapse`, `collapse-decay`, `particle-electron` | SPEC |
| 54 | `space-inertia` | BLOCKED | 8 | `object-geometry`, `particle-w` | `object-geometry`, `object-granularity`, `object-collapse`, `particle-w`, `lib-axioms` | DER, SPEC |
| 55 | `space-gravitational-coupling` | BLOCKED | 13 | `object-geometry`, `build-particle-overview` | `object-geometry`, `object-granularity`, `object-collapse`, `build-particle-overview` | SPEC |
| 56 | `space-charge-coupling` | BLOCKED | 9 | `force-electrostatic-overlap`, `space-charge`, `unit-electric-charge`, `build-particle-overview`, `quark-up` | `force-electrostatic-overlap`, `space-charge`, `unit-electric-charge`, `object-geometry`, `object-granularity`, `object-collapse`, `build-particle-overview`, `quark-up`, `lib-axioms` | SPEC |
| 57 | `attr-exclusion` | BLOCKED | 3 | `attr-standing-waves` | `attr-standing-waves`, `object-geometry`, `object-granularity`, `object-collapse` | REPLY, SPEC |
| 58 | `attr-handedness` | BLOCKED | 1 | `attr-standing-waves`, `space-flavour` | `attr-standing-waves`, `space-flavour`, `object-geometry`, `object-granularity`, `lib-axioms` | DER, SPEC |
| 59 | `attr-mixing` | BLOCKED | 0 | `attr-standing-waves`, `space-flavour`, `pattern-flavour` | `attr-standing-waves`, `space-flavour`, `object-geometry`, `pattern-flavour` | SPEC |
| 60 | `collapse-fusion` | BLOCKED | 12 | `object-collapse`, `collapse-decay` | `object-geometry`, `object-granularity`, `object-collapse`, `collapse-decay`, `lib-axioms` | DER, REPLY, SPEC |
| 61 | `units-distance-velocity` (cycle) | BLOCKED | 2 | `object-granularity`, `lib-anchors` | `object-geometry`, `object-granularity`, `cosmology-list`, `lib-anchors` | DER, SPEC |
| 62 | `cosmology-list` (cycle) | BLOCKED | 3 | `object-granularity`, `unify-gravity` | `object-granularity`, `units-distance-velocity`, `unify-gravity` | SPEC |
| 63 | `collapse-velocity` | BLOCKED | 9 | `object-collapse`, `units-distance-velocity` | `object-granularity`, `object-collapse`, `units-distance-velocity`, `lib-axioms` | SPEC |
| 64 | `geometry-baryon-constraints` | BLOCKED | 3 | `attr-standing-waves` | `attr-standing-waves`, `object-geometry`, `object-granularity`, `object-collapse` | SPEC |
| 65 | `unify-electrostatics` | BLOCKED | 2 | `force-gravity-overlap`, `force-electrostatic-overlap` | `force-gravity-overlap`, `force-electrostatic-overlap`, `object-geometry`, `lib-axioms` | SPEC |
| 66 | `pattern-colour` | BLOCKED | 5 | `attr-standing-waves`, `space-colour` | `attr-standing-waves`, `space-colour`, `object-geometry`, `object-granularity`, `object-collapse`, `lib-axioms` | SPEC |
| 67 | `particle-z` | BLOCKED | 1 | `attr-antiparticle`, `collapse-decay`, `pattern-colour`, `pattern-flavour`, `particle-w` | `attr-antiparticle`, `object-geometry`, `object-collapse`, `collapse-decay`, `pattern-colour`, `pattern-flavour`, `particle-w` | SPEC |
| 68 | `unify-weak` | BLOCKED | 4 | `wf-born-rule`, `geometry-where-when-what`, `force-weak-overlap`, `force-strong-overlap`, `space-spin`, `objects-framework`, `collapse-decay`, `particle-w`, `particle-z` | `wf-born-rule`, `geometry-where-when-what`, `force-weak-overlap`, `force-strong-overlap`, `space-spin`, `objects-framework`, `object-geometry`, `object-granularity`, `object-collapse`, `collapse-decay`, `particle-w`, `particle-z` | SPEC |
| 69 | `quark-down` | BLOCKED | 3 | — | `object-granularity` | SPEC |
| 70 | `quark-strange` | BLOCKED | 3 | — | `object-geometry` | SPEC |
| 71 | `quark-charm` | BLOCKED | 2 | — | — | SPEC |
| 72 | `quark-bottom` | BLOCKED | 3 | — | `object-granularity` | SPEC |
| 73 | `quark-top` | BLOCKED | 3 | — | `object-geometry` | SPEC |
| 74 | `pattern-charge` | BLOCKED | 0 | `space-charge` | `space-charge`, `object-collapse` | REPLY, SPEC |
| 75 | `pattern-inertia` | BLOCKED | 8 | `space-inertia`, `particle-w` | `space-inertia`, `object-geometry`, `object-granularity`, `particle-w`, `lib-axioms` | SPEC |
| 76 | `pattern-gravitational-coupling` | BLOCKED | 9 | `force-gravity-overlap`, `pattern-overview` | `force-gravity-overlap`, `object-geometry`, `object-granularity`, `object-collapse`, `pattern-overview` | SPEC |
| 77 | `pattern-charge-coupling` | BLOCKED | 6 | `geometry-where-when-what`, `pattern-overview`, `pattern-charge` | `geometry-where-when-what`, `object-geometry`, `object-granularity`, `object-collapse`, `pattern-overview`, `pattern-charge`, `lib-axioms` | SPEC |
| 78 | `particle-photon` | BLOCKED | 4 | `object-granularity`, `object-collapse` | `object-granularity`, `object-collapse` | SPEC |
| 79 | `particle-muon` | BLOCKED | 1 | `collapse-decay`, `pattern-charge`, `pattern-flavour`, `particle-electron` | `object-collapse`, `collapse-decay`, `pattern-charge`, `pattern-flavour`, `particle-electron` | SPEC |
| 80 | `particle-muon-neutrino` | BLOCKED | 1 | — | — | SPEC |
| 81 | `particle-tau` | BLOCKED | 1 | `collapse-decay`, `pattern-charge`, `pattern-flavour`, `particle-electron`, `particle-muon-neutrino` | `object-collapse`, `collapse-decay`, `pattern-charge`, `pattern-flavour`, `particle-electron`, `particle-muon-neutrino` | SPEC |
| 82 | `particle-electron-neutrino` | BLOCKED | 1 | `space-flavour`, `attr-handedness`, `collapse-decay`, `pattern-flavour`, `particle-electron` | `space-flavour`, `attr-handedness`, `collapse-decay`, `pattern-flavour`, `particle-electron` | SPEC |
| 83 | `particle-tau-neutrino` | BLOCKED | 1 | `particle-tau` | `particle-tau` | SPEC |
| 84 | `particle-gluon` | BLOCKED | 3 | `space-colour`, `attr-amount-of-energy`, `unify-strong`, `pattern-gravitational-coupling`, `particle-electron` | `space-colour`, `attr-amount-of-energy`, `object-geometry`, `object-granularity`, `object-collapse`, `unify-strong`, `pattern-gravitational-coupling`, `particle-electron`, `lib-axioms` | SPEC |
| 85 | `particle-higgs` | BLOCKED | 4 | `space-spin`, `space-inertia`, `particle-photon` | `space-spin`, `space-inertia`, `object-geometry`, `object-granularity`, `particle-photon` | SPEC |
| 86 | `bsm-pattern` | BLOCKED | 0 | `quark-attributes`, `pattern-overview` | `quark-attributes`, `pattern-overview` | SPEC |
| 87 | `bsm-new-particles` | BLOCKED | 1 | `quark-attributes`, `space-charge`, `pattern-overview`, `bsm-pattern` | `quark-attributes`, `space-charge`, `object-geometry`, `pattern-overview`, `bsm-pattern` | SPEC |
| 88 | `lib-functions` | BLOCKED | 0 | `force-gravity-overlap` | `force-gravity-overlap`, `object-geometry`, `object-collapse` | SPEC |
| 89 | `lib-physics-proofs` | BLOCKED | 0 | `lib-lean` | `lib-lean` | SPEC |
| 90 | `lib-prompts` | READY | 0 | — | — | SPEC |

## Cycles

- **`wf-born-rule`, `force-gravity-overlap`, `geometry-where-when-what`, `force-weak-overlap`, `force-strong-overlap`, `attr-standing-waves`, `particle-standing-waves`, `quark-attributes`, `space-charge`, `space-spin`, `space-colour`, `attr-magnetism`, `attr-antiparticle`, `objects-framework`, `object-geometry`, `object-granularity`, `object-collapse`, `collapse-decay`, `collapse-minimum-step`, `granularity-the-grain`, `unify-gravity`, `unify-strong`, `build-particle-overview`, `pattern-overview`, `pattern-spin`, `lib-axioms`, `lib-anchors`**
  - `wf-born-rule` requires `object-geometry`: it cites items that entry holds.
  - `wf-born-rule` requires `object-granularity`: it cites items that entry holds.
  - `wf-born-rule` requires `object-collapse`: it cites items that entry holds.
  - `force-gravity-overlap` requires `wf-born-rule`: its own file says so.
  - `force-gravity-overlap` requires `force-strong-overlap`: its own file says so.
  - `force-gravity-overlap` requires `object-geometry`: it cites items that entry holds.
  - `force-gravity-overlap` requires `object-collapse`: it cites items that entry holds.
  - `force-gravity-overlap` requires `lib-axioms`: it cites items that entry holds.
  - `geometry-where-when-what` requires `particle-standing-waves`: its own file says so.
  - `geometry-where-when-what` requires `objects-framework`: its own file says so.
  - `geometry-where-when-what` requires `object-geometry`: it cites items that entry holds.
  - `geometry-where-when-what` requires `object-granularity`: it cites items that entry holds.
  - `geometry-where-when-what` requires `object-collapse`: it cites items that entry holds.
  - `geometry-where-when-what` requires `collapse-decay`: its own file says so.
  - `geometry-where-when-what` requires `unify-strong`: its own file says so.
  - `geometry-where-when-what` requires `lib-axioms`: it cites items that entry holds.
  - `force-weak-overlap` requires `wf-born-rule`: its own file says so.
  - `force-weak-overlap` requires `force-gravity-overlap`: its own file says so.
  - `force-weak-overlap` requires `force-strong-overlap`: its own file says so.
  - `force-weak-overlap` requires `space-spin`: its own file says so.
  - `force-weak-overlap` requires `object-geometry`: it cites items that entry holds.
  - `force-weak-overlap` requires `object-collapse`: it cites items that entry holds.
  - `force-strong-overlap` requires `wf-born-rule`: its own file says so.
  - `force-strong-overlap` requires `force-gravity-overlap`: its own file says so.
  - `force-strong-overlap` requires `force-weak-overlap`: its own file says so.
  - `force-strong-overlap` requires `attr-standing-waves`: its own file says so.
  - `force-strong-overlap` requires `quark-attributes`: its own file says so.
  - `force-strong-overlap` requires `object-geometry`: it cites items that entry holds.
  - `force-strong-overlap` requires `object-collapse`: it cites items that entry holds.
  - `attr-standing-waves` requires `force-gravity-overlap`: its own file says so.
  - `attr-standing-waves` requires `geometry-where-when-what`: its own file says so.
  - `attr-standing-waves` requires `object-geometry`: it cites items that entry holds; its own file says so.
  - `attr-standing-waves` requires `object-collapse`: it cites items that entry holds.
  - `attr-standing-waves` requires `lib-axioms`: it cites items that entry holds.
  - `particle-standing-waves` requires `attr-standing-waves`: its own file says so.
  - `particle-standing-waves` requires `object-geometry`: it cites items that entry holds; its own file says so.
  - `particle-standing-waves` requires `pattern-overview`: its own file says so.
  - `particle-standing-waves` requires `lib-axioms`: it cites items that entry holds.
  - `quark-attributes` requires `object-geometry`: it cites items that entry holds.
  - `quark-attributes` requires `object-granularity`: it cites items that entry holds.
  - `quark-attributes` requires `pattern-spin`: its own file says so.
  - `quark-attributes` requires `lib-axioms`: it cites items that entry holds.
  - `space-charge` requires `object-geometry`: it cites items that entry holds.
  - `space-charge` requires `object-granularity`: it cites items that entry holds.
  - `space-charge` requires `object-collapse`: it cites items that entry holds.
  - `space-charge` requires `lib-axioms`: it cites items that entry holds.
  - `space-spin` requires `attr-magnetism`: its own file says so.
  - `space-spin` requires `object-geometry`: it cites items that entry holds; its own file says so.
  - `space-spin` requires `object-granularity`: it cites items that entry holds.
  - `space-spin` requires `object-collapse`: it cites items that entry holds.
  - `space-spin` requires `build-particle-overview`: its own file says so.
  - `space-spin` requires `pattern-spin`: its own file says so.
  - `space-colour` requires `object-geometry`: it cites items that entry holds; its own file says so.
  - `space-colour` requires `object-granularity`: it cites items that entry holds.
  - `space-colour` requires `object-collapse`: it cites items that entry holds.
  - `space-colour` requires `lib-axioms`: it cites items that entry holds.
  - `attr-magnetism` requires `space-charge`: its own file says so.
  - `attr-magnetism` requires `attr-antiparticle`: its own file says so.
  - `attr-magnetism` requires `object-geometry`: it cites items that entry holds.
  - `attr-magnetism` requires `object-collapse`: it cites items that entry holds.
  - `attr-magnetism` requires `lib-axioms`: it cites items that entry holds.
  - `attr-antiparticle` requires `object-geometry`: it cites items that entry holds.
  - `attr-antiparticle` requires `object-collapse`: its own file says so.
  - `objects-framework` requires `geometry-where-when-what`: its own file says so.
  - `objects-framework` requires `object-geometry`: it cites items that entry holds; its own file says so.
  - `objects-framework` requires `object-granularity`: it cites items that entry holds.
  - `objects-framework` requires `object-collapse`: it cites items that entry holds.
  - `objects-framework` requires `lib-axioms`: it cites items that entry holds.
  - `objects-framework` requires `lib-anchors`: its own file says so.
  - `object-geometry` requires `particle-standing-waves`: its own file says so.
  - `object-geometry` requires `object-granularity`: it cites items that entry holds.
  - `object-geometry` requires `object-collapse`: it cites items that entry holds.
  - `object-geometry` requires `lib-axioms`: it cites items that entry holds; its own file says so.
  - `object-granularity` requires `space-charge`: its own file says so.
  - `object-granularity` requires `objects-framework`: its own file says so.
  - `object-granularity` requires `object-geometry`: it cites items that entry holds.
  - `object-granularity` requires `object-collapse`: it cites items that entry holds.
  - `object-granularity` requires `collapse-minimum-step`: its own file says so.
  - `object-granularity` requires `granularity-the-grain`: its own file says so.
  - `object-granularity` requires `build-particle-overview`: its own file says so.
  - `object-granularity` requires `lib-axioms`: it cites items that entry holds.
  - `object-collapse` requires `wf-born-rule`: its own file says so.
  - `object-collapse` requires `object-geometry`: it cites items that entry holds; its own file says so.
  - `object-collapse` requires `object-granularity`: it cites items that entry holds; its own file says so.
  - `object-collapse` requires `lib-axioms`: it cites items that entry holds.
  - `collapse-decay` requires `space-spin`: its own file says so.
  - `collapse-decay` requires `object-geometry`: it cites items that entry holds.
  - `collapse-decay` requires `object-granularity`: it cites items that entry holds.
  - `collapse-decay` requires `object-collapse`: it cites items that entry holds; its own file says so.
  - `collapse-decay` requires `lib-axioms`: it cites items that entry holds.
  - `collapse-minimum-step` requires `object-granularity`: it cites items that entry holds; its own file says so.
  - `collapse-minimum-step` requires `lib-axioms`: it cites items that entry holds.
  - `granularity-the-grain` requires `object-granularity`: it cites items that entry holds; its own file says so.
  - `granularity-the-grain` requires `unify-gravity`: its own file says so.
  - `granularity-the-grain` requires `lib-axioms`: it cites items that entry holds; its own file says so.
  - `unify-gravity` requires `force-gravity-overlap`: the plan: waits_on.
  - `unify-gravity` requires `object-geometry`: it cites items that entry holds.
  - `unify-gravity` requires `object-granularity`: it cites items that entry holds; the author's words.
  - `unify-gravity` requires `object-collapse`: it cites items that entry holds; the author's words.
  - `unify-strong` requires `wf-born-rule`: its own file says so.
  - `unify-strong` requires `force-gravity-overlap`: its own file says so.
  - `unify-strong` requires `force-weak-overlap`: its own file says so.
  - `unify-strong` requires `force-strong-overlap`: its own file says so; the plan: waits_on.
  - `unify-strong` requires `attr-standing-waves`: its own file says so.
  - `unify-strong` requires `space-colour`: its own file says so.
  - `unify-strong` requires `object-geometry`: it cites items that entry holds.
  - `unify-strong` requires `object-collapse`: it cites items that entry holds.
  - `build-particle-overview` requires `particle-standing-waves`: its own file says so.
  - `build-particle-overview` requires `space-colour`: its own file says so.
  - `build-particle-overview` requires `object-geometry`: it cites items that entry holds.
  - `build-particle-overview` requires `object-granularity`: it cites items that entry holds; its own file says so.
  - `build-particle-overview` requires `lib-axioms`: it cites items that entry holds.
  - `pattern-overview` requires `particle-standing-waves`: its own file says so.
  - `pattern-overview` requires `space-spin`: its own file says so.
  - `pattern-overview` requires `objects-framework`: its own file says so.
  - `pattern-overview` requires `object-geometry`: it cites items that entry holds.
  - `pattern-overview` requires `object-granularity`: it cites items that entry holds.
  - `pattern-overview` requires `object-collapse`: it cites items that entry holds.
  - `pattern-spin` requires `space-spin`: its own file says so.
  - `pattern-spin` requires `object-geometry`: it cites items that entry holds.
  - `pattern-spin` requires `object-granularity`: it cites items that entry holds.
  - `lib-axioms` requires `object-geometry`: it cites items that entry holds.
  - `lib-axioms` requires `object-granularity`: it cites items that entry holds.
  - `lib-axioms` requires `object-collapse`: it cites items that entry holds.
  - `lib-axioms` requires `lib-anchors`: its own file says so.
  - `lib-anchors` requires `objects-framework`: its own file says so.
  - `lib-anchors` requires `object-geometry`: it cites items that entry holds.
  - `lib-anchors` requires `object-granularity`: it cites items that entry holds.
  - `lib-anchors` requires `object-collapse`: it cites items that entry holds.
- **`units-distance-velocity`, `cosmology-list`**
  - `units-distance-velocity` requires `cosmology-list`: its own file says so.
  - `cosmology-list` requires `units-distance-velocity`: its own file says so.

## The author's example, from the data: what `unify-gravity` waits on in `object-granularity`

104 open items of the Granularity file stand between `unify-gravity` and its inputs:

| item | its state in the file | what it is | how it is required | path |
|---|---|---|---|---|
| `OBJ:GRANULARITY:K-1.3` | NOT FIXED | K-1.3 / the same on the other six spaces (function) | cited by `unify-gravity` | unify-gravity |
| `OBJ:GRANULARITY:GRN-28` | MISSING, PROSE ONLY | GRN-28. Time in ticks. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-34` | MISSING | GRN-34. No positive-action floor from the signed test. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-46` | to define, PROSE ONLY | GRN-46. Spin in sixths (central principle G1, level 2). | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-50` | MISSING | GRN-50. The colour readings. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-55` | MISSING | GRN-55. The flavour readings. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-60` | MISSING | GRN-60. The inertia readings and its two cycles. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-65` | MISSING | GRN-65. The receiver readings. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-70` | MISSING | GRN-70. The receiver readings. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-2` | DEFINED TWICE | GRN-2. The packet action. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-4` | DEFINED TWICE | GRN-4. The trip domain. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-5` | DEFINED TWICE | GRN-5. One unit or one per space. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-6` | DEFINED TWICE | GRN-6. The Lean structures named Granularity. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-7` | PROSE ONLY | GRN-7. The tensor in general. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-8` | to define | GRN-8. Registry 2.2 and A5. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-9` | PROSE ONLY | GRN-9. "Admissible". | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:GRN-OPT` | to define, NOT FIXED | GRN-OPT. What an option is; the options passed to the collapse; the filter passes. | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:M-5` | NOT FIXED | M-5 / What an option is: a label or a place, a cell of RC-1 (choice) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-M3.3` | NOT FIXED | K-M3.3 / A3, the old/new pairing and its phase law (function) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-M3.4` | NOT FIXED | K-M3.4 / A5, CB-INSIDE: ω_j² − c²‖k_j‖² ≥ 0 on external rulers (relation; for c > 0 the same as ‖k_j‖ ≤ ω_j/c) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-M3.5` | NOT FIXED | K-M3.5 / η and η_max (A4, A7) (numbers) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-M3.6` | NOT FIXED | K-M3.6 / E_D^cap, per observer class (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-M3.7` | NOT FIXED | K-M3.7 / Λ, the class-wide gradient bound, quad g a ≤ Λ²d² (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-M3.8` | NOT FIXED | K-M3.8 / one step common to every observer and epoch (discrete choice) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-M3.9` | NOT FIXED | K-M3.9 / the travelling spin band, L_x and N (numbers) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-M3.10` | NOT FIXED | K-M3.10 / s_γ, the whole optical action (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-1.4` | NOT FIXED | K-1.4 / the registered clock ratio f (number per comparison) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-1.5` | NOT FIXED | K-1.5 / η and E in the pure-time bound (numbers) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-1.7` | NOT FIXED | K-1.7 / the tick's size (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-Q.7` | NOT FIXED | K-Q.7 / a positive-action floor on the electric space (MS A1) (relation) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-Q.8` | NOT FIXED | K-Q.8 / ω₁ = πv_q/L_q in E_q ≥ ω₁ | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-S.8` | NOT FIXED | K-S.8 / Ω (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-S.9` | NOT FIXED | K-S.9 / I_s (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-S.10` | NOT FIXED | K-S.10 / E_min = √3 Ω s as a number | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-C.1` | NOT FIXED | K-C.1 / the comparison cycle (choice) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-C.3` | NOT FIXED | K-C.3 / the admission G_C (law) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-C.7` | NOT FIXED | K-C.7 / ν_C = v_C/a_C (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-F.1` | NOT FIXED | K-F.1 / the comparison cycle (choice) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-F.3` | NOT FIXED | K-F.3 / the admission G_F (law) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-F.7` | NOT FIXED | K-F.7 / v_F/L_F (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-I.1` | NOT FIXED | K-I.1 / the comparison cycle: common phase or common time (choice) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-I.3` | NOT FIXED | K-I.3 / the admission G_I (law) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-I.6` | NOT FIXED | K-I.6 / ν_I = v_I/a_I (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-G.1` | NOT FIXED | K-G.1 / the receiver closing (law) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-G.2` | NOT FIXED | K-G.2 / the admission G_G (law) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-G.5` | NOT FIXED | K-G.5 / λ_G (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-G.6` | NOT FIXED | K-G.6 / v_G/a_G (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-E.1` | NOT FIXED | K-E.1 / the receiver closing (law) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-E.2` | NOT FIXED | K-E.2 / the admission G_E (law) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-E.5` | NOT FIXED | K-E.5 / c_E/R_E (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-X.1` | NOT FIXED | K-X.1 / TRIP-DOMAIN: D-SPACE or D-JOINT, and which cycles count (including S-BAND, GRN-U) (choice) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-X.7` | NOT FIXED | K-X.7 / J = Q, a packet's cycle reads its action (identification) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-X.10` | NOT FIXED | K-X.10 / the components of forms B and C (functions) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-X.13` | NOT FIXED | K-X.13 / a finite admitted census, or a top frequency ω_max (number) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-X.14` | NOT FIXED | K-X.14 / whether "granularity" also names the wave's change (choice) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:K-X.15` | NOT FIXED | K-X.15 / the tie from passes and Decay.Granularity.values to 𝒜_a (function) | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:Rule-7` | not defined | Rule-7 note for the author (not an alarm by the task's definition). | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:B54` | to define | B54 (the continuum's failures as a proof) / to define: which failure carries what | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:R-9` | to define | R-9. The at-once moment: summary, section 5. Home: COL-10 with TM-3, the Collapse file (WHW section 7, Q1; msg | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:h96cbc4a5` | DEFINED TWICE | 1 / GRN-5, line 419 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:h5afb4474` | NOT FIXED | 2 / K-Q.6, line 488, state | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:hb3744c7c` | not defined | 6 / Electric, "Not defined here", line 341 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:hc5a26b37` | NOT FIXED | 7 / "Constants on the electric space", line 343 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:9` | NOT FIXED | 9 / K-X.2, line 613 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:11` | NOT FIXED | 11 / K-C.4, line 534 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:he0b443f4` | NOT FIXED | 12 / "Constants on colour", line 373; "What colour needs to be unique" and counts, line 540 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:hd0a07471` | NOT FIXED | 13 / K-F.4, line 551; "Constants on flavour", line 381; counts, line 557 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:15` | NOT FIXED | 15 / K-I.4, line 568; "Constants on inertia", line 389; counts, line 573 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:h9da22e71` | NOT FIXED | 17 / K-G.3, line 583; "Constants on gravitational coupling", line 397; counts, line 589 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:hdcf42653` | NOT FIXED | 19 / K-E.3, line 599; "Constants on charge coupling", line 405; counts, line 604 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:hcfc0907a` | NOT FIXED | 28 / K-M3.4, line 446 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:45` | DEFINED TWICE | 45 / Differences, heading "Defined twice", line 712 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:47` | to define, PROSE ONLY | 47 / Spin, new entry GRN-46 after GRN-45, line 359 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:49` | PROSE ONLY, DEFINED TWICE | 49 / Layer 2's entries by state, line 435 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:hda80d610` | NOT FIXED | 10 / K-M3.4; line 450 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:h69d23b97` | to define | 22 / Layer 1, the same table, row "The options passed to the collapse"; line 40 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:h3dea7af1` | to define, NOT FIXED | 23 / Layer 1, the same table, after line 42 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:h9c8bf1ab` | to define | 26 / Layer 1, Dependencies, "Needed from the sister files"; line 75 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:h6564bf4b` | to define, NOT FIXED, DEFINED TWICE | 27 / Layer 2, How the spaces sit together, new entry GRN-OPT after GRN-11; after line 433 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:hc77f1b39` | PROSE ONLY | 30 / GRN-8, end; line 427 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:h7212f4bf` | PROSE ONLY | 31 / GRN-9; line 429 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:hf81166b2` | NOT FIXED | 32 / K-M3.3; line 449 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:hd32ea832` | NOT FIXED | 38 / K-X.1; line 624 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:he5aee5c9` | NOT FIXED | 40 / K-X.9; line 632 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:hde25c64a` | NOT FIXED | 41 / K-X.13; line 636 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:h85dc6dc2` | NOT FIXED | 61 / Premise table, after row "MS A3–A7; A8"; line 776 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:64` | NOT FIXED | 64 / GRN-U, under its heading; line 77 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:71` | to define, PROSE ONLY | 71 / GRN-8; line 230 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:72` | to define, NOT FIXED | 72 / K-X.8; line 446 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:73` | to define, NOT FIXED | 73 / K-X.9; line 447 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:82` | DEFINED TWICE | 82 / GRN-4; line 222 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:83` | NOT FIXED | 83 / K-Q.5; line 306 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:85` | NOT FIXED, DEFINED TWICE | 85 / K-Q.7, K-X.1, K-Q.1, "Constants on the electric space", "Defined twice" (its opening line); lines 308, 43 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:87` | NOT FIXED | 87 / K-X, "What the object needs, beyond each space, to be unique", and its Counts line; lines 455, 457 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:88` | PROSE ONLY | 88 / GRN-U, U-3, row (d); line 517 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:89` | PROSE ONLY | 89 / GRN-U, U-3, row (e); line 518 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:90` | to define | 90 / GRN-U, U-4, the row "(d) registry 2.2, (e) A5, (g) RL-570"; line 539 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:95` | PROSE ONLY | 95 / GRN-U, U-3 row (g), line 520; U-8, "Which results use which", line 599; "Defined twice", item 5, line 762 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:104` | NOT FIXED | 104 / K-M3.4; line 265 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:105` | NOT FIXED | 105 / K-M3.5; line 266 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:106` | NOT FIXED | 106 / K-M3.6; line 267 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:108` | NOT FIXED | 108 / "All appendices together"; line 459 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:109` | MISSING, PROSE ONLY, DEFINED TWICE | 109 / "Layer 2's entries by state"; line 254 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |
| `OBJ:GRANULARITY:hccf01e2b` | PROSE ONLY | 4 / correction 3 | `unify-gravity` requires the whole of `object-granularity`: the author's words (MSG:1363); the author's words (MSG:1364) | unify-gravity |

## Every BLOCKED entry, with its blockers by id

### `lib-requirements`

- `GAP-KEY:lib-requirements:Q1`: a list (b) question, not answered on file; state: not vetted. Q1 (new requirement, for your yes). On 5 December you showed a document on checking Lean proofs written by AI, and wrote "I'd like to use it to audit  (`TR\docs\lib-requirements\SPEC.md`, line 138)

### `lib-lean`

- **Blocked through:** `lib-requirements` (each is BLOCKED; see its own list).
- *Its SPEC's list (b) decides its waits* (`TR\docs\lib-lean\SPEC.md`, line 93: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the end of the v2.24.0 run's Lean work"; "D-H1 (layout)"; "D-H2 (removal of what is not general)".

### `hk-verification`

- **Blocked through:** `lib-lean` (each is BLOCKED; see its own list).
- *Its SPEC's list (b) decides its waits* (`TR\docs\hk-verification\SPEC.md`, line 85: declares 0; waits on no question). The join's waits of 4 December it supersedes: "every other document (the author's word, msg_1326)".

### `wf-born-rule`

- `OBJ:GRANULARITY:GRN-2`: an open item of object-granularity; state: DEFINED TWICE. GRN-2. The packet action. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 220)
- `OBJ:GRANULARITY:GRN-OPT`: an open item of object-granularity; state: to define, NOT FIXED. GRN-OPT. What an option is; the options passed to the collapse; the filter passes. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 240)
- `GAP-KEY:Q04:A4`: a list (b) question, not answered on file; state: QVET2:WB-1: ALREADY ASKED. A4. Is the wave's motion in M3,1 between collapses to be derived, or anchored on observations? (Part II, item 2; Part IV, item 19.) The derivation of  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 22)
- *Its SPEC's list (b) decides its waits* (`TR\docs\wf-born-rule\SPEC.md`, line 76: declares 1; waits on A4 (04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22))). The join's waits of 4 December it supersedes: "the mathematics of Sections 2 and 3 can start (F)"; "the Lean side: D-H3 and the gate audit (D)"; "the free-evolution premise: F2"; "A2 by Survey A's reading".

### `force-gravity-overlap`

- `OBJ:COLLAPSE:M-6`: an open item of object-collapse; state: NOT FIXED. M-6 / The step from the offset to an acceleration (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 309) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 309: "NOT FIXED".
- `OBJ:COLLAPSE:TM-5`: an open item of object-collapse; state: NOT FIXED. TM-5 / The collapse tick τ (number) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 331) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 331: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\force-gravity-overlap\SPEC.md`, line 72: declares 3; waits on b1, b2, b3). The join's waits of 4 December it supersedes: "the gate audit of its Lean (D)"; "D-H3 (D)".

### `geometry-where-when-what`

- `OBJ:COLLAPSE:COL-10`: an open item of object-collapse; state: to define, MISSING. COL-10. The moment shared by separated bodies. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 123)
- `OBJ:COLLAPSE:COL-13`: an open item of object-collapse; state: PROSE ONLY. COL-13. It acts on everything (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 93)
- `OBJ:COLLAPSE:COL-22`: an open item of object-collapse; state: MISSING. COL-22. Decay: the collapse separating a particle's internal spaces (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 275)
- `OBJ:COLLAPSE:M-10`: an open item of object-collapse; state: NOT FIXED. M-10 / The zero pairing ⟨φ_μ, φ_λ⟩ = 0 of the photon's distinguished outcomes (a needed zero) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 313) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 313: "NOT FIXED".
- `OBJ:COLLAPSE:TM-3`: an open item of object-collapse; state: NOT FIXED. TM-3 / Whose time T is across separated bodies (convention) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 329) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 329: "NOT FIXED".
- `OBJ:COLLAPSE:X-12`: an open item of object-collapse; state: NOT FIXED. X-12 / The scope of a face: one space or the whole closed system (choice) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 479) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 479: "NOT FIXED".
- `OBJ:COLLAPSE:X-21`: an open item of object-collapse; state: NOT FIXED. X-21 / One parent to separating daughters, the one-to-two map (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 488) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 488: "NOT FIXED".
- `OBJ:GEOMETRY:D-13`: an open item of object-geometry; state: to define, PROSE ONLY. D-13. Overlap and force. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 698)
- `OBJ:GEOMETRY:GEO-0`: an open item of object-geometry; state: to define, PROSE ONLY. GEO-0, the Geometry as one object: (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 59)
- `OBJ:GEOMETRY:GEO-M3-4`: an open item of object-geometry; state: MISSING. GEO-M3-4. An internal point placed on a ruler. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 108)
- `OBJ:GEOMETRY:GEO-T-2`: an open item of object-geometry; state: DEFINED TWICE. GEO-T-2. A frame's clock. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 131)
- `OBJ:GEOMETRY:GEO-X-11`: an open item of object-geometry; state: MISSING. GEO-X-11. A whole across the spaces. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 375)
- `OBJ:GEOMETRY:GEO-X-14`: an open item of object-geometry; state: DEFINED TWICE. GEO-X-14. Curvature and the internal spaces. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 381)
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `OBJ:GEOMETRY:GEO-X-4`: an open item of object-geometry; state: PROSE ONLY. GEO-X-4. What specifies an internal space (GEO-E06). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 361)
- `OBJ:GEOMETRY:GEO-X-5`: an open item of object-geometry; state: to define, PROSE ONLY. GEO-X-5. A Form. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 363)
- `OBJ:GEOMETRY:M3-b`: an open item of object-geometry; state: NOT FIXED. M3-b / topology (choice) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 436) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 436: "NOT FIXED".
- `OBJ:GEOMETRY:M3-d`: an open item of object-geometry; state: NOT FIXED. M3-d / orientation (choice) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 438) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 438: "NOT FIXED".
- `OBJ:GEOMETRY:M3-h`: an open item of object-geometry; state: NOT FIXED. M3-h / placement ι_{a,T} of internal points (function per preparation) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 442) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 442: "NOT FIXED".
- `OBJ:GEOMETRY:X-g`: an open item of object-geometry; state: NOT FIXED. X-g / the realized joint restriction ρ_a of a named whole (function) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 623) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 623: "NOT FIXED".
- `OBJ:GRANULARITY:K-M3.4`: an open item of object-granularity; state: NOT FIXED. K-M3.4 / A5, CB-INSIDE: ω_j² − c²‖k_j‖² ≥ 0 on external rulers (relation; for c > 0 the same as ‖k_j‖ ≤ ω_j/c) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 267) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 267: "NOT FIXED (UNTRACED)".
- `OBJ:GRANULARITY:K-X.13`: an open item of object-granularity; state: NOT FIXED. K-X.13 / a finite admitted census, or a top frequency ω_max (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 453) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 453: "NOT FIXED".
- `OBJ:GRANULARITY:K-X.15`: an open item of object-granularity; state: NOT FIXED. K-X.15 / the tie from passes and Decay.Granularity.values to 𝒜_a (function) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 455) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 455: "NOT FIXED".
- `GAP-KEY:Q04:A2`: a list (b) question, not answered on file; state: open: with the author. A2. Is there a distance between the quarks inside one particle? (Part II, items 5 and 7; Part V, item 24.) On file: one of your messages puts every pa (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 15)

### `force-weak-overlap`

- `OBJ:COLLAPSE:COL-22`: an open item of object-collapse; state: MISSING. COL-22. Decay: the collapse separating a particle's internal spaces (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 275)
- `OBJ:COLLAPSE:M-12`: an open item of object-collapse; state: NOT FIXED. M-12 / What the collapse at T sets at frame t + 1 (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 315) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 315: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\force-weak-overlap\SPEC.md`, line 92: declares 0; waits on no question). The join's waits of 4 December it supersedes: "E1: which phenomenon 'the weak nuclear force' is in the index".

### `force-strong-overlap`

- `OBJ:GEOMETRY:GEO-M3-4`: an open item of object-geometry; state: MISSING. GEO-M3-4. An internal point placed on a ruler. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 108)
- `OBJ:GEOMETRY:GEO-X-11`: an open item of object-geometry; state: MISSING. GEO-X-11. A whole across the spaces. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 375)
- `GAP-KEY:Q04:A2`: a list (b) question, not answered on file; state: open: with the author. A2. Is there a distance between the quarks inside one particle? (Part II, items 5 and 7; Part V, item 24.) On file: one of your messages puts every pa (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 15)
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- *Its SPEC's list (b) decides its waits* (`TR\docs\force-strong-overlap\SPEC.md`, line 106: declares 2; waits on b1 (= 04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15)), b2 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32))). The join's waits of 4 December it supersedes: "E2: is there a distance between the quarks inside one particle?"; "a derivation of the separated colour energy (Forces D7)".

### `attr-standing-waves`

- `OBJ:GEOMETRY:GEO-X-15`: an open item of object-geometry; state: PROSE ONLY. GEO-X-15. The turn and the trip, in general. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 383)
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `OBJ:GEOMETRY:GEO-X-5`: an open item of object-geometry; state: to define, PROSE ONLY. GEO-X-5. A Form. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 363)
- `OBJ:GEOMETRY:GEO-X-6`: an open item of object-geometry; state: DEFINED TWICE, not defined. GEO-X-6. A wave that exists: the standing-wave axiom. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 365)
- `OBJ:GEOMETRY:GEO-X-8`: an open item of object-geometry; state: MISSING. GEO-X-8. Stable. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 369)
- *Its SPEC's list (b) decides its waits* (`TR\docs\attr-standing-waves\SPEC.md`, line 67: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the gate audit of its Lean (D)"; "the overlap's mathematics for the overlap branch (Part II)".

### `particle-standing-waves`

- `OBJ:GEOMETRY:GEO-X-11`: an open item of object-geometry; state: MISSING. GEO-X-11. A whole across the spaces. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 375)
- `OBJ:GEOMETRY:X-d`: an open item of object-geometry; state: NOT FIXED. X-d / the comparison between waves, RL-147's dot product B (function) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 620) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 620: "NOT FIXED".
- `OBJ:GEOMETRY:X-e`: an open item of object-geometry; state: NOT FIXED. X-e / the comparison between spaces, dot product C (function) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 621) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 621: "NOT FIXED".
- `OBJ:GEOMETRY:X-g`: an open item of object-geometry; state: NOT FIXED. X-g / the realized joint restriction ρ_a of a named whole (function) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 623) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 623: "NOT FIXED".
- `GAP-KEY:Q04:A4`: a list (b) question, not answered on file; state: open: with the author. A4. Is the wave's motion in M3,1 between collapses to be derived, or anchored on observations? (Part II, item 2; Part IV, item 19.) The derivation of  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 22)
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-standing-waves\SPEC.md`, line 101: declares 1; waits on b1 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22))). The join's waits of 4 December it supersedes: "D-SPACE or D-JOINT settled by mathematics or observation (not a hint)"; "ρ_a of a named whole (GEO-X-11)".

### `quark-attributes`

- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `OBJ:GRANULARITY:GRN-46`: an open item of object-granularity; state: to define, PROSE ONLY. GRN-46. Spin in sixths (central principle G1, level 2). (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 166)
- *Its SPEC's list (b) decides its waits* (`TR\docs\quark-attributes\SPEC.md`, line 82: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the gate audit of the Quarks Lean (D)"; "E5 (the spin sixths) for the spin part".

### `space-charge`

- `OBJ:GEOMETRY:GEO-Q-5`: an open item of object-geometry; state: MISSING. GEO-Q-5. Clock. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 172)
- `OBJ:GEOMETRY:GEO-X-15`: an open item of object-geometry; state: PROSE ONLY. GEO-X-15. The turn and the trip, in general. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 383)
- `OBJ:GEOMETRY:GEO-X-5`: an open item of object-geometry; state: to define, PROSE ONLY. GEO-X-5. A Form. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 363)
- `OBJ:GEOMETRY:GEO-X-6`: an open item of object-geometry; state: DEFINED TWICE, not defined. GEO-X-6. A wave that exists: the standing-wave axiom. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 365)
- `OBJ:GEOMETRY:Q-a`: an open item of object-geometry; state: NOT FIXED. Q-a / L_Q, internal length (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 477) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 477: "NOT FIXED".
- `OBJ:GEOMETRY:Q-g`: an open item of object-geometry; state: NOT FIXED. Q-g / τ_Q's identification with a frame's clock (function) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 483) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 483: "NOT FIXED".
- `OBJ:GEOMETRY:X-c`: an open item of object-geometry; state: NOT FIXED. X-c / the basis of the seven (choice) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 619) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 619: "NOT FIXED".
- `OBJ:GRANULARITY:K-Q.8`: an open item of object-granularity; state: NOT FIXED. K-Q.8 / ω₁ = πv_q/L_q in E_q ≥ ω₁ (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 311) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 311: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\space-charge\SPEC.md`, line 86: declares 6; waits on b1, b2, b3, b4, b5, b7). The join's waits of 4 December it supersedes: "A4: is the electric sample the one he likes (A)"; "the proof gate on its 132 cards (C, D)"; "his approval of the template, msg_1035 answer 2 as policy.json gives it (C)".

### `space-spin`

- `OBJ:COLLAPSE:S-8`: an open item of object-collapse; state: NOT FIXED. S-8 / The higher-mode conversion χ₃ → φ₊ (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 374) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 374: "NOT FIXED".
- `OBJ:GEOMETRY:GEO-X-15`: an open item of object-geometry; state: PROSE ONLY. GEO-X-15. The turn and the trip, in general. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 383)
- `OBJ:GEOMETRY:S-a`: an open item of object-geometry; state: NOT FIXED. S-a / Ω, angular distance/time (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 500) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 500: "NOT FIXED".
- `OBJ:GEOMETRY:S-b`: an open item of object-geometry; state: NOT FIXED. S-b / I, energy·time² (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 501) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 501: "NOT FIXED".
- `OBJ:GRANULARITY:GRN-46`: an open item of object-granularity; state: to define, PROSE ONLY. GRN-46. Spin in sixths (central principle G1, level 2). (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 166)
- `OBJ:GRANULARITY:K-S.10`: an open item of object-granularity; state: NOT FIXED. K-S.10 / E_min = √3 Ω s as a number (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 336) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 336: "NOT FIXED".
- `OBJ:GRANULARITY:K-S.9`: an open item of object-granularity; state: NOT FIXED. K-S.9 / I_s (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 335) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 335: "NOT FIXED".
- *Set aside by its SPEC* (`TR\docs\space-spin\SPEC.md`, line 81, d1): `OBJ:COLLAPSE:S-4` (state: NOT FIXED), "the Collapse's workings: CE's analyser event, trigger, branch selection and reset (COL-33; spin S-4; V1, V2 as its sampling); the author (1 December 2026), quoted in pattern-overview d1 (registry 2.1); the totals kept (A"; not a blocker.
- *Set aside by its SPEC* (`TR\docs\space-spin\SPEC.md`, line 81, d4): `OBJ:GEOMETRY:X-c` (state: NOT FIXED), "the basis of the seven spaces (GEO X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set"."; not a blocker.
- *Its SPEC's list (b) decides its waits* (`TR\docs\space-spin\SPEC.md`, line 79: declares 0; waits on no question). The join's waits of 4 December it supersedes: "A4 and A3 (A)"; "the gate audit (D)".

### `space-colour`

- `OBJ:COLLAPSE:C-1`: an open item of object-collapse; state: NOT FIXED. C-1 / The reading the collapse keeps (choice) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 386) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 386: "NOT FIXED".
- `OBJ:COLLAPSE:COL-35`: an open item of object-collapse; state: NOT FIXED. COL-35. The colour row. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 183)
- `OBJ:GEOMETRY:C-a`: an open item of object-geometry; state: NOT FIXED. C-a / a_C, radius (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 520) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 520: "NOT FIXED".
- `OBJ:GEOMETRY:C-b`: an open item of object-geometry; state: NOT FIXED. C-b / v_C, speed (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 521) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 521: "NOT FIXED".
- `OBJ:GEOMETRY:C-e`: an open item of object-geometry; state: NOT FIXED. C-e / the colour turn and its reading J (choice) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 524) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 524: "NOT FIXED".
- `OBJ:GEOMETRY:C-f`: an open item of object-geometry; state: NOT FIXED. C-f / τ_C's identification (function) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 525) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 525: "NOT FIXED".
- `OBJ:GEOMETRY:GEO-C-5`: an open item of object-geometry; state: MISSING. GEO-C-5. Clock. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 239)
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `OBJ:GEOMETRY:GEO-X-4`: an open item of object-geometry; state: PROSE ONLY. GEO-X-4. What specifies an internal space (GEO-E06). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 361)
- `OBJ:GEOMETRY:GEO-X-5`: an open item of object-geometry; state: to define, PROSE ONLY. GEO-X-5. A Form. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 363)
- `OBJ:GRANULARITY:GRN-50`: an open item of object-granularity; state: MISSING. GRN-50. The colour readings. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 178)
- `OBJ:GRANULARITY:K-C.1`: an open item of object-granularity; state: NOT FIXED. K-C.1 / the comparison cycle (choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 352) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 352: "NOT FIXED".
- `OBJ:GRANULARITY:K-C.3`: an open item of object-granularity; state: NOT FIXED. K-C.3 / the admission G_C (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 354) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 354: "NOT FIXED".
- `OBJ:GRANULARITY:K-C.7`: an open item of object-granularity; state: NOT FIXED. K-C.7 / ν_C = v_C/a_C (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 358) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 358: "NOT FIXED".
- *Set aside by its SPEC* (`TR\docs\space-colour\SPEC.md`, line 98, d1): `OBJ:COLLAPSE:C-4` (state: NOT FIXED), "the Collapse's workings (registry 2.1): the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." The event map of K_C and the support of the intrinsic colo"; not a blocker.
- *Set aside by its SPEC* (`TR\docs\space-colour\SPEC.md`, line 98, d4): `OBJ:GEOMETRY:X-c` (state: NOT FIXED), "the basis of the seven (X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set"."; not a blocker.
- *Its SPEC's list (b) decides its waits* (`TR\docs\space-colour\SPEC.md`, line 87: declares 0; waits on no question). The join's waits of 4 December it supersedes: "A4 and A3 (A)"; "the gate audit (D)".

### `attr-magnetism`

- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- *Its SPEC's list (b) is not read by program:* its list (b) says "none new" with no number, and names B11 with no words saying whether it blocks this document (named as not blocking: A9 (decided), B3 (answered), A11 (answered)): which of them it waits on is not read by program (`TR\docs\attr-magnetism\SPEC.md`, line 74).

### `attr-antiparticle`

- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)

### `objects-framework`

- `OBJ:COLLAPSE:COL-10`: an open item of object-collapse; state: to define, MISSING. COL-10. The moment shared by separated bodies. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 123)
- `OBJ:COLLAPSE:COL-13`: an open item of object-collapse; state: PROSE ONLY. COL-13. It acts on everything (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 93)
- `OBJ:COLLAPSE:COL-17`: an open item of object-collapse; state: to define, PROSE ONLY. COL-17. Motion carried to the next frame (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 95)
- `OBJ:COLLAPSE:COL-20`: an open item of object-collapse; state: MISSING. COL-20. The collapse tick. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 129)
- `OBJ:COLLAPSE:COL-22`: an open item of object-collapse; state: MISSING. COL-22. Decay: the collapse separating a particle's internal spaces (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 275)
- `OBJ:COLLAPSE:COL-3`: an open item of object-collapse; state: PROSE ONLY. COL-3. Its domain: "on particle in the causual boundary (past, present and future)" (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 239)
- `OBJ:COLLAPSE:F-5`: an open item of object-collapse; state: NOT FIXED. F-5 / The spectral cutoff ω_max of an admitted flavour class (number) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 407) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 407: "NOT FIXED".
- `OBJ:COLLAPSE:I-6`: an open item of object-collapse; state: NOT FIXED. I-6 / The spectral cutoff of an admitted inertia class (number) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 425) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 425: "NOT FIXED".
- `OBJ:COLLAPSE:TM-12`: an open item of object-collapse; state: NOT FIXED. TM-12 / The survival law's form: constant rate, opportunities Δ apart, or a prepared phase (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 338) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 338: "NOT FIXED".
- `OBJ:COLLAPSE:TM-3`: an open item of object-collapse; state: NOT FIXED. TM-3 / Whose time T is across separated bodies (convention) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 329) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 329: "NOT FIXED".
- `OBJ:COLLAPSE:TM-5`: an open item of object-collapse; state: NOT FIXED. TM-5 / The collapse tick τ (number) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 331) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 331: "NOT FIXED".
- `OBJ:COLLAPSE:X-20`: an open item of object-collapse; state: NOT FIXED. X-20 / The physical pairing of the old and new wave (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 487) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 487: "NOT FIXED".
- `OBJ:COLLAPSE:X-6`: an open item of object-collapse; state: NOT FIXED. X-6 / Its domain: the particles within the causal boundary, past, present and future (choice) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 473) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 473: "NOT FIXED".
- `OBJ:COLLAPSE:X-7`: an open item of object-collapse; state: NOT FIXED. X-7 / The odds function (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 474) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 474: "FIXED in form, on its premises: one odds since 2 December (V05 item 8, last note; msg_1075), by ODDS-JOIN c3_odds_eq_f1_odds_iff with every option passing, the physical volume of option i vol_i = V · ".
- `OBJ:GEOMETRY:D-13`: an open item of object-geometry; state: to define, PROSE ONLY. D-13. Overlap and force. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 698)
- `OBJ:GEOMETRY:G-d`: an open item of object-geometry; state: NOT FIXED. G-d / λ_G, time² (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 581) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 581: "NOT FIXED".
- `OBJ:GEOMETRY:GEO-0`: an open item of object-geometry; state: to define, PROSE ONLY. GEO-0, the Geometry as one object: (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 59)
- `OBJ:GEOMETRY:GEO-T-2`: an open item of object-geometry; state: DEFINED TWICE. GEO-T-2. A frame's clock. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 131)
- `OBJ:GEOMETRY:GEO-X-15`: an open item of object-geometry; state: PROSE ONLY. GEO-X-15. The turn and the trip, in general. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 383)
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `OBJ:GEOMETRY:GEO-X-6`: an open item of object-geometry; state: DEFINED TWICE, not defined. GEO-X-6. A wave that exists: the standing-wave axiom. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 365)
- `OBJ:GEOMETRY:M3-e`: an open item of object-geometry; state: NOT FIXED. M3-e / length unit (convention or number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 439) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 439: "NOT FIXED".
- `OBJ:GEOMETRY:M3-g`: an open item of object-geometry; state: NOT FIXED. M3-g / rulers between bodies (function); with them, the odds' local factor for several bodies and for the other forces (a row of GEO-X-19) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 441) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 441: "NOT FIXED".
- `OBJ:GEOMETRY:S-a`: an open item of object-geometry; state: NOT FIXED. S-a / Ω, angular distance/time (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 500) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 500: "NOT FIXED".
- `OBJ:GEOMETRY:S-b`: an open item of object-geometry; state: NOT FIXED. S-b / I, energy·time² (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 501) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 501: "NOT FIXED".
- `OBJ:GEOMETRY:X-k`: an open item of object-geometry; state: NOT FIXED. X-k / the size, "what small is" (AN-3; number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 627) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 627: "NOT FIXED".
- `OBJ:GRANULARITY:GRN-50`: an open item of object-granularity; state: MISSING. GRN-50. The colour readings. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 178)
- `OBJ:GRANULARITY:GRN-7`: an open item of object-granularity; state: PROSE ONLY. GRN-7. The tensor in general. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 230)
- `OBJ:GRANULARITY:GRN-8`: an open item of object-granularity; state: to define. GRN-8. Registry 2.2 and A5. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 232)
- `OBJ:GRANULARITY:GRN-OPT`: an open item of object-granularity; state: to define, NOT FIXED. GRN-OPT. What an option is; the options passed to the collapse; the filter passes. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 240)
- `OBJ:GRANULARITY:K-C.7`: an open item of object-granularity; state: NOT FIXED. K-C.7 / ν_C = v_C/a_C (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 358) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 358: "NOT FIXED".
- `OBJ:GRANULARITY:K-E.5`: an open item of object-granularity; state: NOT FIXED. K-E.5 / c_E/R_E (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 428) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 428: "NOT FIXED".
- `OBJ:GRANULARITY:K-F.7`: an open item of object-granularity; state: NOT FIXED. K-F.7 / v_F/L_F (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 375) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 375: "NOT FIXED".
- `OBJ:GRANULARITY:K-G.5`: an open item of object-granularity; state: NOT FIXED. K-G.5 / λ_G (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 410) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 410: "NOT FIXED".
- `OBJ:GRANULARITY:K-G.6`: an open item of object-granularity; state: NOT FIXED. K-G.6 / v_G/a_G (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 411) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 411: "NOT FIXED".
- `OBJ:GRANULARITY:K-I.6`: an open item of object-granularity; state: NOT FIXED. K-I.6 / ν_I = v_I/a_I (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 393) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 393: "NOT FIXED".
- `OBJ:GRANULARITY:K-M3.4`: an open item of object-granularity; state: NOT FIXED. K-M3.4 / A5, CB-INSIDE: ω_j² − c²‖k_j‖² ≥ 0 on external rulers (relation; for c > 0 the same as ‖k_j‖ ≤ ω_j/c) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 267) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 267: "NOT FIXED (UNTRACED)".
- `OBJ:GRANULARITY:K-Q.8`: an open item of object-granularity; state: NOT FIXED. K-Q.8 / ω₁ = πv_q/L_q in E_q ≥ ω₁ (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 311) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 311: "NOT FIXED".
- `OBJ:GRANULARITY:K-S.8`: an open item of object-granularity; state: NOT FIXED. K-S.8 / Ω (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 334) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 334: "NOT FIXED".
- `OBJ:GRANULARITY:K-S.9`: an open item of object-granularity; state: NOT FIXED. K-S.9 / I_s (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 335) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 335: "NOT FIXED".
- `OBJ:GRANULARITY:K-X.13`: an open item of object-granularity; state: NOT FIXED. K-X.13 / a finite admitted census, or a top frequency ω_max (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 453) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 453: "NOT FIXED".
- `OBJ:GRANULARITY:K-X.15`: an open item of object-granularity; state: NOT FIXED. K-X.15 / the tie from passes and Decay.Granularity.values to 𝒜_a (function) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 455) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 455: "NOT FIXED".
- `GAP-KEY:Q04:B9`: a list (b) question, not answered on file; state: open: with the author. B9. The older pages and the second paper. When the four documents of Part IV exist, do the Bridge pages of 27 November become short "moved" pages, as  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 81)
- `GAP-KEY:Q04:A10`: a list (b) question, not answered on file; state: open: with the author. A10. Granularity's compact line. (Part IV, item 20.) The Geometry's line is approved. For Granularity only a proposal is on file: Grn = ( 𝒜_a = { w ∈  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 40)
- *Its SPEC's list (b) decides its waits* (`TR\docs\objects-framework\SPEC.md`, line 111: declares 2; waits on B9 (04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81)), A10 (04 A10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 40))). The join's waits of 4 December it supersedes: "the fix round of the three object files (one holder per item)"; "A5 for what becomes of the old Bridge pages".

### `object-geometry`

- `OBJ:COLLAPSE:COL-10`: an open item of object-collapse; state: to define, MISSING. COL-10. The moment shared by separated bodies. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 123)
- `OBJ:COLLAPSE:COL-22`: an open item of object-collapse; state: MISSING. COL-22. Decay: the collapse separating a particle's internal spaces (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 275)
- `OBJ:COLLAPSE:TM-3`: an open item of object-collapse; state: NOT FIXED. TM-3 / Whose time T is across separated bodies (convention) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 329) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 329: "NOT FIXED".
- `OBJ:COLLAPSE:X-20`: an open item of object-collapse; state: NOT FIXED. X-20 / The physical pairing of the old and new wave (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 487) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 487: "NOT FIXED".
- `OBJ:GRANULARITY:GRN-50`: an open item of object-granularity; state: MISSING. GRN-50. The colour readings. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 178)
- `OBJ:GRANULARITY:GRN-OPT`: an open item of object-granularity; state: to define, NOT FIXED. GRN-OPT. What an option is; the options passed to the collapse; the filter passes. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 240)
- `OBJ:GRANULARITY:K-X.13`: an open item of object-granularity; state: NOT FIXED. K-X.13 / a finite admitted census, or a top frequency ω_max (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 453) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 453: "NOT FIXED".
- `GAP-KEY:Q04:A4`: a list (b) question, not answered on file; state: open: with the author. A4. Is the wave's motion in M3,1 between collapses to be derived, or anchored on observations? (Part II, item 2; Part IV, item 19.) The derivation of  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 22)
- *Its SPEC's list (b) decides its waits* (`TR\docs\object-geometry\SPEC.md`, line 124: declares 1; waits on b1 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22))). The join's waits of 4 December it supersedes: "the fix round of the object file (3 NEW DIFFERS, 15 TWO HOLDERS)"; "the gate audit of its Lean (D)".

### `object-granularity`

- `OBJ:COLLAPSE:COL-12`: an open item of object-collapse; state: PROSE ONLY. COL-12. As finely as Granularity allows. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 256)
- `OBJ:COLLAPSE:COL-17`: an open item of object-collapse; state: to define, PROSE ONLY. COL-17. Motion carried to the next frame (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 95)
- `OBJ:COLLAPSE:COL-20`: an open item of object-collapse; state: MISSING. COL-20. The collapse tick. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 129)
- `OBJ:COLLAPSE:COL-6`: an open item of object-collapse; state: DEFINED TWICE. COL-6. The options. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 245)
- `OBJ:COLLAPSE:F-5`: an open item of object-collapse; state: NOT FIXED. F-5 / The spectral cutoff ω_max of an admitted flavour class (number) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 407) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 407: "NOT FIXED".
- `OBJ:COLLAPSE:I-6`: an open item of object-collapse; state: NOT FIXED. I-6 / The spectral cutoff of an admitted inertia class (number) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 425) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 425: "NOT FIXED".
- `OBJ:COLLAPSE:M-5`: an open item of object-collapse; state: held by OBJ:GRANULARITY:GRN-OPT: to define, NOT FIXED. M-5 / What an option is: a label or a place, a cell of RC-1 (choice) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 308) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 308: "held by GRN-OPT, OBJECT_GRANULARITY_v0.1.md (a pointer; not counted here)".
- `OBJ:COLLAPSE:TM-5`: an open item of object-collapse; state: NOT FIXED. TM-5 / The collapse tick τ (number) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 331) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 331: "NOT FIXED".
- `OBJ:COLLAPSE:X-20`: an open item of object-collapse; state: NOT FIXED. X-20 / The physical pairing of the old and new wave (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 487) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 487: "NOT FIXED".
- `OBJ:GEOMETRY:GEO-0`: an open item of object-geometry; state: to define, PROSE ONLY. GEO-0, the Geometry as one object: (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 59)
- `OBJ:GEOMETRY:GEO-X-15`: an open item of object-geometry; state: PROSE ONLY. GEO-X-15. The turn and the trip, in general. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 383)
- `GAP-KEY:Q04:A10`: a list (b) question, not answered on file; state: open: with the author. A10. Granularity's compact line. (Part IV, item 20.) The Geometry's line is approved. For Granularity only a proposal is on file: Grn = ( 𝒜_a = { w ∈  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 40)
- `GAP-KEY:Q04:B9`: a list (b) question, not answered on file; state: open: with the author. B9. The older pages and the second paper. When the four documents of Part IV exist, do the Bridge pages of 27 November become short "moved" pages, as  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 81)
- *Its SPEC's list (b) decides its waits* (`TR\docs\object-granularity\SPEC.md`, line 117: declares 2; waits on A10 (04 A10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 40)), B9 (04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81))). The join's waits of 4 December it supersedes: "the fix round of GRN (seven TWO HOLDERS) and its move to v0.6"; "B4 (the compact line)"; "the tensor's problem statement to the author (V05 item 20)".

### `object-collapse`

- `OBJ:GEOMETRY:D-13`: an open item of object-geometry; state: to define, PROSE ONLY. D-13. Overlap and force. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 698)
- `OBJ:GRANULARITY:GRN-OPT`: an open item of object-granularity; state: to define, NOT FIXED. GRN-OPT. What an option is; the options passed to the collapse; the filter passes. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 240)
- `OBJ:GRANULARITY:K-M3.4`: an open item of object-granularity; state: NOT FIXED. K-M3.4 / A5, CB-INSIDE: ω_j² − c²‖k_j‖² ≥ 0 on external rulers (relation; for c > 0 the same as ‖k_j‖ ≤ ω_j/c) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 267) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 267: "NOT FIXED (UNTRACED)".
- `OBJ:GRANULARITY:K-M3.5`: an open item of object-granularity; state: NOT FIXED. K-M3.5 / η and η_max (A4, A7) (numbers) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 268) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 268: "NOT FIXED".
- `OBJ:GRANULARITY:K-X.13`: an open item of object-granularity; state: NOT FIXED. K-X.13 / a finite admitted census, or a top frequency ω_max (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 453) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 453: "NOT FIXED".
- `OBJ:GRANULARITY:K-X.15`: an open item of object-granularity; state: NOT FIXED. K-X.15 / the tie from passes and Decay.Granularity.values to 𝒜_a (function) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 455) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 455: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\object-collapse\SPEC.md`, line 80: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the fix round of COL (1 NEW DIFFERS, 2 TWO HOLDERS) and its move to v0.6"; "the gate audit of the CFO Lean (D)".

### `collapse-decay`

- `OBJ:COLLAPSE:COL-22`: an open item of object-collapse; state: MISSING. COL-22. Decay: the collapse separating a particle's internal spaces (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 275)
- `OBJ:COLLAPSE:M-12`: an open item of object-collapse; state: NOT FIXED. M-12 / What the collapse at T sets at frame t + 1 (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 315) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 315: "NOT FIXED".
- `OBJ:COLLAPSE:X-25`: an open item of object-collapse; state: NOT FIXED. X-25 / The position sampling of a decay, LT-P16 to LT-P18 (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 492) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 492: "NOT FIXED".
- `OBJ:GEOMETRY:GEO-X-8`: an open item of object-geometry; state: MISSING. GEO-X-8. Stable. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 369)
- `OBJ:GRANULARITY:GRN-6`: an open item of object-granularity; state: DEFINED TWICE. GRN-6. The Lean structures named Granularity. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 228)
- `OBJ:GRANULARITY:GRN-9`: an open item of object-granularity; state: PROSE ONLY. GRN-9. "Admissible". (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 234)
- `OBJ:GRANULARITY:GRN-OPT`: an open item of object-granularity; state: to define, NOT FIXED. GRN-OPT. What an option is; the options passed to the collapse; the filter passes. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 240)
- `OBJ:GRANULARITY:K-X.15`: an open item of object-granularity; state: NOT FIXED. K-X.15 / the tie from passes and Decay.Granularity.values to 𝒜_a (function) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 455) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 455: "NOT FIXED".

### `collapse-minimum-step`

- `OBJ:GRANULARITY:K-1.3`: an open item of object-granularity; state: NOT FIXED. K-1.3 / the same on the other six spaces (function) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 288) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 288: "NOT FIXED".
- `OBJ:GRANULARITY:K-M3.5`: an open item of object-granularity; state: NOT FIXED. K-M3.5 / η and η_max (A4, A7) (numbers) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 268) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 268: "NOT FIXED".
- `OBJ:GRANULARITY:K-M3.6`: an open item of object-granularity; state: NOT FIXED. K-M3.6 / E_D^cap, per observer class (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 269) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 269: "NOT FIXED (UNTRACED)".
- `OBJ:GRANULARITY:K-M3.8`: an open item of object-granularity; state: NOT FIXED. K-M3.8 / one step common to every observer and epoch (discrete choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 271) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 271: "NOT FIXED".
- `OBJ:GRANULARITY:K-X.13`: an open item of object-granularity; state: NOT FIXED. K-X.13 / a finite admitted census, or a top frequency ω_max (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 453) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 453: "NOT FIXED".
- `OBJ:GRANULARITY:K-X.7`: an open item of object-granularity; state: NOT FIXED. K-X.7 / J = Q, a packet's cycle reads its action (identification) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 447) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 447: "NOT FIXED (UNTRACED)".

### `granularity-the-grain`

- `OBJ:GRANULARITY:K-M3.5`: an open item of object-granularity; state: NOT FIXED. K-M3.5 / η and η_max (A4, A7) (numbers) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 268) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 268: "NOT FIXED".
- `OBJ:GRANULARITY:K-M3.6`: an open item of object-granularity; state: NOT FIXED. K-M3.6 / E_D^cap, per observer class (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 269) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 269: "NOT FIXED (UNTRACED)".
- `OBJ:GRANULARITY:K-M3.8`: an open item of object-granularity; state: NOT FIXED. K-M3.8 / one step common to every observer and epoch (discrete choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 271) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 271: "NOT FIXED".
- `OBJ:GRANULARITY:K-X.13`: an open item of object-granularity; state: NOT FIXED. K-X.13 / a finite admitted census, or a top frequency ω_max (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 453) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 453: "NOT FIXED".
- `OBJ:GRANULARITY:K-X.7`: an open item of object-granularity; state: NOT FIXED. K-X.7 / J = Q, a packet's cycle reads its action (identification) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 447) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 447: "NOT FIXED (UNTRACED)".

### `unify-gravity`

- `OBJ:COLLAPSE:M-12`: an open item of object-collapse; state: NOT FIXED. M-12 / What the collapse at T sets at frame t + 1 (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 315) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 315: "NOT FIXED".
- `OBJ:COLLAPSE:M-6`: an open item of object-collapse; state: NOT FIXED. M-6 / The step from the offset to an acceleration (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 309) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 309: "NOT FIXED".
- `OBJ:GRANULARITY:K-1.3`: an open item of object-granularity; state: NOT FIXED. K-1.3 / the same on the other six spaces (function) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 288) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 288: "NOT FIXED".
- `GAP-KEY:Q04:A6`: a list (b) question, not answered on file; state: open: with the author. A6. Gravitational waves: what takes a binary's orbital energy and moves the detector's arms? (Part V, item 22.) On file, your words (22 November): "we (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 29)
- `GAP-KEY:Q04:A4`: a list (b) question, not answered on file; state: open: with the author. A4. Is the wave's motion in M3,1 between collapses to be derived, or anchored on observations? (Part II, item 2; Part IV, item 19.) The derivation of  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 22)
- `GAP-KEY:Q04:B13`: a list (b) question, not answered on file; state: open: with the author. B13. The manuscripts you foreshadowed. On 3 December you foreshadowed three manuscripts, and the documents note each in your words. (a) The smallest t (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 95)
- *Its SPEC's list (b) decides its waits* (`TR\docs\unify-gravity\SPEC.md`, line 105: declares 3; waits on b1 (= 04 A6 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 29)), b2 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)), b3 (= 04 B13 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 95))). The join's waits of 4 December it supersedes: "E6 (gravitational waves)".

### `unify-strong`

- `GAP-KEY:Q04:A2`: a list (b) question, not answered on file; state: open: with the author. A2. Is there a distance between the quarks inside one particle? (Part II, items 5 and 7; Part V, item 24.) On file: one of your messages puts every pa (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 15)
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- *Its SPEC's list (b) decides its waits* (`TR\docs\unify-strong\SPEC.md`, line 114: declares 2; waits on b1 (= 04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15)), b2 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32))). The join's waits of 4 December it supersedes: "E2".

### `build-particle-overview`

- `OBJ:GEOMETRY:GEO-X-11`: an open item of object-geometry; state: MISSING. GEO-X-11. A whole across the spaces. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 375)
- `OBJ:GRANULARITY:GRN-46`: an open item of object-granularity; state: to define, PROSE ONLY. GRN-46. Spin in sixths (central principle G1, level 2). (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 166)
- `GAP-KEY:Q04:A11`: a list (b) question, not answered on file; state: QVET2:BP-2: ALREADY ASKED. A11. Is each particle an instance of one general construction? (Parts VI to VIII.) Every proof must be in the general case, and every case must be an  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 43)
- *Its SPEC's list (b) decides its waits* (`TR\docs\build-particle-overview\SPEC.md`, line 52: declares 2; waits on B3 (04 B3 (ANSWERED; plan\04_QUESTIONS_FOR_CHRIS.md line 69)), A11 (04 A11 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 43))). The join's waits of 4 December it supersedes: "A6 (the particle hold) by Survey A's reading"; "C7 (whether each particle is an instance of one general construction)".

### `pattern-overview`

- `OBJ:GEOMETRY:GEO-X-11`: an open item of object-geometry; state: MISSING. GEO-X-11. A whole across the spaces. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 375)
- `OBJ:GEOMETRY:X-g`: an open item of object-geometry; state: NOT FIXED. X-g / the realized joint restriction ρ_a of a named whole (function) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 623) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 623: "NOT FIXED".
- `OBJ:GRANULARITY:K-C.1`: an open item of object-granularity; state: NOT FIXED. K-C.1 / the comparison cycle (choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 352) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 352: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\pattern-overview\SPEC.md`, line 74: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the gate audit of the census Lean (D)".

### `pattern-spin`

- `OBJ:GEOMETRY:S-a`: an open item of object-geometry; state: NOT FIXED. S-a / Ω, angular distance/time (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 500) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 500: "NOT FIXED".
- `OBJ:GRANULARITY:GRN-46`: an open item of object-granularity; state: to define, PROSE ONLY. GRN-46. Spin in sixths (central principle G1, level 2). (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 166)
- `OBJ:GRANULARITY:GRN-5`: an open item of object-granularity; state: DEFINED TWICE. GRN-5. One unit or one per space. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 226)
- `GAP-KEY:Q04:A5`: a list (b) question, not answered on file; state: open: with the author. A5. The spin sixths. (Part III, item 10; Part VII, the pattern in the spin space.) Is the 1/6 (a) each quark's own turn-phase, with the phases multipl (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 26)
- *Its SPEC's list (b) decides its waits* (`TR\docs\pattern-spin\SPEC.md`, line 77: declares 1; waits on A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26))). The join's waits of 4 December it supersedes: "the gate audit of the ParticlePatterns and Patterns Lean (D)"; "the space intros (A3, A4) for the shared updates (A)".

### `lib-axioms`

- `OBJ:COLLAPSE:COL-10`: an open item of object-collapse; state: to define, MISSING. COL-10. The moment shared by separated bodies. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 123)
- `OBJ:GEOMETRY:GEO-0`: an open item of object-geometry; state: to define, PROSE ONLY. GEO-0, the Geometry as one object: (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 59)
- `OBJ:GEOMETRY:GEO-X-6`: an open item of object-geometry; state: DEFINED TWICE, not defined. GEO-X-6. A wave that exists: the standing-wave axiom. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 365)
- `GAP-KEY:Q04:B2`: a list (b) question, not answered on file; state: open: with the author. B2. May the candidate edition become the axioms' source, version 0.7? The candidate is ready (library\edition1_candidate\; its one question and five w (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 67)
- `GAP-KEY:Q04:B6`: a list (b) question, not answered on file; state: open: with the author. B6. The final pass before Parts II to IX. The sweep of 2 December found inconsistencies whose one numbered list never reached you, and the source of t (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 75)
- *Its SPEC's list (b) decides its waits* (`TR\docs\lib-axioms\SPEC.md`, line 125: declares 2; waits on b1 (= 04 B2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 67)), b2 (= 04 B6 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 75))). The join's waits of 4 December it supersedes: "B1 (may the source move to v0.7)"; "C2 (the frozen edition)".

### `lib-anchors`

- `OBJ:GEOMETRY:M3-e`: an open item of object-geometry; state: NOT FIXED. M3-e / length unit (convention or number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 439) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 439: "NOT FIXED".
- `OBJ:GEOMETRY:S-b`: an open item of object-geometry; state: NOT FIXED. S-b / I, energy·time² (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 501) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 501: "NOT FIXED".
- `OBJ:GEOMETRY:X-k`: an open item of object-geometry; state: NOT FIXED. X-k / the size, "what small is" (AN-3; number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 627) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 627: "NOT FIXED".
- `OBJ:GRANULARITY:K-S.9`: an open item of object-granularity; state: NOT FIXED. K-S.9 / I_s (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 335) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 335: "NOT FIXED".
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)

### `force-carrying-excitation`

- **Blocked through:** `object-granularity` (each is BLOCKED; see its own list).
- `GAP-KEY:Q04:A4`: a list (b) question, not answered on file; state: open: with the author. A4. Is the wave's motion in M3,1 between collapses to be derived, or anchored on observations? (Part II, item 2; Part IV, item 19.) The derivation of  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 22)
- `GAP-KEY:Q04:A6`: a list (b) question, not answered on file; state: open: with the author. A6. Gravitational waves: what takes a binary's orbital energy and moves the detector's arms? (Part V, item 22.) On file, your words (22 November): "we (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 29)
- `GAP-KEY:Q04:B9`: a list (b) question, not answered on file; state: open: with the author. B9. The older pages and the second paper. When the four documents of Part IV exist, do the Bridge pages of 27 November become short "moved" pages, as  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 81)

### `gr-doc5-at-once`

- **Blocked through:** `force-carrying-excitation`, `object-collapse` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-10`: an open item of object-collapse; state: to define, MISSING. COL-10. The moment shared by separated bodies. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 123)
- `OBJ:COLLAPSE:COL-13`: an open item of object-collapse; state: PROSE ONLY. COL-13. It acts on everything (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 93)
- `OBJ:COLLAPSE:TM-3`: an open item of object-collapse; state: NOT FIXED. TM-3 / Whose time T is across separated bodies (convention) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 329) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 329: "NOT FIXED".
- `OBJ:COLLAPSE:X-20`: an open item of object-collapse; state: NOT FIXED. X-20 / The physical pairing of the old and new wave (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 487) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 487: "NOT FIXED".
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)

### `gr-doc9-round-star`

- `GAP-KEY:gr-doc9-round-star:b1`: a list (b) question, not answered on file; state: not vetted. b1 goes into plan\04_QUESTIONS_FOR_CHRIS.md as the next free B number and replaces the one-line form of FOR_CHRIS 12.4, item 7; this file changes neit (`TR\docs\gr-doc9-round-star\SPEC.md`, line 293)

### `gr-doc10-causal-boundary`

- **Blocked through:** `unify-gravity` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-10`: an open item of object-collapse; state: to define, MISSING. COL-10. The moment shared by separated bodies. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 123)
- `OBJ:COLLAPSE:TM-3`: an open item of object-collapse; state: NOT FIXED. TM-3 / Whose time T is across separated bodies (convention) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 329) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 329: "NOT FIXED".

### `wf-curvature`

- `OBJ:GEOMETRY:GEO-X-14`: an open item of object-geometry; state: DEFINED TWICE. GEO-X-14. Curvature and the internal spaces. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 381)
- *Its SPEC's list (b) decides its waits* (`TR\docs\wf-curvature\SPEC.md`, line 68: declares 1; waits on b1). The join's waits of 4 December it supersedes: "A2 by Survey A's reading (THEORY_COMMON section 2 already labels the second paper's results HINT or IMPORT until derived here)"; "arrangements that change in time: a derivation (LEAN-OPEN row T)"; "the NU-1 / msg_1228 alarm, carried and not decided".

### `force-electrostatic-overlap`

- **Blocked through:** `wf-born-rule`, `geometry-where-when-what`, `object-collapse` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-13`: an open item of object-collapse; state: PROSE ONLY. COL-13. It acts on everything (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 93)
- `OBJ:COLLAPSE:M-6`: an open item of object-collapse; state: NOT FIXED. M-6 / The step from the offset to an acceleration (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 309) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 309: "NOT FIXED".
- `OBJ:COLLAPSE:TM-5`: an open item of object-collapse; state: NOT FIXED. TM-5 / The collapse tick τ (number) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 331) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 331: "NOT FIXED".
- `OBJ:GEOMETRY:D-13`: an open item of object-geometry; state: to define, PROSE ONLY. D-13. Overlap and force. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 698)
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `OBJ:GRANULARITY:GRN-OPT`: an open item of object-granularity; state: to define, NOT FIXED. GRN-OPT. What an option is; the options passed to the collapse; the filter passes. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 240)
- *Its SPEC's list (b) decides its waits* (`TR\docs\force-electrostatic-overlap\SPEC.md`, line 92: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the electric overlap's local factor (not yet understood; a derivation, not a hint)"; "the gate audit of the Forces Lean (D)".

### `unit-electric-charge`

- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)

### `quark-up`

- **Blocked through:** `pattern-spin` (each is BLOCKED; see its own list).
- `OBJ:GRANULARITY:GRN-46`: an open item of object-granularity; state: to define, PROSE ONLY. GRN-46. Spin in sixths (central principle G1, level 2). (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 166)
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: QVET2:QU-3: ALREADY ASKED. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- *Its SPEC's list (b) decides its waits* (`TR\docs\quark-up\SPEC.md`, line 66: declares 1; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32))). The join's waits of 4 December it supersedes: "the gate audit of the Quarks Lean (D)"; "A6, the particle hold (A); E reads the later words as acting on particles".

### `space-flavour`

- **Blocked through:** `object-geometry`, `build-particle-overview`, `quark-up` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-36`: an open item of object-collapse; state: NOT FIXED. COL-36. The flavour row. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 195)
- `OBJ:COLLAPSE:F-1`: an open item of object-collapse; state: NOT FIXED. F-1 / The reading the collapse keeps (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 403) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 403: "NOT FIXED".
- `OBJ:COLLAPSE:F-5`: an open item of object-collapse; state: NOT FIXED. F-5 / The spectral cutoff ω_max of an admitted flavour class (number) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 407) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 407: "NOT FIXED".
- `OBJ:GEOMETRY:F-a`: an open item of object-geometry; state: NOT FIXED. F-a / L_F, internal length (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 540) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 540: "NOT FIXED".
- `OBJ:GEOMETRY:F-c`: an open item of object-geometry; state: NOT FIXED. F-c / 𝓘_F, energy·time² (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 542) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 542: "NOT FIXED".
- `OBJ:GEOMETRY:GEO-F-6`: an open item of object-geometry; state: MISSING. GEO-F-6. Clock. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 268)
- `OBJ:GEOMETRY:GEO-X-15`: an open item of object-geometry; state: PROSE ONLY. GEO-X-15. The turn and the trip, in general. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 383)
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `OBJ:GRANULARITY:GRN-55`: an open item of object-granularity; state: MISSING. GRN-55. The flavour readings. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 186)
- `OBJ:GRANULARITY:K-1.3`: an open item of object-granularity; state: NOT FIXED. K-1.3 / the same on the other six spaces (function) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 288) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 288: "NOT FIXED".
- `OBJ:GRANULARITY:K-F.1`: an open item of object-granularity; state: NOT FIXED. K-F.1 / the comparison cycle (choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 369) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 369: "NOT FIXED".
- `OBJ:GRANULARITY:K-F.3`: an open item of object-granularity; state: NOT FIXED. K-F.3 / the admission G_F (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 371) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 371: "NOT FIXED".
- `OBJ:GRANULARITY:K-F.7`: an open item of object-granularity; state: NOT FIXED. K-F.7 / v_F/L_F (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 375) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 375: "NOT FIXED".
- *Set aside by its SPEC* (`TR\docs\space-flavour\SPEC.md`, line 85, d1): `OBJ:COLLAPSE:F-4` (state: NOT FIXED), "the Collapse's workings, so the map of an intrinsic flavour event (COL F-4) and branch selection: the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." "; not a blocker.
- *Set aside by its SPEC* (`TR\docs\space-flavour\SPEC.md`, line 85, d5): `OBJ:GEOMETRY:X-c` (state: NOT FIXED), "the basis of the seven spaces (GEO X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set"."; not a blocker.
- *Its SPEC's list (b) decides its waits* (`TR\docs\space-flavour\SPEC.md`, line 83: declares 0; waits on no question). The join's waits of 4 December it supersedes: "A4 and A3 (A)"; "the gate audit (D)".

### `attr-amount-of-energy`

- `OBJ:COLLAPSE:COL-17`: an open item of object-collapse; state: to define, PROSE ONLY. COL-17. Motion carried to the next frame (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 95)
- `OBJ:COLLAPSE:M-12`: an open item of object-collapse; state: NOT FIXED. M-12 / What the collapse at T sets at frame t + 1 (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 315) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 315: "NOT FIXED".

### `pattern-flavour`

- **Blocked through:** `space-flavour`, `pattern-overview` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-36`: an open item of object-collapse; state: NOT FIXED. COL-36. The flavour row. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 195)
- `OBJ:COLLAPSE:F-1`: an open item of object-collapse; state: NOT FIXED. F-1 / The reading the collapse keeps (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 403) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 403: "NOT FIXED".
- `OBJ:GEOMETRY:F-a`: an open item of object-geometry; state: NOT FIXED. F-a / L_F, internal length (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 540) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 540: "NOT FIXED".
- `OBJ:GEOMETRY:F-c`: an open item of object-geometry; state: NOT FIXED. F-c / 𝓘_F, energy·time² (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 542) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 542: "NOT FIXED".
- `OBJ:GRANULARITY:GRN-55`: an open item of object-granularity; state: MISSING. GRN-55. The flavour readings. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 186)
- `OBJ:GRANULARITY:K-F.1`: an open item of object-granularity; state: NOT FIXED. K-F.1 / the comparison cycle (choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 369) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 369: "NOT FIXED".
- `OBJ:GRANULARITY:K-F.3`: an open item of object-granularity; state: NOT FIXED. K-F.3 / the admission G_F (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 371) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 371: "NOT FIXED".
- `OBJ:GRANULARITY:K-F.7`: an open item of object-granularity; state: NOT FIXED. K-F.7 / v_F/L_F (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 375) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 375: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\pattern-flavour\SPEC.md`, line 78: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the gate audit of the ParticlePatterns and Patterns Lean (D)"; "the space intros (A3, A4) for the shared updates (A)".

### `particle-electron`

- **Blocked through:** `pattern-flavour` (each is BLOCKED; see its own list).
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-electron\SPEC.md`, line 73: declares 1; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32))). The join's waits of 4 December it supersedes: "A6 (the particle hold)"; "a construction of its own, in Lean (none exists)".

### `particle-w`

- **Blocked through:** `force-carrying-excitation`, `attr-amount-of-energy`, `object-geometry`, `collapse-decay`, `particle-electron` (each is BLOCKED; see its own list).
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-w\SPEC.md`, line 69: declares 0; waits on no question). The join's waits of 4 December it supersedes: "A6 (the particle hold)"; "a construction of its own, in Lean (none exists)".

### `space-inertia`

- **Blocked through:** `object-geometry`, `particle-w` (each is BLOCKED; see its own list).
- `OBJ:GEOMETRY:GEO-X-13`: an open item of object-geometry; state: DEFINED TWICE. GEO-X-13. One clock for the parts. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 379)
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `OBJ:GEOMETRY:I-a`: an open item of object-geometry; state: NOT FIXED. I-a / a_I, radius (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 559) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 559: "NOT FIXED".
- `OBJ:GRANULARITY:GRN-60`: an open item of object-granularity; state: MISSING. GRN-60. The inertia readings and its two cycles. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 194)
- `OBJ:GRANULARITY:K-1.3`: an open item of object-granularity; state: NOT FIXED. K-1.3 / the same on the other six spaces (function) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 288) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 288: "NOT FIXED".
- `OBJ:GRANULARITY:K-I.1`: an open item of object-granularity; state: NOT FIXED. K-I.1 / the comparison cycle: common phase or common time (choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 388) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 388: "NOT FIXED".
- `OBJ:GRANULARITY:K-I.3`: an open item of object-granularity; state: NOT FIXED. K-I.3 / the admission G_I (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 390) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 390: "NOT FIXED".
- `OBJ:GRANULARITY:K-I.6`: an open item of object-granularity; state: NOT FIXED. K-I.6 / ν_I = v_I/a_I (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 393) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 393: "NOT FIXED".
- *Set aside by its SPEC* (`TR\docs\space-inertia\SPEC.md`, line 83, d5): `OBJ:GEOMETRY:X-c` (state: NOT FIXED), "the basis of the seven (X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set"."; not a blocker.
- *Its SPEC's list (b) decides its waits* (`TR\docs\space-inertia\SPEC.md`, line 81: declares 0; waits on no question). The join's waits of 4 December it supersedes: "A4 and A3 (A)"; "the gate audit (D)".

### `space-gravitational-coupling`

- **Blocked through:** `object-geometry`, `build-particle-overview` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-38`: an open item of object-collapse; state: NOT FIXED. COL-38. The gravitational-coupling row. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 217)
- `OBJ:COLLAPSE:G-1`: an open item of object-collapse; state: NOT FIXED. G-1 / The reading the collapse keeps (choice) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 437) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 437: "NOT FIXED".
- `OBJ:GEOMETRY:G-a`: an open item of object-geometry; state: NOT FIXED. G-a / a_G, radius (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 578) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 578: "NOT FIXED".
- `OBJ:GEOMETRY:G-e`: an open item of object-geometry; state: NOT FIXED. G-e / the tide 𝒯, time⁻² (function; preparation data) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 582) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 582: "NOT FIXED".
- `OBJ:GEOMETRY:GEO-X-14`: an open item of object-geometry; state: DEFINED TWICE. GEO-X-14. Curvature and the internal spaces. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 381)
- `OBJ:GEOMETRY:GEO-X-15`: an open item of object-geometry; state: PROSE ONLY. GEO-X-15. The turn and the trip, in general. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 383)
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `OBJ:GEOMETRY:X-m`: an open item of object-geometry; state: NOT FIXED. X-m / whether a Form's metric or constants vary with x beyond F_G (RL-147 item 7, "the same everywhere?") (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 629) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 629: "NOT FIXED".
- `OBJ:GRANULARITY:GRN-65`: an open item of object-granularity; state: MISSING. GRN-65. The receiver readings. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 202)
- `OBJ:GRANULARITY:K-G.1`: an open item of object-granularity; state: NOT FIXED. K-G.1 / the receiver closing (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 406) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 406: "NOT FIXED".
- `OBJ:GRANULARITY:K-G.2`: an open item of object-granularity; state: NOT FIXED. K-G.2 / the admission G_G (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 407) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 407: "NOT FIXED".
- `OBJ:GRANULARITY:K-G.5`: an open item of object-granularity; state: NOT FIXED. K-G.5 / λ_G (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 410) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 410: "NOT FIXED".
- `OBJ:GRANULARITY:K-G.6`: an open item of object-granularity; state: NOT FIXED. K-G.6 / v_G/a_G (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 411) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 411: "NOT FIXED".
- *Set aside by its SPEC* (`TR\docs\space-gravitational-coupling\SPEC.md`, line 90, d1): `OBJ:COLLAPSE:G-4` (state: NOT FIXED), "the Collapse's workings, so the intrinsic K_G event (COL G-4: admission, support, map, recipients), the event map and I03-TIME, I03-SPACE: the author (1 December 2026): "We might want to put a note saying "How collapse w"; not a blocker.
- *Set aside by its SPEC* (`TR\docs\space-gravitational-coupling\SPEC.md`, line 90, d4): `OBJ:GEOMETRY:X-c` (state: NOT FIXED), "the basis of the seven (GEO X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set"."; not a blocker.
- *Its SPEC's list (b) decides its waits* (`TR\docs\space-gravitational-coupling\SPEC.md`, line 88: declares 0; waits on no question). The join's waits of 4 December it supersedes: "A4 and A3 (A)"; "the gate audit (D)".

### `space-charge-coupling`

- **Blocked through:** `force-electrostatic-overlap`, `space-charge`, `unit-electric-charge`, `build-particle-overview`, `quark-up` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-39`: an open item of object-collapse; state: NOT FIXED. COL-39. The charge-coupling row. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 227)
- `OBJ:COLLAPSE:E-1`: an open item of object-collapse; state: NOT FIXED. E-1 / The reading the collapse keeps (choice) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 452) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 452: "NOT FIXED".
- `OBJ:GEOMETRY:E-a`: an open item of object-geometry; state: NOT FIXED. E-a / R_E, radius (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 597) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 597: "NOT FIXED".
- `OBJ:GEOMETRY:GEO-X-15`: an open item of object-geometry; state: PROSE ONLY. GEO-X-15. The turn and the trip, in general. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 383)
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `OBJ:GRANULARITY:GRN-70`: an open item of object-granularity; state: MISSING. GRN-70. The receiver readings. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 210)
- `OBJ:GRANULARITY:K-E.1`: an open item of object-granularity; state: NOT FIXED. K-E.1 / the receiver closing (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 424) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 424: "NOT FIXED".
- `OBJ:GRANULARITY:K-E.2`: an open item of object-granularity; state: NOT FIXED. K-E.2 / the admission G_E (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 425) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 425: "NOT FIXED".
- `OBJ:GRANULARITY:K-E.5`: an open item of object-granularity; state: NOT FIXED. K-E.5 / c_E/R_E (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 428) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 428: "NOT FIXED".
- *Set aside by its SPEC* (`TR\docs\space-charge-coupling\SPEC.md`, line 89, d1): `OBJ:COLLAPSE:E-5` (state: NOT FIXED), "the Collapse's workings: the receiver-initiated event (COL E-5) and the event map; the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." (registry 2.1);"; not a blocker.
- *Set aside by its SPEC* (`TR\docs\space-charge-coupling\SPEC.md`, line 89, d4): `OBJ:GEOMETRY:X-c` (state: NOT FIXED), "the basis of the seven spaces (GEO X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set"."; not a blocker.
- *Its SPEC's list (b) decides its waits* (`TR\docs\space-charge-coupling\SPEC.md`, line 87: declares 0; waits on no question). The join's waits of 4 December it supersedes: "A4 and A3 (A)"; "the gate audit (D)".

### `attr-exclusion`

- **Blocked through:** `attr-standing-waves` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-35`: an open item of object-collapse; state: NOT FIXED. COL-35. The colour row. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 183)
- `OBJ:COLLAPSE:COL-37`: an open item of object-collapse; state: NOT FIXED. COL-37. The inertia row and one clock. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 207)
- `OBJ:GRANULARITY:GRN-9`: an open item of object-granularity; state: PROSE ONLY. GRN-9. "Admissible". (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 234)

### `attr-handedness`

- **Blocked through:** `attr-standing-waves`, `space-flavour` (each is BLOCKED; see its own list).
- `OBJ:GEOMETRY:GEO-0`: an open item of object-geometry; state: to define, PROSE ONLY. GEO-0, the Geometry as one object: (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 59)

### `attr-mixing`

- **Blocked through:** `attr-standing-waves`, `space-flavour`, `pattern-flavour` (each is BLOCKED; see its own list).

### `collapse-fusion`

- **Blocked through:** `object-collapse`, `collapse-decay` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-10`: an open item of object-collapse; state: to define, MISSING. COL-10. The moment shared by separated bodies. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 123)
- `OBJ:COLLAPSE:COL-13`: an open item of object-collapse; state: PROSE ONLY. COL-13. It acts on everything (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 93)
- `OBJ:COLLAPSE:COL-17`: an open item of object-collapse; state: to define, PROSE ONLY. COL-17. Motion carried to the next frame (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 95)
- `OBJ:COLLAPSE:M-12`: an open item of object-collapse; state: NOT FIXED. M-12 / What the collapse at T sets at frame t + 1 (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 315) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 315: "NOT FIXED".
- `OBJ:COLLAPSE:TM-3`: an open item of object-collapse; state: NOT FIXED. TM-3 / Whose time T is across separated bodies (convention) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 329) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 329: "NOT FIXED".
- `OBJ:COLLAPSE:X-12`: an open item of object-collapse; state: NOT FIXED. X-12 / The scope of a face: one space or the whole closed system (choice) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 479) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 479: "NOT FIXED".
- `OBJ:COLLAPSE:X-14`: an open item of object-collapse; state: NOT FIXED. X-14 / The outcome's form (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 481) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 481: "NOT FIXED (ALARM 2)".
- `OBJ:COLLAPSE:X-21`: an open item of object-collapse; state: NOT FIXED. X-21 / One parent to separating daughters, the one-to-two map (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 488) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 488: "NOT FIXED".
- `OBJ:COLLAPSE:X-23`: an open item of object-collapse; state: NOT FIXED. X-23 / C2's dependence: a collapse changes the odds of every wave it overlaps (relation) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 490) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 490: "NOT FIXED".
- `OBJ:GEOMETRY:D-13`: an open item of object-geometry; state: to define, PROSE ONLY. D-13. Overlap and force. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 698)
- `OBJ:GRANULARITY:GRN-OPT`: an open item of object-granularity; state: to define, NOT FIXED. GRN-OPT. What an option is; the options passed to the collapse; the filter passes. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 240)
- `OBJ:GRANULARITY:K-X.15`: an open item of object-granularity; state: NOT FIXED. K-X.15 / the tie from passes and Decay.Granularity.values to 𝒜_a (function) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 455) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 455: "NOT FIXED".

### `units-distance-velocity`

- **Blocked through:** `object-granularity`, `lib-anchors` (each is BLOCKED; see its own list).
- `OBJ:GEOMETRY:M3-e`: an open item of object-geometry; state: NOT FIXED. M3-e / length unit (convention or number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 439) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 439: "NOT FIXED".
- `OBJ:GRANULARITY:K-X.13`: an open item of object-granularity; state: NOT FIXED. K-X.13 / a finite admitted census, or a top frequency ω_max (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 453) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 453: "NOT FIXED".

### `cosmology-list`

- **Blocked through:** `object-granularity`, `unify-gravity` (each is BLOCKED; see its own list).
- `OBJ:GRANULARITY:K-X.13`: an open item of object-granularity; state: NOT FIXED. K-X.13 / a finite admitted census, or a top frequency ω_max (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 453) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 453: "NOT FIXED".
- `GAP-KEY:cosmology-list:b1`: a list (b) question, not answered on file; state: not vetted. T_H. Not yet understood: a definition of T_H that does not wait on the observable region and is one own reading for every observer (COLLAPSE-DOMAIN ST (`TR\docs\cosmology-list\SPEC.md`, line 110)
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- *Its SPEC's list (b) decides its waits* (`TR\docs\cosmology-list\SPEC.md`, line 110: declares 2; waits on b1, b2 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32))). The join's waits of 4 December it supersedes: "F3 (the list, and msg_332's verdict)"; "A1 (where Documents 10 and 11 go)"; "the causal-boundary alarm (FOR_CHRIS Part 3 item 2) for 54 and 55".

### `collapse-velocity`

- **Blocked through:** `object-collapse`, `units-distance-velocity` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-10`: an open item of object-collapse; state: to define, MISSING. COL-10. The moment shared by separated bodies. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 123)
- `OBJ:COLLAPSE:COL-17`: an open item of object-collapse; state: to define, PROSE ONLY. COL-17. Motion carried to the next frame (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 95)
- `OBJ:COLLAPSE:COL-3`: an open item of object-collapse; state: PROSE ONLY. COL-3. Its domain: "on particle in the causual boundary (past, present and future)" (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 239)
- `OBJ:COLLAPSE:M-12`: an open item of object-collapse; state: NOT FIXED. M-12 / What the collapse at T sets at frame t + 1 (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 315) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 315: "NOT FIXED".
- `OBJ:COLLAPSE:M-5`: an open item of object-collapse; state: held by OBJ:GRANULARITY:GRN-OPT: to define, NOT FIXED. M-5 / What an option is: a label or a place, a cell of RC-1 (choice) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 308) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 308: "held by GRN-OPT, OBJECT_GRANULARITY_v0.1.md (a pointer; not counted here)".
- `OBJ:COLLAPSE:M-6`: an open item of object-collapse; state: NOT FIXED. M-6 / The step from the offset to an acceleration (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 309) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 309: "NOT FIXED".
- `OBJ:COLLAPSE:TM-3`: an open item of object-collapse; state: NOT FIXED. TM-3 / Whose time T is across separated bodies (convention) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 329) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 329: "NOT FIXED".
- `OBJ:GRANULARITY:GRN-OPT`: an open item of object-granularity; state: to define, NOT FIXED. GRN-OPT. What an option is; the options passed to the collapse; the filter passes. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 240)
- `OBJ:GRANULARITY:M-5`: an open item of object-granularity; state: NOT FIXED. M-5 / What an option is: a label or a place, a cell of RC-1 (choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 248) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 248: "NOT FIXED".

### `geometry-baryon-constraints`

- **Blocked through:** `attr-standing-waves` (each is BLOCKED; see its own list).
- `OBJ:GEOMETRY:GEO-C-5`: an open item of object-geometry; state: MISSING. GEO-C-5. Clock. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 239)
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `GAP-KEY:Q04:B9`: a list (b) question, not answered on file; state: open: with the author. B9. The older pages and the second paper. When the four documents of Part IV exist, do the Bridge pages of 27 November become short "moved" pages, as  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 81)

### `unify-electrostatics`

- **Blocked through:** `force-gravity-overlap`, `force-electrostatic-overlap` (each is BLOCKED; see its own list).
- `GAP-KEY:Q04:B11`: a list (b) question, not answered on file; state: open: with the author. B11. Does the electrostatics document include magnetism and light? Your answer of 30 November ("Q1:B") set that for the Lean document; the index's tit (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 85)
- `GAP-KEY:Q04:A4`: a list (b) question, not answered on file; state: open: with the author. A4. Is the wave's motion in M3,1 between collapses to be derived, or anchored on observations? (Part II, item 2; Part IV, item 19.) The derivation of  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 22)
- *Its SPEC's list (b) decides its waits* (`TR\docs\unify-electrostatics\SPEC.md`, line 410: declares 2; waits on b1 (= 04 B11 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 85)), b2 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22))). The join's waits of 4 December it supersedes: "E3 (does it include magnetism and light)".

### `pattern-colour`

- **Blocked through:** `attr-standing-waves`, `space-colour` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:C-1`: an open item of object-collapse; state: NOT FIXED. C-1 / The reading the collapse keeps (choice) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 386) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 386: "NOT FIXED".
- `OBJ:GEOMETRY:GEO-C-5`: an open item of object-geometry; state: MISSING. GEO-C-5. Clock. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 239)
- `OBJ:GEOMETRY:GEO-X-15`: an open item of object-geometry; state: PROSE ONLY. GEO-X-15. The turn and the trip, in general. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 383)
- `OBJ:GRANULARITY:K-C.1`: an open item of object-granularity; state: NOT FIXED. K-C.1 / the comparison cycle (choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 352) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 352: "NOT FIXED".
- `OBJ:GRANULARITY:K-C.7`: an open item of object-granularity; state: NOT FIXED. K-C.7 / ν_C = v_C/a_C (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 358) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 358: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\pattern-colour\SPEC.md`, line 78: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the gate audit of the ParticlePatterns and Patterns Lean (D)"; "the space intros (A3, A4) for the shared updates (A)".

### `particle-z`

- **Blocked through:** `attr-antiparticle`, `collapse-decay`, `pattern-colour`, `pattern-flavour`, `particle-w` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:Q-5`: an open item of object-collapse; state: NOT FIXED. Q-5 / The signed readout of real daughters (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 354) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 354: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-z\SPEC.md`, line 65: declares 0; waits on no question). The join's waits of 4 December it supersedes: "A6 (the particle hold)"; "a construction of its own, in Lean (none exists)".

### `unify-weak`

- **Blocked through:** `wf-born-rule`, `geometry-where-when-what`, `force-weak-overlap`, `force-strong-overlap`, `space-spin`, `objects-framework`, `collapse-decay`, `particle-w`, `particle-z` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-22`: an open item of object-collapse; state: MISSING. COL-22. Decay: the collapse separating a particle's internal spaces (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 275)
- `OBJ:COLLAPSE:COL-36`: an open item of object-collapse; state: NOT FIXED. COL-36. The flavour row. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 195)
- `OBJ:GEOMETRY:D-13`: an open item of object-geometry; state: to define, PROSE ONLY. D-13. Overlap and force. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 698)
- `GAP-KEY:Q04:A1`: a list (b) question, not answered on file; state: open: with the author. A1. Which phenomenon is "the weak nuclear force" in the index? (Part II, item 6; Part V, item 25.) On file, you wrote: "For the weak nuclear force, th (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 11)
- *Its SPEC's list (b) decides its waits* (`TR\docs\unify-weak\SPEC.md`, line 163: declares 1; waits on b1 (= 04 A1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 11))). The join's waits of 4 December it supersedes: "E1 (which phenomenon)".

### `quark-down`

- `OBJ:GRANULARITY:GRN-46`: an open item of object-granularity; state: to define, PROSE ONLY. GRN-46. Spin in sixths (central principle G1, level 2). (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 166)
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- `GAP-KEY:Q04:A5`: a list (b) question, not answered on file; state: open: with the author. A5. The spin sixths. (Part III, item 10; Part VII, the pattern in the spin space.) Is the 1/6 (a) each quark's own turn-phase, with the phases multipl (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 26)
- *Its SPEC's list (b) decides its waits* (`TR\docs\quark-down\SPEC.md`, line 68: declares 2; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)), A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26))). The join's waits of 4 December it supersedes: "the gate audit of the Quarks Lean (D)"; "A6, the particle hold (A); E reads the later words as acting on particles".

### `quark-strange`

- `OBJ:GEOMETRY:M3-e`: an open item of object-geometry; state: NOT FIXED. M3-e / length unit (convention or number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 439) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 439: "NOT FIXED".
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- `GAP-KEY:Q04:A5`: a list (b) question, not answered on file; state: open: with the author. A5. The spin sixths. (Part III, item 10; Part VII, the pattern in the spin space.) Is the 1/6 (a) each quark's own turn-phase, with the phases multipl (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 26)
- *Its SPEC's list (b) decides its waits* (`TR\docs\quark-strange\SPEC.md`, line 63: declares 2; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)), A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26))). The join's waits of 4 December it supersedes: "the gate audit of the Quarks Lean (D)"; "A6, the particle hold (A); E reads the later words as acting on particles".

### `quark-charm`

- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- `GAP-KEY:Q04:A5`: a list (b) question, not answered on file; state: open: with the author. A5. The spin sixths. (Part III, item 10; Part VII, the pattern in the spin space.) Is the 1/6 (a) each quark's own turn-phase, with the phases multipl (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 26)
- *Its SPEC's list (b) decides its waits* (`TR\docs\quark-charm\SPEC.md`, line 72: declares 2; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)), A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26))). The join's waits of 4 December it supersedes: "the gate audit of the Quarks Lean (D)"; "A6, the particle hold (A); E reads the later words as acting on particles".

### `quark-bottom`

- `OBJ:GRANULARITY:GRN-46`: an open item of object-granularity; state: to define, PROSE ONLY. GRN-46. Spin in sixths (central principle G1, level 2). (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 166)
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- `GAP-KEY:Q04:A5`: a list (b) question, not answered on file; state: open: with the author. A5. The spin sixths. (Part III, item 10; Part VII, the pattern in the spin space.) Is the 1/6 (a) each quark's own turn-phase, with the phases multipl (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 26)
- *Its SPEC's list (b) decides its waits* (`TR\docs\quark-bottom\SPEC.md`, line 63: declares 2; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)), A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26))). The join's waits of 4 December it supersedes: "the gate audit of the Quarks Lean (D)"; "A6, the particle hold (A); E reads the later words as acting on particles".

### `quark-top`

- `OBJ:GEOMETRY:M3-e`: an open item of object-geometry; state: NOT FIXED. M3-e / length unit (convention or number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 439) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 439: "NOT FIXED".
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- `GAP-KEY:Q04:A5`: a list (b) question, not answered on file; state: open: with the author. A5. The spin sixths. (Part III, item 10; Part VII, the pattern in the spin space.) Is the 1/6 (a) each quark's own turn-phase, with the phases multipl (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 26)
- *Its SPEC's list (b) decides its waits* (`TR\docs\quark-top\SPEC.md`, line 70: declares 2; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)), A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26))). The join's waits of 4 December it supersedes: "the gate audit of the Quarks Lean (D)"; "A6, the particle hold (A); E reads the later words as acting on particles".

### `pattern-charge`

- **Blocked through:** `space-charge` (each is BLOCKED; see its own list).
- *Its SPEC's list (b) decides its waits* (`TR\docs\pattern-charge\SPEC.md`, line 72: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the gate audit of the ParticlePatterns and Patterns Lean (D)"; "the space intros (A3, A4) for the shared updates (A)".

### `pattern-inertia`

- **Blocked through:** `space-inertia`, `particle-w` (each is BLOCKED; see its own list).
- `OBJ:GEOMETRY:I-a`: an open item of object-geometry; state: NOT FIXED. I-a / a_I, radius (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 559) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 559: "NOT FIXED".
- `OBJ:GEOMETRY:I-c`: an open item of object-geometry; state: NOT FIXED. I-c / κ_I, energy·time² (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 561) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 561: "NOT FIXED".
- `OBJ:GEOMETRY:X-l`: an open item of object-geometry; state: NOT FIXED. X-l / SPEED-C, v_a = C for an internal speed (relation) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 628) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 628: "NOT FIXED".
- `OBJ:GRANULARITY:GRN-60`: an open item of object-granularity; state: MISSING. GRN-60. The inertia readings and its two cycles. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 194)
- `OBJ:GRANULARITY:K-1.3`: an open item of object-granularity; state: NOT FIXED. K-1.3 / the same on the other six spaces (function) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 288) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 288: "NOT FIXED".
- `OBJ:GRANULARITY:K-I.1`: an open item of object-granularity; state: NOT FIXED. K-I.1 / the comparison cycle: common phase or common time (choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 388) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 388: "NOT FIXED".
- `OBJ:GRANULARITY:K-I.3`: an open item of object-granularity; state: NOT FIXED. K-I.3 / the admission G_I (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 390) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 390: "NOT FIXED".
- `OBJ:GRANULARITY:K-I.6`: an open item of object-granularity; state: NOT FIXED. K-I.6 / ν_I = v_I/a_I (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 393) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 393: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\pattern-inertia\SPEC.md`, line 76: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the gate audit of the ParticlePatterns and Patterns Lean (D)"; "the space intros (A3, A4) for the shared updates (A)".

### `pattern-gravitational-coupling`

- **Blocked through:** `force-gravity-overlap`, `pattern-overview` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-38`: an open item of object-collapse; state: NOT FIXED. COL-38. The gravitational-coupling row. (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 217)
- `OBJ:GEOMETRY:G-a`: an open item of object-geometry; state: NOT FIXED. G-a / a_G, radius (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 578) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 578: "NOT FIXED".
- `OBJ:GEOMETRY:G-d`: an open item of object-geometry; state: NOT FIXED. G-d / λ_G, time² (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 581) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 581: "NOT FIXED".
- `OBJ:GRANULARITY:GRN-65`: an open item of object-granularity; state: MISSING. GRN-65. The receiver readings. (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 202)
- `OBJ:GRANULARITY:K-E.1`: an open item of object-granularity; state: NOT FIXED. K-E.1 / the receiver closing (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 424) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 424: "NOT FIXED".
- `OBJ:GRANULARITY:K-G.1`: an open item of object-granularity; state: NOT FIXED. K-G.1 / the receiver closing (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 406) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 406: "NOT FIXED".
- `OBJ:GRANULARITY:K-G.2`: an open item of object-granularity; state: NOT FIXED. K-G.2 / the admission G_G (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 407) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 407: "NOT FIXED".
- `OBJ:GRANULARITY:K-G.5`: an open item of object-granularity; state: NOT FIXED. K-G.5 / λ_G (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 410) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 410: "NOT FIXED".
- `OBJ:GRANULARITY:K-G.6`: an open item of object-granularity; state: NOT FIXED. K-G.6 / v_G/a_G (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 411) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 411: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\pattern-gravitational-coupling\SPEC.md`, line 69: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the gate audit of the ParticlePatterns and Patterns Lean (D)"; "the space intros (A3, A4) for the shared updates (A)".

### `pattern-charge-coupling`

- **Blocked through:** `geometry-where-when-what`, `pattern-overview`, `pattern-charge` (each is BLOCKED; see its own list).
- `OBJ:GEOMETRY:E-a`: an open item of object-geometry; state: NOT FIXED. E-a / R_E, radius (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 597) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 597: "NOT FIXED".
- `OBJ:GEOMETRY:E-b`: an open item of object-geometry; state: NOT FIXED. E-b / c_E, speed (number) (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 598) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md`, line 598: "NOT FIXED".
- `OBJ:GRANULARITY:K-E.1`: an open item of object-granularity; state: NOT FIXED. K-E.1 / the receiver closing (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 424) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 424: "NOT FIXED".
- `OBJ:GRANULARITY:K-E.2`: an open item of object-granularity; state: NOT FIXED. K-E.2 / the admission G_E (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 425) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 425: "NOT FIXED".
- `OBJ:GRANULARITY:K-E.5`: an open item of object-granularity; state: NOT FIXED. K-E.5 / c_E/R_E (number) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 428) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 428: "NOT FIXED".
- `OBJ:GRANULARITY:K-G.1`: an open item of object-granularity; state: NOT FIXED. K-G.1 / the receiver closing (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 406) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 406: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\pattern-charge-coupling\SPEC.md`, line 75: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the gate audit of the ParticlePatterns and Patterns Lean (D)"; "the space intros (A3, A4) for the shared updates (A)".

### `particle-photon`

- **Blocked through:** `object-granularity`, `object-collapse` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:COL-21`: an open item of object-collapse; state: MISSING. COL-21. Observation: a collapse made definite by an overlap (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 273)
- `OBJ:COLLAPSE:M-10`: an open item of object-collapse; state: NOT FIXED. M-10 / The zero pairing ⟨φ_μ, φ_λ⟩ = 0 of the photon's distinguished outcomes (a needed zero) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 313) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 313: "NOT FIXED".
- `OBJ:COLLAPSE:X-24`: an open item of object-collapse; state: NOT FIXED. X-24 / The optical event (function) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 491) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 491: "NOT FIXED".
- `GAP-KEY:Q04:A4`: a list (b) question, not answered on file; state: open: with the author. A4. Is the wave's motion in M3,1 between collapses to be derived, or anchored on observations? (Part II, item 2; Part IV, item 19.) The derivation of  (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 22)
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-photon\SPEC.md`, line 71: declares 1; waits on A4 (04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22))). The join's waits of 4 December it supersedes: "A6 (the particle hold)"; "a construction of its own, in Lean (none exists)".

### `particle-muon`

- **Blocked through:** `collapse-decay`, `pattern-charge`, `pattern-flavour`, `particle-electron` (each is BLOCKED; see its own list).
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-muon\SPEC.md`, line 72: declares 1; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32))). The join's waits of 4 December it supersedes: "A6 (the particle hold)"; "a construction of its own, in Lean (none exists)".

### `particle-muon-neutrino`

- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-muon-neutrino\SPEC.md`, line 54: declares 1; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32))). The join's waits of 4 December it supersedes: "A6 (the particle hold)"; "a construction of its own, in Lean (none exists)".

### `particle-tau`

- **Blocked through:** `collapse-decay`, `pattern-charge`, `pattern-flavour`, `particle-electron`, `particle-muon-neutrino` (each is BLOCKED; see its own list).
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-tau\SPEC.md`, line 77: declares 1; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32))). The join's waits of 4 December it supersedes: "A6 (the particle hold)"; "a construction of its own, in Lean (none exists)".

### `particle-electron-neutrino`

- **Blocked through:** `space-flavour`, `attr-handedness`, `collapse-decay`, `pattern-flavour`, `particle-electron` (each is BLOCKED; see its own list).
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-electron-neutrino\SPEC.md`, line 74: declares 1; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32))). The join's waits of 4 December it supersedes: "A6 (the particle hold)"; "a construction of its own, in Lean (none exists)".

### `particle-tau-neutrino`

- **Blocked through:** `particle-tau` (each is BLOCKED; see its own list).
- `GAP-KEY:Q04:A7`: a list (b) question, not answered on file; state: open: with the author. A7. "What small is." (Every length in Parts VI to VIII.) The registry entry for what small is has no vibration registered. Name one now, or keep every (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 32)
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-tau-neutrino\SPEC.md`, line 54: declares 1; waits on A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32))). The join's waits of 4 December it supersedes: "A6 (the particle hold)"; "a construction of its own, in Lean (none exists)".

### `particle-gluon`

- **Blocked through:** `space-colour`, `attr-amount-of-energy`, `unify-strong`, `pattern-gravitational-coupling`, `particle-electron` (each is BLOCKED; see its own list).
- `OBJ:COLLAPSE:C-1`: an open item of object-collapse; state: NOT FIXED. C-1 / The reading the collapse keeps (choice) (`TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 386) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md`, line 386: "NOT FIXED".
- `OBJ:GRANULARITY:K-C.1`: an open item of object-granularity; state: NOT FIXED. K-C.1 / the comparison cycle (choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 352) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 352: "NOT FIXED".
- `GAP-KEY:Q04:A2`: a list (b) question, not answered on file; state: open: with the author. A2. Is there a distance between the quarks inside one particle? (Part II, items 5 and 7; Part V, item 24.) On file: one of your messages puts every pa (`TR\plan\04_QUESTIONS_FOR_CHRIS.md`, line 15)
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-gluon\SPEC.md`, line 69: declares 1; waits on A2 (04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15))). The join's waits of 4 December it supersedes: "A6 (the particle hold)"; "a construction of its own, in Lean (none exists)".

### `particle-higgs`

- **Blocked through:** `space-spin`, `space-inertia`, `particle-photon` (each is BLOCKED; see its own list).
- `OBJ:GEOMETRY:GEO-X-17`: an open item of object-geometry; state: to define, MISSING, not defined. GEO-X-17. The pairing between two spaces (an angle, a tilt). (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 387)
- `OBJ:GRANULARITY:K-G.1`: an open item of object-granularity; state: NOT FIXED. K-G.1 / the receiver closing (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 406) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 406: "NOT FIXED".
- `OBJ:GRANULARITY:K-I.1`: an open item of object-granularity; state: NOT FIXED. K-I.1 / the comparison cycle: common phase or common time (choice) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 388) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 388: "NOT FIXED".
- `OBJ:GRANULARITY:K-I.3`: an open item of object-granularity; state: NOT FIXED. K-I.3 / the admission G_I (law) (`TR\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`, line 390) Its status line, `ROOT-L\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md`, line 390: "NOT FIXED".
- *Its SPEC's list (b) decides its waits* (`TR\docs\particle-higgs\SPEC.md`, line 74: declares 0; waits on no question). The join's waits of 4 December it supersedes: "A6 (the particle hold)"; "a construction of its own, in Lean (none exists)".

### `bsm-pattern`

- **Blocked through:** `quark-attributes`, `pattern-overview` (each is BLOCKED; see its own list).
- *Its SPEC's list (b) decides its waits* (`TR\docs\bsm-pattern\SPEC.md`, line 87: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the gate audit of the census Lean (D)"; "the pattern documents (F)"; "E4 for whether hadrons sit here".

### `bsm-new-particles`

- **Blocked through:** `quark-attributes`, `space-charge`, `pattern-overview`, `bsm-pattern` (each is BLOCKED; see its own list).
- `OBJ:GEOMETRY:GEO-X-8`: an open item of object-geometry; state: MISSING. GEO-X-8. Stable. (`TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, line 369)
- *Its SPEC's list (b) decides its waits* (`TR\docs\bsm-new-particles\SPEC.md`, line 84: declares 0; waits on no question). The join's waits of 4 December it supersedes: "F4 (a candidate from the 26D construction)"; "the gate audit (D)".

### `lib-functions`

- **Blocked through:** `force-gravity-overlap` (each is BLOCKED; see its own list).
- *Its SPEC's list (b) decides its waits* (`TR\docs\lib-functions\SPEC.md`, line 105: declares 0; waits on no question). The join's waits of 4 December it supersedes: "D-H1 (one library or two)".
- *A wait of the plan met on file:* "LEAN-W3's hand-back (for the new general files)" (GR\reviews\LEAN-W3_HANDBACK.md (04 December 2026, 12:16 Pacific Standard Time)).

### `lib-physics-proofs`

- **Blocked through:** `lib-lean` (each is BLOCKED; see its own list).
- *A wait of the plan met on file:* "LEAN-W3's hand-back and REV-14 for the new files" (GR\reviews\LEAN-W3_HANDBACK.md (04 December 2026, 12:16 Pacific Standard Time); GR\reviews\REV-14.md (04 December 2026, 10:48 Pacific Standard Time)).

## Every READY entry

- `hk-setup` (n = 1; plan: can start = yes)
  - *Its SPEC's list (b) decides its waits* (`TR\docs\hk-setup\SPEC.md`, line 63: declares 0; waits on no question). The join's waits of 4 December it supersedes: "one paragraph (the one pipeline) waits on C1".
- `hk-testing` (n = 2; plan: can start = yes)
  - *Its SPEC's list (b) decides its waits* (`TR\docs\hk-testing\SPEC.md`, line 65: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the record of the AI rounds waits on C3 and C4".
- `hk-gaps` (n = 3; plan: can start = no)
  - *Its SPEC's list (b) decides its waits* (`TR\docs\hk-gaps\SPEC.md`, line 99: declares 0; waits on no question). The join's waits of 4 December it supersedes: "every other document (the author's word, msg_1326); the gap register by program can be built now as method work (C)".
- `gr-benchmark` (n = 4; plan: can start = yes)
  - *Its SPEC's list (b) decides its waits* (`TR\docs\gr-benchmark\SPEC.md`, line 61: declares 0; waits on no question). The join's waits of 4 December it supersedes: "nothing for the index; Document 9 (RoundStar instance) runs in the v2.24.0 run".
- `gr-definition` (n = 5; plan: can start = yes)
  - *Its SPEC's list (b) decides its waits* (`TR\docs\gr-definition\SPEC.md`, line 74: declares 0; waits on no question). The join's waits of 4 December it supersedes: "published; remaining work runs in the v2.24.0 run: Document 5, Stage 6 moved pages, Stage 7 main-page freeze, LEAN-W3 item 4 (LO-16, LO-17); the removal of non-general Lean waits on D-H2".
- `gr-field-equations` (n = 36; plan: can start = yes)
  - *Its SPEC's list (b) decides its waits* (`TR\docs\gr-field-equations\SPEC.md`, line 69: declares 0; waits on no question). The join's waits of 4 December it supersedes: "published; remaining work runs in the v2.24.0 run (Document 5 for A3.4; LO-13 to LO-17); the NU-1 / msg_1228 alarm is with the author".
- `gr-compared-einsteins-definition` (n = 37; plan: can start = in part)
  - *Its SPEC's list (b) decides its waits* (`TR\docs\gr-compared-einsteins-definition\SPEC.md`, line 63: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the v2.24.0 run: instance build, leanchecker, check_instances.py, review, one edit round, release".
- `gr-compared-our-definition` (n = 38; plan: can start = in part)
  - *Its SPEC's list (b) decides its waits* (`TR\docs\gr-compared-our-definition\SPEC.md`, line 51: declares 0; waits on no question). The join's waits of 4 December it supersedes: "the v2.24.0 run: instance build, leanchecker, check_instances.py, review, one edit round, release".
- `gr-doc11-beyond` (n = 43; plan: can start = None)
- `gr-doc12-real-systems` (n = 44; plan: can start = None)
- `lib-prompts` (n = 90; plan: can start = in part)
  - *Its SPEC's list (b) decides its waits* (`TR\docs\lib-prompts\SPEC.md`, line 57: declares 0; waits on no question). The join's waits of 4 December it supersedes: "C5 (what to publish and in what form)".
