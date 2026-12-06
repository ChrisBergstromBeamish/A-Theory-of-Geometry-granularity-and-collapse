# BUILD-pattern-charge-coupling · hand-back (wave 6, Part VII)

**State: DONE, first pass.** Sunday 6 December 2026, 13:27 to 13:57 PST (times by `date`; the 2026 Laptop). Brief: `specs\BUILD_WAVE_1_MESSAGE.md` whole with `specs\BUILD_COMMON_v2.md`. GR_PROMPT.md read (section 4: the page uses A3.1 and A3.4, and touches general relativity's premises only in the block on established physics, E2 and E3). THEORY_COMMON read; PROOF_GATE read whole; THEORY_STEP_BRIEFS T7 and its two standing additions; SERIES_WAVE_1's standing additions (no sub-agents: none spawned); the article template; BUILD-DOC11. Written, all in `docs\pattern-charge-coupling\`: the page `pattern-charge-coupling.html` (210 536 bytes, sha256 4724abd6ffe43b2c…); `parts\` (p00 to p12, four drawn SVG figures); `tools\` (carry.py, make_figs.py, build.py, check.py, render.py, pagetext.py, readme.txt); `OPEN_PROOFS.json` (17 rows); `OBJECT_PROPERTIES.json` (19 rows); this file and `reviews\BUILD-pattern-charge-coupling_work\` (CHECKS_*.txt, CHECKS_L.md, renders). **No proof of any kind written** (msg_1449). No SPEC, derivation, other document, FROZEN file, Lean root, HANDOFF or FOR_CHRIS edited; no `lake`; nothing in `patterns`, `patterns_codex` or `gemini` written; no push. NEXT (not mine): the wave pass (merge the two JSON files and the candidate insights); the review of this page (T8); the batch after every wave is built.

## 1. The title, and why it is that strong

*The Pattern in the Charge-Coupling Space (K_E): No Row of the Particle Census Has a Reading on K_E (All 1,196 Rows, Every Edition: No Admission, No Alarm); on the Selected Receiver Form Each Row's Predicted Reading Is the Whole Force Interval [−|B|η, |B|η] at a Nonzero Listed Charge and Exactly Zero at a Zero One; for Every Interaction of the Family, Zero Charge Meets No Response to Any Setting and No Interaction Moves a Centre, So the Space Alone Carries Neither the Neutron's Measured Polarizability Nor the Bending of Charged Tracks; the Listing Fixes No Constant of K_E*

- "No Row … Has a Reading … No Admission, No Alarm": C1 `unrouted_no_reading` at σ = receiver (proved in scratch at `pattern-colour`, checked) on the routing (DEFINITION on the OBSERVED inventory); the 1,196 certificates and `counts_receiver` = (0, 0, 1196) of editions 1 to 3 (PROVED, patterns root).
- "on the Selected Receiver Form … Whole Force Interval … Exactly Zero at a Zero One": `receiver_image` on `receiver_force_image` (PROVED) at B = g q_r q_s λ C, EQP4 UNTRACED; the 567 · 628 · 1 split read from the census by program.
- "for Every Interaction of the Family, Zero Charge Meets No Response to Any Setting and No Interaction Moves a Centre": e1 (iv), (v) (`uniform_turning_receiver_readings`, proved in scratch, checked, not frozen; held by `space-charge-coupling`); on the selected member `neutral_controller_zero` and `receiver_centre_fixed_controls` (PROVED). **Stronger than the SPEC's working title**, which had the selected Form only: e1's draft and check came after the SPEC (as `space-charge-coupling`'s page already carries it); the status is said at every use.
- "Carries Neither the Neutron's … Nor the Bending of Charged Tracks": the two zeros against α_n (S017EPL, evaluated, IMPORT) and OC-32, the identifications UNTRACED and made by no document. The SPEC's title had the polarizability only; the tracks are its own point 2.8, now in the title.
- "the Listing Fixes No Constant": `Pilot.Unfixed.Constants` (PROVED, `space-charge-coupling`'s), `ec_design_rank`'s 0 × 5 part.

## 2. Each claim with its carriers (the claim box's eleven items; 2.k and 3.k are one point)

| Item | Carrier(s) | Status |
|---|---|---|
| 1 (3.1, 3.3) routing; NO-READING, no alarm; P_z = ∅ | `CensusRow.readings`; C1 `unrouted_no_reading_of_empty`, `unrouted_no_reading`, `receiver_no_reading`; `Certifies`, `Alarm`, `alarm_iff`; `rNNNN_receiver`, `counts_receiver` ×3, `population_size` | DEFINITION; scratch, checked (AGREE; AGREE AFTER CORRECTION D1); PROVED |
| 2 (3.2) the test | `receiver_image`, `receiver_force_image` | PROVED |
| 3 (3.4) per-row predictions; 567 · 628 · 1 | 3.2 at B = g q_r q_s λ C; `ec_zero_coupling`; e1 (iv); census ed. 5 (and ed. 3, identical charge column) by program | PROVED on EQP4 (UNTRACED); OBSERVED/IMPORT labels |
| 4 (3.5) equal charge, every response; one coefficient at matched controls | `ec_three_phases`, `ec_force_derivative`; e1 (vi); S016CMR, S004MEC as constraints | PROVED; scratch; IMPORT |
| 5 (3.6) each external reading its own comparison | the published register (Appendix E), its A table; OC-8, OC-30, OC-32; AN-6; α⁻¹ as `unify-electrostatics` reads it | OBSERVED through IMPORT reductions |
| 6 (3.7) zero charge, no setting response; α_n | e1 (iv); `neutral_controller_zero`; card c1 (ONE-LINE, not written); `stationary_receiver`; S017EPL (0.00118 ± 0.00011 fm³ in the frozen extract) | scratch; PROVED; to come; IMPORT |
| 7 (3.8) no centre derivative; OC-32; the five routes | `receiver_centre_fixed_controls`; e1 (v); F-2 (frozen); DERIVE-OVERLAP OV-6, OV-7 (checked and fixed) | PROVED; scratch; DERIVED |
| 8 (3.9) candidates; zero-overlap harmonics; spectator A_E = 1; search reach | `Candidate`, `profile_overlap`, `profiles_orthogonal`; e2 (to come); COL-39 (E-2 FIXED) | definition; PROVED; owed; DEFINED on UNTRACED Form |
| 9 (3.10) total charge only; shares | e1 (vi), (vii); `quark-up` 3.7 | scratch |
| 10 (3.11) no constant fixed; s = ħ | `Pilot.Unfixed.Constants.*`, `ec_design_rank`; AXW with AN-1 | PROVED; AXIOM + OBSERVED |
| 11 (3.12) n1 to n5 | each with its holder and register row | owed |

**The spectator A_E = 1** (queued in FIRST_PASS_PAGE_FIXES for `space-charge-coupling`): read at its source line, `OBJECT_COLLAPSE_v0.1.md` COL-39 ("The uncoupled occupied receiver has A_E = 1 on both CE signs"; State DEFINED; the constant E-2 FIXED; label EQP1 to EQP6 UNTRACED) and carried here in 3.9 at that strength. The fix to the space's own page stays queued (I edit no other document).

## 3. Where the page says less than its carrier, or than the SPEC

None found. Every condition of each carrier stays in the sentence (the family's hypotheses, "the branch given as data", "proved in scratch, not frozen", EQP4 UNTRACED). Where the page says **more** than the SPEC, each at its carrier: the family clauses (e1, scratch) for 3.5, 3.7, 3.8, 3.10 (the SPEC had E.EXTRA.351 and 427 BLOCKED; e1 (vi), (vii) now carry them); the five electric routes in 3.8 (DERIVE-OVERLAP, after the SPEC); the spectator identity in 3.9 (the SPEC did not name it). Numbering: the SPEC's prose points 2.1 to 2.12 and its rows 3.1 to 3.10 are put in step (page 7.8 gives the map); no statement changed.

## 4. Owed items, each with its holder (all 17 rows in `OPEN_PROOFS.json`)

c1 (this document; ONE-LINE from e1 (iv)); C1's freeze and placement (`pattern-colour`); a1, the certificates' docstrings (the Lean writer, after C1); e1's T1/T2, freeze, placement (`space-charge-coupling`, R523); a4, the read-backs E.EXTRA.240 to 242, 372.cmp and the split (Codex-able, constraints); a8, the re-audit of `E_EXT_witness` and `row_join_goal_closed` and the gate review of `receiver_image` (R527); a6, physics derivations (R432); e2 (R524) and e3 (R525) at `space-charge-coupling`; n1 (R530) with DO-10 (R531); n2 (R045); n3 (R002 with R104, R107); n4 (R528 with R010); n5 (R529); the K_E reading kept in a collapse (R487, R105); "no existing particle has this reading" (R436 X-G).

## 5. Checks

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 2 public links landing on their declarations at gr-site-v2.26.0 (`complete_amount`, `delayed_law_breaks_energy`); 18 working-copy links (C1's draft, e1's draft) at their lines; 73 patterns-root citations at their lines in 15 files; 24 Appendix D statements equal to their files; no placeholder, no message number; ids unique, every in-page and local link resolves; E1 to E3 with their five parts; no FROZEN row of this document; every p3-k has a label or carrier; 4 figures with title and desc; 7 quotations of the author found word for word in his archives; **28 carried blocks word for word** against the published `Patterns.md` (every word outside mathematics, in order; no TeX left); the census numbers recomputed from editions 3 and 5 (1,196; 567 = 565 "0.0" + 2 "−0.0"; 628; 1, f₀(2330); charge column identical) and found in the claim box. Word check: 0 FAIL in our own sentences; 56 NOTE, every one inside a carried block, the listed table, code or Appendix D; 5 REPORT (one "may be" inside objection 13's quoted objection; four "AGREE" verdict words of the check named).
- `project\tools\check_words.py`: 29 hits, each read: all inside the carried blocks (L6, L12: "count") or the listed-sentence table of 7.6 (quoting L4, L5, L6); none in our own sentences (that tool does not know the carried-block class).
- `check_numbers.py`: APPROX 6 (5 inside carried blocks, L7; 1 the listed table's "no approximation is used"), CHOICE 12, VALUE 105, each read. CHOICE kept: the premise of E1 as QED holds it ("one coupling per charge", "one response per charge", IMPORT, the textbook case named); the mathematics' own "one coefficient per charge" (a single function of every charge); structure words ("one real value at each point", "one registered clock"); labels ("three objects", "one point", "three tables"); two inside carried text. Four were rephrased ("two places" → none; "a change at one charge" → "any charge … every other"; "two readings by two observers" → "readings by different observers"). VALUE: the register's values with their printed uncertainties, the census tallies, "q_r = 0" (the class of zero-charge rows), the set-aside pulse value named as set aside.
- `check_local_links.py`: 85 local, 2 web, 0 problems. `check_L.py`: 8 REGION, 1 FORMULA, all referenced; two were the published page's section label "L" (in carried text), now with a note beside them saying so and the no-difference sentence.
- Rendered in light and dark (headless Edge, 900 px, 13 blocks × 2 = 26 shots in `renders\`) and looked at: the top and claim box, E1 to E3 (dark), Figures 1 to 4 in both themes, 3.7 (dark), Appendix E (light). Fixed after looking: Figure 1's π/2 label lay on the curve and "ηz →" on its end (moved); "f_0(2330)", "α_n" printed with underscores in Figures 2 to 4 (now f₀, subscripts). The old-style numerals of the serif type make "S003" look like "Soo3" (the type, as on the sibling pages).

## 6. The audit of the page's own Lean (by reading; nothing built or edited)

| Verdict | Statements |
|---|---|
| ON CHAIN (2) | `receiver_image` (3.2, the census test); `Candidate` (definition, 3.9) |
| STEP (3) | `population_size` ×3 (used only by C1's instances) |
| DUPLICATE (2 kinds: 3,588 + 3) | the 3 × 1,196 `rNNNN_receiver` and the three `counts_receiver`: C1 `unrouted_no_reading` at σ = receiver carries each by substitution at greater strength (every row of every population; CHECK-DRAFT-PATTERN-MATH K4); keep as "Instance of" (a1) |
| SPECIFIC (2) | `ec_three_phases` (three chosen phases) → `receiver_force_image`; `Pilot.Closed.E_EXT_witness` → the preimage of each force value for every member (not stated); both as `space-charge-coupling`'s audit has them |
| UNUSED (7) | the published page's read-backs `charge_histograms`, `charges_known`, `fractional_and_whole`, `row_counts`, `row_25_is_Q123` (SPECIFIC by the number test; they stay with the published page; tallies are `pattern-charge`'s); `row_join_goal` (def) and `Pilot.Closed.row_join_goal_closed` (no claim of this page needs them; a8) |
| Cards | c1: ONE-LINE (e1 (iv) at Ω_E with a constant's derivative and arithmetic); c2: a citation of C1, not a card; E.EXTRA.372.cmp: a read-back (a4), ONE-LINE if ever written |

Numbers: 3,604 declarations by kind as above (ON CHAIN 2, STEP 3, DUPLICATE 3,591, SPECIFIC 2, UNUSED 7); cards: WRITE 0, ONE-LINE 1, citation 1.

## 7. Candidate insights

1. **e1's scratch draft already carries three of the SPEC's BLOCKED claims.** E.EXTRA.351 (one coefficient at matched controls) is e1 (vi), E.EXTRA.427 (modal additivity) is e1 (vii), and c1's core is e1 (iv). Status: DERIVED by reading the draft's statement (CHECK-DRAFT-GENERAL-BATCH-4). Once e1 is placed, this document needs no proof of its own (G8 N = 0 stands). Rows: c1, the e1 row (R523).
2. **Every unrouted space's census certificates are one statement.** 4 spaces × 3 editions × 1,196 `decide` certificates and 12 counts are instances of C1; the minimum-chain audit can mark them all "Instance of" at once (a1 for `pattern-colour`, `pattern-flavour`, `pattern-gravitational-coupling`, this page). Status: DERIVED (CHECK-DRAFT-PATTERN-MATH K4, S5). Rows: a1.
3. **A neutral whole's response (n4) and the force on a centre (n3) may wait on the same datum.** By e1 (vii), when every part of a whole meets the same Ω, U depends on the total charge only, so a whole of zero total charge has U = 0 and no response. A response at zero total needs Ω to differ between the parts; the only thing on file that differs between the parts of one whole is their place on M3,1, which is exactly the place-dependence (KE-PLACE, the pairing's law of change) the centre force waits on. Status: DERIVED in part (the "only if" by e1 (vii), scratch) + candidate (that place is the only difference). Rows: R528 with R104 (and R010).
4. **The forward map from an instrument to an internal reading looks like a property of the Collapse.** Every NO-READING space (here R-receiver, CC2) lacks the same thing: what a registration reads on an internal space. The author's words (28 November 2026, HINT): "A record isn't anything. It's just an observation that collapses the wave function". Status: candidate (a premise that seems to come from the Collapse; central insight 13's FORWARD group). Rows: R530 and its siblings on K_C, K_F, K_G.
5. **The two identifications that do not hold share one form**: an internal result read as a whole's observed response through a map no document makes. A statement that a whole's observables are read only through the Collapse's odds (the offset) or a forward map would frame both and the alarms of every pattern page. Status: candidate. Rows: n3, n4 (R002, R528).

## 8. Every premise the page uses (labelled; with Granularity and the Collapse)

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| Census rows as constraints (OC-1; item 3 of 1 December 2026) | OBSERVATION (the author's word HINT) | each cell is an observation, a collapse (HINT, 28 November 2026) |
| The routing R_E(r) = [ ] | DERIVABLE (DEFINITION on the OBSERVED inventory) | no |
| EQP1 to EQP5, the family, the selected member | DERIVABLE (owed: selector e5); which member OBSERVATION (DO-10) | Granularity's admission may select the Form |
| q = κ_Q J_Q; listed charges | DEFINITION; labels OBSERVATION/IMPORT | J_Q's whole steps are Granularity's |
| Hamilton's equations (canonical evolution) | IMPORT | candidate: the Collapse and Granularity (space-charge-coupling insight 5) |
| λ as an external setting; the two identifications | IMPORT-like UNTRACED, made by no document; excluded by OBSERVATION | the forward map needs the Collapse (insight 4) |
| F1, the offset | DERIVABLE (F-2 frozen) | the Collapse's odds |
| A3.1 to A3.4; A3 item 5 | JUST IS (axioms; registry 2.1) | the Collapse keeps the totals and acts at once |
| Standing-wave axiom; AN-1 | JUST IS with OBSERVATION as anchor | Granularity's |
| Spectator identity A_E = 1 (COL-39) | DERIVABLE on the Form (constant E-2 FIXED) | the Collapse's |
| The register's reductions; search models | IMPORT | no |
| DO-11; AN-6; α_n, α_p, α_π⁻; OC-8, OC-30, OC-32 | OBSERVATION (some through IMPORT reductions) | — |
| QED's coupling, Maxwell's placement, delayed action | IMPORT, comparison side only | A3.4 (the Collapse acts at once) answers the last |

## 9. The earlier page (BUILD_COMMON_v2 item 4)

The published "III-pat-ec" (29 November 2026) is the source of the carried prose: its abstract, its table "The pattern of this space", its three summaries, P's table and paragraph, the population table and note, A's paragraph, table and note, L's table and closing paragraph, V's three tables and notes (Appendix E), §1's scope with ec-O1 to ec-O4 and the obligations not required, §2, §6, §7: 28 blocks, carried by program and checked word for word; its mathematics written in the page's type and its links kept as their words. Says less than today's carriers: the action unit (L1), the family clauses (E.EXTRA.351, 427), the electric premises (L2, L3), the centre force's single missing comparison (today five routes and DO-11). Says more: none found. New listed sentences L13 ("invariant mass" in a quoted analysis), L14 ("an energy-carrying field"), L15 ("frame-specific force interval"), L16 (the photon result, moved); L1 to L12 as the SPEC lists them. Nothing published changes here.

## 10. For Codex (division 4a; after the author's hold)

a4, the read-backs as instances of interval arithmetic (E.EXTRA.240 to 242, 372.cmp, the census split); a1, the certificates' docstrings once C1 is placed.

## 11. For the author

The page for the pattern in the charge-coupling space is built. The particle list has no column that reads this space, so every one of its 1,196 particles is blank there: nothing passes and nothing fails. What the list does give is each particle's charge, and from that the page says what a reading would have to be: zero for a neutral particle, anything in a whole range for a charged one. Two things the space cannot do alone: give a neutral particle a response (the neutron has one) or move a particle's centre (charged tracks bend). One thing stood out: by the space's own law, a neutral whole can respond only if its parts feel the coupling differently, and the only difference on file between parts is where they sit, which is the same missing piece the electric force on a centre waits on. Nothing is asked.

## 12. Tokens

About 270,000 tokens of context at the end (an estimate); about 480 KB read, most at the lines used (the SPEC whole; the published page's carried sections; the space's page and hand-back; DERIVE-OVERLAP sections 1, 9 to 11; the C1 draft and its check by search; the e1 draft at its readings theorem; the Lean statements cited; the register, insights v0.3 and ledgers by search). Not read whole: PREMISE_RULE, the Iron Man protocol and WORDS.md (the brief's word list and the physics rules handed at the start were used).
