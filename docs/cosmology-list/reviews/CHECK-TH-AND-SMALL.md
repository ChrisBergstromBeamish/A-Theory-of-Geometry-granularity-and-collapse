**State: DONE. Monday 7 December 2026, about 05:05 to 05:40 PST (by `date`: 05:36 at the last check-script run, 05:39 at the old-text and word check, `old_text_check.py`: all 33 old texts occur exactly once in the derivation).** Independent check (T2) of `docs\cosmology-list\derive\DERIVE-TH-AND-SMALL.md` and its script `derive\scripts\th_small_checks.py` (sha256 `989d368d88524fe78f63476e5edecc08d10fa3d65278223131b3a22802fd4665`, re-run here: 31 of 31 PASS, as its writer says). The checker did not write the derivation. Every step was recomputed in the checker's own script, with none of the writer's functions. No file was edited but this one and the files in `CHECK-TH-AND-SMALL_scripts\`. No sub-agent, no Codex, no Lean.

**Read for this check:** the derivation whole; its script whole; registry v0.11 entries 2.2, 2.3, 2.5 to 2.7, 3.3 and the change notes of v0.9 to v0.11 (`RULES\PHYSICS_SPRINT_ONE_v0.1\THINGS_THAT_JUST_ARE.md`); `reviews\FRAME-AUDIT.md` item U1; `docs\object-granularity\derive\DERIVE-FOUR-DISTANCE.md` sections 2, 8 and 9; `DERIVE-WINDOW-T.md` sections 5 and 6.3 (WT-1, WT-3′, W3) and its premise rows P5, P6, P15, P18; `docs\objects-framework\derive\DERIVE-TICK-LENGTH.md` items 3, 5, 6 and its ν_U; `docs\cosmo-closure\derive\EDGE_CLOCK.md` line 15 and section on (P); `PART_A_RECOVERY.md` lines 203 and 226; `docs\collapse-domain\derive\COLLAPSE_DOMAIN_DERIVATION.md` line 194 and `reviews\CHECK-COLLAPSE-DOMAIN.md` V33; `docs\cosmology-list\SPEC.md` items b1 and b2; the A2 labels on file (`git grep "named free"`); the author's msg_1478, msg_1499, msg_1501 at their archive files; msg_871 as the coordinator sent it and as `project\history\...\Quarks\Top\Wholes.lean` line 26 holds it word for word. The GRB source: the Science article itself (Abdo et al., Science 323, 1688–1693, 27 March 2009), fetched as a PDF and read through its text streams by `pdf_text_probe.py` (no fetched copy was on file).

**Scripts** (in `CHECK-TH-AND-SMALL_scripts\`):
- `check_th_small.py` (sha256 `a3cb5dfa7fc39babe81f3114d82c69fb7b38c05bc50e008223c05c9c8105ed2a`): K1 to K22, 31 checks, **31 PASS**; output `check_th_small_output.txt` (sha256 `310fdbb33ebe427379091f1d60c09a446ef78b804e6e909319ccb2c025cfd4db`). Exact with sympy and Fractions; mpmath at 80 digits for the constants (50 digits compared with the derivation's strings).
- `pdf_text_probe.py` (sha256 `e482a7ee5d1a20f7b13e65647ee82c7e640c0adef1dc3234c57f0858879382c3`) and its output `grb_source_probe_output.txt` (sha256 `2e155df2fa35a5e8c223f299f7498162594650a701ecf37a9b7bed5994932f83`): the article's sentences around the highest-energy photon, the redshift and Γ_min, as extracted.

---

## 1. Verdict per step

| Step | Verdict | In one line (details in the section named) |
|---|---|---|
| Premise table and law list (section 3) | AGREE AFTER CORRECTION | P12, P15, P19a mislabelled or under-labelled; the unreviewed-laws line omits TS-5's second bound's premises; labels outside the six named (C9 to C13) |
| TS-1 (i), (ii), (iv) | AGREE | recomputed in 3+1 dimensions (K1), on registry 2.7's integrated cross term (K2), in every frame (K4) |
| TS-1 (iii), the own frame | AGREE | K0 = λ·K̄_P keeps the own frame and every least step in it (K3, K5a); a general K0 moves the frame and changes the least step read there (K5b), which the derivation does not use |
| TS-1 (v), overlap sets | AGREE AFTER CORRECTION | the shift must be along each member's own four-velocity; the text says so only through "in its own units" (C14) |
| TS-1, "what it gives" | AGREE AFTER CORRECTION | the class's members are packets of the class the floors are stated over; whether they are admitted quanta, and A2 for them, is to be said (C15) |
| TS-2 | AGREE AFTER CORRECTION | the floor recomputed (K6a, b, c); E_cap and τ_min have no frame stated, and E_cap,O is a third frame (C5, C6) |
| TS-3 | AGREE AFTER CORRECTION | the factor's range recomputed (K7); light along one direction has own energy 0, so the second cap form does not cap it (C7) |
| TS-4 | AGREE AFTER CORRECTION | a wavelength floor needs a frame (C8) |
| TS-5 | AGREE AFTER CORRECTION | lower bounds only, confirmed (also through the edge, section 4); the GRB value is in the LAT's frame, not the frame of E_cap (C3, C4) |
| b2: NARROWED | AGREE | the route from the step is closed in general; what remains (K-X.13 with n_max) is b2's own content, so NARROWED is exact, not SETTLED |
| TH-1 | AGREE | every digit recomputed (K9 to K12) |
| TH-2 (i), (ii), (vi) | AGREE | algebra recomputed (K13) |
| TH-2 (iii), (iv) | AGREE AFTER CORRECTION | what is derived is W3's form (T_O the depth, κħ in place of ħ), not EDGE-CLOCK's P-ID word for word (K14, C16); "without FLIGHT" needs the cap's frame (C17); FLIGHT's meaning (section 5, C12, C18) |
| TH-2 (v) | AGREE AFTER CORRECTION | a ratio of a cap in the sender's own units to a floor in O's units, called a band depth (K15a, b; C19) |
| TH-3 (a) to (d) | AGREE | K16 |
| TH-4 | AGREE AFTER CORRECTION | holds at the form on FLIGHT as section 5 reads it, with REG-PURE or REG-IN and WT-1's bound (C20) |
| Section 5.4 (DERIVE-WINDOW-T section 16, "matches the second") | AGREE AFTER CORRECTION | settled on its premises; "no premise beyond the one it states" is not so (C2) — NARROWING |
| b1: "NARROWED to b2" | AGREE AFTER CORRECTION | the body's own list (0 item 9, TH-4) leaves more than b2 (C1) — NARROWING |
| Numbers | AGREE | GRB 080916C digit for digit at source; π/2, 2/π, π/4, 4/π, κ_c to 50 digits; h/4 exact |
| Words ("mass", "matter") | AGREE AFTER CORRECTION | only inside the author's quotations; but the load-bearing symbol 𝓜_max carries the word in by definition (C9, C10, C11) |
| Attribution of FLIGHT to the author | AGREE AFTER CORRECTION | his words do not state it; a reading of them does (C21, C22, C23) |

---

## 2. Premise audit (section 3), before the recomputation

Each row read against its source on file.

- **P1 (A2).** The source label (granularity SPEC, PART_A_RECOVERY, DERIVE-SHARE-M) is "DERIVED on each named free positive-frequency family; UNTRACED for an interacting pattern", with "finite". The row drops "positive-frequency"; harmless here. What the row does not say: TS-1's shifted packets are, for λ > 0, packets whose modes strictly inside the causal boundary all move to larger own frequencies ((K_j + λK̄_P)² = K_j² + 2λ K_j·K̄_P + λ²K̄_P² > K_j², the Minkowski product of two vectors strictly inside the boundary being positive), so they are not members of the original packet's family when that family has one own frequency. A2 for them is DERIVED only where they form a named free positive-frequency family. This does not touch TS-1 (the floors' statements are about the symbol E := ∫ω|b|²dμ and cannot tell P from P⊕λK̄_P); it is said in C15.
- **P2 (A1).** DERIVE-TICK-LENGTH's row adds "AXIOM (the standing-wave axiom, msg_1047)". AGREE on substance.
- **P3, P4 (registry 2.7, 2.2).** Entries match v0.11 word for word where quoted. The row's "REGISTRY" and "AXIOM" are not among the six labels; see C13.
- **P5, P6 (REG-PURE, REG-IN, REG-WINDOW).** AGREE. Section 5 below shows that, on FLIGHT, these carry more than the table says: TH-2 (ii)'s condition rests on WT-1's bound of the registered step's time part by the time between the two collapse events, which is part of these definitions (DERIVE-WINDOW-T section 5) and UNTRACED as physics.
- **P7, P8, P9, P10, P11.** AGREE.
- **P12 (DEPTH).** "PROVED for every path" is right for the formula `depth_on_own_clock` (D). Its use as the window, that is, which convention is the depth and that the window is read between two collapse events, is a premise, UNTRACED. The row mixes the two. C12.
- **P13, P14.** AGREE.
- **P15 (E_cap = 𝓜_max·C²).** Two findings. (a) Frame: FRAME-AUDIT U1 found E_cap in four frames across four files; this one file uses it in three (section 4). The row names none. (b) The symbol 𝓜_max is defined on file only as the author's "Mmax (maximum mass)" (msg_1247); a load-bearing premise that defines E_cap through it carries that word into load-bearing mathematics, which msg_1503 rules out ("we can't use the term "mass" or "matter" in math or prose when the argument is load bearing or meant to describe math that is load bearing."). Nothing in the derivation uses 𝓜_max except to name E_cap. C9.
- **P16, P17, P18, P19.** AGREE.
- **P19a (FLIGHT).** UNTRACED is right. Its support is overstated: msg_317 ("ε is anchored at ħ/T_H. It connects planks constant to the big bang.") does not state that the deepest quanta took no step of their own; a reading of it with msg_151 does. "The check's words" are an assistant's, UNTRACED. And the test asked for (section 5) gives FLIGHT a definite meaning under registry 2.2 and 2.3, which the row should carry. C11.
- **P20 to P24.** AGREE.
- **Law list.** AGREE; no law is offered to be imposed.
- **"Unreviewed laws and imports the results rest on."** TS-5's second bound, E_cap ≥ κħ/(σ·c_P·τ_A), rests on TH-2 (ii)'s premises (R-OWN, LAST, DEPTH, REG-PURE or REG-IN with WT-1's bound), and "from its sender's" besides on FLIGHT; the line lists TS-5 under "none beyond A2 and the literal reading". C4.
- **Labels outside the six.** AXIOM, REGISTRY, DEFINITION, NOT FIXED, "mathematics", "not on file; a symbol". THEORY_COMMON line 72 names the six. The series uses these words throughout; C13 adds one sentence saying what each stands for, without relabelling the series.

---

## 3. TS-1, tested hardest

**What the minimum step is defined by, and whether the shift keeps each.** Registry 2.2 v0.10 defines the step through Pass P η = {(x, t) : ‖P.pairing x t‖ ≤ η} and d = ‖x‖ + c|t|, "x and t ... measured in the frame that moves with the particle, in that frame's own units" (msg_1485). Registry 2.7 v0.11 reads "can't interfere with itself" as the integrated cross term of the wave with its shifted copy, and the author reads the distance in four dimensions (msg_1483: "it's a minimum distance in x,x,y and t, not x,y,z"). So the step is fixed by four things: the pairing's modulus on steps, the integrated cross term, the frame moving with the particle, and a distance on steps read in that frame.

1. **The pairing's modulus.** |A|² = Σ_ij p_i p_j e^{i(θ_i − θ_j)}, and every θ_i − θ_j depends only on K_i − K_j, which a common shift leaves alone (K1a); A_{P⊕K₀} = e^{iθ₀}·A_P in 3+1 dimensions with four modes (K1b). Kept, at every step and every η.
2. **The integrated cross term (v0.11).** Computed exactly on a ring with integer wave numbers, two modes sharing one wave number with different frequencies so that cross terms survive the integral: the shifted overlap is e^{i(k₀x₀ − Ωt₀)} times the old one (K2). Kept.
3. **The frame moving with the particle.** For K₀ = λ·K̄_P the centre velocity C²k̄/ω̄ is unchanged (K3a, three dimensions) and the own energy becomes (1 + λ)E₀ (K3b). For a general K₀ the own frame moves: in the exact example of K5 (C = 1; half the action at (k, ω) = (0, 2) and half at (1, 4)) the own frame's velocity is 1/6; the pure frequency shift K₀ = (0, 9) moves it to 1/24, and the least d₊ read in the own frame changes from √35·π/11 = 1.6896284349669864710 to 1.6028243703716581850 (20 digits shown), on the very same zero set (K5b). With K₀ = λ·K̄_P it is the same, √35·π/11 (K5a). **So TS-1 survives in the form the derivation states, the class {P⊕λK̄_P}; for a general K₀, (i), (ii) and (iv) hold and (iii) does not.** The derivation uses only the first. AGREE.
4. **The distance on steps.** The zero set is one set of events and the frame is the same, so every distance read on steps in that frame gives the same least step: d₊, four squares d₂, the interval, and q_P (which is a function of the phase differences only). TS-1 holds for each reading of msg_1483's four-dimensional distance.
5. **Every frame (FRAME-AUDIT U1).** With K₀ = λ·K̄_P the mean four-wavevector becomes (1 + λ)·K̄_P, so the energy read in any frame rises by the factor 1 + λ (K4: a boost at every β); A3.2 multiplies every frequency read at another place by one factor, the same for P and for the shift. So the shift raises the own energy, the sender's reading, each observer's reading and A's reading by the same factor: **no floor on steps gives a cap in any of the four frames U1 lists.** This is what TS-1 (iv) says; K4 makes it exact for the cap in each frame.
6. **The overlap set (v).** ν_U is built member by member with φ_l = f_l/γ_l (DERIVE-TICK-LENGTH item 3), so each member's law is in its own frame; "each member by Ω/φ_l in its own units" is then a pure frequency shift in the member's own frame, which is along its own four-velocity and keeps its own frame (K3a). Right as meant; C14 says it.
7. **The class.** The members P⊕λK̄_P are packets of "every packet over every mode measure", the class each floor is stated over (DEFINITION). For λ > 0 their modes inside the boundary have larger own frequencies than P's (section 2, P1). Whether they are admitted quanta is K-X.13's question, and A2 for them is DERIVED only where they form a named free family. The conclusion is untouched: a floor's statement that cannot tell P from P⊕λK̄_P cannot give a cap; a cap, if any, comes from which modes are admitted (TS-4). C15 adds this so that the class's status is stated, not left implicit.

**Verdict on b2.** TS-1 closes the route from the step to the cap in general; TS-2 holds the other way (K6a: the pure-time floor ω̄·t ≥ π/2 at every zero recomputed from cos u + (2/π)(u + sin u) ≥ 1 for u ≥ 0, with equality only at u = π; K6b, K6c). What remains is K-X.13 with n_max, which is what the SPEC's b2 asks ("Granularity's top frequency K-X.13, so E_cap's value"). NARROWED is the exact state: the question is not settled, and one route to it is shown to give nothing.

---

## 4. Frames: in which frame each E_cap is read, and whether each step converts it

The author's words, msg_1499: "everything needs to be frame of reference dependent and converted into the frame of reference that the observer exists in."

| Where | E_cap read in | Converted into the observer's frame? |
|---|---|---|
| TS-1 (iii) | the packet's own frame (registry 2.2's), own energy (1 + λ)E₀ | not needed: K4 shows the rise is the same factor in every frame |
| TS-2, τ_min = h/(4E_cap) | not stated. The pure-time floor holds in any one frame with E and t both read there. With registry 2.2, for a quantum with an own frame: own energy and own clock. Light has no own frame and, along one direction, own energy 0 (K8): its τ_min can only be read in the sender's frame at the sender's place | no; C5 |
| TS-2 and 0 item 2, E_cap,O/ε_O = T_O/τ_min,O | O's units (the Granularity SPEC's "each observer's class with its own cap", a third frame of U1) | the relation to TH-2's E_cap is not stated: for quanta from a place x it is E_cap·s(x), one number for O only where s is one number on O's past light paths; C6 |
| TS-3 | two forms: each quantum's own energy at its sender, or a packet's own energy in its own frame | the second does not cap light along one direction (own energy 0, K8); C7 |
| TS-5, first line, E_cap ≥ E₀ | the registered quantum's own energy (its sender's frame, with TH-2) | yes, as an inequality between own energies |
| TS-5, GRB 080916C | the LAT's frame (13.22 GeV is a reconstruction in the detector) | **no**: as a bound on the sender-frame E_cap it needs E_cap ≥ E_h/s, s the share from the sender to the LAT, which nothing read here gives; C3 |
| TH-2 (ii) to (iv), TH-4 | each quantum's own energy at its sender (Document 6; EDGE-CLOCK), converted by s = σ·c_P/φ_O | **yes**: E_q = E₀·s in O's units, and the window is on O's clock |
| TH-2 (iii), "Without FLIGHT" | the own energy at the place of last collapse, read there | needs a statement: a quantum sent with own energy E₀ at clock rate σ_send has, read by still observers at a place of clock rate σ, the energy E₀·σ_send/σ, larger than E₀ wherever σ < σ_send; the bound needs E_cap to cap each quantum's own energy at the place of its last collapse; C17 |
| TH-2 (v), "band depth" | E_cap in the sender's own units divided by ε_O in O's units | **no**: converted, E_cap·s = ε_O at the edge and the band depth there in O's units is 1 (K15a, K15b); C19 |

**TS-5 through the edge, checked further.** On R-OWN, FLIGHT and CAP-SENT the edge gives E_cap = ε_O/s_edge (D9), so an observed least registered energy ε_O and the share at the edge would read E_cap. That is not an upper bound from observation either: ε_O is the infimum of what O registers, every registration bounds it from above only, and fixing it needs a statement that nothing below it registers. TS-5 holds on this route too. Said here as a check, not as a correction.

---

## 5. FLIGHT, tested directly (with the coordinator's three questions)

The premises, labelled. Registry 2.2 (the author's AXIOM: NEAREST at the least d among passing next configurations; "A step is the move of the whole wave configuration between two successive collapses"; the frame moving with the particle). Registry 2.3: "It happens at all times, and carries motion to the next frame". The author's msg_871 (HINT), quoted as the coordinator sent it and as the Lean file holds it: "Finally, remember that it happens in all times as well. This is how motion is carried to the next frame (t+1). When we collapse at t, we also collapse at t+1, t-1, etc." and "Otherwise, there's no way to encode motion in the geometry." Registry 2.6 (a passing next configuration exists wherever it acts). Registry 2.7 read literally (η = 0) with msg_1489: "itself one step before" is "(a) the same wave shifted in space and time", and "(b) is also true". msg_1478 (HINT): "It's not a step of B becaue B didn't do it, A did it."

**What the mathematics gives.**

- **F1. No act of NEAREST keeps a configuration.** At η = 0 the identity step has |A(0)| = 1 (K18), so it is not passing; every act of the collapse that 2.2 describes takes a zero of the wave's own pairing. "The collapse acts at every step without registering a new configuration" is therefore not an act 2.2 describes on q's own wave.
- **F2. A quantum of light along one direction does not change along its own path.** Its pairing at the displacement of its own flight, (L·n, L/C), is 1 exactly, for every number of modes and every L (K17): every phase ω_j(n·x/C − t) is zero there. So that displacement is a passing step at no η < 1.
- **F3. It has no frame that moves with it.** Its own energy is 0 (K8). In a frame moving along n at βC its least d₊ is C·s₀·√((1 + β)/(1 − β)), s₀ its least zero of n·x/C − t; this has no bound as β → 1 (K19). Read in that limit, NEAREST gives it no step of its own on its way. Registry 2.2's frame clause does not cover this case; the limit reading is not on file.
- **F4. A quantum with an own frame meets its own zeros along its own path.** Along x = v·t its pairing equals its own-frame pure-time pairing (K21), so its own path passes a zero at each own-frame pure-time zero (μ_q at the first). Light with a spread of directions also has zeros on a path (K20: two directions at angle α, a zero on the path of one at L = πC/(ω(1 − cos α))).
- **F5. NEAREST on q's own sequence, with the step as the displacement between the two collapse events.** Then the step from q's sending to its registration must be q's least passing step. For light along one direction (F2) it is passing at no η < 1; for any other quantum it is least only where the flight is its least passing step. So on this reading FLIGHT fails for every flight longer than q's least step, and a quantum of light along one direction cannot go from its sending to its registration in one step at all.
- **F6. The step as msg_1489's (a), the shift relating the two configurations.** If the sending collapse fixes q's configuration at all times (msg_871's "When we collapse at t, we also collapse at t+1, t-1, etc."; msg_1483's "everything exists"), the configuration is one wave on all of M3,1 and its motion is in it (for light, F2: carried along its path unchanged). The step from the sending to the registration is then the shift X with A_q(X) = 0 that NEAREST makes least; its time part is set by q's spectrum (at least κQ/E by the zero floor), not by the flight. The flight's duration on O's clock, φ_O·τ_A (DEPTH), is the time between the two collapse events, a different number.

**The coordinator's questions, answered by the mathematics.**

1. **Does FLIGHT, as the derivation uses it, conflict with 2.3?** Not with 2.3 as msg_871 words it. Read as one collapse acting at every time at once, 2.3 needs no further act on q's way, and the sending collapse is itself "at t+1, t-1". It does conflict with 2.3 read as successive acts of NEAREST on q's own wave: by F1 each such act takes a zero, so q's own last collapse lies within one least passing step of its registration (WT-3′), and FLIGHT fails wherever the flight is longer (F5). In both readings, FLIGHT also conflicts with 2.2 if 2.2's step is the displacement between the two collapse events (F5).
2. **What FLIGHT must mean under 2.3.** By F1, not "the collapse acts at every step without registering a new configuration": no act of 2.2 keeps q's configuration. What is consistent with 2.2, 2.3 and 2.7: no collapse takes a new configuration of q's own wave between its sending and its registration; the "collapse at t+1" on the way is the sending collapse itself, read at t+1, which carries q's motion; and 2.2's step between the sending and the registration is the shift relating the two configurations (msg_1489's (a)), not the displacement between the two events (F6).
3. **Does TH-2 survive under that meaning?** Yes, as written and on the premises it lists, with one change of carrier. (i) W_q = φ_O·τ_A stands as the time between the two collapse events (DEPTH), but it is no longer the time part of the registered step (F6). (ii) The condition E₀·σ·c_P·τ_A ≥ κħ follows only through WT-1's bound: the registered step's time part on O's clock is at most W_q (part of REG-PURE or REG-IN and REG-WINDOW, DERIVE-WINDOW-T section 5: DEFINITIONS, UNTRACED as physics). FLIGHT does not carry the bound. Without the bound, every quantum's own least shift meets its own floor whatever its flight, and no edge follows. (iii), (iv) and TH-4 then stand on R-OWN, LAST, DEPTH, REG-PURE or REG-IN with WT-1's bound, REG-WINDOW and FLIGHT so read (CAP-SENT for equality). On the other reading of 2.3 (successive acts of NEAREST on q's own wave), (i), (ii) and (vi) stand with the window one own step, and (iii), (iv) and TH-4's edge do not hold: nothing on file bounds the window (WT-3′).

**What is not yet understood (exact; nothing offered to close it).** Whether 2.2's step between two collapses of one wave is the displacement between the two collapse events or the shift relating the two configurations (msg_1489 says both (a) and (b) are true, and the two give different windows: F5, F6). What bounds the registered step's time part by the time between the two events (WT-1's bound), if anything does. How registry 2.2's frame clause reads for a quantum with no frame that moves with it (F3).

---

## 6. Numbers, digit for digit

- **GRB 080916C, read at source** (Abdo et al., Science 323, 1688–1693, 27 March 2009; printed page 1689, as extracted): "The highest energy photon was observed during interval d: E_h = 13.22 (+0.70, −1.54) GeV" (in the PDF's glyphs: "Eh¼ 13 : 22þ 0 : 70 [minus glyph] 1 : 54GeV"). The derivation's value, its uncertainties, their order and the unit agree. The interval is [11.68, 13.92] GeV exactly (K22). The same page prints "GRONDdeterminedtheredshift ofthissourcetobe z =4.35 T 0.15" (T the ± glyph) and, for the least bulk Lorentz factor, "For z =4.35,weobtain Gmin=608 T 15and887 T 21intimebinsdandb". Both carry models (a photometric redshift; a pair-opacity estimate): IMPORT; nothing is computed with them here. They show only that, on the paper's own reading, the sender's frame is not the LAT's (section 4, C3).
- **Constants.** π/2, 2/π, π/4, 4/π: each of the derivation's 50-digit strings equals the value at 80 digits rounded to 50 (K9). κ_c from tan y = 2y: 0.72461135377670847573899045352563178434786510183839, all 50 digits as printed, and agrees with a direct maximisation of (1 − cos u)/u (K10). h/4 = 1.6565175375 × 10⁻³⁴ J s exactly from the SI defining value h = 6.62607015 × 10⁻³⁴ J s (K11). No rounded value is carried into any calculation.
- **The writer's script.** S11b and S11d are identities (a derivative of κħ/T; x/y·y = x) and carry nothing; S6b checks cos(π/2) = 0. None is load bearing (the inequalities they name are one line each), so no correction.

## 7. Words

- "mass" and "matter" appear three times (lines 36, 40, 42), each inside the author's quoted words (msg_1473, msg_1381, msg_1247); none in a load-bearing sentence.
- The symbol 𝓜_max (msg_1247: "Mmax (maximum mass)") stands in load-bearing places: P15 ("E_cap = 𝓜_max·C²", DEFINITION) and 4.5 ("msg_1247's 𝓜_max·C²"), and in the setup line 54. Defining a load-bearing quantity through it carries the word in by definition. C9, C10, C11 define E_cap as the largest own energy of a quantum in the frame each use names; msg_1247 stays as the HINT for its finiteness.
- No other word the brief bars appears in the derivation's own sentences that this check read.

## 8. Physics item 8: where the established premises stop holding, as recomputed

- **LMAX** (a least length or duration sets a largest energy): stops holding for every floor on steps, in every frame (K1, K2, K4, K5a). The burden is on LMAX's premise that a floor on steps is a floor on each mode's wavelength. The derivation states this; this check adds that it holds in each of U1's four frames and on registry 2.7's integrated reading.
- **CT** (one cosmic time; one age for every comoving observer): the algebra of TH-2 and TH-3 recomputed (K13, K16). On R-OWN with FLIGHT as section 5 reads it, each observer has its own T_O. The burden stays on CT's premise; the observation the derivation names (least own energy registered by detectors of one make at different clock rates) is the one that decides.
- **GR-C** ("no least registrable energy"): stops wherever T_O is finite, on TH-2's premises with WT-1's bound (section 5). Agreement found, not a result: along its own path a quantum of light along one direction does not change (K17), and no frame moves with it (K8, K19), as special relativity has it.

---

## 9. Corrections

Each gives the exact old text in DERIVE-TH-AND-SMALL.md, the exact new text and the reason. Apply word for word.

**C1 (NARROWING).** Three places.
- Line 1, old: `b1 is NARROWED to b2: h/(4T)` — new: `b1 is NARROWED (on R-OWN with FLIGHT, its form is fixed and its value waits on b2 and on the arrangement along each observer's past light paths; NU-W1, FLIGHT and DEPTH remain): h/(4T)`
- Section 0 item 9, old: `**b1: NARROWED to b2.** Settled:` — new: `**b1: NARROWED (to b2, the arrangement, NU-W1, FLIGHT and DEPTH).** Settled:`
- Section 8, old: `**b1 (T_H): NARROWED to b2.**` — new: `**b1 (T_H): NARROWED (to b2, the arrangement, NU-W1, FLIGHT and DEPTH).**`
- *Reason.* TH-4 itself says the value "waits on **b2 (E_cap)** and on the arrangement along past light paths", and section 0 item 9 lists NU-W1, FLIGHT, DEPTH and the arrangement as not yet understood. "NARROWED to b2" says less remains than the mathematics leaves. *Why a narrowing:* the headline claimed one remaining item; TH-4's own form f(E_cap, σ, c_P, τ_A) has more.

**C2 (NARROWING).** Three places.
- Section 0 item 7, old: `holds on R-OWN at every observer, with no premise beyond the one it states, and it leads;` — new: `holds on R-OWN at every observer, on FLIGHT (which it states, read as P19a reads it), LAST, DEPTH, REG-PURE or REG-IN with WT-1's bound and REG-WINDOW, and it leads;`
- Section 5.4, old: `**"Matches the second" holds on R-OWN for every observer, with no premise beyond the one the sentence states.** It leads.` — new: `**"Matches the second" holds on R-OWN for every observer, on FLIGHT (the premise the sentence states, read as P19a reads it), LAST, DEPTH, REG-PURE or REG-IN with WT-1's bound, and REG-WINDOW.** It leads.`
- Section 11, old: `and the check's paragraph 5 is shown to hold with no premise beyond the one it states (FLIGHT).` — new: `and the check's paragraph 5 is shown to hold on FLIGHT (the premise it states, read as P19a reads it) with LAST, DEPTH, REG-PURE or REG-IN with WT-1's bound, and REG-WINDOW.`
- *Reason.* TH-2's own heading names R-OWN, LAST, DEPTH, REG-PURE or REG-IN and REG-WINDOW besides FLIGHT, and section 5 of this check shows TH-2 (ii)'s condition passes through WT-1's bound. *Why a narrowing:* the sentence said one premise; the derivation uses five.

**C3 (frame).** Section 4.5, old: `It is an energy in the detector's units, a lower bound on that detector's cap only, and a specific case (S) flagged to the author there;` — new: `It is an energy in the LAT's frame. It bounds from below only a cap read in that frame; as a bound on the cap of TH-2 and of the first line above (each quantum's own energy at its sender) it gives E_cap ≥ E_h/s, s = σ·c_P/φ_O the share from the sender to the LAT, which no reading at source here gives (the article prints the photometric redshift "z = 4.35 ± 0.15" and, for interval d, a least bulk Lorentz factor Γ_min = 608 ± 15, each with a model inside it: IMPORT; nothing is computed with them). It is a specific case (S) flagged to the author there;`
- And section 0 item 5, old: `a specific case flagged there; a lower bound only, and nothing here rests on it.` — new: `a specific case flagged there; a lower bound only, in the LAT's frame (converted to the sender's own frame only through the share s, not read here), and nothing here rests on it.`
- *Reason.* msg_1499 and FRAME-AUDIT U1: the derivation's E_cap is the sender-frame cap; the value is the detector's. Not a narrowing: nothing rested on the value.

**C4 (premises of TS-5's second bound).**
- Section 4.5, old: `so **E_cap ≥ κħ/(σ·c_P·τ_A)** from its sender's clock rate and light time (S11d).` — new: `so **E_cap ≥ κħ/(σ·c_P·τ_A)** from the clock rate and light time of the place of its last collapse (its sender's on FLIGHT), on TH-2 (ii)'s premises: R-OWN, LAST, DEPTH, REG-PURE or REG-IN with WT-1's bound (S11d).`
- Section 3, old: `**Unreviewed laws and imports the results rest on:** TS-1, TS-2, TS-5: none beyond A2 and the literal reading (mathematics otherwise);` — new: `**Unreviewed laws and imports the results rest on:** TS-1, TS-2, TS-5: none beyond A2 and the literal reading (mathematics otherwise), except TS-5's second bound, which rests on TH-2 (ii)'s premises and, for "its sender's", on FLIGHT;`
- *Reason.* The bound is TH-2 (ii) applied; its premises go with it. TS-5's main result (lower bounds only) is unchanged.

**C5 (frame of TS-2).** Section 4.2, old: `- **With a cap** E ≤ E_cap and Q ≥ ħ, at the literal reading: every pure-time zero has |t| ≥ (π/2)·ħ/E_cap = **h/(4E_cap) =: τ_min**,` — new: `- **With a cap** E ≤ E_cap and Q ≥ ħ, E and t read in one frame (for a quantum with an own frame, registry 2.2's: E_cap a cap on its own energy E₀ and τ_min on its own clock; for light, which has no own frame and, along one direction, own energy 0, the sender's frame at the sender's place, with TH-2's E_cap), at the literal reading: every pure-time zero in that frame has |t| ≥ (π/2)·ħ/E_cap = **h/(4E_cap) =: τ_min**,`
- *Reason.* The floor E·|t| ≥ (π/2)Q holds in any one frame with both read there (K6a); registry 2.2 v0.10 names the frame; msg_1485, msg_1499. Not a narrowing.

**C6 (E_cap,O, a third frame).** Two places.
- Section 4.2, old: `The band depth E_cap,O/ε_O = T_O/τ_min,O: the window measured in least steps (S10c; JOIN-1).` — new: `The band depth E_cap,O/ε_O = T_O/τ_min,O, all in O's units, with E_cap,O the cap read in O's units (for quanta from a place x, E_cap·s(x); one number for O only where s is one number on O's past light paths): the window measured in least steps (S10c; JOIN-1).`
- Section 0 item 2, old: `The band depth E_cap,O/ε_O is the window measured in least steps, T_O/τ_min,O (S10c).` — new: `The band depth E_cap,O/ε_O, all in O's units (E_cap,O = E_cap·s(x) for quanta from a place x), is the window measured in least steps, T_O/τ_min,O (S10c).`
- *Reason.* FRAME-AUDIT U1 lists E_cap,O ("each observer's class with its own cap") as a frame of its own; the derivation's E_cap elsewhere is the sender's. Not a narrowing.

**C7 (TS-3).** Section 4.3, old: `or on a packet's own energy E₀ = √(E² − C²‖P_k‖²) in its own frame (one number for every observer at the place; msg_1485's frame), and between places it is read through A3.2.` — new: `or on a packet's own energy E₀ = √(E² − C²‖P_k‖²) in its own frame (one number for every observer at the place; msg_1485's frame), and between places it is read through A3.2. The second form does not cap light along one direction, whose own energy is 0 (E² = C²‖P_k‖²); for light only the first form caps, and it is the one TH-2 uses.`
- *Reason.* K8. Not a narrowing; it says which of the two forms reaches light.

**C8 (TS-4, frame of a wavelength floor).** Section 4.4, old: `- **A floor ℓ* on each mode's wavelength in M3** (a statement on modes, not on steps; not on file): ‖k_j‖ ≤ 2π/ℓ*, so ω_j ≤ 2πC/ℓ* for every mode on the causal boundary;` — new: `- **A floor ℓ* on each mode's wavelength in M3** (a statement on modes, not on steps; not on file; read in one frame, since by TS-3's factor no wavelength floor is one number for every observer at a place: for a quantum with an own frame its own, for light the sender's at its place): ‖k_j‖ ≤ 2π/ℓ*, so ω_j ≤ 2πC/ℓ* in that frame for every mode on the causal boundary;`
- *Reason.* K7 (the factor takes every positive value); msg_1485. Not a narrowing.

**C9 (P15: frame and the word).** Section 3, old: `| P15 | E_cap = 𝓜_max·C² | DEFINITION (msg_1247) | TS-2, TS-5, TH-2 (iii), TH-4 |` — new: `| P15 | E_cap: the largest own energy of a quantum, in the frame each use names (TS-1 (iii) and TS-2 for a quantum with an own frame: its own energy in registry 2.2's frame; TS-5, TH-2, TH-4: each quantum's own energy at its sender, Document 6's; E_cap,O: read in O's units, E_cap·s; the GRB value: the LAT's frame) | DEFINITION; its finiteness HINT (msg_1247) | TS-2, TS-5, TH-2 (iii), TH-4 |`
- *Reason.* msg_1503 (𝓜_max is defined on file only as "maximum mass"); msg_1499 and U1 (frames). Not a narrowing: no step used 𝓜_max except as a name.

**C10.** Section 4.5, old: `E_cap is the largest own energy of a quantum (msg_1247's 𝓜_max·C²), so every element of the set is at most E_cap` — new: `E_cap is the largest own energy of a quantum, each at its sender (P15; its finiteness msg_1247, HINT), so every element of the set of own energies is at most E_cap`
- *Reason.* As C9.

**C11 (the setup line, his words kept).** Section 1, old: `E_cap = 𝓜_max·C² is a defined symbol, and the formulas hold for every finite value (msg_1247);` — new: `E_cap, the largest own energy of a quantum, is a defined symbol (msg_1247 names it through his 𝓜_max; his msg_1503 keeps that word out of load-bearing text), and the formulas hold for every finite value (msg_1247);`
- *Reason.* msg_1503 is the newer word on the same symbol and leads; his msg_1247 stays quoted in section 1 as it is.

**C12 (P12, DEPTH's label).** Section 3, old: `| P12 | DEPTH (`depth_on_own_clock` (D)) | PROVED for every path (EDGE-CLOCK, checked; Lean in PC2, held by `unify-gravity` UG-2); which convention is the depth: not fixed on file | TH-2 (i) |` — new: `| P12 | DEPTH (`depth_on_own_clock` (D)) | the formula DERIVED for every path (EDGE-CLOCK, checked; Lean in PC2, held by `unify-gravity` UG-2); its use as the window (which convention is the depth, and that the window is the time between the two collapse events, bounding the registered step's time part through WT-1): UNTRACED | TH-2 (i), (ii) |`
- *Reason.* Section 5, F6: the window and the registered step's time part are different numbers when the step is msg_1489's (a). Not a narrowing of a result: the result's premises were already named; this labels them.

**C13 (labels outside the six).** Section 3, old: `**Uses of conservation.** A3.2 (with the clock step` — new: `**Labels.** AXIOM, REGISTRY, DEFINITION, NOT FIXED and "mathematics" in the table are this series' words beside THEORY_COMMON's six: AXIOM and REGISTRY for the author's registry entries (the Collapse object's mathematics as he wrote it); DEFINITION for a symbol's meaning (no truth value); NOT FIXED for K-X.13's open state; "mathematics" for theorems called. None is a seventh kind of support.\n\n**Uses of conservation.** A3.2 (with the clock step` (the `\n\n` is a paragraph break).
- *Reason.* The brief and THEORY_COMMON line 72 name six labels.

**C14 (TS-1 (v)).** Section 4.1, old: `- **(v)** For an overlap set U: shift every member so that each frequency in A's units rises by one Ω (each member by Ω/φ_l in its own units).` — new: `- **(v)** For an overlap set U: shift every member along its own four-velocity, a pure frequency shift of Ω/φ_l in its own frame and units (so each member keeps its own frame, as in (iii)), so that each frequency of ν_U in A's units rises by one Ω.`
- *Reason.* Section 3, item 6; registry 2.2's frame (msg_1485). Not a narrowing.

**C15 (TS-1, the class).** Section 4.1, old: `holds members whose top frequency and own energy exceed Ω₀ and QΩ₀.` — new: `holds members whose top frequency and own energy exceed Ω₀ and QΩ₀. The members are packets of the class every floor is stated over (every packet over every mode measure: DEFINITION); for λ > 0 each mode strictly inside the causal boundary moves to a larger own frequency ((K_j + λK̄_P)² = K_j² + 2λK_j·K̄_P + λ²K̄_P² > K_j²), so whether the members are admitted quanta is K-X.13's question, and A2 for them is DERIVED only where they form a named free positive-frequency family. That changes nothing in TS-1: a floor that cannot tell P from P⊕λK̄_P cannot give a cap.`
- *Reason.* Section 2, P1; section 3, item 7. Not a narrowing: it states the class's status, and TS-1's statement about floors stands as written.

**C16 (TH-2 (iii), what is derived).** Three places.
- Section 5.2 (iii), old: `So **W3's P-ID (T_H is the depth of the observer's own edge on its own clock), UNTRACED in EDGE-CLOCK, is DERIVED on R-OWN, LAST, DEPTH and FLIGHT** (CAP-SENT for the equality).` — new: `So **W3's form of P-ID, with κħ in place of ħ (T_O, the supremum of O's windows, is the depth of O's own registration edge on O's own clock, and T_H = T_O/κ), UNTRACED in EDGE-CLOCK, is DERIVED on R-OWN, LAST, DEPTH, REG-PURE or REG-IN with WT-1's bound, and FLIGHT read as P19a reads it** (CAP-SENT for the equality). T_H is the depth of EDGE-CLOCK's own edge (the edge at ħ) exactly where σ·c_P is one number at the two edges (CHECK-TH-AND-SMALL K14).`
- Section 0 item 7, old: `So W3's P-ID (T_H the depth of O's own edge), UNTRACED in EDGE-CLOCK, is DERIVED on R-OWN with FLIGHT, and msg_317's window is it:` — new: `So W3's form of P-ID with κħ (T_O the depth of O's own edge; T_H = T_O/κ), UNTRACED in EDGE-CLOCK, is DERIVED on R-OWN with FLIGHT (and LAST, DEPTH, REG-PURE or REG-IN with WT-1's bound), and msg_317's window is it:`
- Section 13 item 4, old: `derivable on R-OWN with LAST, DEPTH and FLIGHT (TH-2 (iii)); its UNTRACED label could point here.` — new: `derivable in W3's form (κħ in place of ħ: T_O the depth, T_H = T_O/κ) on R-OWN with LAST, DEPTH, REG-PURE or REG-IN with WT-1's bound, and FLIGHT read as P19a reads it (TH-2 (iii)); its UNTRACED label could point here.`
- *Reason.* EDGE-CLOCK's P-ID reads T_H as the depth of the edge at ħ; TH-2 gives T_O as the depth of the edge at κħ and T_H = (2/π)·T_O, as TH-2 (iv) itself writes. The two agree only where σ·c_P is one number at both edges (K14). *Why a narrowing:* "T_H is the depth" is stronger than what is derived where σ·c_P differs between the two edges.

**C17 (NARROWING, TH-2 (iii) without FLIGHT).** Section 5.2 (iii), old: `Without FLIGHT, T_O ≤ φ_O·τ_O still holds,` — new: `Without FLIGHT, T_O ≤ φ_O·τ_O still holds where E_cap caps each quantum's own energy at the place of its last collapse, read there (each last collapse a sending in Document 6's sense),`
- *Reason.* A quantum sent with own energy E₀ at clock rate σ_send is read by still observers at a place of clock rate σ as E₀·σ_send/σ, above E_cap wherever σ < σ_send. The bound uses E_cap at the place of last collapse. *Why a narrowing:* the sentence held for every last collapse; the mathematics needs the cap read there.

**C18 (FLIGHT, tested).** Section 8 item 5a, old: `msg_1478 makes another body's collapse no step of it. Without FLIGHT,` — new: `msg_1478 makes another body's collapse no step of it. Tested (CHECK-TH-AND-SMALL section 5): registry 2.3 as msg_871 words it ("When we collapse at t, we also collapse at t+1, t-1, etc.": one collapse acting at every time) needs no further act on q's way, so FLIGHT does not conflict with 2.3 on that reading; at η = 0 no act of NEAREST keeps q's configuration (|A(0)| = 1), so FLIGHT means that no collapse takes a new configuration of q's own wave between its sending and its registration. On that meaning 2.2's step from the sending to the registration is the shift relating the two configurations (msg_1489's (a)), whose time part is not the flight's: TH-2 (ii)'s condition then rests on WT-1's bound of the registered step's time part by the time between the two events (REG-PURE or REG-IN, UNTRACED as physics), not on FLIGHT. Read as the displacement between the two events, the step is passing at no η < 1 for a quantum of light along one direction (|A| = 1 along its own path) and is least for no other quantum whose flight is longer than its least passing step, so FLIGHT fails on that reading. Registry 2.2's frame does not exist for light; in frames moving with it at βC its least d₊ grows without bound as β → 1, so NEAREST read in that limit gives it no step on its way; that limit reading is not on file. Without FLIGHT,`
- *Reason.* The brief's test and the coordinator's three questions; section 5 (K17 to K21). Not a narrowing: FLIGHT was UNTRACED and stays so; this says what it must mean and what carries TH-2 (ii).

**C19 (TH-2 (v), frames).** Section 5.2, old: `- **(v) The band depth** E_cap·T_O/(κħ) = φ_O/(σ·c_P) at the edge, the inverse of the share there (S11c), as D9 has it (E_cap·s = ε at the edge for every quantum).` — new: `- **(v) The cap at the edge, read in O's units.** Converted into O's units, the cap's quantum from the edge has energy E_cap·s = ε_O (D9): the band depth in O's units at the edge is 1. The ratio E_cap·T_O/(κħ) = φ_O/(σ·c_P) = 1/s (S11c) divides the cap in the sender's own units by ε_O in O's units: two frames, not one band depth.`
- *Reason.* msg_1499; FRAME-AUDIT U1; K15a, K15b. Not a narrowing.

**C20 (TH-4).** Section 5.5, old: `- **On R-OWN with FLIGHT: yes at the form; its value waits on E_cap.**` — new: `- **On R-OWN with FLIGHT (read as P19a reads it) and REG-PURE or REG-IN with WT-1's bound: yes at the form; its value waits on E_cap and on the arrangement.**`
- *Reason.* Section 5, question 3; TH-4's own next sentences name the arrangement. *Narrowing:* only of the bold line, to what its paragraph says.

**C21 (P19a).** Section 3, old: `| UNTRACED; it is what the check's words "a quantum that has not collapsed since one shared moment" and msg_317's window from the start state; against it,` — new: `| UNTRACED; stated by a reading of msg_317 with msg_151 (HINT) and by the check's words "a quantum that has not collapsed since one shared moment" (an assistant's, UNTRACED). Under registry 2.2 and 2.3 (CHECK-TH-AND-SMALL section 5) it means: no collapse takes a new configuration of q's own wave between its sending and its registration, the sending collapse acting at every time (msg_871), with 2.2's step between the two collapses the shift relating the two configurations (msg_1489's (a)); read with the step as the displacement between the two events, it fails (for light along one direction that displacement is passing at no η < 1); against it,`
- *Reason.* PREMISE_RULE: a document is not a source; msg_317's words do not state FLIGHT. Section 5. Not a narrowing of a result.

**C22 (attribution, line 1 and section 0 item 7).**
- Line 1, old: `(FLIGHT, which his window from the start states)` — new: `(FLIGHT, a reading of his window from the start, UNTRACED)`
- Section 0 item 7, old: `(FLIGHT, which is what msg_317's window from the start and the check's "a quantum that has not collapsed since one shared moment" state)` — new: `(FLIGHT: a reading of msg_317's window from the start, with msg_151, and the check's words "a quantum that has not collapsed since one shared moment"; UNTRACED, read as P19a reads it)`
- *Reason.* As C21.

**C23 (attribution, for the author).** Section 12, old: `If the oldest quanta it registers have not collapsed on their way (as your T_H from the start says),` — new: `If the oldest quanta it registers have not collapsed on their way (one reading of your T_H from the start; whether they do is not yet understood),`
- *Reason.* As C21; section 12 is for the author and should not put the premise in his mouth.

## 10. Narrowings and strengthenings

- **Narrowings (each said with why above):** C1 (b1's headline to what TH-4 and item 9 leave), C2 (five premises, not one, for "matches the second"), C16 (W3's form is derived; EDGE-CLOCK's P-ID word for word only where σ·c_P is one number at both edges), C17 (the cap read at the place of last collapse), C20 (TH-4's bold line to its own paragraph). Nothing derived in the document is called not derived; no caveat is added that the mathematics does not require.
- **Strengthenings found:** TS-1 holds on registry 2.7's integrated cross term (K2) and denies a cap in each of the four frames of FRAME-AUDIT U1 (K4); TS-5 holds through the edge route too (section 4); FLIGHT's meaning under 2.2 and 2.3 is fixed by the mathematics, and TH-2 survives under it (section 5).

---

## 11. Final report

**Verdicts.** AGREE: TS-1 (i) to (iv), TH-1, TH-2 (i), (ii), (vi), TH-3, b2 NARROWED, numbers. AGREE AFTER CORRECTION: premise table, TS-1 (v) and its class, TS-2, TS-3, TS-4, TS-5, TH-2 (iii) to (v), TH-4, section 5.4, b1's headline, words, FLIGHT's attribution. DISAGREE: none. Script: 31 of 31 PASS; the writer's: 31 of 31.

**TS-1, hardest.** The shift λ·K̄_P keeps the pairing, the integrated cross term, the particle's own frame and every distance read there; a general K₀ moves the frame and the least step (K5b), and the derivation does not use it. Energy rises by 1 + λ in every frame.

**Frames.** E_cap stands in three frames here; TS-2, TH-2 (v) and the GRB value are not converted (C3, C5, C6, C19).

**FLIGHT.** It does not conflict with 2.3 as msg_871 words it (one collapse at every time). No act of NEAREST keeps a configuration, so FLIGHT must mean that no collapse takes a new configuration of q's own wave on its way, with 2.2's step being the shift between configurations. TH-2 survives, but its edge then rests on WT-1's bound (REG-PURE, UNTRACED), not on FLIGHT. Read as the displacement between events, FLIGHT fails; light along one direction has |A| = 1 along its own path.

**GRB 080916C.** 13.22 (+0.70, −1.54) GeV matches the source; it is in the LAT's frame.

**Corrections:** C1 to C23; narrowings C1, C2, C16, C17, C20.

**Tokens:** about 190 000.
