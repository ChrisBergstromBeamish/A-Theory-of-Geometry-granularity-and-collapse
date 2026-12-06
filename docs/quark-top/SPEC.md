**State, Sat 5 Dec 2026, 21:02 PST (by `date`): DONE.** THEORY_COMMON read; GR_PROMPT.md read. Specification only: nothing derived, no Lean, no build. **Aligned Sat 5 Dec 2026, 21:19 PST (by `date`)** by the series' consistency pass (`reviews\QUARK-SERIES-ALIGN.md`). Next: the project manager; the two questions of list (b) (A7, A5) are already in `plan\04_QUESTIONS_FOR_CHRIS.md`.

# SPEC · `quark-top` · "The top quark" (one of the five after `quark-up`)

Sources: the top Lean `LEAN\patterns\quarks\Quarks\Top\` (11 modules, 11 `Targets`, read whole) and QS-17's `targets_by_name.json`, `gaps.json`, `receipt.json`, `guard_kernel_units.log`; the manifest `reports\skeletons\Top.json`; `III-top.md` (setup, III-01, III-09, III-21, III-27 to III-33, Appendices C and D); the packet `LEAN\patterns\evidence\UNI-13\` (census t and t̄ rows, `top_charge_primary.json`); `docs\quark-up\SPEC.md` (the model: cited, never its draft); `DOCUMENTS.json`, `02_MAP.md`, `LISTS.md`, `BUILD_ORDER.md`, `SURVEY_E.md`, `GH_B.md`, `04`, `QVET_1`, `QVET_2`. About 230 KB read, the larger files in excerpts. **Convention:** "up 3.4" means that section of `quark-up\SPEC.md`; "same as up" means the same general statement, cited and not restated; only what differs for the top is written out.

## Part F · functional

**Working title:** *The Top Quark as a +2/3 Share Inside a Whole Standing Wave on the Seven Internal Spaces, and the Anti-Top.* Why this strong: T-V1 (`Quarks.Top.Export.Lemma.top`, PROVED) reads +2/3 on the share mode; `Top.Electric.Lemma.embedded` places ±2/3 in a two-band whole of every integer charge m; `bare` shows ±2/3 is no whole value; T-V2 (`antitop`) reads −2/3 under S4. The up's title claims a Fourier component "of an admitted whole" on an observed whole; the top cannot: no classified whole on file holds a top (T-ZERO), and the identification with a physical top stops at the "parent identifications" (QS-17 `gaps.json`). "Particle", "rest energy" or "measured charge" would claim more.

**What it builds.** Same as up (start from the observed whole, look for the share in its transform), with one difference: the top's wholes are the complete CDF and DØ production events and the integral electric embeddings of charge 0 or ±1 (manifest `whole_preparations`), since the topness column is zero on all 41 classified wholes. It shows what the share reads on each space, that it sits inside every whole of integer charge and is no whole value alone, what the two signs share and where they part, and the anti-top reading by reading. It stops where the files stop: the +2/3 is a preparation datum no SA-8 route reaches for the top; the flavour equations select no top index; identification with a physical top or antitop stops at the parent identifications; the top's survival is the decay document's.

**Points (prose, not load bearing):**
- 2.1 Same as up 2.1 (the author's words of 16 and 30 November apply unchanged); the top's observed whole is the complete production event.
- 2.2 Same as up 2.2. 2.4 Same as up 2.4, at ±2/3; the isolated-third yield is zero for both signs on CU-P11's domain (III-31).
- 2.3 The +2/3 sits in band 1 of a two-band whole whose band 2 carries m − 2/3, for every integer m (III-30 uses m = 0 and +1). Up 2.3's two routes for the thirds (nucleons, Δ quartet) do not reach the top: "The hadron residual has no top row on which to test them" (III-21).
- 2.5 Same as up 2.5; the top's preparation: two marked colour profiles whose overlap is cos δ for every δ; a pure flavour index chosen in the preparation ("None of this calculation singles out a top flavour", III-09); the spin doublet's 2π turn.
- 2.6, 2.7 Same as up 2.6, 2.7.
- 2.8 The tests: a zero topness column leaves the topness coefficient unread; from a lepton sign, the least transverse reconstruction, the lepton-energy endpoints at supplied rest energies (comparison side), and the sign inversion, possible exactly when its determinant is nonzero.
- 2.9 The constants: the up's 27, reused by call; no top constant is fixed; the top's listing values are on file and enter no Lean.
- 2.10 The anti-top: same as up 2.10; the top keeps two colour operations, the reflection and the identity (III-27).

**Pictures (each adds no claim):** P1, the two-band electric whole: +2/3 in band 1, m − 2/3 in band 2, m = 0 and 1 side by side. P2, the seven spaces off the whole's place in M3,1 (the up's P2, the top share marked; III-09's table). P3, the complete production event: incident p and p̄, the lepton sign, the jets, the missing transverse recoil; the assignment of a jet to a parent drawn as an inference. P4, the 41 rows with residual 0 and the zero topness column. P5, the anti-top readings as a grid of (charge, energy) (the up's P5).

## Part T · technical

**Header:** Requires: the up's general statements (its class G; quark-up c1) and its Constants; the seven Forms; the standing-wave axiom; A3; the anchors. Already proved: QS-17's 24 claims, PASS by name, 49 Top theorems, standard axioms only (`Quarks.lean`); kernel replay of `Quarks.Top`, 0 rejected. Proves here: nothing new (A11 decided on file: the top is an instance of the one general construction, below). Exports: T-V1, T-V2, the top's row of the six-by-seven table. G8: N = 0, S = 0; W = 2 (class I) and 4 instance lemmas, each needing the author's yes by name; the two verdicts join them (A11 decided); T = 0.

| Point | (G) general statement; hypotheses and labels | Lean | (I) the top instance |
|---|---|---|---|
| 3.2 | Same as up 3.2 | `Quarks.Up.Electric.Closed.modal_persistence_closed` (T-Q re-proves it) | — |
| 3.3 | Same as up 3.2 to 3.3 (modes add; a circle mode n reads J at energy n\|J\|, every n ≥ 1, `Quarks.Up.Electric.Lemma.circle_readings`, re-proved as `Top.Electric.Lemma.circle`). The top's 2/3 is entered as a number (`signedFirst`); census edition 5 gives t "+2/3", OBSERVED, on the measurement "0.64+-0.08", and t̄ "−2/3", IMPORT (assignment); SA-8 has no top route | up's | `embedded` (every m), T-V1 |
| 3.4 | Same as up 3.4 | `wave_exists_iff_wholeTurn`, `separated_return` | `bare` (no integer is ±2/3) |
| 3.5 | Same as up 3.5; and for every δ: ⟨mark δ, mark(−δ)⟩ = cos δ, ⟨mark δ, mark δ⟩ = 1 (`Top.Colour.Lemma.marks`; CC-P01 to P04, UNTRACED); the conjugate profile times i gives i cos δ (`continued_overlap`) | `Up.Colour.Closed.reflection_closed`, `Up.Flavour.Closed.pure_mode_closed`, `Up.Spin.Closed.turn_closed` (T-CO, T-FL, T-SP re-prove them) | T-MARK (δ = π/3: 1/2, equal energies), T-SP |
| 3.6 | Same as up 3.6 | `Up.Inertia.Closed.standing_wave_closed`, `Up.GravCoupling.Closed.tidal_reading_closed` (T-IN, T-GC re-prove them) | III-28's stroke "+0.1637279648" (appendix only) |
| 3.7 | Same as up 3.7 | `Up.ChargeCoupling.Closed.signs` (T-EC re-proves it) | III-28's pulse end z(π) = ∓0.1919423083 (appendix only) |
| 3.8 | D_h = 2Q − 2I₃ − B − S − C − B′ = 0 on 41 wholes, the topness column 0 (BN-E01, OPL-0101/0112, IMPORT): every coefficient of topness leaves D_h as it is. For a, b > 0: ab ≤ √(a²+p²)√(b²+z²) − pz, equal exactly at z = pb/a. E_ℓ(x) = (H_W H*_ℓ + p_W p*_ℓ x)/D_W, x ∈ [−1, 1], each sign on its own supplied rest energies (RP premise 2, IMPORT, OP-G2; t → bW → bℓν, IMPORT, comparison only). Sign rows (1 − r₊, r₊), (r₋, 1 − r₋) invert exactly when 1 − r₊ − r₋ ≠ 0 | `Top.Wholes.Closed.zero_column`; `Lemma.recoil_minimum`, `signed_intervals`, `interval_filled`, `signed_inverse`, `unresolved_signs`, `unsigned_total`, `pairing_inclusive` | the 41 rows |
| 3.9 | Same as up 3.9: T-NONEMPTY, T-FIXED, T-FREE, T-NEEDED are calls of `Up.Constants` | `baseline`, `Lemma.omission`, `Nonempty.edition_one` | "the exact data will be provided with the output of lean proof Quarks.All.Constants." |
| 3.10 | Same as up 3.10. The top's 𝒞: the electric plane reflected on both quadratures, the marked colour loop reflected or left, the receiver negated; it squares to the identity on every column (T-REV) | `Top.Anti.*` (T-INV, T-RC, T-JC, T-HR call `Quarks.Down.Anti`); `Top.Export.Lemma.share_S4`, `share_real`, `share_joint` | T-V2 |

**The top's +2/3, exactly.** III-21: the three substitutions of the comparison (2/3, 2/3, 7/6) "use IMPORT assignments. The hadron residual has no top row on which to test them." III-27: "even the signed electric reading, spin doublet and all seven unsigned energies together leave the species unidentified." So the top's share is the up's +2/3 as a preparation datum (up, "The thirds, exactly"), and only the flavour index tells the two preparations apart, which the flavour equations do not select (up 2.5). What would derive it: quark-up c9 (the joint closing, m from the Geometry) and a selection of the flavour sector, not yet understood. A tagged modal reading is not an anchor (correction 11, the up's paragraph).

**The share's charge, in the series' one form** (the up's): +2/3 rests on q_t = q_u, TYPE-EXTENSION (IMPORT; QMC-1 M7), tested only through the top's charge window (OC-7, through templates); its holders are those of the next paragraph; no classified whole fixes it (T-ZERO; SA-8 has no top route). The observation that could fix it: charge-separated CDF and DØ samples with exposure and response, read without the chain (`gaps.json`, "what_is_required").

**The top's observations on file (none enters a Lean statement).** Rest energy "172.60+-0.27" GeV (Q007TP; the database value 172.6035595874743 GeV, +0.2713750020275726, −0.273047806741856), OBSERVED-as-evaluated (the author, 30 November 2026, to 2b: "1,2: yes"). Width "1.42+0.19-0.15" GeV, IMPORT. Charge "0.64+-0.08" (Q007TQ, 5 measurements): census edition 5 labels it OBSERVED (MEASURED); the manifest's `pd_slot` labels it IMPORT, comparison; DØ 2014's "f = 0.88 ± 0.13 (stat)±0.11 (syst)" is "OBSERVED through the template model" (SM +2/3 against −4/3 templates). Three holders, all cited, none chosen. III-09's 127/24 "is a fixture energy, with no conversion to a top rest energy": the conversion needs the ownership map ρ_a (Appendix D, "Tagged whole"; the up's 2.6 stop; HINT, the author (30 November 2026): "granularity supplies values for every dimension, and collapse operates on every dimension, not just m3,1").

**The anti-top, reading by reading.** The up's six readings, cited. The top Lean carries (1) S4, (−q, +E) (T-PAIR, T-READ); (2) (−q, −E) (`reading_real_clock`); (3) (iq, E) (`reading_joint_clock`); (4) (−q, +E) (`reading_hermitian`); (5) the old projection, (−q, E), with "Its occupation and full decoder ... new input" (`extra_projection`); (6) none. Top only: the colour reflection and the identity are both kept; "A signed and spatially registered probe would distinguish these two colour operations" (III-27). "Equal candidate energies supply no equality test of the two physical lifetimes" (III-33-at).

**The gate on the 24 claims, by class** (from the frozen statements; the line-by-line verdict is the Lean review's):

| Class | Verdict | Number | Which |
|---|---|---|---|
| G | GENERAL and already proved: the up's proposition, word for word, re-proved in a top file (G2 fails for the copy): each card a call of the up's theorem (`modal_persistence_closed`, `Colour.Closed.reflection_closed`, `pure_mode_closed`, `standing_wave_closed`, `tidal_reading_closed`, `ChargeCoupling.Closed.signs`) | 6 | T-Q, T-CO, T-FL, T-IN, T-GC, T-EC |
| G | GENERAL, a call of another flavour's proof (the up's; the down's), taken from case files: each card cites the general statement instead (the up's 3.9, the down's 3.10, in the general files c1 makes; the instance requirement) | 8 | T-FIXED, T-FREE, T-NONEMPTY, T-NEEDED (the last two at d = edition 1, as the up's); T-INV, T-RC, T-JC, T-HR |
| G | GENERAL, proved in a top file; the same target stands in the down, strange, charm and bottom files (T-V2-READ's body under each flavour's name) | 4 | T-REV, T-PAIR, T-READ, T-V2-READ |
| G | GENERAL in its data, comparison side, its premises inside definitions (c6) | 1 | T-ENDS |
| I | INSTANCE: worked examples | 2 | T-SP (as the up's `turn`), T-MARK (`marks` at δ = π/3) |
| C | Constraint check on observed wholes | 1 | T-ZERO (topness a definition set to 0: "No frozen roster file carries a topness column") |
| S | SPECIFIC, no general statement on file | 0 | — |
| P | The verdicts: instances of `circle_readings` and `signed_pair`, and of the general construction (A11 decided), worked examples | 2 | T-V1, T-V2 |

The 25 other theorems: 20 GENERAL (3 re-prove the up's: `circle`, `reflected_index`, `reflected_band` = `circle_readings`, `reflectBand_reflectBand`, `band_reflect`; 3 call the down's), 4 INSTANCE (`embedded`, `bare`, `projected` = the up's `sine_coeff` on bands {1, 2}, `fixture_energy` = III-09's illustrative numbers), 1 C (`real_coefficient`).

**The general construction and its instance** (A11 and B3 decided on file, not asked: the up's paragraph and the words cited there; the proof gate, the author, 3 December 2026: "Every single proof needs to be in the general case"; the author, 5 December 2026: "we can work on all the docs in the series", msg_1427, and "Our plan is to build all the docs here, … and do it completely autonomously", msg_1428). The top is an instance of `build_particle` (build-particle-overview c1), applied with the top's flavour index and sign: W, the complete CDF and DØ production events and the integral electric embeddings of charge 0 or ±1 (manifest `whole_preparations`); the electric share +2/3 in band 1 of a two-band whole of every integer charge m (T-V1, `embedded`); the reversal readings with two colour operations (T-V2). Class G moves (c1); `Quarks/Top/*` imports only general files and Mathlib, docstrings "Instance of"; T-SP, T-MARK, the 4 instance lemmas and both verdicts are worked examples. What marks the top's flavour sector is not yet understood (III-09, III-27): the instance takes the flavour index as chosen in the preparation.

## The four lists

**(a) Solvable now** (inputs on file; B3 answered, msg_1427 and msg_1428): a1 the words (PORT 3); a2 CU-P11's whole-turn clause and C-LIFT as AXIOM (up a2); a3 G and s_Q as the library holds them (up a3; s_Q answered on file, QVET_2 LIB-sQ); a4 the top's +2/3 as above, its holders cited; a5 the anti-top reading by reading, with its two colour operations; a6 the block on established physics; a7 the Collapse's workings set aside; the top's decay (III-20, III-32, T-ENDS's chain, the parent's survival) handed to `collapse-decay`; its odds read against `odds_eq_share_of_physical_volume` (the shares of `CollapseFromObservation.Chances.chance_eq_share`, UNTRACED premises); a8 the top's observations at every printed digit with labels (For Codex: sources); a9 the observed wholes stated as the manifest holds them (the author's msg_112 applied). **Total: 9.**

**(b) Not solvable without a hint:** A7, A5, in full under "For the author"; none new. A11 and B3 are decided on file and not asked (above). **Total: 2.**

**(c) Lean, in order** (cards):
- c1 GENERAL-MOVE (the top's part of quark-up c1). In: the 24 claims and 25 theorems as frozen (QS-17 `claims.json` hashes). Out: the 9 re-proofs replaced by calls of the up's closures; the 8 calls of the up's and the down's case files cite the general statements instead; the 4 shared Anti and share-reading statements, `share_real`, `share_joint` and `column_twice` proved once for the five flavours; `marks`, `continued_overlap` and the 8 detector and kinematic lemmas moved to files of mathematics. Pseudo: search `Patterns`, `Pilot`, `CollapseFromObservation`, `ParticlePatterns` and the five flavour files (call if found); else move unchanged; re-point the top closures. Test: top files import only general files, Mathlib and their targets; every hash unchanged; build, axioms, kernel replay. Freeze now: yes.
- c2 RELABEL (quark-up c2): the top's docstrings, III-33's "conditional on CU-P11". Freeze now: yes.
- c3 KERNEL: `Quarks.Top` replayed, 0 rejected (1 December, 11:30); still to replay what it imports: `Quarks.Up.Constants`, `Quarks.Up.Electric` (quark-up c3) and `Quarks.Down.Anti` (no replay log under `quarks\reports\`).
- c4 ANCHORS (quark-up c5): rerun the top's four Constants calls on the new edition; "species_number_fixed": false stays until a conversion is derived.
- c5 WIDEN: (i) T-ZERO and `real_coefficient` over the census's `topness_T` column for every classified whole; (ii) `signed_inverse` for every finite response matrix with nonzero determinant, the general form of III-27's equation for the number of events N_{dεB}. To state.
- c6 T-ENDS RESTATED: RP premise 2 (E² = D² + p²c²) and the momentum balance sit inside `restFrameEnergy` and `leptonEnergy`; state each as a named hypothesis with its label (IMPORT; OP-G2; momentum per MOMENTUM-1, not yet general). Touches general relativity: Claude. To state.
- c7 THE INSTANCE: quark-up c7 for the top (`Quarks.Top.Export` as its substitution into `build_particle`; A11 decided on file). Waits on build-particle-overview c1.
- c8 QS-18 (quark-up c8): the top's row. "the exact data will be provided with the output of lean proof Quarks.All.Table."
- c9 THIRDS (quark-up c9): no observed whole gives the top a route; a derivation (T1) first. To state.
**Total: 9.**

**(d) Set aside by the author's word.** d1 The Collapse's workings: the up's d1, with the author's words of 1 December 2026 quoted there. So the CE branch selection by the oscillator phase (III-15; III-01's `spinBranch`; Appendix C's "phase fraction \(1/2\) gives \(+\), \(7/8\) gives \(-\)") and "how the collapse picks the outcome and assembles the daughters" (`gaps.json`) leave. d2 Worked examples: the up's d2 and the author's words of 3 December 2026 quoted there. The top's: T-SP, T-MARK, the 4 instance lemmas, both verdicts (A11 decided), and the appendix's numbers (III-27's D = 10, d_b = 2, D_W = 4; III-28's stroke and pulse; III-01's prototype; III-31's Poisson example; E15's three modes). **Total: 2.**

## What exists and what must change (PORT)

1. **Form:** none in the template; no page ("no page folder", GH_B). **Approved prose:** none (searched "top quark|antitop|anti-top|topness|truth quark|heaviest quark" in both archives: only msg_883); nothing copied as approved.
2. **Carried:** the claims and Lean names; III-top's setup (the point laboratory at X = 0; the collider setup, where "Assigning a particular jet to a particular parent is an inference"), III-21's 41 rows, III-27, III-33 and the Appendix C and D rows, at their labels.
3. **Words:** Lean: "weights w and 1−w" (`Top/Wholes.lean`, `acceptedBin`): shares. The interval's L (`Xc … v L`) and the receipt's orbital "L=0" are not the L of the gate (G4 passes); the document writes L_Q and ℓ. III-top: the retired word for a boundary (Appendix C, four times; the receipt, twice): the causal boundary of a named frame, or drop; "a parent at rest", "its rest frame" (III-27): an observer on a platform beside the parent; "process" (four): the collapse, or the thing meant; the signed baryon reading: baryon number; "travelling particle" (III-21): an independently moving product. Numbers of detector events stay as written.
4. **Labels:** same as up PORT 4; III-33 writes both verdicts "conditional on CU-P11 and \(e=\kappa_Qs_q\)".
5. **G:** the top's Constants call `Quarks.Up.Constants` (G from `Fixes.torsion`); settled as CODATA 2022 "6.674 30(15) x 10-11 m3 kg-1 s-2"; c4.
6. **s_Q:** answered on file (QVET_2 LIB-sQ, msg_1047: "s is the unit fixed by Planck's action"); κ_Q as up PORT 6.
7. **Clocks, rulers, forces, momentum:** same as up PORT 7 to 9 (the gradients of an energy in `GravCoupling` and `ChargeCoupling` are IMPORT until rederived through the offset of the centre of the density); T-ENDS: c6.
8. **Odds and decay:** a7. **Retired:** nothing rests on the first paper; "RP" is the second paper (HINT or IMPORT until derived here). **Known false:** "PHYSICS_KNOWN_FALSE U-1 and U-2 are neither stated nor used" (receipt).
9. **Lean:** the gate table; QS-17 local only (public: QS-02A to QS-07, v1.2.0): publish after c1 to c3. **Physics derivations:** none; one for each Lean proof of the minimum set.

## Where this goes against established physics

| Premise (IMPORT, comparison only) | What the mathematics shows | What could decide |
|---|---|---|
| A fixed fractional charge per species; the top's charge read through t → bW | Same as up's first row; the top's 0.64 ± 0.08 is read through SM templates and the chain assignment | Charge-separated CDF and DØ samples, read without the chain (`gaps.json`) |
| A top decays before it forms a hadron (width "1.42+0.19-0.15" GeV; the census's "top decays before the strong interaction flips its spin") | No classified whole holds a top (T-ZERO); a lone ±2/3 share fails its whole-turn test; the parent's survival is not yet understood (no parent history law, III-32) | Sign-resolved decay-time distributions of independently tagged samples |
| The SM charged-current chain fixes the parents | One transverse recoil allows a continuum of parent energies (`recoil_minimum`); the hadron table has zero sensitivity to topness | Calibrated signed flavour association; lepton sign, energy, angle and recoil for both parents |
| Equal particle and antiparticle readings by CPT | Equal candidate energies from 𝒞 (T-PAIR); lifetimes not determined; readings as above | Sign-resolved rest-energy reductions and decay times |
| One proper clock for matter and antimatter (GR) | The jointly continued clock is a second clock for the antiparticle's wave; observations fix only ωk (receipt; T-JC): the burden is on the premise | An internal-interval reading on a tagged antiparticle beside a matter reference |
| Local Lorentz transformation (GR) | T-ENDS holds on RP premise 2, by name; at one place agreement is no result | Signed lepton-energy endpoints at independently supplied rest energies |
| Free fall alike (GR A2, A6); a change at the speed of light | Same as up's rows (the fall: Document 6, 3.5 (ii) and (iv); T-GC; A3.4) | As up |

**Secondary documents:** `III-top.md` (hints until rebuilt); the QS-17 reports; the packet UNI-13 and `top_charge_primary.json`; the manifest `Top.json`; `III-antimatter.md`, Particle-and-Antiparticle (v2.6.0); Baryon-Number-Constraints (v2.1.0); DECAY-C (`collapse-from-observation\reports\DECAY-C\`), for `collapse-decay`.

**For Codex** (passes both tests): a8, the top's listing values and the CDF and DØ primary samples at every printed digit; the pure mathematics of c1 and c5 (ii), frozen first.

## For the author

1. **(A7, already asked) "What small is."** Name one vibration now, or keep every length as a ratio for now? III-09 states every internal length of the top in a unit local to its own space; the answer fixes those lengths and the six quarks' joint table.
   Searched: "what small is|small is|registered vibration|one vibration|how small|minimum size"; found msg_864, msg_872, msg_1089, msg_1385 (5 December: "I'm not sure if we have a fundametal unit or floor for distance."); no vibration named.
   Catalog: searched "what small is a registered vibration fixes the lengths"; nearest: ANCHOR:AN-3 ("NOT YET REGISTERED"), MSG:864, OBJ:GEOMETRY:M3-e.
2. **(A5, already asked) The spin sixths.** Is the 1/6 (a) each quark's own turn-phase, the phases multiplying, or (b) a share of one spin wave of the whole? On file: the up's question 2 (no separate spin for one part over every subdivision of the whole into parts). The top's spin 1/2 on file is an IMPORT assignment; no observation on file tells (a) and (b) apart.
   Searched: "sixth|1/6|groups of three|thee together|spin of (the|a) quark"; found msg_927, msg_928, msg_666; msg_901 ("Let's go with what the math supports", before msg_927); none chooses.
   Catalog: searched "spin sixths each quark own turn phase or share of one spin wave"; nearest: MSG:901, Q04:A5, MSG:927.
