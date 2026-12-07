**State: DONE. Monday 7 December 2026, check from 04:02 PST, text from 04:30 PST (by `date`).** THEORY_COMMON read (and its read-first list: PREMISE_RULE, PROOF_GATE, PHYSICS_RULES items 7 to 14, the Iron Man protocol and WORDS.md by their headings); GR_PROMPT.md read. Template T2 of `specs\THEORY_STEP_BRIEFS.md`, that is template T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, its eight points in order, with the standing additions (unfounded objections; the minimum-chain audit; physics item 11's scope). **Verdict in one line:** the mathematics of DERIVE-TICK-LENGTH stands; of 38 statements, 22 AGREE, 14 AGREE AFTER CORRECTION, 2 DO NOT AGREE as written (the sentence that J× fails for every overlap set holding two action numbers; the sentence that msg_1491 shows TL-2 (b)); 19 corrections and 6 narrowings, the narrowings listed apart (section 8). My script `reviews\scripts\check_tick_length.py` prints 40 lines, all True; the deriver's script reproduces its 29 lines byte for byte. Lean (scratch only, `lake env lean`, no `lake build`): card TL2's statement compiles as written and is PROVED in scratch on the three standard axioms; card TL1's statement does not elaborate as written (`⟪K j, a l⟫` on `Fin 4 → ℝ`), and does with an explicit pairing. No sub-agent, no Codex. No file changed but this report, its scripts and the scratch folder. `GR\project\tools\check_words.py` on this file (04:34 PST): 0 in our own sentences, 0 in Lean names, 0 in quoted words. **Next:** the deriver or the controller applies the corrections (section 7); the minimum-chain audit and the pre-proof gate on TL1 and TL2 with corrections 13 and 14.

**Read** (about 2 400 lines; large files by headings and the named parts): the files the brief names, whole (`PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md`, `THEORY_COMMON.md`, T1 and T2 of both template files); `derive\DERIVE-TICK-LENGTH.md` whole; its script and output; cards TL1 and TL2 whole; `derive\DERIVE-SHARED-TICK-2.md` sections 1 to 6.3; `DERIVE-WINDOW-T.md` statements WT-3, WT-6, P16, NU-W4, NU-W6; `DERIVE-FOUR-DISTANCE.md` 7.2, 8.1 to 8.4, 9, 11.2; `DERIVE-EPSILON-FLOOR.md` EF-1, EA-1, 4.5 by heading; `object-collapse\derive\DERIVE-SHIFT-OVERLAP.md` state line, 5.2 to 5.6; the registry v0.11, section 2 whole; `AXIOM_STANDING_WAVES_v0.5.md` lines 1 to 65; card JT-1 (R081) and FD1 headers; `doc6\reference\CONSTANTS.md` row h; the author's archived words cited (section 5 below). Not opened: the first paper, any Downloads folder.

**Searches** (THEORY_COMMON 2a; each result read at its place):
- `Catalog: searched "the joint configuration of several bodies has a whole number of units of action"; nearest: MSG:1101, MSG:984, OBJ:COLLAPSE:X-8.`
- `Catalog: searched "which waves make their own trips domain of the standing wave axiom joint whole"; nearest: MSG:865, OBJ:COLLAPSE:X-8, AX:STANDING_WAVES:TRIP-DOMAIN.`
- `Catalog: searched "energy of the joint wave of overlapping bodies is the sum of the members energies no overlap energy"; nearest: SETTLED:the-odds-of-the-collapse-follow, DER:momentum/MOMENTUM_GENERAL:hbe3cdfce, Q04:C1.`
- `Catalog: searched "complete packet definition whole action composite of particles"; nearest: MSG:112, MSG:803, MSG:682.`
- `Catalog: searched "interference cross term between two particles waves on a common mode vanishes"; nearest: DERIVE-LOCAL-FACTOR:hb6f7ac70, h43023f3f, LF-4.`
- `Catalog: searched "joint action whole number product composition one action number"; nearest: MSG:902, MSG:901, REP:L:quarks/codex_out/RECON-S3.`
- With `--kind lean_theorem --kind lean_definition`: `"a sum of distinct exponentials that is constant in the placement has every coefficient zero"` (nearest `PastZero.exponential_support`: real exponentials with polynomial coefficients, not complex characters: not usable for TL1); `"weighted mean of whole numbers with positive weights is whole for every weights only if all equal"` (nearest `curved_odds_strictMono`, `decay_totals_kept`: unrelated); `"cross term of two members coefficients vanishes for every placement"` (nearest `CollapseFromObservation.no_single_wave`: JOINT's observed fibre, as the deriver says).
- `Catalog: searched "observed shortest time between registered collapses of one system timing of quantum jumps"; nearest: MSG:434, DER:objects-framework/DERIVE-T:DT-3, MSG:1241` (none an anchor of the tick); `OBSERVATIONS_v0.1.md`, `ANCHORS_v0.2.md` for "tick", "registration time", "minimum time": none.
- The archive (`git grep` in both archives) for "OVERLAP-ENERGY", "TRIP-DOMAIN", "D-JOINT", "complete packet", "joint whole": found as cited in section 3.

---

## 1. Verdicts, statement by statement

| # | Statement (place) | Verdict | Carrier of the verdict |
|---|---|---|---|
| 1 | TL-1 (a): the tick is the time part of the least-d zero, fixed by exactly two things, A_U and F (0 item 1; 4 (a)) | AGREE AFTER CORRECTION (corr. 1, 2) | V1-tie: at Δ = 2Ck every point of a zero segment is a least step; V2: F enters |
| 2 | TL-1 (b): inf time part ≤ t_k ≤ τ_U | AGREE | C\|t(X*)\| ≤ d(X*) ≤ Cτ_U |
| 3 | TL-1 (c): the two-mode class, both claims (4 (c)) | AGREE AFTER CORRECTION (corr. 1, 3) | V1-form, V1-slope, V1-ends; the boundary Δ = 2Ck is a tie |
| 4 | TL-1 (d): equality on P0 in F | AGREE; holds on a wider class (corr. 4) | zero set ℝ³ × Z(g) wherever every mode has one wave vector |
| 5 | TL-2 (a): J+ is J∪ with no cross pairing | AGREE (on SH's class, named as P6) | V3-identity |
| 6 | TL-2 (b): a whole joint action over PLACE forces every cross pairing to zero; then J∪'s pairing is J+'s | AGREE AFTER CORRECTION (corr. 5) and NARROWED (N2) | V3-extract, V3-distinct; Lean `cross_zero_iff_no_common_mode`; V3-no-space-moves |
| 7 | TL-2 (b): the class matters (TL-2b3) | AGREE | V4-X0+, V4-X0- |
| 8 | TL-2 (b): the second route, A3.1-J | AGREE | the energy cross sum is the action cross sum with each term times ω_K |
| 9 | TL-2 (c): J× whole with the amounts added in once at every spectrum and clock rate exactly when one action number (class statement) | AGREE | V5-construction (both signs), V5-product; Lean `tl2_trial`, proved |
| 10 | TL-2 (c): "J× fails for every overlap set holding two members of different action numbers" (5.3 last bullet) | DOES NOT AGREE as written; corrected in corr. 6 | V5-per-set: action numbers 1 and 3 at equal w give n× = 2; Lean `pointwise_reading_fails`, proved |
| 11 | TL-2 (d): the product at one place is not J× | AGREE AFTER CORRECTION (corr. 7) | V6-differ (every N); V6-zero-parity ("never zero" holds for even N only) |
| 12 | TL-2 (e) and the table 5.5 | AGREE AFTER CORRECTION (corr. 6) | as 9 and 10 |
| 13 | TL-3 (a): the J+ tick is the first zero of ν_U's characteristic function; ħ cancels | AGREE AFTER CORRECTION; NARROWED for motion (N1, corr. 8) | V7-mixture; V10 |
| 14 | TL-3 (b): floors (π/2)/ω̄_U and π/(2σ_U), attained; (Σφ_lE_l)t_k ≥ (h/4)Σn_l (in J+) | AGREE | V7-attained, V7-h4; corroboration V7 |
| 15 | TL-3 (c): N equal members: one member's step, every N | AGREE | identity of ν_U |
| 16 | TL-3 (d): the tick is no member's own step | AGREE (every N: corr. 9) | V8-d1, V8-d2, V8-everyN |
| 17 | TL-3 (e): J+ ticks where no member has a zero; need not tick | AGREE (every N: corr. 9) | V8-e; CHECK-WINDOW-T V8 (cited, and 1 + cz + (1 − c)z² has no root of modulus one for c in (0, 1)) |
| 18 | TL-3 (f): scaling by 1/λ | AGREE | characteristic function |
| 19 | TL-3 (g): the caps | AGREE | ω̄_U ≤ max_l φ_lω̄_l ≤ max_l φ_lE_cap,l/(n_lħ) |
| 20 | 6.2: J× tick min_l μ_l/φ_l; no order between the readings | AGREE | a product vanishes exactly where a factor does; V8-d1 |
| 21 | 0 item 7, 10 (QM-T): "each gap at least (π/2)/min(ω̄_U, σ_U)" for every overlap set | AGREE AFTER CORRECTION (corr. 10) | V9: a J× survivor ticks at π/W < 4π/(3W) |
| 22 | TL-4: one duration; each clock at its rate; 1/γ; the action of the tick one number | AGREE (corr. 11 on the label of A3.3) | V11-TL4 |
| 23 | TL-5: T_O = sup_k φ_O t_k | AGREE | WT-3 as fixed |
| 24 | TL-5: ε^A(k) = h/(4t_k) on R1; ε_O(k)φ_O t_k = h/4 | AGREE | WT-6 at n_l = 1; EA-1 |
| 25 | TL-5: ε^A(k) ≤ ħ·min(ω̄_U, σ_U) | AGREE AFTER CORRECTION (corr. 10: in J+) | V11-TL5; V9 |
| 26 | TL-6: no anchor on file; h/4 = 1.656 517 537 5 × 10⁻³⁴ J s exactly | AGREE | V11-TL6 (Fractions); CONSTANTS.md row h |
| 27 | 10, QM-T and GR-C: stop holding | AGREE AFTER CORRECTION (corr. 10, 12) | positive gap in both compositions |
| 28 | 10, QM-CONF: stops holding for every overlap set with two action numbers | AGREE AFTER CORRECTION (corr. 6) | V5-per-set, V5-motion |
| 29 | 10, QM-P | AGREE | TL-3 (a), SE-2 |
| 30 | 10, GR-L | AGREE | TL-4 |
| 31 | 10, RS and (F) | AGREE (cited SE-8, unchanged) | DERIVE-SHARED-TICK-2 SE-8 |
| 32 | 11, msg_1377 and msg_1374 | AGREE | premises listed; decides nothing |
| 33 | 11, msg_1466 | AGREE | the later msg_1483 leads; premises listed |
| 34 | 11, msg_1491: "TL-2 (b) is that ... not by a choice" | DOES NOT AGREE as written; corrected in corr. 13 | V4: without A1-J over the class the cross term survives at a whole action |
| 35 | 3, P14 and the law list: A1-J "new here" | AGREE AFTER CORRECTION (corr. 14) | TRIP-DOMAIN on file |
| 36 | 13, the minimum-chain audit, row TL-3 (b) "ONE-LINE" | AGREE AFTER CORRECTION (corr. 15) | `zero_energy_floor` is in scratch only; FD1 (ii) has two GAPs |
| 37 | Card TL1 | AGREE AFTER CORRECTION (corr. 16, 17; N3) | compile logs |
| 38 | Card TL2 | AGREE AFTER CORRECTION (corr. 18); PROVED in scratch | `tl2_trial`, three standard axioms |

The other lines of the document (sections 2, 9, 14, 15, 16, 17, 18) were read against these verdicts; section 16 takes corrections 1 and 6 (corr. 19).

---

## 2. Point 1 of the template: the premises, audited before any recomputation

**Labels.** Every premise of the table (section 3 of the derivation) carries a label; each was read against its source.
- P1 (OE-1), P2 (OE-2), P5, P7 to P10, P12, P13, P15, P17 to P23: right as labelled.
- P3 (NEAREST): AXIOM, right. The registry entry 2.2 ends: "How the collapse selects among least steps is out of scope (entry 2.1, msg_955)." The derivation does not carry that sentence into TL-1, and TL-1 (a) needs it at ties (corr. 1).
- P6 (SH): "DERIVED on SR and EVOL, with INT and LOC": right. SH's class is C-flat (one clock rate and one ruler over the places the wave covers), or C-still for pure-time steps (DERIVE-SHIFT-OVERLAP, state line, items 3 and 5.5). TL-2 (b) uses it over PLACE, whose space moves go to places of any clock rate (N2).
- P14 (A1-J): UNTRACED, right; "new here" is not: its question is on file as TRIP-DOMAIN (corr. 14).
- P16 (PLACE): DEFINITION of the class, right. Its rider "each move keeps the member's own action, energy, shares and pairing: DERIVED (JT-1, K1)" holds in the member's own units. A move to a place between which and the member's place the integral of f · dr is not zero changes the member's frequencies in A's units (A3.2, the bridge Γ = exp(−W/C²)), so it is not a unit phase per mode in A's units, which is what TL-2 (b)'s proof needs (N2).

**Uses of conservation.** A3.1 (through A3.1-J), A3.2, A3.4 (through OE-1): right. "A3.3: not used" is not quite right: TL-4 reads the overlap set's energy for an observer in motion as E^A/φ_O with φ_O = f_O/γ_O, which is `moving_observer_reads`, the moving form GR_PROMPT section 4 gives under A3.3 (corr. 11).

**What comes in silently** (the template's list):
- one number for the amount of energy carried between observers: none (every amount names its observer; TL-4 converts);
- zero divergence as a proof of conservation: none;
- general relativity's description of a region: none; the factors f and γ are the project's own (A3.2, `moving_observer_reads`);
- straightest paths: none;
- a delay in our own description: none (no "arrives", "travels", "late" in the file);
- a place singled out: none; L enters nothing;
- an older document used as a source: msg_31's paste is UNTRACED and nothing rests on it; DERIVE-C2's JOINT is UNTRACED and named.

**Law list.** Complete, with one addition: the registry's sentence on the selection among least steps (out of scope) is met at ties and belongs beside NEAREST (corr. 1).

---

## 3. Points 1 to 8 of the brief

### Point 1. The tick's definition, and "only the joint pairing and the step's frame set it": both directions

- **The definition** (t_k = the time part, in A's units, of the zero of A_U at which d_F is least) is the literal reading of registry 2.2 on J_U (NEAREST, OE-2, the literal reading η = 0). Right.
- **Direction 1: nothing else enters.** Given A_U and F, the zero set Z(A_U) and d_F are fixed, so the set of least-d zeros is fixed; separations enter no share in J+ and J× (SE-2), and in J∪ only through cross terms. Right, with two riders: C enters through d (the derivation says so in TL-6), and the literal reading fixes η = 0.
- **But "fixed" fails at ties.** The least-d zeros need not share one time part. In TL-1 (c)'s own class at Δ = 2Ck (with ω₁ = Ck, inside or on the boundary): d along the zero segment from (π/(2k), 0) to (0, π/Δ) has slope C − Δ/(2k) = 0, so **every point of the segment is a least step, with time parts filling [0, π/Δ]** (V1-slope, V1-tie, V1-tie-in-class). DERIVE-SHARED-TICK-2 SE-6 already has the same for a mode on the boundary (K16: "reaches its least d at every time part from zero to its pure-time floor"). Which least step the collapse takes is out of scope (registry 2.2, last sentence; entry 2.1). So A_U and F fix the tick exactly where the least-d zeros share one time part; at a tie they fix a set of time parts (corr. 1).
- **Direction 2: both enter.** A_U enters (TL-3 (f)). F enters too, shown here: in TL-1 (c)'s class with Δ > 2Ck, read in the frame moving at v = −2C²k/Δ, the zero lines are t′ = constant, so every zero is a pure-time zero and **the tick there is π/√(Δ² − 4C²k²), not π/Δ** (V2-lines, V2-frame). With Δ < 2Ck, in the frame moving at −Δ/(2k) every zero line is x′ = constant: the least step has time part 0 (V2-frame-zero). So "exactly two things" holds in both directions, with the tie rider. In that frame both modes have one wave vector, not zero: TL-1 (d)'s equality holds there too, which shows TL-1 (d) holds on a wider class than P0 (corr. 4).
- Which frame "moves with" a packet whose mean-momentum frame and the frame of its moving zero lines differ is part of NU-TL5 even for one packet; TL-1 (c)'s claims are stated in the mean-momentum frame, as the derivation says ("its mean wave vector is zero").

### Point 2. The two-mode class, both claims, exactly

- |A(x, t)| = |cos(kx + Δt/2)|, zeros on kx + Δt/2 = π/2 + mπ: exact (V1-form). Least d on them: min(π/(2k), Cπ/Δ), at the axis points: exact (V1-ends), because d is linear along each segment of a zero line between the axes and larger off it.
- **Claim 1** (the tick is not the least time part of a passing step): holds for every C, k > 0, ω₁ ≥ Ck and **Δ > 2Ck**: tick π/Δ while (π/(2k), 0) is a zero of time part 0. Exact.
- **Claim 2** (a step can have time part zero): holds for **Δ < 2Ck**: NEAREST's least step is (±π/(2k), 0). Exact.
- **At Δ = 2Ck** the derivation's "exactly when Δ > 2Ck" needs the tie (corr. 1 and 3): the pure-time point is then one least step among a segment of them.
- **Δ = 0**: no pure-time zero; every least step has time part 0. Exact.
- Both claims are statements about a class of joint pairings; the proof gate's "N bodies" is met by N identical members of the class at one clock rate in J+ (TL-3 (c)'s identity), which the text should say (corr. 3).

### Point 3. A1-J and A3.1-J: new, or derived by something on file? Is J∪ → J+ exact?

- **A1-J is UNTRACED, and its question is on file.** A1 is the standing-wave axiom ("Only standing waves exist ... J = n·s"). Which waves it is applied to is TRIP-DOMAIN, whose home is `AXIOM_STANDING_WAVES_v0.5.md`, "What this axiom does not settle": "Which waves make their own trips ... Which domain is physical is not yet understood" (also the Collapse file's row X-8; "'complete packet' has no definition", FORM gap 44, which the derivation cites). A1-J is TRIP-DOMAIN's question read on the joint configuration of an overlap set. The author's words there: msg_865 (30 November 2026): "The science can tell us, but we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future. There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave) can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea." And msg_902 (30 November 2026): "this probably explains why some particles can't exist on their own (they carry part of a standing wave if they do)." Both are HINTS about the parts of one body's whole wave; neither speaks of an overlap set of separate bodies, and neither derives A1-J. So: UNTRACED, not new; the derivation should cite TRIP-DOMAIN (corr. 14). The author's "The science can tell us" makes it a task for the mathematics, not a question for him.
- **A3.1-J is UNTRACED, as labelled.** A3.1 adds every form of energy once and keeps the complete amount the same at every moment. It does not say that the joint configuration holds no form beyond its members' own. That form is OVERLAP-ENERGY ("the amount the electric overlap holds, as a function of the arrangement": "not on file", DERIVE-LOCAL-FACTOR), which the derivation names as A3.1-J's rival. Nothing on file derives A3.1-J. In J+ the members' amounts add by A2 on the J+ packet (mathematics), so A3.1-J is a premise only for J∪ and J×.
- **The reduction J∪ → J+ is exact**, on the derivation's premises and on SH's class: with every cross term zero, Σ_K |b_K|² e^{iθ_K}/Q_U = Σ_l (Q_l/Q_U) p_l at every step and placement (V3-identity; TL-2b2). Two precisions:
  - for coefficients that are numbers, one per four-wavevector, "pairing zero on every common mode" is exactly "no two members occupy a common four-wavevector" (Lean scratch `cross_zero_iff_no_common_mode`, proved); the text should say so plainly (corr. 5);
  - the per-mode statement needs PLACE's space moves as unit phases, which SH's class C-flat gives. For an overlap set spread over places of different clock rate, the orbit of own time offsets and unit numbers alone forces only the sum of the cross terms over the modes of one frequency to vanish. That is enough for the pure-time pairing, so J∪'s pure-time pairing is J+'s, which is all TL-3 uses. The per-mode statement is not carried there (V3-no-space-moves: Q constant over that orbit while each mode's cross term is ±1; V3-pure-time-kept). Narrowing N2.

### Point 4. The floors, their being reached, the inequality

- t_k ≥ (π/2)/ω̄_U: `zero_energy_floor` on the J+ packet (cos u ≥ 1 − (2/π)(u + sin u) at u = ω t, with the imaginary part zero at a zero; V7-ML-inequality corroborates the inequality on a 50-digit grid). Right.
- t_k ≥ π/(2σ_U): Q-1 (ii) (arccos|A| ≤ σt). Right.
- Both reached together by N identical `duo` members at one clock rate, every N, every W (V7-attained). Right.
- (Σ_l φ_l E_l)·t_k ≥ (π/2)ħ·Σ_l n_l = (h/4)·Σ_l n_l: exact ((π/2)·h/(2π) = h/4, V7-h4).
- **These floors are J+'s.** For a J× survivor (one action number), duo(0, W) and the one frequency W/4, one unit each, one clock rate: J× ticks at π/W, below (π/2)/ω̄_U = 4π/(3W) and below π/(2σ_U) (V9-Jx-floor). Section 6.1 states the floors in J+, rightly; section 0 item 7, section 10 (QM-T) and TL-5's bound drop "in J+" (corr. 10). J×'s own floor is min_l μ_l/φ_l ≥ (π/2)/max_l φ_l min(ω̄_l, σ_l) (V9-Jx-own-floor), so QM-T and GR-C still stop holding in both readings, with the floor named for each.
- The Lean carriers named in the minimum-chain audit are not yet in a built root: `zero_energy_floor` lives in scratch only (`LEAN\patterns_codex2\check_derive_tick\CheckTick.lean`; `git grep` finds it nowhere in `LEAN\patterns`), and FD1 (ii) is an optional conjunct with two GAPs, "WRITE only if a page states the constant π²/4" (corr. 15).

### Point 5. The cross-observer readings, with registry 2.2's frame (msg_1485)

- TL-4 is right: one duration t_k between events that are the same for every observer (OE-1); member l reads φ_l t_k, any observer φ_O t_k; at one place a clock moving at γ across the platform reads 1/γ of the platform clock; (E^A/φ_O)(φ_O t_k) = E^A t_k (V11-TL4). This is msg_1485's "All values must be in units of the frame of reference that they're measured in" kept: each value is read in its own frame's units; the A's-units form is a conversion (the number test passes it).
- The energy reading for an observer in motion rests on `moving_observer_reads` (PROVED, review pending), as P9 says; the label line should say A3.3's moving form is used (corr. 11). This is not DERIVE-FOUR-DISTANCE 9 (d)'s setting (O reading a moving body's own step, where the product of energy and time is γ² times the kept number): there both readings are of the moving body's step; here the duration is between two events read on O's own clock.
- **Where the registry's frame bears on TL-3 (narrowing N1).** TL-3 builds ν_U with φ_l = f_l/γ_l: each moving member's own step is read along its own path (SE-4's one-time form, member by member). If J_U's step is read with one x in a frame in which member l moves, then member l's own pure-time zeros, read at a fixed place there, are at τ/γ_l, not γ_lτ (DERIVE-FOUR-DISTANCE 9 (b)). The two readings differ by γ_l² (V10-fixed-place, V10-along-path, V10-ratio). DERIVE-SHARED-TICK-2 [Fix C15] says NEAREST's d is not defined on file for per-member steps. So TL-3's "every motion" holds in the member-by-member reading, and NU-TL5 decides between the two. The derivation names NU-TL5 only for steps with a space part (corr. 8).

### Point 6. ε and T_O against DERIVE-EPSILON-FLOOR and DERIVE-WINDOW-T as fixed

- T_O = sup_k φ_O t_k: WT-3, as fixed ("T_O is U's tick read on O's own clock, T_O = sup_k φ_O(k)·t_k"). AGREE.
- ε^A(k) = (π/2)ħ/t_k = h/(4t_k) on R1: WT-6 as fixed gives each member registered at event k φ_lE_l ≥ (π/2)(Q_l/ħ)ħ/t_k; at n_l = 1 that is the derivation's floor, attained by a duo member whose own zero is at φ_l t_k. AGREE. On R2 there is no floor (NU-W4), and TL-5 says R1. In O's units ε_O(k)·φ_O t_k = h/4: EA-1 on platforms; for O in motion through `moving_observer_reads` (point 5). AGREE.
- Over a window, ε_O = inf_k h/(4φ_O t_k) = h/(4T_O): DERIVE-EPSILON-FLOOR's ε_O = (π/2)ħ/T_O = h/(4T_O) on REG-PURE at the literal reading (as fixed). Consistent.
- ε^A(k) ≤ ħ·min(ω̄_U, σ_U): in J+ (V11-TL5). For a J× survivor it fails: ε^A = ħW/2 > ħ·3W/8 = ħω̄_U in V9's class; there ε^A(k) ≤ ħ·max_l φ_l min(ω̄_l, σ_l) (corr. 10).

### Point 7. Physics item 8, each premise without softening

- **QM-T, GR-C (P-CONT):** stated as premises; the mathematics bears on them (a positive least gap between registered pure-time steps); no softening. Two corrections: the gap named is J+'s (corr. 10), and no deciding observation is named for this bullet (template point 6 asks for one): clocked registration sequences of one overlap set, or an observed registration floor at an event (TL-6: t_k = h/(4ε^A)); none on file (corr. 12).
- **QM-CONF:** stated as a premise; burden on it; deciding observation named. Its "every overlap set holding two members of different action numbers" is stronger than TL-2 (c) carries (corr. 6). The corrected statement is not weaker than what the mathematics shows: the class statement is kept whole, and the per-set statement is given exactly.
- **QM-P:** right, no softening.
- **GR-L:** right. The registration interval read by a local clock of one make depends on the clock rate at its place, while the make's own least step μ_l does not; deciding observation named (DERIVE-WINDOW-T 9 (1)).
- **RS and (F):** cited unchanged; right.

### Point 8. Cards TL1 and TL2: general, sound, the chance they can be proved

Scratch folder `LEAN\patterns_codex2\check_tick_length\`, compiled from `LEAN\patterns` with `lake env lean` (toolchain `leanprover/lean4:v4.37.0-rc1`):
- `TL1Raw.lean` (sha256 in section 11): the card's statement in its own notation. **Fails:** "failed to synthesize instance of type class Inner ℝ (Fin 4 → ℝ)" (`compile_tl1raw.log`). `Fin 4 → ℝ` carries the sup norm and no inner product (corr. 16).
- `TLStatements.lean`: exit 0. TL1 (i) and the share part of (ii), with an explicit pairing `pair4 K a = ∑ i, K i * a i`, elaborate (with `sorry`). `cross_zero_iff_no_common_mode` is proved. TL2's statement elaborates as written (with `sorry`). `pointwise_reading_fails` is proved (n = (1, 3), w = (1, 1), z = 2). `#check`: `linearIndependent_monoidHom : ∀ (G) [MulOneClass G] (L) [CommRing L] [IsDomain L], LinearIndependent L fun f => ⇑f` exists, and `AddChar.linearIndependent` needs `[Finite G]`, so it does not apply to the groups of placements (`compile_statements.log`).
- `TL2Proof.lean`: **card TL2's statement, as written, PROVED** (`tl2_trial`), "depends on axioms: [propext, Classical.choice, Quot.sound]" (`compile_tl2proof.log`). It uses the card's own construction (T = n_a + 1/2, the factors of its pseudo code), `linear_combination`, `mul_right_cancel₀` and a parity step (`omega`).

**TL1.** General: every N, every finite mode family, every coefficient family, any injective K; Fin 4 is the allowed case of one time and three distance coordinates (Fin d would cost nothing). Sound: (i) is true. The characters (a, α) ↦ e^{i(⟨K_j, a_m − a_l⟩ + α_m − α_l)} for ordered pairs l ≠ m are distinct (the α slot separates pairs, injectivity of K separates modes) and none is trivial (V3-distinct, at N = 3 with 18 characters). Dedekind's lemma then gives (i). Narrower than its derivation: finite mode families only (N3). (ii) uses θ and p_l, which the card does not define (corr. 17). **Chance: LIKELY**, of medium effort. The GAP the card names is closed by `linearIndependent_monoidHom` on `Multiplicative ((Fin N → Fin 4 → ℝ) × (Fin N → ℝ)) →* ℂ`; the work is building each character as a monoid hom and showing distinctness.

**TL2.** General: every N > 0, every action numbers, every positive factors; no number in a hypothesis. Sound and proved in scratch. One false remark in its pseudo code (corr. 18). **Chance: PROVED** (scratch; the writer may take `tl2_trial` as its route). Its reading is the class statement; the per-set reading is false (V5-per-set) and must not be drawn from it (corr. 6).

Both cards: G1 (HOLD for placement: no page or SPEC states C28's narrowing yet), G2 (searched, section 0: nothing on file states either), G4, G5, G8 pass. G6 for TL1 holds for finite families; G7: needed only once a page states TL-2 (b), (c).

---

## 4. Point 2 of the template: recomputation (my own script)

`reviews\scripts\check_tick_length.py` (sha256 `cbcdc79fd6d4a7e02534229db579acd76d5729c57b527d0326436be0a43c17c0`), run as `python -I -B -X utf8 check_tick_length.py`: exit 0, **40 lines, all True** ("ALL True 40"); output `check_tick_length_output.txt` (sha256 `9c98d7b063e19470611e090e3f5d1898f73b1dbc8057060d0959dce9ad0395fc`). Every line is exact or symbolic (sympy, Fractions) except two marked CORROBORATION (mpmath, 50 digits; not load bearing): V7-corroboration (92 near-zeros of random frequency laws, least mean·t/(π/2) and σ·t/(π/2) = 0.99937052, within the grid tolerance 10⁻³) and V7-ML-inequality. Lines V1 to V11 are named where used above.

The deriver's script (`derive\scripts\tick_length_checks.py`, sha256 `a4e3bbb8…3c0b` as the derivation states) was rerun in my scratchpad: its 29 lines reproduce its stored output byte for byte (sha256 `625e5834…23b9`). Its lines TL-2b-identity and TL-2b-fourier use fixed integer wave vectors (1, 2, 0) and frequencies (3, 5, 0). They check an identity that holds for all values, so they are checks, not carriers; my V3 lines check the same with three members.

h/4: 6.626 070 15 × 10⁻³⁴ J s (SI defining value, exact; `doc6\reference\CONSTANTS.md`: "the Planck constant h is 6.626 070 15 × 10–34 J s,") divided by 4 is 1.656 517 537 5 × 10⁻³⁴ J s exactly (V11-TL6, Fractions, every digit). No other load-bearing number in the derivation.

---

## 5. Points 3 to 8 of the template

**3. The instance requirement, line by line.** The derivation has no worked example (G8: W = 0, T = 0); each member of its script is a member of a class stated with symbols, used as a witness or a counterexample. Under PROOF_GATE 5a a general counterexample covers N bodies. TL-1 (c) is met by N identical members (corr. 3). TL-3 (d) and (e) hold for every N ≥ 2 (N − 1 copies of the first member with one unit each and the second with N − 1 units leave ν_U unchanged, V8-everyN). TL-2b3 holds for every N (added members that occupy neither shared mode change no cross term). TL-2 (d) holds for every N ≥ 2 in "differ", and for even N only in "never zero" (V6). Corrections 3, 7, 9.

**4. Strength.** Stronger than the carrier: TL-1 (a) at ties (corr. 1); the per-set J× sentences (corr. 6); the floors' scope (corr. 10); TL-3's "every motion" (N1); TL-2 (b) over PLACE off C-flat (N2); the msg_1491 line (corr. 13). Weaker than the carrier: TL-1 (d) holds on a wider class (corr. 4); TL-2 (d), TL-3 (d), (e) hold for every N (corr. 7, 9). A condition dropped: TL-3 (b)'s "in J+" in section 0 item 7, section 10 and TL-5 (corr. 10). A hypothesis unnamed: the registry's out-of-scope selection at ties (corr. 1).

**5. The author's words.** `reviews\scripts\check_tick_length_quotes.py` (sha256 `c0684d83…4dc4de`; output `82a19033…df67`) searched every double-quoted string on every line that names a message, in the archive files of the messages named: 42 found. Of the 16 not found in the named files, 14 are catalog search strings, the brief's or the session's words, the registry's sentence (line 63), or an objection's text. Two were read by eye and are exact: msg_1480's (the archive file is `msg_1479_1480_...`, which the script indexes under 1479 only) and msg_1384's elided quotation (". . ." in place of ", we can call it F."). Every quotation of the author is exact. The difference the derivation reports against his words (section 11) is handled with premises listed, except msg_1491 (corr. 13).

**6. Physics item 8.** Section 3, point 7 above.

**7. The pull, in both directions.**
- "Cannot" conclusions:
  - TL-2 (c)'s "its joint action cannot be a whole number of ħ at every spectrum while its energy is the members' amounts added in once" rests on PROD, A1-J, A3.1-J and the renormalisation of Q× (all named, none general relativity's description); right as a class statement, overstated per set (corr. 6).
  - "No raw observation on file fixes the tick's value": searched again (section 0), right.
- Sentences of the author called shown: msg_1480, msg_1483, msg_1473, msg_1485 and msg_1466 (identical members) are derived where they enter. msg_1491 is put in by hand: it answered the comparison of a wave with its own shifts (registry 2.7: "to whether that means at every single place or summed over the whole wave"), not the members' mutual cross terms, and TL-2 (b)'s vanishing rests on A1-J, a reading (corr. 13).

**8. Both directions of each claimed equivalence; attempts to break each.**
- TL-2 (b): ⟸ by the identity; ⟹ by the characters (V3-extract, V3-distinct). Tried to break it with an orbit without space moves: the per-mode statement breaks (V3-no-space-moves), the pure-time pairing does not (N2).
- TL2: both directions proved in Lean scratch. Tried per set: breaks (V5-per-set).
- TL-1's "exactly when Δ > 2Ck": broken at the boundary by the tie (V1-tie).
- TL-1's "exactly two things": both directions shown, F by V2.
- The floors' generality: broken in J× (V9).
- TL-3's motion clause: two readings, γ_l² apart (V10).

---

## 6. The document's unfounded objections (section 14), audited, and additions

Each of objections 1 to 11 is answered at the place named; the answers hold, with these riders:
- 3: the answer holds at ties too, which strengthens it;
- 4: in J∪ the answer holds per mode on C-flat, and for pure-time steps everywhere (N2);
- 9: the answer holds in J+;
- 11: A1-J's question is TRIP-DOMAIN (corr. 14).

Additions for the next reviewer:

12. *"The two-mode class is one packet, not N bodies."* N identical members of the class at one clock rate give that joint pairing in J+ (TL-3 (c); corr. 3).
13. *"Card TL2's factor w_b can be negative."* Its numerator is |TS − R| + (TS − R) + 1/2 ≥ 1/2 and its denominator n_b − n_a − 1/2 ≥ 1/2 (V5-card-numerator; `tl2_trial` proves the whole statement).
14. *"A3.1 already says the joint energy is the members' sum."* A3.1 adds every form once. Whether the joint configuration holds a form beyond the members' own is OVERLAP-ENERGY, not on file (section 3, point 3).
15. *"h/4 is rounded."* It is exact: 1.656 517 537 5 × 10⁻³⁴ J s (V11-TL6).
16. *"A shared tick read at 1/γ contradicts DERIVE-FOUR-DISTANCE's γ."* Both hold: γ along the moving body's own path, 1/γ for a moving clock at one place (TL-4; DERIVE-FOUR-DISTANCE 9 (a), (b)). What NU-TL5 leaves open is which one ν_U takes (N1).

Founded objections (findings, not unfounded): corrections 1, 6, 10, 13 and narrowings N1, N2.

---

## 7. Corrections (id, place, old words, new words, why)

1. **Ties in TL-1.**
   - Section 0 item 1. Old: "So it is fixed by exactly two things: **the function A_U** (the composition and every member's shares, four-wavevectors and clock rate) **and the frame in which d is read**." New: "Where the least-d zeros of A_U in F share one time part, it is fixed by exactly two things: **the function A_U** (the composition and every member's shares, four-wavevectors and clock rate) **and the frame in which d is read** (with C in d and the literal reading η = 0). Where they do not, A_U and F fix the set of their time parts, and which least step the collapse takes is out of scope (registry 2.2, last sentence; entry 2.1): in TL-1 (c)'s class at Δ = 2Ck every point of the zero segment from (π/(2k), 0) to (0, π/Δ) is a least step (CHECK-TICK-LENGTH V1-tie; DERIVE-SHARED-TICK-2 SE-6, K16)."
   - Section 4 (a). Old: "**(a) What fixes it.** t_k is a function of A_U and F only." New: "**(a) What fixes it.** Where the least-d zeros share one time part, t_k is a function of A_U and F only; at a tie A_U and F fix the set of the least-d zeros' time parts, and the choice among them is out of scope (registry 2.2, entry 2.1)."
   - Section 16. Old: "Nothing else sets it: not the distance between the bodies, not any observer, not a window." New: "Where the smallest steps all have one time part, nothing else sets it: not the distance between the bodies, not any observer, not a window; where several smallest steps have different time parts, which one the collapse takes is outside what we derive."
   - Section 3, NEAREST row, add: "the selection among least steps out of scope (registry 2.2, last sentence)".
   - Why: V1-tie; registry 2.2's last sentence.
2. **F enters, shown.** Section 4 (a), after "No window enters.", add: "Both enter: in TL-1 (c)'s class with Δ > 2Ck the tick is π/Δ in the packet's mean-momentum frame and π/√(Δ² − 4C²k²) in the frame moving at −2C²k/Δ (CHECK-TICK-LENGTH V2-frame)." Why: the brief's "both directions"; it carries "exactly two" in the direction the derivation does not show.
3. **The boundary of the two-mode class, and N bodies.** Section 4 (c). Old: "The pure-time point is NEAREST's choice exactly when Δ > 2Ck (line TL-1-class)". New: "The pure-time point is NEAREST's only least step exactly when Δ > 2Ck (line TL-1-class); at Δ = 2Ck every point of the segment between the two axis points is a least step (CHECK-TICK-LENGTH V1-tie)". At the end of (c) add: "The class covers N bodies: N identical members of it at one clock rate have this J_U pairing in J+ (TL-3 (c))." Why: V1-tie; PROOF_GATE 5a.
4. **TL-1 (d) on a wider class.** Section 4 (d). Old: "**(d) Equality.** On every joint pairing that is P0 in F," New: "**(d) Equality.** On every joint pairing whose occupied modes all have one wave vector in F (P0 in F is its case with the wave vector zero; |A_U| then depends on time alone)," Why: with one wave vector k₀, A_U = e^{i⟨k₀, x⟩}g(t), so Z(A_U) = M³ × Z(g) and the least d is at (0, τ_U); V2's frame is a member. Not weaker; stronger.
5. **What TL-2 (b)'s conclusion says, plainly.**
   - Section 5.2, after "exactly when every two members' coefficients have pairing zero on every common mode", add: "(for coefficients that are numbers, one per four-wavevector: exactly when no two members occupy a common four-wavevector; Lean scratch `cross_zero_iff_no_common_mode`)".
   - In "What it says about SUP". Old: "SUP with A1-J holds for an overlap set only where no two of its members' coefficients pair on a common mode of M3,1. An overlap set in which two members do (two bodies whose waves share a mode with coefficients of nonzero pairing)". New: "SUP with A1-J holds for an overlap set only where no two of its members occupy a common mode of M3,1. An overlap set in which two members do (two bodies whose waves occupy one four-wavevector)".
   - Why: conj(c^l_K)c^m_K = 0 ⟺ c^l_K = 0 or c^m_K = 0; exact, not weaker.
6. **J× per overlap set.**
   - 5.3, last bullet. Old: "So, on A1-J and A3.1-J, **J× fails for every overlap set holding two members of different action numbers**, and where it holds its joint action is nħ, one member's, not Σ_l n_lħ." New: "So, on A1-J and A3.1-J, **J× holds at every spectrum and clock rate of its members exactly when they all carry one action number n, and then its joint action is nħ, not Σ_l n_lħ.** For one overlap set it holds exactly where n× = Σ_l n_lw_l/Σ_l w_l is a whole number. Two different action numbers can give one (1 and 3 at equal factors give 2: CHECK-TICK-LENGTH V5-per-set, Lean `pointwise_reading_fails`). Read at every configuration of the set's history, J× fails wherever the factors w_l = φ_lω̄_l move so that n× moves (∂n×/∂w_a = (n_a − n×)/Σ_l w_l; for two members, at every change of w_a/w_b: V5-motion)."
   - Section 0 item 2 (e). Old: "J× survives only for overlap sets whose members all carry one action number." New: "J× survives at every spectrum and clock rate only for overlap sets whose members all carry one action number; for one overlap set, exactly where n× is whole."
   - Line 1, "Answer in one line". Old: "the product J× survives only for overlap sets whose members all carry one action number". New: "the product J× survives at every spectrum and clock rate only for overlap sets whose members all carry one action number (for one set, where n× is whole)".
   - 5.5 table, PROD row. Old: "holds exactly where every member carries one action number". New: "holds at every spectrum and clock rate exactly where every member carries one action number; for one set, where n× is whole".
   - 5.5, bold sentence. Old: "except PROD for overlap sets of one action number." New: "except PROD where n× is whole (at every spectrum and clock rate: overlap sets of one action number)."
   - Section 0 item 7. Old: "stops holding as the joint configuration of every overlap set whose members carry two different action numbers, on A1-J and A3.1-J." New: "stops holding, on A1-J and A3.1-J, as the joint configuration of the class of overlap sets holding two different action numbers (at some spectrum and clock rate), and of every such set at every configuration where n× is not whole."
   - Section 10, QM-CONF. Old: "**Stops holding** as the joint configuration of every overlap set holding two members of different action numbers, on A1-J and A3.1-J (TL-2 (c)): its joint action cannot be a whole number of ħ at every spectrum while its energy is the members' amounts added in once." New: "**Stops holding**, on A1-J and A3.1-J (TL-2 (c)), as the joint configuration of the class of overlap sets holding two members of different action numbers: its joint action cannot be a whole number of ħ at every spectrum and clock rate while its energy is the members' amounts added in once; for one such set it stops holding at every configuration where Σ_l n_lw_l/Σ_l w_l is not whole."
   - NU-TL3 (section 12). Old: "**NU-TL3. For overlap sets whose members all carry one action number: J+ or J×.**" New: "**NU-TL3. For overlap sets at configurations where n× is whole (at every spectrum and clock rate: those whose members all carry one action number): J+ or J×.**"
   - Section 16. Old: "The product form (the one standard quantum mechanics uses) works only when every member carries the same number of units of action." New: "The product form (the one standard quantum mechanics uses) works for every arrangement of a group only when every member carries the same number of units of action; for one group in one arrangement it works when a certain average of the members' units comes out whole."
   - Why: V5-per-set (computation: (1·1 + 3·1)/(1 + 1) = 2); the proof of 5.3 shows the class statement only.
7. **TL-2 (d) for every N.** 5.4, after "(line TL-2d)." add: "For N members of the class, every N ≥ 2, the product at one place has shares C(N, j)²/C(2N, N), different from J×'s C(N, j)/2^N; it never vanishes where J× does for even N, and vanishes with it at π/W for odd N (CHECK-TICK-LENGTH V6-differ, V6-zero-parity). The statement 'the product at one place is not J×' holds for every N." Why: PROOF_GATE 5a; the "never zero" clause holds for even N only (Σ_j (−1)^j C(N, j)² = 0 for odd N).
8. **NU-TL5 widened.** Section 12, item 5. Old: "The tick's time part on steps with a space part depends on it (TL-1)." New: "The tick's time part on steps with a space part depends on it (TL-1), and so does how a moving member enters ν_U on pure-time steps. Read member by member (SE-4: each member's step along its own path), it enters at φ_l = f_l/γ_l. Read with one x in a frame in which member l moves, its own pure-time zeros at a fixed place are at τ/γ_l there (DERIVE-FOUR-DISTANCE 9 (b)). The two differ by γ_l² (CHECK-TICK-LENGTH V10)." Why: V10; DERIVE-SHARED-TICK-2 [Fix C15].
9. **TL-3 (d), (e) and TL-2b3 for every N.**
   - 6.1 (d), at its start, add: "For every N ≥ 2 (N − 1 copies of the first member below with one unit of action each and the second with N − 1 units leave ν_U as it is: CHECK-TICK-LENGTH V8-everyN):"
   - 6.1 (e), the same.
   - 5.2's TL-2b3 bullet, add: "Members added that occupy neither shared mode change no cross term: the statement holds for every N ≥ 2."
   - Why: PROOF_GATE 5a.
10. **The floors and ε's bound are J+'s.**
    - Section 0 item 5. Old: "With TL-3, **ε^A(k) ≤ ħ·min(ω̄_U, σ_U)**." New: "With TL-3, in J+: **ε^A(k) ≤ ħ·min(ω̄_U, σ_U)**; in J× (overlap sets of one action number) ε^A(k) ≤ ħ·max_l φ_l·min(ω̄_l, σ_l)."
    - Section 8. Old: "**With TL-3 (b): ε^A(k) ≤ ħ·min(ω̄_U, σ_U)** (line TL-5)". New: "**With TL-3 (b), in J+: ε^A(k) ≤ ħ·min(ω̄_U, σ_U)** (line TL-5); in J×, ε^A(k) ≤ ħ·max_l φ_l·min(ω̄_l, σ_l), since t_k = min_l μ_l/φ_l and μ_l ≥ (π/2)/min(ω̄_l, σ_l)".
    - Section 0 item 7. Old: "the registered moments are one sequence, each gap at least (π/2)/min(ω̄_U, σ_U)." New: "the registered moments are one sequence, each gap at least (π/2)/min(ω̄_U, σ_U) in J+, and at least (π/2)/max_l φ_l·min(ω̄_l, σ_l) in J× (overlap sets of one action number)."
    - Section 10, QM-T. Old: "each gap at least (π/2)/min(ω̄_U, σ_U) in A's units (TL-3 (b))". New: "each gap at least (π/2)/min(ω̄_U, σ_U) in A's units in J+ (TL-3 (b)), and at least (π/2)/max_l φ_l·min(ω̄_l, σ_l) in J× (6.2)".
    - Why: V9 (J× of duo(0, W) and the one frequency W/4, one unit each: tick π/W < 4π/(3W) = (π/2)/ω̄_U). The verdict "stops holding" is kept in both compositions.
11. **A3.3's use.** Section 3, "Uses of conservation". Old: "A3.3: not used." New: "A3.3: its moving form only, through `moving_observer_reads` (an observer in motion reads every amount at γ/f), in TL-4's energy reading E^A/φ_O for O in motion." Why: GR_PROMPT section 4 gives `moving_observer_reads` under A3.3.
12. **QM-T: the deciding observation.** Section 10, QM-T bullet. Old: "The burden is on the premise that registration can occur at any moment." New: "The burden is on the premise that registration can occur at any moment. The observation that could decide: clocked registration sequences of one overlap set (gaps below the floor would refute the floor), or an observed registration floor at an event (with WT-3 and R1, t_k = h/(4ε^A), TL-6); none is on file." Why: template point 6.
13. **msg_1491.** Section 11. Old: "**msg_1491 ("the interference is just a natural consequence of the math"):** TL-2 (b) is that: on A1-J the members' mutual interference terms vanish by the mathematics of the class, not by a choice." New: "**msg_1491 ("the interference is just a natural consequence of the math"):** his answer on registry 2.7's comparison of a wave with its own shifts (at every place or summed), which DERIVE-SHIFT-OVERLAP 5.1 and 5.2 settle. It was not asked about the members' mutual cross terms, and it is not a hint on them. TL-2 (b)'s vanishing of those terms is the mathematics of the class given A1-J (UNTRACED) and SUP (UNTRACED); without A1-J over the class they survive (TL-2b3)." Why: DOES NOT AGREE as written, computation V4 (a whole joint action 3ħ or ħ with the cross term ±ħ); the registry's record of the question msg_1491 answered.
14. **A1-J's question is on file.**
    - Section 3, P14. Old: "UNTRACED, new here (a reading of A1; whether J_U is "a complete packet" is not on file)". New: "UNTRACED; TRIP-DOMAIN's question read on the joint configuration (which waves make their own trips: home `AXIOM_STANDING_WAVES_v0.5.md`, 'What this axiom does not settle', 'Which domain is physical is not yet understood'; the Collapse file's X-8). The author's words there, msg_865 and msg_902, are HINTS about the parts of one body's whole wave and do not speak of an overlap set; whether J_U is 'a complete packet' is not on file ('complete packet' has no definition, FORM gap 44)".
    - Law list row "A1-J | UNTRACED, new". New: "A1-J | UNTRACED (TRIP-DOMAIN read on J_U)".
    - Section 12 NU-TL2, add: "(A1-J is TRIP-DOMAIN's question for an overlap set; the author on the domain, msg_865: 'The science can tell us')".
    - Why: section 3, point 3.
15. **The minimum-chain audit, row TL-3 (b).** Section 13. Old: "| TL-3 (b) (floors) | ONE-LINE | `zero_energy_floor` on the J+ packet; Q-1 (ii) (card FD1) on ν_U's phase law |". New: "| TL-3 (b) (floors) | ONE-LINE once its carriers are in a built root | `zero_energy_floor` on the J+ packet (today in scratch only, `patterns_codex2\check_derive_tick\CheckTick.lean`); Q-1 (ii) on ν_U's phase law (card FD1 (ii): an optional conjunct with two GAPs, 'WRITE only if a page states the constant π²/4'; a page stating π/(2σ_U) makes it WRITE) |". Why: `git grep` of `LEAN\patterns`; card FD1, line 10.
16. **Card TL1: the pairing.** Inputs. Old: "`b a α j = ∑ l, c l j * exp (I * (⟪K j, a l⟫ + α l))`". New: "`b a α j = ∑ l, c l j * exp (I * ((∑ i, K j i * a l i + α l : ℝ) : ℂ))` (any nondegenerate pairing of a four-wavevector with a placement serves; or `K j`, `a l` in `EuclideanSpace ℝ (Fin 4)`)". Mathlib lemmas. Old: "the linear independence of characters (`linearIndependent_monoidHom`, or an `AddChar` form): GAP to locate (name not checked here; MEDIUM: ...)". New: "`linearIndependent_monoidHom` (checked: G any `MulOneClass`, L a domain), applied to the characters as monoid homs `Multiplicative ((Fin N → Fin 4 → ℝ) × (Fin N → ℝ)) →* ℂ`; `AddChar.linearIndependent` needs `[Finite G]` and does not apply (MEDIUM: building each character and showing the distinctness)". Why: `compile_tl1raw.log` ("failed to synthesize ... Inner ℝ (Fin 4 → ℝ)"); `compile_statements.log`.
17. **Card TL1: (ii) names undefined objects.** Output (ii). Add the definitions: "`θ j X := pair4 (K j) X` (the phase of mode j at the step X, the sign of the derivation's convention), `p l X := (∑ j, ‖c l j‖ ^ 2 * exp (I * θ j X)) / ∑ j, ‖c l j‖ ^ 2`". Why: the card uses θ and p l without defining them; with them, (ii)'s share part elaborates (`whole_joint_action_forces_side_by_side_ii`, scratch).
18. **Card TL2: positivity remark.** Pseudo code, step 3. Old: "check `0 < w b` (numerator ≥ |T S − R| + 1/2 > 0, denominator ≥ 1/2)". New: "check `0 < w b` (numerator = |T S − R| + (T S − R) + 1/2 ≥ 1/2 > 0; denominator ≥ 1/2)". Add to Test case: "proved in scratch as written (`LEAN\patterns_codex2\check_tick_length\TL2Proof.lean`, `tl2_trial`, three standard axioms)". Why: where TS − R < 0 the numerator is exactly 1/2 (V5-card-numerator).
19. **Section 16 (for the author) and the summary lines** take corrections 1, 6 and 10 in the same words (places listed under each).

---

## 8. Narrowings, listed apart (physics item 9: what, where, why)

Each is a place where a sentence of the derivation says more than its carrier; the corrected sentence says exactly what the mathematics shows. Nothing the mathematics shows is dropped.

- **N1. TL-3's motion clause.**
  - What: "every clock rate and motion" becomes "every clock rate; members in motion relative to one another read member by member, as SE-4 reads them (φ_l = f_l/γ_l); read with one x in a frame where a member moves, it enters ν_U differently (NU-TL5)".
  - Where: section 0 item 3 "(TL-3; every N, every spectrum, every clock rate and motion)"; 6.1's statement "every N, every spectrum, every clock rate and motion".
  - Why: V10 (the two readings of a moving member's pure-time zeros differ by γ_l²); DERIVE-SHARED-TICK-2 [Fix C15] (NEAREST's d is not defined on file for per-member steps).
  - Which premise of general relativity a stronger wording would assume: none. The open point is our own frame of J_U, the author's registry entry 2.2 (msg_1485).
- **N2. TL-2 (b) per mode over PLACE.**
  - What: the per-mode statement (i) holds over PLACE where every space move keeps each member's clock rate and rulers (SH's class C-flat). For an overlap set spread over places of different clock rate, the orbit of own time offsets and unit numbers gives the pure-time statement (J∪'s pure-time pairing is J+'s), which is all TL-3 uses; the per-mode statement is not carried there.
  - Where: section 2, PLACE ("every member at every place of M3,1 ... Each such move multiplies every coefficient of the member by a unit phase"); 5.2's statement and proof.
  - Why: a move across a nonzero integral of f · dr changes the member's frequencies in A's units (A3.2, the bridge), so it is not a unit phase per mode in A's units; DERIVE-SHIFT-OVERLAP's class; V3-no-space-moves, V3-pure-time-kept.
- **N3. Card TL1's class.**
  - What: TL1 carries finite mode families; the derivation's continuous mode law (any mode measure) rests on its prose step (the uniqueness of the Fourier–Stieltjes transform), not on the card.
  - Where: card TL1, Inputs ("a finite type `ι` of modes"); derivation 5.2 ("for a continuous mode law ...").
  - Why: `[Fintype ι]`. To close it: a measure form of the card, or the derivation saying which part the card carries.
- **N4 (corr. 1).** "Fixed by exactly two things" becomes "where the least-d zeros share one time part". Section 0 item 1, 4 (a). Why: V1-tie.
- **N5 (corr. 6).** "J× fails for every overlap set holding two members of different action numbers" becomes the class statement plus the exact per-set condition. 5.3, 0 item 2 (e), 0 item 7, 5.5, 10, 12, 16. Why: V5-per-set.
- **N6 (corr. 10).** The floors (π/2)/min(ω̄_U, σ_U) and ε^A ≤ ħ·min(ω̄_U, σ_U) carry "in J+", with J×'s own floor beside them. 0 items 5 and 7, 8, 10. Why: V9.

---

## 9. What is not yet understood (exact statements; nothing offered to close them)

1. The frame of J_U's step (NU-TL5, widened by corr. 8): whether a moving member enters ν_U at f_l/γ_l (its step along its own path) or as read at one place of a frame in which it moves.
2. For an overlap set spread over places of different clock rate: whether A1-J over the moves that change a member's clock rate forces the per-mode statement (i). The cross terms would need the members' frequencies in A's units as functions of place (the bridge); not computed here.
3. A1-J (TRIP-DOMAIN for the joint configuration) and A3.1-J (OVERLAP-ENERGY), as the derivation's NU-TL2 says.
4. At a tie of least steps, which one the collapse takes is out of scope (registry 2.1, 2.2): this is the author's boundary, not a gap.

---

## 10. For the author (told, not asked; plain words; not load bearing)

No question: each open point is on file, and the author's words on the domain of whole units, "The science can tell us" (msg_865), make A1-J a task for the mathematics. Searched: "joint whole number of units", "which waves make their own trips", "overlap energy", "complete packet", "joint action product one action number", "shortest time between registered collapses" (catalog lines in the header); the archive for "TRIP-DOMAIN", "D-JOINT", "OVERLAP-ENERGY". Found: TRIP-DOMAIN (home `AXIOM_STANDING_WAVES_v0.5.md`), msg_865, msg_902, OVERLAP-ENERGY (DERIVE-LOCAL-FACTOR), none of which settles A1-J or A3.1-J.

What the check narrows, so that you are told (physics item 9):
- **(a)** Where two different smallest steps of the group are equally short but differ in their time, the tick is one of them, and which one is the collapse's own choice, outside what we derive.
- **(b)** The product form is ruled out for a group with different units of action only across arrangements: in one arrangement it can still come out whole (units 1 and 3, equally weighted, give 2). It fails as soon as the members' clock rates or motions shift that average.
- **(c)** The lower bounds on the tick through the group's average frequency and spread hold for the side-by-side form. The product form has its own lower bound, through the members' own frequencies.
- **(d)** How a fast-moving member's frequencies enter the tick depends on the frame in which the group's step is read. That is the open frame question, now shown to matter on pure-time steps too.
- **(e)** The side-by-side result per mode is shown where moving a member does not change its clock rate. Elsewhere it is shown for the pure-time steps that set the tick.

---

## 11. Files

- This report: `TR\docs\objects-framework\reviews\CHECK-TICK-LENGTH.md`.
- Scripts: `TR\docs\objects-framework\reviews\scripts\`:
  - `check_tick_length.py` (sha256 `cbcdc79fd6d4a7e02534229db579acd76d5729c57b527d0326436be0a43c17c0`) with `check_tick_length_output.txt` (`9c98d7b063e19470611e090e3f5d1898f73b1dbc8057060d0959dce9ad0395fc`), 40 lines, all True;
  - `check_tick_length_quotes.py` (`c0684d83cdff0eacb50dfff1849063ad91c2cb611d6cebf02fc06cdef24dc4de`) with `check_tick_length_quotes_output.txt` (`82a19033f2b4add79b490afa4a1898905dabb66e8a4e5882538c87f555ebdf67`).
- Lean scratch (never built): `LEAN\patterns_codex2\check_tick_length\`:
  - `TLStatements.lean` (`a5ba290d65c0f7bdc78ecb3ccce8924f0c4f38c96b3388daaa0c0dd3f06e546f`), log `compile_statements.log`;
  - `TL1Raw.lean` (`a0b9aeeb29d632e62ce548ab30357b4d04aaecc5e10598f16b0289f65bac3b05`), log `compile_tl1raw.log`;
  - `TL2Proof.lean` (`facc1de28a0211c2d4350aef404c9dfdd3192a9d8e15080fa82cfc767be23392`), log `compile_tl2proof.log`.
- Changed nothing else: no derivation, card, SPEC, register, registry, object file or Lean root. No `lake build`. No sub-agent, no Codex. For Codex: nothing (a check).
