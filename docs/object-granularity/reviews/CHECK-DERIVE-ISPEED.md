# CHECK-DERIVE-ISPEED · the independent check of DERIVE-ISPEED (`object-granularity` 3.8, task a3: the grain on each internal space)

**State:** DONE, Sunday 6 December 2026, started 02:47 PST, written 03:14 to 03:22 PST (by `date`), by a Claude agent (Opus) that did not write the derivation. THEORY_COMMON read; GR_PROMPT.md read (the one use of conservation is A3.2 with the clock step and the bridge, section 10 of the derivation; nothing of general relativity's mathematics is a premise of the derivation; its comparison side is labelled IMPORT where it is named). PROOF_GATE read whole; PHYSICS_RULES items 7 to 14 as handed; template T2 of `specs\THEORY_STEP_BRIEFS.md` with T1 of the series briefs of 4 December (its eight points); the standing additions of `THEORY_STEP_BRIEFS.md` (00:13 PST) and of `specs\SERIES_WAVE_1_MESSAGES.md` (01:15 PST, widened 01:52 PST). Verdicts: 23 (AGREE 6, AGREE AFTER CORRECTION 15, DOES NOT AGREE 2); corrections: 24 (section 8); one ALARM for the author (section 0). Lean: the 13 scratch declarations compile on a copy (exit 0, no warning, no `sorry`, each on `propext`, `Classical.choice`, `Quot.sound` only); the checker's own file adds two witnesses that every hypothesis can be met (section 3). Scripts: `CHECK-DERIVE-ISPEED_work\`. Nothing else written; no `lake build`; nothing written in a Lean root. **Next:** the fix of DERIVE-ISPEED with corrections 1 to 24, then the freeze (T3) of c5 as corrected; the ALARM to the author.

**Read** (about 3 400 lines; large files by headings and named parts): DERIVE-ISPEED whole; its script and output; its scratch Lean whole; `SPEC.md` of `object-granularity` (2.8, 3.8, c5, list (a)); DERIVE-TICK (T5, 8.4, R2, R7, the premise rows); DERIVE-GRAIN-PREMISE (H-FLOOR, SPEC-DISC, PROD-OV rows); FREEZE-GEO-DEFS sections 1 and 2 whole (with SERIES-ALIGN-11's change of 1.1 item 4); `SpinS1.lean` lines 430 to 890; `MinimumScale\Pairing.lean` whole, `Geometric.lean` whole, `LeastStep.lean`'s `ms25_strict`; `InternalWaveSpeed\SpeedFix.lean` lines 30 to 60 and 170 to 260; `units-distance-velocity\SPEC.md` 3.4 to 3.7, U-2, E2, E4; THEORY_COMMON whole; GR_PROMPT whole; PROOF_GATE whole; the author's msg_40, msg_855, msg_860, msg_864, msg_865, msg_871, msg_872, msg_878, msg_967, msg_1042, msg_1047, msg_1089, msg_1381, msg_1382 whole, and the archive searched (section 0).

---

## 0. Whose words "past and future" are (test 1), and the ALARM

**Searched** (both archives, `git grep -n -i --no-index`): `interfer|interfier|intefer` (msg_71, msg_113, msg_114, msg_855, msg_864, msg_865, msg_871, msg_924, msg_1042, msg_1047), `past and (the )?future` (msg_40, msg_46, msg_72, msg_149, msg_864, msg_967, msg_1381, msg_1382), and the exact phrases (script `quote_check.py`: every quotation of the derivation's section 0 found word for word, 19 of 19; output `quote_check_output.txt`).

**Whose words.** The words "past and future" are the author's. Each place, word for word:
- The author (30 November 2026, msg_864): "We chose a minimum positive action before, and this twas derived from the wave function interferring with itself in thre past and future. We needed a minimum distance in space and time so that the internal spaces of the particle didn't interfere with themselves."
- The author (30 November 2026, msg_865, answering the session's question "The domain: is the test applied to the whole wave, or to each mode separately?"): "The science can tell us, but we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future."
- The author (30 November 2026, msg_871): "Finally, remember that it happens in all times as well. This is how motion is carried to the next frame (t+1). When we collapse at t, we also collapse at t+1, t-1, etc."
- The author (30 November 2026, msg_871, its last paragraph): "I think we might need to include this other premsise (how collapse encoded velicity vectors) via collasing at all points in time. This also shapens the idea that the wave function cannot interfere with the past and future versions of itself."

The sentence "whether the wave's not interfering with its own past and future gives a a least length ℓ_a and a least time step τ_a" is the SPEC's (3.8), an assistant's restatement; the phrase "not interfering with its own past and future" is in no message of his (searched: 0 messages). The deriver's quotation check flagged that line as the SPEC's own sentence: the flag is right, and the derivation quotes it as the SPEC's (section 0, "The question, as the SPEC sets it").

**Is the reading |A_P(0, τ)| ≤ η derived?** No. Two things are in R1, and they have different labels.
- *Derived (mathematics on a stated model).* If the wave's configuration b and its configuration τ later, b′, are superposed with a free relative phase φ, the action of b + e^{iφ}b′ is 2Q + 2Re(e^{iφ}Q·A_P(0, τ)), and its largest interference term over φ is 2Q|A_P(0, τ)| (recomputed: check R1, 100 random waves, deviation below 10⁻⁴⁹ Q). So "no interference term above a share η at any relative phase" is exactly |A_P(0, τ)| ≤ η, both directions. This is A4's inequality for a pure delay, letter for letter.
- *A reading, not derived.* That the author's phrase means this superposition of the wave with its own delayed configuration is the deriver's reading (on file before it: the headers of `Pairing.lean` and `Geometric.lean` cite msg_864 as the HINT for A4's pairing and for the occupied overlap of a profile with its translate; two different mathematical objects already read from the same words). The superposition of two configurations of one wave at two moments is a premise on file nowhere: UNTRACED. The derivation's sentence "So the author's phrase and A4 are one condition: no separate premise is added" (section 3) does not hold: a premise is added (correction 1).

**ALARM 1 (listed for the author; every reading listed, none chosen; his words given no new meaning).** His words make a claim, the wave "can't interfere with itself in the past and future", that holds under one reading and fails under another.
- *Reading (a): A4's inequality between the configurations at the adjacent moments of collapse, t + 1 and t − 1* (msg_871's "t+1, t-1"). Carried: every complete wave of finite positive action has a least time step τ_a(P, η) or none; the configurations one tick T apart do not interfere beyond η exactly when |A_P(0, T)| ≤ η, which needs T ≥ τ_a(P, η); the floors are R2 and R3.
- *Reading (b): A4's inequality between the configuration at t and every past and future configuration* (msg_871's "etc." and "collasing at all points in time"; msg_865's "in the past and future"). It holds for **no complete wave on any Form on file**: at delays near 0, because A_P(0, 0) = 1 and A_P is continuous; and on every grid of ticks kT₀, k = 1, 2, …, because the wave comes back within every ε at some multiple of every tick (the derivation's own Dirichlet proof in section 6 gives a delay T = qT₀, a multiple of T₀; check D3: a sphere wave at three ticks comes back above 0.99 at k = 8, 52 and 137).
- *Reading (c): the standing-wave condition* (msg_865 answers a question about the domain of the standing-wave test; msg_855: "If it's not a proper stanging wave, then you have constructive and destructive interference. The wave function can't exist."; msg_1042: "If it didn't, the wave would interfere with itself."). Not interfering with itself is then its trips adding in step: it holds for every admitted wave by the AXIOM and gives no least length and no least time step; at a return it asks the overlap to be 1 in modulus, where reading (b) asks it to be at most η.
- *The premises of the failing reading (b):* A4 read on the internal space (UNTRACED), the superposition reading (UNTRACED), the Form's evolution on the whole's clock (IMPORT as physics), a discrete spectrum (DERIVED on each Form on file, the Forms UNTRACED as selections). None is general relativity's; no import or unreviewed law of general relativity is the reason the reading fails.
- *His later words, which bear on it and are not resolved here:* The author (5 December 2026, msg_1381): "every particle has an overlap with every other particle within the causal boundary (this includes in the past and future)." And: "The effect is incredibly tiny, but it is non-zero." Whether these words cover a wave's overlap with its own past and future configurations is not in his words. Under reading (a) at η = 0 the overlap of adjacent configurations is exactly zero, which is the case those later words would exclude if they do cover it.

The derivation chose reading (a) ("as msg_871's t ± 1"; "configurations closer than one return, as the author's 't+1, t-1' puts it") and reported "No result conflicts with a hint of the author" (section 18). "Closer than one return" is not in his words; msg_871 says "etc." and "at all points in time". So the alarm check DOES NOT AGREE (statement 20), and section 18's "For the author" item 1 becomes ALARM 1 (correction 13).

---

## 1. The premise table audit (section 15 of the derivation; done before any recomputation)

| Row of section 15 | Audit |
|---|---|
| The internal Form in 𝔔 (ω_j = d√λ_j/r; 𝔮 the gradient form; μ the carrier's volume) | **Relabel.** Since SERIES-ALIGN-11 (FREEZE-GEO-DEFS 1.1 item 4, changed 02:42 PST today) 𝔔's 𝔮 is a slot (any Hermitian form nonnegative on 𝒜); the gradient form is the isotropic subclass 𝔔_iso. IS-2 needs 𝔔_iso: on the slot class the bound fails (check K3: 𝔮 = ¼ × the gradient form on a circle, mode m = 3, |n| = 3 > M√λ = 3/2). Every Form on file is in 𝔔_iso by its data (FREEZE-GEO-DEFS 1.1 item 4). Correction 5. |
| The clock of a wave is the whole's | DEFINITION (FREEZE-GEO-DEFS C3). Agrees. |
| Canonical amplitudes; action Q, energy E | DERIVED per free family, UNTRACED for an interacting pattern: agrees with DERIVE-GRAIN-PREMISE. |
| The Form's evolution | IMPORT as physics. Agrees. |
| A3 read on the space (the displaced configuration) | UNTRACED. Agrees. |
| A4; A6; A7 | UNTRACED; agrees. |
| H-FLOOR(a) | Agrees with DERIVE-GRAIN-PREMISE line 63 in substance (spin DERIVED on the AXIOM; electric J ≠ 0 DERIVED; the rest none, K-C.8). |
| The standing-wave axiom | AXIOM (msg_1047's "yes"). Agrees. Its use in section 6 ("the standing-wave axiom's 'in step'") is a reading: correction 12. |
| SPEC-DISC; unbounded spectra | DERIVED on each selected Form. Agrees. |
| The displacement families | DERIVED (mathematics of the carriers). **Add:** a family must keep 𝒜; on K_S every left turn commutes with the right circle z ↦ e^{iξ}z and so keeps the character-k profiles (check K2c); the families that keep the Form and 𝒜 are the left turns, the right circle and their combinations; a right-circle part adds one common phase and raises M, so it never shortens a least length. Correction 8. |
| KILL-CS | DERIVED (mathematics, by hand), on 𝔔_iso only (above). Recomputed: check K1 (circles, equality), K2 (S³, every Killing generator of so(4) at 12 random choices, degrees 1 to 5: largest index exactly M·ℓ < M√(ℓ(ℓ + 2))). |
| PROD-OV | UNTRACED; R7's joint form only. Agrees. |
| SUCC-OPT, RL-617's tick | UNTRACED; agrees. **Missing beside it:** the superposition reading of the author's phrase (UNTRACED) and the reading of "past and future" itself (a HINT reading, with ALARM 1). Correction 21. |
| CB-INSIDE on M^{3,1} | UNTRACED; IMPORT relabelled SA-6. Agrees; but the derivation's claim that CB-INSIDE becomes DERIVED on internal spaces names a different statement (correction 7). |
| A3.2; the clock step; the bridge | DERIVED (Lean, reviewed). Agrees; the one use of conservation, named as A3.2 (with A3.1 for the clock step). |
| `moving_observer_reads` | DERIVED, review pending (GR_PROMPT section 2 says so). Agrees. |
| `form_symmetry`, `tagged_pair_iff`, `speed_not_forced`, `frozen_allows_C`, `one_speed_product_iff` | DERIVED (mathematics). Agrees; note that `one_speed_product_iff`'s premise PRODUCT-ISO carries, in its own Lean docstring, "UNTRACED Geometry premise (PRODUCT-ISO), this unit's, not general relativity's" (SpeedFix.lean line 202): this bears on section 11 (statement 13). |
| msg_855 … msg_1089 | HINT. Agrees. **Add** msg_1381 (5 December 2026), later words bearing on ALARM 1. |
| **Missing row** | The admission G_a in the general counterexample of 4.3: it uses two-mode waves of every small action; on file nothing restricts them on K_C, K_F, K_I, K_G, K_E or K_Q's zero sector (K-C.8, "by the explicit rescaling"; LIN-B). Correction 3. |

**Silent premises looked for** (point 1 of the series template): one number for the amount of energy carried between observers: none (section 10 converts E by A3.2 and derives that Q reads the same, E·Δτ unchanged); zero divergence used as a proof: none; general relativity's description of a region taken as given: none in the derivation (section 11's Premise 2 attributes one to it, statement 14); straightest paths: none; a delay in the theory's own description of a change: none (every "delay" is the time between two configurations of one free wave); a place singled out: none (K_G's F_G(x) carried at every place); an older document as a source: MS's A4 to A7 and CB-INSIDE, each labelled UNTRACED; the first paper: never. **Every use of conservation** names A3.2 (with A3.1 through the clock step): agrees.

---

## 2. The verdicts

| # | Statement | Verdict |
|---|---|---|
| 1 | R1: "not interfering with its past and future" is \|A_P(0, τ)\| ≤ η, exactly A4 | AGREE AFTER CORRECTION (1, 21) |
| 2 | R2: the least time step of every wave; the floors; the class floors | AGREE AFTER CORRECTION (2, 3) |
| 3 | R3: IS-2 (the Killing bound), IS-3 (s + d_a\|τ\| > (1 − η)Q d_a/E), the least length; the intervals | AGREE AFTER CORRECTION (4 to 8) |
| 4 | R4 (i): the floors in ratio d_a exactly | AGREE AFTER CORRECTION (9) |
| 5 | R4 (ii): one-direction circle waves, ℓ_a = d_a·τ_a exactly | AGREE |
| 6 | R4 (iii): the ratio depends on the wave (circles; the sphere along the axial turn) | AGREE AFTER CORRECTION (10, 11) |
| 7 | R4 (iv): no step carries C; readings fix d_a/r_a only | AGREE AFTER CORRECTION (22) |
| 8 | R4 (v): no ratio on the intervals | AGREE |
| 9 | R5: every wave meets its own past and future again | AGREE AFTER CORRECTION (12) |
| 10 | R6: `axis_separation`'s per-axis bound does not see the conversion speed | AGREE |
| 11 | R7: the whole's step; where C enters | AGREE |
| 12 | R8: clocks of every whole and observer | AGREE |
| 13 | Section 11, Premise 1 (physics item 8): "one speed C for every dimension", its decider | AGREE AFTER CORRECTION (14) |
| 14 | Section 11, Premise 2: a value merged across observers, carried to the internal tick | AGREE AFTER CORRECTION (15) |
| 15 | Section 11, Premise 3: the continuum of readings extended to internal dimensions | AGREE AFTER CORRECTION (16) |
| 16 | Section 12: cards c5-1 to c5-4, "freeze now" | AGREE AFTER CORRECTION (17) |
| 17 | Section 12: U-2 revised | AGREE AFTER CORRECTION (18) |
| 18a | Section 13 item 1: the search wave's ratio "4.25361305361 times d_a" | DOES NOT AGREE (computation below) |
| 18b | Section 13 item 1: "whether the ratio is bounded at all on a circle is not derived" | AGREE AFTER CORRECTION (10, 19) |
| 19 | Section 13 item 2: the sphere's ratio along one turn only | AGREE AFTER CORRECTION (11) |
| 20 | Section 18: "No result conflicts with a hint of the author"; For the author item 1 | DOES NOT AGREE (computation below; correction 13) |
| 21 | Section 14: the gate report G1 to G10 | AGREE AFTER CORRECTION (17, 20) |
| 22 | The scratch Lean: 13 declarations against their words, not empty, axioms | AGREE |

### Statement 1 (R1)
Recomputed (check R1): the largest interference term of b + e^{iφ}b′ is 2Q|A|, reached at φ = −arg A; A_P(0, −τ) is the conjugate of A_P(0, τ). The inequality is A4's. The identification with the author's phrase is a reading (section 0). **Corrected text** (correction 1): see section 8.

### Statement 2 (R2)
- The floors: (1 − η)Q/E (`pure_time`, strict as `ms25_strict` at x = 0) and 2·arccos(η)/Δω (TK-1, sharp by TK-2 and TK-3): called correctly; band bound rechecked (check F4, 300 random waves).
- "or none at all (one frequency)" names one cause as if it were the only one. A wave with one frequency carrying a share p > (1 + η)/2 of the action has |A_P(0, τ)| ≥ 2p − 1 > η at every τ, so it has no least time step though it has several frequencies (correction 2).
- The class tick at η = 0, π/(2(E_cap,O/ħ − ω_a,min)), and its attainment: recomputed (check T1, 400 random waves with Q ≥ ħ, E ≤ E_cap: no pure-time zero below it; check T2: attained by Q = ħ with half the action at ω_min and half at 2E_cap/ħ − ω_min). It is DERIVE-TICK T5 with no top frequency, as the derivation says.
- The general counterexample (4.3): recomputed exactly (checks F1 to F3: E = E_cap exactly; |A_P(0, τ)|² = cos²((ω_M − ω₁)τ/2); the step and the action Q = 2E_cap/(ω₁ + ω_M) both go to 0). It uses waves of every small action. So "a positive floor exactly where the space has an action floor" needs the admission named: where an admission bounded the occupied band, TK-1 would give a class floor with no action floor (check F4 needs no action floor). On file no admission restricts those waves on the spaces without H-FLOOR, so on file the statement stands (correction 3).
- Class floors per space recomputed against the Forms on file (FREEZE-GEO-DEFS 2.2): K_S DERIVED on the AXIOM (Q = n·s), least frequencies √3Ω and √15Ω (ℓ odd, the spin family k = 1); K_Q with J_Q ≠ 0 DERIVED (I_Q ≥ |J_Q| ≥ s); elsewhere none on file. Agrees with DERIVE-GRAIN-PREMISE line 63 and with the derivation's script G.

### Statement 3 (R3: IS-2, IS-3)
- IS-2 recomputed in general: on 𝔔_iso, ‖𝒳e_j‖² = n_j²‖e_j‖², |X̂·∇e| ≤ M|∇e| pointwise, ∫|∇e_j|²dμ = 𝔮(e_j, e_j) = λ_j‖e_j‖² (the same μ in both, which 𝔔_iso gives); so |n_j| ≤ M√λ_j. Each step holds; the second needs the family to keep μ (it does, by definition) and the last needs 𝔮 to be the gradient form (𝔔_iso, correction 5).
- Instances recomputed: circles with return +1 and −1 (real values; the rotation acts on each (cos, sin) pair with eigenvalues e^{±imα}): equality |n| = √λ, M = 1 (check K1, exact). S³: every Killing generator of so(4) (12 random), degrees 1 to 5: largest |index| = M·ℓ exactly, strictly below M√(ℓ(ℓ + 2)) (check K2); the axial turn gives the highest harmonics z̄₀^q z₁^p the index ℓ = p + q (check K2b, exact).
- Does each mode stay inside d_a on each Form? Yes on all five Forms with a displacement (circles on the boundary, S³ strictly inside), and every Form on file is in 𝔔_iso.
- IS-3: s + d_a|τ| > (1 − η)Q d_a/E is `ms25_strict` with c := d_a, x = s·u, through `readInside_iff` (Lean, compiled). Agrees.
- "No displacement on the electric and flavour intervals": the isometries of [0, 1] with the measure m·dy (m a constant) are the identity and the reflection y ↦ 1 − y; no continuous family; the value turn of K_Q moves no point of the carrier and is not an isometry of it. Agrees, and the least length there is "not defined" exactly under section 2's definition (a displacement keeps the Form). The overlap of a profile with its translate in a chart (`axis_separation`'s object) would give an interval a per-axis separation; that translate is not a configuration of the interval's wave (it leaves 𝒜), so it is a different object, not a least length of the wave.
- R3's title "the least length exists" is stronger than its carrier: IS-3 gives a positive floor for every passing displacement; some waves have no passing displacement at all (one shared index; and the class of statement 18b), so their least length does not exist (correction 6).
- "CB-INSIDE … DERIVED on every internal space" names CB-INSIDE for the predicate `ReadInside d_a`; CB-INSIDE is the premise at c read as C on M^{3,1} and stays UNTRACED (correction 7).

### Statement 4 (R4 (i))
The energy floors (1 − η)Q d_a/E and (1 − η)Q/E stand in the ratio d_a exactly, for every wave and every class with H-FLOOR. The sharp band floors (2·arccos(η)rM/(n_hi − n_lo) in length, 2·arccos(η)/Δω in time) are also floors the non-interference carries, and their ratio depends on the wave (indices −3 and 1 on a circle: length 2·arccos(η)r/4, time 2·arccos(η)r/(2d), ratio d/2). "The floors" must say which (correction 9).

### Statement 5 (R4 (ii))
`one_direction_least` and `one_direction_attained` (compiled) give, for every η and L, "every passing displacement ≥ L ⟺ every passing delay ≥ L/d", so ℓ_a = d·τ_a in [0, +∞], both infinite together. On a circle κ_j = n_j/r and ω_j = d|n_j|/r, so κ_j = ω_j/d exactly when n_j ≥ 0 (zero mean excludes n = 0 on the circles with return +1); all-negative waves are the same with u replaced by −u. Agrees.

### Statement 6 (R4 (iii))
- Circles: the two-mode formula d·||n₂| − |n₁||/|n₂ − n₁| recomputed at 50 digits for six index pairs and three splits of the action (1/2, 0.3, 0.65): it holds for every split (check B1), not only equal shares, since both overlaps are the same function of one phase. Stronger than the derivation states; nothing lost.
- The ratio takes the value +∞ and finite values without bound (statement 18b) as well as 0 and values above d_a: "depends on the wave" stands, and its range is wider (correction 10).
- The sphere along the axial turn: (√15 − √3)/2 = 1.070466269319269795825909529138263621945 (40 digits shown), above 1 for every pair of odd degrees below 101 and largest at (1, 3) (check S1); `sphere_secant_gt` compiled. Agrees as stated "along the axial turn". Over every family the statement does not carry (statement 19, correction 11).

### Statement 7 (R4 (iv))
No step of sections 3 to 7 carries C: agrees (checked line by line; C appears only in section 7.6 on M^{3,1}, section 9 and section 10's bridge). "Every reading fixes d_a/r_a only (`form_symmetry`)": `form_symmetry` carries the frequencies only; "every reading" of every kind on file is carried by `speed_not_forced` with `onFile_no_tagged_pair` (and, for action and energy, the (μ, 𝖪) trade of FREEZE-GEO-DEFS 2.2 with `amplitude_symmetry`). Cite them (correction 22).

### Statement 8 (R4 (v))
Agrees, under section 2's definition (statement 3).

### Statement 9 (R5)
- Exact returns recomputed: interval at 2r/d; circle +1 at 2πr/d; circle −1 at 2πr/d with A = −1 and at 4πr/d with A = 1 (`commensurate_return`, `turn_return`, compiled).
- The almost-periodic return: the Dirichlet proof checked step by step (2π/K < ε/4, the tail at most ε/2, total below ε); the sphere wave (0.4, 0.35, 0.25) at ℓ = 1, 3, 5 has its local largest |A_P(0, T)| near 1091.74 at T = 1091.740992222 (units 1/Ω), |A| = 0.999999830176887 (15 digits shown; the derivation's 0.999998473 is the value on its grid of 0.01, a check, not carried).
- The same proof gives T = qT₀, a multiple of any tick T₀ (check D3): the return holds on every grid of past and future ticks. This is what makes reading (b) of ALARM 1 fail.
- "On a circle, a one-direction wave's return after 2πr_a/d_a is its trip round the turn, the standing-wave axiom's 'in step'": the overlap's turn return holds for every wave on a circle (`turn_return`, |A| = 1 with A = σ, so A = −1 on K_C), while the axiom's condition is e^{2πiJ/s} = 1 on the trip's action. Reading the one as the other is a reading (correction 12).

### Statement 10 (R6)
`axis_separation` (`LEAN\patterns\minimum-scale\MinimumScale\Geometric.lean`, line 243), its statement as Lean prints it (`#check`, compiled): for every `f : L2` and `g : Fin 4 → L2` with `H1 f g`, `‖f‖ = 1`, every `i : Fin 4`, `z : ℝ` and `η` with `overlap f (Pi.single i z) ≤ η`: `2 * (1 - η) ≤ z ^ 2 * K g i i`. Axioms: `propext`, `Classical.choice`, `Quot.sound`. The Lean statement holds no c at all: X is `Fin 4 → ℝ`; "the fourth length coordinate cΔt" is its docstring's reading and "X = (x¹,x²,x³,ct)" its header's. The change of variable recomputed exactly on a profile that is not Gaussian (y e^{−y²}, normalised): the overlap in t at Δt equals the overlap in y = vt at z = vΔt, and z²K_yy = Δt²K_tt for every v > 0 (checks E2, E3). So C is not load bearing in the per-axis bound, both in its Lean (no c) and in its physical reading (any v). Agrees.

### Statement 11 (R7)
max_a τ_a(P_a, η) for the joint condition: immediate. Under PROD-OV: |1 − ΠA_a| ≤ Σ|1 − A_a| whenever each |A_a| ≤ 1 (check P1, 2000 random), and |1 − A_a(t)| ≤ |t|E_a/Q_a (`phase_estimate`), so |t| ≥ (1 − η)/Σ_a(E_a/Q_a). The length C·|t| is the reading of LeastStep's d on M^{3,1} through CB-INSIDE with c read as C, labelled so. Agrees.

### Statement 12 (R8)
A3.2 with the clock step: A reads τ/f and f·ω with the same shares and indices; Q is one number on every platform clock (E·Δτ unchanged); two observers on platforms read the internal step in the ratio Γ = exp(−W/C²) (`bridge_between_two_places`) and alike exactly where the integral of f · dr between them is zero (`same_clock_iff_fdr_integral_zero`). Moving observers: `moving_observer_reads` named only; the internal length between observers not derived (row X-m). Agrees.

### Statements 13 to 15 (section 11): physics item 8, section 4 below.

### Statement 16 (cards c5-1 to c5-4)
See section 5 below (the proof gate per card). c5-2, c5-3, c5-4: GENERAL, new by G2, needed by G7, freezable now. c5-1: its new content is `internal_readInside` (with `killing_bound`); `internal_combined_floor` is `ms25_strict` called with `internal_readInside` (G2: "If one does, the document calls that result"); its inputs must name 𝔔_iso, since `hkill` stands for KILL-CS on 𝔔_iso (correction 17).

### Statement 17 (U-2 revised)
The revised U-2 outputs (i) the floors' ratio is d_a (c5-1), (ii) no ratio on the intervals (a definition), (iii) "ratio C ⟺ d_a = C" (a substitution). It adds no statement: by G2 and G7 it is a call of c5-1 and c5-2 inside `units-distance-velocity`, not a card (correction 18). Its pseudo code's step 2 ("`tagged_pair_iff` with a one-direction wave's least steps as the pair") needs an internal length read on M^{3,1}'s rulers, which is not on file (statement 13).

### Statement 18a (the search wave's number)
**Computation** (script `check_ispeed.py`, B2; shares as printed, normalised by their sum 0.999999999999999982; η as printed; every cell of a grid of 2π/200000 checked with a Lipschitz margin, every candidate minimised and the crossing bisected at 50 digits): least delay d·τ/r = 0.673837143252110096900088336486; least turn α = 2.86632937670423882851338031404; **ratio 4.25374202863113396746549899598** (30 digits shown). The derivation's "4.25361305361 … (B4, at 30 digits on a grid of 2π/20000)" is the ratio of two grid points (its `first_mp` returns the first grid point below η, unrefined), not of the two crossings; it is off in the fourth decimal. Its own B3 line printed 4.253742, which agrees. Physics item 11: correction 19. The conclusion that d_a is not an upper bound stands.

### Statement 18b (is the ratio bounded on a circle?) — settled: not bounded on any circle; the finite case on K_C apart
- **General statement (proved for the whole class, by the definitions).** For every wave P on any circle and every η with min over turns |A_P(α, 0)| > η ≥ min over delays |A_P(0, τ)|: the least time step exists and no displacement passes; the least length does not exist, and the ratio ℓ_a/τ_a is +∞. This is the mirror of the standing wave (ratio 0).
- **The class is not empty** (members, not carriers): on every circle with return +1 (K_I, K_G, K_E), equal shares at the indices m, −2m, 3m, for every m ≥ 1: |A_P(0, τ)| = |1 + 2cos(mdτ/r)|/3 vanishes at τ = 2πr/(3md) (exact), while min over turns |A_P(α, 0)| = 0.132066148898135311936018726638 (30 digits shown; certified lower bound from the scan 0.132063007316), so the ratio is +∞ at every η in [0, 0.13206614889813531193601872663). On the circle with return −1 (K_C), equal shares at ½, −5/2, 3/2: |A_P(0, τ)| vanishes at 2πr/(3d), min over turns 0.172499022106078674327594422514, ratio +∞ at every η in [0, 0.17249902210607867432759442251). Every share vector within 0.02 of equal shares on (1, −2, 3) is in the class too, each for an interval of η that depends on its shares (check B4, 200 random): an open set, not one wave.
- So no finite bound of ℓ_a/τ_a holds on any of the four circles. Just above the class's η the ratio of these members is finite and small (0.431746711094 at η = minimum + 10⁻⁸ for (1, −2, 3); 1.44507009241 for (½, −5/2, 3/2); 12 digits shown): +∞ is not reached here by finite values growing.
- **Finite ratios without bound too (general over a family; proved by hand, checked at 50 digits).** On every circle with return +1, take shares a, b, c > 0 with a > b + c at the indices −2, N, −N, N odd ≥ 3. (i) |A_P(0, τ)| = |a + (b + c)e^{−i(N−2)dτ/r}| has least value a − b − c, first reached at dτ/r = π/(N − 2). (ii) |A_P(α, 0)| = |a e^{−2iα} + e^{−iNα}(b e^{2iNα} + c)| ≥ a − |b e^{2iNα} + c| ≥ a − b − c, with equality only where e^{2iNα} = 1 (α = kπ/N) and e^{−2πik/N} = (−1)^{k+1}; the left side is real only if N divides 2k, so on (0, π] equality holds only at α = π (k = N, N odd). (iii) By (ii) and compactness, the least value of |A_P(α, 0)| on (0, π − π/(2N)] exceeds a − b − c; for every η strictly between, the least time step is below πr/((N − 2)d) and the least turn lies in (π − π/(2N), π], so ℓ_a/τ_a > d(N − 2)(1 − 1/(2N)), without bound as N grows. Checked at 50 digits with a = 0.56, b = 0.2, c = 0.24 and η halfway in the window (`unbounded_finite.py`): N = 15, 31, 63, 127 give ratios 13.5299773076756, 29.6205129168784, 61.6461785531642, 125.539905265641 times d (15 digits shown), each least turn beyond π − π/(2N). The family was found by a search (`search_ratio.py`: 6 000 random waves with 3 to 6 modes, indices in [−15, 15], then a local search; best 13.802015334251391745 on the indices 15, −2, −15, 20 digits shown) and then understood. So the ratio is not bounded on the circles with return +1 even among the waves that have both steps; on K_C (return −1) the finite case is not computed here (the +∞ class above covers K_C).
- Under the gate: the two general statements (the class with ratio +∞; the family with ratio above d(N − 2)(1 − 1/(2N))) are GENERAL over their classes; the members with numbers (indices, shares) are SPECIFIC, listed to the author as members, not load bearing.

### Statement 19 (the sphere over every family)
- **The matrix coefficients, general over the highest harmonics and the axes:** for the highest harmonic z₁^p z̄₀^q of degree ℓ = p + q (character k = q − p) under the left turn about a unit axis at angle θ to the third, ⟨f, T f⟩/⟨f, f⟩ = (cos α ± i cos θ sin α)^ℓ (check S2, exact on S³ with the monomial integrals, for the spin family's degrees 1 and 3 at θ = 0, 60 and 90 degrees; at 90 degrees cos α and cos³α).
- **For the spin pair (1, 3), equal shares** (SPECIFIC; one pair): over every family keeping the Form and 𝒜, the least turn is reached along the axis at 90 degrees, and it is strictly shorter than the axial one at every η tested in (0, 1). In units of v_S:

| η | ratio along the axial turn | ratio over every family (least over the left turns) |
|---|---|---|
| 0 | 1.07046626931927 | 1.07046626931927 |
| 0.05 | 1.07046626931927 | 1.03585534889031 |
| 0.1 | 1.07046626931927 | 1.00213278223888 |
| 0.2 | 1.07046626931927 | 0.944022209530774 |
| 0.3 | 1.07046626931927 | 0.899438752810164 |
| 0.5 | 1.07046626931927 | 0.838071347530709 |
| 0.7 | 1.07046626931927 | 0.797713947555246 |
| 0.9 | 1.07046626931927 | 0.768696375090163 |

(15 digits shown; 91 axis angles scanned, the least at 90 degrees at every η.) The ratio ℓ_S/τ_S of this wave is above v_S for η < 0.10329188668127178395 and below v_S above it (20 digits shown). So the qualifier "along the axial turn" is load bearing wherever R4 (iii)'s sphere part is used; the derivation keeps it everywhere (R4 (iii), 7.3, section 8's table, section 13 item 2, objection 9). Section 13 item 2 is answered for this pair (correction 11).

### Statement 20 (the alarm check)
**Computation:** under reading (b) of ALARM 1, every complete wave on every Form on file fails: A_P(0, 0) = 1 with A_P continuous (so every delay below τ_a(P, η) interferes beyond η), and on every grid of ticks the return (section 6's proof with T = qT₀; check D3). So a result reads against the author's words under one of their readings, and "No result conflicts with a hint of the author" does not hold. The derivation's own R5 carries the computation; its section 18 chose a reading instead of listing the alarm (correction 13).

### Statement 21 (the gate report)
G1, G3, G4, G5, G6, G9, G10 agree. G2: `internal_combined_floor` is a call, not a new proof (correction 17); the number N = 4 stands (the new statement of c5-1 is `internal_readInside`). G7 for U-2: correction 18. G8: N = 4, S = 0, W = 0, T = 0 agree for the derivation; the specific search wave (section 13 item 1) is flagged as it should be. G3 needs one more line: the new statements hold on 𝔔_iso (correction 20).

### Statement 22 (the scratch Lean)
See section 3.

---

## 3. The Lean

**Compiled:** my copy `LEAN\patterns_codex2\check_derive_ispeed\DeriveIspeedCopy.lean` (sha256 `20991f707f593ec44eedfa793e1a934d488c2568547035c721db1e6bfdd6815a`, identical to the deriver's file and to `derive\scripts_ispeed\DeriveIspeed.lean`), with `lake -d LEAN\patterns env lean DeriveIspeedCopy.lean` in that folder: exit 0, no error, no warning, no `sorry`; all 13 declarations on `propext`, `Classical.choice`, `Quot.sound` only (`compile_copy.log`).

**The checker's own file** `CheckIspeed.lean` (same folder, 312 lines, sha256 `101fe0ba6abd3ed4fdb6d84045647b48eed26b35bd5adc21bd4bb49d8e4c593b`; copied into `CHECK-DERIVE-ISPEED_work\`): the 13 declarations re-stated under another namespace, plus `twoMode` (a two-mode packet, indices and frequencies 1 and 2), `twoMode_Q = 2`, `twoMode_E = 3`, `twoMode_pairing_pi` (its overlap at the turn π is exactly 0), and two witnesses: `internal_combined_floor_hyps_met` (every hypothesis of `internal_combined_floor` met at once: d = r = M = 1, η = 0, s = π, t = 0) and `one_direction_return_hyps_met` (the hypotheses of `one_direction_*`, `commensurate_return` and `turn_return` met by the same packet). `#check` and `#print axioms` of `axis_separation` and `ms25_strict`. Exit 0, no warning, no `sorry`; every declaration on the three standard axioms (`compile_check.log`).

**Each statement against its words:**

| Declaration | Statement | Words in the derivation | Gate |
|---|---|---|---|
| `killing_bound` | X2 = n²N, X2 ≤ M²q, q = λN, 0 < N, 0 ≤ M ⟹ \|n\| ≤ M√λ | "the algebraic step in Lean"; KILL-CS a hypothesis | GENERAL; algebra only |
| `internal_readInside` | every packet with k_j = (n_j/(rM))u, ω_j = d√λ_j/r, \|n_j\| ≤ M√λ_j: `ReadInside d` | IS-2's conclusion | GENERAL; new (G2) |
| `internal_combined_floor` | the same with 0 < Q, 0 < E, η < 1, ‖A(s·u, t)‖ ≤ η ⟹ (1 − η)Qd/E < \|s\| + d\|t\| | IS-3 | GENERAL; a call (G2) |
| `one_direction_phase`, `_pairing`, `_space_time`, `_least`, `_attained` | k_j = (ω_j/d)u ⟹ A(s, t) = A(s − dt, 0); the floors and attainment in ratio d, both directions | IS-4 | GENERAL; new |
| `pairing_norm_one_of_phases`, `commensurate_return`, `turn_return` | phases in 2π(ℤ + c) ⟹ \|A\| = 1; ω_j ∈ g(ℤ + c) ⟹ \|A(0, 2π/g)\| = 1; indices in (ℤ + c)/r ⟹ \|A(2πr·u, 0)\| = 1 | IS-5 | GENERAL; new |
| `sphere_secant_gt` | 0 ≤ a < b ⟹ b − a < √(b(b+2)) − √(a(a+2)) | IS-6 | GENERAL; new |
| `axis_scale_free` | v ≠ 0 ⟹ (vz)²(K/v²) = z²K | R6's algebra | GENERAL; not proposed (agrees) |

Every statement says what its words say, at the same strength. Not empty: the two witnesses. The one place where words are stronger than the Lean is IS-2's integration (KILL-CS), which the derivation says is by hand.

---

## 4. Physics item 8 (test 6): exactly which premise is touched

**Statement 13 (Premise 1).** The derivation names it "Premise 1 (general relativity, with special relativity): one speed C relating time and length, applied to every dimension". General relativity has no internal dimensions; its premise is one speed C on M^{3,1}, the same in every direction of M^{3,1} (on file: `units-distance-velocity` E4, "Special relativity's local clause concerns M3,1"; PRODUCT-EXT, "local special relativity, general relativity's local premise, IMPORT", SpeedFix.lean line 196). The author's own words: The author (30 November 2026, msg_878): "I don't think GR specifically requires C for internal dimensions, just m3,1." "One speed C for every dimension, internal ones included" is:
- on file, PRODUCT-ISO (UNTRACED), whose Lean docstring reads "UNTRACED Geometry premise (PRODUCT-ISO), this unit's, not general relativity's" (SpeedFix.lean line 202), and SPEEDC, the author's guess (msg_860, HINT);
- outside, the textbook Kaluza–Klein premise: one metric on M^{3,1} × K with one invariant speed, so every internal mode of a free wave has ω² = C²(|k|² + λ/r²), that is d_a = C (IMPORT, comparison side only).

What the mathematics shows bears on those, not on general relativity: no step needs d_a = C; R6 and R7 put C only on M^{3,1}, where general relativity's premise lives, and do not touch it there. Writing it as general relativity's premise is a straw figure (correction 14). Nothing is weakened: every result of R3 and R4 stands; only the owner of the premise changes, and the burden stays on that premise.

**Is the named decider performable?** The decider is "a tagged pair (one mode's size and frequency on one whole, on the same rulers and clock as C), or the least length and least time step of one one-direction wave read on the same instruments". With any kind of observation on file, no: every datum of every kind on file agrees at every internal speed (`speed_not_forced`, `ledger_cannot_force_speed`), and no tagged pair is forced by them (`onFile_no_tagged_pair`, SpeedFix.lean line 178); `units-distance-velocity` E4 says "proposed, not made". Both forms of the decider need an internal size or an internal length read on the rulers of M^{3,1}, and how an internal length is read on those rulers is not yet understood (row X-m; section 10 item 3 of the derivation). So: named, exact, and not yet performable; what would make it performable is a derived reading of one internal size on M^{3,1}'s rulers.

**Statement 14 (Premise 2).** "Carried to the internal tick, one fixed number would make one internal time step the same in every observer's units." General relativity's one number is the amount of energy of the source in every observer's law of gravity (GR_PROMPT section 1). It is not a statement about a local clock: the comparison side's own reading of a local clock by another observer on a platform converts by the ratio of the clock rates (IMPORT, comparison only). So the internal step's conversion in section 10 does not show a premise of general relativity stopping; the "carried" premise is the derivation's construction. What the two descriptions differ in, the function that gives the clock rate (here from the integral of f · dr, the bridge), is not computed in this file. Correction 15 restates it; nothing derived is lost (section 10 stands).

**Statement 15 (Premise 3).** "Special relativity: the continuum of a clock's and a ruler's readings, extended to internal dimensions … a wave's configurations … can be distinguishable at every separation however small." Neither special nor general relativity states that; the comparison side's own bounds on the time to become orthogonal (the forms the derivation's bridge names, IMPORT) hold on a continuous M^{3,1}. So the floors of R2 and R3 do not mark where a continuum premise stops holding; they are results about A4 read on the internal spaces, the theory's own. Correction 16.

**Told under physics item 9 (narrowings):** statements 14 and 15 withdraw two places where the derivation said a premise of general or special relativity stops holding, because those premises are not theirs as stated; statement 13 moves Premise 1 from general relativity to Kaluza–Klein and PRODUCT-ISO. No mathematical result is weakened; the burden stays on the premises as correctly owned.

---

## 5. The proof gate (test 7): every internal space, every wave, every observer's clock

| Item | Class it covers | Verdict |
|---|---|---|
| R1 | every wave, every delay and displacement, every η | GENERAL (on the superposition reading) |
| R2 floors; class floors | every wave of every Form in 𝔔; every class (cap, η_max) | GENERAL (class floors with the admission named, correction 3) |
| IS-2 `killing_bound` / `internal_readInside` (c5-1) | every Form in 𝔔_iso, every family keeping the Form and 𝒜, every mode | GENERAL |
| IS-3 `internal_combined_floor` | the same, every s, τ, η | GENERAL; a call (G2) |
| IS-4 `one_direction_*` (c5-2) | every packet whose modes all move one way at d, any mode measure | GENERAL |
| IS-5 `commensurate_return`, `turn_return` (c5-3) | every packet with frequencies (indices) in g(ℤ + c) | GENERAL |
| IS-6 `sphere_secant_gt` (c5-4) | every 0 ≤ a < b | GENERAL |
| U-2 revised | — | a call of c5-1 and c5-2 (G2, G7) |
| R5's almost-periodic return | every wave on every discrete spectrum, every T₀ | GENERAL (by hand) |
| R7, R8 | every finite set of spaces; every observer on a platform (moving: named only) | GENERAL |
| Section 13 item 1's search wave (deriver) | one wave | SPECIFIC, flagged by the deriver |
| Statement 18b's class (checker) | every wave with min over turns > η ≥ min over delays | GENERAL; its members SPECIFIC |
| Statement 19's computation (checker) | the matrix coefficients: every highest harmonic, every axis; the ratio: the spin pair (1, 3) | GENERAL / SPECIFIC |

Every observer's clock: R1 to R5 hold on the clock of every whole and, by A3.2, on every observer's reading of it on a platform; for observers in motion only the clock rate f/γ is named (a6's). The ratio d_a as another observer reads it waits on row X-m. No place is singled out; L is not used.

---

## 6. Both directions, and the trained habit in both directions (test 8)

- *R1:* both directions computed (the largest interference share is |A|, so each condition gives the other).
- *IS-2:* holds on 𝔔_iso; its converse, that the bound holds on every Form of 𝔔, fails (K3): the hypothesis is needed and is named.
- *IS-4:* "one direction ⟹ ℓ_a = d_a·τ_a" in Lean, both directions of the floors and of attainment. Its converse ("ℓ_a = d_a·τ_a ⟹ one direction") is not claimed and not true in general on the two-mode families at other splits; not needed.
- *Class floors:* action floor ⟹ class floor (pure_time); no action floor ⟹ no class floor, on the named admission (correction 3).
- *Readings fix d_a/r_a:* every pair (d, r) with one ratio gives one spectrum (`form_symmetry`); the spectrum's least gap gives d_a/r_a on a circle. Both directions.
- *Toward the textbook:* nothing in the derivation leans on a textbook law; the bridge (dispersion on a ring, d'Alembert, the survival amplitude, the time to become orthogonal) is labelled IMPORT, comparison only, and nothing rests on it. Checked.
- *Toward the new result:* the derivation's section 11 named three premises of general or special relativity that its results do not touch as stated (statements 13 to 15); that is the habit pointing the other way, and corrections 14 to 16 put each premise with its owner. Where the derivation concludes "cannot" or "none" (no least length on the intervals; no class floor without an action floor; "it cannot hold against every past and future configuration"), each rests on premises listed in section 1, none of them general relativity's description taken in silently. Where it concludes that a sentence of the author's is shown (R1's "one condition"; section 18's "no conflict"), the line where it enters is a reading, put in by hand (statements 1 and 20).

---

## 7. Unfounded objections, each with the place that answers it

The derivation's section 20, each judged; then objections a reviewer may raise against the corrected derivation.
1. 'The internal spaces must share space-time's C; relativity requires it.' **Unfounded.** Section 11 (as corrected by 14) and 7.5; the author's msg_878; PRODUCT-ISO's own docstring ("not general relativity's").
2. 'CB-INSIDE is an unproved premise, so the internal floor is too.' **Unfounded on 𝔔_iso**, the class every Form on file belongs to: section 5.1 (IS-2) derives `ReadInside d_a` there. On the slot class 𝔔 the objection holds (K3); the derivation must say 𝔔_iso (correction 5).
3. 'The ratio must be the speed of the Form for every wave.' **Unfounded.** 7.3 (and statement 18b: the ratio reaches +∞).
4. 'If d_a is not fixed, the result says nothing.' **Unfounded.** 7.4.
5. 'Not interfering with the past and future is impossible, since every wave returns.' **Not unfounded: it is ALARM 1's reading (b).** It holds under that reading; section 0 lists it with the other readings, and the derivation's answer (choosing msg_871's t ± 1) is replaced by the alarm (correction 13).
6. 'On the intervals the least length is just smaller.' **Unfounded.** 7.7 and section 2's definition.
7. '`axis_separation` proves the fourth coordinate is C·Δt.' **Unfounded.** Section 9; its Lean statement holds no c (statement 10).
8. 'Without an action floor the class still has a least step from the discrete spectrum.' **Unfounded** on the admission on file (4.3; correction 3 names it).
9. 'The sphere result is about one direction only, so the ratio above d_S is an artefact.' **Unfounded against the statement as the derivation qualifies it** ("along the axial turn"), and founded against any use without the qualifier: over every family the ratio of the pair (1, 3) falls below v_S for η > 0.10329188668127178395 (statement 19; correction 11).
10. 'The basis inside an eigenspace is a choice.' **Unfounded.** Section 2: the overlap is ⟨b, Ub⟩.
11. 'The whole's step converts by C, so the internal spaces do too.' **Unfounded.** 7.6.
12. 'The search result above d_a on the circle shows the ratio is unbounded.' **The search wave does not show it; the conclusion holds by other carriers** (statement 18b: +∞ on an open class on every circle; finite values above d(N − 2)(1 − 1/(2N)) on a family on the circles with return +1). Correction 10 replaces the answer.
13. (new) 'The floors are the textbook quantum bounds on the time to become orthogonal, so nothing here is new.' **Unfounded.** Section 11's bridge labels those forms IMPORT and rests nothing on them; IS-2, IS-4 and the ratio d_a, the Form's own speed, are new (G2, section 14); being standard proves nothing either way.
14. (new) 'A least length needs C to have a unit.' **Unfounded.** 7.4: the angle per time step is the spectrum's d_a/r_a; the length per time step is d_a, the Form's own speed, in the units of the space's own rulers.
15. (new) 'The Killing bound needs eigenfunctions smoother than C¹.' **Unfounded.** It uses ∫|∇e_j|² dμ = 𝔮(e_j, e_j) = λ_j‖e_j‖², which is 𝔔_iso's definition with item 5 (b) of FREEZE-GEO-DEFS 1.1; e_j ∈ 𝒜 (C¹).
16. (new) 'On the sphere the least length should be measured along great circles of points, not along families of displacements.' **Unfounded as an objection to this file:** section 2 defines the least length along displacements that keep the Form; statement 19 covers every such family.

---

## 8. Corrections (numbered: id, place, old words, new words, why)

1. **R1; section 1 and section 3.** Old (section 1): "‘Not interfering with its past and future at η’ is |A_P(0, τ)| ≤ η: exactly the Collapse's successor test A4 for a pure delay; η = 0 is literal non-interference (orthogonality)." New: "Read as the interference of the wave's configuration with its configuration τ earlier or later, superposed at a free relative phase (the superposition reading, UNTRACED; a reading of the author's msg_864, msg_865 and msg_871, HINT), ‘not interfering beyond η’ is |A_P(0, τ)| ≤ η, the inequality of the Collapse's successor test A4 for a pure delay; η = 0 is the case in which the interference term vanishes at every relative phase (orthogonality). Which configurations ‘the past and future’ are, and whether this is the reading, is not derived: ALARM 1." Old (section 3): "So the author's phrase and A4 are one condition: no separate premise is added." New: "So, on the superposition reading, the condition is A4's inequality; the reading is a premise of its own (UNTRACED), beside A4 (UNTRACED)." Why: the identification is put in by hand (statement 1).
2. **R2; section 1.** Old: "or none at all (one frequency)". New: "or none at all (for instance when its occupied modes share one frequency, `common_frequency`, or when one frequency carries a share p > (1 + η)/2 of its action, since then |A_P(0, τ)| ≥ 2p − 1 > η at every τ)". Why: the old words name one cause as the only one.
3. **R2 (section 1), 4.3 ("Without an action floor"), section 8 note 1, section 13 item 6, section 18 For the author 2.** Old (R2): "Over each observer's class there is a positive floor exactly where the space has an action floor (H-FLOOR(a))". New: "Over each observer's class there is a positive floor where the space has an action floor (H-FLOOR(a)); where it has none, the general counterexample of 4.3 removes every class floor whenever the class admits, at every small action, the two-mode waves at the space's least frequency and at arbitrarily high frequencies. On file nothing restricts them on K_C, K_F, K_I, K_G, K_E or K_Q's zero sector (K-C.8, by the explicit rescaling; LIN-B). An admission that bounds the occupied band would give a class floor by TK-1 with no action floor; none is on file." Add the row of correction 21 (iii). Why: the counterexample uses waves of every small action (checks F3, F4).
4. **Section 5.2, "Without an action floor no class floor in length exists either".** Old: "(two modes of one circle, or of one family on the sphere)". New: "(two modes of one circle)". Why: K_S has H-FLOOR; the hypothesis fails there.
5. **Section 1 (the line before R1), R3, section 2 ("Internal Form, class 𝔔"), 5.1's statement, section 15's first row, section 16 (QUAD).** Old: "a is any internal space whose Form is in 𝔔" and "𝔮(φ, φ) = ∫ĝ(∇φ, ∇φ)dμ" as 𝔔's. New: "a is any internal space whose Form is in 𝔔; R3, R4 (i) to (iv) and IS-2 to IS-4 are stated on the isotropic subclass 𝔔_iso (𝔮(φ, φ) = ∫⟨∇φ, ∇φ⟩_ĝ dμ; FREEZE-GEO-DEFS 1.1 item 4 after SERIES-ALIGN-11), of which every Form on file is a member by its data." Premise row: "The internal Form in 𝔔_iso … | DEFINITION; QUAD and the isotropic form UNTRACED (each space's Form selected)". Why: on the slot class the Killing bound fails (K3); SERIES-ALIGN-11 asks every statement that uses the form of 𝔮 to say so.
6. **R3's title (section 1).** Old: "the least length exists on every space whose carrier has a displacement that keeps its Form". New: "on every space whose carrier has a displacement that keeps its Form, every passing displacement of every wave is longer than a positive floor; the least length along each family is attained where a passing displacement exists; for some waves none exists (a wave whose occupied modes share one index under every family; the class of CHECK-DERIVE-ISPEED statement 18b)". Why: IS-3 carries a floor, not existence.
7. **R3, G6 (section 14), For the controller items 3 and 4 (section 18).** Old: "CB-INSIDE, UNTRACED on M^{3,1}, is DERIVED on every internal space with a displacement" (and "IS-2 makes CB-INSIDE DERIVED on every internal Form with a displacement"). New: "the predicate `ReadInside d_a` (CB-INSIDE's form with c := d_a, the Form's own speed) is DERIVED on every internal Form of 𝔔_iso with a displacement; CB-INSIDE, the premise at c read as C on M^{3,1}, is unchanged (UNTRACED; IMPORT relabelled SA-6)". Why: two statements under one name.
8. **Section 5.1, the instances; section 15's row "The displacement families".** Add: "A family must keep 𝒜. On K_S every left SU(2) turn commutes with the right circle z ↦ e^{iξ}z and so keeps the character-k profiles; the families keeping the Form and 𝒜 are the left turns, the right circle and their combinations; a right-circle part multiplies every admitted mode by one common phase and raises M, so it never shortens a least length (CHECK-DERIVE-ISPEED, K2c)." Why: section 2 requires it and 5.1 did not show it.
9. **R4 (i), section 1.** Old: "The floors that the non-interference carries in length and in time stand in the ratio d_a". New: "The energy floors that the non-interference carries in length and in time, (1 − η)Q d_a/E and (1 − η)Q/E, stand in the ratio d_a … (the sharp band floors, 2·arccos(η)rM/(n_hi − n_lo) and 2·arccos(η)/Δω, stand in a ratio that depends on the wave, 7.3)". Why: statement 4.
10. **R4 (iii), section 7.3, section 13 item 1, section 20 objection 12.** In 7.3, after "values between for opposite directions": add "(for every split of the action between the two modes, not only equal shares: both overlaps are the same function of one phase)". After "So the ratio of a wave's own least steps depends on the wave.": add "It takes the value 0 (standing waves) and the value +∞: for every wave and every η with min over turns |A_P(α, 0)| > η ≥ min over delays |A_P(0, τ)|, the least time step exists and no displacement passes. The class is not empty on any of the four circles (members, not load bearing: equal shares at m, −2m, 3m, every m ≥ 1, on the circles with return +1, every η in [0, 0.13206614889813531193601872663); equal shares at ½, −5/2, 3/2 on K_C, every η in [0, 0.17249902210607867432759442251); 30 digits shown; every share vector near them). So no finite bound holds on any circle. Among the waves that have both steps the ratio is not bounded either on the circles with return +1: shares a > b + c at the indices −2, N, −N, N odd, give ℓ_a/τ_a > d(N − 2)(1 − 1/(2N)) for every η between a − b − c and the least value of |A_P(α, 0)| on (0, π − π/(2N)] (CHECK-DERIVE-ISPEED statement 18b, by hand, checked at 50 digits up to N = 127). On K_C the finite case is not computed." Section 13 item 1 is replaced by: "Settled by CHECK-DERIVE-ISPEED: not bounded (the class with ratio +∞ on every circle; the family with finite ratios without bound on the circles with return +1); on K_C the finite case is not computed; the search wave is an illustration (SPECIFIC)." Objection 12's answer: "the conclusion holds, by the class and the family above, not by the search wave". Why: statement 18b.
11. **R4 (iii) (sphere), section 7.3 (the three-sphere), section 13 item 2.** Add after "strictly above d_S for every such pair (`sphere_secant_gt`)": "along the axial turn. Over every family keeping the Form and 𝒜 the highest harmonics have matrix coefficients (cos α ± i cos θ sin α)^ℓ under the left turn about an axis at angle θ to the third (CHECK-DERIVE-ISPEED S2); for the spin pair (1, 3) with equal shares the least length over every family is reached at θ = 90 degrees and is strictly shorter than the axial one at every η in (0, 1) tested, and the ratio ℓ_S/τ_S is above v_S for η < 0.10329188668127178395 and below v_S above it (20 digits shown; one pair, SPECIFIC, flagged)." Section 13 item 2: "computed along the axial turn, and for the pair (1, 3) over every family; the other pairs over every family are not computed". Why: statement 19.
12. **R5 (section 1) and section 6.** Old (R5): "So the non-interference with the past and the future is a statement about configurations closer than one return, as the author's “t+1, t-1” puts it; read as ‘with every past and future configuration of the free wave’, it holds for no complete wave on any Form on file." New: "Read as A4's inequality with every past and future configuration of the free wave, at every moment or at every moment of collapse t ± k (the proof below gives a delay qT₀ for every tick T₀), the non-interference holds for no complete wave on any Form on file; read between the configurations at t ± 1 only, it gives the floors of sections 4 and 5. Which reading is the author's is not derived: ALARM 1." Old: "On a circle, a one-direction wave's return after 2πr_a/d_a is its trip round the turn, the standing-wave axiom's ‘in step’." New: "On a circle, a one-direction wave's return after 2πr_a/d_a is its trip round the turn. Reading that return as the standing-wave axiom's ‘in step’ is a reading: the overlap's turn return |A| = 1 holds for every wave on a circle, with A = σ (−1 on K_C), while the axiom's condition is e^{2πiJ/s} = 1 on the trip's action." Same change in section 6's "What it means for item 1" (drop "closer than one return" as his). Why: statements 9 and 20.
13. **Section 18, "Alarm check" and "For the author" item 1; section 20 objection 5.** Old: "No result conflicts with a hint of the author. … msg_864, msg_865 and msg_871 are carried in the form of R1 and R2/R3, with ‘past and future’ as msg_871's t ± 1. One reading of the words is not carried (R5) … listed below, told, not asked." New: ALARM 1 of this check, section 0, with its three readings, its premises and labels, and his later words of msg_1381, no reading chosen. For the author item 1 becomes ALARM 1's text. Why: statement 20.
14. **Section 11, Premise 1.** Old heading: "Premise 1 (general relativity, with special relativity): one speed C relating time and length, applied to every dimension." New heading: "Premise 1 (not general relativity's; the textbook Kaluza–Klein premise, IMPORT, comparison side; on file PRODUCT-ISO, UNTRACED, 'this unit's, not general relativity's', and SPEEDC, the author's guess of msg_860, HINT): one speed C relating time and length in every dimension, internal ones included. General relativity's premise is one speed C on M^{3,1} (`units-distance-velocity` E4; the author, msg_878); R6 and R7 put C only there and do not touch it." Keep "Where it stops holding: on every internal space whose Form has d_a ≠ C" as the place where that premise stops holding. Replace "Observation that could decide … None is on file" with: "… gives d_a. Not performable with any kind of observation on file (`speed_not_forced`, `ledger_cannot_force_speed`, `onFile_no_tagged_pair`): it needs one internal size or length read on the rulers of M^{3,1}, and how an internal length is read on them is not yet understood (row X-m)." Section 16's first law-list item: "the premise of section 11, Premise 1 (Kaluza–Klein's, IMPORT; PRODUCT-ISO; SPEEDC)". Why: statement 13.
15. **Section 11, Premise 2.** New text: "Premise 2 (general relativity, the step in focus): one number for the amount of energy of the source in every observer's law (GR_PROMPT section 1). It is not a statement about a local clock: the comparison side's own reading of a local clock by another observer on a platform converts by the ratio of the clock rates (IMPORT, comparison only). So section 10 does not show this premise stopping; what the two descriptions differ in, the function that gives the clock rate (here from the integral of f · dr, the bridge), is not computed in this file." Why: statement 14 (a straw figure otherwise).
16. **Section 11, Premise 3.** Withdraw as a premise of special relativity; new text: "No premise of special or general relativity says that a wave's configurations are distinguishable at every separation; the comparison side's bounds on the time to become orthogonal (IMPORT) hold on a continuous M^{3,1}. The floors of R2 and R3 are results about A4 read on the internal spaces, the theory's own; they mark no place where a continuum premise of relativity stops holding." Why: statement 15.
17. **Section 12, c5-1; section 14 G2, G7.** Old: "c5-1 `internal_combined_floor` (with `killing_bound`, `internal_readInside`)". New: "c5-1 `internal_readInside` (with `killing_bound`): *Inputs:* … the Form in 𝔔_iso (`hkill` stands for KILL-CS on 𝔔_iso) …; *Output:* `P.ReadInside d`; *Test:* `ms25_strict` with c := d and this card gives `internal_combined_floor` (t = 0: the least-length floor; s = 0: `pure_time`'s strict form). `internal_combined_floor` is a call, named in the test, not frozen as a proof of its own (G2)." Why: G2.
18. **Section 12, U-2; section 18 For the controller 2.** Old: "U-2 … The card's output, revised to what the mathematics gives … *Freeze:* after the check of this file." New: "U-2 as revised outputs nothing beyond c5-1, c5-2 and a substitution (the ratio is C on a space exactly when d_a = C): by G2 and G7 `units-distance-velocity` calls c5-1 and c5-2 and writes no card U-2; its step 2 (`tagged_pair_iff` with least steps as the pair) waits on an internal length read on M^{3,1}'s rulers (row X-m)." Why: statement 17.
19. **Section 13 item 1 and section 19 (B4).** Old: "whose least length is 4.25361305361 times d_a times its least time step (B4, at 30 digits on a grid of 2π/20000 …)". New: "whose least length is 4.25374202863113396746549899598 times d_a times its least time step (30 digits shown; the crossings refined at 50 digits, CHECK-DERIVE-ISPEED B2; the earlier 4.25361305361 was the ratio of two grid points)". Fix `ispeed_checks.py` B4 to refine the crossing (bisection) and check every grid cell. Why: physics item 11; statement 18a.
20. **Section 14, G3.** Add: "The new statements hold on 𝔔_iso (every Form on file a member); on the slot class 𝔔 the Killing bound does not hold (CHECK-DERIVE-ISPEED K3)." Why: statement 21.
21. **Section 15, rows to add.** (i) "The superposition reading: the wave's configuration and its delayed or displaced configuration superposed at a free relative phase, the interference share measured on the action | R1 | UNTRACED | R1 to R5's reading of the author's phrase"; (ii) "The reading of ‘past and future’ (t ± 1; every moment; the standing-wave condition) | msg_864, msg_865, msg_871 | HINT reading, ALARM 1 | R1, R5"; (iii) "The admission G_a of the class counterexample: two-mode waves at every small action admitted | K-C.8; LIN-B | DERIVED from the Forms on file (no admission restricts them); MISSING as a statement of G_a (card c6) | 4.3"; (iv) "msg_1381 (5 December 2026) | archive | HINT, later words | ALARM 1". Why: section 1.
22. **R4 (iv) (section 1) and 7.4.** Old: "every reading fixes d_a/r_a only (`form_symmetry`)". New: "every frequency reading fixes d_a/r_a only (`form_symmetry`), and every datum of every kind on file agrees at every internal speed (`speed_not_forced`, `onFile_no_tagged_pair`)". Why: statement 7, the carrier of "every reading".
23. **Section 0, after "The question, as the SPEC sets it".** Add: "(The words ‘past and future’ are the author's, msg_864, msg_865, msg_871; the phrase ‘not interfering with its own past and future’ is the SPEC's.)" Why: test 1.
24. **The state line's check list.** Add "CHECK-DERIVE-ISPEED done: 23 verdicts; corrections 1 to 24 applied" when the fix is made, and keep the note that the search wave is SPECIFIC; add the members of the checker's class and family of statement 18b and the pair (1, 3) of statement 19 to the list of specific items reported to the author (G8: members of general statements and one pair, not load bearing). Why: G8.

---

## 9. What is not yet understood (exact statements; nothing offered to close them)

1. Which reading of the author's "past and future" is his (ALARM 1).
2. Whether finite ratios ℓ_a/τ_a are bounded on K_C (return −1) among the waves that have both steps (on the circles with return +1 they are not: statement 18b; on all four circles the ratio reaches +∞).
3. The least length over every family on the three-sphere for every pair of degrees other than (1, 3), and for waves that are not made of highest harmonics.
4. How an internal length is read on the rulers of M^{3,1} (row X-m), which the decider of Premise 1 needs.
5. As in the derivation: d_a and r_a of every Form; the admission G_a on the spaces without H-FLOOR; PROD-OV; A3 and A4 on the internal spaces; KILL-CS in Lean.

---

## 10. For the author

1. **ALARM 1.** Your words "it can't interfere with itself in the past and future" (30 November 2026, msg_865) and "the wave function cannot interfere with the past and future versions of itself" (30 November 2026, msg_871) give three different statements, and the mathematics decides each differently. (a) Between the wave's configurations at t + 1 and t − 1: it can hold, and then each tick is at least the wave's least time step; this gives each internal space a floor for its least time step and, on the circles and the spin sphere, a floor for its least length. (b) Between the configuration at t and every past and future configuration (msg_871: "t+1, t-1, etc.", "at all points in time"): it holds for no complete wave on any internal space on file, because every such wave comes back arbitrarily close to its own configuration at some multiple of every tick. (c) As the standing-wave condition (msg_855, msg_1042): it holds for every admitted wave and gives no least step at all. Your later words (5 December 2026, msg_1381) say "every particle has an overlap with every other particle within the causal boundary (this includes in the past and future)" and "The effect is incredibly tiny, but it is non-zero." Which of (a), (b), (c) do you mean? Searched: `interfer|interfier|intefer`, `past and (the )?future`, "past and future versions" in both archives; found msg_864, msg_865, msg_871 (and msg_855, msg_1042, msg_1381), none of which says which configurations are meant beyond "t+1, t-1, etc.". Catalog: the derivation's own searches (section 13) found MSG:864, MSG:865, MSG:871 nearest; not rerun here.
2. *Told, not asked (G8):* specific computations of this check, each a member or an instance of a general statement and not load bearing: the circle waves with equal shares at m, −2m, 3m and at ½, −5/2, 3/2 (members of the class whose ratio of least length to least time step is infinite); the shares 0.56, 0.2, 0.24 at −2, N, −N for N = 15, 31, 63, 127 (members of the family whose finite ratio passes every bound); the spin pair (1, 3) over every family (its ratio crosses v_S at η = 0.10329188668127178395). In plain words: on the circles, how far a wave must be turned before it looks new, compared with how long one must wait, has no upper limit; only the floors keep the fixed ratio, the internal speed d_a.

## 11. For the controller

1. The fix of DERIVE-ISPEED with corrections 1 to 24 (FIX-DERIVE-ISPEED), then the freeze of c5 as corrected (c5-1 `internal_readInside`; c5-2, c5-3, c5-4 as written), each card stated on 𝔔_iso where it uses the Killing bound.
2. ALARM 1 to the author's list (`plan\04_QUESTIONS_FOR_CHRIS.md`), in the words of section 10 item 1.
3. `units-distance-velocity`: U-2 becomes a call (correction 18); its E4 block already names the premise correctly and can be cited by the fixed section 11.
4. The class and the family of statement 18b and the matrix-coefficient formula of statement 19 are general statements the fix may take into R4 (iii); if it does, each needs a Lean card (pure mathematics, Codex's by the division: the class is a statement on the definitions; the family's (ii) is the triangle inequality with the divisibility N | 2k; the formula is an identity on S³ that waits on Mathlib's integrals over S³, as KILL-CS does).

## 12. Files

In `TR\docs\object-granularity\reviews\CHECK-DERIVE-ISPEED_work\`:
- `check_ispeed.py` and `check_ispeed_output.txt` (sections R1, K, F, T, B, S, D, E, P; 28 checks, "ALL TRUE");
- `search_ratio.py` and `search_ratio_output.txt` (the search of statement 18b, not a carrier);
- `unbounded_finite.py` and `unbounded_finite_output.txt` (the family of statement 18b at 50 digits, N = 15, 31, 63, 127);
- `quote_check.py` and `quote_check_output.txt` (19 of 19 quotations found; the phrase "not interfering with its own past and future" in no message);
- `CheckIspeed.lean`, `compile_check.log`, `compile_copy.log` (copies of the files in `LEAN\patterns_codex2\check_derive_ispeed\`).
