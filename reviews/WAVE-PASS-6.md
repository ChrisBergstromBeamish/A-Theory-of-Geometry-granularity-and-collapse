# WAVE-PASS-6 · the fourth wave pass: wave 6 (the top quark, Part VII's patterns, the electron), the correction to insight 16, and the Collapse list updated

**State:** DONE. Sunday 6 December 2026, 14:06 to 14:31 PST (times by `date`; the 2026 Laptop). Brief: `TR\specs\WAVE_PASS_BRIEF.md`, whole; model: `TR\reviews\WAVE-PASS-5.md`. Report only, except the files named below. No page, derivation, SPEC, FROZEN or Lean file was edited; no `lake build`; no proof of any kind written or launched (the author, msg_1449: "Let's hold off on any proofs until all waves are built."); no sub-agents. Written:
- `TR\plan\OPEN_PROOFS_REGISTER.json` and `.md` (wave 6 merged; insight 16 re-applied in a new column; ten new columns), after copying each beside itself as `OPEN_PROOFS_REGISTER.before_wave6.json` and `.before_wave6.md`.
- `TR\library\LEDGER_COLLAPSE.md`, `LEDGER_GRANULARITY.md`, `LEDGER_GEOMETRY.md` and their `.json` (version 4), after copying each pair as `LEDGER_<OBJECT>.before_wave6.*`.
- `TR\library\CENTRAL_INSIGHTS_v0.5.md` (v0.4 copied whole; insight 16 restated; entries 40 to 49; the wave 6 additions).
- `TR\library\COLLAPSE_LIST_FOR_THE_AUTHOR.md` and its reading copy `READING-COPIES\COLLAPSE_LEDGER_FOR_THE_AUTHOR.html` (light and dark), after copying each beside itself as `COLLAPSE_LIST_FOR_THE_AUTHOR.before_wave6.md` and `COLLAPSE_LEDGER_FOR_THE_AUTHOR.before_wave6.html`.
- `READING-COPIES\WAVE_6_INSIGHTS.html` (the author's page, light and dark).
- This file, and in `TR\reviews\WAVE-PASS-6_work\`: `load.py`, `load_props.py`, `sections.py`, `compact.py`, `named_rows.py`, `ledger_list.py` (readers), `triage_w6.py` (every merge and verdict, and the script that wrote the register), `ledgers_w6.py`, `insights_parts.md` with `insights_v05.py`, `author_pages.py` (the Collapse list and the wave page from one set of data, adapted from wave 5's), `audit_totals.py`, `verify.py`, `wordcheck.py`; data `inputs.json`, `props.json`, `rows.json` (each of wave 6's 203 rows: where it went), `new_rows.json`, `numbers.json`, `ledger_numbers.json`, `insights_numbers.json`, `audit_numbers.json`, `collapse_list_numbers.json`; the extracts `cand.txt`, `audit.txt`, `dump_inputs.txt`, `dump_props.txt`.

Verified by script (`verify.py`): every one of wave 6's 203 `OPEN_PROOFS.json` rows sits in exactly one register row, and every one of its 209 `OBJECT_PROPERTIES.json` rows in exactly one ledger row; the 734 earlier register rows keep their key, statement, verdict, group and every earlier column; every earlier ledger row keeps its statement, carrier and status as written, with wave 6's text only added after them; no entry of the new columns reads SETTLED. Word check of the pass's own prose (`wordcheck.py`): the only hits are the names "physics rule 8/11", the document name `wf-born-rule`, and the author's own word "record" inside his quoted sentence (insight 41).

## 1. The register

| | Before | After |
|---|---|---|
| Rows in | 1248 | 1451 (wave 6's ten `OPEN_PROOFS.json`: 203) |
| Distinct statements | 734 | 792 |
| OPEN | 567 | 620 |
| of which waiting on a missing step (an insight) | 229 | 251 |
| of which W (proved in scratch: placement, review) | 205 | 213 |
| of which MATH | 92 | 103 |
| of which SOURCES | 40 | 52 |
| of which PHYS-DERIV | 1 | 1 |
| ALREADY | 102 | 106 |
| REDUNDANT | 29 | 29 |
| NOT NEEDED | 14 | 14 |
| SPECIFIC | 22 | 23 |

**Wave 6's 203 rows.** 128 are the same statement as a row already in the register and joined 81 of them (68 OPEN, 10 ALREADY, 3 SPECIFIC): for example TRIP-DOMAIN R053 now waits for six more documents (24 in all), R460 holds the antiparticle reading of the top, the electron (with "the positron is the C-image", merged) and two pattern pages, R432 PHYS-DERIV eight more pages, R045 ADMISSION-5 six, R102 FORM-SELECT five rows from four pages, R-PROBE R710 three, X-g R436 four. The other 75 made 58 new rows (R735 to R792): OPEN 53 (SOURCES 12, MATH 11, W 8, FORWARD 7, FORMS 3, OUTCOME 3, OVERLAP 3, ADMISSION 2, STORES 2, OFFSET-ACC 1, WHOLE 1), ALREADY 4 (CERT-DOCSTRINGS: docstrings only; NEUTRINO-WINDOWS: public, to re-audit; OWNER-CITATIONS: a citation pass; PARTICLEPATTERNS-PUBLISH: placed, publication only), SPECIFIC 1 (PAGE-ARITHMETIC: four pages' printed arithmetic, checks of observations at full precision; no general statement of physics owed). New rows the author will meet: UNROUTED (R745, C1, six documents), PRODUCTION-MAP (R738), CROSS-TERM and CROSS-ASSOC (R740, R744), FLAVOUR-SECTOR (R737), OCCUPIED-ZERO (R760), D2-STABLE-IFF (R787). No new group was needed. The earlier columns (insights 1 to 39) were filled for the new rows: 24 entries not UNCHANGED (for example HISTORY-ALLOWED by insights 9 and 10, INERTIA-C2 by 11, 12 and 30, the four new FORWARD rows by 13, T-ENDS-NAMED by 14, SIGN-INVERSION-ALL and FLAVOUR-C2 by 28).

## 2. The ledgers (version 4)

| Ledger | Rows before | Rows after | New | Earlier rows gaining wave 6 properties | Widened by addition | Properties placed | Status after (by first word) |
|---|---|---|---|---|---|---|---|
| Collapse | 61 | 63 | 2 (C62, C63) | 29 | C29, C30, C32, C41 | 78 | NOT YET UNDERSTOOD 32, DERIVED 15, JUST IS candidate 9, JUST IS 5, HINT 2 |
| Granularity | 49 | 50 | 1 (G50) | 20 | G12, G24 | 57 | NOT YET UNDERSTOOD 21, DERIVED 20, JUST IS candidate 6, JUST IS 2, HINT 1 |
| Geometry | 63 | 66 | 3 (Y64 to Y66) | 24 | Y09, Y21, Y22, Y61 | 74 | NOT YET UNDERSTOOD 33, DERIVED 27, DEFINITION 2, HINT 2, JUST IS 1, JUST IS candidate 1 |

New: C62, production (which wholes leave a collapse, with what odds, given the input whole; insight 46); C63, each census reading is an observation and an observation is a collapse (the author's hint of 28 November 2026, with registry 2.1); G50, which winding a whole's spin wave occupies; Y64, a neutral whole's induced response (insight 42); Y65, how many flavour indices are occupied; Y66, what marks a flavour sector (insight 44). Widened: C29 now names the forward map's Collapse half on every space (insight 41); C30 the one allocation question with its derived freedom (insight 40); C32 the stability half, DERIVED in scratch (`stable_iff_no_separating_option`); C41 the flavour pattern page's reading of the alarm; Y09 the spin spectrum on every winding, DERIVED (insight 16 restated); Y21, Y22, Y61, G12, G24 the lines of insights 45, 42, 41, 48 and 49.

## 3. The insights (CENTRAL_INSIGHTS v0.5)

**First, the correction.** Insight 16 was out of date. Space-spin's GAP 1 closed and was checked at 04:06 PST (CHECK-SPIN-GAP1: `smoothExhaustion_complex`, `Exhaustion.lean` line 620; `round_character_spectrum_smooth_existence`, `Laplacian.lean` line 933; the frozen `round_character_spectrum_goal` discharged as frozen on the Pilot's carrier). Restated: the spectrum ℓ(ℓ + 2), ℓ = |k| + 2h, on every winding is DERIVED (proved and checked, not public); only the multiplicity (GAP 2), completeness (GAP 3) and the multiplet about every axis (GAP 4) stay; the spectrum never needed a Laplace–Beltrami operator in Mathlib (R475 is a separate identity). Re-applied (column `after_round_spectrum_v05`): NARROWED R275 MEMBER-SPHERE (to GAPs 2 and 3), R470 SPIN-MULTIPLET (to GAP 4), R477 SPIN-WINDING and R560 INTEGER-SPIN-PACKETS (their spectrum parts carried); R475 unchanged in itself and off the spectrum's route.

Ten new central insights (40 to 49); about 25 lines added under entries 1, 4, 6, 9, 12, 14, 18, 24, 26, 28, 30, 38 and S1 where a wave 6 candidate is the same insight.

| No. | Insight | Status | NARROWED (or ADDED WORK) |
|---|---|---|---|
| 40 | One allocation question (ledger C30) under pattern-spin n4 and c2, pattern-inertia n3 and `allocation_freedom`, the electron's D_e, quark-down's DN-G10 (candidate (i)) | DERIVED (the freedom) + candidate | R724, R442, SPIN-C2, STORES-ADDED-ONCE, QUARK-NO-READING-KI |
| 41 | The forward map from a wave on an internal space to an instrument reading is the one missing piece on every NO-READING space, spin's readout and K_I's reduction, and may be one property of the Collapse (candidate (ii)) | candidate + DERIVED (C1) | 17 rows: R486, R530, FORWARD-FLAVOUR, FORWARD-GRAVITY, TAG-PREP, SPIN-READOUT, COLOUR-READING, DELTA-PP, R710, R460, R102, R443, R513, R529, R462, GC-CONSTANTS, ELECTRON-K-SECOND |
| 42 | A neutral whole's response and the force on a centre may wait on one datum, KE-PLACE (candidate (iii); R528 with R104) | DERIVED in part (scratch) + candidate | R528 |
| 43 | Every census certificate is an instance of one statement, "a row's certificate depends on its values alone", with C1 its empty-routing case (candidate (iv)) | DERIVED (C1) + candidate | CENSUS-ED45 |
| 44 | The heavy quarks' values wait on one selection of a flavour sector | candidate | R462 |
| 45 | A cross pairing between spaces may carry pattern-overview's joining term and the listed associations | candidate | CROSS-TERM, CROSS-ASSOC, R457 |
| 46 | Every production rate and search yield waits on one property of the Collapse (ODDS-1 on the input whole's joint set) | candidate | PRODUCTION-MAP, DETECT-BOUND, R486 |
| 47 | One observation decides colour's n5 and TRIP-SIGN together | DERIVED with carrier | OCCUPIED-ZERO, R055 |
| 48 | A first numerical test of Granularity's top frequency (an occupied flavour index ≥ 3353) | candidate | ADDED WORK: R064 |
| 49 | Granularity's whole units could carry A3.2's one factor and equal fall whatever a body is made of | candidate | R664, R096 |

38 distinct OPEN rows changed in the eleven columns (40 entries); none SETTLED (each insight is a candidate, or its derived part waits on a placement or another premise; SETTLED only where the carrier holds the full statement). Every other OPEN row reads UNCHANGED.

**The four candidates the brief named first.** (i) is insight 40: the mathematical half is on file (`allocation_freedom`, an instance of `sum_fixes_no_part`); the physical half is one property of the Collapse or one reading of a single store. (ii) is insight 41, an extension of insights 13 and 25, not a replacement. (iii) is insight 42: the "only if" is e1 (vii), in scratch, whose own derivation and check are still owed. (iv) is insight 43: C1 is derived and checked; the general statement and the carry-over between editions are candidates of pure mathematics.

**For general relativity (physics rule 8).** Insight 49: general relativity takes the universality of free fall as a premise. Here equal fall, whatever a body is made of, would be a consequence of Granularity's whole units (G24, one factor converting every energy at a place), with the Collapse's offset as a second carrier (pattern-gravitational-coupling candidate 4). The burden is on the premise; the deciding observations are the composition comparisons (MICROSCOPE, R520) and clocks of different makes compared at one place (R664).

## 4. The Lean audits of wave 6, beside waves 3, 4 and 5

**The generated census certificates, as one class of instances, apart from the totals:** 28,704 per-row certificates (8 readings, namely electric, spin and sector, colour, flavour, inertia, gravitational coupling and receiver, on each of 1,196 rows in each of editions 1 to 3), with pattern-charge's 665 pair cases and 6 pair theorems: 29,375 instances. All are instances of insight 43's statement, 14,352 of them of C1. The electron's 48 are among them.

**Apart from that class**, the builders' verdicts, by reading, summed over the ten documents: **ON CHAIN 101, STEP 27, DUPLICATE 50, SPECIFIC 183, UNUSED 32: 393 verdicts** (25.7% on a chain; 6.9% steps; 67.4% duplicates, specific instances or unused). Wave 3: 580 (269 / 95 / 55 / 136 / 25). Wave 4: 435 (222 / 76 / 47 / 73 / 17). Wave 5: 463 (135 / 35 / 124 / 157 / 12). **Waves 3 to 6 together: 1871 verdicts, ON CHAIN 727 (38.9%), STEP 233 (12.5%), DUPLICATE 276, SPECIFIC 549, UNUSED 86 (together 48.7%).** Per document (ON CHAIN / STEP / DUPLICATE / SPECIFIC / UNUSED): quark-top 10 / 3 / 20 / 16 / 0; pattern-overview 11 / 2 / 4 / 29 / 3; pattern-charge 20 / 0 / 11 / 40 / 2; pattern-spin 9 / 2 / 1 / 15 / 16; pattern-colour 2 / 1 / 1 / 11 / 0 (its 7 definitions and 34 cited statements are not its own verdicts); pattern-flavour 21 / 13 / 7 / 31 / 0; pattern-inertia 12 / 2 / 1 / 23 / 2 (`allocation_freedom` in two columns, as its builder has it); pattern-gravitational-coupling 9 / 0 / 2 / 15 / 0; pattern-charge-coupling 2 / 3 / 3 / 2 / 7; particle-electron 5 / 1 / 0 / 1 / 2. How each hand-back's tally was read (the shared `empty_signal` placed once at pattern-charge; the certificate families taken out of pattern-gravitational-coupling's SPECIFIC, pattern-charge-coupling's DUPLICATE 3,591 and particle-electron's ON CHAIN 21 and DUPLICATE 32) is in `audit_numbers.json`. Nothing was removed; all go to the minimum-chain audit after the hold.

## 5. The Collapse list for the author (updated; he has not answered it yet)

The list now holds **20 questions**: 1 new in wave 6, 10 changed in wave 6, 9 unchanged. Every one of the ledger's 63 rows stands in one group.
- **New:** "Carriage: what carries a whole's waves, a receiver's energy among them, from one frame to the next". The gravitational-coupling pattern page lists it for his word beside registry 2.3. It is held narrowly, on register row RELEASE-STORE (R519), and not on all of C27, so its place on the list is the receiver question's own (question 13). C27 stays among the rows not yet understood.
- **Changed** (each marked at its heading): ChanceMerge (19 documents, was 17); SEPARATE (20, was 16: the inertia and top pages list it too, and the top cites his words of 28 November 2026); the reading a collapse keeps (now also K_E, K_G, spin's analyser and the flavour page's reading of the alarm); ROLLS-OCCUR (the electron's stability rests on it); C2 (OCCUPY under the electron); NONNEG-BIND; outgoing wholes (247 census cells read through it); spectator identity (on K_E it is derived on the selected Form, whose premises are UNTRACED); event numbers; one amplitude per species.
- **Start here: the same five in the same order.** The numbers after wave 6 do not reorder them. C2 now ties ISO, SYM and CONN at 12 and stays sixth on fewer register rows, the same tie-break as before; the list says so.
- **Groups:** C62 (production) and C63 (a census reading is an observation, his hint) are new. C29, C30, C32 and C41 are widened by addition. 29 more rows gained wave 6 documents; each is marked. One change of layout: his words on file as hints (C39 and C63) now have their own group, "Your words on file, as hints". In wave 5's list C39 sat among the rows not yet understood.
- Pointers to insights 40, 41 and 46 are in the list's closing note. The workings of the Collapse stay out of scope throughout (msg_955).

## 6. For the project manager

- **Builder register_ids not followed**, with the reason in each row's note:
  - QTP08 (named R441) went to R709 QUARK-EXPORTS, the restatement; R441 is the construction.
  - QTP22 (named R022) went to R726 OFFSET-RECEIVER. Its momentum part waits on R022.
  - PCH14 and PEL15 (named R456) went to R710 R-PROBE, the step they wait on, as wave 5 did with QCH12.
  - POV02 (named R012, R013), POV03 (named R053) and POV14 (named R457, R012) are new rows: CROSS-TERM, HISTORY-ALLOWED and CROSS-ASSOC.
  - PSP02 (named R724, R438) is new: SPIN-C2, linear algebra.
  - PSP17 (named R438, a SPECIFIC row) is new: STORES-ADDED-ONCE. R438 is its two-store instance.
  - PSP06 (named R477, R560) went to R560.
  - PGC09 (named R443) is new: GC-CONSTANTS, which contains R638 LAMBDA-G's value.
- **Merges by judgment worth a second look:**
  - PCH08, PFL20, PGC15 and PSP22 went into R402, the reviews owed.
  - PEL01, the electron's instance, went into R709 with the quark exports.
  - PEL21 went into R460.
  - POV13 went into R102 (its builder's naming).
  - PEL10 and PEL11 went into R107 (their builder's naming).
  - QTP21 went into R734: the same check, for the top.
  - PCC01 went into R523: c1 is e1 (iv).
  - CENSUS-ED45 joins the edition-4 and edition-5 tallies, certificates and read-backs of three pages.
  - PAGE-ARITHMETIC joins four pages' printed arithmetic, as SPECIFIC.
- **Full-precision findings (physics rule 11), the builders'.** Each is in v0.5 under S1 and in R762:
  - The top's charge uncertainty is printed as 0.08; the database holds 0.08246211251235322.
  - The neutron is printed as 939.5654219 MeV; census edition 5 holds 939.56542194 ± 0.00000048 MeV. So the n–Δ⁰ central difference is 292.43457806 MeV.
  - The tau's rest energy and the finite lifetimes are printed with fewer digits than the census stores. One decision at `lib-anchors` c1; physics rule 11 already asks for the stored full value.
  - The rounded brackets in `ramsey_residual`, `labelled_ratios` and the Gaussian goal.
  - `higgs_coefficient` and `lee_expectation`.
- **A status question for Parts III and VII.** Thirty of the patterns root's statements that the colour pages cite are public at v1.2.0, character for character, yet `space-colour` lists them as "PROVED, NOT PUBLIC" (pattern-colour candidate 2).
- **A source sentence to correct:** OBSERVATIONS_v0.1's OC-6 (pattern-charge candidate 6).
- **No watering down (physics rule 9).** No row was weakened and no candidate settled a row. Insight 16 was made stronger, never weaker. Every ledger row changed only by addition, checked by script.

**Premises and laws.** The pass rests on none of its own. It reports:
- A3 (an axiom), with A3.1, A3.2 and A3 item 5;
- registry entries 2.1 to 2.3;
- the UNTRACED and IMPORT premises its rows name: RP premise 2, TYPE-EXTENSION, I-store, the reduction of a registration to a rest energy, EQP1 to EQP6, AS-P03 to AS-P09, S-POS.

General relativity's premise of the universality of free fall is named only as its premise (IMPORT on the comparison side). Every sentence of this file, of the ledgers' new text, of the new insight entries and of the two pages is the pass's own restatement (IMPORT until checked). The author's words are quoted with their dates or message numbers, and where a message number was not traced, that is said. Nothing here says whether any two internal spaces pair to zero; insight 45 names only what would follow under each hypothesis.

## 7. Token use

About 240,000 tokens of the 350,000 budget (an estimate from the context in use at the end of the run).
