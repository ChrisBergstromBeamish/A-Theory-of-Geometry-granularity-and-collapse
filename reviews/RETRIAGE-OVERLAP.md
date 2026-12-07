# RETRIAGE-OVERLAP · the open rows of the register, read against DERIVE-OVERLAP (checked and fixed)

**State:** DONE. Sunday 6 December 2026, 10:55 to 11:07 PST (times by `date`; the 2026 Laptop). Report only. Written: the column `after_overlap` in `TR\plan\OPEN_PROOFS_REGISTER.json` (the key, last in every row) and in `TR\plan\OPEN_PROOFS_REGISTER.md` (a last column, "After overlap", in all five tables), after copying each beside itself as `.before_retriage_overlap`; this file; and in `TR\reviews\RETRIAGE-OVERLAP_work\`: `apply_after_overlap.py` (every verdict, and the script that wrote the column) and `rows.json` (every row's verdict and line). Verified by script: in the JSON, every row equals its copy with the one key removed, and the top-level keys are unchanged; in the .md, 431 lines changed (421 rows, 5 headers, 5 separators), each the old line with the cell added. No page, derivation, SPEC, library, FROZEN or Lean file was edited. No sub-agents.

The author's words (msg_1442): "If we are, then we can add the insight, and review the remaining open proofs to see if that insight helps them. If so, we may, or may not mark those proofs as no longer needing an insight."

**The insight read:** `docs\geometry-where-when-what\derive\DERIVE-OVERLAP.md` (CHECKED AND FIXED; sections 0 to 16 whole), with `reviews\CHECK-DERIVE-OVERLAP.md` (verdicts, sections 6 to 8) and `reviews\FIX-DERIVE-OVERLAP_HANDBACK.md` (whole). The two review files sit in `docs\geometry-where-when-what\reviews\`, not in `TR\reviews\`. All 295 OPEN rows were read (statement and missing in full for the 148 outside group W; the 147 rows of W by name, statement and a sweep for every term the brief names); every row's statement, missing, note and serves were swept for the overlap, the local factor, coupling between spaces, the electric force's dependence on distance, orthogonality and the pairing.

## 1. The numbers

| New verdict | OPEN rows |
|---|---|
| SETTLED | 4 |
| NARROWED | 6 |
| ADDED WORK | 8 |
| UNCHANGED | 277 |
| Total | 295 |

Of the 15 OVERLAP rows: SETTLED 2 (R012, R013), NARROWED 4 (R002, R003, R007, R011), ADDED WORK 4 (R001, R004, R008, R014), UNCHANGED 5 (R005, R006, R009, R010, R015). Outside OVERLAP: SETTLED 2 (R107, R287), NARROWED 2 (R101, R104), ADDED WORK 4 (R097, R103, R238, R267); every other OPEN row is UNCHANGED.

Rows not OPEN (126) carry "not OPEN (verdict ...): not re-triaged".

## 2. SETTLED, with carriers

| Row | Key | Carrier |
|---|---|---|
| R012 | OV-QUANTITY | OV-0 and OV-1 (DERIVE-OVERLAP sections 4, 5): the pairing's data on M3,1, on each internal space and across spaces; F1's overlap (`f1Data`) and the factor (OV-2) are values of it. Lean: card OV-DEF, written with its first using statement (Fix 32). |
| R013 | PROD-OV | OV-1 (3) with c2 `overlap_factorizes` (R238): on FACTOR with a product measure the pairing of products is the product of the pairings; where a joint wave is not a product, OV-1 (2) and (3) give pairwise sums and cross pairings. The premise, UNTRACED in the register, is now derived in the class it names (a joint configuration that is the product of its parts). |
| R107 | PAIRING | OV-0 (section 4), GEO-X-17 proposed: domain (D1), comparison with its units and law of change (D3, a datum), inner product with cross blocks, zero included (D4), measure (D5); its responses in OV-3, OV-4, OV-5 (3). Which pairing the Geometry has is not determined (msg_1446 (3)). Lean: card OV-DEF. |
| R287 | DO11 | OV-6 (section 9) with `reviews\SOURCE-DO11.md`: the force goes as the product of the charges, not the root of the product (Feldker et al. 2013 for the source's charge, on F-3, IMPORT; Millikan 1911 for the receiver's, on M-3, UNTRACED). |

## 3. NARROWED, by route

The five surviving routes (FIX-DERIVE-OVERLAP_HANDBACK section 4): F1 with a charge-odd entry; F4; F6a reading J_Q; F6b through the energy and the motion; F3 through Granularity's filter. Each still lacks how its coupling changes with the other charges' places.

| Route | Rows that wait on it |
|---|---|
| F6a reading J_Q (the tilt's law of change, D3; or K_E's state or Form depending on the place, Omega_0, LF-7) | R002 E3, R003 E4-SELECT, R011 OV-ENERGY (electric part), R101 FORM-PLACE, R104 KE-PLACE |
| F1 with a charge-odd entry (the entry's amount) | R002, R003, R011 |
| F4 (the profile p; the projected odd reading as an amount) | R002, R003, R011 |
| F6b (the cross block's law of change, D3) | R002, R003, R011 |
| F3 through Granularity's filter (LF-C1; with OPT-JOINT, R as an amount) | R002, R003, R007 LFC1 |

The row lines: R002, the factor the charges' overlap sets, is OV-2's instance (E-3); routes (d) by an angle alone and (e) are proved unable (LF-8; OV-3 (4) with F5), so it waits on the five. R003, the selection, has the forms proved unable shown not to (section 11) and E-4 (ii) fixed as the product (OV-6); it waits on the five. R007 waits on route F3 through the filter: its overlap energy and d1's part are carried (OV-5), and OPT-JOINT (R010) and R as an amount remain. R011 is carried for F1 (OV-5 (1), exactly −𝒪_F1(e_A, u_B)) and for a local quadratic energy (OV-5 (4)); the electric pair entries wait on F1-odd and F4 (the odd entry's amount) and on F6a, F6b (the cross block's law of change). R101's use for route (e) is proved unable (F5; OV-3 (4)); what X-m still decides for the electric force is F6a's K_E Form. R104 is F6a's datum, with KE-FACTOR named beside it.

## 4. ADDED WORK

**Rows.**

| Row | Key | The step the insight adds |
|---|---|---|
| R001 | D1-REST | d1 is back in scope for the overlap's part (msg_1446 (2)). Carried: the total once, and a local quadratic energy's placement at the marginal of its polar density (OV-5 (4), (6)). Added: make the decider of a response route's placement performable (the curvature totals of regions that cut its support; a named arrangement and the size of the difference computed; Fix 27). Beside it: whether a cross block holds an energy of its own (section 11 item 2) and ONE-RATE. |
| R004 | F6 | Write F-6/W-2's card as OV-2's substitution (law (T)'s linear form into F-2 (i)) on `PairingData`, OV-DEF's first using statement (sections 6, 13; Fix 32). Carried: OV-1, OV-2, OV-5 (1), (4), (5). Outside the insight: FWO07's rulers step (R093), a response route's placement (an observation, OV-5 (6)), and, with a cross block, which block w is read on (EXT-CLOCK-X, section 11 item 4). |
| R008 | NO-WHOLE-FORCE | OV-2 is the joining statement the row lacked: the total shift is the filter's part (c̃ − c) plus the factor's part 𝒪(p̃, (x − c̃)w)/𝒪(p̃, w). Write n4 as its instance with OC-1; it then needs that force's factor (R004's instance). It bears on the author's clause of 13 November ("A force that cannot make one does nothing, and is not observed."): to go to him with its premises before any conclusion. |
| R014 | STRONG-DERIVE | `InternalIndependent` restated in BlocksX before R2 (section 13's list). Inputs now carried: S-5 as OV-2's inside instance; the internal overlap's energy and placement (OV-5 (4)). The derivation itself remains. |
| R097 | WHOLE-CLOCK | Re-prove `pathRate` and `internal_change_preserves_clock` in BlocksX (section 13). With a cross block a store's clock reads g_hor at zero internal momentum and g_E at zero internal velocity (OV-4 (c)); which state the clocks have is section 11 item 4. |
| R103 | INTERNAL-SPEED | Restate on the joint symbol with a cross block (it gains 2ĝ^{μa}k_μl_a; its external part is g_hor⁻¹): `SpeedFix.symbol`, `OneSpeedProduct`, `external_block_gives_clock` (section 13's list). |
| R238 | OV-FACTORIZES | Restate c2 as `PairingData`'s FACTOR instance, OV-DEF's first using statement (section 13, Fix 32). Its proof stands. |
| R267 | E4-STRUCT | Write target (ii) as the product of the charges (DO-11, OBSERVED, OV-6; on M-3 and F-3 as labelled) in place of the GAP line. The rest stays pure mathematics. |

**Work the insight adds that no register row holds** (to enter the register as new rows):
1. The two cards: OV-DEF `PairingData` (WRITE with its first using statement) and OV-TYPE `BlocksX` (WRITE).
2. Section 13's re-proofs in the wider type (none is a register row): OWN-1's `pathRate`, `CurvM31`, `InternalIndependent`, `NoWarp`, `one_clock`, `one_clock_any_reading`, `no_warp_one_clock`, `internal_change_preserves_clock`, `every_store_on_clock`, `centre_reading`, `centre_action_reading`, `carried_stores_on_clock`, `excludes_lab_clock`, `leaf_on_one_clock`; PROJ-1's `one_clock_sum`, `marginal_clock_work`, `square_marginal`; the users `pair_projected_clock`, `projected_event_clock`; `physical_clock_goal`; `SpeedFix.symbol`, `OneSpeedProduct`, `external_block_gives_clock`, `product_mode_clock` and their use in `MinimumScale.InsideSource`.
3. EXT-CLOCK-X, narrowed (section 11 item 4): which internal state the observers' clocks have along the joined directions.
4. Whether a cross block holds an energy of its own (section 11 item 2), and the law of change of a pairing that reads the receiver's charge (item 1: the routes question itself).
5. The kernel's symmetry and positivity: mathematics the Lean library does not have, held as the hypothesis `hrep` (OV-1 (4), (6)).

**UNCHANGED rows with one input now carried** (the row still waits on a step outside the insight): R006 HAND (the pairing joining K_S and M3,1 has a type; set aside stands; ODD-SHARE remains); R009 NUCLEUS (W-2 is OV-2's instance; set aside stands); R015 WEAK-RANGE (the overlap energy, OV-5; set aside stands); R046 FUSION-ADMIT (the overlap on each internal space, OV-1; waits on the admission); R048 GRAN-TENSOR (BlocksX gives the metric with tilts a type; waits on GEO-0); R071 JOINT (OV-1; the registration stays UNTRACED). Two more are noted for the controller, not listed as work: R094 CURV-WAVES (with a cross block, a wave with internal momenta adds 2ĝ^{μa}k_a j_μ to its jet energy, OV-5 (3); not on section 13's list), and R268 F2 (OV-3 (5)'s double sum, script S10, is the step (iii) needs; the derivation claims it only on its exponential form).

## 5. The route that would settle the most rows

Route F6a, the tilt between two internal spaces read through the receiver's charge moment J_Q, waits on one datum: how its coefficient changes with the other charges' places. That is the tilt's law of change (D3), or K_E's state or Form depending on the place (Omega_0; LF-7). If that datum is derived, two NARROWED rows settle outright, R101 FORM-PLACE and R104 KE-PLACE, since each is that datum. R002 E3 and the electric part of R011 OV-ENERGY settle where F6a carries the force (its energy is 2k_a k_b ĝ^{ab}|ψ|² at the receiver's places, OV-5 (3)). R003 E4-SELECT then waits only on showing that the other four routes do not also carry it. That is up to four of the six NARROWED rows; every other route reaches three. The law of change of a pairing that reads the receiver's charge (section 11 item 1) is one question for F6a and F6b. So a derivation of D3 that covers both cross blocks, between two internal spaces and between an internal direction and M3,1, would serve both routes at once. Nothing here says which route, if any, the Geometry has (msg_1446).

## 6. For the project manager

- **A label to align.** DERIVE-OVERLAP section 16 ("For the controller") writes "R002 (E-4 (ii)): decided as the product by DO-11". In the register, R002 is E3 (`electric_local_factor`), and E-4 (ii) is R287 DO11. This file gives R287 SETTLED and R002 NARROWED.
- **R004, no watering down (physics instruction 9).** The derivation calls R004 "ALREADY, F-2 (i) in the pairing's terms (OV-2)". The register's merged R004 holds more: the energy and its entry into law (T) for every internal space, and FWO07's rulers step. So it is marked ADDED WORK, not SETTLED. Its core step is named as carried (OV-2 and OV-5); what it still lacks is the rulers for every arrangement (R093), a response route's placement (an observation) and EXT-CLOCK-X with a cross block. Nothing the derivation derives is called open.
- **R001's set aside.** The register still reads "set aside by the author's word (3 December)". msg_1446 (2) brought d1 back for the overlap's part, so its line names what is now carried.
- FIX-DERIVE-OVERLAP_HANDBACK section 5 lists five leftovers in the derivation, all outside its corrections. This retriage relied on the corrected sections (OV-5 (3), Fixes 5 to 7, Fix 32) and not on the stale places.

**Premises and laws the verdicts rest on** (DERIVE-OVERLAP's, unchanged): H-P (HINT, through law (T)); REV, QUAD, LOCAL, CIRC, PAIR-ACTION, FACTOR, OPT-PLACE, EQP4, ONE-RATE and the odds' form (UNTRACED); LIN-SYM where named; the kernel's symmetry and positivity (held as a hypothesis); under DO-11, F-3 (IMPORT) and M-3 (UNTRACED). Every sentence of this file is the retriage's own (IMPORT until checked). It derived nothing and decided no physics. Nothing here says whether any two spaces pair to zero.

## 7. Token use

About 115,000 tokens of the 150,000 budget (an estimate from the context in use at the end).
